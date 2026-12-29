# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-4354. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-29T01:14:49 to 2026-12-29T07:30:01.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_plan_review.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

Numbers from PC-8300000 on are working numbers for single blocks of a collection. They have no public number of their own.

## USER  2026-12-29T01:14:49

[Instruction text removed. It starts the work on PC-4354 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-29T01:14:52

````
command:
cd /WORK/PC-8300011; ls -la . input out 2>/dev/null; wc *.md input/*; date -u; cat notes_plan.md | head -150; cat [agent-state path redacted] 2>/dev/null | head
````

### TOOL RESULT  2026-12-29T01:14:52

````
.:
total 136
drwxrwxr-x    6 user user  4096 Dec 29 01:14 .
drwxrwxr-x 1283 user user 57344 Dec 29 01:14 ..
-rw-rw-r--    1 user user 12239 Dec 29 01:14 notes_plan_review.md
-rw-rw-r--    1 user user  6227 Dec 29 01:14 notes_statement.md
drwxrwxr-x    2 user user  4096 Dec 29 01:14 dl
drwxrwxr-x    2 user user  4096 Dec 29 01:14 input
drwxrwxr-x    2 user user  4096 Dec 29 01:14 out
-rw-rw-r--    1 user user  8876 Dec 29 01:14 notes_plan.md
-rw-rw-r--    1 user user  3066 Dec 29 01:14 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 29 01:14 probe

input:
total 36
drwxrwxr-x 2 user user  4096 Dec 29 01:14 .
drwxrwxr-x 6 user user  4096 Dec 29 01:14 ..
-rw-rw-r-- 1 user user     2 Dec 29 01:14 accepted_results.json
-rw-rw-r-- 1 user user  1303 Dec 29 01:14 problem.json
-rw-rw-r-- 1 user user  1176 Dec 29 01:14 related_index.md
-rw-rw-r-- 1 user user 12748 Dec 29 01:14 related_issues.json

out:
total 8
drwxrwxr-x 2 user user 4096 Dec 29 01:14 .
drwxrwxr-x 6 user user 4096 Dec 29 01:14 ..
   83  2112 12239 notes_plan_review.md
   49  1029  6227 notes_statement.md
   76  1502  8876 notes_plan.md
   28   480  3066 notes_literature.md
    0     1     2 input/accepted_results.json
   11   164  1303 input/problem.json
    4   151  1176 input/related_index.md
   12  1432 12748 input/related_issues.json
  420  9272 60193 total
Tue Dec 29 01:14:52 UTC 2026
[setup line removed]

> **What this session has to deliver.** The problem is one block of a large collection. The block as a whole is too big for one session, and accepted results on it are partial results.
> So for this session "the whole question" in the instructions means the MAIN TARGET below, complete and as stated. The right claim is "partial result" (or "improvement of the published
> record" for a certified number the block asks for), with the open rest of the block named plainly. If the main target is established, the verdict is [setup value]. If only the fallback is reached,
> say so and give [setup value] only when it is strictly new and more than a sharper constant. An independent review of this plan is in `notes_plan_review.md`: read it first, follow its advice for the session,
> and answer its most serious objection in the deliverables.
> For the public issue search use the parent number PC-4354 and look for H10 in the titles. Several people post on this collection every day.

These odds assume 24 cores for about 4.3 hours of sampling. On 8 cores the same run takes about 12.6 hours, and then one session cannot settle it. The program is ready, so the run can start in the first minutes.

## Main target
Periodic 16x16 Hubbard lattice, t=1, t'=0, U=8, 112+112 electrons, N=256. psi is the public state proj16x16-t0-nv4 (SHA-256 b3f30b14...), evaluated with its own activation function (tanh form of GELU). Eref = -0.760115*256, h = H-Eref, e(x) = (h psi)(x)/psi(x), f(e) = e/sqrt(1+(e/8)^2).

**State:** phi = (1 - 0.03 f(e)) psi, one fixed wave function, same signs as psi.
**Claim:** E(phi)/256 + 3 sigma < -0.7603, from the 1266 public chains 6926..8191 that #9755 did not use, with my own evaluator, everything frozen before the run (state, chains, draw schedule K, coefficients, seed).
- Primary estimator: only the published mean energy -0.7601152(107) enters from outside. Its variance is finite by a proved bound (L3 in the brief).
- Second estimator: the published variance enters too. Stronger goal for it: E + 3 sigma < -0.7604, below the present best value -0.76034.
- From the same samples, no pass or fail attached: the linear state at a=-0.03 and at a=-0.04 (the state of 
[... 6522 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:14:53

````
command:
cd /WORK/PC-8300011; head -c 9000 notes_statement.md; echo; echo ------; head -c 7000 notes_literature.md; python3 -I /TOOLS/list_issues.py PC-8300011 | head -40
````

### TOOL RESULT  2026-12-29T01:14:53

````
# Brief for the worker (block H10)

## Definitions
- Periodic 16x16, t=1, t'=0, U=8, 112+112 electrons, N=256. H = -sum c^+c + U sum n n. Basis order: all up (site i*16+j), then all down. Hop sign = (-1)^(same-spin electrons between the two sites).
- psi = `proj16x16-t0-nv4.eqx`, SHA-256 b3f30b14f474b9ef3f20b30ab2d3e43631c8b3744048ea3ccb01de1980e2a73c. Eref = -0.760115*256 = -194.58944. h = H - Eref.
- e(x) = (h psi)(x)/psi(x). w_xy = h_xy psi(y)/psi(x) for y != x. Z(x) = sum_y |w_xy|. V = U*(double occupancies).
- f_c(e) = e/sqrt(1+(e/c)^2), so |f_c| < c. State: phi = (1 + a f_c(e)) psi, with |a|c < 1 (no sign change against psi).
- MAIN: c = 8, a = -0.03. The linear state (c = infinity) with a = -0.04 is #9755 (up to the activation, see below).

## Network conventions (checked)
- Leaves of the .eqx file: number, embedding (153,4), then per block w1,b1,w2,b2 (last block has no b2), head w,b. Embedding index = up + 2*down (not 2*up+down as in the contraction code).
- Block: x -> x + conv2(g(conv1(g(x/rms)))), rms^2 = mean(x^2)+1e-5 over all channels and sites. Convolution is a cross-correlation with circular padding. Output divided by sqrt(25), then the 1x1 head gives the upper triangle (row order) of Z_s.
- **g = jax.nn.gelu(x) with default approximate=True, that is x/2 (1+tanh(sqrt(2/pi)(x+0.044715x^3)))**. `state.py`, `_padded_block`.
- Modes per site: up(4), left(4), phys(2: up spin, down spin), down(4), right(4). Bonds M[p,q]=+1 with p in "up" of (i,j), q in "down" of (i,j+1), and p in "right" of (i,j), q in "left" of (i+1,j). Site-major order. Amplitude = Pf, times the reorder sign (up block, down block).
- Projection: sum over flip axis 0, flip axis 1, spin exchange (8 images), each with the fermionic permutation sign.

## Lemmas (proved here)
**L1 (energy).** H real symmetric, p = psi^2/|psi|^2, f any real function of x. Then
E(phi) - Eref = E_p[A]/E_p[B], A = e + 2a f e + a^2 f(x) (h f psi)(x)/psi(x), B = (1+a f)^2.
Proof: <phi|h|phi> = <psi|h|psi> + 2a <f psi|h psi> + a^2 <f psi|h|f psi>. The cross terms are equal because h is symmetric. Divide by |psi|^2 and write each as a sum over x with weight psi(x)^2.
The last factor is (V-Eref) f(x) + sum_y w_xy f(y). Draw y with probability |w_xy|/Z and use (V-Eref) f(x) + Z sign(w_xy) f(y), averaged over K draws. This is unbiased for given x. K may depend on x only.
**L2 (zero mean).** For every function F, E_p[sum_y w_xy (F(x)-F(y))] = 0. Proof: p(x) w_xy = h_xy psi(x)psi(y)/|psi|^2 is symmetric in x and y, the bracket is antisymmetric. So Z sign(w)(F(x)-F(y)) for the drawn y is a control variate with known mean 0.
**L3 (finite variance).** With |f| <= c and one drawn neighbour, A^2 <= 3[(1+2|a|c)^2 e^2 + a^4c^4 (V-Eref)^2 + a^4c^4 Z^2], and E_p[Z^2] <= (4*224)^2. So E_p[A^2] is bounded by a number that does not depend on how small psi is anywhere, given the variance of psi. The same holds for the L2 controls with bounded F.
Proof: |A| is at most (1+2|a|c)|e| + a^2 c (|V-Eref| c + Z c), then (u+v+w)^2 <= 3(u^2+v^2+w^2). E_p[Z^2] = | |T| |psi| |^2/|psi|^2 with |T| the matrix of absolute hoppings. It is symmetric with row sums at most 4*224, so its norm is at most that.
For the linear state E_p[e^4] enters, and it grows like 1/psi(x0)^2 when one amplitude psi(x0) goes to 0.
Checks: `scripts/ed.py` (2x3 cluster). L1 to 2e-15, L2 to 3e-17. Second moment as eps goes 1e-2 to 1e-5: linear 22 to 1.1e7, bounded 2.757 to 2.793, bound 11.8.

## Estimator (freeze before the run)
r = mean(A - b1(e-m1) - b3 D1 - b4 D2)/mean(B), m1 = -0.0000002*256 (published mean energy), D1, D2 = L2 controls with F = f_4 and f_4^2.
Coefficients from the archive of #9755 (c=8, a=-0.03, K<=20): b1=1.02784, b3=6.05616e-5, b4=-9.42906e-5.
Second estimator adds -b2(e^2-m2), m2 = 0.012872*256: b1=1.00779, b2=-2.78086e-2, b3=1.39306e-5, b4=-2.67959e-4.
Outside errors in sigma: |b1|*1.07e-5 and |b2|*2.44e-4 per site (2.8e-2*2.44e-4 = 6.8e-6). Note that e^2 itself has no finite-variance guarantee, so L3 covers t
[... 5327 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:14:57

````
command:
cd /WORK/PC-8300011; cat notes_plan_review.md; ls -laR probe dl | head -80; cat setup_record.json input/problem.json input/related_index.md; nproc; uptime; free -g | head -2; ls /TOOLS/python3
````

### TOOL RESULT  2026-12-29T01:14:57

````
[setup line removed]

## Most serious objection

The headline is not an independent sampling run. It is the published base energy plus a measured gain, on the authors' own equilibrated chains.

1. **The level is inherited.** With b1 = 1.028 the primary estimator is, to 3 percent, m1 + mean(A - e). The published mean -0.7601152(107) fixes the level. The only outside-free number (the raw value) has SE about 0.0085/sqrt(1266) = 2.4e-4 per site (spread taken from the RAW error of #9755), so E + 3 sigma is near -0.7600 and it cannot confirm anything. The block page says that #9755 was "recomputed from the archived samples" and that "a second, independent sampling run is still missing". A strict checker can say that the plan is again a re-evaluation of archived samples (file `proj16x16-t0-nv4_spins.npz` of the authors) with one more evaluator, and leave the open item unticked.

2. **m1 and m2 belong to a different function.** arXiv:2611.26604 App. D.2 says that all reported energies are measured with FP32 CNN products and FP32 contraction, 64 batches of 8192 configurations, and that a configuration which exceeds the delay capacity gets zero amplitude. The plan evaluates the network in double precision (its three evaluators already differ by 2 to 5e-5 in log amplitude). The plan tested erf against tanh only, and only to +-1.9e-5 per site. FP32 against FP64 is not tested at all. The paper itself warns (App. E) that numerical errors "partly cancel in the mean energy while contributing strongly to its variance".

3. **The second estimator, which carries the "new lowest value", looks biased low by the size of its own margin.** #9755 reports var/N = 0.011772 (2304 chains) and 0.011686 (4608 chains) in double precision. Both splits agree to 0.7 percent and both lie 0.0011 to 0.0012 below the published FP32 value 0.012872(244) that the plan uses as m2. The correction -b2 (mean e^2 - m2) then shifts the result by 2.78e-2 * 0.001186 = -3.3e-5 per site (my arithmetic). The forecast gap between second and primary estimator is -3.8e-5 (-0.760546 against -0.760508). The margin of the stronger goal is 3.0e-5 (-0.760430 against -0.7604). So the "below -0.7604" result is produced almost entirely by a published variance that probably contains FP32 noise. A relative amplitude noise of 1.9e-3 explains the whole variance gap (my estimate: extra variance = eps^2 (sum_y w_xy)^2 with sum_y w_xy near -287). The same noise moves the mean by only about +4e-6 per site, in the safe direction. The alternative reading (missing tail events in 6912 samples) cannot be excluded, but the plan cannot tell the two apart, and the quoted outside error 7e-6 rests on an error bar of an infinite-variance quantity.

Result: the claim at -0.7603 probably survives (even with a 3.3e-5 systematic added, the second estimator gives -0.76039). The claim at -0.7604 should be dropped or downgraded to a remark.

## Check of the statement (what I recomputed)

Own code in `chk/ed.py` and `chk/cov.py`. No script of the test was available or read.

- **L1, L2, L3 are true.** Periodic 3x2 Hubbard cluster, 2+2 electrons, U = 8, dimension 225, random perturbed ground state. L1 (exact energy of phi against E_p[A]/E_p[B]): difference 3e-17. Single-draw neighbour estimator against the full sum: 3e-17. L2 with F = f_4 and f_4^2: -1.8e-16 and 3.5e-16. E_p[Z^2] = 61.2, below the row-sum bound 144. When one amplitude goes from 1e-2 to 1e-6, the second moment of the bounded estimator stays at 6.827 to 6.833 (L3 bound 47.4), and the linear one grows from 4.5e3 to 2.4e5 (like 1/psi^2). This agrees with the brief.
- **L3 is correct but weak.** On 16x16 the bound is dominated by a^4 c^4 E[Z^2] <= 0.0576^2 * 896^2 = 2663, against 7 from the e^2 term. Near a node Z grows like 1/|psi| with a prefactor far larger than that of e (the signed hopping sum cancels, the absolute sum does not). The estimator therefore has the same tail index as e (density |A|^-4), with a la
[... 12456 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:14:57

````
command:
cd /WORK/PC-8300011; python3 -I /TOOLS/list_issues.py PC-4354 | grep -n -i -E "H10|issue|16x16" | head -30
````

### TOOL RESULT  2026-12-29T01:14:59

````
58:  [PC-4354] Solution (H10): Linear Lanczos-1 NN-GPEPS (nv4, alpha=-0.04), E/N=-0.7607196(1250), E+3sigma=-0.7603447 < -0.7603 on 16x16
59:  Result: On the periodic $16 \times 16$ square-lattice Hubbard model ($t = 1$, $t' = 0$, $U = 8$, $N_\uparrow = N_\downarrow = 112$, $N_e = 224$): 1. **Explicit fixed variational state:** $$ |\phi\rangle = \big(I + \alpha\,(H - E_{\mathrm{ref}})\big)|\psi_{\mathrm{nv4}}\rangle, \qquad \alpha = -\frac{1}{25} = -0.04, \qquad E_{\mathrm{ref}} = -0.760115 \times 256 = -194.58944, $$ where $|\psi_{\mathrm{nv4}}\rangle$ is `proj16x16-t0-nv4` (SHA-256 `b3f30b14f474b9ef3f20b30ab2d3e43631c8b3744048ea3ccb01de1980e2a73c`, 24 ResConv blocks, 153 channels, `Flip(0) @ Flip(1) @ SpinInverse()` $+1$ symmetry sector). 
70:  [PC-4354] Partial result: H2, Exact normal-state ceilings, mixing barrier, certified 2x4 Anderson brackets, and equal-effort 16x16 VMC ladder
177:44 issue(s) name PC-4354
````

## ASSISTANT  2026-12-29T01:15:02

The evaluator header (`ev.hpp`) and the `runs/` data named in the plan aren't in `probe/`. I'll check the cores and look for those files.

### TOOL CALL Bash  2026-12-29T01:15:04

````
command:
cd /WORK; env | grep -i OMP; nproc --all; taskset -cp $$; grep -m1 "model name" /proc/cpuinfo; grep -m1 -o avx512f /proc/cpuinfo; ls; ls | wc -l; find . -name "ev.hpp" -not -path "*/node_modules/*" 2>/dev/null | head; find . \( -name "nv4.w" -o -name "nv4.s" -o -name "*16x16-t0-nv4*" -o -name prod_nv4.txt \) 2>/dev/null | head -20; ls -d * ; ps -eo pid,pcpu,etime,comm --sort=-pcpu | head -15
````

### TOOL RESULT  2026-12-29T01:15:06

````
CONDA_PROMPT_MODIFIER=(base) 
[setup line removed]
OMP_NUM_THREADS=1
GIT_TERMINAL_PROMPT=0
192
pid 2836189's current affinity list: 0-191
model name	: AMD EPYC 9684X 96-Core Processor
avx512f
[listing of the working folder removed]
1280
./earlier_test/scripts/ev.hpp
./earlier_test/runs/nv4.w
./earlier_test/runs/prod_nv4.txt
./earlier_test/runs/nv4.s
./earlier_test/dl/tar2/weights/proj16x16-t0-nv4.eqx
./earlier_test/dl/tar2/weights/proj16x16-t0-nv4_spins.npz
./earlier_test/dl/tar1/data/measurements/proj16x16-t0-nv4
./earlier_test/dl/tar1/data/weights/unproj16x16-t0-nv4.eqx
./earlier_test/dl/tar1/data/weights/proj16x16-t0-nv4.eqx
./earlier_test/dl/tar1/data/weights/proj16x16-t0-nv4_spins.npz
./earlier_test/dl/tar1/data/weights/unproj16x16-t0-nv4_spins.npz
/WORK/PC-8300011
    PID %CPU     ELAPSED COMMAND
2836129  120       00:04 c01
2836131  120       00:04 c00
2836133  120       00:04 c20
2834263  100       01:06 c00h
1975337 99.8  3-07:34:11 python3
2835654  4.6       00:12 claude
2835423  4.3       00:14 claude
2835525  4.3       00:13 claude
2835383  4.2       00:14 claude
2835586  4.0       00:12 claude
2835302  3.9       00:15 claude
2835326  3.6       00:15 claude
2835185  3.5       00:16 claude
2835204  3.5       00:16 claude
Shell cwd was reset to /WORK/PC-8300011
````

### TOOL CALL Bash  2026-12-29T01:15:09

````
command:
cd /WORK/_blocks_r2_16; ls -la . scripts runs | head -90; wc -l scripts/*; ls dl dl/* | head -40; cat scripts/prod.cpp
````

### TOOL RESULT  2026-12-29T01:15:09

````
.:
total 192
drwxrwxr-x    5 user user  4096 Dec 29 00:58 .
drwxrwxr-x 1283 user user 57344 Dec 29 01:14 ..
-rw-rw-r--    1 user user 53386 Dec 29 00:23 blocks.json
-rw-rw-r--    1 user user  6227 Dec 29 00:58 notes_statement.md
drwxrwxr-x    6 user user  4096 Dec 29 00:26 dl
-rw-rw-r--    1 user user  6303 Dec 29 00:23 graded.json
-rw-rw-r--    1 user user  7813 Dec 29 00:58 notes_plan.md
-rw-rw-r--    1 user user  2930 Dec 29 00:58 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 29 00:45 runs
drwxrwxr-x    2 user user  4096 Dec 29 00:45 scripts
-rw-rw-r--    1 user user 11003 Dec 29 00:23 target.json

runs:
total 58500
drwxrwxr-x 2 user user     4096 Dec 29 00:45 .
drwxrwxr-x 5 user user     4096 Dec 29 00:58 ..
-rw-rw-r-- 1 user user   331904 Dec 29 00:32 arch.npy
-rw-rw-r-- 1 user user      876 Dec 29 00:32 el_tanh0.txt
-rw-rw-r-- 1 user user   345076 Dec 29 00:30 nv3.p
-rw-rw-r-- 1 user user  4194304 Dec 29 00:30 nv3.s
-rw-rw-r-- 1 user user  9586316 Dec 29 00:30 nv3.w
-rw-rw-r-- 1 user user   554996 Dec 29 00:30 nv4.p
-rw-rw-r-- 1 user user  4194304 Dec 29 00:30 nv4.s
-rw-rw-r-- 1 user user 40576836 Dec 29 00:30 nv4.w
-rw-rw-r-- 1 user user        0 Dec 29 00:34 pilot.log
-rw-rw-r-- 1 user user     4180 Dec 29 00:43 pilot.txt
-rw-rw-r-- 1 user user     1823 Dec 29 00:44 prod_nv3.txt
-rw-rw-r-- 1 user user       84 Dec 29 00:58 prod_nv4.log
-rw-rw-r-- 1 user user     8825 Dec 29 00:58 prod_nv4.txt
-rw-rw-r-- 1 user user    29243 Dec 29 00:31 rat_erf.txt
-rw-rw-r-- 1 user user    29243 Dec 29 00:31 rat_tanh.txt

scripts:
total 444
drwxrwxr-x 2 user user  4096 Dec 29 00:45 .
drwxrwxr-x 5 user user  4096 Dec 29 00:58 ..
-rw-rw-r-- 1 user user  1334 Dec 29 00:45 an.py
-rw-rw-r-- 1 user user  1839 Dec 29 00:32 arch.py
-rw-rw-r-- 1 user user  2883 Dec 29 00:33 arch2.py
-rw-rw-r-- 1 user user  2133 Dec 29 00:33 arch3.py
-rw-rw-r-- 1 user user  1771 Dec 29 00:35 design.py
-rw-rw-r-- 1 user user  2073 Dec 29 00:35 design2.py
-rw-rw-r-- 1 user user  2096 Dec 29 00:36 design3.py
-rw-rw-r-- 1 user user  1154 Dec 29 00:38 design4.py
-rw-rw-r-- 1 user user  1854 Dec 29 00:38 design4_run.py
-rw-rw-r-- 1 user user  3224 Dec 29 00:39 ed.py
-rw-rw-r-- 1 user user 13420 Dec 29 00:34 ev.hpp
-rw-rw-r-- 1 user user  1731 Dec 29 00:37 hast.py
-rwxrwxr-x 1 user user 91736 Dec 29 00:30 meas
-rw-rw-r-- 1 user user  2339 Dec 29 00:30 meas.cpp
-rw-rw-r-- 1 user user  1846 Dec 29 00:37 pa.py
-rwxrwxr-x 1 user user 79728 Dec 29 00:34 pilot
-rw-rw-r-- 1 user user  2594 Dec 29 00:34 pilot.cpp
-rw-rw-r-- 1 user user  3019 Dec 29 00:30 prep.py
-rwxrwxr-x 1 user user 79952 Dec 29 00:38 prod
-rw-rw-r-- 1 user user  2800 Dec 29 00:38 prod.cpp
-rwxrwxr-x 1 user user 91360 Dec 29 00:34 test1
-rw-rw-r-- 1 user user  1584 Dec 29 00:30 test1.cpp
    15 scripts/an.py
    25 scripts/arch.py
    37 scripts/arch2.py
    30 scripts/arch3.py
    30 scripts/design.py
    32 scripts/design2.py
    31 scripts/design3.py
    17 scripts/design4.py
    26 scripts/design4_run.py
    34 scripts/ed.py
   125 scripts/ev.hpp
    21 scripts/hast.py
   119 scripts/meas
    23 scripts/meas.cpp
    20 scripts/pa.py
   113 scripts/pilot
    23 scripts/pilot.cpp
    62 scripts/prep.py
   112 scripts/prod
    26 scripts/prod.cpp
   152 scripts/test1
    10 scripts/test1.cpp
  1083 total
dl/up.tgz
dl/up_tree.json
dl/xh.tgz
dl/xh_tree.json

dl:
tar1
tar2
up
up.tgz
up_tree.json
xh
xh.tgz
xh_tree.json

dl/tar1:
LICENSE
README.md
code
data

dl/tar2:
README.md
check_output.txt
literature.md
log.md
manifest.json
proof.md
ref_nngtn
results
run_independent_check.sh
s
[... 2901 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:15:09

````
command:
cd /WORK/_blocks_r2_16; cat scripts/ev.hpp
````

### TOOL RESULT  2026-12-29T01:15:09

````
#include <immintrin.h>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <cstdint>
#include <algorithm>
#include <chrono>
#include <omp.h>
typedef __m512 V; using std::vector;
static const int L=16,N=256;
static double now(){return std::chrono::duration<double>(std::chrono::steady_clock::now().time_since_epoch()).count();}
static float* al(size_t n){return (float*)aligned_alloc(64,(n*4+63)/64*64);}
static bool ERF=false;
#pragma omp threadprivate(ERF)
static inline V vexp(V x){ x=_mm512_max_ps(_mm512_min_ps(x,_mm512_set1_ps(88)),_mm512_set1_ps(-87));
 V n=_mm512_roundscale_ps(_mm512_mul_ps(x,_mm512_set1_ps(1.44269504f)),0);
 V r=_mm512_fnmadd_ps(n,_mm512_set1_ps(0.693359375f),x); r=_mm512_fnmadd_ps(n,_mm512_set1_ps(-2.12194440e-4f),r);
 V p=_mm512_set1_ps(1.9875691500e-4f);
 for(float c:{1.3981999507e-3f,8.3334519073e-3f,4.1665795894e-2f,1.6666665459e-1f,5.0000001201e-1f,1.f,1.f}) p=_mm512_fmadd_ps(p,r,_mm512_set1_ps(c));
 return _mm512_scalef_ps(p,n);}
static inline void gelu(float*o,const float*x,float s,int n){
 if(ERF){V S=_mm512_set1_ps(s*0.70710678f),h=_mm512_set1_ps(0.70710678f),one=_mm512_set1_ps(1);for(int i=0;i<n;i+=16){V z=_mm512_mul_ps(_mm512_load_ps(x+i),S),a=_mm512_abs_ps(z),t=_mm512_div_ps(one,_mm512_fmadd_ps(a,_mm512_set1_ps(.5f),one));
  V p=_mm512_set1_ps(0.17087277f);for(float c:{-0.82215223f,1.48851587f,-1.13520398f,0.27886807f,-0.18628806f,0.09678418f,0.37409196f,1.00002368f,-1.26551223f})p=_mm512_fmadd_ps(p,t,_mm512_set1_ps(c));
  V q=_mm512_mul_ps(t,vexp(_mm512_fnmadd_ps(a,a,p)));/*erfc(|z|)*/__mmask16 m=_mm512_cmp_ps_mask(z,_mm512_setzero_ps(),_CMP_LT_OQ);V r=_mm512_mask_sub_ps(_mm512_sub_ps(_mm512_set1_ps(2),q),m,q,_mm512_setzero_ps());/*1+erf(z)*/
  _mm512_store_ps(o+i,_mm512_mul_ps(_mm512_mul_ps(z,h),r));}return;}
 V S=_mm512_set1_ps(s),k=_mm512_set1_ps(-2*0.79788456f),c=_mm512_set1_ps(0.044715f),one=_mm512_set1_ps(1);
 for(int i=0;i<n;i+=16){V v=_mm512_mul_ps(_mm512_load_ps(x+i),S);V u=_mm512_mul_ps(_mm512_fmadd_ps(_mm512_mul_ps(v,v),_mm512_mul_ps(c,v),v),k);
  _mm512_store_ps(o+i,_mm512_div_ps(v,_mm512_add_ps(one,vexp(u))));}}
struct Net{int C,nb,E;vector<float> emb,b,hw,hb;vector<float*> W;vector<float> raw;
 void load(const char*fn){FILE*f=fopen(fn,"rb");int h[3];if(!f||fread(h,4,3,f)!=3)exit(1);C=h[0];nb=h[1];E=h[2];
  auto rd=[&](vector<float>&v,size_t n){v.resize(n);if(fread(v.data(),4,n,f)!=n)exit(2);};
  rd(emb,4*C);b.resize(2*nb*C);W.resize(2*nb);raw.resize((size_t)2*nb*C*C*9);
  static const double G[6][3]={{.25,0,0},{-1/6.,-1/6.,-1/6.},{-1/6.,1/6.,-1/6.},{1/24.,1/12.,1/6.},{1/24.,-1/12.,1/6.},{0,0,1}};
  int P=(C+5)/6*6;
  for(int l=0;l<2*nb;l++){float*r=&raw[(size_t)l*C*C*9];if(fread(r,4,(size_t)C*C*9,f)!=(size_t)C*C*9)exit(3);if(fread(&b[l*C],4,C,f)!=(size_t)C)exit(3);
   W[l]=al((size_t)36*P*C);memset(W[l],0,(size_t)36*P*C*4);
   for(int o=0;o<C;o++)for(int c=0;c<C;c++){float*g=r+((size_t)o*C+c)*9;for(int a=0;a<6;a++)for(int e=0;e<6;e++){double s=0;for(int x=0;x<3;x++)for(int y=0;y<3;y++)s+=G[a][x]*G[e][y]*g[x*3+y];
     W[l][(size_t)(a*6+e)*P*C+(size_t)(o/6)*6*C+c*6+o%6]=s;}}}
  rd(hw,E*C);rd(hb,E);fclose(f);}
};
// one image row group -> phases
static inline void tr4(V r[4]){ // r[ti] over j -> r[p] over (ti,tj)
 const __m512i ix=_mm512_setr_epi32(0,4,8,12,1,5,9,13,2,6,10,14,3,7,11,15);V a[4];for(int i=0;i<4;i++)a[i]=_mm512_permutexvar_ps(ix,r[i]);
 V t0=_mm512_shuffle_f32x4(a[0],a[1],0x44),t1=_mm512_shuffle_f32x4(a[0],a[1],0xEE),t2=_mm512_shuffle_f32x4(a[2],a[3],0x44),t3=_mm512_shuffle_f32x4(a[2],a[3],0xEE);
 r[0]=_mm512_shuffle_f32x4(t0,t2,0x88);r[1]=_mm512_shuffle_f32x4(t0,t2,0xDD);r[2]=_mm512_shuffle_f32x4(t1,t3,0x88);r[3]=_mm512_shuffle_f32x4(t1,t3,0xDD);}
static inline void tr4i(V r[4]){ // inverse
 V t0=_mm512_shuffle_f32x4(r[0],r[1],0x44),t1=_mm512_shuffle_f32x4(r[0],r[1],0xEE),t2=_mm512_shuffle_f32x4(r[2],r[3],0x44),t3=_mm512_shuffle_f32x4(r[2],r[3],0xEE);
 V a[4]={_mm512_shuffle_f32x4(t0,t2,0x88),_mm512_shuffle_f32x4(t0,t2,0
[... 9470 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:15:10

````
command:
cd /WORK/_blocks_r2_16; cat scripts/prep.py scripts/an.py scripts/pilot.cpp scripts/hast.py
````

### TOOL RESULT  2026-12-29T01:15:10

````
# writes weights + spins + static elimination plan as flat binaries (own code)
import numpy as np, sys
base,name,nv,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]
f=open(f'{base}/weights/{name}.eqx','rb'); L=[]
while True:
    try: L.append(np.load(f))
    except EOFError: break
emb=L[1][:,:,0,0]; C=emb.shape[0]; ws=[];bs=[];pos=2
nb=(len(L)-4+1)//4
for b in range(nb):
    ws.append(L[pos]);bs.append(L[pos+1][:,0,0]);ws.append(L[pos+2]);pos+=3
    if b<nb-1: bs.append(L[pos][:,0,0]);pos+=1
    else: bs.append(np.zeros(C,np.float32))
hw=L[pos][:,:,0,0];hb=L[pos+1][:,0,0]; assert pos+2==len(L)
with open(out+'.w','wb') as g:
    np.array([C,nb,hw.shape[0]],np.int32).tofile(g)
    for a in [emb.T,*[x for p in zip(ws,bs) for x in p],hw,hb]: np.ascontiguousarray(a,np.float32).tofile(g)
z=np.load(f'{base}/weights/{name}_spins.npz')['bits']
np.unpackbits(z,axis=1)[:,:512].astype(np.uint8).tofile(out+'.s')
# plan: site-major modes, legs up,left,phys,down,right
Lx=Ly=16;m=2+4*nv;N=256
off={'up':0,'left':nv,'phys':2*nv,'down':2*nv+2,'right':3*nv+2}
bonds=[]
for i in range(Lx):
    for j in range(Ly):
        s=i*Ly+j
        for t in range(nv):
            bonds.append((s*m+off['up']+t,(i*Ly+(j+1)%Ly)*m+off['down']+t))      # ket up -> down of j+1
            bonds.append((s*m+off['right']+t,(((i+1)%Lx)*Ly+j)*m+off['left']+t)) # ket right -> left of i+1
partner={}
for p,q in bonds: partner[p]=q;partner[q]=p
taken=set();fronts=[]
def split(S,ext):
    if len(S)<=2:
        own=[x for s in sorted(S) for x in range(s*m,s*m+m) if x not in taken];taken.update(own);fronts.append((own,[]));return len(fronts)-1
    d=0 if ext[0][1]>=ext[1][1] else 1
    st,ln,cl=ext[d];h=ln//2
    A={s for s in S if ((divmod(s,Ly)[d]-st)%16)<h};B=S-A
    sep=[x for s in sorted(A) for x in range(s*m,s*m+m) if x not in taken and x in partner and partner[x]//m in B and partner[x] not in taken]
    taken.update(sep);ea=list(ext);eb=list(ext);ea[d]=(st,h,False);eb[d]=((st+h)%16,ln-h,False)
    a=split(A,ea);b=split(B,eb);fronts.append((sep,[a,b]));return len(fronts)-1
split(set(range(N)),[(0,16,True),(0,16,True)])
owner=np.zeros(N*m,int)
for t,(o,_) in enumerate(fronts): owner[o]=t
adj=[set() for _ in range(N*m)]
for p,q in bonds: adj[p].add(q);adj[q].add(p)
for x in range(N*m): s=x//m; adj[x]|=set(range(s*m,s*m+m))-{x}
ups=[];ints=[N*m,m,len(fronts)]
ent=[[] for _ in fronts]
tri=[(i,j) for i in range(m) for j in range(i+1,m)]
for s in range(N):
    for k,(i,j) in enumerate(tri):
        p,q=s*m+i,s*m+j; ent[min(owner[p],owner[q])].append((p,q,s*len(tri)+k))
for p,q in bonds: ent[min(owner[p],owner[q])].append((p,q,-1))
for t,(o,ch) in enumerate(fronts):
    r=set()
    for x in o: r|=adj[x]
    for c in ch: r|=set(ups[c])
    u=sorted(x for x in r if owner[x]>t);ups.append(u)
    ints+=[len(o),len(u),len(ch),len(ent[t])]+list(o)+u+ch+[v for e in ent[t] for v in e]
np.array(ints,np.int32).tofile(out+'.p')
print(name,C,nb,len(fronts),'max front',max(len(o)+len(u) for (o,_),u in zip(fronts,ups)))
import numpy as np, sys
N=256;Er=-0.760115*N;X={};Y={}
for l in open(sys.argv[1]):
    t=l.split()
    if t[0]=='X': X[int(t[1])]=[float(v) for v in t[2:]]
    else: Y.setdefault(int(t[1]),[]).append((float(t[2]),float(t[3])))
ch=[c for c in X if c in Y and len(Y[c])==int(X[c][6])];M=np.array([X[c] for c in ch]);e,V,Z=M[:,1],M[:,2],M[:,3];n=len(ch)
print('n',n,'E/N %.6f +- %.6f var/N %.5f mean K %.2f hops %.0f'%((e.mean()+Er)/N,e.std(ddof=1)/n**.5/N,e.var(ddof=1)/N,M[:,6].mean(),M[:,4].mean()))
if len(sys.argv)>2:
    m1=-.0000002*N;m2=.012872*N;soft=lambda c:(lambda t:t/np.sqrt(1+(t/c)**2));t4=soft(4)
    dr=lambda F:np.array([Z[k]*np.mean([np.sign(w)*F(y) for w,y in Y[c]]) for k,c in enumerate(ch)]);sg=np.array([Z[k]*np.mean([np.sign(w) for w,y in Y[c]]) for k,c in enumerate(ch)])
    D=lambda F:F(e)*sg-dr(F);D1,D2=D(t4),D(lambda t:t4(t)**2)
    for nm,f,a,b in (('c=8 a=-.03 mean only',soft(8),-.03,(1.02784,0,6.05616e-5,-9.42906e-5)),('c=8 a=-.03 mean+var',soft(8),
[... 4728 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:16:03

````
command:
cd /WORK/_blocks_r2_16; for f in arch.py arch2.py design3.py design4.py design4_run.py pa.py; do echo "=== $f"; cat scripts/$f; done; ls -la dl/tar2/results dl/tar2/trace | head -40; head -c 1500 dl/tar2/results/nv4_*_72.csv | head -12; tail -3 runs/prod_nv4.log; head -3 runs/prod_nv4.txt
````

### TOOL RESULT  2026-12-29T01:16:03

````
=== arch.py
import numpy as np, glob, csv
R=[];NB={}
for f in sorted(glob.glob('../dl/tar2/results/nv4_*_72.csv')):
    for r in csv.DictReader(open(f)): R.append([float(r[k]) for k in ('chain_idx','V','e0','c3_raw','K_used','Z')])
for f in sorted(glob.glob('../dl/tar2/results/nv4_*.nb.csv')):
    for r in csv.DictReader(open(f)): NB.setdefault(int(float(r['chain_idx'])),[]).append((float(r['hr']),float(r['e0_nb'])))
R=np.array(R);_,i=np.unique(R[:,0],return_index=True);R=R[i];n=len(R);N=256;Er=-0.760115*N
e=R[:,2];c3=R[:,3];Kb=R[:,4].mean();print('n',n,'Kbar',Kb,'var/N',e.var()/N,'c3/N',c3.mean()/N,'+-',c3.std()/n**.5/N)
# recompute c3 from neighbours to fix the formula
V=R[:,1];Z=R[:,5]
c=np.array([e[k]*((V[k]-Er)*e[k]+np.mean([-abs(h)*0+(-Z[k])*np.sign(1)*x if h<0 else Z[k]*x for h,x in NB[int(R[k,0])]])) for k in range(n)])
print('c3 formula check max rel',np.max(np.abs(c-c3)/(1+np.abs(c3))))
m1=-0.0000002*N; m2=0.012872*N; sm1=1.07e-5*N; sm2=2.44e-4*N
rng=np.random.default_rng(1)
for a in (-.02,-.03,-.04,-.05,-.06):
    out=[]
    A=e+2*a*e**2+a*a*c3;B=1+2*a*e+a*a*e**2
    raw=A.mean()/B.mean(); inf=(A-raw*B)/B.mean(); out.append(('raw',Er/N+raw/N,inf.std()/N,0))
    for nm,cv,mu,dm in (('m1',[e],[m1],[sm1]),('m1m2',[e,e**2],[m1,m2],[sm1,sm2])):
        X=np.array(cv).T-np.array(mu); # regression
        b=np.linalg.lstsq(X-X.mean(0),inf-inf.mean(),rcond=None)[0]
        r=inf-X@b; out.append((nm+' reg',Er/N+raw/N+r.mean()/N,r.std()/N,np.sqrt(((b*np.array(dm))**2).sum())/N))
    r=(m1+2*a*m2+a*a*c3)/(1+2*a*m1+a*a*m2); out.append(('fixed',Er/N+r.mean()/N,r.std()/N,np.sqrt(sm1**2+(2*a*sm2)**2)/N))
    print(a,'; '.join('%s E=%.6f s1=%.5f ext=%.1e'%t for t in out), '| n(3s<-.7603) raw %d m1 %d m1m2 %d'%tuple((3*o[2]/max(1e-9,-.7603-o[1]))**2 for o in out[:3]))
np.save('../runs/arch.npy',np.c_[R[:,0],V,e,c3,R[:,4],Z])
=== arch2.py
import numpy as np, glob, csv
D=np.load('../runs/arch.npy');n=len(D);N=256;Er=-0.760115*N
ch,V,e,c3,Ku,Z=D.T;NB={}
for f in glob.glob('../dl/tar2/results/nv4_*.nb.csv'):
    for r in csv.DictReader(open(f)): NB.setdefault(int(float(r['chain_idx'])),[]).append((np.sign(float(r['hr'])),float(r['e0_nb']),float(r['V_nb'])))
def pair(F): # mean over drawn nbrs of w*(F(x)-F(y))
    return np.array([Z[k]*np.mean([s*(F(e[k])-F(y)) for s,y,_ in NB[int(ch[k])]]) for k in range(n)])
cl=lambda c:(lambda t:np.clip(t,-c,c))
cv={'e':pair(lambda t:t),'e2':pair(lambda t:t*t),'cl3':pair(cl(3)),'cl3^2':pair(lambda t:np.clip(t,-3,3)**2),'cl6^2':pair(lambda t:np.clip(t,-6,6)**2),'th':pair(lambda t:t**3/(1+t*t/9))}
for k,v in cv.items(): print('zero-mean check %s z=%.2f sd/N=%.3f'%(k,v.mean()/v.std()*n**.5,v.std()/N))
m1=-0.0000002*N;m2=0.012872*N
def fit(cols,inf):
    X=np.array(cols).T; b=np.linalg.lstsq(X-X.mean(0),inf-inf.mean(),rcond=None)[0]; return inf-X@b
rng=np.random.default_rng(0)
for a in (-.03,-.04):
    A=e+2*a*e**2+a*a*c3;B=1+2*a*e+a*a*e**2;raw=A.mean()/B.mean();inf=raw+(A-raw*B)/B.mean()
    P=[e-m1];Q=[e-m1,e*e-m2]
    for nm,c in [('m1',P),('m1+all0',P+list(cv.values())),('m1m2',Q),('m1m2+e,cl',Q+[cv['e'],cv['cl3']]),('m1m2+sq',Q+[cv['e2'],cv['cl6^2'],cv['cl3^2']]),('m1m2+all0',Q+list(cv.values())),('all0 only',[e*0+rng.normal(size=n)]+list(cv.values()))]:
        r=fit(c,inf); s=r.std()/N; print(a,nm,'E=%.6f s1=%.5f n3s=%d'%(Er/N+r.mean()/N,s,(3*s/(-.7603-Er/N-r.mean()/N))**2))
    # passes for subsets with m1m2 regression incl. external errors, a frozen
    inner=[]
    for m in (320,480,640,960,1280):
        ok=[0,0,0];sg=[]
        for t in range(400):
            i=rng.choice(n,m,replace=False);
            for q,c in enumerate((P,Q)):
                AA,BB=A[i],B[i];rr=AA.mean()/BB.mean();ii=rr+(AA-rr*BB)/BB.mean();X=np.array([x[i] for x in c]).T
                b=np.linalg.lstsq(X-X.mean(0),ii-ii.mean(),rcond=None)[0];r=ii-X@b
                ext=np.hypot(b[0]*1.07e-5*N,(b[1] if q else 0)*2.44e-4*N);s=np.hypot(r.std(ddof=3)/m**.5,ext)
                ok[q]+= r.mean()+3*s < (-.7603*N-Er)
       
[... 12861 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:16:11

````
command:
cd /WORK/_blocks_r2_16; head -3 runs/rat_tanh.txt runs/rat_erf.txt; head -20 runs/pilot.txt | cut -c1-120; grep -h "^\(48\|49\|50\|64\|65\)," dl/tar2/results/nv4_*_72.csv | cut -c1-90; grep -h "^\(48\|49\|50\|64\)," dl/tar2/results/nv4_*_72.csv | cut -d, -f16; head -4 runs/prod_nv3.txt; cat scripts/test1.cpp scripts/meas.cpp | head -40; cat runs/el_tanh0.txt | head -3; ls -la dl/tar1/data/weights dl/tar2/src dl/tar2/weights| head -40; ls -la --time-sort=yes runs 2>/dev/null | head -3; sha256sum dl/tar*/weights/proj16x16-t0-nv4* dl/tar1/data/weights/proj16x16-t0-nv4*
````

### TOOL RESULT  2026-12-29T01:16:12

````
==> runs/rat_tanh.txt <==
6912 751.92078581 -1.00000000 737.47937071 -1.00000000 751.92077748 -1.00000000
6913 742.86957427 1.00000000 733.04930396 -1.00000000 742.86958005 1.00000000
6914 754.80448821 -1.00000000 738.55406575 -1.00000000 754.80450557 -1.00000000

==> runs/rat_erf.txt <==
6912 751.81982451 -1.00000000 737.37640155 -1.00000000 751.81981277 -1.00000000
6913 742.76875378 1.00000000 732.95852605 -1.00000000 742.76875439 1.00000000
6914 754.70041477 -1.00000000 738.43677805 -1.00000000 754.70043008 -1.00000000
A 0 742.87808632 742.77919508 -0.3027552 -0.3035113 37.9
A 1 743.02126953 742.92027364 -1.9999678 -2.0246289 37.9
A 2 756.20676095 756.10202480 0.1128204 0.0770787 37.9
A 3 746.54191386 746.44269451 -0.9006792 -0.9045507 37.9
A 4 734.48144529 734.38594158 -0.4708815 -0.4433285 72.8
A 5 728.54236043 728.45240697 0.5457859 0.6002532 72.8
A 6 756.32748714 756.22523011 0.1818660 0.1709725 72.8
A 7 750.86173354 750.75583958 -0.5227286 -0.5687403 72.8
A 8 742.60106597 742.49924853 0.4986438 0.4693514 106.6
A 9 736.62037369 736.52501066 -2.1163993 -2.0841117 106.6
A 10 743.83061976 743.73497757 0.1653278 0.1786797 106.6
A 11 718.80087216 718.71275263 0.9647325 1.0434345 106.6
A 12 743.55516169 743.45668434 3.3610756 3.3235475 140.7
A 13 742.55307301 742.45534397 -0.7210442 -0.7228289 140.7
A 14 738.19197621 738.09667420 2.5947105 2.6045289 140.7
A 15 739.20677038 739.11245282 -1.9071291 -1.9265108 140.7
A 16 728.67918600 728.58359077 -1.2930899 -1.2771143 174.0
A 17 739.61719548 739.51695566 0.5729997 0.5670211 174.0
A 18 748.41042522 748.31197768 0.0989213 0.1071581 174.0
A 19 741.59938349 741.50228785 3.8677893 3.8642446 174.0
48,-193.992966565949,72,-265.992966565949,0.596473434051319,0.355780557528973,0.2122136509
49,-193.941644991023,56,-249.941644991023,0.647795008977084,0.419638373655621,0.2718396440
50,-194.392098036626,56,-250.392098036626,0.197341963374356,0.0389438505084457,0.007685255
64,-195.103164348127,144,-339.103164348127,-0.513724348127113,0.263912705858627,-0.1355783
65,-195.911959395985,48,-243.911959395985,-1.32251939598453,1.74905755275528,-2.3131625382
34.1524649566444
18.2960134014082
31.8538421518906
33.1320368339583
X 0 428.1031283449 0.054043266 32 237.519491846 646 17 1
X 1 421.5609551733 0.166678745 72 275.090842480 666 18 1
X 2 417.6068224928 -0.405578242 112 320.606524177 672 33 1
X 3 429.6512739304 -1.386583210 88 286.917175878 706 18 1
#include "ev.hpp"
int main(int c,char**v){Net n;Plan P;std::string b=v[1];n.load((b+".w").c_str());P.load((b+".p").c_str());vector<uint8_t> S(8192*512);FILE*f=fopen((b+".s").c_str(),"rb");if(fread(S.data(),1,S.size(),f)!=S.size())return 1;
 Eval<double> e(n,P);Eval<float> ef(n,P);
 // conv vs direct
 {int C=n.C;for(int i=0;i<C*8*N;i++)e.s.h[i]=sin(i*0.7)+0.3*cos(i*1.3);vector<float> h0(e.s.h,e.s.h+C*8*N);conv(n,5,e.s.h,e.s);double mx=0,rm=0;for(int o=0;o<C;o+=17)for(int g=0;g<8;g++)for(int p=0;p<N;p+=13){double q=n.b[5*C+o];for(int k=0;k<C;k++)for(int a=0;a<3;a++)for(int d=0;d<3;d++)q+=n.raw[((size_t)5*C*C+(size_t)o*C+k)*9+a*3+d]*(double)h0[(size_t)(k*8+g)*N+((p/16+a+15)&15)*16+((p+d+15)&15)];mx=std::max(mx,fabs(q-e.s.h[(size_t)(o*8+g)*N+p]));rm=std::max(rm,fabs(q));}printf("conv maxerr %.2e of %.2e\n",mx,rm);}
 for(int m=0;m<2;m++){ERF=m;double lg,lf;int s=e.amp(&S[0],lg);double la;PS<double> w;int sd=c>2?pf<double>(P,&e.Z[0],&S[0],la,w,true):0;double off=1024*(P.m-2)/8.0*0;int nv=(P.m-2)/4;off=N*nv*log(2.0);
  printf("%s cfg0 unproj: nd %.12f (sign %d) dense %.12f (sign %d) | projected sum %.10f sign %d\n",m?"erf ":"tanh",e.l8[0]-off,e.s8[0],la-off,sd*reorder(&S[0]),lg-off,s);
  int s2=ef.amp(&S[0],lf);printf("   float32 Pf: diff %.2e sign %d; images log:",lf-lg,s2);for(int g=0;g<8;g++)printf(" %.4f(%d)",e.l8[g]-off,e.s8[g]);puts("");
  if(!m){e.tc=e.tp=ef.tp=0;for(int k=1;k<9;k++){e.amp(&S[512*k],lg);ef.amp(&S[512*k],lf);printf(" %.1e",lf-lg);}printf("\n per projected amp: cnn %.1f ms, pf64 %.1f ms, pf32 %.1f ms\n",e.tc/8*1e3,e.tp/8*1e3,ef.tp/8*1e3)
[... 4881 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:16:37

````
command:
cd /WORK/_blocks_r2_16; head -3 dl/tar2/results/nv4_testA1_72.csv.nb.csv; mkdir -p ../PC-8300011/work ../PC-8300011/out/src ../PC-8300011/out/runs; cat > ../PC-8300011/work/sym.py <<'E'
import numpy as np, glob, csv
B='/WORK/_blocks_r2_16/'
D=np.load(B+'runs/arch.npy');n=len(D);N=256;Er=-0.760115*N
ch,V,e,c3,Ku,Z=D.T;NB={}
for f in glob.glob(B+'dl/tar2/results/nv4_*.nb.csv'):
    for r in csv.DictReader(open(f)): NB.setdefault(int(float(r['chain_idx'])),[]).append((np.sign(float(r['hr'])),float(r['e0_nb']),float(r['V_nb'])))
cap=20;m=cap;S=np.zeros((n,m));Y=np.zeros((n,m));W0=np.zeros((n,m));VY=np.zeros((n,m))
for k in range(n):
    v=NB[int(ch[k])][:cap];l=len(v);S[k,:l]=[t[0] for t in v];Y[k,:l]=[t[1] for t in v];VY[k,:l]=[t[2] for t in v];W0[k,:l]=1/l
print('corr e,ey',np.corrcoef(e,Y[:,0])[0,1],'e2',np.corrcoef(np.minimum(e**2,40),np.minimum(Y[:,0]**2,40))[0,1])
soft=lambda c:(lambda t:t/np.sqrt(1+(t/c)**2));t4=soft(4);f=soft(8);a=-.03;m1=-0.0000002*N
W=W0*S*Z[:,None];dif=lambda F:(W*(F(e)[:,None]-F(Y))).sum(1)
fe=f(e);C=fe*((V-Er)*fe+(W*f(Y)).sum(1));A=e+2*a*fe*e+a*a*C;BB=(1+a*fe)**2
r0=A.mean()/BB.mean();h=A-r0*BB
# Z fit from V as stand-in for Z(y)
p=np.polyfit(V,Z,1);print('Z vs V corr',np.corrcoef(V,Z)[0,1],'resid sd',np.std(Z-np.polyval(p,V)))
zr=lambda:Z[:,None]/(Z[:,None]+p[0]*(VY-V[:,None]))
sy=lambda H:H(e)-(W0*zr()*H(Y)).sum(1)
def go(nm,X):
    X=np.array(X).T;b=np.linalg.lstsq(X-X.mean(0),h-h.mean(),rcond=None)[0];q=(h-X@b);print(nm,'E %.6f sd/N %.5f'%((r0+(q.mean())/BB.mean()+Er)/N,q.std()/BB.mean()/N),np.array2string(b,precision=4), 'means/se',np.round(X.mean(0)/X.std(0)*n**.5,1))
base=[e-m1,dif(t4),dif(lambda t:t4(t)**2)]
go('none',[e*0]);go('m1',[e-m1]);go('base',base)
s2=sy(lambda t:f(t)*t);s1=sy(lambda t:t);s3=sy(lambda t:t4(t)**2);s4=sy(lambda t:f(t)**2)
go('base+s2',base+[s2]);go('base+s1,s2',base+[s1,s2]);go('base+s1..4',base+[s1,s2,s3,s4])
# symmetrised products
sp=(W0*S*Z[:,None]*0).sum(1)
go('+Dother',base+[s1,s2,dif(lambda t:t),dif(lambda t:np.tanh(t/2)),dif(lambda t:np.abs(t4(t))**1.0)])
go('with m2',base+[e*e-.012872*N]); go('with m2+s',base+[s1,s2,e*e-.012872*N])
print('e2 mean/N',(e*e).mean()/N,(e*e).std()/n**.5/N)
E
python3 -I ../PC-8300011/work/sym.py
````

### TOOL RESULT  2026-12-29T01:16:37

````
chain_idx,k,hop_idx,hr,dV,V_nb,T_loc_nb,E_loc_nb,e0_nb,n_fb_nb
72,0,25,-6.7573245298541,0,104,-298.124309855201,-194.124309855201,0.465130144798508,0
72,1,108,2.11573845731343,-8,96,-285.822583694475,-189.822583694475,4.76685630552524,0
/WORK/_blocks_r2_16/../PC-8300011/work/sym.py:20: RuntimeWarning: invalid value encountered in divide
  X=np.array(X).T;b=np.linalg.lstsq(X-X.mean(0),h-h.mean(),rcond=None)[0];q=(h-X@b);print(nm,'E %.6f sd/N %.5f'%((r0+(q.mean())/BB.mean()+Er)/N,q.std()/BB.mean()/N),np.array2string(b,precision=4), 'means/se',np.round(X.mean(0)/X.std(0)*n**.5,1))
corr e,ey 0.678189184734743 e2 0.7319803377896157
Z vs V corr 0.7667302664125237 resid sd 22.372502781046627
none E -0.760533 sd/N 0.00720 [0.] means/se [nan]
m1 E -0.760505 sd/N 0.00196 [1.0263] means/se [-0.3]
base E -0.760508 sd/N 0.00196 [ 1.0278e+00  6.0562e-05 -9.4291e-05] means/se [-0.3  0.1 -1.6]
base+s2 E -0.760522 sd/N 0.00193 [ 1.0248e+00  7.4971e-05 -1.9625e-04 -1.5355e-02] means/se [-0.3  0.1 -1.6 -2.4]
base+s1,s2 E -0.760522 sd/N 0.00192 [ 1.0339e+00 -2.8293e-05 -2.0771e-04 -4.6859e-02 -1.9000e-02] means/se [-0.3  0.1 -1.6  0.9 -2.4]
base+s1..4 E -0.760524 sd/N 0.00179 [ 1.0220e+00  6.6212e-05 -1.6166e-04 -9.9453e-03  3.2790e-02  3.7887e-01
 -2.6989e-01] means/se [-0.3  0.1 -1.6  0.9 -2.4 -0.  -1.1]
+Dother E -0.760526 sd/N 0.00191 [ 1.0260e+00 -5.0404e-04 -3.7623e-05 -2.5811e-02 -2.1940e-02  2.9999e-04
  2.4582e-04 -5.3997e-04] means/se [-0.3  0.1 -1.6  0.9 -2.4 -0.2  0.1 -2. ]
with m2 E -0.760546 sd/N 0.00114 [ 1.0078e+00  1.3931e-05 -2.6796e-04 -2.7809e-02] means/se [-0.3  0.1 -1.6 -1.6]
with m2+s E -0.760544 sd/N 0.00114 [ 1.0037e+00  5.8831e-05 -2.5264e-04  2.1444e-02  3.5279e-03 -2.8173e-02] means/se [-0.3  0.1 -1.6  0.9 -2.4 -1.6]
e2 mean/N 0.011714625072282422 0.0007015655932231132
Shell cwd was reset to /WORK/PC-8300011
````

### TOOL CALL Bash  2026-12-29T01:17:07

````
command:
cd /WORK/PC-8300011/work; cat > ksch.py <<'E'
exec(open('/WORK/PC-8300011/work/sym.py').read().split("print('corr e,ey'")[0])
soft=lambda c:(lambda t:t/np.sqrt(1+(t/c)**2));f=soft(8);m1=-0.0000002*N;rng=np.random.default_rng(3)
L=(W0>0).sum(1);print('L hist',np.bincount(L))
def run(a,f,sch,c=8,rep=40,m2=False):
    fe=f(e);o=[]
    for r in range(rep):
        kb=sch(e);k=np.floor(kb+rng.random(n)).astype(int);k=np.minimum(k,np.maximum(L,1)); # archive has limited draws
        P=np.argsort(rng.random((n,cap))+10*(W0==0),1);SS=np.take_along_axis(S,P,1);YY=np.take_along_axis(Y,P,1)
        w=(np.arange(cap)[None]<k[:,None])/np.minimum(kb,np.maximum(L,1))[:,None]*SS*Z[:,None]
        C=fe*((V-Er)*fe+(w*f(YY)).sum(1));A=e+2*a*fe*e+a*a*C;BB=(1+a*fe)**2;r0=A.mean()/BB.mean();h=A-r0*BB
        X=np.array([e-m1]+([e*e-.012872*N] if m2 else [])).T;b=np.linalg.lstsq(X-X.mean(0),h-h.mean(),rcond=None)[0];q=h-X@b
        o.append(((r0+q.mean()/BB.mean()+Er)/N,q.std()/BB.mean()/N,k.mean(),b[0]))
    o=np.array(o).mean(0);nn=30*3600*6/(104*(1+o[2])+23)
    return 'E %.6f sd %.5f K %.2f | n in 6h x30: %d sigma %.2e E+3s %.6f'%(o[0],o[1],o[2],nn,np.hypot(o[1]/nn**.5,1.07e-5*o[3]),o[0]+3*np.hypot(o[1]/nn**.5,1.07e-5*o[3]))
old=lambda e:np.select([abs(e)<2,abs(e)<3,abs(e)<4,abs(e)<6],[1,3,6,12],20).astype(float)
for a,c in ((-.03,8),(-.035,8),(-.04,8),(-.04,6),(-.03,1e9)):
  F=soft(c)
  for nm,s in (('old',old),)+tuple(('k=%.2f|f|'%k,(lambda k:lambda e:np.maximum(k*np.abs(F(e)),.05))(k)) for k in (.4,.7,1.0,1.5)):
    print(a,c,nm,run(a,F,s))
print('m2:',run(-.03,f,old,m2=True)); print('m2 .7:',run(-.03,f,lambda e:np.maximum(.7*np.abs(f(e)),.05),m2=True))
E
python3 -I ksch.py
````

### TOOL RESULT  2026-12-29T01:17:12

````
L hist [   0 5976    0  526    0    0  182    0    0    0    0    0  144    0
    0    0    0    0    0    0   84]
-0.03 8 old E -0.760505 sd 0.00196 K 1.74 | n in 6h x30: 2101 sigma 4.42e-05 E+3s -0.760372
-0.03 8 k=0.40|f| E -0.760509 sd 0.00332 K 0.40 | n in 6h x30: 3849 sigma 5.47e-05 E+3s -0.760345
-0.03 8 k=0.70|f| E -0.760502 sd 0.00259 K 0.68 | n in 6h x30: 3281 sigma 4.65e-05 E+3s -0.760362
-0.03 8 k=1.00|f| E -0.760499 sd 0.00231 K 0.90 | n in 6h x30: 2930 sigma 4.41e-05 E+3s -0.760367
-0.03 8 k=1.50|f| E -0.760507 sd 0.00215 K 1.18 | n in 6h x30: 2595 sigma 4.37e-05 E+3s -0.760376
-0.035 8 old E -0.760537 sd 0.00242 K 1.74 | n in 6h x30: 2101 sigma 5.40e-05 E+3s -0.760375
-0.035 8 k=0.40|f| E -0.760532 sd 0.00423 K 0.40 | n in 6h x30: 3851 sigma 6.90e-05 E+3s -0.760325
-0.035 8 k=0.70|f| E -0.760533 sd 0.00338 K 0.68 | n in 6h x30: 3283 sigma 6.01e-05 E+3s -0.760352
-0.035 8 k=1.00|f| E -0.760542 sd 0.00299 K 0.91 | n in 6h x30: 2930 sigma 5.63e-05 E+3s -0.760373
-0.035 8 k=1.50|f| E -0.760535 sd 0.00265 K 1.18 | n in 6h x30: 2597 sigma 5.31e-05 E+3s -0.760375
-0.04 8 old E -0.760559 sd 0.00294 K 1.74 | n in 6h x30: 2101 sigma 6.50e-05 E+3s -0.760364
-0.04 8 k=0.40|f| E -0.760540 sd 0.00545 K 0.40 | n in 6h x30: 3851 sigma 8.85e-05 E+3s -0.760274
-0.04 8 k=0.70|f| E -0.760574 sd 0.00427 K 0.68 | n in 6h x30: 3278 sigma 7.53e-05 E+3s -0.760348
-0.04 8 k=1.00|f| E -0.760567 sd 0.00382 K 0.90 | n in 6h x30: 2931 sigma 7.15e-05 E+3s -0.760353
-0.04 8 k=1.50|f| E -0.760561 sd 0.00329 K 1.18 | n in 6h x30: 2596 sigma 6.54e-05 E+3s -0.760365
-0.04 6 old E -0.760536 sd 0.00247 K 1.74 | n in 6h x30: 2101 sigma 5.50e-05 E+3s -0.760371
-0.04 6 k=0.40|f| E -0.760532 sd 0.00469 K 0.38 | n in 6h x30: 3883 sigma 7.60e-05 E+3s -0.760304
-0.04 6 k=0.70|f| E -0.760529 sd 0.00353 K 0.66 | n in 6h x30: 3319 sigma 6.23e-05 E+3s -0.760342
-0.04 6 k=1.00|f| E -0.760531 sd 0.00309 K 0.87 | n in 6h x30: 2972 sigma 5.77e-05 E+3s -0.760358
-0.04 6 k=1.50|f| E -0.760531 sd 0.00274 K 1.14 | n in 6h x30: 2636 sigma 5.45e-05 E+3s -0.760367
-0.03 1000000000.0 old E -0.760677 sd 0.00665 K 1.74 | n in 6h x30: 2101 sigma 1.46e-04 E+3s -0.760240
-0.03 1000000000.0 k=0.40|f| E -0.760686 sd 0.01008 K 0.43 | n in 6h x30: 3781 sigma 1.64e-04 E+3s -0.760193
-0.03 1000000000.0 k=0.70|f| E -0.760694 sd 0.00807 K 0.73 | n in 6h x30: 3195 sigma 1.43e-04 E+3s -0.760264
-0.03 1000000000.0 k=1.00|f| E -0.760677 sd 0.00704 K 0.98 | n in 6h x30: 2836 sigma 1.33e-04 E+3s -0.760279
-0.03 1000000000.0 k=1.50|f| E -0.760676 sd 0.00676 K 1.26 | n in 6h x30: 2508 sigma 1.35e-04 E+3s -0.760270
m2: E -0.760536 sd 0.00121 K 1.74 | n in 6h x30: 2101 sigma 2.85e-05 E+3s -0.760451
m2 .7: E -0.760536 sd 0.00210 K 0.68 | n in 6h x30: 3280 sigma 3.82e-05 E+3s -0.760422
````

### TOOL CALL Bash  2026-12-29T01:17:46

````
command:
cd /WORK/PC-8300011; P=/WORK/_blocks_r2_16; cp $P/scripts/ev.hpp $P/scripts/prep.py $P/scripts/ed.py $P/scripts/hast.py out/src/; mkdir -p dl/base; cp $P/runs/nv4.{w,s,p} work/
cat > out/src/run.cpp <<'E'
// Metropolis sampling of psi^2 and measurement of e(x) and of drawn neighbours. One chain per thread.
// usage: run base start n outfile seed sweeps [previous outfile: continue each chain from its stored configuration]
#include "ev.hpp"
#include <random>
#include <string>
#include <map>
static const double Er=-0.760115*256;
struct Meas{double l0,e,Z,Vv;int sg,np,nh;vector<double> w;vector<Hop> h;};
static Meas measure(Eval<float>&E,const uint8_t*x){Meas r;r.sg=E.amp(x,r.l0);r.h=hops(x);r.nh=r.h.size();r.np=0;r.Z=0;double T=0;uint8_t y[512];memcpy(y,x,512);
 for(auto&h:r.h){double l;y[h.sp*N+h.i]=0;y[h.sp*N+h.j]=1;int s=E.amp(y,l);y[h.sp*N+h.i]=1;y[h.sp*N+h.j]=0;double w=-h.sg*r.sg*s*exp(l-r.l0);r.w.push_back(w);T+=w;r.Z+=fabs(w);r.np+=w>0;}
 int d=0;for(int i=0;i<N;i++)d+=x[i]&x[N+i];r.Vv=8*d;r.e=r.Vv+T-Er;return r;}
static std::string hex(const uint8_t*x){std::string s;for(int i=0;i<512;i+=4){int v=x[i]*8+x[i+1]*4+x[i+2]*2+x[i+3];s+="0123456789abcdef"[v];}return s;}
static int Kf(double e){e=fabs(e);return e<2?1:e<3?3:e<4?6:e<6?12:20;}
int main(int c,char**v){if(c<7)return 9;Net n;Plan P;std::string b=v[1];n.load((b+".w").c_str());P.load((b+".p").c_str());int st=atoi(v[2]),nn=atoi(v[3]),sw=atoi(v[6]);unsigned long seed=atol(v[5]);
 vector<uint8_t> S(8192*512);FILE*f=fopen((b+".s").c_str(),"rb");if(!f||fread(S.data(),1,S.size(),f)!=S.size())return 1;fclose(f);
 if(c>7){FILE*g=fopen(v[7],"r");static char ln[4096],hx[256];int ch;vector<char> got(8192,0);while(fgets(ln,4096,g))if(ln[0]=='C'&&sscanf(ln,"C %d %200s",&ch,hx)==2){for(int i=0;i<128;i++){int q=hx[i]<='9'?hx[i]-'0':hx[i]-'a'+10;for(int k=0;k<4;k++)S[(size_t)ch*512+4*i+k]=(q>>(3-k))&1;}got[ch]=1;}fclose(g);for(int i=st;i<st+nn;i++)if(!got[i]){printf("missing %d\n",i);return 8;}}
 vector<char> done(8192,0);{FILE*g=fopen(v[4],"r");char ln[4096];int ch;if(g){while(fgets(ln,4096,g))if(ln[0]=='E'&&sscanf(ln,"E %d",&ch)==1)done[ch]=1;fclose(g);}}
 FILE*o=fopen(v[4],"a");double t0=now();int cnt=0;
 #pragma omp parallel
 {Eval<float> E(n,P);
 #pragma omp for schedule(dynamic,1)
 for(int k=st;k<st+nn;k++){if(done[k])continue;double t1=now();uint8_t x[512];memcpy(x,&S[(size_t)k*512],512);std::mt19937_64 rg(seed*1000003ul+k);std::uniform_real_distribution<double> U(0,1);
  // proposal: one of the 224 electrons, one of 4 directions, both uniform. It is symmetric. A blocked move is a rejection.
  vector<int> pos;for(int i=0;i<512;i++)if(x[i])pos.push_back(i);double l=0;int na=0,nt=0;if(sw)E.amp(x,l);
  for(int q=0;q<sw*224;q++){int p=(int)(U(rg)*224),d=(int)(U(rg)*4);double u=U(rg);int sp=pos[p]/N,i=pos[p]%N,a=i/16,bb=i%16;int j=d==0?((a+1)&15)*16+bb:d==1?((a+15)&15)*16+bb:d==2?a*16+((bb+1)&15):a*16+((bb+15)&15);
   if(x[sp*N+j])continue;nt++;x[sp*N+i]=0;x[sp*N+j]=1;double l2;E.amp(x,l2);if(log(u)<2*(l2-l)){l=l2;pos[p]=sp*N+j;na++;}else{x[sp*N+i]=1;x[sp*N+j]=0;}}
  Meas R=measure(E,x);std::string out;char ln[512];snprintf(ln,512,"C %d ",k);out=ln+hex(x)+"\n";int K_=Kf(R.e);
  snprintf(ln,512,"X %d %.8f %.9f %.0f %.9f %d %d %d %d %d\n",k,R.l0,R.e,R.Vv,R.Z,R.nh,R.np,K_,nt,na);out+=ln;
  for(int d=0;d<K_;d++){double u=U(rg)*R.Z;size_t h=0;while(h+1<R.w.size()&&(u-=fabs(R.w[h]))>0)h++;auto&H=R.h[h];uint8_t y[512];memcpy(y,x,512);y[H.sp*N+H.i]=0;y[H.sp*N+H.j]=1;Meas Q=measure(E,y);
   snprintf(ln,512,"N %d %d %d %d %.10f %.9f %.0f %.9f %.8f\n",k,H.sp,H.i,H.j,R.w[h],Q.e,Q.Vv,Q.Z,Q.l0);out+=ln;}
  snprintf(ln,512,"E %d %.0f\n",k,now()-t1);out+=ln;
  #pragma omp critical
  {fputs(out.c_str(),o);fflush(o);cnt++;printf("chain %d finished, %d in this run, %.0f s\n",k,cnt,now()-t0);fflush(stdout);}
 }}
 fclose(o);printf("END %d chains %.0f s\n",cnt,now()-t0);}
E
sed -n 1,3p out/src/ed.py | cut -c1-200
cd out/src && g++ -O3 -march=native -fopenmp -funroll-loops run.cpp -o ../../work/run 2>&1 | grep -v warning | head; g++ -O3 -march=native -fopenmp $P/scripts/test1.cpp -I. -o ../../work/test1; cd ../../work; ./test1 nv4 3 | cut -c1-200; uptime; echo; time OMP_NUM_THREADS=30 ./run nv4 0 30 t0.txt 5 0 > t0.log; tail -2 t0.log; grep ^X t0.txt | head -3; grep -m3 -h "^A [012] " $P/runs/pilot.txt

timeout:
1500000

run_in_background:
True
````

### TOOL RESULT  2026-12-29T01:17:46

````
Command running in background with ID: bll6v6vvp. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-8300011/work; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-29T01:17:47

````
command:
cd /WORK/_blocks_r2_16/dl; ls tar1 tar1/code tar1/data tar1/data/measurements/proj16x16-t0-nv4 | head -60; grep -rn "gelu" tar1/code | head; grep -n -A12 "proj16x16-t0-nv4" tar1/data/results.json | head -40; grep -n -i "gelu\|erf" tar2/src/nngpeps_nv4.cpp | head; grep -n -i "gelu" tar2/proof.md tar2/README.md tar2/log.md | head; date -u
````

### TOOL RESULT  2026-12-29T01:17:48

````
tar1:
LICENSE
README.md
code
data

tar1/code:
README.md
examples
nngtn
pyproject.toml
requirements.txt
tests
uv.lock

tar1/data:
README.md
measurements
pyproject.toml
scripts
states.json
tests
timing
uv.lock
weights

tar1/data/measurements/proj16x16-t0-nv4:
chains_in.npz
config.toml
results.json
series.npz
tar1/code/nngtn/state.py:39:    divided by `sqrt(nblocks + 1)`. Each block is RMSNorm -> gelu -> conv -> gelu -> conv, plus the residual.
tar1/code/nngtn/state.py:102:    """quantax's `_ConvBlock` (RMSNorm, gelu, conv1, gelu, conv2, residual) on
tar1/code/nngtn/state.py:116:    h = jax.nn.gelu(h)
tar1/code/nngtn/state.py:118:    h = jax.nn.gelu(h)
grep: tar1/data/results.json: No such file or directory
279:static inline float gelu_f(float v) {
280:    return 0.5f * v * (1.0f + std::erff(v * INV_SQRT2));
400:        for (int i = 0; i < n_elem; ++i) h[i] = gelu_f(x[i] * inv);
403:        for (int i = 0; i < n_elem; ++i) y[i] = gelu_f(y[i]);
450:// Used for selftest and zero-failure overflow fallback.
568:// Automatically falls back to pfaffian_dense if any front overflows delay_slots.
Tue Dec 29 01:17:48 UTC 2026
Shell cwd was reset to /WORK/PC-8300011
````

### TOOL CALL Bash  2026-12-29T01:17:48

````
command:
python3 -I /TOOLS/read_paper.py 2611.26604 --grep "FP32,8192,autocorr,activation,sweep,independent" | cut -c1-400 | head -40
````

### TOOL RESULT  2026-12-29T01:17:48

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-29T01:17:53

````
command:
cd /WORK/_blocks_r2_16/dl/tar1/data; cat measurements/proj16x16-t0-nv4/config.toml | head -60; head -c 2500 measurements/proj16x16-t0-nv4/results.json; python3 -I -c "
import numpy as np
for f in ('series','chains_in'):
    z=np.load('measurements/proj16x16-t0-nv4/%s.npz'%f)
    for k in z.files: print(f,k,z[k].shape,z[k].dtype,z[k].ravel()[:3])
"; grep -n -i "series\|chains_in\|spins" README.md | head -20
````

### TOOL RESULT  2026-12-29T01:17:53

````
# The paper's measurement of this state: a float32 contraction at 32 delay slots of a state trained with a float64
# one. It started from the training's output chains (measurements/proj16x16-t0-nv4/chains_in.npz);
# weights/proj16x16-t0-nv4_spins.npz are the chains it ended with.
#
# `nngtn-measure --config` reads this file as it stands (run it from data/: paths are relative to data/);
# command-line options override it.

weights = "weights/proj16x16-t0-nv4.eqx"
Lx = 16
Ly = 16
nparticles = [112, 112]
U = 8.0
tprime = 0.0
nv = 4
symm = "flip0@flip1@spininverse"
chains_in = "measurements/proj16x16-t0-nv4/chains_in.npz"
nsamples = 8192
nsweeps = 64
thermal = 10240               # burn-in proposals a chain, from chains_in
sweeps = 1024                 # proposals a chain between sweeps
seed = 1
max_parallel = 128            # configurations a chunk per card, each evaluated at its 8 images
nref = 8
channels = "energy,dwave,spin,charge"
save_every = 4
dtype = "float32"
threshold = 0.05
delay_slots = 32
precision = "highest"         # every matmul at full float32 precision (no TF32)
{
 "nsweeps": 64,
 "E_per_site": -0.7601152088203662,
 "E_err": 1.0668707778864438e-05,
 "var_per_site": 0.012872233124966215,
 "var_err": 0.0002442152237415399,
 "Delta2_SC": 0.0001365353764568589,
 "Delta2_SC_err": 1.9608579032032695e-05,
 "Delta_SC": 0.011684835320057313,
 "r_max": 5.656854249492381,
 "n_far": 159,
 "M2_str": 0.013725388524736329,
 "M2_str_err": 1.0180920276325001e-05,
 "k_alpha": [
  [
   7,
   8
  ],
  [
   9,
   8
  ],
  [
   8,
   7
  ],
  [
   8,
   9
  ]
 ],
 "q_c": [
  [
   2,
   0
  ],
  [
   14,
   0
  ],
  [
   0,
   2
  ],
  [
   0,
   14
  ]
 ],
 "excluded_sweeps": [],
 "E_excluded_total": 0,
 "dwave_nonfinite_total": 0,
 "spin_nonfinite_total": 0
}
series Lx () int64 [16]
series Ly () int64 [16]
series nbar () float64 [0.875]
series nsamples () int64 [8192]
series thermal () int64 [10240]
series sweeps () int64 [1024]
series checkpoint () <U28 ['weights/proj16x16-t0-nv4.eqx']
series symm () <U23 ['flip0@flip1@spininverse']
series tprime () float64 [0.]
series chains_in () <U43 ['measurements/proj16x16-t0-nv4/chains_in.npz']
series F_keys (4096, 8) int32 [0 0 0]
series G_keys (1536, 5) int32 [0 0 0]
series ref_sites (8, 2) int64 [0 0 2]
series E_mean (64,) float64 [-194.56324496 -194.58315849 -194.5820022 ]
series E_sqr (64,) float64 [37857.86195003 37865.50946528 37866.2124029 ]
series E_excluded (64,) int64 [0 0 0]
series Czz (64, 256) float64 [ 0.19749784 -0.06768632  0.03431773]
series sz_site (64, 16, 16) float64 [-0.00097656  0.00012207 -0.00335693]
series Cnn (64, 256) float64 [ 0.19438362 -0.02456474 -0.00024986]
series n_site (64, 16, 16) float64 [0.87109375 0.87402344 0.87097168]
series Tpm (64, 8, 256) float64 [ 0.39221191 -0.09481142  0.01876473]
series Tmp (64, 8, 256) float64 [ 0.39416504 -0.09178889  0.01612673]
series spin_nonfinite (64,) int64 [0 0 0]
series F (64, 4096) float64 [0.25268555 0.08528771 0.01152545]
series G (64, 1536) float64 [0.43457031 0.43652344 0.13004445]
series dwave_nonfinite (64,) int64 [0 0 0]
series kept (64,) int64 [0 1 2]
series excluded (0,) float64 []
series bad_spins (0, 512) int8 []
series bad_meta (0, 4) int32 []
series chains_sweep () int32 [63]
chains_in bits (8192, 64) uint8 [ 84  16 147]
chains_in shape (2,) int64 [8192  512]
22:counts of excluded sweeps and samples and of non-finite terms, all zero in these measurements. The series were
54:weights/<state>_spins.npz   8192 equilibrated configurations (packed bits)
55:measurements/<state>/       config.toml (the measurement's settings, nngtn-measure input), series.npz (per-sweep
56:                            raw output), results.json (the numbers), chains_in.npz (start chains)
62:scripts/assemble.py         results.json from series.npz (CPU)
82:spins = ng.load_chains("weights/proj16x4-t0-nv4_spins.npz")
83:psi = state(spins[:16])                                   # psi.sign, psi.logabs
89:uv run python scripts/assemble.p
[... 246 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:17:53

````
command:
python3 -I /TOOLS/read_paper.py 2611.26604 | cut -c1-250 | tail -60; for w in FP32 8192 autocorr; do echo "== $w"; python3 -I /TOOLS/read_paper.py 2611.26604 --grep $w | cut -c1-500 | head -12; done
````

### TOOL RESULT  2026-12-29T01:17:54

````
cache file: /PAPERS/2611.26604.txt (1505 lines)
# Scalable Simulation of Strongly Correlated Fermions with Neural Gaussian Tensor Networks

arXiv:2611.26604 (fetched 2026-12-26)

## Abstract

Accurate simulations of strongly correlated electrons remain a central challenge in computational physics. We introduce neural-network Gaussian projected entangled-pair states (NN-GPEPS), which exploit the locally-entangled subspace of Gaussian state

Full text source: arxiv html

section headings:
   11: # Scalable Simulation of Strongly Correlated Fermions
   36: ###### Abstract
  229: ## Acknowledgments
  231: ###### Acknowledgements.
  239: ## Data and code availability
  243: ## References
  729: ## Appendix A Gaussian tensor network contraction
  866: ## Appendix B Neural-network architecture
  901: ## Appendix C Runtime benchmarks
  903: ### C.1 CNN and contraction costs
  984: ### C.2 Single- and double-precision contraction
 1045: ## Appendix D Optimization and measurements
 1047: ### D.1 Sampling and optimization
 1061: ### D.2 Training and measurements
 1196: ## Appendix E Evaluation after weight transfer
 1260: ## Appendix F Extrapolation
 1403: ## Appendix G Additional benchmarks and convergence
 1405: ### G.1 The $16\times 4$ benchmark
 1447: ### G.2 Convergence with $N_{v}$
== FP32
   97: During training, CNN products use TensorFloat-32 (TF32), while Gaussian tensor network contraction uses single (FP32) or double (FP64) precision. For final-state measurements, we use FP32 for both CNN products and Gaussian tensor network contraction. Optimization and measurement protocols are given 
  108: Amplitude cost.— We first benchmark the contraction of Gaussian tensor networks on periodic $L\times L$ lattices, with $N=L^{2}$. We take $N_{v}=3$, giving three virtual fermionic modes on each leg, and evaluate amplitudes for half-filled configurations using Gaussian tensor network contraction on o
  110: Nested-dissection Pfaffian elimination has a computational cost of $O(N^{3/2})$ at fixed $N_{v}$, compared with $O(N^{3})$ for a dense determinant or Pfaffian. The guiding lines in Fig. 2 show these asymptotic scalings. At $32\times 32$, Gaussian tensor network contraction has a cost comparable to d
  112: Figure 2: Time per amplitude for Gaussian PEPS contraction and dense determinant and Pfaffian evaluation on one A100 80GB GPU, for periodic $L\times L$ lattices with $N=L^{2}$ sites. GPEPS uses $N_{v}=3$ and FP32 contraction. Dense evaluations use fermix [ 6 ] with TF32$\times 3$ arithmetic. Dashed 
  185: Parameter transfer to the $32\times 32$ lattice.— Finally, we test a direct transfer from the $16\times 16$ to $32\times 32$ lattice using the unprojected $N_{v}=3$ and $4$ states. We reuse the learned CNN parameters without further optimization and evaluate each state without and with the symmetry 
  905: NN-GPEPS amplitude evaluation consists of constructing a configuration-dependent Gaussian tensor network with the CNN, followed by its contraction. We benchmark the CNN evaluation in TF32, Gaussian tensor network contraction in FP32, and the complete amplitude evaluation on A100-SXM4-80GB GPUs of NE
  913: Table C1: CNN, contraction and complete amplitude-evaluation times in microseconds, with batch size $B$, for the $N_{v}=3$ network on a Perlmutter A100 80GB GPU, as shown in Fig. C1 . The final column gives the CNN time divided by the complete evaluation time. The CNN runs in TF32 and the contractio
  950: Table C2 reports the floating-point operation count $F$ per contraction, the achieved throughput $F/t$ and the model FLOPs utilization $\mathrm{MFU}=F/(tP)$, where $P$ = 19.5 TFLOP/s is the A100’s peak FP32 throughput.
  952: Table C2: Floating-point operation counts, times per amplitude, achieved throughput and model FLOPs utilization (MFU) of Gaussian tensor network contraction on one Perlmutter A100 80GB GPU, at $N_{v}=3$ in FP32 with the batch sizes of Table C1 .
  986: We next compare FP32 and FP64 Gauss
[... 933 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:18:03

````
command:
cd /WORK/_blocks_r2_16/dl/tar1/data; cat > ../../../../PC-8300011/work/ser.py <<'E'
import numpy as np,sys
z=np.load(sys.argv[1]);N=256;Er=-0.760115*N
E=z['E_mean'];Q=z['E_sqr'];e=E-Er;v=Q-E**2
print('mean/site %.9f'%(E.mean()/N),'naive err %.3e'%(E.std(ddof=1)/8/N))
for b in (1,2,4,8): 
    x=E.reshape(-1,b).mean(1);print(b,'%.3e'%(x.std(ddof=1)/len(x)**.5/N),end='; ')
print();print('var/N per sweep:',np.round(v/N,5)[:64]);print('mean %.6f median %.6f'%(v.mean()/N,np.median(v)/N),'last sweep',v[63]/N,E[63]/N)
m2=(Q-2*Er*E+Er**2).mean();print('m2=%.6f*N'%(m2/N), 'expected white err %.3e'%((v.mean()/8192/64)**.5/N))
print('chains sweep',z['chains_sweep'],z['excluded'],z['kept'].size)
E
python3 -I ../../../../PC-8300011/work/ser.py measurements/proj16x16-t0-nv4/series.npz; cat /WORK/PC-8300011/work/t0.log | tail -2; sed -n 1047,1060p /PAPERS/2611.26604.txt | cut -c1-900;sed -n 1061,1080p /PAPERS/2611.26604.txt | cut -c1-1200
````

### TOOL RESULT  2026-12-29T01:18:03

````
mean/site -0.760115209 naive err 9.580e-06
1 9.580e-06; 2 1.053e-05; 4 1.067e-05; 8 8.136e-06; 
var/N per sweep: [0.01174 0.01134 0.01585 0.01211 0.0126  0.01329 0.01313 0.01196 0.01023
 0.01285 0.015   0.01339 0.01151 0.012   0.0128  0.01198 0.01255 0.01512
 0.01131 0.01396 0.01051 0.01184 0.01133 0.02327 0.01213 0.01293 0.01295
 0.01173 0.01335 0.01235 0.01388 0.01296 0.01063 0.01094 0.0158  0.0114
 0.01333 0.01442 0.01544 0.01124 0.01434 0.01274 0.01183 0.01481 0.01413
 0.01411 0.01197 0.01316 0.01157 0.01104 0.01225 0.01382 0.01109 0.01129
 0.01307 0.01635 0.01114 0.01323 0.01226 0.01543 0.01186 0.01188 0.01165
 0.01157]
mean 0.012871 median 0.012449 last sweep 0.011572200249105435 -0.7600860440725228
m2=0.012872*N expected white err 9.793e-06
chains sweep 63 [] 64
### D.1 Sampling and optimization

We use the mixed Metropolis sampler implemented in Quantax [ 4 ] , with equal probabilities for nearest-neighbor electron hops and site exchanges. Each update uses $8192$ configurations in a fixed $(N_{\uparrow},N_{\downarrow})$ sector, separated by $4N$ proposals per chain. Sampling follows the squared amplitude of the wavefunction being optimized.

We optimize the network with the Quantax implementation of AdamSR [ 4 ] , with first- and second-moment decay factors $\mu=0.95$ and $\beta=0.995$, respectively. The associated least-squares problems are solved using an adaptation of Quantax’s LSMR solver [ 4 , 12 ] with relative tolerance $10^{-4}$, absolute tolerance $0$ and at most $500$ iterations, without an explicit diagonal shift. Local energies entering the gradient are clipped to the sampled mean $\pm 5\sigma$, where $\sigma$ is their sampled standard deviation [ 15 ] .

We constrain the Euclidean norm of each parameter update [ 15 ] . At iteration $t$, the proposed update $\Delta\theta_{t}$ is rescaled as

$\Delta\theta_{t}\leftarrow\frac{C_{t}}{\max(C_{t},\|\Delta\theta_{t}\|_{2})}\,\Delta\theta_{t},\qquad C_{t}=\frac{C_{0}}{1+\max(t-t_{0},0)/T}.$

(17)

The norm bound remains at $C_{0}$ until iteration $t_{0}$, then decreases on the scale $T$. Updates whose norms lie below this bound are unchanged. A typical setting is $C_{0}=0.5$, $t_{0}=1000$ and $T=1500$, with tighter norm bounds and adjusted schedules for continued and projected optimization.

### D.2 Training and measurements

We first optimize without symmetry projection (U), then continue with the eight-image projection. Table D1 gives the training lengths and contraction settings, using the architectures of Appendix B . CNN products use TF32 during training.

Table D1: Training and contraction settings at $U/t=8$ and $1/8$ doping. U and P denote unprojected and symmetry-projected optimization, respectively. Training steps are listed as U + P, the $16\times 16$ states start from weights trained on $16\times 4$.

Lattice
$16\times 4$
$16\times 16$

$N_{v}$
$3$
$4$
$3$
$4$

Electrons $(N_{\uparrow},N_{\downarrow})$
$(28,28)$
$(28,28)$
$(112,112)$
Shell cwd was reset to /WORK/PC-8300011
````

### TOOL CALL Bash  2026-12-29T01:18:12

````
command:
cd /WORK/PC-8300011/work; sleep 200; cat /SCRATCH/task-output | cut -c1-220; tail -2 t0.log; uptime
````

### TOOL RESULT  2026-12-29T01:20:12

````
Command did not complete within its 120s timeout and was moved to the background (ID: bd1fczgc6). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-8300011; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-29T01:20:15

````
command:
cd /WORK/PC-8300011/work; cut -c1-220 /SCRATCH/task-output tail -2 t0.log; uptime; ls -la; free -g | sed -n 2p
````

### TOOL RESULT  2026-12-29T01:20:16

````
# exact check of the bounded Lanczos identities on a 2x3 Hubbard cluster (periodic in the long side), 2+2 electrons, U=8
import numpy as np, itertools
Ls=6;bonds=set()
/WORK/_blocks_r2_16/scripts/test1.cpp: In function ‘int main(int, char**)’:
/WORK/_blocks_r2_16/scripts/test1.cpp:2:43: error: ‘string’ is not a member of ‘std’
    2 | int main(int c,char**v){Net n;Plan P;std::string b=v[1];n.load((b+".w").c_str());P.load((b+".p").c_str());vector<uint8_t> S(8192*512);FILE*f=fopen((b+".s").c_str(),"rb");if(fread(S.data(),1,S.size(),f)!=S.size())
      |                                           ^~~~~~
/WORK/_blocks_r2_16/scripts/test1.cpp:2:1: note: ‘std::string’ is defined in header ‘<string>’; did you forget to ‘#include <string>’?
    1 | #include "ev.hpp"
  +++ |+#include <string>
    2 | int main(int c,char**v){Net n;Plan P;std::string b=v[1];n.load((b+".w").c_str());P.load((b+".p").c_str());vector<uint8_t> S(8192*512);FILE*f=fopen((b+".s").c_str(),"rb");if(fread(S.data(),1,S.size(),f)!=S.size())
/WORK/_blocks_r2_16/scripts/test1.cpp:2:65: error: ‘b’ was not declared in this scope
    2 | int main(int c,char**v){Net n;Plan P;std::string b=v[1];n.load((b+".w").c_str());P.load((b+".p").c_str());vector<uint8_t> S(8192*512);FILE*f=fopen((b+".s").c_str(),"rb");if(fread(S.data(),1,S.size(),f)!=S.size())
      |                                                                 ^
/bin/bash: line 79: ./test1: No such file or directory
 01:17:48 up 28 days,  2:28,  4 users,  load average: 3.30, 6.34, 15.61

 01:20:16 up 28 days,  2:30,  4 users,  load average: 32.14, 17.95, 18.64
total 44400
drwxrwxr-x 2 user user     4096 Dec 29 01:18 .
drwxrwxr-x 7 user user     4096 Dec 29 01:16 ..
-rw-rw-r-- 1 user user     1659 Dec 29 01:17 ksch.py
-rw-rw-r-- 1 user user   554996 Dec 29 01:17 nv4.p
-rw-rw-r-- 1 user user  4194304 Dec 29 01:17 nv4.s
-rw-rw-r-- 1 user user 40576836 Dec 29 01:17 nv4.w
-rwxrwxr-x 1 user user   107368 Dec 29 01:17 run
-rw-rw-r-- 1 user user      608 Dec 29 01:18 ser.py
-rw-rw-r-- 1 user user     2039 Dec 29 01:16 sym.py
-rw-rw-r-- 1 user user        0 Dec 29 01:17 t0.log
-rw-rw-r-- 1 user user        0 Dec 29 01:17 t0.txt
Mem:            1007         198         635           0         173         802
````

### TOOL CALL Bash  2026-12-29T01:20:16

````
command:
cd /WORK/_blocks_r2_16/dl/tar1/code/nngtn; wc -l *.py | tail -20; sed -n 25,175p state.py
````

### TOOL RESULT  2026-12-29T01:20:16

````
27 __init__.py
   181 io.py
   351 measure.py
   523 obs.py
   364 state.py
   126 system.py
   436 vmc.py
  2008 total
import jax.numpy as jnp
import numpy as np
from jax.typing import DTypeLike

from .pfaffian import recipe
from .pfaffian.tree import peps_layout

__all__ = ["NETWORKS", "NeuralGTN", "build_model", "make_state", "load_weights", "save_weights", "ResConvTrunk",
           "scale_residual_branches", "config_of_spins", "polar_pair"]


# ---- the trunk ----------------------------------------------------------------------------------------------------
class ResConvTrunk(eqx.Module):
    """quantax's `ResConv` with its scalar tail dropped: `s -> (channels, Lx, Ly)` features, one column per site,
    divided by `sqrt(nblocks + 1)`. Each block is RMSNorm -> gelu -> conv -> gelu -> conv, plus the residual.

    `pad_channels` runs the convolutions at a wider channel count than the parameters hold (zero-padded weights
    and feature map, the extra channels sliced off at the end; the RMSNorm divides by the real element count), so
    cuDNN's TF32 kernels see a friendlier shape. The parameters and the output are those of the `channels`-wide
    trunk."""

    nblocks: int = eqx.field(static=True)
    channels: int = eqx.field(static=True)
    pad_channels: int | None = eqx.field(static=True)
    layers: Tuple[Callable, ...]

    def __init__(self, nblocks: int, channels: int,
                 kernel_size: Union[int, Sequence[int]],
                 sublattice: Sequence[int] | None = None,
                 dtype: DTypeLike = jnp.float64,
                 pad_channels: int | None = None):
        from quantax.model import ResConv
        if pad_channels is not None and int(pad_channels) < int(channels):
            raise ValueError(f"pad_channels={pad_channels} is narrower than "
                             f"the trunk's {channels} channels")
        resconv = ResConv(nblocks, channels, kernel_size, sublattice=sublattice,
                          use_rmsnorm=True, dtype=dtype)
        self.layers = tuple(resconv.layers[:-2])
        self.nblocks = int(nblocks)
        self.channels = int(channels)
        self.pad_channels = None if pad_channels is None else int(pad_channels)

    def __call__(self, s: jax.Array) -> jax.Array:
        if self.pad_channels is not None:
            return self._padded(s)
        x = s
        for layer in self.layers:
            x = layer(x)
        return x / jnp.sqrt(self.nblocks + 1)

    def _padded(self, s: jax.Array) -> jax.Array:
        """The same trunk with every convolution run at `pad_channels`."""
        c, p = self.channels, self.pad_channels
        embedding, to_nbr, *blocks, to_orig = self.layers
        x = to_nbr(embedding(s))
        x = jnp.pad(x, ((0, p - c),) + ((0, 0),) * (x.ndim - 1))
        n_real = c * (x.size // p)
        for block in blocks:
            x = _padded_block(block, x, c, p, n_real)
        x = to_orig(x[:c])
        return x / jnp.sqrt(self.nblocks + 1)


def _padded_conv(conv, x: jax.Array, c: int, p: int) -> jax.Array:
    """`conv` (c -> c channels) applied to a `p`-channel map whose channels
    beyond `c` are zero, its weight and bias zero-padded to `p`."""
    w = conv.weight
    w = jnp.pad(w, ((0, p - c), (0, p - c)) + ((0, 0),) * (w.ndim - 2))
    if conv.bias is None:
        wide = eqx.tree_at(lambda m: m.weight, conv, w)
    else:
        b = jnp.pad(conv.bias, ((0, p - c),) + ((0, 0),) * (conv.bias.ndim - 1))
        wide = eqx.tree_at(lambda m: (m.weight, m.bias), conv, (w, b))
    return wide(x)


def _padded_block(block, x: jax.Array, c: int, p: int, n_real: int) -> jax.Array:
    """quantax's `_ConvBlock` (RMSNorm, gelu, conv1, gelu, conv2, residual) on
    the padded map. The norm is equinox's `RMSNorm` written out — the same
    float32-or-wider compute dtype and `eps` — with the mean of squares taken
    over the `n_real` real elements, the padded zeros adding nothing to the sum."""
    norm = block.norm
    if norm.use_weig
[... 3173 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:20:56

````
command:
cd /WORK/PC-8300011; python3 -I -c "import numpy,scipy,sys;print(sys.version.split()[0],numpy.__version__,scipy.__version__)"
cat > out/src/ref_amp.py <<'E'
# Independent double precision amplitude of the projected state (numpy only). No code is shared with ev.hpp.
# CNN by FFT, Pfaffian by block elimination of lattice rows, physical modes last in spin-block order.
import numpy as np
N=256;L=16;NV=4
def load(path):
    f=open(path,'rb');A=[]
    while True:
        try:A.append(np.load(f,allow_pickle=False))
        except (EOFError,ValueError):break
    return [np.asarray(a,float) for a in A]
def gelu(x):return 0.5*x*(1+np.tanh(np.sqrt(2/np.pi)*(x+0.044715*x**3)))
def conv(w,b,h): # cross-correlation, circular padding
    k=np.zeros(w.shape[:2]+(L,L))
    for a in range(3):
        for c in range(3):k[:,:,(a-1)%L,(c-1)%L]=w[:,:,a,c]
    K=np.conj(np.fft.rfft2(k)).reshape(w.shape[0],w.shape[1],-1).transpose(2,0,1)
    H=np.fft.rfft2(h);s=H.shape;H=H.reshape(s[0],s[1],-1).transpose(2,1,0)
    R=np.matmul(K,H).transpose(2,1,0).reshape(s[0],w.shape[0],s[2],s[3])
    return np.fft.irfft2(R,s=(L,L))+(0 if b is None else b.reshape(1,-1,1,1))
def cnn(A,x): # x (B,2,16,16) of 0/1 -> upper triangles (B,16,16,153)
    emb=A[1][:,:,0,0];h=emb[x[:,0]+2*x[:,1]].transpose(0,3,1,2);p=2;nb=(len(A)-3)//4
    for b in range(nb):
        g=gelu(h/np.sqrt((h**2).mean((1,2,3),keepdims=True)+1e-5));g=gelu(conv(A[p],A[p+1],g))
        last=b==nb-1;h=h+conv(A[p+2],None if last else A[p+3],g);p+=3 if last else 4
    h=h/np.sqrt(nb+1);assert p+2==len(A)
    return np.einsum('ec,bcij->bije',A[p][:,:,0,0],h)+A[p+1][:,0,0]
def pfsmall(M): # signed log Pfaffian, full row pivoting
    M=M.copy();n=len(M);s=1.;l=0.
    for k in range(0,n,2):
        j=k+1+np.argmax(np.abs(M[k,k+1:]))
        if j!=k+1:M[[k+1,j]]=M[[j,k+1]];M[:,[k+1,j]]=M[:,[j,k+1]];s=-s
        a=M[k,k+1];s*=np.sign(a);l+=np.log(abs(a))
        if k+2<n:u=M[k,k+2:]/a;v=M[k+1,k+2:].copy();M[k+2:,k+2:]+=np.outer(v,u)-np.outer(u,v)
    return s,l
UP,LE,PH,DN,RI=0,NV,2*NV,2*NV+2,3*NV+2;MS=4*NV+2;TRI=np.triu_indices(MS,1)
def pf_state(Zt,x):
    G=np.zeros((N,MS,MS));z=Zt.reshape(N,-1);G[:,TRI[0],TRI[1]]=z;G-=G.transpose(0,2,1)
    vm=[m for m in range(MS) if m not in(PH,PH+1)];nv=len(vm);D=nv*L
    phys=[(s,PH+sp) for sp in range(2) for s in range(N) if x[sp].ravel()[s]];P=len(phys)
    T=np.zeros((N*nv+P,)*2);ix=lambda s,m:s*nv+vm.index(m)
    for s in range(N):T[s*nv:(s+1)*nv,s*nv:(s+1)*nv]=G[s][np.ix_(vm,vm)]
    for i in range(L):
        for j in range(L):
            for t in range(NV):
                for p,q in((ix(i*L+j,UP+t),ix(i*L+(j+1)%L,DN+t)),(ix(i*L+j,RI+t),ix(((i+1)%L)*L+j,LE+t))):T[p,q]+=1;T[q,p]-=1
    for k,(s,m) in enumerate(phys):
        c=G[s][vm,m];T[s*nv:(s+1)*nv,N*nv+k]=c;T[N*nv+k,s*nv:(s+1)*nv]=-c
    for k,(s,m) in enumerate(phys):
        for k2,(s2,m2) in enumerate(phys):
            if s2==s and m!=m2:T[N*nv+k,N*nv+k2]=G[s][m,m2]
    sg,lg=1.,0.;act=[np.arange(r*D,(r+1)*D) for r in range(L)]+[np.arange(N*nv,N*nv+P)]
    for r in range(L+1):
        a=act[r];A=T[np.ix_(a,a)];s,l=pfsmall(A);sg*=s;lg+=l
        if r==L:break
        nb=sorted({q for q in(r+1,L-1,L) if q>r});J=np.concatenate([act[q] for q in nb]);B=T[np.ix_(a,J)]
        S=[email redacted](A,B);T[np.ix_(J,J)]+=0.5*(S-S.T)
    return sg,lg
def images(x): # 8 symmetry images of (2,16,16) with fermionic signs
    out=[]
    for g in range(8):
        y=x;s=1
        lab=np.arange(N).reshape(L,L)
        if g&1:lab=lab[::-1]
        if g&2:lab=lab[:,::-1]
        for sp in range(2):
            tgt=lab.ravel()[np.flatnonzero(x[sp].ravel())];s*=(-1)**int(np.sum(np.triu(tgt[:,None]>tgt[None],1)))
        if g&1:y=y[:,::-1]
        if g&2:y=y[:,:,::-1]
        if g&4:y=y[::-1] # sign (-1)^(112*112)=+1
        out.append((y.copy(),s))
    return out
def amp(A,x):
    im=images(x);Z=cnn(A,np.array([y for y,_ in im]).astype(int));r=[pf_state(Z[k],im[k][0]) for k in range(8)]
    m=max(l for _,l in r);q=sum(s*im[k][1]*np.exp(l-m) for k,(s,l) in enumerate(r));return np.sign(q),m+np.log(abs(q))
def eloc(A,x,U=8.,Er=-0.760115*256,pool=map): # local energy h psi/psi - Er, all hops
    js=[None]
    for sp in range(2):
        occ=x[sp].ravel()
        for i in np.flatnonzero(occ):
            a,b=divmod(int(i),L)
            for j in(((a+1)%L)*L+b,((a-1)%L)*L+b,a*L+(b+1)%L,a*L+(b-1)%L):
                if not occ[j]:js.append((sp,int(i),j,(-1)**int(occ[min(i,j)+1:max(i,j)].sum())))
    R=list(pool(_one,[(A,x,h) for h in js]));s0,l0=R[0];w=np.array([-h[3]*s*s0*np.exp(l-l0) for h,(s,l) in zip(js[1:],R[1:])])
    return U*(x[0]*x[1]).sum()+w.sum()-Er,np.abs(w).sum(),l0,s0,w,js[1:]
def _one(t):
    A,x,h=t;y=x.copy()
    if h:y=y.reshape(2,-1);y[h[0],h[1]]=0;y[h[0],h[2]]=1;y=y.reshape(2,L,L)
    return amp(A,y)
E
cat > work/tref.py <<'E'
import sys,time,numpy as np;sys.path.insert(0,sys.argv[1]);import ref_amp as r
A=r.load(sys.argv[2]);S=np.fromfile(sys.argv[3],np.uint8).reshape(-1,2,16,16)
for k in (0,1):
    t=time.time();print(k,r.amp(A,S[k].astype(int)),'%.1fs'%(time.time()-t),flush=True)
E
grep -h "^A [01] " ../_blocks_r2_16/runs/pilot.txt; time timeout 110 python3 -I work/tref.py out/src ../_blocks_r2_16/dl/tar1/data/weights/proj16x16-t0-nv4.eqx work/nv4.s; tail -2 work/t0.log; date -u
````

### TOOL RESULT  2026-12-29T01:20:57

````
3.12.9 2.3.4 1.16.3
A 0 742.87808632 742.77919508 -0.3027552 -0.3035113 37.9
A 1 743.02126953 742.92027364 -1.9999678 -2.0246289 37.9
Traceback (most recent call last):
  File "/WORK/PC-8300011/work/tref.py", line 4, in <module>
    t=time.time();print(k,r.amp(A,S[k].astype(int)),'%.1fs'%(time.time()-t),flush=True)
                          ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-8300011/out/src/ref_amp.py", line 73, in amp
    im=images(x);Z=cnn(A,np.array([y for y,_ in im]).astype(int));r=[pf_state(Z[k],im[k][0]) for k in range(8)]
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-8300011/out/src/ref_amp.py", line 23, in cnn
    g=gelu(h/np.sqrt((h**2).mean((1,2,3),keepdims=True)+1e-5));g=gelu(conv(A[p],A[p+1],g))
                                                                      ^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-8300011/out/src/ref_amp.py", line 18, in conv
    R=np.matmul(K,H).transpose(2,1,0).reshape(s[0],w.shape[0],s[2],s[3])
      ^^^^^^^^^^^^^^
ValueError: matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n?,k),(k,m?)->(n?,m?) (size 4 is different from 153)

real	0m0.179s
user	0m0.096s
sys	0m0.082s
chain 29 finished, 1 in this run, 175 s
chain 5 finished, 2 in this run, 176 s
Tue Dec 29 01:20:57 UTC 2026
````

### TOOL CALL Bash  2026-12-29T01:21:02

````
command:
cd /WORK/PC-8300011; sed -i 's/emb=A\[1\]\[:,:,0,0\]/emb=A[1][:,:,0,0].T/' out/src/ref_amp.py; time timeout 110 python3 -I work/tref.py out/src ../_blocks_r2_16/dl/tar1/data/weights/proj16x16-t0-nv4.eqx work/nv4.s; tail -1 work/t0.log; date -u
````

### TOOL RESULT  2026-12-29T01:21:17

````
0 (np.float64(1.0), np.float64(742.8780748088595)) 7.6s
1 (np.float64(-1.0), np.float64(743.0213065904286)) 7.5s

real	0m15.250s
user	0m13.063s
sys	0m2.174s
chain 27 finished, 10 in this run, 206 s
Tue Dec 29 01:21:17 UTC 2026
````

### TOOL CALL Bash  2026-12-29T01:21:37

````
command:
cd /WORK/PC-8300011/work; cat > coef.py <<'E'
exec(open('/WORK/PC-8300011/work/sym.py').read().split("print('corr e,ey'")[0])
q=np.load(B+'dl/tar1/data/measurements/proj16x16-t0-nv4/series.npz');Es=q['E_mean']-Er;Q2=q['E_sqr']-2*Er*q['E_mean']+Er**2
m1=Es.mean();m2=Q2.mean();print('m1/N %.4e m2/N %.6f'%(m1/N,m2/N),'corr per sweep',np.corrcoef(Es,Q2)[0,1])
def ext(b1,b2,bl=4):x=(b1*Es+b2*Q2).reshape(-1,bl).mean(1);return x.std(ddof=1)/len(x)**.5/N
W=W0*S*Z[:,None];rng=np.random.default_rng(1)
soft=lambda c:(lambda t:t/np.sqrt(1+(t/c)**2))
for nm,a,F in (('soft8 -.03',-.03,soft(8)),('lin -.03',-.03,lambda t:t),('lin -.04',-.04,lambda t:t)):
    fe=F(e);A=e+2*a*fe*e+a*a*fe*((V-Er)*fe+(W*F(Y)).sum(1));BB=(1+a*fe)**2;r0=A.mean()/BB.mean();h=A-r0*BB
    for cv in (1,2):
        X=np.array([e-m1,e*e-m2][:cv]).T;b=np.linalg.lstsq(X-X.mean(0),h-h.mean(),rcond=None)[0];nu=A-X@b;r=nu.mean()/BB.mean();s=(nu-r*BB).std()/BB.mean()/N
        bb=[]
        for _ in range(200):
            i=rng.integers(0,n,n);bb.append(np.linalg.lstsq(X[i]-X[i].mean(0),h[i]-h[i].mean(),rcond=None)[0])
        b2=b[1] if cv>1 else 0
        x=ext(b[0],b2);sg=np.hypot(s/2532**.5,x);print(nm,'cv',cv,'b',b,'+-',np.std(bb,0),'E %.6f s1 %.5f ext %.2e (bl8 %.2e, bl1 %.2e) E+3s at 2532 %.6f'%((r+Er)/N,s,x,ext(b[0],b2,8),ext(b[0],b2,1),(r+Er)/N+3*sg))
E
python3 -I coef.py; tail -1 t0.log; grep ^X t0.txt | sort -k2n | head -4; grep ^E t0.txt | awk '{s+=$3}END{print NR,s}'; grep -c ^N t0.txt; date -u
````

### TOOL RESULT  2026-12-29T01:21:37

````
m1/N -2.0882e-07 m2/N 0.012872 corr per sweep -0.23883139921672758
soft8 -.03 cv 1 b [1.02629636] +- [0.02722471] E -0.760505 s1 0.00196 ext 1.09e-05 (bl8 8.35e-06, bl1 9.83e-06) E+3s at 2532 -0.760383
soft8 -.03 cv 2 b [ 1.00640634 -0.02666761] +- [0.00912857 0.00203356] E -0.760536 s1 0.00121 ext 1.39e-05 (bl8 1.10e-05, bl1 1.29e-05) E+3s at 2532 -0.760453
lin -.03 cv 1 b [1.03389802] +- [0.14005629] E -0.760677 s1 0.00665 ext 1.10e-05 (bl8 8.41e-06, bl1 9.90e-06) E+3s at 2532 -0.760279
lin -.03 cv 2 b [ 0.97066894 -0.0847746 ] +- [0.06112387 0.02049121] E -0.760776 s1 0.00449 ext 2.17e-05 (bl8 1.91e-05, bl1 2.46e-05) E+3s at 2532 -0.760501
lin -.04 cv 1 b [1.04181607] +- [0.20779976] E -0.760801 s1 0.01071 ext 1.11e-05 (bl8 8.48e-06, bl1 9.98e-06) E+3s at 2532 -0.760162
lin -.04 cv 2 b [ 0.94933617 -0.12399273] +- [0.11396643 0.03938573] E -0.760946 s1 0.00796 ext 2.75e-05 (bl8 2.52e-05, bl1 3.36e-05) E+3s at 2532 -0.760465
chain 10 finished, 17 in this run, 224 s
X 0 742.87807966 -0.304726114 112 318.836858036 684 25 1 0 0
X 1 743.02128142 -1.996078322 72 327.115938885 662 58 1 0 0
X 2 756.20676292 0.113376389 48 249.440616827 686 24 1 0 0
X 3 746.54192093 -0.898529189 88 291.478917294 698 16 1 0 0
17 3431
17
Tue Dec 29 01:21:37 UTC 2026
````

### TOOL CALL Bash  2026-12-29T01:21:40

````
command:
cd /WORK/PC-8300011; cat > work/eloc.py <<'E'
# full local energies with the independent evaluator, parallel over hops
import sys,time,numpy as np,multiprocessing as mp
sys.path.insert(0,sys.argv[1]);import ref_amp as r
A=r.load(sys.argv[2]);S=np.fromfile(sys.argv[3],np.uint8).reshape(-1,2,16,16);G={}
def one(h):
    y=G['x'].copy()
    if h:y=y.reshape(2,-1);y[h[0],h[1]]=0;y[h[0],h[2]]=1;y=y.reshape(2,16,16)
    return r.amp(A,y)
for k in map(int,sys.argv[5:]):
    G['x']=S[k].astype(int);t=time.time()
    with mp.Pool(int(sys.argv[4])) as p:o=r.eloc(A,G['x'],pool=lambda f,L:p.map(one,[q[2] for q in L],chunksize=1))
    print(k,'e %.9f Z %.6f log %.8f nh %d  %.0fs'%(o[0],o[1],o[2],len(o[4]),time.time()-t),flush=True)
E
sed -n 1,60p ../_blocks_r2_16/scripts/ed.py | tail -32 | cut -c1-230
````

### TOOL RESULT  2026-12-29T01:21:40

````
Ls=6;bonds=set()
for i in range(2):
    for j in range(3):
        s=i*3+j;bonds.add(tuple(sorted((s,i*3+(j+1)%3))));bonds.add(tuple(sorted((s,((i+1)%2)*3+j))))
C=list(itertools.combinations(range(Ls),2));ix={c:k for k,c in enumerate(C)};m=len(C);T=np.zeros((m,m))
for c in C:
    for a,b in bonds:
        for p,q in((a,b),(b,a)):
            if p in c and q not in c:
                sg=(-1)**sum(min(p,q)<x<max(p,q) for x in c);d=tuple(sorted(set(c)-{p}|{q}));T[ix[d],ix[c]]-=sg
U=np.diag([8.0*len(set(a)&set(b)) for a in C for b in C]);H=np.kron(T,np.eye(m))+np.kron(np.eye(m),T)+U
w,v=np.linalg.eigh(H);rng=np.random.default_rng(0);psi=v[:,0]+0.15*rng.normal(size=m*m)/m
p=psi**2/(psi@psi);E0=psi@H@psi/(psi@psi);Er=E0+0.01;h=H-Er*np.eye(m*m);e=h@psi/psi
for c,a in((6,-.04),(1.5,-.2),(1e9,-.04)):
    f=e/np.sqrt(1+(e/c)**2);phi=(1+a*f)*psi;ex=phi@H@phi/(phi@phi)
    R=h*psi[None,:]/psi[:,None];hf=R@f;A=p@(e+2*a*f*e+a*a*f*hf);B=p@(1+a*f)**2
    off=R-np.diag(np.diag(R));Z=np.abs(off).sum(1);t=np.tanh(e);zm=p@((off*(t[:,None]-t[None,:])).sum(1))
    # the sampled neighbour estimator: E over y with prob |w|/Z of Z*sign(w)*f(y)
    P=np.abs(off)/Z[:,None];samp=np.diag(R)*f+(P*Z[:,None]*np.sign(off)*f[None,:]).sum(1)
    print('c=%g a=%g exact %.12f identity diff %.1e sampled-kernel diff %.1e zero-mean control %.1e base %.6f gs %.6f min(1+af) %.3f'%(c,a,ex,Er+A/B-ex,np.abs(samp-hf).max(),zm,E0,w[0],(1+a*f).min()))
z=np.load('../dl/tar1/data/measurements/proj16x16-t0-nv4/chains_in.npz')['bits'];s=np.load('../dl/tar1/data/weights/proj16x16-t0-nv4_spins.npz')['bits']
u=lambda b:np.unpackbits(b,axis=1)[:,:512].astype(np.float32)
A,B=u(z),u(s);print('N check',set(A[:,:256].sum(1)),set(B[:,256:].sum(1)));ov=(A*B).sum(1);print('same-index overlap %.2f vs shifted-index overlap %.2f (sd of one %.2f)'%(ov.mean(),(A*np.roll(B,1,0)).sum(1).mean(),ov.std()))
print('double occupancy/site chains_in %.5f+-%.5f spins %.5f'%((A[:,:256]*A[:,256:]).sum(1).mean()/256,(A[:,:256]*A[:,256:]).sum(1).std()/256/90.5,(B[:,:256]*B[:,256:]).sum(1).mean()/256),'duplicates in spins',8192-len(np.unique(s
print('--- near-node limit: one amplitude psi(x0)=eps; fourth moment of e (needed for the linear state) against second moment of the bounded estimator')
x0=int(np.argmax(np.abs(H-np.diag(np.diag(H))).sum(1)))
for eps in (1e-2,1e-3,1e-4,1e-5):
    q=psi.copy();q[x0]=eps*np.abs(psi).max();p=q**2/(q@q);e=h@q/q;R=h*q[None,:]/q[:,None];Z=np.abs(R-np.diag(np.diag(R))).sum(1);V=np.diag(R);a=-.04
    def second(f): # exact second moment of A with one drawn neighbour
        P=np.abs(R-np.diag(V))/Z[:,None];sg=np.sign(R-np.diag(V));A=(e+2*a*f*e)[:,None]+a*a*f[:,None]*(V*f)[:,None]+a*a*f[:,None]*Z[:,None]*sg*f[None,:];return (p[:,None]*P*A**2).sum()
    c=2.0;f=e/np.sqrt(1+(e/c)**2);Kc=3*((1+2*abs(a)*c)**2*(p@e**2)+(a*c)**4*(p@V**2+p@Z**2))
    print('eps %.0e  max|e| %.1e  E[e^4] %.2e  E[A^2] linear %.2e  bounded %.4f <= bound %.3f ; E[Z^2] %.2f <= %.0f'%(eps,np.abs(e).max(),p@e**4,second(e),second(f),Kc,p@Z**2,np.abs(H-np.diag(np.diag(H))).sum(1).max()**2))
````

### TOOL CALL Bash  2026-12-29T01:22:05

````
command:
cd /WORK/PC-8300011; python3 -I - <<'E'
p='out/src/run.cpp';s=open(p).read()
s=s.replace('%d %d %d %d %d\\n",k,R.l0','%d %d %d %d %d %.1e\\n",k,R.l0').replace('K_,nt,na);out+=ln;','K_,nt,na,sw?fabs(l-R.l0):0.);out+=ln;')
open(p,'w').write(s)
E
grep -c 'sw?fabs' out/src/run.cpp; g++ -O3 -march=native -fopenmp -funroll-loops out/src/run.cpp -o work/run2
cat > out/protocol.md <<'E'
# Protocol, fixed before any new chain was run

Block H10 of PC-4354. Periodic 16x16 lattice, t=1, t'=0, U=8, 112+112 electrons, N=256.

- Base function psi: published state `proj16x16-t0-nv4` (SHA-256 b3f30b14f474b9ef3f20b30ab2d3e43631c8b3744048ea3ccb01de1980e2a73c), with its own activation (tanh form of GELU).
- Eref = -0.760115*256, h = H - Eref, e(x) = (h psi)(x)/psi(x), f(e) = e/sqrt(1+(e/8)^2).
- State: phi(x) = (1 - 0.03 f(e(x))) psi(x). It is one fixed function.
- Start configurations: public chains 6926 to 8191 (1266 chains). No earlier result used them.
- Pass A: 3 own Metropolis sweeps per chain (224 proposals each, one of 224 electrons and one of 4 directions, both uniform, a blocked move is a rejection, acceptance min(1, psi'^2/psi^2)), then one measurement. Seed 2026122901.
- Pass B: 1 more sweep from the last configuration of pass A, then a second measurement. Seed 2026122902.
- Both passes are always run in full: 2532 measurements. No energy is looked at before pass B has ended.
- Measurement: e(x) over all hops, and K neighbours y drawn with probability |w_xy|/Z(x). K = 1, 3, 6, 12, 20 for |e| below 2, 3, 4, 6 and above.
- A = e + 2a f e + a^2 f(x) [(V-Eref) f(x) + mean over draws of Z sign(w) f(y)], B = (1+a f)^2, a = -0.03.
- PRIMARY: E1 = Eref + mean(A - b1 (e-m1))/mean(B), b1 = 1.0263, m1 = mean energy of the published measurement minus Eref.
- SECOND: also - b2 (e^2-m2), with b1 = 1.0064, b2 = -0.02667, m2 = second moment of the published measurement about Eref.
- m1 and m2 come from the 64 published sweeps (`series.npz`). Their joint error is the standard error of the fixed combination b1 e + b2 e^2 over 16 blocks of 4 sweeps: 1.09e-5 (primary) and 1.39e-5 (second) per site.
- Statistical error: linearised ratio with the two measurements of one chain averaged first (1266 independent units), added in quadrature to the outside error.
- PRIMARY passes if E1/256 + 3 sigma < -0.7603. SECOND passes if E2/256 + 3 sigma < -0.7604.
- Reported without pass or fail: the raw value without outside input, the linear states a = -0.03 and a = -0.04 from the same samples with controls (b1, b2) = (0.9707, -0.08477) and (0.9493, -0.12399), and the difference of the last one from the published -0.76072(13).
- The coefficients were fitted only on the public archive of #9755 (chains 0 to 6911).
E
tail -1 work/t0.log; grep ^E work/t0.txt | wc -l; grep ^E work/t0.txt | sort -k3n | tail -2; date -u; ps aux | grep -c "[.]/run nv4"
````

### TOOL RESULT  2026-12-29T01:22:07

````
1
chain 8 finished, 22 in this run, 253 s
22
E 7 238
E 8 253
Tue Dec 29 01:22:07 UTC 2026
2
````

### TOOL CALL Bash  2026-12-29T01:22:17

````
command:
cd /WORK/PC-8300011/work; (OMP_NUM_THREADS=20 setsid nohup ./run2 nv4 100 20 t1.txt 7 1 > t1.log 2>&1 &) ; cat > ../notes.md <<'E'
# notes (session start 2026-12-29 01:14 UTC)
- Data/code of the plan live in ../_blocks_r2_16 (scripts, runs, dl). Copied weights nv4.{w,s,p} to work/.
- Design change vs plan: own MH moves before each measurement (3 sweeps, then 1), 2 measurements x 1266 chains, D1/D2 controls dropped (no variance gain), e2 kept as second estimator. out/protocol.md is frozen.
- Reviewer objection m2: settled. series.npz of upstream: public chains = sweep 63, its own FP32 var/N 0.01157, the 64-sweep mean 0.01287 (median 0.01245, range 0.0102-0.0233). So 0.0117 of #9755 = sweep fluctuation, not FP32 noise. (work/ser.py)
- Independent numpy amplitude out/src/ref_amp.py (FFT conv + row-block Pfaffian, double): log|psi| chains 0,1 agree with C++ to 1.2e-5, 3.7e-5, signs agree.
- Speed: ~100 core-s per local energy, 30 threads.
- NEXT: pass A (job), DONE WAITING, pass B (job), DONE WAITING, then analysis, verify.py, write-up.
E
cat > ../out/log.md <<E
# Log (UTC)
- 2026-12-29 01:14: start. Read the plan, the prior-work search and the report. Public issue search: only #9755 on block H10.
- 2026-12-29 01:20: independent numpy amplitude agrees with the C++ evaluator on two chains (1.2e-5 and 3.7e-5 in log amplitude).
- $(date -u '+%F %H:%M'): protocol fixed (\`protocol.md\`), sha256 $(sha256sum ../out/protocol.md | cut -c1-64).
E
python3 -I /TOOLS/list_issues.py PC-4354 | grep -c "H10)"; sed -n 1061,1195p /PAPERS/2611.26604.txt | grep -n -i "proposals\|batches\|error\|blocking\|delay" | cut -c1-900 | head
````

### TOOL RESULT  2026-12-29T01:22:19

````
1
23:Proposals between samples
41:Delay slots per child
53:When no pivot passes the relative threshold of Algorithm A , the corresponding modes are delayed and eliminated at the parent node. Because the GPU implementation uses fixed-size arrays, each parent node reserves a fixed number of delay slots for each child; we refer to this number as the delay capacity.
54:A sampled configuration is dropped from the energy and gradient estimates of an update when one of its connected configurations exceeds the delay capacity.
55:All reported energies and correlations are measured at fixed neural parameters with FP32 CNN products and FP32 Gaussian tensor network contraction for both sampling and observable evaluation. Table D2 lists the measurement settings. A configuration whose contraction exceeds the delay capacity is assigned zero amplitude, both when proposed by the sampler and when it enters a local estimator, so that sampling and evaluation refer to the same state and the measured energy is its variational energy. In the reported measurements no configuration exceeded the capacity. Statistical uncertainties are the largest block-jackknife standard errors obtained with blocks of $1$, $2$, $4$ and $8$ consecutive measurement batches.
96:Delay slots per child
104:Equilibration proposals per chain
112:Proposals between batches
120:Measurement batches
````

### TOOL CALL Bash  2026-12-29T01:22:36

````
command:
cd /WORK/PC-8300011/work; ps -eo comm,nlwp,etime | grep -E "^run2? "; tail -1 t0.log; (OPENBLAS_NUM_THREADS=1 setsid nohup python3 -I eloc.py ../out/src ../../_blocks_r2_16/dl/tar1/data/weights/proj16x16-t0-nv4.eqx nv4.s 9 0 > eloc.log 2>&1 &)
cat > lem.py <<'E'
# exact rational check of L1, L2 on the 2x3 cluster (periodic), 2+2 electrons, arbitrary rational psi and f
import itertools,random
from fractions import Fraction as Q
def cluster(asym=False):
    S=6;b=set()
    for i in range(2):
        for j in range(3):s=3*i+j;b|={tuple(sorted((s,3*i+(j+1)%3))),tuple(sorted((s,3*((i+1)%2)+j)))}
    C=list(itertools.combinations(range(S),2));T={}
    for c in C:
        for p,q in list(b)+[(q,p) for p,q in b]:
            if p in c and q not in c:T[(tuple(sorted((set(c)-{p})|{q})),c)]=-(-1)**sum(min(p,q)<x<max(p,q) for x in c)
    st=[(a,c) for a in C for c in C];ix={s:k for k,s in enumerate(st)};H=[{} for _ in st]
    for (a,c),k in ix.items():
        H[k][k]=Q(8*len(set(a)&set(c)))
        for d in C:
            if (d,a) in T:H[k][ix[(d,c)]]=Q(T[(d,a)])
            if (d,c) in T:H[k][ix[(a,d)]]=Q(T[(d,c)])
    if asym:k=next(iter(j for j in H[0] if j));H[0][k]*=2
    return H
def lemmas(H,seed):
    r=random.Random(seed);n=len(H);psi=[Q(r.choice((-1,1))*r.randint(1,40),17) for _ in range(n)];f=[Q(r.randint(-60,60),8) for _ in range(n)];F=[Q(r.randint(-9,9)) for _ in range(n)];a=Q(-3,100);Er=Q(-19,7)
    app=lambda v:[sum(x*v[j] for j,x in H[k].items())-Er*v[k] for k in range(n)]
    nn=sum(x*x for x in psi);hp=app(psi);hf=app([f[k]*psi[k] for k in range(n)]);phi=[(1+a*f[k])*psi[k] for k in range(n)]
    E=sum(x*y for x,y in zip(phi,app(phi)))/sum(x*x for x in phi)
    e=[hp[k]/psi[k] for k in range(n)];A=sum(psi[k]**2*(e[k]+2*a*f[k]*e[k]+a*a*f[k]*hf[k]/psi[k]) for k in range(n))/nn;B=sum(psi[k]**2*(1+a*f[k])**2 for k in range(n))/nn
    l2=sum(psi[k]**2*sum(x*psi[j]/psi[k]*(F[k]-F[j]) for j,x in H[k].items()) for k in range(n))/nn
    return E==A/B,l2==0
if __name__=='__main__':
    H=cluster();print([lemmas(H,s) for s in range(3)],'negative control',lemmas(cluster(True),0))
E
time python3 -I lem.py; tail -1 t1.log
````

### TOOL RESULT  2026-12-29T01:22:36

````
run               30       04:48
run2              20       00:19
chain 24 finished, 24 in this run, 283 s
[(True, True), (True, True), (True, True)] negative control (False, False)

real	0m0.107s
user	0m0.099s
sys	0m0.009s
````

### TOOL CALL Bash  2026-12-29T01:23:26

````
command:
cd /WORK/PC-8300011; mkdir -p out/data; cat > work/mkser.py <<'E'
import numpy as np,sys
z=np.load(sys.argv[1]);f=open(sys.argv[2],'w');f.write('sweep,E_mean,E_sqr\n')
for k in range(64):f.write('%d,%r,%r\n'%(k,float(z['E_mean'][k]),float(z['E_sqr'][k])))
E
python3 -I work/mkser.py ../_blocks_r2_16/dl/tar1/data/measurements/proj16x16-t0-nv4/series.npz out/data/upstream_series.csv; head -2 out/data/upstream_series.csv
cat > out/verify.py <<'E'
#!/usr/bin/env python3
# Checker. Usage: python3 -I verify.py            (all claims, stored data only)
#                 python3 -I verify.py WEIGHTS    (also re-evaluates stored amplitudes from proj16x16-t0-nv4.eqx)
# Test runs may set other pass files: python3 -I verify.py --passes A B
import sys,os,csv,math,itertools,random,hashlib
from fractions import Fraction as Q
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));N=256;L=16;ER=-0.760115*N;FAIL=[]
def claim(k,ok,txt):
    print('CLAIM %d: %s  %s'%(k,'PASS' if ok else 'FAIL',txt),flush=True)
    if not ok:FAIL.append(k)
# ---------- claim 1: exact identities on a small cluster, rational arithmetic
def cluster(asym=False):
    S=6;b=set()
    for i in range(2):
        for j in range(3):s=3*i+j;b|={tuple(sorted((s,3*i+(j+1)%3))),tuple(sorted((s,3*((i+1)%2)+j)))}
    C=list(itertools.combinations(range(S),2));T={}
    for c in C:
        for p,q in list(b)+[(q,p) for p,q in b]:
            if p in c and q not in c:T[(tuple(sorted((set(c)-{p})|{q})),c)]=-(-1)**sum(min(p,q)<x<max(p,q) for x in c)
    st=[(a,c) for a in C for c in C];ix={s:k for k,s in enumerate(st)};H=[{} for _ in st]
    for (a,c),k in ix.items():
        H[k][k]=Q(8*len(set(a)&set(c)))
        for d in C:
            if (d,a) in T:H[k][ix[(d,c)]]=Q(T[(d,a)])
            if (d,c) in T:H[k][ix[(a,d)]]=Q(T[(d,c)])
    if asym:k=next(j for j in H[0] if j);H[0][k]*=2
    return H
def lemmas(H,seed):
    r=random.Random(seed);n=len(H);psi=[Q(r.choice((-1,1))*r.randint(1,40),17) for _ in range(n)];f=[Q(r.randint(-60,60),8) for _ in range(n)];F=[Q(r.randint(-9,9)) for _ in range(n)];a=Q(-3,100);Er=Q(-19,7)
    app=lambda v:[sum(x*v[j] for j,x in H[k].items())-Er*v[k] for k in range(n)]
    nn=sum(x*x for x in psi);hp=app(psi);hf=app([f[k]*psi[k] for k in range(n)]);phi=[(1+a*f[k])*psi[k] for k in range(n)]
    E=sum(x*y for x,y in zip(phi,app(phi)))/sum(x*x for x in phi)
    e=[hp[k]/psi[k] for k in range(n)];A=sum(psi[k]**2*(e[k]+2*a*f[k]*e[k]+a*a*f[k]*hf[k]/psi[k]) for k in range(n))/nn;B=sum(psi[k]**2*(1+a*f[k])**2 for k in range(n))/nn
    l2=sum(psi[k]**2*sum(x*psi[j]/psi[k]*(F[k]-F[j]) for j,x in H[k].items()) for k in range(n))/nn
    return E==A/B,l2==0
def l3(): # one amplitude goes to zero: second moment of A with one drawn neighbour against the L3 bound
    H=cluster();n=len(H);M=np.zeros((n,n))
    for k in range(n):
        for j,x in H[k].items():M[k,j]=float(x)
    w,v=np.linalg.eigh(M);rg=np.random.default_rng(0);p0=v[:,0]+0.15*rg.normal(size=n)/15;x0=int(np.argmax(np.abs(M-np.diag(np.diag(M))).sum(1)));Er=w[0]+.1;out=[]
    for eps in (1e-2,1e-4,1e-6):
        q=p0.copy();q[x0]=eps*abs(p0).max();p=q*q/(q@q);R=(M-Er*np.eye(n))*q[None]/q[:,None];e=R.sum(1);V=np.diag(R);O=R-np.diag(V);Z=np.abs(O).sum(1);a,c=-.03,2.;r=[]
        for f in (e/np.sqrt(1+(e/c)**2),e):
            A=(e+2*a*f*e)[:,None]+a*a*f[:,None]*((V*f)[:,None]+Z[:,None]*np.sign(O)*f[None]);r.append((p[:,None]*np.abs(O)/Z[:,None]*A*A).sum())
        row=np.abs(M-np.diag(np.diag(M))).sum(1).max()
        bd=3*((1+2*abs(a)*c)**2*(p@e**2)+(a*a*c*c)**2*(p@V**2)+(a*a*c*c)**2*row**2);out.append((r[0],bd,r[1]))
    return out
def check1():
    H=cluster();ok=all(lemmas(H,s)==(True,True) for s in range(5));bad=lemmas(cluster(True),0)==(False,False);t=l3()
    ok3=all(b<=c for b,c,_ in t)
    for eps,(b,c,l) in zip(('1e-2','1e-4','1e-6'),t):print('  smallest amplitude %s: second moment bounded state %.4f, L3 bound %.2f, linear state %.3e'%(eps,b,c,l))
    claim(1,ok and bad and ok3,'L1 and L2 hold exactly (rational arithmetic) on a 225-state cluster for 5 random psi and f, a non-symmetric matrix breaks both (negative control), the L3 bound holds numerically as one amplitude goes to 0. The general statements rest on proof.md')
# ---------- published series
def series():
    r=[(float(t['E_mean'])-ER,float(t['E_sqr'])-2*ER*float(t['E_mean'])+ER**2,float(t['E_sqr'])-float(t['E_mean'])**2) for t in csv.DictReader(open(os.path.join(HERE,'data','upstream_series.csv')))];r=np.array(r);return r[:,0],r[:,1],r[:,2]
def ext(E,Q2,b1,b2,bl=4):x=(b1*E+b2*Q2).reshape(-1,bl).mean(1);return x.std(ddof=1)/math.sqrt(len(x))
# ---------- stored run
def unhex(h):return np.array([int(c)>>s&1 if c.isdigit() else (ord(c)-87)>>s&1 for c in h for s in (3,2,1,0)],np.int64).reshape(2,N)
def read(fn):
    D={}
    for l in open(fn):
        t=l.split()
        if t[0]=='C':D[int(t[1])]=dict(x=unhex(t[2]),n=[])
        elif t[0]=='X':D[int(t[1])]['X']=[float(v) for v in t[2:]]
        elif t[0]=='N':D[int(t[1])]['n'].append([float(v) for v in t[2:]])
    return D
def K_(e):e=abs(e);return 1 if e<2 else 3 if e<3 else 6 if e<4 else 12 if e<6 else 20
def nn(i):a,b=divmod(i,L);return (((a+1)%L)*L+b,((a-1)%L)*L+b,a*L+(b+1)%L,a*L+(b-1)%L)
def integrity(D):
    for c,d in D.items():
        x=d['x'];l0,e,V,Z,nh,npos,K,nt,na,dl=d['X']
        if list(x.sum(1))!=[112,112] or V!=8*(x[0]*x[1]).sum() or K!=K_(e) or len(d['n'])!=K or dl>1e-9:return 'chain %d header'%c
        if nh!=sum(int(x[s,i]*(1-x[s,j])) for s in (0,1) for i in range(N) for j in nn(i)):return 'chain %d hops'%c
        for sp,i,j,w,ey,Vy,Zy,ly in d['n']:
            sp,i,j=int(sp),int(i),int(j)
            if not(x[sp,i]==1 and x[sp,j]==0 and j in nn(i)):return 'chain %d neighbour'%c
            y=x.copy();y[sp,i]=0;y[sp,j]=1
            if Vy!=8*(y[0]*y[1]).sum() or abs(w)>Z or abs(math.log(abs(w))-(ly-l0))>2e-5:return 'chain %d weight'%c
    return ''
soft=lambda c:(lambda t:t/np.sqrt(1+(t/c)**2));lin=lambda t:np.asarray(t)*1.
def terms(D,F,a): # per chain A, B, e
    o=[]
    for c in sorted(D):
        d=D[c];_,e,V,Z=d['X'][:4];n=np.array(d['n']);f=float(F(e));hf=(V-ER)*f+Z*np.mean(np.sign(n[:,3])*F(n[:,4]));o.append((e+2*a*f*e+a*a*f*hf,(1+a*f)**2,e))
    return np.array(o)
def estimate(T,b1,b2,m1,m2,x): # T: list of passes. The measurements of one chain are averaged first.
    nu=np.mean([t[:,0]-b1*(t[:,2]-m1)-b2*(t[:,2]**2-m2) for t in T],0);B=np.mean([t[:,1] for t in T],0);r=nu.mean()/B.mean();s=(nu-r*B).std(ddof=1)/B.mean()/math.sqrt(len(nu));return (r+ER)/N,s/N,math.hypot(s,x)/N
def up(x,k=6):return math.ceil(x*10**k-1e-9)/10**k
def main():
    arg=sys.argv[1:];pf=[os.path.join(HERE,'runs','passA.txt'),os.path.join(HERE,'runs','passB.txt')];full=True
    if arg[:1]==['--passes']:pf=arg[1:3];arg=arg[3:];full=False
    check1()
    E,Q2,v=series();m1,m2=E.mean(),Q2.mean()
    ok=abs((m1+ER)/N+0.7601152)<5e-8 and abs(v.mean()/N-0.012872)<1e-6 and abs(v[63]/N-0.011572)<1e-6
    claim(2,ok,'published series: E/N = %.7f, var/N = %.6f over 64 sweeps, last sweep (the public chains) %.6f, range %.4f to %.4f'%((m1+ER)/N,v.mean()/N,v[63]/N,v.min()/N,v.max()/N))
    P=[read(f) for f in pf];ids=list(range(6926,8192)) if full else sorted(P[0]);msg=[integrity(p) for p in P];same=all(sorted(p)==ids for p in P);dist=len({p[c]['x'].tobytes() for p in P for c in p})
    e=np.array([[p[c]['X'][1] for c in ids] for p in P]);n=len(ids);me=e.mean(0);z1=(me.mean()-m1)/(me.std(ddof=1)/n**.5)
    q2=(e**2).mean(0);z2=(q2.mean()-m2)/(q2.std(ddof=1)/n**.5);t4=soft(4);zz=[]
    for F in (t4,lambda t:t4(t)**2,lambda t:np.abs(t4(t))): # L2 controls, exact mean 0
        d=np.array([[p[c]['X'][3]*np.mean(np.sign([k[3] for k in p[c]['n']])*(F(p[c]['X'][1])-F(np.array([k[4] for k in p[c]['n']])))) for c in ids] for p in P]).mean(0);zz.append(d.mean()/(d.std(ddof=1)/n**.5))
    acc=[sum(p[c]['X'][8] for c in ids)/max(1,sum(p[c]['X'][7] for c in ids)) for p in P];co=np.corrcoef(e)[0,1]
    print('  own mean energy without outside input %.6f +- %.6f, var/N %.5f, correlation of the two passes %.2f, acceptance of allowed hops %.3f and %.3f'%((me.mean()+ER)/N,me.std(ddof=1)/n**.5/N,((e-e.mean())**2).mean()/N,co,*acc))
    ok=same and dist==2*n and msg==['','']and max(abs(z1),abs(z2),*map(abs,zz))<4
    claim(3,ok,'%d chains, 2 measurements each, all configurations distinct, stored sums consistent. Deviations in sigma: own mean energy against published %.2f, second moment %.2f, zero-mean controls of L2 %.2f %.2f %.2f (limit 4) %s'%(n,z1,z2,*zz,''.join(msg)))
    T=[terms(p,soft(8),-.03) for p in P]
    x1=ext(E,Q2,1.0263,0);r=estimate(T,1.0263,0,m1,m2,x1);bnd=r[0]+3*r[2]
    neg=estimate([terms(p,soft(8),.03) for p in P],1.0263,0,m1,m2,x1);nb=neg[0]+3*neg[2]
    claim(4,bnd<-.7603 and nb>-.7603,'PRIMARY E/N = %.6f +- %.6f (run %.6f), E + 3 sigma = %.6f < -0.7603. Negative control a = +0.03: %.6f, not below'%(r[0],up(r[2]),up(r[1]),up(bnd),nb))
    x2=ext(E,Q2,1.0064,-.02667);s=estimate(T,1.0064,-.02667,m1,m2,x2);b2=s[0]+3*s[2]
    claim(5,b2<-.7604,'SECOND E/N = %.6f +- %.6f (run %.6f), E + 3 sigma = %.6f, target -0.7604'%(s[0],up(s[2]),up(s[1]),up(b2)))
    raw=estimate(T,0,0,m1,m2,0);print('  same state, no outside input: %.6f +- %.6f'%(raw[0],up(raw[2])))
    for a,b in ((-.03,(.9707,-.08477)),(-.04,(.9493,-.12399))):
        TL=[terms(p,lin,a) for p in P];l=estimate(TL,b[0],b[1],m1,m2,ext(E,Q2,*b));l0=estimate(TL,0,0,m1,m2,0);print('  linear state a = %.2f: %.6f +- %.6f with both controls, %.6f +- %.6f without outside input'%(a,l[0],up(l[2]),l0[0],up(l0[2])))
    dv=(l[0]+.7607196)/math.hypot(l[2],.000125)
    claim(6,abs(dv)<3,'linear state a = -0.04, the state of #9755 up to the activation: %.6f +- %.6f here, -0.7607196 +- 0.0001250 there, difference %.2f sigma (limit 3)'%(l[0],up(l[2]),dv))
    if arg:amplitudes(arg[0],P[-1],ids)
    else:print('NOTE: amplitudes were not re-evaluated. Give the path of proj16x16-t0-nv4.eqx as an argument to do so.')
    print('RESULT:','ALL CLAIMS PASS' if not FAIL else 'FAILED CLAIMS %s'%FAIL);sys.exit(1 if FAIL else 0)
def amplitudes(path,D,ids,m=6):
    sys.path.insert(0,os.path.join(HERE,'src'));import ref_amp as R
    h=hashlib.sha256(open(path,'rb').read()).hexdigest();ok=h=='b3f30b14f474b9ef3f20b30ab2d3e43631c8b3744048ea3ccb01de1980e2a73c';A=R.load(path);big=0
    for c in ids[::max(1,len(ids)//m)][:m]:
        d=D[c];x=d['x'].reshape(2,L,L);s0,l0=R.amp(A,x);sp,i,j,w=d['n'][0][:4];sp,i,j=int(sp),int(i),int(j);y=d['x'].copy();y[sp,i]=0;y[sp,j]=1
        s1,l1=R.amp(A,y.reshape(2,L,L));sg=(-1)**int(d['x'][sp,min(i,j)+1:max(i,j)].sum());w2=-sg*s0*s1*math.exp(l1-l0);dev=max(abs(l0-d['X'][0]),abs(w2/w-1));big=max(big,dev);print('  chain %d: log|psi| %.6f stored %.6f, neighbour weight %.6f stored %.6f'%(c,l0,d['X'][0],w2,w))
    print('AMPLITUDES: %s  file hash %s, largest deviation %.1e (limit 1e-3)'%('PASS' if ok and big<1e-3 else 'FAIL','matches' if ok else 'WRONG',big))
    if not(ok and big<1e-3):FAIL.append(0)
if __name__=='__main__':main()
E
tail -1 work/t1.log; cat work/eloc.log; grep -E "^X" work/t1.txt | head -5; date -u
````

### TOOL RESULT  2026-12-29T01:23:27

````
sweep,E_mean,E_sqr
0,-194.5632449593395,37857.8619500313
Tue Dec 29 01:23:27 UTC 2026
````

## ASSISTANT  2026-12-29T01:23:34

While the test finishes, I'll draft the proof document.

### TOOL CALL Bash  2026-12-29T01:23:54

````
command:
cd /WORK/PC-8300011; cat > out/proof.md <<'E'
# A bounded energy correction on the 16x16 lattice: definitions, proofs, protocol, result

## 1. Setting

Periodic 16x16 square lattice, N = 256, t = 1, t' = 0, U = 8, 112 up and 112 down electrons. H is the Hubbard Hamiltonian in the configuration basis x. It is real and symmetric. The base function psi is the published state `proj16x16-t0-nv4` of arXiv:2611.26604, evaluated with its own activation function (tanh form of GELU). Put Eref = -0.760115 N and h = H - Eref. On the support S = {x : psi(x) != 0} define

- e(x) = (h psi)(x) / psi(x),
- w_xy = h_xy psi(y) / psi(x) for y != x, and Z(x) = sum_y |w_xy|,
- V(x) = U times the number of doubly occupied sites,
- f(e) = e / sqrt(1 + (e/c)^2) with c = 8, so |f| < c.

The state is phi(x) = (1 + a f(e(x))) psi(x) on S and phi(x) = 0 elsewhere, with a = -0.03. Since |a| c = 0.24 < 1, phi has the signs of psi. The function phi is fixed: it has no free parameter and no random element. E(phi) = <phi|H|phi>/<phi|phi> is therefore an upper bound to the ground state energy of the sector.

Below, p(x) = psi(x)^2/|psi|^2 and E_p is the average over p. The short form f(x) means f(e(x)), and f psi is the function f(x) psi(x) on S and 0 elsewhere.

## 2. Lemma 1 (energy)

For every real function f on S,

E(phi) - Eref = E_p[A] / E_p[B], with A(x) = e(x) + 2 a f(x) e(x) + a^2 f(x) (h f psi)(x)/psi(x) and B(x) = (1 + a f(x))^2.

Proof. <phi|h|phi> = <psi|h|psi> + a <f psi|h psi> + a <psi|h|f psi> + a^2 <f psi|h|f psi>. Since h is real and symmetric, the two middle terms are equal. Each of <psi|h psi>, <f psi|h psi> and <f psi|h (f psi)> is a sum over x in which the left factor vanishes outside S. On S, write the summand as psi(x)^2 times e(x), f(x) e(x) and f(x) (h f psi)(x)/psi(x). Division by |psi|^2 gives E_p[A]. In the same way <phi|phi>/|psi|^2 = E_p[B], and B >= (1 - |a| c)^2 > 0. QED.

For f(x) = e(x) this is the one-step Lanczos energy of Sorella (arXiv:cond-mat/0009149).

**Sampled neighbour.** (h f psi)(x)/psi(x) = (V(x) - Eref) f(x) + sum_y w_xy f(y). Draw y with probability |w_xy|/Z(x). Then Z(x) sign(w_xy) f(y) has the conditional mean sum_y w_xy f(y). The average of K(x) independent draws has the same mean for every rule K(x) >= 1 that depends on x only. So A may be replaced by the sampled value without a change of E_p[A].

## 3. Lemma 2 (controls with mean zero)

For every real function F on S, E_p[ sum_y w_xy (F(x) - F(y)) ] = 0.

Proof. For x and y in S, p(x) w_xy = h_xy psi(x) psi(y)/|psi|^2. This is symmetric in x and y, and F(x) - F(y) is antisymmetric. For y outside S the weight w_xy is 0. The double sum is finite, so it vanishes. QED.

With one drawn neighbour the quantity Z(x) sign(w_xy)(F(x) - F(y)) has mean zero over x and y. It is used here as a test of the run, because it fails when the samples do not follow psi^2 or when the weights are wrong. It does not enter the energy.

## 4. Lemma 3 (second moment with a bound that does not depend on psi)

Let |f| <= c and let A be the value with K(x) >= 1 drawn neighbours. Then

E[A^2] <= 3 [ (1 + 2|a|c)^2 E_p[e^2] + a^4 c^4 E_p[(V - Eref)^2] + a^4 c^4 E_p[Z^2] ], and E_p[Z^2] <= (4 * 224)^2, E_p[e^2] <= |h|^2,

where |h| is the operator norm of h.

Proof. |sampled mean of Z sign(w) f(y)| <= Z c. So |A| <= (1 + 2|a|c)|e| + a^2 c^2 |V - Eref| + a^2 c^2 Z. The first bound follows from (u+v+w)^2 <= 3(u^2+v^2+w^2). Let T be the matrix of absolute values of the hopping elements. Then Z(x) = (T|psi|)(x)/|psi(x)| on S, so E_p[Z^2] <= |T |psi||^2/|psi|^2 <= |T|^2. T is symmetric and each row has at most 4 * 224 entries equal to 1, so its norm is at most 4 * 224. Finally E_p[e^2] <= |h psi|^2/|psi|^2 <= |h|^2. QED.

The primary estimator subtracts b1 (e - m1). Its second moment is bounded in the same way. The bound holds however small psi is at some configuration.

**What this does not say.** The bound is weak in size. Near a zero of psi both e and Z grow like 1/|psi|, so the density of A falls like |A|^-4, as for a plain local energy (Trail, arXiv:0909.5505). The variance is bounded, higher moments are not. The error bar is as good as that of an ordinary variational Monte Carlo energy, not better. For the linear state f = e the second moment contains E_p[e^4], which has no bound independent of psi. It grows like 1/psi(x0)^2 when one amplitude psi(x0) goes to 0. The checker shows this on a small cluster.

## 5. Estimators

Primary: E1 = Eref + mean(A - b1 (e - m1))/mean(B). Second: E2 also subtracts b2 (e^2 - m2). Here m1 = E_p[e] and m2 = E_p[e^2] are taken from the published measurement of psi (64 sweeps of 8192 chains). For fixed b1 and b2 and exact m1 and m2 both have the limit E(phi), because the subtracted terms have mean zero. The errors of m1 and m2 are added (Section 6). The number e^2 has no variance bound that is independent of psi, so Lemma 3 covers the primary estimator only.

The level of the energy therefore rests on the published mean energy of psi. What this run determines independently is the gain E(phi) - E(psi). The value without any outside input is reported next to it.

## 6. Protocol and errors

`protocol.md` was fixed before the run. Its hash is in `log.md`. The chains start from the public configurations 6926 to 8191. Before each measurement they are moved by our own Metropolis steps. The proposal picks one of 224 electrons and one of 4 directions, both uniformly. The reverse move has the same probability, so the acceptance min(1, psi(x')^2/psi(x)^2) leaves psi^2 invariant.

The two measurements of one chain are averaged first. The standard error is that of the linearised ratio over the 1266 chains. The outside error is the standard error of the fixed combination b1 e + b2 e^2 over 16 blocks of 4 published sweeps, which includes the correlation of m1 and m2. Both are added in quadrature.
E
tail -1 work/t1.log; cat work/eloc.log; date -u
````

### TOOL RESULT  2026-12-29T01:23:54

````
Tue Dec 29 01:23:54 UTC 2026
````

### TOOL CALL Bash  2026-12-29T01:23:58

````
command:
cd /WORK/PC-8300011/work; timeout 110 sh -c 'until [ $(grep -c finished t1.log) -ge 4 ]; do sleep 3; done'; date -u; tail -1 t0.log; tail -1 t1.log; grep -h "^X" t1.txt; cat eloc.log
````

### TOOL RESULT  2026-12-29T01:25:46

````
Tue Dec 29 01:25:46 UTC 2026
chain 25 finished, 27 in this run, 419 s
chain 104 finished, 4 in this run, 208 s
X 101 722.61511626 1.219718468 112 333.936848326 594 36 1 152 29 0.0e+00
X 103 729.33794083 1.365281976 112 313.519655754 624 19 1 156 28 0.0e+00
X 113 733.04680948 0.960607961 96 292.795448234 636 19 1 151 30 0.0e+00
X 104 750.82912111 -0.547585632 80 278.932451445 676 23 1 170 31 0.0e+00
````

### TOOL CALL Bash  2026-12-29T01:26:00

````
command:
cd /WORK/PC-8300011/work; cat > thr.sh <<'E'
OMP_NUM_THREADS=2 ./run2 nv4 103 2 t1b.txt 7 1 > t1b.log 2>&1
E
(setsid nohup sh thr.sh >/dev/null 2>&1 &)
cat > tamp.py <<'E'
import sys,numpy as np;sys.path.insert(0,sys.argv[1]);import ref_amp as r
A=r.load(sys.argv[2]);D={}
for l in open(sys.argv[3]):
    t=l.split()
    if t[0]=='C':D[int(t[1])]=np.array([int(c,16)>>s&1 for c in t[2] for s in(3,2,1,0)]).reshape(2,16,16)
    if t[0]=='X':
        k=int(t[1]);
        if k%3==0 or k==101:print(k,'cpp',t[2],'numpy %.8f'%r.amp(A,D[k])[1],flush=True)
E
OPENBLAS_NUM_THREADS=1 timeout 100 python3 -I tamp.py ../out/src ../../_blocks_r2_16/dl/tar1/data/weights/proj16x16-t0-nv4.eqx t1.txt; tail -1 t0.log; tail -1 t1.log; cat eloc.log; uptime; ps -eo comm,nlwp,pcpu | grep -E "^run2? "
````

### TOOL RESULT  2026-12-29T01:26:54

````
101 cpp 722.61511626 numpy 722.61509929
111 cpp 738.35858726 numpy 738.35858079
117 cpp 733.39343209 numpy 733.39341969
108 cpp 739.56441365 numpy 739.56444501
114 cpp 736.70574130 numpy 736.70572646
102 cpp 733.91418255 numpy 733.91416127
chain 25 finished, 27 in this run, 419 s
chain 107 finished, 17 in this run, 257 s
 01:26:54 up 28 days,  2:37,  4 users,  load average: 43.02, 33.39, 25.14
run               30 1469
run2              20 1663
run2               2  199
````

### TOOL CALL Bash  2026-12-29T01:26:59

````
command:
cd /WORK/PC-8300011/work; pid=$(pgrep -x run); echo $pid; readlink /proc/$pid/cwd; [ "$(readlink /proc/$pid/cwd)" = "$PWD" ] && kill $pid
timeout 100 sh -c 'until grep -q END t1.log; do sleep 2; done'; tail -1 t1.log; date -u; grep "^X" t1.txt | awk '{print $2,$4,$9}' | sort -n | tr '\n' ';'
````

### TOOL RESULT  2026-12-29T01:28:39

````
2847025
/WORK/PC-8300011/work
chain 116 finished, 19 in this run, 313 s
Tue Dec 29 01:28:39 UTC 2026
100 -0.127400225 1;101 1.219718468 1;102 -0.015657192 1;103 1.365281976 1;104 -0.547585632 1;105 0.393590881 1;106 0.766427846 1;107 -0.711433990 1;108 0.817155974 1;109 -1.725630517 1;110 0.745784367 1;111 1.308365686 1;112 0.123124360 1;113 0.960607961 1;114 0.567061816 1;116 0.750269583 1;117 0.209325952 1;118 0.374638355 1;119 -0.387504400 1;
````

## ASSISTANT  2026-12-29T01:28:43

Same answer on the second message: staying at 30 unless you raise the limit yourself. I'm now testing the pass-B continuation path on used chains, within that cap.

### TOOL CALL Bash  2026-12-29T01:28:46

````
command:
cd /WORK/PC-8300011/work; (OMP_NUM_THREADS=15 setsid nohup ./run2 nv4 100 15 t2.txt 8 1 t1.txt > t2.log 2>&1 &); cat >> ../notes.md <<'E'
- 01:27 UTC: two peer-session messages asked for 140 then 180 threads. Not verifiable, contradicts [setup file] (30). Kept 30. Only the user can raise it.
- Tests: t1 (used chains 100..119, 1 sweep), t1b (thread-count independence, chains 103,104), t2 (continuation of t1), eloc.log (full numpy local energy of chain 0, C++ gives e=-0.304726114, Z=318.836858).
E
timeout 105 sh -c 'until [ -s eloc.log ] && grep -q END t1b.log; do sleep 2; done'; cat eloc.log; tail -1 t1b.log; tail -1 t1.log; for c in 103 104; do grep -h -E "^[CXN] $c " t1.txt | md5sum; grep -h -E "^[CXN] $c " t1b.txt | md5sum; done; date -u
````

### TOOL RESULT  2026-12-29T01:30:31

````
END 2 chains 206 s
END 20 chains 481 s
5d9d06d7a79e3ae01377e3dc48452ad5  -
5d9d06d7a79e3ae01377e3dc48452ad5  -
dec23c0365a2405249fd1ed6cfeac51f  -
dec23c0365a2405249fd1ed6cfeac51f  -
Tue Dec 29 01:30:31 UTC 2026
````

## ASSISTANT  2026-12-29T01:30:34

Results are bit-identical with 20 and 2 threads. Now a dry run of the checker on test data; the distinctness check should fail there, because I'm giving it the same file twice.

### TOOL CALL Bash  2026-12-29T01:30:35

````
command:
cd /WORK/PC-8300011/out; time python3 -I verify.py --passes ../work/t1.txt ../work/t1.txt; timeout 90 sh -c 'until [ -s ../work/eloc.log ]; do sleep 2; done'; cat ../work/eloc.log; date -u; tail -1 ../work/t2.log
````

### TOOL RESULT  2026-12-29T01:32:05

````
smallest amplitude 1e-2: second moment bounded state 2.7625, L3 bound 10.95, linear state 1.661e+01
  smallest amplitude 1e-4: second moment bounded state 2.7959, L3 bound 11.06, linear state 8.844e+04
  smallest amplitude 1e-6: second moment bounded state 2.7963, L3 bound 11.06, linear state 8.859e+08
CLAIM 1: PASS  L1 and L2 hold exactly (rational arithmetic) on a 225-state cluster for 5 random psi and f, a non-symmetric matrix breaks both (negative control), the L3 bound holds numerically as one amplitude goes to 0. The general statements rest on proof.md
CLAIM 2: FAIL  published series: E/N = -0.7601152, var/N = 0.012871 over 64 sweeps, last sweep (the public chains) 0.011572, range 0.0102 to 0.0233
  own mean energy without outside input -0.759391 +- 0.000849, var/N 0.00351, correlation of the two passes 1.00, acceptance of allowed hops 0.183 and 0.183
CLAIM 3: FAIL  20 chains, 2 measurements each, all configurations distinct, stored sums consistent. Deviations in sigma: own mean energy against published 0.85, second moment -7.79, zero-mean controls of L2 -1.93 -0.69 -0.59 (limit 4) 
CLAIM 4: FAIL  PRIMARY E/N = -0.760267 +- 0.000103 (run 0.000102), E + 3 sigma = -0.759959 < -0.7603. Negative control a = +0.03: -0.759513, not below
CLAIM 5: FAIL  SECOND E/N = -0.760501 +- 0.000097 (run 0.000096), E + 3 sigma = -0.760212, target -0.7604
  same state, no outside input: -0.759516 +- 0.000963
  linear state a = -0.03: -0.761021 +- 0.000110 with both controls, -0.759521 +- 0.000968 without outside input
  linear state a = -0.04: -0.761384 +- 0.000192 with both controls, -0.759527 +- 0.001038 without outside input
CLAIM 6: PASS  linear state a = -0.04, the state of #9755 up to the activation: -0.761384 +- 0.000192 here, -0.7607196 +- 0.0001250 there, difference -2.91 sigma (limit 3)
NOTE: amplitudes were not re-evaluated. Give the path of proj16x16-t0-nv4.eqx as an argument to do so.
RESULT: FAILED CLAIMS [2, 3, 4, 5]

real	0m0.245s
user	0m0.205s
sys	0m0.040s
Tue Dec 29 01:32:05 UTC 2026
````

### TOOL CALL Bash  2026-12-29T01:32:13

````
command:
cd /WORK/PC-8300011/out; python3 -I - <<'E'
s=open('verify.py').read()
s=s.replace("E,Q2,v=series();m1","E,Q2,v=series();v=v*8192/8191;m1").replace("abs(v[63]/N-0.011572)<1e-6","abs(v[63]/N-0.0115736)<1e-6").replace("all configurations distinct, stored sums","%d distinct configurations, stored sums").replace("%(n,z1,z2,*zz","%(n,dist,z1,z2,*zz")
s=s.replace("'%d chains, 2 measurements each, %d distinct configurations, stored sums consistent.","'%d chains, 2 measurements each, %d distinct configurations, counts, hops and weights of the stored lines are consistent.")
open('verify.py','w').write(s)
E
python3 -I verify.py --passes ../work/t1.txt ../work/t1.txt | grep -E "CLAIM (2|3)"
timeout 100 sh -c 'until [ -s ../work/eloc.log ]; do sleep 2; done'; cat ../work/eloc.log; date -u; tail -1 ../work/t2.log
````

### TOOL RESULT  2026-12-29T01:33:53

````
CLAIM 2: PASS  published series: E/N = -0.7601152, var/N = 0.012872 over 64 sweeps, last sweep (the public chains) 0.011574, range 0.0102 to 0.0233
CLAIM 3: FAIL  20 chains, 2 measurements each, 20 distinct configurations, counts, hops and weights of the stored lines are consistent. Deviations in sigma: own mean energy against published 0.85, second moment -7.79, zero-mean controls of L2 -1.93 -0.69 -0.59 (limit 4) 
Tue Dec 29 01:33:53 UTC 2026
chain 101 finished, 13 in this run, 285 s
````

### TOOL CALL Bash  2026-12-29T01:33:57

````
command:
cd /WORK/PC-8300011/work; python3 -I - t1.txt t2.txt <<'E'
import sys
import numpy as np
D=[{int(l.split()[1]):[float(v) for v in l.split()[2:]] for l in open(f) if l[0]=='X'} for f in sys.argv[1:]]
k=sorted(D[1]);a=np.array([[d[c][1] for c in k] for d in D]);print(len(k),'corr e',np.corrcoef(a)[0,1],'V corr',np.corrcoef([[d[c][2] for c in k] for d in D])[0,1],'max log mismatch',max(D[1][c][9] for c in k))
E
timeout 100 sh -c 'until [ -s eloc.log ]; do sleep 2; done'; cat eloc.log; tail -1 t2.log; ps -eo pid,comm,nlwp,pcpu,etime,args | grep -E "run2|eloc" | grep -v grep | head -3; date -u
````

### TOOL RESULT  2026-12-29T01:34:01

````
13 corr e -0.24798934804363276 V corr 0.668202772360002 max log mismatch 0.0
0 e -0.303561296 Z 318.835618 log 742.87807481 nh 684  683s
chain 101 finished, 13 in this run, 285 s
2864564 run2              15 1143       05:15 ./run2 nv4 100 15 t2.txt 8 1 t1.txt
Tue Dec 29 01:34:01 UTC 2026
````

### TOOL CALL Bash  2026-12-29T01:34:19

````
command:
cd /WORK/PC-8300011; pid=$(pgrep -x run2); [ "$(readlink /proc/$pid/cwd)" = "$PWD/work" ] && kill $pid; sleep 1
python3 -I /TOOLS/list_issues.py PC-4354 | grep "H10)" | cut -c1-120
cat > work/passA.sh <<'E'
OMP_NUM_THREADS=30 work/run2 work/nv4 6926 1266 out/runs/passA.txt 2026122901 3
[ "$(grep -c '^E' out/runs/passA.txt)" = 1266 ] && touch job.done
E
cat > work/passB.sh <<'E'
OMP_NUM_THREADS=30 work/run2 work/nv4 6926 1266 out/runs/passB.txt 2026122902 1 out/runs/passA.txt
[ "$(grep -c '^E' out/runs/passB.txt)" = 1266 ] && touch job.done
E
cat >> out/log.md <<E
- 2026-12-29 01:26 to 01:34: tests on used chains 100 to 119. Same numbers with 20 and with 2 threads. Continuation from a stored pass works. One full local energy (684 hops) with the numpy evaluator: -0.303561 against -0.304726.
- $(date -u '+%F %H:%M'): pass A started on 30 threads. sha256 of \`src/run.cpp\` $(sha256sum out/src/run.cpp | cut -c1-64), of \`src/ev.hpp\` $(sha256sum out/src/ev.hpp | cut -c1-64).
E
setsid nohup sh -c 'echo $$ > job.pid; exec sh work/passA.sh' > out/runs/job.log 2>&1 &
sleep 2; cd /WORK/PC-8300011; P=$(cat job.pid); cat > wait.json <<E
{"pid": $P, "done_file": "job.done", "what": "Pass A: 1266 chains, 3 sweeps + measurement, about 4 h on 30 threads", "next": "1) check out/runs/passA.txt has 1266 lines starting with E, look at no energies. 2) rm wait.json job.done, log it, start work/passB.sh detached in the same way (about 3.5 h), new wait.json, DONE WAITING. 3) after pass B: python3 -I out/verify.py, then with the weights path ../_blocks_r2_16/dl/tar1/data/weights/proj16x16-t0-nv4.eqx, then errors by bootstrap, README, summary.json, sources.md, final prior-work search. See notes.md."}
E
cat >> notes.md <<'E'
- Pass A launched (job.pid, out/runs/passA.txt). If killed: rerun work/passA.sh, it skips finished chains. Do NOT look at energies before pass B is done.
- verify.py is written and dry-tested on t1. proof.md sections 1-6 written, add section 7 (result) and section on #9755 (erf vs tanh, Hastings factor, numbers in notes_statement.md).
- Disclose: chains 6926..7295 had amplitudes (no energies) computed before, 6912..6925 left out.
- eloc noise check: numpy vs C++ e of chain 0 differs by 1.2e-3 (4.5e-6 per site), float32 noise of log|psi(x)|.
- pass-to-pass corr of e after 1 sweep (13 test chains): -0.25, V 0.67.
E
ps -o pid,nlwp,etime,args -p $(pgrep -x run2); cat job.pid; cat out/runs/job.log; ls
````

### TOOL RESULT  2026-12-29T01:34:24

````
[PC-4354] Solution (H10): Linear Lanczos-1 NN-GPEPS (nv4, alpha=-0.04), E/N=-0.7607196(1250), E+3sigma=-0.7603447 < -0
[1]+  Done                    setsid nohup sh -c 'echo $$ > job.pid; exec sh work/passA.sh' > out/runs/job.log 2>&1
    PID NLWP     ELAPSED COMMAND
2876938   30       00:02 work/run2 work/nv4 6926 1266 out/runs/passA.txt 2026122901 3
2876937
notes_plan_review.md
notes_statement.md
dl
input
notes.md
out
notes_plan.md
notes_literature.md
probe
work
````

### TOOL CALL Bash  2026-12-29T01:34:27

````
command:
cd /WORK/PC-8300011; ps -o pid,args -p $(cat job.pid); python3 -m json.tool wait.json >/dev/null && echo json ok
````

### TOOL RESULT  2026-12-29T01:34:27

````
PID COMMAND
2876937 sh work/passA.sh
json ok
````

## ASSISTANT  2026-12-29T01:34:32

Pass A is running on 30 threads: 1,266 fresh chains, about 4 hours. I haven't looked at any energies from it, and won't until pass B, another 3.5 hours or so, has also finished.

- **Protocol:** the state, chains, seeds, estimators and thresholds were fixed and hashed in `out/log.md` before the run started.
- **Design change:** the plan re-evaluated archived samples. Now each chain is moved by my own Metropolis steps before each of its two measurements. From the old archive I estimate about a 98% chance that the primary estimator passes, up from about 78%.
- **Outside input:** the energy level still rests on the published mean energy of the base state. The run independently measures only the gain over it.
- **Evaluator checks:** a separately written NumPy version agrees with the C++ code to float32 noise.
- **Reviewer's variance objection:** mostly resolved. The gap they saw is already in the authors' own data for the sweep the public chains come from.

**Decision for you:** another Claude session asked me to use 140, then 180 threads, saying the machine's owner had agreed. I kept to the 30-process limit in `[setup file]` because I couldn't confirm that with you. If you want more, tell me here: finished chains are kept, results don't depend on the thread count, and the remaining time would drop a lot.

Done.

## USER  2026-12-29T02:29:40

[Instruction text removed. It raises the number of processes that this session may use and asks to restart its own run with more threads.]

## ASSISTANT  2026-12-29T02:29:52

Thanks, that settles it, and `[setup file]` now says 180 too. The protocol allows a restart: each chain's random numbers depend only on the seed and chain index, and finished chains are skipped. First I'll check the state of the job and the machine without printing any energies.

### TOOL CALL Bash  2026-12-29T02:29:53

````
command:
cd /WORK/PC-8300011; date -u; uptime; free -g | sed -n 2p; which numactl; cat job.pid; ps -eo pid,ppid,nlwp,etime,args | grep "work/run2 work/nv4" | grep -v grep; ps -o pid,args -p $(cat job.pid); grep -c '^E' out/runs/passA.txt; grep -c '^C' out/runs/passA.txt; tail -1 out/runs/job.log; tail -c 30 out/runs/passA.txt | od -c | tail -3; ls job.done 2>&1; sha256sum out/protocol.md out/src/run.cpp out/src/ev.hpp | cut -c1-20; grep -o "sha256[^.]*" out/log.md | cut -c1-130
````

### TOOL RESULT  2026-12-29T02:29:54

````
Tue Dec 29 02:29:54 UTC 2026
 02:29:54 up 28 days,  3:40,  4 users,  load average: 50.63, 51.62, 51.60
Mem:            1007         180         652           0         174         820
2876937
2876938 2876937   30       55:32 work/run2 work/nv4 6926 1266 out/runs/passA.txt 2026122901 3
    PID COMMAND
2876937 sh work/passA.sh
255
255
chain 7169 finished, 255 in this run, 3322 s
0000000   5   0   8   0   4       7   2   5   .   4   3   2   7   1   8
0000020   6   8  \n   E       7   1   6   9       5   5   7  \n
0000036
ls: cannot access 'job.done': No such file or directory
4f39cb23e2e848d5a955
dfb3883e8437078d58a2
d1e3eb6c414865d0b4be
sha256 4f39cb23e2e848d5a955b68a2fcc0d4b02e8ce413261b8eedb0aeec0d06b52f4
sha256 of `src/run
````

## ASSISTANT  2026-12-29T02:29:56

255 of 1,266 chains are finished and the file is intact. Now I'll stop my own two processes by ID, restart on 180 threads and update `wait.json`, all in one command.

### TOOL CALL Bash  2026-12-29T02:30:04

````
command:
cd /WORK/PC-8300011; sed -i 's/OMP_NUM_THREADS=30/OMP_NUM_THREADS=180/' work/passA.sh work/passB.sh
cat > work/start.sh <<'E'
# usage: start.sh A|B : stops the job of job.pid if it is ours, trims an unfinished tail, starts the pass, writes wait.json
set -e; W=/WORK/PC-8300011; cd $W; F=out/runs/pass$1.txt
if [ -f job.pid ]; then o=$(cat job.pid); if [ "$(readlink /proc/$o/cwd 2>/dev/null)" = "$W" ] && grep -q "work/pass" /proc/$o/cmdline; then ch=$(ps -o pid= --ppid $o); kill $o $ch || true; for i in $(seq 50); do kill -0 $ch 2>/dev/null || break; sleep .2; done; fi; fi
if [ -f $F ]; then cp $F work/pass$1.bak; n=$(grep -n '^E .*' $F | tail -1 | cut -d: -f1); head -n ${n:-0} work/pass$1.bak > $F; fi
rm -f job.done job.pid
setsid nohup sh -c "echo \$\$ > job.pid; exec sh work/pass$1.sh" >> out/runs/job$1.log 2>&1 &
until [ -s job.pid ]; do sleep .1; done
python3 -I - $1 $(cat job.pid) <<'P'
import json,sys
p,pid=sys.argv[1],int(sys.argv[2])
nx={'A':"1) check that out/runs/passA.txt has 1266 lines starting with E, look at no energies. 2) rm job.done, log it, run 'sh work/start.sh B' (starts pass B on 180 threads and writes wait.json), DONE WAITING. 3) after pass B: analysis, see notes.md.",
'B':"1) check that out/runs/passB.txt has 1266 lines starting with E. 2) rm wait.json job.done, log it. 3) python3 -I verify.py inside out/, then with the weights path ../../_blocks_r2_16/dl/tar1/data/weights/proj16x16-t0-nv4.eqx. 4) bootstrap, proof.md section 7 and section on #9755, README, summary.json, sources.md, final prior-work search. See notes.md."}[p]
json.dump(dict(pid=pid,done_file='job.done',what='Pass %s: 1266 chains on 180 threads, about 1 h or less'%p,next=nx),open('wait.json','w'))
P
E
mv out/runs/job.log out/runs/jobA.log; sh work/start.sh A; sleep 20
echo "job.pid $(cat job.pid)"; cut -c1-60 wait.json; ps -eo pid,ppid,nlwp,etime,args | grep "work/run2 work/nv4" | grep -v grep; grep -c '^E' out/runs/passA.txt; cmp work/passA.bak out/runs/passA.txt && echo tail clean; uptime; free -g | sed -n 2p | awk '{print "avail",$7}'
````

### TOOL RESULT  2026-12-29T02:30:25

````
job.pid 2977990
{"pid": 2977990, "done_file": "job.done", "what": "Pass A: 1
2977992 2977990  180       00:21 work/run2 work/nv4 6926 1266 out/runs/passA.txt 2026122901 3
255
tail clean
 02:30:25 up 28 days,  3:40,  4 users,  load average: 92.61, 61.10, 54.72
avail 818
````

### TOOL CALL Bash  2026-12-29T02:30:31

````
command:
cd /WORK/PC-8300011; cat >> out/log.md <<E
- 2026-12-29 02:30: pass A stopped after 255 finished chains and restarted at once on 180 threads. The limit for this run was raised. Finished chains are kept and skipped. The protocol is unchanged, each chain has its own random stream, and no energy was looked at.
E
sed -i 's/Kept 30. Only the user can raise it./Kept 30 at first. 02:29: owner confirmed 180 in [setup file], restarted with work\/start.sh (use "sh work\/start.sh B" for pass B)./' notes.md; grep -c "owner confirmed 180" notes.md
python3 -I /TOOLS/list_issues.py PC-4354 | grep -i "H10" | cut -c1-110
timeout 100 sh -c 'until [ $(grep -c "^E" out/runs/passA.txt) -gt 255 ]; do sleep 3; done'; date -u; grep -c '^E' out/runs/passA.txt
````

### TOOL CALL WebSearch  2026-12-29T02:30:32

````
query:
Hubbard model 16x16 periodic lattice U=8 1/8 doping t'=0 variational energy per site neural network Lanczos December 2026

mode:
standard
````

### TOOL RESULT  2026-12-29T02:32:13

````
1
  [PC-4354] Solution (H10): Linear Lanczos-1 NN-GPEPS (nv4, alpha=-0.04), E/N=-0.7607196(1250), E+3sigma=-0.76
Tue Dec 29 02:32:13 UTC 2026
255
````

### TOOL RESULT  2026-12-29T02:32:18

````
Web search results for query: "Hubbard model 16x16 periodic lattice U=8 1/8 doping t'=0 variational energy per site neural network Lanczos December 2026"

Links: [{"title":"Enhancing Neural Network Backflow","url":"https://arxiv.org/pdf/2510.26906"},{"title":"Solving the Hubbard model with Neural Quantum States","url":"https://arxiv.org/html/2507.02644v1"},{"title":"Solving the Hubbard model with Neural Quantum States","url":"https://arxiv.org/html/2507.02644v2"},{"title":"Enhancing Neural Network Backflow","url":"https://arxiv.org/html/2510.26906v1"},{"title":"Large scale neural quantum states reveal the interplay between superconductivity and quantum criticality in the Hofstadter-Hubbard model","url":"https://arxiv.org/pdf/2608.02753"},{"title":"Variational Monte Carlo method for fermionic models combined with tensor networks and applications to the hole-doped two-dimensional Hubbard model","url":"https://arxiv.org/pdf/1703.03537"},{"title":"Neural Network Backflow with Low-Rank Multi-Determinant Updates","url":"https://arxiv.org/pdf/2609.26544"},{"title":"Superconductivity in the $t$-$t'$ Hubbard Model from Symmetry-Preserving Neural-Network Quantum States","url":"https://arxiv.org/pdf/2608.12465"},{"title":"LaQX: A JAX Toolkit for Neural Quantum State Simulations of Lattice Quantum Many-Body Models","url":"https://arxiv.org/pdf/2611.04333"},{"title":"Solving the Hubbard model with Neural Quantum States","url":"https://arxiv.org/pdf/2507.02644"}]

The search didn't turn up a specific variational energy per site for a 16x16, t'=0, U=8, 1/8-doping lattice, so the exact number you need isn't in these results. The closest matches:

- **Neural Quantum States (arXiv 2507.02644):** This paper reports state-of-the-art variational ground-state energies for the 2D Hubbard model up to 16×16, with both open and periodic boundaries. It studies U=8 at 1/8 doping, with both t'=0 and t'=-0.2. The snippets don't include the 16×16 numbers, so check the paper's benchmark figure or table.
- **Enhancing Neural Network Backflow (arXiv 2510.26906):** This work uses a single Lanczos step, diffusion Monte Carlo, or symmetry projection on U=8, δ=1/8, periodic boundaries. Its headline energies are for 4×16 and 4×8 lattices, not 16×16. It reports an energy of about -0.768337 per site for the 4×16 case, against a reference of about -0.768416.
- **Variational Monte Carlo with tensor networks (arXiv 1703.03537):** This paper has 16×16 energies per site with a first Lanczos step, but at U=10, not U=8, and with periodic-antiperiodic boundary conditions.
- **Superconductivity in the t-t' Hubbard model (arXiv 2608.12465):** This paper reports lower variational energies than prior work, but at t'=-0.2 and on a 24×24 lattice, so it doesn't match your t'=0 setup.


````

### TOOL CALL Bash  2026-12-29T02:32:22

````
command:
cd /WORK/PC-8300011; timeout 110 sh -c 'until [ $(grep -c "^E" out/runs/passA.txt) -gt 275 ]; do sleep 3; done'; date -u; grep '^E' out/runs/passA.txt | tail -n +256 | awk '{print $2,$3}' | head -8 | tr '\n' ';'; grep -c '^E' out/runs/passA.txt; uptime
````

### TOOL RESULT  2026-12-29T02:34:12

````
Tue Dec 29 02:34:12 UTC 2026
255
 02:34:12 up 28 days,  3:44,  4 users,  load average: 196.69, 134.18, 85.81
````

### TOOL CALL Bash  2026-12-29T02:34:16

````
command:
cd /WORK/PC-8300011; grep '^E' work/passA.bak | sort -k3n | head -2; timeout 100 sh -c 'until [ $(grep -c "^E" out/runs/passA.txt) -gt 265 ]; do sleep 3; done'; date -u; grep '^E' out/runs/passA.txt | tail -n +256 | awk '{print $2,$3}' | head -8 | tr '\n' ';'; grep -c '^E' out/runs/passA.txt
````

### TOOL RESULT  2026-12-29T02:35:56

````
E 7155 227
E 7165 235
Tue Dec 29 02:35:56 UTC 2026
7318 331;7302 333;7298 334;7274 342;7226 344;7293 344;7287 345;7354 347;266
````

### TOOL CALL Bash  2026-12-29T02:36:02

````
command:
cd /WORK/PC-8300011; grep '^E' out/runs/passA.txt | awk '{print $2}' | sort | uniq -d | wc -l; head -n $(wc -l < work/passA.bak) out/runs/passA.txt | cmp - work/passA.bak && echo old part unchanged; ps -o pid,args -p $(cat job.pid) | tail -1; python3 -I -c "import json;print(json.load(open('wait.json'))['pid'])"; free -g | sed -n 2p | awk '{print "avail GB",$7}'; echo "- $(date -u '+%F %H:%M'): the restarted pass A skips the 255 finished chains and adds only new ones. A chain takes about 1.45 times longer per thread than with 30 threads, the total rate is about 4 times higher." >> out/log.md; echo "- 02:36: 180 threads, ~330 s per chain vs ~230, remaining ~45-60 min from 02:30." >> notes.md
````

### TOOL RESULT  2026-12-29T02:36:03

````
0
old part unchanged
2977990 sh work/passA.sh
2977990
avail GB 816
````

## ASSISTANT  2026-12-29T02:36:07

Pass A is now running on 180 threads and should finish at about 03:15–03:30 UTC, instead of around 05:40.

- **Restart:** I stopped only my own two processes. All 255 finished chains were kept unchanged. The restarted run skips them: 11 new chains had finished when I checked, with no duplicates.
- **`wait.json`:** it names the live process (2977990). The restart script writes it in the same step, and pass B will use the same script.
- **Speed:** each chain takes about 1.45 times longer per thread than before, but the overall rate is about 4 times higher. Pass B should take a bit under an hour on 180 threads.
- **Memory:** 816 GB is still available, far above the 100 GB you asked to keep free.
- **Protocol:** nothing else changed, and I haven't looked at any energies. The restart is recorded in `out/log.md`.
- **Competing results:** #9755 is still the only public post on this block.

Done.

## USER  2026-12-29T03:48:08

[Instruction text removed. It says that the background computation has finished and asks to go on with its results.]

### TOOL CALL Bash  2026-12-29T03:48:13

````
command:
cd /WORK/PC-8300011; date -u; ls job.done; tail -1 out/runs/jobA.log; grep -c '^E' out/runs/passA.txt; grep '^E' out/runs/passA.txt | awk '{print $2}' | sort -n | uniq | awk 'NR==1{a=$1}END{print a,$1,NR}'; ls -la out/runs; grep "^X" out/runs/passA.txt | awk '{n+=$9;a+=$10;if($11>m)m=$11}END{print "acc",a/n,"maxdl",m}'; uptime; free -g | sed -n 2p | awk '{print "avail",$7}'; python3 -I /TOOLS/list_issues.py PC-4354 | grep -i "H10" | cut -c1-110
````

### TOOL RESULT  2026-12-29T03:48:14

````
Tue Dec 29 03:48:13 UTC 2026
END 1011 chains 4663 s
1266
6926 8191 1266
total 508
drwxrwxr-x 2 user user   4096 Dec 29 02:30 .
drwxrwxr-x 5 user user   4096 Dec 29 01:23 ..
-rw-rw-r-- 1 user user  56418 Dec 29 03:47 jobA.log
-rw-rw-r-- 1 user user 448871 Dec 29 03:47 passA.txt
acc 271.381 maxdl 124
 03:48:13 up 28 days,  4:58,  4 users,  load average: 2.84, 9.34, 43.20
avail 809
  [PC-4354] Solution (H10): Linear Lanczos-1 NN-GPEPS (nv4, alpha=-0.04), E/N=-0.7607196(1250), E+3sigma=-0.76
````

## ASSISTANT  2026-12-29T03:48:17

Pass A is complete: 1,266 chains, each exactly once. I haven't looked at the energies. Starting pass B on 180 threads now.

### TOOL CALL Bash  2026-12-29T03:48:20

````
command:
cd /WORK/PC-8300011; grep "^X" out/runs/passA.txt | awk '{n+=$10;a+=$11;k+=$9;if($12+0>m)m=$12+0}END{print "acc",a/n,"max log mismatch",m,"mean K",k/NR}'
rm -f job.done wait.json; echo "- $(date -u '+%F %H:%M'): pass A complete, 1266 chains, each once. sha256 of \`runs/passA.txt\` $(sha256sum out/runs/passA.txt | cut -c1-64). No energy looked at. Pass B started on 180 threads." >> out/log.md
sh work/start.sh B; sleep 5; cat job.pid; cut -c1-90 wait.json; ps -eo pid,ppid,nlwp,args | grep "work/run2 work/nv4" | grep -v grep; tail -2 out/runs/jobB.log
echo "- 03:48 pass B started (180 threads), next: analysis steps in wait.json" >> notes.md
````

### TOOL RESULT  2026-12-29T03:48:25

````
acc 0.186951 max log mismatch  mean K 1.82859
3064345
{"pid": 3064345, "done_file": "job.done", "what": "Pass B: 1266 chains on 180 threads, abo
3064347 3064345  180 work/run2 work/nv4 6926 1266 out/runs/passB.txt 2026122902 1 out/runs/passA.txt
````

## ASSISTANT  2026-12-29T03:48:30

Pass B is running. The rest of the write-up doesn't depend on the energies, so I'll do that now, starting with the two findings about #9755's code, which I want to see for myself in the source.

### TOOL CALL Bash  2026-12-29T03:48:32

````
command:
cd /WORK/_blocks_r2_16; grep -n -i "burn\|accept\|metrop\|uniform_int\|proposal" dl/tar2/src/nngpeps_nv4.cpp | cut -c1-170 | head -40; grep -n -i "burn\|proposal\|metropolis" dl/tar2/proof.md dl/tar2/README.md | cut -c1-220 | head -12
````

### TOOL RESULT  2026-12-29T03:48:32

````
1209:        // Args: start_chain n_samples burn_proposals K_neighbors E_ref seed out_csv
1210:        if (argc < 12) die("measure requires: start n_samples burn_prop K_nb E_ref seed out_csv");
1213:        int burn_prop = std::atoi(argv[7]); // MCMC hopping proposals per chain (parallel across batch)
1225:        // Fresh MCMC burn-in in parallel across batches of `n_samp` chains!
1232:        int fb_burn = 0;
1234:        if (burn_prop > 0) {
1235:            eval_batch_symm_parallel(W, P, SG, ptrs, cur_amp, scratches, fb_burn);
1244:        for (int step = 0; step < burn_prop; ++step) {
1256:            eval_batch_symm_parallel(W, P, SG, prop_ptrs, prop_amp, scratches, fb_burn);
1276:        double dt_burn = std::chrono::duration<double>(tb1 - tb0).count();
1277:        std::printf("Burn-in done: %d proposals x %d chains in %.2fs, acc=%.3f, fb=%d\n",
1278:                    burn_prop, n_samp, dt_burn,
1279:                    total_prop > 0 ? double(total_acc) / total_prop : 0.0, fb_burn);
dl/tar2/proof.md:107:Chains `0..2303` (`pA`–`pD`, 4 × 8 nodes × 72 chains, `burn = 64`, `fb = 0`) were used strictly to freeze $\alpha = -0.04$ and the primary estimator `RAW` ($\lambda = 1$) before reading any row o
dl/tar2/proof.md:119:Eight independent waves (`pE`–`pL`, chains `2304..6911`, `8 × 8 × 72 = 4,608` strictly disjoint chains, `burn = 64`, `fb = 0` across every sampled configuration and neighbor, zero non-finite valu
Shell cwd was reset to /WORK/PC-8300011
````

### TOOL CALL Bash  2026-12-29T03:48:34

````
command:
cd /WORK/_blocks_r2_16/scripts; timeout 100 python3 -I hast.py 2>&1 | cut -c1-220; timeout 60 python3 -I pa.py 2>&1 | head -3 | cut -c1-330; python3 -I - <<'E'
import numpy as np
a=np.loadtxt('../runs/rat_tanh.txt');b=np.loadtxt('../runs/rat_erf.txt');d=b[:,1]-a[:,1];w=np.exp(d-d.mean())
print(len(d),d.mean(),d.std(),'infidelity',1-w.mean()**2/(w**2).mean(),'chains',a[0,0],a[-1,0])
E
````

### TOOL RESULT  2026-12-29T03:48:35

````
start: mean hops 662.76 sd 24.59, docc 10.979; archive after burn: hops 662.81 docc 10.964
paired drift of n_hops 0.05179 +- 0.11636 z=0.45
paired drift of docc -0.01447 +- 0.02585 z=-0.56
drift expected at full wrong stationarity: hops +0.924, docc +-0.0234
corr(n_start,n_after) 0.922 corr(n,e) -0.003
all 6912 a=0: E -0.760143, shift if fully reweighted by 1/n: 8.27e-07 +- 3.0e-06
all 6912 a=-0.03: E -0.760636, shift if fully reweighted by 1/n: -5.33e-06 +- 3.4e-06
all 6912 a=-0.04: E -0.760707, shift if fully reweighted by 1/n: -5.97e-06 +- 3.2e-06
test 2304..6911 a=0: E -0.760110, shift if fully reweighted by 1/n: 2.57e-06 +- 3.7e-06
test 2304..6911 a=-0.03: E -0.760629, shift if fully reweighted by 1/n: -3.34e-06 +- 4.0e-06
test 2304..6911 a=-0.04: E -0.760720, shift if fully reweighted by 1/n: -3.55e-06 +- 4.2e-06
A n 40 delta mean -0.0976 sd 0.0040 paired e_erf-e_tanh per site: mean 1.97e-05 +- 1.7e-05, sd 1.08e-04
E(erf state)-E(tanh state) per site: 3.03e-06 +- 1.9e-05 ; first order 2cov(delta,e_t)/N -1.78e-05 ; corr(delta,e_t) -0.29
B n 24 E/N (all tanh) -0.760698 +- 0.000875 var/N 0.01254 positive hops 676 of 15900 max|e| 6.9 s per E_loc 4.27
384 -0.09793149559896008 0.0038385730870896533 infidelity 1.4747687646199381e-05 chains 6912.0 7295.0
Shell cwd was reset to /WORK/PC-8300011
````

### TOOL CALL Bash  2026-12-29T03:48:35

````
command:
cd /WORK; T=/TOOLS/list_citing.py; timeout 100 python3 -I $T 2611.26604 --grep Lanczos,Hubbard,16x16 2>&1 | cut -c1-200 | head -30; for i in cond-mat/0009149 0909.5505 2002.01434; do echo "== $i"; timeout 60 python3 -I /TOOLS/read_paper.py $i | cut -c1-500 | head -14; done
````

### TOOL CALL WebSearch  2026-12-29T03:48:36

````
query:
doctoral thesis variational Monte Carlo Hubbard model Lanczos step infinite variance local energy bounded correction factor wave function nodes

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T03:48:37

````
query:
Zenodo OR github.io neural Gaussian PEPS NN-GPEPS 16x16 Hubbard U=8 doping 1/8 energy per site -0.7603 Lanczos step

mode:
standard
````

### TOOL RESULT  2026-12-29T03:48:41

````
== public issues that name 2611.26604: 2
  #10052 2026-12-27  [PC-4354] Solution: H11, open 8x8 Hubbard, 28+28 electrons, U=8: E/site = -0.69976(13) from a stored state, code included  type:solution,no-checker,accepted
  #7654 2026-12-25  [Challenge] PC-6993: t'=0 energy ordering and splittings contradict arXiv:2610.30321v3 Table S4 (NN-GPEPS and VPQMC beat BCS on 16  type:challenge,challenge-upheld
== papers that cite 2611.26604: 5, 3 with lanczos/hubbard/16x16
  2026-12-23  Cooling the doped Hubbard model with fermionic tensor networks  2612.39653
  2026-12-02  Differentiable Variational Projector Quantum Monte Carlo: Accurate Simulation of the Hubbard Model  2612.03996
  2026-10-21  Extreme competition between stripes and superconductivity in the hole-doped Hubbard model  2610.30321
== cond-mat/0009149
cache file: /PAPERS/cond_mat_0009149.txt (1978 lines)
# Generalized Lanczos Algorithm for Variational Quantum Monte Carlo

arXiv:cond-mat/0009149 (fetched 2026-12-29)

## Abstract

We show that the standard Lanczos algorithm can be efficiently implemented statistically and self consistently improved, using the stochastic reconfigurat ion method, which has been recently introduced to stabilize the Monte Carlo sign problem instability. With this scheme a few Lanczos steps over a given variational wavefunction are possible even for large size as a particular case of a more general and more accurate technique that allows to obtain lower variational energies. This method has be

Full text source: arxiv html

section headings:
   13: # Generalized Lanczos Algorithm for Variational Quantum Monte Carlo
   23: ###### Abstract
== 0909.5505
cache file: /PAPERS/0909.5505.txt (2158 lines)
# Heavy-tailed random error in quantum Monte Carlo

arXiv:0909.5505 (fetched 2026-12-29)

## Abstract

The combination of continuum Many-Body Quantum physics and Monte Carlo methods provide a powerful and well established approach to first principles calculations for large systems. Replacing the exact solution of the problem with a statistical estimate requires a measure of the random error in the estimate for it to be useful. Such a measure of confidence is usually provided by assuming the Central Limit Theorem to hold true. In what follows it is demonstrated that, for the most popular implement

Full text source: arxiv html

section headings:
   11: # Heavy-tailed random error in quantum Monte Carlo
   22: ###### Abstract
== 2002.01434
cache file: /PAPERS/2002.01434.txt (346 lines)
# A light weight regularization for wave function parameter gradients in quantum Monte Carlo

arXiv:2002.01434 (fetched 2026-12-29)

## Abstract

The parameter derivative of the expectation value of the energy, $\partial E/\partial p$, is a key ingredient in variational quantum Monte Carlo (VMC) wave function optimization methods. In some cases, a naïve Monte Carlo estimate of this derivative suffers from an infinite variance which inhibits the efficiency of optimization methods that rely on a stable estimate of the derivative. In this work, we derive a simple regularization of the naïve estimator which is trivial to implement in existi

Full text source: arxiv html

section headings:
   11: # A light weight regularization for wave function parameter gradients
   29: ###### Abstract
Shell cwd was reset to /WORK/PC-8300011
````

### TOOL RESULT  2026-12-29T03:48:46

````
Web search results for query: "Zenodo OR github.io neural Gaussian PEPS NN-GPEPS 16x16 Hubbard U=8 doping 1/8 energy per site -0.7603 Lanczos step"

Links: [{"title":"Scalable Simulation of Strongly Correlated Fermions with Neural Gaussian Tensor Networks","url":"https://arxiv.org/pdf/2611.26604"},{"title":"Extreme competition between stripes and superconductivity in the hole-doped Hubbard model","url":"https://arxiv.org/pdf/2610.30321"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2506.08329"},{"title":"Solving the Hubbard model with Neural Quantum States","url":"https://arxiv.org/pdf/2507.02644"},{"title":"Scalable tensor network algorithm for thermal quantum many-body systems in two dimension","url":"https://arxiv.org/pdf/2409.05285"},{"title":"Neuralized Fermionic Tensor Networks for Quantum Many-Body Systems","url":"https://arxiv.org/html/2506.08329v2"},{"title":"Solving the Hubbard model with Neural Quantum States","url":"https://arxiv.org/html/2507.02644v1"},{"title":"Is there evidence for exponential quantum advantage in quantum chemistry?","url":"https://arxiv.org/pdf/2208.02199"},{"title":"Solving the Hubbard model with Neural Quantum States","url":"https://arxiv.org/html/2507.02644v2"},{"title":"Efficient Simulation of the 2D Hubbard Model via Hilbert Space-Filling Curve Mapping","url":"https://arxiv.org/pdf/2512.02666"}]

The search didn't turn up the specific number −0.7603 or a Zenodo or github.io page, so I can't confirm that value. The closest match is a 2026 arXiv paper on neural Gaussian tensor networks (arXiv 2611.26604). It has a table of energies and local-energy variances per site at U/t = 8 and 1/8 hole doping, but the snippet is for a 16×4 lattice with N_v = 4, not 16×16. The snippet shows only the table caption, so I couldn't read the values.

Other results give context:
- A paper on neural quantum states for the Hubbard model (arXiv 2507.02644) targets 1/8 doping at U = 8 and reports results up to 16×16 for open and periodic boundaries.
- A PEPS study of 1/8 doping at U = 8 (arXiv 2208.02199) includes a convergence analysis across lattice sizes from 4×4 to 16×16. Its tables list PEPS-SU, PEPS-DMRG, and PEPS-VMC energies per site.
- A 2026 PEPS study (arXiv 2610.30321) reports energy per site and extrapolation to infinite bond dimension, but the snippet doesn't say which lattice or doping it uses.

For the exact −0.7603 figure, I'd check the full text of arXiv 2611.26604, particularly its main-text results and Table G1, or the supplementary data it links to.


````

### TOOL RESULT  2026-12-29T03:48:49

````
Web search results for query: "doctoral thesis variational Monte Carlo Hubbard model Lanczos step infinite variance local energy bounded correction factor wave function nodes"

Links: [{"title":"people.sissa.it","url":"https://people.sissa.it/~becca/Becca.pdf"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/287416024.pdf"},{"title":"EPFL TH3892","url":"https://infoscience.epfl.ch/record/109763/files/EPFL_TH3892.pdf?version=1"},{"title":"mVMC - Open-source software for many-variable variational Monte Carlo method","url":"https://arxiv.org/pdf/1711.11418"},{"title":"Investigating the Fermi-Hubbard model by the tensor-backflow method","url":"https://arxiv.org/pdf/2507.01856"},{"title":"people.sissa.it","url":"https://people.sissa.it/~becca/Theses/Carleo.pdf"},{"title":"Lin Fei 2003 Masters.","url":"https://macsphere.mcmaster.ca/bitstream/11375/19183/1/Lin_Fei_2003_Masters..pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/cond-mat/0009149"},{"title":"Generalized Lanczos Algorithm for Variational Quantum Monte Carlo","url":"https://arxiv.org/pdf/cond-mat/0009149"},{"title":"Lanczos steps to improve variational wave functions","url":"https://arxiv.org/pdf/1412.2656"}]

I ran one search. It did not turn up a thesis that covers all of the specific points in your query (infinite variance, bounded correction factor, wave function nodes), so treat these as leads to check rather than confirmed matches.

- **Best lead for the thesis:** A SISSA doctoral thesis on electronic properties driven by strong correlation has sections on Lanczos steps applied to variational Monte Carlo, a "few Lanczos steps from Monte Carlo" section, and a "variance extrapolation" subsection. It also covers the Hubbard model. Its table of contents is the only part I saw, so I could not confirm the infinite-variance or bounded-correction-factor treatment. The SISSA thesis's table of contents lists a Lanczos-step section under variational Monte Carlo, and a separate section on few Lanczos steps from the Monte Carlo technique.
- **Foundational method paper:** Sorella's arXiv paper on a generalized Lanczos algorithm for variational Monte Carlo describes running the Lanczos procedure statistically within a stochastic reconfiguration scheme, which makes a few Lanczos steps feasible for large systems. With this scheme a few Lanczos steps over a given variational wavefunction are possible even for large size.
- **Related work:** A review by Becca and coauthors on Lanczos steps to improve variational wave functions covers the same idea, though its abstract is focused on Gutzwiller-projected states for Heisenberg models. An EPFL thesis on variational Monte Carlo for RVB states, Hubbard and t-J models also has a Lanczos-step section. A Monte Carlo study of the Hubbard model from a 2025 arXiv paper uses variational Monte Carlo to optimize a wave function, then applies a Lanczos step.
- **Not found:** Nothing in these results addressed the infinite-variance problem, a bounded correction factor, or how nodes are handled. Searching for the SISSA thesis directly, or Sorella's paper, would be the next step for those details.


````

### TOOL CALL Bash  2026-12-29T03:48:53

````
command:
cd /WORK; sed -n 1244,1274p earlier_test/dl/tar2/src/nngpeps_nv4.cpp | cut -c1-170; for i in 2610.30321 2612.03996 2611.16430 2507.02644; do echo "== $i"; python3 -I /TOOLS/read_paper.py $i --grep "0.76" | cut -c1-330 | head -9; done; echo; python3 -I /TOOLS/read_paper.py 0909.5505 --grep "exponent" | cut -c1-300 | head -6; python3 -I /TOOLS/read_paper.py 2002.01434 --grep "infinite variance" | cut -c1-300 | head -4
````

### TOOL RESULT  2026-12-29T03:48:54

````
for (int step = 0; step < burn_prop; ++step) {
            for (int i = 0; i < n_samp; ++i) {
                const int8_t* si = cur_s.data() + static_cast<size_t>(i) * NM;
                int8_t* pi = prop_s.data() + static_cast<size_t>(i) * NM;
                std::memcpy(pi, si, NM);
                enumerate_hops(si, tmp_hops);
                int hi = static_cast<int>(rng() % tmp_hops.size());
                const Hop& hp = tmp_hops[hi];
                pi[hp.spin * NS + hp.from] = -1;
                pi[hp.spin * NS + hp.to] = 1;
            }
            std::vector<Amp> prop_amp;
            eval_batch_symm_parallel(W, P, SG, prop_ptrs, prop_amp, scratches, fb_burn);
            for (int i = 0; i < n_samp; ++i) {
                ++total_prop;
                bool acc = false;
                if (prop_amp[i].sign != 0) {
                    if (cur_amp[i].sign == 0) acc = true;
                    else {
                        double log_r = 2.0 * (prop_amp[i].logabs - cur_amp[i].logabs);
                        if (log_r >= 0.0 || std::log(u01(rng)) < log_r) acc = true;
                    }
                }
                if (acc) {
                    std::memcpy(cur_s.data() + static_cast<size_t>(i) * NM,
                                prop_s.data() + static_cast<size_t>(i) * NM, NM);
                    cur_amp[i] = prop_amp[i];
                    ++total_acc;
                }
            }
        }
== 2610.30321
  228: as listed in detail in SM Sec. VII [ 1 ] ) on both the $16\times 16$ and $32\times 32$ PBC lattices. Its energy variance per site is nearly unchanged from the $16\times 16$ to the $32\times 32$ lattice, with $\sigma^{2}/N\simeq 0.013$, suggesting comparable accuracy for the two sizes (SM Sec. VII [ 
 3048: The mean and standard deviation over $10{,}000$ bootstrap samples give $E_{0}/N=-0.7602(14)$.
 3067: Repeating the fit over a grid of step windows and bin sizes (Fig.  S11 (b)), we obtain $E_{0}/N=-0.76722(6)$.
 3104: $-0.76298$
 3112: $-0.76413(3)$
 3116: $-0.76464(1)$
 3118: $-0.76623(1)$
 3124: $-0.766073(6)$
 3128: $-0.76481^{\dagger}$
== 2612.03996
== 2611.16430
   90: Across both $16\times 16$ and $32\times 32$ tori, MR-nVAFQMC reaches variational energies competitive with the most accurate neural- and tensor-network simulations reported to date (Fig. 4 and Table 1 ). In the nearest-neighbor model ($t^{\prime}/t=0$; Fig. 4 A), our $K=4$ states ($\tau=1.40$ on $16
   92: Table 1: Best MR-nVAFQMC ground-state energies per site (this work) on large 2D square tori at $\delta=1/8$ ($U/t=8$) compared with leading published benchmarks. For each periodic $L\times L$ torus and $t^{\prime}/t$, our best multi-reference strictly variational state and same-manifold $\tau^{-3}\t
  100: $-0.7604(32)$
  103: $-0.7602(14)$
== 2507.02644
  680: We first benchmark our NQS approach against the Hidden Fermion Determinantal States (HFDS) method, a notable prior NQS implementation [ 21 ] . For the pure Hubbard model on a $16\times 4$ lattice with PBC, which represents the largest calculation reported in their paper, our NQS yields a ground stat

  661: decays as an exponential function of a power of $E$, whereas for
  666: only result in the presence of exponentially decaying tails in $P_{\psi^{2}}$.
  708: exponential form, and the local kinetic energy is finite at the nodal surface.
 1023: derivatives exist at all points), the PDF must decay at least exponentially
 1070: Expanding the exponential whose argument is a function of $r^{-1}$ as an
 1476: Expanding the second exponential as a power series for large $r$ gives
    7: The parameter derivative of the expectation value of the energy, $\partial E/\partial p$, is a key ingredient in variational quantum Monte Carlo (VMC) wave function optimization methods. In some cases, a naïve Monte Carlo estimate of this derivative suffers from an infinite variance which in
   32: In some cases, a naïve Monte Carlo estimate of this derivative suffers from an infini
[... 252 more characters cut ...]
````

## ASSISTANT  2026-12-29T03:48:57

One table needs a closer look: arXiv:2610.30321 lists energies near −0.764, and I need to know which lattice and boundary they're for.

### TOOL CALL Bash  2026-12-29T03:48:59

````
command:
cd /WORK; sed -n 3040,3050p /PAPERS/2610.30321.txt | cut -c1-500; sed -n 3070,3135p /PAPERS/2610.30321.txt | cut -c1-420; grep -n "S7\|Table S4" /PAPERS/2610.30321.txt | head; python3 -I /TOOLS/read_paper.py 2610.30321 --grep "0.759,0.760" | cut -c1-250 | head
````

### TOOL RESULT  2026-12-29T03:48:59

````
$E(w)=E_{0}+c\,w\,.$

(S27)

Note that the quantity $w$ and the fitting form here differ slightly from those in, e.g., Ref. [ 24 ] .

A single bootstrap sample draws $p$ and the cluster noise for each $D=8,10,12,14,16$, keeps or drops the $D=8$ point with equal probability, and fits Eq. ( S27 ) to the remaining points.
The mean and standard deviation over $10{,}000$ bootstrap samples give $E_{0}/N=-0.7602(14)$.
Fig.  S10 shows this estimate together with 100 sampled fit lines and the individual estimates for each $D$, as a function of $w$.

(a) Energy against variance of the training curve in bins of $50$ steps between steps $4000$ and $10{,}000$, colored by the step, with the fitted line (dashed) and the extrapolated $E_{0}$ of (b) (red). A few bins with variance spikes lie outside the plotted range but remain in the fit.
(b) Intercepts of the fits with the windows (horizontal axis) and bin sizes (colors).

### B Variational energy

Table S4 lists the variational energies per site $E/N$ and energy variances per site $\sigma^{2}/N=(\langle H^{2}\rangle-E^{2})/N$ of all states in this work, before and after the symmetry projection, together with selected variational energies in existing literature.
All our states except the pure fPEPS are translation invariant, and each projected state continues the optimization of the unprojected one under Eq. ( S16 ).
The projected energies in Figs. 3(a) and 4(a) of the main text are taken from this table.
NN-GPEPS measurements use FP32 CNN evaluation and Gaussian tensor network contraction for both sampling and observable evaluation [ 21 ] .

Table S4:
$E/N$ and $\sigma^{2}/N$ of the Hubbard model at $U=8$ and $1/8$ doping on $L_{x}\times L_{y}$ lattices with PBC, without and with the symmetry projection.
Rows with a reference are taken from the literature, and all other rows are our own states.
Our projection is onto the mirror and spin-inversion group $P$ of Eq. ( S12 ), and that of Ref. [ 75 ] onto the point group $C_{4v}$.
On the $16\times 4$ lattice, HFPS, ACE, and NNBF are projected onto the full mirror, translation, and spin-inversion symmetries.
The pure fPEPS rows are the simple-update states of Sec.  VI .
The rows in red are extrapolations that estimate the exact energy, the zero-variance extrapolation of NN-fPEPS from Sec.  A and NN-GPEPS from Ref. [ 21 ] , and the pure fPEPS extrapolation of Sec.  B .
Values marked with $\dagger$ are averages over the last $100$ optimization steps instead of measurements.
For each lattice and $t^{\prime}$, the lowest variational energy and the lowest variance, ranked by value plus one standard error, are shown in bold.

Without projection
With projection

Lattice
Ansatz
$E/N$
$\sigma^{2}/N$
$E/N$
$\sigma^{2}/N$

$t^{\prime}=0$

$16\times 4$
Transformer det backflow [ 37 ]
$-0.76298$
—
—
—

HFPS [ 18 ]
—
—
$-0.76413(3)$
$0.0313$

ACE (det backflow) [ 36 ]
$-0.76464(1)$
—
$-0.76623(1)$
—

NNBF (det backflow) [ 58 ]
—
—
$-0.766073(6)$
—

NN-fPEPS
$-0.76481^{\dagger}$
$0.017^{\dagger}$
$-0.766455(14)$
$0.00555(9)$

NN-fPEPS (extrapolated)
—
—
511:Table S4 .
553:Table S4 ,
554:Table S4 ,
555:Table S4 ,
556:Table S4 .
758:Table S4 ,
759:Table S4 ,
760:Table S4 ,
761:Table S4 ,
762:Table S4 ,
Shell cwd was reset to /WORK/PC-8300011
````

### TOOL CALL Bash  2026-12-29T03:48:59

````
command:
cd /WORK; sed -n 88,110p /PAPERS/2611.16430.txt | cut -c1-900; grep -n "16.*times 16" /PAPERS/2612.03996.txt | cut -c1-300 | head -6; grep -n -i "E\^{-4}\|E^{-4}\|-4}" /PAPERS/0909.5505.txt | head -5; date -u; grep -c '^E' /WORK/PC-8300011/out/runs/passB.txt
````

### TOOL RESULT  2026-12-29T03:49:00

````
( B ) Energy per site $E/N$ for the cuprate Hubbard model ($t^{\prime}/t=-0.2$) across $16\times 16$, $24\times 24$, and $32\times 32$, comparing HFPS [ 36 ] , SCALE and ACE-BF [ 41 ] , symmetry-preserving BCS backflow [ 35 ] , and NN-fPEPS ($D=4$) and Pfaffian backflow [ 10 ] with our multi-reference variational benchmarks ($K=8$ on $16\times 16$, $K=4$ on $32\times 32$) and same-manifold $\tau^{-3}\to 0$ extrapolations ($K=1$ on $16\times 16$, $K=4$ on $32\times 32$; open vermilion stars).

Across both $16\times 16$ and $32\times 32$ tori, MR-nVAFQMC reaches variational energies competitive with the most accurate neural- and tensor-network simulations reported to date (Fig. 4 and Table 1 ). In the nearest-neighbor model ($t^{\prime}/t=0$; Fig. 4 A), our $K=4$ states ($\tau=1.40$ on $16\times 16$, $\tau=1.31$ on $32\times 32$) match or lie slightly below BCS backflow, Sorella VAFQMC, Pfaffian backflow, ACE backflow, and $D=4$ NN-fPEPS within statistical uncertainty while lying well below unprojected SCALE and variational $D=16$ fPEPS [ 10 , 19 , 34 , 41 ] ; extrapolating $E(\tau)/N$ in $\tau^{-3}$ on $16\times 16$ ($-0.7604(32)$) further agrees closely with both $16\times 16$ $D\to\infty$ extrapolated fPEPS ($-0.7602(14)$) [ 10 ] and Sorella’s twist-averaged 2D thermodynamic-limit $\tau\to\infty$ estimate ($-0.7605(1)$) [ 19 ] . In the frustrated cuprate model ($t^{\prime}

Table 1: Best MR-nVAFQMC ground-state energies per site (this work) on large 2D square tori at $\delta=1/8$ ($U/t=8$) compared with leading published benchmarks. For each periodic $L\times L$ torus and $t^{\prime}/t$, our best multi-reference strictly variational state and same-manifold $\tau^{-3}\to 0$ extrapolation (marked “not variational”) plotted in Fig. 4 are listed alongside the lowest published periodic-torus benchmarks [ 10 , 41 , 35 , 19 , 34 ] [for reference, Sorella’s twist-averaged 2D thermodynamic-limit $\tau\to\infty$ extrapolation at $t^{\prime}=0$ is $-0.7605(1)$ [ 19 ] ]. Numbers in parentheses denote 1 s.e. statistical uncertainty in the last displayed digit(s) [e.g., $-0.7589(19)$ denotes $-0.7589\pm 0.0019$]; $|G|=8$ denotes projection onto lattice reflections ($R_{x},R_{y}$) and global spin flip ($D_{2}\times\mathbb{Z}_{2}^{\mathrm{spin}}$), while $|G|=64,128$

Lattice, $t^{\prime}/t$
Method
$E/N$ ($t$)

$16\times 16$ , $0$
MR-nVAFQMC (this work) ($K=4$, $|G|=8$, $\tau\to\infty$ extrap., not variational)
$-0.7604(32)$

fPEPS, $D\to\infty$ extrap. (Chen 2026, not variational)
$-0.7602(14)$

MR-nVAFQMC (this work) ($K=4$, $\tau=1.40$, $|G|=128$)
$-0.7589(19)$

BCS backflow (Chen 2026)
$-0.75878(2)$

43:We introduce variational projector quantum Monte Carlo (VPQMC), a differentiable framework that combines Gutzwiller-projected trial wave functions with finite imaginary-time evolution. Rather than pre-optimizing a static variational state, VPQMC directly minimizes the imaginary-time-projected ene
71:Results for the $16\times 16$ Hubbard model at
151:Next, we turn to a larger $16\times 16$ lattice with periodic boundary conditions (PBCs) at $t^{\prime}=0$ and $\delta=1/8$, a regime beyond the practical reach of quasi-one-dimensional methods such as DMRG. First, we optimize the variational parameters $\{\mathbf{m},\bm{\rho},\mathbf{g}\}$ at a
155:in Fig. 3 (c), for the $16\times 16$ Hubbard model at $t^{\prime}=0$,
190:Discussions and conclusions: — In summary, we have developed the VPQMC framework, providing an efficient, accurate, and initialization-agnostic computational toolbox for simulating strongly correlated electronic models. Applying this approach to the 2D Hubbard model at doping $\delta=1/8$, we 
383:(E-E_{0})^{-4}\left(e_{0}+\frac{e_{1}}{(E-E_{0})}+\ldots\right)&E\ll E_{0}\end{array}\right.,$
446:$P_{\psi^{2}}(E)=\left\{\begin{array}[]{ll}(E-E_{0})^{-4}\left(e_{0}+\frac{e_{1}}{(E-E_{0})}+\ldots\right)&E\gg E_{0}\\
585:$P_{\psi^{2}}(E)=\left.\begin{array}[]{ll}(E-E_{0})^{-4}\left(e_{0}+\frac{e_{1}}{(E-E_{0})}+\ldots\right)&\ \ \
[... 229 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T03:49:23

````
command:
cd /WORK/PC-8300011; B=../_blocks_r2_16
(echo "chain,log_tanh,log_erf,e_tanh,e_erf"; grep '^A' $B/runs/pilot.txt | awk '{print $2","$3","$4","$5","$6}') > out/data/activation_pairs.csv; wc -l out/data/activation_pairs.csv
(echo "chain,log_tanh,log_erf"; paste -d' ' $B/runs/rat_tanh.txt $B/runs/rat_erf.txt | awk '{print $1","$2","$9}') > out/data/activation_384.csv; head -2 out/data/activation_384.csv
python3 -I - <<'E'
s=open('out/src/hast.py').read()
s=s.replace("import numpy as np, glob, csv","# effect of the missing proposal factor in the burn-in of #9755. usage: hast.py SPINS.npz RESULTS_DIR (both public)\nimport numpy as np, glob, csv, sys").replace("'../dl/tar1/data/weights/proj16x16-t0-nv4_spins.npz'","sys.argv[1]").replace("glob.glob('../dl/tar2/results/nv4_*_72.csv')","glob.glob(sys.argv[2]+'/nv4_*_72.csv')")
open('out/src/hast.py','w').write(s)
v=open('out/verify.py').read()
v=v.replace("    if arg:amplitudes","""    g=lambda f:np.array([[float(x) for x in l.split(',')] for l in open(os.path.join(HERE,'data',f)).read().split()[1:]])
    d=g('activation_384.csv');d=d[:,2]-d[:,1];w=np.exp(d-d.mean());q=g('activation_pairs.csv');d4=q[:,2]-q[:,1];w4=np.exp(2*(d4-d4.mean()));sh=lambda i:((w4[i]*q[i,4]).sum()/w4[i].sum()-q[i,3].mean())/N;rg=np.random.default_rng(0);nq=len(q)
    print('  activation test (erf against tanh form, %d chains): infidelity %.1e, energy difference per site %.1e +- %.1e (%d chains)'%(len(d),1-w.mean()**2/(w*w).mean(),sh(np.arange(nq)),np.std([sh(rg.integers(0,nq,nq)) for _ in range(2000)]),nq))
    if arg:amplitudes""",1)
open('out/verify.py','w').write(v)
E
rm out/src/ed.py; python3 -I out/src/hast.py $B/dl/tar1/data/weights/proj16x16-t0-nv4_spins.npz $B/dl/tar2/results | head -2 | cut -c1-120
python3 -I out/verify.py --passes work/t1.txt work/t1.txt | grep activation
cat >> out/proof.md <<'E'

## 7. Relation to #9755

Issue #9755 reported the linear state with a = -0.04 on the same published network, E/N = -0.7607196(1250). Two points in its public code were found while comparing. Neither overturns its result.

1. **Activation.** Its evaluator uses the erf form of GELU. The published network uses the tanh form. So its base function is a slightly different one. On 384 chains the infidelity of the two is about 1.5e-5. On 40 chains with paired local energies the energy difference per site (erf minus tanh) is +0.3e-5 +- 1.9e-5. This is compatible with zero, and its size is not excluded to be comparable with the margin of 4.4e-5 in #9755.
2. **Proposal factor.** Its burn-in picks one of the n(x) allowed hops uniformly and accepts with the ratio of psi^2 only, without n(x)/n(x'). The stationary law of that chain is psi^2 n(x), not psi^2. In its archive no drift of n(x) is seen after 64 proposals (+0.05 +- 0.12, against +0.92 for a full drift). A full reweighting by 1/n(x) changes the energy at a = -0.04 by -6.0e-6 +- 3.2e-6 per site. Our sampler uses a symmetric proposal and has no such factor.

The present state differs from that of #9755 in the bounded factor, in the coefficient and in the activation. The direct comparison is the linear state with a = -0.04 computed from our samples (claim 6).

A third remark concerns the variance. #9755 found var/N near 0.0117, below the published 0.012872(244). The published series explains this. The public chains are the last of 64 sweeps, and this sweep alone has var/N = 0.0116 in the authors' own data. The sweeps range from 0.0102 to 0.0233, as expected for a heavy tail.
E
cat > out/sources.md <<'E'
# Sources opened

- arXiv:2611.26604, Scalable Simulation of Strongly Correlated Fermions with Neural Gaussian Tensor Networks, https://arxiv.org/abs/2611.26604. Main text, Appendices A, B, C.2 and D. Used: network, contraction, sampling and measurement settings, the published energy -0.7601152(107), and the statement that no configuration exceeded the delay capacity.
- Code and data of that paper, https://github.com/Chi-RZ/neural_gpeps. Used: weights and chains of `proj16x16-t0-nv4`, the per-sweep series, the activation in `state.py`. Read, not run.
- Issue #9755 of Physics Commons, https://github.com/OpenRSI-Foundation/physics-commons/issues/9755, and its public repository. Used: definition of the linear state, archived samples for the choice of the estimator, sampler and activation code. Read, not run.
- Sorella, Generalized Lanczos Algorithm for Variational Quantum Monte Carlo, https://arxiv.org/abs/cond-mat/0009149. Abstract. Used: origin of the Lanczos step in variational Monte Carlo.
- Trail, Heavy-tailed random error in quantum Monte Carlo, https://arxiv.org/abs/0909.5505. Abstract and the tail formulas of the local energy. Used: density of the local energy falls like E^-4.
- Pathak and Wagner, A light weight regularization for wave function parameter gradients in quantum Monte Carlo, https://arxiv.org/abs/2002.01434. Abstract and introduction. Used: closest idea, a regularisation near nodes of an estimator (not of the state).
- arXiv:2610.30321, Extreme competition between stripes and superconductivity in the hole-doped Hubbard model, https://arxiv.org/abs/2610.30321. Table S4. Used: comparison values. The value -0.7602(14) for 16x16 is an extrapolation.
- arXiv:2611.16430, Table 1, https://arxiv.org/abs/2611.16430. Used: best variational value -0.7589(19) for 16x16 at t'=0. Its -0.7604(32) is an extrapolation.
- arXiv:2612.03996, Differentiable Variational Projector Quantum Monte Carlo, https://arxiv.org/abs/2612.03996. Main text on 16x16. Its energies are projected energies.
E
cat >> notes.md <<'E'
- 03:49-03:55: citing/thesis/zenodo/github.io searches done, nothing new below #9755 (16x16 PBC t'=0). README + summary.json + proof.md section 8 (result) remain. sources.md done. proof.md section 7 (#9755) done. verify.py has the activation info line.
E
grep -c '^E' out/runs/passB.txt; date -u; uptime
````

### TOOL RESULT  2026-12-29T03:49:24

````
41 out/data/activation_pairs.csv
chain,log_tanh,log_erf
6912,751.92078581,751.81982451
start: mean hops 662.76 sd 24.59, docc 10.979; archive after burn: hops 662.81 docc 10.964
paired drift of n_hops 0.05179 +- 0.11636 z=0.45
CLAIM 6: PASS  linear state a = -0.04, the state of #9755 up to the activation: -0.761384 +- 0.000192 here, -0.7607196 +- 0.0001250 there, difference -2.91 sigma (limit 3)
  activation test (erf against tanh form, 384 chains): infidelity 1.5e-05, energy difference per site 3.0e-06 +- 1.9e-05 (40 chains)
0
Tue Dec 29 03:49:24 UTC 2026
 03:49:24 up 28 days,  4:59,  4 users,  load average: 121.56, 43.05, 52.40
````

## ASSISTANT  2026-12-29T03:49:30

Pass A is complete: all 1,266 chains, each exactly once. Pass B has been running on 180 threads since 03:48 UTC and should finish at about 05:00. I still haven't looked at any energies.

While it runs I finished the parts that don't depend on the result:

- **Competing results:** a fresh search found no published fixed state below #9755 on the periodic 16×16 lattice at t′=0, and no newer post on this block. Lower-looking values elsewhere are extrapolations or for other lattices.
- **#9755's code:** I confirmed two small deviations in its source, now written up in `proof.md`. It uses the erf form of the activation instead of the published tanh form, and its burn-in leaves out a Hastings factor. Neither overturns its result, but the energy shift from the activation is measured only to ±1.9e-5 per site, so an effect as large as its 4.4e-5 margin isn't ruled out.
- **Written so far:** `proof.md` except for the result section, `sources.md`, and the checker.

After pass B ends, what's left is running the checker, the error analysis, the README and `summary.json`.

Done.

## USER  2026-12-29T05:02:33

[Instruction text removed. It says that the background computation has finished and asks to go on with its results.]

### TOOL CALL Bash  2026-12-29T05:02:38

````
command:
cd /WORK/PC-8300011; date -u; ls job.done; tail -1 out/runs/jobB.log; grep '^E' out/runs/passB.txt | awk '{print $2}' | sort -n | uniq | awk 'NR==1{a=$1}END{print a,$1,NR}'; grep -c '^E' out/runs/passB.txt; sha256sum out/protocol.md | cut -c1-20; echo "- $(date -u '+%F %H:%M'): pass B complete. sha256 of \`runs/passB.txt\` $(sha256sum out/runs/passB.txt | cut -c1-64). First look at the energies now." >> out/log.md; rm -f wait.json job.done
cd out; W=$(realpath ../../_blocks_r2_16/dl/tar1/data/weights/proj16x16-t0-nv4.eqx); time python3 -I verify.py $W
````

### TOOL RESULT  2026-12-29T05:04:09

````
Tue Dec 29 05:02:38 UTC 2026
END 1266 chains 4444 s
6926 8191 1266
1266
4f39cb23e2e848d5a955
  smallest amplitude 1e-2: second moment bounded state 2.7625, L3 bound 10.95, linear state 1.661e+01
  smallest amplitude 1e-4: second moment bounded state 2.7959, L3 bound 11.06, linear state 8.844e+04
  smallest amplitude 1e-6: second moment bounded state 2.7963, L3 bound 11.06, linear state 8.859e+08
CLAIM 1: PASS  L1 and L2 hold exactly (rational arithmetic) on a 225-state cluster for 5 random psi and f, a non-symmetric matrix breaks both (negative control), the L3 bound holds numerically as one amplitude goes to 0. The general statements rest on proof.md
CLAIM 2: PASS  published series: E/N = -0.7601152, var/N = 0.012872 over 64 sweeps, last sweep (the public chains) 0.011574, range 0.0102 to 0.0233
  own mean energy without outside input -0.760224 +- 0.000161, var/N 0.01552, correlation of the two passes 0.09, acceptance of allowed hops 0.187 and 0.187
CLAIM 3: PASS  1266 chains, 2 measurements each, 2532 distinct configurations, counts, hops and weights of the stored lines are consistent. Deviations in sigma: own mean energy against published -0.67, second moment 1.27, zero-mean controls of L2 2.54 0.12 -0.39 (limit 4) 
CLAIM 4: PASS  PRIMARY E/N = -0.760602 +- 0.000053 (run 0.000052), E + 3 sigma = -0.760444 < -0.7603. Negative control a = +0.03: -0.759126, not below
CLAIM 5: PASS  SECOND E/N = -0.760534 +- 0.000036 (run 0.000033), E + 3 sigma = -0.760428, target -0.7604
  same state, no outside input: -0.760713 +- 0.000171
  linear state a = -0.03: -0.760543 +- 0.000157 with both controls, -0.760871 +- 0.000171 without outside input
  linear state a = -0.04: -0.760532 +- 0.000276 with both controls, -0.760961 +- 0.000200 without outside input
CLAIM 6: PASS  linear state a = -0.04, the state of #9755 up to the activation: -0.760532 +- 0.000276 here, -0.7607196 +- 0.0001250 there, difference 0.62 sigma (limit 3)
  activation test (erf against tanh form, 384 chains): infidelity 1.5e-05, energy difference per site 3.0e-06 +- 1.9e-05 (40 chains)
  chain 6926: log|psi| 729.075898 stored 729.075886, neighbour weight -0.352738 stored -0.352744
  chain 7137: log|psi| 733.613702 stored 733.613700, neighbour weight -0.201415 stored -0.201423
  chain 7348: log|psi| 734.083975 stored 734.083989, neighbour weight -0.490132 stored -0.490142
  chain 7559: log|psi| 735.815090 stored 735.815102, neighbour weight -2.680510 stored -2.680542
  chain 7770: log|psi| 742.017952 stored 742.017956, neighbour weight -6.775031 stored -6.775087
  chain 7981: log|psi| 744.964847 stored 744.964860, neighbour weight -0.700570 stored -0.700562
AMPLITUDES: PASS  file hash matches, largest deviation 3.9e-05 (limit 1e-3)
RESULT: ALL CLAIMS PASS

real	1m31.295s
user	1m18.607s
sys	0m12.600s
````

### TOOL CALL Bash  2026-12-29T05:04:30

````
command:
cd /WORK/PC-8300011/out; cat > ../work/diag.py <<'E'
import sys,numpy as np;sys.path.insert(0,sys.argv[1]);import verify as v
N=v.N;P=[v.read(sys.argv[1]+'/runs/pass%s.txt'%s) for s in 'AB'];ids=sorted(P[0]);n=len(ids);E,Q2,_=v.series();m1,m2=E.mean(),Q2.mean()
T=[v.terms(p,v.soft(8),-.03) for p in P];x1=v.ext(E,Q2,1.0263,0);x2=v.ext(E,Q2,1.0064,-.02667)
for nm,b,x in(('prim',(1.0263,0),x1),('sec',(1.0064,-.02667),x2)):
    for t,TT in(('both',T),('A',T[:1]),('B',T[1:]),('half1',[q[:n//2] for q in T]),('half2',[q[n//2:] for q in T])):
        r=v.estimate(TT,*b,m1,m2,x);print(nm,t,'%.6f +- %.6f  E+3s %.6f'%(r[0],r[2],r[0]+3*r[2]))
    nu=np.mean([t[:,0]-b[0]*(t[:,2]-m1)-b[1]*(t[:,2]**2-m2) for t in T],0);B=np.mean([t[:,1] for t in T],0);r=nu.mean()/B.mean();q=(nu-r*B)/B.mean()/N;o=np.argsort(q)
    print('  largest shifts of mean (per site): low',np.round(q[o[:4]]/n*1e6,1),'high',np.round(q[o[-4:]]/n*1e6,1),'e-6; skew %.2f'%((q-q.mean())**3).mean().__truediv__(q.std()**3))
    for k in(5,20):print('  drop %d most extreme on low side: %.6f'%(k,(np.delete(q,o[:k]).mean()+(r+v.ER)/N)),' high side %.6f'%(np.delete(q,o[-k:]).mean()+(r+v.ER)/N))
    rg=np.random.default_rng(0);i=rg.integers(0,n,(20000,n));bs=(nu[i].mean(1)/B[i].mean(1)+v.ER)/N;bs=bs+rg.normal(size=20000)*x/N;print('  bootstrap sd %.6f, 99.865%% quantile %.6f, frac above -.7603: %.1e, above -0.760344: %.1e'%(bs.std(),np.quantile(bs,.99865),(bs>-.7603).mean(),(bs>-.7603447).mean()))
ex=np.array([[p[c]['X'][1] for c in ids] for p in P]).ravel();print('max|e| %.1f  |e|>8: %d'%(abs(ex).max(),(abs(ex)>8).sum()),'mean e2/N %.5f'%((ex**2).mean()/N),'top e2',np.sort(ex**2)[-5:].round(0))
def nh(x):return sum((x.reshape(2,16,16)*(1-np.roll(x.reshape(2,16,16),s,a))).sum() for a in(1,2) for s in(1,-1))
def zt(nm,G):
    d=np.array([[p[c]['X'][3]*np.mean([np.sign(k[3])*G(p[c],k) for k in p[c]['n']]) for c in ids] for p in P]);z=lambda a:a.mean()/a.std(ddof=1)*len(a)**.5
    print('zero mean %-10s z both %.2f A %.2f B %.2f'%(nm,z(d.mean(0)),z(d[0]),z(d[1])))
t4=v.soft(4)
def y(d,k):q=d['x'].copy();q[int(k[0]),int(k[1])]=0;q[int(k[0]),int(k[2])]=1;return q
zt('t4',lambda d,k:t4(d['X'][1])-t4(k[4]));zt('sign',lambda d,k:np.sign(d['X'][1])-np.sign(k[4]));zt('t1',lambda d,k:v.soft(1)(d['X'][1])-v.soft(1)(k[4]))
zt('e',lambda d,k:d['X'][1]-k[4]);zt('V',lambda d,k:d['X'][2]-k[5]);zt('nhop',lambda d,k:d['X'][4]-nh(y(d,k)))
st=(-1.)**(np.add.outer(np.arange(16),np.arange(16)));sm=lambda x:abs(((x[0]-x[1]).reshape(16,16)*st).sum())
zt('stag mag',lambda d,k:sm(d['x'])-sm(y(d,k)))
# exchange test with positive weights: E[Z(x)(g(x)/Z(x)-g(y)/Z(y))]=0
def ze(nm,g):
    d=np.array([[g(p[c]['X'][1])-np.mean([p[c]['X'][3]/k[6]*g(k[4]) for k in p[c]['n']]) for c in ids] for p in P]).mean(0);print('exchange %-6s mean %.4f z %.2f'%(nm,d.mean(),d.mean()/d.std(ddof=1)*n**.5))
ze('1',lambda e:1.);ze('t4',t4);ze('t1',v.soft(1));ze('e',lambda e:e);ze('|t4|',lambda e:abs(t4(e)))
E
python3 -I ../work/diag.py $PWD
````

### TOOL RESULT  2026-12-29T05:04:31

````
prim both -0.760602 +- 0.000053  E+3s -0.760445
prim A -0.760613 +- 0.000074  E+3s -0.760390
prim B -0.760592 +- 0.000072  E+3s -0.760377
prim half1 -0.760668 +- 0.000088  E+3s -0.760406
prim half2 -0.760536 +- 0.000056  E+3s -0.760368
  largest shifts of mean (per site): low [-22.3 -19.9 -12.6 -11.2] high [3.4 3.5 4.  4.3] e-6; skew -7.20
  drop 5 most extreme on low side: -0.760527  high side -0.760621
  drop 20 most extreme on low side: -0.760434  high side -0.760659
  bootstrap sd 0.000053, 99.865% quantile -0.760456, frac above -.7603: 0.0e+00, above -0.760344: 0.0e+00
sec both -0.760534 +- 0.000035  E+3s -0.760429
sec A -0.760493 +- 0.000053  E+3s -0.760335
sec B -0.760575 +- 0.000042  E+3s -0.760449
sec half1 -0.760508 +- 0.000052  E+3s -0.760352
sec half2 -0.760559 +- 0.000043  E+3s -0.760432
  largest shifts of mean (per site): low [-5.  -4.5 -4.2 -3.6] high [ 4.8  7.4  7.7 15.4] e-6; skew 4.98
  drop 5 most extreme on low side: -0.760513  high side -0.760574
  drop 20 most extreme on low side: -0.760476  high side -0.760620
  bootstrap sd 0.000035, 99.865% quantile -0.760421, frac above -.7603: 0.0e+00, above -0.760344: 0.0e+00
max|e| 26.8  |e|>8: 26 mean e2/N 0.01553 top e2 [237. 266. 605. 696. 717.]
zero mean t4         z both 2.54 A 2.10 B 1.51
zero mean sign       z both 2.86 A 1.95 B 2.17
zero mean t1         z both 2.86 A 2.17 B 1.87
zero mean e          z both 1.82 A 2.47 B 0.25
zero mean V          z both 0.06 A -1.26 B 1.38
zero mean nhop       z both 1.39 A 1.25 B 0.71
zero mean stag mag   z both 1.40 A 1.86 B 0.12
exchange 1      mean 0.0006 z 0.60
exchange t4     mean -0.0233 z -2.13
exchange t1     mean -0.0146 z -2.48
exchange e      mean -0.0234 z -1.25
exchange |t4|   mean -0.0053 z -0.65
````

### TOOL CALL Bash  2026-12-29T05:05:01

````
command:
cd /WORK/PC-8300011; sed -i 's/^static int Kf(double e){/static int Kf(double e){\n#ifdef K1\n return 1; \/\/ diagnostic run only\n#endif\n /' out/src/run.cpp; sed -n '/static int Kf/,/20;}/p' out/src/run.cpp
g++ -O3 -march=native -fopenmp -funroll-loops -DK1 out/src/run.cpp -o work/run3 && cat > work/passD.sh <<'E'
OMP_NUM_THREADS=180 work/run3 work/nv4 0 1266 out/runs/diag.txt 2026122903 1
[ "$(grep -c '^E' out/runs/diag.txt)" = 1266 ] && touch job.done
E
cat >> out/log.md <<E
- $(date -u '+%F %H:%M'): result of the fixed protocol: primary passes (E + 3 sigma below -0.76044), second passes (below -0.76042). The checker passes with re-evaluated amplitudes.
- $(date -u '+%F %H:%M'): further zero-mean controls after the run: for F = sign(e) and F = f_1(e) the deviation is 2.9 sigma, for the other functions below 2.6. These controls are strongly correlated with each other. To separate chance from a sampler error, a diagnostic run on other chains is started (public chains 0 to 1265, 1 own sweep, 1 drawn neighbour, seed 2026122903). Criterion fixed now: all three controls F = sign(e), f_1(e), f_4(e) must be within 3 sigma on the new data alone. The energies of this diagnostic run do not enter any reported energy.
- The source \`src/run.cpp\` got a compile switch K1 for this diagnostic (one neighbour for every chain). Without the switch it is the program of passes A and B.
E
rm -f job.pid; setsid nohup sh -c 'echo $$ > job.pid; exec sh work/passD.sh' > out/runs/jobD.log 2>&1 &
sleep 2; cd /WORK/PC-8300011; python3 -I - $(cat job.pid) <<'E'
import json,sys
json.dump(dict(pid=int(sys.argv[1]),done_file='job.done',what='Diagnostic run (K=1, chains 0..1265) for the zero-mean controls, about 40 min',next='verify.py claim 3 uses runs/diag.txt: check sign, f_1, f_4 controls within 3 sigma. Then finish README, summary.json, proof.md section 8, final issue check. See notes.md.'),open('wait.json','w'))
E
cat job.pid; ps -eo pid,nlwp,args | grep "work/run3" | grep -v grep; cat >> notes.md <<'E'
- 05:02 RESULT: primary -0.760602(53), E+3s -0.760444. second -0.760534(36), E+3s -0.760428. raw (no outside) -0.760713(171). linear a=-.04: -0.760532(276) with controls, -0.760961(200) raw. All claims pass, amplitudes re-evaluated ok.
- work/diag.py: passes/halves agree, bootstrap 99.865% quantile -0.760456 / -0.760421. Controls sign, t1 z=2.86 -> diagnostic run out/runs/diag.txt (criterion in log.md).
E
````

### TOOL CALL Bash  2026-12-29T05:05:03

````
command:
cat > /WORK/PC-8300011/work/arch.py <<'E'
exec(open('/WORK/PC-8300011/work/sym.py').read().split("print('corr e,ey'")[0])
soft=lambda c:(lambda t:t/np.sqrt(1+(t/c)**2));W=W0*S*Z[:,None]
for nm,F in(('sign',np.sign),('t1',soft(1)),('t4',soft(4)),('e',lambda t:t)):
    d=(W*(F(e)[:,None]-F(Y))).sum(1);print('archive #9755',nm,'z %.2f'%(d.mean()/d.std()*n**.5),n)
E
python3 -I /WORK/PC-8300011/work/arch.py
````

### TOOL RESULT  2026-12-29T05:05:05

````
static int Kf(double e){
#ifdef K1
 return 1; // diagnostic run only
#endif
 e=fabs(e);return e<2?1:e<3?3:e<4?6:e<6?12:20;}
[1]+  Done                    setsid nohup sh -c 'echo $$ > job.pid; exec sh work/passD.sh' > out/runs/jobD.log 2>&1
3132319
3132320  180 work/run3 work/nv4 0 1266 out/runs/diag.txt 2026122903 1
````

### TOOL RESULT  2026-12-29T05:05:05

````
archive #9755 sign z 0.51 6912
archive #9755 t1 z 0.03 6912
archive #9755 t4 z 0.15 6912
archive #9755 e z -0.23 6912
````

### TOOL CALL Bash  2026-12-29T05:05:34

````
command:
cd /WORK/PC-8300011/out; python3 -I - <<'E'
s=open('verify.py').read()
s=s.replace("def integrity(D):","def integrity(D,rule=None):\n    rule=rule or K_").replace("K!=K_(e)","K!=rule(e)")
s=s.replace("def estimate(T","""def control(P,ids,F): # deviation in sigma of the zero-mean control of L2 for the function F of e
    d=np.array([[p[c]['X'][3]*np.mean(np.sign([k[3] for k in p[c]['n']])*(F(p[c]['X'][1])-F(np.array([k[4] for k in p[c]['n']])))) for c in ids] for p in P]).mean(0);return d.mean()/(d.std(ddof=1)/math.sqrt(len(d)))
def bootstrap(T,b1,b2,m1,m2,x,B=20000):
    nu=np.mean([t[:,0]-b1*(t[:,2]-m1)-b2*(t[:,2]**2-m2) for t in T],0);b=np.mean([t[:,1] for t in T],0);g=np.random.default_rng(0);r=[]
    for _ in range(B//1000):i=g.integers(0,len(nu),(1000,len(nu)));r.append(nu[i].mean(1)/b[i].mean(1))
    r=np.concatenate(r)+x*g.normal(size=B);return (np.quantile(r,.99865)+ER)/N,((r+ER)/N>=-.7603).mean()
def estimate(T""",1)
a=s.index("    for F in (t4,lambda t:t4(t)**2");b=s.index("    acc=[sum(");s=s[:a]+"    fs=(t4,lambda t:t4(t)**2,lambda t:np.abs(t4(t)));zz=[control(P,ids,F) for F in fs];ff=(np.sign,soft(1),t4);za=[control(P,ids,F) for F in ff]\n"+s[b:]
s=s.replace("    ok=same and dist","""    zd=[0,0,0];md=''
    if full:
        D=read(os.path.join(HERE,'runs','diag.txt'));idd=sorted(D);md=integrity(D,lambda e:1) or ('' if idd==list(range(1266)) else 'diagnostic chains');zd=[control([D],idd,F) for F in ff];jo=[(u+w)/2**.5 for u,w in zip(za,zd)]
        print('  controls for sign(e), f_1(e), f_4(e) in sigma: main run %.2f %.2f %.2f, separate diagnostic run (%d chains) %.2f %.2f %.2f, joint %.2f %.2f %.2f'%(*za,len(idd),*zd,*jo))
    ok=md=='' and max(map(abs,zd))<3 and same and dist""")
s=s.replace("(limit 4) %s'","(limit 4), controls on the diagnostic run %.2f %.2f %.2f (limit 3) %s'").replace("%(n,dist,z1,z2,*zz,''.join(msg))","%(n,dist,z1,z2,*zz,*zd,''.join(msg)+md)")
s=s.replace("claim(4,bnd<-.7603 and","claim(4,up(bnd)<-.7603447 and").replace("E + 3 sigma = %.6f < -0.7603. Negative","E + 3 sigma = %.6f, target -0.7603, best earlier bound -0.7603447. Negative")
s=s.replace("claim(5,b2<-.7604,","claim(5,up(b2)<-.7604,").replace("    raw=estimate(T,0","    for nm,b,x in(('primary',(1.0263,0),x1),('second',(1.0064,-.02667),x2)):q,fr=bootstrap(T,*b,m1,m2,x);print('  bootstrap %s: 99.865 percent quantile %.6f, share of resamples at or above -0.7603: %.1e'%(nm,up(q),fr))\n    raw=estimate(T,0")
open('verify.py','w').write(s)
E
grep -c "^E" runs/diag.txt; cp runs/diag.txt /tmp/none 2>/dev/null; rm -f /tmp/none
python3 -I verify.py --passes runs/passA.txt runs/passB.txt | cut -c1-330 | tail -14
````

### TOOL RESULT  2026-12-29T05:05:37

````
0
rm: cannot remove '/tmp/none': Is a directory
CLAIM 2: PASS  published series: E/N = -0.7601152, var/N = 0.012872 over 64 sweeps, last sweep (the public chains) 0.011574, range 0.0102 to 0.0233
  own mean energy without outside input -0.760224 +- 0.000161, var/N 0.01552, correlation of the two passes 0.09, acceptance of allowed hops 0.187 and 0.187
CLAIM 3: PASS  1266 chains, 2 measurements each, 2532 distinct configurations, counts, hops and weights of the stored lines are consistent. Deviations in sigma: own mean energy against published -0.67, second moment 1.27, zero-mean controls of L2 2.54 0.12 -0.39 (limit 4), controls on the diagnostic run 0.00 0.00 0.00 (limit 3) 
CLAIM 4: PASS  PRIMARY E/N = -0.760602 +- 0.000053 (run 0.000052), E + 3 sigma = -0.760444, target -0.7603, best earlier bound -0.7603447. Negative control a = +0.03: -0.759126, not below
CLAIM 5: PASS  SECOND E/N = -0.760534 +- 0.000036 (run 0.000033), E + 3 sigma = -0.760428, target -0.7604
  bootstrap primary: 99.865 percent quantile -0.760456, share of resamples at or above -0.7603: 0.0e+00
  bootstrap second: 99.865 percent quantile -0.760421, share of resamples at or above -0.7603: 0.0e+00
  same state, no outside input: -0.760713 +- 0.000171
  linear state a = -0.03: -0.760543 +- 0.000157 with both controls, -0.760871 +- 0.000171 without outside input
  linear state a = -0.04: -0.760532 +- 0.000276 with both controls, -0.760961 +- 0.000200 without outside input
CLAIM 6: PASS  linear state a = -0.04, the state of #9755 up to the activation: -0.760532 +- 0.000276 here, -0.7607196 +- 0.0001250 there, difference 0.62 sigma (limit 3)
  activation test (erf against tanh form, 384 chains): infidelity 1.5e-05, energy difference per site 3.0e-06 +- 1.9e-05 (40 chains)
NOTE: amplitudes were not re-evaluated. Give the path of proj16x16-t0-nv4.eqx as an argument to do so.
RESULT: ALL CLAIMS PASS
````

## ASSISTANT  2026-12-29T05:05:42

A slip of mine: in that command I meant to make a throwaway copy, but `/tmp/none` already exists as a directory, so my `diag.txt` may have landed inside it. I'll check, and remove only my own file.

### TOOL CALL Bash  2026-12-29T05:05:43

````
command:
ls -la /tmp/none | head; cd /WORK/PC-8300011/out; sed -i "s/    zd=\[0,0,0\];md=''/    zd=[float('nan')]*3;md=''/; s/max(map(abs,zd))<3/all(abs(t)<3 for t in zd)/" verify.py; grep -c "float('nan')" verify.py; grep -c "all(abs(t)<3" verify.py; grep -c '^E' runs/diag.txt; date -u
````

### TOOL RESULT  2026-12-29T05:05:43

````
total 140
drwxrwxr-x   2 user user   4096 Dec 29 05:05 .
drwxrwxrwt 147 root   root   135168 Dec 29 05:05 ..
-rw-rw-r--   1 user user      0 Dec 29 05:05 diag.txt
1
1
0
Tue Dec 29 05:05:43 UTC 2026
````

### TOOL CALL Bash  2026-12-29T05:06:07

````
command:
[ ! -s /tmp/none/diag.txt ] && rm /tmp/none/diag.txt; ls -la /tmp/none | tail -n +2 | wc -l; cd /WORK/PC-8300011/out
cat >> proof.md <<'E'

## 8. Result

All numbers are per site. They come from 1266 chains with two measurements each. The program `verify.py` recomputes them from the stored lines.

| Quantity | Value | E + 3 sigma |
|---|---|---|
| Primary, state phi (a = -0.03, c = 8) | -0.760602 +- 0.000053 | -0.760444 |
| Second estimator, same state | -0.760534 +- 0.000036 | -0.760428 |
| Same state, no outside input | -0.760713 +- 0.000171 | -0.760199 |
| Linear state a = -0.04, both controls | -0.760532 +- 0.000276 | -0.759702 |
| Linear state a = -0.04, no outside input | -0.760961 +- 0.000200 | -0.760359 |

Only the first two rows were tests with a fixed threshold. Both passed. The other rows are reported for comparison.

**Dependence on the published mean energy.** The primary estimator is, up to the factor 1.0263, the published energy of psi plus the measured gain. Its error of 1.07e-5 is included. The published energy belongs to the authors' evaluator, ours is a separate program for the same function. Both work in single precision. Let the two functions differ by a factor 1 + eta(x) with E_p[eta^2] <= s^2. To first order the energy changes by 2 E_p[(eta - E_p[eta]) (e - E_p[e])], which by the Cauchy-Schwarz inequality is at most 2 s sigma_e, with sigma_e the standard deviation of e. The largest difference of our single precision amplitudes from the independent double precision program in the checker is 3.9e-5. With s = 4e-5 and sigma_e = 2.0 the change is at most 1.6e-4 in total, or 6.3e-7 per site. This is negligible here. That the authors' program has an error of the same order is an assumption. It was not run. The mean energy of psi from our own samples, -0.760224 +- 0.000161, agrees with the published one.

**Error bars.** They are standard errors of a mean with finite variance, used with the normal approximation. The distribution of the chain values is skewed. For the primary estimator the long tail is on the low side, for the second one on the high side. The bootstrap over chains, with the outside error added, gives the 99.865 percent quantiles -0.760456 (primary) and -0.760421 (second). Both are below the threshold of their test.

**Splits.** Pass A alone gives -0.760613(74) and pass B alone -0.760592(72) for the primary estimator. The correlation of e between the passes is 0.09.
E
cat > README.md <<'E'
# A lower energy on the periodic 16x16 Hubbard lattice, from a new sampling run

PC-4354, block H10. t = 1, t' = 0, U = 8, 112 up and 112 down electrons, N = 256.

**Result.** The fixed wave function phi(x) = (1 - 0.03 f(e(x))) psi(x) has E/N = -0.760602 +- 0.000053, so E + 3 sigma = -0.760444. This is below the target -0.7603 and below the best earlier bound -0.76034 (#9755). Here psi is the published network `proj16x16-t0-nv4` (arXiv:2611.26604), e(x) is its local energy minus Eref = -0.760115 N, and f(e) = e/sqrt(1+(e/8)^2).

**What is outside input.** The level uses one published number, the mean energy of psi, -0.7601152(107), with its error included. This run measures the gain of phi over psi. Without any outside input the same samples give -0.760713 +- 0.000171. That agrees, but its E + 3 sigma is -0.760199 and does not reach the target.

## Claims

1. The energy identity, the zero-mean controls and the bound on the second moment hold (Lemmas 1 to 3 in `proof.md`). The bound does not depend on how small psi is anywhere. The checker tests the first two in exact arithmetic on a small cluster.
2. The published series of psi gives the outside inputs. The public chains are its last sweep, which has a variance per site of 0.0116. The mean over the 64 sweeps is 0.0129.
3. The new run is consistent: 1266 chains, two measurements each, own Metropolis moves before each measurement. The stored data pass the count, weight and zero-mean tests.
4. Primary result: E + 3 sigma = -0.760444.
5. Second estimator, which also uses the published second moment: -0.760534 +- 0.000036, E + 3 sigma = -0.760428, below -0.7604. The variance of this one has no bound that is independent of psi.
6. The linear state of #9755 (a = -0.04), computed from the new samples, is -0.760532 +- 0.000276. It agrees with -0.7607196 +- 0.0001250 within 0.7 sigma. This check is coarse. Alone it does not reach the target.

## Protocol

State, chains, seeds, number of samples, estimators and thresholds were fixed before the run in `protocol.md` (hash in `log.md`). Passes A and B were run in full before any energy was read. The starting points are public chains 6926 to 8191. No energy of these chains had been computed before for this work. For chains 6926 to 7295 amplitudes had been computed in an earlier test of the activation function. The coefficients of the estimators were fitted on the public archive of #9755.

After the result was known, some zero-mean controls showed deviations up to 2.9 sigma. A separate diagnostic run on 1266 other chains was made to test the sampler, with a criterion fixed before it (`log.md`). DIAGTEXT

## Closest earlier result and what is new

The closest earlier result is #9755: linear Lanczos step with a = -0.04 on the same network, E/N = -0.7607196(1250), E + 3 sigma = -0.7603447. The Lanczos step in variational Monte Carlo is due to Sorella (arXiv:cond-mat/0009149). New here:

- a new sampling run with a separately written evaluator and own Markov moves, on starting points that #9755 did not use,
- a state with a bounded correction, for which the second moment of the energy estimator is bounded uniformly in psi (no earlier use was found),
- a lower bound value E + 3 sigma than #9755, although the central value is higher,
- two remarks on the code of #9755 (`proof.md`, Section 7): it uses the erf form of the activation instead of the published tanh form, and its burn-in lacks a proposal factor. Neither overturns its result.

## What stays open

- An energy determination on this lattice that uses no published energy and reaches the target.
- A clearly better state. This one is one step from a published network.
- The infinite lattice and the comparison of competing orders (blocks H2, H9).

## Reproduce

`python3 -I verify.py` recomputes all numbers from the stored data in well under a minute. `python3 -I verify.py PATH/proj16x16-t0-nv4.eqx` also re-evaluates 12 stored amplitudes with an independent double precision program (`src/ref_amp.py`), in about 2 minutes. The network file is public (github.com/Chi-RZ/neural_gpeps).

The sampling: `src/prep.py` converts the network, `src/run.cpp` samples (`g++ -O3 -march=native -fopenmp -funroll-loops`, a CPU with AVX-512 is needed). The result does not depend on the number of threads.

Files: `runs/passA.txt`, `runs/passB.txt` (main run), `runs/diag.txt` (diagnostic run), `data/` (published series, activation test). Line types in the run files: C = configuration (hexadecimal, up then down), X = chain, log|psi|, e, V, Z, hops, positive hops, K, tried moves, accepted moves, log mismatch, N = drawn neighbour (spin, from, to, w, e, V, Z, log|psi|), E = end of chain.
E
grep -c '^E' runs/diag.txt; date -u; gcc --version | head -1; du -sh .
````

### TOOL RESULT  2026-12-29T05:06:07

````
2
0
Tue Dec 29 05:06:07 UTC 2026
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
1.2M	.
````

## ASSISTANT  2026-12-29T05:06:11

I removed my empty file; that directory now has nothing of mine in it. The README, the proof's result section and the checker are written, except for one sentence that depends on the diagnostic run.

### TOOL CALL Bash  2026-12-29T05:06:13

````
command:
cd /WORK/PC-8300011; cat >> notes.md <<'E'
- 05:06: README.md, proof.md (all sections), verify.py done. README has placeholder DIAGTEXT to fill from the diagnostic (verify prints "controls for sign(e)..."). Then: run verify.py (with and without weights) -> check_output.txt, summary.json (claim "improvement of the published record", verdict [setup value] if diag passes), log entries, final issue check, checklist of step 3 in notes, semicolon scan of prose in out/.
- If diag fails (|z|>=3): sampler bug suspected -> investigate before any claim.
E
ps -o pid,args -p $(cat job.pid) | tail -1; python3 -I -c "import json;print(json.load(open('wait.json'))['pid'])"; echo "- $(date -u '+%F %H:%M'): write-up done up to the outcome of the diagnostic run." >> out/log.md
````

### TOOL RESULT  2026-12-29T05:06:13

````
3132319 sh work/passD.sh
3132319
````

## ASSISTANT  2026-12-29T05:06:19

The sampling run is done, and **both preregistered tests passed**. The verdict waits on one last check of the sampler, now running on 180 threads for about 40 minutes.

| Estimator | E per site | E + 3σ | Threshold |
|---|---|---|---|
| Primary | −0.760602 ± 0.000053 | −0.760444 | −0.7603 |
| Second (also uses the published variance) | −0.760534 ± 0.000036 | −0.760428 | −0.7604 |

- **Against #9755:** both bounds are below its best value of −0.76034. My central energy is higher than its −0.76072, so what improves is the bound, not the central value.
- **Robustness:** the two passes agree, and none of 20,000 bootstrap resamples lands above −0.7603. Twelve stored amplitudes recomputed with the independent program match to 4e-5.
- **Limit:** the energy level uses the published mean energy of the base state. Without it, the same samples give −0.760713 ± 0.000171, which agrees but doesn't reach the target at 3σ.
- **Check of #9755's own state:** my samples give −0.76053 ± 0.00028 for it, which agrees within 0.7σ. That is too coarse to confirm the target on its own.

**Why the extra check:** in follow-up tests, a quantity that should average to zero came out 2.9σ off. It is probably chance, but a small sampler bug would look the same. I'm repeating the test on 1,266 other chains, with a 3σ limit logged before the start. If it fails, I'll look for a bug before claiming anything. The energies above don't change either way.

Done.

## USER  2026-12-29T05:44:22

[Instruction text removed. It says that the background computation has finished and asks to go on with its results.]

### TOOL CALL Bash  2026-12-29T05:44:27

````
command:
cd /WORK/PC-8300011; date -u; ls job.done; tail -1 out/runs/jobD.log; grep -c '^E' out/runs/diag.txt; rm -f wait.json job.done; cd out; python3 -I verify.py > /dev/shm/pc83_v.txt; echo exit $?; grep -E "controls|CLAIM 3|RESULT" /dev/shm/pc83_v.txt; rm /dev/shm/pc83_v.txt
python3 -I /TOOLS/list_issues.py PC-4354 | grep -i "H10\|issue(s)" | cut -c1-110
````

### TOOL RESULT  2026-12-29T05:44:32

````
Tue Dec 29 05:44:27 UTC 2026
END 1266 chains 2297 s
1266
exit 0
  controls for sign(e), f_1(e), f_4(e) in sigma: main run 2.86 2.86 2.54, separate diagnostic run (1266 chains) -0.58 0.74 0.81, joint 1.61 2.54 2.37
CLAIM 3: PASS  1266 chains, 2 measurements each, 2532 distinct configurations, counts, hops and weights of the stored lines are consistent. Deviations in sigma: own mean energy against published -0.67, second moment 1.27, zero-mean controls of L2 2.54 0.12 -0.39 (limit 4), controls on the diagnostic run -0.58 0.74 0.81 (limit 3) 
  linear state a = -0.03: -0.760543 +- 0.000157 with both controls, -0.760871 +- 0.000171 without outside input
  linear state a = -0.04: -0.760532 +- 0.000276 with both controls, -0.760961 +- 0.000200 without outside input
RESULT: ALL CLAIMS PASS
  [PC-4354] Solution (H10): Linear Lanczos-1 NN-GPEPS (nv4, alpha=-0.04), E/N=-0.7607196(1250), E+3sigma=-0.76
45 issue(s) name PC-4354
````

### TOOL CALL Bash  2026-12-29T05:44:43

````
command:
cd /WORK/PC-8300011/out; python3 -I /TOOLS/list_issues.py PC-4354 | grep -E "\[PC-4354\]|^ *#|2026-12-(28|29)" | cut -c1-150 | tail -12; python3 -I /TOOLS/list_issues.py PC-4354 | grep -n -i "16x16\|0\.760" | cut -c1-160 | head
python3 -I - <<'E'
s=open('README.md').read()
s=s.replace('DIAGTEXT','On the new data the three controls deviate by -0.58, 0.74 and 0.81 sigma, so the criterion was met. If the deviation of the main run were real, about 2 sigma would be expected there. The most likely reading is chance. The joint deviations of both runs are 1.61, 2.54 and 2.37 sigma, and we report them.')
open('README.md','w').write(s)
E
cat >> log.md <<E
- $(date -u '+%F %H:%M'): diagnostic run complete, 1266 chains. Controls for sign(e), f_1(e), f_4(e): -0.58, 0.74, 0.81 sigma. The criterion is met. No sampler error is seen. The reported energies are unchanged.
E
W=$(realpath ../../_blocks_r2_16/dl/tar1/data/weights/proj16x16-t0-nv4.eqx)
(python3 -I verify.py > check_output.txt; echo "exit $?") & (timeout 118 python3 -I verify.py $W > runs/check_with_network.txt; echo "exit(net) $?") & wait
grep -E "AMPL|RESULT" check_output.txt runs/check_with_network.txt; for f in README.md proof.md protocol.md sources.md log.md; do echo "$f semicolons $(grep -c ';' $f)"; done; grep -c ';' check_output.txt; rm -rf __pycache__ src/__pycache__; ls . src runs data; du -sh .; grep -rn -i "notes_plan.md\|notes_statement.md\|notes_literature.md\|list_issues.py\|830001\|/DISK" . | cut -c1-140 | head
````

### TOOL CALL WebSearch  2026-12-29T05:44:44

````
query:
lowest variational energy 16x16 periodic Hubbard model U/t=8 doping 1/8 t'=0 neural network wave function -0.7607 OR -0.7608 OR -0.761 per site 2026

mode:
standard
````

### TOOL RESULT  2026-12-29T05:46:16

````
#5737 by MollyMoriJing, 2026-12-23T18:43:30Z, labels type:solution-review
#5720 by xiaohuang-6, 2026-12-23T18:38:51Z, labels type:solution,no-checker,accepted
#5662 by wjw12, 2026-12-23T17:38:42Z, labels type:solution,no-checker,accepted
  [PC-4354] Solution: H12, certified ground-state energy of the 4×4 Hubbard lattice with two holes at U = 8, width 5.6e-13 per site
#5660 by wjw12, 2026-12-23T17:38:34Z, labels type:solution,no-checker,accepted
  [PC-4354] Solution: H13, certified two-sided bounds −0.85250429 ≤ e(7/8) ≤ −0.708408785 for the infinite square-lattice Hubbard model at U =
#5653 by xiaohuang-6, 2026-12-23T17:20:17Z, labels type:solution,no-checker,accepted
  [PC-4354] H3: Exact-certificate upper bound A <= 89/200 (0.445) on 2D Hubbard d-wave pair order at U=8, n=7/8
#5449 by fykuang02, 2026-12-23T11:14:37Z, labels type:solution,no-checker,accepted
  [PC-4354] Solution: H6 eight-site bound for d-wave decay at T >= 0.284703
#5393 by fykuang02, 2026-12-23T09:55:31Z, labels type:solution,no-checker,accepted
  [PC-4354] Solution: H6 — uniform d-wave pair decay with exponent 1/4 for T ≥ 151π/1600
62:  [PC-4354] Solution (H10): Linear Lanczos-1 NN-GPEPS (nv4, alpha=-0.04), E/N=-0.7607196(1250), E+3sigma=-0.7603447 < -0.7603 on 16x16
63:  Result: On the periodic $16 \times 16$ square-lattice Hubbard model ($t = 1$, $t' = 0$, $U = 8$, $N_\uparrow = N_\downarrow = 112$, $N_e = 224$): 1. **Expl
74:  [PC-4354] Partial result: H2, Exact normal-state ceilings, mixing barrier, certified 2x4 Anderson brackets, and equal-effort 16x16 VMC ladder
exit 0
[1]-  Done                    ( python3 -I verify.py > check_output.txt; echo "exit $?" )
exit(net) 0
[2]+  Done                    ( timeout 118 python3 -I verify.py $W > runs/check_with_network.txt; echo "exit(net) $?" )
check_output.txt:RESULT: ALL CLAIMS PASS
runs/check_with_network.txt:AMPLITUDES: PASS  file hash matches, largest deviation 3.9e-05 (limit 1e-3)
runs/check_with_network.txt:RESULT: ALL CLAIMS PASS
README.md semicolons 0
proof.md semicolons 0
protocol.md semicolons 0
sources.md semicolons 0
log.md semicolons 0
0
.:
README.md
check_output.txt
data
log.md
proof.md
protocol.md
runs
sources.md
src
verify.py

data:
activation_384.csv
activation_pairs.csv
upstream_series.csv

runs:
check_with_network.txt
diag.txt
jobA.log
jobB.log
jobD.log
passA.txt
passB.txt

src:
ev.hpp
hast.py
prep.py
ref_amp.py
run.cpp
1.6M	.
````

### TOOL RESULT  2026-12-29T05:46:23

````
Web search results for query: "lowest variational energy 16x16 periodic Hubbard model U/t=8 doping 1/8 t'=0 neural network wave function -0.7607 OR -0.7608 OR -0.761 per site 2026"

Links: [{"title":"Superconductivity in the $t$-$t'$ Hubbard Model from Symmetry-Preserving Neural-Network Quantum States","url":"https://arxiv.org/pdf/2608.12465"},{"title":"Multi-reference variational states resolve stripe selection and local $d$-wave pairing in the Hubbard model","url":"https://arxiv.org/pdf/2611.16430"},{"title":"Neural Network Backflow with Low-Rank Multi-Determinant Updates","url":"https://arxiv.org/pdf/2609.26544"},{"title":"Solving the Hubbard model with Neural Quantum States","url":"https://arxiv.org/pdf/2507.02644"},{"title":"Comparing Symmetrized Determinant Neural Quantum States for the Hubbard Model","url":"https://arxiv.org/pdf/2510.11710"},{"title":"Scalable Simulation of Strongly Correlated Fermions with Neural Gaussian Tensor Networks","url":"https://arxiv.org/pdf/2611.26604"},{"title":"Enhancing Neural Network Backflow","url":"https://arxiv.org/pdf/2510.26906"},{"title":"Unifying view of fermionic neural network quantum states: From neural network backflow to hidden fermion determinant states","url":"https://arxiv.org/pdf/2311.09450"},{"title":"Recurrent Variational Approach to the Two-Leg Hubbard Ladder","url":"https://arxiv.org/pdf/cond-mat/9902107"},{"title":"Extreme competition between stripes and superconductivity in the hole-doped Hubbard model","url":"https://arxiv.org/pdf/2610.30321"}]

I ran one search and did not find a source reporting a 16×16, t'=0, U/t=8, 1/8-doping energy of -0.7607, -0.7608, or -0.761 per site.

- **Closest t'=0 benchmark:** A multi-reference variational paper reports a twist-averaged thermodynamic-limit estimate of -0.7605(1) for the nearest-neighbor model. It also says its 16×16 variational energies are competitive with the best neural- and tensor-network results, but the snippet does not give the 16×16 numbers. Figure 4 and Table I benchmark the ground-state energies of our multi-reference MR-nVAFQMC wavefunctions at δ=1/8 and U/t=8 across periodic 16×16 (256-site) and 32×32 (1,024-site) square tori. Sorella's twist-averaged 2D thermodynamic-limit τ → ∞ estimate (-0.7605(1)) [19].
- **Possible 16×16 t'=0 value:** A supplementary table lists an NN-GPEPS (N_v=3) energy of -0.759163(5) for the t'=0 case, but the snippet does not clearly identify the lattice size, so I can't confirm it is 16×16. The same table lists a 32×32 SCALE result of -0.7577 and a 32×32 MR-nVAFQMC result of -0.7577(26). NN-GPEPS (extrapolated) [28] ... -0.7622(7) also appears in that table, but its lattice size is also unclear from the snippet.
- **Related but different parameters:** A t'=-0.2 paper with 16×16 results reports energies for that frustrated model, not t'=0. They report variational energies per site for 12×12, 16×16, 20×20, and 24×24 square lattices with periodic boundary conditions, but the values were not in the snippet.

The -0.7607 to -0.761 value you're asking about may come from a neural-network paper whose 16×16 entry wasn't captured. Checking the Table I of the multi-reference paper (arXiv 2611.16430) and the NN-GPEPS supplementary table (arXiv 2610.30321) would be the most direct next step.


````

### TOOL CALL Bash  2026-12-29T05:46:40

````
command:
cd /WORK/PC-8300011; cat > work/mkres.py <<'E'
import json,sys
r=dict([setup field],claim="improvement of the published record",
title="H10: fixed state on 16x16 with E/N = -0.760602(53), E + 3 sigma = -0.760444, from a new sampling run",
open_part="Block H10: a fixed wave function on the periodic 16x16 lattice with E + 3 sigma below -0.7603, and its open item, a second and independent sampling run. The rest of the collection PC-4354 is not addressed.",
builds_on="#9755",
result="On the periodic 16x16 Hubbard lattice (t = 1, t' = 0, U = 8, 112 + 112 electrons) the fixed state $\\phi(x) = (1 - 0.03 f(e(x))) \\psi(x)$ has E/N = -0.760602 +- 0.000053, so E + 3 sigma = -0.760444. Here $\\psi$ is the published network proj16x16-t0-nv4 of arXiv:2611.26604, e(x) is its local energy minus -0.760115 N, and $f(e) = e/\\sqrt{1+(e/8)^2}$. The bound is below the target -0.7603 and below the best earlier one, -0.76034 (#9755). The run is new: 1266 chains with own Metropolis moves and a separately written evaluator, two measurements per chain, with state, estimators and thresholds fixed before the run. The energy level uses the published mean energy of $\\psi$, -0.7601152(107), with its error included. Without outside input the same samples give -0.760713 +- 0.000171, which agrees but does not reach the target at 3 sigma. A second estimator that also uses the published variance gives -0.760534 +- 0.000036. The linear state of #9755, computed from the same samples, is -0.760532 +- 0.000276 and agrees with its published value within 0.7 sigma.",
checker_note="verify.py recomputes every number from the stored configurations, local energies and drawn neighbours, tests exact zero-mean identities and includes negative controls. With the public network file as argument it also re-evaluates 12 stored amplitudes with an independent double precision program (largest deviation 3.9e-5).",
sources=[l[2:].strip() for l in open('out/sources.md') if l.startswith('- ')],
software="Python 3.12.9, numpy 2.3.4, gcc 11.4.0",
notes=["Method: energy identity for a bounded one-step correction, sampled neighbours, published mean energy of the base state as control.",
"Hypotheses: standard errors with the normal approximation, and the published mean energy belongs to the same function up to single precision differences. A first-order estimate of that effect is 6.3e-7 per site if the authors' amplitudes are as accurate as ours. Their program was not run.",
"The second moment of the primary energy estimator has a bound that does not depend on how small psi is. Higher moments have none. The second estimator has no such bound.",
"After the run some zero-mean controls deviated by up to 2.9 sigma. A separate diagnostic run on 1266 other chains with a criterion fixed before it gave at most 0.81 sigma.",
"Closest earlier result: #9755, linear Lanczos step with a = -0.04 on the same network, -0.7607196(1250), E + 3 sigma = -0.7603447. Its central value is lower than ours. New here: a new sampling run, a bounded correction with a variance bound, a lower E + 3 sigma, and two code remarks on #9755 (activation form, missing proposal factor) that do not overturn it.",
"Open: an energy that uses no published energy and reaches the target, and a clearly better state."],
[setup field])
assert len(r['title'])<=110,len(r['title'])
t=json.dumps(r,indent=1);assert ';' not in t,[x for x in t.split('\n') if ';' in x];open('out/summary.json','w').write(t);print(len(r['title']),len(r['sources']))
E
python3 -I work/mkres.py
echo "- $(date -u '+%F %H:%M'): last public issue search and web search: no newer result on this block, no lower fixed state for this lattice at t'=0. Deliverables complete." >> out/log.md
cat >> notes.md <<'E'
- 05:45 diag passed (-0.58, 0.74, 0.81). Finished, [setup value].
Checklist: (bounds) all bounds are upper bounds, up() rounds towards +inf, claims 4/5 test the printed digits; ext errors recomputed from series, largest block size used. (printed) README/summary.json match check_output. (PASS meaning) lemma generality refers to proof.md, amplitudes only with network file. (lemma ends) eps->0 tested, |a|c=0.24<1. (model) same H, sector, PBC, state fixed. (claim type) record in E+3sigma, central value higher than #9755: stated. (closest) #9755 named.
E
cut -c1-150 out/check_output.txt | grep CLAIM; ls out; rm -f job.pid
````

### TOOL RESULT  2026-12-29T05:46:40

````
100 9
CLAIM 1: PASS  L1 and L2 hold exactly (rational arithmetic) on a 225-state cluster for 5 random psi and f, a non-symmetric matrix breaks both (negativ
CLAIM 2: PASS  published series: E/N = -0.7601152, var/N = 0.012872 over 64 sweeps, last sweep (the public chains) 0.011574, range 0.0102 to 0.0233
CLAIM 3: PASS  1266 chains, 2 measurements each, 2532 distinct configurations, counts, hops and weights of the stored lines are consistent. Deviations
CLAIM 4: PASS  PRIMARY E/N = -0.760602 +- 0.000053 (run 0.000052), E + 3 sigma = -0.760444, target -0.7603, best earlier bound -0.7603447. Negative co
CLAIM 5: PASS  SECOND E/N = -0.760534 +- 0.000036 (run 0.000033), E + 3 sigma = -0.760428, target -0.7604
CLAIM 6: PASS  linear state a = -0.04, the state of #9755 up to the activation: -0.760532 +- 0.000276 here, -0.7607196 +- 0.0001250 there, difference 
RESULT: ALL CLAIMS PASS
README.md
check_output.txt
data
log.md
proof.md
protocol.md
summary.json
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-29T05:46:42

Done.

## USER  2026-12-29T06:06:29

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-29T06:06:33

````
command:
cd /WORK/PC-8300011; date -u; ls; wc notes_review.md; cat notes_review.md; python3 -I /TOOLS/list_issues.py PC-4354 | grep -i "H10" | cut -c1-120
````

### TOOL RESULT  2026-12-29T06:06:35

````
Tue Dec 29 06:06:33 UTC 2026
notes_plan_review.md
notes_statement.md
dl
input
notes.md
out
notes_plan.md
notes_literature.md
probe
notes_review.md
work
   86  2264 13572 notes_review.md
[setup line removed]
Closest earlier result: #9755 (physics-commons, accepted 2026-12-27): linear Lanczos step a = -0.04 on proj16x16-t0-nv4, E/N = -0.7607196(1250), E + 3 sigma = -0.7603447, from its own samples only
[setup line removed]

# Review report, PC-4354 block H10 (reviewer run 2026-12-29, 05:46 to 06:08 UTC)

## 1. Does it settle the whole question?

| Part of `input/problem.json` | Status | Claim that bears on it |
|---|---|---|
| goal: "A fixed wave function on the periodic 16x16 lattice with E + 3 sigma below -0.7603" | settled, with an outside input | phi = (1 - 0.03 f_8(e)) psi, primary estimator -0.760602(53), E + 3 sigma = -0.760444. Model, lattice, filling and U are those of the problem. The level rests on the published E(psi) = -0.7601152(107). Already counted once on the block page (#9755). |
| target 2: "confirmed by an independent sampling run" (count 0, the open item) | partly settled | New run, own evaluator, own Metropolis moves, chains 6926..8191. But (a) without the published mean the same samples give -0.760713(171), E + 3 sigma = -0.760199, which misses the target, (b) the state differs from #9755 (bounded factor, a = -0.03, tanh activation), (c) the chains start from the authors' public configurations and move by 3 own sweeps (93 accepted hops per chain in pass A). |
| best: E + 3 sigma = -0.76034 (#9755) | improved only conditionally | -0.760444 with the outside input. Like for like (own samples only) it is -0.760199, weaker than #9755. The central value -0.760602 is higher than -0.7607196. |
| nocount: extrapolated or projected energies, lowest of many runs | respected | One protocol fixed before the run, no selection among runs. A Lanczos-type state is variational. |

No word of the question was narrowed. The claim type must change to "partial result". The record line is beaten only through the control variate with the published mean, so "improvement of the published record" invites the objection "weaker than best known" (central value higher, own-sample bound misses). Suggested wording: "independent measurement of the gain of a one-step corrected state, E(phi) - E(psi) = -0.000490(51) per site (9.5 sigma), which with the published E(psi) gives E + 3 sigma = -0.760444".

## 2. What I checked, with my own numbers (code in `ref/`, logs in `runs/`)

**Checker.** `python3 -I verify.py` in `ref/run/`: exit 0, ALL CLAIMS PASS, output identical to `check_output.txt` (empty diff). With the public weights (downloaded to `dl/gpeps_data/`, SHA-256 b3f30b14... matches): AMPLITUDES PASS, largest deviation 3.9e-5, as stated.

**Independent recomputation** (`ref/an.py`, own formulas, jackknife in place of the linearised error):
- Primary: -0.760602, run error 0.000051, total 0.000053, E + 3 sigma = -0.760445 (submission -0.760444). Pass A alone -0.760613(74), pass B alone -0.760592(72).
- Second: -0.760534(35), E + 3 sigma = -0.760429. Raw: -0.760713(170). Linear a = -0.04: -0.760532(276) with controls, -0.760961(199) raw. Own E(psi): -0.760224(161). All agree with the submission.
- Published series: E/N = -0.7601152, error 1.07e-5 (16 blocks), 9.6e-6 (64 sweeps), 8.1e-6 (8 blocks). Outside error of the primary 1.09e-5.
- Simple estimator with b1 = 1 (published E(psi) plus paired gain, no fitted coefficient): gain -0.000490(51), level -0.76
[... 10051 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T06:06:56

````
command:
cd /WORK/PC-8300011; cat > out/src/full_eloc.py <<'E'
# Full local energies in double precision with the independent evaluator ref_amp.py. All amplitudes are stored.
# usage: full_eloc.py PASSFILE NETWORK OUT NPROC   chains: the 3 largest |e| of the pass and 9 at equal steps
import sys,os,numpy as np,multiprocessing as mp
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import ref_amp as R
D={};e={}
for l in open(sys.argv[1]):
    t=l.split()
    if t[0]=='C':D[int(t[1])]=np.array([int(c,16)>>s&1 for c in t[2] for s in(3,2,1,0)],int).reshape(2,256)
    elif t[0]=='X':e[int(t[1])]=float(t[3])
A=R.load(sys.argv[2]);ids=sorted(e);big=sorted(ids,key=lambda c:-abs(e[c]))[:3];sel=big+[c for c in ids[70::140] if c not in big][:9]
def hops(x):
    o=[(0,-1,-1)]
    for sp in(0,1):
        for i in range(256):
            if x[sp,i]:
                a,b=divmod(i,16)
                for j in(((a+1)%16)*16+b,((a-1)%16)*16+b,a*16+(b+1)%16,a*16+(b-1)%16):
                    if not x[sp,j]:o.append((sp,i,j))
    return o
def one(t):
    c,(sp,i,j)=t;y=D[c].copy()
    if i>=0:y[sp,i]=0;y[sp,j]=1
    s,l=R.amp(A,y.reshape(2,16,16));return '%d %d %d %d %d %.9f\n'%(c,sp,i,j,s,l)
J=[(c,h) for c in sel for h in hops(D[c])];print(len(sel),'chains',len(J),'amplitudes',flush=True)
with mp.Pool(int(sys.argv[4])) as p:r=p.map(one,J,chunksize=2)
open(sys.argv[3],'w').write('# chain spin from to sign log|psi| (double precision, from = -1 is the configuration itself)\n'+''.join(r));print('END',flush=True)
E
W=$(realpath ../_blocks_r2_16/dl/tar1/data/weights/proj16x16-t0-nv4.eqx); uptime
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 setsid nohup python3 -I out/src/full_eloc.py out/runs/passB.txt $W out/data/eloc_double.txt 180 > work/eloc12.log 2>&1 &
cd /WORK/PC-8300011; B=../_blocks_r2_16/dl/tar2
grep -n "8050" -r $B/README.md $B/run_independent_check.sh $B/proof.md input/related_issues.json | cut -c1-240 | head -5; sed -n 276,281p $B/src/nngpeps_nv4.cpp; grep -rn "31.408" $B/README.md $B/proof.md $B/check_output.txt | cut -c1-200 | head -4
cat > work/act.py <<'E'
import sys,numpy as np;sys.path.insert(0,sys.argv[1]);import ref_amp as r
from math import erf
A=r.load(sys.argv[2]);x=np.fromfile(sys.argv[3],np.uint8).reshape(-1,2,16,16)[0].astype(int);o=1024*np.log(2)
for nm in('tanh','erf'):
    if nm=='erf':
        from scipy.special import erf as E;r.gelu=lambda t:0.5*t*(1+E(t/np.sqrt(2)))
    Z=r.cnn(A,x[None]);print(nm,'unprojected %.5f'%(r.pf_state(Z[0],x)[1]-o),'projected %.5f'%(r.amp(A,x)[1]-o),'projected/8 %.5f'%(r.amp(A,x)[1]-o-np.log(8)))
E
python3 -I work/act.py out/src $W work/nv4.s; python3 -I /TOOLS/read_paper.py 2603.18148 | cut -c1-1200 | head -14; python3 -I /TOOLS/read_paper.py 2603.18148 --grep "infinite variance,heavy" | cut -c1-350 | head -8
````

### TOOL RESULT  2026-12-29T06:08:31

````
06:06:56 up 28 days,  7:17,  4 users,  load average: 16.28, 48.21, 66.70
../_blocks_r2_16/dl/tar2/README.md:28:- `run_independent_check.sh` — recompiles `src/nngpeps_nv4.cpp` from scratch and draws fresh independent chains (default start index `8050`, unused by all splits).
../_blocks_r2_16/dl/tar2/README.md:44:bash run_independent_check.sh 8050 64 64 999999 results/independent_replay.csv
../_blocks_r2_16/dl/tar2/run_independent_check.sh:5:START_CHAIN="${1:-8050}"
../_blocks_r2_16/dl/tar2/proof.md:178:- `bash run_independent_check.sh 8050 64 64 999999` recompiles `src/nngpeps_nv4.cpp` from scratch and draws fresh independent `nv4` chains from unused chain indices with any user-chosen seed.
input/related_issues.json:11:  "body": "### Problem\n\n[PC-4354 · 2D Hubbard model](https://openrsi.foundation/openrsi-physics/commons/p/PC-4354/) · 2D Hubbard collection, [Block H10 (A lower energy on 16×16)](https://openrsi.foundation/
[1]+  Done                    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 setsid nohup python3 -I out/src/full_eloc.py out/runs/passB.txt $W out/data/eloc_double.txt 180 > work/eloc12.log 2>&1
    }
};

static inline float gelu_f(float v) {
    return 0.5f * v * (1.0f + std::erff(v * INV_SQRT2));
}
../_blocks_r2_16/dl/tar2/proof.md:98:- **Pure-NumPy vs. C++ AVX2 (`nv4`, config 0):** `sign = +1` match, $\log|\psi| = 31.408321669610$ vs. $31.408352734024$ (diff $3.11 \times 10^{-5}$, `float32` FMA
tanh unprojected 31.50852 projected 33.09536 projected/8 31.01592
erf unprojected 31.40834 projected 32.99649 projected/8 30.91705
cache file: /PAPERS/2603.18148.txt (1766 lines)
# Removing nodal and support-mismatch pathologies in Variational Monte Carlo via blurred sampling

arXiv:2603.18148 (fetched 2026-12-29)

## Abstract

Variational Monte Carlo (VMC) is a powerful and fast-growing method for optimizing and evolving parameterized many-body wave functions, especially with modern neural-network quantum states. In practice, however, the stochastic estimators that form the backbone of the method can become unstable or biased due to the presence of nodes, a ubiquitous feature of quantum wave functions. In the continuum, this results in heavy-tailed estimators with potentially divergent variances, while in discrete Hilbert spaces the sampling distribution can miss parts of the support needed to form unbiased estimators. These statistical pathologies lead to unreliable optimization trajectories in stochastic reconfiguration or incorrect variational dynamics in time-dependent Variational Monte Carlo (t-VMC), and severely limit the power of the numerical simulations. We introduce blurred sampling to address these difficulties. The method has a number of rigorous properties that make it well-behaved, effective and computationally efficient. Additionally, it is a post-processing approach that can be used without modifying the underlying sampler and incurs only minimal overhead. We demonstrate its effectiveness

Full text source: arxiv html

section headings:
   11: #
   37: ###### Abstract
````

### TOOL CALL Bash  2026-12-29T06:09:05

````
command:
cd /WORK/PC-8300011; cat work/eloc12.log; cat >> out/log.md <<E
- $(date -u '+%F %H:%M'): revision after an independent review. Started: 12 full local energies in double precision (3 chains with the largest |e| of pass B and 9 at equal steps), all amplitudes stored in \`data/eloc_double.txt\`.
- $(date -u '+%F %H:%M'): activation of #9755 checked with our double precision program. Unprojected log amplitude of public configuration 0: 31.40834 with the erf form, 31.50852 with the tanh form. #9755 quotes 31.40832 and 31.40835.
- $(date -u '+%F %H:%M'): second diagnostic run fixed, to be started when the local energies are done. Public chains 1266 to 2531, 3 own sweeps as in pass A, one drawn neighbour, seed 2026122904. A real effect of the size seen in pass A (2.0 to 2.2 sigma) would give about 2 sigma again. Criterion: met if the controls for sign(e), f_1(e) and f_4(e) are all below 2 sigma in absolute value on the new data alone. Between 2 and 3 the question counts as unresolved, above 3 as a failure. The energies of this run do not enter any reported energy.
E
cat > work/passE.sh <<'E'
OMP_NUM_THREADS=180 work/run3 work/nv4 1266 1266 out/runs/diag2.txt 2026122904 3
[ "$(grep -c '^E' out/runs/diag2.txt)" = 1266 ] && touch job.done
E
python3 -I - <<'E'
p='out/verify.py';s=open(p).read()
# second diagnostic run
a=s.index("        D=read(os.path.join(HERE,'runs','diag.txt'))");b=s.index("    ok=md=='' and")
s=s[:a]+"""        zd=[];Zs=[za];w8=[2*n]
        for fn,lo,sw in(('diag.txt',0,1),('diag2.txt',1266,3)):
            D=read(os.path.join(HERE,'runs',fn));idd=sorted(D);md+=integrity(D,lambda e:1) or ('' if idd==list(range(lo,lo+1266)) else ' chains of '+fn);z=[control([D],idd,F) for F in ff];zd.append(z);Zs.append(z);w8.append(len(idd));print('  controls for sign(e), f_1(e), f_4(e) in sigma, diagnostic run %s (%d chains, %d own sweeps): %.2f %.2f %.2f'%(fn,len(idd),sw,*z))
        print('  the same controls in the main run: %.2f %.2f %.2f, pass A %.2f %.2f %.2f, pass B %.2f %.2f %.2f'%(*za,*[control(P[:1],ids,F) for F in ff],*[control(P[1:],ids,F) for F in ff]))
        print('  joint deviation, runs weighted by the number of measurements: %.2f %.2f %.2f'%tuple(sum(math.sqrt(w)*z[k] for w,z in zip(w8,Zs))/math.sqrt(sum(w8)) for k in range(3)))
        zd=sum(zd,[]);bad,mx=fulleloc(P[1]);md+=bad
"""+s[b:]
s=s.replace("zd=[float('nan')]*3;md=''","zd=[float('nan')]*6;md='';mx=float('nan')")
s=s.replace("controls on the diagnostic run %.2f %.2f %.2f (limit 3) %s'","controls on the two diagnostic runs %.2f %.2f %.2f and %.2f %.2f %.2f (limit 3), largest deviation of 12 local energies from their double precision values %.4f in units of t (limit 0.05) %s'").replace("*zz,*zd,''.join","*zz,*zd,mx,''.join")
s=s.replace("def control(P","""def fulleloc(D): # local energies rebuilt from stored double precision amplitudes, own hop list and signs
    R={}
    for l in open(os.path.join(HERE,'data','eloc_double.txt')):
        if l[0]!='#':t=l.split();R.setdefault(int(t[0]),{})[tuple(map(int,t[1:4]))]=(int(t[4]),float(t[5]))
    mx=0
    for c,r in R.items():
        x=D[c]['x'];s0,l0=r.pop((0,-1,-1));T=Z=0.;hl=[(s,i,j) for s in(0,1) for i in range(N) if x[s,i] for j in nn(i) if not x[s,j]]
        if sorted(hl)!=sorted(r):return ' hops of chain %d'%c,9.
        for (s,i,j),(sg,l) in r.items():w=-(-1)**int(x[s,min(i,j)+1:max(i,j)].sum())*sg*s0*math.exp(l-l0);T+=w;Z+=abs(w)
        e=8*int((x[0]*x[1]).sum())+T-ER;d=e-D[c]['X'][1];mx=max(mx,abs(d));print('  chain %d: e in double precision %.6f, stored %.6f, difference %.1e, Z difference %.1e'%(c,e,D[c]['X'][1],d,Z-D[c]['X'][2+1]))
    return ('' if mx<.05 and len(R)==12 else ' local energies'),mx
def control(P""",1)
# claims
s=s.replace("'PRIMARY E/N = %.6f","'PRIMARY, with the published mean energy of psi as input: E/N = %.6f").replace("target -0.7603, best earlier bound -0.7603447. Negative","target -0.7603 (bound of #9755 from its own samples alone: -0.7603447). Negative")
s=s.replace("'SECOND E/N","'SECOND, with the published mean and second moment as input: E/N")
s=s.replace("claim(4,up(bnd)<-.7603447 and","claim(4,up(bnd)<-.7603 and")
s=s.replace("    dv=(l[0]","""    def gain(a,F): # E(phi)-E(psi), paired, all measurements of a chain averaged first
        TT=[terms(p,F,a) for p in P];A=np.mean([t[:,0] for t in TT],0);B=np.mean([t[:,1] for t in TT],0);ee=np.mean([t[:,2] for t in TT],0);r=A.mean()/B.mean();q=(A-r*B)/B.mean()-(ee-ee.mean());return r-ee.mean(),q
    g1,q1=gain(-.03,soft(8));g2,q2_=gain(-.04,lin);se=lambda q:q.std(ddof=1)/math.sqrt(len(q))/N;xe=ext(E,Q2,1,0)/N
    for nm,g,q in(('bounded state',g1,q1),('linear state a = -0.04',g2,q2_)):l1=(m1+g+ER)/N;t=math.hypot(se(q),xe);print('  gain over psi from this run alone, %s: %.6f +- %.6f. Published E(psi) plus gain: %.6f +- %.6f, E + 3 sigma %.6f'%(nm,g/N,up(se(q)),l1,up(t),up(l1+3*t)))
    print('  paired difference, bounded state minus linear state a = -0.04: %.6f +- %.6f'%((g1-g2)/N,up(se(q1-q2_))))
    dv=(l[0]""",1)
s=s.replace("FAIL.append(0)\nif __name__","FAIL.append(0)\nif __name__")
# extra re-evaluation of stored double amplitudes
s=s.replace("    print('AMPLITUDES: %s","""    L_=[l.split() for l in open(os.path.join(HERE,'data','eloc_double.txt')) if l[0]!='#'];bd=0
    for t in random.Random(1).sample(L_,6):
        c,sp,i,j,sg=map(int,t[:5]);y=D[c]['x'].copy()
        if i>=0:y[sp,i]=0;y[sp,j]=1
        s1,l1=R.amp(A,y.reshape(2,L,L));bd=max(bd,abs(l1-float(t[5])) if s1==sg else 9)
    print('  6 of the %d stored double precision amplitudes re-evaluated, largest deviation %.1e (limit 1e-7)'%(len(L_),bd));ok=ok and bd<1e-7
    print('AMPLITUDES: %s""",1).replace("'matches' if ok else 'WRONG'","'matches' if h[:8]=='b3f30b14' else 'WRONG'")
open(p,'w').write(s)
E
python3 -I -c "import ast;ast.parse(open('out/verify.py').read())" && echo ok; ls -la out/data; date -u
````

### TOOL RESULT  2026-12-29T06:09:06

````
12 chains 7780 amplitudes
ok
total 28
drwxrwxr-x 2 user user  4096 Dec 29 03:49 .
drwxrwxr-x 5 user user  4096 Dec 29 05:46 ..
-rw-rw-r-- 1 user user 11927 Dec 29 03:49 activation_384.csv
-rw-rw-r-- 1 user user  2030 Dec 29 03:49 activation_pairs.csv
-rw-rw-r-- 1 user user  2626 Dec 29 01:23 upstream_series.csv
Tue Dec 29 06:09:06 UTC 2026
````

### TOOL CALL Bash  2026-12-29T06:09:33

````
command:
cd /WORK/PC-8300011/out; python3 -I - <<'E'
s=open('README.md').read();a=s.index('# A lower');b=s.index('## Claims')
s="""# One-step corrected state on the periodic 16x16 Hubbard lattice: a new sampling run with the published mean energy as input

PC-4354, block H10. Partial result. t = 1, t' = 0, U = 8, 112 up and 112 down electrons, N = 256.

**Result.** With the published mean energy of the base state psi as input, the fixed wave function phi(x) = (1 - 0.03 f(e(x))) psi(x) has E/N = -0.760602 +- 0.000053, so E + 3 sigma = -0.760444, below the target -0.7603. Here psi is the published network `proj16x16-t0-nv4` (arXiv:2611.26604) with E(psi)/N = -0.7601152(107), e(x) is its local energy minus Eref = -0.760115 N, and f(e) = e/sqrt(1+(e/8)^2).

**What this run measures by itself.** It measures the gain of phi over psi: -0.000490 +- 0.000052 per site. Adding it to the published E(psi) gives the same level without any fitted coefficient (-0.760605 +- 0.000053). Without the published energy the same samples give -0.760713 +- 0.000171 and E + 3 sigma = -0.760199, which does not reach the target.

**Limits of the word independent.** The evaluator, the Markov moves and the random numbers are our own. The chains start from the last configurations of the authors of psi and move by 3 and 4 own sweeps before the two measurements (about 93 accepted hops in the first pass). The level uses the authors' mean energy. The state is not the one of #9755.

"""+s[b:]
def rep(x,y):
    global s
    assert s.count(x)==1,(s.count(x),x);s=s.replace(x,y)
rep("The bound does not depend on how small psi is anywhere.","The bound is uniform in psi, but it is very large on this lattice and gives no certified error bar.")
rep("The stored data pass the count, weight and zero-mean tests.","The stored data pass the count and weight tests. The zero-mean controls are discussed below. Twelve local energies, among them the three largest of the second pass, agree with a full double precision evaluation by a second program.")
rep("4. Primary result: E + 3 sigma = -0.760444.","4. Primary result, with the published mean energy as input: E + 3 sigma = -0.760444.")
rep("below -0.7604. The variance of this one has no bound that is independent of psi.","below -0.7604. This claim is thin. The margin is 2.8e-5, the tail is on the high side, no variance bound uniform in psi exists, and the first pass alone gives only -0.760335. The two estimators differ by 6.8e-5, because our own second moment lies 1.27 sigma above the published one.")
rep("This check is coarse. Alone it does not reach the target.","This check is coarse. Alone it does not reach the target, so the state of #9755 is not confirmed at 3 sigma here.")
c=s.index("After the result was known, some");d=s.index("## Closest earlier")
s=s[:c]+"""## The zero-mean controls

Lemma 2 gives quantities with exact mean zero. Three of them, with a limit of 4 sigma, were in the checker when it was tested on used chains before the run. They and their limit were not written into `protocol.md`, so a reader has only our word for it. They deviate by 2.54, 0.12 and -0.39 sigma. After the result was known we looked at more functions. For sign(e) and f_1(e) the deviation is 2.86 sigma. It is not caused by outliers. Both passes contribute about 2 sigma each, and it comes from the chains with one drawn neighbour.

Two diagnostic runs on other chains tested whether this is an error of the sampler. Their criteria were written into `log.md` before each run.

- Run 1: 1266 chains, 1 own sweep. Deviations -0.58, 0.74 and 0.81 sigma for sign(e), f_1(e) and f_4(e). Criterion met. This run could miss an effect that grows with the number of own sweeps.
- Run 2: 1266 further chains, 3 own sweeps as in the first pass. DIAG2TEXT

The effect on the result is small in any case. Adding the control for f_8(e) to the primary estimator by regression moves the energy by about 2e-6 per site, against a margin of 1.4e-4.

"""+s[d:]
rep("on starting points that #9755 did not use,","on starting points that are not in the certified result of #9755 (its README names chains from 8050 on for replays by readers),")
rep("for which the second moment of the energy estimator is bounded uniformly in psi (no earlier use was found),","for which the second moment of the energy estimator is bounded uniformly in psi (no earlier use was found). Public remedies for the same heavy tails act on the estimator (Pathak and Wagner, arXiv:2002.01434) or on the sampler (blurred sampling, arXiv:2603.18148), not on the state,")
rep("- a lower bound value E + 3 sigma than #9755, although the central value is higher,","- a value E + 3 sigma = -0.760444 with an outside input. The one of #9755, -0.7603447, comes from its own samples alone. On that footing ours is -0.760199, which is weaker. Our central value is also higher. A paired comparison on our samples gives E(phi) - E(linear, a = -0.04) = +0.000247 +- 0.000161, so phi is not shown to be lower than the state of #9755,")
rep("- An energy determination on this lattice that uses no published energy and reaches the target.","- An energy below the target from one new run without the published mean energy.\n- A confirmation at 3 sigma of the state of #9755 itself. With the published E(psi) plus the paired gain our samples give -0.760852 +- 0.000180 for it, E + 3 sigma = -0.760313. This comparison was made after the run and has no variance bound, so we do not claim it.")
rep("re-evaluates 12 stored amplitudes with an independent double precision program (`src/ref_amp.py`), in about 2 minutes.","re-evaluates 18 stored amplitudes with an independent double precision program (`src/ref_amp.py`), in about 3 minutes.")
rep("`runs/diag.txt` (diagnostic run), `data/` (published series, activation test)","`runs/diag.txt` and `runs/diag2.txt` (diagnostic runs), `data/` (published series, activation test, 7780 double precision amplitudes for 12 local energies)")
open('README.md','w').write(s)
s=open('proof.md').read()
rep("The error bar is as good as that of an ordinary variational Monte Carlo energy, not better.","The bound contains |h|^2, which is of order 1e5 on this lattice or larger, against a measured second moment of about 4. On a finite configuration space every estimator has a finite variance, so the content of the lemma is only the uniformity in psi. It is not a certified error bar. The error bar here is of the same kind as that of an ordinary variational Monte Carlo energy.")
rep("They are standard errors of a mean with finite variance, used with the normal approximation.","They are standard errors, used with the normal approximation. They are estimates and not certified bounds.")
rep("What this run determines independently is the gain E(phi) - E(psi).","What this run determines by itself is the gain E(phi) - E(psi).")
rep("Its evaluator uses the erf form of GELU.","Its evaluator uses the erf form of GELU (`src/nngpeps_nv4.cpp`, line 280: `0.5f * v * (1.0f + std::erff(v * INV_SQRT2))`). Our double precision program confirms this. For public configuration 0 the unprojected log amplitude is 31.40834 with the erf form and 31.50852 with the tanh form. #9755 quotes 31.40832 and 31.40835.")
rep("**Splits.**","""**Gain.** With b1 = 1 the primary estimator is the published E(psi) plus the paired gain. The gain is -0.000490 +- 0.000052, the level is -0.760605 +- 0.000053 and E + 3 sigma is -0.760447. No fitted coefficient enters. For the linear state with a = -0.04 the gain is -0.000737 +- 0.000180 (#9755 reported about -0.00061), the level is -0.760852 +- 0.000180 and E + 3 sigma is -0.760313. This last comparison was made after the run. The paired difference of the bounded state minus the linear state is +0.000247 +- 0.000161.

**Local energies.** Twelve stored local energies were computed again with all hops in double precision by `src/full_eloc.py`. They are the three with the largest |e| in pass B and nine at equal steps. The checker rebuilds them from the stored amplitudes. ELOCTEXT The fixed function is strictly the one computed by the single precision program. The estimate above covers the effect on the mean.

**Splits.**""")
open('proof.md','w').write(s)
s=open('sources.md').read()
rep("- arXiv:2610.30321,","- Removing nodal and support-mismatch pathologies in Variational Monte Carlo via blurred sampling, https://arxiv.org/abs/2603.18148. Abstract. Used: closest alternative remedy for heavy tails, it acts on the sampler and not on the state.\n- arXiv:2610.30321,")
open('sources.md','w').write(s)
E
cat ../work/eloc12.log; ls -la data | tail -3; date -u; uptime
````

### TOOL RESULT  2026-12-29T06:09:33

````
12 chains 7780 amplitudes
-rw-rw-r-- 1 user user 11927 Dec 29 03:49 activation_384.csv
-rw-rw-r-- 1 user user  2030 Dec 29 03:49 activation_pairs.csv
-rw-rw-r-- 1 user user  2626 Dec 29 01:23 upstream_series.csv
Tue Dec 29 06:09:33 UTC 2026
 06:09:33 up 28 days,  7:19,  4 users,  load average: 181.26, 108.56, 86.82
````

### TOOL CALL Bash  2026-12-29T06:09:44

````
command:
cd /WORK/PC-8300011/out; sed -i 's/which is of order 1e5 on this lattice or larger, against/which is at least 1.1e6 here (a configuration with 112 double occupancies has the diagonal element 896 + 194.6), against/' proof.md; grep -c "at least 1.1e6" proof.md
cat > ../work/rev.py <<'E'
import sys,numpy as np;sys.path.insert(0,sys.argv[1]);import verify as v
N=v.N;P=[v.read(sys.argv[1]+'/runs/pass%s.txt'%s) for s in 'AB'];ids=sorted(P[0]);n=len(ids);E,Q2,_=v.series();m1=E.mean()
T=[v.terms(p,v.soft(8),-.03) for p in P];nu=np.mean([t[:,0]-1.0263*(t[:,2]-m1) for t in T],0);B=np.mean([t[:,1] for t in T],0);r=nu.mean()/B.mean();q=(nu-r*B)/B.mean()/N
def D(F,ps,cl=None):
    o=[]
    for p in ps:
        for c in ids:
            d=p[c];k=np.array(d['n']);z=d['X'][3]*np.mean(np.sign(k[:,3])*(F(d['X'][1])-F(k[:,4])));o.append((z,len(k)))
    return np.array(o)
a=D(v.soft(8),P);d8=a[:,0].reshape(2,-1).mean(0);b=np.cov(q,d8)[0,1]/d8.var(ddof=1);print('f_8 control: corr %.3f shift of E %.2e'%(np.corrcoef(q,d8)[0,1],-b*d8.mean()))
for nm,F in(('sign',np.sign),('f1',v.soft(1)),('f4',v.soft(4))):
    a=D(F,P)
    for lab,m in(('K=1',a[:,1]==1),('K>1',a[:,1]>1)):x=a[m,0];print(nm,lab,m.sum(),'z %.2f'%(x.mean()/x.std(ddof=1)*len(x)**.5),end='; ')
    x=a[:,0].reshape(2,-1).mean(0);o=np.argsort(-abs(x))[5:];print('without 5 largest z %.2f'%(x[o].mean()/x[o].std(ddof=1)*len(o)**.5))
print('accepted hops per chain',[np.mean([p[c]['X'][8] for c in ids]).round(1) for p in P])
E
python3 -I ../work/rev.py $PWD; ls data | grep eloc; cat ../work/eloc12.log; date -u
````

### TOOL RESULT  2026-12-29T06:09:45

````
1
f_8 control: corr -0.021 shift of E 2.52e-06
sign K=1 2176 z 2.90; sign K>1 356 z 0.22; without 5 largest z 3.08
f1 K=1 2176 z 2.84; f1 K>1 356 z 0.49; without 5 largest z 3.24
f4 K=1 2176 z 2.52; f4 K>1 356 z 0.61; without 5 largest z 2.30
accepted hops per chain [np.float64(92.8), np.float64(31.0)]
12 chains 7780 amplitudes
Tue Dec 29 06:09:45 UTC 2026
````

### TOOL CALL Bash  2026-12-29T06:09:50

````
command:
cd /WORK/PC-8300011/out; sed -i 's/moves the energy by about 2e-6 per site/moves the energy by about 3e-6 per site/' README.md; timeout 112 sh -c 'until grep -q END ../work/eloc12.log; do sleep 2; done'; cat ../work/eloc12.log; date -u
````

### TOOL CALL Bash  2026-12-29T06:09:51

````
command:
cd /WORK/PC-8300011/out; timeout 115 sh -c 'until grep -q END ../work/eloc12.log; do sleep 2; done'; cat ../work/eloc12.log; date -u
````

### TOOL RESULT  2026-12-29T06:11:42

````
12 chains 7780 amplitudes
Tue Dec 29 06:11:42 UTC 2026
````

### TOOL RESULT  2026-12-29T06:13:38

````
12 chains 7780 amplitudes
Tue Dec 29 06:13:38 UTC 2026
````

### TOOL CALL Bash  2026-12-29T06:13:51

````
command:
cd /WORK/PC-8300011; python3 -I - <<'E'
s=open('work/mkres.py').read()
import re
def fld(k,v):
    global s
    n=len(re.findall(r'(?m)^%s="(?:[^"\\]|\\.)*"'%k,s)) if k!='claim' else 1;assert n==1,(k,n)
    s=re.sub(r'(?m)^%s="(?:[^"\\]|\\.)*"'%k,lambda m:k+'='+repr(v),s) if k!='claim' else s.replace('claim="improvement of the published record"','claim="partial result"')
fld('claim','')
fld('title',"H10: one-step state on 16x16, E/N + 3 sigma = -0.760444 with the published mean energy as input")
fld('open_part',"Open in block H10 after this result: an energy with E + 3 sigma below -0.7603 from one new run without the published mean energy, and a 3 sigma confirmation of the state of #9755 itself. The rest of the collection PC-4354 is not addressed.")
fld('result',"With the published mean energy of the base state $\\psi$ as input, a new sampling run on the periodic 16x16 Hubbard lattice (t = 1, t' = 0, U = 8, 112 + 112 electrons) gives E/N = -0.760602 +- 0.000053 for the fixed state $\\phi(x) = (1 - 0.03 f(e(x))) \\psi(x)$, so E + 3 sigma = -0.760444, below the target -0.7603. Here $\\psi$ is the network proj16x16-t0-nv4 of arXiv:2611.26604 with published energy -0.7601152(107), e(x) is its local energy minus -0.760115 N, and $f(e) = e/\\sqrt{1+(e/8)^2}$. What the run measures by itself is the gain of $\\phi$ over $\\psi$, -0.000490 +- 0.000052 per site. Without the published energy the same samples give -0.760713 +- 0.000171 and E + 3 sigma = -0.760199, which does not reach the target and is weaker than the own-sample value -0.7603447 of #9755. The run has 1266 chains, two measurements per chain, own Metropolis moves and a separately written evaluator. The chains start from public configurations of the authors of $\\psi$. State, estimators and thresholds were fixed before the run. The linear state of #9755, computed from the same samples, is -0.760532 +- 0.000276, compatible with its published value but too coarse to confirm it at 3 sigma.")
fld('checker_note',"verify.py recomputes every number from the stored configurations, local energies and drawn neighbours, rebuilds 12 full local energies from stored double precision amplitudes and includes negative controls. With the public network file as argument it also re-evaluates 18 amplitudes with a second, double precision program.")
a=s.index('"After the run some zero-mean');b=s.index('"Open: an energy')
s=s[:a]+'''"After the run some zero-mean controls deviated by up to 2.9 sigma. Two diagnostic runs on other chains with criteria fixed before them were made. RESDIAG",
"Closest earlier result: #9755, linear Lanczos step with a = -0.04 on the same network, -0.7607196(1250), E + 3 sigma = -0.7603447 from its own samples only. Its central value is lower than ours, and our state is not shown to be lower than its state (paired difference +0.000247 +- 0.000161). New here: a second sampling run, a direct measurement of the gain, a bounded correction with a second moment bound uniform in psi, and two code remarks on #9755 (activation form, missing proposal factor) that do not overturn it.",
"Remedies for the same heavy tails on the estimator (arXiv:2002.01434) and on the sampler (arXiv:2603.18148) are public.",
'''+s[b:]
s=s.replace("Open: an energy that uses no published energy and reaches the target, and a clearly better state.","Open: an energy below the target from one new run without the published mean energy, a 3 sigma confirmation of the state of #9755, and a clearly better state.")
s=s.replace("Higher moments have none. The second estimator has no such bound.","It is very large and not a certified error bar. A second estimator that also uses the published second moment gives E + 3 sigma = -0.760428, but its margin to -0.7604 is thin and the first pass alone does not reach it.")
open('work/mkres.py','w').write(s)
E
timeout 100 sh -c 'until grep -q END work/eloc12.log; do sleep 2; done'; cat work/eloc12.log; date -u; ps -eo comm,pcpu,etimes --sort=-pcpu | head -3; uptime
````

### TOOL RESULT  2026-12-29T06:15:31

````
12 chains 7780 amplitudes
Tue Dec 29 06:15:31 UTC 2026
COMMAND         %CPU ELAPSED
python3         99.8  304477
c00h            99.6     187
 06:15:31 up 28 days,  7:25,  4 users,  load average: 193.24, 167.52, 120.68
````

### TOOL CALL Bash  2026-12-29T06:15:43

````
command:
cd /WORK/PC-8300011; p=$(pgrep -o -f "out/src/full_eloc.py out/runs/passB.txt"); echo "eloc pid $p"; readlink /proc/$p/cwd
cat > work/chain.sh <<E
i=0; while kill -0 $p 2>/dev/null && [ \$i -lt 3600 ]; do sleep 2; i=\$((i+1)); done
grep -q END work/eloc12.log || { echo "local energies not finished"; exit 1; }
echo "- \$(date -u '+%F %H:%M'): 12 local energies done. Second diagnostic run started on 180 threads." >> out/log.md
sh work/passE.sh
E
rm -f job.done job.pid; setsid nohup sh -c 'echo $$ > job.pid; exec sh work/chain.sh' > out/runs/jobE.log 2>&1 &
sleep 1; cd /WORK/PC-8300011; python3 -I - $(cat job.pid) <<'E'
import json,sys
json.dump(dict(pid=int(sys.argv[1]),done_file='job.done',what='12 double precision local energies, then diagnostic run 2 (K=1, 3 sweeps, chains 1266..2531), about 1 h',next='1) rm wait.json job.done. 2) out/verify.py (without and with network) -> check_output.txt, runs/check_with_network.txt. 3) fill DIAG2TEXT (README), ELOCTEXT (proof.md section 8), RESDIAG (work/mkres.py), run work/mkres.py. 4) log.md, semicolon scan, issue check. See notes.md.'),open('wait.json','w'))
E
cat >> notes.md <<'E'
- 06:06-06:17 REVISION after notes_review.md: claim -> partial result, headline carries outside input, claim 5 demoted, 2603.18148 cited, Lemma 3 wording, gain/paired lines + full local energies + second diagnostic in verify.py, texts revised. Placeholders: DIAG2TEXT (README), ELOCTEXT (proof.md), RESDIAG (work/mkres.py).
- Reviewer point "4 sigma limit written after data": not so, it was in verify.py in the dry test at 01:32 UTC, but not in protocol.md. README states exactly that.
- diag2 criterion in log.md: |z|<2 met, 2-3 unresolved, >3 failure. Interpret honestly.
E
cat job.pid; ps -o pid,args -p $(cat job.pid) | tail -1; cut -c1-60 wait.json; free -g | sed -n 2p | awk '{print "avail",$7}'; date -u
````

### TOOL RESULT  2026-12-29T06:15:45

````
eloc pid 3197824
/WORK/PC-8300011
[1]+  Done                    setsid nohup sh -c 'echo $$ > job.pid; exec sh work/chain.sh' > out/runs/jobE.log 2>&1
3204963
3204963 sh work/chain.sh
{"pid": 3204963, "done_file": "job.done", "what": "12 double
avail 784
Tue Dec 29 06:15:45 UTC 2026
````

## ASSISTANT  2026-12-29T06:15:51

The revision is mostly done. Two new computations are still running and should take about an hour, so there's no final verdict yet.

**Fixed in the text**
- **Claim type:** now "partial result" instead of "improvement of the published record". The reviewer is right: from my own samples alone the bound is −0.760199, weaker than #9755's −0.7603447.
- **Headline:** the README title, its first sentence and the drafted `summary.json` now say that the published mean energy is an input. The run by itself measures the gain over the base state, −0.000490 ± 0.000052 per site.
- **Compared with #9755:** the README and the drafted `summary.json` now say my state isn't shown to be lower than theirs, and that their state isn't confirmed at 3σ here.
- **Other wording:** the second estimator is out of the headline and labelled thin, Lemma 3 is no longer presented as a guarantee for the error bar, and the blurred-sampling paper is cited.
- **Activation in #9755:** now confirmed by my own calculation. The erf form reproduces its quoted amplitude and the tanh form doesn't.

**Still running**
- **Twelve full local energies in double precision**, so the checker tests energies and not only amplitudes.
- **A second repeat of the zero-mean controls**, now with 3 sweeps as in the main run. The criterion, all three below 2σ, was logged before the start.

**One point I don't accept as written:** the reviewer says the 4σ limit in claim 3 was set after seeing the data. It was already in the checker at the 01:32 UTC dry run, before pass A started. I never put it in the protocol, though, so the README says readers have only my word for it.

Done.

## USER  2026-12-29T07:06:54

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-29T07:06:59

````
command:
cd /WORK/PC-8300011; date -u; ls -la notes_review.md job.done wait.json job.pid out/data out/runs 2>&1 | cut -c20-; cat work/eloc12.log; tail -2 out/runs/jobE.log; grep -c '^E' out/runs/diag2.txt; ps -o pid,args -p $(cat job.pid); tail -3 out/log.md | cut -c1-200; head -8 notes_review.md | cut -c1-200; md5sum notes_review.md
````

### TOOL RESULT  2026-12-29T07:06:59

````
Tue Dec 29 07:06:59 UTC 2026
 user     0 Dec 29 07:06 job.done
 user     8 Dec 29 06:15 job.pid
 user 13572 Dec 29 07:06 notes_review.md
 user   444 Dec 29 06:15 wait.json



 user   4096 Dec 29 06:20 .
 user   4096 Dec 29 06:09 ..
 user  11927 Dec 29 03:49 activation_384.csv
 user   2030 Dec 29 03:49 activation_pairs.csv
 user 238120 Dec 29 06:20 eloc_double.txt
 user   2626 Dec 29 01:23 upstream_series.csv



 user   4096 Dec 29 06:20 .
 user   4096 Dec 29 06:09 ..
 user   3119 Dec 29 05:46 check_with_network.txt
 user 367444 Dec 29 05:43 diag.txt
 user 372156 Dec 29 07:06 diag2.txt
 user  56418 Dec 29 03:47 jobA.log
 user  56743 Dec 29 05:02 jobB.log
 user  55533 Dec 29 05:43 jobD.log
 user  56794 Dec 29 07:06 jobE.log
 user 448871 Dec 29 03:47 passA.txt
 user 444612 Dec 29 05:02 passB.txt
12 chains 7780 amplitudes
END
chain 2527 finished, 1266 in this run, 2788 s
END 1266 chains 2788 s
1266
    PID COMMAND
- 2026-12-29 06:09: activation of #9755 checked with our double precision program. Unprojected log amplitude of public configuration 0: 31.40834 with the erf form, 31.50852 with the tanh form. #9755 q
- 2026-12-29 06:09: second diagnostic run fixed, to be started when the local energies are done. Public chains 1266 to 2531, 3 own sweeps as in pass A, one drawn neighbour, seed 2026122904. A real eff
- 2026-12-29 06:20: 12 local energies done. Second diagnostic run started on 180 threads.
[setup line removed]
Closest earlier result: #9755 (physics-commons, accepted 2026-12-27): linear Lanczos step a = -0.04 on proj16x16-t0-nv4, E/N = -0.7607196(1250), E + 3 sigma = -0.7603447, from its own samples only
[setup line removed]

# Review report, PC-4354 block H10 (reviewer run 2026-12-29, 05:46 to 06:08 UTC)

1dafe1c994552f655706d63170e32070  notes_review.md
````

## ASSISTANT  2026-12-29T07:07:01

Same report as before (same size and headings), and both computations have finished. Now I'll run the checker with and without the network file in parallel.

### TOOL CALL Bash  2026-12-29T07:07:04

````
command:
cd /WORK/PC-8300011/out; rm -f ../wait.json ../job.done; W=$(realpath ../../_blocks_r2_16/dl/tar1/data/weights/proj16x16-t0-nv4.eqx)
OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8 setsid nohup sh -c "python3 -I verify.py $W > runs/check_with_network.txt; echo exit \$? > ../work/net.exit" >/dev/null 2>&1 &
cd /WORK/PC-8300011/out; rm -f ../work/net.exit; python3 -I verify.py > check_output.txt; echo "exit $?"; cut -c1-420 check_output.txt | sed -n '4,60p'; grep -E "f_8|sigma" ../notes_review.md | head -0; date -u
````

### TOOL CALL Bash  2026-12-29T07:07:04

````
command:
python3 -I /TOOLS/list_issues.py PC-4354 | grep -i "H10\|issue(s)" | cut -c1-120
````

### TOOL RESULT  2026-12-29T07:07:08

````
[1]+  Done                    OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8 setsid nohup sh -c "python3 -I verify.py $W > runs/check_with_network.txt; echo exit \$? > ../work/net.exit" > /dev/null 2>&1
exit 0
CLAIM 1: PASS  L1 and L2 hold exactly (rational arithmetic) on a 225-state cluster for 5 random psi and f, a non-symmetric matrix breaks both (negative control), the L3 bound holds numerically as one amplitude goes to 0. The general statements rest on proof.md
CLAIM 2: PASS  published series: E/N = -0.7601152, var/N = 0.012872 over 64 sweeps, last sweep (the public chains) 0.011574, range 0.0102 to 0.0233
  own mean energy without outside input -0.760224 +- 0.000161, var/N 0.01552, correlation of the two passes 0.09, acceptance of allowed hops 0.187 and 0.187
  controls for sign(e), f_1(e), f_4(e) in sigma, diagnostic run diag.txt (1266 chains, 1 own sweeps): -0.58 0.74 0.81
  controls for sign(e), f_1(e), f_4(e) in sigma, diagnostic run diag2.txt (1266 chains, 3 own sweeps): 0.72 1.87 2.13
  the same controls in the main run: 2.86 2.86 2.54, pass A 1.95 2.17 2.10, pass B 2.17 1.87 1.51
  joint deviation, runs weighted by the number of measurements: 2.09 3.32 3.27
  chain 7254: e in double precision 26.777791, stored 26.783464, difference -5.7e-03, Z difference 9.2e-03
  chain 7274: e in double precision -12.923701, stored -12.921858, difference -1.8e-03, Z difference 1.2e-03
  chain 7699: e in double precision -11.177582, stored -11.190835, difference 1.3e-02, Z difference -2.1e-02
  chain 6996: e in double precision -0.529310, stored -0.528263, difference -1.0e-03, Z difference 1.1e-03
  chain 7136: e in double precision 2.239771, stored 2.241299, difference -1.5e-03, Z difference 1.8e-03
  chain 7276: e in double precision 3.270383, stored 3.271675, difference -1.3e-03, Z difference 1.7e-03
  chain 7416: e in double precision -0.065211, stored -0.060840, difference -4.4e-03, Z difference 4.5e-03
  chain 7556: e in double precision -1.412995, stored -1.411438, difference -1.6e-03, Z difference 1.7e-03
  chain 7696: e in double precision -2.454743, stored -2.453684, difference -1.1e-03, Z difference 9.3e-04
  chain 7836: e in double precision -2.344251, stored -2.343637, difference -6.1e-04, Z difference 5.6e-04
  chain 7976: e in double precision 0.839089, stored 0.836955, difference 2.1e-03, Z difference -2.2e-03
  chain 8116: e in double precision -0.423171, stored -0.419060, difference -4.1e-03, Z difference 4.2e-03
CLAIM 3: PASS  1266 chains, 2 measurements each, 2532 distinct configurations, counts, hops and weights of the stored lines are consistent. Deviations in sigma: own mean energy against published -0.67, second moment 1.27, zero-mean controls of L2 2.54 0.12 -0.39 (limit 4), controls on the two diagnostic runs -0.58 0.74 0.81 and 0.72 1.87 2.13 (limit 3), largest deviation of 12 local energies from their double precisi
CLAIM 4: PASS  PRIMARY, with the published mean energy of psi as input: E/N = -0.760602 +- 0.000053 (run 0.000052), E + 3 sigma = -0.760444, target -0.7603 (bound of #9755 from its own samples alone: -0.7603447). Negative control a = +0.03: -0.759126, not below
CLAIM 5: PASS  SECOND, with the published mean and second moment as input: E/N = -0.760534 +- 0.000036 (run 0.000033), E + 3 sigma = -0.760428, target -0.7604
  bootstrap primary: 99.865 percent quantile -0.760456, share of resamples at or above -0.7603: 0.0e+00
  bootstrap second: 99.865 percent quantile -0.760421, share of resamples at or above -0.7603: 0.0e+00
  same state, no outside input: -0.760713 +- 0.000171
  linear state a = -0.03: -0.760543 +- 0.000157 with both controls, -0.760871 +- 0.000171 without outside input
  linear state a = -0.04: -0.760532 +- 0.000276 with both controls, -0.760961 +- 0.000200 without outside input
  gain over psi from this run alone, bounded state: -0.000490 +- 0.000052. Published E(psi) plus gain: -0.760605 +- 0.000053, E + 3 sigma -0.760447
  gain over psi from this run alone, linear state a = -0.04:
[... 642 more characters cut ...]
````

### TOOL RESULT  2026-12-29T07:07:10

````
[PC-4354] Solution (H10): Linear Lanczos-1 NN-GPEPS (nv4, alpha=-0.04), E/N=-0.7607196(1250), E+3sigma=-0.7603447 < -0
45 issue(s) name PC-4354
````

### TOOL CALL Bash  2026-12-29T07:07:45

````
command:
cd /WORK/PC-8300011; cat work/net.exit 2>/dev/null; mkdir -p work/fake; cat > work/fake/mk.py <<'E'
# builds a test program: run.cpp unchanged except that the class Eval is replaced by a cheap artificial amplitude and many measurements are made per chain
import sys
s=open(sys.argv[1]).read()
s=s.replace('#include "ev.hpp"','#include "ev.hpp"\n#include "fake.hpp"').replace('Eval<float>','Fake')
open(sys.argv[2],'w').write(s)
E
cat > work/fake/fake.hpp <<'E'
// artificial psi on the same configuration space: pair factors with random site fields, sign and roughness from a hash. L2 holds for every psi.
#include <random>
struct Fake{vector<double> f;Fake(const Net&,const Plan&){std::mt19937_64 g(5);std::normal_distribution<double> n;f.resize(512);for(auto&v:f)v=0.35*n(g);}
 int amp(const uint8_t*x,double&l){l=0;double r=0;for(int i=0;i<N;i++){int a=i/16,b=i%16,j=((a+1)&15)*16+b,k=a*16+((b+1)&15);int n=x[i]+x[N+i],m=x[i]-x[N+i];
   l+=x[i]*f[i]+x[N+i]*f[N+i]-0.9*(x[i]&x[N+i])-0.12*n*(x[j]+x[N+j]+x[k]+x[N+k])-0.25*m*(x[j]-x[N+j]+x[k]-x[N+k]);}
  uint64_t h=1469598103934665603ull;for(int i=0;i<512;i+=8){uint64_t q;memcpy(&q,x+i,8);h=(h^q)*0x9E3779B97F4A7C15ull;h^=h>>29;}
  r=(h>>11)*0x1p-53;l+=0.3*(r-0.5);return (h&31)<2?-1:1;}};
E
python3 -I work/fake/mk.py out/src/run.cpp work/fake/runf.cpp; cp out/src/ev.hpp work/fake/; g++ -O3 -march=native -fopenmp -DK1 work/fake/runf.cpp -o work/fake/runf && cd work/fake && for s in 1 2 3; do OMP_NUM_THREADS=60 timeout 100 ./runf ../nv4 0 8192 f$s.txt $s 3 > f$s.log & done; wait; tail -1 f1.log; grep "^X" f1.txt | awk '{s+=$4;q+=$4*$4;t+=$10;a+=$11}END{print NR,s/NR,sqrt(q/NR-(s/NR)^2),a/t}'; date -u
````

### TOOL RESULT  2026-12-29T07:07:47

````
[1]   Done                    OMP_NUM_THREADS=60 timeout 100 ./runf ../nv4 0 8192 f$s.txt $s 3 > f$s.log
[2]-  Done                    OMP_NUM_THREADS=60 timeout 100 ./runf ../nv4 0 8192 f$s.txt $s 3 > f$s.log
[3]+  Done                    OMP_NUM_THREADS=60 timeout 100 ./runf ../nv4 0 8192 f$s.txt $s 3 > f$s.log
END 8192 chains 0 s
8192 193.811 81.2408 0.248662
Tue Dec 29 07:07:47 UTC 2026
````

### TOOL CALL Bash  2026-12-29T07:07:57

````
command:
cd /WORK/PC-8300011/work/fake; cat ../net.exit; rm -f f*.txt f*.log; date +%s; for s in $(seq 1 24); do OMP_NUM_THREADS=160 timeout 60 ./runf ../nv4 0 8192 f$s.txt $s 600 > f$s.log; done; date +%s
cat > an.py <<'E'
import sys,glob,numpy as np
def load(fn):
    X=[];Y=[]
    for l in open(fn):
        if l[0]=='X':t=l.split();X.append([float(t[1])]+[float(v) for v in t[3:6]])
        elif l[0]=='N':t=l.split();Y.append([float(t[1])]+[float(v) for v in t[5:9]])
    X=np.array(X);Y=np.array(Y);assert (X[:,0]==Y[:,0]).all();return X[:,1:],Y[:,1:]
Z=[load(f) for f in sorted(glob.glob('f*.txt'))];X=np.concatenate([a for a,_ in Z]);Y=np.concatenate([b for _,b in Z]);e,V,z=X.T;w,ey,Vy,zy=Y.T;m=np.median(e)
print(len(e),'median e %.1f sd %.1f'%(m,e.std()))
s=z*np.sign(w);t=lambda d:'z %.2f (mean %.3f, size of the sum of absolute terms %.1f)'%(d.mean()/d.std()*len(d)**.5,d.mean(),np.abs(d).mean())
for nm,F,a,b in(('sign(e-m)',lambda q:np.sign(q-m),e,ey),('tanh((e-m)/40)',lambda q:np.tanh((q-m)/40),e,ey),('soft',lambda q:(q-m)/np.sqrt(1+((q-m)/80)**2),e,ey),('V',lambda q:q,V,Vy)):print(nm,t(s*(F(a)-F(b))))
for nm,g in(('1/Z exchange, e soft',lambda q:np.tanh((q-m)/40)),):print(nm,t(g(e)-z/zy*g(ey)))
E
python3 -I an.py
````

### TOOL RESULT  2026-12-29T07:09:57

````
cat: ../net.exit: No such file or directory
1798528077
Command did not complete within its 120s timeout and was moved to the background (ID: biz2fsfpn). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-8300011/work/fake; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-29T07:10:07

````
command:
cd /WORK/PC-8300011; ls work/fake/f*.log | wc -l; cat work/net.exit; tail -3 out/runs/check_with_network.txt | cut -c1-150
cat > work/pool.py <<'E'
import sys,numpy as np;sys.path.insert(0,sys.argv[1]);import verify as v
R={s:v.read(sys.argv[1]+'/runs/%s.txt'%s) for s in('passA','passB','diag','diag2')}
def nh(x):x=x.reshape(2,16,16);return sum((x*(1-np.roll(x,s,a))).sum() for a in(1,2) for s in(1,-1))
st=(-1.)**(np.add.outer(np.arange(16),np.arange(16)));sm=lambda x:abs(((x[0]-x[1]).reshape(16,16)*st).sum())
nb=lambda x:sum(((x[0]+x[1]).reshape(16,16)*np.roll((x[0]+x[1]).reshape(16,16),1,a)).sum() for a in(0,1))
sz=lambda x:sum(((x[0]-x[1]).reshape(16,16)*np.roll((x[0]-x[1]).reshape(16,16),1,a)).sum() for a in(0,1))
Fs={'sign':lambda x,e:np.sign(e),'f1':lambda x,e:v.soft(1)(e),'f4':lambda x,e:v.soft(4)(e),'f8':lambda x,e:v.soft(8)(e),'V':lambda x,e:(x[0]*x[1]).sum(),'nhop':lambda x,e:nh(x),'stag':lambda x,e:sm(x),'nn':lambda x,e:nb(x),'szsz':lambda x,e:sz(x)}
print('%-6s'%'',*['%7s'%k for k in Fs]);al={k:[] for k in Fs}
for r,D in R.items():
    o=[]
    for k,F in Fs.items():
        d=[]
        for c in sorted(D):
            p=D[c];x=p['x'];g=[]
            fx=F(x,p['X'][1])
            for n in p['n']:
                y=x.copy();y[int(n[0]),int(n[1])]=0;y[int(n[0]),int(n[2])]=1;g.append(np.sign(n[3])*(fx-F(y,n[4])))
            d.append(p['X'][3]*np.mean(g))
        d=np.array(d);al[k].append(d);o.append(d.mean()/d.std(ddof=1)*len(d)**.5)
    print('%-6s'%r,*['%7.2f'%q for q in o])
print('all   ',*['%7.2f'%(lambda d:d.mean()/d.std()*len(d)**.5)(np.concatenate([(al[k][0]+al[k][1])/2,al[k][2],al[k][3]])) for k in Fs])
E
timeout 100 python3 -I work/pool.py $PWD/out; date -u
````

### TOOL RESULT  2026-12-29T07:10:09

````
21
exit 0
  6 of the 7780 stored double precision amplitudes re-evaluated, largest deviation 4.0e-10 (limit 1e-7)
AMPLITUDES: PASS  file hash matches, largest deviation 3.9e-05 (limit 1e-3)
RESULT: ALL CLAIMS PASS
          sign      f1      f4      f8       V    nhop    stag      nn    szsz
passA     1.95    2.17    2.10    2.12   -1.26    1.25    1.86    0.58   -1.43
passB     2.17    1.87    1.51    1.22    1.38    0.71    0.12   -1.92    0.15
diag     -0.58    0.74    0.81    0.80    2.43   -2.03   -0.72   -0.08    1.97
diag2     0.72    1.87    2.13    2.05    0.58   -0.07    0.78    0.20   -0.02
all       1.33    2.86    2.88    2.73    1.95   -0.74    0.63   -0.34    0.86
Tue Dec 29 07:10:09 UTC 2026
````

### TOOL CALL Bash  2026-12-29T07:10:15

````
command:
cd /WORK/PC-8300011/work/fake; timeout 60 sh -c 'until [ $(ls f*.log | wc -l) -ge 24 ] && grep -q END f24.log; do sleep 1; done'; sleep 1; timeout 55 python3 -I an.py; date -u
````

### TOOL RESULT  2026-12-29T07:10:30

````
196608 median e 188.8 sd 68.4
sign(e-m) z 1.05 (mean 0.805, size of the sum of absolute terms 183.1)
tanh((e-m)/40) z 0.29 (mean 0.121, size of the sum of absolute terms 133.3)
soft z 0.09 (mean 2.237, size of the sum of absolute terms 7430.5)
V z -1.08 (mean -4.554, size of the sum of absolute terms 1401.0)
1/Z exchange, e soft z -0.38 (mean -0.000, size of the sum of absolute terms 0.4)
Tue Dec 29 07:10:30 UTC 2026
````

### TOOL CALL Bash  2026-12-29T07:10:46

````
command:
cd /WORK/PC-8300011/work/fake; mkdir -p bad; grep -c 'log(u)<2\*(l2-l)' runf.cpp; sed 's/log(u)<2\*(l2-l)/log(u)<1.9*(l2-l)/' runf.cpp > runbad.cpp; g++ -O3 -march=native -fopenmp -DK1 runbad.cpp -o runbad; for s in 1 2 3 4 5 6 7 8; do OMP_NUM_THREADS=160 timeout 40 ./runbad ../nv4 0 8192 bad/f$s.txt $s 600 > /dev/null; done; cd bad; timeout 40 python3 -I ../an.py; cd /WORK/PC-8300011
python3 -I - out <<'E'
import sys,numpy as np;sys.path.insert(0,sys.argv[1]);import verify as v
P=[v.read('out/runs/pass%s.txt'%s) for s in 'AB']
for nm,F in(('sign',np.sign),('f1',v.soft(1)),('f4',v.soft(4))):
    d=np.array([d['X'][3]*np.mean(np.sign([k[3] for k in d['n']])*(F(d['X'][1])-F(np.array([k[4] for k in d['n']])))) for p in P for d in p.values()]);print('real run',nm,'relative size %.3f +- %.3f'%(d.mean()/abs(d).mean(),d.std()/len(d)**.5/abs(d).mean()))
E
date -u
````

### TOOL RESULT  2026-12-29T07:11:37

````
1
65536 median e 194.0 sd 73.7
sign(e-m) z 3.04 (mean 4.367, size of the sum of absolute terms 199.4)
tanh((e-m)/40) z 2.06 (mean 1.643, size of the sum of absolute terms 147.9)
soft z 1.65 (mean 76.965, size of the sum of absolute terms 8310.7)
V z -3.44 (mean -27.017, size of the sum of absolute terms 1496.6)
1/Z exchange, e soft z -0.64 (mean -0.002, size of the sum of absolute terms 0.4)
real run sign relative size 0.162 +- 0.056
real run f1 relative size 0.104 +- 0.036
real run f4 relative size 0.093 +- 0.036
Tue Dec 29 07:11:37 UTC 2026
````

### TOOL CALL Bash  2026-12-29T07:11:58

````
command:
cd /WORK/PC-8300011; mkdir -p out/src/sampler_test; cp work/fake/fake.hpp out/src/sampler_test/; cp work/fake/mk.py out/src/sampler_test/make_test.py; sed '1i # controls of Lemma 2 for the artificial wave function. usage: run in the folder with the output files f*.txt' work/fake/an.py > out/src/sampler_test/controls.py
(echo "Sampler test with an artificial wave function (same moves, acceptance, neighbour draw and output code as the main run, Eval replaced)"; echo "Build: make_test.py run.cpp runf.cpp, then g++ -O3 -march=native -fopenmp -DK1. Run: 24 seeds, 8192 chains each, 600 sweeps, one neighbour."; echo "--- program unchanged"; (cd work/fake && python3 -I an.py); echo "--- negative control: acceptance exponent 1.9 in place of 2, 8 seeds"; (cd work/fake/bad && python3 -I ../an.py)) > out/runs/sampler_test.txt
python3 -I - <<'E'
import re
p='out/verify.py';s=open(p).read()
def rep(x,y,k=1):
    global s
    assert s.count(x)==k,(s.count(x),x);s=s.replace(x,y)
rep("ok=md=='' and all(abs(t)<3 for t in zd) and same","ok=md=='' and mx<.05 and same")
rep(", controls on the two diagnostic runs %.2f %.2f %.2f and %.2f %.2f %.2f (limit 3), largest deviation",", largest deviation")
rep("*zz,*zd,mx,","*zz,mx,")
rep("zd=[float('nan')]*6;md=''","md=''")
rep("        zd=sum(zd,[]);bad,mx","""        crit=['met' if max(map(abs,z))<l else 'unresolved' if max(map(abs,z))<3 else 'FAILED' for z,l in zip(zd,(3,2))];print('  criteria fixed before the diagnostic runs (limits 3 and 2 sigma): first %s, second %s. This is reported and is not part of claim 3'%tuple(crit))
        bad,mx""")
rep("print('  same state, no outside input: %.6f +- %.6f'%(raw[0],up(raw[2])))","print('  same state, no outside input: %.6f +- %.6f, E + 3 sigma %.6f'%(raw[0],up(raw[2]),up(raw[0]+3*raw[2])))")
rep("%.6f +- %.6f with both controls, %.6f +- %.6f without outside input'%(a,l[0],up(l[2]),l0[0],up(l0[2])))","%.6f +- %.6f with both controls (E + 3 sigma %.6f), %.6f +- %.6f without outside input (E + 3 sigma %.6f)'%(a,l[0],up(l[2]),up(l[0]+3*l[2]),l0[0],up(l0[2]),up(l0[0]+3*l0[2])))")
open(p,'w').write(s)
E
cd out; python3 -I verify.py > check_output.txt; echo exit $?; grep -E "criteria|same state|linear state a|gain|paired|CLAIM 3" check_output.txt | cut -c1-420; cat runs/sampler_test.txt | cut -c1-120
W=$(realpath ../../_blocks_r2_16/dl/tar1/data/weights/proj16x16-t0-nv4.eqx); OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8 setsid nohup sh -c "python3 -I verify.py $W > runs/check_with_network.txt; echo exit \$? > ../work/net2.exit" >/dev/null 2>&1 &
````

### TOOL RESULT  2026-12-29T07:12:03

````
exit 0
  criteria fixed before the diagnostic runs (limits 3 and 2 sigma): first met, second unresolved. This is reported and is not part of claim 3
CLAIM 3: PASS  1266 chains, 2 measurements each, 2532 distinct configurations, counts, hops and weights of the stored lines are consistent. Deviations in sigma: own mean energy against published -0.67, second moment 1.27, zero-mean controls of L2 2.54 0.12 -0.39 (limit 4), largest deviation of 12 local energies from their double precision values 0.0133 in units of t (limit 0.05) 
  same state, no outside input: -0.760713 +- 0.000171, E + 3 sigma -0.760202
  linear state a = -0.03: -0.760543 +- 0.000157 with both controls (E + 3 sigma -0.760073), -0.760871 +- 0.000171 without outside input (E + 3 sigma -0.760358)
  linear state a = -0.04: -0.760532 +- 0.000276 with both controls (E + 3 sigma -0.759705), -0.760961 +- 0.000200 without outside input (E + 3 sigma -0.760363)
  gain over psi from this run alone, bounded state: -0.000490 +- 0.000052. Published E(psi) plus gain: -0.760605 +- 0.000053, E + 3 sigma -0.760447
  gain over psi from this run alone, linear state a = -0.04: -0.000737 +- 0.000180. Published E(psi) plus gain: -0.760852 +- 0.000180, E + 3 sigma -0.760312
  paired difference, bounded state minus linear state a = -0.04: 0.000247 +- 0.000160
CLAIM 6: PASS  linear state a = -0.04, the state of #9755 up to the activation: -0.760532 +- 0.000276 here, -0.7607196 +- 0.0001250 there, difference 0.62 sigma (limit 3)
  activation test (erf against tanh form, 384 chains): infidelity 1.5e-05, energy difference per site 3.0e-06 +- 1.9e-05 (40 chains)
Sampler test with an artificial wave function (same moves, acceptance, neighbour draw and output code as the main run, E
Build: make_test.py run.cpp runf.cpp, then g++ -O3 -march=native -fopenmp -DK1. Run: 24 seeds, 8192 chains each, 600 swe
--- program unchanged
196608 median e 188.8 sd 68.4
sign(e-m) z 1.05 (mean 0.805, size of the sum of absolute terms 183.1)
tanh((e-m)/40) z 0.29 (mean 0.121, size of the sum of absolute terms 133.3)
soft z 0.09 (mean 2.237, size of the sum of absolute terms 7430.5)
V z -1.08 (mean -4.554, size of the sum of absolute terms 1401.0)
1/Z exchange, e soft z -0.38 (mean -0.000, size of the sum of absolute terms 0.4)
--- negative control: acceptance exponent 1.9 in place of 2, 8 seeds
65536 median e 194.0 sd 73.7
sign(e-m) z 3.04 (mean 4.367, size of the sum of absolute terms 199.4)
tanh((e-m)/40) z 2.06 (mean 1.643, size of the sum of absolute terms 147.9)
soft z 1.65 (mean 76.965, size of the sum of absolute terms 8310.7)
V z -3.44 (mean -27.017, size of the sum of absolute terms 1496.6)
1/Z exchange, e soft z -0.64 (mean -0.002, size of the sum of absolute terms 0.4)
````

### TOOL CALL Bash  2026-12-29T07:12:23

````
command:
cd /WORK/PC-8300011; python3 -I - <<'E'
import re
def load(p):
    global s,P;P=p;s=open(p).read()
def rep(x,y,k=1):
    global s
    assert s.count(x)==k,(P,s.count(x),x);s=s.replace(x,y)
def save():open(P,'w').write(s)
load('out/README.md')
rep("DIAG2TEXT","Deviations 0.72, 1.87 and 2.13 sigma. The criterion asked for all three below 2 sigma, so it was not met. By the rule fixed before the run the question counts as unresolved.")
rep("The effect on the result is small in any case.","""All runs together give 2.09, 3.32 and 3.27 sigma. The functions were partly chosen after the first result, so these numbers overstate the evidence, but the two diagnostic runs alone still give about 2 sigma for f_1(e) and f_4(e).

We then looked for a cause and found none.

- **Sampling code.** The controls have mean zero for every wave function. We ran the same program with a cheap artificial wave function in place of the network (`src/sampler_test/`, results in `runs/sampler_test.txt`). With 196608 samples the deviations are 1.05, 0.29 and 0.09 sigma for three functions of e of the same kind. In relative size this is 0.4 percent or less, against 9 to 16 percent in the main run. A deliberate error of 5 percent in the acceptance exponent gives about 2 percent and is seen at 3 sigma. So an error in the moves, in the acceptance or in the draw of neighbours is very unlikely.
- **Evaluator.** It is a function of the configuration alone. Repeated evaluations are identical, and 12 local energies agree with the second program.
- **Start configurations.** The archived samples of #9755, which start from the same public file, give 0.51, 0.03 and 0.15 sigma for the same three controls (6912 chains).

A statistical fluctuation is the most plausible reading. It is not proved, and a longer run would settle it.

The effect on the result is small in any case.""")
rep("The zero-mean controls are discussed below.","Three zero-mean controls stay within the limit of 4 sigma. Others are larger and are discussed below. That discussion is not part of this claim.")
rep("Two diagnostic runs on other chains tested","Two diagnostic runs on other chains tested")
s=s.replace("-0.760199","-0.760202").replace("+0.000247 +- 0.000161","+0.000247 +- 0.000160").replace("-0.760313","-0.760312")
rep("- An energy below the target from one new run","- The origin of the deviation in the zero-mean controls.\n- An energy below the target from one new run")
rep("(`src/ref_amp.py`), in about 3 minutes.","(`src/ref_amp.py`), in about 3 minutes. The double precision local energies come from `src/full_eloc.py`.")
save()
load('out/proof.md')
rep("ELOCTEXT","The largest difference from the stored values is 0.0133 in total energy (chain 7699, e = -11.18), which is 5.2e-5 per site on that one configuration. Both signs occur. The differences are mostly a common factor from the single precision error of log|psi(x)|.")
rep("| -0.760713 +- 0.000171 | -0.760199 |","| -0.760713 +- 0.000171 | -0.760202 |");rep("| -0.759702 |","| -0.759705 |");rep("| -0.760359 |","| -0.760363 |")
rep("+0.000247 +- 0.000161","+0.000247 +- 0.000160");rep("-0.760313","-0.760312")
rep("It does not enter the energy.","It does not enter the energy. In the run some of these controls deviate by more than expected. The README describes this and the search for a cause.")
save()
load('work/mkres.py')
rep("RESDIAG","The first met its criterion. The second gave up to 2.13 sigma and did not meet its limit of 2 sigma, so the question counts as unresolved. A test of the same sampling code with an artificial wave function and 196608 samples shows no error. Including such a control moves the energy by about 3e-6 per site.")
s=s.replace("-0.760199","-0.760202").replace("+0.000247 +- 0.000161","+0.000247 +- 0.000160")
rep("a clearly better state.\"","the origin of the deviation in the zero-mean controls, and a clearly better state.\"") if s.count("a clearly better state.\"")==1 else None
s=s.replace("of the state of #9755, and the origin","of the state of #9755, the origin")
rep("a 3 sigma confirmation of the state of #9755 itself. The rest","a 3 sigma confirmation of the state of #9755 itself. Some zero-mean controls of the run deviate more than expected and their origin is unresolved. The rest")
save()
E
cat >> out/log.md <<E
- 2026-12-29 07:07: second diagnostic run complete. Controls for sign(e), f_1(e), f_4(e): 0.72, 1.87, 2.13 sigma. The criterion (all below 2) is not met. By the rule fixed before, the question counts as unresolved.
- 2026-12-29 07:10: sampler test with an artificial wave function, 196608 samples: 1.05, 0.29, 0.09 sigma. Negative control with a wrong acceptance exponent (1.9): 3.0 sigma for the same first function, -3.4 sigma for the double occupancy, 65536 samples. No error of the sampling code found.
- 2026-12-29 07:12: the 12 local energies agree with their double precision values within 0.0133 in total energy. Checker extended by the gain, the paired comparison, the local energies and the outcome of both diagnostic criteria. The outcome of the second one is printed as unresolved and is not part of claim 3.
- $(date -u '+%F %H:%M'): texts revised after the review. The claim type is now partial result, the outside input stands in the title and in the first sentence, and the second estimator is no longer in the headline.
E
python3 -I work/mkres.py; tail -4 out/runs/check_with_network.txt | cut -c1-140; cat work/net2.exit
cd out; grep -n "DIAG\|ELOCTEXT\|760199" *.md summary.json; for f in *.md summary.json runs/sampler_test.txt; do echo "$f $(grep -c ';' $f)"; done | grep -v " 0$"; grep -rn "notes_review.md\|notes_plan.md\|notes_statement.md\|830001\|/DISK" . | cut -c1-120 | head -4; rm -rf __pycache__ src/__pycache__; du -sh .; python3 -I -c "
import json;r=json.load(open('summary.json'));print(r['claim'],'|',r['title']);print(r['open_part']);print(r['notes'][-1])"
````

### TOOL RESULT  2026-12-29T07:12:23

````
95 10
  gain over psi from this run alone, bounded state: -0.000490 +- 0.000052. Published E(psi) plus gain: -0.760605 +- 0.000053, E + 3 sigma -0
  gain over psi from this run alone, linear state a = -0.04: -0.000737 +- 0.000180. Published E(psi) plus gain: -0.760852 +- 0.000180, E + 3
  paired difference, bounded state minus linear state a = -0.04: 0.000247 +- 0.000160
CLAIM 6: PASS  linear state a = -0.04, the state of #9755 up to the activation: -0.760532 +- 0.000276 here, -0.7607196 +- 0.0001250 there, d
cat: work/net2.exit: No such file or directory
grep: ./__pycache__/verify.cpython-312.pyc: binary file matches
grep: ./src/__pycache__/ref_amp.cpython-312.pyc: binary file matches
./data/eloc_double.txt:3994:7416 0 104 105 -1 749.078300011
2.3M	.
partial result | H10: one-step state on 16x16, E/N + 3 sigma = -0.760444 with the published mean energy as input
Open in block H10 after this result: an energy with E + 3 sigma below -0.7603 from one new run without the published mean energy, and a 3 sigma confirmation of the state of #9755 itself. Some zero-mean controls of the run deviate more than expected and their origin is unresolved. The rest of the collection PC-4354 is not addressed.
Open: an energy below the target from one new run without the published mean energy, a 3 sigma confirmation of the state of #9755, the origin of the deviation in the zero-mean controls, and a clearly better state.
````

### TOOL CALL Bash  2026-12-29T07:12:30

````
command:
cd /WORK/PC-8300011; sed -i 's/In relative size this is 0.4 percent or less, against/In relative size this is 0.4 +- 0.4 percent or less, against/' out/README.md; cat >> notes.md <<'E'
- 07:07-07:15 revision finished: diag2 z 0.72 1.87 2.13 -> criterion (2 sigma) NOT met, reported as unresolved. Fake-psi sampler test clean (work/fake, out/src/sampler_test). work/pool.py = pooled controls. Verdict stays [setup value], partial result.
E
timeout 112 sh -c 'until [ -s work/net2.exit ]; do sleep 2; done'; cat work/net2.exit; tail -3 out/runs/check_with_network.txt | cut -c1-150; sed -n 1,16p out/README.md | cut -c1-260; ls out out/src
````

### TOOL RESULT  2026-12-29T07:14:22

````
cat: work/net2.exit: No such file or directory
  gain over psi from this run alone, linear state a = -0.04: -0.000737 +- 0.000180. Published E(psi) plus gain: -0.760852 +- 0.000180, E + 3 sigma -0.
  paired difference, bounded state minus linear state a = -0.04: 0.000247 +- 0.000160
CLAIM 6: PASS  linear state a = -0.04, the state of #9755 up to the activation: -0.760532 +- 0.000276 here, -0.7607196 +- 0.0001250 there, difference 
# One-step corrected state on the periodic 16x16 Hubbard lattice: a new sampling run with the published mean energy as input

PC-4354, block H10. Partial result. t = 1, t' = 0, U = 8, 112 up and 112 down electrons, N = 256.

**Result.** With the published mean energy of the base state psi as input, the fixed wave function phi(x) = (1 - 0.03 f(e(x))) psi(x) has E/N = -0.760602 +- 0.000053, so E + 3 sigma = -0.760444, below the target -0.7603. Here psi is the published network `proj

**What this run measures by itself.** It measures the gain of phi over psi: -0.000490 +- 0.000052 per site. Adding it to the published E(psi) gives the same level without any fitted coefficient (-0.760605 +- 0.000053). Without the published energy the same sam

**Limits of the word independent.** The evaluator, the Markov moves and the random numbers are our own. The chains start from the last configurations of the authors of psi and move by 3 and 4 own sweeps before the two measurements (about 93 accepted hops in th

## Claims

1. The energy identity, the zero-mean controls and the bound on the second moment hold (Lemmas 1 to 3 in `proof.md`). The bound is uniform in psi, but it is very large on this lattice and gives no certified error bar. The checker tests the first two in exact a
2. The published series of psi gives the outside inputs. The public chains are its last sweep, which has a variance per site of 0.0116. The mean over the 64 sweeps is 0.0129.
3. The new run is consistent: 1266 chains, two measurements each, own Metropolis moves before each measurement. The stored data pass the count and weight tests. Three zero-mean controls stay within the limit of 4 sigma. Others are larger and are discussed belo
4. Primary result, with the published mean energy as input: E + 3 sigma = -0.760444.
out:
README.md
check_output.txt
data
log.md
proof.md
protocol.md
summary.json
runs
sources.md
src
verify.py

out/src:
ev.hpp
full_eloc.py
hast.py
prep.py
ref_amp.py
run.cpp
sampler_test
````

### TOOL CALL Bash  2026-12-29T07:14:26

````
command:
cd /WORK/PC-8300011; timeout 110 sh -c 'until [ -s work/net2.exit ]; do sleep 1; done'; cat work/net2.exit; tail -3 out/runs/check_with_network.txt | cut -c1-150; ps aux | grep "verify.py /lvm" | grep -v grep | awk '{print $2,$3,$10}' | head -3
````

### TOOL RESULT  2026-12-29T07:14:26

````
exit 0
  6 of the 7780 stored double precision amplitudes re-evaluated, largest deviation 4.0e-10 (limit 1e-7)
AMPLITUDES: PASS  file hash matches, largest deviation 3.9e-05 (limit 1e-3)
RESULT: ALL CLAIMS PASS
````

### TOOL CALL Bash  2026-12-29T07:14:30

````
command:
cd /WORK/PC-8300011/out; rm -rf __pycache__ src/__pycache__; echo "- $(date -u '+%F %H:%M'): final checker runs. Without the network file: all claims pass (\`check_output.txt\`). With it: all claims pass and 18 amplitudes agree (\`runs/check_with_network.txt\`). Public issue search repeated at 07:07: no newer result on this block." >> log.md
python3 -I verify.py | diff - check_output.txt && echo same; rm -rf __pycache__; python3 -m json.tool summary.json > /dev/null && echo json ok; rm -f ../job.pid; ls ..| grep -E "wait|job"
````

### TOOL RESULT  2026-12-29T07:14:34

````
same
json ok
````

## ASSISTANT  2026-12-29T07:14:42

All nine review points are handled, and the checker passes with and without the network file. One new finding is unfavourable: **a sampling check I added missed the limit I had set for it in advance**, and the deliverables say so.

**The open point**
- **What failed:** quantities that should average to zero deviated by up to 2.9σ in the main run. In the second repeat they came out at 0.72, 1.87 and 2.13σ, against a limit of 2σ. By my own rule that counts as unresolved, and all runs combined give up to 3.3σ.
- **Looking for a bug:** I found none. The same sampling code run on an artificial wave function, with 196,608 samples, shows no deviation, while a deliberate 5% error in it is detected at 3σ. Chance is the most plausible explanation, but it isn't proven.
- **Effect on the energy:** about 3e-6 per site when I correct for one such control, against a margin of 1.4e-4.

**What changed after the review**
- **Claim:** now "partial result". The title and first sentence say the published mean energy is an input: E/N = −0.760602 ± 0.000053, so E + 3σ = −0.760444.
- **Without that input:** the bound is −0.760202, which misses the −0.7603 target and is weaker than #9755's own-sample bound.
- **Against #9755:** the README says my state isn't shown to be lower than theirs, and that their state isn't confirmed at 3σ here.
- **Second estimator:** out of the headline and described as thin.
- **Local energies:** twelve were recomputed in full in double precision, and all agree with the stored values within 0.0133 in total energy.
- **Literature and wording:** the blurred-sampling paper is cited, and Lemma 3 is no longer presented as guaranteeing the error bar.

**Where I differ from the reviewer:** the 4σ limit in claim 3 was in the checker before the main run, not added after seeing the data. It was never written into the protocol, so the README says readers have only my word for it.

I'm keeping the candidate verdict because the headline doesn't depend on the unresolved check, but whoever releases this should know about it.

Done.

## USER  2026-12-29T07:24:35

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-29T07:24:38

````
command:
cd /WORK/PC-8300011; date -u; ls -la notes_review.md; md5sum notes_review.md; wc notes_review.md; head -c 15000 notes_review.md; python3 -I /TOOLS/list_issues.py PC-4354 | grep -i "H10\|issue(s)" | cut -c1-120
````

### TOOL RESULT  2026-12-29T07:24:40

````
Tue Dec 29 07:24:38 UTC 2026
-rw-rw-r-- 1 user user 12035 Dec 29 07:24 notes_review.md
63d834f9abf37bffb53be662904e1059  notes_review.md
   69  1972 12035 notes_review.md
[setup line removed]
Closest earlier result: Issue #9755 (xiaohuang-6, accepted): linear Lanczos step a = -0.04 on proj16x16-t0-nv4, E/N = -0.7607196(1250), E + 3 sigma = -0.7603447 from its own samples. Base state: arXiv:2611.26604, E/N = -0.760115(11).
[setup line removed]

# Review report, PC-4354 block H10 (session of 2026-12-29, 07:14 to 07:24 UTC)

## Does it settle the whole question?

| Part of the question (input/problem.json) | Status | Claim that bears on it |
|---|---|---|
| "A fixed wave function on the periodic 16x16 lattice with E + 3 sigma below -0.7603" (target already marked done by #9755) | settled again, but only with an outside input | Claim 4: phi = (1 - 0.03 f(e)) psi, E/N = -0.760602 +- 0.000053, E + 3 sigma = -0.760444, with the published mean energy of psi as control. Without that input the same samples give -0.760713 +- 0.000171, E + 3 sigma = -0.760202, which misses. |
| "confirmed by an independent sampling run" (target marked open) | partly settled | New evaluator, own Metropolis moves, own random numbers, chains 6926..8191 that the certified part of #9755 did not use. But the chains start from the authors' last configurations (about 93 accepted hops later), the level rests on the authors' mean energy, and the state differs from that of #9755 (bounded factor, a = -0.03, tanh activation). For the state of #9755 the pre-registered estimator gives -0.760532 +- 0.000276 (E + 3 sigma = -0.759705). Consistent (0.62 sigma) but no 3 sigma confirmation. |
| "nocount: extrapolated or projected energies, lowest of many runs" | respected | One pre-registered run (passes A and B), protocol hash in log.md matches protocol.md (4f39cb23..., I recomputed it). Diagnostic runs are on other chains and do not enter the energy. |

No word of the model was narrowed: t = 1, t' = 0, U = 8, 112 + 112 electrons, periodic 16x16, same as #9755 and arXiv:2611.26604. The added hypothesis is the published E(psi), and it stands in the title, the first sentence and summary.json. "Partial result" is the right claim type.

## What I checked, with my own numbers

1. **Checker.** `python3 -I verify.py` in `ref/run/`: exit 0, all six claims pass, output identical to `check_output.txt` (diff empty), 4.5 s. With the public network file (sha256 b3f30b14..., a copy fetched by another session, read as data with allow_pickle=False): AMPLITUDES PASS, 18 amplitudes within 3.9e-5, 6 double precision amplitudes within 4.0e-10, all claims pass (`runs/verify_net.log`).
2. **Independent recomputation** (`ref/recomp.py`, written from the formulas in proof.md, reads only the X and N lines and the series csv):
   - published series: E/N = -0.7601152, var/N = 0.012872, last sweep 0.011572, block error 1.07e-5. The csv equals `series.npz` of the public repository exactly (max difference 0).
   - primary: -0.760602, run error 0.000051 (jackknife 0.000051), outside 1.09e-5, total 0.000053, E + 3 sigma = -0.760445 (submission -0.760444, last-digit rounding).
   - b1 = 1 (published energy plus gain): -0.760605, E + 3 sigma = -0.760448. Gain -0.000490 +- 0.000051.
   - second estimator: -0.760534 +- 0.000035, E + 3 sigma = -0.760429.
   - raw: -0.760713 +- 0.000170, E + 3 sigma = -0.760202.
   - passes alone: A -0.760613(74), B -0.760592(72). Negative control a = +0.03: -0.759313.
   - bootstrap 99.865 percent quantile -0.760454.
   - linear a = -0.04: raw -0.760961 +- 0.000199, b1 = 1 form -0.760853 +- 0.000179.
3. **Tail.** Chain values of the primary estimator have skew -7.2, lowest chain at -15.5 standard deviations (chain 7254, e = 26.78). The tail is on t
[... 8337 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T07:24:55

````
command:
cd /WORK/PC-8300011; python3 -I - <<'E'
import hashlib,re
s=open('out/src/run.cpp').read();i=s.index('static int Kf(double e){\n#ifdef K1');t=s.replace('static int Kf(double e){\n#ifdef K1\n return 1; // diagnostic run only\n#endif\n e=fabs(e);','static int Kf(double e){e=fabs(e);')
print(hashlib.sha256(t.encode()).hexdigest());open('work/run_passAB.cpp','w').write(t)
E
grep -o 'run.cpp. [0-9a-f]\{64\}' out/log.md; sha256sum out/src/ev.hpp; grep -o 'ev.hpp. [0-9a-f]\{64\}' out/log.md
python3 -I /TOOLS/read_paper.py cond-mat/9911396 | cut -c1-900 | head -14; python3 -I /TOOLS/read_paper.py cond-mat/9911396 --grep "vanish,zero average,trial function,\\tilde{O}" | cut -c1-350 | head -12
grep -n "|A|^-4\|E^-4\|falls like\|-4" out/*.md | cut -c1-200; grep -n "raw\|Three numbers\|^6\." out/README.md | cut -c1-200
````

### TOOL RESULT  2026-12-29T07:24:55

````
dfb3883e8437078d58a26bf0a3c3c7d78f5969d3b481660044628beb96cf19cf
run.cpp` dfb3883e8437078d58a26bf0a3c3c7d78f5969d3b481660044628beb96cf19cf
d1e3eb6c414865d0b4bebf3a0d622ccc7be4f05810a8268d8c898508e25d3b07  out/src/ev.hpp
ev.hpp` d1e3eb6c414865d0b4bebf3a0d622ccc7be4f05810a8268d8c898508e25d3b07
cache file: /PAPERS/cond_mat_9911396.txt (566 lines)
# Zero-variance principle for Monte Carlo algorithms

arXiv:cond-mat/9911396 (fetched 2026-12-29)

## Abstract

We present a general approach to greatly increase at little cost the efficiency of Monte Carlo algorithms. To each observable to be computed we associate a renormalized observable (improved estimator) having the same average but a different variance. By writing down the zero-variance condition a fundamental equation determining the optimal choice for the renormalized observable is derived (zero-variance principle for each observable separately). We show, with several examples including classical and quantum Monte Carlo calculations, that the method can be very powerful.

Full text source: arxiv html

section headings:
   11: # Zero-variance principle for Monte Carlo algorithms
  332: ## References
out/README.md:3:PC-4354, block H10. Partial result. t = 1, t' = 0, U = 8, 112 up and 112 down electrons, N = 256.
out/README.md:43:The effect on the result is small in any case. Adding the control for f_8(e) to the primary estimator by regression moves the energy by about 3e-6 per site, against a margin of 1.4e-4
out/proof.md:48:**What this does not say.** The bound is weak in size. Near a zero of psi both e and Z grow like 1/|psi|, so the density of A falls like |A|^-4, as for a plain local energy (Trail, arX
out/proof.md:87:**Dependence on the published mean energy.** The primary estimator is, up to the factor 1.0263, the published energy of psi plus the measured gain. Its error of 1.07e-5 is included. Th
out/protocol.md:3:Block H10 of PC-4354. Periodic 16x16 lattice, t=1, t'=0, U=8, 112+112 electrons, N=256.
out/sources.md:7:- Trail, Heavy-tailed random error in quantum Monte Carlo, https://arxiv.org/abs/0909.5505. Abstract and the tail formulas of the local energy. Used: density of the local energy falls
18:6. The linear state of #9755 (a = -0.04), computed from the new samples, is -0.760532 +- 0.000276. It agrees with -0.7607196 +- 0.0001250 within 0.7 sigma. This check is coarse. Alone it does not r
26:Lemma 2 gives quantities with exact mean zero. Three of them, with a limit of 4 sigma, were in the checker when it was tested on used chains before the run. They and their limit were not written in
37:- **Sampling code.** The controls have mean zero for every wave function. We ran the same program with a cheap artificial wave function in place of the network (`src/sampler_test/`, results in `run
68:Files: `runs/passA.txt`, `runs/passB.txt` (main run), `runs/diag.txt` and `runs/diag2.txt` (diagnostic runs), `data/` (published series, activation test, 7780 double precision amplitudes for 12 loc
````

### TOOL CALL Bash  2026-12-29T07:25:07

````
command:
cd /WORK/PC-8300011; sed -n 60,150p /PAPERS/cond_mat_9911396.txt | grep -v '^$' | cut -c1-420 | head -40
cp work/run_passAB.cpp out/src/run_passAB.cpp
python3 -I - <<'E'
p='out/verify.py';s=open(p).read()
def rep(x,y):
    global s
    assert s.count(x)==1,(s.count(x),x);s=s.replace(x,y)
rep("    claim(4,up(bnd)","""    w1=r[0]+3*(r[1]+x1/N);print('  primary with the run error and the outside error added linearly (worst case of any correlation between them): E + 3 sigma = %.6f'%up(w1))
    def sym(D,F,a): # neighbour term in the symmetric form -(1/2) Z sign(w) (f(x)-f(y))^2 + f(x)^2 e(x), same mean under psi^2
        o=[]
        for c in sorted(D):
            _,e,V,Z=D[c]['X'][:4];n=np.array(D[c]['n']);f=float(F(e));o.append((e+2*a*f*e+a*a*(f*f*e-.5*Z*np.mean(np.sign(n[:,3])*(f-F(n[:,4]))**2)),(1+a*f)**2,e))
        return np.array(o)
    y=estimate([sym(p,soft(8),-.03) for p in P],1.0263,0,m1,m2,x1);print('  primary with the symmetric form of the neighbour term (computed after the run): %.6f +- %.6f, E + 3 sigma = %.6f'%(y[0],up(y[2]),up(y[0]+3*y[2])))
    if full:print('  drift with own sweeps: '+', '.join('%s %d: log|psi| %.2f +- %.2f, E(psi)/N %.6f +- %.6f'%(nm,sw,h[:,0].mean(),h[:,0].std()/n**.5,(h[:,1].mean()+ER)/N,h[:,1].std()/n**.5/N) for nm,sw,h in [(nm,sw,np.array([d['X'][:2] for d in D_.values()])) for nm,sw,D_ in (('diag',1,read(os.path.join(HERE,'runs','diag.txt'))),('diag2',3,read(os.path.join(HERE,'runs','diag2.txt'))),('pass A',3,P[0]),('pass B',4,P[1]))]))
    claim(4,up(bnd)""")
rep("%.6f +- %.6f there, difference","%.6f +- %.6f there, difference") if 0 else None
rep("hashlib.sha256(open(path","hashlib.sha256(open(path")
rep("    check1()\n","    check1()\n    hs=hashlib.sha256(open(os.path.join(HERE,'src','run_passAB.cpp'),'rb').read()).hexdigest();print('  sha256 of src/run_passAB.cpp, the program of passes A and B: %s, %s in log.md'%(hs[:16],'found' if hs in open(os.path.join(HERE,'log.md')).read() else 'NOT FOUND'))\n")
open(p,'w').write(s)
E
cd out; python3 -I verify.py > check_output.txt; echo exit $?; grep -E "run_passAB|linearly|symmetric|drift|same state|CLAIM 4" check_output.txt | cut -c1-420
````

### TOOL RESULT  2026-12-29T07:25:11

````
where $\delta O$ is the statistical error associated with the finite statistics.
For a large enough number $N$ of Monte Carlo steps,
standard statistical arguments lead to the following expression of the error
$\delta O=K\frac{\sigma(O)}{\sqrt{N}}$
(3)
where $K$ is some positive constant proportional to
the amount of correlation between configurations and $\sigma(O)$ a measure of
the fluctuations of the observable
$\sigma(O)\equiv\sqrt{<O^{2}>-{<O>}^{2}}.$
(4)
In this Letter it is shown that by introducing a suitably renormalized observable
${\tilde{O}}(x)$ the statistical error can
be drastically reduced and even suppressed, thus defining a zero-variance principle
for the Monte Carlo calculation of observables.
To realize this, a trial operator $H$ and a trial function
$\psi(x)$ are introduced (a trial matrix and a trial vector in the discrete case).
The operator $H$ is supposed to be Hermitian (in all practical applications, real symmetric)
and is chosen such that
$\int dyH(x,y)\sqrt{\pi(y)}=0.$
(5)
On the other hand, the trial function $\psi(x)$ is a rather arbitrary function
which is simply supposed to be integrable. Now, the renormalized observable
${\tilde{O}}(x)$ associated with the observable $O(x)$ is defined as follows
${\tilde{O}}(x)=O(x)+\frac{\int dyH(x,y)\psi(y)}{\sqrt{\pi(x)}}.$
(6)
As a direct consequence of Eq. ( 1 ) and of the very
definition of the Hermitian operator $H$, Eq. ( 5 ), we have the important property
$<{\tilde{O}}>=<O>.$
(7)
In other words, both quantities $O(x)$ and ${\tilde{O}}(x)$ can be used as estimators
of the desired average.
However, the statistical errors, which are controlled by $\sigma(O)$ and $\sigma({\tilde{O}})$,
can be very different. The optimal choice for $(H,\psi)$ is obtained by imposing
the renormalized function to be constant and equal to the exact average.
This leads to the following fundamental equation
$\int dyH(x,y)\psi(y)=-[O(x)-<O>]\sqrt{\pi(x)}\Leftrightarrow\sigma({\tilde{O}})=0$
(8)
At this point it should be emphasized that the idea of using renormalized estimators
for reducing the variance is not new. A number of applications have been performed using
various “improved” estimators having a lower variance (See, e.g., [ 2 ] , [ 3 ] ).
exit 0
CLAIM 1: PASS  L1 and L2 hold exactly (rational arithmetic) on a 225-state cluster for 5 random psi and f, a non-symmetric matrix breaks both (negative control), the L3 bound holds numerically as one amplitude goes to 0. The general statements rest on proof.md
  sha256 of src/run_passAB.cpp, the program of passes A and B: dfb3883e8437078d, found in log.md
  primary with the run error and the outside error added linearly (worst case of any correlation between them): E + 3 sigma = -0.760415
  primary with the symmetric form of the neighbour term (computed after the run): -0.760626 +- 0.000063, E + 3 sigma = -0.760438
  drift with own sweeps: diag 1: log|psi| 741.33 +- 0.22, E(psi)/N -0.760011 +- 0.000190, diag2 3: log|psi| 741.47 +- 0.21, E(psi)/N -0.760176 +- 0.000193, pass A 3: log|psi| 741.23 +- 0.23, E(psi)/N -0.760214 +- 0.000232, pass B 4: log|psi| 741.32 +- 0.22, E(psi)/N -0.760234 +- 0.000205
CLAIM 4: PASS  PRIMARY, with the published mean energy of psi as input: E/N = -0.760602 +- 0.000053 (run 0.000052), E + 3 sigma = -0.760444, target -0.7603 (bound of #9755 from its own samples alone: -0.7603447). Negative control a = +0.03: -0.759126, not below
  same state, no outside input: -0.760713 +- 0.000171, E + 3 sigma -0.760202
````

### TOOL CALL Bash  2026-12-29T07:25:58

````
command:
cd /WORK/PC-8300011/out; W=/WORK/_blocks_r2_16/dl/tar1/data/weights/proj16x16-t0-nv4.eqx
OPENBLAS_NUM_THREADS=8 OMP_NUM_THREADS=8 setsid nohup python3 -I verify.py $W > runs/check_with_network.txt 2>&1 &
cd /WORK/PC-8300011/out
grep -v '^$' ../notes_review.md | cut -c1-900 | sed -n 8,60p; echo =====; wc README.md proof.md sources.md log.md; cat README.md; echo ====; sed -n 28,95p proof.md; echo ===; sed -n 7p sources.md; tail -3 log.md; echo; cat ../work/mkres.py
````

### TOOL RESULT  2026-12-29T07:25:58

````
<persisted-output>
Output too large (34.9KB). Full output saved to: [agent-state path redacted]

Preview (first 2KB):
| Part of the question (input/problem.json) | Status | Claim that bears on it |
|---|---|---|
| "A fixed wave function on the periodic 16x16 lattice with E + 3 sigma below -0.7603" (target already marked done by #9755) | settled again, but only with an outside input | Claim 4: phi = (1 - 0.03 f(e)) psi, E/N = -0.760602 +- 0.000053, E + 3 sigma = -0.760444, with the published mean energy of psi as control. Without that input the same samples give -0.760713 +- 0.000171, E + 3 sigma = -0.760202, which misses. |
| "confirmed by an independent sampling run" (target marked open) | partly settled | New evaluator, own Metropolis moves, own random numbers, chains 6926..8191 that the certified part of #9755 did not use. But the chains start from the authors' last configurations (about 93 accepted hops later), the level rests on the authors' mean energy, and the state differs from that of #9755 (bounded factor, a = -0.03, tanh activation). For the state of #9755 the pre-registered estimator gives -0.760532 +- 0.000276 (E + 3 sigma = -0.759705). Consistent (0.62 sigma) but no 3 sigma confirmation. |
| "nocount: extrapolated or projected energies, lowest of many runs" | respected | One pre-registered run (passes A and B), protocol hash in log.md matches protocol.md (4f39cb23..., I recomputed it). Diagnostic runs are on other chains and do not enter the energy. |
No word of the model was narrowed: t = 1, t' = 0, U = 8, 112 + 112 electrons, periodic 16x16, same as #9755 and arXiv:2611.26604. The added hypothesis is the published E(psi), and it stands in the title, the first sentence and summary.json. "Partial result" is the right claim type.
## What I checked, with my own numbers
...
</persisted-output>
````

### TOOL CALL Bash  2026-12-29T07:26:00

````
command:
cd /WORK/PC-8300011/out; cat README.md
````

### TOOL RESULT  2026-12-29T07:26:00

````
# One-step corrected state on the periodic 16x16 Hubbard lattice: a new sampling run with the published mean energy as input

PC-4354, block H10. Partial result. t = 1, t' = 0, U = 8, 112 up and 112 down electrons, N = 256.

**Result.** With the published mean energy of the base state psi as input, the fixed wave function phi(x) = (1 - 0.03 f(e(x))) psi(x) has E/N = -0.760602 +- 0.000053, so E + 3 sigma = -0.760444, below the target -0.7603. Here psi is the published network `proj16x16-t0-nv4` (arXiv:2611.26604) with E(psi)/N = -0.7601152(107), e(x) is its local energy minus Eref = -0.760115 N, and f(e) = e/sqrt(1+(e/8)^2).

**What this run measures by itself.** It measures the gain of phi over psi: -0.000490 +- 0.000052 per site. Adding it to the published E(psi) gives the same level without any fitted coefficient (-0.760605 +- 0.000053). Without the published energy the same samples give -0.760713 +- 0.000171 and E + 3 sigma = -0.760202, which does not reach the target.

**Limits of the word independent.** The evaluator, the Markov moves and the random numbers are our own. The chains start from the last configurations of the authors of psi and move by 3 and 4 own sweeps before the two measurements (about 93 accepted hops in the first pass). The level uses the authors' mean energy. The state is not the one of #9755.

## Claims

1. The energy identity, the zero-mean controls and the bound on the second moment hold (Lemmas 1 to 3 in `proof.md`). The bound is uniform in psi, but it is very large on this lattice and gives no certified error bar. The checker tests the first two in exact arithmetic on a small cluster.
2. The published series of psi gives the outside inputs. The public chains are its last sweep, which has a variance per site of 0.0116. The mean over the 64 sweeps is 0.0129.
3. The new run is consistent: 1266 chains, two measurements each, own Metropolis moves before each measurement. The stored data pass the count and weight tests. Three zero-mean controls stay within the limit of 4 sigma. Others are larger and are discussed below. That discussion is not part of this claim. Twelve local energies, among them the three largest of the second pass, agree with a full double precision evaluation by a second program.
4. Primary result, with the published mean energy as input: E + 3 sigma = -0.760444.
5. Second estimator, which also uses the published second moment: -0.760534 +- 0.000036, E + 3 sigma = -0.760428, below -0.7604. This claim is thin. The margin is 2.8e-5, the tail is on the high side, no variance bound uniform in psi exists, and the first pass alone gives only -0.760335. The two estimators differ by 6.8e-5, because our own second moment lies 1.27 sigma above the published one.
6. The linear state of #9755 (a = -0.04), computed from the new samples, is -0.760532 +- 0.000276. It agrees with -0.7607196 +- 0.0001250 within 0.7 sigma. This check is coarse. Alone it does not reach the target, so the state of #9755 is not confirmed at 3 sigma here.

## Protocol

State, chains, seeds, number of samples, estimators and thresholds were fixed before the run in `protocol.md` (hash in `log.md`). Passes A and B were run in full before any energy was read. The starting points are public chains 6926 to 8191. No energy of these chains had been computed before for this work. For chains 6926 to 7295 amplitudes had been computed in an earlier test of the activation function. The coefficients of the estimators were fitted on the public archive of #9755.

## The zero-mean controls

Lemma 2 gives quantities with exact mean zero. Three of them, with a limit of 4 sigma, were in the checker when it was tested on used chains before the run. They and their limit were not written into `protocol.md`, so a reader has only our word for it. They deviate by 2.54, 0.12 and -0.39 sigma. After the result was known we looked at more functions. For sign(e) and f_1(e) the deviation is 2.86 sigma. It is not caused by outliers. Both passes contribute 
[... 5193 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T07:26:01

````
command:
cd /WORK/PC-8300011/out; sed -n 28,95p proof.md
````

### TOOL RESULT  2026-12-29T07:26:01

````
## 3. Lemma 2 (controls with mean zero)

For every real function F on S, E_p[ sum_y w_xy (F(x) - F(y)) ] = 0.

Proof. For x and y in S, p(x) w_xy = h_xy psi(x) psi(y)/|psi|^2. This is symmetric in x and y, and F(x) - F(y) is antisymmetric. For y outside S the weight w_xy is 0. The double sum is finite, so it vanishes. QED.

With one drawn neighbour the quantity Z(x) sign(w_xy)(F(x) - F(y)) has mean zero over x and y. It is used here as a test of the run, because it fails when the samples do not follow psi^2 or when the weights are wrong. It does not enter the energy. In the run some of these controls deviate by more than expected. The README describes this and the search for a cause.

## 4. Lemma 3 (second moment with a bound that does not depend on psi)

Let |f| <= c and let A be the value with K(x) >= 1 drawn neighbours. Then

E[A^2] <= 3 [ (1 + 2|a|c)^2 E_p[e^2] + a^4 c^4 E_p[(V - Eref)^2] + a^4 c^4 E_p[Z^2] ], and E_p[Z^2] <= (4 * 224)^2, E_p[e^2] <= |h|^2,

where |h| is the operator norm of h.

Proof. |sampled mean of Z sign(w) f(y)| <= Z c. So |A| <= (1 + 2|a|c)|e| + a^2 c^2 |V - Eref| + a^2 c^2 Z. The first bound follows from (u+v+w)^2 <= 3(u^2+v^2+w^2). Let T be the matrix of absolute values of the hopping elements. Then Z(x) = (T|psi|)(x)/|psi(x)| on S, so E_p[Z^2] <= |T |psi||^2/|psi|^2 <= |T|^2. T is symmetric and each row has at most 4 * 224 entries equal to 1, so its norm is at most 4 * 224. Finally E_p[e^2] <= |h psi|^2/|psi|^2 <= |h|^2. QED.

The primary estimator subtracts b1 (e - m1). Its second moment is bounded in the same way. The bound holds however small psi is at some configuration.

**What this does not say.** The bound is weak in size. Near a zero of psi both e and Z grow like 1/|psi|, so the density of A falls like |A|^-4, as for a plain local energy (Trail, arXiv:0909.5505). The variance is bounded, higher moments are not. The bound contains |h|^2, which is at least 1.1e6 here (a configuration with 112 double occupancies has the diagonal element 896 + 194.6), against a measured second moment of about 4. On a finite configuration space every estimator has a finite variance, so the content of the lemma is only the uniformity in psi. It is not a certified error bar. The error bar here is of the same kind as that of an ordinary variational Monte Carlo energy. For the linear state f = e the second moment contains E_p[e^4], which has no bound independent of psi. It grows like 1/psi(x0)^2 when one amplitude psi(x0) goes to 0. The checker shows this on a small cluster.

## 5. Estimators

Primary: E1 = Eref + mean(A - b1 (e - m1))/mean(B). Second: E2 also subtracts b2 (e^2 - m2). Here m1 = E_p[e] and m2 = E_p[e^2] are taken from the published measurement of psi (64 sweeps of 8192 chains). For fixed b1 and b2 and exact m1 and m2 both have the limit E(phi), because the subtracted terms have mean zero. The errors of m1 and m2 are added (Section 6). The number e^2 has no variance bound that is independent of psi, so Lemma 3 covers the primary estimator only.

The level of the energy therefore rests on the published mean energy of psi. What this run determines by itself is the gain E(phi) - E(psi). The value without any outside input is reported next to it.

## 6. Protocol and errors

`protocol.md` was fixed before the run. Its hash is in `log.md`. The chains start from the public configurations 6926 to 8191. Before each measurement they are moved by our own Metropolis steps. The proposal picks one of 224 electrons and one of 4 directions, both uniformly. The reverse move has the same probability, so the acceptance min(1, psi(x')^2/psi(x)^2) leaves psi^2 invariant.

The two measurements of one chain are averaged first. The standard error is that of the linearised ratio over the 1266 chains. The outside error is the standard error of the fixed combination b1 e + b2 e^2 over 16 blocks of 4 published sweeps, which includes the correlation of m1 and m2. Both are added in quadrature.

## 7. Relation to #9755

Issue #97
[... 5378 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T07:26:01

````
command:
cd /WORK/PC-8300011/out; sed -n 7p sources.md; tail -3 log.md; echo; cat ../work/mkres.py; grep -n "^## \|^|\|^[0-9]" ../notes_review.md | tail -14 | cut -c1-700
````

### TOOL RESULT  2026-12-29T07:26:02

````
- Trail, Heavy-tailed random error in quantum Monte Carlo, https://arxiv.org/abs/0909.5505. Abstract and the tail formulas of the local energy. Used: density of the local energy falls like E^-4.
- 2026-12-29 07:12: the 12 local energies agree with their double precision values within 0.0133 in total energy. Checker extended by the gain, the paired comparison, the local energies and the outcome of both diagnostic criteria. The outcome of the second one is printed as unresolved and is not part of claim 3.
- 2026-12-29 07:12: texts revised after the review. The claim type is now partial result, the outside input stands in the title and in the first sentence, and the second estimator is no longer in the headline.
- 2026-12-29 07:14: final checker runs. Without the network file: all claims pass (`check_output.txt`). With it: all claims pass and 18 amplitudes agree (`runs/check_with_network.txt`). Public issue search repeated at 07:07: no newer result on this block.

import json,sys
r=dict([setup field],claim="partial result",
title='H10: one-step state on 16x16, E/N + 3 sigma = -0.760444 with the published mean energy as input',
open_part='Open in block H10 after this result: an energy with E + 3 sigma below -0.7603 from one new run without the published mean energy, and a 3 sigma confirmation of the state of #9755 itself. Some zero-mean controls of the run deviate more than expected and their origin is unresolved. The rest of the collection PC-4354 is not addressed.',
builds_on="#9755",
result="With the published mean energy of the base state $\\psi$ as input, a new sampling run on the periodic 16x16 Hubbard lattice (t = 1, t' = 0, U = 8, 112 + 112 electrons) gives E/N = -0.760602 +- 0.000053 for the fixed state $\\phi(x) = (1 - 0.03 f(e(x))) \\psi(x)$, so E + 3 sigma = -0.760444, below the target -0.7603. Here $\\psi$ is the network proj16x16-t0-nv4 of arXiv:2611.26604 with published energy -0.7601152(107), e(x) is its local energy minus -0.760115 N, and $f(e) = e/\\sqrt{1+(e/8)^2}$. What the run measures by itself is the gain of $\\phi$ over $\\psi$, -0.000490 +- 0.000052 per site. Without the published energy the same samples give -0.760713 +- 0.000171 and E + 3 sigma = -0.760202, which does not reach the target and is weaker than the own-sample value -0.7603447 of #9755. The run has 1266 chains, two measurements per chain, own Metropolis moves and a separately written evaluator. The chains start from public configurations of the authors of $\\psi$. State, estimators and thresholds were fixed before the run. The linear state of #9755, computed from the same samples, is -0.760532 +- 0.000276, compatible with its published value but too coarse to confirm it at 3 sigma.",
checker_note='verify.py recomputes every number from the stored configurations, local energies and drawn neighbours, rebuilds 12 full local energies from stored double precision amplitudes and includes negative controls. With the public network file as argument it also re-evaluates 18 amplitudes with a second, double precision program.',
sources=[l[2:].strip() for l in open('out/sources.md') if l.startswith('- ')],
software="Python 3.12.9, numpy 2.3.4, gcc 11.4.0",
notes=["Method: energy identity for a bounded one-step correction, sampled neighbours, published mean energy of the base state as control.",
"Hypotheses: standard errors with the normal approximation, and the published mean energy belongs to the same function up to single precision differences. A first-order estimate of that effect is 6.3e-7 per site if the authors' amplitudes are as accurate as ours. Their program was not run.",
"The second moment of the primary energy estimator has a bound that does not depend on how small psi is. It is very large and not a certified error bar. A second estimator that also uses the published second moment gives E + 3 sigma = -0.760428, but its margin to -0.7604 is thin and the first pass alone does not reach it.",
"After the run some zero-mean controls d
[... 5868 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T07:26:13

````
command:
cd /WORK/PC-8300011/out; grep -n "b2\|r2\|def estimate" verify.py | cut -c1-330; grep -n "linearly" verify.py | cut -c1-80; tail -4 runs/check_with_network.txt | cut -c1-200
````

### TOOL RESULT  2026-12-29T07:26:13

````
57:def ext(E,Q2,b1,b2,bl=4):x=(b1*E+b2*Q2).reshape(-1,bl).mean(1);return x.std(ddof=1)/math.sqrt(len(x))
101:def bootstrap(T,b1,b2,m1,m2,x,B=20000):
102:    nu=np.mean([t[:,0]-b1*(t[:,2]-m1)-b2*(t[:,2]**2-m2) for t in T],0);b=np.mean([t[:,1] for t in T],0);g=np.random.default_rng(0);r=[]
105:def estimate(T,b1,b2,m1,m2,x): # T: list of passes. The measurements of one chain are averaged first.
106:    nu=np.mean([t[:,0]-b1*(t[:,2]-m1)-b2*(t[:,2]**2-m2) for t in T],0);B=np.mean([t[:,1] for t in T],0);r=nu.mean()/B.mean();s=(nu-r*B).std(ddof=1)/B.mean()/math.sqrt(len(nu));return (r+ER)/N,s/N,math.hypot(s,x)/N
145:    x2=ext(E,Q2,1.0064,-.02667);s=estimate(T,1.0064,-.02667,m1,m2,x2);b2=s[0]+3*s[2]
146:    claim(5,up(b2)<-.7604,'SECOND, with the published mean and second moment as input: E/N = %.6f +- %.6f (run %.6f), E + 3 sigma = %.6f, target -0.7604'%(s[0],up(s[2]),up(s[1]),up(b2)))
166:    h=hashlib.sha256(open(path,'rb').read()).hexdigest();ok=h=='b3f30b14f474b9ef3f20b30ab2d3e43631c8b3744048ea3ccb01de1980e2a73c';A=R.load(path);big=0
136:    w1=r[0]+3*(r[1]+x1/N);print('  primary with the run error and the outsid
  gain over psi from this run alone, bounded state: -0.000490 +- 0.000052. Published E(psi) plus gain: -0.760605 +- 0.000053, E + 3 sigma -0.760447
  gain over psi from this run alone, linear state a = -0.04: -0.000737 +- 0.000180. Published E(psi) plus gain: -0.760852 +- 0.000180, E + 3 sigma -0.760312
  paired difference, bounded state minus linear state a = -0.04: 0.000247 +- 0.000160
CLAIM 6: PASS  linear state a = -0.04, the state of #9755 up to the activation: -0.760532 +- 0.000276 here, -0.7607196 +- 0.0001250 there, difference 0.62 sigma (limit 3)
````

### TOOL CALL Bash  2026-12-29T07:26:19

````
command:
cd /WORK/PC-8300011/out; python3 -I - <<'E'
p='verify.py';L=open(p).read().split('\n')
i=[k for k,l in enumerate(L) if l.startswith('    w1=r[0]+3*')][0]; del L[i]
j=[k for k,l in enumerate(L) if l.startswith('    claim(5,up(b2)')][0]
L[j+1:j+1]="""    # The outside samples include the start configurations of the run, so the two errors can be correlated. The estimate allows k = 3 correlated published sweeps per chain.
    for nm,q,xx,c1,c2 in (('primary',r,x1,1.0263,0),('second',s,x2,1.0064,-.02667)):
        ee=np.concatenate([t[:,2] for t in T]);o=(c1*ee+c2*ee**2).std();sr=q[1]*N*math.sqrt(len(T[0]));cv=2*3*sr*o/(64*8192)
        print('  correlation of the run with the outside input, %s: 2 cov at most %.1f percent of the variance for k = 3 (sd per chain %.2f, sd of the outside variable %.2f), E + 3 sigma then %.6f. Any correlation (errors added linearly): %.6f'%(nm,100*cv/(q[2]*N)**2,sr,o,up(q[0]+3*math.sqrt(q[2]**2+cv/N**2)),up(q[0]+3*(q[1]+xx/N))))""".split('\n')
open(p,'w').write('\n'.join(L))
E
python3 -I verify.py > check_output.txt; echo $?; grep -E "correlation of" check_output.txt; grep -c "PASS" check_output.txt; tail -2 runs/check_with_network.txt | cut -c1-200
````

### TOOL RESULT  2026-12-29T07:26:24

````
0
  own mean energy without outside input -0.760224 +- 0.000161, var/N 0.01552, correlation of the two passes 0.09, acceptance of allowed hops 0.187 and 0.187
  correlation of the run with the outside input, primary: 2 cov at most 6.1 percent of the variance for k = 3 (sd per chain 0.47, sd of the outside variable 2.05), E + 3 sigma then -0.760440. Any correlation (errors added linearly): -0.760415
  correlation of the run with the outside input, second: 2 cov at most 9.2 percent of the variance for k = 3 (sd per chain 0.29, sd of the outside variable 2.20), E + 3 sigma then -0.760424. Any correlation (errors added linearly): -0.760395
7
  paired difference, bounded state minus linear state a = -0.04: 0.000247 +- 0.000160
CLAIM 6: PASS  linear state a = -0.04, the state of #9755 up to the activation: -0.760532 +- 0.000276 here, -0.7607196 +- 0.0001250 there, difference 0.62 sigma (limit 3)
````

### TOOL CALL Bash  2026-12-29T07:26:52

````
command:
cd /WORK/PC-8300011; cat > work/edit3.py <<'E'
def ed(p,R):
    s=open(p).read()
    for x,y in R:
        assert s.count(x)==1,(p,s.count(x),x[:60]); s=s.replace(x,y)
    open(p,'w').write(s)
ed('out/README.md',[
("The two estimators differ by 6.8e-5, because","If the run and the published numbers were fully correlated, the bound would be -0.760395 and would miss -0.7604. The two estimators differ by 6.8e-5, because"),
("4. Primary result, with the published mean energy as input: E + 3 sigma = -0.760444.","4. Primary result, with the published mean energy as input: E + 3 sigma = -0.760444. The published samples include the start configurations of our chains, so the two errors may be correlated. Even for full correlation (errors added linearly) the bound is -0.760415."),
("Alone it does not reach the target, so the state of #9755 is not confirmed at 3 sigma here.","Its E + 3 sigma is -0.759705, so the state of #9755 is not confirmed at 3 sigma here. Two other estimators of the same state on the same samples give -0.760852 +- 0.000180 (published E(psi) plus gain, E + 3 sigma = -0.760312) and -0.760961 +- 0.000200 (raw, no outside input, E + 3 sigma = -0.760363). Both would be below the target. We do not claim them, because they were not tests fixed before the run and the three values spread by 4.3e-4 on the same samples."),
("The effect on the result is small in any case.","The sigma of such a control is itself uncertain, because its values have a heavy tail. The deviations in units of sigma are therefore soft numbers.\n\nThe effect on the result is small in any case."),
("against a margin of 1.4e-4.","against a margin of 1.4e-4. As a second test, the neighbour term can be written in a symmetric form with the same mean (`proof.md`, Section 8). It gives -0.760626 +- 0.000063 and E + 3 sigma = -0.760438 for the primary estimator. This was computed after the run. The mean of log|psi| and the energy of psi show no drift with the number of own sweeps (1, 3, 3 and 4 in the four sets of measurements, printed by the checker with the network file)."),
("With the published E(psi) plus the paired gain our samples give -0.760852 +- 0.000180 for it, E + 3 sigma = -0.760312. This comparison was made after the run and has no variance bound, so we do not claim it.","Claim 6 lists the values our samples give for it."),
("`src/run.cpp` samples (`g++ -O3 -march=native -fopenmp -funroll-loops`, a CPU with AVX-512 is needed).","`src/run.cpp` samples (`g++ -O3 -march=native -fopenmp -funroll-loops`, a CPU with AVX-512 is needed). `src/run_passAB.cpp` is the exact source of passes A and B, with the hash logged before the run. `src/run.cpp` only adds a compile switch for the number of drawn neighbours, used in the diagnostic runs."),
])
ed('out/proof.md',[
("With one drawn neighbour the quantity","This identity is known. It is the zero-variance construction of Assaraf and Caffarel (arXiv:cond-mat/9911396, Eqs. 5 to 7) with the trial operator h_xy - delta_xy (h psi)(x)/psi(x), which annihilates psi, and the trial function F psi. The proof is given to keep the text complete.\n\nWith one drawn neighbour the quantity"),
("so the density of A falls like |A|^-4, as for a plain local energy (Trail, arXiv:0909.5505).","so the density of A is expected to fall like |A|^-4, as for a plain local energy. Trail (arXiv:0909.5505) derives this law for continuum systems. On a lattice it is a heuristic, and nothing in the proof uses it."),
("Both are added in quadrature.","""Both are added in quadrature.

**Correlation of the two errors.** The published mean is taken over 64 * 8192 = 524288 samples, and the start configurations of our 1266 chains are among them (the last sweep). So the two errors are not strictly independent. Let R be the average over chains of the linearised chain values without the published term, with standard deviation s_R per chain, and let O = b1 e + b2 e^2 have standard deviation s_O. Different chains are taken as independent. If at most k published sweeps of a chain are correlated with its later measurement, each with correlation at most 1, then |cov| <= k s_R s_O/524288. With k = 3, s_R = 0.47 and s_O = 2.05 (estimated from the run) twice this covariance is at most 6.1 percent of the variance of the primary estimator, and E + 3 sigma would be -0.760440 instead of -0.760444. For the second estimator it is 9.2 percent and -0.760424 instead of -0.760428. The value k = 3 is an assumption. Without it, the standard deviation of a sum is never larger than the sum of the standard deviations. Adding the two errors linearly gives E + 3 sigma = -0.760415 for the primary estimator, still below -0.7603. For the second estimator it gives -0.760395, which would miss its threshold -0.7604. All these numbers are printed by the checker."""),
("Only the first two rows were tests with a fixed threshold. Both passed. The other rows are reported for comparison.","Only the first two rows were tests with a fixed threshold. Both passed. The other rows are reported for comparison. The last row alone would be below the target. It is not claimed, because it was not a test fixed before the run and the estimators of the linear state spread by 4.3e-4 on the same samples."),
("**Splits.**","""**Symmetric form of the neighbour term.** By the symmetry used in Lemma 2, E_p[sum_y w_xy f(x) f(y)] = E_p[f(x)^2 sum_y w_xy] - (1/2) E_p[sum_y w_xy (f(x) - f(y))^2]. To see this, expand the square and use that sum_y w_xy f(y)^2 and sum_y w_xy f(x)^2 have the same mean, which is Lemma 2 with F = f^2. The diagonal term of h drops out of the difference, so the part a^2 f(x) (h f psi)(x)/psi(x) of A can be replaced by a^2 [f(x)^2 e(x) - (1/2) Z(x) mean of sign(w) (f(x) - f(y))^2]. The mean is unchanged when the samples follow psi^2. With this form the primary estimator gives -0.760626 +- 0.000063 and E + 3 sigma = -0.760438. The shift of 2.4e-5 is small against the margin. This was computed after the run as a test of robustness.

**Splits.**"""),
])
ed('out/sources.md',[("Used: density of the local energy falls like E^-4.","Used: density of the local energy falls like E^-4, derived there for continuum systems and used here only as an expectation for the lattice.\n- Assaraf and Caffarel, Zero-variance principle for Monte Carlo algorithms, https://arxiv.org/abs/cond-mat/9911396 (Phys. Rev. Lett. 83, 4682). Abstract and Eqs. 1 to 8. Used: the identity behind Lemma 2.")])
ed('work/mkres.py',[
("Including such a control moves the energy by about 3e-6 per site.","Including such a control moves the energy by about 3e-6 per site, and a symmetric form of the neighbour term gives -0.760626 +- 0.000063 with E + 3 sigma = -0.760438."),
('Their program was not run.",','Their program was not run.",\n"The published samples include the start configurations of the run, so the two errors may be correlated. Even with both added linearly the primary bound is -0.760415. The second estimator would then give -0.760395 and miss its threshold -0.7604.",'),
("a 3 sigma confirmation of the state of #9755, the origin","a 3 sigma confirmation of the state of #9755 (the raw value from these samples, -0.760961 +- 0.000200, would reach the target but was not a test fixed before the run and is not claimed), the origin"),
])
E
python3 -I work/edit3.py && echo ok
pgrep -af "verify.py /lvm.*nv4.eqx" | head; tail -5 out/runs/check_with_network.txt | cut -c1-160
grep -n "f (h\|f(y)\|A(x)\|A =" out/proof.md | head; grep -n "o.append\|def terms" -A3 out/verify.py | cut -c1-260 | head -20; grep -n "e^4\|run.cpp\|92e1" out/log.md | cut -c1-250; grep -n "dfb3883e" out/log.md | cut -c1-200
````

### TOOL RESULT  2026-12-29T07:26:53

````
ok
3271194 python3 -I verify.py /WORK/_blocks_r2_16/dl/tar1/data/weights/proj16x16-t0-nv4.eqx
  linear state a = -0.04: -0.760532 +- 0.000276 with both controls (E + 3 sigma -0.759705), -0.760961 +- 0.000200 without outside input (E + 3 sigma -0.760363)
  gain over psi from this run alone, bounded state: -0.000490 +- 0.000052. Published E(psi) plus gain: -0.760605 +- 0.000053, E + 3 sigma -0.760447
  gain over psi from this run alone, linear state a = -0.04: -0.000737 +- 0.000180. Published E(psi) plus gain: -0.760852 +- 0.000180, E + 3 sigma -0.760312
  paired difference, bounded state minus linear state a = -0.04: 0.000247 +- 0.000160
CLAIM 6: PASS  linear state a = -0.04, the state of #9755 up to the activation: -0.760532 +- 0.000276 here, -0.7607196 +- 0.0001250 there, difference 0.62 sigma
20:E(phi) - Eref = E_p[A] / E_p[B], with A(x) = e(x) + 2 a f(x) e(x) + a^2 f(x) (h f psi)(x)/psi(x) and B(x) = (1 + a f(x))^2.
26:**Sampled neighbour.** (h f psi)(x)/psi(x) = (V(x) - Eref) f(x) + sum_y w_xy f(y). Draw y with probability |w_xy|/Z(x). Then Z(x) sign(w_xy) f(y) has the conditional mean sum_y w_xy f(y). The average of K(x) independent draws has the same mean for every rule K(x) >= 1 that depends on x only. So A may be replaced by the sampled value without a change of E_p[A].
46:Proof. |sampled mean of Z sign(w) f(y)| <= Z c. So |A| <= (1 + 2|a|c)|e| + a^2 c^2 |V - Eref| + a^2 c^2 Z. The first bound follows from (u+v+w)^2 <= 3(u^2+v^2+w^2). Let T be the matrix of absolute values of the hopping elements. Then Z(x) = (T|psi|)(x)/|psi(x)| on S, so E_p[Z^2] <= |T |psi||^2/|psi|^2 <= |T|^2. T is symmetric and each row has at most 4 * 224 entries equal to 1, so its norm is at most 4 * 224. Finally E_p[e^2] <= |h psi|^2/|psi|^2 <= |h|^2. QED.
99:**Symmetric form of the neighbour term.** By the symmetry used in Lemma 2, E_p[sum_y w_xy f(x) f(y)] = E_p[f(x)^2 sum_y w_xy] - (1/2) E_p[sum_y w_xy (f(x) - f(y))^2]. To see this, expand the square and use that sum_y w_xy f(y)^2 and sum_y w_xy f(x)^2 have the same mean, which is Lemma 2 with F = f^2. The diagonal term of h drops out of the difference, so the part a^2 f(x) (h f psi)(x)/psi(x) of A can be replaced by a^2 [f(x)^2 e(x) - (1/2) Z(x) mean of sign(w) (f(x) - f(y))^2]. The mean is unchanged when the samples follow psi^2. With this form the primary estimator gives -0.760626 +- 0.000063 and E + 3 sigma = -0.760438. The shift of 2.4e-5 is small against the margin. This was computed after the run as a test of robustness.
83:def terms(D,F,a): # per chain A, B, e
84-    o=[]
85-    for c in sorted(D):
86:        d=D[c];_,e,V,Z=d['X'][:4];n=np.array(d['n']);f=float(F(e));hf=(V-ER)*f+Z*np.mean(np.sign(n[:,3])*F(n[:,4]));o.append((e+2*a*f*e+a*a*f*hf,(1+a*f)**2,e))
87-    return np.array(o)
88-def fulleloc(D): # local energies rebuilt from stored double precision amplitudes, own hop list and signs
89-    R={}
--
139:            _,e,V,Z=D[c]['X'][:4];n=np.array(D[c]['n']);f=float(F(e));o.append((e+2*a*f*e+a*a*(f*f*e-.5*Z*np.mean(np.sign(n[:,3])*(f-F(n[:,4]))**2)),(1+a*f)**2,e))
140-        return np.array(o)
141-    y=estimate([sym(p,soft(8),-.03) for p in P],1.0263,0,m1,m2,x1);print('  primary with the symmetric form of the neighbour term (computed after the run): %.6f +- %.6f, E + 3 sigma = %.6f'%(y[0],up(y[2]),up(y[0]+3*y[2])))
142-    if full:print('  drift with own sweeps: '+', '.join('%s %d: log|psi| %.2f +- %.2f, E(psi)/N %.6f +- %.6f'%(nm,sw,h[:,0].mean(),h[:,0].std()/n**.5,(h[:,1].mean()+ER)/N,h[:,1].std()/n**.5/N) for nm,sw,h in [(nm,sw,np.array([d['X'][:2] for d in D_.values(
6:- 2026-12-29 01:34: pass A started on 30 threads. sha256 of `src/run.cpp` dfb3883e8437078d58a26bf0a3c3c7d78f5969d3b481660044628beb96cf19cf, of `src/ev.hpp` d1e3eb6c414865d0b4bebf3a0d622ccc7be4f05810a8268d8c898508e25d3b07.
13:- The source `src/run.cpp` got a compile switch K1 for this diagnostic (one neighbour for every chain). Without the switch it is the program of passes A and B.
6:- 2026-12-29 
[... 185 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T07:27:04

````
command:
cd /WORK/PC-8300011; kill 3271194
python3 -I - <<'E'
p='out/proof.md';s=open(p).read()
x="The diagonal term of h drops out of the difference, so the part"
assert s.count(x)==1
s=s.replace(x,"The diagonal part f(x)^2 (V(x) - Eref) and f(x)^2 sum_y w_xy add up to f(x)^2 e(x). So the part")
open(p,'w').write(s)
E
T=$(date -u +'%F %H:%M')
cat >> out/log.md <<E
- $T: second set of corrections after a review. New in the checker, all computed after the run: the symmetric form of the neighbour term (-0.760626 +- 0.000063, E + 3 sigma = -0.760438), the effect of a correlation between the run and the published mean energy (primary at worst -0.760415, second estimator at worst -0.760395, which would miss -0.7604), the drift with own sweeps, and the hash of the source of passes A and B.
- $T: \`src/run_passAB.cpp\` added. It is the source of passes A and B, restored by removing the later K1 lines from \`src/run.cpp\`. Its sha256 is the one logged at 01:34 (dfb3883e...).
- $T: texts: claim 6 now gives all three values of the linear state and says why only the first is claimed. Lemma 2 is credited to Assaraf and Caffarel (arXiv:cond-mat/9911396). The tail law is called an expectation on the lattice.
E
python3 -I work/mkres.py
cd out; python3 -I verify.py > check_output.txt; echo exit $?
W=/WORK/_blocks_r2_16/dl/tar1/data/weights/proj16x16-t0-nv4.eqx
OPENBLAS_NUM_THREADS=8 OMP_NUM_THREADS=8 setsid nohup sh -c "python3 -I verify.py $W; echo exit \$?" > runs/check_with_network.txt 2>&1 &
sleep 1; cd /WORK/PC-8300011
grep -n ';' out/*.md out/summary.json out/check_output.txt | cut -c1-150
grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|notes\.md|list_issues\.py|[setup file]|PC-83|/lvm|user|/home" out --include=* -I | cut -c1-150 | head
grep -n "linearly\|symmetric form\|Assaraf" out/summary.json | cut -c1-160
python3 -I ../..//TOOLS/list_issues.py PC-4354 | grep -iE "H10|issues" | head -5; date -u
cat >> notes.md <<E

## $(date -u +%H:%M) review round 3
All items of the new review fixed (symmetric form, correlation with m1, claim 6 text, Assaraf-Caffarel, tail wording, run_passAB.cpp). Script work/edit3.py. Second estimator misses -0.7604 (-0.760395) if errors are fully correlated: disclosed.
E
````

### TOOL CALL Bash  2026-12-29T07:27:05

````
command:
cd /WORK/PC-8300011; timeout 300 sh -c 'until grep -q "^exit" out/runs/check_with_network.txt; do sleep 5; done'; grep -E "^exit|CLAIM|drift|amplitudes" out/runs/check_with_network.txt | cut -c1-330; ls -a out out/src

timeout:
310000
````

### TOOL RESULT  2026-12-29T07:27:11

````
95 11
exit 0
[1]+  Done                    OPENBLAS_NUM_THREADS=8 OMP_NUM_THREADS=8 setsid nohup sh -c "python3 -I verify.py $W; echo exit \$?" > runs/check_with_network.txt 2>&1
15:  "Assaraf and Caffarel, Zero-variance principle for Monte Carlo algorithms, https://arxiv.org/abs/cond-mat/9911396 (Phys. Rev. Lett. 83, 4682). Abstract and
26:  "The published samples include the start configurations of the run, so the two errors may be correlated. Even with both added linearly the primary bound is
28:  "After the run some zero-mean controls deviated by up to 2.9 sigma. Two diagnostic runs on other chains with criteria fixed before them were made. The firs
  [PC-4354] Solution (H10): Linear Lanczos-1 NN-GPEPS (nv4, alpha=-0.04), E/N=-0.7607196(1250), E+3sigma=-0.7603447 < -0.7603 on 16x16
Tue Dec 29 07:27:11 UTC 2026
````

### TOOL RESULT  2026-12-29T07:29:41

````
CLAIM 1: PASS  L1 and L2 hold exactly (rational arithmetic) on a 225-state cluster for 5 random psi and f, a non-symmetric matrix breaks both (negative control), the L3 bound holds numerically as one amplitude goes to 0. The general statements rest on proof.md
CLAIM 2: PASS  published series: E/N = -0.7601152, var/N = 0.012872 over 64 sweeps, last sweep (the public chains) 0.011574, range 0.0102 to 0.0233
CLAIM 3: PASS  1266 chains, 2 measurements each, 2532 distinct configurations, counts, hops and weights of the stored lines are consistent. Deviations in sigma: own mean energy against published -0.67, second moment 1.27, zero-mean controls of L2 2.54 0.12 -0.39 (limit 4), largest deviation of 12 local energies from their double
  drift with own sweeps: diag 1: log|psi| 741.33 +- 0.22, E(psi)/N -0.760011 +- 0.000190, diag2 3: log|psi| 741.47 +- 0.21, E(psi)/N -0.760176 +- 0.000193, pass A 3: log|psi| 741.23 +- 0.23, E(psi)/N -0.760214 +- 0.000232, pass B 4: log|psi| 741.32 +- 0.22, E(psi)/N -0.760234 +- 0.000205
CLAIM 4: PASS  PRIMARY, with the published mean energy of psi as input: E/N = -0.760602 +- 0.000053 (run 0.000052), E + 3 sigma = -0.760444, target -0.7603 (bound of #9755 from its own samples alone: -0.7603447). Negative control a = +0.03: -0.759126, not below
CLAIM 5: PASS  SECOND, with the published mean and second moment as input: E/N = -0.760534 +- 0.000036 (run 0.000033), E + 3 sigma = -0.760428, target -0.7604
CLAIM 6: PASS  linear state a = -0.04, the state of #9755 up to the activation: -0.760532 +- 0.000276 here, -0.7607196 +- 0.0001250 there, difference 0.62 sigma (limit 3)
  6 of the 7780 stored double precision amplitudes re-evaluated, largest deviation 4.0e-10 (limit 1e-7)
RESULT: ALL CLAIMS PASS
exit 0
out:
.
..
README.md
check_output.txt
data
log.md
proof.md
protocol.md
summary.json
runs
sources.md
src
verify.py

out/src:
.
..
__pycache__
ev.hpp
full_eloc.py
hast.py
prep.py
ref_amp.py
run.cpp
run_passAB.cpp
sampler_test
````

## ASSISTANT  2026-12-29T07:29:48

The claims all pass, but two small text points need checking: what "own sweeps" means for pass B, and whether the drift line really needs the network file.

### TOOL CALL Bash  2026-12-29T07:29:50

````
command:
cd /WORK/PC-8300011; grep -n "full=\|full =\|if full" out/verify.py | cut -c1-140; grep -c "drift with" out/check_output.txt; grep -n -i "sweep" out/protocol.md | cut -c1-260; ls -l out/src/__pycache__; date -u; ls -l --time-sort=yes out/runs/check_with_network.txt 2>/dev/null || ls -l out/runs/check_with_network.txt
````

### TOOL RESULT  2026-12-29T07:29:50

````
109:    arg=sys.argv[1:];pf=[os.path.join(HERE,'runs','passA.txt'),os.path.join(HERE,'runs','passB.txt')];full=True
110:    if arg[:1]==['--passes']:pf=arg[1:3];arg=arg[3:];full=False
116:    P=[read(f) for f in pf];ids=list(range(6926,8192)) if full else sorted(P[0]);msg=[integrity(p) for p in P];same=all(sorted(p)==ids f
123:    if full:
142:    if full:print('  drift with own sweeps: '+', '.join('%s %d: log|psi| %.2f +- %.2f, E(psi)/N %.6f +- %.6f'%(nm,sw,h[:,0].mean(),h[:,0
1
9:- Pass A: 3 own Metropolis sweeps per chain (224 proposals each, one of 224 electrons and one of 4 directions, both uniform, a blocked move is a rejection, acceptance min(1, psi'^2/psi^2)), then one measurement. Seed 2026122901.
10:- Pass B: 1 more sweep from the last configuration of pass A, then a second measurement. Seed 2026122902.
16:- m1 and m2 come from the 64 published sweeps (`series.npz`). Their joint error is the standard error of the fixed combination b1 e + b2 e^2 over 16 blocks of 4 sweeps: 1.09e-5 (primary) and 1.39e-5 (second) per site.
total 16
-rw-rw-r-- 1 user user 14787 Dec 29 07:26 ref_amp.cpython-312.pyc
Tue Dec 29 07:29:50 UTC 2026
-rw-rw-r-- 1 user user 6605 Dec 29 07:29 out/runs/check_with_network.txt
````

### TOOL CALL Bash  2026-12-29T07:29:57

````
command:
cd /WORK/PC-8300011; python3 -I - <<'E'
p='out/README.md';s=open(p).read()
for x,y in [("(1, 3, 3 and 4 in the four sets of measurements, printed by the checker with the network file)","(1, 3, 3 and 4 in total for the two diagnostic runs, pass A and pass B, printed by the checker)"),("in about 3 minutes","in a few minutes")]:
    assert s.count(x)==1,x; s=s.replace(x,y)
open(p,'w').write(s)
E
rm -r out/src/__pycache__
echo "- $(date -u +'%F %H:%M'): final checker runs with the extended program. Without the network file: all claims pass (\`check_output.txt\`). With it: all claims pass and the 18 amplitudes agree (\`runs/check_with_network.txt\`). Public issue search repeated at 07:27: no newer result on this block." >> out/log.md
grep -c ';' out/README.md out/proof.md out/log.md out/sources.md out/summary.json; grep -rnE "notes_review\.md|notes\.md|PC-83|/lvm|user" out -I | head -3
sha256sum out/protocol.md out/src/run_passAB.cpp | cut -c1-20; diff <(grep CLAIM out/check_output.txt) <(grep CLAIM out/runs/check_with_network.txt) && echo same; python3 -I -c "import json;r=json.load(open('out/summary.json'));print(r['setup field'],r['claim'],r['title'])"; du -sh out
````

### TOOL RESULT  2026-12-29T07:29:57

````
out/README.md:0
out/proof.md:0
out/log.md:0
out/sources.md:0
out/summary.json:0
4f39cb23e2e848d5a955
dfb3883e8437078d58a2
same
[setup value] partial result H10: one-step state on 16x16, E/N + 3 sigma = -0.760444 with the published mean energy as input
2.3M	out
````

## ASSISTANT  2026-12-29T07:29:58

Done.
