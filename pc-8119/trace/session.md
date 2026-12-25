# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-8119. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-25T02:52:54 to 2026-12-25T07:22:05.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-25T02:52:54

[Instruction text removed. It starts the work on PC-8119 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-25T02:52:57

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -40; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-8119 | head -30

description:
List folder and check public issues
````

### TOOL RESULT  2026-12-25T02:52:57

````
Fri Dec 25 02:52:57 UTC 2026
.:
total 100
drwxrwxr-x   7 user user  4096 Dec 25 02:52 .
drwxrwxr-x 489 user user 20480 Dec 25 02:52 ..
-rw-rw-r--   1 user user  6769 Dec 24 23:09 notes_statement.md
drwxrwxr-x   8 user user  4096 Dec 25 02:51 dl
drwxrwxr-x   2 user user  4096 Dec 24 22:18 input
drwxrwxr-x   2 user user  4096 Dec 24 23:09 out
-rw-rw-r--   1 user user  5989 Dec 24 23:09 notes_plan.md
-rw-rw-r--   1 user user  7142 Dec 25 02:52 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 24 23:08 runs
drwxrwxr-x   2 user user  4096 Dec 24 23:08 scripts

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 24 22:18 .
drwxrwxr-x 7 user user 4096 Dec 25 02:52 ..
-rw-rw-r-- 1 user user    2 Dec 25 00:16 accepted_results.json
-rw-rw-r-- 1 user user 2254 Dec 25 00:16 problem.json
-rw-rw-r-- 1 user user  101 Dec 25 00:16 related_index.md
-rw-rw-r-- 1 user user    2 Dec 25 00:16 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 24 23:09 .
drwxrwxr-x 7 user user 4096 Dec 25 02:52 ..
-rw-rw-r-- 1 user user 1102 Dec 25 02:52 log.md
-rw-rw-r-- 1 user user 1553 Dec 25 02:52 sources.md
   74  1055  5989 notes_plan.md
   86  1177  6769 notes_statement.md
   87  1223  7142 notes_literature.md
  247  3455 19900 total
0 issue(s) name PC-8119
````

### TOOL CALL Bash  2026-12-25T02:52:57

````
command:
cd /WORK; cat notes_plan.md | cut -c1-3000; echo =======; cat notes_statement.md | cut -c1-3000

description:
Read plan and brief
````

### TOOL RESULT  2026-12-25T02:52:57

````
[setup line removed]

## Main target
Units c = kappa = 1, g = G Q^2 kappa^2/c^4, h = kappa G |M_bare|/c^2. Metric -e^{2 alpha}/beta dt^2 + beta dr^2 + r^2 dOmega^2.
Theorem to prove, for every solution (alpha, beta, chi) in Amorim's family (arXiv:2508.06270, Theorem 4.1):
1. Strictly negative bare mass (h > 0): the pairing is absolutely integrable for every test field smooth up to the excised
   boundary, the tube flux tends to 0, and the integral is 0. The weak identity holds.
2. Zero bare mass (h = 0), excision test fields: the weak identity fails. If the angular mean of X^r at the center is not zero, the
   pairing is not integrable and the tube flux diverges like r^(-delta), delta > 0.
3. Zero bare mass, test fields smooth through the filled-in center: the tube flux tends to 0 (the l = 1 leading part averages to
   zero, for delta < 1), but the pairing is not absolutely integrable when the spatial part of X at the center is not zero. It is
   integrable with integral 0 when that part vanishes. The identity then holds only as a principal value.
So the answer is "yes for M_bare < 0, no for M_bare = 0", with the exact class of test fields for which the zero case survives.

## What counts as settled
Both questions of the statement (integrability and vanishing flux) answered with proof for h > 0 and for h = 0. The test-field class
must be stated explicitly, because the h = 0 answer depends on it.

## Routes
Route A (direct, preferred):
1. G^r_r r^2 = -g[(1-chi^2)/r^2 + chi'^2/(beta r^2)], and similar formulas for G^t_t and G^theta_theta. DONE symbolically.
2. sqrt(-g) G^mu_nu nabla_mu X^nu = d_mu(sqrt(-g) G^mu_nu X^nu) for r > 0. Known (classical Bianchi identity).
3. h > 0: beta ~ r/(2h), chi' ~ -r^2/(2h), 1-chi ~ r^3/(6h), alpha bounded. Routine, from Amorim (4.99), (4.101), (4.102) and one
   integration of the chi equation. Then r^2 G^r_r ~ -5 g r/(6h), so the flux tends to 0 even for X = d/dr.
4. h = 0: lower bound V = -chi'/r >= const > 0. Routine. Set w = e^alpha chi'/(r^2 beta). Then w' = chi e^alpha/r^2, w < 0, alpha is
   decreasing and V is bounded by Amorim (4.101), which gives V >= beta chi(r1)(1-o(1))/(1+const).
5. h = 0: alpha' = -g V^2/r, so e^alpha is unbounded, while r^2 G^r_r <= -const < 0. The flux diverges. Routine.
6. Exact exponents: convergence to the fixed point below (hyperbolic, unstable manifold theorem). Routine, and only needed for the
   sharp rate, not for the yes or no answer.
Open steps: none found. Steps 3 to 6 still have to be written out in full.

Route B (h > 0 only): check hypotheses (i) to (iii) of Theorem 1.1 of arXiv:1901.00813. They hold, with
G^mu_nu = O(1/r) = O((rho-rho_0)^-2). This is a quick second proof.

Route C (h = 0 by the published criterion): Example 4.1 of arXiv:1901.00813 uses lim eps^2 G^r_r e^(alpha+beta) for conical
centers. In our notation this is lim e^alpha r^2 G^r_r, which is minus infinity here. Same conclusion as Route A.

## Probe
- `scripts/sym.py` (log `runs/sym.log`): the three Einstein tensor formulas agree with the reduced system. The differences are 0.
- `scripts/num.py` (log `runs/num.log`): shot solutions for h = 0 and g = 0.02, 0.1, 0.3. The limits of r^2 G^r_r are -0.03889,
  -0.17817, -0.46865, all as predicted. The measured flux slopes are -0.01927, -0.08604, -0.22131, equal to -delta as predicted.
- For h = 0.5 and h = 1 the flux goes to 0 linearly in r with the predicted coefficient. The h = 0.05 run in that log hit its
  shooting bracket and is not a valid solution. `scripts/num2.py` (log `runs/num2.log`) repeats it with a wide bracket and agrees.
- `scripts/num2.py` also tests the field e_z for h = 0. Its density behaves like a nonzero constant times r^(-1-delta) and matches
  the closed form to 5 digits, so it is not absolutely integrable.
- The runs with g = 0.02 to 0.3 lie above Amorim's explicit threshold (2e-4 for h = 0). They are floating-point checks, not proofs.

## The bar
- arXiv:1901.00813, 
[... 8752 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:52:59

````
command:
cd /WORK; cat notes_literature.md; cat input/problem.json; cat out/log.md out/sources.md; ls dl dl/* scripts runs | head -40; cat input/related_index.md

description:
Read prior-work notes, problem, logs
````

### TOOL RESULT  2026-12-25T02:53:00

````
[setup line removed]
Closest earlier result: Burtscher, Kiessling, Tahvildar-Zadeh, arXiv:1901.00813, Theorem 1.1 (gives the M_bare < 0 half as a short corollary) and the boundary criterion in Example 4.1 (the M_bare = 0 test, never applied there to BLTP)

# Summary

- M_bare < 0 (part 1): KNOWN as a short corollary. Not stated in print for BLTP in anything opened.
- M_bare = 0, excision test fields (part 2): CLEAR. No public source opened states or proves the failure. This is the target worth the work.
- M_bare = 0, fields smooth through the center (part 3): CLEAR. It is a smaller refinement of part 2.
- Main gap in this search: the posing article (doi 10.1007/s10714-026-03590-7) is still unreadable (HTTP 503). See "Not settled".

# Target 1. Strictly negative bare mass

Abstract statement: a static radial, divergence-free (for r > 0) tensor with entries O(1/r) and a volume weight O(r^2) has zero
boundary flux and an integrable pairing with every compactly supported vector field smooth up to the excised boundary.

Found:
- arXiv:1901.00813, Theorem 1.1 (cache lines 770 to 807). In conformally flat coordinates it needs phi = O(rho - rho_0),
  phi' = O(1), e^gamma = O((rho - rho_0)^-1), gamma' = O((rho - rho_0)^-1) and G = O((rho - rho_0)^(-5+kappa)).
  Its conclusion is exactly integrability plus zero flux. It does not assume g_tt g_rr = -1.
- arXiv:2508.06270, Theorem 4.7 (lines 2525 to 2564), bounds (4.99), (4.101), (4.102). For h > 0 they give 1 - chi = O(r^3) and
  chi' = O(r^2), so G = O(1/r). With rho - rho_0 ~ r^(1/2) this is O((rho - rho_0)^-2), so kappa = 3. The other hypotheses follow the
  same way. I checked this by orders of magnitude only. It is not a written proof.
- arXiv:2508.06270, Remark 1.1 (line 41) says the earlier work is "not directly applicable". That remark concerns
  the g_tt g_rr = -1 results of that paper. Theorem 1.1 has no such hypothesis.

Still new: only the remark that Theorem 1.1 applies. Cite it as a corollary. Do not present it as the main content.

# Target 2. Zero bare mass, excision test fields

Abstract statement: for a conical center (m ~ k r, k > 0) whose lapse grows like r^(-delta), delta > 0, the flux e^alpha r^2 G^r_r
diverges, so the divergence identity fails for vector fields with nonzero radial part at the center.

Found:
- arXiv:1901.00813, Section 4 (lines 1800 to 1836). Example 4.1 gives the criterion lim eps^2 G^r_r e^(alpha+beta) = 0 for a conical center
  and shows that it holds for a perfect fluid. There the time factor tends to 0. In BLTP the plan has it growing, which is the
  opposite case. So the method is public and the BLTP answer is not.
- Same section: "we believe a result similar to Corollary 2.3 can be obtained as long as m_0 <= 0 and m(r) = O(r^kappa),
  0 <= kappa < 1" (symbols transcribed). The conical case m ~ k r has kappa = 1 and lies outside that range. Failure at h = 0 does not contradict it.
- Same paper, Section 3.3: failure for Reissner-Weyl-Nordstrom, by the same kind of flux computation.
- Burtscher, Oberwolfach Report 40/2021, pp. 2231 to 2233. It conjectures the weak identity for all "admissible" timelike singularities
  (regular zero area singularities of negative ZAS mass). It says theories such as BLTP "are also being investigated". No result.
- Kriebel, "A regular zero-area singularity with a nonzero weak Bianchi defect", Zenodo 23320817, 12 October 2026, unrefereed.
  Theorem 1 is a counterexample to that conjecture, with an explicit nonzero flux (-8 pi for a radial test). Negative mass, a known metric with
  no matter model, and a pairing that is absolutely integrable. It says a specified electromagnetic system is not resolved.
  It does not cover BLTP or zero bare mass. It is the most recent related result, so cite it.
- arXiv:2508.06270: existence and bounds. No statement on the weak identity for its own solutions was found.

Still new: the failure for BLTP at M_bare = 0, the lower bound V >= const > 0, the divergence of e^alpha, and the rate delta.

# Ta
[... 8452 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:53:01

````
command:
cd /PAPERS 2>/dev/null; wc -l 2508.06270.txt 1901.00813.txt; sed -n 1150,1260p 2508.06270.txt | cut -c1-900

description:
Read the setup in the Amorim paper
````

### TOOL RESULT  2026-12-25T02:53:01

````
3849 2508.06270.txt
  2321 1901.00813.txt
  6170 total
(3.24)

$M_{\mathrm{ADM}}:=\frac{c^{2}}{G}\lim_{r\to\infty}\frac{r}{2}\left(1-\frac{1}{\beta(r)}\right).$

With this, $\beta$ takes the form

$\beta(r)=\left(1-\frac{2GM_{\mathrm{ADM}}}{c^{2}r}+O(r^{-2})\right)^{-1}\quad\text{as }r\to\infty.$

The constant ( 3.24 ) is called the spacetime’s ADM mass , representing the singularity’s active gravitational mass as measured by a distant observer. For this reason, physically relevant spacetimes should satisfy $M_{\mathrm{ADM}}>0$. We also define the spacetime’s bare mass as the limit of the same quantity on the other end of the domain $(0,\infty)$, in case it exists:

(3.25)

$M_{\mathrm{bare}}:=\frac{c^{2}}{G}\lim_{r\to 0^{+}}\frac{r}{2}\left(1-\frac{1}{\beta(r)}\right).$

If $M_{\mathrm{bare}}$ is defined, it is not hard to see that condition ( 3.22 ) implies $M_{\mathrm{bare}}\leq 0$. A physical interpretation for this constant, however, is not immediately apparent, nor is it clear whether $\left\lvert M_{\text{bare}}\right\rvert$ should have any relation to the inertial mass of the particle. We will see in equations ( 4.31 ) and ( 4.33 ) that physically meaningful solutions to our problem will have $\left\lvert M_{\text{bare}}\right\rvert\gg M_{\mathrm{ADM}}$.

Next we describe the electromagnetic quantities in $\mathcal{M}$. The Faraday tensor $F\in\bigwedge\nolimits^{2}(\mathcal{M})$ also has to obey staticity and spherical symmetry, properties which, by definition, are expressed in terms of vanishing Lie derivatives: The equation $\mathcal{L}_{X}F=0$ must hold for each of the Killing vector fields $X\in\mathfrak{X}(\mathcal{M})$ associated to the properties of $\mathcal{M}$ being static and spherically symmetric. This condition imposes (see [ 5 ] , p. 254) that the only nonzero components of $F$ in our coordinates are $F_{tr}=-F_{rt}$ (which must be a general function of $r$) and $F_{\theta\phi}=-F_{\phi\theta}$ (which must have the form $\psi(r)\sin\theta$ for $\psi$ being a general function of $r$). However, a nonzero $F_{\theta\phi}$ would signify the presence of magnetic fields, which is unphysical for a single point source. Thus we assu

(3.26)

$F=e^{\alpha(r)}\varphi^{\prime}(r)\ \mathrm{d}(ct)\wedge\mathrm{d}r,$

while $\varphi$ is defined so as to vanish at infinity:

(3.27)

$\varphi(r)=-\int_{r}^{\infty}\varphi^{\prime}(s)\ \mathrm{d}s=-\int_{r}^{\infty}e^{-\alpha(s)}F_{tr}(s)\ \mathrm{d}s.$

See subsection A.1 in the appendix for an explanation of why the factor $e^{\alpha}$ is present in ( 3.26 ). As it turns out, the Einstein and Maxwell equations are most easily written not in terms of $\varphi$ or $\varphi^{\prime}$, but rather in terms of the same electric-deviation scalar as introduced in ( 2.17 ) in the context of SR:

(3.28)

$\chi(r):=\frac{1}{Q}r^{2}\varphi^{\prime}(r)+1,$

which is dimensionless: Since $\texttt{[Charge]}=\dim(F)=\dim(\varphi^{\prime})\dim(\mathrm{d}(ct)\wedge\mathrm{d}r)=\dim(\varphi^{\prime})\texttt{L}^{2}$, we get $\dim(\chi)=\dim(r^{2}/Q)\dim(\varphi^{\prime})=\texttt{L}^{2}\texttt{[Charge]}^{-1}\dim(\varphi^{\prime})=\texttt{[1]}$. In particular ( 3.26 ) becomes

(3.29)

$F=Qe^{\alpha(r)}\frac{\chi(r)-1}{r^{2}}\ \mathrm{d}(ct)\wedge\mathrm{d}r.$

We can now formulate the equations of the problem:

###### Proposition 3.2 .

Let $g$ and $F$ be the metric ( 3.21 ) and Faraday tensor ( 3.29 ) , depending on sufficiently differentiable unknowns $\alpha,\beta,\chi:(0,\infty)\longrightarrow\mathbb{R}$. Then the system of the EM equations ( 2.26 ) , ( 2.27 ) and the Einstein equations ( 1.1 ) with stress-energy tensor given by ( 3.3 ) is equivalent to

(3.30)

$\left\{\begin{array}[]{l}\alpha^{\prime}=-\varkappa^{-2}\dfrac{GQ^{2}}{c^{4}}\dfrac{(\chi^{\prime})^{2}}{r^{3}},\\
\\
\beta^{\prime}=\dfrac{\beta(1-\beta)}{r}+\dfrac{GQ^{2}}{c^{4}}\dfrac{\beta^{2}(1-\chi^{2})-\varkappa^{-2}\beta(\chi^{\prime})^{2}}{r^{3}},\\
\\
\varkappa^{-2}\dfrac{\mathrm{d}}{\mathrm{d}r}\left(\dfrac{\chi^{\prim
[... 5630 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:53:06

````
command:
cd /PAPERS; grep -n -i "theorem 4.1\|theorem 4.7\|lemma 3.3\|proposition 4\.\|lemma 4\.\|corollary 4" 2508.06270.txt | head -70; sed -n 1370,1470p 2508.06270.txt | cut -c1-1100

description:
Locate theorems and read the existence theorem
````

### TOOL RESULT  2026-12-25T02:53:06

````
49:Section 2 formulates both the conventional Maxwell theory and the BLTP theory of electromagnetism in the flat space of Special Relativity. Section 3 explains how the equations of the previous section can be adapted to General Relativity. For completeness, the general-relativistic stress-energy tensor of BLTP theory is derived in details, and the system of Einstein equations for our case of interest of a static point charge is formulated with care, although a large portion of the calculations is relegated to the appendix. In Section 4 , our main result is stated in Theorem 4.1 , with the rest of the section constituting its proof. It is a self-sufficient section containing all of the math in our work, and the reader can safely skip the physics from the previous sections if so inclined.
1269:###### Lemma 3.3 .
1312:This essentially self-contained section includes the statement and proof of our main result, Theorem 4.1 .
1370:###### Theorem 4.1 .
1527:Formula for $\bm{J}$. Equation ( 4.10 ) expresses the general-relativistic form of the 4-current $J$ corresponding to a static point charge. An explanation for why it looks like this can be found in the appendix, inside of the proof of Proposition 4.8 , which is the only place where we truly need it.
1605:The rest of this section is dedicated to proving Theorem 4.1 . We begin with some simplifications followed by auxiliary results, some with entire subsections dedicated to them. The proof is then concluded in Subsection 4.5 . The core of the argument will be to treat the problem as a perturbation of the $G=0$ equations, which is a valid strategy because, for a point charge, gravity can be said to be much weaker than electromagnetic effects — a fact expressed by the smallness of the dimensionless constant $\mathsf{g}$.
1695:###### Lemma 4.2 .
1728:###### Lemma 4.3 .
1791:###### Lemma 4.4 .
1866:The existence of all but one of the constants $K_{j}$ is a direct consequence of Lemma 4.3 . Indeed, considering
1875:( 4.47 ) and ( 4.48 ) follow from item (a) of Lemma 4.3 ,
1975:Remark: The L’Hôpital Rule reveals that $\lim_{r\to\infty}\big(r^{5}p(r)^{-3}q(r)^{-2+\varepsilon}\big)^{-1}\int_{0}^{r}s^{4}p(s)^{-3}q(s)^{-2+\varepsilon}\ \mathrm{d}s=1/\varepsilon$, proving that the value $K_{4}=1/\varepsilon$ is optimal. The fact that it blows up when $\varepsilon$ is taken close to 0 is what will explain the unfortunate fact that, in Theorem 4.7 ahead, the value of $\mathsf{g}_{0}=\mathsf{g}_{0}(\varepsilon)$ becomes worse (smaller) when a better (smaller) $\varepsilon$ is chosen.
2261:Here the values $X_{0}=1/2$, $X_{1}=1$, $X_{2}=2$ are easily seen to be optimal, while $X_{3},X_{4},X_{5}$ can be defined and numerically estimated as in the proof of Lemma 4.4 , that is, by bounding the ratio between the left and right sides of each inequality:
2342:Hence a solution $\chi$ to ( 4.76 ) exists also for all $\mathsf{h}>0$. We also point out that, since the ODE ( 4.76 ) arises from the $\chi$ equation from ( 3.30 ) with $\alpha=0$ and $\beta=r/(r+2\mathsf{h})$, our previous Lemma 3.3 is applicable and yields
2348:We will use these properties shortly. Next we tackle the estimates ( 4.68 )–( 4.73 ). For this we need lower and upper bounds for the quantity $U_{\mathsf{h}}(4\mathsf{h}+2t)/\big(2\mathsf{h}\,U_{\mathsf{h}}(4\mathsf{h})\big)$ featuring in the solution formulas proved for $\chi$. Lemma 4.2 provides bounds for $U_{\mathsf{h}}(s)$, $s\geq 4\mathsf{h}$, in the $0\leq\mathsf{h}<1$ regime by bracketing $U_{\mathsf{h}}(s)$ between constant multiples of the function $s^{-1}(1+s)^{\mathsf{h}}$. We claim that this bracketing holds in general (but for different constants): For $\mathsf{h}>0$, there exist $\mathsf{h}$-dependent constants $M_{1},M_{2}>0$ such that
2456:###### Corollary 4.6 .
2497:Then Lemma 4.3 (item (b)) applies and yields the existence of $C>0$ such that
2510:We proceed similarly for the second integrand in formula ( 4.95 ). This time (details skipped), it will be item (d) for $\m
[... 10430 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:53:07

````
command:
cd /PAPERS; sed -n 2505,2640p 2508.06270.txt | cut -c1-1300

description:
Read the estimate theorem
````

### TOOL RESULT  2026-12-25T02:53:07

````
$\left\lvert\chi(r)\int_{0}^{r}\frac{s+2\mathsf{h}}{s^{3}}\upsilon(s)H(s)\ \mathrm{d}s\right\rvert\leq C(1+4\mathsf{h}+2r)^{1+\mathsf{h}}e^{-r}r^{2+x}(4\mathsf{h}+2r)^{y}(1+4\mathsf{h}+2r)^{-2-{\mathsf{h}}+z}\\
=Cr^{2+x}(4\mathsf{h}+2r)^{y}(1+4\mathsf{h}+2r)^{-1+z}e^{-r},$

which is everywhere bounded, vanishes at $r=0$ (due to $x+y>-2$ if $\mathsf{h}=0$, and due to $x>-2$ if $\mathsf{h}>0$), and also clearly vanishes at $r=\infty$, as needed.

We proceed similarly for the second integrand in formula ( 4.95 ). This time (details skipped), it will be item (d) for $\mathsf{h}=0$ and item (f) for $\mathsf{h}>0$ from Lemma 4.3 that will help in ultimately deriving

$\left\lvert\upsilon(r)\int_{r}^{\infty}\frac{s+2\mathsf{h}}{s^{3}}\upsilon(s)H(s)\ \mathrm{d}s\right\rvert\leq Cr^{4}(4\mathsf{h}+2r)^{-2+x+y}(1+4\mathsf{h}+2r)^{-2-2\mathsf{h}+z}e^{-r},$

which is everywhere bounded, vanishes at $r=0$ (due to $x+y>-2$ if $\mathsf{h}=0$), and also clearly vanishes at $r=\infty$, as needed.
∎

###### Remark 4.4 .

The solution formula ( 4.95 ) was found, of course, through the variation-of-parameters technique applied to the fundamental solutions $\chi$ and $\upsilon$ of the homogeneous ODE. This fact can be used to prove the uniqueness of the solution to the boundary-value problem ( 4.96 ).

### 4.4. The mass/deviation problem with gravity

We now prove the existence of a solution to the mass/deviation problem ( 4.41 ), ( 4.42 ) of parameters $\mathsf{g}>0$ and $\mathsf{h}\geq 0$ when $\mathsf{g}$ is small enough. A free parameter $\varepsilon\in(0,1/2]$ is part of this result’s statement, and we immediately see that choosing a smaller $\varepsilon$ improves the power of the estimates to be obtained, which feature $\varepsilon$ as an exponent on the right side, but this comes at the expense of having to make $\mathsf{g}$ smaller. For simplicity, we will fix the value $\varepsilon=1/2$ when computing explicit bounds in the case $0\leq\mathsf{h}<1$.

###### Theorem 4.7 .

Let $\mathsf{h}\geq 0$ and $0<\varepsilon\leq 1/2$. Then there exist constants $W_{1},\ldots,W_{4},w_{1},\ldots,w_{3}>0$ and a threshold value $\mathsf{g}_{0}>0$ (all depending on $\mathsf{h}$ and/or $\varepsilon$) such that, for all $0<\mathsf{g}<\mathsf{g}_{0}$, a solution $(\nu,\chi)\in C^{1}\big((0,\infty)\big)\times C^{2}\big((0,\infty)\big)$ to the mass/deviation problem ( 4.41 ) , ( 4.42 ) of parameters $(\mathsf{g},\mathsf{h})$ exists satisfying the following inequalities for all $r>0$:

(4.98)

$\displaystyle\left\lvert 1+\chi(r)\right\rvert=1+\chi(r)\leq W_{1},$

(4.99)

$\displaystyle\left\lvert 1-\chi(r)\right\rvert=1-\chi(r)\leq W_{2}\,r^{3}(4\mathsf{h}+2r)^{-1}(1+4\mathsf{h}+2r)^{-2},$

(4.100)

$\displaystyle\left\lvert\chi(r)\right\rvert=\chi(r)\leq W_{3}\,(1+4\mathsf{h}+2r)^{1+\mathsf{h}+\varepsilon}e^{-r},$

(4.101)

$\displaystyle\left\lvert\chi^{\prime}(r)\right\rvert=-\chi^{\prime}(r)\leq W_{4}\,r^{2}(4\mathsf{h}+2r)^{-1}(1+4\mathsf{h}+2r)^{\mathsf{h}+\varepsilon}e^{-r},$

(4.102)

$\displaystyle\left\lvert\nu(r)-\mathring{\nu}(r)\right\rvert\leq\mathsf{g}w_{1}r^{2}(4\mathsf{h}+2r)^{-1}(1+4\mathsf{h}+2r)^{-1},$

(4.103)

$\displaystyle\left\lvert\chi(r)-\mathring{\chi}(r)\right\rvert\leq\mathsf{g}w_{2}r^{4}(4\mathsf{h}+2r)^{-2}(1+4\mathsf{h}+2r)^{-1+\mathsf{h}+\varepsilon}e^{-r},$

(4.104)

$\displaystyle\left\lvert\chi^{\prime}(r)-{\mathring{\chi}}^{\prime}(r)\right\rvert\leq\mathsf{g}w_{3}\,r^{3}(4\mathsf{h}+2r)^{-2}(1+4\mathsf{h}+2r)^{\mathsf{h}+\varepsilon}e^{-r},$

where $(\mathring{\nu},\mathring{\chi})$ is the solution corresponding to parameters $(0,\mathsf{h})$. Furthermore, if $0\leq\mathsf{h}<1$ and $\varepsilon=1/2$, the constants mentioned above can be taken as

(4.105)

$\begin{array}[]{|l||c|c|c|c|c|c|c|c|}\hline\cr&\mathsf{g}_{0}&W_{1}&W_{2}&W_{3}&W_{4}&w_{1}&w_{2}&w_{3}\\
\hline\cr\hline\cr\mathsf{h}=0&2\cdot 10^{-4}&3.04&10.3&1.07&2.50&24.3&4950&2230\\
\hline\cr\mathsf{h}\in(0,1)&1.17\cdot 10^{-17}&504&1120&9.00&12.4&4.63\cdot 10^{
[... 3583 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:53:08

````
command:
cd /PAPERS; sed -n 735,835p 1901.00813.txt | cut -c1-1300

description:
Read weak-identity definition and Theorem 1.1
````

### TOOL RESULT  2026-12-25T02:53:08

````
${\mathcal{S}}_{0}\subseteq\partial\Sigma$ and its mass in Section 1.4 ).

We thus rigorously define a weak version of the second Bianchi identity (for
$\mathbf{G}$) as follows using an approximation of $\mathcal{T}$. While in this work we only
focus on the situation where $\mathcal{T}$ consists of a singular one-dimensional timelike
singularity in the center, it is clear that an analogous definition can be used for
multiple such singularities, or other more general types of interior boundaries.

###### Definition 2.1 .

Let $({\mathcal{M}},\mathbf{g})$ be a smooth four-dimensional static, spherically symmetric Lorentzian
manifold, which is diffeomorphic to
$\mathbb{R}\times(\mathbb{R}^{3}\setminus\overline{B_{\rho_{0}}(0)})$ with spatially conformally
flat coordinates $(t,\rho,\vartheta,\varphi)$ (see Section 1.3 ). We say
that the inhomogeneous twice-contracted second Bianchi identity holds weakly on
${\mathcal{M}}$ if for the Einstein tensor $\mathbf{G}=(G^{\mu}{}_{\nu})$ of $\mathbf{g}$ and for any
compactly supported vector field $\psi\in\mathfrak{X}_{c}(\overline{{\mathcal{M}}})$ the
integral

$\int_{{\mathcal{M}}}G^{\mu}{}_{\nu}\nabla_{\mu}\psi^{\nu}d\operatorname{vol}_{\mathbf{g}}$

(2.3)

exists, and equals

$\lim_{\varepsilon\to 0}\int_{{\mathcal{T}}_{\varepsilon}}i_{\psi^{\nu}G^{\mu}{}_{\nu}}(d\operatorname{vol}_{\mathbf{g}}),$

(2.4)

where $\mathcal{T}_{\varepsilon}\cong\mathbb{R}\times\partial B_{\rho_{0}+\varepsilon}(0)$. We say that
the twice-contracted second Bianchi identity holds weakly if
$\eqref{bianchi1}=\eqref{bianchi2}=0$.

We can now prove the main result of this paper.

###### Theorem 1.1 .

Let ${\mathcal{M}}\cong\mathbb{R}\times(\mathbb{R}^{3}\setminus\overline{B_{\rho_{0}}(0)})$ be equipped
with a static, spherically symmetric Lorentzian metric $\mathbf{g}$ of the form
( 2.1 ), i.e., for spatially conformally flat coordinates
$(t,\rho,\vartheta,\varphi)$ the metric tensor $\mathbf{g}$ is given by

$ds_{\mathbf{g}}^{2}=-e^{2\gamma(\rho)}c^{2}dt^{2}+\phi^{4}(\rho)\left[d\rho^{2}+\rho^{2}(d\vartheta^{2}+\sin^{2}\vartheta d\varphi^{2})\right].$

Assume furthermore that, as $\rho\downarrow\rho_{0}$,

(i)

$\phi(\rho)=O(\rho-\rho_{0})$ , $\phi^{\prime}(\rho)=O(1)$ ,

(ii)

$e^{\gamma(\rho)}=O((\rho-\rho_{0})^{-1})$ , $\gamma^{\prime}(\rho)=O((\rho-\rho_{0})^{-1})$ ,
and

(iii)

$G^{\mu}{}_{\nu}(\rho)=O((\rho-\rho_{0})^{-5+\kappa})$ for some $\kappa>0$ .

Then

$\int_{\mathcal{M}}G^{\mu}{}_{\nu}\nabla_{\mu}\psi^{\nu}d\operatorname{vol}_{\mathbf{g}}=-4\pi\rho_{0}^{2}c\int_{-\infty}^{\infty}\psi^{\rho}({t,}\rho_{0})\,dt\cdot\lim_{\varepsilon\to 0}G^{\rho}{}_{\rho}(\rho_{0}+\varepsilon)e^{\gamma(\rho_{0}+\varepsilon)}\phi(\rho_{0}+\varepsilon)^{6}=0,$

(2.5)

for all vector fields $\psi\in\mathfrak{X}_{c}(\overline{{\mathcal{M}}})$ with $\psi(t,\rho_{0})$
being independent 7 7
7

While this restriction is not necessary, it makes sense
because we are just artificially blowing up the one-dimensional singularity
$\mathcal{T}\cong\mathbb{R}\times\{0\}$ . of angular components $(\vartheta,\varphi)$,
and thus the second Bianchi identity is satisfied weakly in the sense of Definition 2.1 .

###### Proof.

We first show that for any compactly supported vector field
$\psi\in\mathfrak{X}_{c}(\overline{{\mathcal{M}}})$ the integral

$\int_{\mathcal{M}}G^{\mu}{}_{\nu}\nabla_{\mu}\psi^{\nu}\,d\operatorname{vol}_{\mathbf{g}}$

(2.6)

exists. Note that in spatially conformally flat coordinates
$(t,\rho,\vartheta,\varphi)$, the volume element reads

$d\operatorname{vol}_{\mathbf{g}}=ce^{\gamma}\phi^{6}\rho^{2}\sin\vartheta dt\wedge d\rho\wedge d\vartheta\wedge d\varphi=ce^{\gamma}\phi^{6}dV^{4},$

where $dV^{n}$ denotes the Euclidean volume form on $\mathbb{R}^{n}$.
The nonvanishing Christoffel symbols are

$\begin{array}[]{llll}\Gamma^{t}_{\rho t}=\gamma^{\prime}&\Gamma^{\rho}_{tt}=\frac{c^{2}e^{2\gamma}\gamma^{\prime}}{\phi^{4}}&\Gamma^{\rho}_{\rho\rho}=\frac{2\phi^{\prime}}{\phi}&\Gamma^{\vartheta}_{\vartheta\rho}=\Gamma
[... 771 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-25T02:54:54

````
query:
Kiessling "Hilbert's 6th problem" relativistic version point charges BLTP bare mass weak second Bianchi identity Amorim arXiv

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T02:54:55

````
query:
weak contracted Bianchi identity zero bare mass Einstein-BLTP point charge naked singularity test vector field flux diverges

mode:
extended
````

### TOOL CALL Bash  2026-12-25T02:54:58

````
command:
cd /WORK; mkdir -p dl/retry1; for u in https://link.springer.com/article/10.1007/s10714-026-03590-7 https://link.springer.com/content/pdf/10.1007/s10714-026-03590-7.pdf https://doi.org/10.1007/s10714-026-03590-7; do curl -sL -m 60 -A 'Mozilla/5.0 (compatible; generic-research-client)' -o dl/retry1/$(echo $u|md5sum|cut -c1-6).dat -w '%{http_code} %{size_download} %{content_type}\n' $u; done
cd /PAPERS; sed -n 1269,1310p 2508.06270.txt | cut -c1-1500; sed -n 1791,1865p 2508.06270.txt | cut -c1-500
for p in python3 /OTHER_ENV/bin/python3; do $p -I -c "
import sys
print(sys.version.split()[0])
for m in ('numpy','scipy','sympy','mpmath'):
    try: print(m,__import__(m).__version__)
    except Exception as e: print(m,'missing')"; done

description:
Retry the posing article, read lemmas, check Python packages
````

### TOOL RESULT  2026-12-25T02:55:01

````
Web search results for query: "Kiessling "Hilbert's 6th problem" relativistic version point charges BLTP bare mass weak second Bianchi identity Amorim arXiv"

Links: [{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2508.06270"},{"title":"We gratefully acknowledge support from","url":"https://export.arxiv.org/abs/1906.00308"},{"title":"General Relativity and Quantum Cosmology","url":"https://arxiv.org/abs/1906.00308"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math-ph/0306076v3"},{"title":"close this message","url":"https://arxiv.org/abs/1906.00308v1"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/math-ph/0306076v2"},{"title":"Electromagnetic Field Theory without Divergence Problems 2. A Least Invasively Quantized Theory","url":"https://arxiv.org/pdf/math-ph/0311034"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1906.00308v1"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1906.00308"},{"title":"The Einstein-Infeld-Hoffmann legacy in mathematical relativity. Part I: The classical motion of charged point particles","url":"https://arxiv.org/pdf/1906.00308"}]

The search didn't turn up a Kiessling paper framed around Hilbert's 6th problem, nor anything on the "weak second Bianchi identity" angle. It did surface closely related work.

- **Kiessling & Tahvildar-Zadeh (arXiv:1906.00308, "The Einstein-Infeld-Hoffmann Legacy in Mathematical Relativity I")**: This is the closest match. It argues that the electromagnetic vacuum law must guarantee a finite field energy-momentum of a point charge, which rules out the Maxwell–Lorentz law used by EIH. It proposes replacing Maxwell's law with the Born–Infeld–Podolsky-type BLTP law and giving the singularities a bare rest mass. In the special-relativistic zero-G limit, that can be formulated in the spirit of the EIH proposal, and shown to be locally well-posed. However, with gravitational coupling (G>0), changing Maxwell's law into the BLTP law and assigning a bare rest mass to the singularities is by itself not sufficient to obtain even a merely well-defined joint initial value problem. The authors suggest the gravitational coupling also needs to be changed, conceivably in the manner of Jordan and Brans–Dicke.

- **Amorim (arXiv:2508.06270, August 2025, "General Relativistic Solutions with Finite Self-Energy for a Point Charge under Bopp-Podolsky Electromagnetism")**: This is the most recent relevant paper. It establishes the existence of a family of static, spherically symmetric spacetimes that are solutions for a point charge in BLTP-type electromagnetism. It derives the general-relativistic stress-energy tensor of BLTP theory and writes down the Einstein equations for a static point charge. This addresses the gravitational side that Kiessling and Tahvildar-Zadeh flagged as problematic. I did not see the Bianchi-identity or weak-form details in the snippets.

- **Kiessling, Born-legacy papers (math-ph/0306076 and math-ph/0311034)**: These are earlier special-relativistic papers. They combine the Maxwell–Born–Infeld field equations with a relativistic Hamilton–Jacobi law of point-charge motion to obtain a well-defined relativistic classical electrodynamics with point charges.

I'd recommend checking the Amorim paper's full text for the Bianchi-identity and weak-solution treatment, and checking arXiv listings for any Kiessling paper explicitly tied to Hilbert's 6th problem.


````

### TOOL RESULT  2026-12-25T02:55:02

````
Web search results for query: "weak contracted Bianchi identity zero bare mass Einstein-BLTP point charge naked singularity test vector field flux diverges"

Links: [{"title":"Weak second Bianchi identityfor static, spherically symmetric spacetimeswith timelike singularities","url":"https://arxiv.org/html/1901.00813"},{"title":"Classical and Quantum Gravity Class. Quantum Grav. 38 (2021) 185001 (31pp)","url":"https://inspirehep.net/files/ad060a6a24460fec290f677e240eb4f3"},{"title":"Classical and Quantum Gravity PAPER • OPEN ACCESS Weak second Bianchi identity","url":"https://iopscience.iop.org/article/10.1088/1361-6382/ac1853/pdf"},{"title":"511 The Einstein-Infeld-Hoﬀmann legacy in mathematical relativity I:","url":"https://www.worldscientific.com/doi/pdf/10.1142/9789811258251_0066"},{"title":"(PDF) Weak second Bianchi identity for static, spherically symmetric spacetimes with timelike singularities","url":"https://www.researchgate.net/publication/353505511_Weak_second_Bianchi_identity_for_static_spherically_symmetric_spacetimes_with_timelike_singularities"},{"title":"(PDF) Weak second Bianchi identity for static, spherically symmetric spacetimes with timelike singularities","url":"https://www.researchgate.net/publication/330132817_Weak_second_Bianchi_identity_for_static_spherically_symmetric_spacetimes_with_timelike_singularities"},{"title":"The Einstein-Infeld-Hoffmann legacy in mathematical relativity. Part I: The classical motion of charged point particles","url":"https://arxiv.org/pdf/1906.00308"},{"title":"(PDF) The Einstein–Infeld–Hoffmann legacy in mathematical relativity I: The classical motion of charged point particles","url":"https://www.researchgate.net/publication/333983632_The_Einstein-Infeld-Hoffmann_legacy_in_mathematical_relativity_I_The_classical_motion_of_charged_point_particles"},{"title":"General relativistic solutions with finite self-energy for a point charge under Bopp-Podolsky electromagnetism","url":"https://arxiv.org/html/2508.06270"}]

The search turned up a research line on this topic, mostly from Burtscher, Kunzinger, Steinbauer and coauthors, though none of the results mention a "test vector field" or flux divergence directly.

- **Core result:** In a static, spherically symmetric setting with a naked timelike singularity, the twice-contracted second Bianchi identity can hold in a weak sense. This is reported for the case where the bare mass is negative. Suppose (M,g,F) is a electrostatic spherically symmetric spacetime considered in Proposition 3.6 such that m_0<0 and there is a naked singularity at the center. Then the twice-contracted second Bianchi identity holds weakly on M.
- **Zero bare mass:** The papers allow nonzero bare mass of either sign, but the authors' weak-Bianchi result is tied to negative bare mass. One of them notes that in the special-relativistic electrodynamical setting the problem is overdetermined when the bare mass of the particles vanishes, but is well-posed with nonzero bare mass of either sign. A later paper says the bare mass of the naked singularity should be non-positive, and sufficient conditions are given for strictly negative bare mass. The point charge is modeled as a naked singularity with non-positive bare mass.
- **Reissner–Weyl–Nordström contrast:** For the Maxwell-based superextremal Reissner–Weyl–Nordström case, the weak Bianchi identity fails. The authors are interested in the superextremal case which has a naked singularity in the center, and show that in this case the second Bianchi identity does not hold weakly.
- **BLTP/Bopp-Podolsky:** Replacing Maxwell with the BLTP vacuum law is reported to help, but gravity still causes trouble. If the electromagnetic vacuum law of Bopp, Landé–Thomas, and Podolsky (BLTP) is used, and the singularities equipped with a non-zero bare rest mass, then a joint initial value problem can be formulated in the spirit of the EIH proposal, and shown to be locally well-posed in the special-relativistic zero-G limit. With gr
[... 1008 more characters cut ...]
````

### TOOL RESULT  2026-12-25T02:55:04

````
503 8739 text/html; charset=utf-8
503 8739 text/html; charset=utf-8
503 8739 text/html; charset=utf-8
###### Lemma 3.3 .

Let $(\alpha,\beta,\chi)$ solve ( 3.30 ) for $0<\varkappa<\infty$ and obey $\beta(r)>0$ for all $r>0$, $\chi(\infty)=0$ and $\left\lvert\varphi(0)\right\rvert<\infty$, where $\varphi\in C\big([0,\infty)\big)$ is related to $\chi$ as in ( 3.28 ) . Then

(3.35)

$\chi(0)=1$

and

(3.36)

$0<\chi(r)<1,\quad\chi^{\prime}(r)<0\quad\text{for all }r>0.$

###### Proof.

Since

$\varphi(r)-\varphi(0)=\int_{0}^{r}\varphi^{\prime}(s)\ \mathrm{d}s=\int_{0}^{r}\frac{\chi(s)-1}{s^{2}}\ \mathrm{d}s,$

the condition $\left\lvert\varphi(0)\right\rvert<\infty$ already gives ( 3.35 ) — in fact, we see that $\chi(s)-1$ needs to decay faster than $s$ as $s\to 0^{+}$ in order for this integral to be finite. Now define $\overline{\chi}:=e^{\alpha}\chi^{\prime}/(r^{2}\beta)$, so that the $\chi$ equation in ( 3.30 ) can be interpreted as a first-order system for the unknowns $\chi$ and $\overline{\chi}$:

$\chi^{\prime}=\frac{r^{2}\beta}{e^{\alpha}}\overline{\chi},\quad\overline{\chi}^{\prime}=\varkappa^{2}\frac{e^{\alpha}}{r^{2}}\chi.$

Considering that $\beta>0$, these equations imply that, at each $r>0$, we have $\chi(r)>0$ if and only if $\overline{\chi}^{\prime}(r)>0$, and the same also holds when exchanging the roles of $\chi$ and $\overline{\chi}$. This allows us to rule out certain scenarios involving the mutual signs of $\chi$ and $\overline{\chi}$:

•

If $\chi(r_{0})>0$ and $\overline{\chi}(r_{0})>0$ at some $r_{0}$, then both $\chi$ and $\overline{\chi}$ would be increasing at $[r_{0},\infty)$ (potentially blowing up before $r=\infty$), contradicting $\chi(\infty)=0$. If $\chi(r_{0})<0$ and $\overline{\chi}(r_{0})<0$ at some $r_{0}$, the same contradiction would arise, only with decreasing behavior.

•

If either $\chi$ or $\overline{\chi}$ (but not both) vanished at some $r_{0}$, we would fall into the previous case at any point $r_{1}>r_{0}$, ultimately also leading to a contradiction.

•

If $\chi(r_{0})=\overline{\chi}(r_{0})=0$ at some $r_{0}$, the existence-and-uniqueness theorem would show that $\chi$ must be null everywhere, contradicting $\chi(0)=1$.

Therefore, $\chi(r)$ and $\overline{\chi}(r)$ must have opposite, nonzero signs at all $r>0$, and, taking into account that $\chi(0)=1>0$ and $\mathrm{sgn}(\chi^{\prime})=\mathrm{sgn}(\overline{\chi})$, we have the proof that $\chi>0$ and $\chi^{\prime}<0$ everywhere in $(0,\infty)$. Since $\chi(0)=1$ and $\chi(\infty)=0$, with $\chi$ a strictly decreasing function, it follows as well that $0<\chi<1$ everywhere in $(0,\infty)$.
∎

## 4. GR solutions for a static point charge
###### Lemma 4.4 .

Let $\mathsf{h}\geq 0$ and $0<\varepsilon\leq 1/2$ be real constants. Define, for $r>0$,

$p(r)=4\mathsf{h}+2r,\quad q(r)=1+4\mathsf{h}+2r.$

Then there exist constants $K_{1},\ldots,K_{14}>0$, possibly depending on $\mathsf{h}$ and/or $\varepsilon$, such that for all $r>0$

(4.47)

$\displaystyle\int_{0}^{r}s^{2}p(s)^{-1}q(s)^{\mathsf{h}}e^{-s}\ \mathrm{d}s\leq K_{1}\ r^{3}p(r)^{-1}q(r)^{-2},$

(4.48)

$\displaystyle\int_{0}^{r}s^{2}p(s)^{-2}q(s)^{2\mathsf{h}+2\varepsilon}e^{-2s}\ \mathrm{d}s\leq K_{2}\ r^{3}p(r)^{-2}q(r)^{-1},$

(4.49)

$\displaystyle\int_{0}^{r}sp(s)^{-1}q(s)^{-2}\ \mathrm{d}s\leq K_{3}\ r^{2}p(r)^{-1}q(r)^{-1},$

(4.50)

$\displaystyle\int_{0}^{r}s^{4}p(s)^{-3}q(s)^{-2+\varepsilon}\ \mathrm{d}s\leq K_{4}\ r^{5}p(r)^{-3}q(r)^{-2+\varepsilon},$

(4.51)

$\displaystyle\int_{0}^{r}s^{5}p(s)^{-4}q(s)^{-2+\varepsilon}\ \mathrm{d}s\leq K_{5}\ r^{6}p(r)^{-4}q(r)^{-2+\varepsilon},$

(4.52)

$\displaystyle\int_{0}^{r}s^{3}p(s)^{-1}q(s)^{-2-2\mathsf{h}}e^{2s}\ \mathrm{d}s\leq K_{6}\ r^{4}p(r)^{-1}q(r)^{-3-2\mathsf{h}}e^{2r},$

(4.53)

$\displaystyle\int_{r}^{\infty}s^{-2}q(s)^{\frac{3}{2}+\mathsf{h}}e^{-s}\ \mathrm{d}s\leq K_{7}\ r^{-1}q(r)^{\frac{1}{2}+\mathsf{h}}e^{-r},$

(4.54)

$\displaystyle\int_{r}^{\infty}s^{-2}q(s)^{3+2\mathsf{h}}e^{-2s}\ \mathrm{d}s\leq K
[... 1657 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:57:37

````
command:
cd /WORK; mkdir -p out/src out/runs
cat >> notes.md <<'E'
# Notes (session 2)
- h>0: works for EVERY solution and every g>0. Key: u=-chi'/(r beta) = r e^-alpha(-P) <= 1+C0 r since alpha decreasing. No smallness needed.
- h=0, beta bounded near 0, any g>0: u>=1/(1+gM^2) asymptotically, so V>=c, alpha->inf, flux -> -inf.
- h=0, g<=1/7 and beta<=2 near 0: limsup/liminf oscillation contraction gives u,y=1/beta,V,D converge. b=1+d^2, x=(1+d^2)/(1+d), g=d(1+d)^2/(1+d^2)^2.
- Amorim: beta<=2 from g w1<=Z1<=1/2, g0<=1/(2 w1)<=1/17 since K3>=1,W1>=2.2,W2>=8.
- Test classes E_r,E_rho (excision), C_r,C_rho (Cartesian). E: abs integrable iff X^s(t,0,.)=0. C: iff spatial part at center =0. Flux ->0 always in C.
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for: weak contracted Bianchi identity of static Einstein-BLTP point charges.
Units c = kappa = 1, g = G Q^2 kappa^2/c^4, h = kappa G |M_bare|/c^2.
Exact parts use sympy and fractions. The numerical parts are floating-point tests of the
theorems on solutions computed by a method (Picard iteration plus finite differences) that
does not use the predicted limits. Run: python3 -I verify.py"""
import sys, time
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
from scipy.linalg import solve_banded

FAIL = []
def sub(ok, text):
    print("   [%s] %s" % ("ok" if ok else "BAD", text)); return bool(ok)
def claim(n, oks, text):
    good = all(oks); print("CLAIM %d: %s  %s\n" % (n, "PASS" if good else "FAIL", text), flush=True)
    if not good: FAIL.append(n)

# ------------------------------------------------------------------ claim 1: exact identities
def claim1():
    t, r, th, ph, g = sp.symbols('t r theta phi g', positive=True)
    al, be, ch = [sp.Function(n)(r) for n in ('alpha', 'beta', 'chi')]
    co = [t, r, th, ph]
    G = sp.diag(-sp.exp(2*al)/be, be, r**2, r**2*sp.sin(th)**2); Gi = G.inv()
    Gam = [[[sp.simplify(sum(Gi[a, d]*(sp.diff(G[d, b], co[c]) + sp.diff(G[d, c], co[b]) - sp.diff(G[b, c], co[d]))
            for d in range(4))/2) for c in range(4)] for b in range(4)] for a in range(4)]
    def ric(b, c):
        return sum(sp.diff(Gam[a][b][c], co[a]) - sp.diff(Gam[a][b][a], co[c])
                   + sum(Gam[a][a][d]*Gam[d][b][c] - Gam[a][c][d]*Gam[d][b][a] for d in range(4)) for a in range(4))
    R = sp.Matrix(4, 4, lambda b, c: sp.simplify(ric(b, c)))
    Rs = sp.simplify(sum(Gi[a, a]*R[a, a] for a in range(4)))
    E = sp.Matrix(4, 4, lambda a, b: sp.simplify(Gi[a, a]*R[a, b] - (Rs/2 if a == b else 0)))
    c1 = sp.diff(ch, r)
    da = -g*c1**2/r**3
    db = be*(1-be)/r + g*(be**2*(1-ch**2) - be*c1**2)/r**3
    # (e^a chi'/(r^2 b))' = chi e^a/r^2 solved for chi''
    ddc = be*ch - c1*(da - 2/r - db/be)
    def red(e):
        for _ in range(3):
            e = e.subs(sp.diff(al, r, 2), sp.diff(da, r)).subs(sp.diff(be, r, 2), sp.diff(db, r))
            e = e.subs(sp.diff(ch, r, 2), ddc).subs(sp.diff(al, r), da).subs(sp.diff(be, r), db)
        return sp.simplify(e)
    ok = []
    ok.append(sub(all(E[a, b] == 0 for a in range(4) for b in range(4) if a != b), "Einstein tensor is diagonal"))
    A, B = (1-ch**2)/r**4, c1**2/(be*r**4)
    ok.append(sub(red(E[1, 1] + g*(A+B)) == 0, "G^r_r = -g[(1-chi^2)+chi'^2/beta]/r^4"))
    ok.append(sub(red(E[0, 0] + g*(A-B)) == 0, "G^t_t = -g[(1-chi^2)-chi'^2/beta]/r^4"))
    ok.append(sub(red(E[2, 2] - g*(A-B)) == 0 and red(E[3, 3] - g*(A-B)) == 0, "G^theta_theta = G^phi_phi = +g[(1-chi^2)-chi'^2/beta]/r^4"))
    ok.append(sub(sp.simplify(ddc - ((3-be)*c1/r + be*ch + g*be*(1-ch**2)*c1/r**3)) == 0, "expanded chi equation"))
    X = [sp.Function('X%d' % i)(*co) for i in range(4)]
    w = sp.exp(al)*r**2*sp.sin(th)
    lhs = w*sum(E[m, m]*(sp.diff(X[m], co[m]) + sum(Gam[m][m][l]*X[l] for l in range(4))) for m in range(4))
    rhs = sum(sp.diff(w*E[m, m]*X[m], co[m]) for m in range(4))
    ok.append(sub(sp.simplify(sp.expand(lhs-rhs)) == 0, "density of G^mu_nu nabla_mu X^nu is a divergence, for arbitrary alpha, beta, X"))
    ok.append(sub(red(E[1, 1] + g*(A-B)) != 0, "negative control: wrong sign of chi'^2 in G^r_r is rejected"))
    claim(1, ok, "Einstein tensor of the reduced system and the divergence identity (exact)")

# ------------------------------------------------------------------ solver
class Sol: pass
def solve(g, h, n=24000, rmin=1e-10, rmax=45.0, tol=1e-13):
    """1-chi = eta solves d/dtau(e^a eta_tau/(r^3 b)) = -(e^a/r)(1-eta), tau = ln r (linear for given a, b).
    alpha and m are then updated by quadrature. No asymptotic information is used."""
    tau = np.linspace(np.log(rmin), np.log(rmax), n+1); d = tau[1]-tau[0]; r = np.exp(tau); rh = np.exp(tau[:-1]+d/2)
    al = np.zeros(n+1); be = r/(r+2*h)
    old = None
    for it in range(400):
        kh = np.exp((al[1:]+al[:-1])/2)/(rh**3*np.sqrt(be[1:]*be[:-1]))/d**2
        q = np.exp(al)/r
        ab = np.zeros((3, n+1)); rhs = np.zeros(n+1)
        sc = 1/(kh[1:]+kh[:-1])
        ab[1, 1:-1] = -(1 + q[1:-1]*sc); ab[0, 2:] = kh[1:]*sc; ab[2, :-2] = kh[:-1]*sc
        rhs[1:-1] = -q[1:-1]*sc
        ab[1, 0] = 1; rhs[0] = 0; ab[1, -1] = 1; rhs[-1] = 1
        eta = solve_banded((1, 1), ab, rhs)
        et = np.gradient(eta, d, edge_order=2)            # eta_tau = -r chi'
        V = et/r**2; D = eta/r**2
        f = 0.5*g*((2-eta)*D - V**2/be)                   # m'
        m = -h + f[0]*r[0] + np.concatenate([[0], np.cumsum(d*(f[1:]*r[1:]+f[:-1]*r[:-1])/2)])
        gv = g*V**2
        an = np.concatenate([np.cumsum((d*(gv[1:]+gv[:-1])/2)[::-1])[::-1], [0]])
        bn = 1/(1-2*m/r)
        if np.any(bn <= 0): raise RuntimeError("beta not positive")
        dif = max(np.max(np.abs(an-al)), np.max(np.abs(bn/be-1)))
        s = 1.0 if g < 0.2 else 0.5
        al = al+s*(an-al); be = 1/(1/be+s*(1/bn-1/be))
        if dif < tol: break
    S = Sol(); S.g, S.h, S.it, S.dif = g, h, it, dif
    S.r, S.tau, S.d, S.al, S.be, S.V, S.D, S.eta = r, tau, d, al, be, V, D, eta
    S.chi = 1-eta; S.u = V/be
    A = (2-eta)*D; B = V**2/be
    S.Err, S.Ett, S.Eth = -g*(A+B), -g*(A-B), g*(A-B)     # r^2 G
    S.F = np.exp(al)*S.Err
    S.rbp = be*(1-be) + g*be**2*A - g*be*V**2             # r beta'
    lr = np.sqrt(be); I = np.concatenate([[0], np.cumsum(d*(lr[1:]+lr[:-1])/2)])
    S.rho = np.exp(I-I[-1])*r[-1]                          # d rho/rho = sqrt(beta) dr/r
    return S
def at(S, f, r0): return float(np.interp(np.log(r0), S.tau, f))

# ------------------------------------------------------------------ test fields, pairing by Christoffel symbols
GL = np.polynomial.legendre.leggauss(12)
TT = np.linspace(-1, 1, 81)[1:-1]
def cut(s, R):
    x = np.minimum((s/R)**2, 1-1e-12); c = np.where(s < R, np.exp(1-1/(1-x)), 0.0)
    return c, np.where(s < R, c*(-1/(1-x)**2)*2*s/R**2, 0.0)
def pairing(S, kind, chart, p, R=3.0, r_lo=1e-7):
    """Return r, cumulative integral over {r > eps}, the same for |density|, and the flux Phi(eps).
    kind 'E': X^s = T(a0 + a1 mu + a2 s mu^2) C(s), X^t = T2 b0 mu C, X^S = T e1 grad_S mu C.
    kind 'C': Cartesian field with constant vector (0,0,p0) plus p1*y plus p2*|y|^2 e_z, times T C(|y|)."""
    i0 = np.searchsorted(S.r, r_lo); sl = slice(i0, None); r = S.r[sl]
    ea = np.exp(S.al[sl]); be = S.be[sl]; bpb = S.rbp[sl]/be/r; app = -S.g*S.V[sl]**2/r
    nu1 = app - bpb/2
    if chart == 'r': s, sp_, spp = r, np.ones_like(r), np.zeros_like(r)
    else:
        s = S.rho[sl]; sp_ = s*np.sqrt(be)/r                # ds/dr
        spp = sp_*(sp_/s - 1/r + bpb/2)
    C, Cs = cut(s, R); T = np.exp(-1/(1-TT**2)); dt = TT[1]-TT[0]; T1 = T*(-2*TT/(1-TT**2)**2)
    mu, wm = GL; tot = np.zeros_like(r); absl = np.zeros_like(r); fl = np.zeros_like(r)
    for tt, tp in zip(T, T1):
        for m, w in zip(mu, wm):
            if kind == 'E':
                a0, a1, a2, b0, e1 = p; pol = a0+a1*m+a2*s*m*m
                Xs = tt*pol*C; Xs_s = tt*(a2*m*m*C + pol*Cs); Xt_t = tp*b0*m*C; dS = tt*e1*(-2*m)*C
            else:
                p0, p1, p2 = p; q = p0+p2*s*s
                Xs = tt*C*(q*m+p1*s); Xs_s = tt*(Cs*(q*m+p1*s) + C*(2*p2*s*m+p1)); Xt_t = 0.0
                dS = tt*C*q*(-2*m)/s
            Xr = Xs/sp_; Xr_r = Xs_s - Xs*spp/sp_**2
            dens = ea*(S.Ett[sl]*(Xt_t+nu1*Xr) + S.Err[sl]*(Xr_r+0.5*bpb*Xr) + S.Eth[sl]*(dS+2*Xr/r))
            W = 2*np.pi*w*dt
            tot += W*dens; absl += W*np.abs(dens); fl += W*S.F[sl]*Xr
    def cum(f):
        y = f*r; c = S.d*(y[1:]+y[:-1])/2
        return np.concatenate([np.cumsum(c[::-1])[::-1], [0]])
    return r, cum(tot), cum(absl), fl
def val(r, f, x): return float(np.interp(np.log(x), np.log(r), f))

def delta_of(g):
    lo, hi = 0.0, 1.0
    for _ in range(200):
        x = (lo+hi)/2
        if x*(1+x)**2/(1+x*x)**2 < g: lo = x
        else: hi = x
    return lo

# ------------------------------------------------------------------ claim 2: negative bare mass
def claim2():
    ok = []; fld = (0.7, -0.4, 0.9, 0.5, 0.8)
    for g, h in ((1e-4, 0.3), (0.1, 0.05), (0.1, 1.0), (0.5, 0.5), (2.0, 1.0)):
        S = solve(g, h); r = S.r; k = r < 1
        i1 = np.searchsorted(r, 1.0); C0 = S.V[i1]*r[i1]/S.be[i1]
        l1 = np.all(S.u[k] <= (1+C0*r[k])*(1+1e-5)); x = 1e-5
        ratio = at(S, S.F, x)/x/(-5*g/(6*h)*np.exp(S.al[0]))
        Fp = np.abs(np.gradient(S.F, S.d)/r)[(r > 1e-7) & k].max()/g
        good = S.dif < 1e-12 and l1 and abs(ratio-1) < 2e-3 and Fp < 50/min(h, 1)
        txt = ""
        for kind, ch, p in (('E', 'r', fld), ('E', 'rho', fld), ('C', 'r', (0.6, 0.3, -0.5))):
            if ch == 'rho':   # excision radius rho_0 > 0: use s = rho - rho_0
                S2 = S.rho; rho0 = S2[0]; S.rho = S2
                rr, I, A, P = pairing_shift(S, p, rho0)
            else: rr, I, A, P = pairing(S, kind, ch, p)
            sc = val(rr, A, 1e-7)
            good &= abs(val(rr, I, 1e-7))/sc < 1e-4 and abs(val(rr, P, 1e-7))/sc < 1e-5 and (sc-val(rr, A, 1e-5))/sc < 1e-3
            txt += " %.0e" % (abs(val(rr, I, 1e-7))/sc)
        ok.append(sub(good, "g=%g h=%g: u<=1+C0 r, F/(r F_pred)=%.6f, sup|F'|/g=%.2f, |integral|/integral|.| for E_r, E_rho, C_r:%s" % (g, h, ratio, Fp, txt)))
    claim(2, ok, "negative bare mass: integrable, flux tends to 0, integral 0 (proof in proof.md, tests on solutions)")
def pairing_shift(S, p, rho0):
    keep = S.rho; r = S.r
    # rho - rho0 computed by quadrature to avoid cancellation, with the innermost piece rho0*2*sqrt(beta)
    y = keep*np.sqrt(S.be); c = S.d*(y[1:]+y[:-1])/2
    s = 2*rho0*np.sqrt(S.be[0]) + np.concatenate([[0], np.cumsum(c)])
    i0 = np.searchsorted(r, 1e-7); sl = slice(i0, None)
    ea = np.exp(S.al[sl]); be = S.be[sl]; rr = r[sl]; bpb = S.rbp[sl]/be/rr; nu1 = -S.g*S.V[sl]**2/rr - bpb/2
    s = s[sl]; sp_ = keep[sl]*np.sqrt(be)/rr; spp = sp_*(sp_/keep[sl] - 1/rr + bpb/2)
    C, Cs = cut(s, 3.0); T = np.exp(-1/(1-TT**2)); dt = TT[1]-TT[0]; T1 = T*(-2*TT/(1-TT**2)**2)
    tot = 0*rr; ab = 0*rr; fl = 0*rr; a0, a1, a2, b0, e1 = p
    for tt, tp in zip(T, T1):
        for m, w in zip(*GL):
            pol = a0+a1*m+a2*s*m*m; Xs = tt*pol*C; Xs_s = tt*(a2*m*m*C+pol*Cs)
            Xr = Xs/sp_; Xr_r = Xs_s - Xs*spp/sp_**2
            dens = ea*(S.Ett[sl]*(tp*b0*m*C+nu1*Xr)+S.Err[sl]*(Xr_r+0.5*bpb*Xr)+S.Eth[sl]*(-2*m*tt*e1*C+2*Xr/rr))
            W = 2*np.pi*w*dt; tot += W*dens; ab += W*np.abs(dens); fl += W*S.F[sl]*Xr
    def cum(f):
        y = f*rr; c = S.d*(y[1:]+y[:-1])/2
        return np.concatenate([np.cumsum(c[::-1])[::-1], [0]])
    return rr, cum(tot), cum(ab), fl

# ------------------------------------------------------------------ claims 3 to 5: zero bare mass
def claim3():
    ok = []
    for g in (1e-4, 0.02, 0.1, 0.3, 0.6):
        S = solve(g, 0.0); r = S.r; k = (r > 1e-7) & (r < 1)
        r2 = 0.5; j = np.searchsorted(r, r2); kk = (r > 1e-7) & (r < r2)
        M = S.V[r <= r[j]].max()*(1+1e-6); e = 1+g*M*M
        low = S.chi[j]/e*(1-(r[kk]/r[j])**e)
        lb = np.all(S.u[kk] >= low*(1-1e-5))
        B = S.be[k].max(); F1, F2, F3 = [at(S, S.F, x) for x in (1e-2, 1e-4, 1e-6)]
        good = S.dif < 1e-12 and lb and F3 < F2 < F1 < 0 and at(S, S.al, 1e-6) > at(S, S.al, 1e-4) > 0
        ok.append(sub(good, "g=%g: sup beta=%.4f, lower bound on u holds, F(1e-2,1e-4,1e-6) = %.6g %.6g %.6g" % (g, B, F1, F2, F3)))
    claim(3, ok, "zero bare mass, beta bounded, any g>0: V>=c>0, exp(alpha) and |flux| unbounded (proof in proof.md, tests here)")

def claim4():
    ok = []; g1 = Fr(1, 7); k = Fr(1209, 1000)
    # y_* >= (1+sqrt(1-4g))/2 and k >= 1/y_*: need y0 = 1/k with y0 (1-y0) >= 1/7 and y0 > 1/2
    y0 = 1/k; ok.append(sub(y0 > Fr(1, 2) and y0*(1-y0) >= g1, "exact: 1/k > 1/2 and (1/k)(1-1/k) >= 1/7 for k = 1.209"))
    c1, c2 = g1*(2*k**2+3*k), g1*(2*k**3+2*k**2)
    ok.append(sub(max(c1, c2) < 1, "exact: contraction factors %.4f, %.4f < 1" % (c1, c2)))
    ok.append(sub(Fr(3, 20)*(2*Fr(1226, 1000)**2+3*Fr(1226, 1000)) >= 1, "negative control: the same bound does not close at g = 0.15"))
    d = sp.symbols('d', positive=True); b = 1+d**2; x = (1+d**2)/(1+d); G = d/x**2; u = 1/(1+d)
    ok.append(sub(all(sp.simplify(e) == 0 for e in (x-u*b, 1/b-(1-G*x+G*u*x), (2-b)*x-b+G*b*x**2, b*(1-b)+G*b**2*x-G*b*x**2)),
                  "exact: b=1+d^2, x=(1+d^2)/(1+d), g=d(1+d)^2/(1+d^2)^2 solves the limit equations"))
    ok.append(sub(sp.simplify(sp.diff(G, d)*d*(1+d)*(1+d**2)/G-(1-d)*(1+4*d+d**2)) == 0, "exact: g is increasing in d on (0,1), so d is unique there"))
    ok.append(sub(sp.simplify(1/(1+d)-(1-G*x+G*u*x)) != 0, "negative control: b=1+d is rejected"))
    # Amorim's h=0 constants: g0=2e-4, w1=24.3, so |1/beta-1| <= g w1 <= 1/2
    ok.append(sub(Fr(2, 10000)*Fr(243, 10) < Fr(1, 2) and Fr(2, 10000) < g1, "Amorim's h=0 constants give |1/beta-1| <= 0.00486 and g < 1/7"))
    w = 0
    for g in (1e-4, 1.9e-4, 0.02, 0.07, 1/7):
        S = solve(g, 0.0); dl = delta_of(g); b0 = 1+dl**2; x0 = b0/(1+dl); r0 = 1e-6
        e = [abs(at(S, S.V, r0)-x0), abs(2*at(S, S.D, r0)-x0), abs(at(S, S.be, r0)-b0), abs(g*at(S, S.V, r0)**2/dl-1),
             abs(at(S, S.Err, r0)/(-dl*(2+dl)/b0)-1), abs(at(S, S.Eth, r0)-dl**2/b0)]
        ok.append(sub(max(e) < 2e-5 and S.dif < 1e-12, "g=%.5g: delta=%.8f b=%.8f, errors at r=1e-6 below %.1e" % (g, dl, b0, max(e))))
    claim(4, ok, "zero bare mass, g<=1/7, beta<=2 near 0: convergence with closed-form limits")

def claim5():
    ok = []; d, s = sp.symbols('d s', positive=True); b = s**2
    Hr = d**2*(2+d)/b - 2*d**2/b
    Hrho = d*(2+d)*(d+s-1)/(b*s) - 2*d**2/b
    ok.append(sub(sp.simplify(Hr-d**3/b) == 0, "exact: limit of r exp(-alpha) H_r is delta^3/b > 0"))
    dif = sp.expand(sp.simplify((Hrho-d*(d**2+(s-1)*(2-d))/s**3)*s**3/d))
    ok.append(sub(dif == 0, "exact: limit of rho exp(-alpha) H_rho is delta[delta^2+(sqrt b-1)(2-delta)]/b^(3/2) > 0"))
    S = solve(0.1, 0.0); dl = delta_of(0.1); bb = 1+dl**2
    dr = dl; drho = dl+np.sqrt(bb)-1
    for ch, dd in (('r', dr), ('rho', drho)):
        r, I, A, P = pairing(S, 'E', ch, (0.7, -0.4, 0.9, 0.5, 0.8))
        bal = max(abs(val(r, I, x)+val(r, P, x))/abs(val(r, P, x)) for x in (1e-2, 1e-4, 1e-6))
        sl = -np.log(val(r, P, 1e-6)/val(r, P, 1e-5))/np.log(0.1)
        ok.append(sub(bal < 1e-4 and abs(sl-dd) < 1e-3, "E_%s, mean of X^s at center not 0: integral = -flux to %.0e, flux exponent %.5f, predicted %.5f" % (ch, bal, sl, dd)))
        r, I, A, P = pairing(S, 'E', ch, (0.0, 1.0, 0.9, 0.5, 0.8))
        gr = (val(r, A, 1e-6)-val(r, A, 1e-5))/(val(r, A, 1e-5)-val(r, A, 1e-4)); sc = val(r, A, 1e-2)
        ok.append(sub(abs(val(r, I, 1e-6))/sc < 1e-4 and gr > 1, "E_%s, zero mean but nonzero: integral over r>1e-6 is %.0e of scale, integral of |.| grows per decade by factor %.4f" % (ch, abs(val(r, I, 1e-6))/sc, gr)))
        r, I, A, P = pairing(S, 'E', ch, (0.0, 0.0, 0.9, 0.5, 0.8))
        gr = (val(r, A, 1e-6)-val(r, A, 1e-5))/(val(r, A, 1e-5)-val(r, A, 1e-4)); sc = val(r, A, 1e-6)
        ok.append(sub(abs(val(r, I, 1e-6))/sc < 1e-4 and gr < 0.2, "E_%s, X^s=0 at center: integral %.0e of scale, |.| increments shrink by %.4f per decade" % (ch, abs(val(r, I, 1e-6))/sc, gr)))
        r, I, A, P = pairing(S, 'C', ch, (0.6, 0.3, -0.5))
        gr = (val(r, A, 1e-6)-val(r, A, 1e-5))/(val(r, A, 1e-5)-val(r, A, 1e-4)); sc = val(r, A, 1e-2)
        ok.append(sub(abs(val(r, I, 1e-6))/sc < 1e-4 and abs(val(r, P, 1e-6))/sc < 1e-4 and gr > 1, "C_%s, nonzero at center: flux %.0e, integral %.0e of scale, |.| increments grow by %.4f per decade" % (ch, abs(val(r, P, 1e-6))/sc, abs(val(r, I, 1e-6))/sc, gr)))
        r, I, A, P = pairing(S, 'C', ch, (0.0, 0.3, -0.5))
        gr = (val(r, A, 1e-6)-val(r, A, 1e-5))/(val(r, A, 1e-5)-val(r, A, 1e-4)); sc = val(r, A, 1e-6)
        ok.append(sub(abs(val(r, I, 1e-6))/sc < 1e-4 and gr < 0.2, "C_%s, zero at center: integral %.0e of scale, |.| increments shrink by %.4f per decade" % (ch, abs(val(r, I, 1e-6))/sc, gr)))
    claim(5, ok, "zero bare mass: exact class of test fields for excision and Cartesian smoothness")

if __name__ == "__main__":
    print("python %s numpy %s sympy %s" % (sys.version.split()[0], np.__version__, sp.__version__))
    claim1(); claim2(); claim3(); claim4(); claim5()
    print("ALL CLAIMS PASS" if not FAIL else "FAILED: %s" % FAIL)
    sys.exit(1 if FAIL else 0)
E
cd out; export OMP_NUM_THREADS=1; time timeout 900 python3 -I verify.py > runs/v1.log 2>&1; tail -70 runs/v1.log | cut -c1-260

description:
Write notes and verification program, then run it

timeout:
600000
````

### TOOL RESULT  2026-12-25T02:57:48

````
real	0m10.773s
user	0m10.608s
sys	0m0.157s
python 3.12.9 numpy 2.3.4 sympy 1.14.0
   [ok] Einstein tensor is diagonal
   [ok] G^r_r = -g[(1-chi^2)+chi'^2/beta]/r^4
   [ok] G^t_t = -g[(1-chi^2)-chi'^2/beta]/r^4
   [ok] G^theta_theta = G^phi_phi = +g[(1-chi^2)-chi'^2/beta]/r^4
   [ok] expanded chi equation
   [ok] density of G^mu_nu nabla_mu X^nu is a divergence, for arbitrary alpha, beta, X
   [ok] negative control: wrong sign of chi'^2 in G^r_r is rejected
CLAIM 1: PASS  Einstein tensor of the reduced system and the divergence identity (exact)

   [ok] g=0.0001 h=0.3: u<=1+C0 r, F/(r F_pred)=0.999977, sup|F'|/g=2.78, |integral|/integral|.| for E_r, E_rho, C_r: 3e-06 3e-06 6e-07
   [ok] g=0.1 h=0.05: u<=1+C0 r, F/(r F_pred)=0.999890, sup|F'|/g=18.09, |integral|/integral|.| for E_r, E_rho, C_r: 2e-06 3e-06 5e-07
   [ok] g=0.1 h=1: u<=1+C0 r, F/(r F_pred)=0.999989, sup|F'|/g=0.84, |integral|/integral|.| for E_r, E_rho, C_r: 3e-06 3e-06 8e-07
   [ok] g=0.5 h=0.5: u<=1+C0 r, F/(r F_pred)=0.999982, sup|F'|/g=1.78, |integral|/integral|.| for E_r, E_rho, C_r: 3e-06 3e-06 7e-07
   [ok] g=2 h=1: u<=1+C0 r, F/(r F_pred)=0.999987, sup|F'|/g=0.94, |integral|/integral|.| for E_r, E_rho, C_r: 3e-06 3e-06 9e-07
CLAIM 2: PASS  negative bare mass: integrable, flux tends to 0, integral 0 (proof in proof.md, tests on solutions)

   [ok] g=0.0001: sup beta=1.0000, lower bound on u holds, F(1e-2,1e-4,1e-6) = -0.000197393 -0.000200102 -0.000200221
   [ok] g=0.02: sup beta=1.0055, lower bound on u holds, F(1e-2,1e-4,1e-6) = -0.0410938 -0.0453684 -0.0495811
   [BAD] g=0.1: sup beta=1.0284, lower bound on u holds, F(1e-2,1e-4,1e-6) = -0.241531 -0.360548 -0.535839
   [BAD] g=0.3: sup beta=1.0955, lower bound on u holds, F(1e-2,1e-4,1e-6) = -1.09641 -3.04087 -8.42278
   [BAD] g=0.6: sup beta=1.2406, lower bound on u holds, F(1e-2,1e-4,1e-6) = -4.4996 -29.9708 -198.876
CLAIM 3: FAIL  zero bare mass, beta bounded, any g>0: V>=c>0, exp(alpha) and |flux| unbounded (proof in proof.md, tests here)

   [ok] exact: 1/k > 1/2 and (1/k)(1-1/k) >= 1/7 for k = 1.209
   [ok] exact: contraction factors 0.9358, 0.9225 < 1
   [ok] negative control: the same bound does not close at g = 0.15
   [ok] exact: b=1+d^2, x=(1+d^2)/(1+d), g=d(1+d)^2/(1+d^2)^2 solves the limit equations
   [ok] exact: g is increasing in d on (0,1), so d is unique there
   [ok] negative control: b=1+d is rejected
   [ok] Amorim's h=0 constants give |1/beta-1| <= 0.00486 and g < 1/7
   [ok] g=0.0001: delta=0.00009998 b=1.00000001, errors at r=1e-6 below 9.7e-07
   [ok] g=0.00019: delta=0.00018993 b=1.00000004, errors at r=1e-6 below 1.0e-06
   [ok] g=0.02: delta=0.01926539 b=1.00037116, errors at r=1e-6 below 9.0e-06
   [BAD] g=0.07: delta=0.06249301 b=1.00390538, errors at r=1e-6 below 3.7e-05
   [BAD] g=0.14286: delta=0.11756532 b=1.01382160, errors at r=1e-6 below 1.0e-04
CLAIM 4: FAIL  zero bare mass, g<=1/7, beta<=2 near 0: convergence with closed-form limits

   [ok] exact: limit of r exp(-alpha) H_r is delta^3/b > 0
   [ok] exact: limit of rho exp(-alpha) H_rho is delta[delta^2+(sqrt b-1)(2-delta)]/b^(3/2) > 0
   [ok] E_r, mean of X^s at center not 0: integral = -flux to 1e-05, flux exponent 0.08602, predicted 0.08604
   [ok] E_r, zero mean but nonzero: integral over r>1e-6 is 1e-06 of scale, integral of |.| grows per decade by factor 1.2188
   [ok] E_r, X^s=0 at center: integral 2e-06 of scale, |.| increments shrink by 0.1219 per decade
   [ok] C_r, nonzero at center: flux 3e-06, integral 2e-06 of scale, |.| increments grow by 1.2170 per decade
   [ok] C_r, zero at center: integral 2e-06 of scale, |.| increments shrink by 0.1219 per decade
   [ok] E_rho, mean of X^s at center not 0: integral = -flux to 1e-05, flux exponent 0.08972, predicted 0.08974
   [ok] E_rho, zero mean but nonzero: integral over r>1e-6 is 1e-06 of scale, integral of |.| grows per decade by factor 1.2292
   [ok] E_rho, X^s=0 at center: integral 2e-06 of scale, |.| increments shrink by 0.1219 per decade
   [ok] C_rho, no
[... 305 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:57:56

````
command:
cd /WORK/out; mkdir -p ../scripts; cat > ../scripts/diag.py <<'E'
import sys; sys.path.insert(0, sys.argv[1])
import numpy as np, verify as v
for g in (0.1,1/7,0.3,0.6):
    for rmin,n in ((1e-10,24000),(1e-12,24000),(1e-13,24000),(1e-12,48000)):
        S=v.solve(g,0.0,n=n,rmin=rmin); dl=v.delta_of(g); b0=1+dl**2;x0=b0/(1+dl)
        print("g=%.4f rmin=%g n=%d it=%d dif=%.1e"%(g,rmin,n,S.it,S.dif), " ".join("r0=%g: dV=%.1e dbeta=%.1e"%(r0,v.at(S,S.V,r0)-x0,v.at(S,S.be,r0)-b0) for r0 in (1e-4,1e-5,1e-6,1e-7)))
E
python3 -I ../scripts/diag.py "$PWD"

description:
Diagnose solver convergence and boundary error
````

### TOOL RESULT  2026-12-25T02:58:05

````
g=0.1000 rmin=1e-10 n=24000 it=399 dif=1.1e-12 r0=0.0001: dV=-1.1e-05 dbeta=3.0e-08 r0=1e-05: dV=-3.7e-06 dbeta=-4.2e-06 r0=1e-06: dV=-2.8e-05 dbeta=-3.4e-05 r0=1e-07: dV=-2.3e-04 dbeta=-2.7e-04
g=0.1000 rmin=1e-12 n=24000 it=399 dif=3.1e-12 r0=0.0001: dV=-1.1e-05 dbeta=4.8e-07 r0=1e-05: dV=-1.9e-07 dbeta=-1.9e-07 r0=1e-06: dV=3.3e-08 dbeta=-6.6e-07 r0=1e-07: dV=-3.0e-06 dbeta=-4.2e-06
g=0.1000 rmin=1e-13 n=24000 it=399 dif=1.2e-12 r0=0.0001: dV=-1.1e-05 dbeta=4.6e-07 r0=1e-05: dV=-7.4e-08 dbeta=-1.6e-07 r0=1e-06: dV=4.8e-07 dbeta=-2.5e-07 r0=1e-07: dV=1.4e-07 dbeta=-6.8e-07
g=0.1000 rmin=1e-12 n=48000 it=399 dif=4.2e-12 r0=0.0001: dV=-1.1e-05 dbeta=6.0e-07 r0=1e-05: dV=-5.6e-07 dbeta=-6.5e-08 r0=1e-06: dV=-3.3e-07 dbeta=-5.4e-07 r0=1e-07: dV=-3.3e-06 dbeta=-4.1e-06
g=0.1429 rmin=1e-10 n=24000 it=399 dif=3.5e-12 r0=0.0001: dV=-5.8e-06 dbeta=-7.7e-07 r0=1e-05: dV=-6.2e-06 dbeta=-7.9e-06 r0=1e-06: dV=-4.7e-05 dbeta=-6.0e-05 r0=1e-07: dV=-3.6e-04 dbeta=-4.5e-04
g=0.1429 rmin=1e-12 n=24000 it=399 dif=4.2e-12 r0=0.0001: dV=-4.9e-06 dbeta=1.7e-07 r0=1e-05: dV=6.1e-08 dbeta=-3.4e-07 r0=1e-06: dV=-4.2e-07 dbeta=-1.2e-06 r0=1e-07: dV=-5.8e-06 dbeta=-8.0e-06
g=0.1429 rmin=1e-13 n=24000 it=399 dif=5.7e-12 r0=0.0001: dV=-4.8e-06 dbeta=1.5e-07 r0=1e-05: dV=2.2e-07 dbeta=-2.6e-07 r0=1e-06: dV=3.5e-07 dbeta=-3.9e-07 r0=1e-07: dV=-3.4e-07 dbeta=-1.3e-06
g=0.1429 rmin=1e-12 n=48000 it=399 dif=7.8e-12 r0=0.0001: dV=-5.2e-06 dbeta=3.4e-07 r0=1e-05: dV=-2.5e-07 dbeta=-1.7e-07 r0=1e-06: dV=-7.3e-07 dbeta=-1.1e-06 r0=1e-07: dV=-6.1e-06 dbeta=-7.8e-06
g=0.3000 rmin=1e-10 n=24000 it=399 dif=7.1e-12 r0=0.0001: dV=-5.5e-06 dbeta=-7.8e-06 r0=1e-05: dV=-3.0e-05 dbeta=-4.6e-05 r0=1e-06: dV=-1.8e-04 dbeta=-2.7e-04 r0=1e-07: dV=-1.1e-03 dbeta=-1.6e-03
g=0.3000 rmin=1e-12 n=24000 it=399 dif=2.9e-12 r0=0.0001: dV=-4.7e-07 dbeta=-5.9e-07 r0=1e-05: dV=-6.6e-07 dbeta=-1.7e-06 r0=1e-06: dV=-4.9e-06 dbeta=-8.0e-06 r0=1e-07: dV=-3.0e-05 dbeta=-4.6e-05
g=0.3000 rmin=1e-13 n=24000 it=399 dif=4.9e-12 r0=0.0001: dV=-3.2e-07 dbeta=-4.9e-07 r0=1e-05: dV=7.3e-08 dbeta=-7.4e-07 r0=1e-06: dV=-6.2e-07 dbeta=-1.8e-06 r0=1e-07: dV=-4.8e-06 dbeta=-8.1e-06
g=0.3000 rmin=1e-12 n=48000 it=399 dif=8.5e-12 r0=0.0001: dV=-6.2e-07 dbeta=-2.5e-07 r0=1e-05: dV=-8.1e-07 dbeta=-1.4e-06 r0=1e-06: dV=-5.0e-06 dbeta=-7.7e-06 r0=1e-07: dV=-3.0e-05 dbeta=-4.6e-05
g=0.6000 rmin=1e-10 n=24000 it=399 dif=1.6e-11 r0=0.0001: dV=-9.2e-05 dbeta=-1.8e-04 r0=1e-05: dV=-3.6e-04 dbeta=-7.1e-04 r0=1e-06: dV=-1.4e-03 dbeta=-2.8e-03 r0=1e-07: dV=-5.4e-03 dbeta=-1.1e-02
g=0.6000 rmin=1e-12 n=24000 it=399 dif=9.2e-12 r0=0.0001: dV=-6.3e-06 dbeta=-1.3e-05 r0=1e-05: dV=-2.4e-05 dbeta=-4.9e-05 r0=1e-06: dV=-9.2e-05 dbeta=-1.8e-04 r0=1e-07: dV=-3.6e-04 dbeta=-7.1e-04
g=0.6000 rmin=1e-13 n=24000 it=399 dif=8.5e-12 r0=0.0001: dV=-1.8e-06 dbeta=-4.5e-06 r0=1e-05: dV=-6.3e-06 dbeta=-1.4e-05 r0=1e-06: dV=-2.4e-05 dbeta=-4.9e-05 r0=1e-07: dV=-9.2e-05 dbeta=-1.9e-04
g=0.6000 rmin=1e-12 n=48000 it=399 dif=1.8e-11 r0=0.0001: dV=-6.2e-06 dbeta=-1.3e-05 r0=1e-05: dV=-2.4e-05 dbeta=-4.8e-05 r0=1e-06: dV=-9.2e-05 dbeta=-1.8e-04 r0=1e-07: dV=-3.6e-04 dbeta=-7.1e-04
````

### TOOL CALL Bash  2026-12-25T02:58:20

````
command:
cd /WORK/out; python3 -I - <<'E'
p='verify.py'; s=open(p).read()
s=s.replace("n=24000, rmin=1e-10, rmax=45.0, tol=1e-13","n=24000, rmin=1e-13, rmax=45.0, tol=5e-11")
s=s.replace('''No asymptotic information is used."""''','''No asymptotic information is used.
    The condition eta(rmin)=0 leaves an error of relative size rmin/r, so rmin is far below the radii that are read.
    The stopping value lies just above the rounding floor (about 2e-11) of the iteration."""''')
s=s.replace("S.dif < 1e-12","S.dif < 5e-11")
open(p,'w').write(s)
E
python3 -I verify.py > runs/v2.log 2>&1; echo exit $?; grep -n "BAD\|CLAIM\|ALL\|FAILED\|delta=\|sup beta" runs/v2.log | cut -c1-230
cd ..//PAPERS; sed -n 2195,2262p 2508.06270.txt | cut -c1-500; echo ----; sed -n 1800,1840p 1901.00813.txt | cut -c1-1200; echo ---; sed -n 36,48p 2508.06270.txt | cut -c1-1500

description:
Fix solver settings, rerun checks, read source passages
````

### TOOL CALL WebSearch  2026-12-25T02:58:21

````
query:
2026 "weak Bianchi identity" OR "weak second Bianchi identity" naked singularity bare mass Bopp-Podolsky Einstein Zenodo OR github.io preprint

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T02:58:22

````
query:
divergence-free stress tensor conical singularity static spherically symmetric distributional Einstein tensor flux through shrinking tube vanishing boundary term lapse blows up power law

mode:
standard
````

### TOOL RESULT  2026-12-25T02:58:26

````
exit 0
9:CLAIM 1: PASS  Einstein tensor of the reduced system and the divergence identity (exact)
16:CLAIM 2: PASS  negative bare mass: integrable, flux tends to 0, integral 0 (proof in proof.md, tests on solutions)
18:   [ok] g=0.0001: sup beta=1.0000, lower bound on u holds, F(1e-2,1e-4,1e-6) = -0.000197393 -0.000200102 -0.000200221
19:   [ok] g=0.02: sup beta=1.0055, lower bound on u holds, F(1e-2,1e-4,1e-6) = -0.0410938 -0.0453685 -0.0495814
20:   [ok] g=0.1: sup beta=1.0284, lower bound on u holds, F(1e-2,1e-4,1e-6) = -0.241531 -0.360549 -0.535865
21:   [ok] g=0.3: sup beta=1.0955, lower bound on u holds, F(1e-2,1e-4,1e-6) = -1.09641 -3.0409 -8.42603
22:   [ok] g=0.6: sup beta=1.2406, lower bound on u holds, F(1e-2,1e-4,1e-6) = -4.49967 -29.9788 -199.684
23:CLAIM 3: PASS  zero bare mass, beta bounded, any g>0: V>=c>0, exp(alpha) and |flux| unbounded (proof in proof.md, tests here)
32:   [ok] g=0.0001: delta=0.00009998 b=1.00000001, errors at r=1e-6 below 1.1e-06
33:   [ok] g=0.00019: delta=0.00018993 b=1.00000004, errors at r=1e-6 below 1.1e-06
34:   [ok] g=0.02: delta=0.01926539 b=1.00037116, errors at r=1e-6 below 7.9e-07
35:   [ok] g=0.07: delta=0.06249301 b=1.00390538, errors at r=1e-6 below 1.1e-06
36:   [ok] g=0.14286: delta=0.11756532 b=1.01382160, errors at r=1e-6 below 9.2e-07
37:CLAIM 4: PASS  zero bare mass, g<=1/7, beta<=2 near 0: convergence with closed-form limits
51:CLAIM 5: PASS  zero bare mass: exact class of test fields for excision and Cartesian smoothness
53:ALL CLAIMS PASS

(4.70)

$\displaystyle\left\lvert\chi^{\prime}(r)\right\rvert=-\chi^{\prime}(r)\leq X_{2}\,r^{2}(4\mathsf{h}+2r)^{-1}(1+4\mathsf{h}+2r)^{\mathsf{h}}e^{-r},$

(4.71)

$\displaystyle\left\lvert 1-\chi(r)\right\rvert=1-\chi(r)\leq X_{3}\,r^{3}(4\mathsf{h}+2r)^{-1}(1+4\mathsf{h}+2r)^{-2},$

(4.72)

$\displaystyle\left\lvert\upsilon(r)\right\rvert=\upsilon(r)\leq X_{4}\,r^{4}(4\mathsf{h}+2r)^{-1}(1+4\mathsf{h}+2r)^{-2-\mathsf{h}}e^{r},$

(4.73)

$\displaystyle\left\lvert\upsilon^{\prime}(r)\right\rvert\leq X_{5}\,r^{3}(4\mathsf{h}+2r)^{-1}(1+4\mathsf{h}+2r)^{-1-\mathsf{h}}e^{r}$

for all $r>0$, where

(4.74)

$\upsilon(r):=\chi(r)\int_{0}^{r}\frac{t^{3}\ \mathrm{d}t}{(2\mathsf{h}+t)\chi(t)^{2}}$

is called the conjugate solution to $\chi$. Furthermore, if $0\leq\mathsf{h}<1$, the above inequalities hold for the following values of the constants $X_{j}$:

(4.75)

$\begin{array}[]{|l||c|c|c|c|c|c|}\hline\cr&X_{0}&X_{1}&X_{2}&X_{3}&X_{4}&X_{5}\\
\hline\cr\hline\cr\mathsf{h}=0&0.500&1.00&2.00&9.29&4.00&2.60\\
\hline\cr\mathsf{h}\in(0,1)&1.14\cdot 10^{-3}&8.93&11.9&1.09\cdot 10^{3}&6.88\cdot 10^{7}&2.87\cdot 10^{6}\\
\hline\cr\end{array}$

###### Proof.

The $\nu$ equation in ( 4.41 ) with $\mathsf{g}$ set equal to 0 becomes trivial, and its boundary condition (the first condition in ( 4.42 )) implies $\nu\equiv-\mathsf{h}$. The rest of the problem is now a boundary-value problem for $\chi$:

(4.76)

$\chi^{\prime\prime}(r)=\frac{2(r+3\mathsf{h})}{r(r+2\mathsf{h})}\chi^{\prime}(r)+\frac{r}{r+2\mathsf{h}}\chi(r),\quad\chi(0)=1,\quad\chi(\infty)=0.$

In the case $\mathsf{h}=0$, there is not much to do: Elementary formulas for the solution $\chi$ and its conjugate $\upsilon$ are available, as can be promptly checked:

(4.77)

$\chi(r)=(1+r)e^{-r},\quad\upsilon(r)=\frac{(1+r)e^{-r}-(1-r)e^{r}}{2}.$

Note that this $\chi$ is the same electric-deviation scalar ( 2.19 ) from section 2 , which makes sense because setting $\mathsf{g}=0$ turns General Relativity into Special Relativity, while $\mathsf{h}=0$ means $\nu\equiv 0$ and thus $\beta\equiv 1$, that is, the metric becomes Minkowski. Also note the derivative $\chi^{\prime}$ for future use:

(4.78)

$\chi^{\prime}(r)=-re^{-r}.$

The desired inequalities ( 4.68 )–( 4.73 ) for these functions become

$\displaystyle(1+r)e^{-r}\geq X_{0}\,(1+2r)e^{-r},$

$\displaystyle(1+r)e^{-r}\leq X_{1}\,(1+2r)e^{-r},$

$\displaystyle re^{-r}\leq X_{2}\,r^{2}(2r)^{-1}e^{-r},$

$\displaystyle 1-(1+r)e^{-r}\leq X_{
[... 6123 more characters cut ...]
````

### TOOL RESULT  2026-12-25T02:58:32

````
Web search results for query: "2026 "weak Bianchi identity" OR "weak second Bianchi identity" naked singularity bare mass Bopp-Podolsky Einstein Zenodo OR github.io preprint"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1901.00813v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1901.00813"},{"title":"inspirehep.net","url":"https://inspirehep.net/files/ad060a6a24460fec290f677e240eb4f3"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1502.01945v2"},{"title":"We gratefully acknowledge support from","url":"https://export.arxiv.org/abs/1901.00813"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1901.00813v1"},{"title":"General Relativity and Quantum Cosmology","url":"https://arxiv.org/abs/1901.00813v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1901.00813v2"},{"title":"Instability of spherical naked singularities of a scalar field under gravitational perturbations","url":"https://arxiv.org/pdf/1710.02422"},{"title":"s10052 018 5525 6","url":"https://link.springer.com/content/pdf/10.1140/epjc/s10052-018-5525-6.pdf"}]

The search didn't turn up a 2026 preprint on Zenodo or github.io. It found the 2019 paper that likely started this line of work, plus related Bopp-Podolsky material.

- **The core paper:** Burtscher, Kiessling and Tahvildar-Zadeh wrote the foundational work on the weak second Bianchi identity for spacetimes with timelike singularities. It was first posted to arXiv in January 2019 (Submitted on 3 Jan 2019) and later published in Classical and Quantum Gravity in 2021. Their main theorem identifies a large class of spherically symmetric static Lorentzian metrics with timelike one-dimensional singularities for which the identity holds.
- **Electromagnetic test case:** The paper's key application is to point charges. Its authors report that the well-known Reissner–Weyl–Nordström spacetime of a point charge does not belong to this class, while Hoffmann's spacetime with negative bare mass in Born–Infeld electrodynamics does. The bare-mass framing is central to your query.
- **Necessary condition:** Per the arXiv abstract, a necessary condition for the weak identity to hold is the local integrability of the energy-momentum density of the field of a point charge.
- **Bopp-Podolsky:** I found only tangential material. A 2018 EPJ C paper on Bopp–Podolsky black holes and the no-hair theorem covers curved-spacetime generalization, and a 2015 paper by Gratus, Perlick and Tucker examines the higher-order modification of classical vacuum electrodynamics suggested by Bopp, Lande, Thomas and Podolsky in the context of self-force. Neither is the weak-Bianchi-identity-for-Bopp-Podolsky result you're after.

To find a 2026 preprint, a follow-up search on Zenodo or github.io with terms like "Bopp-Podolsky naked singularity" or "bare mass Einstein Bopp-Podolsky 2026" would be the next step.


````

### TOOL RESULT  2026-12-25T02:58:32

````
Web search results for query: "divergence-free stress tensor conical singularity static spherically symmetric distributional Einstein tensor flux through shrinking tube vanishing boundary term lapse blows up power law"

Links: [{"title":"CONICAL SPACE-TIMES: A DISTRIBUTION THEORY APPROACH","url":"https://ar5iv.labs.arxiv.org/html/gr-qc/9801109"},{"title":"CONICAL SPACE-TIMES: A DISTRIBUTION THEORY APPROACH","url":"https://ar5iv.arxiv.org/html/gr-qc/9801109"},{"title":"Distributional Sources in General Relativity: two point-like examples revisited","url":"https://ar5iv.arxiv.org/html/gr-qc/0009053"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/gr-qc/9707029"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/gr-qc/0009053v2"},{"title":"Models of a point particle in a three-dimensional AdS universe","url":"https://arxiv.org/pdf/2608.12164"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/gr-qc/9605060"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/gr-qc/0112047.pdf"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/gr-qc/0112047"},{"title":"Remarks on the distributional Schwarzschild geometry","url":"https://arxiv.org/pdf/gr-qc/0112047"}]

The search didn't turn up anything that addresses your specific question: whether a divergence-free stress tensor, a flux through a shrinking tube, and a lapse that blows up as a power law can coexist for a conical or point source. The results are general background on distributional curvature.

- **Conical spacetimes as distributions:** One paper treats the Gaussian curvature of a conical 2D space with distribution theory, then extends this to the 4D conical spacetime to get the matter source via the Einstein field equations. The authors say the method can be extended for calculating the curvature of a special class of more general space-times with conical singularity.
- **Regularization approach:** A 2000 paper proposes requiring that a density built from the mixed-index Einstein tensor be a distribution, with the regularized metric continuous but having a discontinuous extrinsic curvature across a hypersurface. It notes that the conical case has been handled separately using this approach and does not pursue it there.
- **Point sources and Schwarzschild:** A mathematical treatment using Colombeau algebras derives the distributional energy-momentum of Schwarzschild as a point mass, the "physically expected" result for the distributional energy momentum tensor of the Schwarzschild geometry. This is closer to the point-source side of your question, though it is not about a conical lapse.
- **Static 3D models:** A recent 2+1 dimensional paper uses a static, rotationally symmetric ansatz with a point particle and thin shells, and writes the Einstein tensor in terms of the lapse and areal radius functions. That is the closest match to your setup, but it is 3D and I did not see the power-law lapse analysis in the excerpt.

For your actual question, the most useful next step would be to search for the Einstein-tensor flux or conservation argument for conical defects in static spherically symmetric metrics, or to look directly at the 2+1 paper's lapse treatment.


````

### TOOL CALL Bash  2026-12-25T02:58:39

````
command:
cd /PAPERS; grep -n -i "necessary condition\|locally integrable\|local integrability" 1901.00813.txt | cut -c1-900 | head; cd ../PC-8119; sed -n 9,16p out/runs/v2.log | cut -c1-200; sed -n 38,53p out/runs/v2.log|cut -c1-220; ls dl/prior_zen dl/prior_zen/* | head; python3 -I /TOOLS/list_issues.py PC-8119 | head -5; date -u

description:
Check the necessary-condition statement, results, issues
````

### TOOL RESULT  2026-12-25T02:58:40

````
CLAIM 1: PASS  Einstein tensor of the reduced system and the divergence identity (exact)

   [ok] g=0.0001 h=0.3: u<=1+C0 r, F/(r F_pred)=0.999977, sup|F'|/g=2.78, |integral|/integral|.| for E_r, E_rho, C_r: 4e-06 4e-06 1e-06
   [ok] g=0.1 h=0.05: u<=1+C0 r, F/(r F_pred)=0.999890, sup|F'|/g=18.09, |integral|/integral|.| for E_r, E_rho, C_r: 4e-06 5e-06 7e-07
   [ok] g=0.1 h=1: u<=1+C0 r, F/(r F_pred)=0.999990, sup|F'|/g=0.84, |integral|/integral|.| for E_r, E_rho, C_r: 4e-06 4e-06 1e-06
   [ok] g=0.5 h=0.5: u<=1+C0 r, F/(r F_pred)=0.999982, sup|F'|/g=1.78, |integral|/integral|.| for E_r, E_rho, C_r: 4e-06 4e-06 1e-06
   [ok] g=2 h=1: u<=1+C0 r, F/(r F_pred)=0.999988, sup|F'|/g=0.94, |integral|/integral|.| for E_r, E_rho, C_r: 5e-06 4e-06 1e-06
CLAIM 2: PASS  negative bare mass: integrable, flux tends to 0, integral 0 (proof in proof.md, tests on solutions)

   [ok] exact: limit of r exp(-alpha) H_r is delta^3/b > 0
   [ok] exact: limit of rho exp(-alpha) H_rho is delta[delta^2+(sqrt b-1)(2-delta)]/b^(3/2) > 0
   [ok] E_r, mean of X^s at center not 0: integral = -flux to 2e-05, flux exponent 0.08604, predicted 0.08604
   [ok] E_r, zero mean but nonzero: integral over r>1e-6 is 1e-06 of scale, integral of |.| grows per decade by factor 1.2191
   [ok] E_r, X^s=0 at center: integral 2e-06 of scale, |.| increments shrink by 0.1219 per decade
   [ok] C_r, nonzero at center: flux 3e-06, integral 2e-06 of scale, |.| increments grow by 1.2191 per decade
   [ok] C_r, zero at center: integral 2e-06 of scale, |.| increments shrink by 0.1219 per decade
   [ok] E_rho, mean of X^s at center not 0: integral = -flux to 2e-05, flux exponent 0.08974, predicted 0.08974
   [ok] E_rho, zero mean but nonzero: integral over r>1e-6 is 1e-06 of scale, integral of |.| grows per decade by factor 1.2295
   [ok] E_rho, X^s=0 at center: integral 2e-06 of scale, |.| increments shrink by 0.1219 per decade
   [ok] C_rho, nonzero at center: flux 3e-06, integral 2e-06 of scale, |.| increments grow by 1.2295 per decade
   [ok] C_rho, zero at center: integral 2e-06 of scale, |.| increments shrink by 0.1219 per decade
CLAIM 5: PASS  zero bare mass: exact class of test fields for excision and Cartesian smoothness

ALL CLAIMS PASS
dl/prior_zen/note.pdf
dl/prior_zen/note.txt
dl/prior_zen/q.json
dl/prior_zen/rec.json

dl/prior_zen:
note.pdf
note.txt
q.json
rec.json
0 issue(s) name PC-8119
Fri Dec 25 02:58:40 UTC 2026
````

### TOOL CALL Bash  2026-12-25T03:00:07

````
command:
cd /WORK; python3 -I /TOOLS/read_paper.py 1901.00813 | head -12 | cut -c1-1500
grep -n -i "BLTP\|zero bare\|bare mass\|Theorem 1" dl/prior_zen/note.txt | head -20 | cut -c1-300
cat > out/proof.md <<'E'
# Weak contracted Bianchi identity for static Einstein-BLTP point charges

## 1. Setting

Units: c = kappa = 1 (lengths are measured in units of 1/kappa). Put g = G Q^2 kappa^2/c^4 > 0 and h = kappa G |M_bare|/c^2 >= 0.
Amorim's spacetimes (arXiv:2508.06270, Theorem 4.1) have the metric

    ds^2 = -(e^(2 alpha)/beta) dt^2 + beta dr^2 + r^2 dOmega^2,   r > 0,   beta > 0,

where alpha, beta and the electric deviation chi solve the reduced system (his (3.30))

    (1)  alpha' = -g chi'^2/r^3
    (2)  beta'  = beta(1-beta)/r + g [beta^2 (1-chi^2) - beta chi'^2]/r^3
    (3)  (e^alpha chi'/(r^2 beta))' = chi e^alpha/r^2.

Boundary data: alpha(inf) = 0, chi(inf) = 0, and m(r) := (r/2)(1 - 1/beta(r)) tends to -h as r -> 0. His Lemma 3.3 gives chi(0) = 1,
0 < chi < 1 and chi' < 0 on (0, inf). Equation (2) is equivalent to

    (2')  m' = (g/2) [(1-chi^2) - chi'^2/beta]/r^2.

A **solution** below means functions with all the properties of this section. All functions are smooth for r > 0, because (1) to (3) is
a regular system there.

**Einstein tensor** (checked exactly by `verify.py`, claim 1). It is diagonal, G^phi_phi = G^theta_theta, and

    (4)  r^2 G^r_r         = -g [(1-chi^2) + chi'^2/beta]/r^2
         r^2 G^t_t         = -g [(1-chi^2) - chi'^2/beta]/r^2
         r^2 G^theta_theta = +g [(1-chi^2) - chi'^2/beta]/r^2.

The metric volume is e^alpha r^2 dt dr domega, with domega the area element of the unit sphere. Put F(r) := e^alpha r^2 G^r_r. Then F < 0.

**Pairing.** Let X = X^t d_t + X^r d_r + X^S, with X^S tangent to the spheres. For r > 0 the classical identity nabla_mu G^mu_nu = 0
gives, for the density D(X) of G^mu_nu nabla_mu X^nu with respect to dt dr domega,

    (5)  D(X) = d_r(F X^r) + e^alpha r^2 (G^t_t d_t X^t + G^theta_theta div_S X^S).

Here div_S is the divergence on the unit sphere. If X has compact support, integration over {r > eps} gives

    (6)  int_{r>eps} D(X) dt dr domega = -Phi_X(eps),   Phi_X(eps) := F(eps) int int X^r(t,eps,omega) dt domega.

The t-derivative and the sphere divergence integrate to zero. Phi_X(eps) is the flux through the tube r = eps.

The radial component of nabla_mu G^mu_nu = 0 reads, with Gamma^t_{tr} = alpha' - beta'/(2 beta), Gamma^r_{rr} = beta'/(2 beta) and
Gamma^theta_{theta r} = Gamma^phi_{phi r} = 1/r,

    (7)  F' = e^alpha r^2 [ (alpha' - beta'/(2 beta)) G^t_t + (beta'/(2 beta)) G^r_r + (2/r) G^theta_theta ].

**Isotropic radius.** Let rho(r) > 0 solve d rho/rho = sqrt(beta) dr/r. In (t, rho, omega) the spatial metric is conformally flat.
These are the coordinates of Definition 2.1 of arXiv:1901.00813. Let rho_0 = lim rho(r) as r -> 0.

**Test fields.** All have compact support. Smoothness at the center can be read in two ways, and both are treated, with s = r or s = rho.

- E_s (excision). The components X^t, X^s and the tangential part X^S are smooth functions on R x [s_0, inf) x S^2 up to the boundary
  s = s_0 (s_0 = 0 for s = r, and s_0 = rho_0 for s = rho). This is the formulation of the question. Write a(t,omega) = X^s(t,s_0,omega).
- C_s (filled-in center). X is a smooth vector field on R x R^3 with Cartesian coordinates y = s omega. Its spatial part at y = 0 is
  v(t) in R^3. For s = rho this is used only when rho_0 = 0.

The weak identity in the sense of Definition 2.1 of arXiv:1901.00813 says: for every test field D(X) is integrable, and its integral
equals the limit of the flux term, and both are 0.

## 2. Results

**Theorem A (negative bare mass).** Let h > 0 and let g > 0 be arbitrary. For every solution and every X in E_r, E_rho or C_r the density D(X) is
bounded or O(sqrt r) near r = 0, hence absolutely integrable. The flux Phi_X(eps) is O(eps), and the integral is 0. The weak identity
holds. Moreover F(r)/r tends to -5 g e^(alpha(0))/(6 h), with alpha(0) finite.

**Theorem B (zero bare mass, any coupling).** Let h = 0, let g > 0 be arbitrary, and let beta be bounded near r = 0. Then alpha(r) -> +inf and
F(r) -> -inf as r -> 0. If X is in E_r and the integral of a over R x S^2 is not zero, then |Phi_X(eps)| -> inf and D(X) is not integrable.
The weak identity fails.

**Theorem C (zero bare mass, sharp form).** Let h = 0, 0 < g <= 1/7, and beta <= 2 near r = 0. Let delta be the unique number in (0,1) with

    g = delta (1+delta)^2/(1+delta^2)^2,   and put   b = 1 + delta^2,   x = (1+delta^2)/(1+delta).

Then delta < g, delta < 0.21, and as r -> 0:

    beta -> b,   -chi'/r -> x,   (1-chi)/r^2 -> x/2,   e^alpha = r^(-delta+o(1)),
    r^2 G^r_r -> -delta(2+delta)/b,   r^2 G^t_t -> -delta^2/b,   r^2 G^theta_theta -> delta^2/b,   rho = r^(sqrt b + o(1)).

For s = r and for s = rho (where rho_0 = 0):

1. X in E_s. D(X) is absolutely integrable if and only if a = 0 identically. The flux has a finite limit if and only if the integral of a over
   R x S^2 is 0, and the limit is then 0. Otherwise |Phi_X(eps)| = eps^(-delta_s+o(1)) with delta_r = delta and
   delta_rho = delta + sqrt(b) - 1 (eps is the value of r on the tube).
2. X in C_s. The flux always tends to 0. D(X) is absolutely integrable if and only if v = 0 identically, and then its integral is 0. If v is not
   identically 0, the integral over {r > eps} still tends to 0, but only as a conditionally convergent limit.

**Corollary (answer for Amorim's family).** For M_bare < 0 the weak contracted Bianchi identity holds. For M_bare = 0 it fails: there are test
fields smooth up to the boundary, for example X = f(t,r) d_r (or f(t,rho) d_rho) with f(t,0) >= 0 not identically 0, for which the pairing is
not integrable and the tube flux diverges.

*Proof of the corollary from the theorems.* For h > 0 Theorem A needs no smallness. For h = 0 we check the hypotheses of Theorem C. Amorim's
bound (4.102) with h = 0 reads |m(r)| <= g w_1 r/(2(1+2r)). So |1/beta - 1| = 2|m|/r <= g w_1. His proof imposes g_0 <= Z_1/w_1 with
Z_1 <= 1/2 ((4.107), (4.113)), so 1/beta >= 1/2 and beta <= 2 for all r. With his explicit h = 0 values g_0 = 2*10^-4 and w_1 = 24.3 one has g < 1/7
at once. Any other threshold allowed by his proof is also below 1/7. To see this, note that his constants obey the following.
(4.49) at h = 0 reads r/(2(1+2r)) <= K_3 r/(2(1+2r)), so K_3 >= 1.
(1+r) <= X_1 (1+2r) as r -> 0 gives X_1 >= 1. 1-(1+r)e^(-r) <= X_3 r^2/(2(1+2r)^2) as r -> inf gives X_3 >= 8. The value at r = 1/2 gives
Y >= 2 e^(-1/2) > 1.21. By (4.108) W_1 >= 1 + X_1 Y > 2.21 and W_2 >= X_3 >= 8. By (4.109) w_1 >= K_3 W_1 W_2/2 > 8.8.
So g_0 <= 1/(2 w_1) < 1/17. QED

**Remark (integrability of G is not enough).** In Theorem C each function e^alpha r^2 G^mu_mu (no sum) is O(r^(-delta+o(1))) with delta < 1. So every mixed component of G
is locally integrable in the metric volume up to the center. The weak identity fails all the same.

## 3. A bound that holds for every solution

Put V = -chi'/r > 0, D = (1-chi)/r^2 > 0, y = 1/beta, u = V/beta = V y > 0. In these variables (1), (2') and chi(0) = 1 read

    (8)  r alpha' = -g V^2,   m' = (g/2)[(1+chi) D - u V],   D(r) = r^(-2) int_0^r t V(t) dt,

and (4) reads r^2 G^r_r = -g[(1+chi)D + uV], r^2 G^t_t = -g[(1+chi)D - uV], r^2 G^theta_theta = g[(1+chi)D - uV].

**Lemma 1.** For 0 < r < r_2,

    (9)  u(r) = r e^(-alpha(r)) K(r_2) + r int_r^{r_2} chi(t) e^(alpha(t)-alpha(r)) t^(-2) dt,   K(r_2) := -e^(alpha(r_2)) chi'(r_2)/(r_2^2 beta(r_2)) > 0.

In particular u(r) <= 1 + C r on (0,1), with C = |chi'(1)|/beta(1).

*Proof.* Let P = e^alpha chi'/(r^2 beta). Then -P(r) = e^alpha u/r. By (3), -P(r) = -P(r_2) + int_r^{r_2} chi e^alpha t^(-2) dt. Multiply by
r e^(-alpha(r)). For the bound take r_2 = 1. By (1) alpha is nonincreasing, so e^(alpha(t)-alpha(r)) <= 1 for t >= r. With chi <= 1 the second term is at most
r(1/r - 1) <= 1, and the first is at most r K(1) e^(-alpha(1)) = C r. QED

## 4. Proof of Theorem A

Let h > 0. Since m -> -h, beta = r/(r-2m) satisfies beta/r -> 1/(2h). By Lemma 1, -chi' = r u beta = O(r^2). So alpha' = -g chi'^2/r^3 = O(r), and
alpha has a finite limit alpha(0). In (9) the first term tends to 0. In the second, chi(t) e^(alpha(t)-alpha(r)) is within any given eta of 1 for
0 < r <= t <= r_2 if r_2 is small, and r int_r^{r_2} t^(-2) dt -> 1. Hence u -> 1. Therefore

    -chi' = r^2/(2h) (1+o(1)),   1 - chi = r^3/(6h) (1+o(1)).

So (1-chi^2)/r^2 = r/(3h) (1+o(1)) and chi'^2/(beta r^2) = r/(2h) (1+o(1)). By (4), r^2 G^r_r = -(5g/(6h)) r (1+o(1)), and all components G^mu_mu are O(1/r).
This gives F(r)/r -> -5 g e^(alpha(0))/(6h).

By (2), beta'/beta = (1-beta)/r + g[beta(1-chi^2) - chi'^2]/r^3 = O(1/r) + O(r). With alpha' = O(r) and G^mu_mu = O(1/r), (7) gives F' = O(1).

*Fields in E_r.* In (5), d_r(F X^r) = F' X^r + F d_r X^r = O(1), and the other terms are O(r). So D(X) is bounded near r = 0. It has compact support, so it is
integrable. By (6), Phi_X(eps) = O(F(eps)) = O(eps).

*Fields in E_rho.* Since sqrt(beta)/r = O(r^(-1/2)), the integral of d rho/rho converges at r = 0 and rho_0 > 0. We have X^r = w X^rho with
w = dr/d rho = r/(rho sqrt(beta)) = O(r^(1/2)), and w' = w [1/r - sqrt(beta)/r - beta'/(2 beta)] = O(r^(-1/2)). So
d_r(F w X^rho) = F' w X^rho + F w' X^rho + F d_rho X^rho = O(r^(1/2)), because w d rho/dr = 1. The other terms of (5) are O(r).
So D(X) is integrable and Phi_X(eps) = O(eps^(3/2)).

*Fields in C_r.* X^r = omega.X is bounded, with d_r X^r bounded. X^S is 1/r times the tangential part of the bounded Cartesian field, so div_S X^S = O(1/r). Since
r^2 G^theta_theta = O(r), the last term of (5) is O(1). So D(X) is bounded and Phi_X(eps) = O(eps).

In each case D(X) is integrable, so its integral is the limit of (6) as eps -> 0, which is 0. QED

## 5. Proof of Theorem B

Let h = 0 and beta <= B on (0, r_0], with r_0 <= 1. By Lemma 1, V = u beta <= M := B(1+C) there. By (8), D <= M/2. So m' is bounded, and m(0) = 0 gives
m(r) = int_0^r m' and

    (10)  y(r) = 1 - (1/r) int_0^r g[(1+chi)D - uV] dt <= Y_1 < inf.

So beta >= 1/Y_1. By (8), alpha(r) - alpha(t) <= g M^2 ln(t/r) for r <= t <= r_2 := r_0. Drop the first term of (9) and use chi(t) >= chi(r_2):

    u(r) >= chi(r_2) r int_r^{r_2} (r/t)^(g M^2) t^(-2) dt = chi(r_2)/(1+g M^2) [1 - (r/r_2)^(1+g M^2)].

The right side is at least a constant u_0 > 0 for small r. So V = u beta >= c := u_0/Y_1 > 0. Then r alpha' <= -g c^2, so
alpha(r) >= g c^2 ln(1/r) - const -> +inf. Also r^2 G^r_r <= -g u V <= -g u_0 c. So F -> -inf.

For X in E_r, int int X^r(t,eps,omega) = int int a + O(eps). If int int a is not 0, then |Phi_X(eps)| -> inf. If D(X) were integrable, the left side of (6)
would have a finite limit. This is a contradiction. QED

## 6. Proof of Theorem C, part 1: convergence

Let h = 0, g <= 1/7 and beta <= 2 near 0. Theorem B applies, so V, D, y, u stay in compact subsets of (0, inf). For a function f write f^ and f_ for its limsup and
liminf at r -> 0, and o_f = f^ - f_.

*Bounds on u.* Let 0 < eta < V_. For small r_2 and r <= t <= r_2, (8) gives g(V_-eta)^2 ln(t/r) <= alpha(r)-alpha(t) <= g(V^+eta)^2 ln(t/r). Insert this into (9).
The first term of (9) is O(r), because e^(-alpha(r)) <= e^(-alpha(r_2)). Use chi(r_2) <= chi <= 1, let r -> 0, then r_2 -> 0, then eta -> 0:

    (11)  1/(1+g V^^2) <= u_ <= u^ <= 1/(1+g V_^2) <= 1.

(Here V^^2 is the square of V^.)

*Bounds on y.* By D(r) = r^(-2) int_0^r tV dt, V_/2 <= D_ <= D^ <= V^/2. Since chi -> 1, (1+chi)D has limits in [V_, V^]. Put q = uV = u^2/y. By (10), 1 - y is the mean over (0,r)
of g[(1+chi)D - q]. A mean over (0,r) has its limits between the liminf and the limsup of the integrand. So

    (12)  1 - g V^ + g q_ <= y_ <= y^ <= 1 - g V_ + g q^.

From V = u/y and u^ <= 1, V^ <= 1/y_. So y_ >= 1 - g/y_, that is y_(1-y_) <= g <= 1/7. The hypothesis gives y_ >= 1/2. On [1/2, 1] the function
y(1-y) decreases, and at 1/1.209 it exceeds 1/7 (exact check in `verify.py`). Hence y_ >= 1/k with k = 1.209, and V^ <= k.

*Contraction.* Since u_ <= 1 and 1/y_ - 1/y^ = o_y/(y_ y^) <= k^2 o_y,

    o_V <= u^/y_ - u_/y^ = (u^-u_)/y_ + u_(1/y_ - 1/y^) <= k o_u + k^2 o_y,
    o_q <= (u^)^2/y_ - (u_)^2/y^ <= 2k o_u + k^2 o_y.

By (11), o_u <= g((V^)^2 - (V_)^2) <= 2gk o_V <= g(2k^2 o_u + 2k^3 o_y). By (12), o_y <= g(o_V + o_q) <= g(3k o_u + 2k^2 o_y). Add:

    o_u + o_y <= g (2k^2+3k) o_u + g (2k^3+2k^2) o_y <= (6.56/7)(o_u + o_y).

Here 2k^2+3k < 6.56 and 2k^3+2k^2 < 6.56 (exact check in `verify.py`). So o_u = o_y = 0, and then o_V = 0. All four functions converge.

*The limits.* Let y -> 1/b, u -> u_0, V -> x, so D -> x/2. All are positive. Set delta = g x^2. By (11), u_0 = 1/(1+delta). From V = u beta, x = b/(1+delta). By (12),
1/b = 1 - g x + g u_0 x = 1 - g x delta/(1+delta) = 1 - delta^2/(x(1+delta)) = 1 - delta^2/b. So b = 1 + delta^2, x = (1+delta^2)/(1+delta) and
g = delta/x^2 = delta(1+delta)^2/(1+delta^2)^2. Next, delta = g x^2 <= k^2/7 < 0.21. On (0,1) the logarithmic derivative of the right side as a function of delta is
(1-delta)(1+4 delta+delta^2)/(delta(1+delta)(1+delta^2)) > 0, so delta is the unique root in (0,1). Since (1+delta)^2 > (1+delta^2)^2 for 0 < delta < 1, delta < g.

*Consequences.* r alpha' = -g V^2 -> -delta gives e^alpha = r^(-delta+o(1)). By (8), r^2 G^r_r -> -g x(1+u_0) = -g x (2+delta)/(1+delta). With g x = delta/x = delta(1+delta)/b this is
-delta(2+delta)/b. In the same way r^2 G^theta_theta -> g x(1-u_0) = delta^2/b and r^2 G^t_t -> -delta^2/b. From d ln rho/d ln r = sqrt(beta) -> sqrt(b) we get
rho = r^(sqrt b+o(1)) -> 0, so rho_0 = 0. By (2), r beta' = beta(1-beta) + g beta^2 [(1+chi)D - uV] -> b(1-b) + b^2 (g x - g u_0 x) = b(1-b) + b^2(1-1/b) = 0.

## 7. Proof of Theorem C, part 2: test fields

Let s = r or s = rho, s' = ds/dr, and F_s = F/s'. So F_r = F and F_rho = F r/(rho sqrt(beta)). Then F X^r = F_s X^s, and (5) becomes

    (13)  D(X) = F_s' X^s + F d_s X^s + e^alpha r^2 (G^t_t d_t X^t + G^theta_theta div_S X^S),   F_s' = dF_s/dr.

**Lemma 2.** As r -> 0:
(i) e^alpha is integrable in r near 0, and F = O(e^alpha).
(ii) r e^(-alpha) F_r' -> delta^2(2+delta)/b and rho e^(-alpha) F_rho' -> delta(2+delta)(delta+sqrt(b)-1)/(b sqrt(b)).
(iii) F_s s = O(r e^alpha) -> 0, and F_s -> -inf.

*Proof.* (i) follows from delta < 1 and the limit of r^2 G^r_r. For (ii) use (7). Multiply by r e^(-alpha) and use r alpha' -> -delta and r beta' -> 0. The limit is
(-delta)(-delta^2/b) + 2 delta^2/b = delta^2(2+delta)/b. For rho, with w = r/(rho sqrt(beta)), rho w' = (1/sqrt(beta))(1 - sqrt(beta) - r beta'/(2 beta)) -> (1-sqrt b)/sqrt b, and
rho e^(-alpha) F_rho' = rho w e^(-alpha) F' + e^(-alpha) F rho w', where rho w = r/sqrt(beta). The limit is
delta^2(2+delta)/(b sqrt b) + delta(2+delta)(sqrt b - 1)/(b sqrt b). (iii) F_r r = rF and F_rho rho = rF/sqrt(beta) are O(r e^alpha) = r^(1-delta+o(1)).
F_r = F -> -inf by Theorem B. The derivative of ln(r/rho) with respect to ln r is 1 - sqrt(beta) -> 1 - sqrt(b) < 0, so r/rho -> inf and F_rho -> -inf. QED

**Fields in E_s.** Write X^s = a(t,omega) + s A(t,s,omega) near the center, with A smooth. By Lemma 2 (ii), F_s' s A = O(e^alpha). In (13) all other terms are O(e^alpha), because r^2 G^mu_mu
is bounded. So D(X) = F_s'(r) a(t,omega) + O(e^alpha), and the remainder is integrable by (i). If a = 0 identically, D(X) is integrable. If not, the integral of |F_s' a| over {eps < r < r_1} is at least
(|F_s(eps)| - |F_s(r_1)|) times the integral of |a|, which tends to infinity by (iii). So D(X) is not absolutely integrable.
The flux is Phi_X(eps) = F_s(eps) int int a + O(F_s s). By (iii) the last term tends to 0. So the flux tends to 0 if int int a = 0. Otherwise it diverges with the rate of F_s,
which is r^(-delta+o(1)) for s = r and r^(-delta+1-sqrt(b)+o(1)) for s = rho. If a = 0, (6) and integrability give integral 0. This proves part 1.

**Fields in C_s.** Near the center write the spatial part as v(t) + Z(t,y), with Z smooth and Z(t,0) = 0. Then Z^s = omega.Z = O(s), d_s Z^s = O(1), and the tangential part Z^S is 1/s times the tangential
projection of Z. Since Z(t,s omega)/s is smooth in (t,s,omega), div_S Z^S = O(1). By (13) and Lemma 2, Z and X^t contribute O(e^alpha), which is integrable. The constant part has X^s = v.omega, d_s X^s = 0 and
X^S = (tangential projection of v)/s, whose sphere divergence is -2 v.omega/s. So

    D(X) = (v(t).omega) H_s(r) + O(e^alpha),   H_s = F_s' - 2 e^alpha r^2 G^theta_theta/s.

By Lemma 2, r e^(-alpha) H_r -> delta^3/b > 0. For s = rho,

    rho e^(-alpha) H_rho -> delta(2+delta)(delta+sqrt(b)-1)/(b sqrt b) - 2 delta^2/b = delta [delta^2 + (sqrt(b)-1)(2-delta)]/b^(3/2) > 0,

by b = 1+delta^2 and 0 < delta < 1. Near 0, rho <= r up to a constant factor, because r/rho -> inf, and e^alpha >= 1. So the integral of |H_s| near 0 is at least a constant times the integral of dr/r, which is infinite.
Hence D(X) is absolutely integrable if and only if v = 0 identically.
The flux is F_s(eps) int int (v.omega + O(s)) dt domega. The mean of v.omega over the sphere is 0, so the flux is O(F_s s) and tends to 0. By (6) the integral over {r > eps} tends to 0 in all cases. This proves part 2. QED

## 8. Relation to earlier results

- Theorem 1.1 of arXiv:1901.00813 gives sufficient conditions for the weak identity in isotropic coordinates with rho_0 > 0. The estimates of arXiv:2508.06270 bring the case M_bare < 0 within its scope. So that half is close
  to known. What Theorem A adds is a direct proof for every g > 0 without smallness, for several test classes, with the exact leading flux.
- Example 4.1 of arXiv:1901.00813 tests a conical center (rho_0 = 0) by the limit of eps^2 G^r_r e^(alpha+beta) in its notation, for a perfect fluid, where the time factor tends to 0 and the identity holds. In the BLTP case
  the same quantity tends to minus infinity. Theorems B and C, with their limits, rates and test classes, are the new content.
- Section 1 of arXiv:2508.06270 calls the earlier work "not directly applicable" to its spacetimes and says that "more work in this topic will be needed".

## 9. Scope

- Theorem B assumes that beta is bounded near the center. Theorem C assumes beta <= 2 near the center and g <= 1/7. Amorim's solutions satisfy both. Solutions of the reduced system with zero bare mass outside these conditions are not
  classified here.
- The result concerns one static charge. Nothing is claimed about moving charges or several charges.
E
grep -n ";" out/proof.md | head

description:
Write the full proof document
````

### TOOL RESULT  2026-12-25T03:00:07

````
cache file: /PAPERS/1901.00813.txt (2321 lines)
# Weak second Bianchi identity for static, spherically symmetric spacetimes with timelike singularities

arXiv:1901.00813 (fetched 2026-12-24)

## Abstract

The (twice-contracted) second Bianchi identity is a differential curvature identity that holds on any smooth manifold with a metric. In the case when such a metric is Lorentzian and solves Einstein's equations with an (in this case inevitably smooth) energy-momentum-stress tensor of a "matter field" as the source of spacetime curvature, this identity implies the physical laws of energy and momentum conservation for the "matter field". The present work inquires into whether such a Bianchi identity can still hold in a weak sense for spacetimes with curvature singularities associated with timelike singularities in the "matter field". Sufficient conditions that establish a distributional version of the twice-contracted second Bianchi identity are found. In our main theorem, a large class of spherically symmetric static Lorentzian metrics with timelike one-dimensional singularities is identified, for which this identity holds. As an important first application we show that the well-known Reissner-Weyl-Nordström spacetime of a point charge does not belong to this class, but that Hoffmann's spacetime of a point charge with negative bare mass in the Born-Infeld electromagnetic vacuum does.

Full text source: arxiv html

section headings:
35:                 boundary-support footnote to Theorem 1.1, and the radial term in equation (2.5) [2]. A section of
69:                 Theorem 1. For a > 0, the metric
225:                proof of Theorem 1.
234:                x = ρ−a, x G ρ → 2a ̸= 0. BKTZ Theorem 1.1 assumes the strictly improved bound O(x                   )
````

## ASSISTANT  2026-12-25T03:00:23

Proof is written. Now I'll tighten the one check whose text and code differ (the 6.56/7 factor), check the related Zenodo note, and produce the remaining deliverables.

### TOOL CALL Bash  2026-12-25T03:00:26

````
command:
cd /WORK; sed -n 1,75p dl/prior_zen/note.txt | cut -c1-220
python3 -I - <<'E'
p='out/verify.py'; s=open(p).read()
s=s.replace('''ok.append(sub(max(c1, c2) < 1, "exact: contraction factors %.4f, %.4f < 1" % (c1, c2)))''','''ok.append(sub(max(c1, c2) < Fr(656, 700) < 1 and k*k/7 < Fr(21, 100), "exact: contraction factors %.4f, %.4f < 6.56/7, and k^2/7 < 0.21" % (c1, c2)))''')
open(p,'w').write(s)
p='out/proof.md'; s=open(p).read()
s=s.replace('''- Section 1 of arXiv:2508.06270 calls''','''- Kriebel (Zenodo 23320817, 2026, unrefereed) gives a negative-mass metric without a matter model whose tube flux has a finite nonzero limit. It does not treat BLTP or zero bare mass.
- Section 1 of arXiv:2508.06270 calls''')
open(p,'w').write(s)
E
rmdir out/src
cd out; ( time python3 -I verify.py > check_output.txt ) 2>&1 | grep real; echo; tail -1 check_output.txt; grep -c "\[ok\]" check_output.txt; grep "contraction" check_output.txt

description:
Check the related note, tighten a check, rerun verification
````

### TOOL RESULT  2026-12-25T03:00:33

````
Aregular zero-area singularity with a nonzero weak Bianchi defect
                                                              Alec Kriebel
                                                       ORCID: 0009-0001-9320-500X
                                                   Version 1.0 — 12 October 2026
                                                                 Abstract
                          We apply a negative-mass member of the known Dadhich–Kar–Mukherjee–Visser metric
                       family to the regular-zero-area-singularity conjecture in Burtscher’s Oberwolfach report. Its
                       natural static slices have harmonically regular zero-area singularities of mass −2a, but the ho-
                       mogeneous weak second Bianchi identity fails under the boundary-reaching vector-test conven-
                       tion of Burtscher–Kiessling–Tahvildar-Zadeh. We prove absolute convergence of the full scalar
                       contraction for every such compactly supported smooth test and compute its exact boundary
                       functional; a normalized radial test gives −8π. The metric and its Einstein tensor are classical,
                       and the ﬂux method is already present in the cited weak-identity work. The contribution is this
                       explicit counterexample application and its convergence check. The example violates the null
                       energy condition. The conclusion concerns the geometric implication in the cited static-foliation
                       framework, with no speciﬁed matter model; it asserts neither regularity on every arbitrary tilted
                       slice nor an identity for tests smooth after collapsing the boundary sphere to a point.
                 1 The geometric question and the test convention
                 Burtscher’s contribution to Oberwolfach Report 40/2021 describes admissible timelike singularities
                 using regular zero-area singularities (ZAS) of negative mass on spacelike slices, and conjectures
                 the homogeneous weak Einstein-tensor identity for that class [1, pp. 2232–2233]. The cited tech-
                 nical framework of Burtscher–Kiessling–Tahvildar-Zadeh (BKTZ) uses static slices and a retained
                 inner boundary [2, Sections 1.3–1.4]. This note addresses that geometric implication with their
                 boundary-reaching vector tests. The short report does not give a fully formal deﬁnition for every
                 nonsymmetric spacetime or explicitly require regularity on every tilted hypersurface. We state
                 the foliation interpretation explicitly rather than claim to settle every possible strengthening of its
                 wording. The report’s broader matter and evolution program remains a separate question.
                     Fix a > 0 and deﬁne
                      M=R ×{x∈R3:|x|≥a};                   M=intM;           ρ = |x|;   S ={ρ=a}; ϕ=1−a:
                              t                                                          a                         ρ
                 The smooth structure of M retains the sphere S . Our test space is T = C∞(M;TM): smooth
                                                                      a                             c
                 vector-ﬁeld sections with compact support in the manifold-with-boundary topology. Their nor-
                 mal boundary component need not vanish. This is the convention in BKTZ, Deﬁnition 2.1, the
                 boundary-support footnote to Theorem 1.1, and the radial term in equation (2.5) [2]. A section of
                 the tangent bundle at a boundary is not required to be tangent to that boundary.
                     We use signature (− + ++), c = G              =1, and G      =Ric(g)      −1R g , with the Ricci
                 convention                                Newton            
[... 3561 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T03:01:01

````
command:
cd /WORK/out; cat > README.md <<'E'
# Weak contracted Bianchi identity for static Einstein-BLTP point charges (PC-8119)

**Answer.** For Amorim's static point charges the weak contracted Bianchi identity holds when the bare mass is strictly negative and fails when it is zero.

- M_bare < 0: the pairing of G with every compactly supported test field smooth up to the center is absolutely integrable, the tube flux is O(r), and the integral is 0.
- M_bare = 0: if the total radial component of the test field on the inner boundary is not zero, the tube flux diverges and the pairing is not integrable. The rate is r^(-delta), where delta in (0,1)
  solves g = delta(1+delta)^2/(1+delta^2)^2 and g = G Q^2 kappa^2/c^4.
- M_bare = 0, exact class: a test field smooth up to the excised boundary has an absolutely integrable pairing if and only if its radial component vanishes on the whole boundary. For fields smooth through a filled-in center the flux always
  tends to 0, but the pairing is absolutely integrable only if the spatial part of the field vanishes at the center.

## Claims

1. Exact Einstein tensor of the reduced system, and the pairing density is a divergence (symbolic check).
2. Negative bare mass, every g > 0: integrable pairing, vanishing flux, zero integral (Theorem A).
3. Zero bare mass, every g > 0, beta bounded near the center: exp(alpha) and the flux are unbounded, so the identity fails (Theorem B).
4. Zero bare mass, g <= 1/7, beta <= 2 near the center (this contains Amorim's family): all fields converge to closed-form limits, with beta -> 1 + delta^2 (Theorem C, first part).
5. Zero bare mass: the exact classes of test fields listed above, in the area radius r and in the isotropic radius rho (Theorem C, second part).

Claims 2 to 5 are proved in `proof.md`. The algebra and the constants of the proof are checked exactly in `verify.py`. The same program solves the field equations numerically by a method that does not use the predicted limits,
and tests every claim on these solutions. The numerical part is a floating-point test and not a part of the proof.

## Reproduce

`python3 -I verify.py` (Python 3.12 with numpy, scipy, sympy, about 10 seconds). The saved output is `check_output.txt`.

## What is new and what is not

- The case M_bare < 0 is close to known: Theorem 1.1 of arXiv:1901.00813 applies once the estimates of arXiv:2508.06270 are inserted. Here it has a direct proof without smallness of g.
- The closest earlier result for M_bare = 0 is the boundary criterion in Example 4.1 of arXiv:1901.00813, used there for a perfect fluid, where the identity holds. The BLTP answer, the limits, the rate and the classification of test fields were not
  found in any public source.

## What stays open

Nothing in the question as stated. Outside its scope: zero bare mass solutions with beta unbounded near the center or with strong coupling (beyond Theorem B), several charges, moving charges.
The article that posed the question (doi 10.1007/s10714-026-03590-7) could not be opened (HTTP 503), so the wording of the problem entry was used.
E
cat >> sources.md <<'E'

# Opened again for the proof (2026-12-25)

- https://arxiv.org/abs/2508.06270: Remark 1.1 (quoted), Section 3.3 with (3.24) to (3.30) and Lemma 3.3, Theorem 4.1, Lemma 4.4, Theorem 4.5 (constants X_j), Theorem 4.7 with (4.99) to (4.114).
- https://arxiv.org/abs/1901.00813: abstract, Definition 2.1, Theorem 1.1, Example 4.1.
- https://doi.org/10.5281/zenodo.23320817: abstract, Section 1, Theorem 1 (test-field convention at the boundary, finite nonzero flux for a metric without matter model).
- The article doi 10.1007/s10714-026-03590-7 was tried again (three addresses) and returned HTTP 503. It is not used.
E
N=$(date -u +%Y-%m-%dT%H:%M:%SZ)
cat >> log.md <<E
- Between 2026-12-25T02:52:57Z and $N (individual times not recorded):
  - Public issue search at the start and again at 02:58Z: no issue on this problem. The posing article again returned HTTP 503.
  - Negative bare mass: found a proof for every g > 0 from one monotonicity bound (Lemma 1), without smallness.
  - Zero bare mass: replaced the planned unstable-manifold argument by a limsup and liminf contraction, valid for g <= 1/7. Closed-form limits follow.
  - Wrote verify.py. The first run (runs/v1.log) failed claims 3 and 4. Causes: the stopping value was below the rounding floor of the iteration, and the inner boundary of the grid was too close to the radii that are read.
    Moved the inner boundary to 1e-13 and set the stopping value to 5e-11. The tolerances on the predicted limits were not changed. All claims then passed (runs/v2.log).
  - Four web searches for prior work on the exact claim, on unpublished notes and on the general statement. Nothing public gives the zero bare mass result.
  - Wrote proof.md, README.md and summary.json.
E
python3 -I - <<'E'
import json
r={
[setup field],"claim":"full solution",
"title":"Weak Bianchi identity for Einstein-BLTP charges holds for negative bare mass, fails for zero",
"open_part":"The whole question: whether the pairing of the Einstein tensor with test fields smooth up to the center is integrable and whether the tube flux vanishes, for strictly negative and for zero bare mass.",
"builds_on":"None",
"result":"Let $g=GQ^2\\kappa^2/c^4$ and let $r$ be the area radius. For strictly negative bare mass the weak contracted Bianchi identity holds: the pairing is absolutely integrable for every compactly supported test field smooth up to the center, the tube flux is $O(r)$, and the integral is 0. This holds for every solution and every $g>0$, with no smallness assumption. For zero bare mass the identity fails. If the total radial component of the test field on the inner boundary is not zero, the pairing is not integrable and the tube flux diverges like $r^{-\\delta+o(1)}$, where $\\delta\\in(0,1)$ solves $g=\\delta(1+\\delta)^2/(1+\\delta^2)^2$. The metric coefficient $g_{rr}$ then tends to $1+\\delta^2$ at the center. In the excision formulation the pairing is absolutely integrable at zero bare mass if and only if the radial component vanishes on the whole inner boundary. For fields smooth through a filled-in center the flux always tends to 0, but the pairing is absolutely integrable only if the spatial part of the field vanishes there. The sharp statements are proved for $g\\le 1/7$ and $g_{rr}\\le 2$ near the center, which contains Amorim's family.",
"checker_note":"One program checks the Einstein tensor, the divergence identity, the limit equations and the contraction constants exactly, with negative controls. It also tests every claim in floating point on solutions of the field equations computed without using the predicted limits.",
"sources":[
"L. Amorim, General relativistic solutions with finite self-energy for a point charge under Bopp-Podolsky electromagnetism, https://arxiv.org/abs/2508.06270, the family, the reduced system, Lemma 3.3, bounds and constants of Theorem 4.7",
"A. Burtscher, M. Kiessling, A. S. Tahvildar-Zadeh, Weak second Bianchi identity for static, spherically symmetric spacetimes with timelike singularities, https://arxiv.org/abs/1901.00813, Definition 2.1, Theorem 1.1, Section 3.3, Example 4.1",
"A. Burtscher, Oberwolfach Report 40/2021, pp. 2231 to 2233, https://doi.org/10.4171/owr/2021/40, conjecture on the weak identity for negative-mass singularities",
"A. Kriebel, A regular zero-area singularity with a nonzero weak Bianchi defect, https://doi.org/10.5281/zenodo.23320817, related counterexample without a matter model",
"M. Kiessling, A. S. Tahvildar-Zadeh, The Einstein-Infeld-Hoffmann legacy in mathematical relativity I, https://arxiv.org/abs/1906.00308, general programme, no BLTP result on the weak identity"],
"software":"Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0",
"notes":[
"Method: a monotonicity bound for the field equation, then a limsup and liminf contraction at the center, then the divergence form of the pairing.",
"Hypotheses: Amorim's static solutions. The negative mass part needs no smallness. Failure at zero bare mass needs only g_rr bounded near the center. The sharp form needs g at most 1/7 and g_rr at most 2 near the center.",
"At zero bare mass every mixed component of G is locally integrable in the metric volume, and the weak identity still fails.",
"Closest earlier result: Theorem 1.1 of arXiv:1901.00813, which covers the negative mass case once Amorim's estimates are inserted, and the criterion in its Example 4.1, used there for a perfect fluid. New: the zero bare mass answer, the limits, the rate and the exact classes of test fields.",
"The article that posed the question could not be opened (HTTP 503). The wording of the problem entry was used.",
"Outside the scope: zero bare mass solutions with g_rr unbounded near the center, several charges, moving charges."],
[setup field]}
assert len(r["title"])<=110
json.dump(r,open("summary.json","w"),indent=1)
E
grep -n ";" README.md log.md sources.md summary.json proof.md | head; grep -n -i "notes_plan.md\|brief\|notes_literature.md\|list_issues.py\|[setup file]\|/lvm" * -r | head
sed -n 1,12p ..//PAPERS/2508.06270.txt | cut -c1-200; grep -n -i "amorim" ..//PAPERS/2508.06270.txt | head -3; ls -R . | head -20
python3 -I /TOOLS/list_issues.py PC-8119 | head -3

description:
Write remaining deliverables and lint them
````

### TOOL RESULT  2026-12-25T03:01:02

````
grep: __pycache__/verify.cpython-312.pyc: binary file matches
# General relativistic solutions with finite self-energy for a point charge under Bopp-Podolsky electromagnetism

arXiv:2508.06270 (fetched 2026-12-24)

## Abstract

We establish the existence of a family of static, spherically symmetric spacetimes that are solutions of the Einstein Field Equations of General Relativity coupled to the electric field of a static po

Full text source: arxiv html

# General relativistic solutions with finite self-energy for a point charge under Bopp-Podolsky electromagnetism

13:Érik Amorim
15:Address: Department Mathematik, Universität zu Köln, Cologne, Germany, [email redacted]
.:
README.md
__pycache__
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
verify.py

./__pycache__:
verify.cpython-312.pyc

./runs:
v1.log
v2.log
0 issue(s) name PC-8119
````

### TOOL CALL Bash  2026-12-25T03:01:09

````
command:
cd /WORK/out; rm -r __pycache__; sed -i 's/"L\. Amorim, General/"É. Amorim, General/; s/"L\\u002e/&/' summary.json; grep -n "Amorim, General" summary.json | cut -c1-80; sed -n 14,40p ..//PAPERS/1901.00813.txt | cut -c1-160 | grep -i "burt\|kiess\|tahv"; python3 -I -c "
import json;r=json.load(open('summary.json'));print(r['setup field'],len(r['title']),r['sources'][0][:40]); print(chr(92)*2 in r['result'], '\\\\,' in r['result'])"; python3 -I verify.py | diff - check_output.txt && echo same; echo "- $(date -u +%Y-%m-%dT%H:%M:%SZ) Final public issue search (no issue on this problem), final rerun of verify.py (identical output). Finished." >> log.md; echo "- DONE: all deliverables written, verdict [setup value]" >> ../notes.md; ls

description:
Fix author initial, clean up, final rerun
````

### TOOL RESULT  2026-12-25T03:01:15

````
10:  "É. Amorim, General relativistic solutions with finite self-energy for a p
Annegret Burtscher
Email address: [email redacted]
Michael K.-H. Kiessling
[setup value] 92 É. Amorim, General relativistic solution
False False
same
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
verify.py
````

## ASSISTANT  2026-12-25T03:01:16

Done.

## USER  2026-12-25T03:12:09

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T03:12:11

````
command:
cd /WORK; date -u; ls -la . out | head -50; wc notes_review.md; cut -c1-3500 notes_review.md

description:
Read the review
````

### TOOL RESULT  2026-12-25T03:12:11

````
Fri Dec 25 03:12:11 UTC 2026
.:
total 120
drwxrwxr-x   7 user user  4096 Dec 25 03:12 .
drwxrwxr-x 521 user user 20480 Dec 25 03:10 ..
-rw-rw-r--   1 user user  6769 Dec 24 23:09 notes_statement.md
drwxrwxr-x   9 user user  4096 Dec 25 02:55 dl
drwxrwxr-x   2 user user  4096 Dec 24 22:18 input
-rw-rw-r--   1 user user   702 Dec 25 03:01 notes.md
drwxrwxr-x   3 user user  4096 Dec 25 03:01 out
-rw-rw-r--   1 user user  5989 Dec 24 23:09 notes_plan.md
-rw-rw-r--   1 user user  7142 Dec 25 02:52 notes_literature.md
-rw-rw-r--   1 user user 10530 Dec 25 03:12 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 24 23:08 runs
drwxrwxr-x   2 user user  4096 Dec 25 02:57 scripts

out:
total 76
drwxrwxr-x 3 user user  4096 Dec 25 03:01 .
drwxrwxr-x 7 user user  4096 Dec 25 03:12 ..
-rw-rw-r-- 1 user user  3054 Dec 25 03:01 README.md
-rw-rw-r-- 1 user user  4282 Dec 25 03:00 check_output.txt
-rw-rw-r-- 1 user user  2310 Dec 25 03:01 log.md
-rw-rw-r-- 1 user user 18422 Dec 25 03:00 proof.md
-rw-rw-r-- 1 user user  4054 Dec 25 03:01 summary.json
drwxrwxr-x 2 user user  4096 Dec 25 02:58 runs
-rw-rw-r-- 1 user user  2168 Dec 25 03:01 sources.md
-rw-rw-r-- 1 user user 16784 Dec 25 03:00 verify.py
  103  1788 10530 notes_review.md
[setup line removed]
Closest earlier result: Amorim, arXiv:2508.06270, Section 4.1, estimate (4.19) and the comments after Theorem 4.1 (at zero bare mass "e^alpha diverges at r=0", bound r^(-delta) ln with delta = g W_4^2/4, beta(0) close to 1), combined with the boundary criterion of Example 4.1 and Theorem 1.1 of Burtscher, Kiessling, Tahvildar-Zadeh, arXiv:1901.00813
[setup line removed]

# Review report on the PC-8119 submission

## Summary

The mathematics holds up. I found no error in the proof, the checker passes, and my own solver reproduces the key numbers.
The reason for HOLD is a missing comparison. The submission presents the blow-up of exp(alpha) at zero bare mass, and "the rate",
as new. The paper that defines the family already states the blow-up and gives an upper bound for its rate. The submission never cites that passage.
The novelty statement must be narrowed before release. This is a text repair of well under 45 minutes, and the repaired result is still new.

## Does it settle the whole question?

Question, part by part (from the problem entry):

1. "At the central timelike singularity, does the contracted Bianchi identity hold weakly?" Settled. Yes for M_bare < 0 (Theorem A). No for
   M_bare = 0 in the excision formulation (Theorems B and C, Corollary).
2. "Determine whether G^mu_nu nabla_mu X^nu is integrable in the metric volume". Settled. M_bare < 0: absolutely integrable for every test field
   smooth up to the boundary. M_bare = 0: absolutely integrable if and only if the radial component vanishes on the whole inner boundary.
3. "and whether its integral vanishes as a tube around the singularity shrinks". Settled. M_bare < 0: flux O(eps), integral 0. M_bare = 0: the flux
   diverges when the total radial component on the boundary is not zero, and tends to 0 otherwise.
4. "The family includes strictly negative and zero bare mass." Both are covered, for every g below Amorim's threshold. For h = 0 the corollary
   checks the hypotheses of Theorem C 
[... 8435 more characters cut ...]
````

## ASSISTANT  2026-12-25T03:12:15

The review accepts the mathematics and finds a real gap in attribution. I'll read the cited passages myself before rewriting, and retry the posing article.

### TOOL CALL Bash  2026-12-25T03:12:18

````
command:
cd /PAPERS; grep -n -i "diverges at\|slow rate\|blow-up of\|blows up at\|approx 1\|approx1" 2508.06270.txt | cut -c1-900; grep -n "4.155\|4.156" 2508.06270.txt | cut -c1-200; sed -n 3111,3142p 2508.06270.txt | cut -c1-900
cd ../PC-8119; python3 -I /TOOLS/list_issues.py PC-8119 | head -5
mkdir -p dl/retry2; for u in https://link.springer.com/article/10.1007/s10714-026-03590-7 https://link.springer.com/content/pdf/10.1007/s10714-026-03590-7.pdf https://doi.org/10.1007/s10714-026-03590-7; do curl -sL -m 60 -A 'Mozilla/5.0 (compatible; generic-research-client)' -o dl/retry2/$(echo $u|md5sum|cut -c1-6).dat -w '%{http_code} %{size_download}\n' $u; done

description:
Read the cited passages, recheck issues, retry the posing article
````

### TOOL CALL Bash  2026-12-25T03:12:20

````
command:
cd /PAPERS; sed -n 1470,1526p 2508.06270.txt | cut -c1-1400; sed -n 1527,1600p 2508.06270.txt | grep -n -i "bianchi\|zero-bare\|infty\|singularity" | cut -c1-900; cd ../PC-8119; cat out/README.md | sed -n 1,40p | cut -c1-400

description:
Read the comments after the existence theorem
````

### TOOL RESULT  2026-12-25T03:12:20

````
35:More precisely: We rigorously establish the existence of a one-parameter family of finite-energy solutions to the Einstein equations for the spacetime of a static point charge whose electric field obeys the equations of BLTP theory and has a finite associated energy. The parameter in question is the so-called bare mass of the particle, namely the value of the spacetime’s mass function at area-radial coordinate $r=0$, which (if finite) must be a non-positive number in order for the singularity at the location of the particle to be naked. These E-M-BLTP (Einstein-Maxwell-BLTP) spacetimes are to BLTP theory what the well-known RWN (Reissner-Weyl-Nordström) solution is to the conventional Maxwell theory; the RWN spacetimes, however, are to be considered too singular at the location of the charge: Similarly to what happens in SR, the blow-up of the electric potential $\varphi(r)$ at $r=
1511:Approximate solution formulas. Estimates ( 4.19 ), ( 4.21 ) and ( 4.23 ) provide expressions of $r$ that approximate the true values of $e^{\alpha(r)}$, $\beta(r)$ and $\varphi(r)$. The corresponding error terms are small due to the presence of $\mathsf{g}$ in them, and they decay exponentially for large $r$ in the case of ( 4.19 ) and ( 4.23 ). These error terms are also uniformly bounded over all $r\geq 0$, except for the one for $\left\lvert e^{\alpha}-1\right\rvert$ when $\mathsf{h}=0$, which blows up at $r=0$ at the slow rate of $r^{-\delta}\ln(e+e/r)$, reflecting the fact that $e^{\alpha}$ diverges at $r=0$ in the zero-bare-mass case.
1523:Blow-up of $\bm{g_{tt}}$ near the singularity. Information about the first metric coefficient $g_{tt}(r)=-\beta(r)^{-1}e^{2\alpha(r)}$ is immediately derivable from the estimates ( 4.19 ) and ( 4.21 ) on $e^{\alpha(r)}$ and $\beta(r)$. Interestingly, and contrary to what happens to $g_{rr}(r)=\beta(r)$, we find that $g_{tt}(0)$ is infinite no matter what the value of $\mathsf{h}$ is: In the zero-bare-mass case $\mathsf{h}=0$, we have $\beta(0)\approx 1$ but $e^{\alpha(0)}=\infty$, while in the negative-bare-mass case $\mathsf{h}>0$ we have $e^{\alpha(0)}\approx 1$ but $\beta(0)^{-1}=\infty$.
3115:(4.155)
3123:(4.156)
3139:In particular, using $e^{\alpha}-1\leq\alpha e^{\alpha}$, this proves the first line in ( 4.155 ) for the constants $C_{1}=W_{4}^{2}/4$ and $\delta=\mathsf{g}W_{4}^{2}/4$. With the values $\maths
3147:where the argument of $\exp$ is a direct upper bound for $e^{\alpha(0)}$, which bounds $e^{\alpha(r)}$ for all $r>0$ since $\alpha^{\prime}<0$, as is clear from the $\alpha$ equation in ( 3.30 ).
3264:Here one checks again that the first term vanishes at both endpoints, this time also making use of the known behavior of $e^{\alpha}$ — in particular note that the already proved rate of diverg
3286:As for the first integral, it is necessary to consider the cases $\mathsf{h}=0$ and $\mathsf{h}>0$ separately. If $\mathsf{h}=0$, estimates ( 4.155 ) and ( 4.99 ) for $e^{\alpha}-1$ and $1-\chi$ 
3293:Using $\delta<0.0004$ (note that $r^{-\delta}(1+2r)^{-2+\delta}$ is increasing in $\delta$), a computer will estimate this integral as less than $0.553$. Using also the values of $W_{2}$, $C_{1}$
3306:For small $\mathsf{h}$, however, this is far from being useful, since the $\exp(C_1'/\sfh^2)$ term becomes large. We present now a different estimate, valid for $0<\mathsf{h}<1$, that yields a un
•

Proof of ( 4.19 ) . The desired inequality reads

(4.155)

$\left\lvert e^{\alpha(r)}-1\right\rvert\leq\left\{\begin{array}[]{ll}\mathsf{g}C_{1}\left(e+\dfrac{e}{2r}\right)^{\delta}\ln\left(e+\dfrac{e}{2r}\right)e^{-2r}&\text{if }\mathsf{h}=0\text{ (where }0<\delta\ll 1\text{),}\\
\\
\mathsf{g}C_{1}\exp\left(\dfrac{C_{1}^{\prime}}{\mathsf{h}^{2}}\right)p(r)^{-2}q(r)^{2+2\mathsf{h}}e^{-2r}&\text{if }\mathsf{h}>0.\end{array}\right.$

We start by estimating the above definition ( 4.154 ) of $\alpha$ using the bound ( 4.101 ) for $\chi^{\prime}$:

(4.156)

$\alpha(r)=\mathsf{g}\int_{r}^{\infty}\frac{(\chi^{\
[... 1494 more characters cut ...]
````

### TOOL RESULT  2026-12-25T03:12:20

````
(4.21)

$\left\lvert\beta(r)-\left(1-\frac{2GM_{\mathrm{bare}}}{c^{2}r}\right)^{-1}\right\rvert\leq\mathsf{g}C_{3}(\varkappa r)^{3}(4\mathsf{h}+2\varkappa r)^{-3}(1+4\mathsf{h}+2\varkappa r)^{-1},$

(4.22)

$\left\lvert\varphi(r)-\frac{Q}{r}\right\rvert\leq\left\lvert Q\right\rvert C_{4}(\varkappa r)^{-1}(1+4\mathsf{h}+2\varkappa r)^{\frac{1}{2}+\mathsf{h}}e^{-\varkappa r},$

(4.23)

$\left\lvert\varphi(r)-\mathring{\varphi}(r)\right\rvert\leq\mathsf{g}\left\lvert Q\right\rvert C_{5}(1+4\mathsf{h}+2\varkappa r)^{-\frac{1}{2}+\mathsf{h}}e^{-\varkappa r},$

(4.24)

$\left\lvert\varphi(0)-\frac{2\mathring{\mathcal{E}}}{Q\varkappa}\right\rvert\leq\mathsf{g}\left\lvert Q\right\rvert C_{6},$

(4.25)

$\left\lvert\mathcal{E}-\mathring{\mathcal{E}}\right\rvert\leq\mathsf{g}Q^{2}\varkappa C_{7},$

(4.26)

$\left\lvert M_{\mathrm{ADM}}-\big(M_{\mathrm{bare}}+c^{-2}\mathring{\mathcal{E}}\big)\right\rvert\leq\frac{\mathsf{g}Q^{2}\varkappa}{c^{2}}C_{8}.$

Finally, if $0\leq\mathsf{h}<1$, the following values of the constants $\mathsf{g}_{0}$ and $C_{1}^{\prime},C_{j}$ may be chosen:

(4.27)

$\begin{array}[]{|l||c|c|c|c|c|c|c|c}\hline\cr&\mathsf{g}_{0}&C_{1}&C_{1}^{\prime}&C_{2}&C_{3}&C_{4}&C_{5}&\cdots\\
\hline\cr\hline\cr\mathsf{h}=0&2\cdot 10^{-4}&1.57&\text{---}&13.9&389&2.14&1240&\cdots\\
\hline\cr\mathsf{h}\in(0,1)&1.17\cdot 10^{-17}&58.5&2.68\cdot 10^{-14}&1910&7.41\cdot 10^{6}&45&2.59\cdot 10^{16}&\cdots\\
\hline\cr\end{array}\\
\begin{array}[]{cc|c|c|}\hline\cr\cdots&C_{6}&C_{7}&C_{8}\\
\hline\cr\hline\cr\cdots&1240&623&620\\
\hline\cr\cdots&5.80\cdot 10^{16}&2.91\cdot 10^{16}&2.90\cdot 10^{16}\\
\hline\cr\end{array}$

Before the proof, we make some comments on the significance of the theorem’s hypotheses and conclusions:

•

Approximate solution formulas. Estimates ( 4.19 ), ( 4.21 ) and ( 4.23 ) provide expressions of $r$ that approximate the true values of $e^{\alpha(r)}$, $\beta(r)$ and $\varphi(r)$. The corresponding error terms are small due to the presence of $\mathsf{g}$ in them, and they decay exponentially for large $r$ in the case of ( 4.19 ) and ( 4.23 ). These error terms are also uniformly bounded over all $r\geq 0$, except for the one for $\left\lvert e^{\alpha}-1\right\rvert$ when $\mathsf{h}=0$, which blows up at $r=0$ at the slow rate of $r^{-\delta}\ln(e+e/r)$, reflecting the fact that $e^{\alpha}$ diverges at $r=0$ in the zero-bare-mass case.

•

Comparison with RWN. Estimates ( 4.19 ), ( 4.20 ) and ( 4.22 ) show how $e^{\alpha(r)}$, $\beta(r)$ and $\varphi(r)$ compare to their RWN counterparts. As expected, the respective error terms decay exponentially for large $r$ (where RWN is expected to accurately approximate the true solution), while not necessarily being small for small $r$ (where RWN becomes singular, contrary to the true solution). Also note there is no $\mathsf{g}$ in the error term for ( 4.22 ); this is not a typo.

•

Finiteness of EM constants and ADM mass. Estimates ( 4.24 ), ( 4.25 ) and ( 4.26 ) provide good approximations for the values of the electric potential at $r=0$, the total field energy, and the ADM mass, also showing that they are finite.

•

Blow-up of $\bm{g_{tt}}$ near the singularity. Information about the first metric coefficient $g_{tt}(r)=-\beta(r)^{-1}e^{2\alpha(r)}$ is immediately derivable from the estimates ( 4.19 ) and ( 4.21 ) on $e^{\alpha(r)}$ and $\beta(r)$. Interestingly, and contrary to what happens to $g_{rr}(r)=\beta(r)$, we find that $g_{tt}(0)$ is infinite no matter what the value of $\mathsf{h}$ is: In the zero-bare-mass case $\mathsf{h}=0$, we have $\beta(0)\approx 1$ but $e^{\alpha(0)}=\infty$, while in the negative-bare-mass case $\mathsf{h}>0$ we have $e^{\alpha(0)}\approx 1$ but $\beta(0)^{-1}=\infty$.

•

# Weak contracted Bianchi identity for static Einstein-BLTP point charges (PC-8119)

**Answer.** For Amorim's static point charges the weak contracted Bianchi identity holds when the bare mass is strictly negative and fails when it is zero.

- M_bare < 0
[... 2799 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T03:13:10

````
command:
cd /WORK/out; cat > ../scripts/revise.py <<'E'
import json,sys,os
os.chdir(sys.argv[1])
def rep(p,pairs):
    s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
rep('verify.py',[('''    w = 0
    for g in (1e-4, 1.9e-4''','''    # comparison with published estimates at h=0: w2=4950, w3=2230 in (4.103), (4.104), W4=2.50 in (4.101)
    g0 = Fr(2, 10000); lowV = 1-g0*2230/4; lowD = Fr(1, 2)-g0*4950/4
    ok.append(sub(lowV == Fr(8885, 10000) and lowV**2 > Fr(78, 100) and lowD > Fr(1, 4) and Fr(5, 2)**2/4 == Fr(25, 16),
                  "Amorim's constants: liminf V >= 0.8885, V^2 > 0.78, liminf D > 0.25, his upper exponent is 1.5625 g"))
    for g in (1e-4, 1.9e-4''')])
rep('proof.md',[
('''**Theorem A (negative bare mass).** Let h > 0''','''Existence of solutions is known only for g < g_0(h) (arXiv:2508.06270, Theorem 4.1). For larger g the theorems below are statements about any solution that exists.

**Theorem A (negative bare mass).** Let h > 0'''),
('''not integrable and the tube flux diverges.

*Proof of the corollary''','''not integrable and the tube flux diverges. This negative answer refers to the excision formulation of the question. For test fields smooth through a filled-in center at zero bare mass, the flux and the
integral over {r > eps} do tend to 0, but the pairing is absolutely integrable only if the spatial part of the field vanishes at the center.

*Proof of the corollary'''),
])
s=open('proof.md').read(); i=s.index('## 8. Relation'); j=s.index('## 9. Scope')
s=s[:i]+'''## 8. Relation to earlier results

**Negative bare mass.** Theorem 1.1 of arXiv:1901.00813 gives sufficient conditions for the weak identity in isotropic coordinates with rho_0 > 0. The estimates of arXiv:2508.06270 bring the case M_bare < 0 within its scope.
So this half is a corollary of published results. Theorem A adds a direct proof without smallness of g, several test classes, and the exact leading flux.

**Zero bare mass.** The closest earlier statements are in arXiv:2508.06270 and in Example 4.1 of arXiv:1901.00813.

- The blow-up of e^alpha at zero bare mass is known. Estimate (4.19) of arXiv:2508.06270 reads, at h = 0 and in our units,
  |e^alpha - 1| <= g C_1 (e + e/(2r))^d ln(e + e/(2r)) e^(-2r), where its proof (near (4.156)) gives d = g W_4^2/4. The comments after Theorem 4.1 there say that this error term
  "blows up at r=0 at the slow rate of r^{-delta} ln(e+e/r), reflecting the fact that e^alpha diverges at r=0 in the zero-bare-mass case", and that beta(0) is approximately 1 while e^(alpha(0)) is infinite
  (formulas transcribed to plain text).
- These are an upper bound for the rate and an approximate value of beta(0). No lower bound for the rate is written out there. One follows quickly from the same paper. With its constants for h = 0 and g < 2*10^-4,
  (4.104) gives V >= e^(-r)(1 - 0.1115 (1+2r)^(1/2)), so alpha(r) >= 0.78 g ln(1/r) - const, and (4.103) gives liminf (1-chi)/r^2 > 0.25, so r^2 G^r_r <= -0.5 g near r = 0.
- Example 4.1 of arXiv:1901.00813 tests a conical center (rho_0 = 0) by the limit of eps^2 G^r_r e^(alpha+beta) in its notation, for a perfect fluid, where the limit is 0 and the identity holds. With the two bounds just stated the same
  quantity tends to minus infinity for Amorim's solutions. So for his explicit range of g, the bare failure at zero bare mass is a short consequence of published estimates and a published criterion. We did not find this consequence stated in any public source.

**What is new here for zero bare mass.**

- The answer to the question, stated and proved.
- The exact exponent delta(g) in e^alpha = r^(-delta+o(1)), from both sides. Compare delta < g with the published upper exponent g W_4^2/4, which is 1.5625 g for W_4 = 2.50. (W_4 >= 2 in that proof, so the published exponent is never below g.)
- The exact limits, in particular beta -> 1 + delta^2, and those of chi'/r, (1-chi)/r^2 and r^2 G^mu_nu.
- Proofs that do not treat the solution as a small perturbation of the g = 0 solution. Theorem B holds for every g > 0 if beta is bounded near the center, and Theorem C for g <= 1/7 if beta <= 2 there.
- The exact classes of test fields for which the pairing is integrable and for which the flux tends to 0.

**Other related work.**

- Kriebel (Zenodo 23320817, 2026, unrefereed) gives a negative-mass metric without a matter model whose tube flux has a finite nonzero limit. It does not treat BLTP or zero bare mass.
- Section 1 of arXiv:2508.06270 calls the earlier work on the weak identity "not directly applicable" to its spacetimes and says that "more work in this topic will be needed".

'''+s[j:]
s=s.replace('''## 9. Scope

''','''## 9. Scope

- Solutions are known to exist only for g < g_0(h). All statements for larger g are conditional on existence.
''')
open('proof.md','w').write(s)
rep('README.md',[
('''fails when it is zero.
''','''fails when it is zero.
The second part refers to the excision formulation of the question, where test fields are smooth up to the inner boundary and may have a nonzero radial component there. For test fields smooth through a filled-in center at zero bare mass, the flux
and the integral over {r > eps} do tend to 0, but in general only as a conditionally convergent limit.
'''),
('The rate is r^(-delta), where delta','The rate is r^(-delta+o(1)) for a test field smooth in the area radius r, where delta'),
('''The numerical part is a floating-point test and not a part of the proof.
''','''The numerical part is a floating-point test and not a part of the proof.

**Existence.** Solutions are known to exist only for g below Amorim's threshold g_0, which depends on the bare mass (his explicit value is 2*10^-4 at zero bare mass). Claims 2 to 4 for larger g are conditional: they hold for any solution that exists.
The runs of `verify.py` with g from 0.02 to 2 are numerical solutions, and their existence is not proved.
'''),
])
s=open('README.md').read(); i=s.index('## What is new and'); j=s.index('## What stays open')
s=s[:i]+'''## Closest earlier results and what is new

Negative bare mass is a corollary of Theorem 1.1 of arXiv:1901.00813 with the estimates of arXiv:2508.06270. Added here: a direct proof without smallness of g, and the leading flux.

Zero bare mass. The closest earlier results are:

- Amorim, arXiv:2508.06270. The divergence of exp(alpha) at zero bare mass is already stated there. Estimate (4.19) bounds |exp(alpha) - 1| by a multiple of r^(-d) times a logarithm near the center, with d = g W_4^2/4 (1.5625 g for his W_4 = 2.50).
  Two comments after Theorem 4.1 say that exp(alpha) diverges at r = 0 in this case and that beta(0) is approximately 1.
- Example 4.1 of arXiv:1901.00813, a boundary criterion for a conical center, used there for a perfect fluid, where the identity holds.

For Amorim's explicit range of g, a lower bound for the divergence follows quickly from his (4.103) and (4.104), and the criterion then gives the failure of the identity. This consequence was not found stated in any public source.
Section 8 of `proof.md` gives the comparison in detail.

New here for zero bare mass:

- the answer to the question, stated and proved,
- the exact exponent delta(g), with bounds from both sides. It satisfies delta < g, while the published upper exponent is g W_4^2/4 = 1.5625 g,
- the exact limits at the center, for example beta -> 1 + delta^2,
- proofs without a perturbation argument (claim 3 for every g > 0, claim 4 for g <= 1/7, under the stated bounds on beta),
- the exact classes of test fields.

'''+s[j:]
s=s.replace('returned','returned').replace('could not be opened (HTTP 503)','could not be opened (HTTP 503 on every attempt)')
open('README.md','w').write(s)
r=json.load(open('summary.json'))
r['title']="Weak Bianchi identity for Einstein-BLTP charges under excision: true for bare mass < 0, false for 0"
assert len(r['title'])<=110
r['result']="Let $g=GQ^2\\kappa^2/c^4$ and let $r$ be the area radius. For strictly negative bare mass the weak contracted Bianchi identity holds: the pairing is absolutely integrable for every compactly supported test field smooth up to the center, the tube flux is $O(r)$, and the integral is 0. For zero bare mass it fails in the excision formulation. If the total radial component of the test field on the inner boundary is not zero, the pairing is not integrable and the tube flux diverges, like $r^{-\\delta+o(1)}$ for fields smooth in $r$, where $\\delta\\in(0,1)$ solves $g=\\delta(1+\\delta)^2/(1+\\delta^2)^2$. The metric coefficient $g_{rr}$ then tends to $1+\\delta^2$ at the center. The pairing is absolutely integrable at zero bare mass if and only if the radial component vanishes on the whole inner boundary. For fields smooth through a filled-in center the flux always tends to 0, but the pairing is absolutely integrable only if the spatial part of the field vanishes there. The divergence of the lapse factor $e^{\\alpha}$ at zero bare mass, with an upper bound for its rate, was already known from Amorim's paper (arXiv:2508.06270), and the exact exponent, the limits and the test-field classification are new."
r['notes']=[
"Method: a monotonicity bound for the field equation, then a limsup and liminf contraction at the center, then the divergence form of the pairing.",
"Hypotheses: Amorim's static solutions, known to exist for g below his threshold. The negative mass part needs no smallness. Failure at zero bare mass needs only g_rr bounded near the center. The sharp form needs g at most 1/7 and g_rr at most 2 near the center, which contains Amorim's family. Statements for g above the existence threshold are conditional on existence.",
"Test-field reading: the failure at zero bare mass refers to excision test fields, smooth up to the inner boundary with a possibly nonzero radial component there.",
"Closest earlier result for zero bare mass: Amorim, arXiv:2508.06270, estimate (4.19) and the comments after Theorem 4.1. They state that e^alpha diverges at the center, bound its rate from above with exponent g W_4^2/4 (1.5625 g for his constant), and give beta(0) approximately 1. Next to it: the boundary criterion in Example 4.1 of arXiv:1901.00813, used there for a perfect fluid. In Amorim's explicit range of g the bare failure follows quickly from his (4.103), (4.104) and this criterion, but it was not found stated anywhere.",
"New beyond it: the answer itself, the exact exponent delta(g) < g with bounds from both sides, the exact limits such as beta -> 1 + delta^2, proofs without a perturbation argument, and the exact classes of test fields.",
"Negative bare mass is a corollary of Theorem 1.1 of arXiv:1901.00813 with Amorim's estimates. The direct proof here needs no smallness.",
"At zero bare mass every mixed component of G is locally integrable in the metric volume, and the weak identity still fails.",
"The article that posed the question could not be opened (HTTP 503 on every attempt). The wording of the problem entry was used.",
"Outside the scope: zero bare mass solutions with g_rr unbounded near the center, several charges, moving charges."]
r['sources'][0]="É. Amorim, General relativistic solutions with finite self-energy for a point charge under Bopp-Podolsky electromagnetism, https://arxiv.org/abs/2508.06270, the family, the reduced system, Lemma 3.3, estimate (4.19) with its proof near (4.156), the comments after Theorem 4.1 on the divergence of e^alpha at zero bare mass, bounds and constants of Theorem 4.7"
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
E
python3 -I ../scripts/revise.py "$PWD" && cat >> sources.md <<'E'

# Opened again for the revision (2026-12-25)

- https://arxiv.org/abs/2508.06270: estimate (4.19), its proof with (4.155) and (4.156) (exponent g W_4^2/4), and the comments after Theorem 4.1 titled "Approximate solution formulas" and "Blow-up of g_tt near the singularity".
  They already state that e^alpha diverges at the center for zero bare mass, with an upper bound for the rate, and that beta(0) is approximately 1. Also (4.103) and (4.104) with the constants w_2 = 4950 and w_3 = 2230.
- The article doi 10.1007/s10714-026-03590-7 was tried once more (three addresses) and returned HTTP 503. Nothing is quoted from it.
E
python3 -I verify.py > check_output.txt; echo exit $?; grep "CLAIM\|ALL\|BAD\|Amorim" check_output.txt | cut -c1-170
cat >> log.md <<E
- $(date -u +%Y-%m-%dT%H:%M:%SZ) Revision after a review report. The report found no error in the proof. It found that the divergence of e^alpha at zero bare mass was presented as new, although Amorim's paper states it with an upper bound for the rate.
  - Read estimate (4.19), its proof and the comments after Theorem 4.1 of arXiv:2508.06270, and confirmed the point.
  - README.md, proof.md (Section 8), sources.md and summary.json now cite these passages as the closest earlier result and state what is new beyond them, with a comparison of the exponents.
  - The rate is written as r^(-delta+o(1)). The existence caveat for g above the threshold and the test-field reading were added, the latter also in the title.
  - verify.py has one new exact check of the constants used in this comparison (claim 4). Rerun: exit 0, all claims pass.
  - Posing article tried again: HTTP 503. Public issue search: no issue on this problem.
E
grep -n ";" *.md summary.json | head; grep -rn -i "notes_plan\.md\|notes_review\.md\|brief\|notes_literature\.md\|/lvm" . | head; python3 -I -c "
import json;r=json.load(open('summary.json'));print(len(r['title']),r['result'].count('. ')+1, chr(92)*2 in r['result'])"; ls; sed -n 1,16p README.md | cut -c1-260

description:
Apply all review fixes and rerun the checker
````

### TOOL RESULT  2026-12-25T03:13:16

````
exit 0
CLAIM 1: PASS  Einstein tensor of the reduced system and the divergence identity (exact)
CLAIM 2: PASS  negative bare mass: integrable, flux tends to 0, integral 0 (proof in proof.md, tests on solutions)
CLAIM 3: PASS  zero bare mass, beta bounded, any g>0: V>=c>0, exp(alpha) and |flux| unbounded (proof in proof.md, tests here)
   [ok] Amorim's h=0 constants give |1/beta-1| <= 0.00486 and g < 1/7
   [ok] Amorim's constants: liminf V >= 0.8885, V^2 > 0.78, liminf D > 0.25, his upper exponent is 1.5625 g
CLAIM 4: PASS  zero bare mass, g<=1/7, beta<=2 near 0: convergence with closed-form limits
CLAIM 5: PASS  zero bare mass: exact class of test fields for excision and Cartesian smoothness
ALL CLAIMS PASS
99 8 False
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
verify.py
# Weak contracted Bianchi identity for static Einstein-BLTP point charges (PC-8119)

**Answer.** For Amorim's static point charges the weak contracted Bianchi identity holds when the bare mass is strictly negative and fails when it is zero.
The second part refers to the excision formulation of the question, where test fields are smooth up to the inner boundary and may have a nonzero radial component there. For test fields smooth through a filled-in center at zero bare mass, the flux
and the integral over {r > eps} do tend to 0, but in general only as a conditionally convergent limit.

- M_bare < 0: the pairing of G with every compactly supported test field smooth up to the center is absolutely integrable, the tube flux is O(r), and the integral is 0.
- M_bare = 0: if the total radial component of the test field on the inner boundary is not zero, the tube flux diverges and the pairing is not integrable. The rate is r^(-delta+o(1)) for a test field smooth in the area radius r, where delta in (0,1)
  solves g = delta(1+delta)^2/(1+delta^2)^2 and g = G Q^2 kappa^2/c^4.
- M_bare = 0, exact class: a test field smooth up to the excised boundary has an absolutely integrable pairing if and only if its radial component vanishes on the whole boundary. For fields smooth through a filled-in center the flux always
  tends to 0, but the pairing is absolutely integrable only if the spatial part of the field vanishes at the center.

## Claims

1. Exact Einstein tensor of the reduced system, and the pairing density is a divergence (symbolic check).
2. Negative bare mass, every g > 0: integrable pairing, vanishing flux, zero integral (Theorem A).
````

## ASSISTANT  2026-12-25T03:13:22

All six points in the report are dealt with, and the checker passes (exit 0, all 5 claims).

1. **Missing comparison (the reason for the HOLD):** I read Amorim's estimate (4.19), its proof and the comments after his Theorem 4.1. The reviewer is right: that paper already states that `e^alpha` diverges at zero bare mass, with an upper bound for the rate. `README.md`, Section 8 of `proof.md`, `sources.md` and `summary.json` now name it as the closest earlier result. They also say that, in Amorim's explicit range of `g`, the bare failure follows quickly from published estimates.
   - **What is still claimed as new:** the answer itself, the exact exponent and limits, proofs without a perturbation argument, and the exact classes of test fields.
2. **Rate:** it now reads `r^(-delta+o(1))`.
3. **Posing article:** it returned HTTP 503 again on three addresses. Nothing is quoted from it, and the test-field reading is explained in the first lines of the README.
4. **Existence:** statements for `g` above Amorim's threshold are now marked as conditional on a solution existing.
5. **Title:** it now says the result is for the excision formulation.
6. **Negative bare mass:** the report asked for no change. The text now calls this half a corollary of published results.

The theorems and their proofs are unchanged. I added one exact check to `verify.py` for the constants used in the new comparison. The public issue search still shows no issue on this problem.

Done.

## USER  2026-12-25T07:20:41

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T07:20:44

````
command:
cd /WORK; date -u; ls -la --time-sort=yes . 2>/dev/null | head -12 || ls -lat | head -12; wc notes_review.md; cut -c1-3500 notes_review.md; python3 -I /TOOLS/list_issues.py PC-8119 | head -5

description:
Read the new review and check public issues
````

### TOOL RESULT  2026-12-25T07:20:53

````
Fri Dec 25 07:20:45 UTC 2026
  69 1531 8799 notes_review.md
[setup line removed]
Closest earlier result: Amorim, arXiv:2508.06270, comments after Theorem 4.1 (e^alpha diverges at r = 0 for zero bare mass, upper rate with exponent g W_4^2/4), combined with Theorem 1.1 and Example 4.1 of Burtscher, Kiessling, Tahvildar-Zadeh, arXiv:1901.00813. Neither states the answer for BLTP.
[setup line removed]

# Review report, PC-8119 (2026-12-25)

## Does it settle the whole question?

| Part of the question | Status | Claim that settles it |
|---|---|---|
| "Amorim's static, spherically symmetric, asymptotically flat solutions ... one point charge" | same model | Section 1 of the proof uses his metric and his reduced system. I compared it with his (4.41) and (4.42). They agree. |
| "The bare mass ... is nonpositive", "strictly negative and zero bare mass" | settled, both cases | Theorem A (h > 0), Theorems B and C with the Corollary (h = 0). |
| "does the contracted Bianchi identity hold weakly?" | settled | Holds for M_bare < 0. Fails for M_bare = 0 in the excision formulation. |
| "static excision formulation ... X ... smooth up to the inner boundary" | same test class | Class E_s, in the area radius and in the isotropic radius. The filled-in class C_s is treated in addition. |
| "whether G^mu_nu nabla_mu X^nu is integrable in the metric volume" | settled | h > 0: absolutely integrable. h = 0: absolutely integrable if and only if the radial component vanishes on the whole inner boundary. |
| "whether its integral vanishes as a tube around the singularity shrinks" | settled | h > 0: flux O(eps). h = 0: the flux diverges like eps^(-delta+o(1)) unless the total radial component on the boundary is 0. |

No word of the question was narrowed. The statements for g above the existence threshold are extra and are marked as conditional on existence.
The answer for zero bare mass depends on the test class. The submission says so in the title, and it gives the answer for both readings. "Full solution" is the right claim type.

## What I checked, and how

1. Statement. Definition 2.1 and Theorem 1.1 of arXiv:1901.00813 allow test fields that do not vanish on the inner boundary (footnote 7 of Theorem 1.1 confirms it).
   Example 4.1 there tests a conical center (rho_0 = 0) by the limit of eps^2 G^r_r e^(alpha+beta). This is the quantity F of the submission. The reading is the published one.
2. Proof, line by line.
   - Formulas (4) for the Einstein tensor and the equivalence of (3) with the expanded chi equation: confirmed with my own sympy code (all four diagonal differences are 0, off-diagonal terms are 0).
   - Lemma 1 (identity (9), u <= 1 + C r): rederived by hand. On my own solutions max(u - 1 - C r) over (1e-10, 1) is -0.079 (g = 0.1, h = 0), -0.103 (g = 0.14, h = 0) and -9.5e-11 (g = 0.1, h = 1). Identity (9) holds to 4.4e-5, which is my quadrature error.
   - Theorem A: each order estimate rederived. My solver gives F/r = -0.083854 at r = 1e-5 for g = 0.1, h = 1 (predicted -0.083855), -0.887737 for g = 0.5, h = 0.5 (predicted -0.887754), -1.808344 for g = 0.1, h = 0.05 (predicted -1.808547).
     I also checked that hypotheses (i) to (iii) of Theorem 1.1 of arXiv:1901.00813 hold for h > 0 (r ~ (rho - rho_0)^2, G = O((rho - rho_0)^-2)). So this half is a corollary of that theorem, as the submission says.
   - Theorem B: every inequality rederived. No gap found.
   - Theorem C, part 1: the limsup and liminf contraction was rederived. The constants are right: (1/k)(1 - 1/k) = 0.14298 > 1/7 for k = 1.209, 2k^2 + 3k = 6.5504 and 2k^3 + 2k^2 = 6.4577, both below 6.56. The limit equations and b = 1 + delta^2 follow. Checked by hand and with sympy.
   - Theorem C, part 2: Lemma 2 and both test classes rederived. I computed the density for X = e_z directly from the Christoffel symbols. Its coefficient is 6.32296e-4 a
[... 4876 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T07:21:16

````
command:
cd /WORK; ls -la out; grep -n -i "search" out/sources.md out/log.md | cut -c1-200; tail -9 out/log.md | cut -c1-200
cat > scripts/thmB.py <<'E'
# test: int_r^{r2}(sqrt b-1)dt/t >= 1/2[ g int V(1-u)dt/t - g(D(r2)-D(r)) - g int t D^2 dt - (A(r2)-A(r)) ], A=1-1/beta
import sys; sys.path.insert(0,sys.argv[1]); sys.dont_write_bytecode=True
import numpy as np, verify as v
for g in (1e-4,.1,.3,.6,.8):
    try: S=v.solve(g,0.0)
    except Exception as e: print(g,e); continue
    i=np.searchsorted(S.r,1e-7); j=np.searchsorted(S.r,.5)
    def I(f):
        y=f[i:j+1]; c=S.d*(y[1:]+y[:-1])/2; return np.concatenate([np.cumsum(c[::-1])[::-1],[0]])
    A=1-1/S.be; d=lambda f: f[j]-f[i:j+1]
    L=I(np.sqrt(S.be)-1); R=.5*(g*I(S.V*(1-S.u))-g*d(S.D)-g*I(S.r**2*S.D**2)-d(A))
    Fr=S.F*S.r/(S.rho*np.sqrt(S.be)); k=[np.searchsorted(S.r,x) for x in (1e-2,1e-4,1e-6)]
    print(g,"dif %.1e min(L-R)=%.2e L(1e-7)=%.4f R=%.4f F_rho"%(S.dif,(L-R).min(),L[0],R[0]),Fr[k])
E
python3 -I scripts/thmB.py "$PWD/out"
sed -n 1888,1930p /PAPERS/2508.06270.txt | grep -n "4.49\|K_{3}" | cut -c1-400; grep -n "4.49" /PAPERS/2508.06270.txt | cut -c1-300
mkdir -p dl/retry3; for u in https://link.springer.com/article/10.1007/s10714-026-03590-7 https://link.springer.com/content/pdf/10.1007/s10714-026-03590-7.pdf https://doi.org/10.1007/s10714-026-03590-7; do curl -sL -m 60 -A 'Mozilla/5.0 (compatible; generic-research-client)' -o dl/retry3/$(echo $u|md5sum|cut -c1-6).dat -w '%{http_code} %{size_download}\n' $u; done
grep -n "Theorem B\|test field smooth in\|footnote" out/proof.md out/README.md | cut -c1-220

description:
Test the Theorem B extension, locate the constant, retry the posing article
````

### TOOL RESULT  2026-12-25T07:21:18

````
total 88
drwxrwxr-x 3 user user  4096 Dec 25 03:01 .
drwxrwxr-x 7 user user  4096 Dec 25 07:20 ..
-rw-rw-r-- 1 user user  4854 Dec 25 03:13 README.md
-rw-rw-r-- 1 user user  4390 Dec 25 03:13 check_output.txt
-rw-rw-r-- 1 user user  3231 Dec 25 03:13 log.md
-rw-rw-r-- 1 user user 21004 Dec 25 03:13 proof.md
-rw-rw-r-- 1 user user  5188 Dec 25 03:13 summary.json
drwxrwxr-x 2 user user  4096 Dec 25 02:58 runs
-rw-rw-r-- 1 user user  2795 Dec 25 03:13 sources.md
-rw-rw-r-- 1 user user 17193 Dec 25 03:13 verify.py
out/sources.md:13:# Opened in the prior-work search (2026-12-25)
out/log.md:3:- 2026-12-24T23:05:23Z Started. Read the problem entry. The public issue search lists no earlier solution.
out/log.md:11:- 2026-12-25T02:52:45Z Finished the prior-work search. The negative bare mass case follows quickly from Theorem 1.1 of arXiv:1901.00813.
out/log.md:15:  - Public issue search at the start and again at 02:58Z: no issue on this problem. The posing article again returned HTTP 503.
out/log.md:20:  - Four web searches for prior work on the exact claim, on unpublished notes and on the general statement. Nothing public gives the zero bare mass result.
out/log.md:22:- 2026-12-25T03:01:15Z Final public issue search (no issue on this problem), final rerun of verify.py (identical output). Finished.
out/log.md:28:  - Posing article tried again: HTTP 503. Public issue search: no issue on this problem.
  - Four web searches for prior work on the exact claim, on unpublished notes and on the general statement. Nothing public gives the zero bare mass result.
  - Wrote proof.md, README.md and summary.json.
- 2026-12-25T03:01:15Z Final public issue search (no issue on this problem), final rerun of verify.py (identical output). Finished.
- 2026-12-25T03:13:16Z Revision after a review report. The report found no error in the proof. It found that the divergence of e^alpha at zero bare mass was presented as new, although Amorim's paper 
  - Read estimate (4.19), its proof and the comments after Theorem 4.1 of arXiv:2508.06270, and confirmed the point.
  - README.md, proof.md (Section 8), sources.md and summary.json now cite these passages as the closest earlier result and state what is new beyond them, with a comparison of the exponents.
  - The rate is written as r^(-delta+o(1)). The existence caveat for g above the threshold and the test-field reading were added, the latter also in the title.
  - verify.py has one new exact check of the constants used in this comparison (claim 4). Rerun: exit 0, all claims pass.
  - Posing article tried again: HTTP 503. Public issue search: no issue on this problem.
/WORK/out/verify.py:70: RuntimeWarning: overflow encountered in exp
  kh = np.exp((al[1:]+al[:-1])/2)/(rh**3*np.sqrt(be[1:]*be[:-1]))/d**2
/WORK/out/verify.py:71: RuntimeWarning: overflow encountered in exp
  q = np.exp(al)/r
/WORK/out/verify.py:74: RuntimeWarning: invalid value encountered in multiply
  ab[1, 1:-1] = -(1 + q[1:-1]*sc); ab[0, 2:] = kh[1:]*sc; ab[2, :-2] = kh[:-1]*sc
/WORK/out/verify.py:75: RuntimeWarning: invalid value encountered in multiply
  rhs[1:-1] = -q[1:-1]*sc
0.0001 dif 4.1e-14 min(L-R)=-8.32e-10 L(1e-7)=0.0000 R=0.0000 F_rho [-0.0001974  -0.00020011 -0.00020023]
0.1 dif 3.5e-11 min(L-R)=0.00e+00 L(1e-7)=0.0647 R=0.0643 F_rho [-0.25523953 -0.38763459 -0.58595391]
0.3 dif 4.1e-11 min(L-R)=0.00e+00 L(1e-7)=0.3852 R=0.3711 F_rho [ -1.34230872  -4.16252231 -12.8902091 ]
0.6 dif 4.9e-11 min(L-R)=0.00e+00 L(1e-7)=1.2687 R=1.1276 F_rho [  -7.67041308  -74.38269985 -720.60644745]
0.8 array must not contain infs or NaNs
1807:(4.49)
1879:( 4.49 ), ( 4.50 ) and ( 4.51 ) follow from item (b),
3617:$4\pi Q=Qq\int_{\partial B_{R}(0)}\sin\theta\ \mathrm{d}\theta\wedge\mathrm{d}\phi=Qq\int_{0}^{2\pi}\hskip-6.47491pt\int_{0}^{\pi}\sin\theta\ \mathrm{d}\theta\,\mathrm{d}\phi=4\pi Qq.$
503 8739
503 8739
503 8739
out/proof.md:69:**Th
[... 1557 more characters cut ...]
````

## ASSISTANT  2026-12-25T07:21:23

The extension holds numerically for every coupling where the solver converges, and the proof is short. I'll put it into Theorem B and the checker and fix the remaining minor points.

### TOOL CALL Bash  2026-12-25T07:21:51

````
command:
cd /WORK/out; cat > ../scripts/revise2.py <<'E'
import json,sys,os
os.chdir(sys.argv[1])
def rep(p,pairs):
    s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:80]); s=s.replace(a,b)
    open(p,'w').write(s)
rep('proof.md',[
('''F(r) -> -inf as r -> 0. If X is in E_r and''','''F(r) -> -inf as r -> 0. Also rho_0 = 0 and F(r) r/(rho sqrt(beta)) -> -inf. If X is in E_r or in E_rho and'''),
('''  s = s_0 (s_0 = 0 for s = r, and s_0 = rho_0 for s = rho). This is the formulation of the question. Write a(t,omega) = X^s(t,s_0,omega).''',
'''  s = s_0 (s_0 = 0 for s = r, and s_0 = rho_0 for s = rho). This is the formulation of the question. Write a(t,omega) = X^s(t,s_0,omega).
  The value a may be nonzero. This is the published convention: in Theorem 1.1 of arXiv:1901.00813 the flux contains the boundary value of the radial component, and its footnote 7 says that taking the
  boundary value independent of the angles is a restriction that is not necessary.'''),
('''would have a finite limit. This is a contradiction. QED
''','''would have a finite limit. This is a contradiction.

*Fields in E_rho.* Since beta >= 1/Y_1, the integral of sqrt(beta)/r diverges at 0, so rho -> 0 and rho_0 = 0. Let F_rho = F r/(rho sqrt(beta)), so that F X^r = F_rho X^rho. We show F_rho -> -inf.
Put A = 1 - y and W = g[(1+chi)D - uV]. By (10), r A(r) = int_0^r W dt, so t A' = W - A. By (8), t D' = V - 2D. Also (1+chi)D = 2D - t^2 D^2, because chi = 1 - t^2 D. Integrate the two differential
equations against dt/t over (r, r_2). Since A and D are bounded, with O(1) uniform in r,

    int_r^{r_2} A dt/t = int_r^{r_2} W dt/t + O(1),   int_r^{r_2} 2D dt/t = int_r^{r_2} V dt/t + O(1).

The term with t^2 D^2 contributes O(1). Hence int_r^{r_2} A dt/t = g int_r^{r_2} V(1-u) dt/t + O(1). By Lemma 1, V(1-u) >= -M C t, so the right side is bounded below. The function (1-A)^(-1/2) is convex in A < 1,
so sqrt(beta) - 1 = (1-A)^(-1/2) - 1 >= A/2. Therefore

    ln(r/rho(r)) = int_r^{r_2} (sqrt(beta) - 1) dt/t + const >= (1/2) int_r^{r_2} A dt/t + const >= -const.

So r/rho is bounded below by a positive constant. With F -> -inf and beta <= B this gives F_rho -> -inf. The flux is Phi_X(eps) = F_rho (int int a + O(rho)), taken at r = eps, and it diverges if int int a is not 0.
As before, D(X) is then not integrable. QED
'''),
('''(4.49) at h = 0 reads r/(2(1+2r)) <= K_3 r/(2(1+2r)), so K_3 >= 1.''','''Inequality (4.49) in his Lemma 4.4 is int_0^r s p^(-1) q^(-2) ds <= K_3 r^2 p^(-1) q^(-1) with p = 4h+2s and q = 1+4h+2s (at s = r on the right). At h = 0 it reads
r/(2(1+2r)) <= K_3 r/(2(1+2r)), so K_3 >= 1.'''),
('''Theorem B holds for every g > 0 if beta is bounded near the center,''','''Theorem B holds for every g > 0 if beta is bounded near the center, for both radial coordinates,'''),
])
rep('README.md',[
('smooth in the area radius r, where delta','smooth in the area radius r (proved for g <= 1/7 and beta <= 2 near the center, which contains Amorim\'s family), where delta'),
('exp(alpha) and the flux are unbounded, so the identity fails (Theorem B).','exp(alpha) and the flux are unbounded, so the identity fails, in the area radius and in the isotropic radius (Theorem B).'),
('Nothing in the question as stated. Outside','Nothing in the question as it is worded in the problem entry. Outside'),
('so the wording of the problem entry was used.','so this statement rests on the wording of the problem entry.'),
])
rep('verify.py',[
('''        B = S.be[k].max(); F1''','''        # isotropic radius: int(sqrt b-1)dt/t >= (1/2) int A dt/t, with int A dt/t rewritten through u, V, D (A = 1-1/beta)
        i = np.searchsorted(r, 1e-7); A = 1-1/S.be
        def I(f):
            y = f[i:j+1]; c = S.d*(y[1:]+y[:-1])/2
            return np.concatenate([np.cumsum(c[::-1])[::-1], [0]])
        lhs = I(np.sqrt(S.be)-1); jump = lambda f: f[j]-f[i:j+1]
        rhs = 0.5*(g*I(S.V*(1-S.u)) - g*jump(S.D) - g*I(r**2*S.D**2) - jump(A))
        Fr = S.F*r/(S.rho*np.sqrt(S.be)); R1, R2, R3 = [at(S, Fr, x) for x in (1e-2, 1e-4, 1e-6)]
        lb = lb and np.all(lhs >= rhs-1e-7) and R3 < R2 < R1 < 0
        B = S.be[k].max(); F1'''),
('''"g=%g: sup beta=%.4f, lower bound on u holds, F(1e-2,1e-4,1e-6) = %.6g %.6g %.6g" % (g, B, F1, F2, F3)''',
'''"g=%g: sup beta=%.4f, bounds on u and rho hold, F(1e-2,1e-4,1e-6) = %.6g %.6g %.6g, F_rho = %.6g %.6g %.6g" % (g, B, F1, F2, F3, R1, R2, R3)'''),
('V>=c>0, exp(alpha) and |flux| unbounded (proof','V>=c>0, exp(alpha) and |flux| unbounded in r and in rho (proof'),
])
r=json.load(open('summary.json'))
h=r['notes'][1]; a="Failure at zero bare mass needs only g_rr bounded near the center."
assert a in h; r['notes'][1]=h.replace(a,"Failure at zero bare mass needs only g_rr bounded near the center, for test fields smooth in the area radius or in the isotropic radius.")
h=r['notes'][2]; r['notes'][2]=h+" This is the convention of Theorem 1.1 and its footnote 7 in arXiv:1901.00813."
i=[k for k,n in enumerate(r['notes']) if n.startswith("The article that posed")][0]
r['notes'][i]="The article that posed the question could not be opened (HTTP 503 on every attempt). That nothing stays open in the question rests on the wording of the problem entry."
a="where $\\delta\\in(0,1)$ solves $g=\\delta(1+\\delta)^2/(1+\\delta^2)^2$."
assert r['result'].count(a)==1
r['result']=r['result'].replace(a,"where $\\delta\\in(0,1)$ solves $g=\\delta(1+\\delta)^2/(1+\\delta^2)^2$ (proved for $g\\le 1/7$ and $g_{rr}\\le 2$ near the center, which contains Amorim's family).")
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
E
python3 -I ../scripts/revise2.py "$PWD" && python3 -I verify.py > check_output.txt; echo exit $?; grep "CLAIM\|ALL\|BAD\|F_rho = " check_output.txt | cut -c1-230
cat >> sources.md <<'E'

# Second revision (2026-12-25)

- https://arxiv.org/abs/1901.00813: Theorem 1.1 with footnote 7, now cited in the proof for the convention that test fields may be nonzero on the inner boundary.
- https://arxiv.org/abs/2508.06270: Lemma 4.4, inequality (4.49) for the constant K_3.
- The article doi 10.1007/s10714-026-03590-7 was tried again (three addresses) and returned HTTP 503.

# Web searches made for the first version (2026-12-25)

- The posing article together with BLTP, bare mass and the weak second Bianchi identity.
- Weak contracted Bianchi identity at zero bare mass for an Einstein-BLTP point charge.
- Weak Bianchi identity with Bopp-Podolsky in 2026 preprints, Zenodo records and github.io pages.
- Divergence-free tensor at a conical singularity with a flux through a shrinking tube.
None of them showed a public statement of the zero bare mass result.
E
cat >> log.md <<E
- $(date -u +%Y-%m-%dT%H:%M:%SZ) Second revision after a review report that listed no fatal problem and six minor points.
  - Theorem B now also covers fields smooth in the isotropic radius, for every g > 0 with beta bounded near the center. New step: logarithmic averages of the equations for the mass and for chi show that r/rho is bounded below.
  - verify.py tests this inequality and the divergence of the isotropic flux on the solutions of claim 3. Rerun: exit 0, all claims pass. A trial run at g = 0.8, outside the checker, failed because the iteration overflowed. It is not used.
  - README.md states the hypotheses next to the rate. The proof cites footnote 7 of arXiv:1901.00813 for the test class and gives the exact place of inequality (4.49).
  - The statement that nothing stays open is now tied to the wording of the problem entry. The posing article again returned HTTP 503.
  - The sixth point (one half is a corollary of a published theorem) was already stated and needed no change.
  - Public issue search: no issue on this problem.
E
rm -rf __pycache__; grep -n ";" *.md summary.json | head; grep -rn -i "notes_plan\.md\|notes_review\.md\|brief\|notes_literature\.md\|/lvm" . | head; python3 -I -c "
import json;r=json.load(open('summary.json'));print(r['setup field'],len(r['title']),chr(92)*2 in r['result'],chr(92)+',' in r['result'])"; ls; sed -n 68,76p proof.md | cut -c1-240; echo "- Revision 2: Theorem B extended to E_rho for all g via log averages (tA'=W-A, tD'=V-2D, sqrt(beta)-1>=A/2)." >> ../notes.md

description:
Apply fixes, extend Theorem B, rerun checker, lint
````

### TOOL RESULT  2026-12-25T07:21:57

````
exit 0
CLAIM 1: PASS  Einstein tensor of the reduced system and the divergence identity (exact)
CLAIM 2: PASS  negative bare mass: integrable, flux tends to 0, integral 0 (proof in proof.md, tests on solutions)
   [ok] g=0.0001: sup beta=1.0000, bounds on u and rho hold, F(1e-2,1e-4,1e-6) = -0.000197393 -0.000200102 -0.000200221, F_rho = -0.000197403 -0.000200112 -0.000200231
   [ok] g=0.02: sup beta=1.0055, bounds on u and rho hold, F(1e-2,1e-4,1e-6) = -0.0410938 -0.0453685 -0.0495814, F_rho = -0.0415049 -0.0458659 -0.0501679
   [ok] g=0.1: sup beta=1.0284, bounds on u and rho hold, F(1e-2,1e-4,1e-6) = -0.241531 -0.360549 -0.535865, F_rho = -0.255256 -0.387645 -0.586023
   [ok] g=0.3: sup beta=1.0955, bounds on u and rho hold, F(1e-2,1e-4,1e-6) = -1.09641 -3.0409 -8.42603, F_rho = -1.34253 -4.16282 -12.8944
   [ok] g=0.6: sup beta=1.2406, bounds on u and rho hold, F(1e-2,1e-4,1e-6) = -4.49967 -29.9788 -199.684, F_rho = -7.67293 -74.3933 -721.075
CLAIM 3: PASS  zero bare mass, beta bounded, any g>0: V>=c>0, exp(alpha) and |flux| unbounded in r and in rho (proof in proof.md, tests here)
CLAIM 4: PASS  zero bare mass, g<=1/7, beta<=2 near 0: convergence with closed-form limits
CLAIM 5: PASS  zero bare mass: exact class of test fields for excision and Cartesian smoothness
ALL CLAIMS PASS
[setup value] 99 False False
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
verify.py
bounded or O(sqrt r) near r = 0, hence absolutely integrable. The flux Phi_X(eps) is O(eps), and the integral is 0. The weak identity
holds. Moreover F(r)/r tends to -5 g e^(alpha(0))/(6 h), with alpha(0) finite.

**Theorem B (zero bare mass, any coupling).** Let h = 0, let g > 0 be arbitrary, and let beta be bounded near r = 0. Then alpha(r) -> +inf and
F(r) -> -inf as r -> 0. Also rho_0 = 0 and F(r) r/(rho sqrt(beta)) -> -inf. If X is in E_r or in E_rho and the integral of a over R x S^2 is not zero, then |Phi_X(eps)| -> inf and D(X) is not integrable.
The weak identity fails.

**Theorem C (zero bare mass, sharp form).** Let h = 0, 0 < g <= 1/7, and beta <= 2 near r = 0. Let delta be the unique number in (0,1) with
````

## ASSISTANT  2026-12-25T07:22:03

All six minor points in the report are dealt with, and the checker passes (exit 0, all 5 claims). The report found no fatal problem.

1. **Posing article:** it returned HTTP 503 again on three addresses. The README and `summary.json` now say that "nothing stays open" rests on the wording of the problem entry.
2. **Rate in the README:** the bullet now states its conditions (`g <= 1/7` and `beta <= 2` near the center) and that Amorim's family satisfies them.
3. **Constant `K_3`:** the proof now points to inequality (4.49) in Amorim's Lemma 4.4 and writes it out.
4. **Theorem B:** I proved the missing case instead of only noting it. The failure at zero bare mass now also covers test fields smooth in the isotropic radius, for every `g > 0` with `beta` bounded near the center. The new step is written in full in `proof.md`, and `verify.py` tests it on five numerical solutions, from `g = 0.0001` to `0.6`. The reviewer has not seen this argument.
5. **Test-field convention:** the proof now cites footnote 7 of Theorem 1.1 in arXiv:1901.00813.
6. **Depth:** the text already said that the negative bare mass half is a corollary of a published theorem, so nothing changed.

I also listed the earlier web searches in `sources.md`, because the report referred to such a list and it was missing. A trial run at `g = 0.8`, outside the checker, overflowed and is not used, and `log.md` records it. The public issue search still shows no issue on this problem.

Done.
