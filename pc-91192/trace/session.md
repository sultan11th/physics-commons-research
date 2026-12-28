# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91192. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-27T19:58:21 to 2026-12-27T20:30:58.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-27T19:58:21

[Instruction text removed. It starts the work on PC-91192 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-27T19:58:23

````
command:
cd /WORK/PC-9010723; date -u; ls -la . input out 2>/dev/null; wc *.md; python3 -I /TOOLS/list_issues.py PC-9010723 | head -40
````

### TOOL CALL Bash  2026-12-27T19:58:24

````
command:
cd /WORK/PC-9010723; head -c 14000 notes_plan.md
````

### TOOL CALL Bash  2026-12-27T19:58:25

````
command:
cd /WORK/PC-9010723; head -c 16000 notes_statement.md
````

### TOOL CALL Bash  2026-12-27T19:58:25

````
command:
cd /WORK/PC-9010723; head -c 12000 notes_literature.md; head -c 3000 input/related_index.md
````

### TOOL RESULT  2026-12-27T19:58:26

````
Sun Dec 27 19:58:24 UTC 2026
.:
total 132
drwxrwxr-x   7 user user  4096 Dec 27 19:58 .
drwxrwxr-x 928 user user 36864 Dec 27 19:58 ..
-rw-rw-r--   1 user user  6219 Dec 27 15:28 notes_statement.md
-rw-rw-r--   1 user user 10130 Dec 27 19:51 code_search.md
drwxrwxr-x   7 user user  4096 Dec 27 19:53 dl
drwxrwxr-x   2 user user  4096 Dec 27 15:20 input
drwxrwxr-x   2 user user  4096 Dec 27 15:28 out
-rw-rw-r--   1 user user  4848 Dec 27 15:28 notes_plan.md
-rw-rw-r--   1 user user  6215 Dec 27 19:58 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 27 15:27 probe
drwxrwxr-x   2 user user  4096 Dec 27 19:57 runs

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 27 15:20 .
drwxrwxr-x 7 user user 4096 Dec 27 19:58 ..
-rw-rw-r-- 1 user user    2 Dec 27 15:20 accepted_results.json
-rw-rw-r-- 1 user user 6244 Dec 27 15:20 problem.json
-rw-rw-r-- 1 user user  856 Dec 27 15:20 proposal_comments.md
-rw-rw-r-- 1 user user 5895 Dec 27 15:20 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 27 15:20 related_index.md
-rw-rw-r-- 1 user user    2 Dec 27 15:20 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 15:28 .
drwxrwxr-x 7 user user 4096 Dec 27 19:58 ..
-rw-rw-r-- 1 user user  855 Dec 27 19:58 log.md
-rw-rw-r-- 1 user user 1813 Dec 27 19:58 sources.md
   76   998  6219 notes_statement.md
   67   248 10130 code_search.md
   68   767  4848 notes_plan.md
   54   927  6215 notes_literature.md
  422  5339 41961 total
0 issue(s) name PC-9010723
````

### TOOL RESULT  2026-12-27T19:58:26

````
# Brief for PC-9010723

## Exact statement
Unit lattice spacing and wave speed, p=3/2. "Take every even continuous u:R->(0,inf) with log u concave, u(x)->0 at both
infinities and u(x)=int_{-1}^{1}(1-|s|) u(x-s)^p ds (x in R). Must the following limit fail to exist for every such pulse?
lim_{x->+inf} p^{-x} log(1/u(x)). The coordinate is real. Prove universal nonconvergence, or prove the existence of one such
pulse with a limit. No uniqueness is assumed." Success = full proof of one side. We aim at universal nonconvergence.
Equivalent differential form: u''(x)=F(x+1)-2F(x)+F(x-1), F=u^p.

## Bar
- proof.md sections 5-9 (dl/hertz/proof.md, lines 96-243): W=-log u = p^x L(x)+O(1+x), L periodic positive C^1,
  W'=V+O(1), 0<=W''<=C p^x, and M-W = 2 log V/(p-1) + 2p log p/(p-1)^2 + O(p^{-x}), M=p^x L, V=M'.
- L nonconstant proved there for p>=48 only. At 3/2 numerics only (section 19, first Fourier coefficient about
  (1.205-3.337i)e-11, mean L about 6.69627).

## Proof plan (assume L=c constant, seek a contradiction)
Lam=log p, w=c p^z, alpha=2/(p-1)=4, P=p^{alpha p}=p^6=11.390625, S={|Im z|<pi/(2 Lam)} = {Re w>0} locally.
Leading form: u=C w^4 e^{-w}(1+O(1/w)), C^{p-1}=Lam^2 p^{alpha p}.
Backward equation: F(z)=u''(z+1)+2F(z+1)-F(z+2). It continues F leftwards, and u=F^{2/3}.

Step 2, analytic tail solution. Work with h where u=C w^4 e^{-w} h on {Re w>K,|w|>R}. The value at w uses pw and p^2 w.
Distance to the boundary grows by (p-1)K, so Cauchy estimates bound the two derivatives. log h contracts by about 1/p.

Step 3, real pulse = analytic solution on the real tail (WRITE THIS FIRST, main risk).
 a. Crude bounds: |u^{(k)}(x)| <= M^k k! (a+k/eps)^k u(x), a=p^{|x|}. Induction through u''=Delta F. The advance term costs
    (pa+k/eps)^k, but F(x+1)/u(x) <= C exp(-eps(p-1)a) and k log((pa+k/eps)/(a+k/eps)) <= eps(p-1)a, so it closes exactly.
    Weights (a+k/eps)^k are submultiplicative as needed for the chain rule. Gives Gevrey order 2, finite constants.
 b. Upgrade to |d_x^k log u| <= C^k (k!)^s p^x on the tail with some finite s: propagate forward from one unit interval with
    W(x+1)=-log int_0^2 k(s)e^{-pW(x+s)}ds. The main part is p*E[W^{(k)}(x+s)] (an average, no loss). The remaining cumulants are
    O(C_k) since E s = O(p^{-x}). The long part of the kernel is super-exponentially small against bound a.
 c. D = log u - log(analytic solution). n backward steps give D(w)=p^{-n} * (operator of order 2n) D(p^n w). In the variable
    w_n=p^n w the operator has coefficients up to p^{n^2}, while bound b gives d_w^k ~ w_n^{1-k}, that is p^{-2n^2} at k=2n.
    So D -> 0 for any finite Gevrey order. The crude bound a alone is NOT enough here (d_w^k bounded only, p^{n^2} loses).
Then u and F are analytic near the whole real line (continue left, F>0 on R). By evenness the left tail is analytic too.
For each y<pi/(2 Lam), u and F are analytic and nonzero on {|Im z|<=y, |Re z|>=X(y)}.

Step 4, limit. With T=2 pi 2^N, u/(C w^4) at w+iT tends locally uniformly to f on Re w>K. f~e^{-w} and
 f(w)^p=f''(pw)+2P f(pw)^p-P^2 f(p^2 w)^p. Relative exponents of f are generated from p^2-p=3/4 and p^3-p=15/8 by sums and
 multiplication by p, all in Z[1/2], and those with large denominators are large. The same backward formula carries convergence
 down to a neighbourhood of w0, because f is nonzero at and to the right of p w0.

Step 5, u and F analytic in S. Let b<pi/(2 Lam) be the lowest height where F fails to continue. Take z1 with F singular at z1 and
 analytic at z1+1, z1+2 (exists since the right tail is fine). F(z1)=u''(z1+1)+..., so u is singular at z1+1, so F(z1+1)=0
 with order j not divisible by 3. Then F(z1-n) is singular for all n>=0:
 - exponents in zeta lie in Z[1/3], so half-integers never occur, and F singular with F=u^{3/2} implies u singular.
 - while the leading exponent is >=0, let nu = lowest non-integer exponent. nu(F)>=nu(u), and u'' lowers it by 2, so
   nu(F at next point) = nu(u)-2, strictly below all other terms. So nu drop
[... 2218 more characters cut ...]
````

### TOOL RESULT  2026-12-27T19:58:26

````
[setup line removed]

## Main target
Theorem. Let p=3/2. For every even continuous log-concave u>0 with u->0 at both infinities and
u(x)=int_{-1}^{1}(1-|s|)u(x-s)^p ds, the limit of p^{-x} log(1/u(x)) as x->+infinity does not exist.
Equivalently the periodic function L is never constant. This is the "universal nonconvergence" side of the question.

## What counts as settled
A complete proof for every pulse in the class at p=3/2. The only computer part is a rigorous enclosure of one simple
complex zero of one explicit function H (no pulse profile is computed, no uniqueness of pulses is used).

## Routes
Notation: F=u^p, Lam=log p, w=c p^z, alpha=2/(p-1)=4, P=p^{2p/(p-1)}=p^6, S={|Im z|<pi/(2 Lam)}.

Route A (best): suppose L=c is constant and continue u into the complex strip S.
1. Real tail asymptotics, u = C w^alpha e^{-w}(1+O(1/w)). KNOWN (proposer's proof.md, sections 5-10, to be re-derived briefly).
2. Analytic tail solution with constant c in {Re w>K, |w|>R}, by the backward equation
   F(z)=u''(z+1)+2F(z+1)-F(z+2). ROUTINE (log-contraction with factor about 1/p, Cauchy estimates cost nothing since w->pw
   moves away from the boundary).
3. The real pulse equals that analytic solution on the tail. ROUTINE BUT THE MOST DELICATE STEP. n backward steps lose 2n
   derivatives. Needs Gevrey-type bounds |d_x^k log u| <= C^k (k!)^s p^x. See brief for the mechanism. Not written out yet.
4. The limit at height T=2 pi 2^N: u(w+iT)/(C(w+iT)^alpha) -> f(w), with f~e^{-w} and
   f(w)^p = f''(pw)+2P f(pw)^p - P^2 f(p^2 w)^p. ROUTINE (all exponents lie in Z[1/2], so the phases tend to 1).
5. u and F are analytic in all of S. If not, take the lowest singular height and the rightmost singular point of a chain
   z1, z1-1, ... The backward equation then forces singularities at every z1-n, but the left tail (evenness) is analytic.
   ROUTINE (exponent bookkeeping, worked out in the brief).
6. f^p has a simple zero w0 with Re w0>0. By Hurwitz F has a simple zero in S, so u=F^{2/3} is not analytic there.
   This contradicts step 5. NUMERICALLY CLEAR, certification routine (interval arithmetic plus Rouche).

Route B: the Fourier transform of u has double zeros at 2 pi k, k nonzero. Compare with large-frequency asymptotics from a
constant-L tail. Checked by hand: the formal tail series is consistent with these zeros, so no direct contradiction. Dropped.

Route C: rigorous cover of all profiles plus certified phase comparison of size 1e-10 (the proposer's suggestion).
Global compactness cover at that accuracy is open in practice. Fallback only.

## Probe
- probe/f_zero.py: f stays positive on the real axis for w in [0.5,3]. My first guess (a real zero) was wrong.
- probe/czero.py: H=f^p e^{pw} has many complex zeros with Re w>0. The rightmost one near the axis is
  w0=4.0795753825938+3.8224233671031i, H'(w0)=0.628-0.0097i (simple).
- probe/winding.py: winding number 1 on |w-w0|=0.3, min |H|=0.176 there (64 samples, floating point, not certified).
  |H-1|<=0.32 sampled on Re w=6, so the principal root is the right branch at p w0 (Re = 6.12).
- probe/finite_T.py: exact lattice recursion with constant c=1 at finite height. Zeros of F minus iT are
  4.07681+3.79413i (T=201), 4.079157+3.815949i (T=804), 4.0794701+3.8207993i (T=3217), 4.0795490+3.8220170i (T=12868).
  They converge to w0 with error about 1/T. This supports steps 2, 4 and 6 together.
- An earlier run of that script at 40 digits was rounding noise. Depth n loses about n^2 log10(p) digits.
- No counterexample was found. Fourier size e^{-2 pi pi/(2 Lam)}=2.7e-11 matches the proposer's coefficient 3.5e-11 in order
  of magnitude, which fits the strip S being the relevant one.

## The bar
Proposal text and proof.md (dl/hertz): L exists, is C^1, positive and periodic for all p>1, and is nonconstant for p>=48.
At 3/2 only uncertified numerics (peak-to-trough about 1.4e-10, section 19). Two web searches found no paper on this phase question.

## Ope
[... 847 more characters cut ...]
````

### TOOL RESULT  2026-12-27T19:58:26

````
[setup line removed]
Closest earlier result: github.com/DelicateNorman/hertz-tail-phase (proposer, commit f6008b3), proof.md sections 5-10 and the large-p comparison: L exists, is periodic and C^1 for all p>1, and is nonconstant for p>=48. At p=3/2 it gives only uncertified numerics (section 19).

Papers: standard and extended web searches on the pulse tail, the abstract equation, analytic continuation, and uniqueness. Papers opened are listed per target. None treats the phase question at p=3/2.
Citing papers: 0808.3059 FAILED in the citing script (replaced by web searches, no list of its citers seen). 1105.3364 has 52 citers (34 after the word filter). English-Pego 2005 has 111 citers in OpenAlex (titles read). 1209.0043 has 6, 1911.06018 has 1, 1206.1468 has 16. No title is on the question. Closest ones opened.
Public issues: 0 name PC-9010723. Proposal #10723 has one automatic comment, no proof or sketch by a reviewer. #6072 (PC-844, dimer, accepted) gives only two-sided bounds exp[-C(3/2)^x] with different constants, no limit and no phase.
Theses: three thesis queries plus two web searches. Two Oxford MSc-type theses on granular chains (hosted at math.ucla.edu/~mason, 2009 and "Nonlinear Waves in Granular Lattices") were text-searched: no double-exponential tail section, one only cites Chatterjee. NOT readable: UMass 2016 "Studies on Lattice Systems Motivated by PT-Symmetry and Granular Crystals" (doi 10.7275/8890327.0, timeout) and Caltech thesis 7022 (timeout).
GitHub: 56 of the 57 URLs in the code list downloaded and searched by keyword (the 57th is the proposer's file, already in dl/hertz). No other one mentions Hertzian chains, granular chains, solitary waves or advance-delay equations. Repository search: nothing. The proposer's repository has one commit, and its proof.md is unchanged from our copy. The 50 most recently updated repositories of that account were listed by name only: no second one on this topic.
Zenodo and personal pages: two Zenodo API queries (0 and 1 hits, the hit is unrelated), one extended web search for Zenodo 2026, two web searches with github.io / preprint / 2026. Nothing.

## Main target (p=3/2, no pulse has a limit)
Abstract statement: let k be the triangle kernel on [-1,1] and p=3/2. No positive even log-concave decaying solution of
u=k*u^p has -log u(x) ~ c p^x with c constant. Equivalently the 1-periodic coefficient in the double-exponential tail is never constant.

Queries: "Hertzian ... double-exponential decay tail ... periodic prefactor limit does not exist", "nonlinear convolution equation
u=k*u^p compact kernel ... periodic", "advance-delay ... complex strip singularities ... periodic function not constant",
"near-constancy branching Bottcher case", "periodic function Bottcher/Poincare nonconstant Julia set", "coagulation diagonal kernel
... periodic", "G(z) exp(-gamma 2^z) oscillating gamma", "discrete Burgers ... double exponential ... periodic coefficient",
"uniqueness ... u^{3/2} analytic continuation complex zeros".

Found, physics side (constant assumed or only bounds):
- 0808.3059 lines 435-466, Eqs. (23)-(27): f(s)=C n^s, "C is an arbitrary constant". Heuristic, no periodic freedom mentioned.
- 1612.03977 lines 308-326: phi(xi+n)<=phi(xi)^{(3/2)^n}. Upper bound along integer shifts only.
- 1105.3364 (keyword passages): doubly exponential decay, shown numerically.
- English-Pego 2005: abstract only (AMS PDF refused, 403). It proves double-exponential decay. Whether the text says anything on the
  leading coefficient is NOT checked. The later papers above quote it only for the decay.
- 1209.0043 lines 234-262, Eqs. (13)-(14) (Ben-Naim, Krapivsky, discrete Burgers, power 2): same shift relation psi(z)=2 psi(z-1),
  solved by a constant gamma=0.818. The periodic solution is overlooked there too. Good citation: a second system with the same question.
- 1911.06018 section 2.4, Corollary 11 (Herrmann, Matthies): general decay bounds for u=b*V type equations, no tail coefficient.
- 2004.00829: uniqueness on
[... 2284 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T19:58:28

````
command:
cd /WORK/PC-9010723; cat out/log.md out/sources.md input/proposal_comments.md; cat input/proposal_issue.md | head -c 6000; wc dl/hertz/*; ls probe runs dl; python3 -I /TOOLS/list_issues.py PC-9010723 --comments 10723 | tail -30
````

### TOOL RESULT  2026-12-27T19:58:29

````
- 2026-12-27 15:24 UTC Read the problem and proposal. No answers posted.
- 2026-12-27 15:28 UTC Tested the limiting tail profile for a constant coefficient. It has no zero on the real axis in the tested range (dead end for a real zero). It has a simple complex zero near 4.07958+3.82242i (floating point, not certified).
- 2026-12-27 15:28 UTC Tested the exact lattice recursion at finite height. A first run at 40 digits was rounding noise. At 160 digits the zeros converge to the same point with error about 1/T.
- 2026-12-27 15:28 UTC Two public searches found no paper on the phase question. Decision recorded in the plan.
- 2026-12-27 19:58 UTC Public search on papers, citing papers, issues, theses, repositories and Zenodo. No source settles the phase question at exponent 3/2. Two theses and the full text of English and Pego could not be opened.
# Sources
- https://github.com/DelicateNorman/hertz-tail-phase (commit f6008b3f32be5f59e973b34666c17717d9202f7b), proof.md sections 5 to 10 and 19. Taken: existence and regularity of the periodic function L, the refined tail asymptotics, the exploratory numbers at exponent 3/2.
- https://arxiv.org/abs/0808.3059v3 Section III.3, Eqs. (20) to (27). Taken: the heuristic shift relation for the tail and its constant-coefficient solution.
- https://arxiv.org/abs/1105.3364v1 abstract and keyword passages. Taken: existence of bell-shaped waves.
- https://arxiv.org/abs/0704.3952 Theorem 2.4. Taken: for polynomial Poincaré equations the periodic function is constant only for maps conjugate to a power or a Chebyshev polynomial.
- https://arxiv.org/abs/1206.1468 Theorem 1.3. Taken: a nonconstant analytic periodic amplitude for quadratic maps, as a related result.
- https://arxiv.org/abs/1209.0043 Eqs. (13) and (14). Taken: the same shift relation for a discrete Burgers front, solved there with a constant coefficient.
- https://arxiv.org/abs/1612.03977 Eq. (20). Taken: the short upper bound that gives double-exponential decay.
- https://arxiv.org/abs/1911.06018 Section 2.4. Taken: general decay estimates for nonlinear convolution equations, with no tail coefficient.
- https://arxiv.org/abs/2004.00829 introduction and Main Result 2. Taken: uniqueness is known there for bilinear laws only.
- https://arxiv.org/abs/2504.12171 numerical section. Taken: fast decay of a semi-discrete Burgers wave is observed, not proved.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/6072 Taken: two-sided tail bounds for dimer chains with different constants.
- https://doi.org/10.1090/S0002-9939-05-07851-2 abstract only, the full text was not reachable. Taken: double-exponential decay is proved there.
# Comments on proposal #10723 (1)

## Schuture, 2026-12-27T14:46:01Z

Thank you for proposing this problem to Physics Commons.

What happens next:
1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection.
2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you.
3. We post the outcome and any questions in this thread. Please answer questions here.

This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread.

<sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub>
# [Newly posed problem] Does the leading double-exponential tail of a Hertz pulse retain lattice phase?

### Origin

Newly posed from my own research

### Field

Nonlinear acoustics — solitary strain pulses in uncompressed granular chains.

### Statement

For identical elastic spheres with no precompression, in units of one lattice spacing and unit wave speed, consider a compressive traveling strain $r_j(t)=u(j-t)$. Put $p=3/2$. Take every even continuous $u:\mathbb R\to(0
[... 6215 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T19:58:29

````
command:
cd /WORK/PC-9010723; sed -n '1,340p' dl/hertz/proof.md
````

### TOOL RESULT  2026-12-27T19:58:29

````
# Does a Hertz pulse remember lattice phase?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. A new question on solitary waves, with results for review.

## 1. One contact spacing

Let $K(t)=(1-|t|)_+$. Consider even, strictly positive, continuous functions $u$ on the real line tending to zero at both ends, with $\log u$ concave, that solve
$$
 u(x)=\int_{-1}^1 K(t)u(x-t)^p\,dt .
 \tag{1}
$$
The exponent for elastic spheres is $p=3/2$. The maximum is centered at zero and the speed is normalized to one. No uniqueness assumption is made.

**Question.** For $p=3/2$, must the real-variable limit
$$
 \lim_{x\to+\infty} p^{-x}\log\frac1{u(x)}
$$
fail to exist for every such pulse? Prove this, or exhibit or prove existence of one such pulse with a limit.

The following partial results are proved below for $p>1$. The class is nonempty. For each pulse there is a positive, continuously differentiable function $L$ of period one such that
$$
 p^{-x}\log\frac1{u(x)}=L(x)+O((1+x)p^{-x}).
$$
We give the next terms and finite inequalities for $L$. For **every** $p\ge48$ we prove $L(0.45)>L(0.88)$ for all pulses in this class.

Thus the question for spheres is whether $L$ is necessarily nonconstant. One must distinguish successive integer translates of a fixed phase from arbitrary real positions. The numerical signal at $3/2$ looks extremely small. Our estimates for large exponents do not settle it.

\newpage

## 2. From the chain to the phase question

For a row of identical particles without static compression, take the repulsive force at overlap $r$ to be $(r_+)^p$. In suitable units the bond strains obey
$$
 \ddot r_j=(r_{j-1})_+^p-2(r_j)_+^p+(r_{j+1})_+^p.
$$
A positive wave $r_j(t)=u(j-t)$ satisfies
$$
 u''(x)=u(x-1)^p-2u(x)^p+u(x+1)^p .
$$
This is equivalent to (1) with vanishing ends: the second distributional derivative of $K$ gives the three point masses, and the affine integration ambiguity vanishes. At speed $c>0$, replace the strain amplitude by $c^{2/(p-1)}$ for the same profile coordinate $j-ct$. This multiplication does not affect the normalized tail limit.

The double-exponential scale is classical [1–3]. Ahnert and Pikovsky [2, Section III C] approximate the integral at its dominant endpoint. After dropping a logarithmic correction their equation for $W=-\log u$ is $W(x+1)=pW(x)$. They use $W(x)=C p^x$. The reduced equation also admits $p^x L(x)$ with a periodic $L$. It does not determine which phases the nonlinear pulse selects.

A modulation of $L$ is a change in the leading exponent, not a small periodic factor multiplying the strain. It matters, for example, when extrapolating the very weak contact force ahead of a pulse from samples taken at a fixed crossing phase. Even a precise mean slope in a double-logarithm plot need not detect it.

We give proofs of the relevant tail properties under the stated shape assumption. We do not assume that all possible traveling waves are log-concave.

\newpage

## 3. Producing log-concave pulses

We include a compactness argument to ensure the shape restriction is not vacuous. Let $r=(p+1)/p$, $r'=p+1$ and $Tf=K*f$. Young's convolution inequality gives a bounded map $T:L^r\to L^{r'}$ since $K\in L^{(p+1)/2}$. Write
$$
 E(f)=\int f Tf .
$$
This quadratic form is positive semidefinite because $K$ is the convolution square of the indicator of $[-1/2,1/2]$. Indeed $E(f)$ is the squared $L^2$ norm of convolution with this indicator for real $f$, first on test functions, then by continuity.

Start with a positive even Gaussian of unit $L^r$ norm and iterate
$$
 f_{j+1}=\mathcal T f_j,\qquad
 \mathcal T f=\frac{(Tf)^p}{\|(Tf)^p\|_r}.
$$
Evenness, positivity and log-concavity are preserved by convolution and positive powers; for convolution use the Prékopa–Leindler inequality on the two translated products. The tent is log-concave on its support. The next iterate is the unique real norm-one maximizer of $\int g Tf_j$ by Hölder's inequality. Hence
$$
 E
[... 12881 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T20:04:54

````
command:
cd /WORK/PC-9010723; cat > notes.md <<'E'
# notes (working file)
Full proof scheme fixed 2026-12-27 (~20:15 UTC). Assume limit c exists. norm |g|_{r,x}=sum r^k/(k!)^2|g^(k)(x)| (pointwise algebra).
A. |u^(k)|<=u tau k! M^k (a+kap k)^k/(k+1)^2, a=p^|x| (induction via u''=Delta F).
B. y_r(x)=p^-x|W'-W'(x)|_{r,x} <= eta for all x>=X0: continuous induction in x; phase1 y(x+1)<=(1+C eta+Cp^-x)sup y up to T1=log_p(1/(theta r)),
   phase2 W'(x+1)=pW'(x)-(log Q)' with radius loss, increments C p^-x n^4/r eta. start y<=C(X0) r.
C. analytic solution h on Re w>K by contraction (weight 1/|w|+e^{-3Re w/4}). D=W_v-W_u, p^-x|D| recursion backward => D=0.
D. b=height of analyticity; Puiseux exponents nu(F_{n+1})=nu(u_n)-2, blow-up s'=2s/3+2<6. => u,F analytic in S.
E. h(w+i p^j 2pi 2^N)->g on Re w>0 by Vitali; G^2=g^3; G has simple zero w0 (Dirichlet series with rational coeffs) => contradiction.
General rational noninteger p=a/b: same, needs zero of G of order not divisible by a.
E
python3 -V; python3 -I -c "import mpmath,numpy,scipy;print(mpmath.__version__,numpy.__version__,scipy.__version__)"; nproc
mkdir -p out/src out/runs
cat > out/src/explore_zero.py <<'E'
# floating point exploration: zeros of the limiting function H for several exponents p
import sys, cmath, math
from fractions import Fraction as Fr
def coeffs(p, L):
    al=2/(float(p)-1); P=float(p)**(al*float(p)); g1=p*p-p; g2=p**3-p
    # exponent set
    S={Fr(0)}; gens=set(); 
    # closure under mu=p*lam, p*lam+g1, p^2 lam+g2, sums
    todo=[Fr(0)]
    S=set([Fr(0)])
    while todo:
        x=todo.pop()
        new=[p*x,p*x+g1,p*p*x+g2]+[x+y for y in list(S)]
        for n in new:
            if n<=L and n not in S: S.add(n); todo.append(n)
    ex=sorted(S); a={Fr(0):1.0}; b={Fr(0):1.0}; q=1/float(p)
    A=[(Fr(0),1.0)]
    for mu in ex[1:]:
        v=0.0
        t=mu/p
        if t in a: v+=a[t]*(1+float(t))**2
        t=(mu-g1)/p
        if t>=0 and t in b: v+=2*P*b[t]
        t=(mu-g2)/(p*p)
        if t>=0 and t in b: v-=P*P*b[t]
        b[mu]=v
        # h=H^q : mu*a_mu = sum_{nu>0} (q*nu-(mu-nu)) b_nu a_{mu-nu}
        s=0.0
        for nu in ex[1:]:
            if nu>mu: break
            d=mu-nu
            if d in a: s+=(q*float(nu)-float(d))*b[nu]*a[d]
        a[mu]=s/float(mu)
    return ex,a,b,P,g1,g2
def mk(p,L):
    ex,a,b,P,g1,g2=coeffs(p,L)
    E=[(float(m),b[m]) for m in ex]
    def H(w):
        s=0;d=0
        for m,c in E:
            t=c*cmath.exp(-m*w); s+=t; d-=m*t
        return s,d
    return H,ex,a,b,P
if __name__=="__main__":
    for arg in sys.argv[2:]:
        p=Fr(arg); L=Fr(sys.argv[1])*(p*p-p)
        H,ex,a,b,P=mk(p,L)
        g1=float(p*p-p); s1=math.log(2*P)/g1
        found=set()
        for i in range(12):
            for j in range(16):
                w=complex(s1*(0.75+0.05*i),(j+0.5)/16*2*math.pi/g1)
                for _ in range(40):
                    v,d=H(w)
                    if d==0: break
                    st=v/d
                    if abs(st)>1: st/=abs(st)
                    w-=st
                    if abs(st)<1e-13: break
                    if w.real<s1*0.5 or w.real>3*s1: break
                else: continue
                if abs(st)<1e-11 and w.real>s1*0.5: found.add((round(w.real,8),round(w.imag,8)))
        z=sorted(found,reverse=True)[:5]
        print("p",arg,"P",round(P,4),"n exps",len(ex),"s1",round(s1,4))
        for r in z:
            w=complex(*r); print("   zero",r,"H'",H(w)[1])
E
time timeout 600 python3 -I out/src/explore_zero.py 14 3/2 5/2 4/3 5/3 7/4 7/2 5/4
````

### TOOL RESULT  2026-12-27T20:05:13

````
Python 3.12.9
1.4.1 2.3.4 1.16.3
1
p 3/2 P 11.3906 n exps 170 s1 4.1679
   zero (4.29384884, 12.99342769) H' (0.7299110675712069+0.09184756957131929j)
   zero (4.0795755, 3.82242346) H' (0.6281827838236381-0.009685117838786854j)
   zero (3.26250696, 8.73099636) H' (4.169748837585927-0.4537606734397011j)
p 5/2 P 21.2064 n exps 41 s1 0.9993
   zero (0.99974351, 0.84571469) H' (3.759317181027338+0.15763486787390438j)
   zero (0.99974351, -0.84571469) H' (3.759317181027338-0.15763486787390438j)
p 4/3 P 9.9887 n exps 981 s1 6.7379
   zero (6.87416368, 6.19699662) H' (0.3423212983047408-0.010808459735466928j)
   zero (6.58734405, 20.80928379) H' (0.5819128271684374-0.0010527693410288905j)
   zero (5.08381923, 5.3137852) H' (-2.5887943902734163+0.2223639275516631j)
   zero (4.90968166, 3.91000538) H' (-6.088507420842283-5.862216118804137j)
p 5/3 P 12.8601 n exps 181 s1 2.9225
   zero (2.84279166, 2.6713117) H' (1.0513301146769076+0.039055010369668894j)
   zero (2.16402931, 4.99262146) H' (6.107639262206249+4.431026972974544j)
p 7/4 P 13.62 n exps 180 s1 2.5179
   zero (2.43095589, 2.27580641) H' (1.2672873912426468-0.028317200468749644j)
   zero (1.77138341, 3.90414937) H' (5.036740348190025+7.735923869132202j)
   zero (1.44227968, 4.38546606) H' (45.890190846655145+108.24449491454595j)
   zero (1.3734179, 3.26304551) H' (65.0214441229737+94.88577506792328j)
p 7/2 P 33.3726 n exps 28 s1 0.4801
   zero (0.48010115, 1.07720041) H' (8.750037735666423+0.015693401824905414j)
   zero (0.48010115, 0.35895623) H' (8.750037736671398-0.015693276179796583j)
   zero (0.48010115, -0.35895623) H' (8.750037736671398+0.015693276179796583j)
p 5/4 P 9.3132 n exps 3523 s1 9.3587
   zero (9.87951563, 8.64885519) H' (0.22110384254966645-0.005015343536345863j)
   zero (8.79912988, 29.85594848) H' (0.37980670605911004+0.057910734532995105j)
   zero (7.43214109, 7.93167062) H' (-0.7188070628665955+0.19773811810435968j)
   zero (7.42597892, 5.79587971) H' (-3.3882616476231755-1.8542131402024322j)
   zero (7.07623575, 19.4470145) H' (8.154793601790404-4.905292716190371j)

real	0m19.739s
user	0m19.708s
sys	0m0.021s
````

### TOOL CALL Bash  2026-12-27T20:07:35

````
command:
cd /WORK/PC-9010723/out; cat > verify.py <<'E'
#!/usr/bin/env python3
"""Checker for: at p = 3/2 no Hertz pulse of the stated class has a limit of p^(-x) log(1/u(x)).

Standard library only (mpmath is used, if present, only as an extra cross-check of the exponential).
Run: python3 -I verify.py        Exit code 0 only if every claim passes.
All certified numbers are exact fractions or integer balls with outward error bounds.
Sections quoted below are sections of proof.md.
"""
import sys, random
from fractions import Fraction as Fr
from bisect import bisect_right

BITS = 220
ONE = 1 << BITS

# ---------------------------------------------------------------- ball arithmetic
# A real ball is a pair (m, e) of integers. It means every real y with |y*2^BITS - m| <= e.
def ball(q):
    q = Fr(q)
    return ((q.numerator << BITS) // q.denominator, 1)
def badd(a, b): return (a[0] + b[0], a[1] + b[1])
def bneg(a): return (-a[0], a[1])
def bmul(a, b):
    err = abs(a[0]) * b[1] + abs(b[0]) * a[1] + a[1] * b[1]
    return ((a[0] * b[0]) >> BITS, (err >> BITS) + 2)
def bscale(a, q):
    """ball times an exact fraction"""
    q = Fr(q)
    return (a[0] * q.numerator // q.denominator, a[1] * abs(q.numerator) // q.denominator + 2)
def bup(a): return Fr(abs(a[0]) + a[1], ONE)          # upper bound of |y|
def blow(a): return Fr(max(abs(a[0]) - a[1], 0), ONE)  # lower bound of |y|

def cexp(re, im):
    """balls for the real and imaginary part of exp(re + i im), re and im exact fractions"""
    re, im = Fr(re), Fr(im)
    k = 0
    while (abs(re) + abs(im)) / 2**k > Fr(1, 2):
        k += 1
    k += 6
    x, y = ball(re / 2**k), ball(im / 2**k)            # |x|+|y| <= 1/128
    sr, si = (ONE, 0), (0, 0)
    tr, ti = (ONE, 0), (0, 0)
    n = 0
    while n < 40:
        n += 1
        tr, ti = (badd(bmul(tr, x), bneg(bmul(ti, y))), badd(bmul(tr, y), bmul(ti, x)))
        tr, ti = bscale(tr, Fr(1, n)), bscale(ti, Fr(1, n))
        sr, si = badd(sr, tr), badd(si, ti)
    # remainder of the Taylor series: at most 2*(1/128)^41/41! < 2^-287-160 < 2^-BITS
    sr, si = (sr[0], sr[1] + 1), (si[0], si[1] + 1)
    for _ in range(k):
        sr, si = badd(bmul(sr, sr), bneg(bmul(si, si))), bscale(bmul(sr, si), 2)
    return sr, si
def exp_up(q):
    r, _ = cexp(q, 0)
    return Fr(r[0] + r[1], ONE)
def exp_low(q):
    r, _ = cexp(q, 0)
    return Fr(r[0] - r[1], ONE)

def dec(q, n, up):
    """decimal string of the fraction q, rounded up or down in the last of n digits"""
    s = Fr(q) * 10**n
    k = -((-s.numerator) // s.denominator) if up else s.numerator // s.denominator
    sg = "-" if k < 0 else ""
    k = abs(k)
    return f"{sg}{k // 10**n}.{k % 10**n:0{n}d}"

# ---------------------------------------------------------------- the limiting Dirichlet series, p = 3/2
P32 = Fr(3, 2)
PP = P32**6                       # P = p^(2p/(p-1)) = p^6
G1 = P32**2 - P32                 # 3/4
G2 = P32**3 - P32                 # 15/8

def exponents(L):
    """all exponents <= L of the smallest additive semigroup with 0 closed under
       x -> p x, p x + 3/4, p^2 x + 15/8"""
    S = {Fr(0)}; todo = [Fr(0)]
    while todo:
        x = todo.pop()
        new = [P32 * x, P32 * x + G1, P32**2 * x + G2] + [x + y for y in S]
        for n in new:
            if n <= L and n not in S:
                S.add(n); todo.append(n)
    return sorted(S)

def series(L):
    """exact coefficients: H = sum b e^{-lam w}, h = H^(2/3) = sum a e^{-lam w}, from equation (17)"""
    ex = exponents(L)
    a, b = {Fr(0): Fr(1)}, {Fr(0): Fr(1)}
    for mu in ex[1:]:
        v = Fr(0)
        t = mu / P32
        if t in a: v += a[t] * (1 + t)**2
        t = (mu - G1) / P32
        if t in b: v += 2 * PP * b[t]
        t = (mu - G2) / P32**2
        if t in b: v -= PP**2 * b[t]
        b[mu] = v
        # H h' = (2/3) H' h  gives  mu a_mu = sum_{0<nu<=mu} ((2/3) nu - (mu-nu)) b_nu a_{mu-nu}
        s = Fr(0)
        for nu in ex[1:bisect_right(ex, mu)]:
            d = mu - nu
            if d in a and b[nu]:
                s += (Fr(2, 3) * nu - d) * b[nu] * a[d]
        a[mu] = s / mu
    return ex, a, b

def cube_root_low(q):
    """a fraction r with r^3 <= q, for q > 0"""
    n = int(q * 2**180); lo, hi = 0, 1 << 100
    while hi - lo > 1:
        m = (lo + hi) // 2
        if m**3 <= n: lo = m
        else: hi = m
    return Fr(lo, 2**60)

def majorant_step(sigma, beta):
    """upper bound of the right side of (19) at beta"""
    q = Fr(49, 16) * exp_up(-Fr(3, 8) * sigma)           # (1+lam)^2 e^{-(p-1) lam sigma} at lam = 3/4
    mono = sigma / 2 >= Fr(8, 7)                         # this function of lam decreases for lam >= 3/4
    A = 1 - cube_root_low((1 - beta)**2)                 # 1-(1-beta)^(2/3)
    t1 = 2 * PP * exp_up(-G1 * sigma) * (1 + exp_up(-Fr(3, 8) * sigma) * beta)
    t2 = PP**2 * exp_up(-G2 * sigma) * (1 + exp_up(-Fr(15, 16) * sigma) * beta)
    return q * A + t1 + t2, A, mono

SIGMA0, BETA = Fr(27, 5), Fr(3, 5)
W0 = (Fr(40795753826, 10**10), Fr(38224233671, 10**10))
RHO = Fr(1, 20)

def zero_certificate(ser, center, rho, A0, B0):
    """Bounds for H, H', H'' near center from equation (17), then Rouche with the linear part.
       Returns (ok, |H(center)| upper, |H'(center)| lower, sup|H''| upper)."""
    ex, a, b = ser
    L = ex[-1]
    cr, ci = center
    terms = {}                                           # exponent -> exact coefficient
    def put(m, c):
        if c: terms[m] = terms.get(m, 0) + c
    for lam in ex:
        put(P32 * lam, a[lam] * (1 + lam)**2)
        put(P32 * lam + G1, 2 * PP * b[lam])
        put(P32**2 * lam + G2, -PP**2 * b[lam])
    hr = hi = dr = di = (0, 0)
    second = Fr(0)
    s = cr - rho
    for m, c in terms.items():
        er, ei = cexp(-m * cr, -m * ci)
        er, ei = bscale(er, c), bscale(ei, c)
        hr, hi = badd(hr, er), badd(hi, ei)
        dr, di = badd(dr, bscale(er, -m)), badd(di, bscale(ei, -m))
        second += abs(c) * m * m * exp_up(-m * s)
    # tails: all exponents lam > LL not in the list. LL = L is allowed since the list has every exponent <= L.
    # sum_{lam>L} |a| (1+lam)^2 (p lam)^k e^{-p lam s} <= A0 * sup_{lam>=L} (1+lam)^2 (p lam)^k e^{-lam (p s - sigma0)}
    gap = P32 * s - SIGMA0
    ok = gap > 0 and L * gap >= 4 * 1 + 0                # then every sup below is attained at lam = L
    e = exp_up(-L * gap)
    ta = [A0 * (1 + L)**2 * (P32 * L)**k * e for k in range(3)]
    gb = P32 * s - SIGMA0
    tb = [2 * PP * exp_up(-G1 * s) * B0 * (P32 * L + G1)**k * exp_up(-L * gb) for k in range(3)]
    gc = P32**2 * s - SIGMA0
    tc = [PP**2 * exp_up(-G2 * s) * B0 * (P32**2 * L + G2)**k * exp_up(-L * gc) for k in range(3)]
    tail = [ta[k] + tb[k] + tc[k] for k in range(3)]
    h0 = bup(hr) + bup(hi) + tail[0]
    d_lo = max(blow(dr), blow(di)) - tail[1]
    d2 = second + tail[2]
    good = ok and h0 + d2 * rho**2 / 2 < d_lo * rho
    return good, h0, d_lo, d2

# ---------------------------------------------------------------- Puiseux series for the singularity lemma
def p_mul(f, g, cut):
    r = {}
    for x, c in f.items():
        for y, d in g.items():
            if x + y <= cut: r[x + y] = r.get(x + y, 0) + c * d
    return {k: v for k, v in r.items() if v}
def p_pow_unit(f, q, cut):
    """(1+g)^q for g with positive exponents, exact, truncated"""
    g = {k: v for k, v in f.items() if k}
    out, t, m = {Fr(0): Fr(1)}, {Fr(0): Fr(1)}, 0
    while t:
        m += 1
        t = {k: v * (q - m + 1) / m for k, v in p_mul(t, g, cut).items()}
        t = {k: v for k, v in t.items() if v}
        for k, v in t.items(): out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v}
def isbad(e): return e < 0 or e.denominator != 1
def nu(f): return min((k for k in f if isbad(k)), default=None)
def chain_test(num, den, m, steps, rng, cut0, special=None):
    """exact Puiseux continuation F_{n+1} = u_n'' + 2F_n - F_{n-1}, u = F^{den/num}. The leading coefficient of
       each F is scaled to one before the power is taken (only exponents and nonvanishing matter, so a nonzero
       constant factor of u is replaced by one). Returns the list of nu(F_n)."""
    q = Fr(den, num)
    Fm = {Fr(k): Fr(rng.randint(-5, 5)) for k in range(0, 4)}
    F = {Fr(m): Fr(1)}
    for k in range(1, 3): F[Fr(m + k)] = Fr(rng.randint(-5, 5))
    Fm = {k: v for k, v in Fm.items() if v}; F = {k: v for k, v in F.items() if v}
    if special == "cancel":                              # make the regular part of F_1 vanish to high order
        Fm = {k: 2 * v for k, v in F.items()}
    out = []
    width = Fr(cut0)
    for _ in range(steps):
        e = min(F); lead = F[e]
        unit = {k - e: v / lead for k, v in F.items() if k - e <= width}
        U = {k + q * e: v for k, v in p_pow_unit(unit, q, width).items()}
        U2 = {k - 2: v * k * (k - 1) for k, v in U.items() if k * (k - 1)}
        G = dict(U2)
        top = q * e + width - 2                          # exponents above top are not reliable any more
        for k, v in F.items(): G[k] = G.get(k, 0) + 2 * v
        for k, v in Fm.items(): G[k] = G.get(k, 0) - v
        G = {k: v for k, v in G.items() if v and k <= top}
        if not G: return out
        width = min(width, top - min(G))
        out.append(nu(G))
        Fm, F = F, G
    return out

# ----------------------------------------------------------------
def main():
    rng = random.Random(20261227)
    allok = True
    def line(s): print(s, flush=True)

    # self-test of the exponential
    st = True
    for _ in range(60):
        x, y = Fr(rng.randint(-10**6, 10**4), 10**4), Fr(rng.randint(-10**6, 10**6), 10**4)
        r, i = cexp(x, y)
        # e^{z} e^{-z/2} e^{-z/2} = 1 and |e^z| = e^x, tested with balls
        r2, i2 = cexp(-x / 2, -y / 2)
        a1, a2 = badd(bmul(r2, r2), bneg(bmul(i2, i2))), bscale(bmul(r2, i2), 2)
        one, zer = badd(bmul(r, a1), bneg(bmul(i, a2))), badd(bmul(r, a2), bmul(i, a1))
        st &= abs(one[0] - ONE) <= one[1] and abs(zer[0]) <= zer[1]
    try:
        import mpmath
        mpmath.mp.dps = 50
        for _ in range(60):
            x, y = Fr(rng.randint(-10**6, 10**4), 10**4), Fr(rng.randint(-10**6, 10**6), 10**4)
            r, i = cexp(x, y)
            z = mpmath.exp(mpmath.mpc(mpmath.mpf(x.numerator) / x.denominator, mpmath.mpf(y.numerator) / y.denominator))
            tol = mpmath.mpf(10)**(-45) * abs(z)
            st &= abs(mpmath.mpf(r[0]) / ONE - z.real) <= mpmath.mpf(r[1]) / ONE + tol
            st &= abs(mpmath.mpf(i[0]) / ONE - z.imag) <= mpmath.mpf(i[1]) / ONE + tol
        note = "with mpmath at 50 digits"
    except ImportError:
        note = "without mpmath"
    line(f"self-test of the ball exponential ({note}): {'ok' if st else 'BAD'}")
    allok &= st

    # ---- claim 2: the equation in the variable w, exact test on w^(4-j) e^{-(1+lam) w}
    ok2 = True
    for alpha in (Fr(4), Fr(4, 3), Fr(1), Fr(7, 5)):
        for j in range(5):
            for lam in (Fr(0), Fr(3, 4), Fr(15, 8), Fr(-2, 7)):
                # (w d/dw)^2 of w^s e^{-t w} is (s^2 w^s - (2s+1) t w^{s+1} + t^2 w^{s+2}) e^{-t w}
                s, t = alpha - j, 1 + lam
                lhs = {s: s * s, s + 1: -(2 * s + 1) * t, s + 2: t * t}
                # right side of (7): w^(alpha+2)[h-2h'+h''+(2alpha+1)(h'-h)/w+alpha^2 h/w^2], h = w^-j e^{-lam w}
                h = {-j: Fr(1)}
                h1 = {-j: -lam, -j - 1: Fr(-j)}
                h2 = {-j: lam * lam, -j - 1: 2 * lam * j, -j - 2: Fr(j * (j + 1))}
                rhs = {}
                def acc(f, c, sh):
                    for k, v in f.items():
                        kk = k + sh + alpha + 2
                        rhs[kk] = rhs.get(kk, 0) + c * v
                acc(h, 1, 0); acc(h1, -2, 0); acc(h2, 1, 0)
                acc(h1, 2 * alpha + 1, -1); acc(h, -(2 * alpha + 1), -1); acc(h, alpha**2, -2)
                ks = set(lhs) | set(rhs)
                ok2 &= all(lhs.get(k, 0) == rhs.get(k, 0) for k in ks)
    # phases: the exponents 3/4 and 15/8 times (3/2)^j T with T = 2 pi 2^N are multiples of 2 pi for N >= j+3
    ph = all((g * P32**j * 2**(j + 3)).denominator == 1 for g in (G1, G2) for j in range(60))
    bad = (G2 * P32**5 * 2**4).denominator == 1          # negative control: N = 4 is too small for j = 5
    ok2 = ok2 and ph and not bad
    line(f"CLAIM 2: {'PASS' if ok2 else 'FAIL'}  algebra of the rigid tail equation (7) and of the phases in Section 8 "
         "(exact). The analytic part, Sections 2 to 6, is a written proof")
    allok &= ok2

    # ---- claim 3: singularity lemma, exact tests
    ok3, cases, mins = True, 0, 0
    for num, den in ((3, 2), (5, 2), (4, 3)):
        p = Fr(num, den)
        for m in range(1, 9):
            if m % num == 0: continue
            for special in (None, "cancel"):
                nus = chain_test(num, den, m, 4, rng, 5, special)
                prev = Fr(m) / p                         # nu(u_0)
                ok3 &= len(nus) >= 2 and nus[0] == prev - 2
                for n in range(1, len(nus)):
                    if nus[n] is None: ok3 = False; break
                    if nus[n - 1] < 0: ok3 &= nus[n] == nus[n - 1] / p - 2 and -2 * p / (p - 1) < nus[n] < nus[n - 1]
                    else: ok3 &= nus[n] <= nus[n - 1] - 2
                cases += 1; mins += len(nus)
    ctrl = chain_test(3, 2, 3, 3, rng, 5)                # negative control: order 3 at p = 3/2 is harmless
    ok3 = ok3 and all(x is None for x in ctrl) and len(ctrl) == 3
    line(f"CLAIM 3: {'PASS' if ok3 else 'FAIL'}  exponent rule of Lemma 7 on {cases} exact Puiseux chains ({mins} steps), "
         "and a zero of order 3 stays harmless (control). The lemma itself is a written proof")
    allok &= ok3

    # ---- claim 4: majorant and the simple zero
    val, A0, mono = majorant_step(SIGMA0, BETA)
    okm = val <= BETA and mono
    v2, _, _ = majorant_step(Fr(4), BETA)
    okm = okm and v2 > BETA                              # negative control
    ser = series(Fr(18))
    ex, a, b = ser
    s1 = sum(abs(b[x]) * exp_up(-x * SIGMA0) for x in ex[1:])
    s2 = sum(abs(a[x]) * exp_up(-x * SIGMA0) for x in ex[1:])
    okm = okm and s1 <= BETA and s2 <= A0                # consistency of the partial sums
    line(f"  majorant at sigma0={dec(SIGMA0,1,True)}: right side of (19) <= {dec(val,4,True)} <= 0.6. "
         f"Partial sums {dec(s1,4,True)} and {dec(s2,4,True)} over {len(ex)-1} exponents. At sigma=4 the test fails as it must")
    good, h0, d1, d2 = zero_certificate(ser, W0, RHO, A0, BETA)
    line(f"  at w0=4.0795753826+3.8224233671i: |G|<={dec(h0,5,True)}, |G'|>={dec(d1,4,False)}, |G''|<={dec(d2,3,True)} on |w-w0|<=0.05")
    good2, *_ = zero_certificate(ser, (W0[0] + Fr(1, 5), W0[1]), RHO, A0, BETA)
    ok4 = okm and good and not good2 and h0 <= Fr(1, 100) and d1 >= Fr(3, 5) and d2 <= 12
    line(f"CLAIM 4: {'PASS' if ok4 else 'FAIL'}  the limit function G has exactly one zero in |w-w0|<0.05 and it is simple "
         "(certified). The shifted centre w0+0.2 is refused (control)")
    allok &= ok4

    # ---- claim 5: the constants in Section 10, p >= 5/2
    # S(5/2) = 2 (5/2)^(10/3) >= 42, i.e. (5/2)^10 >= 21^3
    c = [Fr(5, 2)**10 >= Fr(21)**3]
    # powers of 28: rational upper bounds r with r^4 >= 28^(-k), k integer
    def up28(k):                                         # upper bound of 28^(-k/4)
        n = int(Fr(2**240) / Fr(28)**k) + 1
        lo, hi = 0, 1 << 61
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if mid**4 >= n: hi = mid
            else: lo = mid
        assert hi**4 >= n
        return Fr(hi, 2**60)
    r34, r32 = up28(3), up28(6)
    q = Fr(5, 2)**4 * up28(10)                           # 28^(-2.5) >= 28^(-2.625)
    c.append(q <= Fr(1, 100))
    c.append(q * Fr(1, 5) + Fr(3, 2) * r34 * Fr(6, 5) + Fr(9, 16) * Fr(6, 5) * up28(16) <= Fr(1, 5))
    c.append((Fr(9, 5) + Fr(27, 40) * up28(12)) / (1 - q / 2) <= Fr(37, 20))
    R = Fr(5, 4) * Fr(37, 20) * Fr(5, 2)**3 * r32 + Fr(3, 2) * r34 * Fr(1, 5) + Fr(27, 40) * r32
    c.append(R < Fr(1, 2))
    lnlow = 3 if exp_up(3) <= 28 else 0                  # log 28 >= 3
    c.append(lnlow * Fr(3, 4) >= 2 and lnlow > Fr(6, 5))
    ok5 = all(c)
    line(f"CLAIM 5: {'PASS' if ok5 else 'FAIL'}  constants of Section 10 for p >= 5/2 (exact): remainder <= {dec(R,4,True)} < 1/2. "
         "The reduction to these constants is a written proof")
    allok &= ok5

    ok1 = st and ok2 and ok3 and ok4
    line(f"CLAIM 1: {'PASS' if ok1 else 'FAIL'}  main theorem at p = 3/2: computer part complete (claims 2 to 4). "
         "The deduction is the written proof in proof.md")
    allok &= ok1
    line("ALL PASS" if allok else "SOME CHECK FAILED")
    return 0 if allok else 1

if __name__ == "__main__":
    sys.exit(main())
E
time timeout 300 python3 -I verify.py
````

### TOOL RESULT  2026-12-27T20:07:37

````
Exit code 1
self-test of the ball exponential (with mpmath at 50 digits): ok
CLAIM 2: PASS  algebra of the rigid tail equation (7) and of the phases in Section 8 (exact). The analytic part, Sections 2 to 6, is a written proof
CLAIM 3: PASS  exponent rule of Lemma 7 on 38 exact Puiseux chains (152 steps), and a zero of order 3 stays harmless (control). The lemma itself is a written proof
  majorant at sigma0=5.4: right side of (19) <= 0.6184 <= 0.6. Partial sums 0.5399 and 0.3685 over 631 exponents. At sigma=4 the test fails as it must
  at w0=4.0795753826+3.8224233671i: |G|<=0.00153, |G'|>=0.5871, |G''|<=4.544 on |w-w0|<=0.05
CLAIM 4: FAIL  the limit function G has exactly one zero in |w-w0|<0.05 and it is simple (certified). The shifted centre w0+0.2 is refused (control)
CLAIM 5: PASS  constants of Section 10 for p >= 5/2 (exact): remainder <= 0.2731 < 1/2. The reduction to these constants is a written proof
CLAIM 1: FAIL  main theorem at p = 3/2: computer part complete (claims 2 to 4). The deduction is the written proof in proof.md
SOME CHECK FAILED

real	0m2.181s
user	0m2.156s
sys	0m0.023s
````

### TOOL CALL Bash  2026-12-27T20:07:42

````
command:
cd /WORK/PC-9010723/out; sed -i 's/print/print/' verify.py; python3 -I - <<'E'
import importlib.util
s=importlib.util.spec_from_file_location('v','verify.py');v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
from fractions import Fraction as Fr
for sg in (Fr(27,5),Fr(11,2)):
  for b in (Fr(3,5),Fr(13,20),Fr(7,10),Fr(3,4)):
    r=v.majorant_step(sg,b); print(float(sg),float(b),float(r[0]),float(r[1]),r[2])
E
````

### TOOL RESULT  2026-12-27T20:07:42

````
5.4 0.6 0.6183355456875637 0.4571164766810187 True
5.4 0.65 0.6396480085645547 0.5033558058103657 True
5.4 0.7 0.6618758085669753 0.5518595253442835 True
5.4 0.75 0.6852299954728764 0.6031497370079502 True
5.5 0.6 0.5786175349723203 0.4571164766810187 True
5.5 0.65 0.598962932057071 0.5033558058103657 True
5.5 0.7 0.620189976751368 0.5518595253442835 True
5.5 0.75 0.6425019510232914 0.6031497370079502 True
````

### TOOL CALL Bash  2026-12-27T20:08:03

````
command:
cd /WORK/PC-9010723/out; python3 -I - <<'E'
import re
s=open('verify.py').read()
s=s.replace("SIGMA0, BETA = Fr(27, 5), Fr(3, 5)","SIGMA0, BETA = Fr(27, 5), Fr(7, 10)").replace("<= 0.6. \"","<= 0.7. \"").replace("d1 >= Fr(3, 5) and d2 <= 12","d1 >= Fr(58, 100) and d2 <= 5")
open('verify.py','w').write(s)
E
cat > src/tail_test.py <<'E'
# independent floating point test: a numerically computed pulse against the universal tail of Section 5 (p=3/2)
import numpy as np, math
p=1.5; n=24; cells=8
xc=np.cos((np.arange(n)+.5)*np.pi/n)[::-1]; bw=(-1.0)**np.arange(n)*np.sin((np.arange(n)+.5)*np.pi/n)
xg,wg=np.polynomial.legendre.leggauss(40)
nodes=np.concatenate([j+(xc+1)/2 for j in range(cells)])
def interp_matrix(pts):
    M=np.zeros((len(pts),len(nodes)))
    for i,x in enumerate(pts):
        x=abs(x)
        if x>=cells: M[i]=np.nan; continue
        j=int(x); t=2*(x-j)-1; d=t-xc
        if np.any(d==0): r=(d==0)*1.0
        else: r=bw/d; r/=r.sum()
        M[i,j*n:(j+1)*n]=r
    return M
# quadrature split where x-s crosses an integer and at s=0
Ms=[];ws=[]
for x in nodes:
    br=sorted({-1.0,0.0,1.0}|{x-k for k in range(-2,cells+3) if -1<x-k<1})
    s=np.concatenate([(b+a)/2+(b-a)/2*xg for a,b in zip(br,br[1:])]); w=np.concatenate([(b-a)/2*wg for a,b in zip(br,br[1:])])
    Ms.append(interp_matrix(x-s)); ws.append(w*(1-abs(s)))
W=2*nodes**2
for it in range(400):
    new=np.zeros_like(W)
    for i in range(len(nodes)):
        v=Ms[i]@W; v=np.where(np.isnan(v),1e9,v); m=v.min()
        new[i]=p*m-math.log((ws[i]*np.exp(-p*(v-m))).sum())
    a=new[0]-W[0]
    new=new-a*p/(p-1)      # amplitude normalisation
    d=abs(new-W).max(); W=new
    if d<1e-13*60: break
print("iterations",it,"last change",d,"amplitude defect",a)
# asymptotic series h=sum c_k w^-k from h^{3/2}(w)=[h-2h'+h''+9(h'-h)/w+16h/w^2](pw)
K=14; c=[1.0]+[0.0]*K
def pw(c,q):
    r=[1.0]
    for k in range(1,len(c)): r.append(sum((q*j-(k-j))*c[j]*r[k-j] for j in range(1,k+1))/k)
    return r
for k in range(1,K+1):
    d1=lambda m: -(m-1)*c[m-1] if m>=1 else 0
    d2=lambda m: (m-2)*(m-1)*c[m-2] if m>=2 else 0
    known=-2*d1(k)+d2(k)+9*((d1(k-1) if k>=1 else 0)-c[k-1])+16*(c[k-2] if k>=2 else 0)
    t=pw(c[:k]+[0.0],1.5)[k]
    c[k]=(known*p**-k-t)/(1.5-p**-k)
print("h coefficients",[round(x,3) for x in c[:6]])
L=math.log(p); logC=2*(6*L+2*math.log(L))
def Wpred(x,cc):
    w=cc*p**x; h=0
    for k in range(K+1):
        t=c[k]*w**-k
        h+=t
    return w-4*math.log(w)-logC-math.log(h), abs(c[K]*w**-K)
i0=np.argmin(abs(nodes-6.5)); lo,hi=5.0,9.0
for _ in range(80):
    m=(lo+hi)/2
    if Wpred(nodes[i0],m)[0]<W[i0]: lo=m
    else: hi=m
print("c",lo)
for t in (4.0,4.5,5.0,5.4,5.8,6.2,6.5,6.8,7.2):
    i=np.argmin(abs(nodes-t)); q=Wpred(nodes[i],lo); print("x=%.4f W=%.10f W-pred=%.2e last term %.1e"%(nodes[i],W[i],W[i]-q[0],q[1]))
E
(time timeout 100 python3 -I verify.py) 2>&1 | grep -v real; time OMP_NUM_THREADS=1 timeout 100 python3 -I src/tail_test.py | tee runs/tail_test.txt
````

### TOOL CALL Bash  2026-12-27T20:08:04

````
command:
cd /WORK/PC-9010723; date -u; ls dl/ep dl/prior | head -30; head -30 probe/finite_T.py; tail -4 runs/fT_9.log runs/fT_11.log
````

### TOOL RESULT  2026-12-27T20:08:06

````
self-test of the ball exponential (with mpmath at 50 digits): ok
CLAIM 2: PASS  algebra of the rigid tail equation (7) and of the phases in Section 8 (exact). The analytic part, Sections 2 to 6, is a written proof
CLAIM 3: PASS  exponent rule of Lemma 7 on 38 exact Puiseux chains (152 steps), and a zero of order 3 stays harmless (control). The lemma itself is a written proof
  majorant at sigma0=5.4: right side of (19) <= 0.6619 <= 0.7. Partial sums 0.5399 and 0.3685 over 631 exponents. At sigma=4 the test fails as it must
  at w0=4.0795753826+3.8224233671i: |G|<=0.00184, |G'|>=0.5786, |G''|<=4.773 on |w-w0|<=0.05
CLAIM 4: FAIL  the limit function G has exactly one zero in |w-w0|<0.05 and it is simple (certified). The shifted centre w0+0.2 is refused (control)
CLAIM 5: PASS  constants of Section 10 for p >= 5/2 (exact): remainder <= 0.2731 < 1/2. The reduction to these constants is a written proof
CLAIM 1: FAIL  main theorem at p = 3/2: computer part complete (claims 2 to 4). The deduction is the written proof in proof.md
SOME CHECK FAILED

user	0m2.123s
sys	0m0.023s
iterations 74 last change 5.8832938520936295e-12 amplitude defect -1.1657341758564144e-15
h coefficients [1.0, -7.2, 9.541, -4.271, -13.342, -71.319]
c 6.696271180924379
x=3.9989 W=18.7670793046 W-pred=-7.26e-10 last term 1.0e-13
x=4.4673 W=25.0520485221 W-pred=2.41e-10 last term 7.4e-15
x=4.9989 W=34.0077692125 W-pred=-7.21e-10 last term 3.6e-16
x=5.4025 W=42.3651660821 W-pred=2.96e-10 last term 3.6e-17
x=5.7778 W=51.5780347498 W-pred=-1.05e-09 last term 4.3e-18
x=6.2222 W=64.6024641457 W-pred=2.54e-10 last term 3.5e-19
x=6.4673 W=72.9167434206 W-pred=2.84e-14 last term 8.6e-20
x=6.7778 W=84.7711562878 W-pred=-1.66e-09 last term 1.5e-20
x=7.2222 W=104.6835703662 W-pred=5.28e-10 last term 1.2e-21

real	0m0.444s
user	0m0.396s
sys	0m0.051s
````

### TOOL RESULT  2026-12-27T20:08:06

````
Exit code 1
Sun Dec 27 20:08:06 UTC 2026
dl/ep:
abs.html
cit.json
ep.pdf
oa.json
s2_a.json
s2_b.json

dl/prior:
commits.json
gh1.json
gh2.json
proof_head.md
repos.json
zen1.json
zen2.json
# exact tail solution with CONSTANT L=1 (c=1): F(z)=u''(z+1)+2F(z+1)-F(z+2), u=F^{1/p}, p=3/2, w=p^z.
# start: u ~ C w^4 e^{-w}(1+O(1/w)) far right with |w| huge; asymptotic error decays by p per backward step.
import mpmath as mp, sys
mp.mp.dps=160
p=mp.mpf(3)/2; lp=mp.log(p); al=2/(p-1)
C=(lp**2*p**(al*p))**(1/(p-1))
def pw(a,s,b0):
    n=len(a); b=[b0]
    for k in range(1,n):
        b.append(sum((s*j-(k-j))*a[j]*b[k-j] for j in range(1,k+1))/(k*a[0]))
    return b
def pexp(a):
    n=len(a); b=[mp.exp(a[0])]
    for k in range(1,n): b.append(sum(j*a[j]*b[k-j] for j in range(1,k+1))/k)
    return b
def logu_jet(z,m):   # jet in z of log C + al*z*lp - p^z
    j=[mp.log(C)+al*z*lp-p**z, al*lp]+[mp.mpf(0)]*(m-2)
    for k in range(1,m): j[k]-= p**z*lp**k/mp.factorial(k)
    return j
def F(w,n):
    z=mp.log(w)/lp; m=2*n+3
    A=logu_jet(z+n+1,m+2); B=logu_jet(z+n,m)
    f=pexp(B); g1=pexp([p*a for a in B]); g2=pexp([p*a for a in A])[:m]
    # scale handled by mp floats
    lead=None
    for k in range(n-1,-1,-1):
        L=len(f)-2
        g=[(j+2)*(j+1)*f[j+2]+2*g1[j]-g2[j] for j in range(L)]
        if k==0: return g
        # branch: choose u=F^{1/p} closest to the asymptotic form
tail: option used in invalid context -- 4
````

### TOOL CALL Bash  2026-12-27T20:10:17

````
command:
cd /WORK/PC-9010723; cat >> notes.md <<'E'
2026-12-27 20:20 UTC: out/verify.py written (2 s), majorant beta=0.7 at sigma0=5.4, zero certified. src/tail_test.py: numerical pulse agrees with universal tail to 1e-9 (c=6.6962712).
Extension: rational noninteger p>=5/2 by hand Rouche (Section 10). Next: write proof.md, README, summary.json, repeat prior search.
E
cd out; sed -i 's/ser = series(Fr(18))/ser = series(Fr(20))/' verify.py; (time python3 -I verify.py) 2>&1 | grep -E "w0=|CLAIM [14]|real|ALL|SOME" | cut -c1-150
cd ..; ls -la dl/ep; file dl/ep/ep.pdf; which pdftotext
cat runs/fT.log | tail -5; grep -n "argv\|print" probe/finite_T.py | head
T=/TOOLS
(timeout 60 python3 -I $T/list_citing.py 1105.3364 --grep tail,decay,periodic,asymptotic,analytic | cut -c1-160 | tail -14) & (timeout 60 python3 -I $T/list_citing.py 0808.3059 --grep tail,decay,periodic,compacton | cut -c1-160 | tail -14) & wait
python3 -I $T/list_issues.py PC-9010723 | tail -2
````

### TOOL CALL WebSearch  2026-12-27T20:10:18

````
query:
Hertzian granular chain solitary wave double-exponential tail leading coefficient periodic modulation limit does not exist proof analytic continuation

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T20:10:19

````
query:
doctoral thesis solitary waves granular chain advance-delay equation super-exponential tail asymptotics periodic function analyticity strip

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T20:10:20

````
query:
github.io OR zenodo 2026 Hertz pulse tail lattice phase "double-exponential" p=3/2 nonconvergence proof

mode:
extended
````

### TOOL CALL WebSearch  2026-12-27T20:10:20

````
query:
nonlinear convolution equation u = k * u^p compact support kernel double exponential decay log-periodic oscillation coefficient nonconstant theorem complex zeros branch points

mode:
standard
````

### TOOL RESULT  2026-12-27T20:11:17

````
at w0=4.0795753826+3.8224233671i: |G|<=0.00063, |G'|>=0.6095, |G''|<=3.993 on |w-w0|<=0.05
CLAIM 4: PASS  the limit function G has exactly one zero in |w-w0|<0.05 and it is simple (certified). The shifted centre w0+0.2 is refused (control)
CLAIM 1: PASS  main theorem at p = 3/2: computer part complete (claims 2 to 4). The deduction is the written proof in proof.md
ALL PASS
real	0m2.842s
total 212
drwxrwxr-x 2 user user  4096 Dec 27 19:56 .
drwxrwxr-x 7 user user  4096 Dec 27 19:53 ..
-rw-rw-r-- 1 user user 28576 Dec 27 19:55 abs.html
-rw-rw-r-- 1 user user 20192 Dec 27 19:55 cit.json
-rw-rw-r-- 1 user user 28662 Dec 27 19:53 ep.pdf
-rw-rw-r-- 1 user user 14805 Dec 27 19:55 oa.json
-rw-rw-r-- 1 user user 57249 Dec 27 19:56 s2_a.json
-rw-rw-r-- 1 user user 55517 Dec 27 19:56 s2_b.json
dl/ep/ep.pdf: HTML document, ASCII text, with very long lines (14619)
7 804.24772 [('(4.039720203 + 3.822476375j)', 39, '8.311'), ('(4.079685705 + 3.82161058j)', 39, '1.105e+20')]
8 1608.4954 [('(4.03827226 + 3.821491606j)', 39, '3.944'), ('(4.077237246 + 3.821685782j)', 39, '7.533e+16')]
9 3216.9909 [('(4.038099856 + 3.819578751j)', 39, '1.953'), ('(4.07997075 + 3.823287057j)', 39, '3.744e+18')]
10 6433.9818 [('(4.039369385 + 3.821194006j)', 39, '5.467'), ('(4.079531541 + 3.822489109j)', 39, '2.182e+17')]
11 12867.964 [('(4.038193776 + 3.822303207j)', 39, '6.302'), ('(4.080051418 + 3.822078159j)', 39, '1.993e+17')]
35:w1=mp.mpc(*sys.argv[1:3])
36:for N in [int(sys.argv[3])]:
49:    print(N,mp.nstr(T,8),row,flush=True)
== public issues that name 1105.3364: 2
  #6072 2026-12-23  [PC-844] Solution: The localization class of every Hertzian dimer wave  type:solution,no-checker,accepted
  #88 2026-12-03  [New problem] Existence of localized solitary waves in an uncompressed Hertzian granular dimer chain  type:problem,accepted
== papers that cite 1105.3364: 52, 9 with tail/decay/periodic/asymptotic/analytic
  2024-02-01  Transient traveling breather response of strongly anharmonic array of self-sustained oscillators: Analytical study.  10.1103/physreve.109.024222
  2022-05-06  Exponential asymptotics of woodpile chain nanoptera using numerical analytic continuation  2205.03066
  2017  EVALUATION AND ENHANCEMENT OF CLEAN ENERGY SYSTEMS: ANALYTICAL, COMPUTATIONAL AND EXPERIMENTAL STUDY OF SOLAR AND NUCLEAR CYCLES  
  2014-12-17  Traveling waves and their tails in locally resonant granular systems  1412.5462
  2014  P S ] 4 M ar 2 01 2 PERIODIC TRAVELLING WAVES AND COMPACTONS IN GRANULAR  
  2012-04-27  Periodic Travelling Waves and Compactons in Granular Chains  10.1007/s00332-012-9128-3
  2012-04-17  Periodic Traveling Waves in Diatomic Granular Chains  1204.3909
  2012-03-04  Periodic Travelling Waves and Compactons in Granular Chains  1203.0761
  2012  TITLE : Periodic Travelling Waves in Diatomic Granular Crystals  
[1]-  Done                    ( timeout 60 python3 -I $T/list_citing.py 1105.3364 --grep tail,decay,periodic,asymptotic,analytic | cut -c1-160 | tail -14 )
== public issues that name 0808.3059: 0
== papers that cite 0808.3059: FAILED, use a web search for the title instead
[2]+  Done                    ( timeout 60 python3 -I $T/list_citing.py 0808.3059 --grep tail,decay,periodic,compacton | cut -c1-160 | tail -14 )
0 issue(s) name PC-9010723
````

### TOOL RESULT  2026-12-27T20:11:23

````
Web search results for query: "nonlinear convolution equation u = k * u^p compact support kernel double exponential decay log-periodic oscillation coefficient nonconstant theorem complex zeros branch points"

Links: [{"title":"ir.cwi.nl","url":"https://ir.cwi.nl/pub/308/0308D.pdf"},{"title":"bibliotekanauki.pl","url":"https://bibliotekanauki.pl/articles/967657.pdf"},{"title":"Convergence problems in nonlocal dynamics with nonlinearity","url":"https://arxiv.org/pdf/2205.09213"},{"title":"Higher order evolution inequalities with nonlinear convolution terms","url":"https://arxiv.org/pdf/2203.10911"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/301650973.pdf"},{"title":"Dual variational methods and nonvanishing for the nonlinear Helmholtz equation","url":"https://arxiv.org/pdf/1402.3003"},{"title":"Pattern formation in nonlocal Kondo model","url":"https://arxiv.org/pdf/1903.07085"},{"title":"link.springer.com","url":"https://link.springer.com/article/10.1134/S0012266116090044"},{"title":"On linear differential equations with infinitely many derivatives","url":"https://arxiv.org/pdf/1403.0933"},{"title":"On a Class of Nonlinear Convolution Equations","url":"https://ems.press/journals/zaa/articles/11892"}]

The search didn't turn up a source that matches the full query. None of the results address double-exponential decay, log-periodic oscillation, or branch points of the kernel's transform. The results that are relevant concern a related but different problem.

- **Diekmann & Kaper (1977/78)** is the closest match. It studies bounded nontrivial solutions of the nonlinear convolution equation u = (g∘u) * k on the real line, with a nonnegative kernel of unit mass and finite first moment. Existence or non-existence of solutions hinges upon the distribution of the mass of the kernel k, determined formally by real zeros of a function involving g'(0) and the kernel's transform. This is the same zero-counting framework the query asks about, though the paper does not treat complex zeros or branch points as such.
- **Diekmann's 1978 paper** (same title, Nonlinear Analysis journal) covers the same equation and also proves uniqueness modulo translation. Uniqueness (modulo translation) is shown to hold.
- **von Wolfersdorf & Janno (1995)** prove existence and uniqueness for some classes of nonlinear convolution equations using weighted norms, but the snippet gives no detail on kernel assumptions. By means of weighted norms existence and uniqueness theorems are proved for some classes of nonlinear convolution equations in Lebesgue spaces and spaces of continuous functions.
- A **2022 arXiv paper** on nonlocal dynamics with a u^p nonlinearity covers the Picard-iteration well-posedness of a convolution kernel, but not the decay or oscillation questions.

I did not find results on kernels with double-exponential decay, log-periodic oscillation of the coefficient, or nonconstant-coefficient theorems. A follow-up search on the transform or Laplace-domain analysis of the kernel, or on "log-periodic" with "Wiener-Hopf" or "Tauberian," might find the specific theorem.


````

### TOOL RESULT  2026-12-27T20:11:23

````
Web search results for query: "doctoral thesis solitary waves granular chain advance-delay equation super-exponential tail asymptotics periodic function analyticity strip"

Links: [{"title":"msc thesis betti","url":"https://pelinovsky.mcmaster.ca/PaperBank/msc_thesis_betti.pdf"},{"title":"Nonlinear Coherent Structures in Granular Crystals","url":"https://arxiv.org/pdf/1612.03977"},{"title":"Periodic travelling waves and compactons in granular chains","url":"https://ar5iv.labs.arxiv.org/html/1203.0761"},{"title":"mcmaster.ca","url":"https://pelinovsky.mcmaster.ca/ResearchProjects/presentations/GaussSolitonOberwolfach.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1507.04759v2"},{"title":"Traveling waves for the Mass in Mass model of granular chains","url":"https://arxiv.org/pdf/1502.01995"},{"title":"lin wei hsun 2015 thesis ch5","url":"https://thesis.library.caltech.edu/9054/17/lin_wei-hsun_2015_thesis_ch5.pdf"},{"title":"Solitary wave trains in granular chains: Experiments, theory and simulations","url":"https://arxiv.org/pdf/0712.0006"},{"title":"Justification of the log-KdV equation in granular chains: the case of precompression","url":"https://arxiv.org/pdf/1405.3385"},{"title":"pelinovsky.mcmaster.ca","url":"https://pelinovsky.mcmaster.ca/ResearchProjects/presentations/GaussSolitonUCT.pdf"}]

I didn't find a doctoral thesis that matches the full query. The closest hit is a master's thesis, and the rest are papers and slides on the same subject.

- **Master's thesis (Betti, McMaster):** It studies periodic travelling waves in dimer granular chains, using the anti-continuum limit of the FPU lattice. It is not about tail asymptotics or strip analyticity. In [15], James is cited as a prior study of periodic waves in homogeneous chains.
- **Tail decay:** Several sources address the decay of solitary waves. One review says the waves have in fact a doubly-exponential decay. A survey of nonlinear coherent structures reports that a fixed-point argument on the advance-delay equation, using a Fourier transform, establishes doubly-exponential decay for Hertzian chains. It also notes that for general exponents the tail behaves like a power of the previous term.
- **Historical proofs:** The double-exponential tail result is credited to English and Pego (2005), and the bell-shaped profile to Stefanov and Kevrekidis (2012). Both are cited in a McMaster presentation.
- **Periodic waves and analyticity:** A paper on periodic travelling waves and compactons in granular chains describes the relevant solutions as odd, 2π-periodic and satisfies the advance-delay differential equation. I did not see strip-analyticity results in the snippets.

For a doctoral thesis specifically, a targeted search on the author or the English–Pego or Stefanov–Kevrekidis lines of work would likely be needed. I can run another search if you want to pursue that.


````

### TOOL RESULT  2026-12-27T20:11:23

````
Web search results for query: "Hertzian granular chain solitary wave double-exponential tail leading coefficient periodic modulation limit does not exist proof analytic continuation"

Links: [{"title":"thanks: Corresponding author","url":"https://ar5iv.arxiv.org/html/1709.08629"},{"title":"aps.org","url":"https://link.aps.org/accepted/10.1103/PhysRevLett.114.118002"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1709.08629.pdf"},{"title":"Wave propagation across interfaces induced by different interaction exponents in ordered and disordered Hertz-like granular chains","url":"https://arxiv.org/pdf/1612.07617"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1705.06718"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2105.02448"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1412.5462"},{"title":"www.math.ucla.edu","url":"https://www.math.ucla.edu/~mason/papers/deng2021.pdf"},{"title":"Periodic travelling waves and compactons in granular chains","url":"https://ar5iv.labs.arxiv.org/html/1203.0761"},{"title":"Nonlinear Coherent Structures in Granular Crystals","url":"https://arxiv.org/pdf/1612.03977"}]

The search did not turn up a source on your specific claim: a proof that the leading coefficient of the periodic modulation has no limit, or an analytic-continuation argument for it. The results cover the surrounding literature, though.

- **Doubly-exponential tails:** Hertzian solitary waves without precompression have tails that are doubly exponential rather than compact. The tails of this genuine traveling wave solution are doubly exponential rather than truly compact, and the decay pattern is stated as φ_n∼φ_0^{p^n} as n→∞.
- **Periodic tails and modulation:** In a locally resonant granular chain, a Fourier-space analysis suggests solitary waves with periodic tails on both ends, which leads to a modulation of the solitary waves (arXiv 1709.08629).
- **Exponential asymptotics:** Deng and Mason apply exponential asymptotics to diatomic Hertzian chains and find that the approach accurately predicts the oscillation amplitude for a wide range of system parameters, but it fails to identify several values of the mass ratio that correspond to localized solitary-wave solutions.
- **Periodic travelling waves:** James constructs periodic travelling waves in Hertzian chains without precompression, where the periodic waves display small compression regions close to solitary waves, alternating with large domains of free flight.

For the specific claim, I'd try searches on "exponentially small oscillatory tail Hertzian chain nanopteron," "Hertz granular chain nanopteron non-existence of limit," or "exponential asymptotics diatomic Hertzian chain," and check the Deng–Mason paper (math.ucla.edu/~mason/papers/deng2021.pdf) and the James paper directly for the leading-coefficient argument.


````

### TOOL RESULT  2026-12-27T20:11:24

````
Web search results for query: "github.io OR zenodo 2026 Hertz pulse tail lattice phase "double-exponential" p=3/2 nonconvergence proof"

Links: [{"title":"[Newly posed problem] Does the leading double-exponential tail of a Hertz pulse retain lattice phase? · Issue #10723 · OpenRSI-Foundation/physics-commons · GitHub","url":"https://github.com/OpenRSI-Foundation/physics-commons/issues/10723"},{"title":"Exponential and double-exponential tails of the double-update travelling wave","url":"https://zenodo.org/records/25210666"},{"title":"Exponential Tail Estimates for Quantum Lattice Dynamics","url":"https://link.springer.com/article/10.1007/s00023-025-01598-4"},{"title":"feat: the lattice local limit theorem for power tails by igor-kortchemski-bot · Pull Request #69593 · TauCetiProject/TauCeti · GitHub","url":"https://github.com/TauCetiProject/TauCeti/pull/69593"},{"title":"EXPONENTIAL TAIL ESTIMATES FOR QUANTUM LATTICE DYNAMICS","url":"https://arxiv.org/pdf/2408.02108"},{"title":"Exponential tail estimates for quantum lattice dynamics","url":"https://arxiv.org/html/2408.02108v1"},{"title":"On the existence of solitary traveling waves for generalized Hertzian chains","url":"https://arxiv.org/pdf/1105.3364"},{"title":"[PC-8770] Solution: A lower tail bound from disjoint open arms · Issue #9231 · OpenRSI-Foundation/physics-commons","url":"https://github.com/OpenRSI-Foundation/physics-commons/issues/9231"},{"title":"Compactons and Chaos in Strongly Nonlinear Lattices","url":"https://arxiv.org/pdf/0808.3059"}]

The search didn't turn up a verified answer. The closest match is a GitHub issue, not a peer-reviewed or published result.

- **GitHub issue #10723 (OpenRSI-Foundation/physics-commons):** This is the only direct hit. It was opened December 27, 2026, and poses the question of whether the leading double-exponential tail of a Hertz pulse must fail to converge for every such pulse. It asks for either a proof of universal nonconvergence or an example of one pulse with a limit. It links to a fixed version of a repository (DelicateNorman/hertz-tail-phase) that contains a 21-page proof, a phase test, numerical checks, and an AI-trajectory log. I did not open the proof, so I can't confirm it is correct. The issue is a problem statement with supporting materials, and the search gives no sign of review or acceptance.
- **Zenodo record 25210666:** This is a December 2026 preprint on exponential and double-exponential tails of a "double-update travelling wave." It is related in name only. Its own description says it does not establish convergence from a specified initial profile, so it doesn't address the Hertz-pulse question.
- **Other results** (a Springer/arXiv paper on exponential tail estimates for quantum lattice dynamics, a Hertzian-chain traveling-wave existence paper on arXiv, and unrelated GitHub items) don't address the p=3/2 nonconvergence question.

If you want to check the claim, start with the linked proof in the GitHub repository and look for independent review. I'd treat the result as unverified until someone outside the proposing team has checked it.


````

### TOOL CALL WebFetch  2026-12-27T20:11:28

````
url:
https://zenodo.org/records/25210666

prompt:
Give the title, date, abstract/description in full. What exactly is proved on double-exponential tails? Does it say anything on a periodic coefficient, a limit of p^{-x} log(1/u), or Hertz/granular chains?
````

### TOOL CALL WebFetch  2026-12-27T20:11:28

````
url:
https://github.com/DelicateNorman/hertz-tail-phase/commits

prompt:
List all commits with dates and messages.
````

### TOOL RESULT  2026-12-27T20:11:29

````
The server returned HTTP 410 Gone.
Retry-After: 59

The response body was not retrieved. If this URL requires authentication, use an authenticated tool (e.g. `gh` for GitHub, or an MCP-provided fetch tool) instead of WebFetch.
````

### TOOL CALL Bash  2026-12-27T20:11:30

````
command:
cd /WORK/PC-9010723; sed -n 1,60p probe/finite_T.py | tail -30; T=/TOOLS; for a in 0704.3952 1206.1468 0808.3059; do timeout 60 python3 -I $T/read_paper.py $a | head -8 | cut -c1-200; done; timeout 60 python3 -I $T/read_paper.py 0704.3952 --grep "Theorem 2.4" | cut -c1-500 | head -12
````

### TOOL RESULT  2026-12-27T20:11:31

````
The page shows one commit:

- **Dec 27, 2026**: "Resolve the phase-dependent tail scale of log-concave granular pulses and pose the Hertz case" (f6008b3, by DelicateNorman)

No other commits appear in the content provided.
````

### TOOL RESULT  2026-12-27T20:11:31

````
def F(w,n):
    z=mp.log(w)/lp; m=2*n+3
    A=logu_jet(z+n+1,m+2); B=logu_jet(z+n,m)
    f=pexp(B); g1=pexp([p*a for a in B]); g2=pexp([p*a for a in A])[:m]
    # scale handled by mp floats
    lead=None
    for k in range(n-1,-1,-1):
        L=len(f)-2
        g=[(j+2)*(j+1)*f[j+2]+2*g1[j]-g2[j] for j in range(L)]
        if k==0: return g
        # branch: choose u=F^{1/p} closest to the asymptotic form
        guess=mp.exp(logu_jet(z+k,2)[0]); r=g[0]**(1/p); 
        c=[r*mp.exp(2j*mp.pi*q/p) for q in range(3)]
        b0=min(c,key=lambda v:abs(v/guess-1))
        f=pw(g,1/p,b0); g2,g1=g1,g
w1=mp.mpc(*sys.argv[1:3])
for N in [int(sys.argv[3])]:
    T=2*mp.pi*2**N
    row=[]
    for n in (10,14):
        w=w1+1j*T
        try:
            for it in range(12):
                g=F(w,n); dw=-g[0]/(g[1]/(w*lp)); 
                if abs(dw)>0.2: dw*=0.2/abs(dw)
                w+=dw
                if abs(dw)<1e-20: break
            row.append((mp.nstr(w-1j*T,10),it,mp.nstr(abs(g[1]/w)/abs(w)**6,4)))
        except Exception as e: row.append(repr(e)[:60])
    print(N,mp.nstr(T,8),row,flush=True)
cache file: /PAPERS/0704.3952.txt (1777 lines)
# Complex asymptotics of Poincar\'e functions and properties of Julia sets

arXiv:0704.3952 (fetched 2026-12-27)

## Abstract

The asymptotic behaviour of the solutions of Poincaré's functional equation
cache file: /PAPERS/1206.1468.txt (988 lines)
# Oscillatory critical amplitudes in hierarchical models and the tail of the Harris random variable

arXiv:1206.1468 (fetched 2026-12-27)

## Abstract

Oscillatory critical amplitudes have been repeatedly observed in hierarchical models and, in the cases that have been taken into consideration, these oscillations are so small to be hardly detectable.
cache file: /PAPERS/0808.3059.txt (930 lines)
# Compactons and Chaos in Strongly Nonlinear Lattices

arXiv:0808.3059 (fetched 2026-12-27)

## Abstract

We study localized traveling waves and chaotic states in strongly nonlinear one-dimensional Hamiltonian lattices. We show that the solitary waves are super-exponentially localized, and present an accu
  508: ###### Theorem 2.4 .
  795: $z^{k}$, by the same arguments as in the proof of Theorem 2.4
 1055: and by Theorem 2.4 the function $F$ is not constant in the
 1258: Theorem 2.4 implies that $F$ is a non-constant . Thus the
````

## ASSISTANT  2026-12-27T20:11:33

The Zenodo record returned by the search now answers 410 (gone). Its title is close enough that I want to know what it contained, so I'll check its metadata elsewhere.

### TOOL CALL Bash  2026-12-27T20:11:36

````
command:
cd /WORK/PC-9010723; mkdir -p dl/zen; UA='Mozilla/5.0 (compatible; generic-research-client)'
for u in "https://zenodo.org/api/records/25210666" "https://api.datacite.org/dois/10.5281/zenodo.25210666" "https://zenodo.org/api/records?q=%22double-update%22+travelling+wave&size=5" "https://api.datacite.org/dois?query=titles.title:%22double-update%22&page%5Bsize%5D=5"; do i=$((i+1)); curl -s -m 25 -A "$UA" -o dl/zen/$i.json -w "%{http_code} %{size_download}\n" "$u"; done
python3 -I - <<'E'
import json,re
for i in range(1,5):
    try: d=json.load(open(f'dl/zen/{i}.json'))
    except Exception as e: print(i,'nojson',open(f'dl/zen/{i}.json').read()[:200]); continue
    s=json.dumps(d); print(i,len(s),re.sub(r'<[^>]+>','',s)[:1800]); print()
E
````

### TOOL CALL WebSearch  2026-12-27T20:11:37

````
query:
"double-update travelling wave" exponential and double-exponential tails Zenodo preprint 2026

mode:
extended
````

### TOOL RESULT  2026-12-27T20:11:40

````
410 404
404 87
200 61189
200 4314
1 404 {"status": 410, "message": "Record deleted", "tombstone": {"note": "User was blocked", "removed_by": {"user": "2029231"}, "removal_date": "2026-12-18T10:39:25.058147+00:00", "citation_text": "He, Z. (2026). Exponential and double-exponential tails of the double-update travelling wave (Version 1.0). Zenodo. https://doi.org/10.5281/zenodo.25210666", "is_visible": true, "removal_reason": {"id": "spam"}}}

2 91 {"errors": [{"status": "404", "title": "The resource you are looking for doesn't exist."}]}

3 61189 {"hits": {"hits": [{"created": "2019-11-13T08:12:28.306458+00:00", "modified": "2024-07-22T16:32:38.736589+00:00", "id": 3540436, "conceptrecid": "3515573", "doi": "10.5281/zenodo.3540436", "conceptdoi": "10.5281/zenodo.3515573", "doi_url": "https://doi.org/10.5281/zenodo.3540436", "metadata": {"title": "Photon will get the charge and mass with circling motion in loop", "doi": "10.5281/zenodo.3540436", "publication_date": "2019-10-22", "description": "When a photon travels in line, it is only an energy unit without the charge and rest\n\nmass. But if it circles in loop based on some conditions, this photon will get the mass and\n\ncharge the same with matter particle. Just by changing the frequency or polarization mode of\n\nthis circling photon, all kinds of matter particles can be produced by this motion of photon.\n\nThis conclusion has been deduced and calculated in this paper. Some new predictions and\n\nequations about photon and matter particles were also given.", "access_right": "open", "creators": [{"name": "Fu Wei", "affiliation": null, "orcid": "0000-0003-0884-5369"}], "keywords": ["photon loop", "quantum charge", "quantum mass", "extra dimension", "electron charge", "electron mass", "proton charge", "proton mass"], "version": "V2.0", "language": "eng", "resource_type": {"title": "Journal article", "type": "publication", "subtype": "article"}, "license": {"id": "cc-by-4.0"}, "relations": {"version": [{"index": 1, "is_last": true, "parent": {"pid_type": "recid", "pid_value": "3515573"}}]}, "notes": "Light is the electromagnetic wave travelling in line, matter is the electromagnetic wave circling in loop"}, "title": "Photon will get the charge and mass with circling motion in loop", "links": {"self": "https://zenodo.org/api/records/3540436", "self_html": "https

4 4463 {"data": [{"id": "10.5281/zenodo.25210665", "type": "dois", "attributes": {"doi": "10.5281/zenodo.25210665", "identifiers": [], "creators": [{"nameType": "Personal", "affiliation": ["University of Glasgow"], "givenName": "Zixuan", "familyName": "He", "name": "He, Zixuan", "nameIdentifiers": []}], "titles": [{"title": "Exponential and double-exponential tails of the double-update travelling wave"}], "publisher": "Zenodo", "container": {}, "publicationYear": 2026, "subjects": [{"subject": "travelling wave"}, {"subject": "interacting counters"}, {"subject": "double exponential tail"}, {"subject": "renewal equation"}, {"subject": "spatial phase"}, {"subject": "mean-field dynamics"}], "contributors": [], "dates": [{"date": "2026-12-14", "dateType": "Issued"}], "language": "en", "types": {"schemaOrg": "CreativeWork", "resourceTypeGeneral": "Preprint", "citeproc": "article", "bibtex": "misc", "ris": "GEN", "resourceType": ""}, "relatedIdentifiers": [{"relationType": "HasVersion", "relatedIdentifier": "10.5281/zenodo.25210666", "relatedIdentifierType": "DOI"}], "relatedItems": [], "sizes": [], "formats": [], "version": "1.0", "rightsList": [{"rightsIdentifierScheme": "SPDX", "rightsUri": "https://creativecommons.org/licenses/by/4.0/legalcode", "schemeUri": "https://spdx.org/licenses/", "rights": "Creative Commons Attribution 4.0 International", "rightsIdentifier": "cc-by-4.0"}], "descriptions": [{"descriptionType": "Abstract", "description": "When two interacting counters are equal, increasing both gives a different wave equation from increasing only one. This paper proves the two-tail prediction in Denisov, Shneer and 
[... 160 more characters cut ...]
````

### TOOL RESULT  2026-12-27T20:11:45

````
Web search results for query: ""double-update travelling wave" exponential and double-exponential tails Zenodo preprint 2026"

Links: [{"title":"Exponential and double-exponential tails of the double-update travelling wave","url":"https://zenodo.org/records/25210666"},{"title":"The negative-jump tail of power-of-two travelling waves","url":"https://zenodo.org/records/25216074"},{"title":"Universal Mechanics: The Double-Slit Experiment","url":"https://zenodo.org/records/24820812"},{"title":"A model of discrete interacting updates","url":"https://arxiv.org/pdf/2512.05913"},{"title":"Algebraic and exponential conditional-information tails at fixed positive time","url":"https://zenodo.org/records/25146037"},{"title":"Universal Mechanics: The Double-Slit Experiment","url":"https://zenodo.org/records/23570390"},{"title":"Exponential plateau-entry tails for expanding invariant graphs","url":"https://zenodo.org/records/24802947"},{"title":"Logarithmic speed laws for fast-decaying waves in two coupled invasion models","url":"https://zenodo.org/records/24794041"},{"title":"Travelling-wave inclusion and the exact converse for local negative mKdV reductions — Zixuan He · Zenodo (CERN European Organization for Nuclear Research) (2026)","url":"https://globalresearchspace.com/space?star=W7250222405"}]

The search turned up one clear match: a Zenodo preprint, "Exponential and double-exponential tails of the double-update travelling wave", published December 14, 2026 (DOI 10.5281/zenodo.25210666). Its abstract says it proves the two-tail prediction in Denisov, Shneer and Wachtel, §2.4(3) for the double-update rule. It also notes that the sides of the wave reverse in the source's reflected coordinates, and the paper translates the result explicitly.

The background is in arXiv 2512.05913, "A model of discrete interacting updates." That paper could not identify the wave's speed or show it exists, and it conjectures that one of the tails of the travelling-wave solution is exponential, while the other is double exponential. The Zenodo preprint appears to address that conjecture, though I only saw its abstract and metadata, not the full text.

Other Zenodo results from the same search are unrelated, including a negative-jump tail paper (25216074) and a few physics and maths preprints.


````

### TOOL CALL Bash  2026-12-27T20:11:48

````
command:
cd /WORK/PC-9010723; python3 -I - <<'E'
import json,re
d=json.load(open('dl/zen/4.json'))
for x in d['data']:
    for y in x['attributes']['descriptions']: print(re.sub(r'<[^>]+>','',y['description'])[:3500])
E
T=/TOOLS; timeout 60 python3 -I $T/read_paper.py 2512.05913 --grep "double exponential" | cut -c1-600 | head -14
````

### TOOL CALL WebFetch  2026-12-27T20:11:48

````
url:
https://zenodo.org/records/25216074

prompt:
Give title, date, author and the full abstract. Does it treat a periodic coefficient in a double-exponential tail?
````

### TOOL RESULT  2026-12-27T20:11:49

````
When two interacting counters are equal, increasing both gives a different wave equation from increasing only one. This paper proves the two-tail prediction in Denisov, Shneer and Wachtel, §2.4(3) for the double-update rule.

Use a decreasing spatial profile \(\psi_k(t)=h(k-vt)\), with \(h(-\infty)=1\) and \(h(\infty)=0\). The original clock gives
\[
-c h'(x)=h(x-1)\bigl(h(x-1)-h(x)\bigr),
\qquad c=v/2.
\]
Every proper monotone profile has \(00\) is the unique solution of
\[
c=\int_0^1e^{-\beta s}\,ds.
\]
The proof identifies \(A\) through a positive renewal-type average. Thus the conclusion improves a logarithmic decay rate to a positive finite prefactor.

The leading-edge argument derives a two-sided quadratic recursion from an integrated profile identity. Choosing summable losses in spatial increments preserves the exact base two. At the trailing edge, an averaging equation and an integrable logarithmic derivative force a unique positive limit.

Existence and the logarithmic trailing exponent are credited to Stolyar, Corollary 5.6, Theorems 7.2–7.4 and §8.6. In the source's reflected coordinate, the sides of the wave reverse; the paper translates the result explicitly and retains the factor of two between clocks. It does not compute a numerical speed or establish finite-system monotonicity, empirical convergence, or convergence from a specified initial profile.
  129: By integrating the equation above and using boundary conditions, one can derive that $c=1$, which agrees with the intuition. The same equation has been studied in [ 1 ] who argued that one of the tails of $H$ should be doubly exponential and the other exponential. A double exponential tail has been 
  367: As we mentioned in the introduction, we were not able to identify the speed of this travelling-wave solution, or demonstrate its existence. We conjecture that one of the tails of the travelling-wave solution is exponential, while the other is double exponential.
````

### TOOL RESULT  2026-12-27T20:11:49

````
The server returned HTTP 410 Gone.
Retry-After: 39

The response body was not retrieved. If this URL requires authentication, use an authenticated tool (e.g. `gh` for GitHub, or an MCP-provided fetch tool) instead of WebFetch.
````

## ASSISTANT  2026-12-27T20:12:10

Not a competitor: that removed preprint treats a different equation (base 2, a wave from a counter model), so nothing public settles the question here. Now writing the full proof.

### TOOL CALL Bash  2026-12-27T20:14:50

````
command:
cd /WORK/PC-9010723/out; cat > proof.md <<'E'
# The leading tail coefficient of a Hertz pulse always depends on the lattice phase

## 1. Statement

Let $p>1$ and $K(s)=(1-|s|)_+$. The class $\mathcal U_p$ consists of all even continuous $u:\mathbb R\to(0,\infty)$ with $\log u$ concave, $u(x)\to0$ as $x\to\pm\infty$ and

$$u(x)=\int_{-1}^{1}(1-|s|)\,u(x-s)^p\,ds\qquad(x\in\mathbb R).\tag{1}$$

**Theorem 1 (the question, $p=3/2$).** For every $u\in\mathcal U_{3/2}$ the limit $\lim_{x\to+\infty}p^{-x}\log(1/u(x))$ does not exist, neither as a finite number nor as $+\infty$.

**Theorem 2 (other exponents).** The same holds for every rational non-integer $p\ge5/2$.

**Theorem 3 (rigidity, every $p>1$).** Suppose that $u\in\mathcal U_p$ and that the limit exists in $[0,\infty]$. Then it is a number $c\in(0,\infty)$, and for all large $x$

$$u(x)=C_p\,w^{\alpha}e^{-w}h(w),\qquad w=c\,p^x,\quad \alpha=\frac2{p-1},\quad C_p^{\,p-1}=P\,(\log p)^2,\quad P=p^{2p/(p-1)},$$

where $h$ is an analytic function on a half plane $\{\operatorname{Re}w>K\}$ that depends on $p$ only.

No uniqueness of pulses is used. The class is not empty (the proposers' note, Section 3), but this is not needed for the statements above.

**Idea.** A constant coefficient makes the tail analytic and universal (Theorem 3). The wave equation, read as a backward shift, then continues $u$ and $F=u^p$ to the whole strip $|\operatorname{Im}z|<\pi/(2\log p)$, because a branch point could never disappear again on the way to the left tail, and the left tail is analytic by evenness. High up in the strip $F$ is close to an explicit function $G$. For $p=3/2$ this $G$ has a simple zero. But $F^2=u^3$ with $u,F$ analytic allows only zeros of $F$ of order divisible by three.

**Notation.** $\Lambda=\log p$, $F=u^p$, $W=-\log u$, $V=W'$, $g_1=p^2-p$, $g_2=p^3-p=(p+1)g_1$. The letter $C$ is a positive constant that depends on $p$ and $u$ and may change from line to line. Other dependences are named.

Differentiating (1) twice gives

$$u''(x)=F(x+1)-2F(x)+F(x-1).\tag{2}$$

Since $u>0$ is continuous, (1) and (2) give $u\in C^2$ and then $u\in C^\infty$ by repetition. $W$ is even, smooth and convex, so $V\ge0$ and $V'\ge0$ on $[0,\infty)$.

## 2. The tail when the limit exists

Assume from here to the end of Section 8 that $p^{-x}W(x)\to c\in[0,\infty]$ as $x\to\infty$.

**Lemma 1.** $0<c<\infty$. With $w=c\,p^x$, for $x\to\infty$,

$$W(x)=w-\alpha\log w-\log C_p+O(p^{-x}),\qquad V(x)=\Lambda w+O(1),\qquad 0\le V'(x)\le Cp^x.\tag{3}$$

*Proof.* Put $k(s)=\min(s,2-s)$ on $[0,2]$. For $x\ge0$, equation (1) at $x+1$ reads

$$u(x+1)=\int_0^2k(s)e^{-pW(x+s)}ds.\tag{4}$$

$W$ is nondecreasing on $[0,\infty)$ and $\int_0^2k=1$, $\int_0^dk=d^2/2$ for $0<d\le1$. Hence
$$pW(x)\le W(x+1)\le pW(x+d)+\log(2/d^2).$$
By the left inequality $p^{-n}W(x+n)$ is nondecreasing in $n$. Its limit is $c\,p^x$, so $W(x)\le c\,p^x$ for $x\ge0$. Since $W(x)>0$ for some $x$, $c>0$. For $0<h\le1$ put $d_j=h(1-1/p)p^{-j}$, so $\sum_jd_j=h$. Use the right inequality for the step from level $j+1$ to level $j$ with $d=d_j$, for $j=n-1,\dots,0$, and divide by $p^n$. This gives $p^{-n}W(x+n)\le W(x+h)+\sum_{j\ge0}p^{-j-1}\log(2/d_j^2)$. The series is at most $C+\alpha\log(1/h)$ with $C=C(p)$. So $c<\infty$ and
$$W(x)\le c\,p^x\le W(x+h)+C+\alpha\log(1/h)\qquad(x\ge0).$$
Take $x\ge1$, use this at $x-h$ with $h=p^{-x}$, and note $c\,p^x(1-p^{-h})\le c\Lambda$. The result is $0\le c\,p^x-W(x)\le C(1+x)$ for $x\ge1$.

*Slope.* By convexity $W(x)-W(x-1)\le V(x)\le W(x+1)-W(x)$. So there are $c_1>0$ and $X$ with
$$c_1p^x\le V(x)\le Cp^x\qquad(x\ge X).$$

*Averages.* Put $g_s(x)=p(W(x+s)-W(x))$, $Q(x)=\int_0^2k(s)e^{-g_s(x)}ds$. Then
$$W(x+1)=pW(x)-\log Q(x).\tag{5}$$
Let $\mathbb E_x$ be the mean over $s\in[0,2]$ with density $k(s)e^{-g_s(x)}/Q(x)$. For $x\ge X$ we have $g_s(x)\ge pV(x)s\ge c_1p^xs$ and $g_s(x)\le Cp^xs$. Restricting to $s\le p^{-x}$ gives $Q(x)\ge C^{-1}p^{-2x}$, and $k(s)\le s$ gives $Q(x)\le Cp^{-2x}$. In the same way
$$\mathbb E_x[s]\le Cp^{-x},\qquad \mathbb E_x[1_{s>\delta}]\le Cp^{2x}e^{-c_1p^x\delta}.$$

*Curvature.* Differentiating (4) gives $V(x+1)=p\,\mathbb E_xV(x+s)$ and $V'(x+1)=p\,\mathbb E_xV'(x+s)-p^2\operatorname{Var}_xV(x+s)\le p\,\mathbb E_xV'(x+s)$. Also $V'=V^2-u''/u\le V^2+2u^{p-1}\le Cp^{2x}$ by (2). With $\delta(x)=p^{-x/2}$ the part $s>\delta(x)$ of the mean contributes at most $1$ for large $x$. After increasing $X$, for $x\ge X$,
$$V'(x+1)\le p\sup_{[x,x+\delta(x)]}V'+1,\qquad \delta(x)\le\tfrac12 .$$
For $t\ge X+1$ choose $t_1\in[t-1,t-1+\delta(t-1)]$ where the supremum is attained and repeat until a point $t_m\in[X,X+1)$ is reached. Consecutive points decrease by at least $1/2$. So the slips $\delta$ have a sum of at most $\sigma=\sum_jp^{-(X+j/2)/2}<\infty$, and $m\le t-X+\sigma$. Hence $V'(t)\le p^m(\sup_{[X,X+1]}V'+\frac1{p-1})\le Cp^t$.

*Refined slope.* Now $0\le V(x+1)-pV(x)=p\,\mathbb E_x[V(x+s)-V(x)]\le Cp^x\,\mathbb E_x[s]\le C$. So $p^{-n}V(x+n)$ converges uniformly on compact sets to a function that differs from $V(x)$ by at most $C$. Since $p^{-n}W(x+n)\to c\,p^x$, this function is $(c\,p^x)'=\Lambda w$.

*Logarithm.* Let $\lambda=pV(x)$. Then $0\le g_s(x)-\lambda s\le Cp^xs^2$. On $[0,1]$ we have $k(s)=s$ and $0\le e^{-\lambda s}-e^{-g_s}\le Cp^xs^2e^{-\lambda s}$. On $s\ge1$ all terms are at most $Cse^{-\lambda s}$. Thus $|Q(x)-\lambda^{-2}|\le Cp^x\lambda^{-4}+Ce^{-\lambda/2}\le Cp^{-3x}$ and
$$W(x+1)-pW(x)=2\log\lambda+O(p^{-x})=2\log(p\Lambda w)+O(p^{-x}).$$
Let $A(x)=w-\alpha\log w-\log C_p$. Then $A(x+1)-pA(x)=(p-1)\alpha\log w-\alpha\Lambda+(p-1)\log C_p$. This equals $2\log(p\Lambda w)$, because $(p-1)\alpha=2$, $\alpha+2=2p/(p-1)$ and $C_p^{p-1}=p^{\alpha+2}\Lambda^2$. So $\varrho=W-A$ satisfies $\varrho(x+1)=p\varrho(x)+O(p^{-x})$, and $p^{-n}\varrho(x+n)\to0$ since $\varrho=O(1+x)$. Therefore $\varrho(x)=-\sum_{n\ge0}p^{-n-1}O(p^{-x-n})=O(p^{-x})$. $\square$

This lemma is a short version, for constant coefficient, of the proposers' Sections 5 to 9.

## 3. Pointwise Gevrey norms and a first bound for all derivatives

For a smooth function $g$ near $x$ and $r>0$ let
$$|g|_{r,x}=\sum_{k\ge0}\frac{r^k}{(k!)^2}|g^{(k)}(x)|\in[0,\infty].$$
We write $|g-g(x)|_{r,x}$ for the same sum over $k\ge1$. Functions of a second variable are treated for fixed value of it.

* (N1) $|fg|_{r,x}\le|f|_{r,x}|g|_{r,x}$, since $\binom kj/(k!)^2=1/(j!(k-j)!\,k!)\le1/(j!(k-j)!)^2$. Also $|\int g_s\,ds|_{r,x}\le\int|g_s|_{r,x}ds$.
* (N2) $|e^g|_{r,x}\le e^{g(x)}e^{\theta}$ and $|e^g-e^{g(x)}|_{r,x}\le e^{g(x)}(e^\theta-1)$ with $\theta=|g-g(x)|_{r,x}$, by the exponential series.
* (N3) If $|g-1|_{r,x}\le\frac12$ then $|\log g|_{r,x}\le2|g-1|_{r,x}$ and $|1/g-1|_{r,x}\le2|g-1|_{r,x}$, by the power series.
* (N4) If $r/2\le r'<r$ then $|g'|_{r',x}\le\frac{2r}{(r-r')^2}|g-g(x)|_{r,x}$. The factor is at most $\sup_{k\ge1}k^2r'^{k-1}r^{-k}\le\frac1{r'}\cdot\frac4{e^2\log^2(r/r')}\le\frac2r\cdot\frac4{e^2}\cdot\frac{r^2}{(r-r')^2}$, using $\log(r/r')\ge(r-r')/r$.
* (N5) $|g-g(x)|_{r,x}\le r|g'|_{r,x}$.
* (N6) $|g-g(x)|_{r',x}\le(r'/r)|g-g(x)|_{r,x}$ for $r'\le r$.

**Lemma 2.** There are $M,\kappa\ge1$ such that with $a(x)=p^{|x|}$ and $G_k(a)=(a+\kappa k)^k$, for all $x\in\mathbb R$ and $k\ge1$,
$$|u^{(k)}(x)|\le\tfrac1{12}\,k!\,\frac{M^kG_k(a(x))}{(k+1)^2}\,u(x).\tag{6}$$
Consequently there are $r_*\in(0,1]$ and $C$ such that for $0<r\le r_*$, all $x$, and each of $f=u,\ 1/u,\ F,\ 1/F$, we have $|f|_{r,x}\le Cf(x)e^{Crp^{|x|}}$.

*Proof.* First, $G_jG_k\le G_{j+k}$ and $G_{k+2}(a)\ge a^2G_k(a)$ for $a\ge1$. Second,
$$\sum_{i+j=k,\ i,j\ge1}\frac1{(i+1)^2(j+1)^2}\le\frac6{(k+1)^2},$$
since the larger index, say $j$, has $(k+1)/(j+1)\le2$, and $8\sum_{i\ge1}(i+1)^{-2}<6$. *Powers.* Suppose (6) holds at $x$ for the orders $1,\dots,k$. Let $q$ be real. Expand $(u(x+t)/u(x))^q=(1+S(t))^q=\sum_m\binom qmS(t)^m$ as formal series in $t$. The two facts give, for $1\le j\le k$,
$$|(u^q)^{(j)}(x)|\le c_q\,j!\,\frac{M^jG_j(a)}{(j+1)^2}u(x)^q,\qquad c_q=\sum_{m\ge1}\Big|\binom qm\Big|12^{-m}6^{m-1}<\infty.$$
For $j=0$ this holds with $c_q$ replaced by $1$.

*Shifts.* By evenness let $x\ge0$ and $a=a(x)$. We claim that with suitable $\kappa$ and $C$, for all $k\ge0$,
$$\frac{F(x+1)}{u(x)}G_k(a(x+1))+2\frac{F(x)}{u(x)}G_k(a)+\frac{F(x-1)}{u(x)}G_k(a(x-1))\le C\,a^2\,G_k(a).$$
For the first term, $pW(x+1)-W(x)\ge(p^2-1)W(x)\ge\varepsilon a-C$ for some $\varepsilon\in(0,p-1]$ by Lemma 1. With $\kappa=(p-1)/\varepsilon$, $G_k(pa)\le G_k(a)\exp\big(\frac{k(p-1)a}{a+\kappa k}\big)\le G_k(a)e^{\varepsilon a}$. The product is at most $C\,G_k(a)$. The second term is at most $2u(0)^{p-1}G_k(a)$. For the third, (2) gives $F(x-1)\le u''(x)+2F(x)\le(V^2+2u^{p-1})u(x)\le Ca^2u(x)$. If $x\ge1$ then $a(x-1)\le a$. If $0\le x<1$ then $a(x-1)\le pa$ and $G_k(pa)\le e^{\varepsilon p}G_k(a)$.

*Induction.* For $k=1$, (6) says $V(x)\le\frac1{48}M(a+\kappa)$, true for large $M$ by (3) and continuity. Let (6) hold for the orders $1,\dots,k$ at all points ($k\ge0$, nothing is assumed when $k=0$). Differentiate (2) $k$ times and use the power bound with $q=p$ and the shift bound:
$$|u^{(k+2)}(x)|\le C\,k!\,\frac{M^k}{(k+1)^2}a^2G_k(a)u(x)\le 9C\,(k+2)!\,\frac{M^{k}G_{k+2}(a)}{(k+3)^2}u(x).$$
This is (6) for the order $k+2$ if $M^2\ge108\,C$. The constant $C$ does not depend on $k$ or $M$. The orders $1$ and $2$ start the induction.

*Norms.* Since $G_k(a)\le2^k(a^k+\kappa^kk^k)$ and $k^k\le e^kk!$, (6) gives $|u|_{r,x}/u(x)\le1+\sum_{k\ge1}\frac{(2rMa)^k}{k!}+\sum_{k\ge1}(2erM\kappa)^k\le3e^{2rMa}$ if $4erM\kappa\le1$. For $1/u$, $F$, $1/F$ use the power bound with $q=-1,p,-p$. $\square$

This bound alone is too weak in the tail, since the exponent $Crp^{|x|}$ grows. The next section removes this growth.

## 4. The derivatives stay bounded on the scale of the lattice

For $x\ge X$ let
$$y_r(x)=p^{-x}\,|V-V(x)|_{r,x}.$$

**Lemma 3 (one step).** There are $r_1\in(0,r_*]$, $\eta_0\in(0,1]$, $X_1\ge X$, $C_0\ge1$ with the following property. Let $0<r\le r_1$, $x\ge X_1$, and $Y=\sup_{0\le s\le1/2}y_r(x+s)\le\eta_0$. Then

* (i) $|\log Q-\log Q(x)|_{r,x}\le C_0(Y+r\,p^{-x})$,
* (ii) $y_r(x+1)\le(1+C_0Y+C_0p^{-x})\sup_{0\le s\le1/2}y_r(x+s)+C_0\,r\,p^{-x}$.

*Proof.* *Far part, $s\in[1/2,2]$.* Here $e^{-g_s}=F(\cdot+s)/F$ and $g_s(x)\ge c_1p^x/2$. By Lemma 2, $|e^{-g_s}|_{r_1,x}\le Ce^{-c_1p^x/2+Cr_1p^x}$. Also $V=-u'/u$, so (N4) and Lemma 2 give $|V|_{r_1,z}\le C_{r_1}e^{C r_1p^{z}}$ if $2r_1\le r_*$. Choose $r_1$ so small that for all $s\in[0,2]$ the first bound is at most $C_{r_1}e^{-c_1p^x/4}$ (for $s\ge1/2$) and $|V|_{r_1,x+s}\le C_{r_1}e^{c_1p^x/16}$. This $r_1$ is now fixed and $C$ may depend on it. By (N6), for $r\le r_1$ and $s\in[1/2,2]$,
$$|e^{-g_s}-e^{-g_s(x)}|_{r,x}\le Cr\,e^{-c_1p^x/4},\qquad y_r(x+s)\le Cr\,e^{c_1p^x/16}.\tag{a}$$
*Near part, $s\in[0,1/2]$.* Since $g_s=p\int_0^sV(\cdot+t)dt$, we have $|g_s-g_s(x)|_{r,x}\le p\int_0^sp^{x+t}y_r(x+t)dt\le p^2p^xsY$. Let $\eta_0\le c_1/(2p^2)$. By (N2) and $e^\theta-1\le\theta e^\theta$,
$$|e^{-g_s}-e^{-g_s(x)}|_{r,x}\le p^2p^xs\,Y\,e^{-c_1p^xs/2}.\tag{b}$$
*Proof of (i).* Integrating (a) and (b) against $k(s)$ gives $|Q-Q(x)|_{r,x}\le C(p^{-2x}Y+re^{-c_1p^x/4})$. As $Q(x)\ge C^{-1}p^{-2x}$, we get $|Q/Q(x)-1|_{r,x}\le C(Y+rp^{-2x})$. This is at most $1/2$ if $\eta_0$ is small and $X_1$ is large. Apply (N3).

*Proof of (ii).* Let $\rho_s=k(s)e^{-g_s}/Q$, so $\int_0^2\rho_sds=1$ identically and $V(\cdot+1)=p\int_0^2\rho_sV(\cdot+s)ds$. Split $V(\cdot+s)=V(x)+[V(x+s)-V(x)]+[V(\cdot+s)-V(x+s)]$, where the first two parts are constants. Subtract the value at $x$:
$$|V(\cdot+1)-V(x+1)|_{r,x}\le p\int_0^2|\rho_s-\rho_s(x)|_{r,x}\,(V(x+s)-V(x))\,ds+p\int_0^2|\rho_s|_{r,x}\,p^{x+s}y_r(x+s)\,ds.\tag{c}$$
From (a), (b), (i) and $1/Q(x)\le Cp^{2x}$,
$$|\rho_s-\rho_s(x)|_{r,x}\le Cp^{2x}s(1+p^xs)e^{-c_1p^xs/2}(Y+rp^{-2x})\quad(s\le\tfrac12),\qquad\le Cp^{2x}e^{-c_1p^x/4}(Y+r)\quad(s\ge\tfrac12).$$
Since $V(x+s)-V(x)\le Cp^xs$ by (3), the first integral in (c) is at most $C(Y+rp^{-2x})+Cp^{3x}e^{-c_1p^x/4}(Y+r)\le C(Y+r)$. After division by $p^{x+1}$ it contributes at most $Cp^{-x}(Y+r)$ to $y_r(x+1)$.
In the second integral the part $s\le1/2$, divided by $p^{x+1}$, is at most $\sup_{s\le1/2}y_r(x+s)$ times
$$\int_0^{1/2}|\rho_s|_{r,x}p^sds\le\mathbb E_x[p^s]+p^{1/2}\int_0^{1/2}|\rho_s-\rho_s(x)|_{r,x}ds\le1+Cp^{-x}+C(Y+rp^{-2x}).$$
In the part $s\ge1/2$ we have $|\rho_s|_{r,x}\le Cp^{2x}e^{-c_1p^x/4}$, and (a) bounds it by $Cr\,p^{2x}e^{-c_1p^x/8}\le Crp^{-x}$. Finally $Cp^{-x}Y=Cp^{-x}\sup_{s\le1/2}y_r(x+s)$. Adding up gives (ii). $\square$

**Lemma 4.** For every $\eta\in(0,\eta_0]$ there are $X_2$ and $r_2>0$ with $y_{r_2}(x)\le\eta$ for all $x\ge X_2$.

*Proof.* It suffices to treat small $\eta$. Let $\gamma=4C_0\eta$ and assume $C_0\eta\le\frac12$ and $\gamma\le\Lambda/2$. Choose $X_2\ge X_1$ with $2C_0p^{-X_2}\le\frac12C_0\eta$. Let $A=\max(1,\sup_{[X_2,X_2+1]}y_{r_1}/r_1)$, finite by Lemma 2. By (N6), $y_r\le Ar$ on $[X_2,X_2+1]$ for $r\le r_1$. Let $\vartheta\in(0,1]$ be a constant that is fixed in phase 2 and depends only on $p$ and $C_0$. For $r\le r_1$ put $T=\log_p(1/(\vartheta r))$.

*Phase 1.* Claim: if $r$ is small then $y_r(t)\le\Phi(t):=Ar\,e^{\gamma(t-X_2)}$ for $X_2\le t\le T$. For these $t$, $\Phi(t)\le Ar(\vartheta r)^{-\gamma/\Lambda}\le A\vartheta^{-1/2}r^{1/2}\le\eta/4$ once $r$ is small, and $T>X_2+2$. The claim is true on $[X_2,X_2+1]$. Suppose it holds up to $t-\frac12$, where $t\in(X_2+1,T]$. Use Lemma 3 (ii) at $x=t-1$. There $Y\le\Phi(t-\frac12)\le\eta$ and $r\le\Phi(t-\frac12)$, so
$$y_r(t)\le(1+C_0\eta+2C_0p^{-X_2})\,\Phi(t-\tfrac12)\le(1+\tfrac32C_0\eta)e^{-2C_0\eta}\Phi(t)\le\Phi(t).$$
So the claim extends by steps of length $1/2$ up to $T$.

*Phase 2.* Let $R(t)=r$ for $t\le T-1$ and $R(t)=\frac r2\big(1+\frac1{2+t-T}\big)$ for $t\ge T-1$. $R$ is continuous, nonincreasing and at least $r/2$. Claim: $y_{R(t)}(t)\le\eta$ for all $t\ge X_2$. For $t\le T$ even $y_{R(t)}(t)\le y_r(t)\le\eta/4$. Let $t>T$, suppose the claim holds up to $t-\frac12$, and put $\tau=t-T$, $x=t-1$, $\varrho=R(t-\frac12)$. By (5), $V(\cdot+1)=pV-(\log Q)'$. With (N4),
$$y_{R(t)}(t)\le y_{R(t)}(t-1)+p^{-t}\frac{2\varrho}{(\varrho-R(t))^2}|\log Q-\log Q(x)|_{\varrho,x}.$$
The condition $\varrho/2\le R(t)<\varrho$ holds, and
$$\varrho-R(t)=\frac r2\cdot\frac{1/2}{(\frac32+\tau)(2+\tau)}\ge\frac{r}{4(2+\tau)^2}.$$
For $0\le s\le\frac12$ we have $\varrho\le R(x+s)$, so $y_\varrho(x+s)\le\eta$, and Lemma 3 (i) bounds the last norm by $C_0(\eta+rp^{-x})\le2C_0\eta$ (as $r\le\eta$). Also $R(t)\le R(t-1)$. Since $p^{-T}=\vartheta r$,
$$y_{R(t)}(t)\le y_{R(t-1)}(t-1)+64C_0\,\vartheta\,(2+\tau)^4p^{-\tau}\,\eta.$$
Going back by unit steps to a point of $(T-1,T]$, the increments add up to at most $64C_0\vartheta\eta\sum_{m\ge0}(3+m)^4p^{-m}$. Fix $\vartheta$ so that this is at most $\eta/2$. Then $y_{R(t)}(t)\le\frac34\eta$. Set $r_2=r/2$. $\square$

## 5. The universal analytic tail

Write a function on the tail as $u=C_pw^\alpha e^{-w}h(w)$, $w=c\,p^x$, and put $F=C_p^pw^{\alpha p}e^{-pw}H(w)$, so that $F=u^p$ means $H=h^p$. Since $d/dx=\Lambda\,w\,d/dw$ and
$$\Big(w\frac d{dw}\Big)^2\big(w^\alpha e^{-w}h\big)=w^{\alpha+2}e^{-w}\,\mathcal Dh,\qquad \mathcal Dh=h-2h'+h''+\frac{(2\alpha+1)(h'-h)}w+\frac{\alpha^2h}{w^2},$$
equation (2), taken at $x+1$ and solved for $F(x)$, that is
$$F(x)=u''(x+1)+2F(x+1)-F(x+2),$$
is equivalent to
$$H(w)=(\mathcal Dh)(pw)+2P\,e^{-g_1w}H(pw)-P^2e^{-g_2w}H(p^2w).\tag{7}$$
The constants match because $\Lambda^2C_pp^{\alpha+2}=C_p^{\,p}$, $\alpha+2=\alpha p$ and $P=p^{\alpha p}$. The number $c$ does not occur in (7).

**Lemma 5.** There are $K_0,A$ such that for each $K\ge K_0$ there is exactly one analytic $h$ on $\Omega=\{\operatorname{Re}w>K\}$ with
$$|h(w)-1|\le A\mu(w),\qquad \mu(w)=\frac1{|w|}+e^{-g_1\operatorname{Re}w},$$
that satisfies (7) with $H=h^p$ (principal power). It is real on $(K,\infty)$, and $|h-1|\le\frac12$.

*Proof.* Let $B_A$ be the set of analytic $h$ on $\Omega$ with $\|h-1\|:=\sup_\Omega|h-1|/\mu\le A$. It is a complete metric space. As $\mu\le2/K$ for large $K$, $|h-1|\le2A/K\le\frac12$ for large $K$. Let $\mathcal Th=\widetilde H^{1/p}$, where $\widetilde H$ is the right side of (7) with $H=h^p$. For $w\in\Omega$ the disc of radius $\varrho=(p-1)K$ about $pw$ lies in $\Omega$, and every $\zeta$ in it has $\operatorname{Re}\zeta\ge\operatorname{Re}w$ and $|\zeta|\ge|w|$, so $\mu(\zeta)\le\mu(w)$. Hence for a difference $\delta$ of two elements, or for $\delta=h-1$, Cauchy's estimate gives $|\delta'(pw)|\le\|\delta\|\mu(w)/\varrho$, $|\delta''(pw)|\le2\|\delta\|\mu(w)/\varrho^2$, and $|\delta(p^jw)|\le\|\delta\|\mu(w)$. It follows that
$$|\widetilde H(w)-1|\le\Big(A\big(1+\tfrac{C'}K\big)+C'\Big)\mu(w),\qquad|\widetilde H_1(w)-\widetilde H_2(w)|\le\Big(1+\tfrac{C'}K+C'e^{-g_1K}\Big)\|h_1-h_2\|\mu(w)$$
with $C'=C'(p)$. (The terms with $h/w$, $h/w^2$ and the two exponentials applied to $h=1$ give the last $C'$ in the first bound.) For $z_1,z_2$ in a disc about $1$ of radius $\epsilon\le\frac12$, $|z_1^{1/p}-z_2^{1/p}|\le\frac1p(1+C'\epsilon)|z_1-z_2|$. Take $A=2C'/(p-1)$. Then $\frac1p(A+C')<A$, so for large $K$ the map $\mathcal T$ sends $B_A$ to itself and is a contraction with a factor below $\theta=\frac12(1+\frac1p)<1$. The fixed point is unique, and real on the real axis since $\overline{h(\bar w)}$ is also a fixed point. By uniqueness on the smaller half plane the solutions for different $K$ agree. $\square$

Let $v(x)=C_pw^\alpha e^{-w}h(w)$, $w=c\,p^x$, with this $h$. For large real $x$, $v>0$ satisfies $v^p(x)=v''(x+1)+2v^p(x+1)-v^p(x+2)$, and by (3) $\log v(x)-\log u(x)=O(p^{-x})$.

## 6. The pulse equals the universal tail

**Lemma 6.** $u(x)=v(x)$ for all large $x$. In particular Theorem 3 holds.

*Proof.* Let $W_u=W$, $W_v=-\log v$, $V_v=W_v'$, $D=W_v-W_u$. So $D(x)=O(p^{-x})$.

*Norms of $W_v$.* For large $x$ the function $W_v$ is analytic in the disc of a fixed radius $\varrho_0$ about $x$ in the $x$-plane, and $|W_v'|\le Cp^x$ there. By Cauchy, $p^{-x}|V_v-V_v(x)|_{r,x}\le Cr$ for $r\le\varrho_0/2$. Fix a small $\eta>0$ (the conditions are listed below and depend only on $c,p$). By Lemma 4 and (N6) there is $r_3\in(0,1]$ such that for all large $x$ and $r\le r_3$
$$p^{-x}|V_u-V_u(x)|_{r,x}\le\eta,\qquad p^{-x}|V_v-V_v(x)|_{r,x}\le\eta .$$
We may decrease $r_3$ later.

*Backward equation.* Divide $F(x)=u''(x+1)+2F(x+1)-F(x+2)$ by $u(x+1)$ and take logarithms. This gives $W(x+1)-pW(x)=2(x+1)\Lambda+\log B_u(x+1)$ with
$$B_u(t)=p^{-2t}\big[V_u^2-V_u'+2e^{-(p-1)W_u}-e^{W_u-pW_u(\cdot+1)}\big](t).$$
The same holds for $v$. Subtracting,
$$pD(x)=D(x+1)-[\log B_v-\log B_u](x+1).\tag{8}$$
*Estimate of the bracket.* Here $r\in[r_3/4,r_3/2]$, norms are at a large point $x$ with the factor $p^{-2x}$ frozen, and $C$ may not depend on $\eta,r_3$ while $C_3$ may. We have $|V_u|_{r,x}\le Cp^x$, so $p^{-2x}|V_u^2-V_u(x)^2|_{r,x}\le C\eta$. By (N4), $p^{-2x}|V_u'|_{r,x}\le C_3p^{-x}$. By (N5), $|W_u-W_u(x)|_{r,x}\le Crp^x$, so by (N2) and $W_u(x)\ge\frac c2p^x$ the two exponential terms have norm at most $Ce^{-c'p^x}$ with $c'=c'(c,p)>0$ if $r_3$ is small. The value $B_u(x)$ tends to $\Lambda^2c^2>0$. So for $\eta$ small and $x$ large $|B_u/B_u(x)-1|_{r,x}\le\frac14$, hence $|1/B_u|_{r,x}\le C$ by (N3). Next,
$$V_v^2-V_u^2=(V_v+V_u)D',\qquad e^{-(p-1)W_v}-e^{-(p-1)W_u}=e^{-(p-1)W_u}(e^{-(p-1)D}-1).$$
Here $|D|_{r,x}\le|D(x)|+r|D'|_{r,x}\le C+Crp^x$. For small $r_3$ the factor $e^{(p-1)|D|_{r,x}}$ is absorbed, and the second difference has norm at most $Ce^{-c'p^x}|D|_{r,x}$ with a smaller $c'>0$. The third exponential is treated in the same way with the exponent $D-pD(\cdot+1)$. Altogether
$$|B_v-B_u|_{r,x}\le C\big(p^{-x}|D'|_{r,x}+p^{-2x}|D''|_{r,x}\big)+Ce^{-c'p^x}\big(|D|_{r,x}+|D|_{r,x+1}\big).\tag{9}$$
Since $|D'|_{r,x}\le|D'(x)|+2\eta p^x\le C+2\eta p^x$ and $|D''|_{r,x}\le C_3p^x$, the right side of (9) is at most $C\eta+C_3p^{-x}+Ce^{-c'p^x}(C+Cp^{x+1})$. So for $\eta$ small and $x$ large $|(B_v-B_u)/B_u|_{r,x}\le\frac12$, and (N3) shows that $|\log B_v-\log B_u|_{r,x}$ is also bounded by the right side of (9), with another $C$.

*Iteration.* Let $e_r(x)=p^{-x}|D|_{r,x}$, which is bounded for large $x$ and $r\le r_3$. For $r_3/4\le r<r'\le r_3/2$, (8), (9) and (N4) (used once, and twice through the midpoint of $r,r'$) give for large $x$
$$e_r(x)\le e_r(x+1)+C_3\big(p^{-x}(r'-r)^{-4}+e^{-c'p^x/2}\big)\sup_{z\ge x+1}e_{r'}(z).$$
Let $r_n=r_3\big(\frac12-\frac1{4(n+1)}\big)$, so $r_0=r_3/4$ and $r_{n+1}-r_n=\frac{r_3}{4(n+1)(n+2)}$. For a large fixed $X_3$ let $E_n=\sup_{x\ge X_3+n}e_{r_n}(x)$. Then $E_n\le(1+\epsilon_n)E_{n+1}$ with $\epsilon_n=C_3(n+2)^8p^{-n}+C_3e^{-c'p^{n}/2}$, and $\sum\epsilon_n<\infty$. So $E_0\le C_3E_n$ for all $n$.

*$E_n\to0$.* It is enough that $e_{r_3/2}(x)\to0$ as $x\to\infty$. Put $E(x)=p^{-x}D(x)$. Then $E\to0$. As $e_{r_3}$ is bounded, each derivative of $E$ is bounded. The inequality $\sup|f'|\le\frac2\ell\sup|f|+\frac\ell2\sup|f''|$ on half lines (any $\ell>0$) shows, by induction on the order, that each derivative of $E$ tends to $0$. Hence $p^{-x}D^{(k)}(x)=\sum_j\binom kj\Lambda^{k-j}E^{(j)}(x)\to0$ for each $k$. The $k$-th term of $e_{r_3/2}(x)$ is at most $2^{-k}\sup e_{r_3}$, so the sum tends to $0$.

Therefore $E_0=0$ and $D=0$ on $[X_3,\infty)$. $\square$

## 7. Continuation to the whole strip

Let $\mathcal S=\{|\operatorname{Im}z|<\pi/(2\Lambda)\}$. The map $z\mapsto w=c\,p^z$ is a conformal bijection from $\mathcal S$ onto $\{\operatorname{Re}w>0\}$. From here on $p=a/b>1$ is rational in lowest terms and not an integer, so $b\ge2$ and $a\ge3$.

**Lemma 7.** $u$ and $F=u^p$ extend from $\mathbb R$ to analytic functions on $\mathcal S$, and $F^b=u^a$ there.

*Proof.* *Tails.* Let $0<y<\pi/(2\Lambda)$. If $|\operatorname{Im}z|\le y$ and $\operatorname{Re}z\ge X(y)$, then $\operatorname{Re}(c\,p^z)=c\,p^{\operatorname{Re}z}\cos(\Lambda\operatorname{Im}z)>K$. By Lemma 6 the formulas $C_pw^\alpha e^{-w}h(w)$ and $C_p^pw^{\alpha p}e^{-pw}h(w)^p$ continue $u$ and $F$ analytically to a neighbourhood of this set. By $u(-z)=u(z)$ the same holds for $\operatorname{Re}z\le-X(y)$.

*A first strip.* If $u,F$ are analytic near the real points $x+1,x+2$, then $F(z)=u''(z+1)+2F(z+1)-F(z+2)$ continues $F$ to a neighbourhood of $x$. Since $F(x)>0$, also $u=F^{1/p}$ is analytic near $x$. Going left from the right tail by unit steps, $u$ and $F$ are analytic near every real point. With the tails and compactness they are analytic in some strip $|\operatorname{Im}z|<y_0$, $y_0>0$.

*The critical height.* Let $y_*\le\pi/(2\Lambda)$ be the largest number such that $u,F$ are analytic in $\mathcal S_*=\{|\operatorname{Im}z|<y_*\}$. By the identity theorem $F^b=u^a$ and
$$F(z)=u''(z+1)+2F(z+1)-F(z+2)\tag{10}$$
hold in $\mathcal S_*$. Suppose $y_*<\pi/(2\Lambda)$. Let $\Sigma$ be the set of $z$ with $\operatorname{Im}z=y_*$ near which $u$ or $F$ has no analytic continuation from $\mathcal S_*$. $\Sigma$ is closed, and by the tails it is bounded. If it were empty, then by compactness and the symmetry $u(\bar z)=\overline{u(z)}$ the functions would extend to a larger strip. So $\Sigma\ne\emptyset$, and there is $z_1\in\Sigma$ with $z_1+n\notin\Sigma$ for all integers $n\ge1$. For $n\ge-1$ let $\zeta$ be in the half disc $D^-=\{|\zeta|<\epsilon_n,\operatorname{Im}\zeta<0\}$ and
$$F_n(\zeta)=F(z_1-n+\zeta),\qquad u_n(\zeta)=u(z_1-n+\zeta).$$
We show that for each $n\ge1$ the function $F_n$ has no analytic continuation to $\zeta=0$. This contradicts the left tail at height $y_*$ and proves $y_*=\pi/(2\Lambda)$.

*Start.* By (10) $F_0$ is analytic at $0$, because $u,F$ are analytic at $z_1+1$ and $z_1+2$. So $u_0$ is not. If $F_0(0)\ne0$ then $u_0$, a constant root of unity times a branch of $F_0^{1/p}$, would be analytic. So $F_0$ has a zero of some order $m\ge1$ (it is not identically zero), $u_0=\zeta^{m/p}\cdot$(analytic, nonzero at $0$), and $m/p=mb/a$ is not an integer.

*Puiseux series.* By (10) for $n\ge0$
$$F_{n+1}=u_n''+2F_n-F_{n-1},\qquad u_n^a=F_n^b.\tag{11}$$
By induction every $F_n,u_n$ is given in a half disc by a convergent series in $\zeta^{1/q}$ with some $q=a^k$ and finitely many negative exponents. (Sums and derivatives keep this form. A nonzero series with leading exponent $e$ has the $b/a$-th power $\zeta^{eb/a}$ times a convergent series.) All exponents lie in $\mathbb Z[1/a]$. Such a function continues analytically to $0$ if and only if all exponents with nonzero coefficient are nonnegative integers. Call an exponent *bad* if it is negative or not an integer. Let $e(f)$ be the smallest exponent of $f$ and $\nu(f)$ its smallest bad exponent, $\nu(f)=\infty$ if there is none. So $\nu(F_{-1})=\nu(F_0)=\infty$ and $0<\nu(u_0)=m/p<\infty$. Let $s_*=2p/(p-1)>2$.

We claim that for every $n\ge0$, $F_{n+1}\not\equiv0$, $\nu(F_{n+1})<\infty$, and

* (A) if $\nu(F_n)>0$ then $\nu(F_{n+1})=\nu(u_n)-2$ and $-2<\nu(F_{n+1})<\min(\nu(F_n),\nu(F_{n-1}))$,
* (B) if $\nu(F_n)=-s<0$, with $0<s<s_*$, then $\nu(F_{n+1})=e(F_{n+1})=-s'$, $s'=\frac sp+2$, $s<s'<s_*$.

A bad exponent is not $0$, so these are all cases, and by induction the hypothesis $s<s_*$ in (B) holds since $2<s_*$.

*Case (A).* All exponents of $F_n$ are $\ge0$. We first show $0<\nu(u_n)$ and $\nu(u_n)\le\nu(F_n)$, with $\nu(u_n)<\infty$. For $n=0$ this is known. Let $n\ge1$, so $\nu(F_n)<\infty$, and let $e=e(F_n)\ge0$.
 - If $e$ is not an integer then $\nu(F_n)=e$ and $u_n$ has the leading exponent $e/p$. Suppose $e/p=j$ is an integer. Then $e=ja/b\in\mathbb Z[1/a]$. As $\gcd(a,b)=1$, $b$ divides $j$, and $e$ is an integer, a contradiction. So $\nu(u_n)=e/p\in(0,e)$.
 - If $e$ is an integer and $e/p$ is not, then $e>0$ and $\nu(u_n)=e/p<e<\nu(F_n)$.
 - If $e$ and $e/p$ are integers, write $F_n=\zeta^e(A(\zeta)+\beta\zeta^{\nu(F_n)-e}+\text{higher})$ with a polynomial $A$ in $\zeta$, $A(0)\ne0$, $\beta\ne0$. The $1/p$-th power of the bracket is an analytic function plus $\frac\beta pA(0)^{1/p-1}\zeta^{\nu(F_n)-e}$ plus higher exponents. So $\nu(u_n)=\nu(F_n)-(e-e/p)$. This is not an integer, it is positive, and it is at most $\nu(F_n)$.

Let $\nu=\nu(u_n)$, positive and not an integer. The exponents of $u_n$ below $\nu$ are nonnegative integers and give nonnegative integers in $u_n''$ (the exponents $0,1$ disappear). The term with $\nu$ gives $\zeta^{\nu-2}$ with the factor $\nu(\nu-1)\ne0$. So $\nu(u_n'')=\nu-2$. By (A) or the start, $\nu(F_{n-1})\geq\nu(F_n)$, so $\nu-2<\nu(F_n)\le\nu(F_{n-1})$. By (11) $\nu(F_{n+1})=\nu-2>-2$.

*Case (B).* Now $e(F_n)=-s$ and $n\ge1$. The leading exponent of $u_n$ is $-s/p$, and that of $u_n''$ is $-s'$ with the factor $\frac sp(\frac sp+1)\ne0$. Since $s<s_*=\frac{s_*}p+2$, we have $s<s'<s_*$. The exponents of $F_n$ are at least $-s$. Those of $F_{n-1}$ are $\ge0$ or at least $-s$, by (A) or (B) at the previous step. So (11) has the leading exponent $-s'$.

This proves the claim. In particular $\nu(F_n)<\infty$ for all $n\ge1$, as was to be shown. The relation $F^b=u^a$ on $\mathcal S$ follows from the identity theorem. $\square$

## 8. The limit at large height

By Lemma 7 the functions $h(w)=u/(C_pw^\alpha e^{-w})$ and $H(w)=F/(C_p^pw^{\alpha p}e^{-pw})$, with $w=c\,p^z$ and principal powers of $w$, are analytic on $\{\operatorname{Re}w>0\}$. They satisfy (7) and $H^b=h^a$ there, and on $\operatorname{Re}w>K$ they are the functions of Lemma 5.

**Lemma 8.** There are analytic functions $g,G$ on $\{\operatorname{Re}w>0\}$ with $G^b=g^a$, $G=g^p$ and $|g-1|\le Ae^{-g_1\operatorname{Re}w}\le\frac12$ on $\{\operatorname{Re}w>K\}$, and
$$G(w)=(g-2g'+g'')(pw)+2P\,e^{-g_1w}G(pw)-P^2e^{-g_2w}G(p^2w)\qquad(\operatorname{Re}w>0).\tag{17}$$
On $\{\operatorname{Re}w>K\}$ the solution of (17) with $G=g^p$ and this bound is unique if $K$ is large.

*Proof.* *Uniqueness.* Let $(g_j)_{j\ge0}$ and $(\hat g_j)_{j\ge0}$ be two sequences of analytic functions on $\Omega$ with $|g_j-1|,|\hat g_j-1|\le Ae^{-g_1\operatorname{Re}w}$ and, with $G_j=g_j^p$,
$$G_j(w)=(g_{j+1}-2g_{j+1}'+g_{j+1}'')(pw)+2P\,e^{-g_1w}G_{j+1}(pw)-P^2e^{-g_2w}G_{j+2}(p^2w),$$
and the same for $\hat g_j$. The estimates of Lemma 5, with the sup norm in place of $\|\cdot\|$, give $\sup_j\sup_\Omega|g_j-\hat g_j|\le\theta\sup_j\sup_\Omega|g_j-\hat g_j|$ with $\theta<1$ for large $K$. So the sequences agree. In particular, a sequence of this kind agrees with its own shift $(g_{j+1})_j$, so it is constant in $j$.

*Limit on $\Omega$.* Let $T_N=2\pi b^N$. For $N\ge j+3$ the numbers $g_1p^jb^N$ and $g_2p^jb^N$ are integers, so $e^{-ig_1p^jT_N}=e^{-ig_2p^jT_N}=1$. Put $g_{j,N}(w)=h(w+ip^jT_N)$, $G_{j,N}(w)=H(w+ip^jT_N)$ for $\operatorname{Re}w>0$. On $\Omega$ all $g_{j,N}$ are bounded by $\frac32$. By Montel's theorem and a diagonal choice there is a subsequence of $N$ along which $g_{j,N}\to g_j$ locally uniformly on $\Omega$ for every $j\ge0$. Lemma 5 gives $|g_j-1|\le Ae^{-g_1\operatorname{Re}w}$, since $1/|w+ip^jT_N|\to0$. In (7) at $w+ip^jT_N$ the arguments on the right are $pw+ip^{j+1}T_N$ and $p^2w+ip^{j+2}T_N$, the phases are $1$, and the terms with $1/w$ and $1/w^2$ tend to $0$. So the $g_j$ satisfy the system above, and $g_j=g$ for all $j$.

*Going down.* Suppose that for some $K'\in(0,K]$ and all $j$, along the subsequence, $g_{j,N}$ and $G_{j,N}$ converge locally uniformly on $\{\operatorname{Re}w>K'\}$ to limits $g,G$ that do not depend on $j$. This holds for $K'=K$. By (7) $G_{j,N}$ converges locally uniformly on $\{\operatorname{Re}w>K'/p\}$, and the limit continues $G$ and satisfies (17). Since $|g_{j,N}|^a=|G_{j,N}|^b$, the $g_{j,N}$ are locally bounded there. They converge on the open subset $\{\operatorname{Re}w>K'\}$. By Vitali's theorem they converge locally uniformly on $\{\operatorname{Re}w>K'/p\}$. The relation $G^b=g^a$ passes to the limit. Repeating this gives all of $\{\operatorname{Re}w>0\}$. $\square$

**Corollary.** The order of every zero of $G$ in $\{\operatorname{Re}w>0\}$ is divisible by $a$. Indeed $b\cdot\operatorname{ord}G=a\cdot\operatorname{ord}g$ and $\gcd(a,b)=1$, and $G\not\equiv0$.

It remains to find a simple zero of $G$. This function does not depend on $u$ or $c$.

## 9. The simple zero for $p=3/2$

Let $\mathcal E$ be the smallest set of real numbers that contains $0$ and is closed under addition and under $\lambda\mapsto p\lambda$, $\lambda\mapsto p\lambda+g_1$, $\lambda\mapsto p^2\lambda+g_2$. Its positive elements are at least $g_1$, and it has finitely many elements below every bound. (An element is built from $0$ by these operations. Each addition of positive elements and each shift adds at least $g_1$, and each multiplication of a positive element by $p$ adds at least $(p-1)g_1$.) Look for
$$g=\sum_{\lambda\in\mathcal E}a_\lambda e^{-\lambda w},\qquad G=\sum_{\lambda\in\mathcal E}b_\lambda e^{-\lambda w},\qquad a_0=b_0=1,\qquad G=g^p.$$
Equation (17) is equivalent to $g=G^{1/p}$ and
$$b_\mu=a_{\mu/p}(1+\mu/p)^2+2P\,b_{(\mu-g_1)/p}-P^2\,b_{(\mu-g_2)/p^2}\qquad(\mu>0),\tag{18}$$
where coefficients with an index outside $\mathcal E$ are zero. This determines all coefficients one after the other, since the indices on the right are smaller than $\mu$ and $a_\mu$ depends on $b_\nu$ with $\nu\le\mu$.

*Convergence.* For $\sigma>0$ and $L>0$ let $B_L=\sum_{0<\lambda\le L}|b_\lambda|e^{-\lambda\sigma}$ and $A_L$ the same sum for $a_\lambda$. The coefficients of $(1+x)^{1/p}-1$ are bounded in absolute value by those of $1-(1-x)^{1/p}$, which are nonnegative. So $A_L\le1-(1-B_L)^{1/p}$ if $B_L<1$. By (18), using $p\lambda=\lambda+(p-1)\lambda$ and $\lambda\ge g_1$, $B_L\le\Psi(B_{L/p})$ with
$$\Psi(\beta)=q\,\big(1-(1-\beta)^{1/p}\big)+2Pe^{-g_1\sigma}\big(1+e^{-(p-1)g_1\sigma}\beta\big)+P^2e^{-g_2\sigma}\big(1+e^{-(p^2-1)g_1\sigma}\beta\big),\tag{19}$$
$q=\sup_{\lambda\ge g_1}(1+\lambda)^2e^{-(p-1)\lambda\sigma}$. $\Psi$ is increasing. If $\Psi(\beta)\le\beta<1$ for some $\beta>0$, then $B_L\le\beta$ for all $L$ by induction, because $B_L=0$ for $L<g_1$. In this case both series converge absolutely and uniformly on $\operatorname{Re}w\ge\sigma$, with $\sum_{\lambda>0}|b_\lambda|e^{-\lambda\sigma}\le\beta$ and $\sum_{\lambda>0}|a_\lambda|e^{-\lambda\sigma}\le1-(1-\beta)^{1/p}$. Then $g$ and $G$ solve (17) for $\operatorname{Re}w\ge\sigma$, $G=g^p$ and $|g-1|\le Ce^{-g_1\operatorname{Re}w}$. By the uniqueness in Lemma 8 (with a large enough $K$ and $A$) and the identity theorem, they are the functions of Lemma 8.

*Numbers for $p=3/2$.* Here $g_1=3/4$, $g_2=15/8$, $P=(3/2)^6=729/64$, and all $a_\lambda,b_\lambda$ are rational. Take $\sigma_0=5.4$ and $\beta=0.7$. The supremum $q$ is attained at $\lambda=3/4$, since $\frac2{1+\lambda}\le\frac87<\frac{\sigma_0}2$. The program computes an upper bound with outward rounding and finds $\Psi(0.7)\le0.6619$.

**Lemma 9.** Let $p=3/2$ and $w_0=4.0795753826+3.8224233671\,i$. In the disc $|w-w_0|<0.05$ the function $G$ has exactly one zero, and it is simple.

*Proof (computer assisted).* For $|w-w_0|\le0.05$ we have $p\operatorname{Re}w\ge6.04>\sigma_0$. So (17) and the two series at $pw$ and $p^2w$ give an absolutely convergent series for $G$ in this disc,
$$G(w)=\sum_\lambda\Big(a_\lambda(1+\lambda)^2e^{-p\lambda w}+2P\,b_\lambda e^{-(p\lambda+g_1)w}-P^2b_\lambda e^{-(p^2\lambda+g_2)w}\Big).$$
The program sums all terms with $\lambda\le L=20$ from exact rational coefficients with ball arithmetic. Let $s=\operatorname{Re}w_0-0.05$. The rest of the $k$-th derivative, $k=0,1,2$, over $\lambda>L$ is bounded by the majorant. For the first group the bound is
$$\sup_{\lambda\ge L}(1+\lambda)^2(p\lambda)^ke^{-\lambda(ps-\sigma_0)}\cdot\sum_{\lambda>0}|a_\lambda|e^{-\lambda\sigma_0}.$$
The supremum is attained at $\lambda=L$, because the logarithmic derivative is at most $\frac{2+k}\lambda-(ps-\sigma_0)$ and $L(ps-\sigma_0)\ge4$. The other two groups are bounded in the same way, with $(p\lambda+g_1)^k$ and $(p^2\lambda+g_2)^k$ and the exponents $ps-\sigma_0$ and $p^2s-\sigma_0$. The program gets
$$|G(w_0)|\le0.00063,\qquad|G'(w_0)|\ge0.6095,\qquad|G''|\le3.993\ \text{ on }|w-w_0|\le0.05.$$
On $|w-w_0|=0.05$ this gives $|G(w)-G'(w_0)(w-w_0)|\le0.00063+3.993\cdot\frac{0.05^2}2<0.0057<0.030<|G'(w_0)|\cdot0.05$. By Rouché's theorem $G$ has as many zeros in the disc as the linear function, one with multiplicity. $\square$

*Proof of Theorem 1.* If the limit existed for some $u\in\mathcal U_{3/2}$, then by the Corollary (with $a=3$) every zero of $G$ in $\operatorname{Re}w>0$ would have an order divisible by $3$. Lemma 9 gives a zero of order one. $\square$

## 10. The simple zero for $p\ge5/2$

**Lemma 10.** For every real $p\ge5/2$ the function $G$ defined by the series of Section 9 (and continued by (17)) has a simple zero in $\{\operatorname{Re}w>0\}$.

*Proof.* Let $S=2P=2p^{2p/(p-1)}$ and $t=\frac3{2S}$. The derivative of $\log S$ in $p$ is $\frac{2(p-1-\log p)}{(p-1)^2}>0$, and $S(5/2)=2(5/2)^{10/3}\ge42$ since $(5/2)^{10}\ge21^3$. So $t\le\frac1{28}$. Note $1+g_1=p^2-p+1\le p^2$. Let $\sigma_-=\frac{\log(1/t)}{g_1}$, so $e^{-g_1\sigma_-}=t$, and $\sigma_1=(p-\frac34)\sigma_-$.

*Majorant at $\sigma_1$ with $\beta=\frac15$.* In (19), $q=(1+g_1)^2e^{-(p-1)g_1\sigma_1}$, because $\frac2{1+\lambda}\le(p-1)\sigma_1$ for $\lambda\ge g_1$. (This follows from $\frac{2g_1}{1+g_1}\le2\le(p-1)(p-\frac34)\log28$.) So $q\le p^4t^{(p-1)(p-3/4)}\le p^4\,28^{-\frac74(p-1)}$. This decreases in $p\ge\frac52$ since $\frac4p\le1.6<\frac74\log28$, and at $p=\frac52$ it is at most $0.01$. Further $Se^{-g_1\sigma_1}=\frac32t^{p-7/4}$ and $\frac{S^2}4e^{-g_2\sigma_1}=\frac9{16}t^{(p-3/4)(p+1)-2}$, where the last exponent is at least $4$. As $1-(1-\beta)^{1/p}\le\beta$ and the two factors $1+e^{-\cdots}\beta$ are at most $\frac65$,
$$\Psi(\tfrac15)\le\frac{0.01}5+\frac65\cdot\frac32\cdot28^{-3/4}+\frac65\cdot\frac9{16}\cdot28^{-4}\le\frac15 .$$
Let $B=\sum_{\lambda>0}|b_\lambda|e^{-\lambda\sigma_1}\le\frac15$ and $A$ the same sum for $a_\lambda$. By the mean value theorem $A\le1-(1-B)^{1/p}\le\frac B{p(1-B)}\le\frac{5B}{4p}\le\frac B2$. So $B\le\frac q2B+\frac95t^{p-7/4}+\frac{27}{40}t^{(p-3/4)(p+1)-2}$. The last exponent exceeds $p-\frac74$ by $p^2-\frac34p-1\ge3$. This gives $B\le\frac{37}{20}t^{p-7/4}$.

*Rouché.* Put $\xi=Se^{-g_1w}$ and consider the region $|\xi+1|\le\frac12$ with $|\operatorname{Im}g_1w-\pi|<\pi$. The map $w\mapsto\xi$ is injective there and has a nonzero derivative. In this region $|\xi|\le\frac32$, so $\operatorname{Re}w\ge\sigma_->0$, and $p\operatorname{Re}w\ge p\sigma_->\sigma_1$. By (17) $G(w)=1+\xi+R(w)$ with
$$R(w)=\sum_{\lambda>0}a_\lambda(1+\lambda)^2e^{-p\lambda w}+\xi\,(G(pw)-1)-P^2e^{-g_2w}G(p^2w).$$
 - Since $p\sigma_-=\sigma_1+\frac34\sigma_-$, the first sum is at most $\sup_{\lambda\ge g_1}(1+\lambda)^2t^{3\lambda/(4g_1)}\cdot A$. The supremum is attained at $g_1$, because $\frac{2g_1}{1+g_1}\le2\le\frac34\log28$. With $A\le\frac54\cdot\frac{37}{20}\cdot\frac1pt^{p-7/4}$ and $(1+g_1)^2\le p^4$ this is at most $\frac{37}{16}p^3t^{p-1}\le\frac{37}{16}p^328^{-(p-1)}$. It decreases in $p\ge\frac52$ since $\frac3p\le\frac65<\log28$. So it is at most $\frac{37}{16}(\frac52)^328^{-3/2}$.
 - The second term is at most $\frac32t^{3/4}B\le\frac3{10}28^{-3/4}$.
 - The third is at most $\frac{S^2}4t^{p+1}\cdot\frac65=\frac{27}{40}t^{p-1}\le\frac{27}{40}28^{-3/2}$.

The sum is at most $0.2731<\frac12$ (checked exactly by the program). On the boundary $|\xi+1|=\frac12>|R|$. So $G$ has as many zeros in the region as $1+\xi$, one with multiplicity. $\square$

*Proof of Theorem 2.* Let $p=a/b\ge5/2$ be rational and not an integer, so $a\ge3$. The function of Lemma 10 is the function of Lemma 8 by the uniqueness argument in Section 9. If the limit existed, its simple zero would contradict the Corollary. $\square$

## 11. What is written proof and what is computed

The written proof covers Sections 2 to 8, the reduction in Section 9 and Section 10. The computer part of Theorem 1 is only Lemma 9 with the number $\Psi(0.7)$. No pulse profile is computed and no uniqueness of pulses is used. The program also tests the algebra of (7), the phases, the exponent rule of Lemma 7 on exact examples, and the constants of Section 10.

**What stays open.** Integer $p$ (there $u=F^{1/p}$ still branches at a simple zero of $F$, but the last steps are written here for non-integer rational $p$ only), irrational $p$, and rational $p<5/2$ other than $3/2$. No lower bound for the size of the modulation of the coefficient is proved. For $p\ge48$ the proposers proved nonconstancy for all real $p$ by a different method.
E
grep -n ";" proof.md | head; date -u
````

### TOOL RESULT  2026-12-27T20:14:50

````
Sun Dec 27 20:14:50 UTC 2026
````

### TOOL CALL Bash  2026-12-27T20:16:00

````
command:
cd /WORK/PC-9010723/out; cat > /tmp/patch_9010723.py <<'E'
s=open('proof.md').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("The same holds for every rational non-integer $p\\ge5/2$.","The same holds for every rational $p\\ge5/2$, integers included.")
r("From here on $p=a/b>1$ is rational in lowest terms and not an integer, so $b\\ge2$ and $a\\ge3$.","From here on $p=a/b>1$ is rational in lowest terms, with $b\\ge1$ and $a\\ge2$. Integers $p$ (that is $b=1$) are allowed.")
r("Let $T_N=2\\pi b^N$.","Let $T_N=2\\pi N\\,b^N$ for $N\\ge1$, so $T_N\\to\\infty$ also if $b=1$.")
r("Let $p=a/b\\ge5/2$ be rational and not an integer, so $a\\ge3$.","Let $p=a/b\\ge5/2$ be rational in lowest terms, so $a\\ge2$.")
r("its simple zero would contradict the Corollary.","its simple zero would contradict the Corollary, since $1$ is not divisible by $a$.")
r("Integer $p$ (there $u=F^{1/p}$ still branches at a simple zero of $F$, but the last steps are written here for non-integer rational $p$ only), irrational $p$, and rational $p<5/2$ other than $3/2$.","Nothing stays open for the question itself, which is about $p=3/2$. Not treated here are irrational $p$ and rational $p<5/2$ other than $3/2$.")
r("and by (3) $\\log v(x)-\\log u(x)=O(p^{-x})$.","and by (3) $\\log v(x)-\\log u(x)=O(p^{-x})$. On the real axis $h-1=O(1/w)$, also on unit discs about $w$, so $w\\,h'(w)=O(1)$ and $-(\\log v)'(x)=\\Lambda w+O(1)$.")
r("Here $|D|_{r,x}\\le|D(x)|+r|D'|_{r,x}\\le C+Crp^x$.","By (3) and the end of Section 5, $D'(x)=O(1)$. So $|D|_{r,x}\\le|D(x)|+r|D'|_{r,x}\\le C+Crp^x$.")
open('proof.md','w').write(s)
v=open('verify.py').read()
a="ph = all((g * P32**j * 2**(j + 3)).denominator == 1"; assert v.count(a)==1
open('verify.py','w').write(v)
t=open('src/tail_test.py').read()
t=t.replace("import numpy as np, math\np=1.5; n=24; cells=8","import sys, math\nimport numpy as np\np=1.5; n=int(sys.argv[1]) if len(sys.argv)>1 else 24; cells=8")
t+='''# size of the modulation of L: p^-x (W-pred) relative to the fitted constant, on 6<=x<=7
z=[(p**-nodes[i]*(W[i]-Wpred(nodes[i],lo)[0])) for i in range(len(nodes)) if 6<=nodes[i]<=7]
print("n=%d modulation peak to trough on [6,7]: %.3e"%(n,max(z)-min(z)))
'''
open('src/tail_test.py','w').write(t)
E
python3 -I /tmp/patch_9010723.py; rm /tmp/patch_9010723.py
(echo '# Zeros of F at finite height for a constant coefficient, exact backward recursion (floating point, 160 digits).'; echo '# Usage: finite_T.py RE IM N. The zeros minus iT approach w0 like 1/T.'; cat ../probe/finite_T.py) > src/finite_T.py
export OMP_NUM_THREADS=1
for n in 18 24 30; do timeout 100 python3 -I src/tail_test.py $n > runs/tail_$n.txt 2>&1 & done
for N in 5 7 9; do timeout 110 python3 -I src/finite_T.py 4.08 3.82 $N > runs/finite_T_$N.txt 2>&1 & done
(python3 -I verify.py > check_output.txt; echo "verify exit $?") & time wait
mv runs/tail_24.txt runs/tail_test.txt; tail -qn1 runs/tail_18.txt runs/tail_test.txt runs/tail_30.txt; grep -h '^c ' runs/tail*.txt; cat runs/finite_T_*.txt; tail -3 check_output.txt | cut -c1-120
````

### TOOL RESULT  2026-12-27T20:16:03

````
[1]   Done                    timeout 100 python3 -I src/tail_test.py $n > runs/tail_$n.txt 2>&1
[6]-  Done                    timeout 110 python3 -I src/finite_T.py 4.08 3.82 $N > runs/finite_T_$N.txt 2>&1
[2]   Done                    timeout 100 python3 -I src/tail_test.py $n > runs/tail_$n.txt 2>&1
[4]   Done                    timeout 110 python3 -I src/finite_T.py 4.08 3.82 $N > runs/finite_T_$N.txt 2>&1
[5]-  Done                    timeout 110 python3 -I src/finite_T.py 4.08 3.82 $N > runs/finite_T_$N.txt 2>&1
[3]-  Done                    timeout 100 python3 -I src/tail_test.py $n > runs/tail_$n.txt 2>&1
verify exit 0
[7]+  Done                    ( python3 -I verify.py > check_output.txt; echo "verify exit $?" )

real	0m2.868s
user	0m4.961s
sys	0m0.247s
n=18 modulation peak to trough on [6,7]: 1.385e-10
n=24 modulation peak to trough on [6,7]: 1.382e-10
n=30 modulation peak to trough on [6,7]: 1.388e-10
c 6.6962711809287
c 6.696271180921689
c 6.696271180924379
5 201.06193 [('(4.076810027 + 3.794123429j)', 4, '0.003663'), ('(4.076809823 + 3.794133587j)', 4, '0.003663')]
7 804.24772 [('(4.079157141 + 3.815945986j)', 4, '0.003679'), ('(4.079157128 + 3.815948561j)', 4, '0.003679')]
9 3216.9909 [('(4.079470112 + 3.820798688j)', 3, '0.00368'), ('(4.079470111 + 3.820799334j)', 3, '0.00368')]
CLAIM 5: PASS  constants of Section 10 for p >= 5/2 (exact): remainder <= 0.2731 < 1/2. The reduction to these constants
CLAIM 1: PASS  main theorem at p = 3/2: computer part complete (claims 2 to 4). The deduction is the written proof in pr
ALL PASS
````

### TOOL CALL Bash  2026-12-27T20:16:27

````
command:
cd /WORK/PC-9010723/out; python3 -I - <<'E'
import re
p=open('proof.md').read(); v=open('verify.py').read()
for a,b in (('17','12'),('18','13'),('19','14')):
    p=p.replace('\\tag{%s}'%a,'\\tag{%s}'%b).replace('(%s)'%a,'(%s)'%b); v=v.replace('(%s)'%a,'(%s)'%b)
v=v.replace('Fr(12))','Fr(12))')
def r(a,b):
    global v
    assert v.count(a)==1,(v.count(a),a); v=v.replace(a,b)
r("okm = val <= BETA and mono","okm = val <= Fr(6619, 10**4) <= BETA and mono")
r("h0 <= Fr(1, 100) and d1 >= Fr(58, 100) and d2 <= 5","h0 <= Fr(63, 10**5) and d1 >= Fr(6095, 10**4) and d2 <= Fr(3993, 1000)")
r("c.append(R < Fr(1, 2))","c.append(R <= Fr(2731, 10**4) < Fr(1, 2))")
r("for num, den in ((3, 2), (5, 2), (4, 3)):","for num, den in ((3, 2), (5, 2), (4, 3), (2, 1), (3, 1)):")
r("for g in (G1, G2) for j in range(60))","for g in (G1, G2) for j in range(60))")
open('proof.md','w').write(p); open('verify.py','w').write(v)
E
grep -n "Fr(12)\|Fr(13)\|Fr(14)\|series(Fr" verify.py; grep -no "tag{[0-9a-c]*}" proof.md | tr '\n' ' '
(time python3 -I verify.py > check_output.txt; echo exit $?) 2>&1 | grep -E "real|exit"; cut -c1-230 check_output.txt
cat > src/audit.py <<'E'
# independent recomputation at 50 digits (mpmath), sharing no code with verify.py
import mpmath as mp, random
mp.mp.dps=50
p=mp.mpf(3)/2; P=p**6
# G from (12) by grid of exponents in units 1/2^12 with real arithmetic up to L=14
from fractions import Fraction as Fr
L=14; q=Fr(3,2)
S=[Fr(0)]; seen={Fr(0)}
i=0
while i<len(S):
    x=S[i]; i+=1
    for y in [q*x,q*x+Fr(3,4),q*q*x+Fr(15,8)]+[x+z for z in list(S)]:
        if y<=L and y not in seen: seen.add(y); S.append(y)
S.sort(); b={S[0]:mp.mpf(1)}; lg={}; a={S[0]:mp.mpf(1)}
f=lambda x: mp.mpf(x.numerator)/x.denominator
for m in S[1:]:
    b[m]=a.get(m/q,0)*(1+f(m/q))**2+2*P*b.get((m-Fr(3,4))/q,0)-P**2*b.get((m-Fr(15,8))/q**2,0)
    # log-derivative route: lg = coefficients of G'/G, then g'/g = (2/3) G'/G
    lg[m]=-f(m)*b[m]-sum(lg[n]*b[m-n] for n in S[1:] if n<m and m-n in b)
    a[m]=-(mp.mpf(2)/3*(lg[m]+sum(lg[n]*a[m-n] for n in S[1:] if n<m and m-n in a)))/f(m)
w=mp.mpc('4.0795753826','3.8224233671')
def G(w,k=0):
    ser=lambda c,w,d: mp.fsum(c[m]*(-f(m))**d*mp.exp(-f(m)*w) for m in S)
    return ser(a,p*w,0)-2*ser(a,p*w,1)+ser(a,p*w,2)+2*P*mp.exp(-3*w/4)*ser(b,p*w,0)-P**2*mp.exp(-15*w/8)*ser(b,p*p*w,0)
print("G(w0)",mp.nstr(G(w),8),"G'",mp.nstr(mp.diff(G,w),10),"G''",mp.nstr(mp.diff(G,w,2),8))
print("max |G''| sampled on the circle",mp.nstr(max(abs(mp.diff(G,w+mp.mpf('.05')*mp.expjpi(2*mp.mpf(j)/12),2)) for j in range(12)),6))
ln=[mp.arg(G(w+mp.mpf('.05')*mp.expjpi(2*mp.mpf(j+1)/48))/G(w+mp.mpf('.05')*mp.expjpi(2*mp.mpf(j)/48))) for j in range(48)]
print("winding number",mp.nstr(sum(ln)/(2*mp.pi),12))
s=mp.mpf('5.4'); be=mp.mpf('0.7')
Psi=(mp.mpf(7)/4)**2*mp.exp(-3*s/8)*(1-(1-be)**(1/p))+2*P*mp.exp(-3*s/4)*(1+mp.exp(-3*s/8)*be)+P**2*mp.exp(-15*s/8)*(1+mp.exp(-15*s/16)*be)
print("Psi(0.7)",mp.nstr(Psi,10))
R=mp.mpf(37)/16*mp.mpf(125)/8*mp.mpf(28)**-1.5+mp.mpf(3)/10*mp.mpf(28)**-.75+mp.mpf(27)/40*mp.mpf(28)**-1.5
print("Section 10 remainder",mp.nstr(R,10))
bad=0
for _ in range(20000):
    r=random.uniform(.01,1); r1=r*random.uniform(.5,.99999); k=random.choice([1,2,3,5,10,100,1000,10**4])
    if k*k*mp.mpf(r1)**(k-1)/mp.mpf(r)**k>2*r/(r-r1)**2: bad+=1
print("violations of the factor in (N4):",bad)
print("max of the convolution constant:",max((k+1)**2*sum(1/((i+1)**2*(k-i+1)**2) for i in range(1,k)) for k in range(2,600)))
# Lemma 10 directly for a few p: ratio |R|/(1/2) on the circle, with the leading terms of the series
for pp in (2.5,3.0,3.7,5.0,8.0):
    pp=mp.mpf(pp); al=2/(pp-1); PP=pp**(al*pp); g1=pp*pp-pp; g2=(pp+1)*g1; m=0
    B1=2*PP; A1=B1/pp
    for j in range(48):
        xi=-1+mp.expjpi(2*mp.mpf(j)/48)/2; w=(-mp.log(-xi/(2*PP))+1j*mp.pi)/g1
        R=A1*(1+g1)**2*mp.exp(-pp*g1*w)+xi*B1*mp.exp(-g1*pp*w)-PP**2*mp.exp(-g2*w); m=max(m,abs(R))
    print("p",mp.nstr(pp,3),"max |R| leading terms",mp.nstr(m,5))
E
time timeout 110 python3 -I src/audit.py | tee runs/audit.txt
````

### TOOL RESULT  2026-12-27T20:16:37

````
305:    ser = series(Fr(20))
7:tag{1} 27:tag{2} 37:tag{3} 41:tag{4} 53:tag{5} 83:tag{6} 115:tag{a} 117:tag{b} 121:tag{c} 152:tag{7} 178:tag{8} 182:tag{9} 204:tag{10} 212:tag{11} 238:tag{12} 258:tag{13} 262:tag{14} real	0m3.062s
exit 0
self-test of the ball exponential (with mpmath at 50 digits): ok
CLAIM 2: PASS  algebra of the rigid tail equation (7) and of the phases in Section 8 (exact). The analytic part, Sections 2 to 6, is a written proof
CLAIM 3: PASS  exponent rule of Lemma 7 on 58 exact Puiseux chains (232 steps), and a zero of order 3 stays harmless (control). The lemma itself is a written proof
  majorant at sigma0=5.4: right side of (14) <= 0.6619 <= 0.7. Partial sums 0.5399 and 0.3685 over 822 exponents. At sigma=4 the test fails as it must
  at w0=4.0795753826+3.8224233671i: |G|<=0.00063, |G'|>=0.6095, |G''|<=3.993 on |w-w0|<=0.05
CLAIM 4: PASS  the limit function G has exactly one zero in |w-w0|<0.05 and it is simple (certified). The shifted centre w0+0.2 is refused (control)
CLAIM 5: PASS  constants of Section 10 for p >= 5/2 (exact): remainder <= 0.2731 < 1/2. The reduction to these constants is a written proof
CLAIM 1: PASS  main theorem at p = 3/2: computer part complete (claims 2 to 4). The deduction is the written proof in proof.md
ALL PASS
G(w0) (3.6093031e-12 - 1.2703816e-12j) G' (0.6281819313 - 0.009685768526j) G'' (-0.25558394 - 0.096888202j)
max |G''| sampled on the circle 0.296052
winding number 1.0
Psi(0.7) 0.6618758086
Section 10 remainder 0.2730757399
violations of the factor in (N4): 0
max of the convolution constant: 1.517106786434368
p 2.5 max |R| leading terms 0.078815
p 3.0 max |R| leading terms 0.017602
p 3.7 max |R| leading terms 0.0013571
p 5.0 max |R| leading terms 4.2318e-6
p 8.0 max |R| leading terms 2.8809e-13

real	0m6.169s
user	0m6.156s
sys	0m0.012s
````

### TOOL CALL Bash  2026-12-27T20:17:16

````
command:
cd /WORK/PC-9010723/out; NOW=$(date -u '+%Y-%m-%d %H:%M'); cat > README.md <<'E'
# The tail coefficient of a Hertz pulse always depends on the lattice phase

**Result.** Let $p=3/2$. For every even continuous $u>0$ with $\log u$ concave, $u\to0$ at both infinities and $u(x)=\int_{-1}^{1}(1-|s|)u(x-s)^p\,ds$, the limit of $p^{-x}\log(1/u(x))$ as $x\to+\infty$ does not exist. This answers the question on the side of universal nonconvergence. No uniqueness of pulses is used and no pulse profile is computed. The same holds for every rational $p\ge5/2$, integers included.

**How it works.** Suppose the limit $c$ exists. Then $u$ equals a universal analytic function of $w=c\,p^x$ in the tail. Read as a backward shift, the wave equation continues $u$ and $F=u^p$ analytically to the strip $|\mathrm{Im}\,z|<\pi/(2\log p)$, because a branch point could never disappear before the left tail, which is analytic by evenness. At large height $F$ approaches an explicit limit function $G$. For $p=3/2$ this $G$ has a simple zero near $w_0=4.07958+3.82242i$. But $F^2=u^3$ allows only zeros of order divisible by three. This is a contradiction.

## Claims

1. **Main theorem, $p=3/2$.** The limit fails to exist for every pulse of the class. Proof in `proof.md`, with claim 4 as its only computed ingredient.
2. **Rigidity, every $p>1$.** If the limit exists, it is a number $c\in(0,\infty)$ and $u(x)=C_pw^\alpha e^{-w}h(w)$ for large $x$, with $w=c\,p^x$, $\alpha=2/(p-1)$ and an analytic $h$ that depends on $p$ only. Written proof (Sections 2 to 6). The program checks the algebra of the tail equation (7) and the phases.
3. **No singularity can end.** Under the same assumption and for rational $p$, $u$ and $F$ are analytic in the whole strip. Written proof (Lemma 7). The program checks the exponent rule on exact examples.
4. **Certified zero.** The limit function $G$ for $p=3/2$ has exactly one zero in $|w-w_0|<0.05$, $w_0=4.0795753826+3.8224233671i$, and it is simple. Computed bounds: $|G(w_0)|\le0.00063$, $|G'(w_0)|\ge0.6095$, $|G''|\le3.993$ on the disc. Exact rational coefficients and ball arithmetic.
5. **Other exponents.** The limit also fails to exist for every pulse if $p\ge5/2$ is rational. Written proof (Section 10). The program checks its constants exactly.

A line `CLAIM n: PASS` covers only what the program tests. What rests on the written proof is named in the line.

## Reproduce

`python3 -I verify.py` from this folder (standard library, about 3 seconds, mpmath is used only for an extra self-test if present). The output is in `check_output.txt`. The program contains negative controls: a shifted centre, a majorant point that is too small, a harmless zero of order three, and a height that is too small for the phases.

Not part of the proof, floating point only:
- `src/tail_test.py` solves the pulse equation numerically and compares it with the universal tail. They agree to about 2e-9 in $\log u$ for $4\le x\le7.2$, with $c\approx6.69627$. The rest, divided by $p^x$, has a peak-to-trough size of about 1.39e-10. This agrees with the size 1.4e-10 reported by the proposers.
- `src/finite_T.py` finds zeros of $F$ at finite height. They approach $w_0$ like $1/T$.
- `src/audit.py` recomputes the constants with mpmath at 50 digits. `src/explore_zero.py` looks for zeros at other exponents.

## Closest earlier result and what is new

The closest earlier result is the proposers' note (https://github.com/DelicateNorman/hertz-tail-phase, commit f6008b3). It proves for all $p>1$ that $p^{-x}\log(1/u(x))=L(x)+O((1+x)p^{-x})$ with a positive periodic $L$, and that $L$ is not constant for real $p\ge48$. At $p=3/2$ it has uncertified numerics only. New here: nonconstancy at $p=3/2$ and at all rational $p\ge5/2$, the rigidity theorem, and the argument with branch points and the zero of $G$. The general strategy (a constant coefficient forces an analytic continuation, which leads to a contradiction) is known for iterated polynomials, see Derfel, Grabner and Vogl, arXiv:0704.3952, Theorem 2.4. The equation here is an advance-delay equation with a non-integer power and is not covered by that theorem.

## What stays open

Nothing for the question as stated. Not treated: irrational $p$ and rational $p<5/2$ other than $3/2$. No lower bound for the size of the modulation is proved.
E
cat >> sources.md <<'E'
- https://github.com/OpenRSI-Foundation/physics-commons/issues/10723 the proposal and its one automatic comment. Taken: the exact statement of the question.
- https://api.datacite.org record of doi 10.5281/zenodo.25210665 (Z. He, tails of the double-update travelling wave), abstract only, the full text was removed from Zenodo. A different equation with base 2. Nothing taken.
- https://arxiv.org/abs/2512.05913 passages on double exponential tails. A different wave equation, tail conjectured only. Nothing taken.
E
cat >> log.md <<E
- 2026-12-27 19:58 UTC Session started. Public issue search: no answer posted.
- 2026-12-27 20:05 UTC Exact series for the limit function computed. Zeros found also at 5/4, 4/3, 5/3, 7/4, 5/2, 7/2 (floating point).
- 2026-12-27 20:08 UTC First run of the checker failed: the majorant value 0.6 at 5.4 was too tight. Replaced by 0.7, which passes. Series length raised to exponent 20.
- 2026-12-27 20:08 UTC Numerical pulse compared with the universal tail. Agreement to about 2e-9.
- 2026-12-27 20:10 UTC Second public search. One removed Zenodo preprint has a similar title and treats a different equation. No answer to the question found.
- 2026-12-27 20:15 UTC Full proof written. Reading it again showed that integer exponents are covered too, so the second theorem was widened.
- $NOW UTC Audit: constants recomputed at 50 digits, winding number one, pass conditions tied to the printed digits. Modulation 1.39e-10 at three resolutions.
E
cat > /tmp/res_9010723.py <<'E'
import json
r={
[setup field],"claim":"full solution",
"title":"For every log-concave Hertz pulse (p=3/2) the limit of p^(-x) log(1/u(x)) fails to exist",
"open_part":"The whole question: must the limit of p^(-x) log(1/u(x)) fail to exist for every even log-concave pulse at p=3/2? The answer is yes (universal nonconvergence).",
"builds_on":"None",
"result":"Let $p=3/2$. For every even continuous $u>0$ with $\\log u$ concave, $u\\to0$ at both infinities and $u(x)=\\int_{-1}^{1}(1-|s|)u(x-s)^p ds$, the limit of $p^{-x}\\log(1/u(x))$ as $x\\to+\\infty$ does not exist. No uniqueness of pulses is used and no profile is computed. If a limit $c$ existed, the tail would be a universal analytic function of $w=c p^x$, and $u$ and $F=u^p$ would extend analytically to the strip $|\\mathrm{Im} z|<\\pi/(2\\log p)$, because a branch point could never disappear before the left tail. High in the strip $F$ approaches an explicit function $G$ that has exactly one zero, a simple one, within 0.05 of $4.0795753826+3.8224233671i$ (certified). This contradicts $F^2=u^3$, which allows only zeros of $F$ of order divisible by three. The same statement is proved for every rational $p\\ge5/2$, integers included.",
"checker_note":"verify.py certifies the zero with exact rational coefficients and ball arithmetic, checks the tail equation, the phases, the exponent rule on exact examples and the constants for p>=5/2, and has negative controls. The analytic deduction is the written proof in proof.md.",
"sources":[
"X. Zhang and Z. Cui, hertz-tail-phase (commit f6008b3), https://github.com/DelicateNorman/hertz-tail-phase, proof.md: existence and regularity of the periodic coefficient, refined tail, nonconstancy for p>=48, numerics at 3/2",
"Proposal issue 10723, https://github.com/OpenRSI-Foundation/physics-commons/issues/10723: the statement of the question",
"K. Ahnert and A. Pikovsky, arXiv:0808.3059v3, https://arxiv.org/abs/0808.3059, Section III.3: the heuristic shift relation with a constant coefficient",
"A. Stefanov and P. Kevrekidis, arXiv:1105.3364, https://arxiv.org/abs/1105.3364, abstract and keyword passages: existence of bell-shaped waves",
"J. English and R. Pego, https://doi.org/10.1090/S0002-9939-05-07851-2, abstract only: double-exponential decay",
"G. Derfel, P. Grabner, F. Vogl, arXiv:0704.3952, https://arxiv.org/abs/0704.3952, Theorem 2.4: a constant periodic function only for special polynomials",
"O. Costin and G. Giacomin, arXiv:1206.1468, https://arxiv.org/abs/1206.1468, Theorem 1.3: tiny periodic amplitudes for quadratic maps",
"E. Ben-Naim and P. Krapivsky, arXiv:1209.0043, https://arxiv.org/abs/1209.0043, Eqs. (13)-(14): the same shift relation solved with a constant"],
"software":"Python 3.12.9, mpmath 1.4.1 (self-test and audit only), numpy 2.3.4 (exploration only)",
"notes":[
"Method: a constant coefficient forces analyticity in a strip, and a certified simple zero of the large-height limit contradicts F^2=u^3.",
"Hypotheses: exactly those of the question (even, continuous, positive, log-concave, vanishing at both infinities).",
"Closest earlier result: the proposers' note, which proves nonconstancy for real p>=48 and has only uncertified numerics at p=3/2. New here: p=3/2, all rational p>=5/2, and the rigidity theorem for all p>1.",
"The idea that a constant coefficient leads to a continuation and a contradiction is known for iterated polynomials (arXiv:0704.3952). That theorem does not cover this advance-delay equation.",
"Open: irrational p, rational p<5/2 other than 3/2, and a lower bound for the size of the modulation.",
"Floating point cross-check: a computed pulse agrees with the universal tail and leaves a modulation of about 1.39e-10, as the proposers saw."],
[setup field]}
assert len(r["title"])<=110
json.dump(r,open("summary.json","w"),indent=1,ensure_ascii=False)
E
python3 -I /tmp/res_9010723.py; rm /tmp/res_9010723.py
cat >> ../notes.md <<'E'
Audit list: directions of bounds: exp_up/exp_low, tails upper, |G'| lower minus tail (ok). Constants recomputed (src/audit.py). Printed digits = PASS conditions (ok).
PASS lines name what is written proof (ok). Lemma ends: a>=2 incl. integers b=1 (T_N=2 pi N b^N), tau->0 in phase 2 fixed by starting radii at T-1, k=0 in Lemma 2 (ok).
Model: same limit, real x (ok). Claim type: full solution, no conditional step. Closest result named (ok).
E
grep -n ";" README.md log.md sources.md proof.md summary.json | head; grep -niE "notes_plan\.md|brief|notes_literature\.md|list_issues\.py|[setup file]" README.md log.md sources.md proof.md summary.json src/* | head; ls -R . | head -40; du -sh .
python3 -I /TOOLS/list_issues.py PC-9010723 --comments 10723 | grep -vi "^$" | cut -c1-160 | head -12; grep -n "authors\|Authors" -m3 /PAPERS/1209.0043.txt | head; date -u
````

### TOOL RESULT  2026-12-27T20:17:17

````
.:
README.md
__pycache__
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

./__pycache__:
verify.cpython-312.pyc

./runs:
audit.txt
finite_T_5.txt
finite_T_7.txt
finite_T_9.txt
tail_18.txt
tail_30.txt
tail_test.txt

./src:
audit.py
explore_zero.py
finite_T.py
tail_test.py
176K	.
0 issue(s) name PC-9010723
Sun Dec 27 20:17:17 UTC 2026
````

### TOOL CALL Bash  2026-12-27T20:17:29

````
command:
cd /WORK/PC-9010723/out; rm -r __pycache__
python3 -I - <<'E'
import json
r=json.load(open('summary.json'))
r["builds_on"]="Proposal issue #10723 (Sections 5 to 9 of its attached note are the model for the tail asymptotics, which are proved again here for a constant coefficient)"
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
s=open('log.md').read()
for a,b in (("20:05 UTC Exact","20:08 UTC (or shortly before) Exact"),("20:08 UTC First run","20:08 UTC (or shortly before) First run"),("20:10 UTC Second","20:14 UTC (or shortly before) Second")):
    assert s.count(a)==1; s=s.replace(a,b)
s+="- 2026-12-27 20:17 UTC Public issue search repeated. No answer posted, no new comment on the proposal. Deliverables final.\n"
open('log.md','w').write(s)
E
python3 -I verify.py > check_output.txt; echo $?; tail -1 check_output.txt; python3 -I -c "import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],len(d['title']))"; grep -c ";" *.md summary.json; ls
````

### TOOL RESULT  2026-12-27T20:17:32

````
0
ALL PASS
[setup value] full solution 88
README.md:0
log.md:0
proof.md:0
sources.md:0
summary.json:0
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

## ASSISTANT  2026-12-27T20:17:33

Done.

## USER  2026-12-27T20:28:37

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T20:28:40

````
command:
cd /WORK/PC-9010723; date -u; ls -la . out | head -50; wc notes_review.md; head -c 20000 notes_review.md
````

### TOOL RESULT  2026-12-27T20:28:40

````
Sun Dec 27 20:28:40 UTC 2026
.:
total 148
drwxrwxr-x   7 user user  4096 Dec 27 20:28 .
drwxrwxr-x 937 user user 36864 Dec 27 20:28 ..
-rw-rw-r--   1 user user  6219 Dec 27 15:28 notes_statement.md
-rw-rw-r--   1 user user 10130 Dec 27 19:51 code_search.md
drwxrwxr-x   8 user user  4096 Dec 27 20:11 dl
drwxrwxr-x   2 user user  4096 Dec 27 15:20 input
-rw-rw-r--   1 user user  1696 Dec 27 20:17 notes.md
drwxrwxr-x   4 user user  4096 Dec 27 20:17 out
-rw-rw-r--   1 user user  4848 Dec 27 15:28 notes_plan.md
-rw-rw-r--   1 user user  6215 Dec 27 19:58 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 27 15:27 probe
-rw-rw-r--   1 user user  7476 Dec 27 20:28 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 27 19:57 runs

out:
total 100
drwxrwxr-x 4 user user  4096 Dec 27 20:17 .
drwxrwxr-x 7 user user  4096 Dec 27 20:28 ..
-rw-rw-r-- 1 user user  4242 Dec 27 20:17 README.md
-rw-rw-r-- 1 user user  1047 Dec 27 20:17 check_output.txt
-rw-rw-r-- 1 user user  1992 Dec 27 20:17 log.md
-rw-rw-r-- 1 user user 38855 Dec 27 20:16 proof.md
-rw-rw-r-- 1 user user  3958 Dec 27 20:17 summary.json
drwxrwxr-x 2 user user  4096 Dec 27 20:16 runs
-rw-rw-r-- 1 user user  2329 Dec 27 20:17 sources.md
drwxrwxr-x 2 user user  4096 Dec 27 20:16 src
-rw-rw-r-- 1 user user 16806 Dec 27 20:16 verify.py
  94 1154 7476 notes_review.md
[setup line removed]
Closest earlier result: Proposers' note, github.com/DelicateNorman/hertz-tail-phase (1 commit, f6008b3): periodic C^1 coefficient L for all p>1, nonconstant for real p>=48, "The sphere exponent 3/2 remains open here"
[setup line removed]

Review session 2026-12-27 20:17 to 20:29 UTC. I did not produce the result.

## Does it settle the whole question?

Question (input/problem.json), part by part:

1. Setting: p=3/2, every even continuous u:R->(0,inf), log u concave, u->0 at both infinities, u = K*u^p with the
   triangle kernel, real coordinate. SETTLED with the same class. Theorem 1 of proof.md uses exactly the class U_{3/2}.
   No hypothesis added, no uniqueness used, no "large x" or "large p" narrowing.
2. "Must the limit of p^{-x} log(1/u(x)) fail to exist for every such pulse?" SETTLED, answer yes. Theorem 1 excludes a
   finite limit and the value +infinity (Lemma 1 shows that any limit in [0,inf] is a number in (0,inf), then Sections 5 to 9
   give the contradiction).
3. "Prove universal nonconvergence, or prove existence of one pulse with a limit." SETTLED on the first side.

Extra, beyond the question: the same for every rational p>=5/2 (Theorem 2) and a rigidity theorem for all p>1 (Theorem 3).
The claim "full solution" is right, provided the written proof holds. I found no gap in it (see below).

## What I checked and how

Statement. Same model, same quantity, same conventions as the proposal. OK.

Proof, read line by line (all 303 lines).
- Lemma 1 (tail with constant c). Re-derived each inequality by hand. The algebra A(x+1)-pA(x)=2 log(p Lambda w) is right
  (alpha(p-1)=2, C_p^{p-1}=p^{alpha+2} Lambda^2). Own numerical test (ref/pulse.py, Petviashvili iteration, grid 1/200 and
  1/400): c=6.69723 and 6.69654 (Richardson 6.6963, submission 6.69627). W-(w-4 log w-log C_p) = 0.0957 at x=6 and 0.0628
  at x=7 against the predicted
[... 5490 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T20:29:12

````
command:
cd /WORK/PC-9010723/out; date -u; cat > src/lemma_test.py <<'E'
# Floating point stress test of the two delicate estimates, Lemma 3 (ii) and inequality (9) in Lemma 6 (p=3/2).
# Not part of the proof. Norms are truncated at order ORD. Functions are Taylor jets f[k]=f^(k)(x)/k!.
# Lemma 3 (ii) is tested without the exact pulse: W is given on [x,x+2] and W(.+1) is DEFINED by (4).
# Reported: the smallest constant C0 that makes the inequality true. It must stay bounded as x grows and r varies.
import math, random
import numpy as np
p=1.5; Lam=math.log(p); c=6.69627; ORD=14
fac=np.array([math.factorial(k) for k in range(ORD+3)],float)
def mul(f,g):
    n=min(f.shape[0],g.shape[0]); return np.array([sum(f[j]*g[k-j] for j in range(k+1)) for k in range(n)])
def jexp(f):
    g=[np.exp(f[0])]
    for k in range(1,f.shape[0]): g.append(sum(j*f[j]*g[k-j] for j in range(1,k+1))/k)
    return np.array(g)
def jlog(f):
    g=[np.log(f[0])]
    for k in range(1,f.shape[0]): g.append((f[k]-sum(j*g[j]*f[k-j] for j in range(1,k))/k)/f[0])
    return np.array(g)
def der(f): return np.array([(k+1)*f[k+1] for k in range(f.shape[0]-1)])
def norm(f,r,start=0): return sum(r**k/fac[k]*abs(f[k]) for k in range(start,min(ORD,f.shape[0])))
class Tail:
    """W = w - 4 log w + eps p^x cos(2 pi m x + ph) on the scale of the tail, exact jets"""
    def __init__(s,eps,m,ph): s.e,s.m,s.ph=eps,m,ph
    def jet(s,x):
        x=np.asarray(x,float); n=ORD+3; w=c*p**x; z=Lam+2j*math.pi*s.m
        J=[w*Lam**k/fac[k]+(s.e*p**x*np.exp(1j*(2*math.pi*s.m*x+s.ph))*z**k).real/fac[k] for k in range(n)]
        J[0]=J[0]-4*(math.log(c)+Lam*x); J[1]=J[1]-4*Lam
        return np.array(J)
xg,wg=np.polynomial.legendre.leggauss(60)
def step_test(T,x,r):
    h=p**-x; cuts=[0]+[v for v in (.3*h,h,3*h,8*h,20*h,60*h) if v<.5]+[.5,1,2]
    s=np.concatenate([(a+b)/2+(b-a)/2*xg for a,b in zip(cuts,cuts[1:])]); q=np.concatenate([(b-a)/2*wg for a,b in zip(cuts,cuts[1:])])
    k=np.minimum(s,2-s); W0=T.jet(x); Ws=T.jet(x+s)
    g=p*(Ws-W0[:,None]); E=jexp(-g); Q=(E*(k*q)[None,:]).sum(1)
    Wn=p*W0-jlog(Q); Vn=der(Wn)
    y1=p**-(x+1)*norm(Vn,r,1)
    grid=np.linspace(0,.5,41); Js=T.jet(x+grid)
    Y=max(p**-(x+t)*norm(der(Js[:,i]),r,1) for i,t in enumerate(grid))
    need=(y1/Y-1)*1.0
    return need/(Y+p**-x+r*p**-x/Y),Y,y1
def nine_test(Tu,Tv,x,r):
    def B(T):
        J=T.jet(x); J1=T.jet(x+1); V=der(J); n=ORD+1
        return p**(-2*x)*(mul(V,V)[:n]-der(V)[:n]+2*jexp(-(p-1)*J)[:n]-jexp(J-p*J1)[:n])
    bu,bv=B(Tu),B(Tv); lhs=norm(jlog(bv)-jlog(bu),r)
    D=Tv.jet(x)-Tu.jet(x); D1=Tv.jet(x+1)-Tu.jet(x+1)
    rhs=p**-x*norm(der(D),r)+p**(-2*x)*norm(der(der(D)),r)+math.exp(-.1*p**x)*(norm(D,r)+norm(D1,r))
    return lhs/rhs
rng=random.Random(5); bad=False
for x in (6,8,10,12,14,17,20):
    a=[];b=[]; Ym=0
    for _ in range(40):
        m=rng.choice([1,2,3,5]); eps=10**rng.uniform(-6,-2.5)/(2*math.pi*m)**2; r=10**rng.uniform(-4,-.8)
        T=Tail(eps,m,rng.uniform(0,6.28)); T2=Tail(eps*rng.uniform(-1,1),rng.choice([1,2,3,5]),rng.uniform(0,6.28))
        v,Y,_=step_test(T,x,r)
        a.append(v); Ym=max(Ym,Y); b.append(nine_test(T,T2,x,r))
    print("x=%2d  Lemma 3(ii): needed C0 <= %.3f (max Y %.2f)   (9): needed C <= %.3f"%(x,max(a),Ym,max(b)))
    bad|=max(a)>10 or max(b)>10 or not np.isfinite(max(a)+max(b))
print("bounded constants" if not bad else "UNBOUNDED")
E
time OMP_NUM_THREADS=1 timeout 100 python3 -I src/lemma_test.py 2>&1 | tail -15 | tee runs/lemma_test.txt
python3 -I /TOOLS/list_issues.py PC-9010723 --comments 10723 | grep -v '^$' | cut -c1-150 | head -8
grep -n "Lemma 5\.\|Take \$A=\|with a large enough\|c_q\|Uniqueness\.\|this bound is unique\|program gets\|A\\\\mu(w),.qquad" proof.md | cut -c1-260
````

### TOOL CALL WebSearch  2026-12-27T20:29:13

````
query:
English Pego "On the solitary wave pulse in a chain of beads" full text pdf double-exponential decay

mode:
standard
````

### TOOL RESULT  2026-12-27T20:29:14

````
Sun Dec 27 20:29:12 UTC 2026
x= 6  Lemma 3(ii): needed C0 <= -0.002 (max Y 0.15)   (9): needed C <= 0.626
x= 8  Lemma 3(ii): needed C0 <= -0.001 (max Y 0.11)   (9): needed C <= 0.659
x=10  Lemma 3(ii): needed C0 <= -0.000 (max Y 0.14)   (9): needed C <= 0.713
x=12  Lemma 3(ii): needed C0 <= -0.000 (max Y 0.14)   (9): needed C <= 0.734
x=14  Lemma 3(ii): needed C0 <= 0.002 (max Y 0.16)   (9): needed C <= 0.736
x=17  Lemma 3(ii): needed C0 <= 0.001 (max Y 0.10)   (9): needed C <= 0.743
x=20  Lemma 3(ii): needed C0 <= -0.000 (max Y 0.16)   (9): needed C <= 0.745
bounded constants

real	0m0.655s
user	0m0.607s
sys	0m0.054s
0 issue(s) name PC-9010723
89:$$|(u^q)^{(j)}(x)|\le c_q\,j!\,\frac{M^jG_j(a)}{(j+1)^2}u(x)^q,\qquad c_q=\sum_{m\ge1}\Big|\binom qm\Big|12^{-m}6^{m-1}<\infty.$$
90:For $j=0$ this holds with $c_q$ replaced by $1$.
155:**Lemma 5.** There are $K_0,A$ such that for each $K\ge K_0$ there is exactly one analytic $h$ on $\Omega=\{\operatorname{Re}w>K\}$ with
156:$$|h(w)-1|\le A\mu(w),\qquad \mu(w)=\frac1{|w|}+e^{-g_1\operatorname{Re}w},$$
161:with $C'=C'(p)$. (The terms with $h/w$, $h/w^2$ and the two exponentials applied to $h=1$ give the last $C'$ in the first bound.) For $z_1,z_2$ in a disc about $1$ of radius $\epsilon\le\frac12$, $|z_1^{1/p}-z_2^{1/p}|\le\frac1p(1+C'\epsilon)|z_1-z_2|$. Ta
235:By Lemma 7 the functions $h(w)=u/(C_pw^\alpha e^{-w})$ and $H(w)=F/(C_p^pw^{\alpha p}e^{-pw})$, with $w=c\,p^z$ and principal powers of $w$, are analytic on $\{\operatorname{Re}w>0\}$. They satisfy (7) and $H^b=h^a$ there, and on $\operatorname{Re}w>K$ the
239:On $\{\operatorname{Re}w>K\}$ the solution of (12) with $G=g^p$ and this bound is unique if $K$ is large.
241:*Proof.* *Uniqueness.* Let $(g_j)_{j\ge0}$ and $(\hat g_j)_{j\ge0}$ be two sequences of analytic functions on $\Omega$ with $|g_j-1|,|\hat g_j-1|\le Ae^{-g_1\operatorname{Re}w}$ and, with $G_j=g_j^p$,
263:$q=\sup_{\lambda\ge g_1}(1+\lambda)^2e^{-(p-1)\lambda\sigma}$. $\Psi$ is increasing. If $\Psi(\beta)\le\beta<1$ for some $\beta>0$, then $B_L\le\beta$ for all $L$ by induction, because $B_L=0$ for $L<g_1$. In this case both series converge absolutely and u
273:The supremum is attained at $\lambda=L$, because the logarithmic derivative is at most $\frac{2+k}\lambda-(ps-\sigma_0)$ and $L(ps-\sigma_0)\ge4$. The other two groups are bounded in the same way, with $(p\lambda+g_1)^k$ and $(p^2\lambda+g_2)^k$ and the ex
````

### TOOL RESULT  2026-12-27T20:29:18

````
Web search results for query: "English Pego "On the solitary wave pulse in a chain of beads" full text pdf double-exponential decay"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/physics/0503161"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/0712.0006"},{"title":"Solitary wave trains in granular chains: Experiments, theory and simulations","url":"https://arxiv.org/pdf/0712.0006"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/cond-mat/0512645"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1109.5625"},{"title":"labo.msc.u-paris.fr","url":"https://labo.msc.u-paris.fr/~falcon/PRE97/PRE97.pdf"},{"title":"www.math.ucla.edu","url":"https://www.math.ucla.edu/~mason/papers/dimershort.pdf"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/cond-mat/0510089"},{"title":"Wave localization in strongly nonlinear Hertzian chains with mass defect","url":"https://arxiv.org/pdf/0901.3532"},{"title":"Method and apparatus for nondestructive evaluation and monitoring of materials and structures","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8327709"}]

The search did not turn up Pego's paper "On the solitary wave pulse in a chain of beads," so I couldn't find a full-text PDF or any statement about double-exponential decay in these results.

The results were related granular-chain papers:
- A 1997 Physical Review E paper by Coste, Falcon, and Fauve covers solitary waves in a chain of beads under Hertz contact. It's the closest match to the topic, and a PDF is hosted at labo.msc.u-paris.fr. Solitary waves in a chain of beads under Hertz contact
- A Job, Melo, Sokolow, and Sen paper on solitary wave trains in granular chains (arXiv 0712.0006) reports that the force amplitude of the pth single pulse in a solitary wave train has been found to decrease approximately exponentially. That is a single-exponential statement about wave trains, not the double-exponential decay you asked about.

To find Pego's paper, try searching for its journal citation or the authors' names with "Proceedings of the Royal Society" or "pulse chain of beads," or check the Pego or Royal Society publication pages directly.


````

### TOOL CALL Bash  2026-12-27T20:29:35

````
command:
cd /WORK/PC-9010723/out; python3 -I - <<'E'
s=open('src/lemma_test.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("    need=(y1/Y-1)*1.0\n    return need/(Y+p**-x+r*p**-x/Y),Y,y1","""    y0=p**-x*norm(der(W0),r,1)
    # stricter than (ii): |y(x+1)-y(x)| at the same point, against Y(Y+p^-x)+r p^-x
    den=Y*(Y+p**-x)+r*p**-x
    # control: V(.+1)=pV without the logarithmic term but with a wrong factor p+0.05 must need an unbounded constant
    yw=p**-(x+1)*norm((p+.05)*der(W0),r,1)
    return max((y1/Y-1)*Y/den,abs(y1-y0)/den),Y,abs(yw-y0)/den""")
r("v,Y,_=step_test(T,x,r)","v,Y,w=step_test(T,x,r); ctl=max(ctl,w)")
r("a=[];b=[]; Ym=0","a=[];b=[]; Ym=ctl=0")
r('(9): needed C <= %.3f"%(x,max(a),Ym,max(b)))','(9): needed C <= %.3f   control %.1f"%(x,max(a),Ym,max(b),ctl)); last=ctl')
r('print("bounded constants" if not bad else "UNBOUNDED")','print("bounded constants, control fails as it must" if not bad and last>50 else "PROBLEM")')
r("# Reported: the smallest constant C0 that makes the inequality true.","# Reported: the smallest constant C0 that makes the inequality true, also in the stricter form with y(x) in place of the supremum.")
open('src/lemma_test.py','w').write(s)
E
OMP_NUM_THREADS=1 timeout 100 python3 -I src/lemma_test.py 2>&1 | tail -15 | tee runs/lemma_test.txt; sed -n 161p proof.md; sed -n 263p proof.md
````

### TOOL RESULT  2026-12-27T20:29:36

````
x= 6  Lemma 3(ii): needed C0 <= 0.009 (max Y 0.15)   (9): needed C <= 0.626   control 0.2
x= 8  Lemma 3(ii): needed C0 <= 0.010 (max Y 0.11)   (9): needed C <= 0.659   control 0.4
x=10  Lemma 3(ii): needed C0 <= 0.012 (max Y 0.14)   (9): needed C <= 0.713   control 1.0
x=12  Lemma 3(ii): needed C0 <= 0.004 (max Y 0.14)   (9): needed C <= 0.734   control 2.2
x=14  Lemma 3(ii): needed C0 <= 0.013 (max Y 0.16)   (9): needed C <= 0.736   control 5.0
x=17  Lemma 3(ii): needed C0 <= 0.020 (max Y 0.10)   (9): needed C <= 0.743   control 16.2
x=20  Lemma 3(ii): needed C0 <= 0.002 (max Y 0.16)   (9): needed C <= 0.745   control 35.5
PROBLEM
with $C'=C'(p)$. (The terms with $h/w$, $h/w^2$ and the two exponentials applied to $h=1$ give the last $C'$ in the first bound.) For $z_1,z_2$ in a disc about $1$ of radius $\epsilon\le\frac12$, $|z_1^{1/p}-z_2^{1/p}|\le\frac1p(1+C'\epsilon)|z_1-z_2|$. Take $A=2C'/(p-1)$. Then $\frac1p(A+C')<A$, so for large $K$ the map $\mathcal T$ sends $B_A$ to itself and is a contraction with a factor below $\theta=\frac12(1+\frac1p)<1$. The fixed point is unique, and real on the real axis since $\overline{h(\bar w)}$ is also a fixed point. By uniqueness on the smaller half plane the solutions for different $K$ agree. $\square$
$q=\sup_{\lambda\ge g_1}(1+\lambda)^2e^{-(p-1)\lambda\sigma}$. $\Psi$ is increasing. If $\Psi(\beta)\le\beta<1$ for some $\beta>0$, then $B_L\le\beta$ for all $L$ by induction, because $B_L=0$ for $L<g_1$. In this case both series converge absolutely and uniformly on $\operatorname{Re}w\ge\sigma$, with $\sum_{\lambda>0}|b_\lambda|e^{-\lambda\sigma}\le\beta$ and $\sum_{\lambda>0}|a_\lambda|e^{-\lambda\sigma}\le1-(1-\beta)^{1/p}$. Then $g$ and $G$ solve (12) for $\operatorname{Re}w\ge\sigma$, $G=g^p$ and $|g-1|\le Ce^{-g_1\operatorname{Re}w}$. By the uniqueness in Lemma 8 (with a large enough $K$ and $A$) and the identity theorem, they are the functions of Lemma 8.
````

### TOOL CALL Bash  2026-12-27T20:30:09

````
command:
cd /WORK/PC-9010723/out; cat > /tmp/fix_9010723.py <<'E'
import json
def edit(fn,pairs):
    s=open(fn).read()
    for a,b in pairs:
        assert s.count(a)==1,(fn,s.count(a),a[:80]); s=s.replace(a,b)
    open(fn,'w').write(s)
edit('src/lemma_test.py',[
("rng=random.Random(5); bad=False","rng=random.Random(5); bad=False; ctls=[]"),
("; last=ctl","; ctls.append(ctl)"),
('print("bounded constants, control fails as it must" if not bad and last>50 else "PROBLEM")',
 '''# the wrong factor gives an error of order Y against Y(Y+p^-x), so the control should grow roughly like p^x while Y is small
print("growth of the control from x=6 to x=20: %.0f (p^14 = %.0f)"%(ctls[-1]/ctls[0],p**14))
print("bounded constants, control grows as it must" if not bad and ctls[-1]>30*ctls[0] else "PROBLEM")'''),
])
edit('proof.md',[
# point 2
("**Lemma 5.** There are $K_0,A$ such that for each $K\\ge K_0$ there is exactly one analytic $h$ on",
 "**Lemma 5.** There is $A_0=A_0(p)$, and for each $A\\ge A_0$ a number $K_0(A)$, such that for each $K\\ge K_0(A)$ there is exactly one analytic $h$ on"),
("Take $A=2C'/(p-1)$. Then $\\frac1p(A+C')<A$, so for large $K$",
 "Let $A_0=2C'/(p-1)$ and $A\\ge A_0$. Then $\\frac1p(A+C')<A$, so for $K$ large, depending on $A$,"),
("By uniqueness on the smaller half plane the solutions for different $K$ agree. $\\square$",
 "The solutions for different $A$ and $K$ agree on the smaller half plane, because the solution for the smaller $A$ also lies in the larger ball and is unique there. From now on $A\\ge A_0$ and $K\\ge K_0(A)$ are fixed, and they may be increased later without changing $h$. $\\square$"),
("On $\\{\\operatorname{Re}w>K\\}$ the solution of (12) with $G=g^p$ and this bound is unique if $K$ is large.",
 "Moreover, for every $A'\\ge A_0$ there is $K'$ such that for $K\\ge K'$ the solution of (12) on $\\{\\operatorname{Re}w>K\\}$ with $G=g^p$ and $|g-1|\\le A'e^{-g_1\\operatorname{Re}w}$ is unique."),
("|\\hat g_j-1|\\le Ae^{-g_1\\operatorname{Re}w}$ and, with $G_j=g_j^p$,","|\\hat g_j-1|\\le A'e^{-g_1\\operatorname{Re}w}$ and, with $G_j=g_j^p$,"),
("with $\\theta<1$ for large $K$. So the sequences agree.","with $\\theta<1$ if $K$ is large, depending on $A'$. So the sequences agree."),
("so it is constant in $j$.","so it is constant in $j$. A constant sequence is a solution of (12)."),
("$G=g^p$ and $|g-1|\\le Ce^{-g_1\\operatorname{Re}w}$. By the uniqueness in Lemma 8 (with a large enough $K$ and $A$) and the identity theorem, they are the functions of Lemma 8.",
 "$G=g^p$, and since every $\\lambda>0$ in $\\mathcal E$ is at least $g_1$,\n$$|g(w)-1|\\le C_\\sigma e^{-g_1\\operatorname{Re}w},\\qquad C_\\sigma=e^{g_1\\sigma}\\big(1-(1-\\beta)^{1/p}\\big)\\qquad(\\operatorname{Re}w\\ge\\sigma).$$\nThe constant $C_\\sigma$ can be larger than the $A$ of Lemma 5. So we use the uniqueness part of Lemma 8 with $A'=\\max(A,C_\\sigma)$ and a correspondingly larger $K\\ge\\sigma$. Both the function of Lemma 8 and the series satisfy the bound with $A'$ on this smaller half plane, so they agree there. By the identity theorem they agree on $\\operatorname{Re}w\\ge\\sigma$. Hence the functions of Lemma 8 are given by the two series for $\\operatorname{Re}w\\ge\\sigma$."),
("finds $\\Psi(0.7)\\le0.6619$.","finds $\\Psi(0.7)\\le0.6619$ and $C_{\\sigma_0}\\le31.7$. The size of $C_{\\sigma_0}$ plays no role, only that it is finite."),
# point 3
("The two facts give, for $1\\le j\\le k$,","The two facts give, for $0\\le j\\le k$,"),
("\\qquad c_q=\\sum_{m\\ge1}\\Big|\\binom qm\\Big|12^{-m}6^{m-1}<\\infty.$$\nFor $j=0$ this holds with $c_q$ replaced by $1$.",
 "\\qquad c_q=\\max\\Big(1,\\sum_{m\\ge1}\\Big|\\binom qm\\Big|12^{-m}6^{m-1}\\Big)<\\infty.$$\nThe value $1$ is needed for $j=0$ only."),
# point 5
("On $|w-w_0|=0.05$ this gives","The first number is almost entirely the bound for the omitted terms $\\lambda>L$. In floating point $|G(w_0)|$ is about $4\\cdot10^{-12}$, $|G'(w_0)|$ about $0.628$ and $|G''|$ at most about $0.3$ on the disc, so the certified bounds are generous. On $|w-w_0|=0.05$ they give"),
# points 1, 7
("The computer part of Theorem 1 is only Lemma 9 with the number $\\Psi(0.7)$.","The computer part of Theorem 1 is only Lemma 9 with the number $\\Psi(0.7)$. Sections 3 to 6 are a long hand proof that no program verifies. Inequality (ii) of Lemma 3 and inequality (9) of Lemma 6 were tested in floating point on random oscillating tails (`src/lemma_test.py`), which is evidence and not a proof."),
])
edit('verify.py',[
("okm = val <= Fr(6619, 10**4) <= BETA and mono","csig = exp_up(G1 * SIGMA0) * A0                      # C_sigma of Section 9\n    okm = val <= Fr(6619, 10**4) <= BETA and mono and csig <= Fr(317, 10)"),
("At sigma=4 the test fails as it must\")","C_sigma0 <= {dec(csig,1,True)}. At sigma=4 the test fails as it must\")"),
("|G''|<={dec(d2,3,True)} on |w-w0|<=0.05\")","|G''|<={dec(d2,3,True)} on |w-w0|<=0.05 (the first is mostly the tail bound)\")"),
("""main theorem at p = 3/2: computer part complete (claims 2 to 4). "
         "The deduction is the written proof in proof.md")""",
 """COMPUTER PART ONLY of the main theorem at p = 3/2 (claims 2 to 4 hold). "
         "The theorem itself is not verified by this program. It rests on the written proof in proof.md")"""),
('line("ALL PASS" if allok','line("ALL PASS (computer parts)" if allok'),
])
edit('README.md',[
("Proof in `proof.md`, with claim 4 as its only computed ingredient.","Written proof in `proof.md`, with claim 4 as its only computed ingredient. The program does not verify the theorem itself. Its line for claim 1 only says that the computer part is complete."),
("$|G''|\\le3.993$ on the disc.","$|G''|\\le3.993$ on the disc. The first bound is mostly the bound for omitted terms. The floating point value of $|G(w_0)|$ is about $4\\cdot10^{-12}$."),
("has a peak-to-trough size of about 1.39e-10. This agrees with","has a peak-to-trough size of 1.382e-10, 1.385e-10 and 1.388e-10 at three resolutions (24, 18 and 30 nodes per unit), so about 1.4e-10. This is exploratory only. It agrees with"),
("- `src/finite_T.py` finds","- `src/lemma_test.py` tests inequality (ii) of Lemma 3 and inequality (9) of Lemma 6 on random oscillating tails for $6\\le x\\le20$. The constants needed stay bounded, and a wrong recursion factor makes the needed constant grow.\n- `src/finite_T.py` finds"),
("Nothing for the question as stated.","Nothing for the question as stated, given the written proof. Sections 3 to 6 of it are a long hand argument that is not machine checked, so a second human reading of Lemma 3 (ii) and Lemma 6 is welcome."),
("## What stays open","The full text of English and Pego (2005) on double-exponential decay could not be opened, only its abstract. The proof does not use it.\n\n## Where it belongs\n\nThe question is the pending proposal issue #10723 of Physics Commons, which has no problem number yet.\n\n## What stays open"),
])
r=json.load(open('summary.json'))
r["checker_note"]="verify.py certifies the zero with exact rational coefficients and ball arithmetic, and checks the tail equation, the phases, the exponent rule on exact examples and the constants for p>=5/2, with negative controls. It does not verify the theorem itself: the analytic deduction is the written proof in proof.md."
r["notes"][5]="Floating point cross-check, exploratory only: a computed pulse agrees with the universal tail and leaves a modulation of 1.382e-10 to 1.388e-10 at three resolutions, as the proposers saw (about 1.4e-10)."
r["notes"]+=["Sections 3 to 6 of the proof are a long hand argument without a machine check. Lemma 3 (ii) and inequality (9) of Lemma 6 were tested in floating point on random oscillating tails. A second human reading of these two steps is welcome.",
"The full text of English and Pego (2005) could not be opened. Only the abstract was read, and the proof does not use it.",
"The question is the pending proposal issue #10723, which has no problem number yet. The result belongs to that issue."]
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
E
python3 -I /tmp/fix_9010723.py && rm /tmp/fix_9010723.py
(OMP_NUM_THREADS=1 python3 -I src/lemma_test.py > runs/lemma_test.txt 2>&1; tail -3 runs/lemma_test.txt) & (python3 -I verify.py > check_output.txt; echo exit $?; cut -c1-260 check_output.txt) & wait; date -u
````

### TOOL CALL Bash  2026-12-27T20:30:10

````
command:
cd /WORK/PC-9010723; mkdir -p dl/ep2; for u in "https://www.ams.org/journals/proc/2005-133-06/S0002-9939-05-07851-2/S0002-9939-05-07851-2.pdf" "https://www.math.cmu.edu/~bobpego/papers.html"; do i=$((i+1)); curl -sL -m 25 -A 'Mozilla/5.0 (compatible; generic-research-client)' -o dl/ep2/$i -w "%{http_code} %{content_type} %{size_download}\n" "$u"; done; file dl/ep2/*
````

### TOOL RESULT  2026-12-27T20:30:12

````
x=20  Lemma 3(ii): needed C0 <= 0.002 (max Y 0.16)   (9): needed C <= 0.745   control 35.5
growth of the control from x=6 to x=20: 178 (p^14 = 292)
bounded constants, control grows as it must
[1]-  Done                    ( OMP_NUM_THREADS=1 python3 -I src/lemma_test.py > runs/lemma_test.txt 2>&1; tail -3 runs/lemma_test.txt )
exit 0
self-test of the ball exponential (with mpmath at 50 digits): ok
CLAIM 2: PASS  algebra of the rigid tail equation (7) and of the phases in Section 8 (exact). The analytic part, Sections 2 to 6, is a written proof
CLAIM 3: PASS  exponent rule of Lemma 7 on 58 exact Puiseux chains (232 steps), and a zero of order 3 stays harmless (control). The lemma itself is a written proof
  majorant at sigma0=5.4: right side of (14) <= 0.6619 <= 0.7. Partial sums 0.5399 and 0.3685 over 822 exponents. C_sigma0 <= 31.7. At sigma=4 the test fails as it must
  at w0=4.0795753826+3.8224233671i: |G|<=0.00063, |G'|>=0.6095, |G''|<=3.993 on |w-w0|<=0.05 (the first is mostly the tail bound)
CLAIM 4: PASS  the limit function G has exactly one zero in |w-w0|<0.05 and it is simple (certified). The shifted centre w0+0.2 is refused (control)
CLAIM 5: PASS  constants of Section 10 for p >= 5/2 (exact): remainder <= 0.2731 < 1/2. The reduction to these constants is a written proof
CLAIM 1: PASS  COMPUTER PART ONLY of the main theorem at p = 3/2 (claims 2 to 4 hold). The theorem itself is not verified by this program. It rests on the written proof in proof.md
ALL PASS (computer parts)
[2]+  Done                    ( python3 -I verify.py > check_output.txt; echo exit $?; cut -c1-260 check_output.txt )
Sun Dec 27 20:30:12 UTC 2026
````

### TOOL RESULT  2026-12-27T20:30:37

````
403 text/html; charset=UTF-8 28658
000  0
dl/ep2/1: HTML document, ASCII text, with very long lines (14619)
````

### TOOL CALL Bash  2026-12-27T20:30:47

````
command:
cd /WORK/PC-9010723/out; rm -rf __pycache__; N=$(date -u '+%Y-%m-%d %H:%M'); cat >> log.md <<E
- $N UTC Revision after the report. No fatal problem was reported. Changes:
  - Lemma 3 (ii) and inequality (9) of Lemma 6 were followed again by hand, no error found, and tested in floating point (src/lemma_test.py). The first version of the test for Lemma 3 (ii) was too weak, because the supremum on the right made it nearly automatic. It was replaced by a stricter comparison at the same point. The first pass threshold for the control was an arbitrary number and was missed (35 against 50). It was replaced by the growth of the control, which was 178 with 292 expected in the ideal case.
  - Lemma 5, Lemma 8 and Section 9 now state how the constant A and the half plane are enlarged before uniqueness is used. The constant of the series is at most 31.7 and is checked by the program.
  - The constant in Lemma 2 now includes the maximum with 1.
  - The line for claim 1 now says that only the computer part is checked. README and summary.json say the same.
  - The bound for G at the centre is explained as a tail bound. The modulation is given at three resolutions and called exploratory.
  - English and Pego: a new attempt to open the full text failed (403). Abstract only, as stated.
  - README and summary.json name proposal issue #10723 as the place of the question.
- $N UTC Checker rerun, all claims pass. Public issue search repeated at 20:29 UTC, no answer posted.
E
sed -i 's/^- https:\/\/doi.org\/10.1090\/S0002-9939-05-07851-2 abstract only, the full text was not reachable\./- https:\/\/doi.org\/10.1090\/S0002-9939-05-07851-2 abstract only, the full text was not reachable (two attempts, access refused)./' sources.md
grep -c "two attempts" sources.md; grep -c ";" *.md summary.json; grep -rniE "notes_plan\.md|brief|notes_literature\.md|list_issues\.py|notes_review\.md|[setup file]" . | head -3
python3 -I verify.py | diff - check_output.txt && echo same; python3 -I -c "import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],len(d['notes']))"
echo "2026-12-27 revision: all 8 review points handled, see out/log.md" >> ../notes.md; ls
````

### TOOL RESULT  2026-12-27T20:30:50

````
1
README.md:0
log.md:0
proof.md:0
sources.md:0
summary.json:0
same
[setup value] full solution 9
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

## ASSISTANT  2026-12-27T20:30:56

All eight review points are handled, and the checker passes again with exit code 0. The verdict is still [setup value], full solution.

1. **Hand proof (Sections 3 to 6):** I went through Lemma 3 (ii) and inequality (9) of Lemma 6 again and found no error. I also added a floating-point stress test, `src/lemma_test.py`. The constants both need stay bounded, and a deliberately wrong recursion needs a growing one. This is evidence, not proof, and the deliverables say a second human reading is still welcome.
2. **Uniqueness constants:** Lemma 5, Lemma 8 and Section 9 now state how the constant and the half plane are enlarged before uniqueness is used. The program checks the series constant (at most 31.7).
3. **Lemma 2:** the constant now includes the maximum with 1.
4. **Modulation:** given as 1.382e-10 to 1.388e-10 at three resolutions and labelled exploratory.
5. **Bound on `G(w0)`:** now explained as mostly a tail bound. The floating-point value is about 4e-12.
6. **English and Pego:** a second attempt to open the full text was refused, so only the abstract was read. The proof does not use it.
7. **Claim 1 line:** it now says "COMPUTER PART ONLY" and that the program does not verify the theorem itself. An automatic counter may still read it as a pass.
8. **Where it belongs:** the README and `summary.json` now name proposal issue #10723.

My first version of the Lemma 3 test was too weak, and I set its control threshold arbitrarily. I replaced both after seeing the first results, and `log.md` records this.

Done.
