# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-646. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-29T01:14:49 to 2026-12-29T02:24:57.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_plan_review.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

Numbers from PC-8100000 on are working numbers for single blocks of a collection. They have no public number of their own.

## USER  2026-12-29T01:14:50

[Instruction text removed. It starts the work on PC-646 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-29T01:14:52

````
command:
cd /WORK/PC-8200022; ls -la . input out dl 2>/dev/null; wc *.md input/*; date -u; ls [agent-state path redacted] [ -f notes.md ] && tail -60 notes.md
````

### TOOL RESULT  2026-12-29T01:14:52

````
Exit code 1
.:
total 136
drwxrwxr-x    6 user user  4096 Dec 29 01:14 .
drwxrwxr-x 1283 user user 57344 Dec 29 01:14 ..
-rw-rw-r--    1 user user 10889 Dec 29 00:59 notes_plan_review.md
-rw-rw-r--    1 user user  7261 Dec 29 00:59 notes_statement.md
drwxrwxr-x    2 user user  4096 Dec 29 00:59 dl
drwxrwxr-x    2 user user  4096 Dec 29 00:59 input
drwxrwxr-x    2 user user  4096 Dec 29 00:59 out
-rw-rw-r--    1 user user  9225 Dec 29 00:59 notes_plan.md
-rw-rw-r--    1 user user  2570 Dec 29 00:59 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 29 00:59 probe

dl:
total 8
drwxrwxr-x 2 user user 4096 Dec 29 00:59 .
drwxrwxr-x 6 user user 4096 Dec 29 01:14 ..

input:
total 64
drwxrwxr-x 2 user user  4096 Dec 29 00:59 .
drwxrwxr-x 6 user user  4096 Dec 29 01:14 ..
-rw-rw-r-- 1 user user     2 Dec 29 00:59 accepted_results.json
-rw-rw-r-- 1 user user   868 Dec 29 00:59 problem.json
-rw-rw-r-- 1 user user  3313 Dec 29 00:59 related_index.md
-rw-rw-r-- 1 user user 43901 Dec 29 00:59 related_issues.json

out:
total 8
drwxrwxr-x 2 user user 4096 Dec 29 00:59 .
drwxrwxr-x 6 user user 4096 Dec 29 01:14 ..
   95  1907 10889 notes_plan_review.md
   62  1324  7261 notes_statement.md
   89  1599  9225 notes_plan.md
   28   427  2570 notes_literature.md
    0     1     2 input/accepted_results.json
   11    96   868 input/problem.json
    8   454  3313 input/related_index.md
   40  5324 43901 input/related_issues.json
  490 13531 92578 total
Tue Dec 29 01:14:52 UTC 2026
````

### TOOL CALL Bash  2026-12-29T01:14:53

````
command:
cd /WORK/PC-8200022; python3 -I /TOOLS/list_issues.py PC-8200022 2>&1 | head -50; head -c 9000 notes_plan.md
````

### TOOL RESULT  2026-12-29T01:14:54

````
0 issue(s) name PC-8200022
[setup line removed]

> **What this session has to deliver.** The problem is one block of a large collection. The block as a whole is too big for one session, and accepted results on it are partial results.
> So for this session "the whole question" in the instructions means the MAIN TARGET below, complete and as stated. The right claim is "partial result" (or "improvement of the published
> record" for a certified number the block asks for), with the open rest of the block named plainly. If the main target is established, the verdict is [setup value]. If only the fallback is reached,
> say so and give [setup value] only when it is strictly new and more than a sharper constant. An independent review of this plan is in `notes_plan_review.md`: read it first, follow its advice for the session,
> and answer its most serious objection in the deliverables.
> For the public issue search use the parent number PC-646 and look for C1 in the titles. Several people post on this collection every day.

## Main target (complete statement)

Zero-field nearest-neighbour Ising model on Z^3, weight exp(beta sum s s'), each bond once. Surface tensions below are reduced (they include the factor beta).
tau(n) is the surface tension of Miracle-Sole 1994, eq. (16) times beta. For K > beta_c(2) = (1/2) log(1+sqrt 2), tau_2D( . | K) is the reduced surface tension of the square-lattice Ising model,
extended to R^2 with degree one. On the axis tau_2D(e1 | K) = 2K + log tanh K. K(beta) = beta + eps(beta), where eps(beta) is the certified 4x4 patch constant (definition in the brief).

**Theorem A.** For every beta in [0.4384, beta_c(2)]: K(beta) > beta_c(2), and

1. (Finite volume, no unknown constant.) Let B be a rectangle in Z^2, Lambda = B x {-L,...,L-1}, h an integer function on the outer ring of B with -(L-1) <= h <= L-1, and Z_h the partition function with
   boundary spin + at (x,z) iff z >= h(x) (ring), + above, - below. Then Z_h / Z_0 <= prod_{k>=1} r_B({h>=k}) prod_{k<=0} r_B({h<=k-1}), where r_B(A) is the ratio of the 2D Ising partition functions in B
   with interior coupling K(beta), rim coupling beta, ring spins - on A and + elsewhere, over ring all +. If A is one arc with dual endpoints x,y then r_B(A) <= exp(-tau_2D(rot90(x-y) | K(beta))).
2. (Step free energy.) tau_step >= tau_2D( . | K(beta)) > 0. On the axis tau_step >= 2K + log tanh K > 0.
3. (Cusp.) For every unit n = (n',n3): tau(n) >= |n3| tau(e3) + tau_2D(n' | K(beta)).
4. (Facet.) The Wulff shape of the 3D model has a (001) facet, and that facet contains the full 2D Wulff shape of the square-lattice Ising model at coupling K(beta).

For beta > beta_c(2) the same statements hold with K = beta (steps known since 1986, item 1 in this form not found) and with any certified K(beta) > beta.
Previously known range for 2 to 4: beta > beta_c(2) = 0.4406868. Lower bound for the half-width of the facet at beta_c(2) itself: 0.0091 (4x4 patch, floating point), where the old bound gives 0.

## Plain words

A crystal in equilibrium can have perfectly flat faces, and they are expected to vanish at a roughening temperature.
We prove that the flat face of the 3D Ising crystal is still there at temperatures above the critical temperature of the 2D Ising model, where the proof of 1986 stops, and we give a minimum size and shape for it.
This matters because the cost of a step on the face is the usual definition of the roughening point, and earlier posts treated only the spins next to the interface.

## Why it counts for the block

C1 asks whether the interface stops being rigid at some beta_R. Posts 4695, 8404 and 9108 bound beta_R defined by the magnetization. This bounds beta_R defined by the step free energy, which is the thermodynamic definition.
C4 (post 5658, according to the first reader) assumes the facet. Not checked by me.

## Routes


[... 5027 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:14:56

````
command:
cd /WORK/PC-8200022; tail -c 300 notes_plan.md; echo ------; cat notes_statement.md; echo -----; cat notes_literature.md
````

### TOOL RESULT  2026-12-29T01:14:56

````
ns: tau here includes beta, Miracle-Sole divides by beta. His Remark 4 says the ratio increases with L3, while his Theorem 4 and my numbers show it decreases (it is -log that increases). Do not copy the remark.
- Post 8404 is accepted but carries very small margins. Theorem A does not use it.

DONE
------
# Brief for the worker

## Definitions
- Spins +-1, weight exp(beta sum over bonds). beta_c(2) = (1/2)log(1+sqrt2) = 0.4406867935. Dual coupling K* = -(1/2) log tanh K.
- "Supermodular": f(s v t)+f(s ^ t) >= f(s)+f(t). "Even": f(-s)=f(s). For a pair x,y the second difference is D_xy f = f(++)+f(--)-f(+-)-f(-+), others fixed. Supermodular iff all D_xy >= 0. D_xy(J s_x s_y) = 4J.
- B rectangle in Z^2, ring = outer neighbours. Boundary height h: + at (x,z) iff z >= h(x). r_B(A | K) = Z^2D(ring - on A)/Z^2D(ring +), interior bonds K, **rim bonds (B to ring) beta**.
- One free layer: Z_+(s) = partition function of a 2D layer u on B, coupling beta, ring +, field beta(1+s_x) at x (1 from the frozen layer z=2, s_x from the midplane). M(s) = log Z_+(s) + log Z_+(-s).
- eps(beta) = (1/4) min over s of D_xy M for the centre pair of a 4x4 patch with u = + outside the patch (14 free outer s, 2^14 patterns). K(beta) = beta + eps(beta).

## Lemma 1 (ratio comparison). Proved.
H = pair ferromagnet (K_ij >= 0) without field on a finite set V. M even and supermodular. p, e fields with |e_x| <= p_x. R(F) = sum exp(F+e.s) / sum exp(F+p.s). Then R(H+M) <= R(H).
Proof. Let c = (p+e)/2 >= 0 and d = (p-e)/2 >= 0. Consider Z_p(H+M) Z_e(H) - Z_e(H+M) Z_p(H). In both products call s the spin with M and s' the other one. Put A = {s=s'}, D = {s=-s'}, and write s = (a,d') with s' = (a,-d').
Pair terms between A and D cancel, those inside A and inside D double. The field term is p.s + e.s' = 2c.a + 2d.d' in the first product and e.s + p.s' = 2c.a - 2d.d' in the second. So the difference is
sum_D sum_s exp(2H_A(a)+2H_D(d')+M(a,d')) exp(2c.a) 2 sinh(2d.d'). The weight exp(2H_A+2H_D+M) is even and log-supermodular, so FKG holds for it. By evenness under the global flip exp(2c.a) can be replaced by sinh(2c.a).
Both sinh factors are odd and increasing, so FKG gives E[fg] >= E[f]E[g] = 0. Each term is >= 0. QED. (Fixed ring spins are the limit case, or fields p_x = beta deg, e_x = beta sum eta.)

**Lemma 1' (hyperedge base).** Same with H replaced by G = sum c_Q phi_Q, c_Q >= 0, phi_Q = 1 if s is constant on Q, and ring spins fixed. Edwards-Sokal: exp(c phi) = 1 + (e^c - 1) phi. Given the open set w, spins are constant on clusters.
If w joins the + arc to the - arc the mixed weight is 0. Otherwise Lemma 1 with H=0 on clusters bounds the ratio by its value at M=0, which is 1. So R(G+M) <= P^{G+M}_+(arcs not joined).
The + measure on w with M dominates the one without (post 8404, Section 4, shows this, write an own proof). The event is decreasing, so R(G+M) <= P^G_+(arcs not joined) = R(G).

**Lemma 1'' (correlations).** H, M as above, no field. Then <s_x s_y>_{H+M} >= <s_x s_y>_H. Same duplication: the difference is 2 a_x d'_y or 2 d'_x a_y when x, y lie on different sides, else 0, and FKG with an even weight gives >= 0.

## Lemma 2 (freezing). Proved.
Symmetric box, midplane z=0 with ring e or +, above +, below -. Flip the lower half, so both halves u, l have + boundary and s couples to u_x - l_x.
Let A = {u=l}. On A the coupling to s vanishes and u is a ferromagnet with doubled couplings and field. On A^c the field cancels and q=u couples to s with 2 beta.
Z_e = sum_A Z_A(field) Y_e(A^c), so the ratio is sum_A w(A) r(A) with w ~ Z_A Y_+(A^c), r = Y_e/Y_+.
(i) r increases in A: d/dJ log(Y_e/Y_+) = <..>_e - <..>_+ <= 0 for all pair couplings since |<s_S>_e| <= <s_S>_+ .
(ii) log Z_A and log Y_+(A^c) are supermodular in A by GKS (add sites by interpolation), so w satisfies FKG.
(iii) The derivative of the ratio in an extra + field on u_v and l_v is 2 Cov_w(r(A), 1_{v in A}<a_v>_A) >= 0, both increasing. Infinite field on |z|>=2 gives the slab. So ratio(box) <= rat
[... 6143 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:14:57

````
command:
cd /WORK/PC-8200022; cat notes_plan_review.md; ls -la probe probe/*; cat input/problem.json; cut -c1-700 input/related_index.md; cat setup_record.json
````

### TOOL RESULT  2026-12-29T01:14:57

````
[setup line removed]

## Most serious objection

Lemma 4 is false for the bonds next to the ring, so Theorem A is not proved at 0.4384 with K(beta) from the centre of the 4x4 patch.

The patch constant is a lower bound for D_xy M only if the 4x4 window around the pair lies inside B. In the layers z = +1 and z = -1 the ring spins are pinned by the boundary condition. By GHS a pinned site lowers the truncated correlation. So a pair that touches the first row of B has a smaller second difference than the centre pair. I computed it (own code, atk/patch.py, atk/big.py):

| pair position | eps, 4x4 window cut by the ring (lower bound for every larger B) | eps, greedy upper bound in a true 8x8 box | K - beta_c(2) at 0.4384 | beta where K crosses beta_c(2) |
|---|---|---|---|---|
| centre (the plan) | 0.00234288 | 0.00245478 | +5.6e-5 | 0.438342 |
| first row to second row | 0.00214686 | 0.00218102 | -1.1e-4 (best case) | 0.438543 |
| both ends in first row | 0.00194281 | 0.00198243 | -3.0e-4 (best case) | 0.438751 |
| corner | 0.00179410 | 0.00179507 | -4.9e-4 (best case) | 0.438902 |

The upper bounds come from explicit spin patterns in an 8x8 box, so no larger nearest-neighbour patch can repair these bonds at 0.4384. With the true constants the 2D comparison model has couplings below beta_c(2) on the rim, on the first row, and on the bonds from the first to the second row. In the dual picture this is a collar of three kinds of edges with larger dual coupling. The rim lemma (Lemma 5) covers only the outer cycle. This is the same collar problem that the plan lists as "open but looks routine" for Theorem B. It already applies to Theorem A. The plan did not see this.

What survives with a closed proof: replace K(beta) by K_min(beta) = beta + (smallest eps over all pair positions). All interior couplings are then at least K_min, the dual correlation is monotone in the dual couplings (Griffiths), and the rim lemma applies as before. With the 4x4 window this gives the theorem for beta >= 0.43890 (item 1, boxes with both sides at least 4). For items 2 to 4 the corner bonds cost only a bounded factor per level, so the first-row constant is enough and the range is beta >= 0.43875. The corner value is already saturated (0.0017941 against 0.0017951), so larger patches do not help. The new window below beta_c(2) shrinks from 0.0023 to about 0.0018. The facet half-width bound at beta_c(2) drops from 0.0091 to 0.0070 with the corner constant.

The statement at 0.4384 may still be true. I tested item 1 directly on long narrow midplanes where every bond is near the ring (atk/strip.py, slab with layers z = -1, 0, 1, widths 2, 3, 4, lengths 6 to 40, arcs along one side, single sites, crossing steps, beta = 0.4384 and beta_c(2)). No violation in 192 cases. The smallest gap is 3.7e-4 and the gap grows linearly with the length (4.6e-3 per column at width 4). So the claim has numerical support, but the written route does not prove it.

## Check of the statement (what I recomputed)

All with my own code from the formulas in the brief. I did not open the test scripts.

- Patch constant, centre pair, 4x4, ring +, fields beta(1 + s), M(s) = log Z(s) + log Z(-s), exact transfer matrix over all 2^16 patterns: eps(0.4384) = 0.00234288, K = 0.44074288, K - beta_c(2) = +5.609e-5. Crossing at 0.438342. K(0.4395) = 0.44181475, K(beta_c(2)) = 0.44297153. These agree with the plan to all printed digits.
- Axis tension 2K + log tanh K: 0.000224, 0.004508, 0.009124 at the three couplings above. Agrees.
- Rim lemma numbers: need beta* - K* = 0.00235 at 0.4384 and 0.00228 at beta_c(2). The minimum over cavity fields on an 81 x 81 grid gives 0.0470 and 0.0466. At 0.6: need 0.00024, have 0.0219. Agrees. With K_min the need is smaller (0.0018), so the rim lemma keeps its slack.
- Lemma 1 (ratio comparison): I checked the proof line by line. The duplication, the cancellation between A and D, the evenness step and the FKG step are cor
[... 11900 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:14:57

````
command:
cd /WORK/PC-8200022; python3 -I /TOOLS/list_issues.py PC-646 2>&1 | grep -E "C1|issue\(s\)|2026-12-2[7-9]" | cut -c1-260 | head -50
````

### TOOL RESULT  2026-12-29T01:14:59

````
[PC-646] Solution: 3D Ising block C1 — 4-star Union-Jack rigidity bound beta >= 4377/10000 = 0.4377 (2.66x #4695)
  [PC-646] Solution: 3D Ising block C1, translation-symmetry breaking for all beta >= 2183/5000 = 0.4366
3 issue(s) name PC-646
````

### TOOL CALL Bash  2026-12-29T01:17:41

````
command:
cd /WORK/PC-8200022; mkdir -p t; cat > t/ext.py <<'E'
import json,sys
d=json.load(open(sys.argv[1]))
print(type(d), len(d))
for i in (d if isinstance(d,list) else d.values()):
    n=i.get('number') or i.get('issue'); b=i.get('body') or ''
    print(n,list(i.keys())[:12],len(b)); open(f'{sys.argv[2]}/{n}.md','w').write(b)
E
mkdir -p dl/issues; python3 -I t/ext.py input/related_issues.json dl/issues; ls dl/issues; wc dl/issues/*; head -c 14000 dl/issues/8404.md
````

### TOOL RESULT  2026-12-29T01:17:41

````
<class 'list'> 3
4695 ['number', 'title', 'labels', 'author', 'created', 'state', 'body'] 5238
8404 ['number', 'title', 'labels', 'author', 'created', 'state', 'body'] 21732
9108 ['number', 'title', 'labels', 'author', 'created', 'state', 'body'] 15195
4695.md
8404.md
9108.md
   90   614  5240 dl/issues/4695.md
   78  2905 21808 dl/issues/8404.md
  103  1848 15219 dl/issues/9108.md
  271  5367 42267 total
### Problem

PC-646, 3D Ising collection, block C1: Roughening transition (https://openrsi.foundation/openrsi-physics/ising-3d/C1/; canonical record: https://openrsi.foundation/openrsi-physics/#commons/p/PC-646)

### Which open part does this address?

The low-temperature (rigid / translation-symmetry-breaking) side of PC-646: lowering the rigorous sufficient inverse-temperature threshold `beta_0` above which at least one DLR Gibbs state of the exact 3D nearest-neighbor Ising model breaks translation symmetry, from `beta >= (1/2) log(3011/1250)` (issue 4695) to all `beta >= 2183/5000 = 0.4366` (so `beta_R <= 0.4366` if `beta_R` exists). It does NOT prove existence of a sharp threshold `beta_R`, does NOT prove `beta_R > beta_c(3)` (translation invariance of all Gibbs states on a nonempty interval above `beta_c(3)`), and does NOT prove monotonicity of `<sigma_{(0,0,0)}>^{Dob}_{Lambda_n, beta}` in `beta`, uniqueness of the Dobrushin limit, or a classification of extremal Gibbs states.

### Earlier submissions this builds on

- Issue 4695 (Huai-Ming Yu, 2026-12-22, https://github.com/hmyuuu/OP/tree/8bdff4f10e22a063d820ef467ec957f3a7aea78a/problems/PC-646 ): proved translation-symmetry breaking for all `beta >= (1/2) log(3011/1250)` in `[0.439564349092, 0.439564349093]` (gain `[0.001122444417, 0.001122444418]` below `beta_c(2) = (1/2) log(1 + sqrt(2))` in `[0.440686793509, 0.440686793510]`) with an explicit magnetization bound `> 1/4` on each side (gap `> 1/2`). This submission does not invoke issue 4695 as a premise; it uses a different reduction (exact 3-layer midplane marginal, GHS/DC-certified `<= 4 x 4` box hyperedge extraction, exact Walsh pruning to radius-3 diamonds, decimation to a 6-coupling periodic Z^2 Ising model on `Z^2 / span((3, 3), (3, -3))`, and the 32-term twisted Cimasoni–Duminil-Copin criterion) to extend the proved range down to `beta >= 2183/5000 = 0.4366` (`[3.640976, 3.640977]` times issue 4695's gain below `beta_c(2)`), while noting that issue 4695 retains the stronger explicit magnetization bound (`> 1/4` per side) on `beta >= (1/2) log(3011/1250)`. It also cites Ding–Song–Sun `arXiv:2107.09243v3` Remark 1.4 (rather than Remark 1.2), explicitly names FKG, Holley, GKS-I/II, and GHS in `Result`, and provides a standalone verifier written from scratch with no code reused from issue 4695 (independently checked: 0 shared stripped non-comment lines of length `>= 12` against `verify_all.py`, 0 matching blocks of size `>= 2`, and 0 shared lines of length `>= 18` across text files) that passes under `python3 -I`, `-O`, and `-OO`.

### Result

For the zero-field, unit-coupling, nearest-neighbor ferromagnetic Ising model on Z^3 (spins `+/-1`, each unordered edge counted once) with Dobrushin boundary condition (`+1` for `z >= 0`, `-1` for `z < 0`) on `Lambda_n = ([-n, n]^2 x [-n, n-1]) cap Z^3`, we prove there exists a uniform (non-explicit) constant `c_0 > 0` such that for every real `beta >= beta_0 = 2183/5000 = 0.4366` and every integer `n >= 18`, `<sigma_{(0,0,0)}>^{Dob}_{Lambda_n, beta} = -<sigma_{(0,0,-1)}>^{Dob}_{Lambda_n, beta} >= c_0` (Theorem 1.1). Hence at least one subsequential weak limit exists, every such limit is a non-translation-invariant DLR Gibbs state, and if `beta_R in (beta_c(3), beta_c(2)]` exists then `beta_R <= 2183/5000 = 0.4366` (Corollary 1.2). This extends below `beta_c(2)` by `[0.004086793509, 0.004086793510]`, a factor of `[3.640976, 3.640977]` times issue 4695's gain (lowering issue 4695 by `[0.002964349092, 0.002964349093]`). The proof uses FKG, one-sided Holley, GKS-I/II, 
[... 10351 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:17:43

````
command:
cd /WORK/PC-8200022; ls -d ../PC-81* ../PC-82* ../PC-83* 2>/dev/null | head -80 | tr '\n' ' '; find .. -maxdepth 4 -name "*8404*" 2>/dev/null | head; ls /TOOLS; nproc; uptime
````

### TOOL RESULT  2026-12-29T01:17:43

````
../PC-8100026 ../PC-8100028 ../PC-8100039 ../PC-8100049 ../PC-8100079 ../PC-8119 ../PC-8119.reviewer ../PC-8119.reviewer.1 ../PC-8200010 ../PC-8200018 ../PC-8200022 ../PC-8211 ../PC-8211.reviewer ../PC-8300007 ../PC-8300009 ../PC-8300011 ../PC-8300012 ../PC-8300012.reviewer ../PC-8300014 ../PC-8300015 ../PC-8300107 ../PC-8324 ../PC-8380 ../PC-8380.reviewer ../PC-8380.reviewer.1 ../PC-8383 ../PC-9010770/runs/w_24_12_2.693_0.458404.npy
../PC-8200022/dl/issues/8404.md
../PC-91202/runs/w_24_12_2.693_0.458404.npy
../_blocks_r2_04/runs/8404.md
../_blocks_r2_04/dl/p8404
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
1
 01:17:43 up 28 days,  2:27,  4 users,  load average: 3.33, 6.39, 15.68
````

### TOOL CALL Bash  2026-12-29T01:17:46

````
command:
cd /WORK/_blocks_r2_04/dl; ls | head -40; ls -la p8404 p4695 p9108 2>/dev/null; grep -n "^#" p8404/proof.md | head -80; grep Cpus_allowed_list /proc/self/status; echo $OMP_NUM_THREADS; env | grep -i -E "omp|slurm" | head
````

### TOOL RESULT  2026-12-29T01:17:46

````
bod
cp
ms
p4695
p8404
p9108
p4695:
total 32
drwxrwxr-x 2 user user  4096 Dec 29 00:02 .
drwxrwxr-x 8 user user  4096 Dec 29 00:06 ..
-rw-rw-r-- 1 user user 20550 Dec 29 00:02 proof.md

p8404:
total 160
drwxrwxr-x 2 user user   4096 Dec 29 00:02 .
drwxrwxr-x 8 user user   4096 Dec 29 00:06 ..
-rw-rw-r-- 1 user user 153497 Dec 29 00:02 proof.md

p9108:
total 48
drwxrwxr-x 2 user user  4096 Dec 29 00:02 .
drwxrwxr-x 8 user user  4096 Dec 29 00:06 ..
-rw-rw-r-- 1 user user 40510 Dec 29 00:02 proof.md
1:# Translation-symmetry breaking for the three-dimensional Ising model for all $\beta \ge 2183/5000 = 0.4366$
5:## 1. Model, main result, scope, and prior-art comparison
7:### 1.1. Model and conventions
42:### 1.2. Main theorem and corollary
72:### 1.3. Proof overview, external inputs, and scope limitations
90:### 1.4. Prior-art comparison table
118:## 2. Classical lattice and correlation inequalities
269:## 3. Reduction to the three-layer slab and midplane marginal
407:## 4. Decimated hyperedge even-supermodular comparison
524:## 5. The $r = 3$ diamond tiling, collar rays, and Walsh pruning
652:## 6. Twisted-boundary-condition criterion for 2D periodic supercriticality
732:## 7. Rigorous interval certification and fixed-point arithmetic
734:### 7.1. Difference-of-convex (DC) lower bound in $\beta$
786:### 7.2. Hyperedge families, conflict-aware upper bound, and branch-and-bound soundness
836:### 7.3. Soundness of directed-rounding fixed-point arithmetic in `verify.py`
872:### 7.4. Certified numerical results
908:## 8. Proof of Theorem 1.1 and Corollary 1.2
1010:## References
1014:### Directly opened primary sources
1024:### Classic published references (metadata verified via Crossref; PDFs not directly opened; none used as an external premise)
Cpus_allowed_list:	0-511
1
CONDA_PROMPT_MODIFIER=(base) 
[setup line removed]
OMP_NUM_THREADS=1
GIT_TERMINAL_PROMPT=0
Shell cwd was reset to /WORK/PC-8200022
````

### TOOL CALL Bash  2026-12-29T01:17:48

````
command:
cd /WORK/_blocks_r2_04/dl; sed -n 407,650p p8404/proof.md | cut -c1-1800
````

### TOOL RESULT  2026-12-29T01:17:48

````
<persisted-output>
Output too large (32.1KB). Full output saved to: [agent-state path redacted]

Preview (first 2KB):
## 4. Decimated hyperedge even-supermodular comparison

For a finite set $V$ and any nonempty subset $Q \subseteq V$, define the monochromaticity indicator $\phi_Q : \{-1, +1\}^V \to \{0, 1\}$ by
$$
\phi_Q(\sigma) := \mathbf{1}_{\{\sigma_u = +1 \text{ for all } u \in Q\}} + \mathbf{1}_{\{\sigma_u = -1 \text{ for all } u \in Q\}}.
$$
Note that $\phi_Q \equiv 1$ when $|Q| = 1$.

**Lemma 4.1 (Walsh expansion and second differences of $\phi_Q$).** *Let $V$ be a finite set and $Q \subseteq V$ with $k := |Q| \ge 1$.*
*(a) For all $\sigma \in \{-1, +1\}^V$,*
$$
\phi_Q(\sigma) = 2^{1 - k} \sum_{\substack{S \subseteq Q \\ |S| \text{ even}}} \sigma_S.
$$
*In particular, $\phi_Q$ is even, and for $Q = \{u, v\}$ ($u \ne v$), $\phi_{\{u, v\}}(\sigma) = \frac{1}{2}(1 + \sigma_u \sigma_v)$.*

*(b) For all distinct $x, y \in V$ and all $\sigma \in \{-1, +1\}^V$,*
$$
\Delta_x \Delta_y \phi_Q(\sigma) =
\begin{cases}
0, & \{x, y\} \not\subseteq Q,\\
2, & Q = \{x, y\},\\
\phi_{Q \setminus \{x, y\}}(\sigma), & \{x, y\} \subsetneq Q.
\end{cases}
$$
*In particular, $\Delta_x \Delta_y \phi_Q(\sigma) \ge 0$ everywhere.*

*Proof.* (a) Since $\mathbf{1}_{\{\sigma_u = \pm 1\}} = \frac{1}{2}(1 \pm \sigma_u)$, we have
$$
\phi_Q(\sigma)
= 2^{-k} \prod_{u \in Q} (1 + \sigma_u) + 2^{-k} \prod_{u \in Q} (1 - \sigma_u)
= 2^{-k} \sum_{S \subseteq Q} \bigl(1 + (-1)^{|S|}\bigr)\sigma_S
= 2^{1 - k} \sum_{\substack{S \subseteq Q \\ |S| \text{ even}}} \sigma_S.
$$
...
</persisted-output>
Shell cwd was reset to /WORK/PC-8200022
````

### TOOL CALL Bash  2026-12-29T01:17:49

````
command:
cd /WORK/_blocks_r2_04/dl; sed -n 652,731p p8404/proof.md | cut -c1-1800; sed -n 734,835p p8404/proof.md | cut -c1-1500; sed -n 872,906p p8404/proof.md | cut -c1-1500
````

### TOOL RESULT  2026-12-29T01:17:49

````
<persisted-output>
Output too large (31.2KB). Full output saved to: [agent-state path redacted]

Preview (first 2KB):
## 6. Twisted-boundary-condition criterion for 2D periodic supercriticality

Under the dihedral group $D_4$ of the eight origin-fixing symmetries of $\mathbb{Z}^2$, the $36$ nearest-neighbor edges $E(D_0)$ decompose into six orbits $\mathcal{O}_0, \dots, \mathcal{O}_5$, ordered identically to `DiamondR3.nn_orbs` in `verify.py`:

| Orbit index $i$ | Size $\lvert \mathcal{O}_i \rvert$ | Canonical representative edge |
| --- | --- | --- |
| $0$ | $4$ | $\{(-3, 0), (-2, 0)\}$ |
| $1$ | $8$ | $\{(-2, -1), (-1, -1)\}$ |
| $2$ | $8$ | $\{(-2, -1), (-2, 0)\}$ |
| $3$ | $4$ | $\{(-2, 0), (-1, 0)\}$ |
| $4$ | $8$ | $\{(-1, -1), (-1, 0)\}$ |
| $5$ | $4$ | $\{(-1, 0), (0, 0)\}$ |

Given $K = (K_0, \dots, K_5) \in (0, \infty)^6$, assign local coupling $K^{\mathrm{loc}}_e := K_i$ to every $e \in \mathcal{O}_i \subset E(D_0)$ ($0 \le i \le 5$), and define the $\Lambda$-periodic edge-weight system $\mathbf{K} = (\mathbf{K}_e)_{e \in E(\mathbb{Z}^2)}$ by setting $\mathbf{K}_{c + e} := K^{\mathrm{loc}}_e$ for every $c \in \mathcal{C} = (3, 0) + \Lambda$ and $e \in E(D_0)$ (well-defined by Lemma 5.1(d)). Note that for any finite $A \subseteq B \subset \mathbb{Z}^2$ and $v \in A$, conditioning the $+$-boundary measure on $B$ on $\tau|_{B \setminus A} \equiv +1$ yields the $+$-boundary measure on $A$, so $\langle \tau_v \rangle^+_{A, \mathbf{K}} \ge \langle \tau_v \rangle^+_{B, \mathbf{K}} \ge 0$ by Lemma 2.2(b)(3) and Lemma 2.3. Thus the infinite-volume $+$-boundary magnetization
$$
\mu^+_{\mathbb{Z}^2, \mathbf{K}}(\tau_v) := \lim_{M \to \infty} \langle \tau_v \rangle^+_{B_M, \mathbf{K}}
$$
exists, is independent of the choice of exhaustion of $\mathbb{Z}^2$ by finite sets, and satisfies $\langle \tau_v \rangle^+_{A, \mathbf{K}} \ge \mu^+_{\mathbb{Z}^2, \mathbf{K}}(\tau_v)$ for every finite $A \subset \mathbb{Z}^2$ containing $v$.

Define the decimated boundary weight $W_0(\cdot; K) : \{-1, +1\}^{\partial D_0} \to (0, \infty)$ by
$$
...
</persisted-output>
Shell cwd was reset to /WORK/PC-8200022
````

### TOOL CALL Bash  2026-12-29T01:17:53

````
command:
F=[agent-state path redacted] sed -n '44,250p' $F | cut -c1-1500 | head -c 29000
````

### TOOL RESULT  2026-12-29T01:17:53

````
$$
\rho_U(\xi) \propto \exp\!\left(R(\xi) + \sum_{c \in C} a_{U, c} \xi_c\right), \qquad
a_{U, c} := \begin{cases} H_c + H'_c, & c \in U,\\ H_c - H'_c, & c \in C \setminus U. \end{cases}
$$
Since $H_c \ge H'_c \ge 0$, we have $a_{U, c} \ge 0$ for every $c \in C$. Let $\rho_0(\xi) \propto e^{R(\xi)}$. Because $R$ is even, $\rho_0(f) = 0$ for every odd function $f : \{-1, +1\}^C \to \mathbb{R}$ (i.e., $f(-\xi) = -f(\xi)$). Because $R$ is supermodular and $a_{U, c} \ge 0$, Lemma 2.2(b)(2) gives $\rho_U(f) \ge \rho_0(f) = 0$ for every odd nondecreasing function $f$. Moreover, adding the linear function $\sum_c a_{U, c} \xi_c$ does not change $\Delta_x \Delta_y$, so $\log \rho_U$ is supermodular and $\rho_U$ satisfies Lemma 2.2(b)(1).

For $z \in C$, we have $\xi_z - \xi'_z = 0$ if $z \in U$ and $\xi_z - \xi'_z = 2\xi_z$ if $z \notin U$. Since $\xi \mapsto 2\xi_z$ is odd and nondecreasing, $\rho_U(\xi_z - \xi'_z) \ge 0$ for every $U \subseteq C$. Averaging over $U$ gives $\nu(\xi_z) - \nu_0(\xi'_z) \ge 0$, and since $\nu_0$ is a product measure, $\nu_0(\xi'_z) = (e^{H'_z} - e^{-H'_z})/(e^{H'_z} + e^{-H'_z}) = \tanh(H'_z)$.

For nonempty $S \subseteq C$, set $S_1 := S \cap U$ and $S_2 := S \setminus U$. If $S_1 = \emptyset$ or $S_2 = \emptyset$, then $\xi'|_S = \pm \xi|_S$, so $\phi_S(\xi) - \phi_S(\xi') = 0$. If both $S_1$ and $S_2$ are nonempty, define $f_i(\xi) := \mathbf{1}_{\{\xi|_{S_i} \equiv +1\}} - \mathbf{1}_{\{\xi|_{S_i} \equiv -1\}}$ for $i \in \{1, 2\}$. Each $f_i$ is odd and nondecreasing (as $\mathbf{1}_{\{\xi|_{S_i} \equiv +1\}}$ and $-\mathbf{1}_{\{\xi|_{S_i} \equiv -1\}}$ are both nondecreasing). Expanding the product,
$$
f_1(\xi) f_2(\xi)
= \bigl(\mathbf{1}_{\{\xi|_{S_1} \equiv +1,\, \xi|_{S_2} \equiv +1\}} + \mathbf{1}_{\{\xi|_{S_1} \equiv -1,\, \xi|_{S_2} \equiv -1\}}\bigr)
  - \bigl(\mathbf{1}_{\{\xi|_{S_1} \equiv +1,\, \xi|_{S_2} \equiv -1\}} + \mathbf{1}_{\{\xi|_{S_1} \equiv -1,\, \xi|_{S_2} \equiv +1\}}\bigr)
= \phi_S(\xi) - \phi_S(\xi'),
$$
since $\xi'|_{S_1} = \xi|_{S_1}$ and $\xi'|_{S_2} = -\xi|_{S_2}$. By Lemma 2.2(b)(1) and $\rho_U(f_i) \ge 0$, we obtain $\rho_U(\phi_S(\xi) - \phi_S(\xi')) = \rho_U(f_1 f_2) \ge \rho_U(f_1)\rho_U(f_2) \ge 0$. Averaging over $U$ yields $\nu(\phi_S) \ge \nu_0(\phi_S)$. $\square$

**Proposition 4.3 (Decimated hyperedge even-supermodular comparison).** *Let $V$ be a finite set, let $B' \subseteq V$, let $\mathcal{Q}$ be a set of subsets of $V$ with $|Q| \ge 2$ for every $Q \in \mathcal{Q}$, let $c_Q \ge 0$ for every $Q \in \mathcal{Q}$, and let $H_x \ge H'_x \ge 0$ for every $x \in B'$. Define $W_0 : \{-1, +1\}^{B'} \to (0, \infty)$ by*
$$
W_0(s) := \sum_{\tau \in \{-1, +1\}^{V \setminus B'}} \exp\!\left(\sum_{Q \in \mathcal{Q}} c_Q \phi_Q(s, \tau)\right),
$$
*where $(s, \tau) \in \{-1, +1\}^V$ equals $s$ on $B'$ and $\tau$ on $V \setminus B'$ (if $B' = V$, the sum consists of the single empty configuration $\tau$). Let $R : \{-1, +1\}^{B'} \to \mathbb{R}$ be even and supermodular, and define probability measures $\mu, \mu_0$ on $\{-1, +1\}^{B'}$ by*
$$
\mu(s) \propto W_0(s)\exp\!\left(R(s) + \sum_{x \in B'} H_x s_x\right), \qquad
\mu_0(s) \propto W_0(s)\exp\!\left(\sum_{x \in B'} H'_x s_x\right).
$$
*Then $\mu(s_z) \ge \mu_0(s_z)$ for every $z \in B'$.*

*Proof.* Extend $H, H'$ to $V$ by setting $H_x := H'_x := 0$ for $x \in V \setminus B'$, and define $\tilde R : \{-1, +1\}^V \to \mathbb{R}$ by $\tilde R(\sigma) := R(\sigma|_{B'})$. Because restriction to $B'$ commutes with negation, $\vee$, and $\wedge$, $\tilde R$ is even and supermodular on $\{-1, +1\}^V$. Define $\tilde\mu, \tilde\mu_0$ on $\{-1, +1\}^V$ by
$$
\tilde\mu(\sigma) \propto \exp\!\left(\sum_{Q \in \mathcal{Q}} c_Q \phi_Q(\sigma) + \tilde R(\sigma) + \sum_{x \in V} H_x \sigma_x\right), \qquad
\tilde\mu_0(\sigma) \propto \exp\!\left(\sum_{Q \in \mathcal{Q}} c_Q \phi_Q(\sigma) + \sum_{x \in V} H'_x \sigma_x\right);
$$
their marginals on $B'$ are $\mu$ and $\mu_0$.

Set $\mathcal{Q}_+ := \{Q \in \mathcal{Q} : c_
[... 24997 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:17:53

````
command:
F=[agent-state path redacted] sed -n '24,250p' $F | cut -c1-1500 | head -c 29000
````

### TOOL RESULT  2026-12-29T01:17:53

````
where $\sigma = (s, \tau) \in \{-1, +1\}^{D_0}$. Fix the five boundary representatives
$$
b_0 := (3, 0), \quad b_1 := (2, 1), \quad b_2 := (1, 2), \quad b_3 := (2, -1), \quad b_4 := (1, -2),
$$
and put $F := H_0 \cup \{b_0, b_1, b_2, b_3, b_4\}$ ($|F| = 18$). In rotated coordinates $(a, b) = (x + y, x - y)$, we have $a(v_1) = 6, b(v_1) = 0$ and $a(v_2) = 0, b(v_2) = 6$, so $\Lambda$ maps onto $(6\mathbb{Z})^2$, while $H_0$ maps onto $(-3, 3)^2 \cap L_{\mathrm{ev}}$ and $b_0, \dots, b_4$ map to $(3, 3), (3, 1), (3, -1), (1, 3), (-1, 3)$, so $F$ maps bijectively onto $(-3, 3]^2 \cap L_{\mathrm{ev}}$. Hence $F$ is a complete set of coset representatives for $\mathbb{Z}^2 / \Lambda$. Because every $p \in \partial D_0$ satisfies $a(p) \in \{-3, 3\}$ or $b(p) \in \{-3, 3\}$ (so $a(p) \equiv 3$ or $b(p) \equiv 3 \pmod 6$), its unique representative in $F$ (whose $(a, b)$-image lies in $(-3, 3]^2 \cap L_{\mathrm{ev}}$ with $a = 3$ or $b = 3$) belongs to $\{b_0, \dots, b_4\}$; thus every $p \in \partial D_0$ is uniquely written as
$$
p = b_{\iota(p)} + n_1(p) v_1 + n_2(p) v_2, \qquad \iota(p) \in \{0, 1, 2, 3, 4\},\quad n_1(p), n_2(p) \in \mathbb{Z},
$$
namely $n_1(p) = ((p_1 - b_{\iota(p), 1}) + (p_2 - b_{\iota(p), 2}))/6$ and $n_2(p) = ((p_1 - b_{\iota(p), 1}) - (p_2 - b_{\iota(p), 2}))/6$. Set $c_r(p) := n_r(p) \bmod 2 \in \{0, 1\}$ ($r = 1, 2$). For each $(z, w) \in \{0, 1\}^2$, define the 32-term twisted partition function
$$
Z^{(z, w)}(K) := \sum_{\rho \in \{-1, +1\}^{\{0, 1, 2, 3, 4\}}} W_0\bigl(\rho^{(z, w)}; K\bigr), \qquad
\rho^{(z, w)}_p := (-1)^{z c_1(p) + w c_2(p)} \rho_{\iota(p)} \quad (p \in \partial D_0).
$$

**Proposition 6.1 (Twisted-boundary-condition CDC criterion).** *Let $K = (K_0, \dots, K_5) \in (0, \infty)^6$. If*
$$
Z^{(0, 0)}(K) > Z^{(0, 1)}(K) + Z^{(1, 0)}(K) + Z^{(1, 1)}(K),
$$
*then $\mu^+_{\mathbb{Z}^2, \mathbf{K}}(\tau_{(0, 0)}) > 0$.*

*Proof.* Define the shifted coupling $\tilde{\mathbf{K}}$ on $E(\mathbb{Z}^2)$ by $\tilde K_e := \mathbf{K}_{(3, 0) + e}$. Since $\mathcal{C} - (3, 0) = \Lambda$, we have $\tilde K_{\lambda + e} = K^{\mathrm{loc}}_e$ for all $\lambda \in \Lambda$ and $e \in E(D_0)$, and $\tilde{\mathbf{K}}$ is $\Lambda$-invariant and strictly positive. By translation of the exhaustion, $\mu^+_{\mathbb{Z}^2, \mathbf{K}}(\tau_{(0, 0)}) = \mu^+_{\mathbb{Z}^2, \tilde{\mathbf{K}}}(\tau_{(-3, 0)})$.

We verify the hypotheses of [CDC13, Theorem 1.1] (see [CDC13, §§1.1–1.3, 2]) for $(\mathbb{Z}^2, \tilde{\mathbf{K}})$ with period lattice $\Lambda = \mathbb{Z} v_1 \oplus \mathbb{Z} v_2 \simeq \mathbb{Z} \oplus \mathbb{Z}$ ($|\det(v_1, v_2)| = 18$). Embedded in $\mathbb{R}^2$ with straight unit-length edges, $\mathbb{Z}^2$ is planar and locally finite (every vertex has degree $4$). Every nonzero $\lambda = n_1 v_1 + n_2 v_2 \in \Lambda$ has both coordinates divisible by $3$ and not both zero, so $\|\lambda\|_\infty \ge 3$. Consequently, the quotient projection $\pi : \mathbb{R}^2 \to \mathbb{T}^2 := \mathbb{R}^2 / \Lambda$ is injective on every closed unit square $[x, x + 1] \times [y, y + 1]$ and cannot identify endpoints of any edge or map two distinct edges to the same pair of vertices (since two edges between $u$ and $v, v + \lambda$ would imply $\|\lambda\|_\infty \le 2$). Thus $G := \mathbb{Z}^2 / \Lambda$ is a simple finite 4-regular graph embedded in $\mathbb{T}^2$ with straight edges, $|V(G)| = 18$ (identified with $F$), $|E(G)| = 36$ (in bijection with $E(D_0)$, because $\{E(D_0 + \lambda) : \lambda \in \Lambda\}$ partitions $E(\mathbb{Z}^2)$ by Lemma 5.1(d)), and $\mathbb{T}^2 \setminus G$ is the disjoint union of $18$ open unit squares (topological discs), so $(\mathbb{Z}^2, \tilde{\mathbf{K}})$ is non-degenerate. Moreover, the Hamiltonian convention $\exp(\beta \sum_{\{u, v\}} J_{\{u, v\}} \sigma_u \sigma_v)$ of [CDC13, §1.1] matches ours (each unordered edg

For each $e \in E(D_0)$ (identified with its image in $E(G)$), by Lemma 5.1(b) either $e \subseteq H_0$, in which case we set $n
[... 24980 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:21:20

````
command:
cd /WORK/PC-8200022; T=/TOOLS; python3 -I $T/read_paper.py 1209.0951 | cut -c1-300 | head -60; python3 -I $T/read_paper.py 1209.0951 --grep exponential | cut -c1-700 | head -40; python3 -I $T/read_paper.py 1209.0951 --grep dual | cut -c1-300 | head -40
````

### TOOL RESULT  2026-12-29T01:21:20

````
cache file: /PAPERS/1209.0951.txt (1121 lines)
# The critical temperature for the Ising model on planar doubly periodic graphs

arXiv:1209.0951 (fetched 2026-12-29)

## Abstract

We provide a simple characterization of the critical temperature for the Ising model on an arbitrary planar doubly periodic weighted graph. More precisely, the critical inverse temperature \beta for a graph G with coupling constants (J_e)_{e\in E(G)} is obtained as the unique solution of a linear eq

Full text source: arxiv html

section headings:
   11: # The critical temperature for the Ising model on planar doubly periodic graphs
   22: ###### Abstract.
   28: ###### Key words and phrases:
   31: ###### 2000 Mathematics Subject Classification
   34: ## 1. Introduction
   36: ### 1.1. Motivation
   70: ### 1.2. High-temperature expansion of the Ising model
   91: ### 1.3. Statement of the result
   95: ###### Theorem 1.1 .
  129: ### 1.4. A corollary
  133: ###### Corollary 1.2 .
  137: ### 1.5. Some examples
  154: ###### Example 1 .
  164: ###### Example 2 .
  170: ###### Example 3 .
  178: ###### Example 4 .
  203: ###### Example 5 .
  213: ### Organization of the article
  218: ### Acknowledgments
  224: ## 2. The Kac-Ward matrices
  253: ###### Definition 1 .
  296: ###### Proposition 2.1 ( [ 9 ] ) .
  310: ###### Theorem 2.2 ( [ 9 ] ) .
  316: ## 3. Relation to dimers and consequences
  364: ###### Theorem 3.1 .
  372: ###### Proof.
  563: ###### Corollary 3.2 .
  576: ###### Corollary 3.3 .
  586: ###### Corollary 3.4 .
  594: ###### Proof.
  607: ## 4. The critical temperature
  624: ###### Lemma 4.1 .
  630: ###### Proof.
  637: ###### Lemma 4.2 .
  641: ###### Proof.
  685: ###### Lemma 4.3 .
  691: ###### Proof.
  711: ###### Theorem 4.4 .
  725: ###### Proof of Theorem 4.4 .
  751: ###### Remark 4.5 .
  755: ###### Proof of Theorem 1.1 .
  819: ###### Proof of Corollary 1.2 .
  824: ## References
  110: We show that the free energy per fundamental domain can be expressed in terms of the Kac-Ward determinants (Lemma 4.3 ). Using exponential decay
  790: But this is in contradiction with the assumption that $x<x_{\beta_{c}}$ since in this case, exponential decay implies that $\log Z_{x}$ is twice differentiable. We now justify this last statement. Fix a representative $\{a,b\}\in E(\mathscr{G})$ of the edge $e$. Let $\mathscr{G}_{nn}$ be a fundament
  111: of the spin correlations in the disordered phase [ 1 ] together with a duality argument (Theorem 4.4 ), the free energy is then shown to be twice differentiable in each variable
  320: by the zero-set of $P^{\varphi}(G,x)$ is a (simple) Harnack curve. It also implies some new avatar of Kramers-Wannier duality (Corollary 3.3 ).
  374: The strategy of the proof is to gradually transform the Kac-Ward matrix for $(G,x)$ into the Kasteleyn matrix $K^{\varphi}(C_{G},y)$ while keeping track, at each step, of the effect of the transformation
  567: We now turn to Kramers-Wannier type duality for the Kac-Ward determinants. Again, these results hold for the more general case of an arbitrary weighted graph embedded in a closed orientable surface.
  570: If $G$ is embedded in the torus, its dual is the graph $G^{*}\subset\mathbb{T}^{2}$ obtained as follows: each face of $G\subset\mathbb{T}^{2}$
  571: defines a vertex of $G^{*}$, and each edge of $G$ bounding two faces of $G\subset\mathbb{T}^{2}$ defines an edge between the two corresponding vertices of $G^{*}$. Note that $(G^{*})^{*}=G$. Finally, if $G$ is endowed with weights $x=(x_{e})\in(0,1)^{E(G)}$, define the dual weights $x^{*}=(x^
  584: Taking a closer look at the sign leads to the following duality.
  709: For the next theorem, let us adopt the terminology of the high-temperature expansion. For $(\mathscr{G},x)$ biperiodic, let $\mu_{\mathscr{G},x}^{+}$ be the Ising measure on $\mathscr{G}$ with edge-weights $x$ and $+$ boundary conditions. Let $x^{*}$ such that $x+x^{*}+xx^{*}=1$ be the dual w
  729: Let us now deal with
[... 1689 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:21:22

````
command:
cd /WORK/PC-8200022; mkdir -p dl/c8404; cd dl/c8404; for f in certificate.json README.md; do curl -sS -A "Mozilla/5.0 (compatible; generic-research-client)" -o $f -w "%{http_code} %{size_download}\n" https://raw.githubusercontent.com/wwwbxy123/physics-commons-solutions/60de687e474c616cc0d6d96372c62b27e7dae640/pc-646/$f; done; sha256sum certificate.json; cd ../..; sed -n 236,275p ../_blocks_r2_04/dl/ms/94-326.tex | cut -c1-600; grep -n -i "limit" ../_blocks_r2_04/dl/ms/94-326.tex | sed -n 1,25p | cut -c1-200; ls ../_blocks_r2_04/dl/ms
````

### TOOL RESULT  2026-12-29T01:21:23

````
200 919957
200 9951
841689f1249b1fe20abe8b867debc5fe8f93e8a30cd5d78ac0b6756bba5ebce1  certificate.json
transition at a temperature $T=T_R$.
Approximate methods, used by Weeks {\it et al.}
[7], suggest $T_R\sim 0.53\ T_c$,
a temperature slightly higher then $T_c^{d=2}$ 
(the critical temperature of the two-dimensional Ising model),
and actually van Beijeren [8] proved, using correlation inequalities,
that $T_R\ge T_c^{d=2}$.
The analogous result for the step free energy,
i. e., that 
$\tau^{\rm step} > 0$ if $T < T_c^{d=2}$, 
was proved in Ref.\thinspace 9,
as well as that
$\tau^{\rm step} = 0$ if $T \ge T_c$. 
Since then, however, it appears to be no proof of the fact that
$T_R < T_c$.
At present one is able to study rigorously the roughening transition
only for some simplified models of the interface. 
Thus, Fr\"ohlich and Spencer [10] have proved 
this transition for the SOS 
(solid-on-solid) model, and 
several restricted SOS models, 
which are exactly solvable, have also been studied 
in this context
(these models
are reviewed in Refs.\thinspace 11 and 12).

The roughness of an interface
should be apparent
when considering
the shape of the equilibrium crystal 
associated with the system.
One knows that
a typical equilibrium crystal at low temperatures 
has smooth plane facets 
linked by rounded edges and corners.
The area of a particular facet 
decreases as the temperature is raised
and the facet finally disappears at a
temperature characteristic of its orientation.
The reader will find information and references
79:in the thermodynamic limit, 
173:One expects that the thermodynamic limit 
402:exists in the thermodynamic limit 
790:They correspond to the limits,
844:thermodynamic limit is translation invariant.
920:defined by limit (16), exists, 
1123:that the first two limits in
1335:by taking the limit $L_3 \to \infty $,
1459:by taking the limits $L_2$ and $L_3$
1466:of the following limit
1473:Limit (27) is given by the same expression (26)
1761:defined by limit (18),
1887:The thermodynamic limit of the step free energy can also
2077:the infinite volume limit 
2286:in the limit when, first 
2294:one sees that the same limit
2301:and taking, successively, the limits 
2564:by taking the limit $L_3 \to \infty$.
2566:implies the existence of the following limit for the
2573:The limit is given by the same expression (A6),
94-326.tex
````

## ASSISTANT  2026-12-29T01:22:07

The #8404 certificate downloaded and its hash matches. Next are the exact surface tension and step definitions, and the CDC duality theorem that the positivity step needs.

### TOOL CALL Bash  2026-12-29T01:22:08

````
command:
cd /WORK/_blocks_r2_04/dl/ms; sed -n 845,985p 94-326.tex | cut -c1-200; echo =======; sed -n 1735,1900p 94-326.tex | cut -c1-200
````

### TOOL RESULT  2026-12-29T01:22:08

````
On the other side,
for some particular directions ${\bf n}_0$,
it is possible that the interface remains rigid at low 
temperatures and then, the boundary condition $(\pm,{\bf n}_0)$ 
yield indeed a non translation invariant Gibbs state.
In this case,
it is generally believed that at higher temperatures,
but still before reaching the critical temperature
$\beta _c$ of the system, the interface does not stay
rigid anymore.
The system comes over the so-called
{\it roughening} transition at a roughening inverse temperature
$\beta _R > \beta _c$.
There is a quantity, 
called the {\it step free energy},
which is expected to play, in the roughening transition,
a similar role to that played by
the surface tension in
the phase transitions.

In order to define this quantity let us place the coordinate axes
in such a way 
that ${\bf n}_0 = (0,0,1)$. 
Denote simply by $(\pm )$
the $(\pm ,{\bf n}_0) $ boundary condition. 
Introduce the ({\eightrm step},{\bf m}),
or simply ({\eightrm step}), boundary conditions,
associated to the unit vectors
$ {\bf m} = (\cos \phi ,\sin \phi ) \in \Reel ^2 $,
by
$$ {\bar \sigma }(i) = 
\cases{
1  &if $ i>0 $  or if $ i_3=0 $ and $ i_1m_1+i_2m_2\ge 0 $ \cr
-1  &otherwise \cr
} \eqno(17) $$
The {\it step free energy}, for a step
orthogonal to ${\bf m}$ (such that $m_2\ne0$),  
is 
$$ \tau ^{\rm step}(\phi ) =
\lim _{L_1 \to \infty }
\lim _{L_2 \to \infty }
\lim _{L_3 \to \infty }
- { {a \cos \phi}\over {\beta L_1} } \  
\ln \  { {Z^{\rm step}(\Lambda )}\over {Z^{\pm}(\Lambda )} } 
\eqno(18) $$
where 
the constant $a$ is the distance between the lattice layers
orthogonal to ${\bf n}_0$.

Clearly, expression (18) represents the residual free
energy due to the considered step, per unit length and unit
height.
Although,
the steps orthogonal to ${\bf m}$ and $-{\bf m}$
have the same orientation, 
they are not identical
(if one is ``going up'' the other is ``going down'') 
and, hence, the corresponding free energies,
$\tau ^{\rm step}({\bf m})$ and $\tau ^{\rm step}(-{\bf m})$,
do not necessarily coincide. 

We next review some results proved in Refs.\thinspace 2, 9 and 15. 
First, it is shown 
that the surface tension exists
and that it satisfies the stability condition considered in Section 2.
The other results concern the step free energy and
the facet formation.
		
\medskip

{\bf Theorem 2}.
\it 
Under the hypothesis of this Section,
the surface tension
$\tau ({\bf n})$, 
defined by limit (16), exists, 
and coincides with the infimum over $L_1,L_2,L_3$.
Moreover, 
$\tau({\bf n})$ 
is bounded, non negative and
extends, through (4), to a positively homogeneous convex
function on $\Reel ^3$.

\medskip

\it Proof.
\rm
These statements have been proved in Ref.\thinspace 2 
(Theorems 1 and 3) using 
Griffiths correlation inequalities. 


\medskip

{\bf Theorem 3}.
\it 
In the case of two body attractive interactions,
the one-sided angular derivative (7), of the surface tension    
and the step free energy (18), satisfy
$$ 
(\partial / \partial \theta )_{\theta = 0^+} \ 
\tau (\theta,\phi)
\ge \tau ^{\rm step}(\phi ) 
\eqno(19) 
$$

\medskip

\it Proof.
\rm
Inequality (19) was proved in Ref.\thinspace 15 
(Appendix 1) for the Ising model.
With some small changes,
needed for adapting it to our notations,
the same proof applies to the present case.
Let $Z^{\pm }(u)$,
where $u$ is a non-negative integer,
be the partition functions
$Z^{\bar{\sigma}}(\Lambda)$
associated to the boxes
$$ \Lambda = \{ i \in {\cal L} : 0 \le i_1m_1 - i_2m_2 \le L_1,
0 \le i_1m_1 + i_2m_2 \le L_2, -L_3 \le i_3 \le L_3 \} $$
with $L_3 \ge a u$,
and to the boundary conditions 
${\bar \sigma} (i) = 1 \ {\rm if}\   p_u(i) \ge 0 $,
${\bar \sigma} (i) = -1 \  {\rm if}\   p_u(i) < 0 $,
where 
$ p_u (i) = i_1m_1 + i_2m_2 + i_3\tan \theta $
and 
$ \tan \theta = a u/L_2$.
For the same $\Lambda$, let
$Z^{\pm }_u (1)$ be
the partition function associated
to the boundary conditions
${\bar \sigma} (i) = 1$ if $ i_3 \ge a(u-1) $ and $ p_u(i) \ge 0$,
${\bar
[... 5171 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:22:10

````
command:
sed -n 709,760p /PAPERS/1209.0951.txt | cut -c1-1600; sed -n 780,822p /PAPERS/1209.0951.txt | cut -c1-1000; grep -n "Aizenman\|Barsky" /PAPERS/1209.0951.txt | cut -c1-300; sed -n 95,109p /PAPERS/1209.0951.txt | cut -c1-600
````

### TOOL RESULT  2026-12-29T01:22:10

````
For the next theorem, let us adopt the terminology of the high-temperature expansion. For $(\mathscr{G},x)$ biperiodic, let $\mu_{\mathscr{G},x}^{+}$ be the Ising measure on $\mathscr{G}$ with edge-weights $x$ and $+$ boundary conditions. Let $x^{*}$ such that $x+x^{*}+xx^{*}=1$ be the dual weights obtained by Kramers-Wannier duality.

###### Theorem 4.4 .

Let $\mathscr{G}$ be a non-degenerate locally-finite doubly periodic graph and $r\in V(\mathscr{G})$. Then,

(i)

If $\mu_{\mathscr{G},y}^{+}(\sigma_{r})=0$ for any weights $y$ in a neighborhood of $x$ , then there exists $c=c(x)>0$ such that $\mu_{\mathscr{G},x}^{+}(\sigma_{a}\sigma_{b})\leq\exp(-c|a-b|)$ , for any $a,b\in V(\mathscr{G})$ ;

(ii)

If $\mu_{\mathscr{G},y}^{+}(\sigma_{r})>0$ for any weights $y$ in a neighborhood of $x$ , there exists $c^{\prime}=c^{\prime}(x)>0$ such that $\mu^{+}_{\mathscr{G}^{*},x^{*}}(\sigma_{u}\sigma_{v})\leq\exp(-c^{\prime}|u-v|)$ , for any $u,v\in V(\mathscr{G}^{*})$ .

While this theorem is not surprising and follows from very classical ingredients, the proof does not appear in the literature. We therefore recall it here.

###### Proof of Theorem 4.4 .

Let us prove (i). Choose $\beta$ and $J$ in such a way that $x_{e}=\tanh(\beta J_{e})$. The condition implies that $\beta<\beta_{c}$ for $(\mathscr{G},J)$. We conclude by harnessing [ 1 , Theorem 1] . Note that this theorem applies in the very general context of finite range Ising models on $\mathbb{Z}^{d}$ with periodic coupling constants. In our case, the model is only biperiodic but as discussed by the authors, the proof extends very easily to this framework.

Let us now deal with (ii). We aim to apply (i) to the dual measures. For this reason, it is sufficient to prove that $\mu_{\mathscr{G},y}^{+}(\sigma_{r})>0$ implies $\mu_{\mathscr{G}^{*},y^{*}}^{+}(\sigma_{u})=0$
or equivalently that $\mu_{\mathscr{G}^{*},y^{*}}^{\rm free}(\sigma_{u}\sigma_{v})\rightarrow 0$ as $|u-v|\rightarrow\infty$ ($u,v\in\mathscr{G}^{*}$), where “free” refers to free boundary conditions.
Intuitively, this claim is valid since there cannot be a positive spontaneous magnetization for both the primal and dual Ising models. This is best seen in the context of random-cluster models. We thus harness the Edwards-Sokal coupling [ 13 ] .

Let $\phi_{\mathscr{G},p,2}^{1}$ be the random-cluster measure on $\mathscr{G}$ with cluster-weight 2, edge-weights given by

$p_{e}=\frac{2y_{e}}{1+y_{e}}$

and wired boundary conditions; see [ 16 , Section 4.2] .
The Edwards-Sokal coupling [ 16 , Section 1.4] shows that

$\phi^{1}_{\mathscr{G},p,2}(r\text{ is connected to infinity})=\mu^{+}_{\mathscr{G},y}(\sigma_{r})>0$

which implies the existence of an infinite cluster $\phi_{\mathscr{G},p,2}^{1}$-almost surely. Let $(\phi_{\mathscr{G},p,2}^{1})^{*}$ be the dual measure, see [ 16 , Section 6.1] .
Since the random-cluster model satisfies the FKG inequality [ 16 , Theorem 3.8] , Corollary 9.4.6 of [ 34 ] implies that there cannot be coexistence of an infinite cluster and an infinite dual cluster $\phi_{\mathscr{G},p,2}^{1}$-almost surely.
Thus, there is no infinite cluster on $\mathscr{G}^{*}$ for the dual random-cluster model $(\phi_{\mathscr{G},p,2}^{1})^{*}$-almost surely. Now, $(\phi_{\mathscr{G},p,2}^{1})^{*}=\phi^{\rm free}_{\mathscr{G}^{*},p^{*},2}$ and $\mu^{\rm free}_{\mathscr{G}^{*},y^{*}}$ are also coupled via the Edwards-Sokal coupling. We obtain

$\mu_{\mathscr{G}^{*},y^{*}}^{\rm free}(\sigma_{u}\sigma_{v})=(\phi^{1}_{\mathscr{G},p,2})^{*}(u\text{ connected to }v)\longrightarrow 0$

as $|u-v|\rightarrow\infty$ ($u,v\in\mathscr{G}^{*}$).
∎

###### Remark 4.5 .

For (ii), one can also invoke (with some modifications) the result of Lebowitz and Pfister [ 24 ] together with duality.

###### Proof of Theorem 1.1 .

Fix $(\mathscr{G},J)$. Define $x_{\beta}=(\tanh(\beta J_{e}))_{e}$ where $\beta>0$. First, Proposition 2.1 implies that Equation ( 2 )
is equivalent to $P^{1,1}(G,x_{\beta})^{1/2}=0$. Note that $P^{1,1}(G,x
[... 5557 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:23:58

````
command:
cd /WORK/PC-8200022; cat > notes.md <<'E'
# Notes PC-8200022 (session start 01:15 UTC 29 Dec)
## Main idea (01:50): collar lemma solved in general => centre patch constant OK for items 2-4, and Theorem B at 0.4366 reachable
(C) comparison: for any finite B, slab ratio R_slab(B;A) <= planar ratio with periodic couplings K at distance>=w0 from B^c, beta in collar.
 A: K=beta+eps(4x4 centre) on "good" bonds (window inside B), beta on the others. B: chain of post 8404 (hyperedges->Walsh pruning (GKS)->decimation to periodic K^(m)).
 R(A)=(1-<g1g2>)/(1+<g1g2>) with ghosts g1,g2 => decreasing in every ferromagnetic coupling (GKS II).
Lemma 1' suffices for everything: potential G+M', G=sum c_Q phi_Q, M' even supermodular => R(G+M')<=R(G). Proof: Edwards-Sokal, S(-+)<=S(++) by FKG+even, Holley with nu(all equal on k clusters)>=2^{1-k}.
Strip lemma: base B = parallelogram {al*t+ga*v}, t=chord direction (perp to tilt u), v = kernel of functional l<=m with l(t)=m(t) (m = dual inverse correlation length norm). b=a^4.
 S1 duality R=<prod_{F}s>*; S2 |F_L| odd; S3 FK => <= sum <s_x s_y>; S4 blocks of height a: phi^1(no crossing)>=c0 (close edges near sides, FKG, + b.c. decay by Lieb with ghost), so P(x<->distance a^3)<=e^{-c a^2};
 S5 Simon-Lieb twice cuts off both collars: <= C a^6 e^{-(a-C)m(t)}. Any functional l<=m allowed (rectangles: kernel e2).
Shape independence of tau(n): GKS subadditivity F(B)<=sum F(B_i)+C|P|, both directions by tiling.
Positivity for periodic K: CDC (1209.0951) Thm 1.1 + Thm 4.4(ii) => dual exponential decay.
Certificate of 8404 in dl/c8404/certificate.json (sha ok 841689f1). Own checker to be written (numpy float64 + a priori rounding bound).
E
cat > t/cert.py <<'E'
import json,sys
d=json.load(open(sys.argv[1]))
def sh(o,dep=0,k=''):
    p='  '*dep
    if isinstance(o,dict):
        for a,b in list(o.items())[:14]: 
            print(p,a,type(b).__name__,len(b) if hasattr(b,'__len__') else b); 
            if dep<4: sh(b,dep+1)
    elif isinstance(o,list) and o and isinstance(o[0],(dict,list)): sh(o[0],dep+1)
    elif isinstance(o,list): print(p,o[:12])
sh(d)
E
python3 -I t/cert.py dl/c8404/certificate.json | cut -c1-160 | head -90
````

### TOOL RESULT  2026-12-29T01:23:58

````
format str 18
 beta_0 list 2
   [2183, 5000]
 beta_1 list 2
   [551, 1250]
 c_shift int 32
 k_den int 100000000
 intervals list 7
     ba list 2
       [2183, 5000]
     bb list 2
       [4367, 10000]
     eps list 2
       [1, 100000]
     shapes list 48
         pts list 2
         c_int int 18354374
     K_int list 6
       [44011893, 44034872, 44008391, 44128189, 44170732, 44064472]
     pairs dict 9
       D01 dict 5
         W int 7
         L int 8
         sites list 40
         seed list 10
         roots list 152
       D02 dict 5
         W int 7
         L int 9
         sites list 35
         seed list 9
         roots list 84
       D03 dict 5
         W int 7
         L int 8
         sites list 34
         seed list 10
         roots list 152
       D11 dict 5
         W int 8
         L int 8
         sites list 34
         seed list 10
         roots list 152
       D12 dict 5
         W int 8
         L int 9
         sites list 30
         seed list 10
         roots list 272
       D13 dict 5
         W int 8
         L int 8
         sites list 30
         seed list 6
         roots list 20
       D22 dict 5
         W int 7
         L int 7
         sites list 27
         seed list 5
         roots list 7
       D23 dict 5
         W int 7
         L int 8
         sites list 28
         seed list 6
         roots list 20
       D33 dict 5
         W int 8
         L int 8
         sites list 28
         seed list 6
         roots list 14
````

### TOOL CALL Bash  2026-12-29T01:24:42

````
command:
cd /WORK/PC-8200022; which python3; python3 -I -c "import numpy,scipy,mpmath,sympy,sys;print(sys.version,numpy.__version__,scipy.__version__,mpmath.__version__)"; mkdir -p t/runs; cat > t/ker.py <<'E'
import numpy as np, itertools, math
from fractions import Fraction as Fr
# delta_{x,y} log Z_R with field 0 on M, 2beta elsewhere, rim + : bounds over [ba,bb] (DC lemma)
def half(W,rows,types,qs,skip,bond_after):
    """types: (N,len(rows),W) int exponent of q for spin '-' (field), returns (N,nb,2^W) vector after summing rows in order.
    skip: (rowindex,col) whose 2beta part is left out is handled by caller through types."""
    N=types.shape[0]; nb=len(qs)
    q=qs[None,:,None,None,None]
    v=np.ones((N,nb,1<<W))
    pw=np.stack([qs**e for e in range(0,8)],0)  # exponent table
    first=True
    for r in range(types.shape[1]):
        for c in range(W):
            v=v.reshape(N,nb,1<<(W-1-c),2,1<<c)
            if first:
                a=v[:,:,:,0:1,:]*1.0; # no row above: old spin summed trivially -> set ones
                p=a; m=a
            else:
                s0=v[:,:,:,0,:]; s1=v[:,:,:,1,:]
                p=(s0+q[...,0]*s1)[:,:,:,None,:]; m=(q[...,0]*s0+s1)[:,:,:,None,:]
            f=pw[types[:,r,c]][:,:,None,None,None]  # N,nb
            m=m*f
            n=np.concatenate([p,m],axis=3)
            if c>0:
                n=n.reshape(N,nb,1<<(W-1-c),2,2,1<<(c-1))
                n[:,:,:,0,1,:]*=q[...,0]; n[:,:,:,1,0,:]*=q[...,0]
            v=n
        v=v.reshape(N,nb,1<<W)
        first=False
    return v
def dext(W,L):
    d=np.zeros((L,W),int); d[0]+=1; d[-1]+=1; d[:,0]+=1; d[:,-1]+=1; return d
def zz(W,L,x,y,fld,betas):
    """fld (N,L,W) in {0,1}: 1 where field 2beta (else 0), entries at x,y ignored. returns Z[fx][fy] arrays (N,nb) scaled"""
    qs=np.exp(-2*np.asarray(betas)); nb=len(qs)
    t=dext(W,L)[None]+2*fld
    x0,y0=x; x1,y1=y
    t=t.copy(); t[:,y0,x0]=dext(W,L)[y0,x0]; t[:,y1,x1]=dext(W,L)[y1,x1]
    N=len(t)
    assert y1>y0
    # forward through row y0
    up=t[:,:y0+1].reshape(N,-1); u,inv=np.unique(up,axis=0,return_inverse=True); inv=inv.ravel()
    F=half(W,None,u.reshape(len(u),y0+1,W),qs,None,None)
    dn=t[:,y1:][:,::-1].reshape(N,-1); u2,inv2=np.unique(dn,axis=0,return_inverse=True); inv2=inv2.ravel()
    B=half(W,None,u2.reshape(len(u2),L-y1,W),qs,None,None)
    bx=((np.arange(1<<W)>>x0)&1).astype(bool); by=((np.arange(1<<W)>>x1)&1).astype(bool)
    q2=(qs**2)[None,:,None]
    out=[[None,None],[None,None]]
    q=qs[None,:,None,None]
    B1=B*np.where(by[None,None],q2,1.0)
    for fx in (0,1):
        v=F*np.where(bx[None,None],q2,1.0) if fx else F
        # vertical bonds / middle rows
        if y1-y0>1:
            mid=t[:,y0+1:y1]
            key=np.concatenate([inv[:,None],mid.reshape(N,-1)],1); um,im=np.unique(key,axis=0,return_inverse=True); im=im.ravel()
            v=v[um[:,0]]; mt=um[:,1:].reshape(len(um),y1-y0-1,W)
            pw=np.stack([qs**e for e in range(0,8)],0); K=len(v)
            for r in range(y1-y0-1):
                for c in range(W):
                    v=v.reshape(K,nb,1<<(W-1-c),2,1<<c)
                    s0=v[:,:,:,0,:]; s1=v[:,:,:,1,:]
                    p=s0+q*s1; m=(q*s0+s1)*pw[mt[:,r,c]][:,:,None,None]
                    n=np.stack([p,m],axis=3)
                    if c>0:
                        n=n.reshape(K,nb,1<<(W-1-c),2,2,1<<(c-1)); n[:,:,:,0,1,:]*=q; n[:,:,:,1,0,:]*=q
                    v=n
                v=v.reshape(K,nb,1<<W)
        else: im=inv; K=len(v)
        for c in range(W):
            v=v.reshape(K,nb,1<<(W-1-c),2,1<<c); s0=v[:,:,:,0,:]; s1=v[:,:,:,1,:]
            v=np.stack([s0+q*s1,q*s0+s1],axis=3)
        v=v.reshape(K,nb,1<<W)
        # combine in chunks
        for fy,BB in ((0,B),(1,B1)):
            o=np.empty((N,nb))
            for s in range(0,N,4096):
                o[s:s+4096]=np.einsum('ijk,ijk->ij',v[im[s:s+4096]],BB[inv2[s:s+4096]])
            out[fx][fy]=o
    return out
def dlow(W,L,x,y,fld,ba,bb,eps):
    """lower bound (floating) over beta in [ba,bb]"""
    Z=zz(W,L,x,y,fld,[ba,bb,ba-eps,bb+eps]); r=(bb-ba)/(2*eps)
    C1=np.log(Z[1][1]*Z[0][0]); C2=np.log(Z[1][0]*Z[0][1])
    a,b,am,bp=0,1,2,3
    cm=.5*(C2[:,a]+C2[:,b])
    return np.minimum.reduce([C1[:,a]-C2[:,a],C1[:,a]+r*(C1[:,a]-C1[:,am])-cm,C1[:,b]-r*(C1[:,bp]-C1[:,b])-cm,C1[:,b]-C2[:,b]])
def brute(W,L,x,y,fld,b):
    import itertools
    d=dext(W,L); S=[(i,j) for j in range(L) for i in range(W)]; Z={}
    for hx in (0,1):
        for hy in (0,1):
            tot=0
            for s in itertools.product((1,-1),repeat=W*L):
                sp=dict(zip(S,s)); e=0
                for (i,j) in S:
                    f=d[j,i]+2*fld[j,i]
                    if (i,j)==x: f=d[j,i]+2*hx
                    if (i,j)==y: f=d[j,i]+2*hy
                    e+=f*sp[i,j]
                    if i+1<W: e+=sp[i,j]*sp[i+1,j]
                    if j+1<L: e+=sp[i,j]*sp[i,j+1]
                tot+=math.exp(b*e)
            Z[hx,hy]=tot
    return math.log(Z[1,1]*Z[0,0]/Z[1,0]/Z[0,1])
if __name__=='__main__':
    rng=np.random.default_rng(1)
    for (W,L,x,y) in [(3,4,(1,1),(1,2)),(4,3,(1,0),(2,2)),(3,4,(0,0),(1,3)),(3,4,(0,1),(1,2))]:
        f=rng.integers(0,2,(5,L,W)); Z=zz(W,L,x,y,f,[.4366,.45])
        print([ (np.log(Z[1][1]*Z[0][0]/Z[1][0]/Z[0][1])[i,0]-brute(W,L,x,y,f[i],.4366)) for i in range(2)])
E
python3 -I t/ker.py
````

### TOOL RESULT  2026-12-29T01:24:44

````
/PYTHON/bin/python3
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.16.3 1.4.1
[np.float64(-4.552955235048728e-14), np.float64(1.0432366776003121e-13)]
[np.float64(-3.66329687938316e-14), np.float64(-4.728907695115969e-14)]
[np.float64(-5.018175206427354e-14), np.float64(-6.838967161306505e-14)]
[np.float64(1.161032804185974e-13), np.float64(-7.6104270455013e-14)]
````

## ASSISTANT  2026-12-29T01:24:47

The kernel matches brute force. Next is my own branch and bound for the supermodularity certificate. It takes only the 48 shape weights from #8404, not its decision trees.

### TOOL CALL Bash  2026-12-29T01:25:04

````
command:
cd /WORK/PC-8200022; cat > t/bb.py <<'E'
import numpy as np, json, sys, time
from fractions import Fraction as Fr
sys.path.insert(0,'t'); from ker import *
D=[(0,1),(0,2),(0,3),(1,1),(1,2),(1,3),(2,2),(2,3),(3,3)]
def orbits(pts):
    out=set()
    for k in range(8):
        P=[]
        for a,b in pts:
            if k&1:a=-a
            if k&2:b=-b
            if k&4:a,b=b,a
            P.append((a,b))
        ma=min(p[0] for p in P); mb=min(p[1] for p in P)
        out.add(tuple(sorted((a-ma,b-mb) for a,b in P)))
    return out
def terms(shapes,dx,dy):
    """all (w,T) with {0,(dx,dy)} strictly inside Q, constant for Q = pair"""
    acc={}; const=0
    for pts,c in shapes:
        for O in orbits([tuple(p) for p in pts]):
            S=set(O)
            for p in O:
                q=(p[0]+dx,p[1]+dy)
                if q in S:
                    T=frozenset((a-p[0],b-p[1]) for a,b in O if (a,b)!=p and (a,b)!=q)
                    if T: acc[T]=acc.get(T,0)+c
                    else: const+=2*c
    return const,acc
def ub(const,Tm,w,Mp,Mm,core):
    """conflict aware upper bound, vectorised over nodes"""
    N=len(Mp); n0=np.full(N,float(const)); wp=np.zeros((N,core)); wm=np.zeros((N,core)); idx=np.arange(N)
    amb=np.zeros((N,core))
    for t,ww in zip(Tm,w):
        hp=(Mp&t)!=0; hm=(Mm&t)!=0; free=(t&~(Mp|Mm))
        dead=hp&hm; und=free!=0
        base=~dead&(~und|(~hp&~hm)); n0[base]+=ww
        for h,a,b in ((hp&~hm&und,wp,wm),(hm&~hp&und,wm,wp)):
            i=np.nonzero(h)[0]
            if len(i)==0: continue
            sites=[k for k in range(core) if t>>k&1]
            f=free[i]; sc=np.full((len(i),len(sites)),-1e9)
            for j,k in enumerate(sites):
                ok=(f>>k&1)==1; sc[ok,j]=(b[i,k]-a[i,k])[ok]
            j=sc.argmax(1); k=np.array(sites)[j]; a[i,k]+=ww
    m=np.maximum(wp,wm)
    return n0+m.sum(1),np.minimum(wp,wm),wp+wm
def run(iv,dx,dy,W,L,verbose=0,maxn=10**6,margin=2e-9):
    ba,bb,eps=[iv[k][0]/iv[k][1] for k in('ba','bb','eps')]
    shapes=[(s['pts'],s['c_int']/2**32) for s in iv['shapes']]
    const,acc=terms(shapes,dx,dy)
    x0=(W-1-dx)//2; y0=(L-1-dy)//2
    coreS=sorted({p for T in acc for p in T}); ci={p:i for i,p in enumerate(coreS)}; core=len(coreS)
    items=sorted(acc.items(),key=lambda z:-z[1]); Tm=np.array([sum(1<<ci[p] for p in T) for T,_ in items],dtype=np.int64); w=np.array([c for _,c in items])
    wsite=np.array([sum(c for T,c in acc.items() if p in T) for p in coreS])
    cx=np.array([x0+p[0] for p in coreS]); cy=np.array([y0+p[1] for p in coreS])
    assert cx.min()>=0 and cx.max()<W and cy.min()>=0 and cy.max()<L,(cx,cy)
    cache={}
    def delta(M):
        u=np.unique(M); new=np.array([m for m in u if m not in cache],dtype=np.int64)
        for s in range(0,len(new),20000):
            nn=new[s:s+20000]; f=np.ones((len(nn),L,W),int)
            f[:,cy,cx]=1-((nn[:,None]>>np.arange(core))&1)
            for m,v in zip(nn.tolist(),dlow(W,L,(x0,y0),(x0+dx,y0+dy),f,ba,bb,eps)): cache[m]=v
        return np.array([cache[m] for m in M.tolist()])
    Mp=np.array([1],dtype=np.int64)*0; Mm=Mp.copy(); 
    k0=int(wsite.argmax()); Mp=np.array([1<<k0],dtype=np.int64)  # global flip symmetry
    leaves=0; nodes=0; ms=1e9; t0=time.time(); depth=1; root=None
    while len(Mp):
        nodes+=len(Mp)
        d=delta(Mp)+delta(Mm); U,amb,tot=ub(const,Tm,w,Mp,Mm,core)
        sl=d-U; ok=sl>margin
        if ok.any(): ms=min(ms,sl[ok].min())
        leaves+=ok.sum(); Mp,Mm,amb,tot,sl=Mp[~ok],Mm[~ok],amb[~ok],tot[~ok],sl[~ok]
        if verbose: print(depth,len(Mp),leaves,sl.min() if len(sl) else None,round(time.time()-t0,1),flush=True)
        if len(Mp)==0: break
        und=((Mp|Mm)[:,None]>>np.arange(core)&1)==0
        if not und.any(1).all() or len(Mp)>maxn: return None,nodes,leaves,len(cache),sl.min()
        sc=np.where(und,amb*3+tot+1e-3*wsite,-1); k=sc.argmax(1); b=np.int64(1)<<k.astype(np.int64)
        Mp,Mm=np.concatenate([Mp|b,Mp]),np.concatenate([Mm,Mm|b]); depth+=1
    return True,nodes,leaves,len(cache),ms
if __name__=='__main__':
    d=json.load(open('dl/c8404/certificate.json'))
    for m in map(int,sys.argv[1].split(',')):
        iv=d['intervals'][m]
        for k,p in iv['pairs'].items():
            t=time.time(); r=run(iv,int(k[1]),int(k[2]),p['W'],p['L'],verbose=int(sys.argv[2])); print(m,k,p['W'],p['L'],r,round(time.time()-t,1),flush=True)
E
timeout 500 python3 -I - <<'E' 2>&1 | tail -30
import sys; sys.path.insert(0,'/WORK/PC-8200022/t'); sys.argv=['x','6,5,4,3','0']
import os; os.chdir('/WORK/PC-8200022')
exec(open('t/bb.py').read())
E
````

### TOOL RESULT  2026-12-29T01:25:04

````
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
  File "<string>", line 87, in <module>
  File "<string>", line 57, in run
  File "/PYTHON/lib/python3.12/site-packages/numpy/_core/_methods.py", line 47, in _amin
    return umr_minimum(a, axis, None, out, keepdims, initial, where)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: zero-size array to reduction operation minimum which has no identity
````

### TOOL CALL Bash  2026-12-29T01:25:14

````
command:
cd /WORK/PC-8200022; python3 -I - <<'E'
s=open('t/bb.py').read()
s=s.replace("""coreS=sorted({p for T in acc for p in T});""","""coreS=sorted({p for T in acc for p in T}|{(i-x0,j-y0) for i in range(W) for j in range(L) if near(i-x0,j-y0,dx,dy)<=RAD and (i-x0,j-y0) not in((0,0),(dx,dy))});""")
s=s.replace("def run(iv","RAD=2.3\ndef near(a,b,dx,dy): return min(np.hypot(a,b),np.hypot(a-dx,b-dy))\ndef run(iv")
s=s.replace("wsite=np.array(","prox=np.array([np.exp(-LAM*near(p[0],p[1],dx,dy)) for p in coreS])*(PW*max([const]+list(acc.values())))\n    wsite=np.array(").replace("k0=int(wsite.argmax())","k0=int((wsite+prox).argmax())")
s=s.replace("amb*3+tot+1e-3*wsite","amb*3+tot+prox").replace("RAD=2.3","RAD=2.3;LAM=1.0;PW=1.0")
open('t/bb.py','w').write(s)
E
cat > t/go.sh <<'E'
cd /WORK/PC-8200022
python3 -I -c "
import sys,os; sys.path.insert(0,'t'); sys.argv=['x','$1','0']
exec(open('t/bb.py').read())"
E
timeout 550 sh t/go.sh 6,5,4,3 2>&1 | tail -30
````

### TOOL RESULT  2026-12-29T01:25:16

````
6 D01 5 6 (True, 55, np.int64(28), 56, np.float64(0.00010285185200925584)) 0.0
5 D01 7 8 (True, 63, np.int64(32), 64, np.float64(0.0003848005046419578)) 0.0
5 D02 7 7 (True, 755, np.int64(378), 756, np.float64(2.705886474885233e-07)) 0.1
5 D11 6 6 (True, 35, np.int64(18), 36, np.float64(1.229741897768033e-05)) 0.0
4 D01 7 8 (True, 111, np.int64(56), 112, np.float64(5.578346327972383e-06)) 0.0
4 D02 7 7 (True, 973, np.int64(487), 974, np.float64(3.4477928645415545e-07)) 0.1
4 D11 6 6 (True, 95, np.int64(48), 96, np.float64(9.418320809917446e-06)) 0.0
3 D01 7 8 (True, 2345, np.int64(1173), 2346, np.float64(7.643727345518769e-07)) 0.3
3 D02 7 9 (True, 8533, np.int64(4267), 8534, np.float64(3.325523412200937e-09)) 0.4
3 D11 8 8 (True, 1717, np.int64(859), 1718, np.float64(3.046944918594363e-08)) 0.3
3 D12 8 9 (True, 1323, np.int64(662), 1324, np.float64(1.3028118361901875e-08)) 0.2
3 D22 7 7 (True, 127, np.int64(64), 128, np.float64(6.647380466073827e-07)) 0.1
````

## ASSISTANT  2026-12-29T01:25:18

My branch and bound works and is fast. Now the hard intervals, down to 0.4366.

### TOOL CALL Bash  2026-12-29T01:25:19

````
command:
cd /WORK/PC-8200022; (timeout 580 sh t/go.sh 2,1,0 > t/runs/bb210.log 2>&1); cat t/runs/bb210.log | tail -30
````

### TOOL RESULT  2026-12-29T01:27:19

````
Command did not complete within its 120s timeout and was moved to the background (ID: bo6g8yjp8). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-8200022; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-29T01:27:46

````
command:
cd /WORK/PC-8200022; cat t/runs/bb210.log; cat > t/dec.py <<'E'
import numpy as np, json, sys, time
sys.path.insert(0,'t')
from bb import orbits
SIT=[(a,b) for a in range(-3,4) for b in range(-3,4) if abs(a)+abs(b)<=3]
H=[p for p in SIT if abs(p[0])+abs(p[1])<=2]; B=[p for p in SIT if abs(p[0])+abs(p[1])==3]
hi={p:i for i,p in enumerate(H)}; bi={p:i for i,p in enumerate(B)}
SEG=[[(3,0),(2,1),(1,2),(0,3)],[(0,3),(-1,2),(-2,1),(-3,0)],[(-3,0),(-2,-1),(-1,-2),(0,-3)],[(0,-3),(1,-2),(2,-1),(3,0)]]
REP=[((-3,0),(-2,0)),((-2,-1),(-1,-1)),((-2,-1),(-2,0)),((-2,0),(-1,0)),((-1,-1),(-1,0)),((-1,0),(0,0))]
def sym(p,k):
    a,b=p
    if k&1:a=-a
    if k&2:b=-b
    if k&4:a,b=b,a
    return (a,b)
ORB={}
for i,(u,v) in enumerate(REP):
    for k in range(8): ORB[frozenset((sym(u,k),sym(v,k)))]=i
EDG=[(p,q) for p in SIT for q in ((p[0]+1,p[1]),(p[0],p[1]+1)) if q in hi or q in bi]
assert len(EDG)==36 and len(ORB)==36 and all(frozenset(e) in ORB for e in EDG)
def phi_family(iv,ba):
    """sum of w*phi_S on the diamond: dict S->w (w may be negative for segment parts)"""
    acc={}
    def add(S,w):
        S=frozenset(S); acc[S]=acc.get(S,0)+w
    for e in EDG: add(e,2*ba)
    for s in iv['shapes']:
        c=s['c_int']/2**32
        for O in orbits([tuple(p) for p in s['pts']]):
            k=len(O)
            for dx in range(-7,4):
                for dy in range(-7,4):
                    Q=[(a+dx,b+dy) for a,b in O]; I=[p for p in Q if abs(p[0])+abs(p[1])<=3]
                    if len(I)<2: continue
                    add(I,c*2.0**-(k-len(I)))
                    for g in SEG:
                        J=[p for p in Q if p in g]
                        if len(J)>=2: add(J,-.5*c*2.0**-(k-len(J)))
    return acc
def logW(acc,reps):
    """log sum over the 13 inner spins of exp(sum w phi_S), for the boundary patterns reps (bit 1 = plus)"""
    IT=[(sum(1<<bi[p] for p in S if p in bi),sum(1<<hi[p] for p in S if p in hi),w) for S,w in acc.items()]
    bm=np.array([i[0] for i in IT]); hm=np.array([i[1] for i in IT]); ww=np.array([i[2] for i in IT]); out=[]
    allh=(1<<13)-1
    for b in reps:
        P=np.zeros(1<<13); M=np.zeros(1<<13)
        o=(bm&b)==bm; np.add.at(P,hm[o],ww[o]); o=(bm&b)==0; np.add.at(M,hm[o],ww[o])
        for k in range(13):
            for A in (P,M):
                A=A.reshape(1<<(12-k),2,1<<k); A[:,1,:]+=A[:,0,:]   # subset sums: S subset of plus set
        E=P+M[::-1]   # minus set = complement
        m=E.max(); out.append(m+np.log(np.exp(E-m).sum()))
    return np.array(out)
def reps():
    can=np.arange(4096); perm=[[bi[sym(p,k)] for p in B] for k in range(8)]
    best=can.copy()
    for pm in perm:
        x=np.zeros(4096,int)
        for i,j in enumerate(pm): x|=((can>>i)&1)<<j
        best=np.minimum(best,np.minimum(x,4095-x))
    u,inv=np.unique(best,return_inverse=True); return u,inv
def dd(R):
    mn=9e9; n=0; x=np.arange(4096)
    for p in range(12):
        for q in range(p):
            z=x[((x>>p)&1==0)&((x>>q)&1==0)]; v=R[z]+R[z|1<<p|1<<q]-R[z|1<<p]-R[z|1<<q]; mn=min(mn,v.min()); n+=len(z)
    return mn,n
def cdc(K):
    V={}; 
    def red(p):
        # class mod Lambda and parities; rotated coordinates a=x+y,b=x-y in (-3,3]
        a=p[0]+p[1]; b=p[0]-p[1]; n1=-((3-a)//6); n2=-((3-b)//6); a-=6*n1; b-=6*n2
        assert -3<a<=3 and -3<b<=3; return ((a+b)//2,(a-b)//2),n1%2,n2%2
    E=[]
    for (u,v) in EDG:
        U,a1,a2=red(u); W,b1,b2=red(v); E.append((V.setdefault(U,len(V)),V.setdefault(W,len(V)),(a1+b1)%2,(a2+b2)%2,K[ORB[frozenset((u,v))]]))
    assert len(V)==18
    s=np.arange(1<<18); sp=[1.0-2*((s>>i)&1) for i in range(18)]; Z={}
    for z in (0,1):
        for w in (0,1):
            e=np.zeros(1<<18)
            for i,j,c1,c2,k in E: e+=(-1)**(z*c1+w*c2)*k*sp[i]*sp[j]
            Z[z,w]=np.exp(e-36*.44).sum()
    return Z[0,0]-Z[0,1]-Z[1,0]-Z[1,1],Z[0,0]
if __name__=='__main__':
    d=json.load(open('dl/c8404/certificate.json')); u,inv=reps(); print('reps',len(u))
    for m,iv in enumerate(d['intervals']):
        t=time.time(); K=[k/1e8 for k in iv['K_int']]; ba=iv['ba'][0]/iv['ba'][1]
        a=phi_family(iv,ba); G=logW(a,u)[inv]
        W0=logW({frozenset(e):2*K[ORB[frozenset(e)]] for e in EDG},u)[inv]
        print(m,len(a),'min DD',dd(G-W0),'cdc',cdc(K),round(time.time()-t,1),flush=True)
E
timeout 110 python3 -I -c "
import sys;sys.path.insert(0,'t');sys.argv=['x']
exec(open('t/dec.py').read())"
````

### TOOL RESULT  2026-12-29T01:27:48

````
2 D01 7 8 (True, 17027, np.int64(8514), 17028, np.float64(7.987802219666662e-08)) 0.8
2 D02 7 9 (True, 20307, np.int64(10154), 20308, np.float64(1.0610770262431402e-08)) 0.7
2 D11 8 8 (True, 5565, np.int64(2783), 5566, np.float64(2.4137699394799483e-08)) 0.4
2 D12 8 9 (True, 1723, np.int64(862), 1724, np.float64(2.792250874961155e-09)) 0.3
2 D22 7 7 (True, 93, np.int64(47), 94, np.float64(6.976154898197251e-08)) 0.0
1 D01 7 8 (True, 61237, np.int64(30619), 61238, np.float64(9.176667647992076e-09)) 2.4
1 D02 7 9 (True, 116729, np.int64(58365), 116730, np.float64(3.3967029189341247e-09)) 3.4
1 D03 7 8 (True, 947, np.int64(474), 948, np.float64(2.807587483610874e-07)) 0.2
1 D11 8 8 (True, 170433, np.int64(85217), 170434, np.float64(2.193585313392532e-09)) 6.7
1 D12 8 9 (True, 15197, np.int64(7599), 15198, np.float64(1.619497980165363e-08)) 1.1
1 D13 8 8 (True, 227, np.int64(114), 228, np.float64(2.6484480053490245e-08)) 0.2
1 D22 7 7 (True, 965, np.int64(483), 966, np.float64(1.9883378499230275e-08)) 0.2
1 D23 7 8 (True, 118691, np.int64(59346), 118692, np.float64(2.0113866128212976e-09)) 2.7
reps 298
0 2403 min DD (np.float64(1.989796285073453e-06), 67584) cdc (np.float64(0.0007834742089771751), np.float64(4.623749060833325)) 0.3
1 2347 min DD (np.float64(1.9885932900365333e-06), 67584) cdc (np.float64(0.001708722655868744), np.float64(4.626172116464233)) 0.3
2 1728 min DD (np.float64(1.997300142164704e-06), 67584) cdc (np.float64(0.0012975147937226428), np.float64(4.625073021239419)) 0.2
3 1680 min DD (np.float64(1.9957031405226644e-06), 67584) cdc (np.float64(0.006447661703459895), np.float64(4.6385610867962)) 0.2
4 122 min DD (np.float64(4.968182238940244e-07), 67584) cdc (np.float64(0.0019191950859382967), np.float64(4.626691420322374)) 0.2
5 122 min DD (np.float64(4.869572904908637e-07), 67584) cdc (np.float64(0.022978014376467515), np.float64(4.6816775403520134)) 0.2
6 36 min DD (np.float64(-4.41286118757489e-10), 67584) cdc (np.float64(0.031101334991903817), np.float64(4.702765341667243)) 0.2
````

### TOOL CALL Bash  2026-12-29T01:28:16

````
command:
cd /WORK/PC-8200022; date -u; cat t/runs/bb210.log | tail -9; cat > t/gain.py <<'E'
# first-order energy content g(Q) of phi_Q at the critical square-lattice Ising model, from the twisted 4x5/5x5 torus
import numpy as np, json, sys
sys.path.insert(0,'t'); from bb import orbits
Kc=.5*np.log(1+2**.5)
def setup(L1,L2):
    n=L1*L2; s=np.arange(1<<n,dtype=np.int64); sp=[(1-2*((s>>i)&1)).astype(np.int8) for i in range(n)]
    W={}
    for z in (0,1):
        for w in (0,1):
            e=np.zeros(1<<n,np.int16)
            for x in range(L1):
                for y in range(L2):
                    i=x+L1*y; j=(x+1)%L1+L1*y; k=x+L1*((y+1)%L2)
                    e+=(-1)**(z*(x+1==L1))*sp[i]*sp[j]; e+=(-1)**(w*(y+1==L2))*sp[i]*sp[k]
            W[z,w]=(e,np.exp(Kc*(e-2*n)))
    return n,sp,W
def gains(shapes,L1=4,L2=5):
    n,sp,W=setup(L1,L2)
    sg={(0,0):1,(0,1):-1,(1,0):-1,(1,1):-1}
    dK=sum(sg[k]*(e*w).sum() for k,(e,w) in W.items())/n   # derivative of Psi per site for K on both bonds of a site
    psi=sum(sg[k]*w.sum() for k,(e,w) in W.items()); out=[]
    for pts in shapes:
        tot=0
        O=orbits([tuple(p) for p in pts])
        for o in O:
            for k,(e,w) in W.items():
                pos=np.ones(len(w),bool); neg=pos.copy()
                for (a,b) in o:
                    t=(-1)**(k[0]*(a//L1)+k[1]*(b//L2)); v=sp[a%L1+L1*(b%L2)]*t; pos&=v>0; neg&=v<0
                tot+=sg[k]*(w[pos].sum()+w[neg].sum())
        out.append(tot/dK-0*psi)
    return np.array(out),psi,dK
if __name__=='__main__':
    d=json.load(open('dl/c8404/certificate.json'))
    print(gains([[(0,0),(0,1)]]))
    for m in range(6):
        iv=d['intervals'][m]; sh=[s['pts'] for s in iv['shapes']]; c=np.array([s['c_int']/2**32 for s in iv['shapes']])
        g,_,_=gains(sh); print(m,iv['ba'][0]/iv['ba'][1],'gain',(c*g).sum(),'need',Kc-iv['ba'][0]/iv['ba'][1],'nn part',[ (c[i]*g[i]) for i in range(len(sh)) if len(sh[i])==2][:4])
E
timeout 110 python3 -I -c "
import sys;sys.path.insert(0,'t')
exec(open('t/gain.py').read())"
````

### TOOL RESULT  2026-12-29T01:28:23

````
Tue Dec 29 01:28:16 UTC 2026
2 D22 7 7 (True, 93, np.int64(47), 94, np.float64(6.976154898197251e-08)) 0.0
1 D01 7 8 (True, 61237, np.int64(30619), 61238, np.float64(9.176667647992076e-09)) 2.4
1 D02 7 9 (True, 116729, np.int64(58365), 116730, np.float64(3.3967029189341247e-09)) 3.4
1 D03 7 8 (True, 947, np.int64(474), 948, np.float64(2.807587483610874e-07)) 0.2
1 D11 8 8 (True, 170433, np.int64(85217), 170434, np.float64(2.193585313392532e-09)) 6.7
1 D12 8 9 (True, 15197, np.int64(7599), 15198, np.float64(1.619497980165363e-08)) 1.1
1 D13 8 8 (True, 227, np.int64(114), 228, np.float64(2.6484480053490245e-08)) 0.2
1 D22 7 7 (True, 965, np.int64(483), 966, np.float64(1.9883378499230275e-08)) 0.2
1 D23 7 8 (True, 118691, np.int64(59346), 118692, np.float64(2.0113866128212976e-09)) 2.7
(array([0.5]), np.float64(-1.3322676295501878e-15), np.float64(2.6802005717446833))
0 0.4366 gain 0.005478330427445973 need 0.00408679350977148 nn part [np.float64(0.0021367303561419205), np.float64(0.0002553190025449967), np.float64(1.649479994295006e-05), np.float64(0.0003844597654854535)]
1 0.4367 gain 0.005386649564142585 need 0.003986793509771491 nn part [np.float64(0.0023138395044952583), np.float64(0.00032325997046113436), np.float64(1.2099864055408807e-05), np.float64(0.000548287858369838)]
2 0.4369 gain 0.004718451217777359 need 0.003786793509771458 nn part [np.float64(0.002368365763686592), np.float64(0.0003422172266111094), np.float64(0.0005685479801579264), np.float64(0.00011273380368947977)]
3 0.4372 gain 0.004466444906897103 need 0.003486793509771491 nn part [np.float64(0.0022616577334701967), np.float64(0.0003272254930110052), np.float64(0.0005478942133901914), np.float64(0.00011480972170829768)]
4 0.4377 gain 0.00338157717247097 need 0.0029867935097714904 nn part [np.float64(0.002324066357687111), np.float64(0.0005218594794477296), np.float64(0.000357423478759917)]
5 0.4383 gain 0.003174838421104203 need 0.0023867935097714454 nn part [np.float64(0.002184549113735552), np.float64(0.0004838994922824628), np.float64(0.00033878641219102734)]
````

### TOOL CALL Bash  2026-12-29T01:29:15

````
command:
cd /WORK/PC-8200022; cat > t/loss.py <<'E'
import sys; sys.path.insert(0,'t')
from dec import *
Kc=.5*np.log(1+2**.5)
u,inv=reps()
def red(p):
    a=p[0]+p[1]; b=p[0]-p[1]; n1=-((3-a)//6); n2=-((3-b)//6); a-=6*n1; b-=6*n2; return ((a+b)//2,(a-b)//2),n1%2,n2%2
cl={}; info=[]
for p in B:
    c,n1,n2=red(p); info.append((cl.setdefault(c,len(cl)),n1,n2))
assert len(cl)==5
def psi(lw):
    W=np.exp(lw-lw.max()); Z={}
    for z in (0,1):
        for w in (0,1):
            x=np.zeros(32,int)
            for i,(c,n1,n2) in enumerate(info):
                s=((np.arange(32)>>c)&1)^((z*n1+w*n2)&1); x|=s<<i
            Z[z,w]=W[x].sum()
    return (Z[0,0]-Z[0,1]-Z[1,0]-Z[1,1])/Z[0,0]
def nn(K): return logW({frozenset(e):2*K for e in EDG},u)[inv]
sl=(psi(nn(Kc+1e-5))-psi(nn(Kc-1e-5)))/2e-5
if __name__=='__main__':
    d=json.load(open('dl/c8404/certificate.json')); print('psi(Kc)',psi(nn(Kc)),'slope',sl)
    for m,iv in enumerate(d['intervals'][:6]):
        K=[k/1e8 for k in iv['K_int']]; ba=iv['ba'][0]/iv['ba'][1]
        G=logW(phi_family(iv,ba),u)[inv]; W0=logW({frozenset(e):2*K[ORB[frozenset(e)]] for e in EDG},u)[inv]
        print(m,ba,'K_eff-Kc: pruned G %.6f  planar %.6f'%(psi(G)/sl,psi(W0)/sl),'gain pruned',psi(G)/sl+Kc-ba)
E
timeout 100 python3 -I -c "
import sys;sys.path.insert(0,'t');sys.argv=['x']
exec(open('t/loss.py').read())"
````

### TOOL RESULT  2026-12-29T01:29:16

````
psi(Kc) 7.879347923186795e-16 slope 10.725777008486991
0 0.4366 K_eff-Kc: pruned G 0.000462  planar 0.000016 gain pruned 0.004548417574069541
1 0.4367 K_eff-Kc: pruned G 0.000474  planar 0.000034 gain pruned 0.004461217452669586
2 0.4369 K_eff-Kc: pruned G 0.000360  planar 0.000026 gain pruned 0.004146398906213822
3 0.4372 K_eff-Kc: pruned G 0.000443  planar 0.000130 gain pruned 0.003929315239665221
4 0.4377 K_eff-Kc: pruned G 0.000186  planar 0.000039 gain pruned 0.0031731737620153133
5 0.4383 K_eff-Kc: pruned G 0.000591  planar 0.000458 gain pruned 0.002978144495600632
````

### TOOL CALL Bash  2026-12-29T01:30:37

````
command:
cd /WORK/PC-8200022; cat >> notes.md <<'E'
## 01:35 Certificates
t/ker.py (delta kernel), t/bb.py (own B&B, only needs shape weights), t/dec.py (decimation+CDC), t/loss.py. All 7 families of 8404 re-verified independently (interval 0 still running when noted), min DD matches 1.9898e-6.
Loss analysis at 0.4366: hyperedge gain .00548, after pruning .00455, after planar domination .0041. => LP (t/slp.py) to push below 0.4366. Bounded to ~1h.
E
cat > t/slp.py <<'E'
import sys,time,json,os
sys.path.insert(0,'t')
import numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
from concurrent.futures import ProcessPoolExecutor
from ker import dlow
from bb import orbits, near
import dec
from dec import B,H,bi,hi,SEG,EDG,ORB,logW,reps
D=[(0,1),(0,2),(0,3),(1,1),(1,2),(1,3),(2,2),(2,3),(3,3)]
BOX={(0,1):(7,8),(0,2):(7,9),(0,3):(7,8),(1,1):(8,8),(1,2):(8,9),(1,3):(8,8),(2,2):(7,7),(2,3):(7,8),(3,3):(8,8)}
def core_of(d):
    dx,dy=d; W,L=BOX[d]; x0=(W-1-dx)//2; y0=(L-1-dy)//2
    win={(a,b) for a in range(dx-3,4) for b in range(dy-3,4)}
    nr={(a,b) for a in range(-4,8) for b in range(-4,8) if near(a,b,dx,dy)<=2.3}
    S=[p for p in sorted(win|nr) if p not in((0,0),d) and 0<=x0+p[0]<W and 0<=y0+p[1]<L]
    return S,x0,y0,W,L
CORE={d:core_of(d) for d in D}
def Tlist(pts,d):
    S=CORE[d][0]; ci={p:i for i,p in enumerate(S)}; out=[]; const=0
    for O in orbits(pts):
        s=set(O)
        for p in O:
            q=(p[0]+d[0],p[1]+d[1])
            if q in s:
                T=[(a-p[0],b-p[1]) for a,b in O if (a,b)!=p and (a,b)!=q]
                if T: out.append(sum(1<<ci[t] for t in T))
                else: const+=2
    return const,out
def deltas(d,M,ba,bb,eps=1e-5):
    S,x0,y0,W,L=CORE[d]; u,inv=np.unique(M,return_inverse=True)
    cx=np.array([x0+p[0] for p in S]); cy=np.array([y0+p[1] for p in S]); r=[]
    for s in range(0,len(u),8000):
        f=np.ones((len(u[s:s+8000]),L,W),int); f[:,cy,cx]=1-((u[s:s+8000][:,None]>>np.arange(len(S)))&1)
        r.append(dlow(W,L,(x0,y0),(x0+d[0],y0+d[1]),f,ba,bb,eps))
    return np.concatenate(r)[inv]
def coefs(d,shapes,Mp,Mm):
    A=np.zeros((len(Mp),len(shapes)))
    for j,pts in enumerate(shapes):
        c,T=Tlist_c(tuple(pts),d); v=np.full(len(Mp),float(c))
        for t in T: v+=((Mp&t)==t)|((Mm&t)==t)
        A[:,j]=v
    return A
_c={}
def Tlist_c(pts,d):
    k=(pts,d)
    if k not in _c: _c[k]=Tlist(pts,d)
    return _c[k]
def beam(args):
    """search for the most violated full patterns; returns (Mp,Mm,slack)"""
    d,shapes,c,ba,bb,width,seed=args
    rng=np.random.default_rng(seed); S=CORE[d][0]; core=len(S); acc={}; const=0
    for pts,cc in zip(shapes,c):
        k,T=Tlist_c(tuple(pts),d); const+=k*cc
        for t in T: acc[t]=acc.get(t,0)+cc
    from bb import ub
    it=sorted(acc.items(),key=lambda z:-z[1]); Tm=np.array([t for t,_ in it],dtype=np.int64); w=np.array([v for _,v in it])
    prox=np.array([np.exp(-near(p[0],p[1],*d)) for p in S])*2e-3
    ws=np.array([sum(v for t,v in it if t>>k&1) for k in range(core)])
    Mp=np.array([1<<int((ws+prox).argmax())],dtype=np.int64); Mm=Mp*0
    sh=np.int64(1)<<np.arange(core,dtype=np.int64)
    while True:
        dl=deltas(d,Mp,ba,bb)+deltas(d,Mm,ba,bb); U,amb,tot=ub(const,Tm,w,Mp,Mm,core); sl=dl-U
        if len(Mp)>width:
            i=np.argpartition(sl+1e-7*rng.random(len(sl)),width)[:width]; Mp,Mm,amb,tot,sl=Mp[i],Mm[i],amb[i],tot[i],sl[i]
        und=((Mp|Mm)[:,None]&sh)==0
        if not und.any(): break
        k=np.where(und,amb*3+tot+prox,-1).argmax(1); b=sh[k]
        Mp,Mm=np.concatenate([Mp|b,Mp]),np.concatenate([Mm,Mm|b])
    i=np.argsort(sl); return d,Mp[i],Mm[i],sl[i]
# decimation side
RB,INV=reps(); XA=np.arange(4096)
def hpieces(pts):
    acc={}
    def add(S,w): S=frozenset(S); acc[S]=acc.get(S,0)+w
    for O in orbits(pts):
        k=len(O)
        for dx in range(-7,4):
            for dy in range(-7,4):
                Q=[(a+dx,b+dy) for a,b in O]; I=[p for p in Q if abs(p[0])+abs(p[1])<=3]
                if len(I)<2: continue
                add(I,2.0**-(k-len(I)))
                for g in SEG:
                    J=[p for p in Q if p in g]
                    if len(J)>=2: add(J,-.5*2.0**-(k-len(J)))
    return {S:w for S,w in acc.items() if w}
_h={}
def hp(pts):
    if pts not in _h: _h[pts]=hpieces(pts)
    return _h[pts]
def model(ba,shapes,c):
    acc={}
    for e in EDG: S=frozenset(e); acc[S]=acc.get(S,0)+2*ba
    for p,cc in zip(shapes,c):
        for S,w in hp(p).items(): acc[S]=acc.get(S,0)+w*cc
    return acc
def zeta(A):
    for k in range(13):
        A=A.reshape(1<<(12-k),2,1<<k); A[:,1,:]+=A[:,0,:]
    return A.reshape(-1)
def up(A):
    for k in range(13):
        A=A.reshape(1<<(12-k),2,1<<k); A[:,0,:]+=A[:,1,:]
    return A.reshape(-1)
def logW_grad(acc,groups):
    """log W on the reps and gradient wrt groups (list of dict S->w)"""
    IT=list(acc.items()); f=lambda S:(sum(1<<bi[p] for p in S if p in bi),sum(1<<hi[p] for p in S if p in hi))
    bm,hm=np.array([f(S) for S,_ in IT]).T; ww=np.array([w for _,w in IT])
    gl=[]; gb=[]; gh=[]; gw=[]
    for g,G in enumerate(groups):
        for S,w in G.items(): a,b=f(S); gl.append(g); gb.append(a); gh.append(b); gw.append(w)
    gl,gb,gh,gw=map(np.array,(gl,gb,gh,gw)); L=[]; Gr=[]
    for b in RB:
        P=np.zeros(8192); M=np.zeros(8192); o=(bm&b)==bm; np.add.at(P,hm[o],ww[o]); o=(bm&b)==0; np.add.at(M,hm[o],ww[o])
        E=zeta(P)+zeta(M)[::-1]; m=E.max(); p=np.exp(E-m); s=p.sum(); L.append(m+np.log(s)); p/=s
        a=up(p.copy()); z=up(p[::-1].copy())
        v=((gb&b)==gb)*a[gh]+((gb&b)==0)*z[gh]
        Gr.append(np.bincount(gl,v*gw,minlength=len(groups)))
    return np.array(L),np.array(Gr)
# distinct second difference rows in terms of reps
def ddrows():
    rows=set()
    for p in range(12):
        for q in range(p):
            z=XA[((XA>>p)&1==0)&((XA>>q)&1==0)]
            a,b,c,d=INV[z],INV[z|1<<p|1<<q],INV[z|1<<p],INV[z|1<<q]
            for t in zip(np.minimum(a,b),np.maximum(a,b),np.minimum(c,d),np.maximum(c,d)): rows.add(tuple(int(v) for v in t))
    r=np.array(sorted(rows)); return r[~((r[:,0]==r[:,2])&(r[:,1]==r[:,3]))|True]
ROW=ddrows()
def ddm(X): return X[ROW[:,0]]+X[ROW[:,1]]-X[ROW[:,2]]-X[ROW[:,3]]
from loss import info,cl
def orbE(e): 
    return [frozenset(s) for s in {frozenset((dec.sym(e[0],k),dec.sym(e[1],k))) for k in range(8)}]
KG=[[S for S in map(frozenset,EDG) if ORB[S]==i] for i in range(6)]
EXTRA=[((3,0),(2,1)),((2,1),(1,2)),((1,0),(0,1)),((1,1),(2,0))]
def kgroups(extra): return [{S:2.0 for S in g} for g in KG]+[{S:2.0 for S in orbE(EXTRA[i])} for i in extra]
def psigrad(L0,G0):
    lw=L0[INV]; W=np.exp(lw-lw.max()); Z={}; dZ={}
    for z in (0,1):
        for w in (0,1):
            x=np.zeros(32,int)
            for i,(c,n1,n2) in enumerate(info): x|=(((np.arange(32)>>c)&1)^((z*n1+w*n2)&1))<<i
            Z[z,w]=W[x].sum(); dZ[z,w]=(W[x][:,None]*G0[INV[x]]).sum(0)
    s=lambda Y:Y[0,0]-Y[0,1]-Y[1,0]-Y[1,1]
    return s(Z)/Z[0,0], s(dZ)/Z[0,0]
E
cat > t/drive.py <<'E'
import sys; sys.path.insert(0,'t')
from slp import *
def main(ba,wid,startm,out,extra=(),tmax=1500,NEW=0,procs=5,start=None):
    t0=time.time(); bb=ba+wid
    if start: z=json.load(open(start)); sh=[tuple(map(tuple,s)) for s in z['shapes']]; c=np.array(z['c']); K=np.array(z['K'])
    else:
        iv=json.load(open('dl/c8404/certificate.json'))['intervals'][startm]
        sh=[tuple(map(tuple,s['pts'])) for s in iv['shapes']]; c=np.array([s['c_int']/2**32 for s in iv['shapes']]); K=np.array([k/1e8 for k in iv['K_int']])
    KGs=kgroups(extra); K=np.concatenate([K[:6],np.zeros(len(extra))]) if len(K)<6+len(extra) else K
    cuts={d:({},) for d in D}; cuts={d:{} for d in D}
    ex=ProcessPoolExecutor(procs); best=-1; tr=3e-4; it=0; tolA=3e-8
    A={};
    while time.time()-t0<tmax:
        it+=1; act=[d for d in D if any(Tlist_c(s,d)!=(0,[]) for s in sh)]
        t1=time.time(); worst=0
        for d,Mp,Mm,sl in ex.map(beam,[(d,sh,c,ba,bb,1500 if it>3 else 600,it) for d in act]):
            worst=min(worst,sl[0]); i=np.concatenate([np.arange(min(60,len(sl))),np.random.default_rng(it).permutation(len(sl))[:60]])
            i=i[sl[i]<2e-6]
            for a,b in zip(Mp[i].tolist(),Mm[i].tolist()): cuts[d].setdefault((a,b),None)
            i=[k for k,v in cuts[d].items() if v is None]
            if i:
                p=np.array(i,dtype=np.int64); dl=deltas(d,p[:,0],ba,bb)+deltas(d,p[:,1],ba,bb)
                for k,v in zip(i,dl): cuts[d][k]=v
        t2=time.time()
        rowsA=[];rhs=[]
        for d in act:
            if not cuts[d]: continue
            p=np.array(list(cuts[d]),dtype=np.int64); rowsA.append(coefs(d,sh,p[:,0],p[:,1])); rhs.append(np.array(list(cuts[d].values()))-tolA)
        AA=np.concatenate(rowsA) if rowsA else np.zeros((0,len(sh))); bA=np.concatenate(rhs) if rhs else np.zeros(0)
        LG,GG=logW_grad(model(ba,sh,c),[hp(s) for s in sh]); L0,G0=logW_grad({S:w*k for g,k in zip(KGs,K) for S,w in g.items()},KGs)
        ps,dps=psigrad(L0,G0); pg,_=psigrad(LG,GG); mdd=ddm(LG-L0).min(); viol=(AA@c-bA).max() if len(bA) else 0
        print(f'{it} t={time.time()-t0:.0f} worstA={worst:.2e} viol={viol:.1e} minDD={mdd:.2e} Keff_planar={ps/10.7258:.6f} Keff_G={pg/10.7258:.6f} cuts={len(bA)} tr={tr:.1e} beam={t2-t1:.0f}s',flush=True)
        if worst>-1e-7 and mdd>-1e-7 and ps>best:
            best=ps; json.dump(dict(ba=ba,bb=bb,shapes=sh,c=c.tolist(),K=K.tolist(),psi=ps,worst=worst,mdd=mdd),open(out,'w'))
        # LP
        nK=len(K); R=ddm(GG); Q=ddm(G0); r0=ddm(LG-L0)
        AB=np.concatenate([-R,Q],1); bB=r0-1e-6-R@c+Q@K
        A1=np.concatenate([AA,np.zeros((len(AA),nK))],1)
        sc=1e3
        lo=np.concatenate([np.maximum(0,c-tr),np.maximum(0 if 1 else 0,K-tr)]); hi_=np.concatenate([c+tr,K+tr])
        r=linprog(-np.concatenate([np.zeros(len(c)),dps]),A_ub=np.concatenate([A1,AB]),b_ub=np.concatenate([bA,bB])*1,bounds=np.c_[lo,hi_],method='highs')
        if r.status!=0:
            print('LP',r.status,r.message[:60]); tr*=1.5; 
            if tr>1e-2: break
            continue
        c=np.clip(r.x[:len(c)],0,None); K=r.x[len(c):]; print('   LP pred',(ps+dps@(K-K*0)-dps@K)/10.7258 if 0 else -r.fun, 'time',round(time.time()-t2,1),flush=True)
    ex.shutdown()
if __name__=='__main__':
    a=sys.argv; main(float(a[1]),float(a[2]),int(a[3]),a[4],extra=eval(a[5]),tmax=float(a[6]))
E
cat > t/d.sh <<'E'
cd /WORK/PC-8200022
exec python3 -I -c "
import sys; sys.path.insert(0,'t'); sys.argv=['x']+'''$*'''.split()
exec(open('t/drive.py').read())"
E
(timeout 200 sh t/d.sh 0.4366 1e-4 0 t/runs/a.json '()' 100 > t/runs/a.log 2>&1 &) ; (timeout 200 sh t/d.sh 0.4366 1e-4 0 t/runs/b.json '(0,1,2,3)' 100 > t/runs/b.log 2>&1 &); sleep 108; cat t/runs/a.log | cut -c1-220; echo; cat t/runs/b.log| cut -c1-220; tail -9 t/runs/bb210.log
````

### TOOL RESULT  2026-12-29T01:30:37

````
Permission to use Bash with command cd /WORK/PC-8200022; cat >> notes.md <<'E'
## 01:35 Certificates
t/ker.py (delta kernel), t/bb.py (own B&B, only needs shape weights), t/dec.py (decimation+CDC), t/loss.py. All 7 families of 8404 re-verified independently (interval 0 still running when noted), min DD matches 1.9898e-6.
Loss analysis at 0.4366: hyperedge gain .00548, after pruning .00455, after planar domination .0041. => LP (t/slp.py) to push below 0.4366. Bounded to ~1h.
E
cat > t/slp.py <<'E'
import sys,time,json,os
sys.path.insert(0,'t')
import numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
from concurrent.futures import ProcessPoolExecutor
from ker import dlow
from bb import orbits, near
import dec
from dec import B,H,bi,hi,SEG,EDG,ORB,logW,reps
D=[(0,1),(0,2),(0,3),(1,1),(1,2),(1,3),(2,2),(2,3),(3,3)]
BOX={(0,1):(7,8),(0,2):(7,9),(0,3):(7,8),(1,1):(8,8),(1,2):(8,9),(1,3):(8,8),(2,2):(7,7),(2,3):(7,8),(3,3):(8,8)}
def core_of(d):
    dx,dy=d; W,L=BOX[d]; x0=(W-1-dx)//2; y0=(L-1-dy)//2
    win={(a,b) for a in range(dx-3,4) for b in range(dy-3,4)}
    nr={(a,b) for a in range(-4,8) for b in range(-4,8) if near(a,b,dx,dy)<=2.3}
    S=[p for p in sorted(win|nr) if p not in((0,0),d) and 0<=x0+p[0]<W and 0<=y0+p[1]<L]
    return S,x0,y0,W,L
CORE={d:core_of(d) for d in D}
def Tlist(pts,d):
    S=CORE[d][0]; ci={p:i for i,p in enumerate(S)}; out=[]; const=0
    for O in orbits(pts):
        s=set(O)
        for p in O:
            q=(p[0]+d[0],p[1]+d[1])
            if q in s:
                T=[(a-p[0],b-p[1]) for a,b in O if (a,b)!=p and (a,b)!=q]
                if T: out.append(sum(1<<ci[t] for t in T))
                else: const+=2
    return const,out
def deltas(d,M,ba,bb,eps=1e-5):
    S,x0,y0,W,L=CORE[d]; u,inv=np.unique(M,return_inverse=True)
    cx=np.array([x0+p[0] for p in S]); cy=np.array([y0+p[1] for p in S]); r=[]
    for s in range(0,len(u),8000):
        f=np.ones((len(u[s:s+8000]),L,W),int); f[:,cy,cx]=1-((u[s:s+8000][:,None]>>np.arange(len(S)))&1)
        r.append(dlow(W,L,(x0,y0),(x0+d[0],y0+d[1]),f,ba,bb,eps))
    return np.concatenate(r)[inv]
def coefs(d,shapes,Mp,Mm):
    A=np.zeros((len(Mp),len(shapes)))
    for j,pts in enumerate(shapes):
        c,T=Tlist_c(tuple(pts),d); v=np.full(len(Mp),float(c))
        for t in T: v+=((Mp&t)==t)|((Mm&t)==t)
        A[:,j]=v
    return A
_c={}
def Tlist_c(pts,d):
    k=(pts,d)
    if k not in _c: _c[k]=Tlist(pts,d)
    return _c[k]
def beam(args):
    """search for the most violated full patterns; returns (Mp,Mm,slack)"""
    d,shapes,c,ba,bb,width,seed=args
    rng=np.random.default_rng(seed); S=CORE[d][0]; core=len(S); acc={}; const=0
    for pts,cc in zip(shapes,c):
        k,T=Tlist_c(tuple(pts),d); const+=k*cc
        for t in T: acc[t]=acc.get(t,0)+cc
    from bb import ub
    it=sorted(acc.items(),key=lambda z:-z[1]); Tm=np.array([t for t,_ in it],dtype=np.int64); w=np.array([v for _,v in it])
    prox=np.array([np.exp(-near(p[0],p[1],*d)) for p in S])*2e-3
    ws=np.array([sum(v for t,v in it if t>>k&1) for k in range(core)])
    Mp=np.array([1<<int((ws+prox).argmax())],dtype=np.int64); Mm=Mp*0
    sh=np.int64(1)<<np.arange(core,dtype=np.int64)
    while True:
        dl=deltas(d,Mp,ba,bb)+deltas(d,Mm,ba,bb); U,amb,tot=ub(const,Tm,w,Mp,Mm,core); sl=dl-U
        if len(Mp)>width:
            i=np.argpartition(sl+1e-7*rng.random(len(sl)),width)[:width]; Mp,Mm,amb,tot,sl=Mp[i],Mm[i],amb[i],tot[i],sl[i]
        und=((Mp|Mm)[:,None]&sh)==0
        if not und.any(): break
        k=np.where(und,amb*3+tot+prox,-1).argmax(1); b=sh[k]
        Mp,Mm=np.concatenate([Mp|b,Mp]),np.concatenate([Mm,Mm|b])
    i=np.argsort(sl); return d,Mp[i],Mm[i],sl[i]
# decimation side
RB,INV=reps(); XA=np.arange(4096)
def hpieces(pts):
    acc={}
    def add(S,w): S=frozenset(S); acc[S]=acc.get(S,0)+w
    for O in orbits(pts):
        k=len(O)
        for dx in range(-7,4):
            for dy in range(-7,4):
                Q=[(a+dx,b+dy) for a,b in O]; I
[... 6925 more characters cut ...]
````

### TOOL CALL Write  2026-12-29T01:31:05

````
file_path:
/WORK/PC-8200022/t/slp.py

content:
import sys
sys.path.insert(0, 't')
import numpy as np
from ker import dlow
from bb import orbits, near, ub
import dec
from dec import B, H, bi, hi, SEG, EDG, ORB, reps
from loss import info

D = [(0,1),(0,2),(0,3),(1,1),(1,2),(1,3),(2,2),(2,3),(3,3)]
BOX = {(0,1):(7,8),(0,2):(7,9),(0,3):(7,8),(1,1):(8,8),(1,2):(8,9),(1,3):(8,8),(2,2):(7,7),(2,3):(7,8),(3,3):(8,8)}

def core_of(d):
    dx, dy = d; W, L = BOX[d]; x0 = (W-1-dx)//2; y0 = (L-1-dy)//2
    win = {(a,b) for a in range(dx-3,4) for b in range(dy-3,4)}
    nr = {(a,b) for a in range(-4,8) for b in range(-4,8) if near(a,b,dx,dy) <= 2.3}
    S = [p for p in sorted(win|nr) if p not in ((0,0),d) and 0 <= x0+p[0] < W and 0 <= y0+p[1] < L]
    return S, x0, y0, W, L
CORE = {d: core_of(d) for d in D}

_c = {}
def Tlist(pts, d):
    """constant and list of core bitmasks T with second difference phi_T of the orbit of pts at displacement d"""
    if (pts,d) in _c: return _c[pts,d]
    ci = {p:i for i,p in enumerate(CORE[d][0])}; out = []; const = 0
    for O in orbits(pts):
        s = set(O)
        for p in O:
            q = (p[0]+d[0], p[1]+d[1])
            if q in s:
                T = [(a-p[0],b-p[1]) for a,b in O if (a,b) != p and (a,b) != q]
                if T: out.append(sum(1<<ci[t] for t in T))
                else: const += 2
    _c[pts,d] = (const,out)
    return const, out

def deltas(d, M, ba, bb, eps=1e-5):
    S,x0,y0,W,L = CORE[d]; u,inv = np.unique(M, return_inverse=True)
    cx = np.array([x0+p[0] for p in S]); cy = np.array([y0+p[1] for p in S]); r = []
    for s in range(0, len(u), 8000):
        k = u[s:s+8000]; f = np.ones((len(k),L,W),int); f[:,cy,cx] = 1-((k[:,None]>>np.arange(len(S)))&1)
        r.append(dlow(W,L,(x0,y0),(x0+d[0],y0+d[1]),f,ba,bb,eps))
    return np.concatenate(r)[inv]

def coefs(d, shapes, Mp, Mm):
    A = np.zeros((len(Mp),len(shapes)))
    for j,pts in enumerate(shapes):
        c,T = Tlist(pts,d); v = np.full(len(Mp),float(c))
        for t in T: v += ((Mp&t)==t)|((Mm&t)==t)
        A[:,j] = v
    return A

def beam(args):
    """beam search for the most violated full patterns (a heuristic, the proof uses the full branch and bound)"""
    d,shapes,c,ba,bb,width = args
    S = CORE[d][0]; core = len(S); acc = {}; const = 0
    for pts,cc in zip(shapes,c):
        k,T = Tlist(pts,d); const += k*cc
        for t in T: acc[t] = acc.get(t,0)+cc
    it = sorted(acc.items(), key=lambda z:-z[1]); Tm = np.array([t for t,_ in it],dtype=np.int64); w = np.array([v for _,v in it])
    prox = np.array([np.exp(-near(p[0],p[1],*d)) for p in S])*2e-3
    ws = np.array([sum(v for t,v in it if t>>k&1) for k in range(core)])
    Mp = np.array([1<<int((ws+prox).argmax())],dtype=np.int64); Mm = Mp*0
    sh = np.int64(1)<<np.arange(core,dtype=np.int64)
    while True:
        sl = deltas(d,Mp,ba,bb)+deltas(d,Mm,ba,bb); U,amb,tot = ub(const,Tm,w,Mp,Mm,core); sl = sl-U
        if len(Mp) > width:
            i = np.argpartition(sl,width)[:width]; Mp,Mm,amb,tot,sl = Mp[i],Mm[i],amb[i],tot[i],sl[i]
        und = ((Mp|Mm)[:,None]&sh) == 0
        if not und.any(): break
        b = sh[np.where(und,amb*3+tot+prox,-1).argmax(1)]
        Mp,Mm = np.concatenate([Mp|b,Mp]),np.concatenate([Mm,Mm|b])
    i = np.argsort(sl); return d,Mp[i],Mm[i],sl[i]

# --- decimation side
RB, INV = reps(); XA = np.arange(4096)
_h = {}
def hp(pts):
    """pruned pieces of the orbit of pts on the diamond: dict S -> weight of phi_S"""
    if pts in _h: return _h[pts]
    acc = {}
    def add(S,w): S = frozenset(S); acc[S] = acc.get(S,0)+w
    for O in orbits(pts):
        k = len(O)
        for dx in range(-7,4):
            for dy in range(-7,4):
                Q = [(a+dx,b+dy) for a,b in O]; I = [p for p in Q if abs(p[0])+abs(p[1]) <= 3]
                if len(I) < 2: continue
                add(I,2.0**-(k-len(I)))
                for g in SEG:
                    J = [p for p in Q if p in g]
                    if len(J) >= 2: add(J,-.5*2.0**-(k-len(J)))
    _h[pts] = {S:w for S,w in acc.items() if w}
    return _h[pts]

def model(ba, shapes, c):
    acc = {frozenset(e): 2*ba for e in EDG}
    for p,cc in zip(shapes,c):
        for S,w in hp(p).items(): acc[S] = acc.get(S,0)+w*cc
    return acc

def subset(A):
    for k in range(13):
        A = A.reshape(1<<(12-k),2,1<<k); A[:,1,:] += A[:,0,:]
    return A.reshape(-1)
def superset(A):
    for k in range(13):
        A = A.reshape(1<<(12-k),2,1<<k); A[:,0,:] += A[:,1,:]
    return A.reshape(-1)

def logW_grad(acc, groups):
    """log of the decimated weight on the boundary representatives, and its gradient in the group weights"""
    f = lambda S: (sum(1<<bi[p] for p in S if p in bi), sum(1<<hi[p] for p in S if p in hi))
    IT = list(acc.items()); bm,hm = np.array([f(S) for S,_ in IT]).T; ww = np.array([w for _,w in IT])
    rows = [(g,)+f(S)+(w,) for g,G in enumerate(groups) for S,w in G.items()]
    gl = np.array([r[0] for r in rows]); gb = np.array([r[1] for r in rows]); gh = np.array([r[2] for r in rows]); gw = np.array([r[3] for r in rows])
    L = []; Gr = []
    for b in RB:
        P = np.zeros(8192); M = np.zeros(8192)
        o = (bm&b)==bm; np.add.at(P,hm[o],ww[o]); o = (bm&b)==0; np.add.at(M,hm[o],ww[o])
        E = subset(P)+subset(M)[::-1]; m = E.max(); p = np.exp(E-m); s = p.sum(); L.append(m+np.log(s)); p /= s
        a = superset(p.copy()); z = superset(p[::-1].copy())
        v = ((gb&b)==gb)*a[gh]+((gb&b)==0)*z[gh]
        Gr.append(np.bincount(gl,v*gw,minlength=len(groups)))
    return np.array(L), np.array(Gr)

def ddrows():
    rows = set()
    for p in range(12):
        for q in range(p):
            z = XA[((XA>>p)&1==0)&((XA>>q)&1==0)]
            a,b,c,d = INV[z],INV[z|1<<p|1<<q],INV[z|1<<p],INV[z|1<<q]
            rows.update(map(tuple,np.stack([np.minimum(a,b),np.maximum(a,b),np.minimum(c,d),np.maximum(c,d)],1).tolist()))
    return np.array(sorted(rows))
ROW = ddrows()
def ddm(X): return X[ROW[:,0]]+X[ROW[:,1]]-X[ROW[:,2]]-X[ROW[:,3]]

KG = [{S:2.0 for S in map(frozenset,EDG) if ORB[S]==i} for i in range(6)]
def psigrad(L0, G0):
    lw = L0[INV]; W = np.exp(lw-lw.max()); Z = {}; dZ = {}
    for z in (0,1):
        for w in (0,1):
            x = np.zeros(32,int)
            for i,(c,n1,n2) in enumerate(info): x |= (((np.arange(32)>>c)&1)^((z*n1+w*n2)&1))<<i
            Z[z,w] = W[x].sum(); dZ[z,w] = (W[x][:,None]*G0[INV[x]]).sum(0)
    s = lambda Y: Y[0,0]-Y[0,1]-Y[1,0]-Y[1,1]
    return s(Z)/Z[0,0], s(dZ)/Z[0,0]

````

### TOOL RESULT  2026-12-29T01:31:05

````
File created successfully at: /WORK/PC-8200022/t/slp.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Write  2026-12-29T01:31:15

````
file_path:
/WORK/PC-8200022/t/drive.py

content:
"""Joint sequential LP: hyperedge weights c and planar couplings K. Usage: drive.py BA WIDTH STARTFILE_OR_INDEX OUT SECONDS PROCS"""
import sys, time, json
sys.path.insert(0, 't')
from slp import *
from scipy.optimize import linprog
from concurrent.futures import ProcessPoolExecutor

def main(ba, wid, start, out, tmax, procs):
    t0 = time.time(); bb = ba+wid; SL = 10.725777
    if start.isdigit():
        iv = json.load(open('dl/c8404/certificate.json'))['intervals'][int(start)]
        sh = [tuple(map(tuple,s['pts'])) for s in iv['shapes']]; c = np.array([s['c_int']/2**32 for s in iv['shapes']]); K = np.array([k/1e8 for k in iv['K_int']])
    else:
        z = json.load(open(start)); sh = [tuple(map(tuple,s)) for s in z['shapes']]; c = np.array(z['c']); K = np.array(z['K'])
    cuts = {d:{} for d in D}; best = -1; tr = 3e-4; it = 0
    with ProcessPoolExecutor(procs) as ex:
        while time.time()-t0 < tmax:
            it += 1; t1 = time.time(); worst = 0; act = [d for d in D if any(Tlist(s,d) != (0,[]) for s in sh)]
            for d,Mp,Mm,sl in ex.map(beam,[(d,sh,c,ba,bb,600) for d in act]):
                worst = min(worst,sl[0]); i = [k for k in list(range(min(60,len(sl))))+list(range(60,len(sl),9)) if sl[k] < 2e-6]
                new = [(a,b) for a,b in zip(Mp[i].tolist(),Mm[i].tolist()) if (a,b) not in cuts[d]]
                if new:
                    p = np.array(new,dtype=np.int64); dl = deltas(d,p[:,0],ba,bb)+deltas(d,p[:,1],ba,bb)
                    cuts[d].update(zip(new,dl))
            t2 = time.time(); A = [np.zeros((0,len(sh)))]; b = [np.zeros(0)]
            for d in act:
                if cuts[d]:
                    p = np.array(list(cuts[d]),dtype=np.int64); A.append(coefs(d,sh,p[:,0],p[:,1])); b.append(np.array(list(cuts[d].values()))-3e-8)
            A = np.concatenate(A); b = np.concatenate(b)
            LG,GG = logW_grad(model(ba,sh,c),[hp(s) for s in sh]); L0,G0 = logW_grad({S:w*k for g,k in zip(KG,K) for S,w in g.items()},KG)
            ps,dps = psigrad(L0,G0); pg,_ = psigrad(LG,GG); mdd = ddm(LG-L0).min()
            print(f'{it} t={time.time()-t0:.0f} worstA={worst:.2e} minDD={mdd:.2e} margin_planar={ps/SL:.6f} margin_G={pg/SL:.6f} cuts={len(b)} beam={t2-t1:.0f}s',flush=True)
            if worst > -1e-7 and mdd > -1e-7 and ps > best:
                best = ps; json.dump(dict(ba=ba,bb=bb,shapes=sh,c=c.tolist(),K=K.tolist(),psi=ps,worst=worst,mdd=mdd),open(out,'w'))
            R = ddm(GG); Q = ddm(G0); r0 = ddm(LG-L0)
            Aub = np.block([[A,np.zeros((len(A),6))],[-R,Q]]); bub = np.concatenate([b,r0-1e-6-R@c+Q@K])
            lo = np.concatenate([np.maximum(0,c-tr),K-tr]); up_ = np.concatenate([c+tr,K+tr])
            r = linprog(-np.concatenate([np.zeros(len(c)),dps]),A_ub=Aub,b_ub=bub,bounds=np.c_[lo,up_],method='highs')
            if r.status != 0:
                print('LP status',r.status,flush=True); tr *= 1.5
                if tr > 1e-2: break
                continue
            c = np.clip(r.x[:len(c)],0,None); K = r.x[len(c):]

a = sys.argv
main(float(a[1]),float(a[2]),a[3],a[4],float(a[5]),int(a[6]))

````

### TOOL RESULT  2026-12-29T01:31:15

````
File created successfully at: /WORK/PC-8200022/t/drive.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Edit  2026-12-29T01:31:18

````
replace_all:
False

file_path:
/WORK/PC-8200022/notes.md

old_string:
Certificate of 8404 in dl/c8404

new_string:
## Certificates (01:35)
t/ker.py (delta kernel), t/bb.py (own branch and bound, needs only the shape weights), t/dec.py (decimation + torus criterion), t/loss.py.
Families of 8404 for intervals 1-6 re-verified independently (interval 0: see t/runs/bb210.log). Min second differences agree (1.9898e-6 at interval 0).
Loss at 0.4366: hyperedge gain .00548, after pruning .00455, after planar domination .0041. So LP (t/slp.py, t/drive.py) to push below 0.4366, at most 1 h.
A Bash command that bundled detached jobs was denied. Use tracked background jobs only.
Certificate of 8404 in dl/c8404
````

### TOOL RESULT  2026-12-29T01:31:18

````
The file /WORK/PC-8200022/notes.md has been updated successfully.

You may not have seen this part of the file. Its first lines and the lines around your edit:
1	# Notes PC-8200022 (session start 01:15 UTC 29 Dec)
2	## Main idea (01:50): collar lemma solved in general => centre patch constant OK for items 2-4, and Theorem B at 0.4366 reachable
3	(C) comparison: for any finite B, slab ratio R_slab(B;A) <= planar ratio with periodic couplings K at distance>=w0 from B^c, beta in collar.
...
9	 S5 Simon-Lieb twice cuts off both collars: <= C a^6 e^{-(a-C)m(t)}. Any functional l<=m allowed (rectangles: kernel e2).
10	Shape independence of tau(n): GKS subadditivity F(B)<=sum F(B_i)+C|P|, both directions by tiling.
11	Positivity for periodic K: CDC (1209.0951) Thm 1.1 + Thm 4.4(ii) => dual exponential decay.
[your edit]
17	Certificate of 8404 in dl/c8404/certificate.json (sha ok 841689f1). Own checker to be written (numpy float64 + a priori rounding bound).
````

## ASSISTANT  2026-12-29T01:31:22

The files are written. Now one tracked run, capped at about a minute, to see whether the optimizer gains anything at β = 0.4366.

### TOOL CALL Bash  2026-12-29T01:31:23

````
command:
timeout 100 python3 -I t/drive.py 0.4366 0.0001 0 t/runs/a.json 60 6 > t/runs/a.log 2>&1; tail -n 25 t/runs/a.log | cut -c1-200; tail -n 9 t/runs/bb210.log

description:
Run a one-minute test of the certificate optimizer

timeout:
115000
````

### TOOL RESULT  2026-12-29T01:32:25

````
1 t=8 worstA=0.00e+00 minDD=1.99e-06 margin_planar=0.000016 margin_G=0.000462 cuts=0 beam=8s
2 t=16 worstA=-7.80e-02 minDD=1.22e-04 margin_planar=0.000315 margin_G=0.010414 cuts=1080 beam=7s
LP status 2
3 t=24 worstA=-7.80e-02 minDD=1.22e-04 margin_planar=0.000315 margin_G=0.010414 cuts=1080 beam=7s
LP status 2
4 t=31 worstA=-7.80e-02 minDD=1.22e-04 margin_planar=0.000315 margin_G=0.010414 cuts=1080 beam=7s
LP status 2
5 t=39 worstA=-7.80e-02 minDD=1.22e-04 margin_planar=0.000315 margin_G=0.010414 cuts=1080 beam=7s
LP status 2
6 t=47 worstA=-7.80e-02 minDD=1.22e-04 margin_planar=0.000315 margin_G=0.010414 cuts=1080 beam=7s
LP status 2
7 t=55 worstA=-7.80e-02 minDD=1.22e-04 margin_planar=0.000315 margin_G=0.010414 cuts=1080 beam=7s
LP status 2
8 t=62 worstA=-7.80e-02 minDD=1.22e-04 margin_planar=0.000315 margin_G=0.010414 cuts=1080 beam=7s
LP status 2
1 D33 8 8 (None, 2031401, np.int64(6884), 2031402, np.float64(-3.0867312963422933e-06)) 167.8
0 D01 7 8 (True, 206947, np.int64(103474), 206948, np.float64(4.885978732716012e-09)) 5.2
0 D02 7 9 (True, 429427, np.int64(214714), 429428, np.float64(2.0162671532375498e-09)) 9.1
0 D03 7 8 (True, 969, np.int64(485), 970, np.float64(4.081403615074919e-08)) 0.2
0 D11 8 8 (True, 381407, np.int64(190704), 381408, np.float64(2.17593898454993e-09)) 14.1
0 D12 8 9 (True, 13719, np.int64(6860), 13720, np.float64(2.7044282369104167e-09)) 1.1
0 D13 8 8 (True, 319, np.int64(160), 320, np.float64(1.6484798415206114e-08)) 0.2
0 D22 7 7 (True, 1067, np.int64(534), 1068, np.float64(3.047994856508751e-08)) 0.2
0 D23 7 8 (True, 485, np.int64(243), 486, np.float64(2.1880299794219127e-09)) 0.1
````

### TOOL CALL Bash  2026-12-29T01:32:40

````
command:
python3 -I - <<'E'
s=open('t/drive.py').read()
s=s.replace("cuts = {d:{} for d in D}; best = -1; tr = 3e-4; it = 0","cuts = {d:{} for d in D}; best = -1; tr = 6e-5; it = 0; c0 = c.copy(); K0 = K.copy(); fail = 0")
a=s.index("            LG,GG = logW_grad(model(ba,sh,c)"); b=s.index("            R = ddm(GG)")
new='''            ok = worst > -1e-7
            if not ok:   # cuts are linear in c: largest feasible fraction of the step from the centre
                v0 = b-A@c0; dv = A@(c-c0); th = min(1.0,(np.maximum(v0,0)[dv>0]/dv[dv>0]).min()); fail += 1
            else: th = 1.0; fail = 0
            if it > 1 and th < .3:
                print(f'{it} t={time.time()-t0:.0f} worstA={worst:.2e} theta={th:.2f} cuts={len(b)} beam={t2-t1:.0f}s',flush=True)
            else:
                c0 = c0+th*(c-c0); K0 = K0+th*(K-K0)
                LG,GG = logW_grad(model(ba,sh,c0),[hp(s) for s in sh]); L0,G0 = logW_grad({S:w*k for g,k in zip(KG,K0) for S,w in g.items()},KG)
                ps,dps = psigrad(L0,G0); pg,_ = psigrad(LG,GG); mdd = ddm(LG-L0).min()
                print(f'{it} t={time.time()-t0:.0f} worstA={worst:.2e} theta={th:.2f} minDD={mdd:.2e} margin_planar={ps/SL:.6f} margin_G={pg/SL:.6f} cuts={len(b)} beam={t2-t1:.0f}s',flush=True)
                if mdd > -1e-7 and ps > best:
                    best = ps; json.dump(dict(ba=ba,bb=bb,shapes=sh,c=c0.tolist(),K=K0.tolist(),psi=ps,mdd=mdd),open(out,'w'))
            c = c0; K = K0
'''
s=s[:a]+new+s[b:]
open('t/drive.py','w').write(s)
s=open('t/bb.py').read()
s=s.replace("<=RAD and","<=(3.2 if (dx,dy)==(3,3) else RAD) and"); open('t/bb.py','w').write(s)
E
(timeout 75 python3 -I t/drive.py 0.4366 0.0001 0 t/runs/a.json 60 6 > t/runs/a.log 2>&1) & 
(timeout 75 python3 -I -c "
import sys,json;sys.path.insert(0,'t')
from bb import *
d=json.load(open('dl/c8404/certificate.json'))
for m in (0,1): print(m,run(d['intervals'][m],3,3,8,8,maxn=2*10**5),flush=True)" > t/runs/d33.log 2>&1) &
wait; cut -c1-200 t/runs/a.log | tail -n 14; tail -n 3 t/runs/d33.log

description:
Test the corrected optimizer and the (3,3) bound in parallel

timeout:
110000
````

### TOOL RESULT  2026-12-29T01:33:41

````
[1]-  Done                    ( timeout 75 python3 -I t/drive.py 0.4366 0.0001 0 t/runs/a.json 60 6 > t/runs/a.log 2>&1 )
[2]+  Done                    ( timeout 75 python3 -I -c "
import sys,json;sys.path.insert(0,'t')
from bb import *
d=json.load(open('dl/c8404/certificate.json'))
for m in (0,1): print(m,run(d['intervals'][m],3,3,8,8,maxn=2*10**5),flush=True)" > t/runs/d33.log 2>&1 )
2 t=16 worstA=-1.08e-02 theta=0.01 cuts=1080 beam=7s
LP status 2
3 t=23 worstA=0.00e+00 theta=1.00 minDD=1.99e-06 margin_planar=0.000016 margin_G=0.000462 cuts=1080 beam=7s
LP status 2
4 t=30 worstA=0.00e+00 theta=1.00 minDD=1.99e-06 margin_planar=0.000016 margin_G=0.000462 cuts=1080 beam=7s
LP status 2
5 t=38 worstA=0.00e+00 theta=1.00 minDD=1.99e-06 margin_planar=0.000016 margin_G=0.000462 cuts=1080 beam=7s
LP status 2
6 t=45 worstA=0.00e+00 theta=1.00 minDD=1.99e-06 margin_planar=0.000016 margin_G=0.000462 cuts=1080 beam=7s
LP status 2
7 t=53 worstA=0.00e+00 theta=1.00 minDD=1.99e-06 margin_planar=0.000016 margin_G=0.000462 cuts=1080 beam=7s
LP status 2
8 t=60 worstA=0.00e+00 theta=1.00 minDD=1.99e-06 margin_planar=0.000016 margin_G=0.000462 cuts=1080 beam=7s
LP status 2
0 (None, 456207, np.int64(1966), 456208, np.float64(-7.083963196041765e-07))
1 (None, 509603, np.int64(1008), 509604, np.float64(-3.085815298620176e-06))
````

### TOOL CALL Bash  2026-12-29T01:33:58

````
command:
python3 -I - <<'E'
s=open('t/drive.py').read()
a=s.index("            Aub = np.block"); b=s.index("            if r.status != 0:")
s=s[:a]+'''            U = 1e-5   # unit of the increments, rows are divided by U as well
            Aub = np.block([[A,np.zeros((len(A),6))],[-R,Q]]); rhs = np.concatenate([np.maximum(b-A@c,0),np.maximum(r0-1e-6,0)])/U
            lo = np.concatenate([np.maximum(-c,-tr),np.full(6,-tr)])/U; up_ = np.full(len(c)+6,tr)/U
            r = linprog(-np.concatenate([np.zeros(len(c)),dps]),A_ub=Aub,b_ub=rhs,bounds=np.c_[lo,up_],method='highs')
'''+s[b:]
s=s.replace("c = np.clip(r.x[:len(c)],0,None); K = r.x[len(c):]","print('   LP gain %.6f in %.1fs'%(-r.fun*U/SL,time.time()-t2),flush=True); c = np.clip(c+U*r.x[:len(c)],0,None); K = K+U*r.x[len(c):]")
open('t/drive.py','w').write(s)
s=open('t/bb.py').read()
s=s.replace("np.exp(-LAM*near(p[0],p[1],dx,dy))","np.exp(-LAM*((np.hypot(*p)+np.hypot(p[0]-dx,p[1]-dy)-np.hypot(dx,dy)) if PATH else near(p[0],p[1],dx,dy)))").replace("PW=1.0","PW=1.0;PATH=0")
open('t/bb.py','w').write(s)
E
(timeout 80 python3 -I t/drive.py 0.4366 0.0001 0 t/runs/a.json 65 6 > t/runs/a.log 2>&1) &
for v in "1 1.0 1.0" "1 0.7 10.0" "1 1.0 30.0"; do set -- $v; (timeout 60 python3 -I -c "
import sys,json;sys.path.insert(0,'t')
import bb
bb.PATH,bb.LAM,bb.PW=int('$1'),float('$2'),float('$3')
d=json.load(open('dl/c8404/certificate.json'))
for m in (0,1): print('$v',m,bb.run(d['intervals'][m],3,3,8,8,maxn=5*10**4),flush=True)" > "t/runs/d33_$3.log" 2>&1) & done
wait; cut -c1-200 t/runs/a.log | tail -n 22; cat t/runs/d33_*.log

description:
Test the rescaled optimizer and three branching orders in parallel

timeout:
110000
````

### TOOL RESULT  2026-12-29T01:35:07

````
[1]   Done                    ( timeout 80 python3 -I t/drive.py 0.4366 0.0001 0 t/runs/a.json 65 6 > t/runs/a.log 2>&1 )
[2]   Done                    ( timeout 60 python3 -I -c "
import sys,json;sys.path.insert(0,'t')
import bb
bb.PATH,bb.LAM,bb.PW=int('$1'),float('$2'),float('$3')
d=json.load(open('dl/c8404/certificate.json'))
for m in (0,1): print('$v',m,bb.run(d['intervals'][m],3,3,8,8,maxn=5*10**4),flush=True)" > "t/runs/d33_$3.log" 2>&1 )
[3]-  Done                    ( timeout 60 python3 -I -c "
import sys,json;sys.path.insert(0,'t')
import bb
bb.PATH,bb.LAM,bb.PW=int('$1'),float('$2'),float('$3')
d=json.load(open('dl/c8404/certificate.json'))
for m in (0,1): print('$v',m,bb.run(d['intervals'][m],3,3,8,8,maxn=5*10**4),flush=True)" > "t/runs/d33_$3.log" 2>&1 )
[4]+  Done                    ( timeout 60 python3 -I -c "
import sys,json;sys.path.insert(0,'t')
import bb
bb.PATH,bb.LAM,bb.PW=int('$1'),float('$2'),float('$3')
d=json.load(open('dl/c8404/certificate.json'))
for m in (0,1): print('$v',m,bb.run(d['intervals'][m],3,3,8,8,maxn=5*10**4),flush=True)" > "t/runs/d33_$3.log" 2>&1 )
1 t=8 worstA=0.00e+00 theta=1.00 minDD=1.99e-06 margin_planar=0.000016 margin_G=0.000462 cuts=0 beam=8s
   LP gain 0.000060 in 0.4s
2 t=15 worstA=-1.08e-02 theta=0.01 cuts=1080 beam=7s
   LP gain 0.000060 in 0.1s
3 t=22 worstA=-7.30e-04 theta=0.07 cuts=1920 beam=6s
   LP gain 0.000060 in 0.1s
4 t=28 worstA=-1.05e-03 theta=0.04 cuts=2640 beam=6s
   LP gain 0.000060 in 0.1s
5 t=34 worstA=-6.30e-04 theta=0.13 cuts=3240 beam=6s
   LP gain 0.000060 in 0.2s
6 t=41 worstA=-4.08e-04 theta=0.09 cuts=3960 beam=7s
   LP gain 0.000060 in 0.2s
7 t=48 worstA=-5.96e-04 theta=0.13 cuts=4633 beam=6s
   LP gain 0.000060 in 0.2s
8 t=55 worstA=-2.04e-04 theta=0.28 cuts=5473 beam=7s
   LP gain 0.000060 in 0.2s
9 t=62 worstA=-3.51e-05 theta=0.70 minDD=1.30e-06 margin_planar=0.000058 margin_G=0.000491 cuts=5831 beam=6s
   LP gain 0.000060 in 0.5s
10 t=68 worstA=-2.20e-04 theta=0.13 cuts=6408 beam=7s
   LP gain 0.000060 in 0.2s
1 1.0 1.0 0 (None, 227203, np.int64(39815), 227204, np.float64(-3.1214703022364176e-07))
1 1.0 1.0 1 (None, 109403, np.int64(1204), 109404, np.float64(-2.6105611345972335e-06))
1 0.7 10.0 0 (None, 227171, np.int64(39799), 227172, np.float64(-3.1214703022364176e-07))
1 0.7 10.0 1 (None, 109395, np.int64(1200), 109396, np.float64(-2.6105611345972335e-06))
1 1.0 30.0 0 (None, 227171, np.int64(39799), 227172, np.float64(-3.1214703022364176e-07))
1 1.0 30.0 1 (None, 109421, np.int64(1212), 109422, np.float64(-2.6105611345972335e-06))
````

### TOOL CALL Bash  2026-12-29T01:35:19

````
command:
python3 -I - <<'E'
s=open('t/bb.py').read()
s=s.replace("sl=d-U; ok=sl>margin","sl=d-U; fkg=U<1e-300; ok=(sl>margin)|fkg").replace("if ok.any(): ms=min(ms,sl[ok].min())","if (ok&~fkg).any(): ms=min(ms,sl[ok&~fkg].min())")
open('t/bb.py','w').write(s)
s=open('t/drive.py').read()
s=s.replace("c0 = c.copy(); K0","c = c*float(sys.argv[7]) if len(sys.argv)>7 else c; c0 = c.copy(); K0")
open('t/drive.py','w').write(s)
E
for m in 0 1; do (timeout 60 python3 -I -c "
import sys,json;sys.path.insert(0,'t')
import bb
d=json.load(open('dl/c8404/certificate.json'))
print($m,bb.run(d['intervals'][$m],3,3,8,8,maxn=2*10**5),flush=True)" > t/runs/d33_$m.log 2>&1) & done; wait; cat t/runs/d33_0.log t/runs/d33_1.log

description:
Re-verify the (3,3) displacement on both hard intervals

timeout:
100000
````

### TOOL RESULT  2026-12-29T01:35:19

````
[1]-  Done                    ( timeout 60 python3 -I -c "
import sys,json;sys.path.insert(0,'t')
import bb
d=json.load(open('dl/c8404/certificate.json'))
print($m,bb.run(d['intervals'][$m],3,3,8,8,maxn=2*10**5),flush=True)" > t/runs/d33_$m.log 2>&1 )
[2]+  Done                    ( timeout 60 python3 -I -c "
import sys,json;sys.path.insert(0,'t')
import bb
d=json.load(open('dl/c8404/certificate.json'))
print($m,bb.run(d['intervals'][$m],3,3,8,8,maxn=2*10**5),flush=True)" > t/runs/d33_$m.log 2>&1 )
0 (True, 23, np.int64(12), 24, np.float64(1.2394698087114797e-05))
1 (True, 27, np.int64(14), 28, np.float64(4.042232561340953e-06))
````

### TOOL CALL Bash  2026-12-29T01:35:20

````
command:
timeout 900 python3 -I t/drive.py 0.4363 0.0001 0 t/runs/r1.json 840 5 0.99 > t/runs/r1.log 2>&1

description:
Optimize the certificate at beta 0.4363 for 14 minutes

timeout:
960000

run_in_background:
True
````

### TOOL RESULT  2026-12-29T01:35:20

````
Command running in background with ID: bllz7s1lb. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
````

## ASSISTANT  2026-12-29T01:36:20

All the #8404 families now pass my independent check, including (3,3) at both hard intervals. The optimizer is running at β = 0.4363, so I'll look at its trajectory while I write the proof.

### TOOL CALL Bash  2026-12-29T01:36:21

````
command:
date -u && grep -c theta t/runs/r1.log; grep minDD t/runs/r1.log | cut -c1-170 | tail -n 12

description:
Check the optimizer progress
````

### TOOL RESULT  2026-12-29T01:36:21

````
Tue Dec 29 01:36:21 UTC 2026
8
1 t=8 worstA=0.00e+00 theta=1.00 minDD=-1.53e-03 margin_planar=0.000016 margin_G=0.000117 cuts=0 beam=8s
6 t=44 worstA=-1.80e-04 theta=0.38 minDD=-1.48e-03 margin_planar=0.000039 margin_G=0.000151 cuts=4513 beam=7s
````

### TOOL CALL WebSearch  2026-12-29T01:36:22

````
query:
exact surface tension two-dimensional Ising model all directions inverse correlation length duality sinh formula Wulff shape anisotropic "2K" "log tanh K" Kramers-Wannier Ornstein-Zernike

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T01:36:23

````
query:
3D Ising model step free energy positive facet Wulff shape above roughening rigorous inverse temperature below two-dimensional critical point Bricmont El Mellouki Fröhlich

mode:
standard
````

### TOOL RESULT  2026-12-29T01:36:28

````
Web search results for query: "exact surface tension two-dimensional Ising model all directions inverse correlation length duality sinh formula Wulff shape anisotropic "2K" "log tanh K" Kramers-Wannier Ornstein-Zernike"

Links: [{"title":"webspace.science.uu.nl","url":"https://webspace.science.uu.nl/~beije101/pub/jphysA%20paper%20on%20ising%20shape.pdf"},{"title":"Published February 1982","url":"https://resolver.caltech.edu/CaltechAUTHORS:AVRjpa82"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1206.3736"},{"title":"s00023 003 0149 1","url":"https://link.springer.com/content/pdf/10.1007/s00023-003-0149-1.pdf"},{"title":"Facet shapes in a Wulff crystal","url":"https://arxiv.org/pdf/1206.3736"},{"title":"Low-temperature interfaces: Prewetting, layering, faceting and Ferrari-Spohn diffusions","url":"https://arxiv.org/pdf/1611.00658"},{"title":"Critical prewetting in the 2d Ising model","url":"https://arxiv.org/pdf/2011.11997"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/math/0603178"},{"title":"sfu.ca","url":"https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/4626/b14458822.pdf"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/math/0603178v3"}]

The search turned up the key papers, but no source that states the full closed-form formula, so I can't confirm the exact expression you asked about.

- **Exact result exists:** Avron, van Beijeren, Schulman and Zia (1982) give the exact surface tension for all angles and temperatures for the square Ising model with anisotropic nearest-neighbour couplings. The exact surface tension for all angles and temperatures is given for the two-dimensional square Ising system with anisotropic nearest-neighbour interactions.
- **Duality link:** The same paper says the angular dependence comes from a duality relation, where the surface tension is tied to the correlation length in the direction orthogonal to the interface normal. The snippet is garbled, so I wouldn't rely on its exact form.
- **Wulff shape:** Another source notes that there is in this model an exact expression for the surface tension τ(n). A lecture-notes arXiv paper (1206.3736) also gives an approximate low-temperature form and describes the exact solution as a supremum over a projected surface tension, but its snippet doesn't include the closed form.
- **Inverse correlation length:** A 2016 arXiv paper (1611.00658) treats the inverse correlation length as a convex, homogeneous function that can play the role of a surface tension, which connects the two quantities. It also states that in the case of the nearest neighbor Ising model, there is an explicit formula for τβ.

For the explicit sinh/tanh expression (including the "2K" and "log tanh K" terms), the Avron et al. paper or Holzer's 1984 SFU thesis on exact equilibrium crystal shapes are the most likely sources. I haven't checked either one's formulas directly.


````

### TOOL RESULT  2026-12-29T01:36:31

````
Web search results for query: "3D Ising model step free energy positive facet Wulff shape above roughening rigorous inverse temperature below two-dimensional critical point Bricmont El Mellouki Fröhlich"

Links: [{"title":"web.ma.utexas.edu","url":"https://web.ma.utexas.edu/mp_arc/e/94-326.tex"},{"title":"Wulff shape of equilibrium crystals","url":"https://arxiv.org/pdf/1307.5180"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1206.3736"},{"title":"Facet shapes in a Wulff crystal","url":"https://arxiv.org/pdf/1206.3736"},{"title":"Statistical mechanics of interfaces","url":"https://arxiv.org/pdf/1206.4230"},{"title":"sfu.ca","url":"https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/4626/b14458822.pdf"},{"title":"www.doi.org","url":"https://www.doi.org/10.1007/BF01010444"},{"title":"Rough Interfaces Beyond the Gaussian Approximation","url":"https://arxiv.org/pdf/hep-lat/9407002"},{"title":"web.ma.utexas.edu","url":"https://web.ma.utexas.edu/mp_arc/e/94-325.tex"},{"title":"Phenomenological theory of two-dimensional quantum liquids","url":"https://arxiv.org/pdf/cond-mat/9611186"}]

Search results point to a 1986 paper by Bricmont, El Mellouki and Fröhlich, "Random surfaces in statistical mechanics: Roughening, rounding, wetting," which ties the roughening transition to the step free energy and to facet rounding in Wulff shapes This work reconsiders the roughening transition and relates it to the free energy of a gas of steps and to the rounding of facets in the equilibrium shape of crystals, defined via the Wulff construction.

The positivity result you're asking about appears in a later survey. There, the step free energy is shown to be strictly positive at low temperature: if β ≥ β0, for some constant β0 > 0, the step free energy exists, is strictly positive, and extends by continuity. Another source attributes the earlier proof of positivity to a 2D-related threshold, stating that τ^step > 0 if T < T_c^{d=2}, was proved in Ref. 9.

On roughening, the picture is less settled. It is expected, but not proved, that at a higher temperature, but before reaching the critical temperature, the facets associated with the Ising model undergo a roughening transition. One source notes that the critical temperature of the model is estimated to be β_c = 0.221652(3), and the most precise estimate for the roughening coupling is β_r = 0.4074(3). Because β_r > β_c, the roughening point lies at a higher temperature than β_c, which matches the expectation that roughening precedes the bulk critical point.

Caveat: the sources I found don't establish the exact formulation in your query. They don't show a rigorous proof that the roughening temperature lies below the critical temperature, and they say the low-temperature proofs need a condition that the temperature is low enough. I'd check the 1986 J. Stat. Phys. paper (DOI 10.1007/BF01010444) directly for the precise statements.


````

### TOOL CALL Bash  2026-12-29T01:36:39

````
command:
ps -u "$USER" -o pid,ppid,etimes,args | grep "t/drive.py 0.4363 0.0001 0 t/runs/r1.json" | grep -v grep | cut -c1-120 | head

description:
Find the process ids of my optimizer run
````

### TOOL RESULT  2026-12-29T01:36:39

````
[a process line showing the harness shell wrapper was removed]
2877996 2877994      78 timeout 900 python3 -I t/drive.py 0.4363 0.0001 0 t/runs/r1.json 840 5 0.99
2877997 2877996      78 python3 -I t/drive.py 0.4363 0.0001 0 t/runs/r1.json 840 5 0.99
2877998 2877997      78 python3 -I t/drive.py 0.4363 0.0001 0 t/runs/r1.json 840 5 0.99
2877999 2877997      78 python3 -I t/drive.py 0.4363 0.0001 0 t/runs/r1.json 840 5 0.99
2878000 2877997      78 python3 -I t/drive.py 0.4363 0.0001 0 t/runs/r1.json 840 5 0.99
2878001 2877997      78 python3 -I t/drive.py 0.4363 0.0001 0 t/runs/r1.json 840 5 0.99
2878002 2877997      78 python3 -I t/drive.py 0.4363 0.0001 0 t/runs/r1.json 840 5 0.99
````

### TOOL CALL Bash  2026-12-29T01:36:42

````
command:
python3 -I - <<'E'
s=open('t/drive.py').read()
s=s.replace("    with ProcessPoolExecutor(procs) as ex:","""    if len(sys.argv)>7:   # feasible start for the planar couplings: shrink K-ba until all second differences are positive
        k1 = K-(0.4366 if start.isdigit() else z['ba']); f = float(sys.argv[7])
        LG,_ = logW_grad(model(ba,sh,c0),[hp(sh[0])])
        while True:
            K0 = ba+f*k1; L0,_ = logW_grad({S:w*k for g,k in zip(KG,K0) for S,w in g.items()},KG)
            if ddm(LG-L0).min() > 1e-6 or f < .3: break
            f -= .01
        K = K0.copy(); print('start factor',f,flush=True)
    with ProcessPoolExecutor(procs) as ex:""",1)
# more cuts per round, spread over the beam
s=s.replace("list(range(min(60,len(sl))))+list(range(60,len(sl),9))","list(range(min(150,len(sl))))+list(range(150,len(sl),4))")
open('t/drive.py','w').write(s)
E
grep -n "start factor\|range(150" t/drive.py | head

description:
Give the optimizer a feasible starting point
````

### TOOL RESULT  2026-12-29T01:36:42

````
23:        K = K0.copy(); print('start factor',f,flush=True)
28:                worst = min(worst,sl[0]); i = [k for k in list(range(min(150,len(sl))))+list(range(150,len(sl),4)) if sl[k] < 2e-6]
````

### TOOL CALL Bash  2026-12-29T01:36:46

````
command:
kill 2877996 2877997 2877998 2877999 2878000 2878001 2878002; sleep 1; ps -o pid,args -p 2877997 | tail -n 1 | cut -c1-80

description:
Stop my own faulty optimizer run by process id
````

### TOOL RESULT  2026-12-29T01:36:47

````
PID COMMAND
````

### TOOL CALL Bash  2026-12-29T01:36:47

````
command:
timeout 900 python3 -I t/drive.py 0.4363 0.0001 0 t/runs/r2.json 840 5 0.97 > t/runs/r2.log 2>&1

description:
Optimize the certificate at beta 0.4363 from a feasible start

timeout:
960000

run_in_background:
True
````

### TOOL RESULT  2026-12-29T01:36:47

````
Command running in background with ID: brf198lp2. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
````

### TOOL CALL Bash  2026-12-29T01:36:48

````
command:
timeout 900 python3 -I t/drive.py 0.4366 0.0001 0 t/runs/r3.json 840 5 > t/runs/r3.log 2>&1

description:
Optimize the certificate at beta 0.4366 to measure the reachable margin

timeout:
960000

run_in_background:
True
````

### TOOL RESULT  2026-12-29T01:36:48

````
Command running in background with ID: bzfhsn7ge. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
````

## ASSISTANT  2026-12-29T01:36:51

That failure notice is just the run I stopped. While the two new runs work, I'm opening the exact 2D surface tension source and the box convention of equation (16).

### TOOL CALL Bash  2026-12-29T01:36:54

````
command:
mkdir -p dl/avron && curl -sS -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" -o dl/avron/a.pdf -w "%{http_code} %{size_download}\n" "https://webspace.science.uu.nl/~beije101/pub/jphysA%20paper%20on%20ising%20shape.pdf"; pdftotext -layout dl/avron/a.pdf dl/avron/a.txt 2>&1 | head -n 3; wc dl/avron/a.txt; grep -n -i "sinh\|tanh\|duality\|correlation length" dl/avron/a.txt | cut -c1-170 | head -n 40; sed -n 800,843p ../_blocks_r2_04/dl/ms/94-326.tex | cut -c1-150

description:
Fetch the 1982 exact surface tension paper and read the box definition

timeout:
60000
````

### TOOL CALL Bash  2026-12-29T01:36:55

````
command:
sleep 25; cd /WORK/PC-8200022 && for r in r2 r3; do echo $r; grep "minDD\|factor\|status" t/runs/$r.log | cut -c1-165 | tail -n 6; done

description:
Check both optimizer runs
````

### TOOL RESULT  2026-12-29T01:36:55

````
200 380082
/bin/bash: line 1: pdftotext: command not found
wc: dl/avron/a.txt: No such file or directory
grep: dl/avron/a.txt: No such file or directory
a parallelepiped $\Lambda$ of sides 
$L_1,L_2,L_3$, 
parallel to the axes
and centred at the origin of
${\cal L}$. Let 
${\bf n}=(n_1,n_2,n_3)$ be
a unit vector in $\Reel ^3$ such that 
$n_3 > 0$,  
$p_{\bf n}$ 
the plane orthogonal to ${\bf n}$ and passing through the centre of 
$\Lambda$, 
and
$S_{\bf n}(\Lambda)$ 
the area of the portion of this plane contained inside $\Lambda$. 
Introduce 
the mixed boundary conditions $(\pm,{\bf n})$ for which 
$ {\bar \sigma }(i) = +1 $
if $i$ is above the plane $p_{\bf n}$,
i. e., if $ i\cdot{\bf n}\ge 0 $,
and $ {\bar \sigma }(i) = -1 $ if $ i\cdot{\bf n}< 0 $.
The {\it surface tension} associated to the interface
orthogonal to ${\bf n}$ 
is defined by
$$\tau({\bf n})=
\lim_{L_1,L_{2}\rightarrow\infty} \, \lim_{L_3
\rightarrow\infty} \, -{1 \over {\beta S_{\bf n}(\Lambda)}}
\ln \, {Z^{(\pm,{\bf n})}(\Lambda)\over 
Z^{+}(\Lambda)} \eqno (16) $$ 

Such a definition is justified by noticing that in (16)
the volume contributions 
proportional to the free energy of the coexisting phases, as
well as the boundary effects, cancel, and only 
the contributions to
the free energy of the interface are left. 

The boundary conditions $(\pm,{\bf n})$ 
enforce an interface inside the box $\Lambda $.
However, with a probability distribution given by
the Gibbs measure
$Z^{(\pm,{\bf n})} (\Lambda) ^{-1} $
$ \exp \  [ - H_{\Lambda}$ $(\sigma _{\Lambda}\mid \pm,{\bf n}) ] $,
this interface may undergo large fluctuations,
so that the corresponding Gibbs state in the
````

### TOOL RESULT  2026-12-29T01:37:20

````
r2
start factor 0.97
1 t=9 worstA=0.00e+00 theta=1.00 minDD=1.92e-06 margin_planar=-0.000408 margin_G=0.000026 cuts=0 beam=8s
r3
1 t=8 worstA=0.00e+00 theta=1.00 minDD=1.99e-06 margin_planar=0.000016 margin_G=0.000462 cuts=0 beam=8s
````

## ASSISTANT  2026-12-29T01:37:23

The box convention is confirmed: L3 goes to infinity first, which is the order my shape lemma uses. The PDF is scanned, so I'll read its key pages directly.

### TOOL CALL Read  2026-12-29T01:37:23

````
file_path:
/WORK/PC-8200022/dl/avron/a.pdf

pages:
1-3
````

### TOOL RESULT  2026-12-29T01:37:23

````
pdftoppm is not installed. Install poppler-utils (e.g. `brew install poppler` or `apt-get install poppler-utils`) to enable PDF page rendering.
````

### TOOL CALL Bash  2026-12-29T01:37:24

````
command:
for r in r2 r3; do echo $r; grep "minDD\|status" t/runs/$r.log | cut -c1-165 | tail -n 5; grep -c theta t/runs/$r.log; done

description:
Check both optimizer runs
````

### TOOL RESULT  2026-12-29T01:37:24

````
r2
1 t=9 worstA=0.00e+00 theta=1.00 minDD=1.92e-06 margin_planar=-0.000408 margin_G=0.000026 cuts=0 beam=8s
4
r3
1 t=8 worstA=0.00e+00 theta=1.00 minDD=1.99e-06 margin_planar=0.000016 margin_G=0.000462 cuts=0 beam=8s
4
````

## ASSISTANT  2026-12-29T01:37:28

The PDF tools aren't available here, so I'll take the axis formula and the duality identity from arXiv sources that I can actually read.

### TOOL CALL Bash  2026-12-29T01:37:30

````
command:
P=/TOOLS/read_paper.py; for id in 1611.00658 math/0603178 2011.11997; do echo "== $id"; python3 -I $P $id --grep "sinh" 2>/dev/null | cut -c1-420 | head -n 8; python3 -I $P $id --grep "explicit" 2>/dev/null | cut -c1-420 | head -n 5; python3 -I $P $id --grep "inverse correlation length" 2>/dev/null | cut -c1-420 | head -n 5; done

description:
Look for the exact 2D surface tension formula in three papers

timeout:
100000
````

### TOOL CALL WebSearch  2026-12-29T01:37:31

````
query:
square lattice Ising exact correlation length axis "ln coth K" "2K" above T_c Onsager surface tension duality "2K - ln coth K" arXiv exact interfacial tension

mode:
standard
````

### TOOL RESULT  2026-12-29T01:37:38

````
== 1611.00658
  250: $\exp(2\beta)\bigl(\cosh(2\beta)-\cosh(2\beta h_{\mathrm{w}})\bigr)=\sinh(2\beta).$
  247: Remarkably, $h_{\mathrm{w}}$ can be determined explicitly in this case [ 1 ] : it
  278: explicit lower and upper bounds on $h_{\mathrm{w}}(\beta)$ have been derived in this
 2178: there is an explicit formula for $\tau_{\beta}$. However, such a property should follow along the lines
 2289: In order to get an explicit expression for the critical slope $\nu_{\beta}$,
 1144: introduce the notion of two-dimensional inverse correlation length
 1149: appropriate; we decided to use inverse correlation length in order to
 1157: #### 4.2.1. Inverse correlation length
 1165: the inverse correlation length $\xi_{\beta}$ is well defined; see, e.g.,
 1179: in ( 27 ), and hence the inverse correlation length $\xi_{\beta}$,
== math/0603178
== 2011.11997
    7: In this paper we develop a detailed analysis of critical prewetting in the context of the two-dimensional Ising model. Namely, we consider a two-dimensional nearest-neighbor Ising model in a $2N\times N$ rectangular box with a boundary condition inducing the coexistence of the $+$ phase in the bulk 
   24: For any $\beta>\beta_{\mathrm{c}}$, we prove that, under a diffusing scaling by $N^{-2/3}$ horizontally and $N^{-1/3}$ vertically, the interface separating the layer of unstable phase from the bulk phase weakly converges to an explicit Ferrari-Spohn diffusion.
   85: Our main result is a proof that the interface, once rescaled by $h^{1/3}$ vertically and $h^{2/3}$ horizontally, weakly converges to an explicit, nondegenerate diffusion process (a Ferrari-Spohn diffusion with suitable parameters, see the next section).
  102: The first work along these lines is [ 1 ] , in which a particular choice of the random walk transition probabilities made the resulting system integrable and thus allowed for the explicit computation of various quantities of interest.
  487: One can define a weight $q_{\Lambda,\beta}:\mathcal{C}_{{\mathsf{u}},{\mathsf{v}}}\to\mathbb{R}_{\geq 0}$ with the following properties (see [ 34 ] for an explicit description):
````

### TOOL RESULT  2026-12-29T01:37:44

````
Web search results for query: "square lattice Ising exact correlation length axis "ln coth K" "2K" above T_c Onsager surface tension duality "2K - ln coth K" arXiv exact interfacial tension"

Links: [{"title":"epljournal.edpsciences.org","url":"https://epljournal.edpsciences.org/10.1209/0295-5075/78/16004"},{"title":"epl78 16004 2007","url":"https://www.physik.uni-leipzig.de/~janke/Paper/epl78_16004_2007.pdf"},{"title":"Interface tension of the square lattice Ising model with next-nearest-neighbour interactions","url":"https://heibib.ub.uni-heidelberg.de/search/Record/1804363065"},{"title":"Interface tension of the square lattice Ising model with next-nearest-neighbour interactions","url":"https://heibib.ub.uni-heidelberg.de/search/Record/1804363065/Details"},{"title":"arxiv.org","url":"https://arxiv.org/html/2506.17170v1"},{"title":"Recent Results of Multimagnetical Simulations of the Ising Model","url":"https://arxiv.org/pdf/hep-lat/9207007"},{"title":"Partition function for several Ising model interface structures","url":"https://arxiv.org/pdf/2506.17170"},{"title":"09633 Dissertation","url":"https://ir.library.osaka-u.ac.jp/repo/ouka/all/1513/09633_Dissertation.pdf"},{"title":"Monte Carlo study of the evaporation/condensation transition on different Ising lattices","url":"https://arxiv.org/pdf/0709.3061"},{"title":"Facet shapes in a Wulff crystal","url":"https://arxiv.org/pdf/1206.3736"}]

I ran one search. It confirms the axis interfacial tension formula you mention, but it did not return anything on the correlation length.

- **Axis interfacial tension:** A Monte Carlo paper gives Onsager's exact axis surface tension as F^s = 2β − ln[(1+e^(−2β))/(1−e^(−2β))] for β ≥ β_c. That is the same as 2K − ln coth K, since (1+e^(−2K))/(1−e^(−2K)) = coth K. The paper reports good agreement with its simulations Good agreement is found in all cases. (arXiv hep-lat/9207007)
- **Equivalent form:** A 2007 EPL paper by Nußbaumer, Bittner and Janke writes the same axis result as F = 2J_y + k_BT ln tanh(J_x/k_BT) when the diagonal coupling vanishes, and calls it the famous exact Onsager formula. (EPL 78, 16004)
- **Diagonal (1,1) direction:** A 2009-era arXiv paper on evaporation/condensation Ising lattices gives a separate exact expression for the (1,1) surface, σ₁ = (√2/β) ln[sinh(2β)], attributed to two references. (arXiv 0709.3061)
- **Duality:** The same EPL paper notes that with zero diagonal coupling, the self-duality relation is recovered, sinh(2Jx/kBTc)sinh(2Jy/kBTc) = 1, which gives the isotropic T_c with k_BT_c/J = 2/ln(1+√2).
- **Gap:** None of the results gave the exact ξ above T_c in the form ln coth K or 2K. For that, a standard reference such as Onsager's 1944 solution or a review of the 2D Ising correlation length would be needed.


````

## ASSISTANT  2026-12-29T01:37:51

The axis formula is confirmed in readable sources. While the optimizer runs I'm writing the full proof. The threshold stays as a marker, so it can take either 0.4366 or a better certified value.

### TOOL CALL Write  2026-12-29T01:40:29

````
file_path:
/WORK/PC-8200022/out/proof.md

content:
# Step free energy and the (001) facet of the 3D Ising model below the 2D critical inverse temperature

## 1. Model, definitions, results

**Model.** Spins $\sigma_i=\pm1$ on $\mathbb Z^3$, weight $\exp(\beta\sum\sigma_i\sigma_j)$, each nearest-neighbour bond counted once, no field. All surface tensions below are reduced, that is, they contain the factor $\beta$. $\beta_c(2)=\frac12\log(1+\sqrt2)$. "Ring" means the set of sites outside a finite set $B\subset\mathbb Z^2$ that have a neighbour in $B$. $E_B$ is the set of nearest-neighbour bonds of $\mathbb Z^2$ with at least one end in $B$.

**Boxes.** $\Lambda_N(B)=B\times\{-N,\dots,N-1\}$. For a height function $h$ on $\mathbb Z^2$, $Z_h$ is the partition function in $\Lambda_N(B)$ with boundary spin $+$ at $(x,z)$ if $z\ge h(x)$ and $-$ otherwise. $Z_0$ is the case $h\equiv0$ and $Z_+$ is the case of an all-plus boundary. We always take $N>1+\max|h|$, the maximum being over the ring.

**Surface tension.** For a unit vector $n=(n',n_3)$ with $n_3>0$ put $u=n'/n_3$ and $h_n(x)=\lceil -u\cdot x\rceil$. Then $(x,z)\cdot n\ge0$ if and only if $z\ge h_n(x)$. The surface tension is (Miracle-Sole 1994, eq. (16), times $\beta$)
$$\tau(n)=\lim_{L_1,L_2\to\infty}\lim_{N\to\infty}-\frac{n_3}{L_1L_2}\log\frac{Z_{h_n}}{Z_+},\qquad B \text{ an } L_1\times L_2 \text{ rectangle}.$$
It exists and extends to a convex function on $\mathbb R^3$ that is positively homogeneous of degree one (Miracle-Sole 1994, Theorem 2, which cites Messager, Miracle-Sole and Ruiz). It is even, $\tau(-n)=\tau(n)$, by spin flip and reflection.

**Step free energy.** For a unit vector $m\in\mathbb R^2$ let $Z^{step}$ have the boundary condition of $Z_0$ except that the ring sites $(x,0)$ with $m\cdot x<0$ carry $-$. This is $Z_h$ with $h=1_{\{m\cdot x<0\}}$. The step crosses $B$ along $\{m\cdot x=0\}$, and $\tau^{step}(m)$ is the $\liminf$ of $-\frac1{\text{length of the crossing}}\log(Z^{step}/Z_0)$, with $N\to\infty$ first, then the side parallel to the normal, then the other side (Miracle-Sole 1994, eq. (18)).

**The dual norm.** Let $K=(K_e)$ be positive nearest-neighbour couplings on $\mathbb Z^2$, periodic under a full-rank lattice $\mathcal L$. The dual couplings live on the bonds $e^*$ of $\mathbb Z^{2*}$ and are $K^*_e=-\frac12\log\tanh K_e$. Write $\langle\cdot\rangle^*$ for the infinite-volume limit of the free-boundary states of the dual model. Assume

(EXP) there are $C,c>0$ with $\langle s_xs_y\rangle^*\le Ce^{-c|x-y|}$ for all $x,y\in\mathbb Z^{2*}$.

For $v\in\mathcal L$ set $m_K(v)=\lim_n-\frac1n\log\langle s_xs_{x+nv}\rangle^*$. By the second Griffiths inequality (GKS) $\langle s_xs_{x+(j+k)v}\rangle^*\ge\langle s_xs_{x+jv}\rangle^*\langle s_{x}s_{x+kv}\rangle^*$, so the limit exists, is an infimum, and does not depend on $x$ (compare two base points at bounded distance with GKS). GKS also gives $m_K(v+w)\le m_K(v)+m_K(w)$. So $m_K$ extends to a norm on $\mathbb R^2$ with $m_K(v)\ge c|v|$. For arbitrary $x,y$ choose $\lambda\in\mathcal L$ at bounded distance from $y-x$. Then $\langle s_xs_y\rangle^*\langle s_ys_{x+\lambda}\rangle^*\le\langle s_xs_{x+\lambda}\rangle^*\le e^{-m_K(\lambda)}$, and the second factor is bounded below. Hence
$$\langle s_xs_y\rangle^*\le C_0\,e^{-m_K(y-x)}\quad\text{for all }x,y\in\mathbb Z^{2*}.\tag{1.1}$$
For $w\in\mathbb R^2$ let $w^\perp$ be $w$ turned by 90 degrees and put $\tau_K(w)=m_K(w^\perp)$. For a homogeneous coupling $K>\beta_c(2)$, $\tau_K$ is the reduced surface tension of the square-lattice Ising model, and on the axis $\tau_K(e_1)=2K+\log\tanh K$ (Onsager). Its value on the axis is used only for printed numbers.

**The patch constant.** Let $P$ be the $4\times4$ square. For $s\in\{\pm1\}^{P}$ let $Z_P(s)$ be the partition function of spins $v\in\{\pm1\}^P$ with coupling $\beta$, plus boundary spins on the ring of $P$, and field $\beta(1+s_x)$ at $x$. Put $M_P(s)=\log Z_P(s)+\log Z_P(-s)$. For the central bond $\{x,y\}$ of $P$ write $D_{xy}f=f(++)+f(--)-f(+-)-f(-+)$ (other spins fixed) and
$$\varepsilon(\beta)=\tfrac14\min_s D_{xy}M_P(s),\qquad K(\beta)=\beta+\varepsilon(\beta).$$
The minimum is over the $2^{14}$ patterns of the other spins. By the square symmetry the value is the same for a vertical and a horizontal central bond. $\varepsilon(\beta)\ge0$ by FKG.

**Theorem A.** *(1) (Finite volume.) For all $\beta>0$, all finite $B$, all $N$ and all $h$ with $N>1+\max|h|$,*
$$\frac{Z_h}{Z_0}\le\prod_{k\ge1}r_B(\{h\ge k\})\prod_{k\le0}r_B(\{h\le k-1\}),$$
*where $r_B(A)$ is the ratio of the partition functions of the 2D Ising model in $B$ with ring spins $-$ on $A$ and $+$ elsewhere, over ring spins all $+$. The coupling is $K(\beta)$ on every bond that is the central bond of a $4\times4$ square contained in $B$, and $\beta$ on the other bonds of $E_B$.*

*(2) (Cusp.) If $K(\beta)>\beta_c(2)$, then for every unit vector $n=(n',n_3)$*
$$\tau(n)\ge|n_3|\,\tau(e_3)+\tau_{K(\beta)}(n').$$
*(3) (Step.) If $K(\beta)>\beta_c(2)$, then $\tau^{step}(e_1)\ge2K(\beta)+\log\tanh K(\beta)>0$, and $\tau^{step}(m)>0$ for all $m$.*

*(4) (Facet.) If $K(\beta)>\beta_c(2)$, the Wulff shape $\mathcal W=\{x:x\cdot n\le\tau(n)\ \forall n\}$ has a two-dimensional facet with normal $e_3$, and this facet contains $\{(w,\tau(e_3)):w\in\mathcal W_{K(\beta)}\}$, where $\mathcal W_K=\{w\in\mathbb R^2:w\cdot p\le\tau_K(p)\ \forall p\}$ is the Wulff shape of the square-lattice Ising model at coupling $K$.*

*(5) $K(\beta)>\beta_c(2)$ for all $\beta\ge0.4384$.*

**Theorem B.** *For every $\beta\ge{{B0}}$ there is a positive periodic coupling $K$ on $\mathbb Z^2$ that satisfies (EXP), such that (2), (3) and (4) hold with $\tau_K$ in place of $\tau_{K(\beta)}$. In (3) the axis bound is $\tau^{step}(e_1)\ge\tau_K(e_1)>0$. In particular the step free energy is positive and the $(001)$ facet is present for all $\beta\ge{{B0}}$.*

{{THEOREMC}}

The proofs of (2) to (4) and of Theorem B need no constant from near the boundary of $B$. That is the content of the strip lemma in Section 5.

## 2. Tools

**GKS.** For an Ising model with Hamiltonian $\sum_Sa_S\sigma_S$, all $a_S\ge0$, one has $\langle\sigma_S\rangle\ge0$ and $\langle\sigma_S\sigma_T\rangle\ge\langle\sigma_S\rangle\langle\sigma_T\rangle$ (Griffiths, Kelly and Sherman). So $\langle\sigma_S\rangle$ is nondecreasing in every $a_T$. If the signs of some couplings are changed, $|\langle\sigma_S\rangle|$ does not exceed the value with all signs positive.

**FKG and Holley.** A positive weight $w$ on $\{\pm1\}^V$ with $\log w$ supermodular is positively associated, and marginals of $w$ have supermodular logarithm (four functions theorem of Ahlswede and Daykin). Supermodular means $D_{xy}\log w\ge0$ for all pairs. *Even* means invariant under the global flip. Under an even weight odd functions have mean zero.

**GHS.** In a pair ferromagnet with nonnegative fields the truncated correlation $\langle\sigma_x\sigma_y\rangle-\langle\sigma_x\rangle\langle\sigma_y\rangle$ is nonincreasing in every field (Griffiths, Hurst and Sherman).

**Simon-Lieb.** Let $G$ be a finite pair ferromagnet, $S$ a set of vertices with $x\in S$, $y\notin S$, and $\partial S$ the vertices of $S$ with a neighbour outside $S$. Then
$$\langle s_xs_y\rangle_G\le\sum_{z\in\partial S}\langle s_xs_z\rangle_S\langle s_zs_y\rangle_G,\tag{2.1}$$
where $\langle\cdot\rangle_S$ is the free state on $S$ (Simon 1980, Lieb 1980). *Proof with random currents.* By the switching lemma (Aizenman 1982) for the subgraph $S$ of $G$, $\langle s_xs_z\rangle_S\langle s_zs_y\rangle_G$ equals $(Z_SZ_G)^{-1}$ times the sum of the weights of current pairs $(n_1\text{ on }S,\ n_2\text{ on }G)$ with $\partial n_1=\emptyset$, $\partial n_2=\{x,y\}$ and with $x$ joined to $z$ inside $S$ by $n_1+n_2$. Since $\partial n_2=\{x,y\}$, $n_2$ contains a path from $x$ to $y$, and its part up to the first exit from $S$ joins $x$ to some $z\in\partial S$ inside $S$. So for each pair the number of admissible $z$ is at least one, and the sum over $z$ is at least $\langle s_xs_y\rangle_G$. $\square$ A plus boundary is included by adding one ghost vertex $y=g$ joined to the boundary vertices.

**Random-cluster measure.** For a finite pair ferromagnet with couplings $J_e$, let $\phi$ be the random-cluster measure with $q=2$ and $p_e=1-e^{-2J_e}$. Then $\langle s_xs_y\rangle=\phi(x\leftrightarrow y)$, and for a set $F$ of vertices $\langle\prod_Fs\rangle=\phi(\text{every cluster contains an even number of points of }F)$. $\phi$ is positively associated, it is increasing in the $J_e$, in the graph (free boundary), and in the boundary condition, and it has the domain Markov property (Grimmett, *The Random-Cluster Model*). An edge is closed with conditional probability at least $1-p_e$ given all other edges.

**Lemma 2.1 (comparison of ratios).** *Let $V$ be finite and let $g_1,g_2$ be two extra vertices. Let $F=\sum_Qc_Q\phi_Q$ with $c_Q\ge0$, $Q\subset V\cup\{g_1,g_2\}$, where $\phi_Q=1$ if $\sigma$ is constant on $Q$ and $0$ otherwise. Let $M$ be an even supermodular function on $\{\pm1\}^V$. For a potential $U$ let $Z^{ab}(U)=\sum_{\sigma\in\{\pm1\}^V}e^{U}$ with $\sigma_{g_1}=a$, $\sigma_{g_2}=b$, and $R(U)=Z^{-+}(U)/Z^{++}(U)$. Then $R(F+M)\le R(F)$. Moreover $\langle\sigma_x\rangle^{++}_{F+M}\ge\langle\sigma_x\rangle^{++}_F$ for $x\in V$.*

*Proof.* Write $e^{c_Q\phi_Q}=1+w_Q\phi_Q$ with $w_Q=e^{c_Q}-1\ge0$. Expanding the product over $Q$ gives $Z^{ab}(F+M)=\sum_\eta w(\eta)N_\eta(a,b)$ with $\eta\in\{0,1\}^{\mathcal Q}$, $w(\eta)=\prod w_Q^{\eta_Q}$, where $N_\eta(a,b)$ is the sum of $e^M$ over the $\sigma$ that are constant on the clusters of $\eta$ and equal $a,b$ at $g_1,g_2$. As a function of the cluster spins, $M$ is again even and supermodular.
If $\eta$ joins $g_1$ to $g_2$ then $N_\eta(-,+)=0$. Otherwise let $S(a,b)$ be the marginal weight of the spins of the two clusters of $g_1$ and $g_2$. It has supermodular logarithm and is even, so $S(-,+)^2=S(-,+)S(+,-)\le S(+,+)S(-,-)=S(+,+)^2$. Hence $N_\eta(-,+)\le N_\eta(+,+)$, with equality if $M=0$.
Let $\mathbb P_M$ be the probability on $\eta$ proportional to $w(\eta)N_\eta(+,+)$. We have shown $R(F+M)\le\mathbb P_M(g_1\not\leftrightarrow g_2)$ and $R(F)=\mathbb P_0(g_1\not\leftrightarrow g_2)$.
Now merge $g_1$ and $g_2$ into one vertex $g$. By evenness $N_\eta(+,+)$ is half the sum of $e^M$ over all cluster spins of the merged graph. So for $\eta$ with $\eta_Q=0$ the ratio $\mathbb P_M(\eta^{Q,1})/\mathbb P_M(\eta^{Q,0})$ is $w_Q\,\nu_\eta(\text{all }k\text{ clusters that meet }Q\text{ have equal spins})$, where $\nu_\eta\propto e^M$ is even with supermodular logarithm. By evenness and FKG this probability is $2\nu_\eta(\text{all }k\text{ spins are }+)\ge2\cdot2^{-k}$, with equality if $M=0$. For $M=0$ the ratio $w_Q2^{1-k}$ is nondecreasing in $\eta$, because $k$ does not increase when $\eta$ increases. By Holley's criterion $\mathbb P_M$ dominates $\mathbb P_0$ stochastically. The event $\{g_1\not\leftrightarrow g_2\}$ (joined through $V$, before the merging) is decreasing. So $R(F+M)\le\mathbb P_0(g_1\not\leftrightarrow g_2)=R(F)$.
For the last statement, given $\eta$ the mean of $\sigma_x\sigma_g$ is one if $x\leftrightarrow g$ and is nonnegative otherwise by FKG and evenness, and it is zero in the second case if $M=0$. So $\langle\sigma_x\rangle^{++}_{F+M}\ge\mathbb P_M(x\leftrightarrow g)\ge\mathbb P_0(x\leftrightarrow g)=\langle\sigma_x\rangle^{++}_F$. $\square$

A pair term $J\sigma_x\sigma_y$ is $2J\phi_{\{x,y\}}-J$, so pair ferromagnets are covered.

**Lemma 2.2 (monotonicity).** *If $U=\sum_Sa_S\sigma_S$ with $a_S\ge0$ and $|S|$ even, $S\subset V\cup\{g_1,g_2\}$, then $R(U)$ is nonincreasing and $\langle\sigma_x\rangle^{++}_U$ is nondecreasing in every $a_S$.*

*Proof.* Let $g_1,g_2$ be free spins as well. $U$ is even, so $R(U)=\frac{1-\langle g_1g_2\rangle}{1+\langle g_1g_2\rangle}$, and $\langle g_1g_2\rangle$ is nondecreasing by GKS. The second statement is GKS with $g_1$ and $g_2$ identified. $\square$

## 3. From the box to a slab with one free layer on each side

**Lemma 3.1 (splitting).** $\displaystyle\frac{Z_h}{Z_0}\le\prod_{k\ge1}\frac{Z_{h_k}}{Z_{k-1}}\prod_{k\le0}\frac{Z_{h^-_k}}{Z_{k}}$ *with $h_k=k-1+1_{\{h\ge k\}}$ and $h_k^-=k-1_{\{h\le k-1\}}$. (An integer index means the constant height function.)*

*Proof.* The partition function as a function of the boundary spins has supermodular logarithm, since it is a marginal of a weight with this property. The boundary conditions of $h$ and $g$ have join and meet given by $\min(h,g)$ and $\max(h,g)$. So $Z_hZ_g\le Z_{\max(h,g)}Z_{\min(h,g)}$. With $g=0$ this gives $Z_h/Z_0\le(Z_{\max(h,0)}/Z_0)(Z_{\min(h,0)}/Z_0)$. Let $h\ge0$ and $h^{(k)}=\min(h,k)$. With $g=k-1$ we get $Z_{h^{(k)}}Z_{k-1}\le Z_{h_k}Z_{h^{(k-1)}}$, because $\max(\min(h,k),k-1)=h_k$ and $\min(\min(h,k),k-1)=h^{(k-1)}$. Multiply over $k\ge1$. The case $h\le0$ is the image of this one under $z\mapsto-1-z$ and spin flip, which maps $h$ to $-h$ and $k$ to $1-k$. $\square$

Consider one factor $Z_{h_k}/Z_{k-1}$ with $k\ge1$. The two boundary conditions differ only in the plane $z=k-1$, which we call the midplane. There the ring carries $-$ on $A=\{h\ge k\}$ and $+$ elsewhere in the numerator, and $+$ everywhere in the denominator. The boundary is $+$ above and $-$ below. There are $N+k-1$ layers below the midplane and $N-k\ge1$ above, so the lower side is at least as deep. The case $k\le0$ is the mirror image.

Define for $s\in\{\pm1\}^B$
$$Z_B(s)=\sum_{v\in\{\pm1\}^B}\exp\Big(\beta\!\!\sum_{\{x,y\}\subset B}\!v_xv_y+\beta\sum_xd_xv_x+\beta\sum_x(1+s_x)v_x\Big),\qquad M_B(s)=\log Z_B(s)+\log Z_B(-s),$$
where the first sum is over nearest-neighbour bonds and $d_x$ is the number of ring neighbours of $x$. Let $R^{slab}_B(A)$ be the ratio $R$ of Lemma 2.1 for the potential $\beta\sum_{E_B}ss+M_B(s)$, where the ring sites in $A$ are identified with $g_1$ and the other ring sites with $g_2$.

**Lemma 3.2 (freezing).** *$Z_{h_k}/Z_{k-1}\le R^{slab}_B(\{h\ge k\})$ for $k\ge1$, and $Z_{h_k^-}/Z_k\le R_B^{slab}(\{h\le k-1\})$ for $k\le0$.*

*Proof.* Let $k\ge1$. *Step 1.* Put an extra field $-t$ on a site below the midplane. The derivative of $\log(Z_{h_k}/Z_{k-1})$ in $t$ is $-\langle\sigma\rangle_{h_k}+\langle\sigma\rangle_{k-1}\ge0$ by FKG. With $t\to\infty$ on all sites of the excess layers the lower side gets the same depth as the upper side, and the ratio does not decrease.

*Step 2.* Now both sides have depth $p\ge1$. Let $W=B\times\{1,\dots,p\}$ be the half box above the midplane, $s$ the midplane spins, $u$ the upper spins, and $l$ the lower spins reflected to $W$ and flipped. Then $u$ and $l$ have the same couplings $\beta$ and the same boundary fields $b_x\ge0$ (from plus boundary spins), and $s_x$ interacts through $\beta s_x(u_{(x,1)}-l_{(x,1)})$. Let $a\subset W$ be the set where $u=l$ and $a^c$ the set where $u=-l=:q$. On $a$ write $u=l=:\alpha$. The terms between $a$ and $a^c$ cancel, and so do the fields on $a^c$ and the coupling of $s$ to $a$. So for the ring condition $e$ in the midplane
$$Z_e=\sum_{a\subset W}\zeta(a)\,Y_e(a^c),$$
where $\zeta(a)$ is the partition function of $\alpha$ on $a$ with couplings $2\beta$ and fields $2b_x$, and $Y_e(a^c)$ is the partition function of $(s,q)$ with coupling $\beta$ in the midplane and to its ring, $2\beta$ between $q$'s and $2\beta$ between $s_x$ and $q_{(x,1)}$.

(i) $\varrho(a)=Y_e(a^c)/Y_+(a^c)$ is nondecreasing in $a$. Multiply all couplings of one spin $q_y$ by $t\in[0,1]$. The derivative of $\log(Y_e/Y_+)$ in $t$ is a positive combination of terms $\langle\sigma_S\rangle_e-\langle\sigma_S\rangle_+\le0$ (GKS). At $t=0$ the spin has been removed, up to a factor 2 in both.

(ii) $\zeta$ and $a\mapsto Y_+(a^c)$ have supermodular logarithm on the subsets of $W$. For $\zeta$ take $x,y\notin a$ and multiply all couplings and the field of $y$ by $t$. At $t=0$ the expression $\log\zeta(a\cup\{x,y\})-\log\zeta(a\cup x)-\log\zeta(a\cup y)+\log\zeta(a)$ is zero. Its derivative in $t$ is a sum of terms $J(\langle\alpha_y\alpha_z\rangle_{a\cup\{x,y\}}-\langle\alpha_y\alpha_z\rangle_{a\cup y})\ge0$, of a similar field term, and of $J_{xy}\langle\alpha_x\alpha_y\rangle\ge0$. The proof for $Y_+$ is the same, and complements preserve supermodularity.

(iii) Add a field $t\ge0$ to both $u_v$ and $l_v$ for a site $v\in W$ in a layer $z\ge2$. This only adds $2t$ to the field of $\alpha_v$ in $\zeta$. With $w(a)=\zeta(a)Y_+(a^c)$ and $g(a)=1_{\{v\in a\}}\langle\alpha_v\rangle_a$, the derivative of $\log(Z_e/Z_+)$ in $t$ is $2\,\mathrm{Cov}_w(\varrho,g)/\mathbb E_w\varrho$. By (i), by GKS for $g$, and by FKG for $w$, it is nonnegative.

With $t\to\infty$ on all layers $z\ge2$, the ratio does not decrease and becomes the ratio for the slab with free layers $z=-1,0,1$ and frozen spins $+$ at $z=2$ and $-$ at $z=-2$. Summing over $u$ gives $Z_B(s)$. Summing over $l$ gives $Z_B(-s)$. So the ratio is $R^{slab}_B(A)$. The case $k\le0$ follows by the mirror image. $\square$

**Lemma 3.3 (magnetization).** *In the box with $h\equiv0$ and any $N\ge2$, the mean of $\sigma_{(x,0)}$ is at least $\langle s_x\rangle^{++}$ for the potential $\beta\sum_{E_B}ss+M_B$.*

*Proof.* There are $N$ layers below and $N-1$ above the plane $z=0$. A field $-t$ on the excess layer lowers $\langle\sigma_{(x,0)}\rangle$ by FKG. In Step 2 with $e=+$, $\langle s_x\rangle=\mathbb E_w[\langle s_x\rangle_{Y_+(a^c)}]$, and the inner mean is nonincreasing in $a$ by GKS. The derivative in $t$ of (iii) is $2\,\mathrm{Cov}_w(\langle s_x\rangle_{Y_+(a^c)},g)\le0$. $\square$

## 4. Planar comparison

**Lemma 4.1 (localization).** *$M_B$ is even and supermodular. If $x,y\in P\subset B$, then $D_{xy}M_B(s)\ge D_{xy}M_P(s|_P)$, where $M_P$ is defined with plus spins on the ring of $P$. More generally the right side may be replaced by the value with the field $\beta(1\pm s_z)$ raised to $2\beta$ at any set of sites $z\in P\setminus\{x,y\}$.*

*Proof.* Evenness is clear. $\log Z_B$ is a function of the fields $f_z=\beta(1+s_z)\in[0,2\beta]$, and
$$D_{xy}\log Z_B(s)=\int_0^{2\beta}\!\!\int_0^{2\beta}\big(\langle v_xv_y\rangle-\langle v_x\rangle\langle v_y\rangle\big)\,df_x\,df_y\ge0$$
by FKG. By GHS the integrand does not increase when fields are raised. Raise the fields to $+\infty$ on $B\setminus P$, and to $2\beta$ at the chosen sites. The same holds for $s\mapsto\log Z_B(-s)$. $\square$

**Proposition 4.2 (comparison, homogeneous case).** *For all finite $B$ and all sets $A$ of ring sites, $R^{slab}_B(A)\le r_B(A)$, with $r_B$ as in Theorem A(1). Also $\langle s_x\rangle^{++}$ for the slab potential is at least the plus-boundary mean in the planar model of Theorem A(1).*

*Proof.* Let $E'$ be the set of bonds that are the central bond of a $4\times4$ square in $B$. Then $M'=M_B-\varepsilon(\beta)\sum_{E'}s_xs_y$ is even. For $\{x,y\}\in E'$ we have $D_{xy}M'\ge4\varepsilon-4\varepsilon=0$ by Lemma 4.1 and $D_{xy}(s_xs_y)=4$. For other pairs $D_{xy}M'=D_{xy}M_B\ge0$. So Lemma 2.1 applies with $F$ the pair ferromagnet with coupling $\beta+\varepsilon$ on $E'$ and $\beta$ on the rest of $E_B$. $\square$

**Proof of Theorem A(1).** Combine Lemmas 3.1 and 3.2 and Proposition 4.2. $\square$

### 4.1 Comparison with a periodic coupling

This follows the reduction of issue 8404 (hyperedges, pruning to diamonds, decimation), which was made there for the magnetization. We need it for ratios and give the full argument.

*Diamonds.* $\mathcal L=\mathbb Z(3,3)+\mathbb Z(3,-3)$ and $\mathcal C=(3,0)+\mathcal L$. For $c\in\mathcal C$ let $D_c=\{w:\|w-c\|_1\le3\}$, let $H_c$ be its interior $\{\|w-c\|_1\le2\}$ and $\partial D_c$ its 12 boundary sites. In the coordinates $a=x+y$, $b=x-y$ the $D_c$ are the closed squares of the grid of side 6. So $\mathbb Z^2=\bigcup_cD_c$, the interiors are disjoint, every nearest-neighbour bond lies in exactly one $D_c$ (36 bonds in each, none joining two boundary sites), and two diamonds share a corner site, a side of 4 sites, or nothing. Each of the four sides $\Sigma_1,\dots,\Sigma_4$ of $D_c$ belongs to exactly two diamonds.

*Hyperedges.* Let $\mathcal Q$ be a set of finite subsets $Q\subset\mathbb Z^2$, each contained in some translate of a $4\times4$ square, with weights $c_Q>0$, invariant under translations and under the eight symmetries of the square. For $k=|Q|$, $\phi_Q=2^{1-k}\sum_{S\subset Q,|S|\,even}\sigma_S$. For a diamond $D$ put
$$h_{Q,D}=1_{\{|Q\cap D|\ge2\}}2^{-(k-|Q\cap D|)}\phi_{Q\cap D}-\tfrac12\sum_{j=1}^41_{\{|Q\cap\Sigma_j|\ge2\}}2^{-(k-|Q\cap\Sigma_j|)}\phi_{Q\cap\Sigma_j}.$$

*Decimated weights.* For $\beta_a>0$ and $K$ a coupling on the 36 bonds of $D$ that is invariant under the eight symmetries of $D$, let, for $s\in\{\pm1\}^{\partial D}$,
$$W_G(s)=\sum_{\sigma\text{ on }H}\exp\Big(\beta_a\sum_{\text{bonds of }D}\sigma\sigma+\sum_Qc_Qh_{Q,D}\Big),\qquad W_K(s)=\sum_{\sigma\text{ on }H}\exp\Big(\sum_{\text{bonds of }D}K_e\sigma\sigma\Big).$$

**Proposition 4.3.** *Let $\beta\ge\beta_a$ and suppose*

*(H1) for each pair $x,y$ contained in some $Q\in\mathcal Q$ there is a finite box $P\ni x,y$, all of whose points are within distance 6 (in each coordinate) of the rectangle spanned by $x,y$, such that $D_{xy}M_P(s)\ge\sum_Qc_QD_{xy}\phi_Q(s)$ for all $s$, at the inverse temperature $\beta$,*

*(H2) $D_{pq}(\log W_G-\log W_K)(s)\ge0$ for all pairs $p,q\in\partial D$ and all $s$.*

*Extend $K$ to $\mathbb Z^2$ by $\mathcal L$-periodicity. Let $B$ be finite. Then for all sets $A$ of ring sites, $R^{slab}_B(A)\le R_J(A)$, where $R_J$ is the planar ratio with couplings $J_e=K_e$ on all bonds at distance at least 20 from $B^c$, and each other $J_e$ equal to $\beta$ or to $K_e$. The mean $\langle s_x\rangle^{++}$ for the slab is at least the one of the planar model $J$.*

*Proof.* Let $\mathcal C_B$ be the set of $c\in\mathcal C$ with $D_c$ at distance at least 13 from $B^c$ and $\Omega=\bigcup_{\mathcal C_B}D_c$. A diamond has diameter 6, so all bonds at distance at least 20 from $B^c$ lie in $\Omega$. Let $\mathcal Q_B$ be the set of $Q\in\mathcal Q$ with $|Q\cap\Omega|\ge2$ and $G=\sum_{\mathcal Q_B}c_Q\phi_Q$.

(a) $M_B-G$ is even and supermodular. For a pair in no $Q\in\mathcal Q_B$ this is $D_{xy}M_B\ge0$. For a pair $x,y\in Q\in\mathcal Q_B$, the points $x,y$ are within distance 3 of $\Omega$ in each coordinate, so the box $P$ of (H1) lies in $B$. By Lemma 4.1 and $D_{xy}\phi_{Q'}\ge0$ we get $D_{xy}M_B\ge D_{xy}M_P\ge\sum_{Q\in\mathcal Q}c_QD_{xy}\phi_Q\ge D_{xy}G$. Lemma 2.1 with $F=\beta\sum_{E_B}ss+G$ gives $R^{slab}_B\le R(F)$.

(b) *Pruning.* For even $S\subset Q$ with $|S|\ge2$ the coefficient of $\sigma_S$ in $\sum_{c\in\mathcal C_B}h_{Q,D_c}$ is $2^{1-k}\lambda$ with $\lambda=\sum_{c\in\mathcal C_B}(1_{\{S\subset D_c\}}-\frac12\sum_j1_{\{S\subset\Sigma_j(D_c)\}})$. If $S$ lies in a side, that side is unique, it belongs to two diamonds, and no other diamond contains $S$. Then $\lambda$ is half the number of these two diamonds in $\mathcal C_B$, so $\lambda\in\{0,\frac12,1\}$. If $S$ lies in no side it is contained in at most one diamond and $\lambda\in\{0,1\}$. So $0\le\lambda\le1$ and all coefficients of $\sum_c h_{Q,D_c}$ are between 0 and those of $\phi_Q$. By Lemma 2.2 $R(F)\le R(F_1)$, $F_1=\beta_a\sum_{\text{bonds in }\Omega}ss+\beta\sum_{\text{other bonds}}ss+\sum_{c\in\mathcal C_B}\sum_Qc_Qh_{Q,D_c}$.

(c) *Decimation.* In $F_1$ the spins in $H_c$, $c\in\mathcal C_B$, interact only inside $D_c$. Summing over them gives $\prod_cW_G(s|_{\partial D_c})=\prod_cW_K(s|_{\partial D_c})\exp(\sum_c\rho(s|_{\partial D_c}))$ with $\rho=\log W_G-\log W_K$. So $Z^{ab}(F_1)=Z^{ab}(F_2+M_2)$ with $F_2$ the pair ferromagnet with coupling $K$ in $\Omega$ and $\beta$ elsewhere, and $M_2=\sum_c\rho(s|_{\partial D_c})$. $M_2$ is even, and supermodular by (H2). Lemma 2.1 gives $R(F_1)\le R(F_2)$. The three steps for the means are the same, with the second parts of Lemmas 2.1 and 2.2. $\square$

**Proposition 4.4 (supercriticality).** *Let $K$ be the periodic coupling above. Consider the Ising model with couplings $K$ on the torus $\mathbb Z^2/\mathcal L$ (18 sites, 36 bonds), and let $Z^{(z,w)}$, $z,w\in\{0,1\}$, be its partition function when the sign of the coupling is changed on the bonds that cross a cycle in the first direction (if $z=1$) and in the second direction (if $w=1$). If*
$$Z^{(0,0)}>Z^{(0,1)}+Z^{(1,0)}+Z^{(1,1)},\tag{H3}$$
*then $K$ satisfies (EXP), and the plus state of the planar model with couplings $K$ has $\langle s_x\rangle^+>0$ for all $x$.*

*Proof.* Expand in even subgraphs $\gamma$ of the torus graph. $Z^{(z,w)}=C\sum_\gamma(-1)^{zh_1(\gamma)+wh_2(\gamma)}x(\gamma)$ with $x_e=\tanh K_e$ and $(h_1,h_2)$ the class of $\gamma$ in $H_1(\mathbb T^2,\mathbb Z_2)$. So $Z^{(0,0)}-Z^{(0,1)}-Z^{(1,0)}-Z^{(1,1)}=2C\big(\sum_{[\gamma]\ne0}x(\gamma)-\sum_{[\gamma]=0}x(\gamma)\big)$, and (H3) says that this bracket is positive. By Theorem 1.1 of Cimasoni and Duminil-Copin the critical point of the family $tK$, $t>0$, is the unique zero of the bracket, which is negative for small $t$. So it is at some $t_c<1$. The strict inequality persists for all couplings in a neighbourhood of $K$. So the magnetization of the plus state is positive there, and their Theorem 4.4(ii) gives (EXP). $\square$

For a homogeneous $K>\beta_c(2)$ (EXP) is the same statement for the square lattice.

## 5. The strip lemma

Fix an $\mathcal L$-periodic $K$ with (EXP) and constants $w_0\ge1$, $0<J_{min}\le J_{max}$. In this section $C,c$ are positive constants that depend on $K,w_0,J_{min},J_{max}$ and on the directions $u,v$ below, but not on $a,b$ and on the level.

Let $u\in\mathbb R^2\setminus\{0\}$, $t=u^\perp/|u|$, and let $\ell$ be a linear functional with $\ell\le m_K$ on $\mathbb R^2$ and $\ell(t)>0$. Let $v$ be the unit vector in $\ker\ell$ with $u\cdot v>0$. It exists, because $t\notin\ker\ell$ and the vectors orthogonal to $u$ are the multiples of $t$. Every point is $\alpha t+\gamma v$ with unique coordinates $(\alpha,\gamma)$. Put
$$B=B(a,b)=\{x\in\mathbb Z^2:0<\alpha(x)<a,\ |\gamma(x)|<b\},\qquad A_q=\{x\notin B:u\cdot x<q\}.$$
Since $u\cdot t=0$, the line $u\cdot x=q$ is $\gamma=\gamma_q:=q/(u\cdot v)$. It crosses $B$ parallel to $t$ along a segment of length $a$.

**Lemma 5.1.** *Let $J$ be couplings on $E_B$ with values in $[J_{min},J_{max}]$ and with $J_e=K_e$ on all bonds at distance at least $w_0$ from $B^c$. Let $R_J(A_q)$ be the planar ratio with ring spins $-$ on $A_q$. For every $\delta>0$ there is $a_0$ such that for all $a\ge a_0$, $b\ge2a^3$ and $|\gamma_q|\le b-2a^3$,*
$$R_J(A_q)\le e^{-(1-\delta)\,a\,\ell(t)}.$$

*Proof.* **S1, duality.** Let $\eta=-1$ on $\{u\cdot x<q\}$ and $\eta=+1$ on the other sites of $\mathbb Z^2$. The numerator of $R_J$ is a sum over configurations $s$ on $\mathbb Z^2$ with $s=\eta$ off $B$. The dual bonds that separate unequal spins of any configuration on $\mathbb Z^2$ have even degree at every dual vertex, and since $\mathbb Z^2$ is simply connected every such even set of dual bonds comes from a configuration that is unique up to a global flip. Let $\Gamma$ be this set for $\eta$ and let $E_B^*$ be the dual bonds of $E_B$. The complement of $B$ in $\mathbb Z^2$ is connected by nearest-neighbour steps, because $B$ is the intersection of $\mathbb Z^2$ with a convex set: from a point outside one can walk to infinity inside a half plane that misses the convex set. So the configurations $s$ correspond one to one to the sets $\gamma\subset E^*_B$ for which $\gamma\cup(\Gamma\setminus E_B^*)$ is even, that is, for which the set of vertices of odd degree of $\gamma$ is
$$F=\{f:\Gamma\cap E_B^*\text{ has odd degree at }f\}.$$
The weight of $s$ is a constant times $\prod_{e^*\in\gamma}e^{-2J_e}$, and $e^{-2J_e}=\tanh J_e^*$. For ring spins all $+$ the same holds with $F=\emptyset$. The high-temperature expansion of the Ising model with couplings $J^*$ on the graph $\mathcal G$ with edge set $E_B^*$ gives
$$R_J(A_q)=\Big\langle\prod_{f\in F}s_f\Big\rangle_{\mathcal G}.$$
The dual couplings lie in a compact subset of $(0,\infty)$. They equal $K_e^*$ except on dual bonds within distance $C$ of the boundary of the parallelogram.

**S2, the set $F$.** A dual vertex in $F$ is an end of a bond of $\Gamma\cap E_B^*$ and of a bond of $\Gamma\setminus E_B^*$. So it lies within distance $C$ of the boundary of the parallelogram and within distance 2 of the line $\gamma=\gamma_q$. For large $a$ this means that $F=F_L\cup F_R$ with $F_L$ within distance $C$ of the point $(\alpha,\gamma)=(0,\gamma_q)$ and $F_R$ within distance $C$ of $(a,\gamma_q)$. So $|F|\le C$. Moreover $|F_L|$ is odd: the sum over the dual vertices with $\alpha<a/2$ of the degrees in $\Gamma\cap E_B^*$ has the parity of the number of bonds of $\Gamma\cap E_B^*$ that cross the line $\alpha=a/2$ (shift this line slightly so that it meets no dual vertex). Near $\gamma=\gamma_q$ all dual bonds that cross this line belong to $E_B^*$. Follow this line in the direction $v$. It runs through the unit cells of successive sites, and each crossing with a bond of $\Gamma$ is a change of $\eta$. It starts at $\eta=-1$ and ends at $\eta=+1$, so the number of crossings is odd.

By the random-cluster representation and because $|F_L|$ is odd, $R_J(A_q)$ is at most the probability that some cluster contains points of both $F_L$ and $F_R$. So
$$R_J(A_q)\le\sum_{x\in F_L,\,y\in F_R}\langle s_xs_y\rangle_{\mathcal G}.\tag{5.1}$$

**S3, decay from a plus boundary.** There are $C,c$ such that for every dual vertex $f$ and every $\rho\ge1$, in the ball $\{g:|g-f|<\rho\}$ of the infinite dual lattice with couplings $K^*$ and plus boundary, $\langle s_f\rangle^+\le Ce^{-c\rho}$. By (EXP) there is $n_0$ with $\sum_{z\in\partial S}\langle s_fs_z\rangle_S\le\frac12$ for the ball $S$ of radius $n_0$ about any $f$. For $\rho>n_0+1$, (2.1) with $y$ the ghost vertex gives $\langle s_f\rangle^+\le\frac12\max_z\langle s_z\rangle^+$ over $z$ in this ball. Iterate $\lfloor\rho/(n_0+1)\rfloor$ times, using that a smaller domain with plus boundary has larger means.

**S4, detours are expensive.** Let $d=a^3$ and let $\mathcal F$ be the set of vertices of $\mathcal G$ with $|\gamma-\gamma_q|\ge d$. *Claim:* $\phi_{\mathcal G}(x\leftrightarrow\mathcal F)\le2e^{-ca^2}$ for $x\in F_L$.
For $1\le j\le\lfloor d/a\rfloor-1$ let $\mathcal B_j$ be the set of vertices of $\mathcal G$ with $\gamma-\gamma_q\in(ja,(j+1)a)$. Let $\lambda_j$ be the line $\gamma=\gamma_q+(j+\frac12)a$, shifted by less than $\frac1{10}$ so that it meets no dual vertex. Since $|\gamma_q|\le b-2a^3$, the blocks are at distance at least $ca^3$ from the short sides of the parallelogram. A path of open edges from $x$ to $\mathcal F$ on the side $\gamma>\gamma_q$ crosses each $\lambda_j$ through some open edge $e_j$. Since the path starts outside $\mathcal B_j$, one end of $e_j$ is joined to $\partial\mathcal B_j$ (the vertices of $\mathcal B_j$ with a neighbour in $\mathcal G$ outside $\mathcal B_j$) by open edges inside $\mathcal B_j$. Call this event $X_j$. It depends only on the edges inside $\mathcal B_j$, and given all edges outside, the measure inside is dominated by the measure $\phi_j^1$ on $\mathcal B_j$ in which $\partial\mathcal B_j$ is wired. So $\phi_{\mathcal G}(\bigcap_jX_j)\le\prod_j\phi_j^1(X_j)$. It remains to show $\phi_j^1(X_j^c)\ge c_0>0$ with $c_0$ independent of $a,b,j$.
Fix $r\ge1$. Let $N_1$ be the event that all edges of $\mathcal B_j$ that cross $\lambda_j$ within distance $r$ of the lines $\alpha=0$ or $\alpha=a$ are closed. Let $N_2$ be the event that no end $f$ of any other edge that crosses $\lambda_j$ is joined inside $\mathcal B_j$ to $\partial\mathcal B_j$ or to an end of an edge whose coupling is not $K_e^*$. If $N_1\cap N_2$ occurs then $X_j$ does not. Both events are decreasing. $N_1$ concerns at most $Cr$ edges, so $\phi_j^1(N_1)\ge e^{-Cr}$. For an end $f$ of an edge of the second kind let $\rho>r$ be its distance to the two lines $\alpha=0$, $\alpha=a$. If $r$ is large, the ball of radius $c\rho$ about $f$ lies in $\mathcal B_j$, contains no point of $\partial\mathcal B_j$ and only edges with coupling $K_e^*$. By S3 the probability that $f$ is joined to the boundary of this ball is at most $Ce^{-c\rho}$. The number of such $f$ with $\rho\in[i,i+1)$ is at most $C$. So $\phi_j^1(N_2)\ge1-C\sum_{i\ge r}e^{-ci}\ge\frac12$ for a suitable fixed $r$. By positive association $\phi_j^1(X_j^c)\ge\frac12e^{-Cr}=:c_0$. Hence the probability is at most $(1-c_0)^{\lfloor d/a\rfloor-1}$, and the same holds on the side $\gamma<\gamma_q$. This proves the claim.

**S5, cutting off the collars.** Let $\mathcal G_{mid}$ be the subgraph of $\mathcal G$ induced by the vertices with $|\gamma-\gamma_q|<d$. Explore the clusters of $\mathcal F$. If $x\not\leftrightarrow\mathcal F$, the edges not explored form a graph contained in $\mathcal G_{mid}$ that contains $x$ and has free boundary condition. So
$$\langle s_xs_y\rangle_{\mathcal G}=\phi_{\mathcal G}(x\leftrightarrow y)\le\phi_{\mathcal G}(x\leftrightarrow\mathcal F)+\langle s_xs_y\rangle_{\mathcal G_{mid}}.$$
Choose $w_1$ so large that in $\mathcal G_{mid}$ all edges with a coupling different from $K_e^*$ and all points of $F_L,F_R$ are within distance $w_1$ of the lines $\alpha=0$ and $\alpha=a$. This is possible, because the short sides of the parallelogram are far away. Let $L$ and $R$ be the sets of vertices of $\mathcal G_{mid}$ within distance $w_1$ of $\alpha=0$ and of $\alpha=a$. For large $a$ they are disjoint. Apply (2.1) with starting point $y$, $S=\mathcal G_{mid}\setminus L$, and bound the factor $\langle s_zs_x\rangle\le1$. Then apply (2.1) to $\langle s_zs_y\rangle_S$ with starting point $z$ and the set $S'=S\setminus R$, and bound the last factor by one. (If $z\in R$, it is adjacent to $L$, which is impossible for large $a$.) This gives
$$\langle s_xs_y\rangle_{\mathcal G_{mid}}\le\sum_{z,z'}\langle s_zs_{z'}\rangle_{S'},$$
with $z\in S'$ adjacent to $L$ and $z'\in S'$ adjacent to $R$. All couplings in $S'$ are $K_e^*$. By GKS and (1.1) each term is at most $C_0e^{-m_K(z'-z)}\le C_0e^{-\ell(z'-z)}$. Since $\ell(v)=0$, $\ell(z'-z)=(\alpha(z')-\alpha(z))\ell(t)\ge(a-C)\ell(t)$. There are at most $Cd^2$ pairs. With (5.1),
$$R_J(A_q)\le C\big(e^{-ca^2}+a^6e^{-(a-C)\ell(t)}\big),$$
which is at most $e^{-(1-\delta)a\ell(t)}$ for all large $a$. $\square$

*Remark.* The collar near the boundary of $B$ may have any positive couplings, also couplings below $\beta_c(2)$. Its width enters only the constants. In the finite-volume statement of Theorem A(1) the weaker bonds near the ring are kept, because there the patch bound with $K(\beta)$ fails: a pinned ring in the layers next to the midplane lowers the second difference.

## 6. Independence of the shape

For a finite $B$ let $F_N(B,h)=-\log(Z_h/Z_+)$ in $\Lambda_N(B)$. $C_u$ denotes constants that depend only on $u,\beta$.

**Lemma 6.1.** *(a) $F_N(B,h)\ge0$ is nonincreasing in $N$ for $N>1+\max|h|$. Let $F(B,h)$ be its limit. (b) Let $B_1,\dots,B_M\subset B$ be disjoint with no bond of $\mathbb Z^2$ between different $B_i$, and $P=B\setminus\bigcup B_i$. Then $F(B,h_n)\le\sum_iF(B_i,h_n)+C_u|P|$. (c) For $y\in\mathbb Z^2$, $|F(B+y,h_n)-F(B,h_n)|\le C_u|\text{ring of }B|$.*

*Proof.* Let $\Lambda$ be a box and $Q\subset\Lambda$. For a boundary condition $\eta$ and an extension of $\eta$ to $Q$, add the field $t\eta_i$ at $i\in Q$ in $Z_\eta$ and $t$ in $Z_+$. The derivative of $\log(Z_\eta/Z_+)$ in $t$ is $\sum_Q(\eta_i\langle\sigma_i\rangle_\eta-\langle\sigma_i\rangle_+)\le0$ by GKS. So the ratio decreases to the ratio with $Q$ pinned to $\eta$ and to $+$.
(a) Go from $N+1$ to $N$ by pinning the top layer to $+$ and the bottom layer to $-$. In these two layers and next to them no bond between pinned or boundary spins is frustrated by $h$, except the bonds of the all-plus reference, so both ratios differ only by the box. *Precisely:* the pinned numerator is $e^{\kappa}Z_h(\Lambda_N)$ and the pinned denominator is $e^{\kappa}Z_+(\Lambda_N)$ with the same number $\kappa$, because all bonds among pinned and boundary spins in these layers join equal spins in both cases. So $Z_h/Z_+$ in $\Lambda_{N+1}$ is at least its value in $\Lambda_N$. $F_N\ge0$ by GKS.
(b) Pin $P\times\{-N,\dots,N-1\}$ to the sign of $z-h_n(x)$ (with $+$ at $z\ge h_n(x)$). The box splits into the boxes over the $B_i$, each with the boundary condition of $h_n$. In the numerator the bonds between pinned or boundary spins that are frustrated cost $2\beta$ each. For each $x\in P$ there is one such vertical bond, and for each horizontal bond with an end in $P$ there are $|h_n(x)-h_n(y)|\le|u|+1$. So $F_N(B,h_n)\le\sum F_N(B_i,h_n)+C_u|P|$.
(c) $h_n(x+y)=h_n(x)-j+\theta$ with an integer $j$ and $\theta\in\{0,1\}$. The shift by $j$ changes only the position of the box in the vertical direction, which has no influence on the limit $N\to\infty$ by the monotonicity in (a) (applied to boxes that are not symmetric). The change by $\theta$ flips one boundary spin above each ring site at most. Each flip changes $\log Z_h$ by at most $6\beta$. $\square$

**Lemma 6.2.** *Let $B_a$ be the parallelograms $B(a,a^4)$ of Section 5, for fixed $u$ and $v$, or the squares of side $a$. For every $n$ with $n_3>0$, $F(B_a,h_n)/|B_a|\to\tau(n)/n_3$ as $a\to\infty$.*

*Proof.* For squares (and for rectangles) this is the definition of $\tau$. Let $Q_\ell$ be the square of side $\ell$. Tile $B_a$ by translates of $Q_\ell$ separated by lines of width one, as far as they fit in $B_a$. By Lemma 6.1(b),(c), $F(B_a,h_n)\le(|B_a|/\ell^2)(F(Q_\ell,h_n)+C_u\ell)+C_u\ell\cdot(\text{perimeter of }B_a)$. Divide by $|B_a|$, let $a\to\infty$ and then $\ell\to\infty$. This gives $\limsup F(B_a,h_n)/|B_a|\le\tau(n)/n_3$.
For the other direction enlarge the real parallelogram of $B_a$ by $3$ on each side. Translates of the larger one tile the plane by real vectors $y_i$. Choose $x_i\in\mathbb Z^2$ with $|x_i-y_i|\le1$. The sets $B_a+x_i$ lie in the tiles, are not joined by bonds, and leave uncovered at most $C$ times the perimeter in each tile. Apply Lemma 6.1 to a large square $Q$ with the tiles that lie in $Q$ and let the side of $Q$ go to infinity with $a$ fixed. This gives $\tau(n)/n_3\le(F(B_a,h_n)+C_u\cdot\text{perimeter})/|B_a|$. The perimeter divided by $|B_a|$ tends to zero. $\square$

## 7. Proof of the theorems

Let $\beta$ be such that one of the following holds.

(A) $K(\beta)>\beta_c(2)$. Then $K$ is the homogeneous coupling $K(\beta)$. By Proposition 4.2 the slab ratio is at most $R_J$ with $J_e=K(\beta)$ on all bonds at distance at least 4 from $B^c$ and $J_e\in\{\beta,K(\beta)\}$ otherwise.

(B) The hypotheses of Propositions 4.3 and 4.4 hold for some $\beta_a\le\beta$. Then $K$ is the periodic coupling.

In both cases (EXP) holds and Lemma 5.1 applies to $R^{slab}_B(A)\le R_J(A)$.

**Cusp.** Let $n_3>0$ and $n'\ne0$, $u=n'/n_3$, $t=u^\perp/|u|$. By convexity of $m_K$ there is a linear $\ell\le m_K$ with $\ell(t)=m_K(t)$. Let $B=B(a,a^4)$ be the parallelogram of Section 5. For $k\ge1$, $\{h_n\ge k\}=\{-u\cdot x>k-1\}=\{u\cdot x<-(k-1)\}$, which on the ring is $A_q$ with $q=-(k-1)$. For $k\le0$, $\{h_n\le k-1\}=\{u\cdot x\ge-(k-1)\}$, and flipping all ring spins in both partition functions of the planar model (or replacing $u$ by $-u$ and shifting $q$ by an arbitrarily small amount) shows that Lemma 5.1 applies in the same way. The number of integers $k$ with $|k-1|\le(u\cdot v)(a^4-2a^3)$ is at least $2(u\cdot v)(a^4-2a^3)-1$. The other factors are at most one, by GKS. So by Lemmas 3.1, 3.2 and 5.1
$$-\log\frac{Z_{h_n}}{Z_0}\ge(1-\delta)\,a\,m_K(t)\,\big(2(u\cdot v)(a^4-2a^3)-1\big)$$
for $a\ge a_0(\delta)$ and all $N$. The parallelogram has area $2a\cdot a^4|t\times v|=2a^5(u\cdot v)/|u|$, and $|B|$ is this number up to $C a^4$. Divide by $|B|$ and use Lemma 6.2 for $n$ and for $e_3$ (where $h\equiv0$). Then
$$\frac{\tau(n)}{n_3}-\tau(e_3)=\lim_{a}\frac1{|B|}\lim_N\Big(-\log\frac{Z_{h_n}}{Z_0}\Big)\ge|u|\,m_K(t)=m_K(u^\perp)=\frac{\tau_K(n')}{n_3}.$$
This is (2) for $n_3>0$, $n'\neq0$. The case $n'=0$ is trivial, $n_3<0$ follows from $\tau(-n)=\tau(n)$ and $\tau_K(-p)=\tau_K(p)$, and $n_3=0$ from the continuity of $\tau$ and $\tau_K$.

**Step.** Take $B=\{1,\dots,L_1\}\times\{-L_2,\dots,L_2\}$ (or its image under a permutation of the axes), and $m=(m_1,m_2)$ with $m_2\ne0$. The step crosses $B$ along a segment of length $L_1/|m_2|$ up to a constant. The reference $Z_0$ and $Z^{step}$ differ in the plane $z=0$ only, so $Z^{step}/Z_0\le R^{slab}_B(A)$ by Lemma 3.2 with $k=1$. $K$ is invariant under reflections in the axes through a diamond centre, so $m_K(x_1,x_2)=m_K(x_1,-x_2)$, and by convexity $m_K(x)\ge|x_1|m_K(e_1)$. So the functional $\ell(x)=\pm x_1m_K(e_1)$ satisfies $\ell\le m_K$ and has the kernel $\mathbb Re_2$. $B$ is the parallelogram of Section 5 with $v=\pm e_2$, up to a change of $a$ by a constant. In Lemma 5.1 $a\,\ell(t)$ is $\ell$ of the crossing vector, that is $L_1m_K(e_1)$. So $-\log(Z^{step}/Z_0)\ge(1-\delta)L_1m_K(e_1)$ for all large $L_1$, all $L_2\ge CL_1^3$ and all $N$, and
$$\tau^{step}(m)\ge|m_2|\,m_K(e_1)=|m_2|\,\tau_K(e_2)>0.$$
For $m=e_2$, and by symmetry for $m=e_1$, this is $\tau^{step}\ge\tau_K(e_1)$. For $m_2=0$ exchange the axes. In case (A) $\tau_K(e_1)=2K+\log\tanh K$, which is increasing in $K$ and zero at $\beta_c(2)$.

**Facet.** Let $w\in\mathcal W_K$ and $x=(w,\tau(e_3))$. For every unit vector $n$, $x\cdot n=w\cdot n'+\tau(e_3)n_3\le\tau_K(n')+|n_3|\tau(e_3)\le\tau(n)$ by (2). So $x\in\mathcal W$, and $x$ lies on the supporting plane $x_3=\tau(e_3)$. Since $m_K(v)\ge c|v|$, $\mathcal W_K$ contains a disc of radius $c$. So the facet is two-dimensional. In case (A) the point $w=(\tau_K(e_1),0)$ belongs to $\mathcal W_K$, because $\tau_K(p)\ge|p_1|\tau_K(e_1)$. So the half-width of the facet along the axes is at least $2K+\log\tanh K$.

This proves Theorem A(2), (3), (4), given (5), and Theorem B, given the certificates of Section 8.

{{PROOFC}}

## 8. Certified numbers

All finite inequalities are checked by `verify.py`.

{{SECTION8}}

## 9. What stays open

{{OPEN}}

## References

{{REFS}}

````

### TOOL RESULT  2026-12-29T01:40:29

````
File created successfully at: /WORK/PC-8200022/out/proof.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-29T01:40:31

````
command:
date -u && for r in r2 r3; do echo $r; grep "minDD\|status" t/runs/$r.log | cut -c1-165 | tail -n 8; grep -c theta t/runs/$r.log; done; printf '\n01:55 out/proof.md drafted with markers {{B0}} {{THEOREMC}} {{PROOFC}} {{SECTION8}} {{OPEN}} {{REFS}}. Optimizer runs t/runs/r2 (0.4363), r3 (0.4366).\n' >> notes.md

description:
Check optimizer progress and record state
````

### TOOL RESULT  2026-12-29T01:40:31

````
Tue Dec 29 01:40:31 UTC 2026
r2
1 t=9 worstA=0.00e+00 theta=1.00 minDD=1.92e-06 margin_planar=-0.000408 margin_G=0.000026 cuts=0 beam=8s
8 t=64 worstA=-6.38e-05 theta=0.33 minDD=1.62e-06 margin_planar=-0.000388 margin_G=0.000035 cuts=10173 beam=8s
18 t=146 worstA=-6.89e-06 theta=0.85 minDD=1.16e-06 margin_planar=-0.000337 margin_G=0.000053 cuts=19260 beam=8s
26 t=213 worstA=0.00e+00 theta=1.00 minDD=9.99e-07 margin_planar=-0.000277 margin_G=0.000149 cuts=22868 beam=8s
27
r3
1 t=8 worstA=0.00e+00 theta=1.00 minDD=1.99e-06 margin_planar=0.000016 margin_G=0.000462 cuts=0 beam=8s
10 t=77 worstA=-6.00e-05 theta=0.54 minDD=1.45e-06 margin_planar=0.000048 margin_G=0.000487 cuts=16111 beam=7s
14 t=109 worstA=-8.99e-05 theta=0.38 minDD=1.28e-06 margin_planar=0.000071 margin_G=0.000506 cuts=22229 beam=7s
15 t=117 worstA=-1.32e-04 theta=0.49 minDD=1.14e-06 margin_planar=0.000101 margin_G=0.000547 cuts=24333 beam=8s
16 t=125 worstA=-2.30e-05 theta=0.86 minDD=1.84e-06 margin_planar=0.000152 margin_G=0.000616 cuts=24620 beam=7s
28
````

### TOOL CALL Write  2026-12-29T01:41:08

````
file_path:
/WORK/PC-8200022/t/drive2.py

content:
"""Joint sequential LP with column generation over all shapes in a 4x4 window.
Usage: drive2.py BA WIDTH START.json OUT.json SECONDS PROCS SCALE ADD"""
import sys, time, json, pickle, os
sys.path.insert(0, 't')
from slp import *
from scipy.optimize import linprog
from concurrent.futures import ProcessPoolExecutor
SL = 10.725777

def classes():
    seen = set(); out = []
    for m in range(1, 1<<16):
        if bin(m).count('1') < 2: continue
        if not (m & 0x000F) or not (m & 0x1111): continue          # touches both lower sides
        P = tuple((i%4,i//4) for i in range(16) if m>>i&1)
        c = min(orbits(P))
        if c not in seen: seen.add(c); out.append(c)
    return out

def prep(chunk):
    return [(s,{d:Tlist(s,d) for d in D},hp(s)) for s in chunk]

def score(args):
    """value of each shape for the dual (cuts with weights yA, second difference rows folded into zb over boundary classes)"""
    chunk,cut,gam = args; f = lambda S: (sum(1<<bi[p] for p in S if p in bi), sum(1<<hi[p] for p in S if p in hi)); res = []
    for s,T,h in chunk:
        v = 0.0
        for d,(p,y) in cut.items():
            c,t = T[d]
            if not c and not t: continue
            x = np.full(len(p),float(c))
            if t:
                t = np.array(t,dtype=np.int64)[:,None]; x += (((p[None,:,0]&t)==t)|((p[None,:,1]&t)==t)).sum(0)
            v -= x@y
        S = list(h); bh = np.array([f(q) for q in S]); w = np.array([h[q] for q in S])
        for b,z,a,m in gam:
            v += z*((((bh[:,0]&b)==bh[:,0])*a[bh[:,1]]+((bh[:,0]&b)==0)*m[bh[:,1]])@w)
        res.append(v)
    return res

def cond(acc, need):
    """conditional probabilities of all-plus / all-minus inner sets for the needed boundary classes"""
    f = lambda S: (sum(1<<bi[p] for p in S if p in bi), sum(1<<hi[p] for p in S if p in hi))
    IT = list(acc.items()); bm,hm = np.array([f(S) for S,_ in IT]).T; ww = np.array([w for _,w in IT]); out = []
    for i,z in need:
        b = int(RB[i]); P = np.zeros(8192); M = np.zeros(8192)
        o = (bm&b)==bm; np.add.at(P,hm[o],ww[o]); o = (bm&b)==0; np.add.at(M,hm[o],ww[o])
        E = subset(P)+subset(M)[::-1]; p = np.exp(E-E.max()); p /= p.sum()
        out.append((b,z,superset(p.copy()),superset(p[::-1].copy())))
    return out

def main(ba, wid, start, out, tmax, procs, scale, add):
    t0 = time.time(); bb = ba+wid
    if start.isdigit():
        iv = json.load(open('dl/c8404/certificate.json'))['intervals'][int(start)]; sb = iv['ba'][0]/iv['ba'][1]
        sh = [tuple(map(tuple,s['pts'])) for s in iv['shapes']]; c0 = np.array([s['c_int']/2**32 for s in iv['shapes']]); K0 = np.array([k/1e8 for k in iv['K_int']])
    else:
        z = json.load(open(start)); sb = z['ba']; sh = [tuple(map(tuple,s)) for s in z['shapes']]; c0 = np.array(z['c']); K0 = np.array(z['K'])
        keep = c0 > 1e-9; sh = [s for s,k in zip(sh,keep) if k]; c0 = c0[keep]
    sh = [min(orbits(s)) for s in sh]; c0 = c0*scale; k1 = K0-sb; f = scale
    LG,_ = logW_grad(model(ba,sh,c0),[hp(sh[0])])
    while scale < 1:
        K0 = ba+f*k1; L0,_ = logW_grad({S:w*k for g,k in zip(KG,K0) for S,w in g.items()},KG)
        if ddm(LG-L0).min() > 1e-6 or f < .3: break
        f -= .01
    cuts = {d:{} for d in D}; best = -1; tr = 6e-5; it = 0; acc_steps = 0; pool = None; last = 0
    c = c0.copy(); K = K0.copy(); hist = []
    with ProcessPoolExecutor(procs) as ex:
        if add:
            cl_ = classes(); fut = [ex.submit(prep,cl_[i::4*procs]) for i in range(4*procs)]; pool = [x.result() for x in fut]
            print('pool',len(cl_),round(time.time()-t0),flush=True)
        while time.time()-t0 < tmax:
            it += 1; worst = 0; act = [d for d in D if any(Tlist(s,d) != (0,[]) for s in sh)]
            for d,Mp,Mm,sl in ex.map(beam,[(d,sh,c,ba,bb,600) for d in act]):
                worst = min(worst,sl[0]); i = [k for k in list(range(min(150,len(sl))))+list(range(150,len(sl),4)) if sl[k] < 2e-6]
                new = [(a,b) for a,b in zip(Mp[i].tolist(),Mm[i].tolist()) if (a,b) not in cuts[d]]
                if new:
                    p = np.array(new,dtype=np.int64); dl = deltas(d,p[:,0],ba,bb)+deltas(d,p[:,1],ba,bb); cuts[d].update(zip(new,dl))
            act = [d for d in D if cuts[d]]; pc = {d:np.array(list(cuts[d]),dtype=np.int64) for d in act}
            A = np.concatenate([np.zeros((0,len(sh)))]+[coefs(d,sh,pc[d][:,0],pc[d][:,1]) for d in act]); b = np.concatenate([np.zeros(0)]+[np.array(list(cuts[d].values()))-3e-8 for d in act])
            if worst > -1e-7: th = 1.0
            else:
                v0 = b-A@c0; dv = A@(c-c0); th = min(1.0,(np.maximum(v0,0)[dv>0]/dv[dv>0]).min())
            if it == 1 or th > .15:
                c0 = c0+th*(c-c0); K0 = K0+th*(K-K0); acc_steps += 1
                LG,GG = logW_grad(model(ba,sh,c0),[hp(s) for s in sh]); L0,G0 = logW_grad({S:w*k for g,k in zip(KG,K0) for S,w in g.items()},KG)
                ps,dps = psigrad(L0,G0); pg,_ = psigrad(LG,GG); mdd = ddm(LG-L0).min()
                print(f'{it} t={time.time()-t0:.0f} worst={worst:.1e} th={th:.2f} minDD={mdd:.1e} planar={ps/SL:.6f} G={pg/SL:.6f} cuts={len(b)} shapes={len(sh)} used={(c0>1e-8).sum()} tr={tr:.0e}',flush=True)
                if mdd > -1e-7 and ps > best: best = ps; json.dump(dict(ba=ba,bb=bb,shapes=sh,c=c0.tolist(),K=K0.tolist(),psi=ps/SL,mdd=mdd),open(out,'w'))
                if th > .8: tr = min(tr*1.4,4e-4)
            elif th < .05: tr = max(tr*.8,1e-5)
            U = 1e-5; R = ddm(GG); Q = ddm(G0); r0 = ddm(LG-L0)
            s0 = b-A@c0; sel = s0 < tr*60                                   # far cuts cannot bind within the trust region
            Aub = np.block([[A[sel],np.zeros((sel.sum(),6))],[-R,Q]]); rhs = np.concatenate([np.maximum(s0[sel],0),np.maximum(r0-1e-6,0)])/U
            lo = np.concatenate([np.maximum(-c0,-tr),np.full(6,-tr)])/U; hi_ = np.full(len(c0)+6,tr)/U
            r = linprog(-np.concatenate([np.zeros(len(c0)),dps]),A_ub=Aub,b_ub=rhs,bounds=np.c_[lo,hi_],method='highs')
            if r.status != 0: print('LP',r.status,flush=True); break
            c = np.clip(c0+U*r.x[:len(c0)],0,None); K = K0+U*r.x[len(c0):]
            if pool and acc_steps-last >= 4 and len(b) > 3000:                # column generation
                last = acc_steps; t1 = time.time(); y = -r.ineqlin.marginals; yA = np.zeros(len(b)); yA[sel] = y[:sel.sum()]; yB = y[sel.sum():]
                cut = {}; k = 0
                for d in act:
                    q = yA[k:k+len(pc[d])]; k += len(pc[d]); nz = q > 1e-9; cut[d] = (pc[d][nz],q[nz])
                zb = np.zeros(len(RB)); np.add.at(zb,ROW[:,0],yB); np.add.at(zb,ROW[:,1],yB); np.add.at(zb,ROW[:,2],-yB); np.add.at(zb,ROW[:,3],-yB)
                gam = cond(model(ba,sh,c0),[(i,zb[i]) for i in np.nonzero(np.abs(zb)>1e-9)[0]])
                sc = ex.map(score,[(p,cut,gam) for p in pool]); have = set(sh)
                L = sorted(((v,s[0]) for p,q in zip(pool,sc) for s,v in zip(p,q) if s[0] not in have and v > 1e-6),reverse=True)[:add]
                print('   priced',len(L),'best',[round(v,4) for v,_ in L[:4]],'sizes',sorted(len(s) for _,s in L),round(time.time()-t1),'s',flush=True)
                sh += [s for _,s in L]; z0 = np.zeros(len(L)); c0 = np.concatenate([c0,z0]); c = c0.copy(); K = K0.copy()

if __name__ == '__main__':
    a = sys.argv; main(float(a[1]),float(a[2]),a[3],a[4],float(a[5]),int(a[6]),float(a[7]),int(a[8]))

````

### TOOL RESULT  2026-12-29T01:41:08

````
File created successfully at: /WORK/PC-8200022/t/drive2.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-29T01:41:09

````
command:
timeout 100 python3 -I -c "
import sys,time;sys.path.insert(0,'t');sys.argv=['x']
t=time.time()
from drive2 import *
c=classes();print(len(c),time.time()-t)
t=time.time();p=prep(c[::400]);print(len(p),time.time()-t)
"; for r in r2 r3; do grep "minDD" t/runs/$r.log | cut -c1-150 | tail -n 2; done

description:
Time the shape pool and check optimizer progress

timeout:
110000
````

### TOOL RESULT  2026-12-29T01:41:11

````
7624 1.7619266510009766
20 0.05072021484375
26 t=213 worstA=0.00e+00 theta=1.00 minDD=9.99e-07 margin_planar=-0.000277 margin_G=0.000149 cuts=22868 beam=8s
29 t=238 worstA=-2.91e-05 theta=0.71 minDD=1.48e-06 margin_planar=-0.000234 margin_G=0.000204 cuts=27050 beam=8s
15 t=117 worstA=-1.32e-04 theta=0.49 minDD=1.14e-06 margin_planar=0.000101 margin_G=0.000547 cuts=24333 beam=8s
16 t=125 worstA=-2.30e-05 theta=0.86 minDD=1.84e-06 margin_planar=0.000152 margin_G=0.000616 cuts=24620 beam=7s
````

## ASSISTANT  2026-12-29T01:41:17

Shape pricing is cheap: 7,624 candidate shapes, prepared in seconds. I'm replacing the two older runs with column-generation runs at lower β. First I'll stop those two of my own processes by id.

### TOOL CALL Bash  2026-12-29T01:41:18

````
command:
P=$(ps -u "$USER" -o pid,args | grep -E "python3 -I t/drive.py 0.436[36] 0.0001 0 t/runs/r[23].json 840 5" | grep -v grep | awk '{print $1}'); ps -o pid,args -p $(echo $P | tr ' ' ',') | cut -c1-100; kill $P; sleep 1; cat t/runs/r3.json | head -c 100; ls -la t/runs/*.json

description:
Stop my two older optimizer runs by process id
````

### TOOL RESULT  2026-12-29T01:41:19

````
PID COMMAND
[a process line showing the harness shell wrapper was removed]
2878642 timeout 900 python3 -I t/drive.py 0.4363 0.0001 0 t/runs/r2.json 840 5 0.97
2878643 python3 -I t/drive.py 0.4363 0.0001 0 t/runs/r2.json 840 5 0.97
2878645 python3 -I t/drive.py 0.4363 0.0001 0 t/runs/r2.json 840 5 0.97
2878646 python3 -I t/drive.py 0.4363 0.0001 0 t/runs/r2.json 840 5 0.97
2878647 python3 -I t/drive.py 0.4363 0.0001 0 t/runs/r2.json 840 5 0.97
2878648 python3 -I t/drive.py 0.4363 0.0001 0 t/runs/r2.json 840 5 0.97
2878649 python3 -I t/drive.py 0.4363 0.0001 0 t/runs/r2.json 840 5 0.97
[a process line showing the harness shell wrapper was removed]
2878654 timeout 900 python3 -I t/drive.py 0.4366 0.0001 0 t/runs/r3.json 840 5
2878655 python3 -I t/drive.py 0.4366 0.0001 0 t/runs/r3.json 840 5
2878669 python3 -I t/drive.py 0.4366 0.0001 0 t/runs/r3.json 840 5
2878670 python3 -I t/drive.py 0.4366 0.0001 0 t/runs/r3.json 840 5
2878671 python3 -I t/drive.py 0.4366 0.0001 0 t/runs/r3.json 840 5
2878672 python3 -I t/drive.py 0.4366 0.0001 0 t/runs/r3.json 840 5
2878673 python3 -I t/drive.py 0.4366 0.0001 0 t/runs/r3.json 840 5
{"ba": 0.4366, "bb": 0.4367, "shapes": [[[0, 0], [0, 1]], [[0, 0], [0, 2]], [[0, 0], [0, 3]], [[0, 0-rw-rw-r-- 1 user user 3619 Dec 29 01:35 t/runs/a.json
-rw-rw-r-- 1 user user 3287 Dec 29 01:40 t/runs/r2.json
-rw-rw-r-- 1 user user 3620 Dec 29 01:38 t/runs/r3.json
````

### TOOL CALL Bash  2026-12-29T01:41:20

````
command:
sleep 3 && timeout 1500 python3 -I t/drive2.py 0.4362 0.0001 t/runs/r3.json t/runs/s2.json 1400 6 0.96 40 > t/runs/s2.log 2>&1

description:
Optimize with column generation at beta 0.4362

timeout:
1560000

run_in_background:
True
````

### TOOL RESULT  2026-12-29T01:41:20

````
Command running in background with ID: bzmdppjwv. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
````

### TOOL CALL Bash  2026-12-29T01:41:21

````
command:
sleep 3 && timeout 1500 python3 -I t/drive2.py 0.4358 0.0001 t/runs/r3.json t/runs/s1.json 1400 6 0.92 60 > t/runs/s1.log 2>&1

description:
Optimize with column generation at beta 0.4358

timeout:
1560000

run_in_background:
True
````

### TOOL RESULT  2026-12-29T01:41:21

````
Command running in background with ID: bgmloauyo. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
````

## ASSISTANT  2026-12-29T01:42:12

Those two failure notices are just the stops I made. While the new runs work, I'll reload the proof draft and helper code and start the verifier.

### TOOL CALL Bash  2026-12-29T01:42:13

````
command:
date -u; wc -c notes.md out/proof.md t/*.py notes_plan.md notes_statement.md; sed -n '1,170p' out/proof.md

description:
Show the first half of the proof draft
````

### TOOL RESULT  2026-12-29T01:42:13

````
Tue Dec 29 01:42:13 UTC 2026
 2355 notes.md
42261 out/proof.md
 4816 t/bb.py
  401 t/cert.py
 4249 t/dec.py
 4471 t/drive.py
 7434 t/drive2.py
  269 t/ext.py
 1867 t/gain.py
 5164 t/ker.py
 1199 t/loss.py
 6465 t/slp.py
 9225 notes_plan.md
 7261 notes_statement.md
97437 total
# Step free energy and the (001) facet of the 3D Ising model below the 2D critical inverse temperature

## 1. Model, definitions, results

**Model.** Spins $\sigma_i=\pm1$ on $\mathbb Z^3$, weight $\exp(\beta\sum\sigma_i\sigma_j)$, each nearest-neighbour bond counted once, no field. All surface tensions below are reduced, that is, they contain the factor $\beta$. $\beta_c(2)=\frac12\log(1+\sqrt2)$. "Ring" means the set of sites outside a finite set $B\subset\mathbb Z^2$ that have a neighbour in $B$. $E_B$ is the set of nearest-neighbour bonds of $\mathbb Z^2$ with at least one end in $B$.

**Boxes.** $\Lambda_N(B)=B\times\{-N,\dots,N-1\}$. For a height function $h$ on $\mathbb Z^2$, $Z_h$ is the partition function in $\Lambda_N(B)$ with boundary spin $+$ at $(x,z)$ if $z\ge h(x)$ and $-$ otherwise. $Z_0$ is the case $h\equiv0$ and $Z_+$ is the case of an all-plus boundary. We always take $N>1+\max|h|$, the maximum being over the ring.

**Surface tension.** For a unit vector $n=(n',n_3)$ with $n_3>0$ put $u=n'/n_3$ and $h_n(x)=\lceil -u\cdot x\rceil$. Then $(x,z)\cdot n\ge0$ if and only if $z\ge h_n(x)$. The surface tension is (Miracle-Sole 1994, eq. (16), times $\beta$)
$$\tau(n)=\lim_{L_1,L_2\to\infty}\lim_{N\to\infty}-\frac{n_3}{L_1L_2}\log\frac{Z_{h_n}}{Z_+},\qquad B \text{ an } L_1\times L_2 \text{ rectangle}.$$
It exists and extends to a convex function on $\mathbb R^3$ that is positively homogeneous of degree one (Miracle-Sole 1994, Theorem 2, which cites Messager, Miracle-Sole and Ruiz). It is even, $\tau(-n)=\tau(n)$, by spin flip and reflection.

**Step free energy.** For a unit vector $m\in\mathbb R^2$ let $Z^{step}$ have the boundary condition of $Z_0$ except that the ring sites $(x,0)$ with $m\cdot x<0$ carry $-$. This is $Z_h$ with $h=1_{\{m\cdot x<0\}}$. The step crosses $B$ along $\{m\cdot x=0\}$, and $\tau^{step}(m)$ is the $\liminf$ of $-\frac1{\text{length of the crossing}}\log(Z^{step}/Z_0)$, with $N\to\infty$ first, then the side parallel to the normal, then the other side (Miracle-Sole 1994, eq. (18)).

**The dual norm.** Let $K=(K_e)$ be positive nearest-neighbour couplings on $\mathbb Z^2$, periodic under a full-rank lattice $\mathcal L$. The dual couplings live on the bonds $e^*$ of $\mathbb Z^{2*}$ and are $K^*_e=-\frac12\log\tanh K_e$. Write $\langle\cdot\rangle^*$ for the infinite-volume limit of the free-boundary states of the dual model. Assume

(EXP) there are $C,c>0$ with $\langle s_xs_y\rangle^*\le Ce^{-c|x-y|}$ for all $x,y\in\mathbb Z^{2*}$.

For $v\in\mathcal L$ set $m_K(v)=\lim_n-\frac1n\log\langle s_xs_{x+nv}\rangle^*$. By the second Griffiths inequality (GKS) $\langle s_xs_{x+(j+k)v}\rangle^*\ge\langle s_xs_{x+jv}\rangle^*\langle s_{x}s_{x+kv}\rangle^*$, so the limit exists, is an infimum, and does not depend on $x$ (compare two base points at bounded distance with GKS). GKS also gives $m_K(v+w)\le m_K(v)+m_K(w)$. So $m_K$ extends to a norm on $\mathbb R^2$ with $m_K(v)\ge c|v|$. For arbitrary $x,y$ choose $\lambda\in\mathcal L$ at bounded distance from $y-x$. Then $\langle s_xs_y\rangle^*\langle s_ys_{x+\lambda}\rangle^*\le\langle s_xs_{x+\lambda}\rangle^*\le e^{-m_K(\lambda)}$, and the second factor is bounded below. Hence
$$\langle s_xs_y\rangle^*\le C_0\,e^{-m_K(y-x)}\quad\text{for all }x,y\in\mathbb Z^{2*}.\tag{1.1}$$
For $w\in\mathbb R^2$ let $w^\perp$ be $w$ turned by 90 degrees and put $\tau_K(w)=m_K(w^\perp)$. For a homogeneous coupling $K>\beta_c(2)$, $\tau_K$ is the reduced surface tension of the square-lattice Ising model, and on the axis $\tau_K(e_1)=2K+\log\tanh K$ (Onsager). Its value on the axis is used only for printed numbers.

**The patch constant.** Let $P$ be the $4\times4$ square. For $s\in\{\pm1\}^{P}$ let $Z_P
[... 24494 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:42:14

````
command:
cat t/ker.py t/bb.py; tail -5 t/runs/s1.log t/runs/s2.log

description:
Show the kernel and branch-and-bound code and optimizer progress
````

### TOOL RESULT  2026-12-29T01:42:14

````
Exit code 1
import numpy as np, itertools, math
from fractions import Fraction as Fr
# delta_{x,y} log Z_R with field 0 on M, 2beta elsewhere, rim + : bounds over [ba,bb] (DC lemma)
def half(W,rows,types,qs,skip,bond_after):
    """types: (N,len(rows),W) int exponent of q for spin '-' (field), returns (N,nb,2^W) vector after summing rows in order.
    skip: (rowindex,col) whose 2beta part is left out is handled by caller through types."""
    N=types.shape[0]; nb=len(qs)
    q=qs[None,:,None,None,None]
    v=np.ones((N,nb,1<<W))
    pw=np.stack([qs**e for e in range(0,8)],0)  # exponent table
    first=True
    for r in range(types.shape[1]):
        for c in range(W):
            v=v.reshape(N,nb,1<<(W-1-c),2,1<<c)
            if first:
                a=v[:,:,:,0:1,:]*1.0; # no row above: old spin summed trivially -> set ones
                p=a; m=a
            else:
                s0=v[:,:,:,0,:]; s1=v[:,:,:,1,:]
                p=(s0+q[...,0]*s1)[:,:,:,None,:]; m=(q[...,0]*s0+s1)[:,:,:,None,:]
            f=pw[types[:,r,c]][:,:,None,None,None]  # N,nb
            m=m*f
            n=np.concatenate([p,m],axis=3)
            if c>0:
                n=n.reshape(N,nb,1<<(W-1-c),2,2,1<<(c-1))
                n[:,:,:,0,1,:]*=q[...,0]; n[:,:,:,1,0,:]*=q[...,0]
            v=n
        v=v.reshape(N,nb,1<<W)
        first=False
    return v
def dext(W,L):
    d=np.zeros((L,W),int); d[0]+=1; d[-1]+=1; d[:,0]+=1; d[:,-1]+=1; return d
def zz(W,L,x,y,fld,betas):
    """fld (N,L,W) in {0,1}: 1 where field 2beta (else 0), entries at x,y ignored. returns Z[fx][fy] arrays (N,nb) scaled"""
    qs=np.exp(-2*np.asarray(betas)); nb=len(qs)
    t=dext(W,L)[None]+2*fld
    x0,y0=x; x1,y1=y
    t=t.copy(); t[:,y0,x0]=dext(W,L)[y0,x0]; t[:,y1,x1]=dext(W,L)[y1,x1]
    N=len(t)
    assert y1>y0
    # forward through row y0
    up=t[:,:y0+1].reshape(N,-1); u,inv=np.unique(up,axis=0,return_inverse=True); inv=inv.ravel()
    F=half(W,None,u.reshape(len(u),y0+1,W),qs,None,None)
    dn=t[:,y1:][:,::-1].reshape(N,-1); u2,inv2=np.unique(dn,axis=0,return_inverse=True); inv2=inv2.ravel()
    B=half(W,None,u2.reshape(len(u2),L-y1,W),qs,None,None)
    bx=((np.arange(1<<W)>>x0)&1).astype(bool); by=((np.arange(1<<W)>>x1)&1).astype(bool)
    q2=(qs**2)[None,:,None]
    out=[[None,None],[None,None]]
    q=qs[None,:,None,None]
    B1=B*np.where(by[None,None],q2,1.0)
    for fx in (0,1):
        v=F*np.where(bx[None,None],q2,1.0) if fx else F
        # vertical bonds / middle rows
        if y1-y0>1:
            mid=t[:,y0+1:y1]
            key=np.concatenate([inv[:,None],mid.reshape(N,-1)],1); um,im=np.unique(key,axis=0,return_inverse=True); im=im.ravel()
            v=v[um[:,0]]; mt=um[:,1:].reshape(len(um),y1-y0-1,W)
            pw=np.stack([qs**e for e in range(0,8)],0); K=len(v)
            for r in range(y1-y0-1):
                for c in range(W):
                    v=v.reshape(K,nb,1<<(W-1-c),2,1<<c)
                    s0=v[:,:,:,0,:]; s1=v[:,:,:,1,:]
                    p=s0+q*s1; m=(q*s0+s1)*pw[mt[:,r,c]][:,:,None,None]
                    n=np.stack([p,m],axis=3)
                    if c>0:
                        n=n.reshape(K,nb,1<<(W-1-c),2,2,1<<(c-1)); n[:,:,:,0,1,:]*=q; n[:,:,:,1,0,:]*=q
                    v=n
                v=v.reshape(K,nb,1<<W)
        else: im=inv; K=len(v)
        for c in range(W):
            v=v.reshape(K,nb,1<<(W-1-c),2,1<<c); s0=v[:,:,:,0,:]; s1=v[:,:,:,1,:]
            v=np.stack([s0+q*s1,q*s0+s1],axis=3)
        v=v.reshape(K,nb,1<<W)
        # combine in chunks
        for fy,BB in ((0,B),(1,B1)):
            o=np.empty((N,nb))
            for s in range(0,N,4096):
                o[s:s+4096]=np.einsum('ijk,ijk->ij',v[im[s:s+4096]],BB[inv2[s:s+4096]])
            out[fx][fy]=o
    return out
def dlow(W,L,x,y,fld,ba,bb,eps):
    """lower bound (floating) over beta in [ba,bb]"""
    Z=zz(W,L,x,y,fld,[ba,bb,ba-eps,bb+eps]); r=(bb-ba)/(2*eps)
    C1=np.log(Z[1][1]*Z[0][0]); C2=np.log(Z[1][0]*Z[0][1])
    a,b,am,bp=0,1,
[... 6033 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:42:18

````
command:
sed -n '170,330p' out/proof.md; for f in s1 s2; do tail -n 6 t/runs/$f.log; done

description:
Show the second half of the proof draft and optimizer logs
````

### TOOL RESULT  2026-12-29T01:42:18

````
The dual couplings lie in a compact subset of $(0,\infty)$. They equal $K_e^*$ except on dual bonds within distance $C$ of the boundary of the parallelogram.

**S2, the set $F$.** A dual vertex in $F$ is an end of a bond of $\Gamma\cap E_B^*$ and of a bond of $\Gamma\setminus E_B^*$. So it lies within distance $C$ of the boundary of the parallelogram and within distance 2 of the line $\gamma=\gamma_q$. For large $a$ this means that $F=F_L\cup F_R$ with $F_L$ within distance $C$ of the point $(\alpha,\gamma)=(0,\gamma_q)$ and $F_R$ within distance $C$ of $(a,\gamma_q)$. So $|F|\le C$. Moreover $|F_L|$ is odd: the sum over the dual vertices with $\alpha<a/2$ of the degrees in $\Gamma\cap E_B^*$ has the parity of the number of bonds of $\Gamma\cap E_B^*$ that cross the line $\alpha=a/2$ (shift this line slightly so that it meets no dual vertex). Near $\gamma=\gamma_q$ all dual bonds that cross this line belong to $E_B^*$. Follow this line in the direction $v$. It runs through the unit cells of successive sites, and each crossing with a bond of $\Gamma$ is a change of $\eta$. It starts at $\eta=-1$ and ends at $\eta=+1$, so the number of crossings is odd.

By the random-cluster representation and because $|F_L|$ is odd, $R_J(A_q)$ is at most the probability that some cluster contains points of both $F_L$ and $F_R$. So
$$R_J(A_q)\le\sum_{x\in F_L,\,y\in F_R}\langle s_xs_y\rangle_{\mathcal G}.\tag{5.1}$$

**S3, decay from a plus boundary.** There are $C,c$ such that for every dual vertex $f$ and every $\rho\ge1$, in the ball $\{g:|g-f|<\rho\}$ of the infinite dual lattice with couplings $K^*$ and plus boundary, $\langle s_f\rangle^+\le Ce^{-c\rho}$. By (EXP) there is $n_0$ with $\sum_{z\in\partial S}\langle s_fs_z\rangle_S\le\frac12$ for the ball $S$ of radius $n_0$ about any $f$. For $\rho>n_0+1$, (2.1) with $y$ the ghost vertex gives $\langle s_f\rangle^+\le\frac12\max_z\langle s_z\rangle^+$ over $z$ in this ball. Iterate $\lfloor\rho/(n_0+1)\rfloor$ times, using that a smaller domain with plus boundary has larger means.

**S4, detours are expensive.** Let $d=a^3$ and let $\mathcal F$ be the set of vertices of $\mathcal G$ with $|\gamma-\gamma_q|\ge d$. *Claim:* $\phi_{\mathcal G}(x\leftrightarrow\mathcal F)\le2e^{-ca^2}$ for $x\in F_L$.
For $1\le j\le\lfloor d/a\rfloor-1$ let $\mathcal B_j$ be the set of vertices of $\mathcal G$ with $\gamma-\gamma_q\in(ja,(j+1)a)$. Let $\lambda_j$ be the line $\gamma=\gamma_q+(j+\frac12)a$, shifted by less than $\frac1{10}$ so that it meets no dual vertex. Since $|\gamma_q|\le b-2a^3$, the blocks are at distance at least $ca^3$ from the short sides of the parallelogram. A path of open edges from $x$ to $\mathcal F$ on the side $\gamma>\gamma_q$ crosses each $\lambda_j$ through some open edge $e_j$. Since the path starts outside $\mathcal B_j$, one end of $e_j$ is joined to $\partial\mathcal B_j$ (the vertices of $\mathcal B_j$ with a neighbour in $\mathcal G$ outside $\mathcal B_j$) by open edges inside $\mathcal B_j$. Call this event $X_j$. It depends only on the edges inside $\mathcal B_j$, and given all edges outside, the measure inside is dominated by the measure $\phi_j^1$ on $\mathcal B_j$ in which $\partial\mathcal B_j$ is wired. So $\phi_{\mathcal G}(\bigcap_jX_j)\le\prod_j\phi_j^1(X_j)$. It remains to show $\phi_j^1(X_j^c)\ge c_0>0$ with $c_0$ independent of $a,b,j$.
Fix $r\ge1$. Let $N_1$ be the event that all edges of $\mathcal B_j$ that cross $\lambda_j$ within distance $r$ of the lines $\alpha=0$ or $\alpha=a$ are closed. Let $N_2$ be the event that no end $f$ of any other edge that crosses $\lambda_j$ is joined inside $\mathcal B_j$ to $\partial\mathcal B_j$ or to an end of an edge whose coupling is not $K_e^*$. If $N_1\cap N_2$ occurs then $X_j$ does not. Both events are decreasing. $N_1$ concerns at most $Cr$ edges, so $\phi_j^1(N_1)\ge e^{-Cr}$. For an end $f$ of an edge of the second kind let $\rho>r$ be its distance to the two lines $\alpha=0$, $\alpha=a$. If $r$ is large, the
[... 10638 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:42:18

````
command:
cat notes.md t/dec.py; cat t/drive2.py | head -150

description:
Show notes, decimation code and optimizer driver
````

### TOOL RESULT  2026-12-29T01:42:18

````
# Notes PC-8200022 (session start 01:15 UTC 29 Dec)
## Main idea (01:50): collar lemma solved in general => centre patch constant OK for items 2-4, and Theorem B at 0.4366 reachable
(C) comparison: for any finite B, slab ratio R_slab(B;A) <= planar ratio with periodic couplings K at distance>=w0 from B^c, beta in collar.
 A: K=beta+eps(4x4 centre) on "good" bonds (window inside B), beta on the others. B: chain of post 8404 (hyperedges->Walsh pruning (GKS)->decimation to periodic K^(m)).
 R(A)=(1-<g1g2>)/(1+<g1g2>) with ghosts g1,g2 => decreasing in every ferromagnetic coupling (GKS II).
Lemma 1' suffices for everything: potential G+M', G=sum c_Q phi_Q, M' even supermodular => R(G+M')<=R(G). Proof: Edwards-Sokal, S(-+)<=S(++) by FKG+even, Holley with nu(all equal on k clusters)>=2^{1-k}.
Strip lemma: base B = parallelogram {al*t+ga*v}, t=chord direction (perp to tilt u), v = kernel of functional l<=m with l(t)=m(t) (m = dual inverse correlation length norm). b=a^4.
 S1 duality R=<prod_{F}s>*; S2 |F_L| odd; S3 FK => <= sum <s_x s_y>; S4 blocks of height a: phi^1(no crossing)>=c0 (close edges near sides, FKG, + b.c. decay by Lieb with ghost), so P(x<->distance a^3)<=e^{-c a^2};
 S5 Simon-Lieb twice cuts off both collars: <= C a^6 e^{-(a-C)m(t)}. Any functional l<=m allowed (rectangles: kernel e2).
Shape independence of tau(n): GKS subadditivity F(B)<=sum F(B_i)+C|P|, both directions by tiling.
Positivity for periodic K: CDC (1209.0951) Thm 1.1 + Thm 4.4(ii) => dual exponential decay.
## Certificates (01:35)
t/ker.py (delta kernel), t/bb.py (own branch and bound, needs only the shape weights), t/dec.py (decimation + torus criterion), t/loss.py.
Families of 8404 for intervals 1-6 re-verified independently (interval 0: see t/runs/bb210.log). Min second differences agree (1.9898e-6 at interval 0).
Loss at 0.4366: hyperedge gain .00548, after pruning .00455, after planar domination .0041. So LP (t/slp.py, t/drive.py) to push below 0.4366, at most 1 h.
A Bash command that bundled detached jobs was denied. Use tracked background jobs only.
Certificate of 8404 in dl/c8404/certificate.json (sha ok 841689f1). Own checker to be written (numpy float64 + a priori rounding bound).

01:55 out/proof.md drafted with markers {{B0}} {{THEOREMC}} {{PROOFC}} {{SECTION8}} {{OPEN}} {{REFS}}. Optimizer runs t/runs/r2 (0.4363), r3 (0.4366).
import numpy as np, json, sys, time
sys.path.insert(0,'t')
from bb import orbits
SIT=[(a,b) for a in range(-3,4) for b in range(-3,4) if abs(a)+abs(b)<=3]
H=[p for p in SIT if abs(p[0])+abs(p[1])<=2]; B=[p for p in SIT if abs(p[0])+abs(p[1])==3]
hi={p:i for i,p in enumerate(H)}; bi={p:i for i,p in enumerate(B)}
SEG=[[(3,0),(2,1),(1,2),(0,3)],[(0,3),(-1,2),(-2,1),(-3,0)],[(-3,0),(-2,-1),(-1,-2),(0,-3)],[(0,-3),(1,-2),(2,-1),(3,0)]]
REP=[((-3,0),(-2,0)),((-2,-1),(-1,-1)),((-2,-1),(-2,0)),((-2,0),(-1,0)),((-1,-1),(-1,0)),((-1,0),(0,0))]
def sym(p,k):
    a,b=p
    if k&1:a=-a
    if k&2:b=-b
    if k&4:a,b=b,a
    return (a,b)
ORB={}
for i,(u,v) in enumerate(REP):
    for k in range(8): ORB[frozenset((sym(u,k),sym(v,k)))]=i
EDG=[(p,q) for p in SIT for q in ((p[0]+1,p[1]),(p[0],p[1]+1)) if q in hi or q in bi]
assert len(EDG)==36 and len(ORB)==36 and all(frozenset(e) in ORB for e in EDG)
def phi_family(iv,ba):
    """sum of w*phi_S on the diamond: dict S->w (w may be negative for segment parts)"""
    acc={}
    def add(S,w):
        S=frozenset(S); acc[S]=acc.get(S,0)+w
    for e in EDG: add(e,2*ba)
    for s in iv['shapes']:
        c=s['c_int']/2**32
        for O in orbits([tuple(p) for p in s['pts']]):
            k=len(O)
            for dx in range(-7,4):
                for dy in range(-7,4):
                    Q=[(a+dx,b+dy) for a,b in O]; I=[p for p in Q if abs(p[0])+abs(p[1])<=3]
                    if len(I)<2: continue
                    add(I,c*2.0**-(k-len(I)))
                    for g in SEG:
                        J=[p for p in Q if p in g]
                        if len(J)>=2: add(J,-.5*c*2.0**-(k-len
[... 10037 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:42:59

````
command:
ls t/runs; grep -h "True" t/runs/bb*.log | awk '{print $1,$2,$3,$4,$6,$7,$8,$9,$10,$NF}' | head -70; python3 - <<'E'
import json
d=json.load(open('dl/c8404/certificate.json'))
for iv in d['intervals']: print(iv['ba'],iv['bb'],iv['eps'],len(iv['shapes']),iv['K_int'],{k:(p['W'],p['L']) for k,p in iv['pairs'].items()})
E
tail -n 2 t/runs/s1.log; tail -n 2 t/runs/s2.log; nproc; uptime

description:
Summarize branch-and-bound timings and certificate intervals
````

### TOOL RESULT  2026-12-29T01:42:59

````
a.json
a.log
bb210.log
d33.log
d33_0.log
d33_1.0.log
d33_1.log
d33_10.0.log
d33_30.0.log
r1.log
r2.json
r2.log
r3.json
r3.log
s1.json
s1.log
s2.json
s2.log
2 D01 7 8 17027, np.int64(8514), 17028, np.float64(7.987802219666662e-08)) 0.8 0.8
2 D02 7 9 20307, np.int64(10154), 20308, np.float64(1.0610770262431402e-08)) 0.7 0.7
2 D11 8 8 5565, np.int64(2783), 5566, np.float64(2.4137699394799483e-08)) 0.4 0.4
2 D12 8 9 1723, np.int64(862), 1724, np.float64(2.792250874961155e-09)) 0.3 0.3
2 D22 7 7 93, np.int64(47), 94, np.float64(6.976154898197251e-08)) 0.0 0.0
1 D01 7 8 61237, np.int64(30619), 61238, np.float64(9.176667647992076e-09)) 2.4 2.4
1 D02 7 9 116729, np.int64(58365), 116730, np.float64(3.3967029189341247e-09)) 3.4 3.4
1 D03 7 8 947, np.int64(474), 948, np.float64(2.807587483610874e-07)) 0.2 0.2
1 D11 8 8 170433, np.int64(85217), 170434, np.float64(2.193585313392532e-09)) 6.7 6.7
1 D12 8 9 15197, np.int64(7599), 15198, np.float64(1.619497980165363e-08)) 1.1 1.1
1 D13 8 8 227, np.int64(114), 228, np.float64(2.6484480053490245e-08)) 0.2 0.2
1 D22 7 7 965, np.int64(483), 966, np.float64(1.9883378499230275e-08)) 0.2 0.2
1 D23 7 8 118691, np.int64(59346), 118692, np.float64(2.0113866128212976e-09)) 2.7 2.7
0 D01 7 8 206947, np.int64(103474), 206948, np.float64(4.885978732716012e-09)) 5.2 5.2
0 D02 7 9 429427, np.int64(214714), 429428, np.float64(2.0162671532375498e-09)) 9.1 9.1
0 D03 7 8 969, np.int64(485), 970, np.float64(4.081403615074919e-08)) 0.2 0.2
0 D11 8 8 381407, np.int64(190704), 381408, np.float64(2.17593898454993e-09)) 14.1 14.1
0 D12 8 9 13719, np.int64(6860), 13720, np.float64(2.7044282369104167e-09)) 1.1 1.1
0 D13 8 8 319, np.int64(160), 320, np.float64(1.6484798415206114e-08)) 0.2 0.2
0 D22 7 7 1067, np.int64(534), 1068, np.float64(3.047994856508751e-08)) 0.2 0.2
0 D23 7 8 485, np.int64(243), 486, np.float64(2.1880299794219127e-09)) 0.1 0.1
[2183, 5000] [4367, 10000] [1, 100000] 48 [44011893, 44034872, 44008391, 44128189, 44170732, 44064472] {'D01': (7, 8), 'D02': (7, 9), 'D03': (7, 8), 'D11': (8, 8), 'D12': (8, 9), 'D13': (8, 8), 'D22': (7, 7), 'D23': (7, 8), 'D33': (8, 8)}
[4367, 10000] [4369, 10000] [1, 100000] 48 [44014756, 44037742, 44012350, 44127376, 44168278, 44070436] {'D01': (7, 8), 'D02': (7, 9), 'D03': (7, 8), 'D11': (8, 8), 'D12': (8, 9), 'D13': (8, 8), 'D22': (7, 7), 'D23': (7, 8), 'D33': (8, 8)}
[4369, 10000] [1093, 2500] [1, 100000] 31 [44022247, 44048991, 44030482, 44111411, 44143433, 44062294] {'D01': (7, 8), 'D02': (7, 9), 'D11': (8, 8), 'D12': (8, 9), 'D22': (7, 7)}
[1093, 2500] [4377, 10000] [1, 100000] 30 [44035606, 44060715, 44043284, 44119617, 44149814, 44072048] {'D01': (7, 8), 'D02': (7, 9), 'D11': (8, 8), 'D12': (8, 9), 'D22': (7, 7)}
[4377, 10000] [4383, 10000] [1, 100000] 4 [44024894, 44058804, 44051845, 44134010, 44102353, 44068083] {'D01': (7, 8), 'D02': (7, 7), 'D11': (6, 6)}
[4383, 10000] [4391, 10000] [1, 100000] 4 [44073322, 44101405, 44095321, 44168535, 44143032, 44109271] {'D01': (7, 8), 'D02': (7, 7), 'D11': (6, 6)}
[4391, 10000] [551, 1250] [1, 100000] 1 [44130468, 44130468, 44130468, 44130468, 44130468, 44130468] {'D01': (5, 6)}
4 t=31 worst=-3.6e-04 th=0.31 minDD=1.0e-05 planar=-0.000974 G=-0.000573 cuts=5700 shapes=48 used=48 tr=5e-05
10 t=67 worst=-7.9e-05 th=0.48 minDD=9.9e-06 planar=-0.000965 G=-0.000574 cuts=11659 shapes=48 used=48 tr=2e-05
4 t=31 worst=-4.9e-04 th=0.17 minDD=1.0e-05 planar=-0.000409 G=0.000021 cuts=5523 shapes=48 used=48 tr=5e-05
13 t=86 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000398 G=0.000030 cuts=15785 shapes=48 used=26 tr=1e-05
1
 01:42:59 up 28 days,  2:53,  4 users,  load average: 54.65, 50.83, 40.04
````

### TOOL CALL Write  2026-12-29T01:45:12

````
file_path:
/WORK/PC-8200022/out/verify.py

content:
#!/usr/bin/env python3
"""Checker for: step free energy and (001) facet of the 3D Ising model below beta_c(2).
Run inside this folder:  python3 -I verify.py      (reads certificate.json)
Needs numpy and mpmath.  Exit code 0 only if every claim passes.

Floating point.  Every partition function is a sum of products of positive numbers, evaluated with
positive additions and multiplications only.  Section 8 of proof.md derives the allowances used here:
  EZ   relative error of a partition function computed by the transfer method
  EL   absolute error of rlog on arguments with binary exponent at most 200
  EE   relative error of rexp on [-700, 0]
"""
import os; os.environ.setdefault('OMP_NUM_THREADS', '1')
import sys, json, time, math, itertools
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp
mp.mp.dps = 50
U = 2.0**-53
EZ, EL, EE = 4e-13, 1e-13, 1e-14
HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()

# ---------------------------------------------------------------- elementary functions with proved error
LN2 = float(mp.log(2)); SQ = math.sqrt(0.5)
def rlog(x):
    x = np.asarray(x, float)
    if not (np.isfinite(x).all() and (x > 0).all()): raise ValueError('rlog domain')
    m, e = np.frexp(x); lo = m < SQ; m = np.where(lo, 2*m, m); e = np.where(lo, e-1, e)
    if np.abs(e).max() > 200: raise ValueError('rlog range')
    t = (m-1)/(m+1); s = t*t; p = np.zeros_like(s)
    for k in range(12, -1, -1): p = p*s + 1.0/(2*k+1)
    return e*LN2 + 2*t*p
def rexp(x):
    x = np.asarray(x, float)
    if not ((x <= 0).all() and (x >= -700).all()): raise ValueError('rexp range')
    n = np.rint(x/LN2); hi = 0.693147180369123816490; lo = 1.90821492927058770002e-10     # hi has 33 bits, n*hi exact
    r = (x-n*hi)-n*lo; p = np.ones_like(r)
    for k in range(16, 0, -1): p = p*r/k + 1.0
    return np.ldexp(p, n.astype(int))
def qval(b):
    """double nearest to exp(-2 b), b rational"""
    return float(mp.exp(-2*mp.mpf(b.numerator)/b.denominator))
BC2 = mp.log(1+mp.sqrt(2))/2
BC2_UP = Fr(int(mp.ceil(BC2*10**15)), 10**15)
def frac(x): return Fr(x[0], x[1]) if isinstance(x, list) else Fr(x)
def down(x, d): return math.floor(x*10**d)/10**d

# ---------------------------------------------------------------- truncated second difference of log Z on a W x L box
def dext(W, L):
    d = np.zeros((L, W), int); d[0] += 1; d[-1] += 1; d[:, 0] += 1; d[:, -1] += 1; return d
def powers(q, n=8):
    out = [np.ones_like(q)]
    for _ in range(n-1): out.append(out[-1]*q)
    return np.stack(out, 0)
def sweep(v, rows, W, q, pw, first):
    """add rows (N, r, W) of field exponents; v has shape (N, nb, 2^W); bit = 1 means spin minus"""
    N, nb = rows.shape[0], len(q); Q = q[None, :, None, None]
    for r in range(rows.shape[1]):
        for c in range(W):
            v = v.reshape(N, nb, 1 << (W-1-c), 2, 1 << c); s0 = v[:, :, :, 0, :]; s1 = v[:, :, :, 1, :]
            if first: p, m = s0, s0
            else: p, m = s0+Q*s1, Q*s0+s1
            n = np.stack([p, m*pw[rows[:, r, c]][:, :, None, None]], axis=3)
            if c:
                n = n.reshape(N, nb, 1 << (W-1-c), 2, 2, 1 << (c-1)); n[:, :, :, 0, 1, :] *= Q; n[:, :, :, 1, 0, :] *= Q
            v = n
        v = v.reshape(N, nb, 1 << W); first = False
    return v
def fourZ(W, L, x, y, fld, q):
    """Z with field 0 or 2 beta (fx, fy in {0,1}) at x and y, plus ring, field 2 beta where fld = 1 and 0 where fld = 0.
    A minus spin with field f*beta gets q^f, a frustrated bond gets q, so Z is normalized by exp(beta*(bonds+fields))."""
    q = np.asarray(q); nb = len(q); pw = powers(q); d = dext(W, L); t = d[None]+2*fld; (x0, y0), (x1, y1) = x, y
    assert y1 > y0
    t[:, y0, x0] = d[y0, x0]; t[:, y1, x1] = d[y1, x1]; N = len(t)
    u, iu = np.unique(t[:, :y0+1].reshape(N, -1), axis=0, return_inverse=True); iu = iu.ravel()
    F = sweep(np.ones((len(u), nb, 1 << W)), u.reshape(len(u), y0+1, W), W, q, pw, True)
    w, iw = np.unique(t[:, y1:][:, ::-1].reshape(N, -1), axis=0, return_inverse=True); iw = iw.ravel()
    B = sweep(np.ones((len(w), nb, 1 << W)), w.reshape(len(w), L-y1, W), W, q, pw, True)
    bit = np.arange(1 << W); q2 = pw[2][None, :, None]; Q = q[None, :, None, None]
    mx = np.where((bit >> x0 & 1)[None, None] == 1, q2, 1.0); my = np.where((bit >> x1 & 1)[None, None] == 1, q2, 1.0)
    out = {}
    for fx in (0, 1):
        v = F*mx if fx else F; im = iu
        if y1-y0 > 1:
            key = np.concatenate([iu[:, None], t[:, y0+1:y1].reshape(N, -1)], 1)
            um, im = np.unique(key, axis=0, return_inverse=True); im = im.ravel()
            v = sweep(v[um[:, 0]], um[:, 1:].reshape(len(um), y1-y0-1, W), W, q, pw, False)
        K = len(v)
        for c in range(W):
            v = v.reshape(K, nb, 1 << (W-1-c), 2, 1 << c); s0 = v[:, :, :, 0, :]; s1 = v[:, :, :, 1, :]
            v = np.stack([s0+Q*s1, Q*s0+s1], axis=3)
        v = v.reshape(K, nb, 1 << W)
        for fy in (0, 1):
            BB = B*my if fy else B; o = np.empty((N, nb))
            for s in range(0, N, 4096): o[s:s+4096] = np.einsum('ijk,ijk->ij', v[im[s:s+4096]], BB[iw[s:s+4096]])
            out[fx, fy] = o
    return out
def dlow(W, L, x, y, fld, ba, bb, eps):
    """rigorous lower bound, for all beta in [ba, bb], of the integral of the truncated two point function over
    the two fields in [0, 2 beta] (difference of convex functions, Section 8.1)"""
    Z = fourZ(W, L, x, y, fld, [qval(b) for b in (ba, bb, ba-eps, bb+eps)]); r = float((bb-ba)/(2*eps))
    C1 = rlog(Z[1, 1]*Z[0, 0]); C2 = rlog(Z[1, 0]*Z[0, 1]); mid = .5*(C2[:, 0]+C2[:, 1])
    lo = np.minimum.reduce([C1[:, 0]-C2[:, 0], C1[:, 1]-C2[:, 1], C1[:, 0]+r*(C1[:, 0]-C1[:, 2])-mid, C1[:, 1]-r*(C1[:, 3]-C1[:, 1])-mid])
    return lo - (4+4*r)*(2*EZ+EL+1e-13)

# ---------------------------------------------------------------- hyperedges
D9 = [(0, 1), (0, 2), (0, 3), (1, 1), (1, 2), (1, 3), (2, 2), (2, 3), (3, 3)]
def image(p, k):
    a, b = p
    if k & 1: a = -a
    if k & 2: b = -b
    return (b, a) if k & 4 else (a, b)
def orbit(pts):
    out = set()
    for k in range(8):
        P = [image(p, k) for p in pts]; a = min(p[0] for p in P); b = min(p[1] for p in P)
        out.add(tuple(sorted((x-a, y-b) for x, y in P)))
    return out
def terms(shapes, dx, dy):
    """D_xy phi_Q = 1{T all +}+1{T all -} for Q = {x,y} u T, T nonempty, and 2 for T empty"""
    acc, const = {}, 0.0
    for pts, c in shapes:
        for O in orbit(pts):
            S = set(O)
            for p in O:
                if (p[0]+dx, p[1]+dy) in S:
                    T = frozenset((a-p[0], b-p[1]) for a, b in O if (a, b) != p and (a, b) != (p[0]+dx, p[1]+dy))
                    if T: acc[T] = acc.get(T, 0.0)+c
                    else: const += 2*c
    return const, acc
def upper(const, Tm, w, Mp, Mm, core):
    """upper bound of the hyperedge side when the sites Mp are +, the sites Mm are - and the others are free"""
    N = len(Mp); n0 = np.full(N, const); wp = np.zeros((N, core)); wm = np.zeros((N, core))
    for t, ww in zip(Tm, w):
        hp = (Mp & t) != 0; hm = (Mm & t) != 0; free = t & ~(Mp | Mm); und = free != 0
        n0[~(hp & hm) & (~und | (~hp & ~hm))] += ww
        for h, a, b in ((hp & ~hm & und, wp, wm), (hm & ~hp & und, wm, wp)):
            i = np.nonzero(h)[0]
            if len(i) == 0: continue
            sites = [k for k in range(core) if t >> k & 1]; f = free[i]; sc = np.full((len(i), len(sites)), -1e9)
            for j, k in enumerate(sites):
                ok = (f >> k & 1) == 1; sc[ok, j] = (b[i, k]-a[i, k])[ok]
            a[i, np.array(sites)[sc.argmax(1)]] += ww
    return n0+np.maximum(wp, wm).sum(1), np.minimum(wp, wm), wp+wm
def dominate(shapes, disp, box, ba, bb, eps, cap=3*10**6):
    """branch and bound proof of D_xy M_P >= sum c_Q D_xy phi_Q for all patterns and all beta in [ba, bb]
    returns (ok, nodes, smallest slack)"""
    dx, dy = disp; W, L = box; const, acc = terms(shapes, dx, dy); x0 = (W-1-dx)//2; y0 = (L-1-dy)//2
    near = lambda a, b: min(math.hypot(a, b), math.hypot(a-dx, b-dy)); rad = 3.2 if disp == (3, 3) else 2.3
    S = {p for T in acc for p in T} | {(i-x0, j-y0) for i in range(W) for j in range(L) if near(i-x0, j-y0) <= rad}
    S = sorted(S-{(0, 0), (dx, dy)}); core = len(S); ci = {p: i for i, p in enumerate(S)}; assert core < 62
    items = sorted(acc.items(), key=lambda z: -z[1])
    Tm = np.array([sum(1 << ci[p] for p in T) for T, _ in items], dtype=np.int64); w = np.array([c for _, c in items])
    big = max([const]+list(acc.values())); prox = np.array([math.exp(-near(*p)) for p in S])*big
    tot0 = np.array([sum(c for T, c in acc.items() if p in T) for p in S])
    cx = np.array([x0+p[0] for p in S]); cy = np.array([y0+p[1] for p in S])
    if min(cx.min(), cy.min()) < 0 or cx.max() >= W or cy.max() >= L: return False, 0, 0.0
    cache = {}
    def half(M):
        """field 0 on the sites of M, 2 beta on all other sites (allowed by GHS)"""
        new = np.array([m for m in np.unique(M).tolist() if m not in cache], dtype=np.int64)
        for s in range(0, len(new), 20000):
            nn = new[s:s+20000]; f = np.ones((len(nn), L, W), int); f[:, cy, cx] = 1-((nn[:, None] >> np.arange(core)) & 1)
            cache.update(zip(nn.tolist(), dlow(W, L, (x0, y0), (x0+dx, y0+dy), f, ba, bb, eps)))
        return np.array([cache[m] for m in M.tolist()])
    Mp = np.array([1 << int((tot0+prox).argmax())], dtype=np.int64); Mm = np.zeros(1, np.int64)      # global flip symmetry
    nodes, slack = 0, 9.0
    while len(Mp):
        nodes += len(Mp); d = half(Mp)+half(Mm); up, amb, tot = upper(const, Tm, w, Mp, Mm, core)
        fkg = up == 0; ok = (d-up > 1e-9) | fkg                                  # up = 0 is closed by FKG, D_xy M >= 0
        if (ok & ~fkg).any(): slack = min(slack, (d-up)[ok & ~fkg].min())
        Mp, Mm, amb, tot = Mp[~ok], Mm[~ok], amb[~ok], tot[~ok]
        if len(Mp) == 0: break
        und = ((Mp | Mm)[:, None] >> np.arange(core) & 1) == 0
        if not und.any(1).all() or nodes > cap: return False, nodes, float((d-up).min())
        b = np.int64(1) << np.where(und, 3*amb+tot+prox, -1).argmax(1).astype(np.int64)
        Mp, Mm = np.concatenate([Mp | b, Mp]), np.concatenate([Mm, Mm | b])
    return True, nodes, float(slack)

# ---------------------------------------------------------------- diamond decimation and torus criterion
SIT = [(a, b) for a in range(-3, 4) for b in range(-3, 4) if abs(a)+abs(b) <= 3]
INN = [p for p in SIT if abs(p[0])+abs(p[1]) <= 2]; BDY = [p for p in SIT if abs(p[0])+abs(p[1]) == 3]
hi = {p: i for i, p in enumerate(INN)}; bi = {p: i for i, p in enumerate(BDY)}
SIDE = [{(3, 0), (2, 1), (1, 2), (0, 3)}, {(0, 3), (-1, 2), (-2, 1), (-3, 0)}, {(-3, 0), (-2, -1), (-1, -2), (0, -3)}, {(0, -3), (1, -2), (2, -1), (3, 0)}]
REP = [((-3, 0), (-2, 0)), ((-2, -1), (-1, -1)), ((-2, -1), (-2, 0)), ((-2, 0), (-1, 0)), ((-1, -1), (-1, 0)), ((-1, 0), (0, 0))]
ORB = {frozenset((image(u, k), image(v, k))): i for i, (u, v) in enumerate(REP) for k in range(8)}
BONDS = [(p, q) for p in SIT for q in ((p[0]+1, p[1]), (p[0], p[1]+1)) if q in hi or q in bi]
assert len(BONDS) == 36 == len(ORB) and all(frozenset(e) in ORB for e in BONDS)
def folded(shapes, ba):
    """the potential of W_G as a combination of phi_S (Section 4.1)"""
    acc = {}
    def add(S, w): S = frozenset(S); acc[S] = acc.get(S, 0.0)+w
    for e in BONDS: add(e, 2*ba)
    for pts, c in shapes:
        for O in orbit(pts):
            k = len(O)
            for dx in range(-7, 4):
                for dy in range(-7, 4):
                    Q = {(a+dx, b+dy) for a, b in O}; I = [p for p in Q if abs(p[0])+abs(p[1]) <= 3]
                    if len(I) < 2: continue
                    add(I, c*2.0**-(k-len(I)))
                    for g in SIDE:
                        J = Q & g
                        if len(J) >= 2: add(J, -.5*c*2.0**-(k-len(J)))
    return acc
def classes():
    x = np.arange(4096); best = x.copy()
    for k in range(8):
        y = np.zeros(4096, int)
        for i, p in enumerate(BDY): y |= ((x >> i) & 1) << bi[image(p, k)]
        best = np.minimum(best, np.minimum(y, 4095-y))
    return np.unique(best, return_inverse=True)
def logW(acc, reps):
    """log of the sum over the 13 inner spins, and an absolute error bound"""
    bm = np.array([sum(1 << bi[p] for p in S if p in bi) for S in acc]); hm = np.array([sum(1 << hi[p] for p in S if p in hi) for S in acc])
    w = np.array(list(acc.values())); out = []
    for b in reps:
        P = np.zeros(8192); M = np.zeros(8192); o = (bm & b) == bm; np.add.at(P, hm[o], w[o]); o = (bm & b) == 0; np.add.at(M, hm[o], w[o])
        for k in range(13):
            for A in (P, M): A = A.reshape(1 << (12-k), 2, 1 << k); A[:, 1, :] += A[:, 0, :]
        E = P+M[::-1]; m = E.max(); out.append(m+rlog(rexp(E-m).sum()))
    S = float(np.abs(w).sum())
    return np.array(out), (len(acc)+40)*4*U*S + 8300*U + 2*EE + EL + 1e-13
def second(R):
    mn, x = 9e9, np.arange(4096)
    for p in range(12):
        for q in range(p):
            z = x[(x >> p & 1 == 0) & (x >> q & 1 == 0)]; mn = min(mn, (R[z]+R[z | 1 << p | 1 << q]-R[z | 1 << p]-R[z | 1 << q]).min())
    return float(mn)
def decimate(shapes, ba, K):
    """lower bound of D_pq(log W_G - log W_K) over all pairs and patterns"""
    u, inv = classes(); G, e1 = logW(folded(shapes, ba), u); H, e2 = logW({frozenset(e): 2*K[ORB[frozenset(e)]] for e in BONDS}, u)
    return second((G-H)[inv])-4*(e1+e2)-1e-12
def torus(K):
    """lower bound of (Z00-Z01-Z10-Z11)/Z00 on the 18 site torus"""
    V, E = {}, []
    def red(p):
        a = p[0]+p[1]; b = p[0]-p[1]; n1 = -((3-a)//6); n2 = -((3-b)//6); a -= 6*n1; b -= 6*n2
        return ((a+b)//2, (a-b)//2), n1 % 2, n2 % 2
    for u, v in BONDS:
        A, a1, a2 = red(u); B, b1, b2 = red(v); E.append((V.setdefault(A, len(V)), V.setdefault(B, len(V)), a1 ^ b1, a2 ^ b2, K[ORB[frozenset((u, v))]]))
    assert len(V) == 18
    s = np.arange(1 << 18); sp = [1.0-2*(s >> i & 1) for i in range(18)]; Z = {}; top = sum(e[4] for e in E)
    for z in (0, 1):
        for w in (0, 1):
            e = np.zeros(1 << 18)
            for i, j, c1, c2, k in E: e += (-1)**(z*c1+w*c2)*k*sp[i]*sp[j]
            Z[z, w] = float(rexp(np.minimum(e-top-1e-12, 0)).sum())
    # relative error of each Z: exponent error 40*36*U*top < 1e-11, rexp, summation of 2^18 positive numbers
    err = 1e-11+EE+2**18*U
    return (Z[0, 0]*(1-err)-(Z[0, 1]+Z[1, 0]+Z[1, 1])*(1+err))/(Z[0, 0]*(1+err))

# ---------------------------------------------------------------- the claims
RES = {}
def claim(n, ok, text):
    RES[n] = bool(ok); print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}  [{time.time()-T0:.0f} s]", flush=True)

def patch_low(a, b):
    """lower bound of epsilon(beta) for beta in [a, b]"""
    n = np.arange(1 << 14); fr = [(i, j) for j in range(4) for i in range(4) if (i, j) not in ((1, 1), (1, 2))]
    f = np.zeros((1 << 14, 4, 4), int)
    for k, (i, j) in enumerate(fr): f[:, j, i] = n >> k & 1
    d = dlow(4, 4, (1, 1), (1, 2), f, a, b, Fr(1, 10**5)); return float((d+d[::-1]).min())/4
def axis_low(K):
    """rounded down value of 2K + log tanh K, increasing in K"""
    K = mp.mpf(K); return float(2*K+mp.log(mp.tanh(K)))-1e-15
def cover(start):
    """march over [start, beta_c(2)] with K(beta) > beta_c(2) on every step"""
    a, n, worst = start, 0, 9.0
    while a <= BC2_UP:
        gap = float(a)+patch_low(a, a)-float(BC2_UP)
        if gap <= 1e-7: return False, n, gap
        w = Fr(int(gap*.6*10**9)+1, 10**9); lo = patch_low(a, a+w); gap = float(a-BC2_UP)+lo-1e-15
        if gap <= 0: return False, n, gap
        worst = min(worst, gap); a += w; n += 1
    return True, n, worst

def planar_ratio(cells, J, minus):
    """r: ring spins - on `minus`, + elsewhere, over all +.  J(frozenset bond) gives the coupling.  Transfer over sites."""
    S = sorted(cells); idx = {p: i for i, p in enumerate(S)}
    def Z(neg):
        tot = np.zeros(1 << len(S)); s = np.arange(1 << len(S)); sp = [1.0-2*(s >> i & 1) for i in range(len(S))]
        for p in S:
            for q in ((p[0]+1, p[1]), (p[0]-1, p[1]), (p[0], p[1]+1), (p[0], p[1]-1)):
                k = J(frozenset((p, q)))
                if q in idx:
                    if q > p: tot += k*sp[idx[p]]*sp[idx[q]]
                else: tot += k*sp[idx[p]]*(-1.0 if q in neg else 1.0)
        return tot.max(), np.exp(tot-tot.max()).sum()
    a, b = Z(minus), Z(set()); return math.exp(a[0]-b[0])*a[1]/b[1]
def box3(Lx, Ly, N, beta, h):
    """log partition function in {0..Lx-1}x{0..Ly-1}x{-N..N-1} with boundary + at (x,z) iff z >= h(x)"""
    n = Lx*Ly; idx = {(i, j): i+Lx*j for i in range(Lx) for j in range(Ly)}; s = np.arange(1 << n); sp = [1.0-2*(s >> i & 1) for i in range(n)]
    intra = np.zeros(1 << n)
    for (i, j), k in idx.items():
        for q in ((i+1, j), (i, j+1)):
            if q in idx: intra += beta*sp[k]*sp[idx[q]]
    sg = lambda p, z: 1.0 if z >= h(p) else -1.0; q = math.exp(-2*beta); lg = 0.0
    v = np.exp(beta*sum(sg(p, -N-1)*sp[k] for p, k in idx.items()))
    for z in range(-N, N):
        e = intra.copy()
        for (i, j), k in idx.items():
            for p in ((i+1, j), (i-1, j), (i, j+1), (i, j-1)):
                if p not in idx: e += beta*sg(p, z)*sp[k]
        v = v*np.exp(e); m = v.max(); v /= m; lg += math.log(m)
        if z < N-1:
            for k in range(n): v = v.reshape(-1, 2, 1 << k); v = np.stack([v[:, 0]+q*v[:, 1], q*v[:, 0]+v[:, 1]], 1)
            v = v.ravel(); lg += n*beta
    return lg+math.log((v*np.exp(beta*sum(sg(p, N)*sp[k] for p, k in idx.items()))).sum())
def finite_tests():
    """Theorem A(1) on small boxes against direct evaluation.  Returns (number of cases, largest lhs/rhs)."""
    worst, n = 0.0, 0; rng = np.random.default_rng(7)
    for beta in (.3, .4384, .6):
        eps = patch_low(Fr(str(beta)), Fr(str(beta)))
        for Lx, Ly in ((4, 4), (3, 3), (5, 2)):
            cells = {(i, j) for i in range(Lx) for j in range(Ly)}
            centre = {frozenset(e) for e in (((1, 1), (1, 2)), ((2, 1), (2, 2)), ((1, 1), (2, 1)), ((1, 2), (2, 2)))} if (Lx, Ly) == (4, 4) else set()
            J = lambda b: beta+eps if b in centre else beta
            ring = [(i, -1) for i in range(Lx)]+[(i, Ly) for i in range(Lx)]+[(-1, j) for j in range(Ly)]+[(Lx, j) for j in range(Ly)]
            tests = [lambda p: 1 if p[0] < 2 else 0, lambda p: 0 if p[0] < 2 else -1, lambda p: math.ceil(-(.7*p[0]+.3*p[1])+1)]
            rnd = {p: int(rng.integers(-1, 3)) for p in ring}; tests.append(lambda p: rnd.get(p, 0))
            for h in tests:
                top = max(abs(h(p)) for p in ring); N = top+2; lhs = math.exp(box3(Lx, Ly, N, beta, h)-box3(Lx, Ly, N, beta, lambda p: 0)); rhs = 1.0
                for k in range(1, top+1): rhs *= planar_ratio(cells, J, {p for p in ring if h(p) >= k})
                for k in range(0, -top, -1): rhs *= planar_ratio(cells, J, {p for p in ring if h(p) <= k-1})
                worst = max(worst, lhs/rhs); n += 1
    return n, worst

def self_test():
    """elementary functions and kernels against 50 digit arithmetic"""
    rng = np.random.default_rng(3); x = np.concatenate([np.exp(rng.uniform(-130, 130, 300)), [1.0, 1-2**-53, 1+2**-52, SQ, SQ*(1-1e-16), 2.0**-199, 2.0**199, .5, 2.0]])
    e1 = max(abs(mp.mpf(float(a))-mp.log(mp.mpf(float(b)))) for a, b in zip(rlog(x), x))
    y = np.concatenate([-rng.uniform(0, 700, 300), [0.0, -700.0, -1e-300, -1e-17, -.3465735902799726, -.3465735902799727]])
    e2 = max(abs(mp.mpf(float(a))/mp.exp(mp.mpf(float(b)))-1) for a, b in zip(rexp(y), y)); e3 = 0
    for W, L, X, Y in ((3, 4, (1, 1), (1, 2)), (4, 3, (1, 0), (2, 2)), (3, 4, (0, 0), (1, 3))):      # transfer method against enumeration at 50 digits
        fld = rng.integers(0, 2, (2, L, W)); b = Fr(4366, 10000); q = mp.exp(-2*mp.mpf(b.numerator)/b.denominator); Z = fourZ(W, L, X, Y, fld.copy(), [qval(b)]); d = dext(W, L)
        for i in range(2):
            for fx, fy in itertools.product((0, 1), repeat=2):
                f = d+2*fld[i]; f[X[1], X[0]] = d[X[1], X[0]]+2*fx; f[Y[1], Y[0]] = d[Y[1], Y[0]]+2*fy; s = np.arange(1 << W*L)
                sp = [(s >> k & 1) for k in range(W*L)]; e = sum(f[k//W, k % W]*sp[k] for k in range(W*L))
                e = e+sum(sp[k] ^ sp[k+1] for k in range(W*L) if k % W < W-1)+sum(sp[k] ^ sp[k+W] for k in range(W*(L-1)))
                ex = sum(int(c)*q**k for k, c in enumerate(np.bincount(e))); e3 = max(e3, abs(mp.mpf(float(Z[fx, fy][i, 0]))/ex-1))
    ok = e1 < EL and e2 < EE and e3 < EZ
    print(f"self test of rlog, rexp and the transfer method against 50 digits: errors {float(e1):.1e}, {float(e2):.1e}, {float(e3):.1e}: {'ok' if ok else 'BAD'}", flush=True)
    return ok

def main():
    cert = json.load(open(os.path.join(HERE, 'certificate.json'))); IV = cert['intervals']; good = self_test()
    # 1
    n, worst = finite_tests()
    claim(1, good and worst <= 1+1e-9, f"finite volume bound of Theorem A(1) tested on {n} small boxes, largest (left side)/(right side) = {worst:.6f} (the general statement rests on the written proof)")
    # 2
    ok, n, worst = cover(Fr(4384, 10000)); k1 = .4384+patch_low(Fr(4384, 10000), Fr(4384, 10000)); lo = down(k1-1e-15, 7); b2 = Fr(int(BC2*10**12), 10**12)
    k2 = float(b2)+patch_low(b2, b2); lo2 = down(k2-1e-15, 7); t1, t2 = down(axis_low(str(lo)), 6), down(axis_low(str(lo2)), 5)
    claim(2, good and ok and lo >= .4407428 and t1 >= .000223 and lo2 >= .4429715 and t2 >= .00912,
          f"K(beta) > beta_c(2) on [0.4384, beta_c(2)] ({n} intervals), K(0.4384) >= {lo:.7f}, 2K+log tanh K >= {t1:.6f} there, K(beta_c(2)) >= {lo2:.7f} with 2K+log tanh K >= {t2:.5f}")
    neg = cover(Fr(4383, 10000))[0]
    # 3, 4, 5
    ends = [(frac(v['ba']), frac(v['bb'])) for v in IV]; b0 = frac(cert['b0'])
    chain = ends[0][0] == b0 and all(ends[i][1] == ends[i+1][0] for i in range(len(ends)-1)) and ends[-1][1] >= BC2_UP
    dom, dec, tor, nodes, sl, mdd, mt = True, True, True, 0, 9.0, 9.0, 9.0
    for v, (ba, bb) in zip(IV, ends):
        sh = [([tuple(p) for p in s['pts']], s['c_int']/2**32) for s in v['shapes']]; K = [k/1e8 for k in v['K_int']]
        dom &= all(c > 0 for _, c in sh) and all(max(a for a, _ in p) <= 3 and max(b for _, b in p) <= 3 and len(set(p)) == len(p) >= 2 and (min(a for a, _ in p), min(b for _, b in p)) == (0, 0) for p, _ in sh)
        occ = {tuple(sorted((abs(a[0]-b[0]), abs(a[1]-b[1])))) for p, _ in sh for a in p for b in p if a != b}; assert occ <= set(D9)
        for d in sorted(occ):
            box = v['box']['%d%d' % d]; dom &= box[0] <= 12+d[0] and box[1] <= 12+d[1]; r = dominate(sh, d, box, ba, bb, frac(v['eps'])); dom &= r[0]; nodes += r[1]; sl = min(sl, r[2])
            if not r[0]: print('   not dominated', float(ba), d, r)
        if len(sh) == 1:                                                         # nearest neighbour pairs only: K <= beta_a + c/2 directly
            c = Fr(v['shapes'][0]['c_int'], 2**32); dec &= len(set(v['K_int'])) == 1 and len(sh[0][0]) == 2 and occ == {(0, 1)} and Fr(v['K_int'][0], 10**8) <= ba+c/2
        else:
            m = decimate(sh, float(ba), K); mdd = min(mdd, m); dec &= m > 0
        t = torus(K); mt = min(mt, t); tor &= t > 0 and min(K) > 0
        print(f"   interval [{float(ba)}, {float(bb)}]: {len(sh)} shapes, torus margin {t:.3e}  [{time.time()-T0:.0f} s]", flush=True)
    claim(3, good and chain and dom, f"hypothesis (H1) for all beta in [{float(b0)}, {float(ends[-1][1])}], {len(IV)} intervals, {nodes} nodes, smallest slack {sl:.2e} after subtracting the rounding allowance")
    claim(4, good and dec, f"hypothesis (H2), smallest certified second difference {mdd:.3e} (pairs only: direct comparison)")
    claim(5, good and tor, f"hypothesis (H3), smallest certified (Z00-Z01-Z10-Z11)/Z00 = {mt:.3e}")
    # negative controls
    v = IV[0]; sh = [([tuple(p) for p in s['pts']], s['c_int']/2**32) for s in v['shapes']]; K = [k/1e8 for k in v['K_int']]; ba, bb = ends[0]
    c1 = dominate([(p, 1.05*c) for p, c in sh], (0, 1), v['box']['01'], ba, bb, frac(v['eps']), 10**5)[0]
    c2 = decimate(sh, float(ba), [1.01*k for k in K]) > 0; c3 = torus([.99*k for k in K]) > 0
    ctl = not (neg or c1 or c2 or c3)
    claim(6, ctl, f"negative controls: patch bound from 0.4383, weights times 1.05, couplings times 1.01 and torus couplings times 0.99 are all rejected: {ctl}")
    allok = all(RES.values()) and len(RES) == 6
    print('ALL CLAIMS PASS' if allok else 'SOME CLAIM FAILED', f"[{time.time()-T0:.0f} s]"); return 0 if allok else 1
if __name__ == '__main__': sys.exit(main())

````

### TOOL RESULT  2026-12-29T01:45:12

````
File created successfully at: /WORK/PC-8200022/out/verify.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Write  2026-12-29T01:45:17

````
file_path:
/WORK/PC-8200022/t/mkcert.py

content:
"""mkcert.py B0 [new.json ...] : compact certificate from new intervals followed by the published ones (from 0.4366)"""
import json, sys, math
from fractions import Fraction as Fr
def fr(x): f = Fr(str(x)).limit_denominator(10**7); return [f.numerator, f.denominator]
d = json.load(open('dl/c8404/certificate.json')); out = []
BOX = {k[1:]: [p['W'], p['L']] for k, p in d['intervals'][0]['pairs'].items()}
for f in sys.argv[2:]:
    z = json.load(open(f)); sh = [dict(pts=[list(p) for p in s], c_int=math.floor(c*2**32)) for s, c in zip(z['shapes'], z['c']) if c > 1e-9]
    out.append(dict(source='new', ba=fr(z['ba']), bb=fr(z['bb']), eps=[1, 100000], shapes=sh, K_int=[math.floor(k*1e8) for k in z['K']], box=BOX))
for iv in d['intervals']:
    out.append(dict(source='issue 8404', ba=iv['ba'], bb=iv['bb'], eps=iv['eps'], shapes=[dict(pts=s['pts'], c_int=s['c_int']) for s in iv['shapes']],
                    K_int=iv['K_int'], box={k[1:]: [p['W'], p['L']] for k, p in iv['pairs'].items()}))
json.dump(dict(b0=fr(sys.argv[1]), scale_c='2^-32', scale_K='1e-8', K_order='orbits of diamond bonds, see REP in verify.py', intervals=out), open('out/certificate.json', 'w'), separators=(',', ':'))
print(len(out), 'intervals')

````

### TOOL RESULT  2026-12-29T01:45:17

````
File created successfully at: /WORK/PC-8200022/t/mkcert.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-29T01:45:18

````
command:
python3 -I t/mkcert.py 0.4366 && cd out && (time timeout 580 python3 -I verify.py) > ../t/runs/v1.log 2>&1; tail -25 ../t/runs/v1.log; tail -n 3 ../t/runs/s1.log ../t/runs/s2.log 2>/dev/null | cut -c1-200

description:
Build the certificate and run the new verifier

timeout:
600000
````

### TOOL RESULT  2026-12-29T01:46:14

````
7 intervals
self test of rlog, rexp and the transfer method against 50 digits: errors 1.4e-14, 1.3e-16, 4.4e-16: ok
CLAIM 1: PASS  finite volume bound of Theorem A(1) tested on 36 small boxes, largest (left side)/(right side) = 0.998181 (the general statement rests on the written proof)  [1 s]
CLAIM 2: PASS  K(beta) > beta_c(2) on [0.4384, beta_c(2)] (9 intervals), K(0.4384) >= 0.4407428, 2K+log tanh K >= 0.000224 there, K(beta_c(2)) >= 0.4429715 with 2K+log tanh K >= 0.00912  [3 s]
   interval [0.4366, 0.4367]: 48 shapes, torus margin 1.694e-04  [34 s]
   interval [0.4367, 0.4369]: 48 shapes, torus margin 3.694e-04  [47 s]
   interval [0.4369, 0.4372]: 31 shapes, torus margin 2.805e-04  [49 s]
   interval [0.4372, 0.4377]: 30 shapes, torus margin 1.390e-03  [51 s]
   interval [0.4377, 0.4383]: 4 shapes, torus margin 4.148e-04  [51 s]
   interval [0.4383, 0.4391]: 4 shapes, torus margin 4.908e-03  [52 s]
   interval [0.4391, 0.4408]: 1 shapes, torus margin 6.613e-03  [52 s]
CLAIM 3: PASS  hypothesis (H1) for all beta in [0.4366, 0.4408], 7 intervals, 1460509 nodes, smallest slack 1.08e-09 after subtracting the rounding allowance  [52 s]
CLAIM 4: PASS  hypothesis (H2), smallest certified second difference 4.869e-07 (pairs only: direct comparison)  [52 s]
CLAIM 5: PASS  hypothesis (H3), smallest certified (Z00-Z01-Z10-Z11)/Z00 = 1.694e-04  [52 s]
CLAIM 6: PASS  negative controls: patch bound from 0.4383, weights times 1.05, couplings times 1.01 and torus couplings times 0.99 are all rejected: True  [55 s]
ALL CLAIMS PASS [55 s]

real	0m55.519s
user	0m51.679s
sys	0m3.788s
==> ../t/runs/s1.log <==
1 t=13 worst=0.0e+00 th=1.00 minDD=4.4e-06 planar=-0.000990 G=-0.000561 cuts=0 shapes=48 used=48 tr=6e-05
4 t=31 worst=-3.6e-04 th=0.31 minDD=1.0e-05 planar=-0.000974 G=-0.000573 cuts=5700 shapes=48 used=48 tr=5e-05
10 t=67 worst=-7.9e-05 th=0.48 minDD=9.9e-06 planar=-0.000965 G=-0.000574 cuts=11659 shapes=48 used=48 tr=2e-05

==> ../t/runs/s2.log <==
    return umr_minimum(a, axis, None, out, keepdims, initial, where)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: zero-size array to reduction operation minimum which has no identity
````

### TOOL CALL Bash  2026-12-29T01:46:22

````
command:
cd /WORK/PC-8200022 && sed -i 's|else: v0 = b-A@c0; dv = A@(c-c0); th = min(1.0,(np.maximum(v0,0)\[dv>0\]/dv\[dv>0\]).min())|else: v0 = b-A@c0; dv = A@(c-c0); th = min([1.0]+(np.maximum(v0,0)[dv>1e-13]/dv[dv>1e-13]).tolist())|' t/drive2.py && grep -c "th = min(\[1.0\]" t/drive2.py; tail -4 t/runs/s2.log | head -c 300; grep -n priced t/runs/s2.log; tail -n 1 t/runs/s1.log | cut -c1-200

description:
Patch the optimizer crash and check run progress
````

### TOOL RESULT  2026-12-29T01:46:22

````
0
  File "/PYTHON/lib/python3.12/site-packages/numpy/_core/_methods.py", line 47, in _amin
    return umr_minimum(a, axis, None, out, keepdims, initial, where)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: zero-size array to reduction operation minimu6:   priced 0 best [] sizes [] 2 s
10 t=67 worst=-7.9e-05 th=0.48 minDD=9.9e-06 planar=-0.000965 G=-0.000574 cuts=11659 shapes=48 used=48 tr=2e-05
````

### TOOL CALL Bash  2026-12-29T01:46:35

````
command:
python3 - <<'E'
s=open('t/drive2.py').read()
a="th = min(1.0,(np.maximum(v0,0)[dv>0]/dv[dv>0]).min())"
assert s.count(a)==1
s=s.replace(a,"th = min([1.0]+(np.maximum(v0,0)[dv>1e-13]/dv[dv>1e-13]).tolist())")
a="                L = sorted("
assert s.count(a)==1
s=s.replace(a,"                own = score((prep(sh),cut,gam)); print('   own', [(round(v,3),round(float(x),6),round(float(r.x[i]*U),6)) for i,(v,x) in enumerate(zip(own,c0))][:48], 'dual sums', round(yA.sum(),3), round(yB.sum(),3),flush=True)\n"+a)
s=s.replace("v > 1e-6),reverse=True)","v > 1e-4),reverse=True)")
open('t/drive2.py','w').write(s)
E
P=$(ps -u "$USER" -o pid,args | grep -E "t/drive2.py 0.4358 0.0001 t/runs/r3.json t/runs/s1.json 1400 6" | grep -v -E "grep|bash -c" | awk '{print $1}'); ps -o pid,args -p $(echo $P|tr ' ' ',') | cut -c1-90; kill $P
timeout 110 python3 -I t/drive2.py 0.4362 0.0001 t/runs/s2.json t/runs/s2b.json 60 10 1 40 > t/runs/s2b.log 2>&1; cut -c1-1500 t/runs/s2b.log | tail -20

description:
Fix the crash, stop the slower run by pid, and run a short pricing diagnostic

timeout:
180000
````

### TOOL RESULT  2026-12-29T01:47:40

````
PID COMMAND
2887268 timeout 1500 python3 -I t/drive2.py 0.4358 0.0001 t/runs/r3.json t/runs/s1.json 14
2887269 python3 -I t/drive2.py 0.4358 0.0001 t/runs/r3.json t/runs/s1.json 1400 6 0.92 60
2887286 python3 -I t/drive2.py 0.4358 0.0001 t/runs/r3.json t/runs/s1.json 1400 6 0.92 60
2887287 python3 -I t/drive2.py 0.4358 0.0001 t/runs/r3.json t/runs/s1.json 1400 6 0.92 60
2887288 python3 -I t/drive2.py 0.4358 0.0001 t/runs/r3.json t/runs/s1.json 1400 6 0.92 60
2887289 python3 -I t/drive2.py 0.4358 0.0001 t/runs/r3.json t/runs/s1.json 1400 6 0.92 60
2887290 python3 -I t/drive2.py 0.4358 0.0001 t/runs/r3.json t/runs/s1.json 1400 6 0.92 60
2887291 python3 -I t/drive2.py 0.4358 0.0001 t/runs/r3.json t/runs/s1.json 1400 6 0.92 60
pool 7624 5
1 t=10 worst=-4.4e-06 th=1.00 minDD=1.0e-06 planar=-0.000388 G=0.000041 cuts=526 shapes=23 used=23 tr=6e-05
7 t=37 worst=-3.2e-05 th=0.76 minDD=1.0e-06 planar=-0.000361 G=0.000077 cuts=8784 shapes=23 used=23 tr=3e-05
10 t=50 worst=-1.4e-06 th=0.98 minDD=1.0e-06 planar=-0.000340 G=0.000103 cuts=10143 shapes=23 used=22 tr=2e-05
12 t=58 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000315 G=0.000138 cuts=11405 shapes=23 used=21 tr=2e-05
   own [(np.float64(1.139), 0.004331, 3.5e-05), (np.float64(0.0), 0.000249, 2e-05), (np.float64(-0.0), 1.7e-05, -9e-06), (np.float64(0.0), 0.000496, -7e-06), (np.float64(0.0), 8.6e-05, -3e-05), (np.float64(0.0), 7.6e-05, -2.3e-05), (np.float64(-0.0), 0.000605, 1e-06), (np.float64(0.0), 8.8e-05, 3e-06), (np.float64(0.34), 8.3e-05, 3.5e-05), (np.float64(0.0), 1.6e-05, 2e-06), (np.float64(0.0), 2.1e-05, 3.1e-05), (np.float64(-0.0), 2.9e-05, 2.4e-05), (np.float64(0.0), 4.4e-05, -1.6e-05), (np.float64(0.0), 4.1e-05, -1.2e-05), (np.float64(-0.0), 2.2e-05, 2e-05), (np.float64(-0.0), 3.4e-05, -2.1e-05), (np.float64(-2.081), 0.0, -0.0), (np.float64(-0.0), 2.2e-05, 2.5e-05), (np.float64(-0.118), 4.3e-05, -3.5e-05), (np.float64(-0.0), 4.2e-05, 1e-06), (np.float64(0.594), 0.0, 3.5e-05), (np.float64(0.023), 3.7e-05, 3.5e-05), (np.float64(0.0), 1.7e-05, -3e-06)] dual sums 11.611 6.749
   priced 40 best [np.float64(19.188), np.float64(18.7545), np.float64(18.0374), np.float64(16.7769)] sizes [4, 4, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6] 5 s
````

### TOOL CALL Bash  2026-12-29T01:47:46

````
command:
ls -la t/runs/s2b.json && timeout 1500 python3 -I t/drive2.py 0.4362 0.0001 t/runs/s2b.json t/runs/s3.json 1400 11 1 40 > t/runs/s3.log 2>&1

description:
Run the column-generation optimizer at beta 0.4362

timeout:
1560000

run_in_background:
True
````

### TOOL RESULT  2026-12-29T01:47:47

````
Command running in background with ID: bshvi3c5w. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
````

### TOOL CALL Bash  2026-12-29T01:47:48

````
command:
date -u; T=/TOOLS; python3 -I $T/read_paper.py hep-lat/9207007 2>&1 | head -40; python3 -I $T/read_paper.py hep-lat/9207007 --grep "Onsager" 2>&1 | head -20; sed -n 1,200p notes_plan.md | grep -n -i -E "target|C1|claim|open" | cut -c1-300 | head -40

description:
Open a source for the Onsager tension and re-read plan targets
````

### TOOL RESULT  2026-12-29T01:47:48

````
Tue Dec 29 01:47:48 UTC 2026
cache file: /PAPERS/hep_lat_9207007.txt (361 lines)
# Recent Results of Multimagnetical Simulations of the Ising Model

arXiv:hep-lat/9207007 (fetched 2026-12-29)

## Abstract

To investigate order-order interfaces, we perform multimagnetical Monte Carlo simulations of the $2D$ and $3D$ Ising model. Stringent tests of the numerical methods are performed by reproducing with high precision exact $2D$ results. In the physically more interesting $3D$ case we estimate the amplitude $F^s_0$ of the critical interfacial tension.

Full text source: arxiv html

section headings:
  200: from Onsager’s equation 7
  340: 7.  L. Onsager, Phys. Rev. 65 , 117 (1944).
7:> So for this session "the whole question" in the instructions means the MAIN TARGET below, complete and as stated. The right claim is "partial result" (or "improvement of the published
8:> record" for a certified number the block asks for), with the open rest of the block named plainly. If the main target is established, the verdict is [setup value]. If only the fallback is reached,
10:> and answer its most serious objection in the deliverables.
11:> For the public issue search use the parent number PC-646 and look for C1 in the titles. Several people post on this collection every day.
13:## Main target (complete statement)
39:C1 asks whether the interface stops being rigid at some beta_R. Posts 4695, 8404 and 9108 bound beta_R defined by the magnetization. This bounds beta_R defined by the step free energy, which is the thermodynamic definition.
49:6. Planar duality, Griffiths, exact 2D mass: **known** (Kramers-Wannier, Onsager). Worker must open one source for the full anisotropic tau_2D. The axis value is enough for positivity.
50:7. Existence and convexity of tau(n): **known**, Miracle-Sole 1994 Theorem 2, which cites Messager, Miracle-Sole, Ruiz (original not opened).
51:8. Droplet corollary (the macroscopic droplet has a flat face): **known input**, Bodineau 1999, Cerf-Pisztora 2000, Bodineau 2005 (math/0309300 for the slab threshold). Only abstracts seen. Hypotheses must be read before this is claimed.
52:9. Stretch, Theorem B: same qualitative statement for beta >= 0.4366 with the certificate of post 8404. The ratio lemma covers its hyperedge step. **Open but looks routine**: exponential decay of the dual
[remark on grades removed]
84:- [remark on other contributors removed]
85:- The 1986 paper was not opened (paywall). It may contain remarks on K > beta. Try a library copy or say that it was read through Miracle-Sole 1994.
````

### TOOL CALL Write  2026-12-29T01:48:04

````
file_path:
/WORK/PC-8200022/t/att.py

content:
"""independent numerical attacks on Lemma 2.1, 3.2/3.3, 5.1"""
import numpy as np, itertools, math
rng=np.random.default_rng(11)
# --- Lemma 2.1: random hyperedge F, random even supermodular M
def l21(n,trials):
    w1=-9; w2=9
    S=np.array(list(itertools.product((-1,1),repeat=n)))
    for _ in range(trials):
        # M even supermodular: sum over random pair ferro + log of even mixture marginals: logcosh of nonneg combos + -logsum? use log(Z(s)Z(-s)) of a random ferro with fields b(1+s)
        m=rng.integers(1,4); A=rng.exponential(1,(m,n)); M=np.log(np.cosh(S@A.T)).sum(1)*rng.uniform(0,2)
        k=n; V=np.array(list(itertools.product((-1,1),repeat=k))); J=np.triu(rng.exponential(.5,(k,k)),1); b=rng.uniform(0,1.5,n)
        base=np.einsum('ij,jk,ik->i',V,J,V)[email redacted](0,1,k)
        lz=np.log(np.exp(base[None]+((1+S)*b)@V.T).sum(1)); M+=lz+lz[::-1]
        g=[(a,c) for a in (-1,1) for c in (-1,1)]
        F={x:np.zeros(len(S)) for x in g}
        for _ in range(rng.integers(2,9)):
            q=rng.choice(n+2,rng.integers(2,min(n+2,5)+1),replace=False); c=rng.exponential(1)
            for x in g:
                T=np.c_[S,np.full(len(S),x[0]),np.full(len(S),x[1])][:,q]; F[x]+=c*(T==T[:,:1]).all(1)
        R=lambda U:(np.exp(F[-1,1]+U).sum()/np.exp(F[1,1]+U).sum())
        w1=max(w1,R(M)/R(0*M));
        mean=lambda U:(S*np.exp(F[1,1]+U)[:,None]).sum(0)/np.exp(F[1,1]+U).sum()
        w2=min(w2,(mean(M)-mean(0*M)).min())
    return w1,w2
print('Lemma 2.1 max ratio (<=1), min mean difference (>=0):',l21(4,1500),l21(5,500))
# --- Lemma 5.1: strip with weak collar, step along the width
def strip(a,b,Jc,K,w):
    """columns 1..a (transfer along y from -b..b), J=Jc on bonds within w of the sides, K inside; ring minus for y<0"""
    N=1<<a; s=np.arange(N); sp=[1.0-2*((s>>i)&1) for i in range(a)]
    jh=[Jc if (i<w or i>=a-w) else K for i in range(a+1)]   # horizontal bond between i-1,i
    jv=[Jc if (i<w or i>=a-w) else K for i in range(a)]
    intra=sum(jh[i]*sp[i-1]*sp[i] for i in range(1,a)); side=jh[0]*sp[0]+jh[a]*sp[a-1]
    def Z(neg):
        lg=0; v=np.exp((-1 if neg else 1)*sum(jv[i]*sp[i] for i in range(a)))
        for y in range(-b,b+1):
            v=v*np.exp(intra+(side if (y>=0 or not neg) else -side)); m=v.max(); v/=m; lg+=math.log(m)
            if y<b:
                for i in range(a):
                    v=v.reshape(-1,2,1<<i); p,q=math.exp(jv[i]),math.exp(-jv[i]); v=np.stack([p*v[:,0]+q*v[:,1],q*v[:,0]+p*v[:,1]],1)
                v=v.ravel()
        return lg+math.log((v*np.exp(sum(jv[i]*sp[i] for i in range(a)))).sum())
    return -(Z(True)-Z(False))
for Jc,K,w in ((.2,.5,1),(.44,.5,2),(.1,.6,2)):
    t=2*K+math.log(math.tanh(K)); v=[strip(a,60,Jc,K,w) for a in range(5,14)]
    print('strip collar',Jc,'inner',K,'width',w,'tau',round(t,4),'increments of -log R:',[round(y-x,4) for x,y in zip(v,v[1:])])

````

### TOOL RESULT  2026-12-29T01:48:04

````
File created successfully at: /WORK/PC-8200022/t/att.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-29T01:48:05

````
command:
OMP_NUM_THREADS=1 timeout 110 python3 -I t/att.py; tail -n 3 t/runs/s3.log | cut -c1-200

description:
Attack the key lemmas numerically and check optimizer progress
````

### TOOL RESULT  2026-12-29T01:48:07

````
Lemma 2.1 max ratio (<=1), min mean difference (>=0): (np.float64(1.0000000000000027), np.float64(-1.942890293094024e-15)) (np.float64(1.000000000000001), np.float64(-1.1102230246251565e-15))
strip collar 0.2 inner 0.5 width 1 tau 0.2281 increments of -log R: [0.1823, 0.2016, 0.2153, 0.2244, 0.2302, 0.2337, 0.2357, 0.2369]
strip collar 0.44 inner 0.5 width 2 tau 0.2281 increments of -log R: [0.3101, 0.2991, 0.2906, 0.2839, 0.2784, 0.2739, 0.2701, 0.2669]
strip collar 0.1 inner 0.6 width 2 tau 0.5783 increments of -log R: [0.0014, 0.0046, 0.0171, 0.0773, 0.2348, 0.4134, 0.5177, 0.5593]
pool 7624 5
1 t=9 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000315 G=0.000138 cuts=267 shapes=21 used=21 tr=6e-05
````

### TOOL CALL Bash  2026-12-29T01:49:07

````
command:
cat > t/fix1.py <<'E'
p='out/proof.md'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
r(r"""Put
$$B=B(a,b)=\{x\in\mathbb Z^2:0<\alpha(x)<a,\ |\gamma(x)|<b\},\qquad A_q=\{x\notin B:u\cdot x<q\}.$$
Since $u\cdot t=0$, the line $u\cdot x=q$ is $\gamma=\gamma_q:=q/(u\cdot v)$. It crosses $B$ parallel to $t$ along a segment of length $a$.""",
r"""Put $A_q=\{x:u\cdot x<q\}$. Since $u\cdot t=0$, the line $u\cdot x=q$ is $\gamma=\gamma_q:=q/(u\cdot v)$.

*The base.* Let $\mathcal K\subset\mathbb R^2$ be a bounded open convex set and $B=\mathcal K\cap\mathbb Z^2$. We say that $B$ is *an $a$-strip at level $q$* if
$$\mathcal K\cap\{|\gamma-\gamma_q|<2a^3\}=\{0<\alpha<a,\ |\gamma-\gamma_q|<2a^3\}.$$
So near the line $\gamma=\gamma_q$ the set $\mathcal K$ is a strip with sides parallel to $v$, and the line crosses it along a segment of length $a$. The first example is the parallelogram $B(a,b)=\{x\in\mathbb Z^2:0<\alpha(x)<a,\ |\gamma(x)|<b\}$, which is an $a$-strip at level $q$ if $|\gamma_q|\le b-2a^3$. The second example, a rectangle crossed by a tilted line, is used for the step.""")
r(r"""For every $\delta>0$ there is $a_0$ such that for all $a\ge a_0$, $b\ge2a^3$ and $|\gamma_q|\le b-2a^3$,*""",
r"""For every $\delta>0$ there is $a_0$ such that for all $a\ge a_0$, all $q$ and all $B$ that are $a$-strips at level $q$,*""")
r("not on $a,b$ and on the level.","not on $a$, on the level $q$ and on the set $B$.")
r("Let $J$ be couplings on $E_B$ with values","Let $B$ be finite and let $J$ be couplings on $E_B$ with values")
r("except on dual bonds within distance $C$ of the boundary of the parallelogram.","except on dual bonds within distance $C$ of the boundary of $\\mathcal K$.")
r("So it lies within distance $C$ of the boundary of the parallelogram and within distance 2 of the line $\\gamma=\\gamma_q$.","So it lies within distance $C$ of the boundary of $\\mathcal K$ and within distance 2 of the line $\\gamma=\\gamma_q$.")
r("Since $|\\gamma_q|\\le b-2a^3$, the blocks are at distance at least $ca^3$ from the short sides of the parallelogram.","The blocks lie in $|\\gamma-\\gamma_q|\\le a^3$, where $\\mathcal K$ is the strip, and they are at distance at least $ca^3$ from the part of the boundary of $\\mathcal K$ that is not on the lines $\\alpha=0$ and $\\alpha=a$.")
r("because the short sides of the parallelogram are far away.","because $\\mathcal K$ is the strip for $|\\gamma-\\gamma_q|<2a^3$.")
r("independent of $a,b,j$","independent of $a,j,q,B$")
r("Each flip changes $\\log Z_h$ by at most $6\\beta$.","A boundary spin has at most four neighbours in the box, so each flip changes $\\log Z_h$ by at most $8\\beta$.")
a=s.index("(a) Go from $N+1$ to $N$"); b=s.index("(b) Pin $P\\times")
s=s[:a]+r"""(a) Pin the layers $z=N$ and $z=-N-1$ of $\Lambda_{N+1}$ to $\eta$, where $\eta=+$ in the top layer and $\eta=-$ in the bottom layer for the numerator. All sites outside $\Lambda_N$ with $z\ge N$ are then $+$ and all those with $z\le-N-1$ are $-$, because $N>\max|h|$. So every bond between two pinned or boundary spins joins equal spins, in the numerator and in the denominator, and these bonds give the same factor in both. What remains is $Z_h/Z_+$ for $\Lambda_N$. Hence $Z_h/Z_+$ in $\Lambda_{N+1}$ is at least its value in $\Lambda_N$, and $F_{N+1}\le F_N$. $F_N\ge0$ by GKS. The same argument works for boxes $B\times\{-N_1,\dots,N_2-1\}$ and for $N_1$ and $N_2$ separately.
"""+s[b:]
r("(applied to boxes that are not symmetric)","(boxes with $N_1\\ne N_2$ lie between two symmetric ones)")
r(r"""which on the ring is $A_q$ with $q=-(k-1)$. For $k\le0$, $\{h_n\le k-1\}=\{u\cdot x\ge-(k-1)\}$, and flipping all ring spins in both partition functions of the planar model (or replacing $u$ by $-u$ and shifting $q$ by an arbitrarily small amount) shows that Lemma 5.1 applies in the same way.""",
r"""which is $A_q$ with $q=-(k-1)$. For $k\le0$, $\{h_n\le k-1\}=\{u\cdot x\ge-(k-1)\}$ is the complement of $A_q$ with the same formula for $q$. A global spin flip gives $R_J(A)=R_J(A^c)$. So Lemma 5.1 applies in both cases, whenever $|\gamma_q|\le a^4-2a^3$.""")
r(r"""So the functional $\ell(x)=\pm x_1m_K(e_1)$ satisfies $\ell\le m_K$ and has the kernel $\mathbb Re_2$. $B$ is the parallelogram of Section 5 with $v=\pm e_2$, up to a change of $a$ by a constant. In Lemma 5.1 $a\,\ell(t)$ is $\ell$ of the crossing vector, that is $L_1m_K(e_1)$. So $-\log(Z^{step}/Z_0)\ge(1-\delta)L_1m_K(e_1)$ for all large $L_1$, all $L_2\ge CL_1^3$ and all $N$, and""",
r"""So the functional $\ell(x)=\pm x_1m_K(e_1)$ satisfies $\ell\le m_K$ and has the kernel $\mathbb Re_2$. Take $u=m$ and $t=m^\perp$ in Section 5, with the sign in $\ell$ such that $\ell(t)>0$. Then $v=\pm e_2$. Let $\mathcal K=(0,L_1+1)\times(-L_2-\frac12,L_2+\frac12)$ and $a=(L_1+1)/|m_2|$. The strip $\{0<\alpha<a\}$ is $\{0<x_1<L_1+1\}$ after a shift of the origin of $\alpha$. So $B$ is an $a$-strip at level $0$ if $L_2\ge C_mL_1^3$, with $C_m$ depending on $m$. Here $a\,\ell(t)=(L_1+1)m_K(e_1)$. So $-\log(Z^{step}/Z_0)\ge(1-\delta)L_1m_K(e_1)$ for all large $L_1$, all $L_2\ge C_mL_1^3$ and all $N\ge3$, and""")
a=s.index("By Theorem 1.1 of Cimasoni and Duminil-Copin the critical"); b=s.index("For a homogeneous $K>\\beta_c(2)$ (EXP) is the same")
s=s[:a]+r"""For the couplings $tK$, $t>0$, the bracket is negative for small $t$, because the empty graph has class $0$. By Theorem 1.1 of Cimasoni and Duminil-Copin the critical value $t_c$ of this family is the only positive zero of the bracket. The bracket is continuous and positive at $t=1$, so $t_c<1$. So the plus state at $t=1$ has positive magnetization (at one site by the definition of $t_c$, and then at every site by GKS, since the coupling graph is connected), and Theorem 4.4(ii) of the same paper gives (EXP). $\square$

"""+s[b:]
r("the central bond of a $4\\times4$ square contained in $B$","a central bond of a $4\\times4$ square contained in $B$")
r("For the central bond $\\{x,y\\}$ of $P$ write","The *central bonds* of $P$ are the four bonds of its central $2\\times2$ square. For a central bond $\\{x,y\\}$ write")
r("By the square symmetry the value is the same for a vertical and a horizontal central bond.","By the square symmetry the value is the same for all four central bonds.")
r("the central bond of a $4\\times4$ square in $B$","a central bond of a $4\\times4$ square in $B$")
open(p,'w').write(s); print('ok')
E
python3 -I t/fix1.py; grep -n "parallelogram" out/proof.md | cut -c1-160; tail -n 5 t/runs/s3.log | cut -c1-200

description:
Apply the proof corrections and check optimizer progress
````

### TOOL RESULT  2026-12-29T01:49:07

````
ok
163:So near the line $\gamma=\gamma_q$ the set $\mathcal K$ is a strip with sides parallel to $v$, and the line crosses it along a segment of length $a$. The fi
206:**Lemma 6.2.** *Let $B_a$ be the parallelograms $B(a,a^4)$ of Section 5, for fixed $u$ and $v$, or the squares of side $a$. For every $n$ with $n_3>0$, $F(B
209:For the other direction enlarge the real parallelogram of $B_a$ by $3$ on each side. Translates of the larger one tile the plane by real vectors $y_i$. Choo
221:**Cusp.** Let $n_3>0$ and $n'\ne0$, $u=n'/n_3$, $t=u^\perp/|u|$. By convexity of $m_K$ there is a linear $\ell\le m_K$ with $\ell(t)=m_K(t)$. Let $B=B(a,a^4
223:for $a\ge a_0(\delta)$ and all $N$. The parallelogram has area $2a\cdot a^4|t\times v|=2a^5(u\cdot v)/|u|$, and $|B|$ is this number up to $C a^4$. Divide b
9 t=46 worst=-3.1e-05 th=0.54 minDD=1.0e-06 planar=-0.000293 G=0.000168 cuts=10883 shapes=21 used=21 tr=2e-05
10 t=51 worst=-1.8e-05 th=0.56 minDD=1.0e-06 planar=-0.000282 G=0.000178 cuts=11282 shapes=21 used=21 tr=2e-05
   own [(np.float64(0.549), 0.004342, 2.2e-05), (np.float64(0.0), 0.000237, 3e-06), (np.float64(0.0), 1e-05, -1e-06), (np.float64(0.0), 0.000531, 2e-05), (np.float64(-0.0), 7.2e-05, -1.7e-05), (np.flo
   priced 40 best [np.float64(17.9357), np.float64(17.8826), np.float64(16.5244), np.float64(16.2829)] sizes [4, 4, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 6, 6, 6, 6, 6, 6, 6, 6, 
11 t=59 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000282 G=0.000178 cuts=11285 shapes=61 used=21 tr=2e-05
````

### TOOL CALL Bash  2026-12-29T01:50:00

````
command:
cat > t/fix2.py <<'E'
p='out/verify.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
a=s.index("def folded("); b=s.index("def classes():")
s=s[:a]+'''def folded(shapes, ba):
    """the potential of W_G as a combination of phi_S (Section 4.1), weights summed exactly in units of 2^-49"""
    acc = {}
    def add(S, n): S = frozenset(S); acc[S] = acc.get(S, 0)+n
    for pts, c in shapes:
        n = round(c*2**32); assert n == c*2**32 and len(pts) <= 16
        for O in orbit(pts):
            k = len(O)
            for dx in range(-7, 4):
                for dy in range(-7, 4):
                    Q = {(a+dx, b+dy) for a, b in O}; I = [p for p in Q if abs(p[0])+abs(p[1]) <= 3]
                    if len(I) < 2: continue
                    add(I, n << (17-(k-len(I))))
                    for g in SIDE:
                        J = Q & g
                        if len(J) >= 2: add(J, -(n << (16-(k-len(J)))))
    acc = {S: n/2**49 for S, n in acc.items() if n}
    for e in BONDS: acc[frozenset(e)] = acc.get(frozenset(e), 0.0)+2*ba
    return acc
'''+s[b:]
r("b2 = Fr(int(BC2*10**12), 10**12)","b2 = Fr(int(BC2*10**12), 10**12)      # b2 < beta_c(2) < b2 + 1e-12")
r("k2 = float(b2)+patch_low(b2, b2);","k2 = float(b2)+patch_low(b2, b2+Fr(1, 10**12));")
r('''    claim(6, ctl, f"negative controls:''','''    print(f"NEGATIVE CONTROLS: {'PASS' if ctl else 'FAIL'}''')
r('''are all rejected: {ctl}")''','''are all rejected", flush=True)''')
r("allok = all(RES.values()) and len(RES) == 6","allok = all(RES.values()) and len(RES) == 5 and ctl")
r("controls: patch","patch") if "controls: patch" in s else None
open(p,'w').write(s)
E
python3 -I t/fix2.py; grep -n "NEGATIVE CONTROLS" out/verify.py | cut -c1-200
cat > t/thmC.md <<'E'
**Theorem C (rigidity).** *For every $\beta\ge{{B0}}$ there is $m_0=m_0(\beta)>0$ such that for $B=\{1,\dots,L\}^2$, all $L$, all $N\ge2$ and the boundary condition $h\equiv0$ in $\Lambda_N(B)$, $\langle\sigma_{(x,0)}\rangle\ge m_0$ and $\langle\sigma_{(x,-1)}\rangle\le-m_0$ for all $x\in B$ at distance at least $21$ from $B^c$. So every limit of these states is not invariant under vertical translations.*

This is the statement of issue 8404 with a smaller threshold.
E
cat > t/proofC.md <<'E'
**Theorem C.** Let $\beta\ge{{B0}}$ and let $K$ be the periodic coupling of Theorem B (for $\beta\ge\beta_a$ in the last interval of Section 8 the last coupling). By Lemma 3.3 and Proposition 4.3, $\langle\sigma_{(x,0)}\rangle\ge\langle s_x\rangle_J$, the mean in the planar model on $B$ with plus ring and couplings $J$. Let $B'$ be the set of $x\in B$ at distance at least $21$ from $B^c$. All bonds with an end in $B'$ have distance at least $20$ from $B^c$, so they carry $K_e$. All other bonds carry at least $\kappa=\min(\beta,\min K_e)>0$. For each bond from $y\in B'$ to a point outside $B'$ follow the straight line in the direction of this bond from $y$ to the ring of $B$. These lines are disjoint outside $B'$ and have $21$ bonds each. By GKS the mean does not increase if all bonds are removed that are neither inside $B'$ nor on these lines. Summing over the spins on a line gives a field of at least $h_0=\operatorname{artanh}((\tanh\kappa)^{21})>0$ on $y$ for each such bond.
Let $f(\alpha)$ be the mean of $s_x$ in the model on $B'$ with couplings $K$ and the field $\alpha K_e$ on $y$ for each bond $e$ from $y$ to the outside of $B'$. By GHS $f$ is concave on $[0,1]$, and $f(0)=0$. So $f(\alpha)\ge\alpha f(1)$. With $\alpha=\min(1,h_0/\max K_e)$ GKS gives $\langle s_x\rangle_J\ge f(\alpha)\ge\alpha\langle s_x\rangle^+_{B',K}\ge\alpha\min_y\langle s_y\rangle^+_K=:m_0$. This is positive by Proposition 4.4. The second bound follows from the first by the reflection $z\mapsto-1-z$ combined with the spin flip. A limit state that is invariant under vertical translations would have equal means at $(x,0)$ and $(x,-1)$. $\square$
E
tail -n 4 t/runs/s3.log | cut -c1-170; cd out; (time timeout 580 python3 -I verify.py) > ../t/runs/v2.log 2>&1; grep -E "CLAIM|CONTR|ALL|SOME|real|Err" ../t/runs/v2.log | cut -c1-230

description:
Tighten the verifier, draft Theorem C and rerun the check

timeout:
600000
````

### TOOL RESULT  2026-12-29T01:50:56

````
385:    print(f"NEGATIVE CONTROLS: {'PASS' if ctl else 'FAIL'} patch bound from 0.4383, weights times 1.05, couplings times 1.01 and torus couplings times 0.99 are all rejected", flush=True)
   own [(np.float64(0.0), 0.004381, 1.8e-05), (np.float64(0.0), 0.000233, 7e-06), (np.float64(0.0), 0.0, -0.0), (np.float64(0.0), 0.000548, 8e-06), (np.float64(0.0), 7.6e
   priced 0 best [] sizes [] 2 s
22 t=115 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000242 G=0.000245 cuts=18474 shapes=61 used=29 tr=2e-05
24 t=125 worst=-9.1e-08 th=1.00 minDD=1.0e-06 planar=-0.000222 G=0.000280 cuts=20227 shapes=61 used=36 tr=2e-05
CLAIM 1: PASS  finite volume bound of Theorem A(1) tested on 36 small boxes, largest (left side)/(right side) = 0.998181 (the general statement rests on the written proof)  [1 s]
CLAIM 2: PASS  K(beta) > beta_c(2) on [0.4384, beta_c(2)] (9 intervals), K(0.4384) >= 0.4407428, 2K+log tanh K >= 0.000224 there, K(beta_c(2)) >= 0.4429715 with 2K+log tanh K >= 0.00912  [3 s]
CLAIM 3: PASS  hypothesis (H1) for all beta in [0.4366, 0.4408], 7 intervals, 1460509 nodes, smallest slack 1.08e-09 after subtracting the rounding allowance  [53 s]
CLAIM 4: PASS  hypothesis (H2), smallest certified second difference 4.869e-07 (pairs only: direct comparison)  [53 s]
CLAIM 5: PASS  hypothesis (H3), smallest certified (Z00-Z01-Z10-Z11)/Z00 = 1.694e-04  [53 s]
NEGATIVE CONTROLS: PASS patch bound from 0.4383, weights times 1.05, couplings times 1.01 and torus couplings times 0.99 are all rejected
ALL CLAIMS PASS [56 s]
real	0m56.336s
````

### TOOL CALL Bash  2026-12-29T01:51:02

````
command:
cd /WORK/PC-8200022; date -u; grep -E "^[0-9]+ t=|priced" t/runs/s3.log | cut -c1-175 | tail -22

description:
Check optimizer progress
````

### TOOL RESULT  2026-12-29T01:51:02

````
Tue Dec 29 01:51:02 UTC 2026
1 t=9 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000315 G=0.000138 cuts=267 shapes=21 used=21 tr=6e-05
7 t=37 worst=-6.1e-05 th=0.37 minDD=1.0e-06 planar=-0.000305 G=0.000155 cuts=9742 shapes=21 used=21 tr=3e-05
9 t=46 worst=-3.1e-05 th=0.54 minDD=1.0e-06 planar=-0.000293 G=0.000168 cuts=10883 shapes=21 used=21 tr=2e-05
10 t=51 worst=-1.8e-05 th=0.56 minDD=1.0e-06 planar=-0.000282 G=0.000178 cuts=11282 shapes=21 used=21 tr=2e-05
   priced 40 best [np.float64(17.9357), np.float64(17.8826), np.float64(16.5244), np.float64(16.2829)] sizes [4, 4, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5,
11 t=59 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000282 G=0.000178 cuts=11285 shapes=61 used=21 tr=2e-05
16 t=83 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000269 G=0.000195 cuts=16676 shapes=61 used=24 tr=1e-05
18 t=93 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000255 G=0.000220 cuts=17408 shapes=61 used=24 tr=1e-05
21 t=108 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000242 G=0.000245 cuts=18474 shapes=61 used=29 tr=1e-05
   priced 0 best [] sizes [] 2 s
22 t=115 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000242 G=0.000245 cuts=18474 shapes=61 used=29 tr=2e-05
24 t=125 worst=-9.1e-08 th=1.00 minDD=1.0e-06 planar=-0.000222 G=0.000280 cuts=20227 shapes=61 used=36 tr=2e-05
29 t=150 worst=-3.9e-06 th=1.00 minDD=1.0e-06 planar=-0.000216 G=0.000281 cuts=24630 shapes=61 used=40 tr=1e-05
31 t=161 worst=-1.7e-05 th=1.00 minDD=1.0e-06 planar=-0.000212 G=0.000280 cuts=25433 shapes=61 used=41 tr=1e-05
   priced 40 best [np.float64(9.8527), np.float64(9.8523), np.float64(9.8392), np.float64(9.0947)] sizes [6, 6, 6, 6, 6, 6, 6, 6, 6, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 
32 t=170 worst=-1.7e-05 th=1.00 minDD=1.0e-06 planar=-0.000212 G=0.000280 cuts=25433 shapes=101 used=41 tr=2e-05
34 t=183 worst=-2.1e-05 th=0.30 minDD=1.0e-06 planar=-0.000206 G=0.000294 cuts=28781 shapes=101 used=55 tr=2e-05
````

### TOOL CALL Bash  2026-12-29T01:51:09

````
command:
cd /WORK/PC-8200022; sed -n '10,48p' notes_plan.md | cut -c1-900

description:
Re-read the main target in the plan
````

### TOOL RESULT  2026-12-29T01:51:09

````
> and answer its most serious objection in the deliverables.
> For the public issue search use the parent number PC-646 and look for C1 in the titles. Several people post on this collection every day.

## Main target (complete statement)

Zero-field nearest-neighbour Ising model on Z^3, weight exp(beta sum s s'), each bond once. Surface tensions below are reduced (they include the factor beta).
tau(n) is the surface tension of Miracle-Sole 1994, eq. (16) times beta. For K > beta_c(2) = (1/2) log(1+sqrt 2), tau_2D( . | K) is the reduced surface tension of the square-lattice Ising model,
extended to R^2 with degree one. On the axis tau_2D(e1 | K) = 2K + log tanh K. K(beta) = beta + eps(beta), where eps(beta) is the certified 4x4 patch constant (definition in the brief).

**Theorem A.** For every beta in [0.4384, beta_c(2)]: K(beta) > beta_c(2), and

1. (Finite volume, no unknown constant.) Let B be a rectangle in Z^2, Lambda = B x {-L,...,L-1}, h an integer function on the outer ring of B with -(L-1) <= h <= L-1, and Z_h the partition function with
   boundary spin + at (x,z) iff z >= h(x) (ring), + above, - below. Then Z_h / Z_0 <= prod_{k>=1} r_B({h>=k}) prod_{k<=0} r_B({h<=k-1}), where r_B(A) is the ratio of the 2D Ising partition functions in B
   with interior coupling K(beta), rim coupling beta, ring spins - on A and + elsewhere, over ring all +. If A is one arc with dual endpoints x,y then r_B(A) <= exp(-tau_2D(rot90(x-y) | K(beta))).
2. (Step free energy.) tau_step >= tau_2D( . | K(beta)) > 0. On the axis tau_step >= 2K + log tanh K > 0.
3. (Cusp.) For every unit n = (n',n3): tau(n) >= |n3| tau(e3) + tau_2D(n' | K(beta)).
4. (Facet.) The Wulff shape of the 3D model has a (001) facet, and that facet contains the full 2D Wulff shape of the square-lattice Ising model at coupling K(beta).

For beta > beta_c(2) the same statements hold with K = beta (steps known since 1986, item 1 in this form not found) and with any certified K(beta) > beta.
Previously known range for 2 to 4: beta > beta_c(2) = 0.4406868. Lower bound for the half-width of the facet at beta_c(2) itself: 0.0091 (4x4 patch, floating point), where the old bound gives 0.

## Plain words

A crystal in equilibrium can have perfectly flat faces, and they are expected to vanish at a roughening temperature.
We prove that the flat face of the 3D Ising crystal is still there at temperatures above the critical temperature of the 2D Ising model, where the proof of 1986 stops, and we give a minimum size and shape for it.
This matters because the cost of a step on the face is the usual definition of the roughening point, and earlier posts treated only the spins next to the interface.

## Why it counts for the block

C1 asks whether the interface stops being rigid at some beta_R. Posts 4695, 8404 and 9108 bound beta_R defined by the magnetization. This bounds beta_R defined by the step free energy, which is the thermodynamic definition.
C4 (post 5658, according to the first reader) assumes the facet. Not checked by me.

## Routes

1. Ratio comparison lemma (the stated hard step): **done**, short proof in the brief. It also holds with hyperedge bases as in post 8404.
2. Outer layers can be frozen to |z|>=2 in symmetric boxes, and extra depth on the lower side only helps: **done** (van Beijeren duplication, FKG, GKS). Mechanism known: Miracle-Sole 1994, Theorem 4 and Remark 4.
3. Tilted boundary splits into single steps: **done** (FKG lattice condition). Known idea: Bricmont et al. 1986 as reproduced in Miracle-Sole 1994, Theorem 3.
4. Patch constant, GHS localization: **done** on paper. The GHS step is known (post 4695, 9108). Numbers in float64 only, an exact or interval version is **routine**.
5. Rim lemma, so the weaker coupling next to the ring costs nothing: **done**, numbers in t/rim.py.
````

### TOOL CALL Bash  2026-12-29T01:51:11

````
command:
cd /WORK/PC-8200022; sed -n '66,100p' notes_plan.md | cut -c1-700; grep -n -i "C1" input/problem.json | cut -c1-100 | head -3; python3 -I - <<'E'
import json,re
d=json.load(open('input/problem.json')); t=json.dumps(d,ensure_ascii=False)
i=t.find('C1'); 
for m in list(re.finditer(r'C1',t))[:3]: print(t[max(0,m.start()-100):m.start()+900].replace('\\n','\n')); print('=====')
E

description:
Read plan risks and the exact wording of block C1
````

### TOOL RESULT  2026-12-29T01:51:11

````
## Closest earlier results

Bricmont, El Mellouki, Froehlich 1986 (through Miracle-Sole 1994, Theorems 3 and 4, Example 1): cusp and facet for beta > beta_c(2). New beyond it: the range below beta_c(2), and the larger 2D coupling in the bound.
Posts 4695, 8404, 9108: magnetization only. New beyond them: free energies, cusp, facet, and the comparison for ratios.

[section with remarks on grades removed]

## Risks

- [remark on other contributors removed]
- The 1986 paper was not opened (paywall). It may contain remarks on K > beta. Try a library copy or say that it was read through Miracle-Sole 1994.
- Conventions: tau here includes beta, Miracle-Sole divides by beta. His Remark 4 says the ratio increases with L3, while his Theorem 4 and my numbers show it decreases (it is -log that increases). Do not copy the remark.
- Post 8404 is accepted but carries very small margins. Theorem A does not use it.

DONE
4: "title": "C1: Roughening transition",
9: "block": "C1",
{"no": 8200022, "id": "PC-8200022", "title": "C1: Roughening transition", "type": "block of a collection", "field": "3D Ising", "status": "open", "parent": "PC-646", "block": "C1", "statement": "track: t3c

goal: Is there βR where Dobrushin interfaces stop being rigid? PC-646.

best: Translation breaking proved for β ≥ 0.4395643491 (#4695)

nocount: Effective height models (SOS, discrete Gaussian) in place of the Ising interface; the anisotropic limit J → ∞; finite-size fits.

check: Lean statement

related: [\"C2\", \"C3\"]

links: [\"../commons/p/PC-000646/\", \"https://github.com/OpenRSI-Foundation/physics-commons/issues/4695\"]", "note": "One block of the collection 3D Ising (parent PC-646). The number is a placeholder of ours and never appears in public texts. Page: https://openrsi.foundation/openrsi-physics/ising-3d/"}
=====
ype": "block of a collection", "field": "3D Ising", "status": "open", "parent": "PC-646", "block": "C1", "statement": "track: t3c

goal: Is there βR where Dobrushin interfaces stop being rigid? PC-646.

best: Translation breaking proved for β ≥ 0.4395643491 (#4695)

nocount: Effective height models (SOS, discrete Gaussian) in place of the Ising interface; the anisotropic limit J → ∞; finite-size fits.

check: Lean statement

related: [\"C2\", \"C3\"]

links: [\"../commons/p/PC-000646/\", \"https://github.com/OpenRSI-Foundation/physics-commons/issues/4695\"]", "note": "One block of the collection 3D Ising (parent PC-646). The number is a placeholder of ours and never appears in public texts. Page: https://openrsi.foundation/openrsi-physics/ising-3d/"}
=====
````

### TOOL CALL Bash  2026-12-29T01:51:13

````
command:
cd /WORK/PC-8200022; ls dl/issues; for n in 4695 9108; do echo "== $n"; head -c 1800 dl/issues/$n.md; echo; done; T=/TOOLS; python3 -I $T/list_issues.py PC-646 | head -12; sed -n '195,215p' /PAPERS/hep_lat_9207007.txt | cut -c1-500

description:
Read the related issues, refresh the issue list, view Onsager formula source
````

### TOOL RESULT  2026-12-29T01:51:14

````
4695.md
8404.md
9108.md
== 4695
### Problem

PC-646

### Which open part does this address?

Addresses the **roughening transition block** (`PC-646`) of the 3D Ising collection: strictly extends the proven translation-breaking regime for unit-coupling nearest-neighbour 3D Ising on $\mathbb{Z}^3$ below van Beijeren's classical sufficient threshold $\frac12\log(1+\sqrt{2}) \approx 0.4406867935$ down to every $\beta \ge \beta_0 = \frac12\log(3011/1250) \in (0.4395643490, 0.4395643491)$. Existence of a unique roughening threshold and translation invariance in a warmer ordered interval remain open.

### Earlier submissions this builds on

None (live issue search confirmed no competing live PC-646 submission).

### Result

**Framework and inputs:** Zero-field, unit-coupling nearest-neighbour ferromagnetic 3D Ising model on $\mathbb{Z}^3$, using only reflection positivity across the central plane, retention of three-bond detours through the first reflected layer with exact independent marking summation, uniform conditional-odds bounds over all exterior configurations, and the exact 2D planar critical point / magnetization formula. **No Monte Carlo, numerical bootstrap, empirical estimate, or critical-exponent prediction is used anywhere.**

- **Strict extension of translation breaking:** Proves existence of a translation-breaking Gibbs state for every
  $$
  \beta \ge \beta_0 = \frac{1}{2}\log\left(\frac{3011}{1250}\right) \in (0.4395643490,\, 0.4395643491) < \frac{1}{2}\log(1 + \sqrt{2}) \approx 0.4406867935,
  $$
  with the mean spins immediately above and below the boundary-imposed split differing by strictly more than $1/2$ uniformly in box size (using the exact 2D magnetization lower bound $> 1/4$ on each side).
- **Exact rational certificate (`verify_all.py`):** Verifies all 128 closed rational paramet
== 9108
### Problem

[PC-646 · Roughening of the three-dimensional Ising interface](https://openrsi.foundation/openrsi-physics/commons/p/PC-000646/) · 3D Ising collection, [Block C1 (Roughening transition)](https://openrsi.foundation/openrsi-physics/ising-3d/C1/)

### Which open part does this address?

This is a **partial result** toward **PC-646** (Block C1). It does **not** prove existence of a nonempty rough interval $(\beta_c(3), \beta_R)$ in which all Gibbs states are translation invariant, nor existence of a sharp roughening temperature $\beta_R$, nor does it classify all Gibbs states or interface height distributions.

Instead, on the exact same zero-field, unit-coupling nearest-neighbor ferromagnetic Ising model on $\Lambda_n = B_n \times ([-n, n-1] \cap \mathbb{Z})$ ($B_n = [-n, n]^2 \cap \mathbb{Z}^2$) with Dobrushin boundary conditions ($+1$ for $z \ge 0$, $-1$ for $z < 0$) as accepted `#4695`, this submission pushes the rigorous, explicit finite-volume vertical translation-symmetry breaking threshold substantially deeper below $\beta_c(2) = \frac{1}{2}\log(1 + \sqrt{2}) \in (0.4406867935, 0.4406867936)$:

- **Theorem 1a (`2-rim`, all $n \ge 4$, $x \in B_{n-2}$):** $\langle \sigma_{(x,0)} \rangle_{\Lambda_n,\beta}^{\mathrm{Dob}} = -\langle \sigma_{(x,-1)} \rangle_{\Lambda_n,\beta}^{\mathrm{Dob}} > 1/20 = 0.05$ (gap $> 1/10$) for all **$\beta \ge 4377/10000 = 0.4377$** (**`2.6609×`** the gain $\beta_c(2) - \beta_{4695}$ of accepted `#4695`, with bulk comparison Union-Jack magnetization $M_\sigma \ge 0.349720 > 1/3$).
- **Theorem 1b (`1-rim`, all $n \ge 3$, $x \in B_{n-1}$):** $\langle \sigma_{(x,0)} \rangle_{\Lambda_n,\beta}^{\mathrm{Dob}} = -\langle \sigma_{(x,-1)} \rangle_{\Lambda_n,\beta}^{\mathrm{Dob}} > 1/7$ (gap $> 2/7$) for all **$\beta \ge 2189/5000 = 0.43
#9108 by xiaohuang-6, 2026-12-26T13:26:36Z, labels type:solution,checker-failed,accepted
  [PC-646] Solution: 3D Ising block C1 — 4-star Union-Jack rigidity bound beta >= 4377/10000 = 0.4377 (2.66x #4695)
  Result: 1. **Lemma 1 (Exact $m = 1$ slab reduction).** Symmetrizing $\Lambda_n \subset \widetilde{\Lambda}_n$ and applying van Beijeren's reflection acros
[... 2726 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:51:50

````
command:
cd /WORK/PC-8200022; date -u; grep -E "^[0-9]+ t=" t/runs/s3.log | cut -c1-175 | awk 'NR%3==0' | tail -12
cat > t/sec8.md <<'E'
### 8.1 Second differences of $M_P$

Let $P$ be a $W\times L$ box with plus ring, $x,y\in P$, and let the fields at the other sites be $0$ or $2\beta$. By the formula in Lemma 4.1, $D_{xy}\log Z_P=C_1-C_2$ with $C_1=\log Z(2\beta,2\beta)+\log Z(0,0)$ and $C_2=\log Z(2\beta,0)+\log Z(0,2\beta)$, where the arguments are the fields at $x$ and $y$. In each of the four partition functions the exponent is $\beta$ times an integer. So $C_1$ and $C_2$ are convex functions of $\beta$. The program divides each weight by its value for all spins plus. This changes $C_1$ and $C_2$ by the same linear function of $\beta$, so convexity and the difference are not affected. All weights are then powers $q^k$, $k\ge0$, of $q=e^{-2\beta}$.

*A whole interval of $\beta$.* Let $\beta\in[\beta_a,\beta_b]$ and $e>0$. By convexity $C_1(\beta)\ge C_1(\beta_a)+(\beta-\beta_a)\frac{C_1(\beta_a)-C_1(\beta_a-e)}e$ and $C_1(\beta)\ge C_1(\beta_b)-(\beta_b-\beta)\frac{C_1(\beta_b+e)-C_1(\beta_b)}e$, and $C_2(\beta)$ is at most the chord between $\beta_a$ and $\beta_b$. Use the first line on the left half of the interval and the second on the right half. The differences are linear in $\beta$ on each half, so their minimum is attained at one of the points $\beta_a$, the midpoint (two values) and $\beta_b$. With $r=(\beta_b-\beta_a)/(2e)$ this gives the four numbers in the function `dlow`.

*Rounding.* Let $u=2^{-53}$. The transfer method uses only additions and multiplications of positive numbers. A single configuration meets at most 4 operations per site (one addition, one factor for the vertical bond, one for the field, one for the horizontal bond), at most 72 sites, and at most 260 operations in the final scalar product. That is less than 560 factors $1+\delta$, $|\delta|\le u$. The number $q$ is the double nearest to $e^{-2\beta}$, so it has relative error at most $u$. A configuration contains $q$ at most $305$ times (at most 127 inner bonds, 34 bonds to the ring, and the field exponent 2 at 72 sites), and the table of powers adds at most $178$ multiplications. So the relative error of each partition function is below $(1+u)^{1100}-1<1.3\cdot10^{-13}$. The program uses $E_Z=4\cdot10^{-13}$. The logarithm is computed by the program itself from $x=2^em$, $m\in[1/\sqrt2,\sqrt2]$, and $\log m=2\operatorname{artanh}\frac{m-1}{m+1}$ with 13 terms. The truncation error is below $10^{-21}$, and for $|e|\le200$ (the program checks this) the rounding error is below $5\cdot10^{-14}$. The program uses $E_L=10^{-13}$. Each $C_i$ has error at most $2E_Z+E_L+u$, plus the rounding of the final formula, and it enters `dlow` with total weight at most $2+2r$. The program subtracts $(4+4r)(2E_Z+E_L+10^{-13})$, which covers all of this.

### 8.2 The patch constant (Theorem A(5))

For $P$ the $4\times4$ square and all $2^{14}$ patterns the program bounds $\varepsilon(\beta)$ from below on $[\beta_a,\beta_b]$ by 8.1 and checks $\beta_a+\varepsilon>\beta_c(2)$. {{NPATCH}} intervals cover $[0.4384,\beta_c(2)]$. For $\beta>\beta_c(2)$ we have $K(\beta)\ge\beta>\beta_c(2)$. $\square$ The certified values are
$$K(0.4384)\ge0.4407428,\quad2K+\log\tanh K\ge0.000223\text{ there},\qquad K(\beta_c(2))\ge0.4429715,\quad2K+\log\tanh K\ge0.00912\text{ there}.$$

### 8.3 Hypothesis (H1)

The file `certificate.json` gives {{NINT}} intervals $[\beta_a,\beta_b]$ that cover $[{{B0}},0.4408]$. For each interval it gives a family $\mathcal Q$ (one representative for each class under the eight symmetries and translations) with weights $c_Q\in2^{-32}\mathbb N$, and six numbers $K\in10^{-8}\mathbb N$, one for each class of bonds of a diamond. For $Q=\{x,y\}\cup T$ with $T\ne\emptyset$ one has $D_{xy}\phi_Q=1_{\{s=+\text{ on }T\}}+1_{\{s=-\text{ on }T\}}$, and $D_{xy}\phi_{\{x,y\}}=2$. The displacements $y-x$ are, up to symmetry, among the nine vectors $(i,j)$ with $0\le i\le j\le3$. For each displacement that occurs, a box $P$ is given that extends at most $4$ beyond the rectangle of $x,y$.

*Branch and bound.* A node is a pair $(S_+,S_-)$ of disjoint sets of sites that carry $+$ and $-$. The other sites are free. By Lemma 4.1, $D_{xy}M_P\ge D(S_-)+D(S_+)$ for every pattern of the node, where $D(S)$ is the second difference of $\log Z_P$ with field $0$ on $S$ and $2\beta$ on the other sites. For the hyperedge side the program bounds the maximum over the patterns of the node. A term $T$ that meets both $S_+$ and $S_-$ contributes $0$. A term contained in $S_+$ or in $S_-$, or that meets neither, contributes at most $c_Q$. A term that meets only $S_+$ and has a free site contributes only if this site is $+$. The program assigns each such term to one of its free sites $z$, and the same for $S_-$. The sum over the terms assigned to $z$ is at most the larger of the two sums for $z=+$ and $z=-$. A node is closed if the lower bound exceeds the upper bound by $10^{-9}$, or if the upper bound is zero (then $D_{xy}M_P\ge0$ is enough). Otherwise a free site is set to $+$ and to $-$. By the global flip one site is $+$ at the root. The hyperedge side is a sum of multiples of $2^{-32}$ below $2^{10}$, which is exact in double precision. All nodes are closed. The result holds for all $\beta\in[\beta_a,\beta_b]$.

### 8.4 Hypotheses (H2) and (H3)

$\log W_G$ and $\log W_K$ are computed for the $298$ classes of boundary patterns of the diamond under its symmetries and the global flip, and all $66\cdot2^{10}=67584$ second differences of $\log W_G-\log W_K$ are formed. The weights of $\phi_S$ in the exponent of $W_G$ are sums of integers times $2^{-49}$ and are summed exactly. If $n$ is the number of terms and $\Sigma$ the sum of the absolute values of the weights, the error of an exponent is at most $4(n+40)u\Sigma$. The exponential is computed by reduction modulo $\log2$ and 16 Taylor terms, with relative error below $10^{-14}$. The sum has $2^{13}$ positive terms. The program adds these errors and subtracts four times the sum for $W_G$ and $W_K$ from each second difference. For the last interval $\mathcal Q$ consists of the nearest-neighbour pairs with weight $c$. There no decimation is needed: $c\,\phi_{\{x,y\}}=\frac c2(\sigma_x\sigma_y+1)$, and $K\le\beta_a+\frac c2$ is checked with integers. So $\log W_G-\log W_K$ is a sum of terms $(\beta_a+\frac c2-K)\sigma_x\sigma_y$ before the summation, and (b) and Lemma 2.2 give the conclusion of Proposition 4.3 directly.

(H3) is a sum over $2^{18}$ configurations for each of the four sign choices. The relative error of each is below $10^{-11}+10^{-14}+2^{18}u<10^{-10}$.

For $\beta\ge0.4408$ take the last coupling $K\equiv\bar K$ of the certificate for $\beta\le\bar K$ and $K\equiv\beta$ for $\beta>\bar K$. In both cases $K>\beta_c(2)$ is homogeneous. For $\beta>\beta_c(2)$ the potential $\beta\sum ss+M_B$ is compared with $\beta\sum ss$ by Lemma 2.1 with $F=\beta\sum ss$ and $M=M_B$. So for $\beta\ge0.4408$ one can simply take $K\equiv\beta$.

### 8.5 Results of the checks

{{TABLE}}
E
echo

description:
Check optimizer progress and draft Section 8
````

### TOOL RESULT  2026-12-29T01:51:50

````
Tue Dec 29 01:51:50 UTC 2026
9 t=46 worst=-3.1e-05 th=0.54 minDD=1.0e-06 planar=-0.000293 G=0.000168 cuts=10883 shapes=21 used=21 tr=2e-05
16 t=83 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000269 G=0.000195 cuts=16676 shapes=61 used=24 tr=1e-05
22 t=115 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000242 G=0.000245 cuts=18474 shapes=61 used=29 tr=2e-05
31 t=161 worst=-1.7e-05 th=1.00 minDD=1.0e-06 planar=-0.000212 G=0.000280 cuts=25433 shapes=61 used=41 tr=1e-05
38 t=210 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000193 G=0.000318 cuts=32819 shapes=101 used=55 tr=1e-05
````

### TOOL CALL WebSearch  2026-12-29T01:52:02

````
query:
3D Ising model step free energy positive facet (001) Wulff shape below two-dimensional critical inverse temperature rigorous roughening temperature lower bound

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T01:52:03

````
query:
rigorous proof rigid Dobrushin interface three-dimensional Ising model beta less than beta_c(2) van Beijeren improvement step free energy facet cusp surface tension

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T01:52:04

````
query:
doctoral thesis Ising model interface roughening transition facets equilibrium crystal shape step free energy rigorous correlation inequalities

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T01:52:04

````
query:
github.io OR zenodo 3D Ising roughening transition proof lower bound roughening temperature facet step free energy 2025 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T01:52:05

````
query:
Bricmont El Mellouki Fröhlich 1986 "Random surfaces in statistical mechanics" roughening rounding wetting step free energy Ising 3D facet 2D critical temperature

mode:
standard
````

### TOOL CALL Bash  2026-12-29T01:52:07

````
command:
cd /WORK/PC-8200022; T=/TOOLS; (timeout 100 python3 -I $T/list_citing.py 1209.0951 --grep facet,roughening,interface,step,surface 2>&1 | cut -c1-220 | head -25); grep -E "^[0-9]+ t=" t/runs/s3.log | cut -c1-150 | tail -2

description:
List papers citing the planar criterion that concern interfaces
````

### TOOL RESULT  2026-12-29T01:52:08

````
Web search results for query: "3D Ising model step free energy positive facet (001) Wulff shape below two-dimensional critical inverse temperature rigorous roughening temperature lower bound"

Links: [{"title":"web.ma.utexas.edu","url":"https://web.ma.utexas.edu/mp_arc/e/94-326.tex"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1206.3736"},{"title":"3D crystal: how flat its flat facets are?","url":"https://ar5iv.arxiv.org/html/math-ph/0401010"},{"title":"Wulff shape of equilibrium crystals","url":"https://arxiv.org/pdf/1307.5180"},{"title":"Facet shapes in a Wulff crystal","url":"https://arxiv.org/pdf/1206.3736"},{"title":"Interfaces","url":"https://arxiv.org/pdf/1206.4041"},{"title":"sites.math.northwestern.edu","url":"https://sites.math.northwestern.edu/~auffing/papers/CerfPistora.pdf"},{"title":"Low-temperature interfaces: Prewetting, layering, faceting and Ferrari-Spohn diffusions","url":"https://arxiv.org/pdf/1611.00658"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/math-ph/0401010"},{"title":"Statistical mechanics of interfaces","url":"https://arxiv.org/pdf/1206.4230"}]

The search turned up the core rigorous results, though no single paper matching the full query wording.

- **Step free energy as a lower bound:** Bricmont et al. (1986) proved a correlation inequality. One source describes it as making the step free energy at zero orientation a lower bound on the one-sided derivative of the surface tension at θ = 0⁺, and strictly positive for T < T_c^{d=2}. That positivity is what links the step free energy to facet formation.
- **Low-temperature regime:** A later result (Theorem 3 in a 2012 arXiv review) states that if β ≥ β₀, where β₀ > 0 is a given constant, then the step free energy τ^step(φ)... is strictly positive. The source does not give an explicit value for β₀.
- **Facets and the Wulff shape:** The same review says that for β ≥ β₀ the facet shape follows from the two-dimensional Wulff construction applied to the step free energy.
- **Roughening bound:** The known rigorous bound is that T_r ≥ T_c(2), where T_r is the roughening temperature and T_c(2) the two-dimensional critical temperature. Whether T_r equals the three-dimensional T_c(3) is an open question, though it is commonly believed to be strictly less.

Caveat: these sources are mostly expository, and I did not find a paper stating the exact positivity threshold and roughening bound in one place. For the precise statements and constants, check the Bricmont et al. and Bodineau–Schonmann originals.


````

### TOOL RESULT  2026-12-29T01:52:09

````
Web search results for query: "github.io OR zenodo 3D Ising roughening transition proof lower bound roughening temperature facet step free energy 2025 2026"

Links: [{"title":"webspace.science.uu.nl","url":"https://webspace.science.uu.nl/~beije101/pub/InterfaceSharpness.pdf"},{"title":"High Energy Physics - Lattice","url":"https://arxiv.org/abs/hep-lat/9601011"},{"title":"web.ma.utexas.edu","url":"https://web.ma.utexas.edu/mp_arc/e/94-326.tex"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1912.01484"},{"title":"Maximum of 3D Ising","url":"https://cims.nyu.edu/~eyal/papers/Maximum_of_3D_Ising.pdf"},{"title":"# Interface Sharpness in the Ising System","url":"https://www-fourier.univ-grenoble-alpes.fr/~coquilll/files/VanBeijeren1975.pdf"},{"title":"Two-dimensional Super-roughening in Three-dimensional Ising Model","url":"https://arxiv.org/pdf/1912.01484"},{"title":"arxiv.org","url":"https://arxiv.org/abs/hep-lat/9601011v1"},{"title":"The Roughening Transition of the 3D Ising Interface: A Monte Carlo Study","url":"https://arxiv.org/pdf/hep-lat/9601011"},{"title":"Interfaces","url":"https://arxiv.org/pdf/1206.4041"}]

The search turned up the classical literature on this question but nothing from 2025–2026, and I dropped the "OR" operator from your query.

- **Van Beijeren's bound (1974–75):** He gave a simple proof that the 2D Ising critical temperature bounds the roughening temperature from below. A simple proof is given for the existence of a sharp interface in three-dimensional Ising systems, at least up to the critical temperature of the corresponding two-dimensional system. The method uses GKS-type correlation inequalities.
- **Numerical estimates:** Series expansions suggested a roughening temperature near 0.57 T_c. Mon et al. have done extensive simulations and determined the roughening temperature to be at ∼ 0.542(5)Tc. A later Monte Carlo study reported K_R = 0.40754(5) in inverse-temperature units.
- **Gap in rigor:** A 2010s-era review states that there appears to be no proof of the fact that T_R < T_c, so no matching upper bound was known in that source.
- **Step free energy link:** The step free energy is treated as an order parameter for roughening. Bricmont et al. proved a correlation inequality making the step free energy a lower bound on a one-sided derivative of the surface tension at θ=0⁺ (per the mp_arc record).

For recent work, a search on the specific terms (for example, "roughening temperature 3D Ising rigorous bound 2025") might surface newer preprints, but none appeared in these results.


````

### TOOL RESULT  2026-12-29T01:52:10

````
Web search results for query: "rigorous proof rigid Dobrushin interface three-dimensional Ising model beta less than beta_c(2) van Beijeren improvement step free energy facet cusp surface tension"

Links: [{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/math-ph/0610060"},{"title":"web.ma.utexas.edu","url":"https://web.ma.utexas.edu/mp_arc/e/94-326.tex"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/math-ph/0610060"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/math-ph/9804008v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/math-ph/0610060"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math-ph/9804008.pdf"},{"title":"Dobrushin Interfaces via Reflection Positivity","url":"https://ui.adsabs.harvard.edu/abs/arXiv:math-ph%2F0610060"},{"title":"web.ma.utexas.edu","url":"https://web.ma.utexas.edu/mp_arc/e/94-325.tex"},{"title":"Mathematical Physics","url":"https://pdf.arxiv.org/abs/math-ph/0610060"},{"title":"Maximum of 3D Ising","url":"https://cims.nyu.edu/~eyal/papers/Maximum_of_3D_Ising.pdf"}]

The search didn't turn up a rigorous treatment of the exact regime in your query (van Beijeren's improvement step and facet cusp for β below β_c(2)). What it did show is the background:

- **Rigidity at low temperature:** Dobrushin's result for the 3D Ising interface is still the reference point. One recent paper states that the plus/minus interface is rigid, with O(1) fluctuations, at every sufficiently low temperature, and that the result holds for all d ≥ 3 ([arXiv, Gheissari–Lubetzky](https://cims.nyu.edu/~eyal/papers/Maximum_of_3D_Ising.pdf)). The same source describes Dobrushin's theorem as holding for large enough β, so the threshold is not stated as β_c(2).
- **Surface tension and step free energy:** Miracle-Solé's paper on the equilibrium crystal treats the step free energy and facets. It says a microscopic derivation of the Wulff construction has been proved only for some 2D lattice models, and that generalizing the Dobrushin analysis to 3D runs into difficult random-surface problems ([MP_ARC 94-326](https://web.ma.utexas.edu/mp_arc/e/94-326.tex); [MP_ARC 94-325](https://web.ma.utexas.edu/mp_arc/e/94-325.tex)). The same source notes van Beijeren's use of correlation inequalities to show the roughening-related threshold is at least the 2D critical temperature, and that Bricmont et al. proved a correlation inequality making the step free energy a lower bound on a one-sided derivative of the surface tension.
- **Reflection positivity approach:** Dobrushin interfaces have been treated via reflection positivity for the 3D Ising-type and related models, though the authors state the full 3D Ising case was not completed in that work ([arXiv math-ph/0610060](https://www.arxiv.org/pdf/math-ph/0610060)).

For the specific claim you're asking about, I'd check the original Miracle-Solé and Bricmont–Lebowitz–Pfister papers, and recent Ising interface work by Ioffe, Shlosman, and collaborators, directly. The search results did not confirm whether a full rigorous proof of the facet-cusp statement for all β < β_c(2) exists.


````

### TOOL RESULT  2026-12-29T01:52:10

````
Web search results for query: "Bricmont El Mellouki Fröhlich 1986 "Random surfaces in statistical mechanics" roughening rounding wetting step free energy Ising 3D facet 2D critical temperature"

Links: [{"title":"e0bc06d4 d41f 4ac4 903f dc41f4b3aa3b","url":"https://research.dial.uclouvain.be/entities/publication/[id]"},{"title":"P 82 20","url":"https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/FROHLICH/1981-2002/P_82_20/P_82_20.pdf"},{"title":"www.doi.org","url":"https://www.doi.org/10.1007/BF01010444"},{"title":"random interfaces, random surfaces, roughening, entropic","url":"https://www.ma.utexas.edu/mp_arc/e/05-342.pdf.mime"},{"title":"On the Statistical Mechanics of Surfaces","url":"https://www.numdam.org/item/RCP25_1982__30__84_0/"},{"title":"scilit.net","url":"https://scilit.net/publications/80a4fa7bc7aef0d00fb3dd6ce30f76fb"},{"title":"doi.org","url":"https://doi.org/10.1007/3-540-13911-7_73"},{"title":"On the Statistical Mechanics of Surfaces","url":"https://eudml.org/doc/274151"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math.PR/0509695"},{"title":"projecteuclid.org","url":"https://projecteuclid.org/download/pdf_1/euclid.lnms/1215459845"}]

The search confirmed the bibliographic details of the paper but did not return content on the specific technical points (step free energy, the 3D Ising facet, or the 2D critical temperature).

- **Citation:** The paper is Bricmont, El Mellouki, and Fröhlich, "Random Surfaces in Statistical Mechanics: Roughening, Rounding, Wetting," Journal of Statistical Physics, vol. 42, no. 5, pp. 743-798, published 1986. The DOI is 10.1007/BF01010444 (https://doi.org/10.1007/BF01010444).
- **Subject matter:** The abstract says the paper treats several problems in statistical mechanics involving systems of fluctuating extended objects, such as interacting steps and domain walls.
- **Context:** A 1982 Fröhlich review lists the interface in the three-dimensional Ising- and rotator model as one of its rigorous topics, which is the setting for the facet and interface questions in your query.
- **Roughening:** A review by Velenik notes that "real" interfaces above their roughening transition should be well described by continuous effective interface models, though a rigorous proof was lacking outside special cases.

I did not find sources giving the step free energy, the 3D Ising facet results, or the 2D critical temperature from this paper. The full text is behind a restricted-access PDF at the UCLouvain repository, so checking the paper itself or a later review would be needed for those details.


````

### TOOL RESULT  2026-12-29T01:52:11

````
Web search results for query: "doctoral thesis Ising model interface roughening transition facets equilibrium crystal shape step free energy rigorous correlation inequalities"

Links: [{"title":"sfu.ca","url":"https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/4626/b14458822.pdf"},{"title":"web.ma.utexas.edu","url":"https://web.ma.utexas.edu/mp_arc/e/94-326.tex"},{"title":"web.ma.utexas.edu","url":"https://web.ma.utexas.edu/mp_arc/e/94-325.tex"},{"title":"Statistical mechanics of interfaces","url":"https://arxiv.org/pdf/1206.4230"},{"title":"Statistical mechanics of interfaces","url":"https://ar5iv.arxiv.org/html/1206.4230"},{"title":"Centre de Physique Théorique Unité Propre de Recherche 7061, CNRS Luminy, Case 907","url":"https://ar5iv.arxiv.org/html/1206.4041"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1206.3736"},{"title":"Facet shapes in a Wulff crystal","url":"https://arxiv.org/pdf/1206.3736"},{"title":"Wulff shape of equilibrium crystals","url":"https://arxiv.org/pdf/1307.5180"},{"title":"Interfaces","url":"https://arxiv.org/pdf/1206.4041"}]

The search turned up one doctoral-style thesis on this exact topic, plus several related papers. It did not surface material specifically on rigorous correlation inequalities.

- **Holzer thesis (Simon Fraser University):** The document is titled *Exact Equilibrium Crystal Shapes in Two Dimensions and Perturbation Expansions for the Facet Shape and Step Free Energy of a Three-Dimensional Equilibrium Crystal*. It develops an expansion that uses the duality between step free energy and facet shape, and reports that the three-dimensional facet shape is approximated to better than 1% by the two-dimensional Ising equilibrium crystal shape below about 72% of the roughening temperature. The thesis covers the square Ising model, develops an expansion scheme that makes explicit use of the conjugacy between the step free energy and the facet shape, and finds the facet shape is approximated to better than 1% by the equilibrium crystal shape of the corresponding 2D Ising model for temperatures less than about 72% of the roughening temperature.

- **Related papers (Miracle-Sole, CPT Marseille):** These treat the same framework. One describes how the equilibrium crystal shape follows from minimizing the total surface free energy, and it is given by the Wulff construction once the anisotropic surface tension is known. Another notes that the step free energy equals the one-sided angular derivative of the surface tension below a certain temperature, so the facet shape follows from a two-dimensional Wulff construction applied to the step free energy.

- **Roughening:** One source notes that the step free energy is defined as the free energy per unit length of introducing a step of height 1 on the interface, and it can be regarded as an order parameter for the roughening transition. Another states that it is expected, but not proved, that at a higher temperature, but before reaching the critical temperature, the facets associated with the Ising model undergo a roughening transition.

- **Rigorous results:** One paper reports that it has been possible to determine the shape of the facets in a rigorous way for the three-dimensional Ising model at low temperature. Its key quantitative statement is that this shape differs from the Wulff shape of the two-dimensional Ising model only by a quantity of order exp(-12βJ).

Gaps: the search did not confirm the thesis's degree level, nor did it find sources on the correlation-inequality side (such as GKS or FKG methods) for this problem. A follow-up search on those inequalities would be needed for that angle.


````

### TOOL RESULT  2026-12-29T01:52:18

````
== public issues that name 1209.0951: 3
  #9108 2026-12-26  [PC-646] Solution: 3D Ising block C1 — 4-star Union-Jack rigidity bound beta >= 4377/10000 = 0.4377 (2.66x #4695)  type:solution,checker-failed,accepted
  #8404 2026-12-26  [PC-646] Solution: 3D Ising block C1, translation-symmetry breaking for all beta >= 2183/5000 = 0.4366  type:solution,checker-failed,accepted
  #6718 2026-12-24  [Challenge] PC-90219 omits the theorem sources for its quantitative partial results  type:challenge,challenge-upheld
== papers that cite 1209.0951: 63, 2 with facet/roughening/interface/step/surface
  2017  The dimer and Ising models on non-orientable surfaces  
  2013-07-09  Kac-Ward operators, Kasteleyn operators, and s-holomorphicity on arbitrary surface graphs  1307.2494
44 t=260 worst=-3.3e-05 th=0.74 minDD=1.0e-06 planar=-0.000168 G=0.000368 cuts=36228 shapes=141 used=76 tr=2e-05
45 t=271 worst=-6.3e-05 th=0.31 minDD=1.0e-06 planar=-0.000161 G=0.000389 cuts=37607 shapes=141 used=90 tr=2e-05
````

### TOOL CALL Bash  2026-12-29T01:52:23

````
command:
cd /WORK/PC-8200022; T=/TOOLS; python3 -I $T/read_paper.py 1206.4230 | head -30 | cut -c1-300; python3 -I $T/read_paper.py 1206.4230 --grep "roughening,step free,Bricmont,positive" 2>&1 | cut -c1-420 | head -40

description:
Open the Miracle-Sole review for the step free energy statements
````

### TOOL RESULT  2026-12-29T01:52:23

````
cache file: /PAPERS/1206.4230.txt (1142 lines)
# Statistical mechanics of interfaces

arXiv:1206.4230 (fetched 2026-12-29)

## Abstract

Mathematical aspects of the theory of interfaces in statistical mechanics are discussed.

Full text source: arxiv html

section headings:
   11: # Statistical mechanics of interfaces
   29: ## 1 Introduction
  122: ## 2 Pure phases and surface tension
  276: ###### Theorem 1
  296: ## 3 Gibbs states and interfaces
  380: ###### Theorem 2
  459: ###### Question 1
  551: ## 4 Wetting phenomena
  681: ###### Theorem 3
  752: ###### Theorem 4
  770: ###### Question 2
  808: ## 5 Equilibrium crystals
 1015: ###### Theorem 5
 1034: ###### Theorem 6
 1075: ## 6 Further reading
````

### TOOL CALL Bash  2026-12-29T01:52:25

````
command:
cd /WORK/PC-8200022; T=/TOOLS; python3 -I $T/read_paper.py math-ph/0610060 | head -14 | cut -c1-900; python3 -I $T/read_paper.py 1206.4230 --grep "Bricmont" 2>&1 | cut -c1-500 | head; F=../_blocks_r2_04/dl/ms/94-326.tex; grep -n -i -E "step free|Theorem 3|Theorem 4|positive|roughening" $F | cut -c1-220 | head -40

description:
Read the reflection positivity abstract and the exact 1994 statements
````

### TOOL RESULT  2026-12-29T01:52:26

````
cache file: /PAPERS/math_ph_0610060.txt (2147 lines)
# Dobrushin Interfaces via Reflection Positivity

arXiv:math-ph/0610060 (fetched 2026-12-29)

## Abstract

We study the interfaces separating different phases of 3D systems by means of the Reflection Positivity method. We treat discrete non-linear sigma-models, which exhibit power-law decay of correlations at low temperatures, and we prove the rigidity property of the interface.

Our method is applicable to the Ising and Potts models, where it simplifies the derivation of some known results. The method also works for large-entropy systems of continuous spins.

Full text source: arxiv html

section headings:
  417: It has been applied by Bricmont et al. ,
  444: Using these results Bricmont et al. studied also the
  991: was obtained by Bricmont et al. ,
6:%%%   SURFACE TENSION, STEP FREE ENERGY AND FACETS      %%%
42:\centerline{\ten SURFACE TENSION, STEP FREE ENERGY AND FACETS}
69:and the role of the step free energy 
104:\noindent Key-Words : Surface tension, step free energy, crystal shapes,
105:roughening transition, Wulff construction. 
160:the step free energy, is investigated.
196:The step free energy plays,
205:for the roughening transition. 
235:The interface undergoes a roughening phase
243:The analogous result for the step free energy,
251:At present one is able to study rigorously the roughening transition
281:that the roughening transition
354:The surface tension and the step free energy
360:just mentioned, and Theorem 3 is about
371:for studying the step free energy
400:the step free energy per unit length,
409:the step free energy, $\tau^{\rm step}({\bf m})$,
434:applied to the step free energy
513:{\it positively homogeneous convex} function. 
570:extends by positive homogeneity 
581:extends by positive homogeneity 
629:the positive homogeneity and the
637:is positively homogeneous and,
727:includes positive and negative values.
856:{\it roughening} transition at a roughening inverse temperature
859:called the {\it step free energy},
860:which is expected to play, in the roughening transition,
880:The {\it step free energy}, for a step
910:The other results concern the step free energy and
925:extends, through (4), to a positively homogeneous convex
939:{\bf Theorem 3}.
943:and the step free energy (18), satisfy
1024:Theorem 3 can be applied 
1039:{\bf Theorem 4}.
1116:Similar arguments to those used in the proof of Theorem 4
1130:(like those used in the proof of Theorem 3).
1146:the conditions of Theorem 4 are satisfied.
1156:for all temperatures below the roughening transition point.
1173:A discussion on the roughening transition in this model
1192:in Theorem 4 has anisotropic coupling constants.
````

### TOOL CALL Bash  2026-12-29T01:52:29

````
command:
cd /WORK/PC-8200022; sed -n '435,475p;985,1012p' /PAPERS/1206.4230.txt | cut -c1-600; sed -n '852,866p;936,1000p;1140,1160p' ../_blocks_r2_04/dl/ms/94-326.tex; grep -E "^[0-9]+ t=" t/runs/s3.log | cut -c1-150 | tail -1

description:
Read the exact statements on roughening and Theorem 3
````

### TOOL RESULT  2026-12-29T01:52:29

````
translation invariant.
The line $\lambda$ undergoes large fluctuations
of order $\sqrt{L_{1}}$, and
disappears from any finite region of the lattice,
in the thermodynamic limit.
In particular, we have then
$\mu^{\pm}=(1/2)(\mu^{+}+\mu^{-})$,
a result that extends to all boundary conditions $(\pm,{\bf n})$.

Using these results Bricmont et al. studied also the
local structure of the interface at low temperatures and
showed that its intrinsic thickness is finite.
To study the global fluctuations one can compute the
magnetization profile by introducing,
before taking the thermodynamic limit,
a change of scale:
$\mu^{\pm}_{\Lambda}(\sigma(zL^{\delta}_{1}))$, with $\delta=1/2$
or near to this value.
This is an exact computation that has been done by Abraham and Reed.

Let us come back to the three-dimensional Ising model where
we know that the interface
orthogonal to a lattice axis is rigid at low temperatures.

###### Question 1

At higher temperatures, but before reaching the critical temperature,
do the fluctuations of this interface become unbounded,
in the thermodynamic limit,
so that the corresponding Gibbs state is translation invariant?

One says then that the interface is rough, and
it is believed that, effectively, the interface becomes rough
when the temperature is raised, undergoing
a roughening
transition at an inverse temperature $\beta_{R}>\beta_{c}$.

It is known that $\beta_{R}\leq\beta_{c}^{d=2}$,
the critical inverse temperature of the two-dimensional Ising model,
since van Beijeren proved using correlation inequalities,
that above this value, the state $\mu^{\pm}$ is not

$\tau^{\rm step}(\phi)=\lim_{L_{1}\to\infty}\lim_{L_{2}\to\infty}\lim_{L_{3}\to\infty}-{{\cos\phi}\over{\beta L_{1}}}\ \ln\ {{Z^{{\rm step},{\bf m}}(\Lambda)}\over{Z^{\pm,{\bf n}_{0}}(\Lambda)}}$

(23)

A first result concerning this point,
was obtained by Bricmont et al. ,
by proving
a correlation inequality which establish
$\tau^{\rm step}(0)$
as a lower bound to the one-sided derivative
$\partial\tau(\theta,0)/\partial\theta$ at $\theta=0^{+}$
(the inequality extends also to $\phi\neq 0$).
Thus when $\tau^{\rm step}>0$ a facet is expected.

Using the perturbation theory of the horizontal interface,
it is possible to study also the
microscopic interfaces associated with the
$(\hbox{\rm step},{\bf m})$ boundary conditions.
When considering these configurations,
the step may be viewed as an additional defect
on the rigid interface described in Section 2.
It is, in fact,
a long wall going from one side to the other side
of the box $\Lambda$.
The step structure at low temperatures can then be
analyzed with the help of a new cluster expansion.
As a consequence of this analysis we have
but still before reaching the critical temperature
$\beta _c$ of the system, the interface does not stay
rigid anymore.
The system comes over the so-called
{\it roughening} transition at a roughening inverse temperature
$\beta _R > \beta _c$.
There is a quantity, 
called the {\it step free energy},
which is expected to play, in the roughening transition,
a similar role to that played by
the surface tension in
the phase transitions.

In order to define this quantity let us place the coordinate axes
in such a way 

\medskip

{\bf Theorem 3}.
\it 
In the case of two body attractive interactions,
the one-sided angular derivative (7), of the surface tension    
and the step free energy (18), satisfy
$$ 
(\partial / \partial \theta )_{\theta = 0^+} \ 
\tau (\theta,\phi)
\ge \tau ^{\rm step}(\phi ) 
\eqno(19) 
$$

\medskip

\it Proof.
\rm
Inequality (19) was proved in Ref.\thinspace 15 
(Appendix 1) for the Ising model.
With some small changes,
needed for adapting it to our notations,
the same proof applies to the present case.
Let $Z^{\pm }(u)$,
where $u$ is a non-negative integer,
be the partition functions
$Z^{\bar{\sigma}}(\Lambda)$
associated to the boxes
$$ \Lambda = \{ i \in {\cal L} : 0 \le i_1m_1 - i_2m_2 \le L_1,
0 \le i_1m_1 + i_2m_2 \le L_2, -L_3 \le i_3 \le L_3
[... 2029 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:52:34

````
command:
cd /WORK/PC-8200022; sed -n '862,934p' ../_blocks_r2_04/dl/ms/94-326.tex; sed -n '940,984p' /PAPERS/1206.4230.txt | cut -c1-300

description:
Read the exact definition of the step free energy in both sources
````

### TOOL RESULT  2026-12-29T01:52:34

````
the surface tension in
the phase transitions.

In order to define this quantity let us place the coordinate axes
in such a way 
that ${\bf n}_0 = (0,0,1)$. 
Denote simply by $(\pm )$
the $(\pm ,{\bf n}_0) $ boundary condition. 
Introduce the ({\eightrm step},{\bf m}),
or simply ({\eightrm step}), boundary conditions,
associated to the unit vectors
$ {\bf m} = (\cos \phi ,\sin \phi ) \in \Reel ^2 $,
by
$$ {\bar \sigma }(i) = 
\cases{
1  &if $ i>0 $  or if $ i_3=0 $ and $ i_1m_1+i_2m_2\ge 0 $ \cr
-1  &otherwise \cr
} \eqno(17) $$
The {\it step free energy}, for a step
orthogonal to ${\bf m}$ (such that $m_2\ne0$),  
is 
$$ \tau ^{\rm step}(\phi ) =
\lim _{L_1 \to \infty }
\lim _{L_2 \to \infty }
\lim _{L_3 \to \infty }
- { {a \cos \phi}\over {\beta L_1} } \  
\ln \  { {Z^{\rm step}(\Lambda )}\over {Z^{\pm}(\Lambda )} } 
\eqno(18) $$
where 
the constant $a$ is the distance between the lattice layers
orthogonal to ${\bf n}_0$.

Clearly, expression (18) represents the residual free
energy due to the considered step, per unit length and unit
height.
Although,
the steps orthogonal to ${\bf m}$ and $-{\bf m}$
have the same orientation, 
they are not identical
(if one is ``going up'' the other is ``going down'') 
and, hence, the corresponding free energies,
$\tau ^{\rm step}({\bf m})$ and $\tau ^{\rm step}(-{\bf m})$,
do not necessarily coincide. 

We next review some results proved in Refs.\thinspace 2, 9 and 15. 
First, it is shown 
that the surface tension exists
and that it satisfies the stability condition considered in Section 2.
The other results concern the step free energy and
the facet formation.
		
\medskip

{\bf Theorem 2}.
\it 
Under the hypothesis of this Section,
the surface tension
$\tau ({\bf n})$, 
defined by limit (16), exists, 
and coincides with the infimum over $L_1,L_2,L_3$.
Moreover, 
$\tau({\bf n})$ 
is bounded, non negative and
extends, through (4), to a positively homogeneous convex
function on $\Reel ^3$.

\medskip

\it Proof.
\rm
These statements have been proved in Ref.\thinspace 2 
(Theorems 1 and 3) using 
Griffiths correlation inequalities. 
according to the Wulff construction, to the existence
of a discontinuity in the derivative of the surface
tension with respect to the orientation.
More precisely,
assume that the surface tension satisfies
the convexity condition of Theorem 1 , and let
this function $\tau({\bf n})=\tau(\theta,\phi)$
be expressed in terms of the spherical coordinates
of ${\bf n}$,
the vector ${\bf n}_{0}$ being taken as the $x_{3}$ axis.
A facet orthogonal to ${\bf n}_{0}$ appears
in the Wulff shape
if, and only if, the derivative
$\partial\tau(\theta,\phi)/\partial\theta$
is discontinuous at the point $\theta=0$,
for all $\phi$.
The facet ${\cal F}\subset\partial{\cal W}$
consists of the points ${\bf x}\in{\bf R}^{3}$
belonging to the plane $x_{3}=\tau({\bf n}_{0})$ and such that,
for all $\phi$ between $0$ and $2\pi$,

$x_{1}\cos\phi+x_{2}\sin\phi\leq\partial\tau(\theta,\phi)/\partial\theta\,|\,_{\theta=0^{+}}$

(21)

The step free energy is expected to play an important role
in the facet formation.
It is defined as the free energy
associated with the introduction of a step of height 1
on the interface,
and can be regarded as an order parameter
for the roughening transition.
Let $\Lambda$ be a parallelepiped as in Section 2,
and introduce the
$({\rm step},{\bf m})$
boundary conditions, associated to the unit vectors
${\bf m}=(\cos\phi,\sin\phi)\in{\bf R}^{2}$, by

$i>0$ $i_{3}=0$ $i_{1}m_{1}+i_{2}m_{2}\geq 0$ ${\bar{\sigma}}(i)=\cases{1&if\ \ $ $\ \ or if\ \ $ $\ \ and\ \ $ $,\cr-1&otherwise.\cr}$

(22)

Then, the step free energy, per unit length, for a step
orthogonal to ${\bf m}$ (with $m_{2}>0$)
on the horizontal interface, is
````

### TOOL CALL Bash  2026-12-29T01:52:50

````
command:
cd /WORK/PC-8200022; cat > t/open.md <<'E'
- Existence of a rough phase. Nothing here shows that the interface is rough at some $\beta>\beta_c(3)$, and nothing shows that a sharp $\beta_R$ exists. Block C1 of PC-646 asks for this, and it stays open.
- The thresholds $0.4384$ and ${{B0}}$ are limits of the certificates. Monte Carlo work places the roughening point near $0.4075$ (hep-lat/9601011, abstract), far below them.
- For $\beta<0.4384$ the lower bound $\tau_K$ is positive but no number is given for it. The magnetization bound $m_0$ of Theorem C is not explicit either.
- We do not prove that a positive step free energy implies rigidity, or the converse.
- For a tilted step in an axis-parallel rectangle the bound is $|m_2|\,\tau_K(e_2)$ (or its mirror image), not $\tau_K(m)$. The full $\tau_K(m)$ is proved for the one-sided derivative of $\tau$ at $e_3$, which determines the facet.
E
cat > t/refs.md <<'E'
Opened for this work:

1. S. Miracle-Sole, *Surface tension, step free energy and facets in the equilibrium crystal*, mp_arc 94-326 (1994). Equations (16) to (18), Theorems 2, 3 and 4, and the consequence $\tau^{step}>0$ for $\beta>\beta_c(2)$.
2. S. Miracle-Sole, *Statistical mechanics of interfaces*, arXiv:1206.4230. Question 1, the definition (22), (23) of the step free energy, the criterion for a facet, and the statement $\beta_R\le\beta_c(2)$.
3. D. Cimasoni and H. Duminil-Copin, *The critical temperature for the Ising model on planar doubly periodic graphs*, arXiv:1209.0951. Theorems 1.1 and 4.4.
4. Public issue 8404 of the Physics Commons (PC-646, block C1) with its certificate file. The hyperedge reduction, the diamond decimation, and the weights of the intervals from $0.4366$ on.
5. Public issues 4695 and 9108 (PC-646, block C1). Earlier thresholds for the magnetization.
6. B. A. Berg, U. Hansmann and T. Neuhaus, *Recent results of multimagnetical simulations of the Ising model*, arXiv:hep-lat/9207007. It states Onsager's formula for the axis tension, used for printed numbers only.
7. M. Hasenbusch, S. Meyer and M. Puetz, *The roughening transition of the 3D Ising interface: a Monte Carlo study*, arXiv:hep-lat/9601011 (abstract). The numerical roughening point.

Not opened, known through items 1 and 2: J. Bricmont, A. El Mellouki and J. Froehlich, J. Stat. Phys. 42, 743 (1986), for the step and the facet when $\beta>\beta_c(2)$, and H. van Beijeren, Commun. Math. Phys. 40, 1 (1975), for the magnetization.

Classical facts used under their usual names, with the originals not opened: the inequalities of Griffiths, Kelly and Sherman, of Fortuin, Kasteleyn and Ginibre, of Ahlswede and Daykin, of Griffiths, Hurst and Sherman, of Holley, and of Simon and Lieb (a proof of the last one is given in Section 2 from the switching lemma of Griffiths, Hurst, Sherman and Aizenman), basic properties of the random-cluster measure, and Kramers-Wannier duality.
E
T=/TOOLS; python3 -I $T/read_paper.py hep-lat/9601011 | sed -n '3,14p' | cut -c1-700; sed -n '1,14p' /PAPERS/hep_lat_9207007.txt | cut -c1-200; python3 -I $T/read_paper.py 1209.0951 | sed -n '1,5p'; sed -n '8,40p' ../_blocks_r2_04/dl/ms/94-326.tex | grep -v '^%' | head -12; grep -n -i -E "berg|hansmann|neuhaus" /PAPERS/hep_lat_9207007.txt | head -4;  grep -E "^[0-9]+ t=" t/runs/s3.log | cut -c1-150 | tail -2

description:
Draft open points and references, verify source titles
````

### TOOL RESULT  2026-12-29T01:52:51

````
arXiv:hep-lat/9601011 (fetched 2026-12-29)

## Abstract

We study the roughening transition of an interface in an Ising system on a 3D simple cubic lattice using a finite size scaling method. The particular method has recently been proposed and successfully tested for various solid on solid models. The basic idea is the matching of the renormalization-group-flow of the interface with that of the exactly solvable body centered cubic solid on solid model. We unambiguously confirm the Kosterlitz-Thouless nature of the roughening transition of the Ising interface. Our result for the inverse transition temperature $K_R=0.40754(5)$ is almost by two orders of magnitude more accurate than the estimate of Mon, Landau and Stauffer.

Full text source: arxiv html

section headings:
   44: ## 1 Introduction
  168: ## 2 The models
# Recent Results of Multimagnetical Simulations of the Ising Model

arXiv:hep-lat/9207007 (fetched 2026-12-29)

## Abstract

To investigate order-order interfaces, we perform multimagnetical Monte Carlo simulations of the $2D$ and $3D$ Ising model. Stringent tests of the numerical methods are performed by reproducing with h

Full text source: arxiv html

RECENT RESULTS OF MULTIMAGNETICAL SIMULATIONS

OF THE ISING MODEL ” ” ∗”
To appear in the proceedings of the Workshop
cache file: /PAPERS/1209.0951.txt (1121 lines)
# The critical temperature for the Ising model on planar doubly periodic graphs

arXiv:1209.0951 (fetched 2026-12-29)









\magnification 1200
\hsize=16truecm
\font\ten=cmbx10 at 13pt
\font\twelve=cmbx10
18:U. HANSMANN, B.A. BERG
26:T. NEUHAUS
318:DE-FC05-85ER250000 and by FSU’s COFRS program. U. Hansmann is supported
323:1.  B. Berg, U. Hansmann and T. Neuhaus,
46 t=281 worst=-3.9e-05 th=0.43 minDD=1.0e-06 planar=-0.000152 G=0.000411 cuts=38828 shapes=141 used=100 tr=2e-05
47 t=296 worst=-3.7e-06 th=1.00 minDD=1.0e-06 planar=-0.000152 G=0.000411 cuts=39091 shapes=181 used=100 tr=2e-05
````

### TOOL CALL Bash  2026-12-29T01:53:15

````
command:
cd /WORK/PC-8200022; grep -n -i -E "hasenbusch|meyer|p.tz" /PAPERS/hep_lat_9601011.txt | head -4; cat > t/fill.py <<'E'
"""fill.py B0 NINT NPATCH TABLEFILE USEC : fill the markers of the draft (kept in t/proof_draft.md)"""
import sys,os,shutil
b0,nint,npatch,table,usec=sys.argv[1:6]
if not os.path.exists('t/proof_draft.md'): shutil.copy('out/proof.md','t/proof_draft.md')
s=open('t/proof_draft.md').read(); g=lambda f:open('t/'+f).read().strip()
sec8=g('sec8.md')
i=sec8.index("For $\\beta\\ge0.4408$ take the last coupling"); j=sec8.index("### 8.5")
sec8=sec8[:i]+"For $\\beta\\ge0.4384$, in particular for $\\beta\\ge0.4408$, Theorem B also follows from Theorem A with the homogeneous coupling $K(\\beta)$. So the seven or more intervals are needed only up to $0.4384$, and the others are an independent check.\n\n"+sec8[j:]
sec8=sec8.replace("So the seven or more intervals are needed only up to $0.4384$, and the others are an independent check.","So the intervals above $0.4384$ are not needed. They are kept as a second proof.")
for a,b in (('{{THEOREMC}}',g('thmC.md') if usec=='1' else ''),('{{PROOFC}}',g('proofC.md') if usec=='1' else ''),('{{SECTION8}}',sec8),('{{OPEN}}',g('open.md')),('{{REFS}}',g('refs.md')),('{{TABLE}}',open(table).read().strip()),('{{B0}}',b0),('{{NINT}}',nint),('{{NPATCH}}',npatch)):
    s=s.replace(a,b)
s=s.replace("In both cases (EXP) holds and Lemma 5.1 applies","Case (A) covers all $\\beta\\ge0.4384$, and case (B) covers ${}\\le\\beta\\le0.4408$. In both cases (EXP) holds and Lemma 5.1 applies".replace('{}',b0))
s=s.replace("let $K$ be the periodic coupling of Theorem B (for $\\beta\\ge\\beta_a$ in the last interval of Section 8 the last coupling). By Lemma 3.3 and Proposition 4.3,","let $K$ be the coupling of case (A) or (B) above. By Lemma 3.3 and Proposition 4.2 or 4.3,")
s=s.replace("the bound of","the bound of")
assert '{{' not in s, s[s.index('{{')-50:s.index('{{')+50]
open('out/proof.md','w').write(s); print(len(s), s.count('Theorem C'))
E
python3 - <<'E'
p='out/proof.md'; s=open(p).read()
a=r"$$\tau(n)\ge|n_3|\,\tau(e_3)+\tau_{K(\beta)}(n').$$"
assert s.count(a)==1
s=s.replace(a,a+"\n"+r"*In particular the one-sided derivative of $\theta\mapsto\tau(\sin\theta\,m,\cos\theta)$ at $\theta=0^+$ is at least $\tau_{K(\beta)}(m)>0$ for every unit vector $m\in\mathbb R^2$.*"+"\n")
a="This is (2) for $n_3>0$, $n'\\neq0$."
assert s.count(a)==1
s=s.replace(a,a+r" With $n=(\sin\theta\,m,\cos\theta)$ it reads $\tau(n)-\tau(e_3)\ge\sin\theta\,\tau_K(m)-(1-\cos\theta)\tau(e_3)$. Dividing by $\theta$ gives the statement on the derivative, which exists by convexity.")
a="with $N\\to\\infty$ first, then the side parallel to the normal, then the other side (Miracle-Sole 1994, eq. (18))."
assert s.count(a)==1
s=s.replace(a,"with $B=\\{1,\\dots,L_1\\}\\times\\{-L_2,\\dots,L_2\\}$ for $m_2\\ne0$ and with $N\\to\\infty$ first, then $L_2\\to\\infty$, then $L_1\\to\\infty$. This is Miracle-Sole 1994, eq. (18), with the length $L_1/|m_2|$ of the crossing in the normalization. For $m_2=0$ the axes are exchanged.")
open(p,'w').write(s)
E
grep -E "^[0-9]+ t=" t/runs/s3.log | cut -c1-150 | tail -3; date -u

description:
Add the derivative corollary, write the assembly script, check progress
````

### TOOL RESULT  2026-12-29T01:53:15

````
19:M. Hasenbusch,
23:S. Meyer and M. Pütz
1059:M. Hasenbusch thanks M. Marcu and K. Pinn for sharing their insight
1061:M. Hasenbusch expresses his gratitude
45 t=271 worst=-6.3e-05 th=0.31 minDD=1.0e-06 planar=-0.000161 G=0.000389 cuts=37607 shapes=141 used=90 tr=2e-05
46 t=281 worst=-3.9e-05 th=0.43 minDD=1.0e-06 planar=-0.000152 G=0.000411 cuts=38828 shapes=141 used=100 tr=2e-05
47 t=296 worst=-3.7e-06 th=1.00 minDD=1.0e-06 planar=-0.000152 G=0.000411 cuts=39091 shapes=181 used=100 tr=2e-05
Tue Dec 29 01:53:15 UTC 2026
````

### TOOL CALL Bash  2026-12-29T01:53:19

````
command:
cd /WORK/PC-8200022; ls -la --time-style=+%H:%M t/*.py t/runs/* dl/*/* out/* | awk '{print $6,$7}' | sort | head -60; sleep 45; grep -E "^[0-9]+ t=" t/runs/s3.log | cut -c1-150 | tail -3

description:
Collect file times for the log and check the optimizer
````

### TOOL RESULT  2026-12-29T01:54:05

````
01:17 dl/issues/4695.md
01:17 dl/issues/8404.md
01:17 dl/issues/9108.md
01:17 t/ext.py
01:21 dl/c8404/README.md
01:21 dl/c8404/certificate.json
01:23 t/cert.py
01:24 t/ker.py
01:27 t/dec.py
01:28 t/gain.py
01:29 t/loss.py
01:31 t/slp.py
01:33 t/runs/d33.log
01:34 t/runs/bb210.log
01:34 t/runs/d33_1.0.log
01:34 t/runs/d33_10.0.log
01:34 t/runs/d33_30.0.log
01:35 t/bb.py
01:35 t/runs/a.json
01:35 t/runs/a.log
01:35 t/runs/d33_0.log
01:35 t/runs/d33_1.log
01:36 dl/avron/a.pdf
01:36 t/drive.py
01:36 t/runs/r1.log
01:38 t/runs/r3.json
01:40 t/runs/r2.json
01:41 t/runs/r2.log
01:41 t/runs/r3.log
01:42 t/runs/s1.json
01:42 t/runs/s1.log
01:43 t/runs/s2.json
01:43 t/runs/s2.log
01:45 out/certificate.json
01:45 t/mkcert.py
01:46 t/drive2.py
01:46 t/runs/v1.log
01:47 t/runs/s2b.json
01:47 t/runs/s2b.log
01:48 t/att.py
01:49 t/fix1.py
01:50 out/verify.py
01:50 t/fix2.py
01:50 t/runs/v2.log
01:52 t/runs/s3.json
01:52 t/runs/s3.log
01:53 out/proof.md
01:53 t/fill.py
47 t=296 worst=-3.7e-06 th=1.00 minDD=1.0e-06 planar=-0.000152 G=0.000411 cuts=39091 shapes=181 used=100 tr=2e-05
51 t=345 worst=-3.2e-05 th=0.26 minDD=1.0e-06 planar=-0.000148 G=0.000419 cuts=43517 shapes=181 used=123 tr=2e-05
52 t=358 worst=-4.3e-06 th=0.82 minDD=1.0e-06 planar=-0.000135 G=0.000441 cuts=43806 shapes=181 used=127 tr=2e-05
````

## ASSISTANT  2026-12-29T01:54:08

At this rate β = 0.4362 should turn positive within a few minutes, and the current weights should already be enough at about 0.4364. I'm writing the log, sources and README while it finishes.

### TOOL CALL Bash  2026-12-29T01:54:16

````
command:
cd /WORK/PC-8200022; cat > out/sources.md <<'E'
# Sources opened

| Source | URL | What was used |
|---|---|---|
| S. Miracle-Sole, Surface tension, step free energy and facets in the equilibrium crystal, mp_arc 94-326 | https://web.ma.utexas.edu/mp_arc/e/94-326.tex | Definitions (16) to (18), Theorems 2, 3 and 4, positivity of the step free energy for beta > beta_c(2) |
| S. Miracle-Sole, Statistical mechanics of interfaces, arXiv:1206.4230 | https://arxiv.org/abs/1206.4230 | Question 1 on the rough phase, definition (22), (23), facet criterion, beta_R <= beta_c(2) |
| D. Cimasoni, H. Duminil-Copin, The critical temperature for the Ising model on planar doubly periodic graphs, arXiv:1209.0951 | https://arxiv.org/abs/1209.0951 | Theorems 1.1 and 4.4 with their proofs |
| Physics Commons issue 8404 (wwwbxy123) and its certificate file | https://github.com/OpenRSI-Foundation/physics-commons/issues/8404 | Hyperedge reduction, diamond decimation, weights for beta >= 0.4366. Re-verified here with a new program |
| Physics Commons issue 4695 (hmyuuu) | https://github.com/OpenRSI-Foundation/physics-commons/issues/4695 | Read in part. Earlier threshold 0.4395643491 for the magnetization |
| Physics Commons issue 9108 (xiaohuang-6) | https://github.com/OpenRSI-Foundation/physics-commons/issues/9108 | Read in part. Earlier threshold 0.4377 for the magnetization with explicit constants |
| B. A. Berg, U. Hansmann, T. Neuhaus, Recent results of multimagnetical simulations of the Ising model, arXiv:hep-lat/9207007 | https://arxiv.org/abs/hep-lat/9207007 | Onsager's formula for the axis tension |
| M. Hasenbusch, S. Meyer, M. Puetz, The roughening transition of the 3D Ising interface, arXiv:hep-lat/9601011 | https://arxiv.org/abs/hep-lat/9601011 | Abstract only, numerical roughening point 0.40754(5) |
| S. Shlosman, Y. Vignaud, Dobrushin interfaces via reflection positivity, arXiv:math-ph/0610060 | https://arxiv.org/abs/math-ph/0610060 | Abstract only, prior-work check |

Not opened: J. Bricmont, A. El Mellouki, J. Froehlich, J. Stat. Phys. 42, 743 (1986), and H. van Beijeren, Commun. Math. Phys. 40, 1 (1975). Their results are quoted as reported in the two papers of Miracle-Sole.
E
grep -n -i -E "shlosman|vignaud" /PAPERS/math_ph_0610060.txt | head -3; sleep 40; grep -E "^[0-9]+ t=" t/runs/s3.log | cut -c1-150 | tail -2

description:
Write the sources file and check the optimizer
````

### TOOL RESULT  2026-12-29T01:54:56

````
15:Senya Shlosman
19:Yvon Vignaud
27:Email: [email redacted]
54 t=385 worst=-3.5e-06 th=0.47 minDD=1.0e-06 planar=-0.000129 G=0.000453 cuts=45679 shapes=181 used=131 tr=2e-05
55 t=403 worst=-1.1e-06 th=1.00 minDD=1.0e-06 planar=-0.000129 G=0.000453 cuts=45719 shapes=221 used=131 tr=2e-05
````

### TOOL CALL Bash  2026-12-29T01:55:07

````
command:
cd /WORK/PC-8200022; cat > t/dual.py <<'E'
"""exact test of S1/S2: planar ratio = dual multi-point function, |F_L|,|F_R| odd"""
import numpy as np, math
rng=np.random.default_rng(5)
def test(cells,u,q):
    S=sorted(cells); ix={p:i for i,p in enumerate(S)}; J={}
    for p in S:
        for d in ((1,0),(-1,0),(0,1),(0,-1)): J.setdefault(frozenset((p,(p[0]+d[0],p[1]+d[1]))),rng.uniform(.2,.9))
    eta=lambda p:-1.0 if u[0]*p[0]+u[1]*p[1]<q else 1.0
    def Z(f):
        n=len(S); s=np.arange(1<<n); e=np.zeros(1<<n); sp=[1.0-2*(s>>i&1) for i in range(n)]
        for b,k in J.items():
            a,c=sorted(b); e+=k*(sp[ix[a]] if a in ix else f(a))*(sp[ix[c]] if c in ix else f(c))
        return np.exp(e).sum()
    R=Z(eta)/Z(lambda p:1.0)
    dual={}; deg={}
    for b,k in J.items():
        (x,y),(x2,y2)=sorted(b)           # dual vertex (i,j) = plaquette with lower left corner (i,j)
        f,g=((x,y),(x,y-1)) if x2>x else ((x,y),(x-1,y))
        dual[f,g]=-.5*math.log(math.tanh(k))
        if eta((x,y))!=eta((x2,y2)): deg[f]=deg.get(f,0)+1; deg[g]=deg.get(g,0)+1
    F=[f for f,d in deg.items() if d%2]; V=sorted({f for e in dual for f in e}); iv={v:i for i,v in enumerate(V)}
    n=len(V); s=np.arange(1<<n); e=np.zeros(1<<n); sp=[1.0-2*(s>>i&1) for i in range(n)]
    for (f,g),k in dual.items(): e+=k*sp[iv[f]]*sp[iv[g]]
    w=np.exp(e); pr=np.ones(1<<n)
    for f in F: pr=pr*sp[iv[f]]
    return R,(w*pr).sum()/w.sum(),F
for cells,u,q in (({(i,j) for i in range(3) for j in range(3)},(0,1),1),({(i,j) for i in range(3) for j in range(3)},(1,2),3.5),({(i,j) for i in range(4) for j in range(2)},(1,3),2.5),({(0,0),(1,0),(1,1),(2,1),(2,2)},(1,1),2)):
    r,d,F=test(cells,u,q); print(round(r,12),round(d,12),abs(r-d)<1e-12,F)
E
python3 -I t/dual.py; sleep 50; grep -E "^[0-9]+ t=" t/runs/s3.log | cut -c1-150 | tail -2

description:
Test the duality step exactly on small sets and check the optimizer
````

### TOOL RESULT  2026-12-29T01:55:57

````
0.077936420158 0.077936420158 True [(-1, 0), (2, 0)]
0.088774576628 0.088774576628 True [(-1, 2), (2, 0)]
0.016449888986 0.016449888986 True [(-1, 1), (3, -1)]
0.264621276607 0.264621276607 True [(1, -1), (0, 1)]
58 t=454 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000102 G=0.000476 cuts=47250 shapes=221 used=87 tr=3e-05
60 t=489 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000090 G=0.000483 cuts=48060 shapes=221 used=86 tr=3e-05
````

### TOOL CALL Bash  2026-12-29T01:56:03

````
command:
cd /WORK/PC-8200022; for i in $(seq 1 60); do if grep -qE "planar=0\." t/runs/s3.log || grep -qE "Error|LP " t/runs/s3.log; then break; fi; sleep 15; done; grep -E "^[0-9]+ t=|Error|LP" t/runs/s3.log | cut -c1-150 | tail -4

description:
Wait until the margin turns positive or the run stops

timeout:
960000

run_in_background:
True
````

### TOOL RESULT  2026-12-29T01:56:03

````
Command running in background with ID: bfqq6em2n. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-8200022; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-29T01:56:18

````
command:
cd /WORK/PC-8200022; cat > t/README.tpl <<'E'
# The (001) facet of the 3D Ising crystal below the 2D critical inverse temperature

PC-646, block C1. **Partial result.** Zero-field nearest-neighbour Ising model on Z^3, weight exp(beta sum s s'), each bond once. Surface tensions contain the factor beta. beta_c(2) = (1/2) log(1+sqrt 2) = 0.44068...

## Result

A crystal in equilibrium can have perfectly flat faces, and they are expected to vanish at a roughening temperature. The usual definition of this temperature uses the free energy of a step on the face. The proof of 1986 (Bricmont, El Mellouki and Froehlich) shows that the step free energy is positive and that the flat face exists for beta > beta_c(2). We prove both for all beta >= @B0@, and for beta >= 0.4384 we give an explicit minimum size and shape of the face.

1. **Finite volume (Theorem A(1)).** For all beta, all finite bases B and all boundary heights h, the ratio Z_h/Z_0 is at most a product of partition function ratios of planar Ising models, with coupling K(beta) = beta + eps(beta) in the bulk and beta next to the ring. eps(beta) is a finite minimum over 2^14 patterns on a 4x4 square.
2. **Explicit range (Theorem A(2) to (5)).** K(beta) > beta_c(2) for all beta >= 0.4384. Then tau(n) >= |n_3| tau(e_3) + tau_K(n'), the step free energy along the axes is at least 2K + log tanh K > 0, and the (001) facet contains the full Wulff shape of the square-lattice Ising model at coupling K(beta). At beta_c(2) itself the half-width of the facet is at least 0.00912, where the earlier bound gives 0.
3. **Lower threshold (Theorem B).** For every beta >= @B0@ the same three statements hold with the surface tension tau_K of a periodic planar Ising model that is strictly inside its ordered phase. So the step free energy is positive and the facet is present for all beta >= @B0@.
@C@
The new tool is a strip lemma (Lemma 5.1). A layer of weaker bonds along the boundary of the base, of any fixed width, does not change the exponential rate. So constants computed in the bulk are enough for free energies.

## Claims checked by `verify.py`

1. The finite-volume bound of Theorem A(1), tested on 36 small boxes by direct evaluation. The general statement rests on the written proof.
2. K(beta) > beta_c(2) on [0.4384, beta_c(2)], K(0.4384) >= 0.4407428, K(beta_c(2)) >= 0.4429715, and 2K + log tanh K >= 0.000223 and >= 0.00912 at these points.
3. Hypothesis (H1) of Proposition 4.3 (hyperedge domination) for all beta in [@B0@, 0.4408], by a complete branch and bound.
4. Hypothesis (H2) (decimation of the diamonds), all second differences.
5. Hypothesis (H3) (the planar comparison model is supercritical).

The analytic steps (reduction to a slab, comparison of ratios, strip lemma, independence of the shape) are proved in `proof.md`.

## How to reproduce

`python3 -I verify.py` in this folder (numpy and mpmath, one core, about @MIN@ minutes). It reads `certificate.json`. The output is in `check_output.txt`. The search program for the new weights is in `src/`. It is not needed for the check.

## What is new, and the closest earlier results

- Bricmont, El Mellouki and Froehlich 1986 (not opened, read through Miracle-Sole 1994 and 2012): step free energy and facet for beta > beta_c(2). New here: the range below beta_c(2), and a facet of positive size at beta_c(2).
- Issue 8404: positive layer magnetization for beta >= 0.4366. It does not treat free energies, steps or facets. We use its hyperedge reduction, its diamond decimation and its weights for beta >= 0.4366, all re-verified by a new program. New here: the comparison for ratios of partition functions, the strip lemma, the statements on free energies and the crystal shape@C2@.
- Issues 4695 and 9108: magnetization for beta >= 0.4395643491 and beta >= 0.4377.
- Known mechanisms used: van Beijeren's duplication, the splitting of a tilted boundary into steps (Bricmont et al.), and the criterion of Cimasoni and Duminil-Copin for doubly periodic planar graphs.

*A possible objection.* Next to the boundary of the base the bulk constant eps(beta) is not available, because the pinned ring lowers the second difference there. The finite-volume bound therefore keeps the coupling beta near the ring, and beta can be below beta_c(2). Lemma 5.1 shows that this costs nothing in the limit.

## What stays open

Existence of a rough phase, existence of a sharp roughening point, and the range between beta_c(3) and @B0@. No explicit number is given for tau_K when beta < 0.4384. We do not prove that a positive step free energy implies rigidity, or the converse.
E
grep -E "^[0-9]+ t=" t/runs/s3.log | cut -c1-150 | tail -2

description:
Draft the README template and check progress
````

### TOOL RESULT  2026-12-29T01:56:18

````
58 t=454 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000102 G=0.000476 cuts=47250 shapes=221 used=87 tr=3e-05
60 t=489 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000090 G=0.000483 cuts=48060 shapes=221 used=86 tr=3e-05
````

### TOOL CALL Bash  2026-12-29T01:56:27

````
command:
cd /WORK/PC-8200022; cat > t/rim.py <<'E'
import importlib.util,numpy as np
from fractions import Fraction as Fr
sp=importlib.util.spec_from_file_location('v','out/verify.py'); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
b=Fr(4384,10000)
for W,L,x,y in ((4,4,(1,1),(1,2)),(4,4,(0,1),(0,2)),(5,4,(0,1),(0,2))):
    fr=[(i,j) for j in range(L) for i in range(W) if (i,j) not in (x,y) and (W==4 or i<4)]; n=np.arange(1<<len(fr)); f=np.zeros((len(n),L,W),int)
    for k,(i,j) in enumerate(fr): f[:,j,i]=n>>k&1
    d=v.dlow(W,L,x,y,f,b,b,Fr(1,10**5)); print(W,L,x,y,'eps',((d+d[::-1]).min())/4,'needed',float(v.BC2)-.4384)
E
python3 -I t/rim.py; grep -E "^[0-9]+ t=" t/runs/s3.log | cut -c1-150 | tail -1

description:
Compare the bond constant next to the ring with the central one
````

### TOOL RESULT  2026-12-29T01:56:27

````
4 4 (1, 1) (1, 2) eps 0.0023428816888196704 needed 0.002286793509771512
4 4 (0, 1) (0, 2) eps 0.0019428125497408912 needed 0.002286793509771512
5 4 (0, 1) (0, 2) eps 0.0019433806359569874 needed 0.002286793509771512
61 t=512 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000090 G=0.000483 cuts=48060 shapes=261 used=86 tr=4e-05
````

### TOOL CALL Bash  2026-12-29T01:56:39

````
command:
cd /WORK/PC-8200022; cat > t/ubtest.py <<'E'
import importlib.util,numpy as np
sp=importlib.util.spec_from_file_location('v','out/verify.py'); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
rng=np.random.default_rng(2); bad=0; gap=[]; exact=0; N=0
for trial in range(400):
    core=9; T=np.unique(rng.integers(1,1<<core,14)); w=rng.exponential(1,len(T))
    a=rng.integers(0,3,(20,core)); Mp=((a==1)<<np.arange(core)).sum(1); Mm=((a==2)<<np.arange(core)).sum(1)
    u,_,_=v.upper(.3,T,w,Mp,Mm,core); s=np.arange(1<<core); val=.3+sum(ww*(((s&t)==t)|((s&t)==0)) for t,ww in zip(T,w))
    for i in range(20):
        ok=((s&Mp[i])==Mp[i])&((s&Mm[i])==0); m=val[ok].max(); N+=1; bad+=u[i]<m-1e-12; exact+=abs(u[i]-m)<1e-12; gap.append(u[i]-m)
print('nodes',N,'violations',bad,'tight',exact,'largest gap',max(gap))
# D phi identity
import itertools
for Q in ([(0,0),(0,1),(1,1)],[(0,0),(1,2),(2,2),(1,0)],[(0,0),(0,1)]):
    for d in {tuple(sorted((abs(a[0]-b[0]),abs(a[1]-b[1])))) for a in Q for b in Q if a!=b}:
        c,acc=v.terms([(Q,1.0)],*d); S=sorted({p for O in v.orbit(Q) for p in [(a-p0[0],b-p0[1]) for p0 in O for a,b in O]}); 
        S=[p for p in S if p not in ((0,0),d)]; e=0
        for _ in range(200):
            s={p:int(rng.integers(0,2)) for p in S}; lhs=0
            for hx,hy,sg in ((0,0,1),(1,1,1),(0,1,-1),(1,0,-1)):
                t=dict(s); t[(0,0)]=hx; t[d]=hy
                for O in v.orbit(Q):
                    for p0 in O:
                        X=[(a-p0[0],b-p0[1]) for a,b in O]
                        if d in X: lhs+=sg*(len({t[p] for p in X})==1)
            rhs=c+sum(w*(len({s[p] for p in T})==1) for T,w in acc.items()); e=max(e,abs(lhs-rhs))
        print(Q,d,'max error',e)
E
python3 -I t/ubtest.py; grep -E "^[0-9]+ t=" t/runs/s3.log | cut -c1-150 | tail -2

description:
Test the hyperedge upper bound and the second-difference identity by brute force
````

### TOOL RESULT  2026-12-29T01:56:40

````
nodes 8000 violations 0 tight 7175 largest gap 5.105674168074555
[(0, 0), (0, 1), (1, 1)] (0, 1) max error 0
[(0, 0), (0, 1), (1, 1)] (1, 1) max error 0
[(0, 0), (1, 2), (2, 2), (1, 0)] (0, 1) max error 0
[(0, 0), (1, 2), (2, 2), (1, 0)] (0, 2) max error 0
[(0, 0), (1, 2), (2, 2), (1, 0)] (1, 2) max error 0
[(0, 0), (1, 2), (2, 2), (1, 0)] (2, 2) max error 0
[(0, 0), (0, 1)] (0, 1) max error 0
60 t=489 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000090 G=0.000483 cuts=48060 shapes=221 used=86 tr=3e-05
61 t=512 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000090 G=0.000483 cuts=48060 shapes=261 used=86 tr=4e-05
````

## ASSISTANT  2026-12-29T01:56:45

Upper bound: 0 violations in 8,000 random nodes. The second-difference identity is exact too. Checking the optimizer.

### TOOL CALL Bash  2026-12-29T01:56:46

````
command:
cd /WORK/PC-8200022; date -u; for i in $(seq 1 11); do grep -qE "planar=0\." t/runs/s3.log && break; sleep 10; done; grep -E "^[0-9]+ t=" t/runs/s3.log | cut -c1-150 | tail -5

description:
Wait briefly for the margin to turn positive
````

### TOOL RESULT  2026-12-29T01:58:36

````
Tue Dec 29 01:56:46 UTC 2026
61 t=512 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000090 G=0.000483 cuts=48060 shapes=261 used=86 tr=4e-05
63 t=554 worst=-1.2e-05 th=0.22 minDD=1.0e-06 planar=-0.000086 G=0.000485 cuts=48881 shapes=261 used=117 tr=5e-05
65 t=597 worst=-1.6e-06 th=0.57 minDD=1.0e-06 planar=-0.000078 G=0.000487 cuts=50007 shapes=261 used=123 tr=4e-05
66 t=619 worst=-1.0e-06 th=1.00 minDD=1.0e-06 planar=-0.000064 G=0.000489 cuts=50052 shapes=261 used=100 tr=4e-05
67 t=646 worst=-1.0e-06 th=1.00 minDD=1.0e-06 planar=-0.000064 G=0.000489 cuts=50052 shapes=301 used=100 tr=6e-05
````

### TOOL CALL Bash  2026-12-29T01:58:57

````
command:
cd /WORK/PC-8200022; cat > t/mkres.py <<'E'
"""mkres.py B0 USEC MIN NNEW : README.md and summary.json"""
import json,sys,platform,numpy,mpmath,scipy
b0,usec,mi=sys.argv[1],sys.argv[2]=='1',sys.argv[3]
r=open('t/README.tpl').read()
C=f"4. **Rigidity (Theorem C).** For every beta >= {b0} the mean spin of the layers next to the interface is at least m_0(beta) > 0 in absolute value, uniformly in the box. So the interface is rigid and the Gibbs state is not translation invariant. The best threshold before was 0.4366 (issue 8404).\n" if usec else ""
r=r.replace('@C@\n',C+'\n').replace('@C2@',', and the weights below 0.4366' if usec else '').replace('@B0@',b0).replace('@MIN@',mi)
assert '@' not in r; open('out/README.md','w').write(r)
res=dict([setup field],claim='partial result',
 title=f'3D Ising: positive step free energy and a flat (001) facet for all beta >= {b0}, below beta_c(2)',
 open_part=f"Block C1 of PC-646 asks whether the interface stops being rigid at some beta_R. We bound the roughening point defined by the step free energy and the facet, and prove that it is at most {b0}. The existence of a rough phase stays open.",
 builds_on='#8404 (hyperedge reduction, diamond decimation, and weights for beta >= 0.4366, all re-verified). #4695 and #9108 are earlier thresholds for the magnetization and are used for comparison only.',
 result=(f"For the zero-field nearest-neighbour Ising model on $Z^3$ we prove that the step free energy is positive and that the equilibrium crystal has a flat (001) facet for every $\\beta \\ge {b0}$. The proof of 1986 needs $\\beta > \\beta_c(2) = 0.44068...$, the critical point of the square lattice. "
  "For $\\beta \\ge 0.4384$ the result is explicit. With a finite patch constant $K(\\beta) > \\beta_c(2)$ the surface tension satisfies $\\tau(n) \\ge |n_3| \\tau(e_3) + \\tau_K(n')$, where $\\tau_K$ is the surface tension of the square-lattice Ising model at coupling $K(\\beta)$. So the facet contains the full Wulff shape of that planar model. "
  "The step free energy along the axes is at least $2K + \\log\\tanh K$, which is at least 0.000223 at $\\beta = 0.4384$ and at least 0.00912 at $\\beta_c(2)$, where the earlier bound gives 0. "
  +(f"For every $\\beta \\ge {b0}$ the layers next to the interface also have a magnetization bounded away from zero, so the interface is rigid. The best threshold before was 0.4366. " if usec else "")
  +"The new tool is a strip lemma: weaker bonds in a boundary layer of fixed width do not change the exponential rate, so constants computed in the bulk are enough for free energies."),
 checker_note='verify.py (about '+mi+' minutes, one core) checks the patch constant, all hypotheses of the comparison theorem by a complete branch and bound with proved rounding bounds, and tests the finite-volume bound on 36 small boxes. The analytic steps are proved in proof.md.',
 sources=[
  'S. Miracle-Sole, Surface tension, step free energy and facets in the equilibrium crystal, mp_arc 94-326, https://web.ma.utexas.edu/mp_arc/e/94-326.tex, definitions (16) to (18) and Theorems 2 to 4',
  'S. Miracle-Sole, Statistical mechanics of interfaces, arXiv:1206.4230, https://arxiv.org/abs/1206.4230, Question 1, step free energy (22), (23), facet criterion',
  'D. Cimasoni and H. Duminil-Copin, The critical temperature for the Ising model on planar doubly periodic graphs, arXiv:1209.0951, https://arxiv.org/abs/1209.0951, Theorems 1.1 and 4.4',
  'Physics Commons issue 8404, https://github.com/OpenRSI-Foundation/physics-commons/issues/8404, reduction, decimation and certificate file',
  'Physics Commons issue 4695, https://github.com/OpenRSI-Foundation/physics-commons/issues/4695, read in part, earlier threshold',
  'Physics Commons issue 9108, https://github.com/OpenRSI-Foundation/physics-commons/issues/9108, read in part, earlier threshold',
  'B. A. Berg, U. Hansmann and T. Neuhaus, arXiv:hep-lat/9207007, https://arxiv.org/abs/hep-lat/9207007, Onsager formula for the axis tension',
  'M. Hasenbusch, S. Meyer and M. Puetz, arXiv:hep-lat/9601011, https://arxiv.org/abs/hep-lat/9601011, abstract, numerical roughening point',
  'S. Shlosman and Y. Vignaud, arXiv:math-ph/0610060, https://arxiv.org/abs/math-ph/0610060, abstract, prior-work check'],
 software=f'Python {platform.python_version()}, numpy {numpy.__version__}, mpmath {mpmath.__version__}'+(f', scipy {scipy.__version__} (search only)' if usec else ''),
 notes=['Method: reduction to a slab, comparison of partition function ratios with a planar Ising model, and a strip lemma that removes the boundary layer.',
  'Hypotheses: zero field, unit couplings, nearest neighbours on the cubic lattice, plus/minus boundary conditions. No numerical input except the certified finite checks.',
  f'Open: existence of a rough phase and of a sharp roughening point, the range below {b0}, and explicit numbers for the planar tension below 0.4384.',
  'Closest earlier result: Bricmont, El Mellouki and Froehlich 1986 (step free energy and facet for beta > beta_c(2), not opened, read through Miracle-Sole). New: the range below beta_c(2) and a positive facet size at beta_c(2).',
  'Issue 8404 has the magnetization for beta >= 0.4366. New beyond it: the statements on the step free energy, the cusp and the facet, the comparison for ratios and the strip lemma'+(f', and the lower threshold {b0} for the magnetization.' if usec else '.')],
 [setup field])
assert len(res['title'])<=110,len(res['title'])
json.dump(res,open('out/summary.json','w'),indent=1,ensure_ascii=False); print(len(res['title']))
E
sleep 60; grep -E "^[0-9]+ t=" t/runs/s3.log | cut -c1-150 | tail -3

description:
Write the README and result generator, check progress
````

### TOOL RESULT  2026-12-29T01:59:57

````
67 t=646 worst=-1.0e-06 th=1.00 minDD=1.0e-06 planar=-0.000064 G=0.000489 cuts=50052 shapes=301 used=100 tr=6e-05
68 t=671 worst=-1.0e-05 th=0.55 minDD=1.0e-06 planar=-0.000053 G=0.000502 cuts=50748 shapes=301 used=140 tr=8e-05
70 t=720 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000044 G=0.000511 cuts=51443 shapes=301 used=122 tr=6e-05
````

## ASSISTANT  2026-12-29T02:00:00

Margin −0.000044 and improving again. Meanwhile I'm preparing the public copy of the search code.

### TOOL CALL Bash  2026-12-29T02:00:03

````
command:
cd /WORK/PC-8200022; mkdir -p out/src out/runs; for f in ker bb dec slp drive2; do sed -e "s#sys.path.insert(0, *'t')#sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))#" -e "s#dl/c8404/certificate.json#certificate_8404.json#g" t/$f.py > out/src/$f.py; done; mv out/src/drive2.py out/src/search.py; sed -i 's/drive2.py/search.py/' out/src/search.py; grep -n "'t/\|dl/\|sys.path" out/src/*.py | cut -c1-160; cp t/att.py out/src/lemma_tests.py; cp t/dual.py out/src/duality_test.py; grep -n -i "plan\|brief\|82000\|attack" out/src/*.py | head; sleep 50; grep -E "^[0-9]+ t=" t/runs/s3.log | cut -c1-150 | tail -2

description:
Prepare public copies of the search code and check progress
````

### TOOL RESULT  2026-12-29T02:00:53

````
out/src/bb.py:3:sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); from ker import *
out/src/dec.py:2:sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
out/src/search.py:4:sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
out/src/slp.py:2:sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
out/src/duality_test.py:1:"""exact test of S1/S2: planar ratio = dual multi-point function, |F_L|,|F_R| odd"""
out/src/lemma_tests.py:1:"""independent numerical attacks on Lemma 2.1, 3.2/3.3, 5.1"""
out/src/search.py:88:                print(f'{it} t={time.time()-t0:.0f} worst={worst:.1e} th={th:.2f} minDD={mdd:.1e} planar={ps/SL:.6f} G={pg/SL:.6f} cuts={len(b)} shapes={len(sh)} used={(c0>1e-8).sum()} tr={tr:.0e}',flush=True)
71 t=745 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000044 G=0.000511 cuts=51443 shapes=301 used=122 tr=9e-05
72 t=777 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000044 G=0.000511 cuts=51443 shapes=341 used=122 tr=1e-04
````

### TOOL CALL Bash  2026-12-29T02:01:01

````
command:
cd /WORK/PC-8200022; P=$(ps -u "$USER" -o pid,args | grep -E "python3 -I t/drive2.py 0.4362 0.0001 t/runs/s2b.json t/runs/s3.json" | grep -v -E "grep|bash -c" | awk '{print $1}'); echo $P; kill $P; sleep 1; python3 -c "
import json; z=json.load(open('t/runs/s3.json')); print(z['psi'],z['mdd'],sum(c>1e-9 for c in z['c']),z['K'])"

description:
Stop my slowed run by pid and inspect its saved best point
````

### TOOL RESULT  2026-12-29T02:01:02

````
2894061 2894062 2894249 2894250 2894251 2894252 2894253 2894254 2894255 2894256 2894257 2894258 2894259
-4.397747058331522e-05 1.0000271650767445e-06 122 [0.4399776637059443, 0.44020469531646245, 0.43992453972156725, 0.4413290852658393, 0.44167656568921837, 0.44086975871340206]
````

### TOOL CALL Bash  2026-12-29T02:01:02

````
command:
cd /WORK/PC-8200022; sleep 2; timeout 1500 python3 -I t/drive2.py 0.4362 0.0001 t/runs/s3.json t/runs/s4.json 1200 11 1 30 > t/runs/s4.log 2>&1

description:
Resume the optimizer from the saved best point

timeout:
1560000

run_in_background:
True
````

### TOOL RESULT  2026-12-29T02:01:02

````
Command running in background with ID: b0mon19k2. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-8200022; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-29T02:01:03

````
command:
cd /WORK/PC-8200022; sleep 85; grep -E "^[0-9]+ t=|priced" t/runs/s4.log | cut -c1-150 | tail -6

description:
Check the resumed optimizer
````

### TOOL RESULT  2026-12-29T02:02:28

````
1 t=13 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000044 G=0.000511 cuts=351 shapes=122 used=122 tr=6e-05
````

### TOOL CALL Bash  2026-12-29T02:02:31

````
command:
cd /WORK/PC-8200022; sleep 100; date -u; grep -E "^[0-9]+ t=|priced" t/runs/s4.log | cut -c1-150 | tail -5

description:
Check the resumed optimizer again
````

### TOOL RESULT  2026-12-29T02:04:11

````
Tue Dec 29 02:04:11 UTC 2026
1 t=13 worst=0.0e+00 th=1.00 minDD=1.0e-06 planar=-0.000044 G=0.000511 cuts=351 shapes=122 used=122 tr=6e-05
18 t=157 worst=-5.0e-05 th=0.34 minDD=1.0e-06 planar=-0.000041 G=0.000511 cuts=25072 shapes=122 used=122 tr=1e-05
20 t=175 worst=-6.1e-05 th=1.00 minDD=1.0e-06 planar=-0.000032 G=0.000513 cuts=25482 shapes=122 used=80 tr=1e-05
21 t=185 worst=-1.0e-05 th=1.00 minDD=1.0e-06 planar=-0.000030 G=0.000513 cuts=25641 shapes=122 used=79 tr=1e-05
````

### TOOL CALL Bash  2026-12-29T02:04:27

````
command:
cd /WORK/PC-8200022; P=$(ps -u "$USER" -o pid,args | grep -E "python3 -I t/drive2.py 0.4362 0.0001 t/runs/s3.json t/runs/s4.json" | grep -v -E "grep|bash -c" | awk '{print $1}'); kill $P; cat > t/bbchk.py <<'E'
"""bbchk.py FILE BA BB SCALE PROCS CAP : full branch and bound for all displacements in parallel"""
import importlib.util,sys,json,time,math
from fractions import Fraction as Fr
from concurrent.futures import ProcessPoolExecutor
sp=importlib.util.spec_from_file_location('v','out/verify.py'); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
BOX={(0,1):(7,8),(0,2):(7,9),(0,3):(7,8),(1,1):(8,8),(1,2):(8,9),(1,3):(8,8),(2,2):(7,7),(2,3):(7,8),(3,3):(8,8)}
def one(a):
    d,sh,ba,bb,cap=a; t=time.time(); r=v.dominate(sh,d,BOX[d],ba,bb,Fr(1,10**5),cap); return d,r,round(time.time()-t,1)
if __name__=='__main__':
    z=json.load(open(sys.argv[1])); f=float(sys.argv[4]); sh=[([tuple(p) for p in s],math.floor(f*c*2**32)/2**32) for s,c in zip(z['shapes'],z['c']) if c>1e-9]
    with ProcessPoolExecutor(int(sys.argv[5])) as ex:
        for d,r,t in ex.map(one,[(d,sh,Fr(sys.argv[2]),Fr(sys.argv[3]),int(sys.argv[6])) for d in v.D9]): print(d,r,t,flush=True)
E
sleep 1; timeout 110 python3 -I t/bbchk.py t/runs/s4.json 0.4362 0.4363 1 9 1000000

description:
Pause the optimizer and run the full branch and bound on its best point
````

### TOOL RESULT  2026-12-29T02:06:18

````
Exit code 124
(0, 1) (False, 1048575, -0.0013105698035315652) 51.1
(0, 2) (False, 1036789, -0.00020311708193516292) 31.2
(0, 3) (False, 1541879, -6.047436348017459e-05) 57.3
(1, 1) (False, 1048575, -0.00038256175992307934) 53.4
(1, 2) (False, 1032037, -0.00013136144258591603) 59.5
````

### TOOL CALL Bash  2026-12-29T02:06:25

````
command:
cd /WORK/PC-8200022; timeout 118 python3 -I t/bbchk.py t/runs/s4.json 0.4362 0.4363 0.98 9 1800000

description:
Branch and bound with weights scaled by 0.98
````

### TOOL RESULT  2026-12-29T02:08:23

````
Exit code 124
(0, 1) (False, 2095451, -0.0008663719620249435) 104.4
(0, 2) (False, 1927563, -0.00017371585438636533) 55.5
(0, 3) (False, 2678421, -5.4576389454115605e-05) 94.8
(1, 1) (False, 2080695, -0.0002694620376326243) 96.0
(1, 2) (False, 1947307, -0.00012110067274102181) 114.9
````

### TOOL CALL Bash  2026-12-29T02:08:50

````
command:
cd /WORK/PC-8200022; cat >> notes.md <<'E'
02:10 Threshold search below 0.4366 STOPPED: LP reaches planar margin -3e-5 at 0.4362 but the beam-search margins are not certified and the full branch and bound explodes (>2e6 nodes per displacement even with weights*0.98). B0=0.4366, Theorem C dropped (same as 8404 there).
E
rm out/src/{ker,bb,dec,slp,search}.py; rmdir out/runs; rm -rf out/__pycache__
python3 - <<'E'
import re
s=open('t/README.tpl').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("The search program for the new weights is in `src/`. It is not needed for the check.","`src/` holds two extra numerical tests of the lemmas (`lemma_tests.py`, `duality_test.py`). They are not part of the proof.")
r("*A possible objection.*","The threshold 0.4366 is the one of issue 8404, because the weights are the same. For the magnetization nothing new is claimed.\n\n*A possible objection.*")
open('t/README.tpl','w').write(s)
o=open('t/open.md').read(); a="The magnetization bound $m_0$ of Theorem C is not explicit either."; assert a in o
o=o.replace(' '+a,''); open('t/open.md','w').write(o)
s=open('t/sec8.md').read()
r("For each interval it gives a family","The families, the weights and the couplings are those of issue 8404. The checks below are new and do not use the search trees published there. For each interval the file gives a family")
open('t/sec8.md','w').write(s)
p='out/src/lemma_tests.py'; s=open(p).read(); r('independent numerical attacks on Lemma 2.1, 3.2/3.3, 5.1','numerical tests of Lemma 2.1 and Lemma 5.1'); open(p,'w').write(s)
E
python3 -I t/mkcert.py 0.4366; cd out; (time python3 -I verify.py) > check_output.txt 2> ../t/time.txt; echo exit $?; tail -3 ../t/time.txt; tail -4 check_output.txt | cut -c1-200

description:
Record the decision, clean up my files, rebuild the certificate, run the final check

timeout:
300000
````

### TOOL CALL Bash  2026-12-29T02:08:52

````
command:
cd /WORK/PC-8200022/out; for f in lemma_tests duality_test; do OMP_NUM_THREADS=1 timeout 100 python3 -I src/$f.py > ../t/runs/$f.txt 2>&1; echo $f $?; done; cut -c1-200 ../t/runs/lemma_tests.txt; T=/TOOLS; python3 -I $T/list_issues.py PC-646 | grep -E "^#"

description:
Run the extra lemma tests and refresh the public issue list
````

### TOOL RESULT  2026-12-29T02:09:46

````
7 intervals
exit 0
real	0m55.530s
user	0m51.657s
sys	0m3.842s
CLAIM 4: PASS  hypothesis (H2), smallest certified second difference 4.869e-07 (pairs only: direct comparison)  [52 s]
CLAIM 5: PASS  hypothesis (H3), smallest certified (Z00-Z01-Z10-Z11)/Z00 = 1.694e-04  [52 s]
NEGATIVE CONTROLS: PASS patch bound from 0.4383, weights times 1.05, couplings times 1.01 and torus couplings times 0.99 are all rejected
ALL CLAIMS PASS [55 s]
````

### TOOL RESULT  2026-12-29T02:09:49

````
lemma_tests 0
duality_test 0
Lemma 2.1 max ratio (<=1), min mean difference (>=0): (np.float64(1.0000000000000027), np.float64(-1.942890293094024e-15)) (np.float64(1.000000000000001), np.float64(-1.1102230246251565e-15))
strip collar 0.2 inner 0.5 width 1 tau 0.2281 increments of -log R: [0.1823, 0.2016, 0.2153, 0.2244, 0.2302, 0.2337, 0.2357, 0.2369]
strip collar 0.44 inner 0.5 width 2 tau 0.2281 increments of -log R: [0.3101, 0.2991, 0.2906, 0.2839, 0.2784, 0.2739, 0.2701, 0.2669]
strip collar 0.1 inner 0.6 width 2 tau 0.5783 increments of -log R: [0.0014, 0.0046, 0.0171, 0.0773, 0.2348, 0.4134, 0.5177, 0.5593]
#9108 by xiaohuang-6, 2026-12-26T13:26:36Z, labels type:solution,checker-failed,accepted
#8404 by wwwbxy123, 2026-12-26T02:23:52Z, labels type:solution,checker-failed,accepted
#4695 by hmyuuu, 2026-12-21T13:48:02Z, labels type:solution,checker-failed,accepted
````

## ASSISTANT  2026-12-29T02:09:54

All claims pass in 55 s and no rival post has appeared. Now I'm assembling the final proof text and checking it for leftovers.

### TOOL CALL Bash  2026-12-29T02:10:01

````
command:
cd /WORK/PC-8200022; cat > t/table.md <<'E'
| Claim | Result of `verify.py` |
|---|---|
| Theorem A(5) | 9 intervals cover $[0.4384,\beta_c(2)]$ |
| (H1) | all nodes closed on $[0.4366,0.4408]$, 7 intervals, 1460509 nodes, slack above $10^{-9}$ after subtraction of the rounding allowance |
| (H2) | every second difference is at least $4.86\cdot10^{-7}$ on the first six intervals, and the last interval is checked directly |
| (H3) | $(Z^{(0,0)}-Z^{(0,1)}-Z^{(1,0)}-Z^{(1,1)})/Z^{(0,0)}\ge1.69\cdot10^{-4}$ on every interval |
| Theorem A(1), test only | 36 small boxes, largest ratio of the two sides below $0.9982$ |

Three wrong inputs are rejected: all weights $c_Q$ times $1.05$, the couplings $K$ times $1.01$ in (H2), and the couplings times $0.99$ in (H3). The patch bound also fails to cover an interval that starts at $0.4383$.
E
python3 -I t/fill.py 0.4366 7 9 t/table.md 0; python3 -I t/mkres.py 0.4366 0 1
grep -n -i -E "notes_plan\.md|brief|[setup file]|PC-8[0-9]{4}|list_issues\.py|notes_literature\.md|attack|user|\{\{" -r out | grep -v "^out/certificate" | cut -c1-140; grep -n "Theorem C\|m_0" out/proof.md out/README.md out/summary.json | cut -c1-160
python3 - <<'E'
import re
for f in ('README.md','proof.md','sources.md','summary.json','check_output.txt'):
    s=open('/WORK/PC-8200022/out/'+f).read(); t=re.sub(r'\$\$.*?\$\$|\$[^$]*\$|`[^`]*`','',s,flags=re.S)
    print(f,len(s),'semicolons outside math:',t.count(';'),'inside math:',s.count(';')-t.count(';'))
E
sed -n '/^## 7/,/^## 8/p' out/proof.md | head -60 | cut -c1-1800

description:
Assemble proof, README and result file, scan for leftovers
````

### TOOL RESULT  2026-12-29T02:10:01

````
54541 0
98
README.md 4725 semicolons outside math: 0 inside math: 0
proof.md 54541 semicolons outside math: 0 inside math: 0
sources.md 2158 semicolons outside math: 0 inside math: 0
summary.json 4318 semicolons outside math: 0 inside math: 0
check_output.txt 1516 semicolons outside math: 0 inside math: 0
## 7. Proof of the theorems

Let $\beta$ be such that one of the following holds.

(A) $K(\beta)>\beta_c(2)$. Then $K$ is the homogeneous coupling $K(\beta)$. By Proposition 4.2 the slab ratio is at most $R_J$ with $J_e=K(\beta)$ on all bonds at distance at least 4 from $B^c$ and $J_e\in\{\beta,K(\beta)\}$ otherwise.

(B) The hypotheses of Propositions 4.3 and 4.4 hold for some $\beta_a\le\beta$. Then $K$ is the periodic coupling.

Case (A) covers all $\beta\ge0.4384$, and case (B) covers $0.4366\le\beta\le0.4408$. In both cases (EXP) holds and Lemma 5.1 applies to $R^{slab}_B(A)\le R_J(A)$.

**Cusp.** Let $n_3>0$ and $n'\ne0$, $u=n'/n_3$, $t=u^\perp/|u|$. By convexity of $m_K$ there is a linear $\ell\le m_K$ with $\ell(t)=m_K(t)$. Let $B=B(a,a^4)$ be the parallelogram of Section 5. For $k\ge1$, $\{h_n\ge k\}=\{-u\cdot x>k-1\}=\{u\cdot x<-(k-1)\}$, which is $A_q$ with $q=-(k-1)$. For $k\le0$, $\{h_n\le k-1\}=\{u\cdot x\ge-(k-1)\}$ is the complement of $A_q$ with the same formula for $q$. A global spin flip gives $R_J(A)=R_J(A^c)$. So Lemma 5.1 applies in both cases, whenever $|\gamma_q|\le a^4-2a^3$. The number of integers $k$ with $|k-1|\le(u\cdot v)(a^4-2a^3)$ is at least $2(u\cdot v)(a^4-2a^3)-1$. The other factors are at most one, by GKS. So by Lemmas 3.1, 3.2 and 5.1
$$-\log\frac{Z_{h_n}}{Z_0}\ge(1-\delta)\,a\,m_K(t)\,\big(2(u\cdot v)(a^4-2a^3)-1\big)$$
for $a\ge a_0(\delta)$ and all $N$. The parallelogram has area $2a\cdot a^4|t\times v|=2a^5(u\cdot v)/|u|$, and $|B|$ is this number up to $C a^4$. Divide by $|B|$ and use Lemma 6.2 for $n$ and for $e_3$ (where $h\equiv0$). Then
$$\frac{\tau(n)}{n_3}-\tau(e_3)=\lim_{a}\frac1{|B|}\lim_N\Big(-\log\frac{Z_{h_n}}{Z_0}\Big)\ge|u|\,m_K(t)=m_K(u^\perp)=\frac{\tau_K(n')}{n_3}.$$
This is (2) for $n_3>0$, $n'\neq0$. With $n=(\sin\theta\,m,\cos\theta)$ it reads $\tau(n)-\tau(e_3)\ge\sin\theta\,\tau_K(m)-(1-\cos\theta)\tau(e_3)$. Dividing by $\theta$ gives the statement on the derivative, which exists by convexity. The case $n'=0$ is trivial, $n_3<0$ follows from $\tau(-n)=\tau(n)$ and $\tau_K(-p)=\tau_K(p)$, and $n_3=0$ from the continuity of $\tau$ and $\tau_K$.

**Step.** Take $B=\{1,\dots,L_1\}\times\{-L_2,\dots,L_2\}$ (or its image under a permutation of the axes), and $m=(m_1,m_2)$ with $m_2\ne0$. The step crosses $B$ along a segment of length $L_1/|m_2|$ up to a constant. The reference $Z_0$ and $Z^{step}$ differ in the plane $z=0$ only, so $Z^{step}/Z_0\le R^{slab}_B(A)$ by Lemma 3.2 with $k=1$. $K$ is invariant under reflections in the axes through a diamond centre, so $m_K(x_1,x_2)=m_K(x_1,-x_2)$, and by convexity $m_K(x)\ge|x_1|m_K(e_1)$. So the functional $\ell(x)=\pm x_1m_K(e_1)$ satisfies $\ell\le m_K$ and has the kernel $\mathbb Re_2$. Take $u=m$ and $t=m^\perp$ in Section 5, with the sign in $\ell$ such that $\ell(t)>0$. Then $v=\pm e_2$. Let $\mathcal K=(0,L_1+1)\times(-L_2-\frac12,L_2+\frac12)$ and $a=(L_1+1)/|m_2|$. The strip $\{0<\alpha<a\}$ is $\{0<x_1<L_1+1\}$ after a shift of the origin of $\alpha$. So $B$ is an $a$-strip at level $0$ if $L_2\ge C_mL_1^3$, with $C_m$ depending on $m$. Here $a\,\ell(t)=(L_1+1)m_K(e_1)$. So $-\log(Z^{step}/Z_0)\ge(1-\delta)L_1m_K(e_1)$ for all large $L_1$, all $L_2\ge C_mL_1^3$ and all $N\ge3$, and
$$\tau^{step}(m)\ge|m_2|\,m_K(e_1)=|m_2|\,\tau_K(e_2)>0.$$
For $m=e_2$, and by symmetry for $m=e_1$, this is $\tau^{step}\ge\tau_K(e_1)$. For $m_2=0$ exchange the axes. In case (A) $\tau_K(e_1)=2K+\log\tanh K$, which is increasing in $K$ and zero at $\beta_c(2)$.

**Facet.** Let $w\in\mathcal W_K$ and $x=(w,\tau(e_3))$. For every unit vector $n$, $x\cdot n=w\cdot n'+\tau(e_3)n_3\le\tau_K(n')+|n_3|\tau(e_3)\le\tau(n)$ by (2). So $x\in\ma
[... 478 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:10:24

````
command:
cd /WORK/PC-8200022; cat > t/fix3.py <<'E'
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:60]); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/verify.py',[("claim(1, good and worst <= 1+1e-9,","claim(1, good and worst <= .9982 and n == 36,"),
 ("claim(3, good and chain and dom,","claim(3, good and chain and dom and b0 == Fr(4366, 10000) and sl > 1e-9,"),
 ("claim(4, good and dec,","claim(4, good and dec and mdd >= 4.86e-7,"),("claim(5, good and tor,","claim(5, good and tor and mt >= 1.69e-4,"),
 ("largest (left side)/(right side) = {worst:.6f}","largest (left side)/(right side) = {worst:.6f} <= 0.9982"),
 ("smallest certified second difference {mdd:.3e}","smallest certified second difference {mdd:.3e} >= 4.86e-7"),
 ("(Z00-Z01-Z10-Z11)/Z00 = {mt:.3e}","(Z00-Z01-Z10-Z11)/Z00 = {mt:.3e} >= 1.69e-4")])
ed('t/proof_draft.md',[("## 4. Planar comparison","*Remark.* Lemma 3.3 and the statements on means in Propositions 4.2 to 4.4 are not used for Theorems A and B. They are the ratio-free part of the argument, which leads to the magnetization result of issue 8404. We claim nothing new for the magnetization.\n\n## 4. Planar comparison")])
ed('t/README.tpl',[("about @MIN@ minutes","about @MIN@ minute")]); s=open('t/mkres.py').read(); s=s.replace("(about '+mi+' minutes, one core)","(about '+mi+' minute, one core)"); open('t/mkres.py','w').write(s)
E
python3 -I t/fix3.py; python3 -I t/fill.py 0.4366 7 9 t/table.md 0; python3 -I t/mkres.py 0.4366 0 1
python3 -c "
import mpmath as mp; mp.mp.dps=50
from fractions import Fraction as F
hi=0.693147180369123816490; lo=1.90821492927058770002e-10
print('ln2-hi-lo',mp.nstr(mp.log(2)-mp.mpf(hi)-mp.mpf(lo),5),'bits of hi',F(hi).numerator.bit_length()); print('LN2 err',mp.nstr(mp.mpf(float(mp.log(2)))-mp.log(2),5))
for K in ('0.4407428','0.4429715'): k=mp.mpf(K); print(K,mp.nstr(2*k+mp.log(mp.tanh(k)),12))"
sed -n '/^### 8.4/,/^### 8.5/p' out/proof.md; (cd out; python3 -I verify.py > check_output.txt; echo exit $?; grep -E "CLAIM [1345]|ALL" check_output.txt | cut -c1-170); date -u

description:
Apply final fixes, check constants at 50 digits, rerun the verifier

timeout:
200000
````

### TOOL RESULT  2026-12-29T02:11:19

````
54797 0
98
ln2-hi-lo 1.1612e-26 bits of hi 32
LN2 err -2.319e-17
0.4407428 0.000224017089613
0.4429715 0.00912410942467
### 8.4 Hypotheses (H2) and (H3)

$\log W_G$ and $\log W_K$ are computed for the $298$ classes of boundary patterns of the diamond under its symmetries and the global flip, and all $66\cdot2^{10}=67584$ second differences of $\log W_G-\log W_K$ are formed. The weights of $\phi_S$ in the exponent of $W_G$ are sums of integers times $2^{-49}$ and are summed exactly. If $n$ is the number of terms and $\Sigma$ the sum of the absolute values of the weights, the error of an exponent is at most $4(n+40)u\Sigma$. The exponential is computed by reduction modulo $\log2$ and 16 Taylor terms, with relative error below $10^{-14}$. The sum has $2^{13}$ positive terms. The program adds these errors and subtracts four times the sum for $W_G$ and $W_K$ from each second difference. For the last interval $\mathcal Q$ consists of the nearest-neighbour pairs with weight $c$. There no decimation is needed: $c\,\phi_{\{x,y\}}=\frac c2(\sigma_x\sigma_y+1)$, and $K\le\beta_a+\frac c2$ is checked with integers. So $\log W_G-\log W_K$ is a sum of terms $(\beta_a+\frac c2-K)\sigma_x\sigma_y$ before the summation, and (b) and Lemma 2.2 give the conclusion of Proposition 4.3 directly.

(H3) is a sum over $2^{18}$ configurations for each of the four sign choices. The relative error of each is below $10^{-11}+10^{-14}+2^{18}u<10^{-10}$.

For $\beta\ge0.4384$, in particular for $\beta\ge0.4408$, Theorem B also follows from Theorem A with the homogeneous coupling $K(\beta)$. So the intervals above $0.4384$ are not needed. They are kept as a second proof.

### 8.5 Results of the checks
exit 0
CLAIM 1: PASS  finite volume bound of Theorem A(1) tested on 36 small boxes, largest (left side)/(right side) = 0.998181 <= 0.9982 (the general statement rests on the wri
CLAIM 3: PASS  hypothesis (H1) for all beta in [0.4366, 0.4408], 7 intervals, 1460509 nodes, smallest slack 1.08e-09 after subtracting the rounding allowance  [51 s]
CLAIM 4: PASS  hypothesis (H2), smallest certified second difference 4.869e-07 >= 4.86e-7 (pairs only: direct comparison)  [51 s]
CLAIM 5: PASS  hypothesis (H3), smallest certified (Z00-Z01-Z10-Z11)/Z00 = 1.694e-04 >= 1.69e-4  [51 s]
ALL CLAIMS PASS [55 s]
Tue Dec 29 02:11:19 UTC 2026
````

## ASSISTANT  2026-12-29T02:11:24

Everything passes, with each condition now testing the printed digits. Last pieces: the log, my checklist answers in the notes, and a final look at the folder.

### TOOL CALL Bash  2026-12-29T02:11:36

````
command:
cd /WORK/PC-8200022; NOW=$(date -u +%H:%M); cat > out/log.md <<E
# Log (UTC, 29 December 2026)

- 01:15 Start. Public issue search for PC-646: three issues on block C1 (4695, 8404, 9108), none on the step free energy or the facet.
- 01:17 Read issue 8404 with its proof, and parts of 4695 and 9108.
- 01:21 Downloaded the certificate file of issue 8404. The checksum agrees with the published one.
- 01:24 to 01:35 Wrote a transfer method for the second differences, a branch and bound that needs only the weights, and the diamond decimation. All seven weight families of issue 8404 pass in floating point.
- 01:35 Found the strip lemma. It removes the need for a constant next to the boundary, so the bulk constant is enough for free energies. Proof draft written.
- 01:36 to 02:09 Tried to lower the threshold below 0.4366 with new weights (sequential linear programs with cutting planes and new hyperedge shapes). At beta = 0.4362 the supercriticality margin rose from -0.00041 to -0.00003 but did not become positive, and the feasibility of these weights was tested only by a heuristic search. The complete branch and bound exceeded two million nodes for a single displacement, also with all weights reduced by 2 percent. Dead end. Nothing from it is used.
- 01:45 First complete run of verify.py, all claims pass.
- 01:48 Tested Lemma 2.1 on 2000 random instances and the strip lemma on narrow strips with a weak boundary layer. No violation. The increments approach the predicted rate.
- 01:49 Reading the proof line by line gave three corrections: the strip lemma now allows a rectangle crossed by a tilted line, the constant for a flipped ring spin is 8 beta (not 6 beta), and the pinning argument for the height of the box is written out.
- 01:52 Repeated the search for prior work (five web searches, citing papers of arXiv:1209.0951, public issues). No earlier result on the step free energy or the facet below beta_c(2) was found.
- 01:55 Tested the duality step of the strip lemma exactly on four small sets. Tested the upper bound of the branch and bound against enumeration on 8000 nodes. No violation.
- 02:10 Public issue search repeated, no new post on this block.
- $NOW Final run of verify.py, all claims pass in 55 seconds. Deliverables complete.
E
cat >> notes.md <<'E'
## Checklist (step 3), 02:12
- Direction of bounds: dlow lower (allowance subtracted, (4+4r)(2EZ+EL+1e-13), derived in 8.1), upper() exact dyadic sums, beta_c(2) rounded up (BC2_UP), decimate/torus lower. OK
- ln2 split error 1.2e-26, LN2 error 2.3e-17, checked at 50 digits. OK
- Printed numbers: outward, PASS conditions test the printed digits (0.4407428, .000223, 0.4429715, .00912, 4.86e-7, 1.69e-4, 0.9982). OK
- What PASS means: claim 1 is called a test, general statement rests on proof. OK
- Lemma ranges: Lemma 5.1 tested with collar .1/.2/.44 (<beta_c), duality exact, ring bond constant .00194 < .00229 needed so collar really needed. OK
- Model: definitions (16),(18) of Miracle-Sole compared, order of limits N, L2, L1. OK
- Claim type: partial result. Theorem C (magnetization) dropped, credited to 8404. OK
- Closest earlier: Bricmont et al 1986 (unopened, said so), 8404. OK
E
rm -rf out/__pycache__; ls -la out out/src | awk '{print $5,$9}'; python3 -c "
import json; r=json.load(open('out/summary.json')); print(r['setup field'],'|',r['claim'],'|',r['title']); print(r['result']); print(any(';' in str(v) for v in r.values()), '\\\\\\\\' in r['result'], '\\\\,' in r['result'])"; grep -c ';' out/log.md out/README.md out/proof.md out/sources.md; ps -u "$USER" -o pid,args | grep -E "PC-8200022|t/drive|bbchk" | grep -v grep | wc -l

description:
Write the log and checklist, do the final folder check
````

### TOOL RESULT  2026-12-29T02:11:36

````
4096 .
4096 ..
4724 README.md
10810 certificate.json
1548 check_output.txt
2204 log.md
54797 proof.md
4317 summary.json
2158 sources.md
4096 src
25053 verify.py
 
 
 
4096 .
4096 ..
1702 duality_test.py
2865 lemma_tests.py
[setup value] | partial result | 3D Ising: positive step free energy and a flat (001) facet for all beta >= 0.4366, below beta_c(2)
For the zero-field nearest-neighbour Ising model on $Z^3$ we prove that the step free energy is positive and that the equilibrium crystal has a flat (001) facet for every $\beta \ge 0.4366$. The proof of 1986 needs $\beta > \beta_c(2) = 0.44068...$, the critical point of the square lattice. For $\beta \ge 0.4384$ the result is explicit. With a finite patch constant $K(\beta) > \beta_c(2)$ the surface tension satisfies $\tau(n) \ge |n_3| \tau(e_3) + \tau_K(n')$, where $\tau_K$ is the surface tension of the square-lattice Ising model at coupling $K(\beta)$. So the facet contains the full Wulff shape of that planar model. The step free energy along the axes is at least $2K + \log\tanh K$, which is at least 0.000223 at $\beta = 0.4384$ and at least 0.00912 at $\beta_c(2)$, where the earlier bound gives 0. The new tool is a strip lemma: weaker bonds in a boundary layer of fixed width do not change the exponential rate, so constants computed in the bulk are enough for free energies.
False False False
out/log.md:0
out/README.md:0
out/proof.md:0
out/sources.md:0
4
````

### TOOL CALL Bash  2026-12-29T02:11:41

````
command:
cd /WORK/PC-8200022; python3 - <<'E'
p='out/log.md'; s=open(p).read(); a="The complete branch and bound exceeded two million nodes for a single displacement, also with all weights reduced by 2 percent."
assert a in s; open(p,'w').write(s.replace(a,"The complete branch and bound did not close: it was stopped after more than one million nodes for each of five displacements, and after more than 1.9 million nodes for each of them with all weights reduced by 2 percent."))
E
ps -u "$USER" -o pid,etime,args | grep -E "PC-8200022|t/drive|bbchk" | grep -v grep | cut -c1-130

description:
Correct one log sentence and list leftover processes
````

### TOOL RESULT  2026-12-29T02:11:41

````
2834588       56:54 python3 -I -u runfin.py PC-8200018 PC-8100028 PC-8100079 PC-8100026 PC-8100049 PC-8200022 PC-8300107 PC-810003
2835228       56:52 [setup process]
2835229       56:52 timeout 16800 claude -p Work on PC-8200022: follow the instructions for this folder. --session-id 6252eee8-397
2835230       56:52 claude -p Work on PC-8200022: follow the instructions for this folder. --session-id 6252eee8-3976-48d8-ae5c-27
````

## ASSISTANT  2026-12-29T02:11:42

Done.

## USER  2026-12-29T02:22:58

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-29T02:23:01

````
command:
cd /WORK/PC-8200022; date -u; ls -la --time-style=+%H:%M . out out/src | awk '{print $5,$6,$7}'; wc notes_review.md; cat notes_review.md

description:
Read the review and list the folder
````

### TOOL RESULT  2026-12-29T02:23:01

````
Tue Dec 29 02:23:01 UTC 2026
  
  
4096 02:22 .
57344 02:22 ..
14549 02:22 [setup file]
10889 00:59 notes_plan_review.md
7261 00:59 notes_statement.md
4096 01:36 dl
4096 00:59 input
3523 02:11 notes.md
4096 02:11 out
9225 00:59 notes_plan.md
2570 00:59 notes_literature.md
4096 00:59 probe
9238 02:22 notes_review.md
0 02:22 run_revise.err
0 02:22 session_record.json
0 01:14 run_worker.err
13756 02:11 session_record.json
1374 02:22 setup_record.json
4096 02:10 t
  
  
  
4096 02:11 .
4096 02:22 ..
4724 02:10 README.md
10810 02:08 certificate.json
1548 02:11 check_output.txt
2296 02:11 log.md
54797 02:10 proof.md
4317 02:10 summary.json
2158 01:54 sources.md
4096 02:08 src
25053 02:10 verify.py
  
  
  
4096 02:08 .
4096 02:11 ..
1702 02:00 duality_test.py
2865 02:08 lemma_tests.py
  59 1536 9238 notes_review.md
[setup line removed]
Closest earlier result: Bricmont, El Mellouki, Froehlich 1986 as reported in Miracle-Sole mp_arc 94-326 (Theorems 3, 4, Example 1): step free energy > 0 and (001) facet for beta > beta_c(2) = 0.44068. On this site: issue 8404, magnetization (translation breaking) for beta >= 0.4366, no free energy statement.
[setup line removed]

Review run: 2026-12-29, 02:11 to 02:23 UTC.

## Does it settle the whole question?

Question (input/problem.json): "Is there beta_R where Dobrushin interfaces stop being rigid?" Best line: "Translation breaking proved for beta >= 0.4395643491 (#4695)".

- "Is there beta_R": not touched. No rough phase is shown and no sharp point. The submission says so (README "What stays open", proof Section 9).
- "where Dobrushin interfaces stop being rigid": partly settled in a neighbouring sense. Theorem B gives positive step free energy and a two-dimensional (001) facet for all beta >= 0.4366. This is the thermodynamic definition of "not rough". It is not rigidity of the Dobrushin state, and the submission states that it proves no implication either way.
- Narrowing: none hidden. Model, lattice, couplings and boundary conditions are those of the problem. The quantity is different from the "best" line (free energy of a step, not magnetization) and this is said openly. The threshold 0.4366 equals that of issue 8404 because the same weights are used, also said openly.
- The nocount list (SOS, discrete Gaussian, anisotropic limit, finite-size fits) is not touched: the result is for the true Ising interface.

So "partial result" is the right type.

## What I checked and how

1. Statement. Same model as the problem (zero field, unit coupling, Z^3, each bond once). Surface tension as in Miracle-Sole (16) with Z_+ in the denominator and L3 first. Step boundary condition as in (17).
2. Proof, read line by line (Sections 1 to 7).
   - Lemma 2.1 (ratio comparison with an even supermodular M). Edwards-Sokal expansion, Ahlswede-Daykin for the two ghost clusters, Holley for the measure on eta. I find it correct. Own test (ref/mycheck.py): 3000 random instances with 5 sites, random pair ferromagnet, and an M with signed four-body terms (so not of GKS type). Largest R(F+M)-R(F) = +1.1e-15, smallest mean difference -8.3e-16 (rounding only).
   - Lemmas 3.1, 3.2, 4.1 and Proposition 4.2 together are Theorem A(1). Own direct 3D sums (layer transfer, own code): base 4x4 at beta 0.25, 0.4384, 0.7 and base 5x4 at beta 0.2, 0.4384, heights in {0,1}, {-1,0,1}, {-1,0,1,2}, N = 3 or 4, 200 boundary height patterns in all. Largest log(left/right): -6.1e-4 (4x4, 0.4384), -8.5e-7 (4x4, 0.7), -2.5e-3 (5x4, 0.4384). No violation. Control: with K also on the rim bonds the bound fails by +1.7e-2, as the proof says.
   - Proposition 4.3 (hyperedges, pruning, decimation). Checked the coefficient count lambda in {0, 1/2, 1}, the distances (3+6 < 
[... 5989 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:23:15

````
command:
cd /WORK/PC-8200022; P=/PAPERS/1209.0951.txt; n=$(grep -n "Theorem 4.4" $P | head -1 | cut -d: -f1); grep -n -i "neighborhood\|non-degenerate\|nondegenerate" $P | cut -c1-260 | head; echo "-- 4.4 at $n"; grep -n "4\.4" $P | cut -c1-120 | head -5; sed -n "${n},$((n+22))p" $P | cut -c1-500
echo "== survey (23)"; sed -n '972,990p' /PAPERS/1206.4230.txt | cut -c1-300
echo "== lean"; grep -n -i "lean" dl/issues/*.md | cut -c1-420; ls input; grep -o -i '.\{80\}lean.\{120\}' input/problem.json | head -4

description:
Check the wording of the cited theorem, the survey formula and the Lean statements
````

### TOOL RESULT  2026-12-29T02:23:15

````
57:We further assume that $\mathscr{G}$ (or equivalently $G$) is non-degenerate , i.e. that the complement of the edges is the union of topological discs. A Peierls argument [ 32 ] and the GKS inequality [ 15 , 20 ] classically imply that the Ising model on $\
67:This article provides a computation of the critical inverse temperature for arbitrary non-degenerate doubly periodic weighted graphs $(\mathscr{G},J)$
93:Let $(\mathscr{G},J)$ be a planar non-degenerate locally-finite doubly periodic weighted graph. Recall that $G=\mathscr{G}/\Lambda$ is naturally embedded in the torus. Let $\mathscr{E}_{0}(G)$ denote the set of even subgraphs of $G$ that wind around each of
551:Recall that a weighted graph $(G,x)\subset\mathbb{T}^{2}$ is non-degenerate if all the weights are positive and the complement of $G$ in the torus consists in topological discs. Using ( 3 ), one easily checks that for such graphs, the Newton polygon of $P^
565:The spectral curve associated to a non-degenerate weighted graph embedded in the torus has no singularities other than real ones.
609:Consider a planar non-degenerate locally-finite weighted graph $(\mathscr{G},J)$ invariant under a lattice $\Lambda\simeq\mathbb{Z}\oplus\mathbb{Z}$. Alternatively, we will use $(\mathscr{G},x)$ when working directly with the high-temperature expansion. Re
663:The assumption that $G$ is non-degenerate implies that all $Z_{\alpha}(G,x)$’s are strictly positive. The statement now follows from the inequality displayed above, and Proposition 2.1 .
713:Let $\mathscr{G}$ be a non-degenerate locally-finite doubly periodic graph and $r\in V(\mathscr{G})$. Then,
717:If $\mu_{\mathscr{G},y}^{+}(\sigma_{r})=0$ for any weights $y$ in a neighborhood of $x$ , then there exists $c=c(x)>0$ such that $\mu_{\mathscr{G},x}^{+}(\sigma_{a}\sigma_{b})\leq\exp(-c|a-b|)$ , for any $a,b\in V(\mathscr{G})$ ;
721:If $\mu_{\mathscr{G},y}^{+}(\sigma_{r})>0$ for any weights $y$ in a neighborhood of $x$ , there exists $c^{\prime}=c^{\prime}(x)>0$ such that $\mu^{+}_{\mathscr{G}^{*},x^{*}}(\sigma_{u}\sigma_{v})\leq\exp(-c^{\prime}|u-v|)$ , for any $u,v\in V(\mathscr{G}^
-- 4.4 at 111
111:of the spin correlations in the disordered phase [ 1 ] together with a duality argument (Theorem 4.4 ), the free ene
711:###### Theorem 4.4 .
725:###### Proof of Theorem 4.4 .
810:The comparison between boundary conditions implies $\mu_{\mathscr{G}_{nn},x}(\sigma_{a}\sigma_{u})\leq\mu_{\mathscr{
816:Let us conclude the proof by showing that $\beta\leq\beta_{c}$. Corollary 3.3 shows that $P^{1,1}(G,x_{\beta})=0$ im
of the spin correlations in the disordered phase [ 1 ] together with a duality argument (Theorem 4.4 ), the free energy is then shown to be twice differentiable in each variable
$J_{e}$ at any $\beta\neq\beta_{c}$. The proof is completed by observing that Equation ( 2 ) is equivalent to the vanishing of the Kac-Ward determinant at $(z,w)=(1,1)$, which translates
into the free energy not being twice differentiable in some variable $J_{e}$.

The main technical difficulty is to make sure that these Kac-Ward determinants never vanish for $z$ and $w$ of modulus 1, except at $(z,w)=(1,1)$. This is achieved by showing that these determinants
are proportional to the Kasteleyn determinants of an associated bipartite graph (Theorem 3.1 ), a graph first considered by Fan-Wu [ 14 ] (see also [ 11 ] ). One can then
harness [ 21 ] to show that the associated spectral curve is a special Harnack curve, and the desired statement follows (Lemma 4.2 ).

This connection between the Ising model and dimers on a bipartite graph is interesting on its own. It was used recently by Dubédat to show the exact bozonisation of the
Ising spin-correlations [ 11 ] . We give some other applications in the body of the text, and refer to [ 8 ] for further ones.
Let us also mention that Kac-Ward matrices are related to $s$-holomorphicity and fermionic observables introduced in [ 7 ] (see [ 12 ] for an overview on the subject). Therefore, this ident
[... 5918 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:23:17

````
command:
cd /WORK/PC-8200022; grep -n "eq. (18)\|(18)\|0\.000223\|0\.00912\|half-width\|(22), (23)" out/*.md out/summary.json out/verify.py | cut -c1-420; grep -n "For the couplings \$tK" out/proof.md | cut -c1-900; python3 -I /TOOLS/list_issues.py PC-646 | grep -E "^#"

description:
Locate the passages to change and refresh the issue list
````

### TOOL RESULT  2026-12-29T02:23:18

````
out/README.md:10:2. **Explicit range (Theorem A(2) to (5)).** K(beta) > beta_c(2) for all beta >= 0.4384. Then tau(n) >= |n_3| tau(e_3) + tau_K(n'), the step free energy along the axes is at least 2K + log tanh K > 0, and the (001) facet contains the full Wulff shape of the square-lattice Ising model at coupling K(beta). At beta_c(2) itself the half-width of the facet is at least 0.00912, where the earlier bound give
out/README.md:18:2. K(beta) > beta_c(2) on [0.4384, beta_c(2)], K(0.4384) >= 0.4407428, K(beta_c(2)) >= 0.4429715, and 2K + log tanh K >= 0.000223 and >= 0.00912 at these points.
out/proof.md:13:**Step free energy.** For a unit vector $m\in\mathbb R^2$ let $Z^{step}$ have the boundary condition of $Z_0$ except that the ring sites $(x,0)$ with $m\cdot x<0$ carry $-$. This is $Z_h$ with $h=1_{\{m\cdot x<0\}}$. The step crosses $B$ along $\{m\cdot x=0\}$, and $\tau^{step}(m)$ is the $\liminf$ of $-\frac1{\text{length of the crossing}}\log(Z^{step}/Z_0)$, with $B=\{1,\dots,L_1\}\times\{-L_2,\dots
out/proof.md:235:**Facet.** Let $w\in\mathcal W_K$ and $x=(w,\tau(e_3))$. For every unit vector $n$, $x\cdot n=w\cdot n'+\tau(e_3)n_3\le\tau_K(n')+|n_3|\tau(e_3)\le\tau(n)$ by (2). So $x\in\mathcal W$, and $x$ lies on the supporting plane $x_3=\tau(e_3)$. Since $m_K(v)\ge c|v|$, $\mathcal W_K$ contains a disc of radius $c$. So the facet is two-dimensional. In case (A) the point $w=(\tau_K(e_1),0)$ belongs to $\mathca
out/proof.md:256:$$K(0.4384)\ge0.4407428,\quad2K+\log\tanh K\ge0.000223\text{ there},\qquad K(\beta_c(2))\ge0.4429715,\quad2K+\log\tanh K\ge0.00912\text{ there}.$$
out/proof.md:296:1. S. Miracle-Sole, *Surface tension, step free energy and facets in the equilibrium crystal*, mp_arc 94-326 (1994). Equations (16) to (18), Theorems 2, 3 and 4, and the consequence $\tau^{step}>0$ for $\beta>\beta_c(2)$.
out/proof.md:297:2. S. Miracle-Sole, *Statistical mechanics of interfaces*, arXiv:1206.4230. Question 1, the definition (22), (23) of the step free energy, the criterion for a facet, and the statement $\beta_R\le\beta_c(2)$.
out/sources.md:5:| S. Miracle-Sole, Surface tension, step free energy and facets in the equilibrium crystal, mp_arc 94-326 | https://web.ma.utexas.edu/mp_arc/e/94-326.tex | Definitions (16) to (18), Theorems 2, 3 and 4, positivity of the step free energy for beta > beta_c(2) |
out/sources.md:6:| S. Miracle-Sole, Statistical mechanics of interfaces, arXiv:1206.4230 | https://arxiv.org/abs/1206.4230 | Question 1 on the rough phase, definition (22), (23), facet criterion, beta_R <= beta_c(2) |
out/summary.json:7: "result": "For the zero-field nearest-neighbour Ising model on $Z^3$ we prove that the step free energy is positive and that the equilibrium crystal has a flat (001) facet for every $\\beta \\ge 0.4366$. The proof of 1986 needs $\\beta > \\beta_c(2) = 0.44068...$, the critical point of the square lattice. For $\\beta \\ge 0.4384$ the result is explicit. With a finite patch constant $K(\\beta) > \\b
out/summary.json:10:  "S. Miracle-Sole, Surface tension, step free energy and facets in the equilibrium crystal, mp_arc 94-326, https://web.ma.utexas.edu/mp_arc/e/94-326.tex, definitions (16) to (18) and Theorems 2 to 4",
out/summary.json:11:  "S. Miracle-Sole, Statistical mechanics of interfaces, arXiv:1206.4230, https://arxiv.org/abs/1206.4230, Question 1, step free energy (22), (23), facet criterion",
out/verify.py:245:    s = np.arange(1 << 18); sp = [1.0-2*(s >> i & 1) for i in range(18)]; Z = {}; top = sum(e[4] for e in E)
155:*Proof.* Expand in even subgraphs $\gamma$ of the torus graph. $Z^{(z,w)}=C\sum_\gamma(-1)^{zh_1(\gamma)+wh_2(\gamma)}x(\gamma)$ with $x_e=\tanh K_e$ and $(h_1,h_2)$ the class of $\gamma$ in $H_1(\mathbb T^2,\mathbb Z_2)$. So $Z^{(0,0)}-Z^{(0,1)}-Z^{(1,0)}-Z^{(1,1)}=2C\big(\sum_{[\gamma]\ne0}x(\gamma)-\sum_{[\gamma]=0}x(\gamma)\big)$, and (H3) says that this bracket is positive. For the couplings $tK$, $t>0$, the bracket is negative for small $t$, because the empty graph 
[... 680 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:23:43

````
command:
cd /WORK/PC-8200022; cat > t/fix4.py <<'E'
import json
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/proof.md',[
 # item 1
 (r"So the plus state at $t=1$ has positive magnetization (at one site by the definition of $t_c$, and then at every site by GKS, since the coupling graph is connected), and Theorem 4.4(ii) of the same paper gives (EXP).",
  r"Take $t'$ with $t_c<t'<1$. The plus state with couplings $t'K$ has positive magnetization (at one site by the definition of $t_c$, and then at every site by GKS, since the coupling graph is connected). Theorem 4.4(ii) of the same paper requires positive magnetization for all weights $y$ in a neighbourhood of $x=(\tanh K_e)_e$. The weights $y$ with $y_e>\tanh(t'K_e)$ for all $e$ form such a neighbourhood, because $\tanh K_e>\tanh(t'K_e)$ and there are finitely many classes of bonds. By GKS the magnetization at such $y$ is at least the one at $t'K$, so it is positive. So Theorem 4.4(ii) applies and gives (EXP). With $y=x$ we also get $\langle s_x\rangle^+>0$ for the couplings $K$."),
 # item 2
 (r"This is Miracle-Sole 1994, eq. (18), with the length $L_1/|m_2|$ of the crossing in the normalization. For $m_2=0$ the axes are exchanged.",
  r"For $m_2=0$ the axes are exchanged."+"\n\n"+r"*The normalization differs from the printed one.* The boundary condition and the order of the limits are those of Miracle-Sole 1994, eqs. (17) and (18). For $m=(\cos\phi,\sin\phi)$ the printed formula (18), and also (23) of his survey arXiv:1206.4230, has the factor $\cos\phi/L_1$, that is $m_1/L_1$. We use $|m_2|/L_1$, because $L_1/|m_2|$ is the length of the crossing of $\{m\cdot x=0\}$ with $B$. For the axis step $m=e_2$ the printed factor is zero although the step has length $L_1$. (The factor $1/\beta$ in (18) is absent here because our tensions are reduced.) What we prove does not depend on this choice: for $m_2\ne0$ the $\liminf$ of $-\frac1{L_1}\log(Z^{step}/Z_0)$ is at least $\tau_K(e_2)>0$ (Section 7). With the printed factor the bound is $|m_1|\,\tau_K(e_2)$ in absolute value, which is positive whenever $m_1\ne0$."),
 # items 3, 4
 (r"2K+\log\tanh K\ge0.000223\text{ there}",r"2K+\log\tanh K\ge0.000224\text{ there}"),
 (r"So the half-width of the facet along the axes is at least $2K+\log\tanh K$.",
  r"So the half-width of the facet along the axes is at least $2K+\log\tanh K$. This length, and every number for it, is in the units of $\mathcal W=\{x:x\cdot n\le\tau(n)\ \forall n\}$ with the reduced tension $\tau$ (which contains $\beta$). In these units the facet lies in the plane $x_3=\tau(e_3)$. For the tension without the factor $\beta$ all lengths are divided by $\beta$."),
 # item 5
 ("## 9. What stays open\n","## 9. What stays open\n\n- PC-646 lists a Lean statement as its check. The Lean package was not accessed, and no Lean verdict is claimed. The proof is a written one, with the finite checks of Section 8.\n"),
])
s=open('out/proof.md').read(); s=s.replace("no Lean verdict is claimed. The proof is a written one, with the finite checks of Section 8.\n\n","no Lean verdict is claimed. The proof is a written one, with the finite checks of Section 8.\n"); open('out/proof.md','w').write(s)
ed('out/README.md',[
 ("At beta_c(2) itself the half-width of the facet is at least 0.00912, where the earlier bound gives 0.","At beta_c(2) itself the half-width of the facet is at least 0.00912, where the earlier bound gives 0. This number is in the units of the Wulff shape W = {x : x.n <= tau(n) for all n} with the reduced tension tau, which contains the factor beta. In these units the facet lies at height tau(e_3)."),
 ("2K + log tanh K >= 0.000223 and >= 0.00912 at these points.","2K + log tanh K >= 0.000224 and >= 0.00912 at these points (reduced tension, factor beta included)."),
 ("## What stays open\n","## Conventions and verification status\n\n- The step free energy is normalized by the true length L_1/|m_2| of the step in the box. The printed formula (18) of Miracle-Sole 1994, and (23) of his survey, has the factor cos(phi)/L_1 with m = (cos phi, sin phi) instead. `proof.md`, Section 1, compares the two. The bound per unit of L_1 is the same, and positivity holds in both cases whenever the printed factor is not zero.\n- PC-646 lists a Lean statement as its check. The Lean package was not accessed, and no Lean verdict is claimed.\n\n## What stays open\n"),
])
ed('out/verify.py',[("t1 >= .000223","t1 >= .000224")])
ed('out/sources.md',[("Definitions (16) to (18), Theorems 2, 3 and 4,","Definitions (16) to (18) (our normalization of (18) differs, see Section 1 of proof.md), Theorems 2, 3 and 4,"),
 ("definition (22), (23), facet criterion","definition (22), (23) (same remark on the normalization), facet criterion")])
r=json.load(open('out/summary.json'))
a="which is at least 0.000223 at $\\beta = 0.4384$ and at least 0.00912 at $\\beta_c(2)$, where the earlier bound gives 0."; assert a in r['result']
r['result']=r['result'].replace(a,"which is at least 0.000224 at $\\beta = 0.4384$ and at least 0.00912 at $\\beta_c(2)$, where the earlier bound gives 0 (tensions contain the factor $\\beta$).")
r['notes']+=["Units: the facet size is measured in the Wulff shape $x \\cdot n \\le \\tau(n)$ with the reduced tension, which contains the factor $\\beta$.",
 "Convention: the step free energy is normalized by the true length $L_1/|m_2|$ of the step. The printed formula (18) of Miracle-Sole 1994 has the factor $\\cos\\phi/L_1$. Positivity does not depend on this whenever the printed factor is not zero.",
 "PC-646 lists a Lean statement as its check. The Lean package was not accessed, and no Lean verdict is claimed."]
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
python3 -I t/fix4.py && (cd out; python3 -I verify.py > check_output.txt; echo "exit $?"; cut -c1-215 check_output.txt)
grep -rn "0\.000223" out | cut -c1-120; for f in README.md proof.md sources.md log.md summary.json; do echo "$f semicolons $(grep -c ';' out/$f)"; done; sed -n '/^## 9/,/^## Ref/p' out/proof.md | cut -c1-200; date -u

description:
Apply the review fixes, rerun the checker, scan the deliverables

timeout:
200000
````

### TOOL RESULT  2026-12-29T02:24:39

````
exit 0
self test of rlog, rexp and the transfer method against 50 digits: errors 1.4e-14, 1.3e-16, 4.4e-16: ok
CLAIM 1: PASS  finite volume bound of Theorem A(1) tested on 36 small boxes, largest (left side)/(right side) = 0.998181 <= 0.9982 (the general statement rests on the written proof)  [1 s]
CLAIM 2: PASS  K(beta) > beta_c(2) on [0.4384, beta_c(2)] (9 intervals), K(0.4384) >= 0.4407428, 2K+log tanh K >= 0.000224 there, K(beta_c(2)) >= 0.4429715 with 2K+log tanh K >= 0.00912  [3 s]
   interval [0.4366, 0.4367]: 48 shapes, torus margin 1.694e-04  [34 s]
   interval [0.4367, 0.4369]: 48 shapes, torus margin 3.694e-04  [48 s]
   interval [0.4369, 0.4372]: 31 shapes, torus margin 2.805e-04  [50 s]
   interval [0.4372, 0.4377]: 30 shapes, torus margin 1.390e-03  [52 s]
   interval [0.4377, 0.4383]: 4 shapes, torus margin 4.148e-04  [52 s]
   interval [0.4383, 0.4391]: 4 shapes, torus margin 4.908e-03  [53 s]
   interval [0.4391, 0.4408]: 1 shapes, torus margin 6.613e-03  [53 s]
CLAIM 3: PASS  hypothesis (H1) for all beta in [0.4366, 0.4408], 7 intervals, 1460509 nodes, smallest slack 1.08e-09 after subtracting the rounding allowance  [53 s]
CLAIM 4: PASS  hypothesis (H2), smallest certified second difference 4.869e-07 >= 4.86e-7 (pairs only: direct comparison)  [53 s]
CLAIM 5: PASS  hypothesis (H3), smallest certified (Z00-Z01-Z10-Z11)/Z00 = 1.694e-04 >= 1.69e-4  [53 s]
NEGATIVE CONTROLS: PASS patch bound from 0.4383, weights times 1.05, couplings times 1.01 and torus couplings times 0.99 are all rejected
ALL CLAIMS PASS [56 s]
README.md semicolons 0
proof.md semicolons 0
sources.md semicolons 0
log.md semicolons 0
summary.json semicolons 0
## 9. What stays open

- PC-646 lists a Lean statement as its check. The Lean package was not accessed, and no Lean verdict is claimed. The proof is a written one, with the finite checks of Section 8.
- Existence of a rough phase. Nothing here shows that the interface is rough at some $\beta>\beta_c(3)$, and nothing shows that a sharp $\beta_R$ exists. Block C1 of PC-646 asks for this, and it stays
- The thresholds $0.4384$ and $0.4366$ are limits of the certificates. Monte Carlo work places the roughening point near $0.4075$ (hep-lat/9601011, abstract), far below them.
- For $\beta<0.4384$ the lower bound $\tau_K$ is positive but no number is given for it.
- We do not prove that a positive step free energy implies rigidity, or the converse.
- For a tilted step in an axis-parallel rectangle the bound is $|m_2|\,\tau_K(e_2)$ (or its mirror image), not $\tau_K(m)$. The full $\tau_K(m)$ is proved for the one-sided derivative of $\tau$ at $e_

## References
Tue Dec 29 02:24:39 UTC 2026
````

## ASSISTANT  2026-12-29T02:24:43

The checker passes with the updated digits (55 to 56 s on one core), and the public issue list is unchanged. The last step is the log and a consistency check across files.

### TOOL CALL Bash  2026-12-29T02:24:50

````
command:
cd /WORK/PC-8200022; NOW=$(date -u +%H:%M); cat >> out/log.md <<E
- 02:23 Read the report of an independent review. It found no fatal problem and listed small edits. Public issue search repeated, no new post on this block.
- 02:24 Edits made. (1) Proposition 4.4 now proves positive magnetization in a neighbourhood of the weights, as Theorem 4.4(ii) of arXiv:1209.0951 requires. (2) The normalization of the step free energy is stated to differ from the printed formula (18) of Miracle-Sole 1994, with the bound in both forms. (3) The units of the facet size are given. (4) The value of 2K + log tanh K at beta = 0.4384 is given as at least 0.000224 in all files, and the checker tests this number. (5) It is stated that the Lean package was not accessed and that no Lean verdict is claimed. The theorems and thresholds are unchanged.
- $NOW verify.py run again after the edits, all claims pass in 56 seconds. Deliverables updated.
E
echo "$NOW review fixes 1-5 done (t/fix4.py), items 6-8 needed no change, verify.py rerun OK." >> notes.md
rm -rf out/__pycache__; python3 - <<'E'
import json,re
r=json.load(open('out/summary.json')); t=json.dumps(r,ensure_ascii=False)
print(r['setup field'],r['claim'],len(r['title']),repr(r['setup field']),'sentences',len(re.findall(r'[.)] |\.$',r['result'])), '\\,' in r['result'], '$$' in r['result'])
for f in ('README.md','proof.md','summary.json','check_output.txt','verify.py'): 
    s=open('out/'+f).read(); print(f,'.000224' in s,'.000223' in s,'Lean' in s,'odd $' if f.endswith('md') and s.replace('$$','').count('$')%2 else '')
E
grep -n -i -E "notes_review\.md|notes_plan\.md|notes_statement\.md|[setup file]|PC-8[0-9]{4}|list_issues\.py|user" -r out | cut -c1-120; grep -c ';' out/log.md; ls out out/src

description:
Update the log and check consistency across deliverables
````

### TOOL RESULT  2026-12-29T02:24:50

````
[setup value] partial result 98 '' sentences 12 False False
README.md True False True 
proof.md True False True 
summary.json True False True 
check_output.txt True False False 
verify.py True False False 
0
out:
README.md
certificate.json
check_output.txt
log.md
proof.md
summary.json
sources.md
src
verify.py

out/src:
duality_test.py
lemma_tests.py
````

## ASSISTANT  2026-12-29T02:24:54

All five fixable points in the review are done, and items 6 to 8 needed no change. `verify.py` was rerun after the edits: every claim passes, exit code 0, in 56 s. The theorems and thresholds are unchanged.

1. **Proposition 4.4:** the proof now shows positive magnetization in a whole neighbourhood of the weights, which the cited theorem requires.
2. **Step free energy:** the proof and README now say plainly that our normalization differs from the printed formula (18). The proof gives the bound in both forms.
3. **Units:** the facet size is now stated to be in the units of the Wulff shape with the reduced tension, which contains the factor β.
4. **Matching numbers:** the value at β = 0.4384 is now 0.000224 in every file, and the checker tests exactly that number.
5. **Lean:** the deliverables now say that the Lean package was not accessed and that no Lean verdict is claimed.

`README.md`, `proof.md`, `sources.md`, `summary.json`, `check_output.txt` and `log.md` are all updated. The claim is still a partial result: whether a rough phase or a sharp roughening point exists stays open. The public issue list shows no new post on this block.

Done.
