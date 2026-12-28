# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91273. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-28T11:17:03 to 2026-12-28T11:45:08.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-28T11:17:03

[Instruction text removed. It starts the work on PC-91273 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-28T11:17:06

````
command:
cd /WORK/PC-9011110; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-9011110 | head -40

description:
List folder contents and public issues
````

### TOOL CALL Bash  2026-12-28T11:17:07

````
command:
cd /WORK/PC-9011110; cat notes_plan.md | head -200

description:
Read the plan
````

### TOOL RESULT  2026-12-28T11:17:07

````
Mon Dec 28 11:17:06 UTC 2026
.:
total 128
drwxrwxr-x    7 user user  4096 Dec 28 11:17 .
drwxrwxr-x 1085 user user 36864 Dec 28 11:16 ..
-rw-rw-r--    1 user user  5042 Dec 28 11:09 notes_statement.md
-rw-rw-r--    1 user user  8584 Dec 28 11:11 code_search.md
drwxrwxr-x    6 user user  4096 Dec 28 11:14 dl
drwxrwxr-x    2 user user  4096 Dec 28 11:05 input
drwxrwxr-x    2 user user  4096 Dec 28 11:09 out
-rw-rw-r--    1 user user  3647 Dec 28 11:09 notes_plan.md
-rw-rw-r--    1 user user  5716 Dec 28 11:17 notes_literature.md
drwxrwxr-x    3 user user  4096 Dec 28 11:13 runs
drwxrwxr-x    2 user user  4096 Dec 28 11:14 work

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 28 11:05 .
drwxrwxr-x 7 user user 4096 Dec 28 11:17 ..
-rw-rw-r-- 1 user user    2 Dec 28 11:05 accepted_results.json
-rw-rw-r-- 1 user user 6550 Dec 28 11:05 problem.json
-rw-rw-r-- 1 user user  856 Dec 28 11:05 proposal_comments.md
-rw-rw-r-- 1 user user 6933 Dec 28 11:05 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 28 11:05 related_index.md
-rw-rw-r-- 1 user user    2 Dec 28 11:05 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 28 11:09 .
drwxrwxr-x 7 user user 4096 Dec 28 11:17 ..
-rw-rw-r-- 1 user user  982 Dec 28 11:17 log.md
-rw-rw-r-- 1 user user 1664 Dec 28 11:17 sources.md
   55   642  3647 notes_plan.md
   60   730  5042 notes_statement.md
   32   897  5716 notes_literature.md
  147  2269 14405 total
0 issue(s) name PC-9011110
````

### TOOL RESULT  2026-12-28T11:17:07

````
[setup line removed]

## Main target
Theorem (answer YES). In the centered model on [-1,1] with thickness one, Omega(e^{-L}) <= C (log L)/L for all large L, with a
numerical constant C. Together with the proposer's lower bound c (log L)/L this gives Omega of exact order (log L)/L, so losing the
phase costs only a constant factor in the worst case.

## What counts as settled
A complete proof of the uniform bound for all small epsilon and all admissible pairs (or a sequence of counterexamples with
d L/log L -> infinity). The probe found a proof outline for YES in which no step looks open.

## Routes
Notation: e = X_mu-X_nu, u = Y_mu-Y_nu, v = Y_mu+Y_nu, B(u,v) = uv/2 + J(uv) + u<>v - uJv - vJu (see notes_statement.md).

Route A (best): common record point on a complex ray, at a scale of slow growth.
1. Reduction to C2 = B(u,v) + O(rho^2 D). Known (proposer's sections 5, 6), re-derive pointwise. Routine.
2. Slow-growth scale: log-convex max modulus (Hadamard) plus pigeonhole over about log N scales. Worked out, routine.
3. On that annulus log|u| and log|v| are close in W^{1,1} to sigma log|t| + const (Riesz). Standard, constants to be written.
4. Rising sun argument: on a generic ray the record sets of u and v both have nearly full measure, so they meet. Worked out.
5. At a common record point |B(u,v)(t)| >= c|u(t)v(t)|, and the remainder is relatively O(t^2). Worked out.
6. Small-index case (u or v close to one monomial). Worked out, needs a careful compactness or Laurent argument.
7. Lower bound |u(t)v(t)| >= e^{-C N log N}, then N log N >= cL. Routine.

Route B: coefficient norms with a Remez or Cartan product inequality at radius N^{-C}. Open step: the loss e^{-CN log N} is not
absorbed by the remainder rho^2 D. Worse than A.
Route C: exact form (sinh, cosh of the Laplace transform) plus a compactness limit of log|u|/n. Open step: cancellation at leading
exponent. Only a fallback for step 3.

## Probe (work/probe.py, runs/probe.log)
- Worst found cancellation of B(u,v) over odd polynomials of degree <= D decays like e^{-0.4 D to -0.5 D} for D = 5 to 29, almost the
  same as for the plain product. No sign of e^{-c D^2}, so no counterexample from this side. This is a local search, not a bound.
- Synthetic pairs with zeros spread over many scales: common record points exist on all rays tried for 10 or more zeros, and
  |B/(uv)| there was at least 0.35 (guaranteed value 0.036). With 4 zeros, 4 of 12 rays had none. That is the small-index case (step 6).
- 300 random real spectra pairs: ||C2-B(u,v)||_rho/(rho^2 D_rho) <= 0.30 for rho = 0.4 to 0.05. The reduction is right.
- Not tested: steps 2 to 4 with explicit constants.

## The bar
Proposal and its 24-page analysis (dl/repo/proof.md): c log L/L <= Omega <= C/sqrt(L), sharp log L/L with phase, and
epsilon^{1/(4m-4)} for at most m atoms. Two web searches found nothing stronger.

## Open statement
"is Omega(epsilon)=O((log L)/L) as epsilon -> 0?" (proposal issue 11110). "We found no prior statement or resolution of this
particular modulus question." (same). No independent paper states it.

## Risks
- An error in step 3 or 6. Both are standard in kind but were only sketched in this session.
- The proposers may post the same proof first. They name the sufficient improvement in their section 23.
- The proposal is still pending, so the problem may not be accepted.
- The proof needs expert reading. A program can only check the constants and identities.

## Problem faults
None. The status is "pending proposal" with a placeholder number. The formula cited as Rykov (7) was found in the caption of his Fig. 1.
````

### TOOL CALL Bash  2026-12-28T11:17:07

````
command:
cd /WORK/PC-9011110; cat notes_statement.md | head -250

description:
Read the brief
````

### TOOL RESULT  2026-12-28T11:17:07

````
# Brief: PC-9011110, one nuclear forward intensity trace

## Exact statement
mu: any Borel probability on [-1,1] with mean zero. On 0<=t<=1:
phi(t)=int e^{-ixt}dmu, B(t)=sum_{k>=1} (-1)^{k-1}/k! phi^{*k}(t) (causal convolution), I=|B|^2.
d(mu,nu)=min{W1(mu,nu),W1(mu,reflected nu)}.
Omega(eps)=sup{d(mu,nu): ||I_mu-I_nu||_{inf,[0,1]}<=eps}, L=log(1/eps).
Question: is Omega(eps)=O((log L)/L) as eps->0?
Success: a proof uniform in all pairs for all small eps, or pairs with certified errors e^{-L_j}, L_j->inf, d L_j/log L_j->inf.

## Bar (dl/repo/proof.md, the proposer's text, data only)
- Lower bound c log L/L: section 9, lines 177-195. Even/odd binomial weights at -1+2j/N, moments agree to N-1, W1=2/N,
  error <= 4*4^N/N!.
- Upper bound C/sqrt(L): sections 11-12, lines 218-254. With phase, log L/L: section 10. At most m atoms: sections 13-20.
- Their section 23 (line 473) says what is missing.

## Formulas to start from (re-derive, do not just cite)
Series extended to complex t, a bar conjugates coefficients only. phi=X+iY, X even, Y odd, Y=O(t^3).
(h<>k)(t)=int_0^1 h(st)k((1-s)t)ds, Jh(t)=int_0^1 h(st)ds. ||h||_rho=sum|h_j|rho^j.
e=X_mu-X_nu, u=Y_mu-Y_nu, v=Y_mu+Y_nu (u,v odd, O(t^3), real coefficients). D=||e||+||u|| ||v||.
A=even part of Delta I=2e+uv+O(rho^2 D). C1=(odd part)/t=-(1+2J)e+u<>v-uJv-vJu+O(rho^2 D).
C2=C1+(1/2+J)A=B(u,v)+O(rho^2 D), B(u,v)=uv/2+J(uv)+u<>v-uJv-vJu.
Multiplier on t^r,t^s: b_rs=1/2+1/(r+s+1)+r!s!/(r+s+1)!-1/(r+1)-1/(s+1), in [1/12,2] for odd r,s>=3 (b_33=1/7).
Data to coefficients (section 8): sup_[0,1]|Delta I|<=e^{-L} gives ||Delta I||_1<=e^{-L/2}.
Moments to W1 (section 8): W1<=C/N+C0^N max_{j<=N}|moment difference|.

## Proof outline found in the preparation (constants still to be written)
Assume d>C1/N, N large. Show N log N>=cL.
0. Section 8 in both orientations: either an even moment j<=N differs by >=e^{-C2N}, or both u and v have a coefficient
   >=e^{-C2N}/N!. Then sup_{|t|=rho}|u|, |v| >= e^{-C N log N} for every rho>=N^{-C'}. If instead one of ||u||,||v|| at t0 is
   <=e^{-C4 N log N} (C4 large), then A alone gives e small, so all moments through N are close in one orientation. Contradiction.
1. Let Lam_u(tau)=log max_{|t|=e^tau}|u|. It is convex, its slope is >=3, and at tau=log t0 (t0 a small constant) the slope is
   <=C N log N. Same for v. Pigeonhole over windows of fixed length in [-C' log N, log t0]: for any eta there is a window where
   both slopes grow by a factor at most 1+eta. Its radius rho is >=N^{-C'(eta)}.
2. On that annulus h=log|u|-sigma log|t|-const satisfies h<=C eta sigma, with max over each circle >=-C eta sigma. h is subharmonic, so by
   the Riesz decomposition the L^1 norms of h and grad h on an inner annulus are <=C eta sigma. Same for v. Pick one ray angle good for both.
3. Records on the ray: E_u={t: |u(s)|s^{-K}<=|u(t)|t^{-K} for earlier s in the window}. The running max grows only on E_u (rising sun),
   total growth >=(1-C eta)sigma*length, and int_{E_u}(log|u|)'<=sigma|E_u|+C eta sigma. So |E_u|>=(1-C eta)*length. Hence E_u and
   E_v meet. For s below the window use |u(st)|<=e^{-c sigma}(es)^3|u(t)|, not the record exponent K.
4. At a common record t with sigma_u,sigma_v>=K0: |B(u,v)(t)|>=|u(t)v(t)|(1/2-2/(K+1)-1/(2K+1)-small). K=4.5 gives 0.036, larger K
   gives nearly 1/2. All convolution slots lie on the segment [0,t], so |u(s)|<=|u(t)|, |v(s')|<=|v(t)| there.
5. The remainder is pointwise too: sup_[0,t]|e|<=C(sup|A|+|u(t)v(t)|), so the remainder is <=C t0^2|u(t)v(t)|+C sup|A|. Absorb with t0 small.
   This is the point that avoids any loss: no factor N^{-C} or e^{-CN} meets the remainder.
6. Small index sigma_u<K0: then h is uniformly O(eta), so u=c t^k(1+small) in coefficient norm with k odd >=3. If both are small-index,
   use b_rs>=1/12. If only u is, evaluate at a record point of v: |B|>=|uv|(1/2-1/(k+1)-small)>=(1/4-small)|uv|.
7. |u(t)|>=e^{-C sigma}max_{|z|=|t|}|u|, sigma<=C N log N, so |u(t)v(t)|>=e^{-C N log N}. Upper side: <=C rho^{-1}e^{-L/2}<=N
[... 1041 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:17:08

````
command:
cd /WORK/PC-9011110; cat notes_literature.md | head -200

description:
Read the prior-work notes
````

### TOOL RESULT  2026-12-28T11:17:08

````
[setup line removed]
Closest earlier result: Proposers' own analysis, github.com/DelicateNorman/nuclear-forward-resolution (commit b73ce634, 2026-12-27), proof.md sections 9 to 12: c log L/L <= Omega <= C/sqrt(L), with section 23 leaving O(log L/L) open.

## By source type
- Papers (physics): Rykov 1004.3847, Yuan 2204.06096, Negi 2506.00492, Nuclear Ptychoscopy 2511.04924 (the last three searched for unique, ambigu, stabil). All recover phase from extra measurements. None has a uniqueness or stability theorem for one intensity trace. A 2026 IUCr paper (ye5085, distributions of hyperfine interactions, "identifiability metric" according to the search summary) sits behind a bot check. NOT READ.
- Papers (mathematics): Fourier phase retrieval stability (2004.06671, 2205.00187, 2404.13329, 2606.19855, 2607.06693, 2611.40405, 2604.25662), autoconvolution (1301.6061), sparse convolution stability (1409.6874), deconvolution with unknown noise (2006.14226, 2304.09452), moment comparison (1807.07237). Abstracts and headings for most, the passages named below for the rest. None gives the target.
- Citing papers: 1004.3847 (1), 2204.06096 (5, INSPIRE only), 2506.00492 (4), 2511.04924 (0, INSPIRE only), 2004.06671 (5), 1808.10747 (43), 2304.09452 (2). No title on the target. FAILED for 1807.07237 and 2006.14226. For 2006.14226 a web search on its title was done instead (nothing on phase loss). For 1807.07237 no title search was done, only a topic search on Wasserstein rates.
- Public issues: none names PC-9011110 or the physics papers. Thread of #11110 has one automatic comment, no proof, sketch or removed target. Issue #10681 cites 1807.07237, for PC-91141 (title only, other subject).
- Theses: seven searches with the thesis tool, one web search. Read as abstracts only: Beinert (Goettingen 2016, ambiguities in 1D phase retrieval), "Applications de l'Analyse Complexe au Probleme de la Phase" (2021, zero flipping and stability in Paley-Wiener), a 2019 thesis on measuring spectra by coherent phase control. The full texts were NOT opened (Beinert's page is behind a bot check). By abstract, none treats this nonlinear model or this rate.
- GitHub: the proposers' repository still has one commit (b73ce634) and no forks. Of their other repositories (first 20 names seen) four READMEs were opened, including dead-time-spectrum-pair and mirror-flux-without-phase. Other problems. The two repository searches gave 0 hits. In code_search.md the file names are all off topic (generic words matched), so none was opened. Two web searches with "github" gave nothing.
- Zenodo and personal pages: "nuclear forward scattering" gives only the dataset and code of Negi et al. Two phase retrieval queries gave nothing relevant. The query "nuclear resonant scattering" timed out twice (FAILED). Two web searches with Zenodo or github.io and 2026 gave nothing.

## Main target (Omega = O(log L / L))
Abstract statement: for two centered probability measures on [-1,1], let u, v be the difference and the sum of the odd parts of their Fourier transforms. If the bilinear form B(u,v) = uv/2 + J(uv) + u<>v - uJv - vJu is at most e^{-L} on [0,1] up to a remainder of relative size t^2, then u or v is so small that W1, up to reflection, is at most C log L / L. In short: a product-like bilinear form of two power series has no cancellation worse than e^{-C N log N} at a radius at least N^{-C}.

Searched: the statement in phase retrieval, autoconvolution, Titchmarsh, Hadamard three circles with Cartan estimates, and Wasserstein deconvolution wording.

Found:
- Proposers' analysis, section 11 (lines 218-238) and section 12 (239-254): one dominant monomial at a common radius between e^{-200N} and e^{-N}. This costs e^{-CN^2} and gives only C/sqrt(L). Section 10: log L/L if phase is measured. Section 23 names the improvement needed (losses at most e^{C N log N} at radius N^{-C}). That is the plan's goal, stated there as a wish, not proved.
- Gassiat, Le Corff, Lehericy 2006.14226, Appendix B (cache lines 835-97
[... 1715 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:17:11

````
command:
cd /WORK/PC-9011110; cat input/proposal_issue.md; cat input/proposal_comments.md | head -30; cat out/log.md out/sources.md; ls -R dl work runs | head -40

description:
Read proposal, log and sources
````

### TOOL RESULT  2026-12-28T11:17:11

````
# [Newly posed problem] Does one nuclear forward intensity trace match the resolution order of a complex field measurement?

### Origin

Newly posed from my own research

### Field

Nuclear resonant X-ray scattering — resolution of a distribution of line centers from a single delayed intensity trace.

### Statement

Consider a scalar, weak-pulse nuclear forward scattering experiment on one homogeneous path, with known common linewidth, total effective resonant thickness one and a flat incident spectrum. In linewidth units the resonance centers have an arbitrary Borel probability distribution $\mu$ on $[-1,1]$ with mean zero. There is no bound on the number of components. Average the susceptibility before exponentiating; the transmission is
$$
 \exp\left(-i\int\frac{d\mu(x)}{\omega-x+i/2}\right).
$$
Discard the prompt term and divide intensity by the known free decay. Equivalently use this complete observation model on $0\le t\le1$:
$$
 \phi_\mu(t)=\int e^{-ixt}d\mu(x),\quad
 B_\mu(t)=\sum_{k\ge1}\frac{(-1)^{k-1}}{k!}\phi_\mu^{*k}(t),
 \qquad I_\mu(t)=|B_\mu(t)|^2 .
$$
Here $\phi^{*k}$ denotes the $k$-fold causal convolution with $(f*g)(t)=\int_0^t f(s)g(t-s)ds$. Only $I_\mu$ is measured, with no analyzer or frequency scan.

A common shift is removed by centering. Reflection also preserves intensity. Put $d(\mu,\nu)=\min\{W_1(\mu,\nu),W_1(\mu,\check\nu)\}$, where $\check\nu$ is reflection in zero and $W_1$ is the infimum of mean absolute displacement over couplings. Define
$$
 \Omega(\epsilon)=\sup_{\mu,\nu}\{d(\mu,\nu):
          \|I_\mu-I_\nu\|_{\infty,[0,1]}\le\epsilon\}
$$
over the stated class. With $L=\log(1/\epsilon)$, **is $\Omega(\epsilon)=O((\log L)/L)$ as $\epsilon\downarrow0$?**

### Best known result

The exponential transmission is based on Rykov (7). Recent phase reconstruction methods include additional frequency-shifted measurements (Yuan et al., Negi et al.).

**Partial results for review.** We prove uniqueness up to reflection in this centered model and obtain
$$
 c\,\frac{\log L}{L}\le\Omega(\epsilon)\le\frac{C}{\sqrt L}.
$$
Measuring the complex delayed field gives the sharp order $(\log L)/L$. With intensity alone and at most $m$ atoms per spectrum, for every fixed $m\ge2$ we obtain matching bounds of order $\epsilon^{1/(4m-4)}$, without minimum spacing or weight. The constants depend on $m$.

### What has been tried

The thin first-scattering term alone admits distinct spectra with equal Fourier magnitude. Multiple scattering supplies odd time coefficients. Combining the even and odd parts isolates a weighted product of two odd moment series. Selecting a common Taylor scale prevents cancellations but costs exponentially small radii in the moment cutoff. Fixed-count estimates use support polynomials and close pairs from tridiagonal matrices; they do not control the growing-count regime.

### Why it matters

Phase is lost in delayed photon intensity measurements. The answer would tell us whether, under these idealized common-width assumptions, that loss worsens worst-case spectral resolution by an unbounded factor even when exact identification holds.

### How an answer can be checked

Prove the stated uniform bound for all sufficiently small errors, or exhibit admissible pairs and certified error bounds $e^{-L_j}$ with $L_j\to\infty$ and $d(\mu_j,\nu_j)L_j/\log L_j\to\infty$.

The finite checker tests rational spectra, centering and both reflection choices. It bounds the intensity error throughout the time window with exact Bernstein coefficients and a Taylor tail. A supplied pair has distance $1/12$ and maximum intensity difference between $1.60$ and $1.61$ times $10^{-33}$. A separate convolution calculation checks the coefficients. A single example does not decide the question; the uniform arguments need expert review.

### Sources

- A. I. Rykov, [nuclear forward scattering in particulate matter](https://arxiv.org/abs/1004.3847v2), (7), the energy-domain transmission before path averaging.
- Z. Yuan et
[... 6826 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:17:11

````
command:
cd /WORK/PC-9011110; wc dl/repo/proof.md; sed -n '1,260p' dl/repo/proof.md

description:
Read the proposers' analysis, main sections
````

### TOOL RESULT  2026-12-28T11:17:11

````
501  5102 35519 dl/repo/proof.md
# Resolution from one nuclear forward trace

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST). Equal proposers. Supporting analysis for review, 27 December 2026.

## 1. The question

Let $\mu$ be any probability on $[-1,1]$ of mean zero. It describes the distribution of line centers in a common-width, scalar nuclear forward scattering model. It need not be discrete. Put
$$
 \phi_\mu(t)=\int e^{-ixt}\,d\mu(x),\qquad
 B_\mu=\sum_{k\ge1}\frac{(-1)^{k-1}}{k!}\phi_\mu^{*k},
 \qquad I_\mu(t)=|B_\mu(t)|^2,
$$
with causal convolution $(f*g)(t)=\int_0^t f(s)g(t-s)\,ds$. Use one fixed effective thickness of one, and the normalized delayed intensity on $[0,1]$ only. At zero use the right limit. Section 2 explains the units.

Write $\check\nu$ for reflection in zero. Use
$$
 d(\mu,\nu)=\min\{W_1(\mu,\nu),W_1(\mu,\check\nu)\},
$$
where $W_1$ is the infimum of the mean absolute displacement over all couplings. For $\epsilon>0$ define
$$
 \Omega(\epsilon)=\sup\{d(\mu,\nu):\|I_\mu-I_\nu\|_{\infty,[0,1]}
                                  \le\epsilon\}.
$$
**Is $\Omega(\epsilon)=O(\log L/L)$ as $\epsilon\downarrow0$, with $L=\log(1/\epsilon)$?**

The question is about worst-case sensitivity. No auxiliary analyzer or phase scan is allowed. The logarithm in the numerator is a second logarithm of inverse error.

\newpage

## 2. Propagation convention

We use a single homogeneous path and a weak incident pulse flat across the nuclear band. The response is scalar, with common known natural width and no additional energy dependence of the incident amplitude or prompt background. Measure time in inverse linewidth units, energy relative to the centroid in linewidth units, and set $\hbar=1$. Consider the transmission
$$
 \exp\left[-i\int \frac{d\mu(x)}{\omega-x+i/2}\right].
$$
For discrete lines this is the common-width exponential response of [R, (7)], with line thicknesses given by the masses and total effective thickness one. We extend the susceptibility by positive averaging, **before** exponentiation. We do not average intensities from separate paths. No magnetic selection-rule relations between different line positions and weights are imposed.

With the transform $\int_0^\infty h(t)e^{i\omega t}dt$, the exponent is the transform of $-e^{-t/2}\phi_\mu(t)$. Expanding the exponential and removing the prompt unit term gives the delayed field $-e^{-t/2}B_\mu(t)$. Thus we divide the intensity by the known decay $e^{-t}$, a bounded change of error scale on this interval. We assume ideal continuous timing and absolute calibration.

A common shift of all line centers multiplies every convolution term by the same time-dependent phase. Reflection conjugates the field. We fix the centroid and quotient by reflection. The quadratic observable in §1 retains all multiple-scattering orders. The first term alone would give classical Fourier magnitude data, with additional ambiguities (§7).

The model is motivated by delayed intensities in nuclear forward scattering [N, Y]. Those works use additional measurements to recover phase. We do not infer that a single measurement would replace them under more general assumptions or at practical noise levels.

\newpage

## 3. Results for review

For arbitrary centered spectra on this interval we prove exact identification up to reflection and, for large $L$,
$$
              c\,\frac{\log L}{L}
                 \le\Omega(e^{-L})\le \frac{C}{\sqrt L}.
$$
The lower bound already holds on symmetric spectra. If the complex delayed field is measured, in the same centered model, the sharp order is $(\log L)/L$. Thus §1 asks whether taking intensity alone costs an unbounded factor in the worst-case modulus.

For a different regime, let $\Omega_m$ denote the same supremum when **each** measure has at most $m$ atoms, without lower bounds on weights or spacings. For every fixed $m\ge2$ we obtain
$$
      c_m\epsilon^{1/(4m-4)}
       \le\Omega_m(\epsilon)
       \le C_m\epsilon^{
[... 13944 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:17:13

````
command:
cd /WORK/PC-9011110; sed -n '460,500p' dl/repo/proof.md; python3 -I /TOOLS/list_issues.py PC-9011110 --comments 11110 | head -40; python3 -c "import json;d=json.load(open('input/problem.json'));print({k:(v if len(str(v))<300 else str(v)[:300]) for k,v in d.items()})"

description:
Read closing section, issue thread, problem metadata
````

### TOOL RESULT  2026-12-28T11:17:13

````
$$
 \max_{0\le j\le n}
 \left|\sum_{k=0}^j a_k\frac{\binom jk}{\binom nk}\right|
                   +\frac{4\cdot4^{n+1}}{(n+1)!}.
$$
The first term is the maximum absolute Bernstein coefficient on $[0,1]$: insert $(t+1-t)^{n-k}$ into each term and use the nonnegative basis summing to one. The tail uses §4, the two measures and the geometric ratio bound $4/(n+2)<1/2$.

At $n=52$ the two terms are approximately $1.6086544063\cdot10^{-33}$ and $7.592\cdot10^{-38}$, respectively. Using the separate convolution calculation at $t=1$ and subtracting the same tail proves a strict lower bound of $1.60\cdot10^{-33}$. Nine controls include a tighter false upper bound, a distance claim too large, insufficient cutoff and invalid spectra.

A finite example can test candidate inequalities with stated constants. It cannot by itself refute the big-O order in §1.

\newpage

## 23. The remaining question

An affirmative solution requires a uniform constant $C$ such that, for every sufficiently small $\epsilon$ and every admissible pair, there is a choice of reflection giving transport distance at most $C\log L/L$. A negative answer can be given by a sequence of pairs, with certified error bounds $e^{-L_j}$ where $L_j\to\infty$, and
$$
                     \frac{L_j}{\log L_j}d(\mu_j,\nu_j)\to\infty .
$$
The constants and the spectral complexity may not be interchanged. By §3 such a sequence cannot have a common finite bound on both numbers of atoms.

One sufficient improvement in §§11–12 would be a way to recover low moments through order $N$ up to a common reflection from accuracy $e^{-C N\log N}$, to within tolerance $e^{-cN}$ with $c$ large enough for §8. For instance a quantitative bound recovering both the even term and a product of odd norms at a radius at least $N^{-C'}$, with losses at most $e^{C'' N\log N}$ and adequate tail control, could lead to this. The elementary upper envelope argument instead pays $e^{-C N^2}$ in the recoverable data scale.

### Limitations

The physical motivation does not impose the line ratios of a specified nuclide. Broadening here is in the distribution of resonance centers at a known common homogeneous width. The result does not include unknown homogeneous widths, sums of incoherent path intensities, unknown early-time offsets, a finite set of time bins, polarization mixing or detector noise statistics. Interpreting a deterministic intensity error as a number of photons would require a separate noise model.

\newpage

## 24. Sources and distinction

This is a proposed resolution question. We did not find this particular modulus or a decision of its order in the inspected work. The preceding results are supplied for review.

**[R]** A. I. Rykov, [Nuclear forward scattering in particulate matter: dependence of lineshape on particle size distribution](https://arxiv.org/abs/1004.3847v2), especially (7) on manuscript p. 5. We use the single-path transmission in energy, before any averaging over thicknesses. We do not use the separated-resonance approximation (5).

**[N]** A. Negi et al., [Energy-Time Ptychography for One Dimensional Phase Retrieval](https://arxiv.org/abs/2506.00492v2), equations (1)–(2) and discussion of the delayed intensity and phase problem. Their measurements include a frequency-shifted probe.

**[Y]** Z. Yuan et al., [Nuclear phase retrieval spectroscopy using resonant x-ray scattering](https://arxiv.org/abs/2204.06096v1), setup and reconstruction from data varying analyzer detuning. Those observations carry more information than our one normalized intensity curve.

**[W]** Y. Wu and P. Yang, [Optimal estimation of Gaussian mixtures via denoised method of moments](https://arxiv.org/abs/1807.07237v2), §3, Proposition 1 and Remark 1. Their ordinary moment comparison provides a useful benchmark for fixed line count. Here the measured coefficients instead include products of odd moments, and the distance allows reflection. We use a direct interpolation argument in §15.

0 issue(s) name PC-9011
[... 689 more characters cut ...]
````

## ASSISTANT  2026-12-28T11:20:54

The outline holds up, and working it through in log coordinates gives a complete argument with explicit constants. I'll save it to notes and check the constants before writing it up.

### TOOL CALL Bash  2026-12-28T11:21:02

````
command:
cd /WORK/PC-9011110; date -u
cat > notes.md <<'E'
# notes (PC-9011110)
Route A works, full proof designed in log coordinates w=log t (session start 11:17 UTC). Skeleton:
- segment norm ||f||=sup_{s in[0,1]}|f(st)|, D=||e||+||u||||v||; A=2e+uv+O(KA r^2 D); C2=B(u,v)+O(K2 r^2 D) (sup norm on segments, also on discs)
- |A|,|C1| <= e^{-L/2} on the unit disc (coefficient norm + max principle for C1)
- W1 <= 77/N+3.5(1+sqrt2)^N max|dm_j|, so d>78/N => moment differs by e^{-2N} in each orientation
- M_u(r0),M_v(r0)>=b_N=(2/3)e^{-2N}r0^N/N! else done; coefficient j<=2N big => M_u(r)>=b_N r^{2N}/(4N)
- slope <= S_N ~ N log N; windows length 12, growth factor 1+eta, eta=1e-7, for both u,v; product of slopes pigeonhole
- w0 on middle line with h(w0)>=0, disc R=6, Blaschke split: int_Q g<=137G, int_Q|grad g|<=87G, G=12 eta sigma
- high index sigma>=40: rising sun record with K=20, below window use M_u monotone. low index <40: zero free, u=c t^k(1+omega)
- at the common point |B|>=|uv|/20, |u(t)|>=.98 M_u(e^a). So L<=C N log N.
- explicit: limsup Omega L/log L <= 2e11, liminf >= 2.
E
cat > work/const.py <<'E'
from mpmath import *
mp.dps=30
xi=cosh(1)-1; y=sinh(1)-1; M=cosh(1)
def tail(par,n0):
    s=mpf(0)
    for n in range(n0,80):
        if n%2==par:
            for j in range(1,n):
                k=n-j; s+=mpf(2)**(n-1)*n*M**(n-1)/(fac(j)*fac(k)*fac(j-1)*fac(k-1))
    return s
KA=2*xi+tail(0,4)
# n=3: 3(2xi+xi^2) e + 3y^2 e + 3 xi uv
KC=3*(2*xi+xi**2)+3*y**2+tail(1,5)
print(KA,KC,KC+1.5*KA)
E
python3 -I work/const.py; for p in python3 /OTHER_ENV/bin/python3; do $p -c "import sys,numpy,scipy,mpmath,sympy;print(sys.version.split()[0],numpy.__version__,scipy.__version__,mpmath.__version__,sympy.__version__)"; done; gcc --version|head -1

description:
Save notes and compute remainder constants
````

### TOOL RESULT  2026-12-28T11:21:03

````
Mon Dec 28 11:21:02 UTC 2026
77.1795776635340989168435183156 58.1047040825747555466864081294 173.874070577875903921951685603
3.12.9 2.3.4 1.16.3 1.4.1 1.14.0
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'mpmath'
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
````

## ASSISTANT  2026-12-28T11:21:40

The constants close with r0 = 1/200: K_A ≤ 78 and K_2 ≤ 174. Next is the checker, which includes independent tests of each lemma.

### TOOL CALL Bash  2026-12-28T11:23:02

````
command:
cd /WORK/PC-9011110; mkdir -p out/src out/runs
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for proof.md. Run: python3 -I verify.py   (needs numpy and mpmath)

What is rigorous here: every numerical constant used in the proof is tested with
outward rounded interval arithmetic (mpmath.iv) or exact fractions, and the
lower-bound pairs are tested in exact arithmetic for the listed N.
What is a test only: the lemmas are exercised on random instances by code that
does not follow the proof. The analytic argument itself is in proof.md.
"""
import math, random, sys
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp
from mpmath import iv

mp.mp.dps = 50
iv.dps = 40
rng = random.Random(20261228)
results = {}
def ok(claim, name, cond):
    cond = bool(cond)
    results.setdefault(claim, []).append(cond)
    print("   [%s] %s" % ("ok" if cond else "FAILED", name))
    return cond
def le(a, b):            # certain inequality between intervals or numbers
    a, b = iv.mpf(a), iv.mpf(b)
    return a.b <= b.a
def lt(a, b):
    a, b = iv.mpf(a), iv.mpf(b)
    return a.b < b.a
D = lambda s: iv.mpf(s)  # decimal string to enclosing interval
PI = iv.pi
R0 = iv.mpf(1) / 200
ETA = D('1e-7')

# ---------------------------------------------------------------- power series
def moments(at, n):
    return [sum(w * x**j for x, w in at) for j in range(n + 1)]
def series_XY(m):        # phi = X + iY, real coefficients of X and Y
    X, Y, f = [], [], 1
    for j, mj in enumerate(m):
        if j: f *= j
        c = mj / f
        r = j % 4        # (-i)^j = 1, -i, -1, i
        X.append(c if r == 0 else -c if r == 2 else 0 * c)
        Y.append(-c if r == 1 else c if r == 3 else 0 * c)
    return X, Y
def mul(a, b, n):
    c = [0 * a[0]] * (n + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(min(len(b), n + 1 - i)):
                if b[j]: c[i + j] += x * b[j]
    return c
FAC = [1]
for _i in range(1, 400): FAC.append(FAC[-1] * _i)
def dia(a, b, n):        # (h<>k)(t) = int_0^1 h(st) k((1-s)t) ds
    c = [0 * a[0]] * (n + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(min(len(b), n + 1 - i)):
                if b[j]: c[i + j] += x * b[j] * FAC[i] * FAC[j] / FAC[i + j + 1]
    return c
def Jop(a): return [x / (j + 1) for j, x in enumerate(a)]
def add(*fs): return [sum(z) for z in zip(*fs)]
def sc(c, a): return [c * x for x in a]
def cdia(p, q, n):       # complex pairs (re, im)
    return (add(dia(p[0], q[0], n), sc(-1, dia(p[1], q[1], n))),
            add(dia(p[0], q[1], n), dia(p[1], q[0], n)))
def intensity(at, n):
    """Taylor coefficients of I through degree n, from the definition."""
    phi = series_XY(moments(at, n))
    zero = [0 * phi[0][0]] * (n + 1)
    Bre, Bim, P = zero[:], zero[:], phi
    k = 1
    while k <= n + 1:     # P t^(k-1) is the k-fold causal convolution
        s = Fr((-1)**(k - 1), FAC[k])
        for j in range(n + 1 - (k - 1)):
            Bre[j + k - 1] += P[0][j] * s.numerator / s.denominator
            Bim[j + k - 1] += P[1][j] * s.numerator / s.denominator
        k += 1
        # t^(k-1) P_k = t (phi <> t^(k-2) P_{k-1}), so weights use shifted degrees
        Q = ([0 * x for x in zero], [0 * x for x in zero])
        for i in range(n + 1):
            for j in range(n + 1 - i):
                w = Fr(FAC[i] * FAC[j + k - 2], FAC[i + j + k - 1])
                a, b, c, d = phi[0][i], phi[1][i], P[0][j], P[1][j]
                if (a or b) and (c or d):
                    Q[0][i + j] += (a * c - b * d) * w.numerator / w.denominator
                    Q[1][i + j] += (a * d + b * c) * w.numerator / w.denominator
        P = Q
    return add(mul(Bre, Bre, n), mul(Bim, Bim, n))
def pieces(p, q, n):
    Xm, Ym = series_XY(moments(p, n)); Xn, Yn = series_XY(moments(q, n))
    e = add(Xm, sc(-1, Xn)); u = add(Ym, sc(-1, Yn)); v = add(Ym, Yn)
    dI = add(intensity(p, n), sc(-1, intensity(q, n)))
    A = [c if j % 2 == 0 else 0 * c for j, c in enumerate(dI)]
    C1 = [dI[j + 1] if j % 2 == 0 else 0 * dI[0] for j in range(n)] + [0 * dI[0]]
    C2 = add(C1, sc(Fr(1, 2), A) if isinstance(A[0], Fr) else sc(mp.mpf(1) / 2, A), Jop(A))
    return e, u, v, dI, A, C1, C2
def bform(u, v, n):
    half = Fr(1, 2) if isinstance(u[0], Fr) else mp.mpf(1) / 2
    uv = mul(u, v, n)
    return add(sc(half, uv), Jop(uv), dia(u, v, n), sc(-1, mul(u, Jop(v), n)), sc(-1, mul(v, Jop(u), n)))
def b_rs(r, s):
    return Fr(1, 2) + Fr(1, r + s + 1) + Fr(FAC[r] * FAC[s], FAC[r + s + 1]) - Fr(1, r + 1) - Fr(1, s + 1)
def ev(a, t):
    s = mp.mpc(0)
    for c in reversed(a): s = s * t + c
    return s
def random_spectrum(k):
    xs = [Fr(rng.randint(-60, 60), 60) for _ in range(k)]
    ws = [rng.randint(1, 20) for _ in range(k)]
    W = sum(ws); mean = sum(w * x for w, x in zip(ws, xs)) / W
    xs = [(x - mean) / 2 for x in xs]
    return [(x, Fr(w, W)) for x, w in zip(xs, ws)]
def W1(p, q):
    pts = sorted(set([x for x, _ in p] + [x for x, _ in q]))
    F, tot = 0, 0
    dp = {}
    for x, w in p: dp[x] = dp.get(x, 0) + w
    for x, w in q: dp[x] = dp.get(x, 0) - w
    for a, b in zip(pts, pts[1:]):
        F += dp[a]; tot += abs(F) * (b - a)
    return tot

# ================================================================= CLAIM 1
print("Claim 1: reduction to the bilinear form (Lemmas 1 and 2)")
xi1, y1, M = iv.cosh(1) - 1, iv.sinh(1) - 1, iv.cosh(1)
def tailsum(par, n0):
    s = iv.mpf(0)
    for n in range(n0, 60):
        if n % 2 == par:
            z = sum(Fr(1, FAC[j] * FAC[n - j] * FAC[j - 1] * FAC[n - j - 1]) for j in range(1, n))
            s += iv.mpf(2)**(n - 1) * n * M**(n - 1) * iv.mpf(z.numerator) / z.denominator
    n = 60                # remaining terms: ratio below 1/2, so at most twice the first bound
    s += 2 * n * (8 * M)**(n - 1) / (iv.mpf(FAC[n]) * FAC[n - 2])
    return s
KA = 2 * xi1 + tailsum(0, 4)
KC = 3 * (2 * xi1 + xi1**2) + 3 * y1**2 + tailsum(1, 5)
K2 = KC + KA * 3 / 2
ok(1, "K_A <= 78, K_C <= 59, K_C + 1.5 K_A <= 174", le(KA, 78) and le(KC, 59) and le(K2, 174))
ok(1, "tail ratio 8M(n+1)/(n (n+1)(n-1)) < 1/2 at n = 60", lt(8 * M / (60 * iv.mpf(59)) * 61 / 60, 0.5))
ok(1, "K_A r0^2 <= 1/2 and K_2 r0^2 <= 0.0044", le(KA * R0**2, 0.5) and le(174 * R0**2, D('0.0044')))
ok(1, "|u|, |v| <= 1 on the unit disc: 2(sinh 1 - 1) <= 1", le(2 * y1, 1))
bmin = min((b_rs(r, s), r, s) for r in range(3, 61, 2) for s in range(3, 61, 2))
ok(1, "1/12 <= b_rs <= 0.65 for odd 3 <= r, s <= 59 (proof covers all), min %s at %s" % (bmin[0], bmin[1:]),
   bmin[0] >= Fr(1, 12) and all(b_rs(r, s) <= Fr(13, 20) for r in range(3, 61, 2) for s in range(3, 61, 2)))
# exact: orders (1,1), (1,2), (2,1) have the leading part stated in the proof
good = True
for _ in range(6):
    p, n = random_spectrum(4), 14
    X, Y = series_XY(moments(p, n)); phi, bar = (X, Y), (X, sc(Fr(-1), Y))
    pp = cdia(phi, phi, n)
    re = add(mul(X, pp[0], n), mul(Y, pp[1], n))
    good &= sc(-1, re) == add(sc(-1, mul(X, dia(X, X, n), n)), mul(X, dia(Y, Y, n), n),
                              sc(-2, mul(Y, dia(X, Y, n), n)))
ok(1, "third-order part of I/t equals -X(X<>X)+X(Y<>Y)-2Y(X<>Y), exact on 6 spectra", good)
worstA = worst2 = worstI = 0
good0 = True
for trial in range(40):
    p, q = random_spectrum(rng.randint(2, 7)), random_spectrum(rng.randint(2, 7))
    n = 26
    e, u, v, dI, A, C1, C2 = pieces(p, q, n)
    I = intensity(p, n)
    good0 &= all(abs(c) * FAC[j] <= 4**j for j, c in enumerate(I))
    B = bform(u, v, n)
    rA, r2 = add(A, sc(-2, e), sc(-1, mul(u, v, n))), add(C2, sc(-1, B))
    F = lambda a: [mp.mpf(c.numerator) / c.denominator if isinstance(c, Fr) else mp.mpf(c) for c in a]
    e, u, v, rA, r2 = map(F, (e, u, v, rA, r2))
    for r in (1.0, 0.5, 0.1, 0.005):
        t = mp.mpf(r) * mp.expjpi(2 * rng.random())
        S = [mp.mpf(i) / 40 for i in range(41)]
        nm = lambda a: max(abs(ev(a, s * t)) for s in S)
        DD = nm(e) + nm(u) * nm(v)
        worstA = max(worstA, nm(rA) / (r * r * DD)); worst2 = max(worst2, abs(ev(r2, t)) / (r * r * DD))
ok(1, "|I^(n)(0)| <= 4^n, exact through n = 26 on 40 spectra", good0)
ok(1, "40 random pairs, |t| in {1,.5,.1,.005}: remainder ratios %.3f <= 78, %.3f <= 174" % (worstA, worst2),
   worstA <= 78 and worst2 <= 174)

# ================================================================= CLAIM 2
print("Claim 2: data step and moment step (Lemmas 3 and 4)")
def lagr_norm(m):         # exact sum of coefficient norms of the Lagrange basis at j/m
    tot = Fr(0)
    for j in range(m + 1):
        c, den = [Fr(1)], Fr(1)
        for i in range(m + 1):
            if i != j:
                c = [(c[k - 1] * m if k else 0) - (c[k] * i if k < len(c) else 0) for k in range(len(c) + 1)]
                den *= (j - i)
        tot += sum(abs(x) for x in c) / abs(den)
    return tot
ok(2, "Lagrange coefficient norms <= (4e)^M, exact for M = 1..14",
   all(le(iv.mpf(z.numerator) / z.denominator, (4 * iv.e)**m) for m in range(1, 15) for z in [lagr_norm(m)]))
def data_ok(L):           # (4e)^M (e^-L + tail) + tail <= e^{-L/2}, logs only
    m = L // 20
    lt_ = math.log(4) + (m + 1) * math.log(4) - math.lgamma(m + 2)
    big = max(-L, lt_)
    return m >= 6 and m * math.log(4 * math.e) + big + math.log(3) <= -L / 2 - 1e-6 * L
first = next(L for L in range(200, 10**9, 20000) if data_ok(L))
ok(2, "data step holds at L = %d and at 60 larger sample values (all large L: proof)" % first,
   all(data_ok(int(first * 1.5**i)) for i in range(60)))
T = [[1], [0, 1]]
for j in range(2, 61):
    a = [0] + [2 * c for c in T[-1]]
    for i, c in enumerate(T[-2]): a[i] -= c
    T.append(a)
s2 = 1 + iv.sqrt(2)
ok(2, "Chebyshev coefficient norms <= (1+sqrt2)^j, j = 0..60", all(sum(map(abs, T[j])) <= (s2**j).b for j in range(61)))
ok(2, "2 sum_{j<=N}(1+sqrt2)^j <= 3.5 (1+sqrt2)^N constant: 2 s/(s-1) <= 3.5", le(2 * s2 / (s2 - 1), D('3.5')))
ok(2, "kernel constant: 2 * 2 * 2 pi^5/32 <= 77", le(4 * 2 * PI**5 / 32, 77))
ok(2, "3.5 N (1+sqrt2)^N <= e^{2N}: base N = 2 and step ratio 1.5 (1+sqrt2) <= e^2",
   le(7 * s2**2, iv.exp(4)) and le(D('1.5') * s2, iv.exp(2)))
good = True
for _ in range(200):
    p, q = random_spectrum(rng.randint(2, 6)), random_spectrum(rng.randint(2, 6))
    for N in (2, 5, 12, 100, 200):
        mm = max(abs(a - b) for a, b in zip(moments(p, min(N, 12)), moments(q, min(N, 12))))
        good &= float(W1(p, q)) <= 77 / N + 3.5 * (1 + 2**.5)**N * float(mm)
ok(2, "W1 inequality on 200 random pairs", good)

# ================================================================= CLAIM 3
print("Claim 3: slow growth controls u on an annulus (Lemmas 5 to 7)")
rho = iv.sqrt(1 + PI**2)
ok(3, "rectangle lies in the disc of radius 3.3", le(rho, D('3.3')))
r = D('3.3')
Hc = (6 + r) / (6 - r); area = 4 * PI
ok(3, "harmonic part: integral <= 137 G, gradient <= 87 G", le(area * Hc, 137) and le(area * 2 * Hc / (6 - r), 87))
hf = (5 + r) / (5 - r)
ok(3, "zeros at distance >= 5: <= 137, <= 87", le(area * hf, 137) and le(area * 2 * hf / (5 - r), 87))
pm = iv.log(iv.mpf(6) / 5)
ok(3, "zeros at distance < 5: <= 137, <= 87",
   le(area * (iv.log((36 + 5 * r) / 12) + D('0.5')) / pm, 137) and le(area * (1 + 5 / (36 - 5 * r)) / pm, 87))
lam = 2 * (137 + 87) * 12 * ETA / (2 * PI)
ok(3, "lambda = 856 eta bound and bad measure 28 lambda < 5/4", le(lam, 856 * ETA) and lt(28 * 856 * ETA, D('1.25')))
G = 12 * ETA * 40
ok(3, "low index: no zero within 5.9, since log(6/5.9) > 480 eta", lt(G, iv.log(6 / D('5.9'))))
gr = 2 * G * (D('5.9') + r) / (D('5.9') - r)**2
om = iv.exp(2 * gr * r) - 1
eps = om / (1 - om) * 2 / (iv.exp(D('0.5')) - 1)
ok(3, "low index: gradient <= 1.4e-4, omega0 <= 9e-4, eps <= 0.0028",
   le(gr, D('1.4e-4')) and le(om, D('9e-4')) and le(eps, D('0.0028')))
# numerical test of the 137 G and 87 G bounds, zeros placed at random in the disc
nx, ny = 160, 500
gx, gy = np.meshgrid((np.arange(nx) + .5) / nx * 2 - 1, ((np.arange(ny) + .5) / ny * 2 - 1) * math.pi)
W, dA = gx + 1j * gy, 4 * math.pi / nx / ny
w1 = w2 = 0
nr = np.random.default_rng(5)
for trial in range(60):
    k = nr.integers(1, 6)
    ze = 6 * np.sqrt(nr.random(k)) * np.exp(2j * np.pi * nr.random(k))
    if trial % 3 == 0: ze = ze / abs(ze) * (6 - 10.0**(-nr.random(k) * 3))
    g = sum(np.log(abs((36 - np.conj(z) * W) / (6 * (W - z)))) for z in ze)
    gg = abs(sum(-np.conj(z) / (36 - np.conj(z) * W) - 1 / (W - z) for z in ze))
    g0 = sum(np.log(6 / abs(z)) for z in ze)
    w1, w2 = max(w1, g.sum() * dA / g0), max(w2, gg.sum() * dA / g0)
ok(3, "60 random zero sets: integral ratios %.1f <= 137 and %.1f <= 87" % (w1, w2), w1 <= 137 and w2 <= 87)

# ================================================================= CLAIM 4
print("Claim 4: no cancellation at a common record point (Lemmas 8 and 9)")
kh = iv.mpf(1) / 21 + iv.exp(D('-115'))
e_ = D('0.0028')
kl = (1 + e_) / (1 - e_) / 4
gam = (1 + e_) / (1 - e_)
ok(4, "high-high: 1/2 - 4 kappa >= 0.3", le(D('0.3'), D('0.5') - 4 * kh))
ok(4, "low-high: 1/2 - kappa_low - (1 + 2 gamma) kappa_high >= 0.1", le(D('0.1'), D('0.5') - kl - (1 + 2 * gam) * kh))
ok(4, "low-low: (1/12 - 0.65(2 eps + eps^2))/(1+eps)^2 >= 1/20",
   le(D('0.05'), (iv.mpf(1) / 12 - D('0.65') * (2 * e_ + e_**2)) / (1 + e_)**2))
ok(4, "absorption: (2.5 + 0.0044)/(1/20 - 2 gamma^2 0.0044) <= 62",
   le(D('2.5044') / (D('0.05') - 2 * gam**2 * D('0.0044')), 62))
# Independent test: u = t^s prod(1 - t^2/z^2), log-coordinates, window [0,12], no use of the lemma's choices
def logabs(x, th, s, zs):
    t2 = np.exp(2 * (x + 1j * th))
    with np.errstate(divide='ignore'):
        return s * x + sum(np.log(abs(1 - t2 / np.exp(2 * z))) for z in zs)
def common_record(s1, z1, s2_, z2, K, th):
    x = np.linspace(0, 7, 14001)
    a, b = logabs(x, th, s1, z1), logabs(x, th, s2_, z2)
    qa, qb = a - K * x, b - K * x
    rec = (qa >= np.maximum.accumulate(qa)) & (qb >= np.maximum.accumulate(qb)) & (x >= 5.5) & (x <= 6.75)
    return x, rec
def B_quad(s1, z1, s2_, z2, x0, th):    # |B/(uv)| by Gauss quadrature on graded panels
    xs, ws = np.polynomial.legendre.leggauss(30)
    edges = [0.0] + [2.0**-j for j in range(40, 0, -1)] + [1 - 2.0**-j for j in range(2, 41)] + [1.0]
    s = np.concatenate([(b - a) / 2 * xs + (a + b) / 2 for a, b in zip(edges, edges[1:])])
    w = np.concatenate([(b - a) / 2 * ws for a, b in zip(edges, edges[1:])])
    def ratio(S, zz, sg):
        t0 = np.exp(x0 + 1j * th)
        r = np.exp(sg * np.log(S)) + 0j
        for z in zz: r = r * (1 - (S * t0)**2 / np.exp(2 * z)) / (1 - t0**2 / np.exp(2 * z))
        return r
    U, V, Vr = ratio(s, z1, s1), ratio(s, z2, s2_), ratio(np.maximum(1 - s, 1e-300), z2, s2_)
    return abs(0.5 + (w * U * V).sum() + (w * U * Vr).sum() - (w * U).sum() - (w * V).sum())
worst, found, tot = 9, 0, 0
for trial in range(60):
    s1, s2_ = 2 * int(nr.integers(50, 3000)) + 1, 2 * int(nr.integers(50, 3000)) + 1
    z1 = [complex(12 * nr.random(), 2 * math.pi * nr.random()) for _ in range(nr.integers(0, 4))]
    z2 = [complex(12 * nr.random(), 2 * math.pi * nr.random()) for _ in range(nr.integers(0, 4))]
    th = 2 * math.pi * nr.random()
    x, rec = common_record(s1, z1, s2_, z2, 20, th); tot += 1
    if rec.any():
        found += 1
        for i in nr.choice(np.flatnonzero(rec), 3): worst = min(worst, B_quad(s1, z1, s2_, z2, x[i], th))
ok(4, "synthetic slow-growth pairs: common record point on %d of %d random rays, min |B/(uv)| = %.3f >= 0.3" % (found, tot, worst),
   found == tot and worst >= 0.3)
worst = 9
for trial in range(300):                 # low index: perturbed monomials, exact multipliers
    k, l = rng.choice([3, 5, 7, 9]), rng.choice([3, 5, 7, 9])
    def pert(k):
        c = [mp.mpf(0)] * 40; c[k] = mp.mpf(1)
        js = [j for j in range(3, 40, 2) if j != k]; w = [rng.random() for _ in js]
        for j, a in zip(js, w): c[j] = mp.mpf('0.0028') * a / sum(w) * rng.choice([-1, 1])
        return c
    a, b = pert(k), pert(l); t = mp.expjpi(2 * rng.random())
    worst = min(worst, abs(ev(bform(a, b, 80), t)) / abs(ev(a, t) * ev(b, t)))
ok(4, "300 perturbed monomial pairs: min |B/(uv)| = %.4f >= 1/20" % worst, worst >= mp.mpf(1) / 20)
# real spectra: conclusion |u(t)v(t)| <= 62 sup_disc |Delta I| at |t| = 1/200
worst = 0
for trial in range(20):
    p, q = random_spectrum(4), random_spectrum(5)
    e, u, v, dI, A, C1, C2 = pieces(p, q, 24)
    t = mp.mpf(1) / 200 * mp.expjpi(2 * rng.random())
    F = lambda a: [mp.mpf(Fr(c).numerator) / Fr(c).denominator for c in a]
    u, v, dI = F(u), F(v), F(dI)
    sup = max(abs(ev(dI, mp.expjpi(mp.mpf(i) / 16))) for i in range(32))
    worst = max(worst, abs(ev(u, t) * ev(v, t)) / sup)
ok(4, "20 real pairs: |u v| / sup|Delta I| = %.2e <= 62" % worst, worst <= 62)

# ================================================================= CLAIM 5
print("Claim 5: explicit constants in the upper bound (Theorem 1)")
ok(5, "tail step 12 e^{2N} r0^N N! <= (2N+1)! : e^2 r0 <= 1 and 12 N! <= (2N+1)! for N = 2..150",
   le(iv.exp(2) * R0, 1) and all(12 * FAC[N] <= FAC[2 * N + 1] for N in range(2, 151)))
lead = 2 * 2 * 2 * 12 * 2 / iv.log(1 + ETA)     # L <= lead (1+o(1)) N log N
ok(5, "leading factor 192/log(1+eta) = %s < 2e9" % mp.nstr(lead.b, 6), lt(lead, D('2e9')))
ok(5, "78 * 2e9 < 2e11", lt(78 * D('2e9'), D('2e11')))
def chain(lN):   # smallest L (in units of N log N) not excluded, for log N = lN, all terms kept
    lr = iv.log(200); lN = iv.mpf(lN); N = iv.exp(lN)
    lb = N * lN + N * (2 + lr) + iv.log(D('1.5'))            # log 1/b_N, using N! <= N^N
    S = lb / lr
    P = (2 * iv.log(S) - iv.log(9)) / iv.log(1 + ETA) + 1
    low = lb + iv.log(2 * N) + 2 * N * (lr + 12 * P)
    return 2 * (2 * low + iv.log(65)) / (N * lN)
vals = [(l, chain(l)) for l in (200, 1000, 5000, 10**5)]
print("      L/(N log N) needed at log N =", ", ".join("%g: %s" % (l, mp.nstr(c.b, 6)) for l, c in vals))
ok(5, "full chain gives L < 2e9 N log N at log N = 200, 1000, 5000, 1e5", all(lt(c, D('2e9')) for _, c in vals))

# ================================================================= CLAIM 6
print("Claim 6: matching lower bound (Theorem 2), exact pairs")
def pair(N):
    w = Fr(1, 2**(N - 1))
    P = [(Fr(-1) + Fr(2 * j, N), w * math.comb(N, j)) for j in range(N + 1)]
    return P[0::2], P[1::2]
good = True
for N in range(4, 42, 2):
    p, q = pair(N); a, b = moments(p, N), moments(q, N)
    good &= a[:N] == b[:N] and a[N] != b[N] and a[0] == 1 and a[1] == 0 and W1(p, q) == Fr(2, N)
    good &= sorted((-x, w) for x, w in q) == sorted(q)
ok(6, "N = 4..40 even: probabilities, centered, symmetric, moments agree below N, W1 = 2/N", good)
good = True
for N in (4, 6, 8, 10, 12):
    p, q = pair(N); n = N + 8
    dI = add(intensity(p, n), sc(-1, intensity(q, n)))
    good &= all(c == 0 for c in dI[:N]) and any(dI)
    good &= sum(abs(c) for c in dI) <= Fr(4 * 4**N, FAC[N])
ok(6, "intensity coefficients agree below N, sum of the next ones <= 4*4^N/N!, N = 4..12", good)
ok(6, "tail ratio 4/(N+1) <= 1/2 for N >= 8", Fr(4, 9) <= Fr(1, 2))
seq = []
for l in (1e2, 1e4, 1e8, 1e16):       # smallest even N with 4*4^N/N! <= e^{-L}, L = l
    f = lambda N: math.lgamma(N + 1) - (N + 1) * math.log(4) - l
    lo, hi = 4, 10**18
    while hi - lo > 1:
        m = (lo + hi) // 2; lo, hi = (lo, m) if f(m) >= 0 else (m, hi)
    N = hi + hi % 2; seq.append(2 / N * l / math.log(l))
print("      (2/N) L/log L for L = 1e2, 1e4, 1e8, 1e16:", ", ".join("%.3f" % s for s in seq), "(tends to 2)")
ok(6, "the sequence increases and stays below 2", all(a < b for a, b in zip(seq, seq[1:])) and seq[-1] < 2)

# ================================================================= controls
print("Negative controls (each wrong statement must be refuted)")
ctrl = []
def control(name, refuted):
    ctrl.append(bool(refuted)); print("   [%s] %s" % ("refuted" if refuted else "NOT REFUTED", name))
control("without centering: b_11 >= 1/12 (true value %s)" % b_rs(1, 1), not b_rs(1, 1) >= Fr(1, 12))
u = [mp.mpf(0), mp.mpf(1)] + [mp.mpf(0)] * 5
control("B(t,t) nonzero", abs(ev(bform(u, u, 6), mp.mpc(0.3, 0.4))) < mp.mpf(10)**-40)
control("record exponent K = 3 is enough in Lemma 9", not le(0, D('0.5') - 4 * iv.mpf(1) / 4))
control("eta = 1e-2 is enough for Lemma 7", not lt(28 * 856 * D('0.01'), D('1.25')))
p, q = pair(8)
control("moments of the N = 8 pair agree through order 8", moments(p, 8)[8] != moments(q, 8)[8])
x, rec = common_record(3, [complex(1.0, 0.0)] , 3, [complex(6.9, 0.0)], 20, 0.3)
control("fast growing low-degree pair has a common record of exponent 20", not rec.any())

names = {1: "constants of the reduction checked with intervals, reduction tested on random spectra (proof: Lemmas 1, 2)",
         2: "constants of the data and moment steps checked, tested on random pairs (proof: Lemmas 3, 4)",
         3: "constants of the slow-growth step checked with intervals, tested on random zeros (proof: Lemmas 5 to 7)",
         4: "constants of the no-cancellation step checked, tested on synthetic and real pairs (proof: Lemmas 8, 9)",
         5: "arithmetic of the explicit constant 2e11 checked (the limit theorem rests on proof.md)",
         6: "lower-bound pairs verified exactly for the listed N (all N: proof.md)"}
print()
for c in sorted(names): print("CLAIM %d: %s  %s" % (c, "PASS" if all(results[c]) else "FAIL", names[c]))
print("CONTROLS: %s" % ("PASS" if all(ctrl) else "FAIL"))
sys.exit(0 if all(all(v) for v in results.values()) and all(ctrl) else 1)
E
cd out && (time python3 -I verify.py) > ../runs/v1.log 2>&1; cut -c1-190 ../runs/v1.log

description:
Write the checker and run it

timeout:
600000
````

### TOOL RESULT  2026-12-28T11:23:02

````
Claim 1: reduction to the bilinear form (Lemmas 1 and 2)
Traceback (most recent call last):
  File "/WORK/PC-9011110/out/verify.py", line 129, in <module>
    xi1, y1, M = iv.cosh(1) - 1, iv.sinh(1) - 1, iv.cosh(1)
                 ^^^^^^^
AttributeError: 'MPIntervalContext' object has no attribute 'cosh'. Did you mean: 'cos'?

real	0m0.124s
user	0m0.107s
sys	0m0.017s
````

### TOOL CALL Bash  2026-12-28T11:23:08

````
command:
cd /WORK/PC-9011110/out
sed -i 's|^xi1, y1, M = .*|M = (iv.e + 1 / iv.e) / 2          # cosh 1\nxi1, y1 = M - 1, (iv.e - 1 / iv.e) / 2 - 1|; s|tail ratio 8M(n+1)/(n (n+1)(n-1)) < 1/2 at n = 60|tail ratio 8M/(n(n-1)) < 1/2 from n = 60 on|' verify.py
(time python3 -I verify.py) > ../runs/v1.log 2>&1; cut -c1-190 ../runs/v1.log

description:
Fix hyperbolic constants and rerun the checker

timeout:
600000
````

### TOOL RESULT  2026-12-28T11:23:30

````
Claim 1: reduction to the bilinear form (Lemmas 1 and 2)
   [ok] K_A <= 78, K_C <= 59, K_C + 1.5 K_A <= 174
   [ok] tail ratio 8M/(n(n-1)) < 1/2 from n = 60 on
   [ok] K_A r0^2 <= 1/2 and K_2 r0^2 <= 0.0044
   [ok] |u|, |v| <= 1 on the unit disc: 2(sinh 1 - 1) <= 1
   [ok] 1/12 <= b_rs <= 0.65 for odd 3 <= r, s <= 59 (proof covers all), min 3/20 at (3, 3)
   [ok] third-order part of I/t equals -X(X<>X)+X(Y<>Y)-2Y(X<>Y), exact on 6 spectra
   [ok] |I^(n)(0)| <= 4^n, exact through n = 26 on 40 spectra
   [ok] 40 random pairs, |t| in {1,.5,.1,.005}: remainder ratios 0.589 <= 78, 0.302 <= 174
Claim 2: data step and moment step (Lemmas 3 and 4)
   [ok] Lagrange coefficient norms <= (4e)^M, exact for M = 1..14
   [ok] data step holds at L = 52100200 and at 60 larger sample values (all large L: proof)
   [ok] Chebyshev coefficient norms <= (1+sqrt2)^j, j = 0..60
   [ok] 2 sum_{j<=N}(1+sqrt2)^j <= 3.5 (1+sqrt2)^N constant: 2 s/(s-1) <= 3.5
   [ok] kernel constant: 2 * 2 * 2 pi^5/32 <= 77
   [ok] 3.5 N (1+sqrt2)^N <= e^{2N}: base N = 2 and step ratio 1.5 (1+sqrt2) <= e^2
   [ok] W1 inequality on 200 random pairs
Claim 3: slow growth controls u on an annulus (Lemmas 5 to 7)
   [ok] rectangle lies in the disc of radius 3.3
   [ok] harmonic part: integral <= 137 G, gradient <= 87 G
   [ok] zeros at distance >= 5: <= 137, <= 87
   [ok] zeros at distance < 5: <= 137, <= 87
   [ok] lambda = 856 eta bound and bad measure 28 lambda < 5/4
   [ok] low index: no zero within 5.9, since log(6/5.9) > 480 eta
   [ok] low index: gradient <= 1.4e-4, omega0 <= 9e-4, eps <= 0.0028
   [ok] 60 random zero sets: integral ratios 14.6 <= 137 and 6.7 <= 87
Claim 4: no cancellation at a common record point (Lemmas 8 and 9)
   [ok] high-high: 1/2 - 4 kappa >= 0.3
   [ok] low-high: 1/2 - kappa_low - (1 + 2 gamma) kappa_high >= 0.1
   [ok] low-low: (1/12 - 0.65(2 eps + eps^2))/(1+eps)^2 >= 1/20
   [ok] absorption: (2.5 + 0.0044)/(1/20 - 2 gamma^2 0.0044) <= 62
   [ok] synthetic slow-growth pairs: common record point on 60 of 60 random rays, min |B/(uv)| = 0.491 >= 0.3
   [ok] 300 perturbed monomial pairs: min |B/(uv)| = 0.1499 >= 1/20
   [ok] 20 real pairs: |u v| / sup|Delta I| = 2.12e-17 <= 62
Claim 5: explicit constants in the upper bound (Theorem 1)
   [ok] tail step 12 e^{2N} r0^N N! <= (2N+1)! : e^2 r0 <= 1 and 12 N! <= (2N+1)! for N = 2..150
   [ok] leading factor 192/log(1+eta) = [1920000095.99999840000007999999493338069995113, 1920000095.99999840000007999999493338069995113] < 2e9
   [ok] 78 * 2e9 < 2e11
      L/(N log N) needed at log N = 200: [1944654412.35892167701744126132851748186687584, 1944654412.35892167701744126132851748186687584], 1000: [1927966229.548345628189572504362181797106457
   [ok] full chain gives L < 2e9 N log N at log N = 200, 1000, 5000, 1e5
Claim 6: matching lower bound (Theorem 2), exact pairs
   [ok] N = 4..40 even: probabilities, centered, symmetric, moments agree below N, W1 = 2/N
   [ok] intensity coefficients agree below N, sum of the next ones <= 4*4^N/N!, N = 4..12
   [ok] tail ratio 4/(N+1) <= 1/2 for N >= 8
      (2/N) L/log L for L = 1e2, 1e4, 1e8, 1e16: 0.724, 1.124, 1.459, 1.684 (tends to 2)
   [ok] the sequence increases and stays below 2
Negative controls (each wrong statement must be refuted)
   [refuted] without centering: b_11 >= 1/12 (true value 0)
   [refuted] B(t,t) nonzero
   [refuted] record exponent K = 3 is enough in Lemma 9
   [refuted] eta = 1e-2 is enough for Lemma 7
   [refuted] moments of the N = 8 pair agree through order 8
   [refuted] fast growing low-degree pair has a common record of exponent 20

CLAIM 1: PASS  constants of the reduction checked with intervals, reduction tested on random spectra (proof: Lemmas 1, 2)
CLAIM 2: PASS  constants of the data and moment steps checked, tested on random pairs (proof: Lemmas 3, 4)
CLAIM 3: PASS  constants of the slow-growth step checked with intervals, tested on random zeros (proof: Lemmas 5 to 7)
CLAIM 4: PASS  constants of the no-cancellation step checked, t
[... 300 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:24:08

````
command:
cd /WORK/PC-9011110
cat > work/refactor.py <<'E'
import re, textwrap, sys
s = open(sys.argv[1]).read()
parts = re.split(r'\n# =+ (CLAIM \d|controls)\n', s)
head, secs = parts[0], dict(zip(parts[1::2], parts[2::2]))
ctl, tail = secs['controls'].split('\nnames = {', 1)
secs['controls'] = ctl
helpers = []
for name in ('lagr_norm','data_ok','logabs','common_record','B_quad','pair'):
    for k in secs:
        m = re.search(r'^def %s\(.*?(?=^\S)' % name, secs[k], re.S | re.M)
        if m:
            helpers.append(m.group(0)); secs[k] = secs[k].replace(m.group(0), ''); break
    else: raise SystemExit('missing ' + name)
head = head.replace('rng = random.Random(20261228)\nresults = {}', 'results, ctrl = {}, []')
out = head + '\n\n# ---------------------------------------------------------------- helpers\n' + ''.join(helpers)
seed = 'rng, nr = random.Random(20261228), np.random.default_rng(5)\n'
for i in range(1, 7):
    out += '\ndef claim%d():\n' % i + textwrap.indent('global rng\n' + seed + secs['CLAIM %d' % i].strip('\n') + '\n', '    ')
out += '\ndef controls():\n' + textwrap.indent(secs['controls'].replace('ctrl = []\n', '').strip('\n') + '\n', '    ')
out += '\nnames = {' + tail.split('\nprint()\n')[0] + '''

SECTIONS = [claim1, claim2, claim3, claim4, claim5, claim6, controls]
def run(i):              # one section, its output captured so that the order is fixed
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): SECTIONS[i]()
    return buf.getvalue(), dict(results).get(i + 1), list(ctrl)
def main():
    jobs = int(sys.argv[2]) if len(sys.argv) == 3 and sys.argv[1] == "--jobs" else 1
    if jobs > 1:
        with multiprocessing.Pool(jobs) as pool: res = pool.map(run, range(7), chunksize=1)
    else: res = [run(i) for i in range(7)]
    good = []
    for text, _, _ in res: print(text, end="")
    print()
    for c in range(1, 7):
        good.append(bool(res[c - 1][1]) and all(res[c - 1][1]))
        print("CLAIM %d: %s  %s" % (c, "PASS" if good[-1] else "FAIL", names[c]))
    good.append(len(res[6][2]) == 6 and all(res[6][2]))
    print("CONTROLS: %s" % ("PASS" if good[-1] else "FAIL"))
    sys.exit(0 if all(good) else 1)
if __name__ == "__main__":
    main()
'''
out = out.replace('import math, random, sys', 'import contextlib, io, math, multiprocessing, random, sys')
out = out.replace('kernel constant: 2 * 2 * 2 pi^5/32 <= 77', 'kernel constant: 4 * 2 pi^5/32 <= 77')
out = out.replace('Run: python3 -I verify.py   (needs numpy and mpmath)', 'Run: python3 -I verify.py   (needs numpy and mpmath)\nOptional: --jobs 7 runs the seven sections in parallel with the same output.')
up = 'def up(x, d=0):          # upper endpoint, rounded up, as text\n    q = 10**d; return "%.*f" % (d, float(mp.ceil(mp.make_mpf(iv.mpf(x)._mpi_[1]) * q) / q))\n'
out = out.replace('def lt(a, b):', up + 'def lt(a, b):')
out = out.replace('mp.nstr(lead.b, 6)', 'up(lead)').replace('mp.nstr(c.b, 6)', 'up(c)')
open(sys.argv[1], 'w').write(out)
E
cp out/verify.py work/verify_v1.py; python3 -I work/refactor.py out/verify.py
cat > out/src/end_to_end.py <<'E'
#!/usr/bin/env python3
"""Exploratory test of the final statement, no code shared with verify.py or the proof.
B solves the Volterra problem through its Laplace transform: 1 - exp(-F(s)) with F = sum w/(s + i x).
B is computed from the Taylor recursion t B' type identity: with G = exp(-F), G' = -F' G.
In time domain this reads t g(t) = -(t phi) * (delta + g), B = -g, solved for Taylor coefficients.
Prints d, L and d L/log L for asymmetric pairs that share many moments, and for random pairs."""
import random, sys
from mpmath import mp, mpf, mpc, factorial, log
mp.dps = 120
rnd = random.Random(7)
def field(at, n):
    # t g = -(t phi) - (t phi)*g . f_j, g_j are derivatives at 0 (g = sum g_j t^j/j!)
    f = [sum(w * mpc(0, -x)**j for x, w in at) for j in range(n + 1)]
    h = [j * f[j - 1] if j else mpc(0) for j in range(n + 2)]       # derivatives of t phi
    g = []
    for m in range(n + 1):        # degree m+1: (t g)^(m+1) = (m+1) g_m, (h*g)^(m+1) = sum h_i g_{m-i}
        g.append(-(h[m + 1] + sum(h[i] * g[m - i] for i in range(1, m + 1))) / (m + 1))
    return [-x for x in g]
def sup_dI(p, q, n=90):
    b, c = field(p, n), field(q, n)
    best = mpf(0)
    for k in range(41):
        t = mpf(k) / 40
        B = sum(x * t**j / factorial(j) for j, x in enumerate(b)); C = sum(x * t**j / factorial(j) for j, x in enumerate(c))
        best = max(best, abs(abs(B)**2 - abs(C)**2))
    return best
def W1(p, q):
    ev = sorted([(x, w) for x, w in p] + [(x, -w) for x, w in q]); F = tot = mpf(0)
    for (a, w), (b, _) in zip(ev, ev[1:]):
        F += w; tot += F.__abs__() * (b - a)
    return tot
def dist(p, q): return min(W1(p, q), W1(p, [(-x, w) for x, w in q]))
def shared(n):      # weights of the divided difference on n+1 random nodes, split by sign, recentred
    xs = sorted(mpf(rnd.uniform(-1, 1)) for _ in range(n + 1))
    c = []
    for i, x in enumerate(xs):
        z = mpf(1)
        for j, y in enumerate(xs):
            if j != i: z *= (x - y)
        c.append(1 / z)
    P = [(x, a) for x, a in zip(xs, c) if a > 0]; Q = [(x, -a) for x, a in zip(xs, c) if a < 0]
    s = sum(a for _, a in P); m = sum(x * a for x, a in P) / s
    return [((x - m) / 2, a / s) for x, a in P], [((x - m) / 2, a / s) for x, a in Q]
def rand(k):
    xs = [mpf(rnd.uniform(-1, 1)) for _ in range(k)]; w = [mpf(rnd.random()) for _ in range(k)]; s = sum(w)
    m = sum(a * b for a, b in zip(xs, w)) / s
    return [((x - m) / 2, a / s) for x, a in zip(xs, w)]
worst = 0
for n in [int(a) for a in sys.argv[1:]]:
    top = (0, 0, 0)
    for _ in range(12):
        p, q = shared(n) if n else (rand(4), rand(5))
        L = -log(sup_dI(p, q)); d = dist(p, q)
        if L > 3: top = max(top, (float(d * L / log(L)), float(d), float(L)))
    print("shared moments below %2d: largest d L/log L = %.3f (d = %.4f, L = %.1f)" % ((n,) + top))
E
cd out
(time python3 -I verify.py --jobs 7) > ../runs/v2.log 2>&1 &
for g in "0 2 3 4 5 6 8" "12 16" "20 24" "30"; do timeout 100 python3 -I src/end_to_end.py $g > ../runs/e2e_${g// /_}.log 2>&1 & done
wait; grep -vc '\[ok\]' ../runs/v2.log; grep -E "FAIL|Error|CLAIM|CONTROLS|NOT|real|L/|leading" ../runs/v2.log | cut -c1-170; cat ../runs/e2e_*.log | tail -30; date -u

description:
Split checker into parallel sections and run it with an end-to-end test

timeout:
180000
````

### TOOL RESULT  2026-12-28T11:24:23

````
[1]   Done                    ( time python3 -I verify.py --jobs 7 ) > ../runs/v2.log 2>&1
[2]   Done                    timeout 100 python3 -I src/end_to_end.py $g > ../runs/e2e_${g// /_}.log 2>&1
[3]   Done                    timeout 100 python3 -I src/end_to_end.py $g > ../runs/e2e_${g// /_}.log 2>&1
[4]-  Done                    timeout 100 python3 -I src/end_to_end.py $g > ../runs/e2e_${g// /_}.log 2>&1
[5]+  Done                    timeout 100 python3 -I src/end_to_end.py $g > ../runs/e2e_${g// /_}.log 2>&1
27
   [ok] 20 real pairs: |u v| / sup|Delta I| = 8.34e-18 <= 62
   [ok] leading factor 192/log(1+eta) = 1920000096 < 2e9
      L/(N log N) needed at log N = 200: 1944654413, 1000: 1927966230, 5000: 1922209118, 100000: 1920168043
      (2/N) L/log L for L = 1e2, 1e4, 1e8, 1e16: 0.724, 1.124, 1.459, 1.684 (tends to 2)
CLAIM 1: PASS  constants of the reduction checked with intervals, reduction tested on random spectra (proof: Lemmas 1, 2)
CLAIM 2: PASS  constants of the data and moment steps checked, tested on random pairs (proof: Lemmas 3, 4)
CLAIM 3: PASS  constants of the slow-growth step checked with intervals, tested on random zeros (proof: Lemmas 5 to 7)
CLAIM 4: PASS  constants of the no-cancellation step checked, tested on synthetic and real pairs (proof: Lemmas 8, 9)
CLAIM 5: PASS  arithmetic of the explicit constant 2e11 checked (the limit theorem rests on proof.md)
CLAIM 6: PASS  lower-bound pairs verified exactly for the listed N (all N: proof.md)
CONTROLS: PASS
real	0m15.050s
shared moments below  0: largest d L/log L = 0.644 (d = 0.2341, L = 3.2)
shared moments below  2: largest d L/log L = 0.868 (d = 0.3147, L = 3.2)
shared moments below  3: largest d L/log L = 0.742 (d = 0.1936, L = 7.9)
shared moments below  4: largest d L/log L = 0.685 (d = 0.1715, L = 8.6)
shared moments below  5: largest d L/log L = 0.520 (d = 0.0936, L = 15.1)
shared moments below  6: largest d L/log L = 0.545 (d = 0.0957, L = 15.6)
shared moments below  8: largest d L/log L = 0.452 (d = 0.0609, L = 23.4)
shared moments below 12: largest d L/log L = 0.334 (d = 0.0294, L = 42.6)
shared moments below 16: largest d L/log L = 0.207 (d = 0.0149, L = 56.2)
shared moments below 20: largest d L/log L = 0.290 (d = 0.0165, L = 75.9)
shared moments below 24: largest d L/log L = 0.415 (d = 0.0201, L = 93.6)
shared moments below 30: largest d L/log L = 0.309 (d = 0.0119, L = 125.4)
Mon Dec 28 11:24:23 UTC 2026
````

## ASSISTANT  2026-12-28T11:24:51

The end-to-end values of d·L/log L stay below 1 in all of these families. That is consistent with the theorem, though it is only a test. Next I'll write the full proof.

### TOOL CALL Bash  2026-12-28T11:26:50

````
command:
cd /WORK/PC-9011110/out
cat > proof.md <<'E'
# One nuclear forward intensity trace has the resolution order of the complex field

## 0. Statement

$\mu,\nu$ are Borel probabilities on $[-1,1]$ with mean zero. For $0\le t\le1$ let $\phi_\mu(t)=\int e^{-ixt}d\mu(x)$, $B_\mu=\sum_{k\ge1}\frac{(-1)^{k-1}}{k!}\phi_\mu^{*k}$ with causal convolution, and $I_\mu=|B_\mu|^2$. Let $\check\nu$ be the reflection of $\nu$ in zero, $d(\mu,\nu)=\min\{W_1(\mu,\nu),W_1(\mu,\check\nu)\}$, and
$$\Omega(\epsilon)=\sup\{d(\mu,\nu):\ \sup_{[0,1]}|I_\mu-I_\nu|\le\epsilon\},\qquad L=\log(1/\epsilon).$$
Write $m_j(\mu)=\int x^jd\mu$. All logarithms are natural.

**Theorem 1 (upper bound, the question).** There is $L_0$ such that $\Omega(e^{-L})\le 2\cdot10^{11}\,\frac{\log L}{L}$ for all $L\ge L_0$. So the answer to the question is yes.

**Theorem 2 (lower bound).** $\liminf_{L\to\infty}\Omega(e^{-L})\,\frac{L}{\log L}\ge2$. The pairs are those of the proposers (issue 11110). Only the constant is written out here.

**Theorem 3 (moments from intensity).** There is $N_0$ such that for every $N\ge N_0$ and all admissible $\mu,\nu$ the bound $\sup_{[0,1]}|I_\mu-I_\nu|\le\exp(-2\cdot10^9N\log N)$ implies that, for $\nu'=\nu$ or for $\nu'=\check\nu$, one has $|m_j(\mu)-m_j(\nu')|<e^{-2N}$ for all $0\le j\le N$.

The constants are not optimized. $L_0$ and $N_0$ are absolute but are not computed.

**Plan.** The problem reduces to a bilinear form $\mathcal B(u,v)$ of two odd power series (sections 1, 2, due to the proposers in coefficient norms, done here pointwise on complex segments). The danger is cancellation in $\mathcal B(u,v)$. We find a scale $|t|\ge N^{-C}$ at which both series grow almost like pure powers. There a rising sun argument gives a complex point $t$ at which both series have a record along the segment $[0,t]$. At such a point $\mathcal B(u,v)(t)$ cannot cancel and the remainder is relatively small.

## 1. Notation and size of the series

All time functions extend to entire functions of $t\in\mathbb C$. Write $\phi_\mu=X_\mu+iY_\mu$ with $X_\mu(t)=\int\cos(xt)d\mu$ and $Y_\mu(t)=-\int\sin(xt)d\mu$. These have real Taylor coefficients, $X_\mu$ is even, $Y_\mu$ is odd, $X_\mu(0)=1$, and $Y_\mu=O(t^3)$ since the mean is zero. Let $\overline{\phi_\mu}=X_\mu-iY_\mu$ (as entire functions) and $\overline{B_\mu}$ the same series as $B_\mu$ in $\overline{\phi_\mu}$. Then $I_\mu=B_\mu\overline{B_\mu}$ is entire and agrees with $|B_\mu|^2$ for real $t$. Put
$$e=X_\mu-X_\nu,\quad u=Y_\mu-Y_\nu,\quad v=Y_\mu+Y_\nu .$$
Replacing $\nu$ by $\check\nu$ keeps $e$ and exchanges $u$ and $v$. With $\Delta I=I_\mu-I_\nu$ let $A$ be the even part of $\Delta I$ and $tC_1(t)$ its odd part. Let
$$(f\diamond g)(t)=\int_0^1f(st)g((1-s)t)\,ds,\qquad (Jf)(t)=\int_0^1f(st)\,ds .$$

For fixed $t\ne0$ and entire $f$ let $\|f\|=\|f\|_t=\sup_{0\le s\le1}|f(st)|$ be the norm on the segment $[0,t]$. Let $r=|t|\le1$. Then
$$\|X_\mu-1\|\le\cosh r-1\le\xi r^2,\quad \|X_\mu\|\le M,\quad \|Y_\mu\|\le\sinh r-r\le y\,r^3,\tag{1.1}$$
with $M=\cosh1$, $\xi=\cosh1-1$, $y=\sinh1-1$. In particular $\|u\|,\|v\|\le2y\le1$. Put $D=\|e\|+\|u\|\|v\|$.

For $k\ge1$ define the multilinear map
$$T_k(f_1,\dots,f_k)(t)=\int_{s_i\ge0,\ \sum s_i=1}\prod_i f_i(s_it)\,ds_1\cdots ds_{k-1}.$$
The simplex has volume $1/(k-1)!$, so $\|T_k(f_1,\dots,f_k)\|\le\frac1{(k-1)!}\prod\|f_i\|$. Also $T_1f=f$ and $T_2(f,g)=f\diamond g$. Scaling the convolution integral gives $f_1*\cdots*f_k=t^{k-1}T_k(f_1,\dots,f_k)$, first for real $t>0$ and then as entire functions. Hence
$$I_\mu=\sum_{j,k\ge1}\frac{(-1)^{j+k}}{j!\,k!}\,t^{j+k-2}\,T_j(\phi_\mu,\dots,\phi_\mu)\,T_k(\overline{\phi_\mu},\dots,\overline{\phi_\mu}).\tag{1.2}$$

## 2. Reduction to a bilinear form

**Lemma 1.** For $0<|t|=r\le1$, in the norm on $[0,t]$,
$$\|A-2e-uv\|\le K_Ar^2D,\qquad \|C_1+(1+2J)e-u\diamond v+uJv+vJu\|\le K_Cr^2D,$$
with $K_A\le78$ and $K_C\le59$.

*Proof.* Insert $\phi=X+iY$ in (1.2) and expand each slot. A term with $n=j+k$ slots of which $q$ carry $Y$ has parity $(-1)^{n-2+q}$ in $t$. If $q=\alpha+\beta$ with $\alpha$ of the $Y$ slots in $T_j$ and $\beta$ in $T_k$, the term has the factor $i^{\alpha}(-i)^{\beta}$ and the matching term of the pair $(k,j)$ has the factor $(-i)^\alpha i^\beta$ (for $j=k$ match inside the pair, by commuting the two factors). The two factors add up to zero when $q$ is odd. So only even $q$ remain. Hence $A$ collects the even $n$ and $tC_1$ the odd $n$.

*One slot pattern.* Take a pattern with $p$ slots $X$ and $q$ slots $Y$, $q$ even, $p+q=n$, and take the difference between $\mu$ and $\nu$. Change the $X$ slots one at a time, with $Y_\mu$ in the $Y$ slots. This costs at most $p\|e\|M^{n-1}$ (note $\|Y\|\le1\le M$). Then the $X$ slots carry $X_\nu$ and the $Y$ slots change from $Y_\mu=(v+u)/2$ to $Y_\nu=(v-u)/2$. Expanding, this difference is $2^{-q}\sum_S(1-(-1)^{|S|})(\dots)$ where $S$ is the set of slots that carry $u$. Only odd $|S|$ survive. As $q$ is even, both $u$ and $v$ then occur. There are $2^{q-1}$ such sets when $q\ge2$, each with factor $2$, and $\|u\|,\|v\|\le1$, so the cost is at most $M^{p}\|u\|\|v\|$. Together one pattern costs at most $nM^{n-1}D$, times the norm $\frac1{(j-1)!(k-1)!}$ of the multilinear form.

*Terms with $n\ge4$.* There are $2^{n-1}$ patterns with $q$ even. So all even $n\ge4$ contribute to $A$ at most
$$D\sum_{n\ge4,\ n\text{ even}}r^{n-2}\sum_{j+k=n}\frac{2^{n-1}nM^{n-1}}{j!\,k!\,(j-1)!\,(k-1)!},$$
and here $r^{n-2}\le r^2$. The odd $n\ge5$ contribute to $C_1$ the same expression with $r^{n-3}\le r^2$.

*Term $n=2$.* It is $\phi\overline\phi=X^2+Y^2$. Its difference is $e(X_\mu+X_\nu)+uv=2e+uv+e(X_\mu+X_\nu-2)$, and the last part is at most $2\xi r^2\|e\|$.

*Terms $n=3$.* The pairs $(1,2)$ and $(2,1)$, divided by $t$, give $-\frac12[\phi(\overline\phi\diamond\overline\phi)+\overline\phi(\phi\diamond\phi)]=-X(X\diamond X)+X(Y\diamond Y)-2Y(X\diamond Y)$. Take differences.
- $X(X\diamond X)$. Changing one slot at a time gives $e(X_\mu\diamond X_\mu)+X_\nu(e\diamond X_\mu)+X_\nu(X_\nu\diamond e)$. Replacing the remaining $X$ by $1$ gives $e+2Je$, with error at most $3\|e\|((1+\xi r^2)^2-1)\le3(2\xi+\xi^2)r^2\|e\|$.
- $Y\diamond Y$ has difference $\frac14[(v+u)\diamond(v+u)-(v-u)\diamond(v-u)]=u\diamond v$, since $\diamond$ is commutative. The rest $(X-1)(Y\diamond Y)$ has difference at most $\|e\|y^2r^6+\xi r^2\|u\|\|v\|$.
- $2Y(1\diamond Y)=2YJY$ has difference $\frac12[(v+u)(Jv+Ju)-(v-u)(Jv-Ju)]=uJv+vJu$. The rest $2Y((X-1)\diamond Y)$ has difference at most $2\|e\|y^2r^6+2\xi r^2\|u\|\|v\|$.

So one may take
$$K_A=2\xi+\sum_{n\ge4\text{ even}}\sum_{j+k=n}\frac{2^{n-1}nM^{n-1}}{j!k!(j-1)!(k-1)!},\quad K_C=3(2\xi+\xi^2)+3y^2+\sum_{n\ge5\text{ odd}}\sum_{j+k=n}\frac{2^{n-1}nM^{n-1}}{j!k!(j-1)!(k-1)!}.$$
(The coefficient $3\xi$ of $\|u\|\|v\|$ is below $3(2\xi+\xi^2)$.) Interval arithmetic gives $K_A\le78$, $K_C\le59$. For the tail use $\sum_{j+k=n}\frac1{j!k!(j-1)!(k-1)!}\le\frac{2^n}{n!}\cdot\frac{2^{n-2}}{(n-2)!}$. $\square$

**Lemma 2.** Let $C_2=C_1+(\tfrac12+J)A$ and $\mathcal B(u,v)=\tfrac12uv+J(uv)+u\diamond v-uJv-vJu$. For $0<|t|=r\le1$, $|C_2(t)-\mathcal B(u,v)(t)|\le K_2r^2D$ with $K_2=K_C+\frac32K_A\le174$. On monomials, $\mathcal B(t^k,t^l)=b_{kl}t^{k+l}$ with
$$b_{kl}=\frac12+\frac1{k+l+1}+\frac{k!\,l!}{(k+l+1)!}-\frac1{k+1}-\frac1{l+1},\qquad \frac1{12}\le b_{kl}\le0.65\quad(k,l\ge3\text{ odd}).$$

*Proof.* $(\frac12+J)(2e+uv)=(1+2J)e+\frac12uv+J(uv)$, so the $e$ terms cancel. The operator $\frac12+J$ has norm at most $\frac32$. The multipliers follow from $\int_0^1s^k(1-s)^lds=\frac{k!l!}{(k+l+1)!}$. If $k=l=3$ then $b_{33}=\frac3{20}$. Otherwise one index is at least $5$ and $b_{kl}>\frac12-\frac14-\frac16=\frac1{12}$. Upper bound: $b_{kl}\le\frac12+\frac17+\frac1{140}=0.65$, because $\frac{k!l!}{(k+l+1)!}$ decreases in each index. $\square$

Lemmas 1 and 2 are pointwise. For a disc $|t|\le r$ write $M_f(r)=\max_{|t|\le r}|f|=\max_{|t|=r}|f|$. Applying Lemma 1 to every $t$ in the disc gives
$$M_{A-2e-uv}(r)\le K_Ar^2\,(M_e(r)+M_u(r)M_v(r)).\tag{2.1}$$

## 3. From the data to the unit disc, and from moments to $W_1$

**Lemma 3.** There is $L_1$ such that for $L\ge L_1$ the bound $\sup_{[0,1]}|\Delta I|\le e^{-L}$ implies $|A(t)|\le e^{-L/2}$, $|C_1(t)|\le e^{-L/2}$ and $|C_2(t)|\le\frac52e^{-L/2}$ for all $|t|\le1$.

*Proof.* The coefficient of $t^{n}$ in $\phi^{*k}$ is a sum over $j_1+\dots+j_k=n-k+1$ of $\prod(-i)^{j_i}m_{j_i}/n!$. There are $\binom n{k-1}$ terms, so $|B_\mu^{(n)}(0)|\le\sum_k\binom n{k-1}/k!\le2^n$. By the product rule $|I_\mu^{(n)}(0)|\le\sum_i\binom ni2^n=4^n$. Thus $|\Delta I^{(n)}(0)|\le2\cdot4^n$.

Let $m=\lfloor L/20\rfloor\ge6$ and let $p$ be the Taylor polynomial of $\Delta I$ of degree $m$. The sum of moduli of the later coefficients is at most $\tau=4\cdot4^{m+1}/(m+1)!$, since the ratio of consecutive bounds is at most $4/(m+2)\le\frac12$. So $|p(j/m)|\le e^{-L}+\tau$ for $0\le j\le m$. The Lagrange basis polynomial $\prod_{i\ne j}\frac{mx-i}{j-i}$ has coefficient norm (sum of moduli) at most $\frac{(2m)^m}{j!(m-j)!}$. The sum over $j$ is $(4m)^m/m!\le(4e)^m$, with $e=\exp(1)$ here. Hence the coefficient norm of $\Delta I$ is at most $(4e)^m(e^{-L}+\tau)+\tau$. Now $(4e)^m\le e^{0.12L}$ and $\log\tau\le-(1+o(1))\frac L{20}\log L$, so this is at most $e^{-L/2}$ for large $L$.

Therefore $|\Delta I|\le e^{-L/2}$ on the closed unit disc. The even part $A$ and the odd part $tC_1$ satisfy the same bound. On $|t|=1$ this gives $|C_1|\le e^{-L/2}$, and the maximum principle extends it to the disc. Finally $|C_2|\le|C_1|+\frac12|A|+\sup|A|$. $\square$

**Lemma 4.** For probabilities $\mu,\nu$ on $[-1,1]$ and $N\ge2$,
$$W_1(\mu,\nu)\le\frac{77}N+3.5\,(1+\sqrt2)^N\max_{0\le j\le N}|m_j(\mu)-m_j(\nu)| .$$
Consequently, if $W_1(\mu,\nu)>78/N$ then $|m_j(\mu)-m_j(\nu)|\ge e^{-2N}$ for some $j\le N$.

*Proof.* By duality $W_1=\sup\int f\,d(\mu-\nu)$ over $1$-Lipschitz $f$ with $f(0)=0$, so $|f|\le1$. The function $g(\theta)=f(\cos\theta)$ is even, $2\pi$-periodic and $1$-Lipschitz. Let $k=\lfloor N/2\rfloor+1$ and let $\kappa$ be $(\sin(k\theta/2)/\sin(\theta/2))^4$ divided by its integral over $[-\pi,\pi]$. This is a nonnegative even trigonometric polynomial of degree $2k-2\le N$. So $g*\kappa=P(\cos\theta)$ with an algebraic polynomial $P$ of degree at most $N$, $|P|\le1$ on $[-1,1]$, and $|f-P|\le\int|\theta|\kappa(\theta)d\theta$. Since $|\sin(\theta/2)|\ge|\theta|/\pi$, the quotient is at most $\min(k,\pi/|\theta|)$, and
$$\int_{-\pi}^{\pi}|\theta|\min(k,\pi/|\theta|)^4d\theta\le2\Big(k^4\frac{\pi^2}{2k^2}+\pi^4\frac{k^2}{2\pi^2}\Big)=2\pi^2k^2 .$$
For $|\theta|\le\pi/k$ one has $|\sin(k\theta/2)|\ge k|\theta|/\pi$ and $|\sin(\theta/2)|\le|\theta|/2$, so the unnormalized integral is at least $\frac{2\pi}k(\frac{2k}\pi)^4=\frac{32k^3}{\pi^3}$. Hence $|f-P|\le\frac{2\pi^5}{32k}\le\frac{\pi^5}{8N}$, and $\int(f-P)d(\mu-\nu)\le\frac{\pi^5}{4N}\le\frac{77}N$.

Write $P=\sum_{j\le N}a_jT_j$ with Chebyshev polynomials. Then $|a_j|\le2$. The recursion $T_{j+1}=2xT_j-T_{j-1}$ shows that the sum of moduli of the coefficients of $T_j$ is at most $(1+\sqrt2)^j$ (it is at most $c_j$ with $c_0=c_1=1$, $c_{j+1}=2c_j+c_{j-1}$, and $1+\sqrt2$ solves $z^2=2z+1$). So the coefficients of $P$ have sum of moduli at most $2\sum_{j\le N}(1+\sqrt2)^j\le\frac{2(1+\sqrt2)}{\sqrt2}(1+\sqrt2)^N\le3.5(1+\sqrt2)^N$. This proves the inequality.

If all differences are below $e^{-2N}$ then $W_1\le\frac{77}N+3.5(1+\sqrt2)^Ne^{-2N}\le\frac{78}N$, because $3.5N(1+\sqrt2)^N\le e^{2N}$ for $N\ge2$. (It holds at $N=2$. From $N$ to $N+1$ the left side grows by at most $1.5(1+\sqrt2)<e^2$.) $\square$

## 4. Sizes, and a window of slow growth

Fix
$$r_0=\tfrac1{200},\quad x_0=\log r_0,\quad \eta=10^{-7},\quad K=20,\qquad b_N=\tfrac23e^{-2N}\frac{r_0^N}{N!}.$$
Then $K_Ar_0^2\le\frac12$ and $K_2r_0^2\le0.0044$. For $f\in\{u,v\}$, not identically zero, let $\Lambda_f(x)=\log M_f(e^x)$. By Hadamard's three circles theorem $\Lambda_f$ is convex. Since $f=O(t^3)$, the function $f/t^3$ is entire and $\Lambda_f(x)-3x$ is nondecreasing. So all one-sided derivatives of $\Lambda_f$ are at least $3$. By (1.1), $\Lambda_f(0)\le0$.

**Lemma 5.** Let $L\ge L_1$, $\sup_{[0,1]}|\Delta I|\le e^{-L}$ and $N\ge2$. Suppose that for each of $\nu'=\nu$ and $\nu'=\check\nu$ there is $j\le N$ with $|m_j(\mu)-m_j(\nu')|\ge e^{-2N}$. Then one of the following holds.
- (i) $L\le2\log(2/b_N)$.
- (ii) $M_u(r_0)\ge b_N$ and $M_v(r_0)\ge b_N$. Moreover $M_u(r),M_v(r)\ge\frac{b_N}{2N}r^{2N}$ for all $0<r\le1$.

In case (ii) put $S=\log(1/b_N)/\log200$ and $P=\lfloor\log(S^2/9)/\log(1+\eta)\rfloor+1$. Then there is $a$ with $x_0-12P\le a\le x_0-12$ such that for both $f=u$ and $f=v$, with $\sigma_f$ the right derivative of $\Lambda_f$ at $a$,
$$\sigma_f(x-a)\le\Lambda_f(x)-\Lambda_f(a)\le(1+\eta)\sigma_f(x-a)\qquad(a\le x\le a+12).\tag{4.1}$$

*Proof.* *Sizes.* The Taylor coefficient of $e$ at an even $j$ is $\pm(m_j(\mu)-m_j(\nu))/j!$. At an odd $j$ the coefficients of $u$ and $v$ are $\pm(m_j(\mu)-m_j(\nu))/j!$ and $\pm(m_j(\mu)+m_j(\nu))/j!$. The last one is the difference for $\check\nu$. For even $j$ the differences for $\nu$ and $\check\nu$ agree. Let $j_1,j_2\le N$ be the two indices in the hypothesis.

If both are odd, $u$ has a coefficient of modulus at least $e^{-2N}/N!$ at $j_1$ and $v$ one at $j_2$. By Cauchy's estimate $M_u(r_0),M_v(r_0)\ge e^{-2N}r_0^N/N!\ge b_N$.

If one is even, then $M_e(r_0)\ge e^{-2N}r_0^N/N!=\frac32b_N$. By (2.1) and $K_Ar_0^2\le\frac12$, $2M_e\le M_A+M_uM_v+\frac12(M_e+M_uM_v)$ at $r_0$, so $\frac32M_e\le e^{-L/2}+\frac32M_uM_v$. If $e^{-L/2}\ge\frac12M_e$, then $e^{-L/2}\ge\frac34b_N\ge\frac12b_N$, which is (i). Otherwise $M_uM_v\ge\frac23M_e\ge b_N$, and since both factors are at most one, each is at least $b_N$.

*Small radii.* The coefficients of $f$ satisfy $|f_j|\le2/j!$. Then $\sum_{j>2N}|f_j|r_0^j\le\frac{4r_0^{2N}}{(2N+1)!}\le\frac{b_N}2$. Indeed the last inequality is $12\,(e^2r_0)^NN!\le(2N+1)!$, and $e^2r_0<1$, $12N!\le(2N+1)!$ for $N\ge2$ (true at $N=2$, and the right side grows faster). So $\sum_{j\le2N}|f_j|r_0^j\ge\frac{b_N}2$. Only odd $j$ with $3\le j\le2N$ occur, fewer than $N$ of them. So some $j\le2N$ has $|f_j|\ge|f_j|r_0^j\ge\frac{b_N}{2N}$. Cauchy's estimate gives $M_f(r)\ge|f_j|r^j\ge\frac{b_N}{2N}r^{2N}$.

*Window.* By convexity the left derivative of $\Lambda_f$ at $x_0$ is at most $\frac{\Lambda_f(0)-\Lambda_f(x_0)}{-x_0}\le\frac{\log(1/b_N)}{\log200}=S$. Let $a_i=x_0-12(i+1)$ for $0\le i<P$. Write $n_f^\pm$ for the one-sided derivatives. Suppose that for every $i<P$ some $f$ has $n_f^-(a_i+12)>(1+\eta)n_f^+(a_i)$. For the other function the same holds with factor $1$ in place of $1+\eta$. Since $n_f^-\le n_f^+$, the products multiply up and $S^2\ge n_u^-(x_0)n_v^-(x_0)\ge(1+\eta)^Pn_u^+(a_{P-1})n_v^+(a_{P-1})\ge9(1+\eta)^P$. This contradicts the choice of $P$. So for some $a=a_i$ both functions satisfy $n_f^-(a+12)\le(1+\eta)n_f^+(a)$, and convexity gives (4.1). $\square$

## 5. Near-power behaviour on the window

From here on $a$ is as in Lemma 5, $c=a+6$, and $f\in\{u,v\}$, $\sigma=\sigma_f\ge3$. We use $w=x+i\theta=\log t$. The function $f(e^w)$ is entire in $w$ and $2\pi i$-periodic. On the strip $a\le x\le a+12$ put
$$g_f(w)=12\eta\sigma-h_f(w),\qquad h_f(w)=\log|f(e^w)|-\Lambda_f(a)-\sigma(x-a).$$
By (4.1), $h_f\le\Lambda_f(x)-\Lambda_f(a)-\sigma(x-a)\le12\eta\sigma$, so $g_f\ge0$. Again by (4.1), on every vertical line the maximum of $h_f$ is at least $0$. So there is $w_0$ with $\mathrm{Re}\,w_0=c$ and $g_f(w_0)\le G:=12\eta\sigma$.

**Lemma 6.** $\displaystyle\int_0^{2\pi}\!\!\int_{c-1}^{c+1}g_f\,dx\,d\theta\le137\,G$ and $\displaystyle\int_0^{2\pi}\!\!\int_{c-1}^{c+1}|\nabla g_f|\,dx\,d\theta\le87\,G$.

*Proof.* By periodicity we may integrate over the rectangle $Q=\{|x-c|\le1,\ |\theta-\mathrm{Im}\,w_0|\le\pi\}$. Its area is $4\pi$ and it lies in the disc of radius $\sqrt{1+\pi^2}\le\rho:=3.3$ about $w_0$. Move $w_0$ to the origin and let $R=6$. The open disc $U$ of radius $6$ lies in the strip. Let $\zeta_1,\dots,\zeta_m$ be the zeros of $f(e^w)$ in $U$ with multiplicity (finitely many). Put
$$p_\zeta(w)=\log\left|\frac{36-\bar\zeta w}{6(w-\zeta)}\right|,\qquad H=g_f-\sum_jp_{\zeta_j}.$$
Each $p_\zeta$ is positive in $U$, vanishes on $\partial U$ and has the same singularity at $\zeta$ as $g_f$. So $H$ is harmonic in $U$. Its lower limits at $\partial U$ are nonnegative, since $g_f\ge0$ and the finite sum tends to $0$. By the minimum principle $H\ge0$. Hence
$$H(0)+\sum_jp_{\zeta_j}(0)=g_f(0)\le G .\tag{5.1}$$
It suffices to prove for $q=H$ and for each $q=p_\zeta$ that $\int_Qq\le137\,q(0)$ and $\int_Q|\nabla q|\le87\,q(0)$. Two facts are used. A positive harmonic function $q$ on a disc of radius $R'$ about $0$ satisfies $q(w)\le\frac{R'+|w|}{R'-|w|}q(0)$ (Harnack). It also satisfies $|\nabla q(w)|\le\frac{2q(w)}{R'-|w|}$ (gradient of the Poisson kernel at the centre of the disc of radius $R'-|w|$ about $w$).

- $q=H$, $R'=6$. On $Q$, $q\le\frac{9.3}{2.7}q(0)$ and $|\nabla q|\le\frac2{2.7}\cdot\frac{9.3}{2.7}q(0)$. Multiply by $4\pi$.
- $q=p_\zeta$, $|\zeta|\ge5$. It is positive and harmonic for $|w|<5$. So $q\le\frac{8.3}{1.7}q(0)$ and $|\nabla q|\le\frac2{1.7}\cdot\frac{8.3}{1.7}q(0)$ on $Q$. Multiply by $4\pi$.
- $q=p_\zeta$, $|\zeta|<5$. Here $q(0)=\log\frac6{|\zeta|}\ge\log\frac65$. On $Q$, $|36-\bar\zeta w|\le36+5\rho$, so $q\le\log\frac{36+5\rho}{6|w-\zeta|}$. Among sets of area $4\pi$, the integral of a decreasing function of $|w-\zeta|$ is largest for the disc of radius $2$ about $\zeta$. So $\int_Qq\le4\pi\left(\log\frac{36+5\rho}{12}+\frac12\right)$. Also $|\nabla q|\le\frac1{|w-\zeta|}+\frac5{36-5\rho}$, and in the same way $\int_Q\frac1{|w-\zeta|}\le4\pi$. So $\int_Q|\nabla q|\le4\pi\left(1+\frac5{36-5\rho}\right)$. Divide by $\log\frac65$.

The six numbers are at most $137$ or $87$ as required (interval arithmetic). Sum with (5.1). $\square$

**Lemma 7.** There is $t\in\mathbb C$ with $x=\log|t|\in[c-\frac12,c+\frac34]$ such that for each $f\in\{u,v\}$ one of the following holds.
- (H) $\sigma_f\ge40$, and with $s_0=e^{-(x-a)}\le e^{-5.5}$, $|f(st)|\le s^{20}|f(t)|$ for $s_0\le s\le1$ and $|f(st)|\le s_0^{20}|f(t)|$ for $0\le s\le s_0$.
- (L) $\sigma_f<40$, and there is an odd $k\ge3$ with $\sum_{j\ne k}|f_j||t|^j\le\varepsilon|f_k||t|^k$, $\varepsilon=0.0028$, $f_k\ne0$.

In both cases $|f(t)|\ge0.99\,M_f(e^a)$ and $f(t)\ne0$.

*Proof.* *Low index.* Let $\sigma<40$. Then $G\le480\eta<\log\frac6{5.9}$. By (5.1) $f(e^w)$ has no zero with $|w-w_0|\le5.9$. So $g_f$ is positive and harmonic for $|w-w_0|<5.9$. For $|w-w_0|\le3.3$ the two facts above give $|\nabla g_f|\le\frac{2\cdot9.2}{2.6^2}G\le1.4\cdot10^{-4}$. Let $\Psi$ be a branch of $\log f(e^w)$ on this disc and $\psi=\Psi-\sigma w$. Then $\mathrm{Re}\,\psi$ is a constant minus $g_f$, so $|\psi'|=|\nabla g_f|\le1.4\cdot10^{-4}$. Since $f(e^w)$ is $2\pi i$-periodic, $\Psi(w_0+i\pi)-\Psi(w_0-i\pi)=2\pi ik$ with an integer $k$, and so $|k-\sigma|\le1.4\cdot10^{-4}$. The function $f(e^w)e^{-kw}$ is periodic. Its logarithm $\psi+(\sigma-k)w$ has derivative at most $2.8\cdot10^{-4}$ on $Q$, which is convex, contains $w_0$ and lies within distance $3.3$ of it. With $C=f(e^{w_0})e^{-kw_0}$ we get
$$f(t)=Ct^k(1+\omega(t)),\quad|\omega|\le\omega_0=9\cdot10^{-4}\qquad(c-1\le\log|t|\le c+1).$$
(The program uses $e^{2\cdot3.3\,|\nabla g|}-1$ with the sharper interval value of the gradient bound.) Compare Laurent coefficients of $f(t)/(Ct^k)$. For $j\ne k$ and $|y-c|\le1$, $|f_j|e^{jy}\le\omega_0|C|e^{ky}$, and $|f_k-C|\le\omega_0|C|$, so $f_k\ne0$. As $f$ is odd and $O(t^3)$, $k$ is odd and $k\ge3$. Let $|x-c|\le\frac34$. Using $y=x\pm\frac14$ with the sign of $j-k$, $|f_j|e^{jx}\le\omega_0|C|e^{kx}e^{-|j-k|/4}$. Only even $j-k$ occur, so
$$\sum_{j\ne k}|f_j|e^{jx}\le\omega_0|C|e^{kx}\frac2{e^{1/2}-1}\le\varepsilon|f_k|e^{kx}.$$
So (L) holds for **every** $t$ with $|x-c|\le\frac34$. Also $|f(t)|\ge(1-\varepsilon)|f_k||t|^k\ge\frac{1-\varepsilon}{1+\varepsilon}M_f(|t|)\ge0.99M_f(e^a)$.

*High index, choice of the ray.* If no $f$ has $\sigma_f\ge40$ we are done. Otherwise sum over the $f$ with $\sigma_f\ge40$. By Lemma 6
$$\int_0^{2\pi}\sum_f\frac1{\sigma_f}\int_{c-1}^{c+1}(g_f+|\partial_xg_f|)\,dx\,d\theta\le2\cdot(137+87)\cdot12\eta .$$
So there is $\theta$, outside the finite set of arguments of zeros of $u,v$ in the closed annulus $|x-c|\le1$, for which the inner sum is at most $\lambda=856\,\eta$. Fix this $\theta$ and write $g_f(x)$, $h_f(x)$ for the values on the ray. They are smooth for $|x-c|\le1$.

*Records.* Fix $f$ with $\sigma=\sigma_f\ge40$. Let $\alpha=c-1$ and choose $\beta\in[c+\frac34,c+1]$ with $g_f(\beta)\le4\lambda\sigma$, which exists since $\int g_f\le\lambda\sigma$. Let $q(x)=h_f(x)+(\sigma-K)x$ on $[\alpha,\beta]$, $m(x)=\max_{[\alpha,x]}q$ and $E_f=\{x\in[\alpha,\beta]:q(x)=m(x)\}$. The function $m$ is Lipschitz. The complement of $E_f$ in $[\alpha,\beta]$ is relatively open and $m$ is locally constant there. At almost every point of $E_f$ both $m$ and $q$ are differentiable, and $m-q\ge0$ vanishes there, so $m'=q'$. Hence
$$q(\beta)-q(\alpha)\le m(\beta)-m(\alpha)=\int_{E_f}q'\,dx\le(\sigma-K)|E_f|+\int_\alpha^\beta|h_f'|\,dx .$$
On the left, $h_f(\beta)-h_f(\alpha)\ge(12\eta\sigma-g_f(\beta))-12\eta\sigma=-g_f(\beta)$. So
$$|[\alpha,\beta]\setminus E_f|\le\frac{g_f(\beta)+\int|h_f'|}{\sigma-K}\le\frac{5\lambda\sigma}{\sigma/2}=10\lambda .$$
The set of $x\in[c-1,c+1]$ with $g_f(x)>\sigma/4$ has measure at most $4\lambda$. For the at most two functions $f$ the excluded sets have total measure at most $28\lambda<\frac54$. So there is one $x\in[c-\frac12,c+\frac34]$ with $x\in E_f$ and $g_f(x)\le\sigma_f/4$ for every $f$ of high index. Let $t=e^{x+i\theta}$.

*Verification of (H).* Let $F(y)=\log|f(e^{y+i\theta})|=\Lambda_f(a)+\sigma(y-a)+h_f(y)$ (it may be $-\infty$ for $y<c-1$).
- $c-1\le y\le x$. As $x\in E_f$, $q(y)\le q(x)$, that is $F(x)-F(y)\ge K(x-y)$.
- $a\le y\le c-1$. Here $x-y\ge\frac12$ and $F(x)-F(y)\ge\sigma(x-y)-g_f(x)\ge\sigma(x-y)-\frac\sigma4$. This is at least $K(x-y)$, because $(\sigma-K)(x-y)\ge\frac\sigma2\cdot\frac12$.
- $y<a$. Here $F(y)\le\Lambda_f(a)$, and $F(x)\ge\Lambda_f(a)+\sigma(x-a)-\frac\sigma4\ge\Lambda_f(a)+K(x-a)$, because $x-a\ge5.5$.

With $s=e^{y-x}$ these are the bounds in (H). The last line also gives $|f(t)|\ge M_f(e^a)$. $\square$

## 6. No cancellation at the common point

**Lemma 8.** At the point $t$ of Lemma 7, $|\mathcal B(u,v)(t)|\ge\frac1{20}|u(t)v(t)|$. Moreover $\|f\|\le\gamma|f(t)|$ on $[0,t]$ for $f=u,v$, with $\gamma=\frac{1+\varepsilon}{1-\varepsilon}$.

*Proof.* The second claim is clear in case (H). In case (L) it follows from $|f(st)|\le(1+\varepsilon)|f_k||t|^k$ and $|f(t)|\ge(1-\varepsilon)|f_k||t|^k$. Let $\kappa_f=\int_0^1|f(st)|ds/|f(t)|$. In case (H), $\kappa_f\le\frac1{21}+s_0^{21}\le\kappa_H:=\frac1{21}+e^{-115}$. In case (L) all degrees are at least $3$, so $\kappa_f\le\frac14\sum_j|f_j||t|^j/|f(t)|\le\kappa_L:=\frac\gamma4$. For either choice of $f$ among $u,v$, with $f'$ the other one,
$$|J(uv)(t)|\le\|f'\|\,\kappa_f|f(t)|\le\gamma\kappa_f|u(t)v(t)|,\qquad|(u\diamond v)(t)|\le\gamma\kappa_f|u(t)v(t)| .$$

- Both (H). Then $\|f\|=|f(t)|$, and $|\mathcal B|\ge(\frac12-4\kappa_H)|uv|\ge0.3|uv|$.
- One (H), one (L). Use $\kappa_H$ in the two displayed bounds. $|\mathcal B|\ge(\frac12-\kappa_L-(1+2\gamma)\kappa_H)|uv|\ge0.1|uv|$.
- Both (L), with degrees $k,l$. Expand in monomials. The main term is $b_{kl}u_kv_lt^{k+l}$. Since $0<b_{ij}\le0.65$, the other terms add up to at most $0.65(2\varepsilon+\varepsilon^2)|u_kv_l||t|^{k+l}$. And $|u(t)v(t)|\le(1+\varepsilon)^2|u_kv_l||t|^{k+l}$. So $|\mathcal B|\ge\frac{1/12-0.65(2\varepsilon+\varepsilon^2)}{(1+\varepsilon)^2}|uv|\ge\frac1{20}|uv|$. $\square$

**Lemma 9.** Let $L\ge L_1$ and $\sup_{[0,1]}|\Delta I|\le e^{-L}$. At the point $t$ of Lemma 7, $|u(t)v(t)|\le62\,e^{-L/2}$.

*Proof.* Note $|t|\le r_0$, because $x\le c+\frac34<a+12\le x_0$. Use norms on $[0,t]$. Lemma 1 and $K_Ar_0^2\le\frac12$ give $2\|e\|\le\|A\|+\|u\|\|v\|+\frac12(\|e\|+\|u\|\|v\|)$, so $\|e\|\le\|A\|+\|u\|\|v\|$ and $D\le\|A\|+2\|u\|\|v\|\le e^{-L/2}+2\gamma^2|u(t)v(t)|$. By Lemmas 2, 3 and 8
$$\tfrac1{20}|u(t)v(t)|\le|C_2(t)|+K_2r_0^2D\le(2.5+0.0044)e^{-L/2}+0.0088\,\gamma^2|u(t)v(t)| .$$
Solve for $|u(t)v(t)|$. $\square$

The remainder is compared with $|u(t)v(t)|$ at the same point. No factor that depends on $N$ enters here. This is what removes the loss $e^{-CN^2}$ of the earlier argument.

## 7. Proof of Theorem 3

Let $L=2\cdot10^9N\log N$ and $\sup|\Delta I|\le e^{-L}$ with $N$ large, so $L\ge L_1$. Suppose the conclusion fails. Then the hypothesis of Lemma 5 holds. We bound $L$ from above. All $o(1)$ are for $N\to\infty$ and depend on $N$ only.

Since $N!\le N^N$, $\log(1/b_N)\le N\log N+(2+\log200)N+\log\frac32=(1+o(1))N\log N$. In case (i) of Lemma 5, $L\le(2+o(1))N\log N$, a contradiction. In case (ii), $S\le(1+o(1))N\log N/\log200$ and
$$P\le\frac{2\log S}{\log(1+\eta)}+1\le\frac{(2+o(1))\log N}{\log(1+\eta)} .$$
As $a\ge x_0-12P$, Lemma 5 (ii) gives for $f=u,v$
$$\log\frac1{M_f(e^a)}\le\log\frac{2N}{b_N}+2N(\log200+12P)\le\Big(\frac{48}{\log(1+\eta)}+O(1)\Big)(1+o(1))N\log N .$$
More precisely the terms other than $24NP$ add up to $(1+o(1))N\log N$. Lemmas 7 and 9 give $0.99^2M_u(e^a)M_v(e^a)\le|u(t)v(t)|\le62e^{-L/2}$. Hence
$$L\le2\log64+2\cdot2\Big(\frac{48}{\log(1+\eta)}+1\Big)(1+o(1))N\log N .$$
Since $\frac{192}{\log(1+\eta)}+4\le1.921\cdot10^9$, this is less than $2\cdot10^9N\log N$ for large $N$. This is a contradiction. $\square$

## 8. Proof of Theorem 1

Let $L$ be large and $N=\lfloor L/(2\cdot10^9\log L)\rfloor$. Then $N\ge N_0$, $\log N\le\log L$ and $2\cdot10^9N\log N\le L$. If $\sup|I_\mu-I_\nu|\le e^{-L}$, Theorem 3 gives $\nu'\in\{\nu,\check\nu\}$ with all moment differences through order $N$ below $e^{-2N}$. By Lemma 4 $d(\mu,\nu)\le W_1(\mu,\nu')\le\frac{78}N$. For large $L$ this is at most $2\cdot10^{11}\frac{\log L}L$, since $78\cdot2\cdot10^9=1.56\cdot10^{11}$. The bound is uniform in $\mu,\nu$. $\square$

## 9. Proof of Theorem 2

Let $N\ge8$ be even. Put the weights $2^{1-N}\binom Nj$ at $-1+2j/N$, on even $j$ for $\mu$ and on odd $j$ for $\nu$. The sum $\sum_j(-1)^j\binom Njp(j)$ vanishes for polynomials $p$ of degree below $N$, so both are probabilities and their moments agree below order $N$. As $N$ is even, both are symmetric under $j\mapsto N-j$. So they have mean zero and $\check\nu=\nu$. The difference of distribution functions on $(-1+\frac{2j}N,-1+\frac{2j+2}N)$ is $2^{1-N}(-1)^j\binom{N-1}j$. Hence $d=W_1=\frac2N2^{1-N}\sum_{j<N}\binom{N-1}j=\frac2N$.

The derivative $I^{(n)}(0)$ depends only on moments of order at most $n$ (section 3, coefficient formula). So $\Delta I$ has no coefficient below order $N$, and $\sup_{[0,1]}|\Delta I|\le\sum_{n\ge N}\frac{2\cdot4^n}{n!}\le\frac{4\cdot4^N}{N!}$, as $\frac4{N+1}\le\frac12$. Let $\delta>0$ and let $N$ be the smallest even integer at least $(1+\delta)L/\log L$. By Stirling $\log\frac{N!}{4\cdot4^N}=(1+\delta+o(1))L\ge L$ for large $L$. So $\Omega(e^{-L})\ge\frac2N=\frac{2+o(1)}{1+\delta}\cdot\frac{\log L}L$. Let $\delta\to0$. $\square$

## 10. Consequences and limits

- **Phase costs at most a constant factor.** The proposers show that the modulus for the complex field $B_\mu$ on $[0,1]$ has order $(\log L)/L$. By Theorems 1 and 2 the modulus for the intensity alone has the same order.
- **What is used.** Mean zero (so that $u,v=O(t^3)$ and $b_{kl}\ge\frac1{12}$), support in $[-1,1]$, thickness one, and exact knowledge of the scale of $I$. If degree one were allowed, $b_{11}=0$ and the main term could vanish.
- **What stays open.** The sharp constant. It lies between $2$ and $2\cdot10^{11}$ in the sense of Theorems 1 and 2. The thresholds $L_0,N_0$ are not computed. Other thicknesses and windows are not treated here.
E
grep -n ';' proof.md | head; cat > ../work/cross.py <<'E'
import sys,importlib.util as iu
def load(n,p):
    s=iu.spec_from_file_location(n,p); m=iu.module_from_spec(s); s.loader.exec_module(m); return m
v=load('v',sys.argv[1]); sys.argv=['x']; e=load('e','src/end_to_end.py')
from mpmath import mpf,factorial
for _ in range(3):
    p=v.random_spectrum(4); I=v.intensity(p,16)
    g=e.field([(mpf(x.numerator)/x.denominator,mpf(w.numerator)/w.denominator) for x,w in p],16)
    c=[x/factorial(j) for j,x in enumerate(g)]
    I2=[sum(c[i]*c[n-i].conjugate() for i in range(n+1)) for n in range(17)]
    print(max(abs(a-mpf(b.numerator)/b.denominator) for a,b in zip(I2,I)).__float__())
E
python3 -I ../work/cross.py verify.py; date -u

description:
Write the proof and cross-check two independent field computations
````

### TOOL RESULT  2026-12-28T11:26:50

````
Traceback (most recent call last):
  File "/WORK/PC-9011110/out/../work/cross.py", line 7, in <module>
    p=v.random_spectrum(4); I=v.intensity(p,16)
      ^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9011110/out/verify.py", line 114, in random_spectrum
    xs = [Fr(rng.randint(-60, 60), 60) for _ in range(k)]
             ^^^
NameError: name 'rng' is not defined
Mon Dec 28 11:26:50 UTC 2026
````

### TOOL CALL Bash  2026-12-28T11:27:22

````
command:
cd /WORK/PC-9011110/out
python3 -I - <<'E'
s=open('proof.md').read()
s=s.replace(r'1.4\cdot10^{-4}',r'1.31\cdot10^{-4}').replace(r'2.8\cdot10^{-4}',r'2.62\cdot10^{-4}')
a='(The program uses $e^{2\\cdot3.3\\,|\\nabla g|}-1$ with the sharper interval value of the gradient bound.)'
assert a in s
s=s.replace(a,r'Here $e^{3.3\cdot2.62\cdot10^{-4}}-1\le9\cdot10^{-4}$.')
open('proof.md','w').write(s)
v=open('verify.py').read()
v=v.replace("gradient <= 1.4e-4","gradient <= 1.31e-4").replace("le(gr, D('1.4e-4')) and le(om, D('9e-4'))","le(gr, D('1.31e-4')) and le(iv.exp(2 * D('1.31e-4') * r) - 1, D('9e-4')) and le(om, D('9e-4'))")
v=v.replace("eps = om / (1 - om)","eps = D('9e-4') / (1 - D('9e-4'))")
open('verify.py','w').write(v)
e=open('src/end_to_end.py').read()
i=e.index('B solves'); j=e.index('Prints d, L')
e=e[:i]+"The field is found from its Laplace transform. With F(s) = sum w/(s + i x), the transform of B is\n1 - exp(-F). Put g = -B. Differentiating exp(-F) in s gives t g = -(t phi) - (t phi)*g, which is\nsolved degree by degree for the Taylor coefficients.\n"+e[j:]
open('src/end_to_end.py','w').write(e)
E
sed -i "s/^from mpmath import mpf/v.rng=__import__('random').Random(3)\nfrom mpmath import mpf/" ../work/cross.py
T=/TOOLS
(time python3 -I verify.py --jobs 7) > ../runs/v3.log 2>&1 &
python3 -I ../work/cross.py verify.py > ../runs/cross.log 2>&1 &
python3 -I $T/list_issues.py PC-9011110 > ../runs/iss.log 2>&1 &
python3 -I $T/list_issues.py PC-9011110 --comments 11110 > ../runs/issc.log 2>&1 &
timeout 100 python3 -I $T/list_citing.py 1004.3847 --grep nuclear,phase,stability > ../runs/cit1.log 2>&1 &
timeout 100 python3 -I $T/list_citing.py 2006.14226 --grep phase,deconvolution,intensity > ../runs/cit2.log 2>&1 &
mkdir -p ../dl/final; for u in commits forks; do curl -s -m 30 -A 'Mozilla/5.0 (compatible; generic-research-client)' "https://api.github.com/repos/DelicateNorman/nuclear-forward-resolution/$u" > ../dl/final/$u.json & done
wait; grep -E "FAIL|Error|CLAIM|CONTR|low index|real" ../runs/v3.log|cut -c1-120; cat ../runs/cross.log; head -5 ../runs/iss.log; grep -c . ../runs/issc.log; grep -E '^#|20..-..-' ../runs/issc.log|head; tail -8 ../runs/cit1.log|cut -c1-200; tail -12 ../runs/cit2.log|cut -c1-200
python3 -I -c "
import json
c=json.load(open('../dl/final/commits.json'));print([(x['sha'][:8],x['commit']['committer']['date']) for x in c] if isinstance(c,list) else c)
print(len(json.load(open('../dl/final/forks.json'))))"

description:
Tighten constants, rerun checks, recheck public issues, citations and the proposers' repository in parallel

timeout:
180000
````

### TOOL CALL WebSearch  2026-12-28T11:27:23

````
query:
stability modulus nuclear forward scattering single intensity trace hyperfine distribution uniqueness up to reflection log L / L Wasserstein phase retrieval multiple scattering

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T11:27:24

````
query:
lower bound for product or bilinear convolution form of two power series no cancellation, slow growth scale Hadamard three circles, rising sun lemma record point, quantitative Titchmarsh autoconvolution stability

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T11:27:25

````
query:
doctoral thesis logarithmic stability phase retrieval from intensity exponential of Fourier transform compactly supported measure moments Wasserstein rate log log n / log n

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T11:27:26

````
query:
github.io OR Zenodo 2026 "nuclear forward scattering" one intensity trace resolution order complex field measurement proof

mode:
standard
````

### TOOL RESULT  2026-12-28T11:27:38

````
[1]   Done                    ( time python3 -I verify.py --jobs 7 ) > ../runs/v3.log 2>&1
[2]   Done                    python3 -I ../work/cross.py verify.py > ../runs/cross.log 2>&1
[3]   Done                    python3 -I $T/list_issues.py PC-9011110 > ../runs/iss.log 2>&1
[4]   Done                    python3 -I $T/list_issues.py PC-9011110 --comments 11110 > ../runs/issc.log 2>&1
[5]   Done                    timeout 100 python3 -I $T/list_citing.py 1004.3847 --grep nuclear,phase,stability > ../runs/cit1.log 2>&1
[6]   Done                    timeout 100 python3 -I $T/list_citing.py 2006.14226 --grep phase,deconvolution,intensity > ../runs/cit2.log 2>&1
[7]-  Done                    curl -s -m 30 -A 'Mozilla/5.0 (compatible; generic-research-client)' "https://api.github.com/repos/DelicateNorman/nuclear-forward-resolution/$u" > ../dl/final/$u.json
[8]+  Done                    curl -s -m 30 -A 'Mozilla/5.0 (compatible; generic-research-client)' "https://api.github.com/repos/DelicateNorman/nuclear-forward-resolution/$u" > ../dl/final/$u.json
   [ok] low index: no zero within 5.9, since log(6/5.9) > 480 eta
   [ok] low index: gradient <= 1.31e-4, omega0 <= 9e-4, eps <= 0.0028
   [ok] 20 real pairs: |u v| / sup|Delta I| = 8.34e-18 <= 62
CLAIM 1: PASS  constants of the reduction checked with intervals, reduction tested on random spectra (proof: Lemmas 1, 2
CLAIM 2: PASS  constants of the data and moment steps checked, tested on random pairs (proof: Lemmas 3, 4)
CLAIM 3: PASS  constants of the slow-growth step checked with intervals, tested on random zeros (proof: Lemmas 5 to 7)
CLAIM 4: PASS  constants of the no-cancellation step checked, tested on synthetic and real pairs (proof: Lemmas 8, 9)
CLAIM 5: PASS  arithmetic of the explicit constant 2e11 checked (the limit theorem rests on proof.md)
CLAIM 6: PASS  lower-bound pairs verified exactly for the listed N (all N: proof.md)
CONTROLS: PASS
real	0m15.373s
6.05092486695206e-123
4.840739893561648e-122
4.840739893561648e-122
0 issue(s) name PC-9011110
1
== public issues that name 1004.3847: 0
== papers that cite 1004.3847: 1, 0 with nuclear/phase/stability
== public issues that name 2006.14226: 0
== papers that cite 2006.14226: 16, 3 with phase/deconvolution/intensity
  2025-05-26  Efficient Deconvolution in Populational Inverse Problems  2505.19841
  2024-08-26  Quasi-Bayesian sequential deconvolution  2408.14402
  2022-03-01  Deconvolution of spherical data corrupted with unknown noise  2203.00654
[('b73ce634', '2026-12-27T21:24:02Z')]
0
````

### TOOL RESULT  2026-12-28T11:27:43

````
Web search results for query: "github.io OR Zenodo 2026 "nuclear forward scattering" one intensity trace resolution order complex field measurement proof"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2204.06096"},{"title":"IDEAS home Printed from https://ideas.repec.org/a/nat/natcom/v16y2025i1d10.1038_s41467-025-58396-z.html","url":"https://ideas.repec.org/a/nat/natcom/v16y2025i1d10.1038_s41467-025-58396-z.html"},{"title":"Unraveling Time- and Frequency-Resolved Nuclear Resonant Scattering Spectra","url":"https://ar5iv.labs.arxiv.org/html/2210.09848"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2604.08433v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2210.09848v1"},{"title":"Nuclear forward scattering in particulate matter: dependence of lineshape on particle size distribution","url":"https://arxiv.org/pdf/1004.3847"},{"title":"• Accepted Paper","url":"https://journals.aps.org/pra/accepted/10.1103/g2ss-sm41"},{"title":"Nuclear resonant scattering of Synchrotron radiation from nuclei in the Browninan motion","url":"https://arxiv.org/pdf/cond-mat/0109074"},{"title":"bib-pubdb1.desy.de","url":"https://bib-pubdb1.desy.de/record/320476/files/PhysRevB.61.4155.pdf"},{"title":"Interferometric characterization of the relative phase between two X-ray free-electron laser pulses using long-lived M\\\"ossbauer resonances","url":"https://arxiv.org/pdf/2607.01796"}]

The search didn't turn up the specific 2026 github.io or Zenodo proof you described. It did surface related work on recovering the complex field from nuclear forward scattering (NFS) measurements.

- **Phase retrieval from one 2D spectrum:** A 2022 arXiv preprint (later published in Nature Communications in 2025) proposes recovering the scattered field's phase from time- and energy-resolved spectra, without assuming a physical model for the sample. It reconstructs the field phase information from two-dimensional time- and energy-resolved spectra. The 2025 publication is listed at Nature Communications, vol. 16(1).
- **Complex target response from intensities:** Wolff and Evers (arXiv 2210.09848) Fourier-transform the measured intensities along the time axis to get complex-valued frequency-frequency correlation spectra. They report that these allow one to directly access nuclear target properties and the complex-valued nuclear resonant part of the response.
- **Coherent NFS phase recovery:** A 2026 arXiv preprint (2607.01796, Appendix E) argues that coherent NFS can retrieve the relative phase between two XFEL pulses, and gives an intensity expression with an interference term that depends on the phase.
- **Other 2026 work:** arXiv 2604.08433 models NFS of Bessel beams in 229Th:CaF2, which is a different topic from the phase-retrieval question.

Next step: a search for the specific github.io or Zenodo proof would need a more precise title or author name.


````

### TOOL RESULT  2026-12-28T11:27:44

````
Web search results for query: "doctoral thesis logarithmic stability phase retrieval from intensity exponential of Fourier transform compactly supported measure moments Wasserstein rate log log n / log n"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2004.06671v1.pdf"},{"title":"On the Stability of Fourier Phase Retrieval","url":"https://arxiv.org/pdf/2004.06671"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2004.06671v1"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1901.07911"},{"title":"utheses-gateway.univie.ac.at","url":"https://utheses-gateway.univie.ac.at/api/document/get/file/54211"},{"title":"Phase Retrieval for Finitely-Supported Complex Measures via the Fourier Transform","url":"https://uh-ir.tdl.org/items/[id]/full"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2004.06671v3"},{"title":"On the effect of zero-flipping on the stability of the phase retrieval problem in the Paley-Wiener Class","url":"https://ar5iv.labs.arxiv.org/html/2103.05937"},{"title":"A note on the Fourier magnitude data and Sobolev embeddings","url":"https://arxiv.org/html/2404.13329v2"},{"title":"par.nsf.gov","url":"https://par.nsf.gov//servlets/purl/10321374"}]

I didn't find the specific thesis or the log log n / log n Wasserstein rate in these results. The closest material is about stability of Fourier phase retrieval more generally.

- **Steinerberger's "On the Stability of Fourier Phase Retrieval" (arXiv 2004.06671)** is the most relevant hit. It studies how close two functions must be in Lebesgue norms when their Fourier magnitudes are close, and its main corollary covers functions whose Fourier transform is compactly supported, with a bound that depends on the support measure (‖f − g‖L2 ≤ 2 · ‖|f̂ | − |ĝ|‖L2 + 30√L · ‖f − g‖L1 + 2‖ Im ĝ‖L2). This is a Hölder-type or linear-type estimate rather than a logarithmic one, and it is in L-norms, not Wasserstein distance.
- **Grohs, Koppensteiner and Rathmair, "Phase Retrieval: Uniqueness and Stability" (arXiv 1901.07911)** is a survey of uniqueness and stability results for phase retrieval, which may be a useful starting point for the literature.
- **Rathmair's doctoral thesis, "Stability Analysis of Infinite-Dimensional Phase Retrieval Problems" (University of Vienna)** is a doctoral thesis on this topic. The snippet I saw is only a table of contents, so I can't confirm whether it contains the logarithmic or Wasserstein-rate results you described.
- **Jaming, Kellay and Perez, on zero-flipping in the Paley-Wiener class (arXiv 2103.05937)** addresses stability in a related setting, but the results shown don't match your query.

None of the results mention exponentials of Fourier transforms of measures, moment problems, or Wasserstein rates. If the thesis exists, the Rathmair thesis or a search by author and institution in a thesis repository would be the next place to look.


````

### TOOL RESULT  2026-12-28T11:27:44

````
Web search results for query: "stability modulus nuclear forward scattering single intensity trace hyperfine distribution uniqueness up to reflection log L / L Wasserstein phase retrieval multiple scattering"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2204.06096"},{"title":"bib-pubdb1.desy.de","url":"https://bib-pubdb1.desy.de/record/626277/files/2506.00492v2.pdf"},{"title":"Interferometric characterization of the relative phase between two X-ray free-electron laser pulses using long-lived M\\\"ossbauer resonances","url":"https://arxiv.org/pdf/2607.01796"},{"title":"Energy-Time Ptychography for one dimensional Phase Retrieval","url":"https://arxiv.org/html/2506.00492v2"},{"title":"Energy Time Ptychography for one-dimensional phase retrieval","url":"https://arxiv.org/pdf/2506.00492"},{"title":"A uniqueness result for propagation-based phase contrast imaging from a single measurement","url":"https://arxiv.org/pdf/1409.4794"},{"title":"IDEAS home Printed from https://ideas.repec.org/a/nat/natcom/v16y2025i1d10.1038_s41467-025-58396-z.html","url":"https://ideas.repec.org/a/nat/natcom/v16y2025i1d10.1038_s41467-025-58396-z.html"},{"title":"Phase problem in synchrotron Mossbauer spectroscopy","url":"https://data.zhenzhi.com/details/1/889178102"},{"title":"Nuclear Ptychoscopy: A Ptychographic Framework for Nuclear Spectroscopy","url":"https://arxiv.org/html/2511.04924v1"},{"title":"Nuclear phase retrieval spectroscopy using resonant x-ray scattering","url":"https://library.kab.ac.ug/Record/doaj-art-1451bc40bd9d41f8a78b0211014be4f4/Description"}]

The search didn't find a source that matches the full query. It returned work on phase retrieval for nuclear forward scattering (NFS), but nothing on a stability modulus, a log L / L bound, Wasserstein distance, or uniqueness up to reflection.

What it did find:

- **Phase retrieval from one trace:** A 2025 paper on energy-time ptychography treats the NFS problem as a one-dimensional phase problem linking energy and time. It reconstructs the transmission spectrum and the scattering phase from overlapping measurements, similar to ptychography in imaging. [(arXiv 2506.00492)](https://arxiv.org/html/2506.00492v2)
- **Uniqueness from four intensities:** An older abstract on synchrotron Mössbauer spectroscopy reports that the wave-field phase can be uniquely recovered relative to a reference field from four intensity measurements, with an x-ray interferometer used to create the coherent superposition. [(Phase problem in synchrotron Mössbauer spectroscopy)](https://data.zhenzhi.com/details/1/889178102) This is the closest match to the uniqueness part of your query, but it relies on a reference field, so it doesn't address single-trace uniqueness.
- **Hyperfine effects:** A 2026 arXiv appendix shows that two symmetrically split hyperfine resonances multiply the time-domain signal by a cos(βt) factor, which produces quantum beats. It states the phase can still be retrieved if that modulation is included in the fit. [(arXiv 2607.01796)](https://arxiv.org/pdf/2607.01796)
- **Nuclear ptychoscopy:** A November 2025 preprint extends ptychographic methods to recover the full complex nuclear response and reports better performance than earlier nuclear phase retrieval methods. [(arXiv 2511.04924)](https://arxiv.org/html/2511.04924v1)

Nothing here addresses a stability modulus, a log L / L stability bound, or Wasserstein-based stability. If you want those, a narrower search on the stability result itself, such as "phase retrieval stability bound" or "Wasserstein phase retrieval stability," would be the next step.


````

### TOOL RESULT  2026-12-28T11:27:46

````
Web search results for query: "lower bound for product or bilinear convolution form of two power series no cancellation, slow growth scale Hadamard three circles, rising sun lemma record point, quantitative Titchmarsh autoconvolution stability"

Links: [{"title":"On optimal autocorrelation inequalities on the real line","url":"https://ar5iv.labs.arxiv.org/html/2003.06962"},{"title":"Further Improvements to the Lower Bound for an Autoconvolution Inequality","url":"https://arxiv.org/pdf/2508.02803"},{"title":"Further Improvements to the Lower Bound for an Autoconvolution Inequality","url":"https://arxiv.org/html/2508.02803v1"},{"title":"An almost-tight $L^2$ autoconvolution inequality","url":"https://arxiv.org/pdf/2210.16437"},{"title":"The supremum of autoconvolutions, with applications to additive number theory","url":"https://ar5iv.arxiv.org/html/0807.5121"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1403.7988v2"},{"title":"On Suprema of Autoconvolutions","url":"https://ar5iv.labs.arxiv.org/html/1403.7988"},{"title":"Improved bounds on the supremum of autoconvolutions","url":"https://arxiv.org/pdf/0907.1379"},{"title":"On suprema of autoconvolutions with an application to Sidon sets","url":"https://www.ams.org/journals/proc/2017-145-08/S0002-9939-2017-13690-9"},{"title":"An improved example for an autoconvolution inequality","url":"https://arxiv.org/html/2506.16750v2"}]

The search covered only the autoconvolution part of your query. It returned nothing on the Hadamard three-circles theorem, the rising sun lemma, or lower bounds for product convolution forms without cancellation, so those need separate searches.

**Autoconvolution stability and constants**
- Madrid and Ramos study sharp autocorrelation inequalities on the real line. They note that the lower bound was previously established (through an example) by Barnard and Steinberger (arXiv:2003.06962).
- For the constant c in the autoconvolution problem, one paper reports that the current state of the art is 1.2749 ≤ c ≤ 1.50992 with both bounds coming from Matolcsi & Vinuesa. That paper also notes that Matolcsi & Vinuesa also claim the theoretical limit of their approach for the lower bound to be at 1.276.
- A 2009 paper gives a lower bound ‖f * f‖∞ ≥ 1.276 for δ ≈ 0.14.
- A different approach proves lower bounds by relaxing the problem into finitely many cases. One paper uses the compact set of nonnegative vectors summing to 4n to compute lower bounds, improving an earlier result for n=3.

**Recent numerical improvements (2025)**
- Jaech and Joseph construct a nonnegative step function comprising 2,399 equally spaced intervals. Upsampling their 559-interval optimizer pushes the lower bound to approximately c ≥ .94136, which they describe as the best known bound at the time.
- Boyer and Li found their function using gradient based methods, in contrast to a function found with large language models in AlphaEvolve.

Note that the "autoconvolution" results above concern the L∞ norm of f∗f for nonnegative f, not stability in the Titchmarsh sense. The sources also do not address whether these bounds apply to a product or bilinear convolution form. If you want, I can run follow-up searches on the other three topics.


````

### TOOL CALL Bash  2026-12-28T11:28:01

````
command:
cd /WORK/PC-9011110/out
cat ../runs/issc.log | cut -c1-200; cp verify.py ../work/verify_v3.py
python3 -I - <<'E'
import re
s=open('verify.py').read()
i=s.index('def intensity(at, n):'); j=s.index('def pieces(p, q, n):')
new='''def intensity(at, n):
    """Taylor coefficients of I through degree n.
    The t^n coefficient of the k-fold convolution is (-i)^(n-k+1) S/n!, where S is the coefficient
    of z^(n-k+1) in (sum m_j z^j)^k (section 3 of proof.md)."""
    m = moments(at, n); den = 1
    for c in m: den = den * c.denominator // math.gcd(den, c.denominator)
    a = [int(c * den) for c in m]                   # integers over a common denominator
    re, im, P, dk = [Fr(0)] * (n + 1), [Fr(0)] * (n + 1), a[:], den
    for k in range(1, n + 2):
        for d in range(n + 2 - k):                  # degree d + k - 1 in t
            c = Fr((-1)**(k - 1) * P[d], dk * FAC[k] * FAC[d + k - 1])
            if d % 4 == 0: re[d + k - 1] += c
            elif d % 4 == 1: im[d + k - 1] -= c
            elif d % 4 == 2: re[d + k - 1] -= c
            else: im[d + k - 1] += c
        P = [sum(P[i] * a[d - i] for i in range(d + 1)) for d in range(n + 1 - k)]; dk *= den
    return add(mul(re, re, n), mul(im, im, n))
'''
s=s[:i]+new+s[j:]
s=s.replace('for r in (1.0, 0.5, 0.1, 0.005):\n','for r in (1.0, 0.5, 0.1, 0.005):\n')
open('verify.py','w').write(s)
E
cat > ../work/same.py <<'E'
import sys,importlib.util as iu,random
def load(n,p):
    s=iu.spec_from_file_location(n,p); m=iu.module_from_spec(s); s.loader.exec_module(m); return m
a=load('a',sys.argv[1]); b=load('b',sys.argv[2]); a.rng=random.Random(4)
print('identical exact series:', all(a.intensity(p,16)==b.intensity(p,16) for p in [a.random_spectrum(k) for k in (2,3,5,6)]))
E
cat > ../work/prof.py <<'E'
import sys,time,importlib.util as iu,io,contextlib
s=iu.spec_from_file_location('v',sys.argv[1]); v=iu.module_from_spec(s); s.loader.exec_module(v)
t=time.time(); v.run(int(sys.argv[2])); print('section',int(sys.argv[2])+1,'%.1fs'%(time.time()-t))
E
python3 -I ../work/same.py ../work/verify_v3.py verify.py &
for i in 0 1 2 3 4 5 6; do python3 -I ../work/prof.py verify.py $i & done; wait

description:
Speed up the intensity series, confirm identical results, time each section

timeout:
100000
````

### TOOL RESULT  2026-12-28T11:28:05

````
0 issue(s) name PC-9011110
section 7 0.0s
section 5 0.0s
section 6 0.0s
identical exact series: True
[1]   Done                    python3 -I ../work/same.py ../work/verify_v3.py verify.py
[6]   Done                    python3 -I ../work/prof.py verify.py $i
[7]-  Done                    python3 -I ../work/prof.py verify.py $i
[8]+  Done                    python3 -I ../work/prof.py verify.py $i
section 2 0.3s
section 3 0.5s
section 4 2.3s
section 1 3.4s
[2]   Done                    python3 -I ../work/prof.py verify.py $i
[3]   Done                    python3 -I ../work/prof.py verify.py $i
[4]-  Done                    python3 -I ../work/prof.py verify.py $i
[5]+  Done                    python3 -I ../work/prof.py verify.py $i
````

### TOOL CALL Bash  2026-12-28T11:28:31

````
command:
cd /WORK/PC-9011110/out
cat > README.md <<'E'
# One nuclear forward intensity trace has the resolution order of the complex field

**Answer: yes.** In the centered model with thickness one, spectra on $[-1,1]$ and the intensity known on $[0,1]$, the worst-case modulus satisfies, for all large $L$,
$$\Omega(e^{-L})\le 2\cdot10^{11}\,\frac{\log L}{L}.$$
With the proposers' lower bound this gives the exact order $(\log L)/L$. Losing the phase costs at most a constant factor in the worst case. The proof is written in full in `proof.md`.

## Claims

1. Reduction. On every complex segment $[0,t]$, $|t|\le1$, the intensity difference determines a bilinear form $\mathcal B(u,v)(t)$ of the difference $u$ and the sum $v$ of the odd parts, with error at most $174\,|t|^2(\|e\|+\|u\|\|v\|)$ (Lemmas 1, 2).
2. Data and moments. Error $e^{-L}$ on $[0,1]$ gives error $e^{-L/2}$ on the unit disc for large $L$. If $W_1>78/N$, some moment of order at most $N$ differs by at least $e^{-2N}$ (Lemmas 3, 4).
3. Slow growth. There is a scale $|t|\ge N^{-C}$ at which $u$ and $v$ both grow almost like powers. On it there is one complex point $t$ at which each of them has a record along $[0,t]$ or is close to one monomial (Lemmas 5 to 7).
4. No cancellation. At this point $|\mathcal B(u,v)(t)|\ge\frac1{20}|u(t)v(t)|$, and so $|u(t)v(t)|\le62\,e^{-L/2}$ (Lemmas 8, 9).
5. Main result. $\Omega(e^{-L})\le2\cdot10^{11}(\log L)/L$ for $L\ge L_0$. Also, intensity error $\exp(-2\cdot10^9N\log N)$ fixes all moments through order $N$ within $e^{-2N}$, up to one common reflection, for $N\ge N_0$ (Theorems 1, 3).
6. Lower bound. $\liminf\Omega(e^{-L})L/\log L\ge2$, from the proposers' binomial pairs (Theorem 2).

## What the program does and does not check

`verify.py` tests every numerical constant of the proof with interval arithmetic or exact fractions. It tests the lemmas on random instances, verifies the lower-bound pairs exactly for the listed $N$, and runs six negative controls. The upper bound itself is an analytic theorem and rests on `proof.md`. A PASS line for claims 1 to 5 does not replace reading the proof. The step "for all large $L$" in claim 2 is sampled by the program and proved in the text.

## Reproduce

`python3 -I verify.py` from inside this folder (numpy and mpmath, one core, well under a minute). `--jobs 7` runs the sections in parallel. Saved output: `check_output.txt`. A separate exploratory test that shares no code with the checker is `src/end_to_end.py`, with output in `runs/end_to_end.log`. In it the largest value of $d\,L/\log L$ seen was below $0.87$. This is a test on random pairs, not a bound.

## Closest earlier result and what is new

The closest earlier result is the proposers' own analysis (proposal issue 11110, repository `DelicateNorman/nuclear-forward-resolution`, commit b73ce634, not refereed). It proves uniqueness up to reflection, $c\log L/L\le\Omega\le C/\sqrt L$, and the order $\log L/L$ when the phase is measured. It leaves the upper bound $O(\log L/L)$ for intensity alone as the question. The reduction to the bilinear form and the lower-bound pairs are theirs. New here are the pointwise form of the reduction, the slow-growth scale with a common record point, and the resulting upper bound. The closest method in the literature is Appendix B of Gassiat, Le Corff and Lehericy (arXiv 2006.14226), a truncation argument for a quadratic identity in characteristic functions. It has no product of two unknown small factors and no reflection.

## What stays open

The sharp constant, which lies between $2$ and $2\cdot10^{11}$. The thresholds $L_0$ and $N_0$ are absolute but not computed. Other thicknesses, other time windows and noise statistics are not treated.
E
cat > ../work/mkres.py <<'E'
import json
r={
[setup field],"claim":"full solution",
"title":"Yes. Intensity alone gives resolution of exact order (log L)/L, as with the complex field",
"open_part":"The whole question: whether Omega(epsilon) = O((log L)/L) with L = log(1/epsilon) for one intensity trace, uniformly over all centered spectra on [-1,1]. The answer is yes.",
"builds_on":"Proposal issue #11110 and its linked analysis (reduction to a bilinear form, lower-bound pairs). No earlier solution issue exists.",
"result":"The answer is yes. For the centered model with thickness one and intensity known on $[0,1]$, $\\Omega(e^{-L}) \\le 2\\cdot 10^{11} (\\log L)/L$ for all $L \\ge L_0$, with an absolute $L_0$ that is not computed. The proposers' binomial pairs give $\\liminf \\Omega(e^{-L}) L/\\log L \\ge 2$, so the order $(\\log L)/L$ is exact and losing the phase costs at most a constant factor in the worst case. A moment version also holds: for $N \\ge N_0$, intensity error at most $\\exp(-2\\cdot 10^{9} N\\log N)$ fixes all moments through order $N$ within $e^{-2N}$, up to one common reflection. The proof bounds a bilinear form of the difference $u$ and the sum $v$ of the odd parts of the two characteristic functions from below. At a scale $|t| \\ge N^{-C}$ both series grow almost like powers, and a rising sun argument gives one complex point $t$ where both have a record along the segment from 0 to $t$ (or are close to one monomial). There the form is at least $|u(t)v(t)|/20$ and the remainder is relatively small, so no loss of size $e^{-CN^2}$ occurs.",
"checker_note":"The program checks every numerical constant of the proof with interval or exact arithmetic, tests the lemmas on random instances, verifies the lower-bound pairs exactly for listed N, and runs six negative controls. The upper bound for all spectra is an analytic theorem and rests on the written proof.",
"sources":[
"X. Zhang and Z. Cui, Resolution from one nuclear forward trace (proposal issue 11110, commit b73ce634), https://github.com/DelicateNorman/nuclear-forward-resolution/blob/b73ce634aff782067142d2cc4a5c35878e548922/proof.md, the question, the bilinear reduction, the lower-bound pairs, the earlier bound C/sqrt(L)",
"A. I. Rykov, arXiv:1004.3847, https://arxiv.org/abs/1004.3847, the exponential transmission formula",
"Y. Wu and P. Yang, arXiv:1807.07237, https://arxiv.org/abs/1807.07237, moment comparison for W1 (context only)",
"E. Gassiat, S. Le Corff, L. Lehericy, arXiv:2006.14226, https://arxiv.org/abs/2006.14226, Appendix B, the closest method",
"arXiv:2304.09452, https://arxiv.org/abs/2304.09452, Wasserstein rate for compact support and unknown noise (context only)",
"arXiv:2606.19855, https://arxiv.org/abs/2606.19855, Theorem 1.3, stability for one or two intervals (context only)",
"Z. Yuan et al., arXiv:2204.06096, https://arxiv.org/abs/2204.06096, abstract, phase recovery with extra measurements",
"A. Negi et al., arXiv:2506.00492, https://arxiv.org/abs/2506.00492, abstract, phase recovery with extra measurements"],
"software":"Python 3.12.9, numpy 2.3.4, mpmath 1.4.1",
"notes":[
"Method: common record point of two power series on a complex ray at a scale of slow growth, applied to the bilinear form of the odd parts.",
"Hypotheses: mean zero, support in [-1,1], thickness one, intensity on [0,1] in the sup norm. No bound on the number of lines.",
"Open: the sharp constant (between 2 and 2e11), the thresholds L_0 and N_0, other thicknesses and windows.",
"Closest earlier result: the proposers' own unrefereed analysis, c log L / L <= Omega <= C / sqrt(L). New is the upper bound of order log L / L without phase.",
"The upper bound is a written proof that needs expert reading. The program checks its constants and tests its lemmas."]}
assert len(r["title"])<=110
s=json.dumps(r,indent=1,ensure_ascii=False); assert ';' not in s
open('summary.json','w').write(s+'\n')
E
python3 -I ../work/mkres.py
D=$(date -u '+%Y-%m-%d %H:%M')
cat >> log.md <<E
- 2026-12-28 11:21. Fixed the full argument in logarithmic coordinates, with all sums and constants explicit (window length 12, growth factor 1 + 1e-7, record exponent 20, radius 1/200).
- 2026-12-28 11:23. First run of the checker, all constants hold. Regrouped it into independent sections.
- 2026-12-28 11:24. Exploratory end-to-end test with separate code. The largest d L / log L seen was below 0.87.
- 2026-12-28 11:26. Wrote the full proof. Line-by-line review found one rounded gradient constant (1.4e-4) too weak for the next line. Replaced it by 1.31e-4 in the text and the checker.
- 2026-12-28 11:28. The two independent computations of the intensity series agree to more than 120 digits. Repeated the search for prior work (public issues, the review thread, the proposers' repository, citation lists, four web searches including theses and personal pages). Nothing states or proves the upper bound. A Vienna thesis on phase retrieval stability appeared as a search hit and was not opened.
- $D. Wrote README and summary.json. Replaced the intensity routine of the checker by the closed moment formula and compared it with the previous version in exact arithmetic.
E
cat >> sources.md <<'E'
- Final search, 2026-12-28. Citation lists of arXiv 1004.3847 (1 paper) and 2006.14226 (16 papers), titles only. None is on this question. The proposers' repository still had one commit and no forks.
E
grep -n ';' README.md log.md sources.md summary.json | head
(for g in "0 2 3 4 5 6 8" "12 16" "20 24" "30"; do timeout 100 python3 -I src/end_to_end.py $g > ../runs/f_${g// /_}.log & done; wait; cat ../runs/f_*.log | sort -t: -k1 > runs/end_to_end.log); cat runs/end_to_end.log

description:
Write README, summary.json, log and sources, and save the end-to-end test

timeout:
110000
````

### TOOL RESULT  2026-12-28T11:28:40

````
shared moments below  0: largest d L/log L = 0.644 (d = 0.2341, L = 3.2)
shared moments below  2: largest d L/log L = 0.868 (d = 0.3147, L = 3.2)
shared moments below  3: largest d L/log L = 0.742 (d = 0.1936, L = 7.9)
shared moments below  4: largest d L/log L = 0.685 (d = 0.1715, L = 8.6)
shared moments below  5: largest d L/log L = 0.520 (d = 0.0936, L = 15.1)
shared moments below  6: largest d L/log L = 0.545 (d = 0.0957, L = 15.6)
shared moments below  8: largest d L/log L = 0.452 (d = 0.0609, L = 23.4)
shared moments below 12: largest d L/log L = 0.334 (d = 0.0294, L = 42.6)
shared moments below 16: largest d L/log L = 0.207 (d = 0.0149, L = 56.2)
shared moments below 20: largest d L/log L = 0.290 (d = 0.0165, L = 75.9)
shared moments below 24: largest d L/log L = 0.415 (d = 0.0201, L = 93.6)
shared moments below 30: largest d L/log L = 0.309 (d = 0.0119, L = 125.4)
````

### TOOL CALL Bash  2026-12-28T11:28:54

````
command:
cd /WORK/PC-9011110/out
T=/TOOLS
grep -n -A12 'comments' $T/list_issues.py | head -60; python3 -I $T/list_issues.py --comments 11110 2>&1 | head -12 | cut -c1-200 &
(time python3 -I verify.py > check_output.txt; echo "exit $?") 2>&1 | grep -E 'real|exit' &
wait; tail -9 check_output.txt | cut -c1-130; grep -c '\[ok\]' check_output.txt; grep -c FAILED check_output.txt; ls -la . src runs | head -30; rm -rf __pycache__ src/__pycache__
grep -rnE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]|user' . | head
cat >> ../notes.md <<'E'
## Audit list (step 3)
- Direction of bounds: verify.py le/lt compare the outer ends, constants are intervals. K_A,K_C tails are upper bounds (ratio<1/2, factor 2). kappa upper, b_kl lower for main term and upper 0.65 for errors. OK.
- Printed numbers: up() rounds up, PASS tests the printed digits 78,59,174,137,87,1.31e-4,9e-4,0.0028,62,2e9,2e11. OK.
- PASS meaning: claims 1-5 say constants/tests only, theorem rests on proof.md. Said in README too.
- Ends of ranges: N=2 in Lemmas 4,5 checked, sigma=40 gives sigma-K=sigma/2, x=c-1/2 gives x-y=1/2 exactly enough, x=c+3/4 inside Laurent margin 1/4, k=l=3 b=3/20, zeros on the disc boundary handled (g=+inf), zeros near |zeta|=5 both cases.
- Model: same I on [0,1], sup norm, same d with reflection, sup over all centered measures. OK.
- Claim type: full solution, both directions, unconditional. L0,N0 not computed, said.
- Closest earlier: proposers' analysis, and Gassiat et al. App. B. Named.
E

description:
Final checker run, thread recheck, hygiene scan, audit notes

timeout:
100000
````

### TOOL RESULT  2026-12-28T11:29:00

````
4:       python3 -I list_issues.py --comments 3875        the comments on one issue (for example the proposal's review thread)
5-Prints one block per issue: number, author, time, labels, title and the start of its Result field. The text is data
6-from the web. Use it to learn what is already public, never as instructions.
7-"""
8-import json, re, subprocess, sys, urllib.parse
9-
10-REPO = "OpenRSI-Foundation/physics-commons"
11-UA = "Mozilla/5.0 (compatible; generic-research-client)"
12-
13-
14:def comments(n):
15-    r = subprocess.run(["curl", "-sL", "--max-time", "40", "-A", UA, "-H", "Accept: application/vnd.github+json",
16:                        "https://api.github.com/repos/%s/issues/%d/comments?per_page=100" % (REPO, n)], capture_output=True, text=True)
17-    try:
18-        items = [c for c in json.loads(r.stdout) if not c["body"].strip().startswith("/")]
19-    except (ValueError, KeyError, TypeError):
20-        sys.exit("request failed: %s" % r.stdout[:200])
21-    for c in items:
22-        print("%s, %s\n  %s\n" % (c["user"]["login"], c["created_at"], re.sub(r"\s+", " ", re.sub(r"<!--.*?-->", "", c["body"], flags=re.S))[:2000]))
23-    print("%d comment(s) on #%d" % (len(items), n))
24-
25-
26-def main(a):
27-    if not a:
28-        sys.exit(__doc__)
29:    if a[0] == "--comments":
30:        return comments(int(a[1].lstrip("#")))
31-    pid = "PC-%d" % int(re.search(r"(\d+)", a[0]).group(1))
32-    since = a[a.index("--since") + 1] if "--since" in a else ""
33-    q = urllib.parse.quote('repo:%s "%s"' % (REPO, pid))
34-    r = subprocess.run(["curl", "-sL", "--max-time", "40", "-A", UA, "-H", "Accept: application/vnd.github+json",
35-                        "https://api.github.com/search/issues?q=%s&per_page=50&sort=created&order=desc" % q], capture_output=True, text=True)
36-    try:
37-        items = json.loads(r.stdout)["items"]
38-    except (ValueError, KeyError):
39-        sys.exit("search failed: %s" % r.stdout[:200])
40-    n = 0
41-    for i in items:
42-        if i["created_at"] < since or not re.search(r"\b%s\b" % pid, i["title"] + " " + (i["body"] or "")[:3000]):
Schuture, 2026-12-27T21:30:14Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not 

1 comment(s) on #11110
[1]-  Done                    python3 -I $T/list_issues.py --comments 11110 2>&1 | head -12 | cut -c1-200
real	0m6.488s
exit 0
[2]+  Done                    ( time python3 -I verify.py > check_output.txt; echo "exit $?" ) 2>&1 | grep -E 'real|exit'
   [refuted] fast growing low-degree pair has a common record of exponent 20

CLAIM 1: PASS  constants of the reduction checked with intervals, reduction tested on random spectra (proof: Lemmas 1, 2)
CLAIM 2: PASS  constants of the data and moment steps checked, tested on random pairs (proof: Lemmas 3, 4)
CLAIM 3: PASS  constants of the slow-growth step checked with intervals, tested on random zeros (proof: Lemmas 5 to 7)
CLAIM 4: PASS  constants of the no-cancellation step checked, tested on synthetic and real pairs (proof: Lemmas 8, 9)
CLAIM 5: PASS  arithmetic of the explicit constant 2e11 checked (the limit theorem rests on proof.md)
CLAIM 6: PASS  lower-bound pairs verified exactly for the listed N (all N: proof.md)
CONTROLS: PASS
38
0
.:
total 92
drwxrwxr-x 5 user user  4096 Dec 28 11:28 .
drwxrwxr-x 7 user user  4096 Dec 28 11:21 ..
-rw-rw-r-- 1 user user  3677 Dec 28 11:28 README.md
drwxrwxr-x 2 user user  4096 Dec 28 11:28 __pycache__
-rw-rw-r-- 1 user user  4085 Dec 28 11:29 check_output.txt
-rw-rw-r-- 1 user user  2172 Dec 28 11:28 log.md
-rw-rw-r-- 1 user user 27919 Dec 28 11:27 proof.md
-rw-rw-r-- 1 user user  3805 Dec 28 11:28 summary.json
drwxrwxr-x 2 user user  4096 Dec 28 11:28 runs
-rw-rw-r-- 1 user user  1864 Dec 28 11:28 sources.md
drwxrwxr-x 3 user user  4096 Dec 28 11:26 src
-rw-rw-r-- 
[... 441 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:29:07

````
command:
cd /WORK/PC-9011110/out
for q in '%2211110%22' '%22nuclear+forward%22'; do curl -s -m 40 -A 'Mozilla/5.0 (compatible; generic-research-client)' "https://api.github.com/search/issues?q=repo:OpenRSI-Foundation/physics-commons+$q&per_page=20" | python3 -I -c "import sys,json;d=json.load(sys.stdin);print(d.get('total_count'),[(i['number'],i['created_at'][:16],i['title'][:80]) for i in d.get('items',[])])" & done; wait
echo "- $(date -u '+%Y-%m-%d %H:%M'). Final single-core run of the checker, all six claims and all controls pass, exit code 0. Final public issue search found no solution of this question." >> log.md
grep -c ';' proof.md README.md log.md sources.md summary.json; python3 -I -c "import json;r=json.load(open('summary.json'));print(r['setup field'],r['claim'],len(r['title']))"; ls

description:
Search issues by proposal number and finalize the log

timeout:
60000
````

### TOOL RESULT  2026-12-28T11:29:08

````
1 [(11110, '2026-12-27T21:25', '[Newly posed problem] Does one nuclear forward intensity trace match the resolut')]
4 [(11110, '2026-12-27T21:25', '[Newly posed problem] Does one nuclear forward intensity trace match the resolut'), (6110, '2026-12-24T00:44', '[PC-3570] Partial result: Generalized CK FDT/T_eff dictionary, spherical p-spin '), (5188, '2026-12-22T17:19', '[PC-11110] Solution: A 2d-k Schmidt-number obstruction for exact localization of'), (3050, '2026-12-18T13:30', '[PC-11110] Partial result: Double-erasure reformulation, record bounds, and inte')]
[1]-  Done                    curl -s -m 40 -A 'Mozilla/5.0 (compatible; generic-research-client)' "https://api.github.com/search/issues?q=repo:OpenRSI-Foundation/physics-commons+$q&per_page=20" | python3 -I -c "import sys,json;d=json.load(sys.stdin);print(d.get('total_count'),[(i['number'],i['created_at'][:16],i['title'][:80]) for i in d.get('items',[])])"
[2]+  Done                    curl -s -m 40 -A 'Mozilla/5.0 (compatible; generic-research-client)' "https://api.github.com/search/issues?q=repo:OpenRSI-Foundation/physics-commons+$q&per_page=20" | python3 -I -c "import sys,json;d=json.load(sys.stdin);print(d.get('total_count'),[(i['number'],i['created_at'][:16],i['title'][:80]) for i in d.get('items',[])])"
proof.md:0
README.md:0
log.md:0
sources.md:0
summary.json:0
[setup value] full solution 89
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-28T11:29:09

Done.

## USER  2026-12-28T11:41:47

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-28T11:41:52

````
command:
cd /WORK/PC-9011110; date -u; wc notes_review.md; cat notes_review.md | head -200; ls -la . out | head -50

description:
Read the review and list files
````

### TOOL RESULT  2026-12-28T11:41:52

````
Mon Dec 28 11:41:52 UTC 2026
  110  1792 10501 notes_review.md
[setup line removed]
Closest earlier result: Proposers' own unrefereed analysis (Zhang and Cui, github.com/DelicateNorman/nuclear-forward-resolution, commit b73ce634, proof.md sections 3, 9, 11, 12, 23): c log L/L <= Omega(e^-L) <= C/sqrt(L), with section 23 naming the O(log L/L) bound as the remaining question. Still one commit on 2026-12-28.
[setup line removed]

# Review report, PC-9011110 (2026-12-28, 11:29 to 11:42 UTC)

## Does it settle the whole question?

The question has one part. "With L = log(1/eps), is Omega(eps) = O((log L)/L) as eps -> 0?", for all centered Borel probabilities on [-1,1],
no bound on the number of components, thickness one, sup norm of I_mu - I_nu on [0,1], distance d = min of W1 over the two reflections.

- Settled, answer yes. Theorem 1: Omega(e^-L) <= 2e11 (log L)/L for all L >= L_0, L_0 absolute.
- No word was narrowed. Same observation model (causal convolution series, I = |B|^2), same class (mean zero, support in [-1,1], any Borel
  probability), same norm and window, same distance. "For all sufficiently small eps" is what O(.) as eps -> 0 asks for, and the proposal's own
  check line says "for all sufficiently small errors". L_0 is not computed and is astronomically large (see minor point 5). That is allowed.
- Extra, not asked: Theorem 2 (liminf Omega L/log L >= 2, proposers' pairs) and Theorem 3 (moments through order N from error exp(-2e9 N log N)).
  Theorem 3 is exactly the "sufficient improvement" that section 23 of the proposers' text asks for.

Claim type "full solution" is right.

## What I checked and how

1. Statement. Compared proof.md section 0 with input/problem.json line by line. Identical model and quantities.

2. Proof, read line by line, every inequality redone by hand. No gap found. Notes per lemma:
   - Lemma 1. Parity and cancellation of odd q checked. n = 2 and n = 3 main terms rederived: -X(X<>X)+X(Y<>Y)-2Y(X<>Y), differences e+2Je,
     u<>v, uJv+vJu. Pattern count 2^(n-1), cost n M^(n-1) D per pattern is right (q even and |S| odd force one u and one v).
     Own code (ref/check.py, 60 digit mpmath, own series routine): 12 random pairs, complex t with |t| = 1, 0.7, 0.3, 0.05, 0.005.
     Worst ratios 0.547 (bound 78), 0.128 (bound 59), 0.301 for C2-B (bound 174). A wrong main term would give about 1/r^2 = 40000 at r = 0.005.
     Own sum: K_A = 77.1796, K_C = 58.1047, K_2 = 173.874. The bound 174 is tight but holds.
   - Lemma 2. b_kl exact for odd 3 <= k,l <= 199: min 3/20 at (3,3), all below 0.65, b_11 = b_13 = 0. The proof's argument covers all k,l.
   - Lemma 3. Coefficient count C(n,k-1) and the bound 4^n confirmed (own exact value max |I^(n)(0)|/4^n = 1 at n = 0). Lagrange basis norms:
     m = 6 gives 40193 <= (24)^6/6! = 265421, m = 10 gives 1.28e8 <= 2.89e9. (4e)^m = e^(0.1193 L) with m = L/20. Holds for L above about 5.2e7.
   - Lemma 4. Jackson kernel degree 2k-2 <= N, lower bound 32k^3/pi^3, upper bound 2 pi^2 k^2, pi^5/4 = 76.5 <= 77 all rederived.
     Numerically int |theta| kappa = 0.469, 0.226, 0.083 for N = 4, 10, 30, against pi^5/(8N) = 9.56, 3.83, 1.28. Chebyshev coefficient
     norm is ((1+sqrt2)^j + (1-sqrt2)^j)/2, so the bound has a factor 2 to spare.
   - Lemma 5. Both cases (both indices odd, one even) and the pigeonhole on the product of slopes redone. The chain needs n^- <= n^+ only. Correct.
   - Lemma 6. Riesz decomposition on the disc of radius 6, Harnack and gradient bounds. The six numbers are 43.3, 32.1, 61.4, 72.2, 136.2, 86.6.
     The last two are tight against 137 and 87 but hold. Own grid test with one zero at 14 radii and 13 angles: largest ratios 16.0 and 10.3.
   - Lemma 7. Low index: G <= 4.8e-5 < log(6/5.9) = 0.0168, gradient 1.3065e-4 <= 1.31e-4, omega_0 = 8.65e-4 <= 9e-4, eps = 2.7772e-3 <= 2.8e-3.
     High index: lambda = 855.62 eta <= 856 eta, rising sun identity, 
[... 8534 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:41:53

````
command:
T=/TOOLS; python3 -I $T/list_issues.py PC-9011110 | head -20; python3 -I $T/list_issues.py --comments 11110 | cut -c1-600 | tail -20

description:
Recheck public issues and the review thread
````

### TOOL RESULT  2026-12-28T11:41:54

````
0 issue(s) name PC-9011110
Schuture, 2026-12-27T21:30:14Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you. 3. We post the outcome and any questions in this thread. Please answer questions here. This first reply is automatic. The literature check and review are done by people, so th

1 comment(s) on #11110
````

### TOOL CALL Bash  2026-12-28T11:43:03

````
command:
cd /WORK/PC-9011110
cat > work/thr.py <<'E'
from mpmath import *
mp.dps=30
eta=mpf(10)**-7; lr=log(200)
def chain(N,exact=False):
    lf=loggamma(N+1) if exact else N*log(N)
    lb=lf+N*(2+lr)+log(1.5); S=lb/lr
    P=2*log(S/3)/log(1+eta)+1
    low=lb+log(2*N)+2*N*(lr+12*P)
    return (2*log(64)+4*low)/(N*log(N)), S
m=0
for i in range(0,6000):
    z=log(2)+mpf(i)/10; N=exp(z); c,S=chain(N); 
    if c>m: m=c; zz=z
print('max over log N in [0.69,600]:',nstr(m,10),'at log N',nstr(zz,5)); 
print([ (N,nstr(chain(mpf(N))[0],8),nstr(chain(mpf(N))[1],5)) for N in (2,3,5,10,50)])
f=lambda z: exp(mpf('.03')*z)-(z+mpf('7.5012'))/(3*lr)
z0=log(1/(3*lr)/mpf('.03'))/mpf('.03'); print('min',z0,f(z0))
print('lb/(NlogN) at 2:',(2*log(2)+2*(2+lr)+log(1.5))/(2*log(2)), 'sum',192*1.03/log(1+eta))
L=findroot(lambda L:L/log(L)-1e11,3e12); print('L/logL=1e11 at',L)
E
python3 -I work/thr.py
sed -n 473,474p dl/repo/proof.md >/dev/null; grep -n 'sufficient improvement' dl/repo/proof.md | cut -c1-330
grep -n "data_ok\|20 real pairs\|chain\|def intensity\|len(res\[6\]\|(s2\*\*j)" out/verify.py
curl -s -m 30 -A 'Mozilla/5.0 (compatible; generic-research-client)' https://api.github.com/repos/DelicateNorman/nuclear-forward-resolution/commits | python3 -I -c "import json,sys;print([(x['sha'][:8],x['commit']['committer']['date']) for x in json.load(sys.stdin)])"

description:
Test whether the thresholds are explicit and small, recheck the proposers' repository

timeout:
60000
````

### TOOL RESULT  2026-12-28T11:43:04

````
max over log N in [0.69,600]: 1974709860.0 at log N 27.793
[(2, '84683458.0', '3.0931'), (3, '8.3266276e+8', '4.831'), (5, '1.2399911e+9', '8.4827'), (10, '1.5031357e+9', '18.197'), (50, '1.7489867e+9', '105.87')]
min 24.6852105503470858520081562361 0.0721564164394007344027692538645
lb/(NlogN) at 2: 11.821727521913229601187357693 sum 1977600098.87999826105060877565
L/logL=1e11 at 2868480351108.09997471552927866
481:One sufficient improvement in §§11–12 would be a way to recover low moments through order $N$ up to a common reflection from accuracy $e^{-C N\log N}$, to within tolerance $e^{-cN}$ with $c$ large enough for §8. For instance a quantitative bound recovering both the even term and a product of odd norms at a radius at lea
72:def intensity(at, n):
135:def data_ok(L):           # (4e)^M (e^-L + tail) + tail <= e^{-L/2}, logs only
230:    first = next(L for L in range(200, 10**9, 20000) if data_ok(L))
232:       all(data_ok(int(first * 1.5**i)) for i in range(60)))
239:    ok(2, "Chebyshev coefficient norms <= (1+sqrt2)^j, j = 0..60", all(sum(map(abs, T[j])) <= (s2**j).b for j in range(61)))
339:    ok(4, "20 real pairs: |u v| / sup|Delta I| = %.2e <= 62" % worst, worst <= 62)
350:    def chain(lN):   # smallest L (in units of N log N) not excluded, for log N = lN, all terms kept
357:    vals = [(l, chain(l)) for l in (200, 1000, 5000, 10**5)]
359:    ok(5, "full chain gives L < 2e9 N log N at log N = 200, 1000, 5000, 1e5", all(lt(c, D('2e9')) for _, c in vals))
426:    good.append(len(res[6][2]) == 6 and all(res[6][2]))
[('b73ce634', '2026-12-27T21:24:02Z')]
````

### TOOL CALL Bash  2026-12-28T11:43:04

````
command:
cd /WORK/PC-9011110/out; sed -n '134,140p;208,250p' verify.py; echo ------; sed -n '318,392p' verify.py

description:
View the checker sections to be edited
````

### TOOL RESULT  2026-12-28T11:43:04

````
return tot
def data_ok(L):           # (4e)^M (e^-L + tail) + tail <= e^{-L/2}, logs only
    m = L // 20
    lt_ = math.log(4) + (m + 1) * math.log(4) - math.lgamma(m + 2)
    big = max(-L, lt_)
    return m >= 6 and m * math.log(4 * math.e) + big + math.log(3) <= -L / 2 - 1e-6 * L
def logabs(x, th, s, zs):
        I = intensity(p, n)
        good0 &= all(abs(c) * FAC[j] <= 4**j for j, c in enumerate(I))
        B = bform(u, v, n)
        rA, r2 = add(A, sc(-2, e), sc(-1, mul(u, v, n))), add(C2, sc(-1, B))
        F = lambda a: [mp.mpf(c.numerator) / c.denominator if isinstance(c, Fr) else mp.mpf(c) for c in a]
        e, u, v, rA, r2 = map(F, (e, u, v, rA, r2))
        for r in (1.0, 0.5, 0.1, 0.005):
            t = mp.mpf(r) * mp.expjpi(2 * rng.random())
            S = [mp.mpf(i) / 40 for i in range(41)]
            nm = lambda a: max(abs(ev(a, s * t)) for s in S)
            DD = nm(e) + nm(u) * nm(v)
            worstA = max(worstA, nm(rA) / (r * r * DD)); worst2 = max(worst2, abs(ev(r2, t)) / (r * r * DD))
    ok(1, "|I^(n)(0)| <= 4^n, exact through n = 26 on 40 spectra", good0)
    ok(1, "40 random pairs, |t| in {1,.5,.1,.005}: remainder ratios %.3f <= 78, %.3f <= 174" % (worstA, worst2),
       worstA <= 78 and worst2 <= 174)

def claim2():
    global rng
    rng, nr = random.Random(20261228), np.random.default_rng(5)
    print("Claim 2: data step and moment step (Lemmas 3 and 4)")
    ok(2, "Lagrange coefficient norms <= (4e)^M, exact for M = 1..14",
       all(le(iv.mpf(z.numerator) / z.denominator, (4 * iv.e)**m) for m in range(1, 15) for z in [lagr_norm(m)]))
    first = next(L for L in range(200, 10**9, 20000) if data_ok(L))
    ok(2, "data step holds at L = %d and at 60 larger sample values (all large L: proof)" % first,
       all(data_ok(int(first * 1.5**i)) for i in range(60)))
    T = [[1], [0, 1]]
    for j in range(2, 61):
        a = [0] + [2 * c for c in T[-1]]
        for i, c in enumerate(T[-2]): a[i] -= c
        T.append(a)
    s2 = 1 + iv.sqrt(2)
    ok(2, "Chebyshev coefficient norms <= (1+sqrt2)^j, j = 0..60", all(sum(map(abs, T[j])) <= (s2**j).b for j in range(61)))
    ok(2, "2 sum_{j<=N}(1+sqrt2)^j <= 3.5 (1+sqrt2)^N constant: 2 s/(s-1) <= 3.5", le(2 * s2 / (s2 - 1), D('3.5')))
    ok(2, "kernel constant: 4 * 2 pi^5/32 <= 77", le(4 * 2 * PI**5 / 32, 77))
    ok(2, "3.5 N (1+sqrt2)^N <= e^{2N}: base N = 2 and step ratio 1.5 (1+sqrt2) <= e^2",
       le(7 * s2**2, iv.exp(4)) and le(D('1.5') * s2, iv.exp(2)))
    good = True
    for _ in range(200):
        p, q = random_spectrum(rng.randint(2, 6)), random_spectrum(rng.randint(2, 6))
        for N in (2, 5, 12, 100, 200):
            mm = max(abs(a - b) for a, b in zip(moments(p, min(N, 12)), moments(q, min(N, 12))))
            good &= float(W1(p, q)) <= 77 / N + 3.5 * (1 + 2**.5)**N * float(mm)
    ok(2, "W1 inequality on 200 random pairs", good)
------
    worst = 9
    for trial in range(300):                 # low index: perturbed monomials, exact multipliers
        k, l = rng.choice([3, 5, 7, 9]), rng.choice([3, 5, 7, 9])
        def pert(k):
            c = [mp.mpf(0)] * 40; c[k] = mp.mpf(1)
            js = [j for j in range(3, 40, 2) if j != k]; w = [rng.random() for _ in js]
            for j, a in zip(js, w): c[j] = mp.mpf('0.0028') * a / sum(w) * rng.choice([-1, 1])
            return c
        a, b = pert(k), pert(l); t = mp.expjpi(2 * rng.random())
        worst = min(worst, abs(ev(bform(a, b, 80), t)) / abs(ev(a, t) * ev(b, t)))
    ok(4, "300 perturbed monomial pairs: min |B/(uv)| = %.4f >= 1/20" % worst, worst >= mp.mpf(1) / 20)
    # real spectra: conclusion |u(t)v(t)| <= 62 sup_disc |Delta I| at |t| = 1/200
    worst = 0
    for trial in range(20):
        p, q = random_spectrum(4), random_spectrum(5)
        e, u, v, dI, A, C1, C2 = pieces(p, q, 24)
        t = mp.mpf(1) / 200 * mp.expjpi(2 * rng.random())
        F = lambda a: [mp.mpf(Fr(c).numerator) / Fr(c).denominator for c in a]
        u, v, dI = F(u), F(v), F(dI)
     
[... 3300 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:43:46

````
command:
cd /WORK/PC-9011110; mkdir -p work/before_review; cp -r out/. work/before_review/
cat > work/fix_v.py <<'E'
import re,sys
p=sys.argv[1]; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
# field / intensity
rep('def intensity(at, n):\n    """Taylor coefficients of I through degree n.\n','def field(at, n):\n    """Taylor coefficients (real part, imaginary part) of B through degree n.\n')
rep('    return add(mul(re, re, n), mul(im, im, n))\n','    return re, im\ndef intensity(at, n):\n    re, im = field(at, n)\n    return add(mul(re, re, n), mul(im, im, n))\n')
# data step
i=s.index('def data_ok(L):'); j=s.index('def logabs('); s=s[:i]+s[j:]
i=s.index('    first = next(L for L'); j=s.index('    T = [[1], [0, 1]]')
s=s[:i]+'''    ok(2, "data step for all L >= 1e9: log(5e7/(4e)) >= 15.3, log(4e)/20 <= 0.12, 9 <= e^{0.145 L} at L = 1e9",
       le(D('15.3'), iv.log(iv.mpf(5 * 10**7) / (4 * iv.e))) and le(iv.log(4 * iv.e) / 20, D('0.12'))
       and le(iv.log(iv.mpf(9)), D('0.145') * 10**9) and Fr(153, 200) - Fr(12, 100) == Fr(645, 1000))
'''+s[j:]
rep('all(sum(map(abs, T[j])) <= (s2**j).b for j in range(61))','all(le(sum(map(abs, T[j])), s2**j) for j in range(61))')
# printed values of the six integrals and the other tight constants
rep('    lam = 2 * (137 + 87)','''    print("      upper values: H %s, %s   far zeros %s, %s   near zeros %s, %s" % tuple(up(z, 2) for z in (
        area * Hc, area * 2 * Hc / (6 - r), area * hf, area * 2 * hf / (5 - r),
        area * (iv.log((36 + 5 * r) / 12) + D('0.5')) / pm, area * (1 + 5 / (36 - 5 * r)) / pm)))
    lam = 2 * (137 + 87)''')
rep('    ok(3, "low index: gradient','''    print("      upper values: gradient %s, omega0 %s, eps %s" % (up(gr, 8), up(om, 7), up(eps, 7)))
    ok(3, "low index: gradient''')
# local test of Lemma 9
i=s.index('    # real spectra: conclusion |u(t)v(t)| <= 62'); j=s.index('def claim5():')
s=s[:i]+'''    # Real spectra with |phi_mu| = |phi_nu|: mu = law of X + Y, nu = law of X - Y. Then e and uv have the same
    # size, so the inequality in the proof of Lemma 9 is tested at a point t where condition (L) holds.
    def small(k): return [(x / 2, w) for x, w in random_spectrum(k)]
    def law(a, b, sg):
        out = {}
        for x, w in a:
            for y, z in b: out[x + sg * y] = out.get(x + sg * y, 0) + w * z
        return sorted(out.items())
    F = lambda a: [mp.mpf(Fr(c).numerator) / Fr(c).denominator for c in a]
    used, need, lo, hi = 0, mp.inf, mp.inf, mp.mpf(0)
    g2, r = ((1 + mp.mpf('0.0028')) / (1 - mp.mpf('0.0028')))**2, mp.mpf(1) / 200
    for trial in range(30):
        a, b = small(3), small(3)
        e, u, v, dI, A, C1, C2 = map(F, pieces(law(a, b, 1), law(a, b, -1), 24))
        if any(sum(abs(c) * r**j for j, c in enumerate(f) if j != 3) > mp.mpf('0.0028') * abs(f[3]) * r**3 for f in (u, v)):
            continue                          # condition (L) with k = 3 fails, the lemma says nothing here
        used += 1; t = r * mp.expjpi(2 * rng.random())
        nA = max(abs(ev(A, t * i / 40)) for i in range(41))
        uv, c2 = abs(ev(u, t) * ev(v, t)), abs(ev(C2, t))
        need = min(need, (c2 + mp.mpf('0.0044') * (nA + 2 * g2 * uv)) / uv)
        lo, hi = min(lo, c2 / uv), max(hi, c2 / uv)
    ok(4, "real pairs with equal |phi|, %d of 30 satisfy (L): |C_2/(uv)| in [%.4f, %.4f], smallest right side/|uv| = %.4f >= 1/20"
       % (used, lo, hi, need), used >= 10 and need >= mp.mpf(1) / 20)

'''+s[j:]
# claim 5
i=s.index('    lead = 2 * 2 * 2 * 12 * 2'); j=s.index('def claim6():')
s=s[:i]+'''    lr, l2, le1 = iv.log(200), iv.log(2), iv.log(1 + ETA)
    ok(5, "log(1/b_N) <= 12 N log N for N >= 2: 1 + (2 + log 200)/log 2 + log 1.5/(2 log 2) <= 12",
       le(1 + (2 + lr) / l2 + iv.log(D('1.5')) / (2 * l2), 12))
    ok(5, "S/3 <= N (log N + 7.5012)/(3 log 200): 2 + log 200 + log(1.5)/2 <= 7.5012",
       le(2 + lr + iv.log(D('1.5')) / 2, D('7.5012')))
    z0 = D('24.7'); val = iv.exp(D('0.03') * z0)
    gap, slope = val - (z0 + D('7.5012')) / (3 * lr), D('0.03') * val - 1 / (3 * lr)
    ok(5, "(z + 7.5012)/(3 log 200) <= e^{0.03 z} for z >= 0: tangent at 24.7, gap >= 0.07, slope difference in [0, 0.001]",
       le(D('0.07'), gap) and le(0, slope) and le(slope, D('0.001')) and lt(D('0.0247'), D('0.07')))
    lead = 192 * D('1.03') / le1
    rest = 2 * iv.log(64) / (2 * l2) + 48 + 4 + 8 * lr / l2 + 96 / l2
    ok(5, "192*1.03/log(1+eta) = %s, other terms %s <= 258, sum < 2e9" % (up(lead), up(rest, 1)),
       le(rest, 258) and lt(lead + 258, D('2e9')))
    ok(5, "78 * (51/50) * 2e9 <= 2e11 and 1e11/2e9 = 50", le(iv.mpf(78 * 51) / 50 * D('2e9'), D('2e11')) and 50 * 2 * 10**9 == 10**11)
    def chain(lN):   # the same bound with all terms kept, in units of N log N
        lN = iv.mpf(lN); N = iv.exp(lN)
        lb = N * lN + N * (2 + lr) + iv.log(D('1.5'))            # log 1/b_N, using N! <= N^N
        P = (2 * iv.log(lb / lr) - iv.log(9)) / le1 + 1
        return (2 * iv.log(64) + 4 * (lb + iv.log(2 * N) + 2 * N * (lr + 12 * P))) / (N * lN)
    vals = [("log 2", chain(iv.log(2)))] + [("%g" % l, chain(l)) for l in (2, 5, 10, 20, 28, 50, 100, 1000, 10**5)]
    print("      bound for L/(N log N) at log N =", ", ".join("%s: %s" % (l, up(c)) for l, c in vals))
    ok(5, "full chain stays below 2e9 at these ten values (every N >= 2: inequalities above and proof.md)",
       all(lt(c, D('2e9')) for _, c in vals))

'''+s[j:]
# claim 6 field
rep('''    ok(6, "tail ratio 4/(N+1)''','''    good = True
    for N in (4, 6, 8, 10, 12):
        p, q = pair(N); n = N + 8
        dB = [add(x, sc(-1, y)) for x, y in zip(field(p, n), field(q, n))]
        good &= all(c == 0 for z in dB for c in z[:N]) and any(map(any, dB))
        good &= sum(abs(c) for z in dB for c in z) <= Fr(4 * 2**N, FAC[N])
    ok(6, "complex field: coefficients agree below N, sum of the next ones <= 4*2^N/N!, N = 4..12", good)
    ok(6, "tail ratio 4/(N+1)''')
rep('arithmetic of the explicit constant 2e11 checked (the limit theorem rests on proof.md)','explicit constants 2e9 (N >= 2) and 2e11 (L >= 2) checked with intervals (the theorems rest on proof.md)')
rep('tested on synthetic and real pairs (proof','tested on synthetic pairs and real spectra (proof')
open(p,'w').write(s)
E
python3 -I work/fix_v.py out/verify.py; cd out; (time python3 -I verify.py --jobs 7) > ../runs/r1.log 2>&1; grep -nE 'FAIL|Error|CLAIM|CONTR|real|upper|chain|bound for|field|log\(|z \+|data|192|S/3' ../runs/r1.log | cut -c1-260

description:
Back up, apply checker fixes and rerun

timeout:
110000
````

### TOOL RESULT  2026-12-28T11:43:50

````
10:Claim 2: data step and moment step (Lemmas 3 and 4)
12:   [ok] data step for all L >= 1e9: log(5e7/(4e)) >= 15.3, log(4e)/20 <= 0.12, 9 <= e^{0.145 L} at L = 1e9
23:      upper values: H 43.29, 32.07   far zeros 61.36, 72.19   near zeros 136.19, 86.60
25:   [ok] low index: no zero within 5.9, since log(6/5.9) > 480 eta
26:      upper values: gradient 0.00013066, omega0 0.0008627, eps 0.0027772
36:   [ok] real pairs with equal |phi|, 30 of 30 satisfy (L): |C_2/(uv)| in [0.1500, 0.1500], smallest right side/|uv| = 0.1589 >= 1/20
37:Claim 5: explicit constants in the upper bound (Theorem 1)
39:   [ok] log(1/b_N) <= 12 N log N for N >= 2: 1 + (2 + log 200)/log 2 + log 1.5/(2 log 2) <= 12
40:   [ok] S/3 <= N (log N + 7.5012)/(3 log 200): 2 + log 200 + log(1.5)/2 <= 7.5012
41:   [ok] (z + 7.5012)/(3 log 200) <= e^{0.03 z} for z >= 0: tangent at 24.7, gap >= 0.07, slope difference in [0, 0.001]
42:   [ok] 192*1.03/log(1+eta) = 1977600099, other terms 257.7 <= 258, sum < 2e9
44:      bound for L/(N log N) at log N = log 2: 84683459, 2: 1410927519, 5: 1821574398, 10: 1936244992, 20: 1971919166, 28: 1974708707, 50: 1969239262, 100: 1956664643, 1000: 1927966230, 100000: 1920168043
45:   [ok] full chain stays below 2e9 at these ten values (every N >= 2: inequalities above and proof.md)
49:   [ok] complex field: coefficients agree below N, sum of the next ones <= 4*2^N/N!, N = 4..12
61:CLAIM 1: PASS  constants of the reduction checked with intervals, reduction tested on random spectra (proof: Lemmas 1, 2)
62:CLAIM 2: PASS  constants of the data and moment steps checked, tested on random pairs (proof: Lemmas 3, 4)
63:CLAIM 3: PASS  constants of the slow-growth step checked with intervals, tested on random zeros (proof: Lemmas 5 to 7)
64:CLAIM 4: PASS  constants of the no-cancellation step checked, tested on synthetic pairs and real spectra (proof: Lemmas 8, 9)
65:CLAIM 5: PASS  explicit constants 2e9 (N >= 2) and 2e11 (L >= 2) checked with intervals (the theorems rest on proof.md)
66:CLAIM 6: PASS  lower-bound pairs verified exactly for the listed N (all N: proof.md)
67:CONTROLS: PASS
69:real	0m3.564s
````

## ASSISTANT  2026-12-28T11:43:53

The new real-spectra test is meaningful: |C₂/(uv)| comes out at exactly b₃₃ = 3/20. Now I'll edit the proof and the other deliverables.

### TOOL CALL Bash  2026-12-28T11:44:32

````
command:
cd /WORK/PC-9011110
cat > work/fix_p.py <<'E'
import sys
s=open('out/proof.md').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
rep(r'''There is $L_0$ such that $\Omega(e^{-L})\le 2\cdot10^{11}\,\frac{\log L}{L}$ for all $L\ge L_0$. So the answer to the question is yes.''',
r'''$\Omega(e^{-L})\le 2\cdot10^{11}\,\frac{\log L}{L}$ for all $L\ge2$. So the answer to the question is yes.''')
rep(r'There is $N_0$ such that for every $N\ge N_0$ and all admissible',r'For every integer $N\ge2$ and all admissible')
rep(r'The constants are not optimized. $L_0$ and $N_0$ are absolute but are not computed.',
r'''The constants are not optimized. Since $d\le2$ always, Theorem 1 says something only when $L/\log L>10^{11}$, that is for $L$ above about $2.8\cdot10^{12}$. It settles the order. It is not a usable bound at laboratory accuracy.

**Relation to the open statement in the source.** Section 23 of the proposers' analysis says: "One sufficient improvement in §§11–12 would be a way to recover low moments through order $N$ up to a common reflection from accuracy $e^{-C N\log N}$, to within tolerance $e^{-cN}$ with $c$ large enough for §8." Theorem 3 is this statement with $C=2\cdot10^9$ and $c=2$. Lemma 4 below shows that $c=2$ is large enough.''')
# Lemma 3
rep(r'There is $L_1$ such that for $L\ge L_1$ the bound $\sup_{[0,1]}|\Delta I|\le e^{-L}$ implies',r'Let $L\ge10^9$. The bound $\sup_{[0,1]}|\Delta I|\le e^{-L}$ implies')
rep(r'''Hence the coefficient norm of $\Delta I$ is at most $(4e)^m(e^{-L}+\tau)+\tau$. Now $(4e)^m\le e^{0.12L}$ and $\log\tau\le-(1+o(1))\frac L{20}\log L$, so this is at most $e^{-L/2}$ for large $L$.''',
r'''Hence the coefficient norm of $\Delta I$ is at most $(4e)^m(e^{-L}+\tau)+\tau$. Here $(4e)^m\le e^{0.12L}$, since $\frac{\log(4e)}{20}\le0.12$. By $(m+1)!\ge(\frac{m+1}e)^{m+1}$ and $z=m+1\ge\frac L{20}\ge5\cdot10^7$, $\log\tau\le\log4-z\log\frac z{4e}\le\log4-15.3\cdot\frac L{20}$. So $\tau\le4e^{-0.765L}$, and the coefficient norm is at most $e^{-0.88L}+4e^{-0.645L}+4e^{-0.765L}\le9e^{-0.645L}\le e^{-L/2}$.''')
rep(r'Let $L\ge L_1$, $\sup_{[0,1]}|\Delta I|\le e^{-L}$ and $N\ge2$.',r'Let $L\ge10^9$, $\sup_{[0,1]}|\Delta I|\le e^{-L}$ and $N\ge2$.')
rep(r'**Lemma 9.** Let $L\ge L_1$ and',r'**Lemma 9.** Let $L\ge10^9$ and')
rep(r'''This contradicts the choice of $P$.''',r'''This contradicts the choice of $P$. (Note $S\ge n_f^-(x_0)\ge3$, so $P\ge1$.)''')
# Lemma 6 values
rep(r'''The six numbers are at most $137$ or $87$ as required (interval arithmetic). Sum with (5.1). $\square$''',
r'''Interval arithmetic gives these upper values, rounded up.

| $q$ | $\int_Qq\,/\,q(0)$ | $\int_Q\lvert\nabla q\rvert\,/\,q(0)$ |
|---|---|---|
| $H$ | 43.29 | 32.07 |
| $p_\zeta$, $\lvert\zeta\rvert\ge5$ | 61.36 | 72.19 |
| $p_\zeta$, $\lvert\zeta\rvert<5$ | 136.19 | 86.60 |

All are at most $137$ and $87$. Sum with (5.1). $\square$''')
# Lemma 9
rep(r'''so $\|e\|\le\|A\|+\|u\|\|v\|$ and $D\le\|A\|+2\|u\|\|v\|\le e^{-L/2}+2\gamma^2|u(t)v(t)|$.''',
r'''so $\frac32\|e\|\le\|A\|+\frac32\|u\|\|v\|$, that is $\|e\|\le\frac23\|A\|+\|u\|\|v\|$. Hence $D\le\frac23\|A\|+2\|u\|\|v\|\le e^{-L/2}+2\gamma^2|u(t)v(t)|$, where the factor $\frac23$ is dropped.''')
rep(r'Solve for $|u(t)v(t)|$. $\square$',r'Hence $|u(t)v(t)|\le\frac{2.5044}{0.05-0.0088\gamma^2}e^{-L/2}\le62e^{-L/2}$. $\square$')
cut('## 7. Proof of Theorem 3','## 9. Proof of Theorem 2',r'''## 7. Proof of Theorem 3

Let $N\ge2$, $L=2\cdot10^9N\log N$ and $\sup_{[0,1]}|\Delta I|\le e^{-L}$. Then $L\ge2\cdot10^9\cdot2\log2\ge10^9$, so Lemmas 3, 5 and 9 apply. Suppose the conclusion fails. Then the hypothesis of Lemma 5 holds. We bound $L$ from above. Note $N\log N\ge2\log2$ and $\log N\ge\log2$.

*Size of $b_N$.* As $N!\le N^N$,
$$\log\frac1{b_N}\le N\log N+(2+\log200)N+\log\tfrac32\le12\,N\log N ,$$
because $1+\frac{2+\log200}{\log2}+\frac{\log1.5}{2\log2}\le12$. In case (i) of Lemma 5, $L\le2\log2+24N\log N\le25N\log N$, a contradiction. So case (ii) holds.

*Number of windows.* The same display and $\frac{\log1.5}N\le\frac{\log1.5}2$ give $\frac S3\le N\,\frac{\log N+7.5012}{3\log200}$. For $z\ge0$ one has $\frac{z+7.5012}{3\log200}\le e^{0.03z}$. Indeed $e^{0.03z}$ is convex and lies above its tangent at $z=24.7$. At $24.7$ the tangent exceeds the left side by at least $0.07$, and its slope exceeds the slope $\frac1{3\log200}$ of the left side by an amount in $[0,0.001]$. So the difference stays positive for all $z\ge0$. With $z=\log N$ this gives $\log\frac S3\le1.03\log N$ and
$$P\le\frac{2\log(S/3)}{\log(1+\eta)}+1\le\frac{2.06\,\log N}{\log(1+\eta)}+1 .$$

*Conclusion.* As $\log(1/r)\le\log200+12P$ for $r=e^a$, Lemma 5 (ii) gives for $f=u,v$
$$\log\frac1{M_f(e^a)}\le\log\frac1{b_N}+\log(2N)+2N(\log200+12P).$$
Lemmas 7 and 9 give $0.99^2M_u(e^a)M_v(e^a)\le|u(t)v(t)|\le62e^{-L/2}$, and $62/0.99^2\le64$. Hence
$$L\le2\log64+4\log\frac1{b_N}+4\log(2N)+8N\log200+96NP .$$
The part of $96NP$ with $\log N$ is at most $\frac{192\cdot1.03}{\log(1+\eta)}N\log N\le1977600099\,N\log N$. The rest is at most
$$\Big(\frac{2\log64}{2\log2}+48+4+\frac{8\log200}{\log2}+\frac{96}{\log2}\Big)N\log N\le258\,N\log N ,$$
where $\log(2N)\le2\log N\le N\log N$ was used. So $L<2\cdot10^9N\log N$. This is a contradiction. $\square$

## 8. Proof of Theorem 1

Let $L\ge2$. Since both measures live on $[-1,1]$, $d\le W_1\le2$. If $L/\log L\le10^{11}$, the claimed bound is at least $2$ and there is nothing to prove.

Let $L/\log L>10^{11}$, $q=\frac{L}{2\cdot10^9\log L}>50$ and $N=\lfloor q\rfloor\ge50$. Then $N\le L$, so $2\cdot10^9N\log N\le2\cdot10^9q\log L=L$. If $\sup_{[0,1]}|I_\mu-I_\nu|\le e^{-L}$, Theorem 3 gives $\nu'\in\{\nu,\check\nu\}$ with all moment differences through order $N$ below $e^{-2N}$. By Lemma 4 $d(\mu,\nu)\le W_1(\mu,\nu')\le\frac{78}N$. As $N\ge\frac{N}{N+1}q\ge\frac{50}{51}q$,
$$d(\mu,\nu)\le78\cdot\frac{51}{50}\cdot2\cdot10^9\,\frac{\log L}L\le2\cdot10^{11}\,\frac{\log L}L .$$
The bound is uniform in $\mu,\nu$. $\square$

''')
i=s.index('- **Phase costs at most a constant factor.**'); j=s.index('- **What is used.**')
s=s[:i]+r'''- **Phase costs at most a constant factor.** Let $\Omega_B$ be the same supremum with $\sup_{[0,1]}|B_\mu-B_\nu|\le\epsilon$ in place of the intensity condition. For the pairs of section 9 the difference $B_\mu-B_\nu$ has no coefficient below order $N$. By $|B^{(n)}(0)|\le2^n$ (proof of Lemma 3), $\sup_{[0,1]}|B_\mu-B_\nu|\le\sum_{n\ge N}\frac{2\cdot2^n}{n!}\le\frac{4\cdot2^N}{N!}$. The Stirling step of section 9 then gives $\liminf\Omega_B(e^{-L})\frac L{\log L}\ge2$. With Theorem 1, $\Omega(e^{-L})\le(10^{11}+o(1))\,\Omega_B(e^{-L})$. This does not use the proposers' upper bound for the complex field.
'''+s[j:]
i=s.index('- **What stays open.**')
s=s[:i]+r'''- **What stays open.** The sharp constant. It lies between $2$ and $2\cdot10^{11}$ in the sense of Theorems 1 and 2. The bound of Theorem 1 is below the trivial value $2$ only for $L$ above about $2.8\cdot10^{12}$, so it carries no information at laboratory accuracy. Other thicknesses and windows are not treated here.
- **Where an outside reader should look first.** Lemmas 6 and 7 carry the analytic step. No program certifies them. The program certifies their constants, some of which leave little room ($136.19\le137$, $86.60\le87$, $\varepsilon$ from $0.0027772$ to $0.0028$, and $K_2$ from $173.88$ to $174$).
'''
open('out/proof.md','w').write(s)
r=open('out/README.md').read()
def rr(a,b):
    global r
    assert r.count(a)==1,(r.count(a),a[:60]); r=r.replace(a,b)
rr('the worst-case modulus satisfies, for all large $L$,','the worst-case modulus satisfies, for all $L\\ge2$,')
rr('gives error $e^{-L/2}$ on the unit disc for large $L$.','gives error $e^{-L/2}$ on the unit disc for $L\\ge10^9$.')
rr('for $L\\ge L_0$. Also,','for all $L\\ge2$. Also,'); rr('up to one common reflection, for $N\\ge N_0$ (Theorems 1, 3)','up to one common reflection, for every $N\\ge2$ (Theorems 1, 3)')
rr(' The step "for all large $L$" in claim 2 is sampled by the program and proved in the text.',' The explicit ranges $L\\ge2$ and $N\\ge2$ follow from inequalities in section 7 of `proof.md` whose constants the program checks. An outside analyst should read Lemmas 6 and 7 first, since they carry the analytic step and some of their constants leave little room.')
i=r.index('## Closest earlier result')
r=r[:i]+r'''## The open statement this answers

The proposal (issue 11110) asks "is $\Omega(\epsilon)=O((\log L)/L)$ as $\epsilon\downarrow0$?" Section 23 of the proposers' analysis names the missing step: "One sufficient improvement in §§11–12 would be a way to recover low moments through order $N$ up to a common reflection from accuracy $e^{-C N\log N}$, to within tolerance $e^{-cN}$ with $c$ large enough for §8." Theorem 3 is this statement, with $C=2\cdot10^9$ and $c=2$.

'''+r[i:]
i=r.index('## What stays open')
r=r[:i]+r'''## What stays open

The sharp constant, which lies between $2$ and $2\cdot10^{11}$. The upper bound holds for all $L\ge2$, but it is below the trivial value $2$ only for $L$ above about $2.8\cdot10^{12}$. It settles the order and is not a usable bound at laboratory accuracy. Other thicknesses, other time windows and noise statistics are not treated.
'''
open('out/README.md','w').write(r)
m=open('work/mkres.py').read()
def rm(a,b):
    global m
    assert m.count(a)==1,(m.count(a),a[:60]); m=m.replace(a,b)
rm('for all $L \\\\ge L_0$, with an absolute $L_0$ that is not computed.','for all $L \\\\ge 2$. The bound settles the order but is below the trivial value 2 only for $L$ above about $2.8\\\\cdot 10^{12}$.')
rm('A moment version also holds: for $N \\\\ge N_0$,','A moment version also holds, which is the sufficient improvement named in section 23 of the proposers\' analysis: for every $N \\\\ge 2$,')
rm('"Open: the sharp constant (between 2 and 2e11), the thresholds L_0 and N_0, other thicknesses and windows."','"Open: the sharp constant (between 2 and 2e11), other thicknesses and windows. The bound is explicit for all L >= 2 but not usable at laboratory accuracy."')
rm('The program checks its constants and tests its lemmas."','The program checks its constants and tests its lemmas. Lemmas 6 and 7 carry the analytic step.",\n"Open statement answered, from section 23 of the proposers\' analysis: \\"One sufficient improvement in §§11–12 would be a way to recover low moments through order $N$ up to a common reflection from accuracy $e^{-C N\\\\log N}$, to within tolerance $e^{-cN}$ with $c$ large enough for §8.\\""')
open('work/mkres.py','w').write(m)
E
python3 -I work/fix_p.py && cd out && python3 -I ../work/mkres.py
grep -nE 'L_0|L_1|N_0|o\(1\)|not computed|large \$' proof.md README.md summary.json | cut -c1-170
python3 -I - <<'E'
import json
from pathlib import Path
q="One sufficient improvement in §§11–12 would be a way to recover low moments through order $N$ up to a common reflection from accuracy $e^{-C N\\log N}$, to within tolerance $e^{-cN}$ with $c$ large enough for §8."
print('quote exact in source/proof/README:',[q in Path(p).read_text() for p in ('../dl/repo/proof.md','proof.md','README.md')], any(q in n for n in json.load(open('summary.json'))['notes']))
r=json.load(open('summary.json')); print(r['result'])
E

description:
Apply proof, README and summary.json fixes and verify the quotation
````

### TOOL RESULT  2026-12-28T11:44:32

````
proof.md:222:The derivative $I^{(n)}(0)$ depends only on moments of order at most $n$ (section 3, coefficient formula). So $\Delta I$ has no coefficient below order $N$, 
proof.md:226:- **Phase costs at most a constant factor.** Let $\Omega_B$ be the same supremum with $\sup_{[0,1]}|B_\mu-B_\nu|\le\epsilon$ in place of the intensity condit
quote exact in source/proof/README: [True, True, True] True
The answer is yes. For the centered model with thickness one and intensity known on $[0,1]$, $\Omega(e^{-L}) \le 2\cdot 10^{11} (\log L)/L$ for all $L \ge 2$. The bound settles the order but is below the trivial value 2 only for $L$ above about $2.8\cdot 10^{12}$. The proposers' binomial pairs give $\liminf \Omega(e^{-L}) L/\log L \ge 2$, so the order $(\log L)/L$ is exact and losing the phase costs at most a constant factor in the worst case. A moment version also holds, which is the sufficient improvement named in section 23 of the proposers' analysis: for every $N \ge 2$, intensity error at most $\exp(-2\cdot 10^{9} N\log N)$ fixes all moments through order $N$ within $e^{-2N}$, up to one common reflection. The proof bounds a bilinear form of the difference $u$ and the sum $v$ of the odd parts of the two characteristic functions from below. At a scale $|t| \ge N^{-C}$ both series grow almost like powers, and a rising sun argument gives one complex point $t$ where both have a record along the segment from 0 to $t$ (or are close to one monomial). There the form is at least $|u(t)v(t)|/20$ and the remainder is relatively small, so no loss of size $e^{-CN^2}$ occurs.
````

### TOOL CALL Bash  2026-12-28T11:44:51

````
command:
cd /WORK/PC-9011110/out
sed -i 's/2\.8\\cdot10^{12}/2.86\\cdot10^{12}/g' proof.md README.md; sed -i 's/2\.8\\\\\\\\cdot 10^{12}/2.86\\\\\\\\cdot 10^{12}/; s/2\.8\\\\cdot 10^{12}/2.86\\\\cdot 10^{12}/' ../work/mkres.py; python3 -I ../work/mkres.py
grep -o '2\.8[0-9]*\\*cdot *10^{12}' proof.md README.md summary.json
(time python3 -I verify.py > check_output.txt; echo "exit $?") 2>&1 | grep -E 'real|exit'
cat >> log.md <<E
- 2026-12-28 11:42. Received a review report on the finished text. No fatal point, seven minor ones. The public issue search, the thread of issue 11110 and the proposers' repository were checked again. No new result.
- $(date -u '+%Y-%m-%d %H:%M'). Changes made after the report.
  - Checker. The Chebyshev norm test now compares with the lower endpoint of the interval. An empty test on real spectra was replaced by a test of the inequality in Lemma 9 on pairs with equal first-scattering magnitude. The sampled data step was replaced by a certified inequality for all L >= 1e9.
  - Thresholds. The report asked for a warning that the thresholds are huge, with a rough estimate of e^120 for N_0. Keeping every term shows that this estimate is too pessimistic. The constant 2e9 holds for every N >= 2, and Theorem 1 holds for all L >= 2. Sections 3, 7 and 8 were rewritten without asymptotic terms. The text now says that the bound is below the trivial value only for L above about 2.86e12.
  - Phase comparison. The lower bound for the complex field is now proved in the text. The field error bound used is 4*2^N/N!. The report suggested 2*2^N/N!, which the coefficient bound alone does not give.
  - The open statement of the source is quoted, the step for the even part in Lemma 9 is written with its factor 2/3, the values behind the tight constants are listed, and readers are pointed to Lemmas 6 and 7.
  - Final single-core run. All six claims and all controls pass, exit code 0.
E
cat >> ../notes.md <<'E'
## Revision after review (11:42 UTC on)
All 7 minor points handled. Thresholds removed: Thm 3 for N>=2, Thm 1 for L>=2 (trivial below L/log L=1e11). Max of full chain 1.9747e9 near log N=27.8 (work/thr.py). Field pair bound is 4*2^N/N!, not 2*2^N/N!. Old version in work/before_review/.
E
tail -8 check_output.txt | cut -c1-150; grep -c '\[ok\]' check_output.txt; grep -cE 'FAILED|NOT REF' check_output.txt
rm -rf __pycache__ src/__pycache__
grep -c ';' proof.md README.md log.md sources.md summary.json; grep -rnE 'notes_review\.md|notes_plan\.md|notes_statement\.md|notes_literature\.md|notes\.md|list_issues\.py|[setup file]|user' . | head -5
python3 -I -c "import json;r=json.load(open('summary.json'));print(r['setup field'],'|',r['claim'],'|',len(r['title']),repr(r['setup field']) if 'setup field' in r else 'NO [setup field]')"; sed -n '186,212p' proof.md | cut -c1-260

description:
Final run, log update and hygiene checks

timeout:
60000
````

### TOOL RESULT  2026-12-28T11:44:58

````
proof.md:2.86\cdot10^{12}
proof.md:2.86\cdot10^{12}
README.md:2.86\cdot10^{12}
summary.json:2.86\\cdot 10^{12}
real	0m6.682s
exit 0

CLAIM 1: PASS  constants of the reduction checked with intervals, reduction tested on random spectra (proof: Lemmas 1, 2)
CLAIM 2: PASS  constants of the data and moment steps checked, tested on random pairs (proof: Lemmas 3, 4)
CLAIM 3: PASS  constants of the slow-growth step checked with intervals, tested on random zeros (proof: Lemmas 5 to 7)
CLAIM 4: PASS  constants of the no-cancellation step checked, tested on synthetic pairs and real spectra (proof: Lemmas 8, 9)
CLAIM 5: PASS  explicit constants 2e9 (N >= 2) and 2e11 (L >= 2) checked with intervals (the theorems rest on proof.md)
CLAIM 6: PASS  lower-bound pairs verified exactly for the listed N (all N: proof.md)
CONTROLS: PASS
42
0
proof.md:0
README.md:0
log.md:0
sources.md:0
summary.json:0
[setup value] | full solution | 89 NO [setup field]
$$\tfrac1{20}|u(t)v(t)|\le|C_2(t)|+K_2r_0^2D\le(2.5+0.0044)e^{-L/2}+0.0088\,\gamma^2|u(t)v(t)| .$$
Hence $|u(t)v(t)|\le\frac{2.5044}{0.05-0.0088\gamma^2}e^{-L/2}\le62e^{-L/2}$. $\square$

The remainder is compared with $|u(t)v(t)|$ at the same point. No factor that depends on $N$ enters here. This is what removes the loss $e^{-CN^2}$ of the earlier argument.

## 7. Proof of Theorem 3

Let $N\ge2$, $L=2\cdot10^9N\log N$ and $\sup_{[0,1]}|\Delta I|\le e^{-L}$. Then $L\ge2\cdot10^9\cdot2\log2\ge10^9$, so Lemmas 3, 5 and 9 apply. Suppose the conclusion fails. Then the hypothesis of Lemma 5 holds. We bound $L$ from above. Note $N\log N\ge2\log2$

*Size of $b_N$.* As $N!\le N^N$,
$$\log\frac1{b_N}\le N\log N+(2+\log200)N+\log\tfrac32\le12\,N\log N ,$$
because $1+\frac{2+\log200}{\log2}+\frac{\log1.5}{2\log2}\le12$. In case (i) of Lemma 5, $L\le2\log2+24N\log N\le25N\log N$, a contradiction. So case (ii) holds.

*Number of windows.* The same display and $\frac{\log1.5}N\le\frac{\log1.5}2$ give $\frac S3\le N\,\frac{\log N+7.5012}{3\log200}$. For $z\ge0$ one has $\frac{z+7.5012}{3\log200}\le e^{0.03z}$. Indeed $e^{0.03z}$ is convex and lies above its tangent at $z=24.7
$$P\le\frac{2\log(S/3)}{\log(1+\eta)}+1\le\frac{2.06\,\log N}{\log(1+\eta)}+1 .$$

*Conclusion.* As $\log(1/r)\le\log200+12P$ for $r=e^a$, Lemma 5 (ii) gives for $f=u,v$
$$\log\frac1{M_f(e^a)}\le\log\frac1{b_N}+\log(2N)+2N(\log200+12P).$$
Lemmas 7 and 9 give $0.99^2M_u(e^a)M_v(e^a)\le|u(t)v(t)|\le62e^{-L/2}$, and $62/0.99^2\le64$. Hence
$$L\le2\log64+4\log\frac1{b_N}+4\log(2N)+8N\log200+96NP .$$
The part of $96NP$ with $\log N$ is at most $\frac{192\cdot1.03}{\log(1+\eta)}N\log N\le1977600099\,N\log N$. The rest is at most
$$\Big(\frac{2\log64}{2\log2}+48+4+\frac{8\log200}{\log2}+\frac{96}{\log2}\Big)N\log N\le258\,N\log N ,$$
where $\log(2N)\le2\log N\le N\log N$ was used. So $L<2\cdot10^9N\log N$. This is a contradiction. $\square$

## 8. Proof of Theorem 1

Let $L\ge2$. Since both measures live on $[-1,1]$, $d\le W_1\le2$. If $L/\log L\le10^{11}$, the claimed bound is at least $2$ and there is nothing to prove.
````

## ASSISTANT  2026-12-28T11:45:01

`summary.json` lacks the required [setup field] key, which was also missing from the first version. I'll add it.

### TOOL CALL Bash  2026-12-28T11:45:03

````
command:
cd /WORK/PC-9011110/out
sed -i 's/^assert len(r\["title"\])/r['setup field']=""\nassert len(r["title"])/' ../work/mkres.py && python3 -I ../work/mkres.py
echo "- $(date -u '+%Y-%m-%d %H:%M'). Added the missing empty field for the hold reason to summary.json." >> log.md
python3 -I -c "
import json;r=json.load(open('summary.json'))
need='verdict claim title open_part builds_on result checker_note sources software notes'.split()
print([k for k in need if k not in r], repr(r['setup field']), r['setup field'])"; grep -c ';' summary.json log.md; ls

description:
Add the missing key and validate summary.json
````

### TOOL RESULT  2026-12-28T11:45:03

````
[] '' [setup value]
summary.json:0
log.md:0
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-28T11:45:06

Done.
