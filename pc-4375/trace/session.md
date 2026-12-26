# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-4375. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-25T23:04:43 to 2026-12-26T00:10:55.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-25T23:04:43

[Instruction text removed. It starts the work on PC-4375 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-25T23:04:45

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null; wc *.md; python3 -I /TOOLS/list_issues.py PC-4375 | head -40; cat notes_plan.md | head -150
````

### TOOL RESULT  2026-12-25T23:04:46

````
Fri Dec 25 23:04:46 UTC 2026
.:
total 108
drwxrwxr-x   7 user user  4096 Dec 25 23:04 .
drwxrwxr-x 602 user user 28672 Dec 25 23:04 ..
-rw-rw-r--   1 user user  5789 Dec 25 19:55 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 25 23:01 dl
drwxrwxr-x   2 user user  4096 Dec 25 19:31 input
drwxrwxr-x   2 user user  4096 Dec 25 19:55 out
-rw-rw-r--   1 user user  5836 Dec 25 19:55 notes_plan.md
-rw-rw-r--   1 user user  7256 Dec 25 23:04 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 25 23:03 runs
drwxrwxr-x   2 user user  4096 Dec 25 23:03 scripts

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 25 19:31 .
drwxrwxr-x 7 user user 4096 Dec 25 23:04 ..
-rw-rw-r-- 1 user user    2 Dec 25 19:31 accepted_results.json
-rw-rw-r-- 1 user user 2419 Dec 25 19:31 problem.json
-rw-rw-r-- 1 user user  101 Dec 25 19:31 related_index.md
-rw-rw-r-- 1 user user    2 Dec 25 19:31 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 25 19:55 .
drwxrwxr-x 7 user user 4096 Dec 25 23:04 ..
-rw-rw-r-- 1 user user 1183 Dec 25 23:04 log.md
-rw-rw-r-- 1 user user 1125 Dec 25 23:04 sources.md
   62  1009  5789 notes_statement.md
   79  1022  5836 notes_plan.md
   93  1196  7256 notes_literature.md
  374  5243 31110 total
0 issue(s) name PC-4375
[setup line removed]

# Main target

Theorem (the conjecture is true). Set m_ρ = M = 1. Let V(n_max, M') be the supremum of b̃₂ over all spectra that obey the
positivity conditions and all su and st null constraints up to order n_max, with an exact spin-one pole at 1 and everything else at
mass at least M'. Let V(n_max) be the limit of V(n_max, M') as M' → ∞. Then V(n_max) decreases to √(2/3) as n_max → ∞.
At each fixed n_max every maximising sequence has b̃₁ − b̃₂ → 0, so b̃₁ tends to the same value. The sign flip of F gives the lower kink.

# What counts as settled

1. An upper bound with limit √(2/3), for the stated order of limits.
2. Feasible spectra with an exact gap M' that reach the limiting value for every fixed n_max.
3. The b̃₁ statement and the reflected kink.

# Routes

Route A (preferred, no open step was found, but the full proof is not yet written out)
1. Cauchy-Schwarz: b̃₂² ≤ 2[c + O(M'^-4) g₁,₀]/g₁,₀, where c = g²_ρππ/2 is the rho share of g₁,₀. Routine.
2. In the variable y = J(J+1)/m² the heavy states define a positive measure ν. As M' → ∞ the su constraints (1,q), q ≥ 2, and the
   st constraint of order 2 (q = 1) force ∫ y^q dν = 2c (q!)² for q = 1, ..., n_max − 2. The top moment q = n_max − 1 is only
   bounded above in the limit. Routine, by compactness.
3. g₁,₀ = c + ν(total). Let L_K be the least mass, in units of 2c, compatible with moments q = 1..K. Then c/g₁,₀ ≤ 1/(1+2L_K). Routine.
4. L_K → 1. The measure y dν has moments 2c((q+1)!)², which obey Carleman's condition for the Stieltjes problem, so it is unique.
   It is the measure with ν = 4c K₀(2√y) dy, up to an atom at y = 0 that only adds mass. Known theorem plus a compactness step.
5. Attainability. Put high-spin states at m_*² = X ≫ M'^(2(n_max−1)) with even and odd J balanced. The leftover violation of the
   constraints tends to 0 as X → ∞. Repair it with low-spin states at the gap. The repair has nonnegative weights and vanishing cost,
   because the heavy columns generate a full linear space as a cone. That holds since the su-pole amplitude, summed over masses above
   the gap, is a strictly positive null combination
[... 3505 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:04:47

````
command:
cd /WORK; head -c 9000 notes_statement.md; echo; echo ------; head -c 9000 notes_literature.md; cat [agent-state path redacted] 2>/dev/null | head -20
````

### TOOL RESULT  2026-12-25T23:04:47

````
# Brief: PC-4375, isolated-rho kink at √(2/3)

## Exact statement (from `input/problem.json`)
Planar chiral-limit QCD. Π(s) = Π(0) + a₁ s + ..., F(s) = b₀ + b₁ s + b₂ s² + ..., g₁,₀ is the coefficient of s+u in M(s,u).
Inputs: the spin-one positive-semidefinite spectral matrix, nonnegative weights for other spins, F = O(1/s), s↔u symmetry, and M/s → 0 for
both the fixed-u and the fixed-t dispersion relations. Spin-one pole at M = m_ρ, the rest of the spectrum at M' > M.
b̃_k = b_k M^(2(k−1))/√(a₁ g₁,₀), k = 1, 2. First M'/M → ∞ at fixed n_max, then n_max → ∞.
"Establish or refute that the upper extremal value of b̃₂ is √(2/3) and that the associated b̃₁ coordinate tends to the same value,
with the sign-reflected result for the lower kink of the symmetric bounds. An analytic convergence proof must justify both the
extremal bound and its attainability in the isolated-pole limit."
Success = a full proof of the bound, of attainability, and of the b̃₁ statement. Verification tag: expert.

## Bar
- 2606.19420, sec. 3.3 (cache lines 684-720): √(2/3) from a limiting amplitude, eqs (62)-(65). Kink position numerical, "we expect it".
- 2211.12488, sec. 3.1 (cache lines 563-698) and app. B (lines 1275-1339): argues for the pion-amplitude ratio ≤ 1/3 with moments
  2(n!)², n ≥ 1, and minimal μ₀ = 2. No form factor. Closest earlier result, so cite it prominently.

## Formulas (m_ρ = 1, x = m², Z = J(J+1), y = Z/x)
Weights: a state (x,J) has weight w ≥ 0, normalised so that g₁,₀ = Σ w. The rho has weight c = g²_ρππ/2.
- a₁ = Σ f²/m⁴, b₁ = Σ g f/m³, b₂ = Σ g f/m⁵ over spin-one states, with spin-one weight w = g²/(2m²).
- C(J,q) = Π_{i<q}(Z − i(i+1))/(q!)² is the x-expansion of P_J(1+2X) = Σ C(J,q) X^q.
- su sum rule: coefficient of s^a u^b (a ≥ 1) is m_ab = Σ w C(J,b)/x^(a+b−1). Null constraints: m_ab = m_ba for a,b ≥ 1, and m_0b := m_b0.
- st sum rule: for k ≥ 1 the s^k t^q coefficient of Σ m_ab s^a (−s−t)^b equals that of
  Σ w x² (−1)^J P_J(1+2t/x) [1/(x−s) + 1/(x+s+t)].
- Count: n−1 independent constraints at order n, 28 in total for n_max = 8 (2203.11950 near line 559, and checked here).

## Proof plan
1. Upper bound. b₂² ≤ a₁ · Σ g²/m⁶ = 2 a₁ Σ_{J=1} w/x². So b̃₂² ≤ 2(c + M'^-4 (g₁,₀ − c))/g₁,₀.
2. Constraint (1,q), q ≥ 2: Σ_heavy w C(J,q)/x^q = 2c + Σ_heavy w Z/x^q. The last term is ≤ M'^(−2(q−1)) Σ w y. The st constraint of
   order 2 gives Σ_heavy w y → 2c. Since C(J,q)/x^q → y^q/(q!)² with corrections of order M'^-2, the limit measure ν has
   ∫ y^q dν = 2c (q!)² for q = 1..n_max−2. Moments bounded above give tightness.
3. L_K = least mass (units 2c) with moments (q!)², q = 1..K. For even K = 2n it is Σ w_i/x_i over the n-node Gauss rule of the
   moments ((j+1)!)². Then b̃₂ ≤ √(2/(1+2L)).
4. L_K → 1: take weak limits as K → ∞. The limit has all moments, y dν is unique by Carleman (2008.12698, Theorem 7.1: Σ s_n^(−1/(2n))
   = ∞ implies determinate), so ν = 2c·2K₀(2√y)dy + A δ₀ with A ≥ 0. ∫ 2K₀(2√y) y^q dy = (q!)².
5. Attainability at fixed n_max and M'. (a) High-spin states at x = X, y from a discretised K₀ density or a near-optimal measure, weight
   split between spins j and j+1 so that (−1)^J terms cancel. The violation v(X) → 0. (b) Lemma: the cone generated by the null vectors of all
   states J ≥ 1, x ≥ M'² is a linear space. Proof: m⁴/((m²−s)(m²−u)) obeys every constraint and has positive weight in every spin at x = m².
   Average over m ≥ M', so 0 is a strictly positive combination. (c) The rho vector lies in that space, because a functional that kills all heavy
   spin-one vectors is a polynomial in 1/x that vanishes identically. (d) So v(X) is cancelled at cost ≤ C(M', n_max)|v(X)| → 0.
   Set f = 0 for heavy spin-one states. Then b̃₁ = b̃₂ = √(2c/g₁,₀) exactly.
6. b̃₁: if b̃₂ is near its maximum then the a₁ share of heavy states tends to 0, so the heavy part of b̃₁ is
   ≤ √(2 a₁^heavy/a₁) → 0. This holds for every n_max.
7. F → −F reflects both coordinates.
Optional extras: certified dual polynomials for each n_max, a
[... 8658 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:04:49

````
command:
cd /WORK; cat input/problem.json; cat setup_record.json | head -c 700; cat out/log.md out/sources.md; ls -la scripts runs dl dl/*; wc -l scripts/*; P="python3 -I /TOOLS/read_paper.py"; $P 2606.19420 --lines 195-330 | cut -c1-900
````

### TOOL RESULT  2026-12-25T23:04:49

````
{
 "id": "PC-004375",
 "no": 4375,
 "title": "Analytic convergence of the isolated-rho pion form-factor bootstrap kink to sqrt(2/3)",
 "summary": "Does a numerically observed limit on how pions respond to electromagnetic probes approach a specific exact value when one particle dominates?",
 "statement": "Consider the mixed dispersive bootstrap in planar, chiral-limit QCD for the conserved vector-current two-point function Π(s), the pion vector form factor F(s), and the ordered four-pion amplitude M(s,u). Expand Π(s)=Π(0)+a₁s+⋯ and F(s)=b₀+b₁s+b₂s²+⋯, and let g₁,₀ be the coefficient of s+u in M. Use the spin-one positive-semidefinite spectral matrix for these observables, nonnegative scattering weights for the other spins, F(s)=O(s⁻¹), and s↔u symmetry of M with the better-than-spin-one Regge behavior needed for both the fixed-u and fixed-t dispersion relations. Put a spin-one pole at M=mρ and require the remaining spectrum to begin at M′>M. Let b̃_k=b_k M^{2(k−1)}/√(a₁g₁,₀) for k=1,2. First take M′/M→∞ at a fixed maximal Mandelstam order n_max of the crossing null constraints and then send n_max→∞. Establish or refute that the upper extremal value of b̃₂ is √(2/3) and that the associated b̃₁ coordinate tends to the same value, with the sign-reflected result for the lower kink of the symmetric bounds. An analytic convergence proof must justify both the extremal bound and its attainability in the isolated-pole limit.",
 "field": "high_energy",
 "sub": "qcd-and-hadrons",
 "also": [
  "mathematical_physics",
  "nuclear"
 ],
 "tags": [
  "S-matrix bootstrap",
  "large-N QCD",
  "pion vector form factor",
  "positivity bounds",
  "null constraints",
  "rho meson"
 ],
 "type": "conjecture",
 "status": "open",
 "recently_solved": false,
 "year": 2026,
 "evidence": "E1",
 "tier": "open_problem",
 "checked": "2026-12-01",
 "sources": [
  {
   "venue": "arXiv",
   "year": 2026,
   "url": "https://arxiv.org/abs/2606.19420",
   "role": "posed"
  }
 ],
 "verification": "expert",
 "difficulty": 1,
 "importance": 1,
 "entry_point": "Construct a dual functional from the lowest crossing constraints in the infinite-gap limit and compare its bound with the conjectured value.",
 "importance_why": "It would replace a numerical extrapolation with an exact result for how an isolated rho meson limits the pion form factor in the planar theory."
}{
 "problem": "PC-4375",
[setup record removed]

- 2026-12-25 19:45. Read the problem entry. No earlier issue names the problem.
- 2026-12-25 19:47. Read section 3.3 of arXiv:2606.19420 and section 3.1 and appendix B of arXiv:2211.12488.
- 2026-12-25 19:50. Reduced the question to a Stieltjes moment problem with moments (q!)^2. A first version left out the q = 1 moment and gave a weaker bound. Corrected.
- 2026-12-25 19:53. Linear programs in double precision agree with the limit for orders 3 and 4. From order 5 on they are unreliable at large gap (dead end).
- 2026-12-25 19:54. Explicit spectra in 120-digit arithmetic reach the predicted limit for orders 4, 5, 6. A first run had a scalar-weight bug, now fixed. Orders 7 and 8 are not verified, because some weights were slightly negative.
- 2026-12-25 19:55. Decision: attempt a full proof.
- 2026-12-25 23:04. Prior-work search done. The value and the moment method are public (arXiv:2211.12488, eqs (38)-(45) and appendix B). Its eq. (44) reproduces the finite-order values for 2, 4, 6 and 8 moment
[... 16292 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:04:50

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 2606.19420 | head -60 | cut -c1-300;  $P 2606.19420 --lines 560-722 | cut -c1-1200
````

### TOOL RESULT  2026-12-25T23:04:50

````
cache file: /PAPERS/2606.19420.txt (2685 lines)
# Bootstrapping Pion Form Factors at Large $N$

arXiv:2606.19420 (fetched 2026-12-25)

## Abstract

We initiate a bootstrap study of pion form factors in large $N$ QCD. We consider the mixed system of the vector-current two-point function, the pion vector form factor, and the pion scattering amplitude in the chiral limit. At large $N$ these observables are meromorphic, with spectral data constrain

Full text source: arxiv html

section headings:
   11: # Bootstrapping Pion Form Factors at Large $N$
   25: ###### Abstract
   38: ## 1 Introduction and summary
   58: ### A mixed system of local probes
   85: ### Summary of results
   98: ## 2 Setup
  108: ### 2.1 Definitions
  112: #### 2.1.1 Two-point function
  173: #### 2.1.2 Form factor
  225: #### 2.1.3 Scattering amplitude
  244: ### 2.2 Unitarity
  321: ### 2.3 Low-energy behavior
  399: ### 2.4 High-energy behavior
  403: #### 2.4.1 Two-point function
  466: #### 2.4.2 Form factor
  492: #### 2.4.3 Scattering amplitude
  509: ## 3 Rigorous EFT bounds
  513: ### 3.1 Sum rules from dispersion relations
  605: ### 3.2 Exclusion plot
  684: ### 3.3 Including the rho
  722: ### 3.4 Including the f 2
  739: ## 4 Phenomenological bounds
  743: ### 4.1 SVZ-like sum rules
  799: ### 4.2 Bound on the pion decay constant
  803: #### 4.2.1 Bound on b 0
  847: #### 4.2.2 Bound on the perturbative scale
  873: #### 4.2.3 Higher-loop effects
  921: ### 4.3 Bound on the pion charge radius
  967: ### 4.4 Asymptotic freedom in pion scattering
  984: ## 5 Conclusions and outlook
 1003: ###### Acknowledgements.
 1013: ## Appendix A Traditional SVZ approach
 1085: ## References
  560: (49)
  561: 
  562: The crucial feature of these averages is that they have a positive measure as a consequence of unitarity. Indeed $\rho_{J}^{(4\pi)}(m^{2})\geq 0$, and the kernel in ( 49 ) is $\tilde{\rho}_{1}(m^{2})$, which we showed is a positive semidefinite matrix in ( 22 ). This implies that $\langle\cdots\rangle_{J\neq 1}$ returns a positive number if its argument is positive, and $\langle\cdots\rangle_{J=1}$ does so if its argument is a positive-semidefinite matrix.
  563: 
  564: To assist the reader, we write explicitly some of the sum rules (in bracket notation) that will be relevant below:
  565: 
  566: $\displaystyle a_{1}=$
  567: $\displaystyle\,\left<\begin{pmatrix}\frac{1}{m^{2}}&0\\
  568: 0&0\end{pmatrix}\right>_{J=1}\,,\qquad$
  569: 
  570: $\displaystyle\hskip 6.0pta_{2}=\left<\begin{pmatrix}\frac{1}{m^{4}}&0\\
  571: 0&0\end{pmatrix}\right>_{J=1}\,,$
  572: 
  573: (50)
  574: 
  575: $\displaystyle b_{0}=$
  576: $\displaystyle\,\left<\begin{pmatrix}0&\frac{1}{\sqrt{2}}\\
  577: \frac{1}{\sqrt{2}}&0\end{pmatrix}\right>_{J=1}\,,\qquad$
  578: 
  579: $\displaystyle g_{1,0}=\left<\begin{pmatrix}0&0\\
  580: 0&\frac{1}{m^{2}}\end{pmatrix}\right>_{J=1}+\left<\frac{1}{m^{2}}\right>_{J\neq 1}\,,$
  581: 
  582: $\displaystyle b_{1}=$
  583: $\displaystyle\,\left<\begin{pmatrix}0&\frac{1}{\sqrt{2}\,m^{2}}\\
  584: \frac{1}{\sqrt{2}\,m^{2}}&0\end{pmatrix}\right>_{J=1}\,,\qquad$
  585: 
  586: $\displaystyle g_{2,0}=\left<\begin{pmatrix}0&0\\
  587: 0&\frac{1}{m^{4}}\end{pmatrix}\right>_{J=1}+\left<\frac{1}{m^{4}}\right>_{J\neq 1}\,,$
  588: 
  589: $\displaystyle b_{2}=$
  590: $\displaystyle\,\left<\begin{pmatrix}0&\frac{1}{\sqrt{2}\,m^{4}}\\
  591: \frac{1}{\sqrt{2}\,m^{4}}&0\end{pmatrix}\right>_{J=1}\,,\qquad$
  592: 
  593: $\displaystyle g_{2,1}=\left<\begin{pmatrix}0&0\\
  594: 0&\frac{1}{m^{4}}\end{pmatrix}\right>_{J=1}+\left<\frac{J(J+1)}{2m^{4}}\right>_{J\neq 1}\,.$
  595: 
  596: Since null constraints are only present in the four-point amplitude, they all take the form
  597: 
  598: $\left<\begin{pmatrix}0&0\\
  599: 0&\mathcal{N}_{i}(m^{2},1)\end{pmatrix}\right>_{J=1}+\left<\mathcal{N}_{i}(m^{2},J)\right>_{J\neq 1}=0\,,$
  600: 
  601: (51)
  602: 
  603: with $\mathcal{N}_{i}(m^{2},J)$ a placeholder for the null con
[... 11458 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:04:53

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 2606.19420 --lines 329-398 | cut -c1-900;  $P 2606.19420 --lines 466-562 | cut -c1-1300
````

### TOOL RESULT  2026-12-25T23:04:53

````
329: In our conventions, both $\Pi(s)$ and $F(s)$ are dimensionless, so the effective field theory coefficients $a_{k}$, $b_{k}$ carry mass dimension $-2k$. Similarly, the low-energy scattering amplitude $M_{\text{low}}(s,u)$ is a symmetric polynomial in $s$ and $u$, with an expansion Albert and Rastelli (2022)
  330: 
  331: $M_{\text{low}}(s,u)=g_{1,0}(s+u)+g_{2,0}(s^{2}+u^{2})+2g_{2,1}su+\dots\,,$
  332: 
  333: (24)
  334: 
  335: around $s,u\sim 0$. The coefficients $g_{k,l}$ have mass dimension $-2k$.
  336: 
  337: The coefficients in ( 24 ) correspond to effective four-point contact interactions generated by integrating out the massive mesons in the spectrum. Such interactions furnish the EFT of massless pions, and are compactly collected in the celebrated chiral Lagrangian Gasser and Leutwyler (1984) ; Gasser and Leutwyler (1985) ; Kaiser and Leutwyler (2000) . Similarly, the coefficients in ( 23 ) capture the two-point function and form factor of $J_{V}$ in the low-energy EFT. It is meaningful to talk about these because conserved currents are protected under RG flows. They are obtained by coupling the effective Lagrangian to the corresponding background gauge fields. The chiral Lagrangian with background gauge fields $A_{\mu}^{L}$ and $A_{\mu}^{R}$ associated to the full chiral symmetry $U(N_{f})_{L}\times U(N_{f})_{R}$ was reviewed e.g. in Donoghue et al. (2014) ; Albert and Rastelli (2
  338: 
  339: $A_{\mu}^{L}=A_{\mu}^{R}=eA_{\mu}^{a}T^{a}\,.$
  340: 
  341: (25)
  342: 
  343: With this choice, the chiral Lagrangian becomes
  344: 
  345: $\displaystyle S_{\mathrm{Ch}}[A]=\int d^{4}x[$
  346: $\displaystyle-\frac{f_{\pi}^{2}}{4}\text{Tr}\left(D_{\mu}UD^{\mu}U^{\dagger}\right)+\kappa_{1}\text{Tr}\left(D_{\mu}UD^{\mu}U^{\dagger}D_{\nu}UD^{\nu}U^{\dagger}\right)$
  347: 
  348: (26)
  349: 
  350: $\displaystyle+\kappa_{2}\text{Tr}\left(D_{\mu}UD_{\nu}U^{\dagger}D^{\mu}UD^{\nu}U^{\dagger}\right)$
  351: 
  352: $\displaystyle+i\kappa_{3}\text{Tr}\left(F_{\mu\nu}\left[D^{\mu}U,D^{\nu}U^{\dagger}\right]\right)$
  353: 
  354: $\displaystyle\left.+\kappa_{4}\text{Tr}\left(F_{\mu\nu}UF^{\mu\nu}U^{\dagger}\right)+\kappa_{5}^{\prime}\text{Tr}\left(F_{\mu\nu}F^{\mu\nu}\right)+\cdots\right],$
  355: 
  356: where we introduced the covariant derivative
  357: 
  358: $D_{\mu}U\equiv\partial_{\mu}U+ieA_{\mu}^{a}[T^{a},U]\;,$
  359: 
  360: (27)
  361: 
  362: and the field strength
  363: 
  364: $F^{a}_{\mu\nu}\equiv e\left(\partial_{\mu}A^{a}_{\nu}-\partial_{\nu}A^{a}_{\mu}\right)-e^{2}f^{abc}A_{\mu}^{b}A_{\nu}^{c}\quad,\quad F_{\mu\nu}=F_{\mu\nu}^{a}T^{a}\;.$
  365: 
  366: (28)
  367: 
  368: The field $U(x)=\exp{\left(\frac{2i}{f_{\pi}}T^{a}\pi^{a}(x)\right)}$ is the unitary matrix which encodes the pion fields $\pi^{a}$ as the Goldstone bosons of the spontaneous symmetry breaking $U(N_{f})_{L}\times U(N_{f})_{R}\to U(N_{f})_{V}$. At large $N$, only single trace operators are present in the action, and –as in any EFT– terms are organized in a derivative expansion, with the interactions in each higher-order term suppressed by further powers of the momenta.
  369: 
  370: The decay constant $f_{\pi}$ and the couplings $\kappa_{1},\kappa_{2},\dots$ in the chiral Lagrangian are unknown Wilson coefficients describing the IR tail of an RG flow. They capture (in an indirect way) UV information of the underlying theory, and we will derive bounds for them using $S$-matrix bootstrap methods.
  371: When expanded in pion fields, one can match these coefficients with the analytic expansions in ( 23 ) and ( 24 ). The first terms in the amplitude were matched in Albert and Rastelli (2022) ; Albert and Rastelli (2024) ;
  372: 
  373: $g_{1,0}=\frac{1}{2f_{\pi}^{2}},\quad g_{2,0}=\frac{2\kappa_{1}+4\kappa_{2}}{2f_{\pi}^{4}},\quad g_{2,1}=\frac{4\kappa_{2}}{f_{\pi}^{4}}\;.$
  374: 
  375: (29)
  376: 
  377: For the form factor, we need to look for terms with two pions and a gauge field in the chiral Lagrangian. Expanding in pion fie
[... 12412 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:04:54

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 2203.11950 --lines 470-700 | cut -c1-1100
````

### TOOL RESULT  2026-12-25T23:04:54

````
470: $\displaystyle k=2\,:$
  471: $\displaystyle\quad g_{2,0}+g_{3,1}u+2g_{4,2}u^{2}+\dots$
  472: 
  473: $\displaystyle=\Big\langle\frac{\mathcal{P}_{J}(1)}{m^{4}}+2\frac{\mathcal{P}_{J}^{(1)}(1)}{m^{6}}u+2\frac{\mathcal{P}_{J}^{(2)}(1)}{m^{8}}u^{2}+\cdots\Big\rangle$
  474: 
  475: (30b)
  476: 
  477: $\displaystyle k=3\,:$
  478: $\displaystyle\quad g_{3,0}+g_{4,1}u+g_{5,2}u^{2}+\dots$
  479: 
  480: $\displaystyle=\Big\langle\frac{\mathcal{P}_{J}(1)}{m^{6}}+2\frac{\mathcal{P}_{J}^{(1)}(1)}{m^{8}}u+2\frac{\mathcal{P}_{J}^{(2)}(1)}{m^{10}}u^{2}+\cdots\Big\rangle\,.$
  481: 
  482: (30c)
  483: 
  484: Note that changing the number of subtractions $k$ allows us to pick different powers of $s$ in the expansion of $M_{\text{low}}(s,u)$. The general expression for the $k$-subtracted SU sum rule is
  485: 
  486: $\sum_{\ell=0}^{k}g_{k+\ell,\ell}\,u^{\ell}+\sum_{n=2k}^{\infty}g_{n,k}\,u^{n-k}=\sum_{i=0}^{\infty}\frac{2^{i}}{i!}\Big\langle\frac{\mathcal{P}_{J}^{(i)}(1)}{m^{2(k+i)}}\Big\rangle\,u^{i}\,,\quad k=1,2,\dots\,,$
  487: 
  488: (31)
  489: 
  490: where we have used the linearity of the high-energy average ( 28 ).
  491: 
  492: The couplings $g_{k,0}$ and $g_{2k,k}$ appear only in the $k$-subtracted sum rule. By matching the coefficients of the Taylor expansion in $u$, we find
  493: 
  494: $g_{k,0}=\Big\langle\frac{1}{m^{2k}}\Big\rangle\,,\qquad g_{2k,k}=\frac{2^{k-1}}{k!}\Big\langle\frac{\mathcal{P}_{J}^{(k)}(1)}{m^{4k}}\Big\rangle\,,\quad k=1,2,\dots\,.$
  495: 
  496: (32a)
  497: 
  498: Meanwhile, all the other couplings $g_{n,\ell}$ (with $\ell\neq 0$ and $n\neq 2\ell$) appear precisely in two sum rules (namely the ones with $k=\ell$ and $k=n-\ell$) giving rise to two distinct expressions in terms of high-energy averages,
  499: 
  500: $g_{n,\ell}=\frac{2^{n-\ell}}{(n-\ell)!}\Big\langle\frac{\mathcal{P}_{J}^{(n-\ell)}(1)}{m^{2n}}\Big\rangle=\frac{2^{\ell}}{\ell!}\Big\langle\frac{\mathcal{P}_{J}^{(\ell)}(1)}{m^{2n}}\Big\rangle\,,\qquad\begin{aligned} n&=3,4,\dots\,\\
  501: \ell&=1,\dots,\left[\tfrac{n-1}{2}\right]\,.\end{aligned}$
  502: 
  503: (32b)
  504: 
  505: Imposing equality of the two expressions gives rise to an infinite set of null constraints
  506: 
  507: ${\cal X}_{n,\ell}(m^{2},J)\equiv\frac{2^{n-\ell}}{(n-\ell)!}\frac{\mathcal{P}_{J}^{(n-\ell)}(1)}{m^{2n}}-\frac{2^{\ell}}{\ell!}\frac{\mathcal{P}_{J}^{(\ell)}(1)}{m^{2n}}\,,\qquad\begin{aligned} n&=3,4,\dots\,\\
  508: \ell&=1,\dots,\left[\tfrac{n-1}{2}\right]\,,\end{aligned}$
  509: 
  510: (33)
  511: 
  512: whose high-energy average must vanish,
  513: 
  514: $\Big\langle{\cal X}_{n,\ell}(m^{2},J)\Big\rangle=0\,.$
  515: 
  516: (34)
  517: 
  518: This imposes highly nontrivial constraints on the heavy data; not anything goes for a unitary UV-complete theory.
  519: 
  520: ### 3.4 ST sum rules
  521: 
  522: Following the same procedure for the ST sum rules, we reach the general expression for the $k$-subtracted sum rule,
  523: 
  524: $\displaystyle\sum_{n=k}^{\infty}$
  525: $\displaystyle\sum_{\ell=0}^{[n/2]}g_{n,\ell}\left((-1)^{\ell}\frac{\left(k-(n-\ell)+1\right)_{n-k}}{(n-k)!}+(-1)^{n-\ell}\frac{\left(k-\ell+1\right)_{n-k}}{(n-k)!}\right)u^{n-k}\qquad k=1,2,\dots$
  526: 
  527: $\displaystyle=\sum_{i=0}^{\infty}\left(\frac{2^{i}}{i!}\Big\langle\frac{(-1)^{J}\mathcal{P}_{J}^{(i)}(1)}{m^{2(k+i)}}\Big\rangle\,u^{i}+\sum_{j=0}^{\infty}(-1)^{k+j}\frac{(j+1)_{k}}{k!}\frac{2^{i}}{i!}\Big\langle\frac{(-1)^{J}\mathcal{P}_{J}^{(i)}(1)}{m^{2(k+i+j)}}\Big\rangle u^{i+j}\right)\,,$
  528: 
  529: (35)
  530: 
  531: where $(x)_{n}\equiv\Gamma(x+n)/\Gamma(n)$ is the Pochhammer symbol. Equating the coefficients of $u^{n-k}$ for fixed $n\geq k$,
  532: 
  533: $\displaystyle\sum_{\ell=0}^{[n/2]}$
  534: $\displaystyle g_{n,\ell}\left((-1)^{\ell}\frac{\left(k-(n-\ell)+1\right)_{n-k}}{(n-k)!}+(-1)^{n-\ell}\frac{\left(k-\ell+1\right)_{n-k}}{(n-k)!}\right)\quad\qquad k=1,2,\dots,n$
  535: 
  536: $\displaystyle=\frac{2^{n-k}}{(n-k)!}\Big\langle\f
[... 11879 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:04:55

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 2211.12488 --lines 563-700 | cut -c1-1000;$P 2211.12488 --lines 1275-1340 | cut -c1-1000
````

### TOOL RESULT  2026-12-25T23:04:55

````
563: ##### Spin-1 theories, the ${\tilde{g}_{2,1}}/{\tilde{g}_{2,0}}<4$ boundary and its kink.
  564: 
  565: The largest value of $\tilde{g}_{2,1}/\tilde{g}_{2,0}$ can be determined
  566: from Eq. ( 13 ) and Eq. ( 15 ), which gives
  567: 
  568: $\frac{\tilde{g}_{2,1}}{\tilde{g}_{2,0}}=\frac{4\left\langle\frac{1}{m^{4}}\right\rangle_{J-\rm odd}}{\left\langle\frac{1}{m^{4}}\right\rangle_{J-\rm odd}+\left\langle\frac{1}{m^{4}}\right\rangle_{J-\rm even}}\,,$
  569: 
  570: (31)
  571: 
  572: where the subscript denotes average over even or odd $J$ only.
  573: This is saturated by ${\tilde{g}_{2,1}}/{\tilde{g}_{2,0}}=4$ and
  574: corresponds to theories with only $J$-odd states.
  575: The simplest theory of this type is that described in Sec. 2.3.2 consisting of a light spin-1 state only, whose amplitude with the improved high-energy behavior is given in Eq. ( 25 ) with $m_{\infty}/m_{\rho}\to\infty$. From Eq. ( 26 ) we have
  576: 
  577: $(\tilde{g}_{2,1},\tilde{g}_{2,0})_{\rm vector}=(4/3,1/3)\,,$
  578: 
  579: (32)
  580: 
  581: shown in Fig. 3 as a blue dot.
  582: Adding extra spin-1 states allows us to move down from Eq. ( 32 ) to the origin,
  583: along the blue line of Fig. 3 .
  584: This line must be part of the boundary of the allowed region
  585: for $({\tilde{g}_{2,1}},{\tilde{g}_{2,0}})$, since
  586: the ratio ${\tilde{g}_{2,1}}/{\tilde{g}_{2,0}}=4$ takes the largest possible value.
  587: 
  588: The important question to address now is whether the allowed region can extend along the blue line beyond
  589: Eq. ( 32 ) or not.
  590: The numerical analysis of [ 19 ] was able to show that
  591: as one increases the number of null constraints, the kink moves towards Eq. ( 32 ), but appeared to tend asymptotically to a larger value.
  592: Here we will show that the kink resides at Eq. ( 32 ), i.e. the extremal theory along the boundary contains
  593: only a spin-1 light state.
  594: 
  595: To show this, we will first argue that at the boundary,
  596: 
  597: $\tilde{g}_{2,0}=M^{2}\frac{\left\langle\frac{1}{m^{4}}\right\rangle}{\left\langle\frac{1}{m^{2}}\right\rangle}\quad\to\quad M^{2}\frac{\left\langle\frac{1}{m^{4}}\right\rangle_{J=1}}{\left\langle\frac{1}{m^{2}}\right\rangle_{J=1}}\,\frac{1}{1+\frac{\left\langle\frac{1}{m^{2}}\right\rangle_{J>1}}{\left\langle\frac{1}{m^{2}}\right\rangle_{J=1}}}\,.$
  598: 
  599: (33)
  600: 
  601: This can be proven as follows. Eq. ( 31 ) implies that at the boundary even-$J$ states must decouple from the average in $g_{2,0}$,
  602: 
  603: $\big\langle\frac{1}{m^{4}}\big\rangle_{J-\rm even}\to 0\,.$
  604: 
  605: (34)
  606: 
  607: Using the Cauchy-Schwarz inequality (where $\big\langle{\cal J}^{4}/m^{8}\big\rangle$ must be finite because it enters in the null constraint in the first expression of Eq. ( 19 )), we have
  608: 
  609: $\sqrt{\left\langle\frac{{\cal J}^{4}}{m^{8}}\right\rangle_{J-\rm even}\left\langle\frac{1}{m^{4}}\right\rangle_{J-\rm even}}\geq\left\langle\frac{{\cal J}^{2}}{m^{6}}\right\rangle_{J-\rm even}\to 0\,.$
  610: 
  611: (35)
  612: 
  613: This, together with the null constraint $\big\langle{\cal Y}_{3,1}\big\rangle=0$ Eq. ( 20 ), implies,
  614: 
  615: $\left\langle\frac{{\cal J}^{2}}{m^{6}}\right\rangle_{J-\rm even}=3\left\langle\frac{{\cal J}^{2}-2}{m^{6}}\right\rangle_{J-\rm odd}\geq 12\left\langle\frac{1}{m^{6}}\right\rangle_{J>1-\rm odd}\to 0\,,$
  616: 
  617: (36)
  618: 
  619: because ${\cal J}^{2}-2=0$ on $J=1$ and ${\cal J}^{2}-2\geq 4$ for $J\geq 2$.
  620: Using Cauchy-Schwarz again (with measure on odd $J>1$ only), and the fact that $\big\langle\frac{1}{m^{2}}\big\rangle_{J>1-\rm odd}$ is finite, we find
  621: 
  622: $\sqrt{\left\langle\frac{1}{m^{6}}\right\rangle_{J>1-\rm odd}\left\langle\frac{1}{m^{2}}\right\rangle_{J>1-\rm odd}}\geq\left\langle\frac{1}{m^{4}}\right\rangle_{J>1-\rm odd}\to 0\,,$
  623: 
  624: (37)
  625: 
  626: thus proving Eq. ( 33 ).
  627: The theory that lives on the boundary must therefor
[... 10014 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:07:41

````
command:
cd /WORK; date -u; head -30 runs/con5.log; cat > scripts/beta_pos.py <<'E'
from fractions import Fraction as F
import sys
def zmul(p,a,b):  # p in Legendre basis times (a+b z)
    r=[F(0)]*(len(p)+1)
    for J,c in enumerate(p):
        r[J]+=a*c; r[J+1]+=b*c*F(J+1,2*J+1)
        if J: r[J-1]+=b*c*F(J,2*J+1)
    return r
def level(n,eps):
    N=n+eps; s=1+n/eps; p=[F(1)]
    for j in range(1,n+1): p=zmul(p,(j-eps-N/2)/j,N/2/j)
    return zmul(p,s-1,s)   # P = -1+2(s+u) = s(1+z)-1
for eps in (F(1,3),F(1,4),F(1,10),F(1,100),F(1,1000)):
    bad=[]
    for n in range(1,46):
        p=level(n,eps); m=max(p)
        for J,c in enumerate(p):
            if c<0: bad.append((n,J,float(c/m)))
    print(eps,len(bad),[b for b in bad if b[1]>0][:6],[b for b in bad if b[1]==0][:4],len(bad))
E
python3 -I scripts/beta_pos.py
````

### TOOL RESULT  2026-12-25T23:07:42

````
Fri Dec 25 23:07:42 UTC 2026
N 5 rank 10 limit c/g10 0.58878505 strict null vector: status 0 min 3.9301911974319676e-06
  z>0 after exact projection: True
  gap 4 X=gap^5*1e6 c/g10 0.569855856 b2>= 1.06757281 minw>=0 True max rel null resid 1.68e-117
  gap 4 X=gap^5*1e14 c/g10 0.588780447 b2>= 1.08515478 minw>=0 True max rel null resid 4.15e-114
  gap 4 X=gap^5*1e24 c/g10 0.588785047 b2>= 1.08515902 minw>=0 True max rel null resid 8.0e-109
  gap 100 X=gap^5*1e6 c/g10 0.262251297 b2>= 0.724225514 minw>=0 True max rel null resid 4.1e-114
  gap 100 X=gap^5*1e14 c/g10 0.588615496 b2>= 1.08500276 minw>=0 True max rel null resid 5.28e-110
  gap 100 X=gap^5*1e24 c/g10 0.588785045 b2>= 1.08515902 minw>=0 True max rel null resid 5.59e-105
  gap 10000 X=gap^5*1e6 c/g10 0.000123865543 b2>= 0.0157394754 minw>=0 True max rel null resid 1.57e-109
  gap 10000 X=gap^5*1e14 c/g10 0.44682088 b2>= 0.945326271 minw>=0 True max rel null resid 5.33e-105
  gap 10000 X=gap^5*1e24 c/g10 0.588783165 b2>= 1.08515728 minw>=0 True max rel null resid 5.28e-100
1/3 0 [] [] 0
1/4 0 [] [] 0
1/10 0 [] [] 0
1/100 0 [] [] 0
1/1000 0 [] [] 0
````

### TOOL CALL Bash  2026-12-25T23:07:46

````
command:
cd /WORK; cat > notes.md <<'E'
# notes (working memory)
- N = floor((n_max-1)/2). EXACT: V(n_max)^2 = 2/(3-2 lam_N), lam_N = 1/(H^-1)_00, H_ij=((i+j)!)^2, 0<=i,j<=N. (Christoffel function at 0 of law of E1*E2 = 2K0(2 sqrt y)dy.)
- Upper bound: R(y)=1-prod(1-y/x_i)^2 <=1, explicit O(1/M'^2) corrections. uses only Y_{2,1}, X_{n,1}.
- Rate: lam_N <= S*pi^2/4 / sum_{k<=N} 1/(2k+1), S=sup K0(x) sinh x ~0.5 (compare t/sinh(2t), Meixner-Pollaczek lambda=1, value at 0 = (-1)^k). Replaces Carleman.
- Attain: states exactly at y_i (x=J(J+1)/y_i), extra atom at Y->inf if n_max even. Repair: cone of J>=1 vectors at one x is linear space (su-pole weights), rho in span (poly in 1/x).
- Route C: M = P*Beta, al(s)=1+eps(s-1), P=-1+2(s+u), Gamma(1-als)Gamma(1-alu)/Gamma(2-als-alu): exact gap 1+1/eps, all constraints, g10 share ->1/3. Need positivity J>=1 for all n (scripts/beta_pos.py).
E
````

### TOOL RESULT  2026-12-25T23:07:46

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-25T23:08:32

````
command:
cd /WORK; cat >> notes.md <<'E'
- 23:15 Route C numerics: ALL Legendre coefs (J>=0) >=0 for eps=1/3,1/4,1/10,1/100,1/1000, n<=45. Residue level n: (s_n(1+z)-1) prod_{j=1..n}(j-eps+N(z-1)/2)/n!, N=n+eps, s_n=N/eps. Need proof for all n. Looking at arXiv:2201.11575 (superstring positivity proof).
E
P="python3 -I /TOOLS/read_paper.py"; $P 2201.11575 | sed -n '8,70p' | cut -c1-700; $P 2201.11575 --grep "double contour" | head -20 | cut -c1-400
````

### TOOL RESULT  2026-12-25T23:08:34

````
Four-particle tree-level scattering amplitudes in string theory are magically consistent with unitarity, reflected in the non-trivial fact that beneath the critical dimension, the residues of the amplitudes on massive poles can be expanded in partial waves with all positive coefficients. While this follows (rather indirectly) from the no-ghost theorem, the simplicity of the statement and its fundamental importance for the physical consistency of string theory begs for a more direct and elementary understanding. In this note we take a step in this direction by presenting a new expression for the partial wave coefficients of string amplitudes, given by surprisingly simple double/triple contour

Full text source: arxiv html

section headings:
   11: # On Unitarity of Tree-Level String Amplitudes
   39: ###### Abstract
   43: ## 1 Introduction
  242: ## 2 Unitarity of the superstring
  416: ## 3 Double-contour representation
  614: ## 4 Applications
  618: ### 4.1 Manifest unitarity in $D\leqslant 6$ dimensions
  675: ### 4.2 Unitarity in $D=10$ for low spin
  713: ### 4.3 Asymptotics
  717: #### 4.3.1 Fixed spin
  792: #### 4.3.2 Regge trajectories
  898: ###### Acknowledgements.
  904: ## Appendix A Some positive functions
  908: ### A.1 Simple functions
  990: ### A.2 Generating function of the $D=10$, $j=0$ coefficients
 1065: ## Appendix B Single-variable generating function
 1159: ## Appendix C Derivation of the triple-contour representation
 1416: ## Appendix D Some coefficients on the Regge trajectories
 1458: ## References
  503: With this identity, we immediately arrive at our double contour-integral representation. Using this representation for $H_{J}(\frac{n}{2}u)$ and integrating by parts $J$ times we have
  616: In this section, we show that our double contour formula ( 18 ) is well-suited to study questions of unitarity. From now on, we use $\beta_{n,j}^{D}$ to denote the double-contour representation stripped off from the manifestly-positive constant according to ( 89 ), and similarly for the bosonic case
  620: The double contour formula makes unitarity manifest in $D\leqslant 6$ spacetime dimensions for the case of the superstring. To see this, we simply have to change variables to
  667: The same arguments also apply for the bosonic string. The double contour formula in its logarithmic form has an extra $\frac{1}{(1-x)(1-y)}$ compared to ( 105 ) (as well as $n\to n+2$ replaced). Our formula makes then unitarity manifest for $D\leqslant 10$ spacetime dimensions, because the function
  800: of the double contour formula. Notice that the inner integral runs around $v=u$ and not $v=0$ as before. To obtain this equivalent form, one the usual relation of contours with a singularity at $u=v$
 1157: which after integration by parts is the integral of the residue polynomial against the Gegenbauer polynomial $G_{j}^{(D)}(x)$ with the appropriate normalization. Hence following these steps backwards gives an alternative derivation of the double contour formula.
````

### TOOL CALL Bash  2026-12-25T23:08:37

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 2201.11575 --lines 416-672 | grep -v '^ *[0-9]*: *$' | cut -c1-900; $P 2201.11575 --lines 904-990 | grep -v '^ *[0-9]*: *$' | cut -c1-600
````

### TOOL RESULT  2026-12-25T23:08:37

````
416: ## 3 Double-contour representation
  418: We now turn to deriving our central result, the new double-contour integral representation ( 18 ) for the coefficients of the partial wave expansion of the residue polynomials defined above. In Appendix B , we give an alternative derivation of the same formula.
  420: To begin with, let us consider the type-I amplitude, for which
  422: $A^{\mathrm{I}}(s,t)=\frac{\Gamma({-}s)\Gamma({-}t)}{\Gamma(1{-}s{-}t)}={-}\frac{1}{s}\int_{0}^{1}\mathrm{d}z\,z^{{-}s}(1{-}z)^{{-}1{-}t}\,.$
  424: (76)
  426: We would like to extract the residues on the massive poles of this expression at $s=n$, $A^{\mathrm{I}}(s,t)\to\frac{1}{s-n}\times R^{\mathrm{I}}_{n}(t)$ for $n=1,2,\ldots$. Of course we can trivially find from the explicit form of the Gamma functions that $R^{\mathrm{I}}_{n}(t)=\frac{1}{n!}(1+t)(2+t)\cdots(n-1+t)$, but we would like to represent this slightly more naturally directly from the integral representation. To whit, note that the the singularities in $s$ all come from the region of integration near $z\to 0$. This motivates Taylor expanding the integrand around $z=0$, which as is familiar gives us the expansion of the amplitude as a sum over poles in $s$. Putting $(1-z)^{-1-t}=\sum_{m}a_{m}(t)z^{m}$, we have $A^{\mathrm{I}}(s,t)=\sum_{m}\frac{a_{m}(t)}{s-m+1}$, so that the residue $R^{\mathrm{I}}_{n}(t)=a_{n-1}(t)$. We can in turn represent $a_{n-1}(t)$ as $n{-}1$ derivat
  428: $R^{\mathrm{I}}_{n}(x)=\frac{1}{n}\oint_{u=0}\frac{\mathrm{d}u}{2\pi i}\frac{e^{\frac{n}{2}u}e^{\frac{n}{2}ux}}{(e^{u}-1)^{n}}\,.$
  430: (77)
  432: Note that this expression transforms simply under $u\to-u$, $x\to-x$, and we discover that $R^{\mathrm{I}}_{n}(-x)=(-1)^{n+1}R^{\mathrm{I}}_{n}(x)$, as we have already observed for the residue polynomial.
  434: We would now like to expand $R_{n}^{\mathrm{I}}(x)$ in the basis of Gegenbauer polynomials $G_{j}^{(D)}(x)$, which are orthogonal with respect to the usual measure $\mathrm{d}\theta\,(\sin\theta)^{(D-3)}=\mathrm{d}x\,(1-x^{2})^{\frac{D-4}{2}}$ (compared to the classic conventions [ 14 ] , we have $G_{j}^{(D)}(x)=C_{j}^{(\alpha)}(x)$ with $\alpha=\tfrac{D-3}{2}$). For convenience given its ubiquitous appearance in our expressions, we will define $\delta=\frac{D-4}{2}$. We will also use the Rodrigues formula for $G_{j}^{(D)}(x)$:
  436: $G_{j}^{(D)}(x)=(-1)^{j}\alpha_{j,D}(1-x^{2})^{-\delta}\,\partial_{x}^{j}(1-x^{2})^{\delta+j}.$
  438: (78)
  440: where $\alpha_{j,D}=(2\delta{+}1)_{j}/(2^{j}\,j!\,(\delta{+}1)_{j})$.
  441: Now by orthogonality, any function $F(x)$ can be expanded in Gegenbauers as $F(x)=\sum_{j=0}^{\infty}F_{j}G_{j}^{(D)}(x)$, where
  443: $F_{j}=n_{j,D}\int_{-1}^{1}\mathrm{d}x\,(1-x^{2})^{\delta}\,G_{j}^{(D)}(x)F(x)\ ,\qquad n_{j,D}=j!\,\frac{2^{{2}\delta}(j{+}\delta{+}\frac{1}{2})[\Gamma(\delta{+}\frac{1}{2})]^{2}}{\pi\Gamma(j{+}2\delta{+}1)}\ .$
  445: (79)
  447: We will suppress these positive factors for now for simplicity, with the understanding that an additional factor of $\alpha_{j,D}n_{j,D}$ is to be restored to the final answer.
  449: Using the Rodrigues formula, and assuming that $F(x)$ is regular at $x=\pm 1$, we can integrate by parts $j$ times to arrive at $F_{j}=\int_{-1}^{1}\mathrm{d}x\,(1-x^{2})^{\delta+j}\partial^{j}_{x}F(x)$.
  450: We can apply this form to extract the coefficients in the Gegenbauer expansion of the residue polynomial $R_{n}^{\mathrm{I}}(x)$. We have
  452: $R_{n}^{\mathrm{I}}(x)=\sum_{j}B^{D}_{n,j}G_{j}^{(D)}(x),$
  454: (80)
  456: where
  458: $\displaystyle B^{D}_{n,j}$
  459: $\displaystyle=$
  460: $\displaystyle\int_{-1}^{1}(1-x^{2})^{\delta+j}\,\partial_{x}^{j}\oint_{u=0}\frac{\mathrm{d}u}{2\pi i}\frac{e^{\frac{n}{2}u}e^{\frac{n}{2}ux}}{(e^{u}-1)^{n}}$
  462: (81)
  464: $\displaystyle=$
  465: $\displaystyle\frac{1}{n}\left(\frac{n}{2}\right)^{j}\oint_{u=0}\frac{\mathrm{d}u}{2\pi i}\frac{e^{\frac{n}{2}u}u^{j}}{(e^{u}-1)^{n}}\int_{-1}^{1}\mathrm{d}x\,(1-x^{2})^{\delta+j}e^{\frac{n}{2}ux}\
[... 15713 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:21:38

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## 23:50 ROUTE C PROVED ON PAPER (all-orders amplitude with exact gap). Setup: N=n+eps, s_n=N/eps, alpha=1-eps-N*tau, tau=(1-z)/2, R_n(z)=(2/eps)(alpha+n-1+3eps/2)(alpha)_n/n!, residue in 1/(s_n-s). R_0=1+2u.
- T'=(alpha)_{n-1}/(n-1)!; Lam_J(p)=sum(-1)^k (J+k)!/((J-k)!k!p^{k+1}); int_0^1 P_J(1-2tau)e^{-p tau}=Lam_J(p)+(-1)^J e^{-p}Lam_J(-p).
- coef/(2J+1) = U -(-1)^{n-J}V, U=[x^{n-1}](1-x)^{-1+eps}Lam_J(N L), V same with -1-2eps, L=-log(1-x). (x->-xi/(1-xi) in 2nd part)
- U>=0 for J<=n-1: Lam_J(p)=J! p^J Res_{k=0} e^k/(k^{J+1}(k+p)^{J+1}); x=(o-i)/(1-i): U=J!N^{-J-1}ResRes_{|i|<|o|}(1-o)^{-1+eps}(1-i)^{-1-2eps}/(L(o)L(i)) (o-i)^{-(n-J)} D^J, D=(1/L(i)-1/L(o))/(o-i)=1/(io)+sum f_m h_{m-1}, all coefs>=0 (after arXiv:2201.11575).
- z=-1 end part of R_n: calV_J=(2/eps)[x^n](1-x)^{-2eps}(theta+eps/2)Lam_J(NL), theta=(1-x)d/dx; bound on cut x=1+r, p=N(-ln r + i pi); |Lam_J(p)|<=C sqrt(J+1)/|p| exp(-Z Re 1/p + 4(J+1)^3/|p|^2) from circle |k|=J. AM-GM gives e^{-2J/sqrt N}. J<=3 sqrt N log N.
- J>3 sqrtN logN: Bernstein ellipse cosh(2theta_n), sinh(theta_n/2)=sqrt(s_1/s_n); max|R_n|<=C/eps N^{5.1}; Q_J(cosh 2theta)<=e^{-(J+1)theta}Q_J(cosh theta).
- => coef >= -(C/eps) n^{-1/4}(2J+1)Q_J(1+2s_1/s_n). Repair by adding kappa_n[ s/(s_n(s_n-s)(s_1-u)) + (s<->u)] + lam[1/(s_1-s)+1/(s_1-u)], kappa_n=(C/2eps)s_n n^{-1/4}; g10 cost O(eps). g10(M_eps)=G(1+e)G(e)/G(2e)*(2+e(psi(e)-psi(2e)))->3.
- So lim_{M'->inf} V(inf,M')=sqrt(2/3) too: limits commute.
Finite n_max proof details: see plan steps; constraint vectors at mass x are D_x * n(1,J) => same positive null vector z_J at each x. min-rep for st constraints. Upper: G-2cL=sum w Phi.
E
cat > out/src/build_cert.py 2>/dev/null <<'E' || (mkdir -p out/src out/runs out/cert)
E
mkdir -p out/src out/runs out/cert
cat > out/src/build_cert.py <<'E'
"""Build exact rational spectra (c=1, m_rho=1) that satisfy every null constraint up to order n_max with an exact gap.
Usage: build_cert.py N_MAX X0 DIGITS_J OUTFILE"""
import sys, json
from fractions import Fraction as F
from math import comb, factorial
from mpmath import mp, mpf, matrix, lu_solve, legenq, polyroots
mp.dps = 120

def C(J, q):
    Z = J*(J+1); r = 1
    for i in range(q): r *= Z - i*(i+1)
    return F(r, factorial(q)**2)

def rows(nmax):
    R = []
    for n in range(2, nmax+1):
        for b in range(1, (n-1)//2+1): R.append(('X', n, b))
        for k in range(1, n//2+1): R.append(('Y', n, k))
    return R

def numer(row, J):
    """constraint value times x^(n-1), unit weight"""
    t, n, k = row
    if t == 'X': return C(J, n-k) - C(J, k)          # m_{k,n-k} - m_{n-k,k}
    lhs = F(0)
    for a in range(0, n+1):
        b = n-a
        if k-a < 0 or k-a > b: continue
        m = C(J, b) if a >= 1 else F(1)              # m_{0n} := m_{n0}
        lhs += m*(-1)**b*comb(b, k-a)
    rhs = C(J, n-k) + sum((-1)**(n-i)*comb(n-i, k)*C(J, i) for i in range(0, n-k+1))
    return lhs - (-1)**J*rhs

def vec(R, x, J):
    return [numer(r, J)/x**(r[1]-1) for r in R]

def solve(A, b):
    n = len(A); M = [list(A[i])+[b[i]] for i in range(n)]
    for i in range(n):
        p = next(r for r in range(i, n) if M[r][i] != 0); M[i], M[p] = M[p], M[i]
        iv = 1/M[i][i]; M[i] = [v*iv for v in M[i]]
        for r in range(n):
            if r != i and M[r][i] != 0:
                f = M[r][i]; M[r] = [u-f*v for u, v in zip(M[r], M[i])]
    return [M[i][n] for i in range(n)]

def gauss(N):
    """nodes y_i and masses nu_i with sum nu_i y_i^q=(q!)^2, q=1..2N"""
    if N == 0: return [], []
    s = [mpf(factorial(j+1))**2 for j in range(2*N+1)]
    A = matrix(N, N); b = matrix(N, 1)
    for i in range(N):
        for j in range(N): A[i, j] = s[i+j]
        b[i] = -s[i+N]
    a = lu_solve(A, b)
    nodes = [mp.re(r) for r in polyroots([mpf(1)]+[a[j] for j in range(N-1, -1, -1)], maxsteps=500, extraprec=400)]
    B = matrix(N, N); d = matrix(N, 1)
    for q in range(N):
        d[q] = s[q]
        for i in range(N): B[q, i] = nodes[i]**(q+1)
    return nodes, list(lu_solve(B, d))

def rat(v, D): return F(int(mp.nint(v*mpf(10)**D)), 10**D)

def main():
    nmax, X0, dj, out = int(sys.argv[1]), F(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    R = rows(nmax); D = len(R); N = (nmax-1)//2
    nodes, nu = gauss(N)
    J0 = 10**dj; st = []
    for y, m in zip(nodes, nu):
        st.append((F(J0*(J0+1))/rat(y, 70), J0, 2*rat(m, 70)))
    if nmax % 2 == 0:                                 # one more atom for the odd top moment q=2N+1
        q = 2*N+1
        d = factorial(q)**2 - sum(m*y**q for y, m in zip(nodes, nu))
        J1 = 10**dj; Y = 10**(dj//3)
        st.append((F(J1*(J1+1), Y), J1, 2*rat(d, 70)/F(Y)**q))
    Jm = 40+6*nmax
    base = [vec(R, F(1), J) for J in range(1, Jm+1)]
    w0 = [rat((2*J+1)*legenq(J, 0, 3, type=3).real, 100) for J in range(1, Jm+1)]
    # exact strictly positive null vector z of the spin columns at unit mass
    act = [i for i in range(D)]
    # rank reduction at fixed mass
    def indep(rowsM):
        keep = []; ech = []
        for i, r in enumerate(rowsM):
            v = list(r)
            for (p, e) in ech:
                if v[p] != 0: f = v[p]; v = [a-f*b for a, b in zip(v, e)]
            p = next((k for k, a in enumerate(v) if a != 0), None)
            if p is None: continue
            iv = 1/v[p]; v = [a*iv for a in v]; ech.append((p, v)); keep.append(i)
        return keep
    T = [[base[j][i] for j in range(Jm)] for i in range(D)]
    keep = indep(T); A = [T[i] for i in keep]
    res = [sum(a*w for a, w in zip(r, w0)) for r in A]
    W = [w*w for w in w0]
    Gm = [[sum(W[j]*A[i][j]*A[k][j] for j in range(Jm)) for k in range(len(A))] for i in range(len(A))]
    lam = solve(Gm, [-r for r in res])
    z = [w0[j]+W[j]*sum(lam[i]*A[i][j] for i in range(len(A))) for j in range(Jm)]
    assert min(z) > 0 and all(sum(T[i][j]*z[j] for j in range(Jm)) == 0 for i in range(D))
    # repair
    masses = [X0*k for k in range(1, nmax+1)]
    cols = [(x, J, z[J-1]) for x in masses for J in range(1, Jm+1)]
    viol = [a for a in vec(R, F(1), 1)]
    for (x, J, w) in st:
        viol = [a+w*b for a, b in zip(viol, vec(R, x, J))]
    V = [vec(R, x, J) for (x, J, _) in cols]
    scale = [x**(r[1]-1) for r in R for x in [X0]]
    V = [[a*s for a, s in zip(v, scale)] for v in V]; vs = [a*s for a, s in zip(viol, scale)]
    TT = [[V[j][i] for j in range(len(cols))] for i in range(D)]
    keep = indep([r+[-t] for r, t in zip(TT, vs)])
    A = [TT[i] for i in keep]; b = [-vs[i] for i in keep]
    W = [c[2]**2 for c in cols]
    Gm = [[sum(W[j]*A[i][j]*A[k][j] for j in range(len(cols))) for k in range(len(A))] for i in range(len(A))]
    lam = solve(Gm, b)
    dl = [W[j]*sum(lam[i]*A[i][j] for i in range(len(A))) for j in range(len(cols))]
    t = max([F(0)]+[-d/c[2] for d, c in zip(dl, cols)])
    # round t up to a short rational
    t = F(int(t*10**400)+1, 10**400) if t > 0 else F(0)
    allst = st+[(x, J, d+t*zz) for (x, J, zz), d in zip(cols, dl)]
    allst = [s for s in allst if s[2] != 0]
    tot = vec(R, F(1), 1)
    for (x, J, w) in allst: tot = [a+w*b for a, b in zip(tot, vec(R, x, J))]
    G = sum(w for _, _, w in allst)
    ok = all(a == 0 for a in tot) and min(w for _, _, w in allst) >= 0 and min(x for x, _, _ in allst) >= X0
    print(nmax, str(X0), 'rank', len(A), 'exact', ok, 'b2=', mp.nstr(mp.sqrt(2/(1+mpf(G.numerator)/G.denominator)), 14), 'limit', mp.nstr(mp.sqrt(2/(1+2*sum(nu, mpf(0)))), 14))
    if ok: json.dump({'n_max': nmax, 'gap_mass_squared': str(X0), 'c': '1', 'states': [[str(x), str(J), str(w)] for x, J, w in allst]}, open(out, 'w'))
main()
E
PY=/TOOLS/python3; for n in 2 3 4 5; do time $PY -I out/src/build_cert.py $n 4 40 out/cert/s_${n}_4.json; done 2>&1 | grep -v -e user -e sys -e '^$'; ls -la out/cert
````

### TOOL RESULT  2026-12-25T23:21:38

````
Fri Dec 25 23:21:38 UTC 2026
/bin/bash: line 156: out/src/build_cert.py: No such file or directory
Traceback (most recent call last):
  File "/WORK/out/src/build_cert.py", line 6, in <module>
    from mpmath import mp, mpf, matrix, lu_solve, legenq, polyroots
ModuleNotFoundError: No module named 'mpmath'
real	0m0.026s
Traceback (most recent call last):
  File "/WORK/out/src/build_cert.py", line 6, in <module>
    from mpmath import mp, mpf, matrix, lu_solve, legenq, polyroots
ModuleNotFoundError: No module named 'mpmath'
real	0m0.027s
Traceback (most recent call last):
  File "/WORK/out/src/build_cert.py", line 6, in <module>
    from mpmath import mp, mpf, matrix, lu_solve, legenq, polyroots
ModuleNotFoundError: No module named 'mpmath'
real	0m0.020s
Traceback (most recent call last):
  File "/WORK/out/src/build_cert.py", line 6, in <module>
    from mpmath import mp, mpf, matrix, lu_solve, legenq, polyroots
ModuleNotFoundError: No module named 'mpmath'
real	0m0.028s
total 8
drwxrwxr-x 2 user user 4096 Dec 25 23:21 .
drwxrwxr-x 5 user user 4096 Dec 25 23:21 ..
````

### TOOL CALL Bash  2026-12-25T23:21:44

````
command:
cd /WORK; ls out/src; for p in python3 /TOOLS/python3; do $p -I -c "import sys;print(sys.version)
for m in ('numpy','scipy','sympy','mpmath'):
    try: print(m,__import__(m).__version__)
    except Exception as e: print(m,e)"; done; head -5 scripts/construct.py; ls /PYTHON/lib/*/site-packages | grep -i -E 'mpmath|sympy' | head
````

### TOOL RESULT  2026-12-25T23:21:44

````
build_cert.py
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0]
numpy 2.3.4
scipy 1.16.3
sympy 1.14.0
mpmath 1.4.1
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0]
numpy 2.5.5
scipy 1.18.1
sympy No module named 'sympy'
mpmath No module named 'mpmath'
# explicit feasible point: rho (weight 1) + Gauss-node high-spin states at m*^2=X + low-spin correction at the gap. All su+st nulls to order N.
import sys, os, numpy as np, mpmath as mp
from math import isqrt
here=os.path.dirname(os.path.abspath(__file__)); exec(open(os.path.join(here,'lp_gap.py')).read().split("N=int(")[0])
mp.mp.dps=120
````

### TOOL CALL Bash  2026-12-25T23:21:47

````
command:
cd /WORK; for n in 2 3 4 5; do ( time timeout 300 python3 -I out/src/build_cert.py $n 4 40 out/cert/s_${n}_4.json ) 2>&1 | grep -v -e user -e sys -e '^$' | tail -4; done; ls -la out/cert
````

### TOOL RESULT  2026-12-25T23:23:47

````
2 4 rank 1 exact True b2= 1.414213562373 limit 1.4142135623731
real	0m0.099s
  File "/PYTHON/lib/python3.12/fractions.py", line 415, in __str__
    return '%s/%s' % (self._numerator, self._denominator)
                      ^^^^^^^^^^^^^^^
real	0m0.791s
  File "/PYTHON/lib/python3.12/fractions.py", line 415, in __str__
    return '%s/%s' % (self._numerator, self._denominator)
                      ^^^^^^^^^^^^^^^
real	0m11.486s
Command did not complete within its 120s timeout and was moved to the background (ID: bp7bal7hi). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-25T23:24:12

````
command:
cd /WORK; for p in $(pgrep -f "out/src/build_cert.py 5 4 40"); do kill $p; done
python3 -I - <<'E'
s=open('out/src/build_cert.py').read()
head=s[:s.index("def main():")].replace("mp.dps = 120","mp.dps = 260\nsys.set_int_max_str_digits(0)")
main='''PR = (1 << 61) - 1
def modp(f): return f.numerator % PR * pow(f.denominator, -1, PR) % PR

def pick(cols, D, order):
    """greedy choice of D independent columns, modulo a prime (a lower bound of the exact rank)"""
    ech = []; keep = []
    for j in order:
        v = [modp(a) for a in cols[j]]
        for p, e in ech:
            if v[p]: f = v[p]; v = [(a-f*b) % PR for a, b in zip(v, e)]
        p = next((k for k, a in enumerate(v) if a), None)
        if p is None: continue
        iv = pow(v[p], -1, PR); ech.append((p, [a*iv % PR for a in v])); keep.append(j)
        if len(keep) == D: break
    return keep

def fl(v): return mpf(v.numerator)/mpf(v.denominator)

def lsq(A, W, b):
    """minimal weighted correction d with A d = b (A: list of columns)"""
    D = len(b); G = matrix(D, D)
    for col, w in zip(A, W):
        cw = [w*a for a in col]
        for i in range(D):
            for k in range(i, D): G[i, k] += cw[i]*col[k]
    for i in range(D):
        for k in range(i): G[i, k] = G[k, i]
    lam = lu_solve(G, matrix(b))
    return [w*mp.fsum(lam[i]*col[i] for i in range(D)) for col, w in zip(A, W)]

def main():
    nmax, X0, dj, out = int(sys.argv[1]), F(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    R = rows(nmax); D = len(R); N = (nmax-1)//2
    nodes, nu = gauss(N); J0 = 10**dj; st = []
    for y, m in zip(nodes, nu):
        st.append((F(J0*(J0+1))/rat(y, 60), J0, 2*rat(m, 60)))
    if nmax % 2 == 0:                                 # one more atom for the odd top moment q=2N+1
        q = 2*N+1; d = factorial(q)**2 - sum(m*y**q for y, m in zip(nodes, nu)); Y = 10**(dj//3)
        st.append((F(J0*(J0+1), Y), J0, 2*rat(d, 60)/F(Y)**q))
    Jm = 30+3*nmax
    masses = [X0*k for k in range(1, nmax+1)]
    sc = [X0**(r[1]-1) for r in R]
    cols = [(x, J) for x in masses for J in range(1, Jm+1)]
    unit = {J: vec(R, F(1), J) for J in range(1, Jm+1)}
    V = [[a*s/x**(r[1]-1) for a, s, r in zip(unit[J], sc, R)] for x, J in cols]
    Vf = [[fl(a) for a in v] for v in V]
    w0 = [mpf(2*J+1)*mp.re(legenq(J, 0, 3, type=3)) for x, J in cols]
    # basis columns first: they also give the row selection when the rows are dependent
    order = sorted(range(len(cols)), key=lambda j: -w0[j])
    basis = pick(V, D, order); assert len(basis) == D, len(basis)
    W = [w*w for w in w0]
    r0 = [-mp.fsum(w*v[i] for w, v in zip(w0, Vf)) for i in range(D)]
    z = [a+b for a, b in zip(w0, lsq(Vf, W, r0))]; assert min(z) > 0
    viol = vec(R, F(1), 1)
    for (x, J, w) in st: viol = [a+w*b for a, b in zip(viol, vec(R, x, J))]
    viol = [a*s for a, s in zip(viol, sc)]
    dl = lsq(Vf, W, [-fl(v) for v in viol])
    t = 2*max(abs(d)/zz for d, zz in zip(dl, z)); w = [d+t*zz for d, zz in zip(dl, z)]
    # short rationals off the basis, exact solve on the basis
    K = int(-mp.log10(min(w)))+25; bs = set(basis); q = {}
    for j in range(len(cols)):
        if j not in bs: q[j] = rat(w[j], K)
    rhs = [-v for v in viol]
    for j, qq in q.items(): rhs = [a-qq*b for a, b in zip(rhs, V[j])]
    sol = solve([[V[j][i] for j in basis] for i in range(D)], rhs)
    for j, qq in zip(basis, sol): q[j] = qq
    allst = st+[(cols[j][0], cols[j][1], q[j]) for j in sorted(q)]
    tot = vec(R, F(1), 1)
    for (x, J, ww) in allst: tot = [a+ww*b for a, b in zip(tot, vec(R, x, J))]
    G = sum(ww for _, _, ww in allst)
    ok = all(a == 0 for a in tot) and min(ww for _, _, ww in allst) > 0 and min(x for x, _, _ in allst) >= X0
    print(nmax, str(X0), 'rank', D, 'exact', ok, 'b2 =', mp.nstr(mp.sqrt(2/(1+fl(G))), 16), 'limit', mp.nstr(mp.sqrt(2/(1+2*mp.fsum(nu))), 16), flush=True)
    if ok: json.dump({'n_max': nmax, 'gap_mass_squared': str(X0), 'rho_weight': '1', 'states_mass2_spin_weight': [[str(x), str(J), str(ww)] for x, J, ww in allst]}, open(out, 'w'))
main()
'''
open('out/src/build_cert.py','w').write(head+main)
E
rm -f out/cert/*.json
for n in 2 3 4 5 6 7 8; do for X in 4 10000; do timeout 100 python3 -I out/src/build_cert.py $n $X 60 out/cert/spectrum_n${n}_X$X.json > out/runs/build_n${n}_X$X.log 2>&1 & done; done; wait; tail -qn1 out/runs/build_*.log | cut -c1-200; ls -la out/cert | awk '{print $5,$9}'
````

### TOOL RESULT  2026-12-25T23:24:14

````
[1]   Exit 1                  timeout 100 python3 -I out/src/build_cert.py $n $X 60 out/cert/spectrum_n${n}_X$X.json > out/runs/build_n${n}_X$X.log 2>&1
[2]   Exit 1                  timeout 100 python3 -I out/src/build_cert.py $n $X 60 out/cert/spectrum_n${n}_X$X.json > out/runs/build_n${n}_X$X.log 2>&1
[3]   Done                    timeout 100 python3 -I out/src/build_cert.py $n $X 60 out/cert/spectrum_n${n}_X$X.json > out/runs/build_n${n}_X$X.log 2>&1
[4]   Done                    timeout 100 python3 -I out/src/build_cert.py $n $X 60 out/cert/spectrum_n${n}_X$X.json > out/runs/build_n${n}_X$X.log 2>&1
[5]   Done                    timeout 100 python3 -I out/src/build_cert.py $n $X 60 out/cert/spectrum_n${n}_X$X.json > out/runs/build_n${n}_X$X.log 2>&1
[6]   Done                    timeout 100 python3 -I out/src/build_cert.py $n $X 60 out/cert/spectrum_n${n}_X$X.json > out/runs/build_n${n}_X$X.log 2>&1
[7]   Done                    timeout 100 python3 -I out/src/build_cert.py $n $X 60 out/cert/spectrum_n${n}_X$X.json > out/runs/build_n${n}_X$X.log 2>&1
[8]   Done                    timeout 100 python3 -I out/src/build_cert.py $n $X 60 out/cert/spectrum_n${n}_X$X.json > out/runs/build_n${n}_X$X.log 2>&1
[9]   Done                    timeout 100 python3 -I out/src/build_cert.py $n $X 60 out/cert/spectrum_n${n}_X$X.json > out/runs/build_n${n}_X$X.log 2>&1
[10]   Done                    timeout 100 python3 -I out/src/build_cert.py $n $X 60 out/cert/spectrum_n${n}_X$X.json > out/runs/build_n${n}_X$X.log 2>&1
[11]   Done                    timeout 100 python3 -I out/src/build_cert.py $n $X 60 out/cert/spectrum_n${n}_X$X.json > out/runs/build_n${n}_X$X.log 2>&1
[12]   Done                    timeout 100 python3 -I out/src/build_cert.py $n $X 60 out/cert/spectrum_n${n}_X$X.json > out/runs/build_n${n}_X$X.log 2>&1
[13]-  Done                    timeout 100 python3 -I out/src/build_cert.py $n $X 60 out/cert/spectrum_n${n}_X$X.json > out/runs/build_n${n}_X$X.log 2>&1
[14]+  Done                    timeout 100 python3 -I out/src/build_cert.py $n $X 60 out/cert/spectrum_n${n}_X$X.json > out/runs/build_n${n}_X$X.log 2>&1
OverflowError: cannot convert infinity to int
OverflowError: cannot convert infinity to int
3 10000 rank 3 exact True b2 = 1.154700538379252 limit 1.154700538379252
3 4 rank 3 exact True b2 = 1.154700538379252 limit 1.154700538379252
4 10000 rank 6 exact True b2 = 1.154700538313699 limit 1.154700538379252
4 4 rank 6 exact True b2 = 1.154700538379252 limit 1.154700538379252
5 10000 rank 10 exact True b2 = 1.085159017590484 limit 1.085159017590484
5 4 rank 10 exact True b2 = 1.085159017590484 limit 1.085159017590484
6 10000 rank 15 exact True b2 = 0.9898794002413463 limit 1.085159017590484
6 4 rank 15 exact True b2 = 1.085159017590481 limit 1.085159017590484
7 10000 rank 21 exact True b2 = 1.050512040800202 limit 1.050512040800202
7 4 rank 21 exact True b2 = 1.050512040800202 limit 1.050512040800202
8 10000 rank 28 exact True b2 = 5.114315284207606e-5 limit 1.050512040800202
8 4 rank 28 exact True b2 = 1.050512040799294 limit 1.050512040800202
 
4096 .
4096 ..
26994 spectrum_n3_X10000.json
27391 spectrum_n3_X4.json
24072 spectrum_n4_X10000.json
24415 spectrum_n4_X4.json
48094 spectrum_n5_X10000.json
50518 spectrum_n5_X4.json
60200 spectrum_n6_X10000.json
63507 spectrum_n6_X4.json
95758 spectrum_n7_X10000.json
102147 spectrum_n7_X4.json
117689 spectrum_n8_X10000.json
125750 spectrum_n8_X4.json
````

### TOOL CALL Bash  2026-12-25T23:24:30

````
command:
cd /WORK; python3 -I - <<'E'
p='out/src/build_cert.py'; s=open(p).read()
s=s.replace("    dl = lsq(Vf, W, [-fl(v) for v in viol])\n    t = 2*max(abs(d)/zz for d, zz in zip(dl, z))","    dl = lsq(Vf, W, [-fl(v) for v in viol])\n    t = 2*max(abs(d)/zz for d, zz in zip(dl, z)) + mpf(10)**-60")
s=s.replace("mp.dps = 260","mp.dps = 400")
open(p,'w').write(s)
E
(for n in 2 3 4 5 6 7 8; do for X in 4 10000; do dj=60; [ $((n%2)) = 0 ] && dj=150; (timeout 110 python3 -I out/src/build_cert.py $n $X $dj out/cert/spectrum_n${n}_X$X.json > out/runs/build_n${n}_X$X.log 2>&1) & done; done; wait) ; tail -qn1 out/runs/build_*.log | cut -c1-200; du -sh out/cert
cat > scripts/beta_lemmas.py <<'E'
from fractions import Fraction as F
from math import comb, factorial
import sys
def ser_mul(a,b,n): 
    r=[F(0)]*n
    for i,x in enumerate(a):
        if x:
            for j in range(min(len(b),n-i)): r[i+j]+=x*b[j]
    return r
def powser(beta,n): # (1-x)^(-beta)
    r=[F(1)]
    for m in range(1,n): r.append(r[-1]*(beta+m-1)/m)
    return r
def inv(a,n):
    r=[1/a[0]]
    for m in range(1,n): r.append(-sum(a[k]*r[m-k] for k in range(1,m+1) if k<len(a))/a[0])
    return r
def end(J,N,beta,m):  # [x^m](1-x)^(-beta) Lam_J(N L)
    n=m+J+2; Lx=[F(1,k+1) for k in range(n)]; iL=inv(Lx,n)  # x/L
    tot=F(0); pw=[F(1)]+[F(0)]*(n-1); B=powser(beta,n)
    for k in range(J+1):
        pw=ser_mul(pw,iL,n)   # (x/L)^(k+1)
        c=ser_mul(pw,B,n)[m+k+1]
        tot+=F((-1)**k*factorial(J+k),factorial(J-k)*factorial(k))*c/N**(k+1)
    return tot
def zmul(p,a,b):
    r=[F(0)]*(len(p)+1)
    for J,c in enumerate(p):
        r[J]+=a*c; r[J+1]+=b*c*F(J+1,2*J+1)
        if J: r[J-1]+=b*c*F(J,2*J+1)
    return r
bad=0; negU=0
for eps in (F(1,3),F(1,10),F(1,200)):
    for n in range(1,13):
        N=n+eps; p=[F(1)]
        for j in range(1,n): p=zmul(p,(j-eps-N/2)/j,N/2/j)   # T'
        for J in range(0,n):
            U=end(J,N,1-eps,n-1); V=end(J,N,1+2*eps,n-1)
            if (2*J+1)*(U-(-1)**(n-J)*V)!=p[J]: bad+=1
            if U<0: negU+=1
        # full residue: p*(2/eps)(alpha+n-1+3eps/2)(alpha+n-1)/n ; alpha+n-1+2eps=N(1+z)/2
        q=zmul(zmul(p,N/2-2*eps,N/2),N/2-eps/2,N/2); q=[c*2/(eps*n) for c in q]
        # calV_J=(2/eps)[x^n](1-x)^{-2eps}(theta+eps/2)Lam_J(NL) checked through recurrence: q*sum(2J+1)V_J P_J(-z)
        if min(q)<0: print('neg',eps,n)
print('mismatch',bad,'negU',negU)
E
timeout 100 python3 -I scripts/beta_lemmas.py
````

### TOOL RESULT  2026-12-25T23:24:33

````
2 10000 rank 1 exact True b2 = 1.414213562373095 limit 1.414213562373095
2 4 rank 1 exact True b2 = 1.414213562373095 limit 1.414213562373095
3 10000 rank 3 exact True b2 = 1.154700538379252 limit 1.154700538379252
3 4 rank 3 exact True b2 = 1.154700538379252 limit 1.154700538379252
4 10000 rank 6 exact True b2 = 1.154700538379252 limit 1.154700538379252
4 4 rank 6 exact True b2 = 1.154700538379252 limit 1.154700538379252
5 10000 rank 10 exact True b2 = 1.085159017590484 limit 1.085159017590484
5 4 rank 10 exact True b2 = 1.085159017590484 limit 1.085159017590484
6 10000 rank 15 exact True b2 = 1.085159017590484 limit 1.085159017590484
6 4 rank 15 exact True b2 = 1.085159017590484 limit 1.085159017590484
7 10000 rank 21 exact True b2 = 1.050512040800202 limit 1.050512040800202
7 4 rank 21 exact True b2 = 1.050512040800202 limit 1.050512040800202
8 10000 rank 28 exact True b2 = 1.050512040800202 limit 1.050512040800202
8 4 rank 28 exact True b2 = 1.050512040800202 limit 1.050512040800202
1020K	out/cert
mismatch 0 negU 0
````

### TOOL CALL Bash  2026-12-25T23:25:23

````
command:
cd /WORK; cat > scripts/bounds.py <<'E'
import sys, random
from mpmath import *
mp.dps=30
def Lam(J,p):
    t=1/p; s=mpc(0)
    for k in range(J+1):
        s+=t; t=t*(-1)*(J+k+1)*(J-k)/((k+1)*p)
    return s
# Lemma: |Lam|<=3 sqrt(J+1)/|p| exp(-Z Re 1/p+2(J+1)^3/|p|^2), |p|>=4(J+1)
random.seed(1); worst=0; mp.dps=60
for _ in range(3000):
    J=random.choice([0,1,2,3,5,10,30,80,150]); p=4*(J+1)*exp(random.uniform(0,3))*expj(random.uniform(-pi,pi)); p=mpc(p)
    b=3*sqrt(J+1)/abs(p)*exp(-J*(J+1)*re(1/p)+2*(J+1)**3/abs(p)**2); worst=max(worst,abs(Lam(J,p))/b)
print('Lambda lemma worst ratio',nstr(worst,6))
# calV_J by the cut integral, compared with allowed function
def dLam(J,p):
    s=mpc(0); c=mpf(1)
    for k in range(J+1):
        s+=c*(-(k+1))/p**(k+2); c=c*(-1)*(J+k+1)*(J-k)/(k+1)
    return s
def calV(J,n,eps):
    N=n+eps
    def f(l):
        p=N*mpc(l,pi); r=exp(-l)
        return im(expjpi(2*eps)*(N*dLam(J,p)+eps/2*Lam(J,p)))*(1+r)**(-n-1)*r**(1-2*eps)
    return 2/eps/pi*quad(f,[-6,-2,0,2,4,6,10,15,25,40,80])
def Q(J,z): return re(legenq(J,0,z,type=3))
mp.dps=25
for eps in (mpf(1)/200,mpf(1)/1000):
    for n in (5,20,80,320,1280):
        N=n+eps; ze=1+2*(1+eps)/N; m=0; arg=0
        for J in sorted(set([0,1,2,3,5,8]+[int(sqrt(N)*k) for k in (0.5,1,2,3,4,6,8)])):
            if J>n-3 or J>200: continue
            v=calV(J,n,eps); rr=abs(v)*eps*mpf(n)**0.25/Q(J,ze)
            if rr>m: m,arg=rr,J
        print(nstr(eps,3),n,'max eps*n^(1/4)*|V|/Q =',nstr(m,5),'at J',arg,flush=True)
E
cat > scripts/disp.py <<'E'
from mpmath import *
mp.dps=25
def M(s,u,e):
    a=lambda x:1+e*(x-1)
    return e*(2*(s+u)-1)*gamma(1-a(s))*gamma(1-a(u))*rgamma(2-a(s)-a(u))
def R(n,u,e):
    s=1+mpf(n)/e; return (2*(s+u)-1)*rf(1+e*(u-1),n)/factorial(n)
e=mpf(1)/5; sn=lambda n:1+n/e
s=mpc(0.3,0.4)
u=mpf(-13.7)
print('su',M(s,u,e)-M(0,u,e), nsum(lambda n:R(int(n),u,e)*(1/(sn(n)-s)-1/sn(n)),[0,inf]))
t=mpf(0.37)
lhs=M(s,-s-t,e)-M(0,-t,e); rhs=nsum(lambda n:R(int(n),-sn(n)-t,e)*(1/(sn(n)-s)-1/sn(n)+1/(sn(n)+s+t)-1/(sn(n)+t)),[0,inf])
print('st',lhs,rhs)
g=lambda e:gamma(1+e)*gamma(e)/gamma(2*e)*(2+e*(psi(0,e)-psi(0,2*e)))
for e in (mpf(1)/5,mpf(1)/100,mpf(1)/10000): print(e,g(e),diff(lambda x:M(x,0,e),0))
E
(timeout 110 python3 -I scripts/bounds.py > runs/bounds.log 2>&1 &  timeout 60 python3 -I scripts/disp.py > runs/disp.log 2>&1 & timeout 110 python3 -I - > runs/pos.log 2>&1 <<'E' &
# larger exact positivity scan in integers
import math
def scan(q,nmax):  # eps=1/q
    bad=0
    from fractions import Fraction as F
    for n in list(range(1,nmax+1)):
        Nq=n*q+1
        # P_J recursion with floats is unsafe, use integers scaled: factor (2q)(j-eps-N/2+N z/2)=2qj-2-Nq+Nq z
        p=[F(1)]
        def mul(p,a,b):
            r=[F(0)]*(len(p)+1)
            for J,c in enumerate(p):
                r[J]+=a*c; r[J+1]+=b*c*F(J+1,2*J+1)
                if J: r[J-1]+=b*c*F(J,2*J+1)
            return r
        for j in range(1,n+1): p=mul(p,2*q*j-2-Nq,Nq)
        p=mul(p,Nq-1,Nq)
        if min(p)<0: bad+=1
    return bad
for q in (3,10,200,10**4): print(q,scan(q,60),flush=True)
E
wait); cat runs/bounds.log runs/disp.log runs/pos.log
````

### TOOL RESULT  2026-12-25T23:26:34

````
Lambda lemma worst ratio 0.33323
0.005 5 max eps*n^(1/4)*|V|/Q = 0.02458 at J 2
0.005 20 max eps*n^(1/4)*|V|/Q = 0.054358 at J 13
0.005 80 max eps*n^(1/4)*|V|/Q = 0.088445 at J 53
0.005 320 max eps*n^(1/4)*|V|/Q = 0.019989 at J 143
0.005 1280 max eps*n^(1/4)*|V|/Q = 3.18e-5 at J 143
0.001 5 max eps*n^(1/4)*|V|/Q = 0.024297 at J 2
0.001 20 max eps*n^(1/4)*|V|/Q = 0.053017 at J 13
0.001 80 max eps*n^(1/4)*|V|/Q = 0.083064 at J 53
0.001 320 max eps*n^(1/4)*|V|/Q = 0.018486 at J 143
0.001 1280 max eps*n^(1/4)*|V|/Q = 3.0542e-5 at J 143
su (-1.792978726014330315577386 - 15.87649603359360754277782j) (-1.792978726014362599293182 - 15.87649603359364319841853j)
st (0.1510739181771451342017904 - 0.8323037803922179989705715j) (0.1510739181771451342017905 - 0.8323037803922179989705715j)
0.2 2.763927711224917786730078 2.763927711224917786730078
0.01 2.999191788978075467149651 2.999191788978075467149651
0.0001 2.999999917767719635948838 2.999999917767719635948838
3 0
10 0
200 0
10000 0
````

## ASSISTANT  2026-12-25T23:26:38

Every estimate holds with room to spare, and the dispersion relations check out. Before writing up, I'll repeat the prior-work search and look at the two theses the earlier search left unread.

### TOOL CALL WebSearch  2026-12-25T23:26:39

````
query:
pion form factor bootstrap large N kink sqrt(2/3) rho meson isolated analytic proof moment problem null constraints

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T23:26:39

````
query:
Francesco Sciotti PhD thesis positivity bounds large-N QCD pion scattering spin-one kink moment problem

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T23:26:40

````
query:
Beta function amplitude satellite terms single spin-one exchange gap crossing symmetric positivity large N pion "states at infinity" rho UV completion small Regge slope 2026

mode:
extended
````

### TOOL CALL Bash  2026-12-25T23:26:42

````
command:
cd /WORK; python3 -I /TOOLS/list_issues.py PC-4375; P="python3 -I /TOOLS/read_paper.py"; for q in "Lovelace" "m_{\\\\infty}" "exact gap" "isolated"; do echo "== $q"; $P 2612.41357 --grep "$q" | head -8 | cut -c1-350; done; $P 2203.11950 --grep "Lovelace" | head -5 | cut -c1-300; $P 2203.11950 --lines 1190-1225 | cut -c1-900 | grep -v ': *$'
````

### TOOL RESULT  2026-12-25T23:26:44

````
Web search results for query: "pion form factor bootstrap large N kink sqrt(2/3) rho meson isolated analytic proof moment problem null constraints"

Links: [{"title":"Bootstrapping Pion Form Factors at Large $N$","url":"https://arxiv.org/pdf/2606.19420"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10376822"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2203.11950"},{"title":"Gauge Theory Bootstrap: Pion amplitudes and low energy parameters","url":"https://arxiv.org/pdf/2403.10772"},{"title":"Bootstrapping Pions at Large $N$","url":"https://arxiv.org/pdf/2203.11950"},{"title":"link.springer.com","url":"https://link.springer.com/doi/10.1007/JHEP08(2022)151"},{"title":"link.springer.com","url":"https://link.springer.com/article/10.1007/JHEP08(2022)151"},{"title":"Bootstrapping gauge theories","url":"https://arxiv.org/html/2309.12402v3"},{"title":"Large $N$ hadron scattering bootstrap: massive pions and glueballs","url":"https://arxiv.org/pdf/2610.31578"},{"title":"Bootstrapping mesons at large $N$: Regge trajectory from spin-two maximization","url":"https://arxiv.org/pdf/2312.15013"}]

The search turned up related work on pion form factors and large-N bootstrap, but nothing that confirms a √(2/3) kink or an isolated analytic proof of it.

- **Pion form factor bootstrap at large N:** A paper titled "Bootstrapping Pion Form Factors at Large N" (arXiv 2606.19420) appears to be the closest match. Its introduction frames form factors of local gauge-invariant operators as the bridge between the hadronic bootstrap and the underlying gauge theory. The snippet I saw did not include the kink result, so I can't confirm it.
- **Rho meson and null constraints:** The 2022 paper "Bootstrapping Pions at Large N" (arXiv 2203.11950) has a section that adds the rho to the low-energy EFT, and its table of contents lists "New" sum rules and null constraints. This is the closest source for the null-constraint part of your query.
- **Chiral-limit assumption:** A later paper (arXiv 2610.31578) says the existing large-N pion analyses, including recent primal constructions and extensions to pion form factors, assume the chiral limit. That is relevant if the kink result depends on massless pions.
- **Not found:** No result mentioned √(2/3), a kink, or an isolated analytic proof. A targeted search on the arXiv abstract of 2606.19420 or a follow-up query on "pion form factor kink large N" would be the next step.


````

### TOOL RESULT  2026-12-25T23:26:44

````
Web search results for query: "Francesco Sciotti PhD thesis positivity bounds large-N QCD pion scattering spin-one kink moment problem"

Links: [{"title":"link.springer.com","url":"https://link.springer.com/article/10.1007/JHEP06(2023)094"},{"title":"ddd.uab.cat","url":"https://ddd.uab.cat/pub/tesis/2026/hdl_10803_697974/fs1de1.pdf"},{"title":"link.springer.com","url":"https://link.springer.com/10.1007/JHEP06(2023)094"},{"title":"Journal of High Energy Physics (Jun 2023)","url":"https://doaj.org/article/a922ba68e17249b1b93b97ac6141d4d6"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2211.12488"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2211.12488"},{"title":"Cornering large-N c QCD with positivity bounds","url":"https://libmast.utm.my/Record/doaj.art-a922ba68e17249b1b93b97ac6141d4d6"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2605.21582"},{"title":"cern 2843345","url":"https://ebusca.uv.mx/Record/cern-2843345"},{"title":"ebusca.uv.mx","url":"https://ebusca.uv.mx/Record/cern-2843345/Details"}]

The search found Francesco Sciotti's PhD thesis, but not any text about a spin-one kink or moment-problem analysis specifically.

- **The thesis:** A UAB repository record lists it as *Bootstrapping Large-Nc QCD and String Amplitudes*, submitted 5 June 2026, with Alex Pomarol as supervisor. The committee chair is Alexander Zhiboedov. The record says its first part uses dispersion relations and positivity bounds to constrain large-Nc QCD, and it includes six papers, three of which concern large-Nc QCD bootstrapping.
- **Related paper:** The main large-Nc positivity paper is "Cornering Large-Nc QCD with Positivity Bounds" by Fernandez, Pomarol, Riva and Sciotti, published in JHEP in 2023. It shows that the chiral Lagrangian coefficients can be written as sums over positive quantities that depend on the couplings and kinks of these boundaries. It also examines how vector meson dominance emerges from these bounds.
- **Other work:** A 2026 paper, "Multipositivity Constrains the Chiral Lagrangian," lists Sciotti as a co-author and derives new constraints on higher-point planar amplitudes in large-Nc QCD.

I couldn't confirm whether the thesis treats spin-one kinks or a moment problem explicitly. The thesis PDF is the place to check, since its table of contents was only partly visible in the results.


````

### TOOL RESULT  2026-12-25T23:26:45

````
Web search results for query: "Beta function amplitude satellite terms single spin-one exchange gap crossing symmetric positivity large N pion "states at infinity" rho UV completion small Regge slope 2026"

Links: [{"title":"Bounds on scattering amplitudes of non-identical scalar particles in 4d","url":"https://arxiv.org/pdf/2609.09282"},{"title":"(PDF) Positivity of the Veneziano amplitude in ten dimensions","url":"https://www.researchgate.net/publication/393788106_Positivity_of_the_Veneziano_amplitude_in_ten_dimensions"},{"title":"Positivity in Massive Spin-3/2 EFTs and the Planck-Suppressed Neighbourhood of Supergravity","url":"https://arxiv.org/pdf/2605.11072"},{"title":"Positivity Bounds for Massive Spin-1 and Spin-2 Fields","url":"https://arxiv.org/pdf/1804.10624"},{"title":"Positivity Bounds in 𝒩=1 Supersymmetry","url":"https://arxiv.org/html/2609.16924"},{"title":"The self-consistent rho: vector meson scattering at large N","url":"https://arxiv.org/pdf/2612.41357"},{"title":"Exact All-Level Positivity of the Bosonic Veneziano Amplitude","url":"https://arxiv.org/pdf/2608.25183"},{"title":"Positivity Bounds in mathcal N =1 Supersymmetry · Pith Review","url":"https://pith.science/paper/2609.16924"},{"title":"Positivity of the Veneziano Amplitude in Ten Dimensions","url":"https://arxiv.org/html/2502.20372"}]

The search didn't find a paper that matches the full query (beta-function amplitude, single spin-one exchange, large-N pion scattering, and a small Regge slope). It did turn up several closely related works.

- **Large-N rho scattering:** The most relevant hit is "The self-consistent rho," which extends the large-N QCD bootstrap to rho-meson scattering. It reports a strictly positive lower bound on the rho's cubic couplings, so the rho must exchange itself. It also says the rho and pion exchanges violate the required Regge behavior by themselves, which forces heavier states to appear (arXiv 2612.41357).
- **Beta-function positivity:** Several papers prove positivity of the Veneziano amplitude directly from its Euler beta-function form. One proves partial-wave positivity for D ≤ 10 (arXiv 2502.20372), and another extends this to all levels and spins for 3 < D ≤ 26 (arXiv 2608.25183).
- **Large-N pion bootstrap:** A cluster of recent papers covers this area, including Rastelli's "Bootstrapping Pion Form Factors at Large N" (arXiv 2606.19420) and Vichi's "Primal Bootstrap for Pion Scattering at Large-Nc" (arXiv 2606.14676). I did not open either, so I can't confirm their results.

I did not find a source that addresses the specific "states at infinity" or small-Regge-slope question. A more targeted search would likely be needed for that.


````

### TOOL RESULT  2026-12-25T23:26:46

````
0 issue(s) name PC-4375
== Lovelace
== m_{\\infty}
== exact gap
== isolated
   47: One structural difference is that the large $N$ equations are homogeneous in the spectral densities, whereas in a CFT the identity operator fixes the normalization of the OPE coefficients. As a consequence, in the large $N$ bootstrap only ratios of couplings can be bounded. Physical expectations, ho
  120: All our bounds concern couplings normalized by a positive sum rule $g_{1}$, to which every exchanged state contributes, with the sole exception of the massless pion, whose pole drops out in the forward limit. The sum rule is a sum of forward dispersion integrals, with the sign of the rho contributio
  913: In this formulation, we are free to move the states $X$ between the left- and right-hand sides. By leaving it in the left-hand side, we can derive bounds on its couplings $\lambda^{2}_{X}$ within our system. Moving it to the right-hand side we include the presence of the state $X$ within our assumpt
 1025: Adding many parity-odd states below threshold makes it hard to find a functional. Under very conservative assumptions, no functional exists other than the trivial one, in which all the null constraints have vanishing coefficients. This phenomenon is not new: in the conformal bootstrap in two dimensi
 1028: In experimental real-world QCD, the first excitations of the pion and the rho, respectively the $\pi(1300)$ and the $\rho(1450)$, together with their isoscalar partners, are also observed to lie below threshold. This is presumably due to finite-$N$ corrections. Parity-odd states of spin two or highe
 1279: In pion scattering at large $N$ the same bound is satisfied by the exchange of a $0^{++}$ scalar, which does not grow with $s$ Albert and Rastelli (2022) , and in vector meson scattering with a Regge bound of order $s^{2}$ it is satisfied by scalar and vector exchanges Bertucci et al. (2024) . Here 
 1733: So far, two classes of observables have been used, here and in the literature. The first contains the low-energy coefficients Caron-Huot and Van Duong (2021) , such as the normalization $g_{1}$ of section 5.6 , or more generally the arcs Bellazzini et al. (2021) , whose kernels are smooth functions 
 1751: We can therefore cut and slice the measures as we please, and look for bounds on any combination of the resulting observables. Each choice probes a different aspect of the spectral density, and together they give access to its shape well beyond its low moments and its isolated poles.
  352: ### 2.5 An example: The Lovelace-Shapiro amplitude
  354: A remarkable function that obeys all of our assumptions for $M(s,u)$ at large $N$ is the Lovelace-Shapiro amplitude [ 106 , 107 ] (see [ 108 ] for a recent discussion),
 1008: Figure 9 : Experimental points for real-world QCD (table 1 ) with their uncertainties compared to the exclusion plot at Mandelstam order $n=15$. They all lie relatively close to the Skyrme line connecting the origin to the kink. The red dot marks the position of the Lovelace-Shapiro amplitude
 1012: #### 4.4.4 The Lovelace-Shapiro amplitude
 1014: The Lovelace-Shapiro amplitude ( 22 ) was an explicit example of a theory satisfying all of our assumptions, so it better be allowed by our bounds. We can compute its position in the space of couplings $(\tilde{g}_{2}^{\prime},\tilde{g}_{2})$ as a consistency check. From ( 22 ) we extract
 1190: Compared to ( 54 ), in this bootstrap equation the heavy states consist of the isolated $\vec{v}_{\rho}$ and the continuum $\vec{v}_{\text{HE}}$. So we can construct the new exclusion plot by following the same program from section 4.2 with the positivity condition (step 2) updated to
 1192: $\vec{\alpha}\cdot\vec{v}_{\rho}\geq 0\,,\qquad\vec{\alpha}\cdot\vec{v}_{\text{HE}}\left(m^{2},J\right)\geq 0\quad\forall J,\,m\geq M^{\prime}\,,$
 1194: (93)
 1196: for fixed values of $M^{\prime}$ and $m_{\rho}$.
 1198: Out of the two mass scales of this problem, only the ratio $M^{\prime}/m_
[... 4501 more characters cut ...]
````

## ASSISTANT  2026-12-25T23:26:49

The thesis PDF is public, so I'll download it as data and search its text for this kink.

### TOOL CALL Bash  2026-12-25T23:26:51

````
command:
cd /WORK; mkdir -p dl/thesis; timeout 90 curl -sL -A "Mozilla/5.0 (compatible; generic-research-client)" -o dl/thesis/fs.pdf "https://ddd.uab.cat/pub/tesis/2026/hdl_10803_697974/fs1de1.pdf"; ls -la dl/thesis; file dl/thesis/fs.pdf | cut -c1-120; which pdftotext mutool qpdf gs; python3 -I -c "
for m in ('fitz','pypdf','PyPDF2','pdfminer','pdfplumber'):
    try: __import__(m); print('have',m)
    except Exception: pass"
````

### TOOL CALL Bash  2026-12-25T23:26:52

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 2608.25183 | sed -n '8,40p' | cut -c1-900; $P 2203.11950 --grep "m_{\\\\infty}" | head -12 | cut -c1-500; $P 2612.41357 --lines 1425-1460 | grep -v ': *$' | cut -c1-700
````

### TOOL RESULT  2026-12-25T23:26:54

````
total 13600
drwxrwxr-x 2 user user     4096 Dec 25 23:26 .
drwxrwxr-x 4 user user     4096 Dec 25 23:26 ..
-rw-rw-r-- 1 user user 13917258 Dec 25 23:26 fs.pdf
dl/thesis/fs.pdf: PDF document, version 1.7 (zip deflate encoded)
/usr/bin/gs
````

### TOOL RESULT  2026-12-25T23:26:54

````
Tree-level partial-wave unitarity of the open bosonic Veneziano amplitude follows indirectly from the no-ghost theorem, but a direct proof from the beta function has been missing at the critical dimension. We prove nonnegativity at every mass level and spin throughout the sharp range 3 < D <= 26, using a Bessel recurrence that reduces the infinite sign problem to a manifestly positive bulk and a finite exact boundary.

Full text source: arxiv html

section headings:
   11: # Exact All-Level Positivity of the Bosonic Veneziano Amplitude
   27: ###### Abstract
   36: ### Introduction.
  489: ### Discussion.
  512: ### Acknowledgements.
  516: ## References
 1004: ## SI Physical residue and central factorials
 1055: ###### Lemma 1 (Central-factorial generating function) .
 1065: ###### Proof.
 1087: ## SII Exact Gegenbauer–Bessel reduction
 1143: ## SIII Conjugated Bessel equation and recurrence
 1209: ###### Proposition 2 (Triangular recurrence) .
 1234: ###### Proof.
 1248: ## SIV Manifestly positive bulk
 1276: ## SV First-exit identity and exact boundary certificate
 1299: ###### Lemma 3 (First-exit identity) .
 1307: ###### Proof.
 1343: ###### Proposition 4 (Finite boundary certificate) .
 1361: ###### Proof.
 1383: ## SVI The six exceptional trajectories
 1449: ## SVII Positive dimension descent and sharpness
 1451: ###### Lemma 5 (Positive Gegenbauer connection) .
 1465: ###### Proof.
 1425: #### 6.4.3 The tower at infinity: the softened Higgs model
 1427: The non-Abelian Higgs model thus removes the growth of order $s$ at fixed angle, but not at fixed $t$, which is what our Regge bound concerns. The rho with $\lambda_{\rho\rho\rho}^{(2)}=0$, the contact term ( 88 ) and the scalar is marginally excluded. The situation is that of the rho between pions (section 6.3 ), and the remedy is the same. We multiply the whole amplitude by a factor symmetric in $s$ and $t$,
 1429: $\mathcal{M}_{\text{softened}}(1^{\lambda_{1}},2^{\lambda_{2}},3^{\lambda_{3}},4^{\lambda_{4}})=\frac{M_{\infty}^{4}}{(M_{\infty}^{2}-s)(M_{\infty}^{2}-t)}\mathcal{M}(1^{\lambda_{1}},2^{\lambda_{2}},3^{\lambda_{3}},4^{\lambda_{4}})\bigg|_{\rho,\varphi}\,,$
 1431: (95)
 1433: where $\mathcal{M}(1^{\lambda_{1}},2^{\lambda_{2}},3^{\lambda_{3}},4^{\lambda_{4}})|_{\rho,\varphi}$ is the amplitude of the non-Abelian Higgs model above, with $(\lambda_{\rho\rho\rho}^{(1)},\lambda_{\rho\rho\rho}^{(2)})=(g,0)$, $C_{0}=-\frac{g^{2}}{4}$, and a scalar of mass $M_{\varphi}$ with couplings $(c_{\varphi}^{(1)},c_{\varphi}^{(2)})=(m_{\rho}g/2,0)$. All the physical amplitudes computed from ( 95 ) satisfy the Regge bound ( 78 ).
 1435: Positivity has to be checked at each pole in $s$: at $m_{\rho}^{2}$, at $M_{\varphi}^{2}$ and at $M_{\infty}^{2}$. At the first two, the residue of ( 95 ) is the residue of $\mathcal{M}|_{\rho,\varphi}$ multiplied by $M_{\infty}^{4}/\big((M_{\infty}^{2}-s)(M_{\infty}^{2}-t)\big)$, which tends to one when $M_{\infty}\to\infty$ at fixed $t$. In this limit the two poles are the exchanges of a vector with the couplings $(g,0)$ and of a scalar with the coupling $m_{\rho}g/2$. Both are admissible, since their couplings are real. At finite $M_{\infty}$ the factor depends on $t$, and it adds to each pole states of higher spin and of the same mass, with coefficients of order $m_{\rho}^{2}/M_{\
 1437: The poles at $s=M_{\infty}^{2}$ are the tower at infinity. Their residue is given by $R(t)=M_{\infty}^{4}\,\mathcal{M}|_{\rho,\varphi}(M_{\infty}^{2},t)/(M_{\infty}^{2}-t)$. In the normalization of ( 83 ), $R(t)/M_{\infty}^{4}$ tends at fixed $t$ to the pole term of ( 94 ); the constant term is absent, because the scalar is now one of the explicit states. The dispersion relations with more than one subtraction receive from the tower contributions that vanish as inverse powers of $M_{\infty}^{2}$. In the limit, therefore, the tower enters our constraints only through ( 84 ), with
 1439: $w(\vec{b})=\frac{g^{2}}{\pi}\,v_{\lambda_{1}}v_{\lambda_{2}}\,K_{0}(m_{
[... 2153 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:27:00

````
command:
cd /WORK; date -u; (timeout 100 gs -q -dSAFER -dBATCH -dNOPAUSE -sDEVICE=txtwrite -o dl/thesis/fs.txt dl/thesis/fs.pdf 2>/dev/null & timeout 60 gs -q -dSAFER -dBATCH -dNOPAUSE -sDEVICE=txtwrite -o dl/slides/r.txt dl/slides/r.pdf 2>/dev/null & wait); wc dl/thesis/fs.txt dl/slides/r.txt; head -c 1500 dl/thesis/fs.txt | tr -s ' \n' ; grep -n -i -E "moment problem|indetermin|determinate|Carleman|Christoffel|form factor.*kink|single spin-1|K0\(|isolated" dl/thesis/fs.txt | tr -s ' ' | cut -c1-220 | head -40; echo ----; grep -n -i -E "form factor|kink|isolated|infinity" dl/slides/r.txt | tr -s ' ' | cut -c1-200 | head -20
````

### TOOL CALL WebSearch  2026-12-25T23:27:00

````
query:
Piazza PhD thesis 2026 large N QCD bootstrap pions form factors mesons S-matrix bootstrap thesis

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T23:27:01

````
query:
github.io OR Zenodo 2026 "pion form factor" bootstrap "sqrt(2/3)" OR "√(2/3)" rho kink convergence proof Stieltjes moment (n!)^2 Christoffel function

mode:
standard
````

### TOOL RESULT  2026-12-25T23:27:07

````
Fri Dec 25 23:27:00 UTC 2026
   **** Error: Invalid (0 scaling) text matrix for Tm ****
               Output may be incorrect.
   **** Error: Invalid (0 scaling) text matrix for Tm ****
               Output may be incorrect.
   **** Error: Invalid (0 scaling) text matrix for Tm ****
               Output may be incorrect.
   7700   81643  987493 dl/thesis/fs.txt
    421    2548   32130 dl/slides/r.txt
   8121   84191 1019623 total
 Bootstrapping Large-Nc QCD and String Amplitudes
 Francesco Sciotti
 ADVERTIMENT. Lʼaccés als continguts dʼaquesta tesi queda condicionat a lʼacceptació de les condicions dʼús 
 establertes per la següent llicència Creative Commons: https://creativecommons.org/licenses/?lang=ca
 ADVERTENCIA. El acceso a los contenidos de esta tesis queda condicionado a la aceptación de las condiciones de 
 uso establecidas por la siguiente licencia Creative Commons: https://creativecommons.org/licenses/?
 lang=es
 WARNING.Theaccesstothecontents of this doctoral thesis it is limited to the acceptance of the use conditions set
 by the following Creative Commons license: https://creativecommons.org/licenses/?lang=en
 Bootstrapping Large-N QCD and String Amplitudes
 c
 Athesis presented for the degree of Doctor in Physics by:
 Francesco Sciotti
 Supervisor: Alex Pomarol Clotet
 Tutor: Alex Pomarol Clotet
 July 2026
 COMMITTEEMEMBERSHIP
 Title: Bootstrapping Large-N QCD and String Amplitudes
 c
 Author: Francesco Sciotti
 Date Submitted: 5th June 2026
 Committee Chairgrep: dl/thesis/fs.txt: binary file matches
312: on EFTs. These novel constraints were casted as a moment problem [38], a language which
355: rather than an isolated solution. This circle of ideas was revived, with the tools of the modern
634: dimensional moment problem, we proved that it collapses onto a known ultraviolet completion,
----
2: Part I: Overview and Form Factors 
4: YITP & SCGP, Stony Brook Bootstrapping Pion Form Factors at Large 
56: Form factor bootstrap 
184: Numerically stable kink at a special value of M 
188: Bootstrap solution at the f kink exhibits one full Regge trajectory. 
196:which further satisfy the new assumptions. Assuming, ﬁrst, isolated rho and f2 states (with
199:unﬁxed but positive couplings) below the cuto! M → 4.748m at the kink of ﬁgure 5
215: 0.4 f2 kink
216: old kink TEK lattice
230:cuto! m ↑ m as in [2]. Orange region: cuto! m ↑ M at the kink of ﬁgure 5, and isolated
234:region but with on-shell couplings (˜g ,g˜ ) ﬁxed from the kink in ﬁgure 7. Dashed black
243:(stretching from the top-right corner to the kink discussed in [2]) is the only bound that
270: Large N form factor bootstrap ⟵ Rest of this talk
273: Large N Form Factor Bootstrap
278: We can however incorporate form factors of gauge invariant local operators
402: Fixing f / N to the large N lattice value, we force a backreaction of the form factor
````

### TOOL RESULT  2026-12-25T23:27:11

````
Web search results for query: "Piazza PhD thesis 2026 large N QCD bootstrap pions form factors mesons S-matrix bootstrap thesis"

Links: [{"title":"Bootstrapping gauge theories","url":"https://arxiv.org/html/2309.12402v3"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2309.12402v3"},{"title":"link.springer.com","url":"https://link.springer.com/article/10.1007/JHEP08(2022)151"},{"title":"Gauge Theory Bootstrap:","url":"https://arxiv.org/html/2403.10772v4"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1409.5149"},{"title":"link.springer.com","url":"https://link.springer.com/doi/10.1007/JHEP08(2022)151"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1409.5149v6"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2309.12402"},{"title":"Bootstrapping gauge theories","url":"https://arxiv.org/pdf/2309.12402"},{"title":"Gauge Theory Bootstrap:","url":"https://arxiv.org/html/2403.10772v3"}]

I couldn't find a 2026 PhD thesis by Piazza in these results. The search turned up related papers on the same topic, which may be useful background.

- **Gauge Theory Bootstrap (arXiv 2309.12402, "Bootstrapping gauge theories"):** This paper proposes a bootstrap method for the S-matrix of pseudo-Goldstone bosons (pions), using the form-factor bootstrap from Karateev, Kuhn and Penedones. It matches low-energy chiral perturbation theory, the S-matrix and form-factor bootstrap at intermediate energies, and perturbative QCD at high energies. The gauge theory bootstrap matches those functions across different scales.
- **Albert and Rastelli, "Bootstrapping pions at large N" (JHEP 08 (2022) 151):** This paper revisits the large-N QCD problem from a bootstrap perspective. Its exclusion plots show a sharp kink, raising the tantalizing scenario that large N QCD may sit at this kink.
- **Bochicchio (arXiv 1409.5149):** This work gives an asymptotic solution of large-N QCD using glueball and meson propagators, and it discusses the pion form factor and vector dominance.

If you're looking for the Piazza thesis specifically, try a university repository search by author name, or check arXiv for a 2026 posting.


````

### TOOL RESULT  2026-12-25T23:27:13

````
Web search results for query: "github.io OR Zenodo 2026 "pion form factor" bootstrap "sqrt(2/3)" OR "√(2/3)" rho kink convergence proof Stieltjes moment (n!)^2 Christoffel function"

Links: [{"title":"Bootstrapping Pion Form Factors at Large $N$","url":"https://arxiv.org/pdf/2606.19420"},{"title":"Gauge Theory Bootstrap:","url":"https://arxiv.org/html/2403.10772v3"},{"title":"indico.global","url":"https://indico.global/event/16114/contributions/162740/attachments/74824/145173/Rastelli.pdf"},{"title":"Bootstrapping Pions at Large $N$. Part II: Background Gauge Fields and the Chiral Anomaly","url":"https://arxiv.org/pdf/2307.01246"},{"title":"Bootstrapping Pions at Large $N$","url":"https://arxiv.org/pdf/2203.11950"},{"title":"A Simple Parametrisation of the Pion Form Factor","url":"https://arxiv.org/html/2410.13764v1"},{"title":"Large $N$ hadron scattering bootstrap: massive pions and glueballs","url":"https://arxiv.org/pdf/2610.31578"},{"title":"3gs1 8s82","url":"https://journals.aps.org/prd/pdf/10.1103/3gs1-8s82"},{"title":"Bootstrapping leading hadronic muon anomaly","url":"https://arxiv.org/html/2412.00187v2"},{"title":"Bootstrapping High-Energy Observables","url":"https://arxiv.org/pdf/2311.03451"}]

I ran one search, but I shortened your query to a few keywords because the boolean string and the exact-phrase terms (`sqrt(2/3)`, `(n!)^2`, Christoffel function) are unlikely to match anything useful. Nothing I found addresses a convergence proof for the rho kink with a Stieltjes moment or Christoffel-function argument, and I didn't find any Zenodo or github.io hits.

The closest material is:

- **arXiv 2606.19420** (Bootstrapping Pion Form Factors at Large N) reports that the kink moves and converges as the cutoff goes to infinity, and that a family of allowed solutions tends to a single rho amplitude in that limit. It also notes that convergence in the number of included terms is slow.
- **arXiv 2606.19420** cites an earlier case where the numerical kink was later shown analytically to descend onto a spin-one amplitude, and says a similar argument should be repeated for the current case. That analytic argument is the kind of proof you're after, but the paper treats it as future work.
- **arXiv 2203.11950** (Bootstrapping Pions at Large N) identifies the kink with a plateau in the rho-coupling plot, and says the kink is well described by a UV completion of the rho with a subtraction at infinity.
- **Rastelli's Bootstrap 2026 talk slides** present a large-N form factor bootstrap with a numerically stable kink, but the slides are not a written proof.

I didn't find any source containing a sqrt(2/3) normalisation or a Stieltjes moment or (n!)^2 argument. If you need that specific proof, a follow-up search on the arXiv listing for the 2606.19420 authors or its references would be the next step.


````

### TOOL CALL Bash  2026-12-25T23:27:15

````
command:
cd /WORK; grep -a -n -i -E "moment problem|indeterminate|K0|form factor|exact gap|Lovelace" dl/thesis/fs.txt | tr -s ' ' | cut -c1-170 | head -40; echo; sed -n 184,240p dl/slides/r.txt | tr -s ' ' | cut -c1-160 | head -40
````

### TOOL RESULT  2026-12-25T23:27:15

````
312: on EFTs. These novel constraints were casted as a moment problem [38], a language which
634: dimensional moment problem, we proved that it collapses onto a known ultraviolet completion,
641: well behaved (unitary, crossing etc..) amplitude which lives around this region is the LovelaceŰ
644: amplitude actually saturates it or not. LovelaceŰShapiro is therefore the most extremal solution
669: between. Whether any point on the curve corresponds to a known theory like the LovelaceŰ
1098: allowed region turned out, once the right one-dimensional moment problem was identiĄed, to
1194: and couplings extractable from a moment problem but the spins not. In [8] we construct a new
1341: [70] C. Lovelace, A novel application of Regge trajectories, Phys. Lett. B 28 (1968) 264.
1415: less) deformations of the Lovelace-Shapiro and Coon UV-complete amplitudes, and show
1452: of the Lovelace-Shapiro amplitude [20, 21] and the Coon amplitude [22] in which the spin-0
1491: Lovelace-Shapiro and Coon amplitudes (Appendix D and Appendix E respectively).
1967: 2.3.5 The Lovelace-Shapiro and Coon amplitude
1968: There are other four-pion amplitudes mediated by higher-spin states: the Lovelace-Shapiro [20,
2022: brown and yellow dot correspond to the Lovelace-Shapiro amplitude with and without scalars
2122: as a 1D moment problem. Indeed, the kink is positioned at the maximum value of g˜ along
2158: the kink position translates into a 1-dimensional moment problem:
2273: amplitude that lies on the RHS of this line. This is the Lovelace-Shapiro amplitude in which
2279: Lovelace-Shapiro model. It slightly improves Eq. (48) but only close to the Lovelace-Shapiro
2286: values (q ≃ 1). It could be interesting to know if there is another deformation of the Lovelace-
2288: the full Lovelace-Shapiro and Coon amplitudes (with C = 1) without subtracting the scalar
2530: line cannot be the true boundary since the Lovelace-Sphapiro model with J > 0 states lies
2554: Lovelace-Shapiro amplitude without scalars, and the diamonds to the QCD experimental values.
2580: with the Lovelace-Shapiro model without scalars Eq. (113) (shown by dots) that lies between
2714: predictions from the Lovelace-Shapiro amplitude (yellow dot), that lies – again – outside of the
2786: null constraints analytically, by translating them into a 1D moment problem, and shown that
2789: eludes analytic methods: here we have found that the scalar-subtracted Lovelace-Shapiro (and
2792: gests that possibly another deformation of the Lovelace-Shapiro amplitude exists which better
2828: understand if the Lovelace-Shapiro amplitude (with subtracted scalars, or scalars and vectors)
2940: the second kind. The (Stieltjes) moment problem associated with Eq. (42) is indeterminate, in
3154: D TheLovelace-Shapiro amplitude
3155: The Lovelace-Shapiro (LS) amplitude for the scattering of four pions is deﬁned as [20, 21]
3234: The Lovelace-Shapiro amplitude presented in Appendix D can be generalized to a larger class
3260: version of Lovelace-Shapiro amplitude together with Sukhatme and Tran Thanh Van in [22].
3305: amplitude approaches the J > 0 Lovelace-Shapiro model, while for q → 1, the Coon amplitude
3308: D=4dimensions. Our result agrees with the results of Coon and Yu [57], who considered the Lovelace-Shapiro
3341: [20] C. Lovelace, Phys. Lett. B 28, 264 (1968).
4827: tor is exchanged, as well as the stringy Lovelace-Shapiro In nonplanar amplitudes, additional channels and multi-
5211: <latexit sha1_base64="V+BeRBfHnADDG5itzD7fLtELWIE=">AAAB+HicdVDLSgMxFM34rPXRUZdugkVwNWSKrS24KLhxWcE+oC0lk6ZtaCYzJHfEOvRL3LhQxK2f4s6/MX0IKnrgcg/n3EtuThBLYYCQD2dldW19
6117: <latexit sha1_base64="/x8EMp6ufFim7M5CGQZMVyKtyww=">AAACA3icbVDLSsNAFJ3UV62vqDvdBIsgKCURqS6LblxWsA9oYplMb9qhk0mcmRRKCLjxV9y4UMStP+HOv3Fas9DWA5d7OOdeZu7xY0alsu0vo7Cw
6189: <latexit sha1_base64="2zRk1MZyvCQpkcU6cL9ylO1uedw=">AAAB6nicbVDLTgJBEOzFF+IL9ehlIjHxRHaJryPRi0eM8khgQ2aHBibMzq4zsyZkwyd48aAxXv0ib/6NA+xBwUo6qV
[... 1307 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:28:48

````
command:
cd /WORK; cat >> notes.md <<'E'
## 00:30 prior search repeated: theses (Sciotti UAB 2026 read by word search: only reprint of 2211.12488), Rastelli slides: no proof. Certs built out/cert (n_max 2..8, X0=4,1e4), exact. Now writing verify.py, proof.md.
- Finite gap bound: Phi(x,J)>= -K_N/x, K_N=max_y(E(y)-pi(y)^2) => c/g<=1/(1+2L/(1+K/X0)), b2^2<=2c/g+2/X0^2. b1: |b1-b2|<=2 sqrt((eta+sqrt2/X0)/Vup).
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the isolated-rho kink of the large-N pion form factor bootstrap.
Run: python3 -I verify.py   (standard library and mpmath). Units m_rho = 1, x = mass^2, Z = J(J+1), y = Z/x."""
import json, os, random, sys, time
from fractions import Fraction as F
from math import comb, factorial
import mpmath as mp
sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time(); results = {}

def report(n, ok, text):
    results[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}   [{time.time()-T0:.0f}s]", flush=True)

def C(J, q):
    """P_J(1+2X) = sum_q C(J,q) X^q"""
    Z = J*(J+1); r = 1
    for i in range(q): r *= Z-i*(i+1)
    return F(r, factorial(q)**2)

# ---------------------------------------------------------------- exact linear algebra
def solve(A, b):
    n = len(A); M = [list(map(F, A[i]))+[F(b[i])] for i in range(n)]
    for i in range(n):
        p = next(r for r in range(i, n) if M[r][i] != 0); M[i], M[p] = M[p], M[i]
        iv = 1/M[i][i]; M[i] = [v*iv for v in M[i]]
        for r in range(n):
            if r != i and M[r][i] != 0:
                f = M[r][i]; M[r] = [u-f*v for u, v in zip(M[r], M[i])]
    return [M[i][n] for i in range(n)]

def christoffel(N):
    """lambda_N = 1/(H^-1)_00 and the minimising polynomial pi, H_ij=((i+j)!)^2"""
    H = [[factorial(i+j)**2 for j in range(N+1)] for i in range(N+1)]
    v = solve(H, [1]+[0]*N)
    return 1/v[0], [a/v[0] for a in v]

def pmul(a, b):
    r = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i+j] += x*y
    return r

def pval(p, y):
    r = 0
    for c in reversed(p): r = r*y+c
    return r

LAM = [christoffel(N) for N in range(0, 26)]
mpq = lambda f: mp.mpf(f.numerator)/f.denominator
Vlim = lambda nmax: mp.sqrt(2/(3-2*mpq(LAM[(nmax-1)//2][0])))

# ================================================================ CLAIM 1 (upper bound, every gap)
def Phi(N, x, J):
    """1 - sum_q r_q (combination of null constraints), the dual functional on a heavy state"""
    lam, pi = LAM[N]; r = [-c for c in pmul(pi, pi)]; r[0] += 1
    Z = J*(J+1); s = F(1)
    if N >= 1: s -= r[1]*F(Z-2*(1-(-1)**J))/x
    for q in range(2, 2*N+1): s -= r[q]*factorial(q)**2*(C(J, q)-Z)/x**q
    return s

def K_const(N):
    """rational upper bound of max_{y>=0} E(y)-pi(y)^2, from E - pi^2 on a grid plus a derivative allowance"""
    lam, pi = LAM[N]; p2 = pmul(pi, pi); r = [-c for c in p2]; r[0] += 1
    E = [F(0)]*(2*N+1); E[0] += 4*abs(r[1])
    for q in range(2, 2*N+1):
        E[q-1] += abs(r[q])*F(q**3-q, 3); E[1] += abs(r[q])*factorial(q)**2
    d = [a-b for a, b in zip(E, p2)]                     # leading coefficient negative
    Y = 1+max(abs(c/d[-1]) for c in d[:-1])              # Cauchy bound: d<0 beyond Y
    dd = [k*c for k, c in enumerate(d)][1:]
    # maximum at a critical point: use real roots of d' in high precision, then add 1
    mp.mp.dps = 60
    if len(dd) > 1:
        rts = mp.polyroots([mpq(c) for c in reversed(dd)], maxsteps=2000, extraprec=2000)
    else: rts = []
    best = max([d[0]]+[pval(d, F(str(mp.nstr(mp.re(z), 40)))) for z in rts if mp.re(z) > 0 and abs(mp.im(z)) < mp.mpf(10)**-20])
    return best+1, d, Y

def claim1():
    ok = True; rnd = random.Random(7); out = []
    for N in range(1, 7):
        lam, pi = LAM[N]; r = [-c for c in pmul(pi, pi)]; r[0] += 1
        ok &= r[0] == 0 and sum(r[q]*factorial(q)**2 for q in range(1, 2*N+1)) == 1-lam     # value of the functional
        # the functional of Phi on the rho column gives exactly 2(1-lambda) for the heavy side
        rho = r[1]*F(2-4)+sum(r[q]*factorial(q)**2*(C(1, q)-2) for q in range(2, 2*N+1))
        ok &= rho == -2*(1-lam)
        K, d, Y = K_const(N)
        for _ in range(1500):
            J = rnd.choice([1, 2, 3, 4, 5, 7, 10, 20, 50, 300, 10**4, 10**9])+rnd.randrange(2)
            x = F(rnd.choice([1, 2, 10, 1000]))+F(rnd.randrange(10**6), 10**6)
            if rnd.random() < .6: x = max(F(1), F(J*(J+1))/F(rnd.randrange(1, 10**6), 10**rnd.randrange(3, 6)))
            ok &= Phi(N, x, J) >= -K/x
        out.append(f"n_max={2*N+1},{2*N+2}: lambda={mp.nstr(mpq(lam),8)} V={mp.nstr(Vlim(2*N+1),10)} K<={mp.nstr(mpq(K),4)}")
    ok &= christoffel(0)[0] == 1
    # negative control: a functional that uses a wrong first moment must be violated
    lam, pi = LAM[2]
    ctrl = min(pval(pmul(pi, pi), F(k, 100))-F(1, 50)*F(k, 100) for k in range(1, 3000)) < 0
    for o in out: print('   ', o)
    report(1, ok and ctrl, "dual functional: heavy states obey Phi >= -K/x, so b2^2 <= 2/(3-2 lambda_N) + O(1/M'^2)")

# ================================================================ CLAIM 2 (lambda_N -> 0 with a rate)
def claim2():
    mp.mp.dps = 40; ok = True
    # law of a product of two exponentials: moments (q!)^2 of 2 K0(2 sqrt y)
    for q in range(4):
        v = mp.quad(lambda t: 4*t*mp.besselk(0, 2*t)*t**(2*q), [0, .5, 1, 2, 4, 8, 16, 40])
        ok &= abs(v-factorial(q)**2) < 1e-12*factorial(q)**2
    # K0(x) sinh x < sqrt(pi)/2 on a grid (the proof is analytic)
    S = max(mp.besselk(0, x)*mp.sinh(x) for x in [mp.mpf(k)/50 for k in range(1, 2000)]); ok &= S < mp.sqrt(mp.pi)/2
    # weight pi x/sinh(pi x): int x^{2k} w dx = (pi/2) m_k with m_k rational. Christoffel number at 0 must be (pi/2)/sum 1/(2k+1)
    def m(k): return (4**(k+1)-1)*abs(bern(2*k+2))*F(1, k+1)*F(2, 1)/F(4**0)/F(2)*F(2)/F(1)
    B = [F(1)]
    for n in range(1, 64): B.append(-sum(comb(n+1, j)*B[j] for j in range(n))/(n+1))
    # int_R x^{2k} pi x/sinh(pi x) dx = (2^{2k+2}-1)|B_{2k+2}| pi/(2k+2) * ... fixed by quadrature below
    mk = [F(4**(k+1)-1)*abs(B[2*k+2])/F(k+1)*2 for k in range(0, 30)]
    norm = mk[0]
    for k in range(4):
        v = mp.quad(lambda x: x**(2*k)*mp.pi*x/mp.sinh(mp.pi*x) if x else mp.mpf(k == 0), [0, 1, 2, 4, 8, 20])*2
        ratio = v/(mp.pi/2)/mpq(mk[k]/norm); ok &= abs(ratio*4**k-1) < 1e-12 or abs(ratio-1) < 1e-12
        if k == 1: scale = 1 if abs(ratio-1) < 1e-12 else 4
    mk = [a/norm/F(scale)**k for k, a in enumerate(mk)]
    for N in range(0, 13):
        v = solve([[mk[i+j] for j in range(N+1)] for i in range(N+1)], [1]+[0]*N)
        ok &= v[0] == sum(F(1, 2*k+1) for k in range(N+1))
    tab = []
    for N in range(0, 26):
        s = sum(F(1, 2*k+1) for k in range(N+1)); lam = mpq(LAM[N][0])
        ok &= lam <= mp.pi**2.5/8/mpq(s)
        ok &= N == 0 or LAM[N][0] < LAM[N-1][0]
        if N in (1, 5, 10, 25): tab.append(f"N={N}: {mp.nstr(lam,6)} <= {mp.nstr(mp.pi**2.5/8/mpq(s),6)}")
    print('    lambda_N against its bound:', ', '.join(tab))
    report(2, ok, "lambda_N <= (pi^{5/2}/8)/sum_{k<=N} 1/(2k+1) -> 0, so V(n_max) decreases to sqrt(2/3)")

# ================================================================ CLAIMS 3 and 4 (exact spectra with an exact gap)
def moments_table(states, nmax):
    """S[n][q], T[n][q] = sum w C(J,q) x^(1-n), without and with (-1)^J"""
    S = {n: [F(0)]*(n+1) for n in range(2, nmax+1)}; T = {n: [F(0)]*(n+1) for n in range(2, nmax+1)}
    for x, J, w in states:
        c = [C(J, q) for q in range(nmax+1)]; ix = 1/x; pw = ix
        for n in range(2, nmax+1):
            for q in range(n+1):
                v = w*c[q]*pw; S[n][q] += v; T[n][q] += -v if J % 2 else v
            pw *= ix
    return S, T

def all_constraints_hold(states, nmax):
    S, T = moments_table(states, nmax); cnt = 0
    for n in range(2, nmax+1):
        m = lambda a, b: S[n][b] if a >= 1 else S[n][0]      # m_{0n} := m_{n0} (s-u symmetry)
        for a in range(1, n):
            cnt += 1
            if m(a, n-a) != m(n-a, a): return False, cnt
        # coefficient of s^k t^(n-k), k>=1, of M(s,-s-t)
        for k in range(1, n+1):
            left = sum(m(a, n-a)*(-1)**(n-a)*comb(n-a, k-a) for a in range(0, k+1))
            # x^2 P_J(1+2t/x)[1/(x-s)+1/(x+s+t)]
            right = T[n][n-k]+sum(T[n][i]*(-1)**(n-i)*comb(n-i, k) for i in range(0, n-k+1))
            cnt += 1
            if left != right: return False, cnt
    return True, cnt

def claims34():
    ok3 = ok4 = True; mp.mp.dps = 40; ctrl = True
    files = sorted(f for f in os.listdir(os.path.join(HERE, 'cert')) if f.endswith('.json')); seen = set()
    for f in files:
        d = json.load(open(os.path.join(HERE, 'cert', f))); nmax = d['n_max']; X0 = F(d['gap_mass_squared'])
        st = [(F(a), int(b), F(c)) for a, b, c in d['states_mass2_spin_weight']]
        good = min(x for x, _, _ in st) >= X0 and min(w for _, _, w in st) >= 0
        full = [(F(1), 1, F(d['rho_weight']))]+st
        h, cnt = all_constraints_hold(full, nmax); good &= h
        g10 = sum(w for _, _, w in full); b2 = mp.sqrt(2/mpq(g10)); lim = Vlim(nmax)
        good &= lim-mp.mpf(10)**-12 < b2 <= lim+mp.mpf(10)**-12 + mp.mpf(1)/mpq(X0)
        # form factor: g^2/2 = 1, f = 1 for the rho, f = 0 for the heavy spin-one states
        g = mp.sqrt(2); b1t = g/mp.sqrt(mpq(g10)); b2t = g/mp.sqrt(mpq(g10)); ok4 &= abs(b1t-lim) < 1e-12 and abs(b2t-lim) < 1e-12
        ok3 &= good; seen.add((nmax, str(X0)))
        print(f"    n_max={nmax} M'^2={X0}: {len(st)} states, {cnt} exact equations, b2={mp.nstr(b2,13)}, V(n_max)={mp.nstr(lim,13)}, {'ok' if good else 'BAD'}")
        if nmax == 5:                                      # negative control: tiny change of one weight
            bad = list(full); x, J, w = bad[-1]; bad[-1] = (x, J, w*(1+F(1, 10**30)))
            ctrl &= not all_constraints_hold(bad, nmax)[0]
    ok3 &= all((n, X) in seen for n in range(2, 9) for X in ('4', '10000'))
    report(3, ok3 and ctrl, "exact rational spectra with an exact gap reach V(n_max) (n_max=2..8), control rejected")
    # claim 4: |b1-b2| <= 2 sqrt((eta+sqrt2/X0)/Vup) on random spin-one data
    rnd = random.Random(3); worst = 0
    for _ in range(4000):
        X0 = 10**rnd.uniform(.3, 6); nh = rnd.randrange(1, 4); c = 1.0; frho = rnd.uniform(-1, 1)
        hv = [(X0*10**rnd.uniform(0, 3), 10**rnd.uniform(-6, 0), rnd.uniform(-1, 1)*10**rnd.uniform(-3, 3)) for _ in range(nh)]
        extra = 10**rnd.uniform(-3, 1); g10 = c+extra+sum(w for _, w, _ in hv)
        # weight w=g^2/(2x), f^2 = phi^2 x^2, so a1 = sum phi^2, b1 = sum sqrt(2w) phi, b2 = sum sqrt(2w) phi/x
        a1 = frho**2+sum(p*p for _, _, p in hv)
        b1 = ((2*c)**.5*frho+sum((2*w)**.5*p for _, w, p in hv))/(a1*g10)**.5
        b2 = ((2*c)**.5*frho+sum((2*w)**.5*p/x for x, w, p in hv))/(a1*g10)**.5
        Vup = (2*c/g10)**.5*rnd.uniform(1, 1.3); eta = Vup-abs(b2)
        bound = 2*(max(eta+2**.5/X0, 0)/Vup)**.5
        ok4 &= abs(b1-b2) <= bound+1e-9; worst = max(worst, abs(b1-b2)/(bound+1e-300))
    report(4, ok4, f"b1 = b2 = V(n_max) at the exact spectra, |b1-b2| <= 2 sqrt((eta+sqrt2/M'^2)/V) (worst ratio {worst:.3f}), F->-F reflects")

# ================================================================ CLAIM 5 (one crossing-symmetric amplitude, all orders, exact gap)
def zmul(p, a, b):
    r = [F(0)]*(len(p)+1)
    for J, c in enumerate(p):
        r[J] += a*c; r[J+1] += b*c*F(J+1, 2*J+1)
        if J: r[J-1] += b*c*F(J, 2*J+1)
    return r

def level(n, e, shift=F(0)):
    """Legendre coefficients of R_n = (2(s_n+u)-1)(alpha(u))_n/n!, u=s_n(z-1)/2"""
    N = n+e; p = [F(1)]
    for j in range(1, n+1): p = zmul(p, (j-e-N/2)/j, N/2/j)
    return zmul(p, N/e-1-shift, N/e)

def smul(a, b, n):
    r = [F(0)]*n
    for i, x in enumerate(a[:n]):
        if x:
            for j in range(min(len(b), n-i)): r[i+j] += x*b[j]
    return r

def endpart(J, N, beta, m):
    """[x^m] (1-x)^(-beta) Lambda_J(N L(x)), L=-log(1-x)"""
    n = m+J+2; iL = [F(1)]
    for k in range(1, n): iL.append(-sum(F(1, i+1)*iL[k-i] for i in range(1, k+1)))
    B = [F(1)]
    for k in range(1, n): B.append(B[-1]*(beta+k-1)/k)
    tot = F(0); pw = B
    for k in range(J+1):
        pw = smul(pw, iL, n); tot += F((-1)**k*factorial(J+k), factorial(J-k)*factorial(k))*pw[m+k+1]/N**(k+1)
    return tot

def Lam(J, p, der=False):
    s = mp.mpc(0); c = mp.mpf(1)
    for k in range(J+1):
        s += -(k+1)*c/p**(k+2) if der else c/p**(k+1); c = -c*(J+k+1)*(J-k)/(k+1)
    return s

def claim5():
    ok = True; mp.mp.dps = 30
    # (a) exact positivity of every partial wave, levels 0..40
    for e in (F(1, 5), F(1, 10), F(1, 200), F(1, 5000)):
        ok &= level(0, e) == [F(0), F(1)]                                       # exactly spin one at the rho mass
        ok &= all(min(level(n, e)) >= 0 for n in range(1, 41))
    ctrl = min(level(6, F(1, 200), shift=F(3*6*200))) < 0                       # negative control: wrong numerator
    # (b) exact split of T'=(alpha)_{n-1}/(n-1)! in the two end parts, first part nonnegative
    for e in (F(1, 200), F(1, 7)):
        for n in range(1, 9):
            N = n+e; p = [F(1)]
            for j in range(1, n): p = zmul(p, (j-e-N/2)/j, N/2/j)
            for J in range(n):
                U = endpart(J, N, 1-e, n-1); V = endpart(J, N, 1+2*e, n-1)
                ok &= U >= 0 and p[J] == (2*J+1)*(U-(-1)**(n-J)*V)
    print("    partial waves nonnegative (levels 1..40), end split exact, first part >= 0:", ok, " control rejected:", ctrl)
    # (c) z=-1 part: series value equals the cut integral
    e = F(1, 200); n = 9; N = n+e; em = mpq(e); Nm = mpq(N)
    vv = [(2*K+1)*endpart(K, N, 1+2*e, n-1) for K in range(0, 8)]
    q1 = zmul(zmul(vv, N/2-2*e, -N/2), N/2-e/2, -N/2)
    def calV(J, n, em):
        Nm = n+em
        def f(l):
            p = Nm*mp.mpc(l, mp.pi); r = mp.exp(-l)
            return mp.im(mp.expjpi(2*em)*(Nm*Lam(J, p, True)+em/2*Lam(J, p)))*(1+r)**(-n-1)*r**(1-2*em)
        return 2/em/mp.pi*mp.quad(f, [-8, -4, -2, 0, 2, 4, 6, 10, 15, 25, 40, 80])
    for J in range(0, 5):
        exact = mpq(q1[J]*2/(e*n)/(2*J+1)); ok &= abs(calV(J, n, em)-exact) < 1e-10*(1+abs(exact))
    # (d) Lambda lemma and size of the negative part
    rnd = random.Random(5); mp.mp.dps = 50; w = 0
    for _ in range(500):
        J = rnd.choice([0, 1, 2, 4, 9, 25, 60]); p = 4*(J+1)*mp.exp(rnd.uniform(0, 3))*mp.expj(rnd.uniform(-3.14159, 3.14159))
        w = max(w, abs(Lam(J, p))*abs(p)/3/mp.sqrt(J+1)*mp.exp(J*(J+1)*mp.re(1/p)-mp.mpf(2*(J+1)**3)/abs(p)**2))
    ok &= w <= 1; mp.mp.dps = 20; big = 0
    for n in (6, 25, 100):
        for J in {0, 1, 2, int(n**.5), int(2*n**.5), int(4*n**.5)}:
            if J <= n-3: big = max(big, abs(calV(J, n, em))*em*mp.mpf(n)**.25/mp.re(mp.legenq(J, 0, 1+2*(1+em)/(n+em), type=3)))
    ok &= big < 1
    print(f"    Lambda lemma ratio {mp.nstr(w,4)} <= 1, largest eps n^(1/4)|V_J|/Q_J sampled {mp.nstr(big,4)}")
    # (e) dispersion relations of M_eps at fixed u and fixed t, and g_10 -> 3
    mp.mp.dps = 20
    def M(s, u, e):
        a = lambda v: 1+e*(v-1)
        return e*(2*(s+u)-1)*mp.gamma(1-a(s))*mp.gamma(1-a(u))*mp.rgamma(2-a(s)-a(u))
    R = lambda n, u, e: (2*(1+n/e+u)-1)*mp.rf(1+e*(u-1), n)/mp.factorial(n)
    e = mp.mpf(1)/5; sn = lambda n: 1+n/e; s = mp.mpc(.3, .4); u = mp.mpf(-13.7); t = mp.mpf(.37)
    d1 = M(s, u, e)-M(0, u, e)-mp.nsum(lambda n: R(int(n), u, e)*(1/(sn(n)-s)-1/sn(n)), [0, mp.inf])
    d2 = M(s, -s-t, e)-M(0, -t, e)-mp.nsum(lambda n: R(int(n), -sn(n)-t, e)*(1/(sn(n)-s)-1/sn(n)+1/(sn(n)+s+t)-1/(sn(n)+t)), [0, mp.inf])
    ok &= abs(d1) < 1e-8 and abs(d2) < 1e-8
    g = lambda e: mp.gamma(1+e)*mp.gamma(e)/mp.gamma(2*e)*(2+e*(mp.psi(0, e)-mp.psi(0, 2*e)))
    ok &= all(abs(g(x)-mp.diff(lambda v: M(v, 0, x), 0)) < 1e-6 for x in (mp.mpf(1)/5, mp.mpf(1)/100)) and abs(g(mp.mpf(10)**-6)-3) < 1e-10
    print("    fixed-u and fixed-t dispersion residuals", mp.nstr(abs(d1), 3), mp.nstr(abs(d2), 3), "| M'^2=1+1/eps, sqrt(2/g10):",
          ', '.join(f"{int(1+k)}: {mp.nstr(mp.sqrt(2/g(mp.mpf(1)/k)),7)}" for k in (5, 10, 200, 5000)))
    report(5, ok and ctrl, "crossing-symmetric amplitude with a pure spin-one rho and exact gap: identities and estimates of the proof")

claim1(); claim2(); claims34(); claim5()
allok = all(results.get(k) for k in range(1, 6))
print('ALL CLAIMS PASS' if allok else 'SOME CLAIM FAILED'); sys.exit(0 if allok else 1)
E
cd out; timeout 115 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-260 check_output.txt | tail -50
````

### TOOL RESULT  2026-12-25T23:29:17

````
exit 0
    n_max=3,4: lambda=0.75 V=1.154700538 K<=5.062
    n_max=5,6: lambda=0.65079365 V=1.085159018 K<=617.5
    n_max=7,8: lambda=0.59385452 V=1.050512041 K<=2.504e+6
    n_max=9,10: lambda=0.55557286 V=1.02900094 K<=3.355e+10
    n_max=11,12: lambda=0.52745489 V=1.014016736 K<=9.314e+14
    n_max=13,14: lambda=0.50560133 V=1.002812487 K<=4.476e+19
CLAIM 1: PASS  dual functional: heavy states obey Phi >= -K/x, so b2^2 <= 2/(3-2 lambda_N) + O(1/M'^2)   [1s]
    lambda_N against its bound: N=1: 0.75 <= 1.64001, N=5: 0.527455 <= 1.16423, N=10: 0.449933 <= 1.00266, N=25: 0.369375 <= 0.83754
CLAIM 2: PASS  lambda_N <= (pi^{5/2}/8)/sum_{k<=N} 1/(2k+1) -> 0, so V(n_max) decreases to sqrt(2/3)   [21s]
    n_max=2 M'^2=10000: 73 states, 3 exact equations, b2=1.414213562373, V(n_max)=1.414213562373, ok
    n_max=2 M'^2=4: 73 states, 3 exact equations, b2=1.414213562373, V(n_max)=1.414213562373, ok
    n_max=3 M'^2=10000: 118 states, 8 exact equations, b2=1.154700538379, V(n_max)=1.154700538379, ok
    n_max=3 M'^2=4: 118 states, 8 exact equations, b2=1.154700538379, V(n_max)=1.154700538379, ok
    n_max=4 M'^2=10000: 170 states, 15 exact equations, b2=1.154700538379, V(n_max)=1.154700538379, ok
    n_max=4 M'^2=4: 170 states, 15 exact equations, b2=1.154700538379, V(n_max)=1.154700538379, ok
    n_max=5 M'^2=10000: 227 states, 24 exact equations, b2=1.08515901759, V(n_max)=1.08515901759, ok
    n_max=5 M'^2=4: 227 states, 24 exact equations, b2=1.08515901759, V(n_max)=1.08515901759, ok
    n_max=6 M'^2=10000: 291 states, 35 exact equations, b2=1.08515901759, V(n_max)=1.08515901759, ok
    n_max=6 M'^2=4: 291 states, 35 exact equations, b2=1.08515901759, V(n_max)=1.08515901759, ok
    n_max=7 M'^2=10000: 360 states, 48 exact equations, b2=1.0505120408, V(n_max)=1.0505120408, ok
    n_max=7 M'^2=4: 360 states, 48 exact equations, b2=1.0505120408, V(n_max)=1.0505120408, ok
    n_max=8 M'^2=10000: 436 states, 63 exact equations, b2=1.0505120408, V(n_max)=1.0505120408, ok
    n_max=8 M'^2=4: 436 states, 63 exact equations, b2=1.0505120408, V(n_max)=1.0505120408, ok
CLAIM 3: PASS  exact rational spectra with an exact gap reach V(n_max) (n_max=2..8), control rejected   [25s]
CLAIM 4: PASS  b1 = b2 = V(n_max) at the exact spectra, |b1-b2| <= 2 sqrt((eta+sqrt2/M'^2)/V) (worst ratio 0.549), F->-F reflects   [25s]
    partial waves nonnegative (levels 1..40), end split exact, first part >= 0: True  control rejected: True
    Lambda lemma ratio 0.3332 <= 1, largest eps n^(1/4)|V_J|/Q_J sampled 0.04499
    fixed-u and fixed-t dispersion residuals 2.08e-13 3.23e-21 | M'^2=1+1/eps, sqrt(2/g10): 6: 0.8506515, 11: 0.8261025, 201: 0.8165243, 5001: 0.8164966
CLAIM 5: PASS  crossing-symmetric amplitude with a pure spin-one rho and exact gap: identities and estimates of the proof   [30s]
ALL CLAIMS PASS
````

### TOOL CALL Bash  2026-12-25T23:30:31

````
command:
cd /WORK/out; date -u; python3 -I - <<'E'
s=open('verify.py').read()
a=s.index("def K_const(N):"); b=s.index("def claim1():")
s=s[:a]+'''def positive_on_halfline(g):
    """Sturm test in exact arithmetic: polynomial g has no zero in (0,infinity) and is positive at 0"""
    if g[0] <= 0 or g[-1] <= 0: return False
    seq = [list(g), [k*c for k, c in enumerate(g)][1:]]
    while len(seq[-1]) > 1:
        a, b = list(seq[-2]), seq[-1]
        while len(a) >= len(b):
            f = a[-1]/b[-1]; sh = len(a)-len(b)
            for i, c in enumerate(b): a[i+sh] -= f*c
            a.pop()
        while a and a[-1] == 0: a.pop()
        if not a: break
        seq.append([-c for c in a])
    var = lambda v: sum(1 for p, q in zip(v, v[1:]) if (p > 0) != (q > 0))
    at0 = [p[0] for p in seq if p[0] != 0]; inf = [p[-1] for p in seq]
    return var(at0) == var(inf)

def K_const(N):
    """rational K with E(y)-pi(y)^2 <= K for all y>=0 (guess from floating roots, then an exact Sturm test)"""
    lam, pi = LAM[N]; p2 = pmul(pi, pi); r = [-c for c in p2]; r[0] += 1
    E = [F(0)]*(2*N+1); E[0] += 4*abs(r[1])
    for q in range(2, 2*N+1):
        E[q-1] += abs(r[q])*F(q**3-q, 3); E[1] += abs(r[q])*factorial(q)**2
    d = [a-b for a, b in zip(E, p2)]; mp.mp.dps = 60
    rts = mp.polyroots([mpq(k*d[k]) for k in range(len(d)-1, 0, -1)], maxsteps=2000, extraprec=2000)
    best = max([d[0]]+[pval(d, F(mp.nstr(mp.re(z), 40))) for z in rts if mp.re(z) > 0 and abs(mp.im(z)) < mp.mpf(10)**-20])
    K = F(int(best*F(1001, 1000))+2)
    return K, positive_on_halfline([K-d[0]]+[-c for c in d[1:]])

'''+s[b:]
s=s.replace("K, d, Y = K_const(N)\n","K, sturm = K_const(N); ok &= sturm\n")
a=s.index("    def m(k): return"); b=s.index("    for N in range(0, 13):\n        v = solve([[mk")
s=s[:a]+'''    B = [F(1)]
    for n in range(1, 64): B.append(-sum(comb(n+1, j)*B[j] for j in range(n))/(n+1))
    # int_R x^{2k} pi x/sinh(pi x) dx = (pi/2) m_k with m_k = 2 (4^{k+1}-1)|B_{2k+2}|/(k+1)
    mk = [2*F(4**(k+1)-1)*abs(B[2*k+2])/(k+1) for k in range(0, 30)]
    for k in range(4):
        v = 2*mp.quad(lambda x: x**(2*k)*mp.pi*x/mp.sinh(mp.pi*x) if x else mp.mpf(k == 0), [0, 1, 2, 4, 8, 20])
        ok &= abs(v/(mp.pi/2)/mpq(mk[k])-1) < 1e-12
'''+s[b:]
s=s.replace("    # weight pi x/sinh(pi x): int x^{2k} w dx = (pi/2) m_k with m_k rational. Christoffel number at 0 must be (pi/2)/sum 1/(2k+1)\n","    # weight pi x/sinh(pi x): the Christoffel number at 0 must be (pi/2)/sum_{k<=N} 1/(2k+1)\n")
open('verify.py','w').write(s)
E
timeout 110 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -v 'M..2=' check_output.txt | cut -c1-230; python3 -I - <<'E'
from mpmath import *
f=lambda n,g:quad(lambda x:x**n*exp(-sqrt(x))*g(x),[0,1,10,100,1000,10000])
print([nstr(f(n,lambda x:cos(sqrt(x))),8) for n in range(1,5)])
E
````

### TOOL RESULT  2026-12-25T23:31:00

````
Fri Dec 25 23:30:31 UTC 2026
exit 0
    n_max=3,4: lambda=0.75 V=1.154700538 K<=6.0
    n_max=5,6: lambda=0.65079365 V=1.085159018 K<=619.0
    n_max=7,8: lambda=0.59385452 V=1.050512041 K<=2.506e+6
    n_max=9,10: lambda=0.55557286 V=1.02900094 K<=3.359e+10
    n_max=11,12: lambda=0.52745489 V=1.014016736 K<=9.324e+14
    n_max=13,14: lambda=0.50560133 V=1.002812487 K<=4.48e+19
CLAIM 1: PASS  dual functional: heavy states obey Phi >= -K/x, so b2^2 <= 2/(3-2 lambda_N) + O(1/M'^2)   [1s]
    lambda_N against its bound: N=1: 0.75 <= 1.64001, N=5: 0.527455 <= 1.16423, N=10: 0.449933 <= 1.00266, N=25: 0.369375 <= 0.83754
CLAIM 2: PASS  lambda_N <= (pi^{5/2}/8)/sum_{k<=N} 1/(2k+1) -> 0, so V(n_max) decreases to sqrt(2/3)   [21s]
CLAIM 3: PASS  exact rational spectra with an exact gap reach V(n_max) (n_max=2..8), control rejected   [24s]
CLAIM 4: PASS  b1 = b2 = V(n_max) at the exact spectra, |b1-b2| <= 2 sqrt((eta+sqrt2/M'^2)/V) (worst ratio 0.549), F->-F reflects   [24s]
    partial waves nonnegative (levels 1..40), end split exact, first part >= 0: True  control rejected: True
    Lambda lemma ratio 0.3332 <= 1, largest eps n^(1/4)|V_J|/Q_J sampled 0.04499
CLAIM 5: PASS  crossing-symmetric amplitude with a pure spin-one rho and exact gap: identities and estimates of the proof   [29s]
ALL CLAIMS PASS
['-3.0', '4.8587066e-17', '630.0', '3.3280018e-13']
````

## ASSISTANT  2026-12-25T23:31:05

The checker holds up. As a last attack on the theorem, I'll run a separate linear program at finite gap, sharing no code with the proof. Its optimum has to land between my lower and upper bounds.

### TOOL CALL Bash  2026-12-25T23:31:14

````
command:
cd /WORK; cat > out/src/lp_check.py <<'E'
"""Independent finite-gap linear programs: maximise 2c/g_{1,0} over a grid of states, all su and st constraints up to n_max.
The constraint columns come from numerical Taylor coefficients of the dispersion kernels, not from the formulas of the proof."""
import sys, numpy as np
from scipy.optimize import linprog
from numpy.polynomial import legendre as Lg, polynomial as Po
def legc(J, m):                      # Taylor coefficients of P_J(1+2X), by the three-term recurrence
    a = np.zeros(m+1); a[0] = 1; b = a.copy(); b[1:2] += 2
    if J == 0: return a
    for j in range(1, J):
        t = np.zeros(m+1); t[1:] = 2*b[:-1]
        a, b = b, ((2*j+1)*(b+t)-j*a)/(j+1)
    return b
def column(J, nmax):                 # at x=1, order by order
    c = legc(J, nmax); out = []; sg = (-1)**J
    from math import comb
    for n in range(2, nmax+1):
        for a in range(1, (n-1)//2+1): out.append((n, c[n-a]-c[a]))
        for k in range(1, n//2+1):
            lo = sum((c[n-a] if a else 1.0)*(-1)**(n-a)*comb(n-a, k-a) for a in range(k+1))
            hi = sg*(c[n-k]+sum(c[i]*(-1)**(n-i)*comb(n-i, k) for i in range(n-k+1)))
            out.append((n, lo-hi))
    return out
lim = {3: (0.75, 6.0), 4: (0.75, 6.0)}
for nmax in (3, 4):
    lam, K = lim[nmax]
    for X0 in (4., 20., 100.):
        Js = list(range(1, 40))+[int(40*1.12**k) for k in range(60)]
        Js = sorted(set(Js+[j+1 for j in Js if j >= 40])); xs = X0*np.concatenate([[1], 10**np.linspace(.02, 5, 180)])
        cols = []; cost = []
        for J in Js:
            col = column(J, nmax)
            for x in xs:
                if J*(J+1)/x > 60 or (x > 50*X0 and J*(J+1)/x < .5): continue
                v = np.array([w/x**(n-1) for n, w in col]); s = max(1.0, np.abs(v).max()); cols.append(v/s); cost.append(1/s)
        rho = np.array([w for n, w in column(1, nmax)])
        r = linprog(cost, A_eq=np.array(cols).T, b_eq=-rho, method='highs')
        val = 2/(1+r.fun) if r.status == 0 else float('nan')
        up = 2/(1+2*(1-lam)/(1+K/X0))+2/X0**2
        print(f"n_max={nmax} M'^2={X0:g}: LP b2^2 (heavy f=0) = {val:.6f}, V^2 = {2/(3-2*lam):.6f}, proved upper bound = {up:.6f}, consistent: {val <= up+1e-6}", flush=True)
E
timeout 100 python3 -I out/src/lp_check.py | tee out/runs/lp_check.log; cat runs/lp3.log | head -8
````

### TOOL RESULT  2026-12-25T23:31:29

````
n_max=3 M'^2=4: LP b2^2 (heavy f=0) = 1.426011, V^2 = 1.333333, proved upper bound = 1.791667, consistent: True
n_max=3 M'^2=20: LP b2^2 (heavy f=0) = 1.350516, V^2 = 1.333333, proved upper bound = 1.449444, consistent: True
n_max=3 M'^2=100: LP b2^2 (heavy f=0) = 1.337443, V^2 = 1.333333, proved upper bound = 1.359174, consistent: True
n_max=4 M'^2=4: LP b2^2 (heavy f=0) = 1.293713, V^2 = 1.333333, proved upper bound = 1.791667, consistent: True
n_max=4 M'^2=20: LP b2^2 (heavy f=0) = 1.291511, V^2 = 1.333333, proved upper bound = 1.449444, consistent: True
n_max=4 M'^2=100: LP b2^2 (heavy f=0) = 1.243962, V^2 = 1.333333, proved upper bound = 1.359174, consistent: True
3 gap(M2ratio) 4.0 c/g10 0.71112 sqrt(2c) 1.192577 resid 1.734723475976807e-18 nsupp 4
3 gap(M2ratio) 30.0 c/g10 0.670694 sqrt(2c) 1.158183 resid 8.673617379884035e-19 nsupp 4
3 gap(M2ratio) 300.0 c/g10 0.667271 sqrt(2c) 1.155224 resid 8.673617379884035e-19 nsupp 4
3 gap(M2ratio) 3000.0 c/g10 0.666477 sqrt(2c) 1.154536 resid 1.1102230246251565e-16 nsupp 4
````

### TOOL CALL Bash  2026-12-25T23:31:35

````
command:
cd /WORK; sed -i 's|J\*(J+1)/x > 60 or|J*(J+1)/x > (60 if nmax % 2 else 20000) or|' out/src/lp_check.py; timeout 110 python3 -I out/src/lp_check.py | tee out/runs/lp_check.log | tail -3; ls out/runs; python3 -I /TOOLS/list_issues.py PC-4375; date -u
````

### TOOL RESULT  2026-12-25T23:31:51

````
n_max=4 M'^2=4: LP b2^2 (heavy f=0) = 1.333108, V^2 = 1.333333, proved upper bound = 1.791667, consistent: True
n_max=4 M'^2=20: LP b2^2 (heavy f=0) = 1.331123, V^2 = 1.333333, proved upper bound = 1.449444, consistent: True
n_max=4 M'^2=100: LP b2^2 (heavy f=0) = 1.277781, V^2 = 1.333333, proved upper bound = 1.359174, consistent: True
build_n2_X10000.log
build_n2_X4.log
build_n3_X10000.log
build_n3_X4.log
build_n4_X10000.log
build_n4_X4.log
build_n5_X10000.log
build_n5_X4.log
build_n6_X10000.log
build_n6_X4.log
build_n7_X10000.log
build_n7_X4.log
build_n8_X10000.log
build_n8_X4.log
lp_check.log
0 issue(s) name PC-4375
Fri Dec 25 23:31:51 UTC 2026
````

## ASSISTANT  2026-12-25T23:31:53

The independent programs agree with the proved bounds, and for order 4 they approach V² as the grid grows. Now the full proof and the other deliverables.

### TOOL CALL Bash  2026-12-25T23:33:53

````
command:
cd /WORK/out; cat > proof.md <<'E'
# The isolated-rho kink of the large-N pion form factor bootstrap sits at sqrt(2/3)

## 0. Setting and statement

Units: m_rho = M = 1. A state has mass squared x and spin J. Put Z = J(J+1) and y = Z/x. L(x) = -log(1-x) in sections 5 and 6.

**Spectral data.** The rho has x = 1, J = 1. All other states ("heavy states") have x >= X0 := M'^2 > 1 and J >= 0.
A state enters M(s,u) through the weight w >= 0, normalised so that its s-channel pole is w x^2 P_J(1+2u/x)/(x-s).
For spin one w = g^2/(2x), where g is the coupling to two pions. The rho has weight c = g_rho^2/2. The heavy weights may be any positive measure. Sums below stand for integrals.

Put C(J,q) = prod_{i<q}(Z - i(i+1))/(q!)^2. Then P_J(1+2X) = sum_q C(J,q) X^q. In particular C(J,0) = 1 and C(J,1) = Z.

The sum rules of arXiv:2606.19420, eqs (20)-(22) and (46)-(50), read

- g_{1,0} = sum w,
- a_1 = int dA, b_1 = int dB, b_2 = int dB/x over the spin-one states, with a positive measure dA. For a single meson A = f^2/x^2 and B = g f/x^{3/2}.
- The positive semidefinite spin-one matrix says |dB| <= (2 dA dw)^{1/2}. (0.1)

**Null constraints.** For a >= 1 the fixed-u relation gives the coefficient of s^a u^b in M as m_ab = sum w C(J,b) x^{1-a-b}. Symmetry defines m_{0b} := m_{b0} for b >= 1. The constraints of order n are

- (su) m_ab = m_ba for a,b >= 1, a+b = n,
- (st) for k = 1,...,n the coefficient of s^k t^{n-k} in sum m_ab s^a (-s-t)^b equals the one in sum w x^2 (-1)^J P_J(1+2t/x) [1/(x-s) + 1/(x+s+t)].

These are the constraints X_{n,l} and Y_{n,k} of arXiv:2203.11950, eqs (33) and (38). That paper keeps k <= n/2 because the other values of k are dependent. We impose all k, which changes nothing: section 2 uses only constraints that belong to both lists, and the spectra of section 3 satisfy all k.
A spectrum is feasible at order n_max if all sums that occur converge absolutely and all constraints of order 2,...,n_max hold.
States with J = 0 have zero entries in every constraint.

Let V(n_max, M') be the supremum of b2~ = b_2/sqrt(a_1 g_{1,0}) over feasible data. It does not increase with M' or with n_max, because the feasible sets shrink. Let V(n_max) = lim_{M' -> inf} V(n_max, M').

**The numbers lambda_N.** Let nu be the law of a product of two independent standard exponential variables. Its density is 2K_0(2 sqrt y) on y > 0, and its moments are int y^q dnu = (q!)^2 for q >= 0. Let

lambda_N = min { int p(y)^2 dnu : deg p <= N, p(0) = 1 } = 1/(H^{-1})_{00}, H_ij = ((i+j)!)^2, 0 <= i,j <= N.

lambda_0 = 1, lambda_1 = 3/4, lambda_2 = 41/63. Always lambda_N > 0.

**Theorem 1.** Let n_max >= 2 and N = floor((n_max-1)/2).
(a) For every feasible spectrum, b2~^2 <= 2/(1 + 2(1-lambda_N)/(1+K_N/M'^2)) + 2/M'^4, with a finite constant K_N (K_0 = 0).
(b) For every M' > 1, V(n_max, M') >= sqrt(2/(3-2 lambda_N)). The data that show this have b1~ = b2~.
(c) Hence V(n_max) = sqrt(2/(3-2 lambda_N)).

**Theorem 2.** lambda_N <= (pi^{5/2}/8) / sum_{k=0}^N 1/(2k+1). Hence V(n_max) decreases to sqrt(2/3) as n_max -> inf.

**Theorem 3.** Put V_N = sqrt(2/(3-2 lambda_N)). If a feasible spectrum has 2c/g_{1,0} <= Vup^2 and b2~ >= Vup - eta with 0 <= eta, then |b1~ - b2~| <= 2 sqrt((eta + sqrt2/M'^2)/Vup). Hence for every maximising sequence (M' -> inf at fixed n_max) b1~ tends to V_N, and V_N -> sqrt(2/3). The map F -> -F gives the lower kink at (-V_N, -V_N), with limit (-sqrt(2/3), -sqrt(2/3)).

**Theorem 4 (all orders at once).** There are constants C1 and M1 such that for every M' >= M1 there is a meromorphic, s-u symmetric amplitude with these properties. Its only state below M'^2 is the spin-one rho. All its partial-wave weights are nonnegative. M/s -> 0 at fixed u and at fixed t near 0, along circles that avoid the poles. With one-pole Pi and F it gives b1~ = b2~ >= sqrt(2/(3 + C1/M'^2)). Consequently, if V(inf, M') denotes the supremum with the constraints of all orders, lim_{M' -> inf} V(inf, M') = sqrt(2/3) as well. The two limits commute.

Theorems 1 to 3 answer the question as stated. Theorem 4 shows that the value is also reached by complete amplitudes with an exact gap.

**Relation to earlier work.** The reduction to moments (n!)^2 and the value 1/3 for the rho share of g_{1,0} are in arXiv:2211.12488, section 3.1 and appendix B, for the pion amplitude alone. The ratio of determinants in its eq. (44) is lambda_N in another form. Its appendix B controls the approximating polynomials only on a bounded interval, and it calls the moment problem indeterminate. That last remark is not correct. The sequence (n!)^2 satisfies Carleman's condition sum (n!)^{-1/n} = inf. The function named there as an example, e^{-sqrt x}(1 + w cos sqrt x), changes the first moment by -3w and the third by 630w. The limiting amplitude and the expected value sqrt(2/3) are in arXiv:2606.19420, eqs (62)-(65). At finite auxiliary mass that amplitude has all spins at m_rho, so it does not have the exact gap. New here are the exact value at each n_max, a bound at every finite gap, the rate, attainability with an exact gap, the b1 statement, and Theorem 4.

## 1. The null constraints in a convenient form

Fix n >= 2. Given the su constraints of order n, one may replace m_ab in the st constraints by
mu_ab = sum w C(J, min(a,b)) x^{1-n}, a+b = n. (1.1)
(For a >= 1 and b <= a this is m_ab. For 1 <= a < b it is m_ba. For a = 0 it is the definition m_{0n} = m_{n0}.)

*Right side of (st).* Expanding, the coefficient of s^k t^{n-k} contributed by one state is
w (-1)^J x^{1-n} [ C(J,n-k) + sum_{i=0}^{n-k} (-1)^{n-i} binom(n-i,k) C(J,i) ]. (1.2)
For k = 1 the term i = n-1 is -C(J,n-1), and it cancels the first term. So only C(J,q) with q <= n-2 occur when k = 1. When k >= 2 they satisfy q <= n-k <= n-2.

*Size of the entries.* C(J,q) <= Z^q/(q!)^2, so for x >= 1 and q <= n-2
C(J,q) x^{1-n} <= y^q x^{q+1-n} <= (1+y^{n-2})/x. (1.3)

Consider one heavy state of unit weight and n >= 3. In (1.1) min(a,b) <= floor(n/2) <= n-2. So by (1.2) and (1.3) every st entry of order n is O((1+y^{n-2})/x). An su entry with 2 <= a < b has b <= n-2 and is also O((1+y^{n-2})/x). The su entry with a = 1, b = n-1 is
[C(J,n-1) - Z] x^{1-n} = y^{n-1}/((n-1)!)^2 + O((1+y^{n-2})/x). (1.4)
The implied constants depend on n only. For n = 2 the st entries with k = 1 and k = 2 are both, by (1.1) and (1.2), -[Z - 2(1-(-1)^J)]/x.

*The rho.* It has x = 1 and C(1,0) = 1, C(1,1) = 2, C(1,q) = 0 for q >= 2. Its su entry with a = 1, b = n-1 >= 2 is -2c. Its su entries with a,b >= 2 vanish. For the st entries take c = 1. The generating function of (1.1) without constant term is
(1+2u)/(1-s) + (1+2s)/(1-u) - 2s - 2u - 2su - 2,
because the coefficient of s^a u^b is 1 if ab = 0 (a+b >= 1), 2 if min(a,b) = 1, and 0 if min(a,b) >= 2. At u = -s-t the two fractions equal 2 - (1+2t)/(1-s) and 2 - (1+2t)/(1+s+t). The right side of (st) for the rho is -(1+2t)[1/(1-s)+1/(1+s+t)]. So left minus right is 2 + 2t + 2s(s+t). For k >= 1 only the terms 2s^2 and 2st survive. Hence the rho has zero st entries for n >= 3 and the entry 2c for n = 2, k = 1,2.

Therefore the constraint of order 2 is
sum_heavy w [Z - 2(1-(-1)^J)]/x = 2c, (1.5)
and the su constraint with a = 1, b = q, for 2 <= q <= n_max - 1, is
sum_heavy w [C(J,q) - Z] x^{-q} = 2c. (1.6)

## 2. Upper bound at every finite gap: Theorem 1(a)

**Step 1.** By (0.1) and Cauchy-Schwarz, b_2^2 <= int dA int 2dw/x^2 <= 2a_1(c + G/X0^2), where G is the total heavy weight with J >= 1. Since g_{1,0} >= c + G,
b2~^2 <= 2c/g_{1,0} + 2/X0^2. (2.1)
For N = 0 this gives the claim. Let N >= 1.

**Step 2 (dual functional).** Let pi be the minimiser in the definition of lambda_N and R = 1 - pi^2 = sum_{q=1}^{2N} r_q y^q. Then R <= 1 and
sum_q r_q (q!)^2 = int R dnu = 1 - lambda_N. (2.2)
Since 2N <= n_max - 1, all of (1.5) and (1.6) with q <= 2N are available. For heavy states with J >= 1 define
Phi(x,J) = 1 - r_1 [Z - 2(1-(-1)^J)]/x - sum_{q=2}^{2N} r_q (q!)^2 [C(J,q) - Z] x^{-q}.
Summing with the weights and using (1.5), (1.6), (2.2),
G - 2c(1-lambda_N) = sum_{heavy, J>=1} w Phi(x,J). (2.3)

**Lemma 2.1.** For x >= 1, J >= 1 and q >= 2: 0 <= y^q - (q!)^2 C(J,q) x^{-q} <= (q^3-q)/(3x) y^{q-1}.
*Proof.* If J <= q-1 then C(J,q) = 0 and y^q = y^{q-1} Z/x with Z <= q(q-1) <= (q^3-q)/3. If J >= q, then (q!)^2 C(J,q) = Z^q prod_{i<q}(1-a_i) with a_i = i(i+1)/Z in [0,1]. So 0 <= 1 - prod(1-a_i) <= sum a_i = (q^3-q)/(3Z). Multiply by y^q = y^{q-1} Z/x. QED

Also Z x^{-q} = y x^{1-q} <= y/x for q >= 2, and 0 <= 2(1-(-1)^J)/x <= 4/x. Hence
Phi(x,J) >= 1 - R(y) - E(y)/x = pi(y)^2 - E(y)/x, E(y) = 4|r_1| + sum_{q=2}^{2N} |r_q| [ (q^3-q)/3 y^{q-1} + (q!)^2 y ]. (2.4)
The minimiser pi has degree exactly N (section 3, step 1). So pi^2 has degree 2N and E has degree 2N-1, and K_N := max(0, max_{y>=0}(E(y) - pi(y)^2)) is finite. For x >= 1 we have pi^2 >= pi^2/x, so
Phi(x,J) >= -K_N/x >= -K_N/X0. (2.5)

**Step 3.** From (2.3) and (2.5), G(1+K_N/X0) >= 2c(1-lambda_N). So c/g_{1,0} <= c/(c+G) <= 1/(1+2(1-lambda_N)/(1+K_N/X0)). Insert this in (2.1). QED

Letting M' -> inf gives V(n_max) <= sqrt(2/(3-2 lambda_N)).

## 3. Attainability with an exact gap at every n_max: Theorem 1(b)

**Step 1 (Gauss nodes).** Let N >= 1 and dsigma = y dnu. Minimality of pi gives int pi y h dnu = 0 for every polynomial h of degree <= N-1. So pi is orthogonal in L^2(sigma) to all polynomials of degree < N. As pi is not zero, it is a multiple of the orthogonal polynomial of degree N of sigma. (If deg pi were below N, then pi would be orthogonal to itself.) Its zeros y_1,...,y_N are simple and positive. The Gauss rule int f dsigma = sum omega_i f(y_i), omega_i > 0, is exact for degree <= 2N-1. Put nu_i = omega_i/y_i. Then
sum nu_i y_i^q = (q!)^2 for q = 1,...,2N. (3.1)
As pi(y_i) = 0, sum nu_i = sum nu_i R(y_i) = int R dnu = 1 - lambda_N. (3.2)
If n_max is even, then n_max - 1 = 2N+1. The Gauss error for y^{2N} is d := ((2N+1)!)^2 - sum nu_i y_i^{2N+1} = kappa^{-2} int pi^2 dsigma > 0, with kappa the leading coefficient of pi.
For N = 0 there are no nodes. For n_max = 2 put d = 1.

**Step 2 (approximate spectrum).** Take c = 1. For an integer j -> inf use the heavy states
- J = j, x = j(j+1)/y_i, weight 2 nu_i, for i = 1,...,N,
- if n_max is even, also J = j, x = j(j+1)/Y, weight 2d/Y^{2N+1}, where Y = Y(j) -> inf and Y^{n_max}/j -> 0.
All x tend to infinity, and y takes exactly the values y_i and Y. The sum of w(1+y^{n_max-2})/x tends to 0. For 1 <= q <= n_max - 1 the sum of w y^q tends to 2(q!)^2, by (3.1), by the choice of d, and because Y^{q-2N-1} -> 0 for q <= 2N. So by section 1 every entry of the total constraint vector v_j (rho plus these states) tends to 0. The total heavy weight tends to 2(1-lambda_N).

**Step 3 (repair lemma).** Let n(x,J) in R^D be the vector of all constraint entries of order <= n_max for a state of unit weight.

**Lemma 3.1.** Let S = {n(x,J) : x >= X0, J >= 1}. The set cone(S) of finite nonnegative combinations is a linear space, and it contains n(1,1).
*Proof.* Fix x >= X0. Expand 2/(3-z) = sum_J 2(2J+1)Q_J(3) P_J(z). The numbers w_J = 2(2J+1)Q_J(3)/x are positive and decay exponentially in J. They are the weights of the poles of A(s,u) = x^2/((x-s)(x-u)), since x/(x-u) = 2/(3-z) at z = 1+2u/x. The spectrum {w_J at mass x, J >= 0} obeys all null constraints. Indeed sum_J w_J P_J(1+2X) = (1/x)/(1-X), so sum_J w_J C(J,b) = 1/x for all b, which gives (su). Moreover sum_J w_J (-1)^J P_J(1+2t/x) = (1/x)/(2+t/x), and
x^2 (1/x)/(2+t/x) [1/(x-s)+1/(x+s+t)] = x^2/((x-s)(x+s+t)) = A(s,-s-t),
which gives (st). As J = 0 has zero entries, sum_{J>=1} w_J n(x,J) = 0 with all w_J > 0. The series converges absolutely, since the entries are polynomial in J up to sign.
Let K_x be the cone of finite nonnegative combinations of {n(x,J) : J >= 1}. If K_x were not a linear space, then 0 would not be a relative interior point of the convex cone K_x. A supporting hyperplane at 0 gives a linear form phi >= 0 on K_x that is not identically zero on K_x. So phi(n(x,J)) >= 0 for all J >= 1, with strict inequality for some J. This contradicts sum w_J phi(n(x,J)) = 0. So K_x is a linear space, and cone(S) = sum_x K_x is one too.
If n(1,1) were not in cone(S), some linear form phi would vanish on cone(S) with phi(n(1,1)) != 0. Every entry of order n of n(x,1) is a constant times x^{1-n}. So phi(n(x,1)) is a polynomial in 1/x that vanishes for all x >= X0. It vanishes identically, also at x = 1. This is a contradiction. QED

**Step 4.** Let W = cone(S). Choose a basis e_1,...,e_r of W and write each +e_i and -e_i as a finite nonnegative combination of elements of S. So every v in W is a finite nonnegative combination of elements of S with total weight at most C|v|, where C depends only on X0 and n_max. The vector v_j lies in W, because its heavy states lie in S for large j and n(1,1) is in W. Hence -v_j is such a combination, with total weight at most C|v_j| -> 0. Add these states. The spectrum now satisfies all constraints of order <= n_max exactly, has x >= X0 for all heavy states, and has g_{1,0} = 1 + 2(1-lambda_N) + o(1).

Give the rho any f != 0, and set f = 0 for all heavy spin-one states. This obeys (0.1). It gives Pi and F with a single pole, so F = O(1/s). Then b_1 = b_2 = sqrt2 f and a_1 = f^2, so b1~ = b2~ = sqrt(2/g_{1,0}) -> sqrt(2/(3-2 lambda_N)). This proves (b), and (c) follows with section 2. QED

## 4. The limit n_max -> inf: Theorem 2, and the b1 coordinate: Theorem 3

**Step 1 (a weight with explicit polynomials).** Let W(x) = pi x/sinh(pi x) on the real line. From int sinh(sx)/sinh(pi x) dx = tan(s/2), |s| < pi, differentiation in s gives
int e^{2xt} W(x) dx = (pi/2)/cos^2 t, |t| < pi/2. (4.1)
Define polynomials P_n (degree n) by the generating function
sum_n P_n(x) v^n = e^{2x arctan v}/(1+v^2).
Replacing (x,v) by (-x,-v) shows P_n(-x) = (-1)^n P_n(x). At x = 0 we read off P_{2k}(0) = (-1)^k. By (4.1) and cos^2(arctan v + arctan w) = (1-vw)^2/((1+v^2)(1+w^2)),
int (sum P_n v^n)(sum P_m w^m) W dx = (pi/2)/(1-vw)^2 = (pi/2) sum (n+1)(vw)^n.
So int P_n P_m W dx = (pi/2)(n+1) delta_nm. Let S_N = sum_{k=0}^N 1/(2k+1) and
p(x) = S_N^{-1} sum_{k=0}^N (-1)^k P_{2k}(x)/(2k+1).
Then p is even, has degree 2N, p(0) = 1, and int p^2 W dx = (pi/2)/S_N. (4.2)

**Step 2 (comparison).** For t > 0, cosh(theta) >= 1 + theta^2/2 gives K_0(t) = int_0^inf e^{-t cosh(theta)} dtheta <= sqrt(pi/(2t)) e^{-t}. So K_0(t) sinh t <= sqrt(pi/(2t)) (1-e^{-2t})/2 <= sqrt(pi)/2, because 1-e^{-2t} <= min(2t,1) <= sqrt(2t). (4.3)

**Step 3.** Put q(y) = p(2 sqrt(y)/pi). It is a polynomial of degree N in y with q(0) = 1. With y = t^2 and then t = pi x/2, (4.3) gives
lambda_N <= int q^2 dnu = int_0^inf p(2t/pi)^2 4t K_0(2t) dt <= 2 sqrt(pi) int_0^inf p(2t/pi)^2 t/sinh(2t) dt = (pi^{3/2}/2) int_0^inf p^2 W dx = (pi^{3/2}/4)(pi/2)/S_N = pi^{5/2}/(8 S_N).
S_N diverges like (1/2) log N, so lambda_N -> 0. The sequence lambda_N does not increase by definition. So V(n_max) decreases to sqrt(2/3). As lambda_N > 0, V(n_max) > sqrt(2/3) for every finite n_max. QED

The bound decays only like 1/log n_max. This agrees with the slow numerical convergence reported in arXiv:2606.19420.

**Proof of Theorem 3.** Let rho be the share of the rho in a_1, and let G_1 be the heavy spin-one weight. By (0.1) and Cauchy-Schwarz the heavy part of b_1 is at most sqrt((1-rho)a_1 2G_1), and the heavy part of b_2 is at most 1/X0 times that. As the rho contributes equally to b_1 and b_2 and 0 <= 1-1/x <= 1,
|b1~ - b2~| <= sqrt(2(1-rho)). (4.4)
Also b2~ <= sqrt(rho) sqrt(2c/g_{1,0}) + sqrt2/X0 <= sqrt(rho) Vup + sqrt2/X0. With b2~ >= Vup - eta this gives sqrt(rho) >= 1 - delta, delta = (eta+sqrt2/X0)/Vup. If delta <= 1 then 1-rho <= 2 delta. If delta > 1 then 1-rho <= 1 < 2 delta. Insert this in (4.4) to get |b1~-b2~| <= 2 sqrt(delta).
For a maximising sequence take Vup^2 = 2/(1+2(1-lambda_N)/(1+K_N/X0)). By section 2 it bounds 2c/g_{1,0}, and it tends to V_N^2. So eta -> 0 and X0 -> inf, and b1~ - b2~ -> 0. The replacement f -> -f for all states changes the sign of F and of all b_k, and it leaves Pi and M unchanged. QED

## 5. A crossing-symmetric amplitude with an exact gap

Let 0 < eps <= 1/200, alpha(s) = 1 + eps(s-1), and
M_eps(s,u) = eps (2(s+u)-1) Gamma(1-alpha(s)) Gamma(1-alpha(u)) / Gamma(2-alpha(s)-alpha(u)).
It is symmetric. Its poles in s are at s_n = 1 + n/eps, n = 0,1,2,.... With N = n + eps (from here on N has this meaning) we have s_n = N/eps. Near s = s_n, M_eps ~ R_n/(s_n - s) with
R_n = (2(s_n+u)-1) (alpha(u))_n / n!. (5.1)
For n = 0, R_0 = 1+2u = P_1(1+2u). So the state at mass 1 has spin one only, with c = 1. All other states have x >= s_1 = 1 + 1/eps.

*High energy.* Let X = alpha(s) and let |s| run through circles with X crossing the positive axis at half-integers. For fixed u, Gamma(1-X)/Gamma(2-alpha(u)-X) = Gamma(X+alpha(u)-1) sin(pi(X+alpha(u)-1)) / (Gamma(X) sin(pi X)). By Stirling's formula this is O(|X|^{alpha(u)-1}) for Re X >= 0. The left form gives the same for Re X <= 0. So M_eps = O(|s|^{alpha(u)}) = o(s) for real u < 1. For fixed t, alpha(s)+alpha(u) = A := 2 - 2eps - eps t is constant and s+u = -t. Then Gamma(1-X)Gamma(1-A+X) = (pi/sin(pi X)) Gamma(X+1-A)/Gamma(X), which is O(|X|^{1-A}) for Re X >= 0 on these circles. The substitution X -> A-X covers Re X <= 0. As 1-A = -1+2eps+eps t < 1 for t near 0, M_eps = o(s).

*Normalisation.* M_eps(s,0) = (2s-1) Gamma(1+eps) Gamma(eps(1-s))/Gamma(eps(2-s)). So the coefficient of s is
g(eps) = [Gamma(1+eps)Gamma(eps)/Gamma(2eps)] [2 + eps(psi(eps)-psi(2eps))] = 3 + O(eps^2), (5.2)
because the first factor is 2Gamma(1+eps)^2/Gamma(1+2eps) = 2+O(eps^2) and eps(psi(eps)-psi(2eps)) = -1/2 + eps(psi(1+eps)-psi(1+2eps)).

**Proposition 5.1.** There is a constant C such that for all 0 < eps <= 1/200, n >= 1 and J >= 0 the Legendre coefficient R_{n,J} of R_n in z = 1+2u/s_n satisfies
R_{n,J} >= -(C/eps) n^{-1/4} (2J+1) Q_J(zeta_n), zeta_n = 1 + 2s_1/s_n = 1 + 2(1+eps)/N.

The proof is in section 6. (In exact arithmetic all R_{n,J} are nonnegative for n <= 40 and the values of eps in the checker. We do not need or claim this for all n.)

**Proof of Theorem 4.** Put kappa_n = (C/(2eps)) s_n n^{-1/4} and
Mhat = M_eps + sum_{n>=1} kappa_n [ s/(s_n(s_n-s)(s_1-u)) + u/(s_n(s_n-u)(s_1-s)) ] + Lam [1/(s_1-s) + 1/(s_1-u)], Lam = s_1 T, T = sum_n kappa_n/s_n^2.
Here T = (C/2) sum n^{-1/4}/(n+eps) <= C' uniformly in eps. The sums converge locally uniformly away from the poles, and Mhat is symmetric.

*Positivity.* The pole at s = 1 is unchanged. For u = s_n(z-1)/2,
1/(s_1-u) = (2/s_n)/(zeta_n - z) = (2/s_n) sum_J (2J+1)Q_J(zeta_n)P_J(z). (5.3)
The added residue at s = s_n contains kappa_n/(s_1-u), whose coefficients (C/eps)n^{-1/4}(2J+1)Q_J(zeta_n) compensate the bound of Proposition 5.1. For n >= 2 this is all. At s = s_1 there are also the terms sum_n kappa_n [1/(s_n-u) - 1/s_n] + Lam. By (5.3) with s_n in place of s_1 the coefficients with J >= 1 are nonnegative. For -s_1 <= u <= 0 we have |u/(s_n(s_n-u))| <= s_1/s_n^2, so the J = 0 coefficient of the sum is at least -s_1 T = -Lam. So all partial-wave weights of Mhat are nonnegative.

*High energy.* On the circles used above, |s| = s_m + 1/(2eps), one has |s_n - s| >= |n-m-1/2|/eps. Therefore sum_n kappa_n/(s_n|s_n-s|) <= (C/2) sum_n n^{-1/4}/|n-m-1/2| = O(m^{-1/4} log m) -> 0. So the first added sum is o(s) at fixed u. The second is O(1/s). At fixed t near 0 the same estimates hold with u = -s-t, since | |s+t| - s_n | >= (|n-m-1/2|/eps) - |t|. Hence Mhat = o(s) in both cases.

*Constraints.* Contour integrals of Mhat/s^{k+1}, k >= 1, over these circles vanish in the limit at fixed u and at fixed t. This gives the su and st sum rules of all orders. The partial-wave expansions converge for |u| < s_1 at each heavy pole, and for 0 <= u < 1 the su sums have nonnegative terms, so all sums in section 0 converge absolutely.

*Normalisation.* The coefficient of s in Mhat at u = 0 is g(eps) + sum kappa_n/(s_n^2 s_1) + Lam/s_1^2 = g(eps) + 2T/s_1 <= 3 + C1/s_1, since eps <= 2/s_1. With c = 1, one-pole Pi and F, and f = 0 for heavy states, b1~ = b2~ = sqrt(2/g_{1,0}) >= sqrt(2/(3+C1/s_1)).

Given M'^2 >= 201 take eps = 1/(M'^2-1). Then s_1 = M'^2 exactly. So liminf V(inf,M') >= sqrt(2/3). On the other hand V(inf,M') <= V(n_max,M') for every n_max, so limsup V(inf,M') <= V(n_max) for every n_max, and this tends to sqrt(2/3) by Theorem 2. QED

## 6. Proof of Proposition 5.1

C denotes constants that do not depend on n, J or eps in (0,1/200]. Put tau = (1-z)/2. Then alpha(u) = 1 - eps - N tau =: a. Write [x^m] for a coefficient of a Laurent series in x.

**Step 1 (two end parts).** Let Lambda_J(p) = sum_{k=0}^J (-1)^k (J+k)!/((J-k)! k!) p^{-k-1}. For Re p > 0 it equals int_0^inf P_J(1-2tau)e^{-p tau} dtau. Splitting off tau > 1 and using P_J(-1-2v) = (-1)^J P_J(1+2v) gives, for all p != 0,
int_0^1 P_J(1-2tau) e^{-p tau} dtau = Lambda_J(p) + (-1)^J e^{-p} Lambda_J(-p). (6.1)
Let T' = (a)_{n-1}/(n-1)! = [x^{n-1}] (1-x)^{-1+eps} e^{-pτ} at p = N L(x). Since a+n-1 = N(1+z)/2 - 2eps,
R_n = q T', q = (2/(eps n)) (a+n-1)(a+n-1+3eps/2) = (N^2/(2 eps n)) (1+z-4eps/N)(1+z-eps/N). (6.2)
Multiplication of e^{-p tau} by tau is -d/dp. So R_{n,J}/(2J+1) = int_0^1 P_J(1-2tau) R_n dtau is obtained by applying the corresponding differential operator to (6.1), setting p = N L(x), multiplying by (1-x)^{-1+eps} and taking [x^{n-1}]. The two terms of (6.1) give two parts.

*First part.* For T' alone it is U_J = [x^{n-1}] (1-x)^{-1+eps} Lambda_J(N L(x)). For R_n it follows from the U_K by the three-term recurrence that expresses multiplication by z. That recurrence holds for Lambda_J because it holds under the integral for Re p > 0. So for J <= n-3 the first part times 2J+1 is the P_J coefficient of q(z) sum_{K<=n-1} (2K+1)U_K P_K(z).

*Second part.* With p = -p', the operator turns e^{-p}Lambda_J(-p) into e^{p'} times qhat(-d/dp')Lambda_J(p'), where qhat(v) = q at tau = 1-v, so qhat(v) = (2/(eps n))(N v - 2eps)(N v - eps/2). Substitute x = -xi/(1-xi). Then L(x) = -L(xi), dx = -dxi/(1-xi)^2, x^{-n} = (-1)^n xi^{-n}(1-xi)^n and (1-x)^{N-1+eps} = (1-xi)^{1-eps-N}. The second part becomes -(-1)^{n-J} V_J with
V_J = [xi^{n-1}] (1-xi)^{-1-2eps} (2/(eps n)) ((N d/dp + 2eps)(N d/dp + eps/2) Lambda_J)(N L(xi)).
For phi(xi) = h(N L(xi)) we have N h'(N L) = (1-xi) dphi/dxi, and (1-xi)^{-1-2eps}((1-xi)d/dxi + 2eps)psi = d/dxi[(1-xi)^{-2eps} psi]. As [xi^{n-1}] d/dxi = n [xi^n],
V_J = (2/eps) [xi^n] (1-xi)^{-2eps} (N Lambda_J' + (eps/2) Lambda_J)(N L(xi)). (6.3)
In sum, for J <= n-3,
R_{n,J} = (coefficient of P_J in q sum_{K<=n-1}(2K+1)U_K P_K) - (-1)^{n-J}(2J+1)V_J. (6.4)

**Step 2 (the first part is nonnegative).** The method follows the double-contour argument of arXiv:2201.11575, section 4.1, for superstring residues. Here the two weights differ.

By direct expansion of the residue, Lambda_J(p) = J! p^J Res_{k=0} e^k/(k^{J+1}(k+p)^{J+1}). Put p = N L(x) and k = N b. Then substitute b = L(i) and x = (o-i)/(1-i), so that L(x) = L(o)-L(i), db = di/(1-i) and dx = do/(1-i) at fixed i. The circle |x| = const with b much smaller becomes a contour with |i| < |o|. Collecting powers of 1-i gives
U_J = J! N^{-J-1} Res_{i=0} Res_{o} (1-o)^{-1+eps}(1-i)^{-1-2eps} / (L(o)L(i)) * (o-i)^{-(n-J)} D^J, D = (1/L(i) - 1/L(o))/(o-i), (6.5)
that is, the coefficient of i^{-1}o^{-1} in the expansion for |i| < |o|. Each factor has nonnegative coefficients for J <= n-1:
- x/L(x) = int_0^1 (1-x)^s ds. So 1/L(x) = 1/x - f(x) with x f(x) = int_0^1 (1-(1-x)^s) ds, and (1-x)^s has coefficients -s(1-s)...(m-1-s)/m! <= 0 for m >= 1. So f = sum f_m x^m with f_m >= 0. Hence D = 1/(io) + sum_{m>=1} f_m (o^m - i^m)/(o-i) has nonnegative coefficients.
- (o-i)^{-(n-J)} with n-J >= 1 has nonnegative coefficients in the region |i| < |o|.
- x(1-x)^{-1-2eps}/L(x) = int_0^1 (1-x)^{s-1-2eps} ds. The exponents are negative, so all coefficients are nonnegative.
- x(1-x)^{-1+eps}/L(x) = int (1-x)^{-b} db over b in (-eps, 1-eps). Its x^m coefficient is int (b)_m db/m!. For 0 < b < eps the sum (b)_m + (-b)_m = b[(1+b)_{m-1} - (1-b)_{m-1}] is nonnegative, and (b)_m >= 0 for b >= 0. As eps <= 1/2 the integral is nonnegative.

So U_K >= 0 for K <= n-1. Multiplication by 1+z-c with 0 <= c <= 1 maps nonnegative Legendre coefficients to nonnegative ones, since z P_J = ((J+1)P_{J+1}+J P_{J-1})/(2J+1). As 4eps/N < 1, the first part in (6.4) is nonnegative. Hence
R_{n,J} >= -(2J+1)|V_J| for 0 <= J <= n-3. (6.6)

**Step 3 (a bound for Lambda_J).**
**Lemma 6.1.** For J >= 0 and complex p with |p| >= 4(J+1): |Lambda_J(p)| <= 3 sqrt(J+1) |p|^{-1} exp(-Z Re(1/p) + 2(J+1)^3/|p|^2).
*Proof.* J = 0 is clear. For J >= 1 take the circle |k| = J in the residue formula. Then |Lambda_J| <= J! J^{-J} |p|^{-1} max exp(Re k - (J+1) Re log(1+k/p)). As |k/p| <= 1/4, |log(1+k/p) - k/p| <= (2/3)|k/p|^2. So the exponent is at most J|1-(J+1)/p| + (2/3)(J+1)J^2/|p|^2. Use |1-v| <= 1 - Re v + |v|^2/2. The exponent is at most J - Z Re(1/p) + J(J+1)^2/(2|p|^2) + (2/3)(J+1)J^2/|p|^2 <= J - Z Re(1/p) + 2(J+1)^3/|p|^2. Finally J! <= e sqrt(J) (J/e)^J. QED

**Step 4 (J <= J* := 3 sqrt(N) log N).** Let n >= n0, with n0 an absolute constant that is enlarged when needed. In particular J* <= n-3. In (6.3) deform the contour to the cut [1,inf). This is allowed because L(xi) vanishes only at xi = 0 on the principal sheet, the integrand decays at infinity, and the singularity at xi = 1 is integrable. With xi = 1+r and r = e^{-l},
|V_J| <= (2/(pi eps)) int_0^inf (1+r)^{-n-1} r^{-2eps} |N Lambda_J'(p) + (eps/2) Lambda_J(p)| dr, p = N(l + i pi). (6.7)
Here |p| >= pi N. Cauchy's estimate for Lambda_J' on the disc of radius |p|^2/(2(Z+|p|)) <= |p|/2 around p, in which |1/p'-1/p| <= 1/(Z+|p|), together with Lemma 6.1 and J^3/N^2 = O(1), Z/N <= C log^2 N, gives
|N Lambda_J' + (eps/2)Lambda_J| <= C sqrt(J+1) N^{-1} log^2 N exp(-Z l/(N(l^2+pi^2))). (6.8)

*Part r > 1.* There l < 0, and the last exponential is at most e^{Z/(2 pi N)} <= e^{C log^2 N}. As int_1^inf (1+r)^{-n-1} dr = 2^{-n}/n, this part of the integral is at most e^{-n/2} for n >= n0.
*Part l in (0,1).* (1+r)^{-n-1} <= (1+1/e)^{-n} <= e^{-0.3 n}.
*Part l >= 1.* Put delta = 1/200, gam^2 = 1-2eps-delta and X = l + pi^2/l. Then Z l/(N(l^2+pi^2)) = Z/(N X), and gam^2 l >= gam^2 X - pi^2. So
(1-2eps) l + Z/(N X) >= delta l + gam^2 X + Z/(N X) - pi^2 >= delta l + 2 gam sqrt(Z/N) - pi^2.
Hence int_1^inf e^{-(1-2eps)l - Z/(NX)} dl <= (e^{pi^2}/delta) e^{-2 gam sqrt(Z/N)}.
As sqrt Z >= J, altogether
|V_J| <= (C/eps) sqrt(J+1) N^{-1} log^2 N [ e^{-2 gam J/sqrt N} + e^{-n/4} ]. (6.9)

*Comparison with Q_J.* For xi > 0, Q_J(cosh xi) = sum_{k>=0} c_k e^{-(J+1+2k)xi} with c_k > 0 and c_0 = sqrt(pi) Gamma(J+1)/Gamma(J+3/2) (the classical expansion sqrt(pi) Gamma(J+1)/Gamma(J+3/2) e^{-(J+1)xi} 2F1(1/2,J+1;J+3/2;e^{-2xi})). (6.10)
Since Gamma(J+3/2)/Gamma(J+1) <= sqrt(J+1), Q_J(cosh xi) >= e^{-(J+1)xi}/sqrt(J+1). Let cosh th_n = zeta_n. Then sinh(th_n/2) = sqrt((1+eps)/N) and th_n <= 2 sqrt((1+eps)/N). Hence
|V_J|/Q_J(zeta_n) <= (C/eps) (J+1) N^{-1} log^2 N [ exp(2J(sqrt(1+eps)-gam)/sqrt N) + e^{-n/5} ].
For eps <= 1/200, sqrt(1+eps) - gam <= 1.0025 - 0.9924 = 0.0101. With J <= 3 sqrt N log N the exponential is at most N^{0.061}. So the ratio is at most (C/eps) N^{-1/2+0.061} log^3 N <= (C/eps) n^{-1/4}. With (6.6) this proves the proposition for J <= J*, n >= n0.

**Step 5 (J > J*, n >= n0).** Let E be the ellipse z = cosh(2th_n + i phi). Neumann's formula gives R_{n,J} = ((2J+1)/(2 pi i)) int_E R_n(z)Q_J(z) dz. By (6.10) |Q_J(z)| <= Q_J(cosh 2th_n) <= e^{-(J+1)th_n} Q_J(zeta_n) on E. As th_n/2 = arsinh(sqrt((1+eps)/N)) >= N^{-1/2}(1-1/(6N)), J th_n >= 5.9 log N for J > J*. So
|R_{n,J}| <= C (2J+1) N^{-5.9} Q_J(zeta_n) max_E |R_n|. (6.11)
*Claim:* max_E |R_n| <= (C/eps) N^{5.1}.
For the right half of E write z = cosh(2th_n+2i psi), |psi| <= pi/4. Then a = b0 + N sinh^2(th_n+i psi) with b0 = 1-eps. For the left half use a' = 1-n-a, for which (a)_n = (-1)^n (a')_n and a' = b0 + N sinh^2(th_n + i psi) with b0 = 2eps. In both cases |R_n| <= (C N/eps) |(a)_n|/n!, with a' for a on the left half. Write a = xr + i yi. Then xr = b0 + N(sinh^2 th_n cos^2 psi - cosh^2 th_n sin^2 psi) and yi = 2N sinh th_n cosh th_n sin psi cos psi. Since N sinh^2 th_n = 4(1+eps)(1+(1+eps)/N) <= 4.03 for n >= n0, xr <= 5.03. Also xr >= -0.52 N, and with m = -xr we have N cosh^2 th_n sin^2 psi <= m + 6 and |yi| <= 2 sqrt(4.03(m+6)).
We use |Gamma(n+a)| <= Gamma(n+xr).
- If xr >= 1/2, then a lies in a fixed compact set, 1/|Gamma(a)| <= C, and Gamma(n+xr)/n! <= C n^{xr-1} <= C n^{4.03}.
- If xr < 1/2, then 1/|Gamma(a)| = |Gamma(1-a) sin(pi a)|/pi <= Gamma(1+m) e^{pi|yi|}. So |(a)_n|/n! <= B(m) e^{pi |yi|} with B(m) = Gamma(1+m)Gamma(n-m)/Gamma(n+1) and -1/2 < m <= 0.52 n + 1. B is log-convex in m, B(-1/2) <= C, and B(0.6 n) <= C n e^{-0.67 n} by Stirling's formula. By convexity log B(m) <= C + log n * (m+1/2)/(0.6n) - m <= C - 0.9 m. (For n >= n0 the logarithmic term is below 0.1 m + 1.) So the product is at most C exp(-0.9 m + 2 pi sqrt(4.03(m+6))) <= C.
This proves the claim. Then (6.11) gives |R_{n,J}| <= (C/eps) N^{-0.8}(2J+1)Q_J(zeta_n), which is stronger than needed.

**Step 6 (n < n0).** R_n vanishes for J > n+1. For J <= n+1, |R_{n,J}| <= (2J+1) max_{[-1,1]}|R_n| <= (C/eps)(2J+1), because eps R_n is bounded for bounded n. As zeta_n <= 3 and J <= n0+1, Q_J(zeta_n) >= Q_{n0+1}(3) > 0. So the bound holds with a suitable C. This completes the proof of Proposition 5.1. QED

## 7. What is used and what stays open

Used: the sum rules and positivity conditions of section 0, and nothing about the scalar sector. Lemma 3.1 uses that all heavy masses x >= X0 are allowed.
The constants C1 and M1 in Theorem 4 are not computed. It is not claimed that M_eps itself has nonnegative partial waves at all levels. The rate in Theorem 2 is an upper bound, and no matching lower bound is claimed.
E
grep -n ';' proof.md | head; python3 -I - <<'E'
import math
print(math.sqrt(1.005)-math.sqrt(1-.015), 6*(math.sqrt(1.005)-math.sqrt(.985)))
import mpmath as mp
for n in (200,2000):
    B=lambda m:mp.log(mp.gamma(1+m)*mp.gamma(n-m)/mp.gamma(n+1))
    print(max(B(m)+.9*m for m in [-.5+k*(.52*n+1.5)/400 for k in range(401)]), B(-.5),B(.6*n)+.67*n)
E
````

### TOOL RESULT  2026-12-25T23:33:54

````
237:*Comparison with Q_J.* For xi > 0, Q_J(cosh xi) = sum_{k>=0} c_k e^{-(J+1+2k)xi} with c_k > 0 and c_0 = sqrt(pi) Gamma(J+1)/Gamma(J+3/2) (the classical expansion sqrt(pi) Gamma(J+1)/Gamma(J+3/2) e^{-(J+1)xi} 2F1(1/2,J+1;J+3/2;e^{-2xi})). (6.10)
0.010025220724210637 0.060151324345263824
-2.52741873969828 -2.07741873969828 -2.12850156010748
-3.67814878684569 -3.22814878684569 -8.70198221658734
````

## ASSISTANT  2026-12-25T23:36:23

The proof is written and my line-by-line reread holds. Next I test the identities as they are now worded, using separate exact code, and check every equation number I cite against the sources.

### TOOL CALL Bash  2026-12-25T23:36:41

````
command:
cd /WORK/out; sed -i 's/e^{-pτ}/e^{-p tau}/' proof.md; grep -nP '[^\x00-\x7F]' proof.md | head -3
cat > src/identities.py <<'E'
"""Exact tests of the identities (1.2), rho entries, Lemma 3.1, (6.4) and U_K >= 0 of proof.md.
Run: python3 -I identities.py   (standard library only)"""
from fractions import Fraction as F
from math import comb, factorial as f
def C(J,q):
    r=F(1)
    for i in range(q): r*=J*(J+1)-i*(i+1)
    return r/f(q)**2
# ---- constraint entries from the raw definition: polynomials in (s,t) truncated at total degree n
def st_raw(x,J,n,k):
    """left (min form) minus right, coefficient of s^k t^(n-k), unit weight"""
    left=F(0)
    for a in range(n+1):
        b=n-a; m=C(J,min(a,b))*F(x)**(1-n)
        if k>=a: left+=m*(-1)**b*comb(b,k-a)
    # right: x^2 (-1)^J sum_q C(J,q)(t/x)^q * [sum_m s^m/x^(m+1) + sum_m (-1)^m (s+t)^m/x^(m+1)]
    q=n-k; right=C(J,q)*F(x)**(-q-k-1)
    for i in range(n-k+1):
        m=n-i; right+=C(J,i)*F(x)**(-i-m-1)*(-1)**m*comb(m,k)
    return left-F(x)**2*(-1)**J*right
bad=0
for n in range(2,9):
    for k in range(1,n+1):
        want=2 if n==2 else 0
        bad+= st_raw(1,1,n,k)!=want
    for J in range(1,8):
        for x in (F(7,2),F(11)):
            if n==2:
                for k in (1,2): bad+= st_raw(x,J,2,k)!=-(J*(J+1)-2*(1-(-1)**J))/x
    for k in range(1,n+1): bad+= st_raw(F(5),0,n,k)!=0
print("rho, J=0 and order-2 entries: mismatches",bad)
# ---- (6.4)
def mul(a,b,M):
    r=[F(0)]*M
    for i,p in enumerate(a[:M]):
        if p:
            for j,q in enumerate(b[:M-i]): r[i+j]+=p*q
    return r
def inv(a,M):
    r=[F(0)]*M; r[0]=1/a[0]
    for m in range(1,M): r[m]=-sum(a[i]*r[m-i] for i in range(1,m+1))*r[0]
    return r
def powser(e,M):           # (1-x)^(-e)
    r=[F(1)]
    for m in range(1,M): r.append(r[-1]*(e+m-1)/m)
    return r
def legendre_coeffs(p):    # polynomial in z -> Legendre coefficients, by exact projection
    n=len(p); out=[]
    P=[[F(1)],[F(0),F(1)]]
    for J in range(1,n):
        a=[F(0)]+[F(2*J+1,J+1)*c for c in P[J]]
        for i,c in enumerate(P[J-1]): a[i]-=F(J,J+1)*c
        P.append(a)
    p=p[:]; out=[F(0)]*n
    for J in range(n-1,-1,-1):
        out[J]=p[J]/P[J][J]
        for i,c in enumerate(P[J]): p[i]-=out[J]*c
    return out
def pm(a,b):
    r=[F(0)]*(len(a)+len(b)-1)
    for i,p in enumerate(a):
        for j,q in enumerate(b): r[i+j]+=p*q
    return r
mis=neg=0; negR=0
for eps in (F(1,200),F(1,50),F(1,7)):
    for n in range(3,12):
        N=n+eps; M=2*n+6
        # a(z)=1-eps-N(1-z)/2
        a0,a1=1-eps-N/2,N/2
        R=[F(1)]
        for i in range(n): R=pm(R,[a0+i,a1])
        R=pm(R,[(a0+n-1+3*eps/2)*2/eps/f(n),a1*2/eps/f(n)])
        RJ=legendre_coeffs(R); negR+=sum(c<0 for c in RJ)
        Lx=[F(1,m+1) for m in range(M)]          # L(x)/x
        Li=inv(Lx,M); pw=[[F(1)]+[F(0)]*(M-1)]
        for _ in range(n+4): pw.append(mul(pw[-1],Li,M))   # pw[k]=(x/L)^k
        def ext(series_e,deg,terms):              # [x^deg] (1-x)^(-e) sum c_k L^-k
            s=powser(series_e,M); tot=F(0)
            for k,c in terms: tot+=c*mul(s,pw[k],deg+k+1)[deg+k]
            return tot
        lam=lambda J:[(k+1,F((-1)**k*f(J+k),f(J-k)*f(k))/N**(k+1)) for k in range(J+1)]
        U=[ext(1-eps,n-1,lam(K)) for K in range(n)]
        neg+=sum(u<0 for u in U)
        # q(z)*sum (2K+1)U_K P_K through the recurrence
        c=[(2*K+1)*U[K] for K in range(n)]
        for sh in (4*eps/N,eps/N):
            d=[F(0)]*(len(c)+1)
            for K,v in enumerate(c):
                d[K]+=(1-sh)*v; d[K+1]+=v*F(K+1,2*K+1)
                if K: d[K-1]+=v*F(K,2*K+1)
            c=d
        c=[v*N*N/(2*eps*n) for v in c]
        for J in range(n-2):
            l=lam(J)
            t=[(k,eps/2*v) for k,v in l]+[(k+1,-k*v) for k,v in l]   # N*Lambda' at p=N L: -k c_k L^-(k+1)
            V=2/eps*ext(2*eps,n,t)
            mis+= RJ[J]!=c[J]-(-1)**(n-J)*(2*J+1)*V
print("identity (6.4): mismatches",mis," negative U_K:",neg," negative R_{n,J}:",negR)
raise SystemExit(bool(bad or mis or neg))
E
timeout 110 python3 -I src/identities.py | tee runs/identities.log
P="python3 -I /TOOLS/read_paper.py"
for w in '(20)' '(22)' '(46)' '(50)' '(62)' '(65)' 'converge' 'it to describe the kink' 'repeat such an'; do echo "== $w"; $P 2606.19420 --grep "$w" 2>/dev/null | cut -c1-260 | head -5; done
for w in '(33)' '(38)'; do echo "== 2203 $w"; $P 2203.11950 --grep "$w" | cut -c1-220| head -3; done
for w in '(44)' 'ndetermin' 'cos'; do echo "== 2211 $w"; $P 2211.12488 --grep "$w" | cut -c1-260| head -4; done
````

### TOOL RESULT  2026-12-25T23:36:42

````
rho, J=0 and order-2 entries: mismatches 0
identity (6.4): mismatches 0  negative U_K: 0  negative R_{n,J}: 0
== (20)
== (22)
  319: (22)
== (46)
  535: (46)
== (50)
  573: (50)
== (62)
  694: (62)
== (65)
  718: (65)
== converge
  120: This can be regarded as the full non-perturbative propagator of an off-shell probe “photon” (or rather its non-Abelian counterpart, a $U(N_{f})_{V}$ “gluon”), and it often goes by the name of hadronic vacuum polarization . As usual, such integra
  644: which converges quite fast with the number of null constraints. All the bounds on $|\tilde{b}_{k}|$ with $k\geq 2$ turn out to be numerically the same.
  686: We can strengthen the bounds by imposing spectral assumptions that bring us closer to large $N$ QCD. The first step in this direction is to integrate back into the EFT the lowest-lying meson, the rho. We take a spin-one particle at mass $m_{\rho}=M$, an
  688: Figure 6 : Exclusion plot in the upper half plane of normalized form factor couplings $\tilde{b}_{1}$ and $\tilde{b}_{2}$ with the rho meson included in the spectrum, for several values of the cutoff $M^{\prime}/m_{\rho}$, with $n_{\text{max}}=7$. The b
  720: This rules in the vertical line drawn in black in figure 6 . While it is currently well within the bounds, we expect it to describe the kink in the limit of $n_{\text{max}}\to\infty$. With every increase of $n_{\text{max}}$, the value of $\tilde{b}_{1},
== it to describe the kink
  720: This rules in the vertical line drawn in black in figure 6 . While it is currently well within the bounds, we expect it to describe the kink in the limit of $n_{\text{max}}\to\infty$. With every increase of $n_{\text{max}}$, the value of $\tilde{b}_{1},
== repeat such an
  720: This rules in the vertical line drawn in black in figure 6 . While it is currently well within the bounds, we expect it to describe the kink in the limit of $n_{\text{max}}\to\infty$. With every increase of $n_{\text{max}}$, the value of $\tilde{b}_{1},
== 2203 (33)
  510: (33)
 2137: (33)
== 2203 (38)
  555: (38)
 2172: (38)
== 2211 (44)
  686: (44)
== 2211 ndetermin
 1278: The (Stieltjes) moment problem associated with Eq. ( 42 ) is indeterminate, in the sense that there exist multiple measures $d\mu(x)$ that give rise to this sequence of moments. For instance, asymptotically $K_{0}(\sqrt{x})\to~e^{-\sqrt{x}}$ has the sam
== 2211 cos
 1186: F.R. thanks Jan Albert, Adam Falkowski, Felipe Figueroa, Davide Lombardo, Marcos Marino, Leonardo Rastelli, Antonio Rodriguez, Jullian Sonner, Matteo Tacchi and Piotr Tourkine for important discussions.
 1278: The (Stieltjes) moment problem associated with Eq. ( 42 ) is indeterminate, in the sense that there exist multiple measures $d\mu(x)$ that give rise to this sequence of moments. For instance, asymptotically $K_{0}(\sqrt{x})\to~e^{-\sqrt{x}}$ has the sam
````

### TOOL CALL Bash  2026-12-25T23:36:42

````
command:
cd /WORK/out; cat log.md | cut -c1-200; echo; cut -c1-260 sources.md; tail -25 check_output.txt | cut -c1-220; tail -5 runs/lp_check.log; ls runs src cert | head -60; du -sh runs cert; date -u
````

### TOOL RESULT  2026-12-25T23:36:42

````
# Log (UTC)

- 2026-12-25 19:45. Read the problem entry. No earlier issue names the problem.
- 2026-12-25 19:47. Read section 3.3 of arXiv:2606.19420 and section 3.1 and appendix B of arXiv:2211.12488.
- 2026-12-25 19:50. Reduced the question to a Stieltjes moment problem with moments (q!)^2. A first version left out the q = 1 moment and gave a weaker bound. Corrected.
- 2026-12-25 19:53. Linear programs in double precision agree with the limit for orders 3 and 4. From order 5 on they are unreliable at large gap (dead end).
- 2026-12-25 19:54. Explicit spectra in 120-digit arithmetic reach the predicted limit for orders 4, 5, 6. A first run had a scalar-weight bug, now fixed. Orders 7 and 8 are not verified, because some
- 2026-12-25 19:55. Decision: attempt a full proof.
- 2026-12-25 23:04. Prior-work search done. The value and the moment method are public (arXiv:2211.12488, eqs (38)-(45) and appendix B). Its eq. (44) reproduces the finite-order values for 2, 4, 6 and

# Sources opened

- https://arxiv.org/abs/2606.19420 : conventions, eqs (62)-(65), and the open statement in section 3.3.
- https://arxiv.org/abs/2211.12488 : section 3.1 and appendix B, the moment argument for the pion amplitude, and the remark after eq. (25).
- https://arxiv.org/abs/2203.11950 : count of null constraints and meaning of the Mandelstam order (a few lines only).
- https://arxiv.org/abs/2008.12698 : Theorem 7.1, Carleman's condition for the Stieltjes moment problem.
- https://arxiv.org/abs/2610.31578 : abstract and a word search, no treatment of this kink found.
- https://arxiv.org/abs/2612.41357 : sections 6.2, 6.3, 6.4.3, 6.7 and appendix F.1. Positive impact-parameter profile K₀, and the one-third share of the rho in pion scattering.
- https://arxiv.org/abs/2610.31578 : text around eqs (65)-(67) and appendix H. Massive-pion version of the 1/3 endpoint, which relies on arXiv:2211.12488.
- https://arxiv.org/abs/2203.11950 : section 5.2, the numerical gap study with an isolated rho.
- https://inspirehep.net : citation lists of arXiv:2606.19420 (12 records) and arXiv:2211.12488 (94 records).
    n_max=13,14: lambda=0.50560133 V=1.002812487 K<=4.48e+19
CLAIM 1: PASS  dual functional: heavy states obey Phi >= -K/x, so b2^2 <= 2/(3-2 lambda_N) + O(1/M'^2)   [1s]
    lambda_N against its bound: N=1: 0.75 <= 1.64001, N=5: 0.527455 <= 1.16423, N=10: 0.449933 <= 1.00266, N=25: 0.369375 <= 0.83754
CLAIM 2: PASS  lambda_N <= (pi^{5/2}/8)/sum_{k<=N} 1/(2k+1) -> 0, so V(n_max) decreases to sqrt(2/3)   [21s]
    n_max=2 M'^2=10000: 73 states, 3 exact equations, b2=1.414213562373, V(n_max)=1.414213562373, ok
    n_max=2 M'^2=4: 73 states, 3 exact equations, b2=1.414213562373, V(n_max)=1.414213562373, ok
    n_max=3 M'^2=10000: 118 states, 8 exact equations, b2=1.154700538379, V(n_max)=1.154700538379, ok
    n_max=3 M'^2=4: 118 states, 8 exact equations, b2=1.154700538379, V(n_max)=1.154700538379, ok
    n_max=4 M'^2=10000: 170 states, 15 exact equations, b2=1.154700538379, V(n_max)=1.154700538379, ok
    n_max=4 M'^2=4: 170 states, 15 exact equations, b2=1.154700538379, V(n_max)=1.154700538379, ok
    n_max=5 M'^2=10000: 227 states, 24 exact equations, b2=1.08515901759, V(n_max)=1.08515901759, ok
    n_max=5 M'^2=4: 227 states, 24 exact equations, b2=1.08515901759, V(n_max)=1.08515901759, ok
    n_max=6 M'^2=10000: 291 states, 35 exact equations, b2=1.08515901759, V(n_max)=1.08515901759, ok
    n_max=6 M'^2=4: 291 states, 35 exact equations, b2=1.08515901759, V(n_max)=1.08515901759, ok
    n_max=7 M'^2=10000: 360 states, 48 exact equations, b2=1.0505120408, V(n_max)=1.0505120408, ok
    n_max=7 M'^2=4: 360 states, 48 exact equations, b2=1.0505120408, V(n_max)=1.0505120408, ok
    n_max=8 M'^2=10000: 436 states, 63 exact equations, b2=1.0505120408, V(n_max)=1.0505120408, ok
    n_max=8 M'^2=4: 436 states, 63 exact equations, b2=1.0505120408, V(n_max)=1.0505120408, ok
CLAIM 3: PASS  exact rational spectra with an exact gap reach V(n_max) (n_max=2..8), control re
[... 1903 more characters cut ...]
````

## ASSISTANT  2026-12-25T23:36:46

Every identity matches exactly, with 0 mismatches. Before I word the novelty claims, I'm rereading what the two closest papers actually state.

### TOOL CALL Bash  2026-12-25T23:36:47

````
command:
cd /WORK/out; P="python3 -I /TOOLS/read_paper.py"
$P 2606.19420 --lines 684-724 | cut -c1-2600; echo ======; $P 2211.12488 --lines 640-705 | cut -c1-900; echo =====; $P 2211.12488 --lines 1270-1290 | cut -c1-1800; tail -2 log.md | cut -c150-900
````

### TOOL RESULT  2026-12-25T23:36:47

````
684: ### 3.3 Including the rho
  685: 
  686: We can strengthen the bounds by imposing spectral assumptions that bring us closer to large $N$ QCD. The first step in this direction is to integrate back into the EFT the lowest-lying meson, the rho. We take a spin-one particle at mass $m_{\rho}=M$, and all other states starting no earlier than a new cutoff $M^{\prime}$. In principle, one should redo the dispersion relation analysis using the refined EFT at energies below $M^{\prime}$ to derive new sum rules and null constraints. As pointed out in Albert and Rastelli (2022) , however, one can formally keep the rho as a high-energy state and simply assume a gap between it and the higher states. The corresponding exclusion plot for various values of the ratio $M^{\prime}/m_{\rho}$ is given in figure 6 . We see that the $su$-pole kink gets excluded, as expected, since that amplitude has an infinite tower of spins degenerate with the rho. The kink swiftly moves down and converges to another point as the new cutoff is pushed to infinity.
  687: 
  688: Figure 6 : Exclusion plot in the upper half plane of normalized form factor couplings $\tilde{b}_{1}$ and $\tilde{b}_{2}$ with the rho meson included in the spectrum, for several values of the cutoff $M^{\prime}/m_{\rho}$, with $n_{\text{max}}=7$. The black line is ruled in by the single rho exchange, descending vertically from $\tilde{b}_{1}=\tilde{b}_{2}=\sqrt{2/3}$. The numerical kinks are expected to converge to this theory as more null constraints are included.
  689: 
  690: In this limit, we probe theories that only contain the rho meson exchange. A single spin-one exchange is not compatible with the better-than-one Regge behavior ( 44 ), but the fact that a nontrivial kink survives this limit points to the existence of a family of allowed solutions which tend to the single rho amplitude in the limit of $M^{\prime}/m_{\rho}\to\infty$. A pion amplitude for such a family was found in Albert and Rastelli (2022) ,
  691: 
  692: $M_{\rho}(s,u)=\frac{m_{\rho}^{2}+2u}{m_{\rho}^{2}-s}\left(\frac{m_{\infty}^{2}}{m_{\infty}^{2}-u}\right)+\frac{m_{\rho}^{2}+2s}{m_{\rho}^{2}-u}\left(\frac{m_{\infty}^{2}}{m_{\infty}^{2}-s}\right)\,,$
  693: 
  694: (62)
  695: 
  696: where $m_{\infty}$ is an arbitrarily large (but finite) auxiliary mass. This amplitude has spin-one states at $m_{\rho}$ and at $m_{\infty}$, so the corresponding two-point function and form factor are
  697: 
  698: $\Pi(s)=\frac{f_{\rho}^{2}}{m_{\rho}^{2}-s}+\frac{f_{\infty}^{2}}{m_{\infty}^{2}-s}\,,\qquad F(s)=\frac{g_{\pi\pi\rho}f_{\rho}m_{\rho}}{m_{\rho}^{2}-s}+\frac{g_{\pi\pi\infty}f_{\infty}m_{\infty}}{m_{\infty}^{2}-s}\,.$
  699: 
  700: (63)
  701: 
  702: The three-point couplings are extracted from the amplitude,
  703: 
  704: $\displaystyle g_{\pi\pi\rho}^{2}=$
  705: $\displaystyle\,6\left(\left(1+\frac{2m_{\infty}^{2}}{m_{\rho}^{2}}\right)\log\left(1+\frac{m_{\rho}^{2}}{m_{\infty}^{2}}\right)-2\right)\frac{m_{\infty}^{2}}{m_{\rho}^{2}}\left(1+\frac{2m_{\infty}^{2}}{m_{\rho}^{2}}\right)\,,$
  706: 
  707: (64)
  708: 
  709: $\displaystyle g_{\pi\pi\infty}^{2}=$
  710: $\displaystyle\,6\left(\left(1+\frac{2m_{\rho}^{2}}{m_{\infty}^{2}}\right)\log\left(1+\frac{m_{\infty}^{2}}{m_{\rho}^{2}}\right)-2\right)\left(2+\frac{m_{\rho}^{2}}{m_{\infty}^{2}}\right)\,.$
  711: 
  712: We note that, despite appearances, the first of these couplings tends to a constant in the limit of $m_{\infty}/m_{\rho}\to\infty$, approaching a theory with a single spin-one meson.
  713: 
  714: These functions satisfy the high energy behavior assumed in ( 45 ) and the unitarity condition ( 22 ) for any value of the couplings $f_{\rho},f_{\infty}$, so they should fall within the allowed region of the exclusion plots. Computing their low-energy expansions and taking the limit of $m_{\infty}\to\infty$ with finite $f_{\rho},f_{\infty}$, we find
  715: 
  716: $\tilde{b}_{1}=\pm\sqrt{\frac{2}{3}}\simeq 0.8165...\,,\qquad\tilde{b}_{2}=\pm\sqrt{\frac
[... 8693 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-25T23:36:48

````
query:
proof convergence large-N pion form factor bootstrap kink sqrt(2/3) isolated rho null constraints limit n_max infinity Stieltjes moment problem

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T23:36:49

````
query:
positive crossing-symmetric meromorphic amplitude spin-one exchange isolated rho UV completion higher spin states pushed to infinity rigorous proof large-N QCD bootstrap github.io OR zenodo

mode:
standard
````

### TOOL RESULT  2026-12-25T23:36:54

````
Web search results for query: "proof convergence large-N pion form factor bootstrap kink sqrt(2/3) isolated rho null constraints limit n_max infinity Stieltjes moment problem"

Links: [{"title":"indico.global","url":"https://indico.global/event/16114/contributions/162740/attachments/74824/145173/Rastelli.pdf"},{"title":"link.springer.com","url":"https://link.springer.com/doi/10.1007/JHEP08(2022)151"},{"title":"Bootstrapping gauge theories","url":"https://arxiv.org/html/2309.12402v3"},{"title":"Gauge Theory Bootstrap: Pion amplitudes and low energy parameters","url":"https://arxiv.org/pdf/2403.10772"},{"title":"link.springer.com","url":"https://link.springer.com/article/10.1007/JHEP08(2022)151"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2309.12402v3"},{"title":"Bootstrapping Pion Form Factors at Large $N$","url":"https://arxiv.org/pdf/2606.19420"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2309.12402"},{"title":"bootstrapping pion form factors at large n 8840 3379b8c0","url":"https://arxivlens.com/PaperView/Details/bootstrapping-pion-form-factors-at-large-n-8840-3379b8c0"},{"title":"The Gauge Theory Bootstrap: Predicting pion dynamics from QCD","url":"https://arxiv.org/pdf/2505.19332"}]

The search didn't turn up a convergence proof, and nothing I found mentions the sqrt(2/3) kink, isolated rho, null constraints, or the Stieltjes moment problem by name. The closest material is a 2026 paper and its surrounding literature on large-N pion bootstraps.

- **Most relevant paper:** Albert, Kosva and Rastelli's "Bootstrapping Pion Form Factors at Large N" (arXiv 2606.19420, June 2026). It studies the vector-current two-point function, the pion vector form factor, and the pion scattering amplitude together. It treats these observables as meromorphic at large N, with spectral data constrained by unitarity, crossing symmetry, and Regge boundedness. Its rigorous bounds come from analyticity and unitarity plus asymptotic Brodsky-Farrar scaling, which constrain low-energy form-factor coefficients. I only saw the abstract, so I can't confirm whether it contains the convergence argument you want.
- **Earlier kink result:** Albert and Rastelli's "Bootstrapping pions at large N" (JHEP 2022) reports that the exclusion boundary exhibits a sharp kink, raising the tantalizing scenario that large N QCD may sit at this kink. That is probably the source of the kink you're asking about, but the snippet doesn't give the sqrt(2/3) value or the rho-null-constraint setup.
- **Related work:** Rastelli's 2026 Bootstrap talk slides describe a form-factor bootstrap at large N, and note that it is unclear how to handle fixed t/s with dispersive methods. That suggests the large-N limit with fixed kinematics is still an open technical point, which bears on your question.

To find the convergence proof, I'd check the full text of arXiv 2606.19420 and the 2022 JHEP paper's appendices, searching for the n_max → ∞ limit and the Stieltjes moment problem.


````

### TOOL RESULT  2026-12-25T23:36:56

````
Web search results for query: "positive crossing-symmetric meromorphic amplitude spin-one exchange isolated rho UV completion higher spin states pushed to infinity rigorous proof large-N QCD bootstrap github.io OR zenodo"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/html/2312.15013v1"},{"title":"arxiv.org","url":"https://arxiv.org/html/2402.13327v2"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2312.15013"},{"title":"Large $N$ hadron scattering bootstrap: massive pions and glueballs","url":"https://arxiv.org/pdf/2610.31578"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10376822"},{"title":"Bootstrapping Pions at Large $N$","url":"https://arxiv.org/pdf/2203.11950"},{"title":"Strings from Massive Higher Spins: The Asymptotic Uniqueness of the Veneziano Amplitude","url":"https://arxiv.org/pdf/1607.04253"},{"title":"www.osti.gov","url":"https://www.osti.gov/pages/servlets/purl/2521008"},{"title":"Bootstrapping Pion Form Factors at Large $N$","url":"https://arxiv.org/pdf/2606.19420"},{"title":"Bootstrapping mesons at large $N$: Regge trajectory from spin-two maximization","url":"https://arxiv.org/pdf/2312.15013"}]

The search found no rigorous proof, and no github.io or zenodo pages came up. The closest material is a set of numerical bootstrap papers that show the rho-exchange limit is approached but not proven in general.

- **Spin-two assumption:** Albert, Henriksson, Rastelli and Vichi (arXiv:2312.15013) assume a spin-two state sits above the rho. Maximizing its coupling yields an extremal solution, and the straight segment ending at the kink is read as a UV completion of single-rho exchange. In particular, the straight segment that ends at the kink can be understood as a UV completion of a single rho exchange.
- **Explicit UV-completed amplitude:** In arXiv:2203.11950, a single spin-one exchange is shown to be s–u symmetric but to violate spin-one Regge behavior, so it cannot be ruled in as is. The authors add crossing-symmetric poles at a much higher mass m_∞, and they report that the coefficients stay positive and that the extra contributions vanish as m_∞ → ∞ except for the rho's own term.
- **Limit and convergence:** arXiv:2606.19420 (pion form factors) reports that a nontrivial kink survives the limit where only the rho is kept. Its authors expect the numerical kinks to converge to the single-rho theory as more null constraints are included, but they state this as an expectation, not a theorem.
- **Caveat on crossing:** arXiv:2610.31578 notes that for massive pions the ordered amplitude has M(s,t)=M(t,s) for adjacent channels only, with no u-channel symmetry. That is a relevant distinction if your amplitude is meant to be fully crossing-symmetric.

Overall, the evidence is numerical plus one analytic argument for an earlier kink (cited in 2606.19420). A rigorous proof for the spin-one case with higher-spin states pushed to infinity was not located in these results.


````

### TOOL CALL Bash  2026-12-25T23:37:30

````
command:
cd /WORK/out; T=$(mktemp -d); cp -r verify.py cert $T/; (cd $T && timeout 300 python3 -I verify.py > o.txt 2>&1; echo "exit $?" > e.txt) &
python3 -I - <<'E'
p=open('proof.md').read()
old="The ratio of determinants in its eq. (44) is lambda_N in another form."
assert old in p
p=p.replace(old,"The ratio of determinants in its eq. (44), derived there at infinite gap, equals 1 - lambda_N, so the finite-order values of the heavy share are implicit in that paper.")
o2="New here are the exact value at each n_max, a bound at every finite gap, the rate, attainability with an exact gap, the b1 statement, and Theorem 4."
assert o2 in p
p=p.replace(o2,"New here are the proof that b2~ has the exact limit sqrt(2/(3-2 lambda_N)) at each n_max, a bound at every finite gap, the rate in Theorem 2, attainability with an exact gap, the b1 statement, and Theorem 4.")
open('proof.md','w').write(p)
E
cat > README.md <<'E'
# The isolated-rho kink of the large-N pion form factor bootstrap tends to sqrt(2/3)

**Question.** Mixed bootstrap of the vector two-point function, the pion form factor and the pion amplitude (chiral limit, large N), with a spin-one pole at m_rho and all other states above M'. Take M'/m_rho -> inf at fixed n_max, then n_max -> inf. Does the upper kink go to b1~ = b2~ = sqrt(2/3)?

**Answer.** Yes. It is proved, including attainability. The lower kink is the reflected point.

Let lambda_N = 1/(H^{-1})_{00} with H_ij = ((i+j)!)^2, 0 <= i,j <= N, and N = floor((n_max-1)/2). Units m_rho = 1.

1. For every feasible spectrum b2~^2 <= 2/(1 + 2(1-lambda_N)/(1+K_N/M'^2)) + 2/M'^4 with a finite constant K_N. So the limit M' -> inf is at most V(n_max) = sqrt(2/(3-2 lambda_N)).
2. lambda_N <= (pi^{5/2}/8)/sum_{k<=N} 1/(2k+1). So V(n_max) decreases to sqrt(2/3), and it stays above it for every finite n_max.
3. At every n_max and every M' > m_rho there are spectra with an exact gap that satisfy all null constraints exactly and come arbitrarily close to V(n_max). So V(n_max) is the exact limit.
4. The data in 3 have b1~ = b2~. For every maximising sequence |b1~ - b2~| <= 2 sqrt((eta + sqrt2/M'^2)/Vup), where eta is the distance of b2~ from the upper bound Vup. So b1~ has the same limit. F -> -F gives the lower kink.
5. For every large M' there is one crossing-symmetric amplitude with an exact gap, a rho of pure spin one, nonnegative partial waves and good Regge behaviour. It satisfies the constraints of all orders and gives b1~ = b2~ >= sqrt(2/(3 + C1/M'^2)). So the two limits commute.

| n_max | 2 | 3, 4 | 5, 6 | 7, 8 | 9, 10 | 11, 12 | 13, 14 | limit |
|---|---|---|---|---|---|---|---|---|
| V(n_max) | 1.41422 | 1.15471 | 1.08516 | 1.05052 | 1.02901 | 1.01402 | 1.00282 | 0.81650 |

(Rounded up. The decrease is slow.)

## Files and reproduction

- `proof.md`: complete proofs. Theorem 1 covers claims 1 and 3, Theorem 2 covers claim 2, Theorem 3 covers claim 4, Theorem 4 covers claim 5.
- `python3 -I verify.py` (needs mpmath, about 30 s, one core). It prints one line per claim and includes wrong inputs that must fail. Saved output: `check_output.txt`.
- `cert/`: 14 exact rational spectra for n_max = 2..8 at M'^2 = 4 and 10000. The checker tests every equation in exact arithmetic.
- `src/identities.py`: exact test of the identities of the proof, written separately. Output in `runs/identities.log`.
- `src/lp_check.py`: independent linear programs. Output in `runs/lp_check.log`.
- `src/build_cert.py`: the program that built the spectra.

What the checker does and does not do: the statements for all n_max, all levels and all spins rest on `proof.md`. The checker tests finite cases, the exact spectra, and samples of the estimates.
The linear programs use a finite grid, so they give lower bounds only. For n_max = 3 they lie between V^2 and the proved upper bound. For n_max = 4 they fall below V^2 (1.27778 against 1.33334 at M'^2 = 100), because the last moment needs very large impact parameters that the grid does not contain. The exact spectra in `cert/` reach V there.

## Closest earlier results

- arXiv:2606.19420 finds the kink numerically, gives a limiting theory at sqrt(2/3), and states the convergence as an expectation.
- arXiv:2211.12488 reduces the matching pion-amplitude kink to a moment problem with moments (n!)^2 at infinite gap and argues for the rho share 1/3. The finite-order heavy share 1 - lambda_N is implicit in its eq. (44). The method of claim 1 at infinite gap is theirs.
- arXiv:2201.11575 has the double-contour positivity method that claim 5 adapts.
- New: a complete proof with finite-gap bounds, a rate, exact-gap attainability, the b1 statement, and an all-orders amplitude with an exact gap.

## What stays open

Nothing of the question as stated. Side questions left open: the true decay rate of lambda_N, explicit values of the constants in claim 5, and whether the Beta-function amplitude M_eps is itself positive at all levels without the small correction.
E
cat >> sources.md <<'E'
- https://arxiv.org/abs/2606.19420 : read again, eqs (20)-(22), (46)-(50), (62)-(65) and the text of section 3.3. Sum rules, positivity condition and the open statement.
- https://arxiv.org/abs/2211.12488 : read again, eqs (39)-(45) and the start of appendix B, including the remark on indeterminacy.
- https://arxiv.org/abs/2203.11950 : eqs (33) and (38), the two families of null constraints.
- https://arxiv.org/abs/2201.11575 : sections 3, 4.1 and A.1. Double-contour method for positivity of string residues, adapted in section 6 of the proof.
- https://arxiv.org/abs/2608.25183 : abstract and section headings only. Not used in the proof.
- https://ddd.uab.cat/pub/tesis/2026/hdl_10803_697974/fs1de1.pdf : Sciotti, PhD thesis, UAB 2026. Word search only. It reprints the moment argument of arXiv:2211.12488. No treatment of the form factor kink was seen.
- https://indico.global/event/16114/contributions/162740/attachments/74824/145173/Rastelli.pdf : Rastelli, talk slides. Word search only. No proof of the limit was seen.
E
cat >> log.md <<'E'
- 2026-12-25 23:04 to 23:32. Public issue search at the start and at 23:31: no issue on this problem.
- 2026-12-25 23:04 to 23:32. Upper bound with explicit finite-gap error, attainability by Gauss nodes plus a repair lemma, explicit polynomials for the rate. These replace the appeal to Carleman's theorem.
- 2026-12-25 23:04 to 23:32. Dead end: the first program for exact spectra used fractions throughout and the numbers grew too large. Replaced by high-precision values plus a small exact solve.
- 2026-12-25 23:04 to 23:32. Dead end: direct positivity of all partial waves of the Beta-function amplitude M_eps. The end part at z = -1 has alternating sign and was not controlled exactly. Replaced by a bound on that part and a small explicit correction of the amplitude.
- 2026-12-25 23:04 to 23:32. Linear programs: for order 4 the first grid was cut at impact parameter 60 and stayed below the limit. A cut at 20000 comes closer. On a finite grid they are lower bounds only.
- 2026-12-25 23:36. Full proof written. Separate exact test of the identities of the proof: no mismatch.
E
echo "- $(date -u '+%Y-%m-%d %H:%M'). Search for prior work repeated (two web searches, sources reread). No public proof found. README and sources written." >> log.md
wait; cat $T/e.txt; diff <(grep -o 'CLAIM.*: [A-Z]*' $T/o.txt) <(grep -o 'CLAIM.*: [A-Z]*' check_output.txt) && echo same; cp $T/o.txt check_output.txt; tail -1 check_output.txt
python3 -I - <<'E'
import mpmath as mp
mp.mp.dps=60
for N in range(7):
    H=mp.matrix(N+1,N+1)
    for i in range(N+1):
        for j in range(N+1): H[i,j]=mp.factorial(i+j)**2
    l=1/(H**-1)[0,0]; print(N,mp.nstr(l,8),mp.nstr(mp.sqrt(2/(3-2*l)),8))
    if N in(2,3):  # eq (44) ratio
        A=H.copy();B=mp.matrix(N,N)
        A[0,0]=1
        for i in range(N):
            for j in range(N): B[i,j]=H[i+1,j+1]
        print('  det ratio',mp.nstr(mp.det(A)/mp.det(B),8))
E
````

### TOOL RESULT  2026-12-25T23:38:00

````
[1]+  Done                    ( cd $T && timeout 300 python3 -I verify.py > o.txt 2>&1; echo "exit $?" > e.txt )
exit 0
same
ALL CLAIMS PASS
0 1.0 1.4142136
1 0.75 1.1547005
2 0.65079365 1.085159
  det ratio 0.65079365
3 0.59385452 1.050512
  det ratio 0.59385452
4 0.55557286 1.0290009
5 0.52745489 1.0140167
6 0.50560133 1.0028125
````

## ASSISTANT  2026-12-25T23:38:11

The determinant check paid off. The ratio in eq. (44) equals λ_N, not 1 − λ_N, so my last credit edit was wrong and I'm fixing it. Then `summary.json` and the last scans.

### TOOL CALL Bash  2026-12-25T23:38:29

````
command:
cd /WORK/out
python3 -I - <<'E'
import json,re
p=open('proof.md').read()
a="The ratio of determinants in its eq. (44), derived there at infinite gap, equals 1 - lambda_N, so"
assert a in p
p=p.replace(a,"The ratio of determinants in its eq. (44), derived there at infinite gap, equals lambda_N (with moments normalised to (n!)^2), so")
open('proof.md','w').write(p)
r={
[setup field],"claim":"full solution",
"title":"Proof that the isolated-rho form factor kink tends to b1 = b2 = sqrt(2/3), with exact finite-order values",
"open_part":"The whole question: whether the upper kink of the isolated-rho mixed bootstrap converges to b1~ = b2~ = sqrt(2/3), with proof of the extremal bound and of its attainability. arXiv:2606.19420, section 3.3, states it as an expectation: \"we expect it to describe the kink in the limit of n_max -> inf\".",
"builds_on":"None",
"result":"The conjectured limit is true. Let N = floor((n_max-1)/2) and lambda_N = 1/(H^{-1})_{00} with H_ij = ((i+j)!)^2 for 0 <= i,j <= N. As M'/m_rho -> inf at fixed n_max, the largest b2~ tends exactly to V(n_max) = sqrt(2/(3-2 lambda_N)), which is at most 1.41422, 1.15471, 1.08516, 1.05052 for n_max = 2, 3, 5, 7. An explicit dual functional gives the bound at every finite gap with an error of order m_rho^2/M'^2. Spectra with an exact gap that satisfy all null constraints exactly come arbitrarily close to V(n_max), at every n_max and every M' > m_rho, and they have b1~ = b2~. Since lambda_N <= (pi^{5/2}/8)/sum_{k<=N} 1/(2k+1), V(n_max) decreases to sqrt(2/3). For every maximising sequence b1~ has the same limit as b2~, and F -> -F gives the lower kink. In addition, for every large M' one crossing-symmetric amplitude with an exact gap, a pure spin-one rho and nonnegative partial waves satisfies the constraints of all orders and gives b1~ = b2~ >= sqrt(2/(3 + C1 m_rho^2/M'^2)) with a constant C1, so the two limits commute.",
"checker_note":"verify.py tests the dual functional, the rate, 14 exact rational spectra (n_max = 2 to 8, gap M'^2 = 4 and 10000) in exact arithmetic, and the identities and sampled estimates behind the all-orders amplitude, with wrong inputs that must fail. The statements for all orders and all spins rest on the written proof.",
"sources":[
"J. Albert, Kosva, L. Rastelli, Bootstrapping Pion Form Factors at Large N, arXiv:2606.19420, https://arxiv.org/abs/2606.19420, sum rules, eqs (62)-(65), open statement in section 3.3",
"Fernandez et al. (2023), arXiv:2211.12488, https://arxiv.org/abs/2211.12488, section 3.1 eqs (38)-(45) and appendix B, moment argument for the pion amplitude",
"J. Albert, L. Rastelli, Bootstrapping Pions at Large N, arXiv:2203.11950, https://arxiv.org/abs/2203.11950, null constraints eqs (33) and (38), section 5.2",
"arXiv:2201.11575, https://arxiv.org/abs/2201.11575, sections 3, 4.1 and A.1, double-contour positivity method",
"arXiv:2612.41357, https://arxiv.org/abs/2612.41357, sections 6.2 to 6.7 and appendix F.1, impact-parameter profile and one-third share",
"arXiv:2610.31578, https://arxiv.org/abs/2610.31578, abstract, text around eqs (65)-(67), appendix H, massive-pion version",
"arXiv:2008.12698, https://arxiv.org/abs/2008.12698, Theorem 7.1, Carleman's condition",
"arXiv:2608.25183, https://arxiv.org/abs/2608.25183, abstract and headings only, not used in the proof",
"Sciotti, PhD thesis, UAB 2026, https://ddd.uab.cat/pub/tesis/2026/hdl_10803_697974/fs1de1.pdf, word search only",
"L. Rastelli, talk slides, https://indico.global/event/16114/contributions/162740/attachments/74824/145173/Rastelli.pdf, word search only"],
"software":"Python 3.12.9, mpmath 1.4.1, numpy 2.3.4, scipy 1.16.3",
"notes":[
"Method: polynomial dual functional, Gauss quadrature spectra with a cone repair lemma, explicit orthogonal polynomials for the weight x/sinh(pi x), corrected Beta-function amplitude with small Regge slope.",
"Hypotheses: chiral limit, large-N meromorphic spectrum, spin-one rho at m_rho, all other states at or above M', absolutely convergent sum rules.",
"Closest earlier result: arXiv:2211.12488 reduces the matching pion-amplitude kink to the moment problem (n!)^2 at infinite gap and argues for the share 1/3. The finite-order heavy share is implicit in its eq. (44).",
"New beyond it: finite-gap bounds, a rate, attainability with an exact gap at each order, the b1 statement for the form factor kink, and an all-orders amplitude with an exact gap.",
"Remark: the moment problem (n!)^2 is determinate by Carleman's condition, contrary to a remark in appendix B of arXiv:2211.12488.",
"Independent linear programs on a finite grid give lower bounds only. For n_max = 4 they stay below the exact value because the last moment needs very large impact parameters.",
"Nothing of the stated question stays open. The constants in the all-orders statement are not computed, and no matching lower bound for the rate is claimed."],
[setup field]}
print(len(r["title"]), len(re.findall(r'\.\s|\.$',r["result"])))
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
s=json.dumps(r); print('semicolons',s.count(';'))
E
grep -n ';' README.md log.md sources.md proof.md | cut -c1-120
grep -rnlE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|notes\.md|list_issues\.py|[setup file]|user' . 
grep -n "nu_i\b" proof.md | wc -l
P="python3 -I /TOOLS/read_paper.py"; for i in 2606.19420 2211.12488 2203.11950 2201.11575; do $P $i | head -4 | cut -c1-200; done
python3 -I /TOOLS/list_issues.py PC-4375 | head -8; date -u
````

### TOOL RESULT  2026-12-25T23:38:30

````
105 8
semicolons 0
proof.md:237:*Comparison with Q_J.* For xi > 0, Q_J(cosh xi) = sum_{k>=0} c_k e^{-(J+1+2k)xi} with c_k > 0 and c_0 = sqr
5
cache file: /PAPERS/2606.19420.txt (2685 lines)
# Bootstrapping Pion Form Factors at Large $N$

arXiv:2606.19420 (fetched 2026-12-25)
cache file: /PAPERS/2211.12488.txt (2085 lines)
# Cornering Large-$N_c$ QCD with Positivity Bounds

arXiv:2211.12488 (fetched 2026-12-25)
cache file: /PAPERS/2203.11950.txt (2934 lines)
# Bootstrapping Pions at Large $N$

arXiv:2203.11950 (fetched 2026-12-25)
cache file: /PAPERS/2201.11575.txt (1582 lines)
# On Unitarity of Tree-Level String Amplitudes

arXiv:2201.11575 (fetched 2026-12-25)
0 issue(s) name PC-4375
Fri Dec 25 23:38:30 UTC 2026
````

### TOOL CALL Bash  2026-12-25T23:38:37

````
command:
cd /WORK/out
sed -i '237s#2F1(1/2,J+1;J+3/2;e^{-2xi})#2F1(1/2, J+1, J+3/2, e^{-2xi})#' proof.md
sed -i 's#Fernandez et al. (2023), arXiv:2211.12488#Fernandez et al. (2023), Cornering Large-N_c QCD with Positivity Bounds, arXiv:2211.12488#; s#"arXiv:2201.11575, https#"On Unitarity of Tree-Level String Amplitudes, arXiv:2201.11575, https#' summary.json
echo "- $(date -u '+%Y-%m-%d %H:%M'). Proof reread line by line. One credit sentence corrected: the determinant ratio in eq. (44) of arXiv:2211.12488 equals lambda_N (checked numerically). Checker rerun from a clean copy: all claims pass. Public issue search: no issue on this problem. Deliverables final." >> log.md
echo "Deliverables final, DONE [setup value] ($(date -u '+%H:%M') UTC)." >> ../notes.md
grep -c ';' proof.md README.md log.md sources.md summary.json; python3 -I -c "import json;d=json.load(open('summary.json'));print(len(d),d['setup field'],d['sources'][1][:60])"; ls; ls .. | grep -E 'wait.json|job.done'
````

### TOOL RESULT  2026-12-25T23:38:37

````
proof.md:0
README.md:0
log.md:0
sources.md:0
summary.json:0
11 [setup value] Fernandez et al. (2023), Cornering Large-N_c QCD with Positi
README.md
cert
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-25T23:38:40

Done.

## USER  2026-12-26T00:08:33

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-26T00:08:36

````
command:
cd /WORK; date -u; wc notes_review.md; head -c 14000 notes_review.md; ls -la . out | head -60; python3 -I /TOOLS/list_issues.py PC-4375 | head -8
````

### TOOL RESULT  2026-12-26T00:08:37

````
Sat Dec 26 00:08:36 UTC 2026
  66 1528 8907 notes_review.md
[setup line removed]
Closest earlier result: arXiv:2211.12488, sec. 3.1 eqs (39)-(45) and app. B: moment problem 2(n!)^2 and rho share 1/3 for the pion amplitude alone, argued without a complete proof. With arXiv:2606.19420 eqs (62)-(65) for the limiting theory at sqrt(2/3).
[setup line removed]

# Does it settle the whole question?

Question, part by part (from the problem entry):

1. "First take M'/M -> inf at a fixed n_max and then send n_max -> inf. Establish or refute that the upper extremal value of b2~ is sqrt(2/3)."
   Settled. Theorem 1 gives the exact limit V(n_max) = sqrt(2/(3 - 2 lambda_N)), N = floor((n_max-1)/2), for every n_max >= 2. Theorem 2 gives lambda_N -> 0.
2. "and that the associated b1~ coordinate tends to the same value."
   Settled. Theorem 3 bounds |b1~ - b2~| for every near-maximiser, and the spectra of Theorem 1(b) have b1~ = b2~.
3. "with the sign-reflected result for the lower kink of the symmetric bounds."
   Settled. F -> -F, with Pi and M unchanged.
4. "An analytic convergence proof must justify both the extremal bound and its attainability in the isolated-pole limit."
   Settled. Theorem 1(a) is the bound at every finite gap. Theorem 1(b) gives spectra with an exact gap at every M' > m_rho and every n_max.

No narrowing found. Same model (planar, chiral limit, D = 4), same normalisation b_k M^(2(k-1))/sqrt(a_1 g_{1,0}), same order of limits, all n_max >= 2, every gap. The feasible set is the truncated problem with the null constraints up to order n_max, which is what the source solves numerically. The proof imposes a superset of the constraints of arXiv:2203.11950 (all k in the st family), and the upper bound uses only Y_{2,1} and X_{q+1,1}, which are in that paper's list. Theorem 4 adds complete amplitudes with an exact gap. "Full solution" is the right type.

# What I checked and how

**Statement.** I compared section 0 of the proof with arXiv:2606.19420, eqs (46)-(50) and (55). Measure, factor sqrt 2 in the spin-one matrix and the powers of m agree. The Cauchy-Schwarz step b2~^2 <= 2c/g_{1,0} + 2/M'^4 follows from that matrix. At D = 4 the constraint Y_{2,1} of arXiv:2203.11950 is J(J+1) - 2(1-(-1)^J), and X_{3,1} is Z^2 - 6Z. These equal the proof's (1.5) and (1.6). I rederived (1.2) and the order-2 constraint by hand from the fixed-t relation.

**Proof, sections 1 to 4, by hand.**
- (1.2)-(1.6): correct. The k = 1 cancellation holds. The rho entries are -2c in su(1,q) and +2c at order 2.
- Theorem 1(a): the identity (2.3), Lemma 2.1 and the bound Phi >= -K_N/x are correct. For N = 1 I get pi = 1 - y/4, R = y/2 - y^2/16, E = 2 + 3y/8 and K_1 = 65/16. The checker prints K <= 6, which is consistent. On my own grid (J < 400, x >= 1, including y = 7) the minimum of x Phi is -2.0.
- Theorem 1(b): the Gauss-node moments (3.1), the extra node for even n_max, and the repair lemma are correct. I checked the Legendre expansion 2/(3-z), the st identity for x^2/((x-s)(x-u)), the cone argument (a supporting form at 0 contradicts the strictly positive null combination), and the polynomial-in-1/x argument for the rho column.
- Theorem 2: (4.1), the generating function, the norm (pi/2)(n+1), P_2k(0) = (-1)^k, the bound K_0(t) sinh t <= sqrt(pi)/2 and the change of variables are all correct. The constant pi^(5/2)/8 is right.
- Theorem 3: correct, including the case delta > 1.

**Proof, sections 5 and 6 (Theorem 4, not needed for the question).** I rederived the residue (5.1), the limit eps -> 0 (rho exchange minus 4), g(eps) = 3 + O(eps^2), the positivity bookkeeping of the added terms, and Steps 3 to 6 of section 6 (Lemma 6.1, the cut integral, the comparison with Q_J, the ellipse bound). I found no error. The identities (6.1)-(6.5) of Steps 1 and 2 I did not rederive. They are tested by the checker on samples only.

**Own numbers (code in `ref/`, logs in `runs/`).**
- lambda_1 = 3/4, lambda_2 = 41/63, lambda_3 = 28
[... 6934 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T00:08:49

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"
for i in math-ph/9906008 math/9907110; do echo "#### $i"; $P $i 2>&1 | head -30 | cut -c1-160; for w in 'determinate if and only' 'point mass' 'mu(\\{' 'Christoffel' 'pure point'; do echo "== $w"; $P $i --grep "$w" 2>/dev/null | cut -c1-300 | head -6; done; done
echo "#### 2008.12698"; $P 2008.12698 --grep 'Christoffel' | cut -c1-200 | head -4; $P 2008.12698 --grep 'arleman' | cut -c1-300 | head -8
echo '#### names'; grep -n -iE 'decreas|exact equations|slow' out/*.md out/verify.py out/summary.json out/check_output.txt | cut -c1-230
````

### TOOL CALL Bash  2026-12-26T00:08:55

````
command:
cd /WORK; cat > scripts/cert_stats.py <<'E'
import sys,json
from fractions import Fraction as F
from math import comb,factorial as f
sys.set_int_max_str_digits(0)
def C(J,q):
    r=F(1)
    for i in range(q): r*=J*(J+1)-i*(i+1)
    return r/f(q)**2
def rows(n_max,x,J):
    v=[]
    for n in range(2,n_max+1):
        s=F(x)**(1-n)
        for a in range(1,n):
            b=n-a
            if a<b: v.append((C(J,b)-C(J,a))*s)
        m=lambda a,b:(C(J,b) if a>=1 else C(J,0))*s
        for k in range(1,n+1):
            left=sum(m(a,n-a)*(-1)**(n-a)*comb(n-a,k-a) for a in range(0,k+1))
            r=C(J,n-k)*s+sum(C(J,i)*s*(-1)**(n-i)*comb(n-i,k) for i in range(n-k+1))
            v.append(left-(-1)**J*r)
    return v
p=(1<<61)-1
def rank(M):
    M=[[ (c.numerator*pow(c.denominator,-1,p))%p for c in r] for r in M]; r=0
    for c in range(len(M[0])):
        k=next((i for i in range(r,len(M)) if M[i][c]),None)
        if k is None: continue
        M[r],M[k]=M[k],M[r]; iv=pow(M[r][c],-1,p)
        for i in range(r+1,len(M)):
            if M[i][c]:
                q=M[i][c]*iv%p; M[i]=[(a-q*b)%p for a,b in zip(M[i],M[r])]
        r+=1
    return r
import random
random.seed(1)
for n in range(2,9):
    S=[rows(n,F(random.randint(400,9999),97),random.randint(1,25)) for _ in range(100)]
    print(n,"equations",len(S[0]),"rank",rank(S))
import math
def lg(a): a=F(a); return math.log10(a.numerator)-math.log10(a.denominator)
for n in range(2,9):
  for X in (4,10000):
    d=json.load(open(f'out/cert/spectrum_n{n}_X{X}.json')); st=d['states_mass2_spin_weight']
    print(n,X,"log10 max spin %.1f  log10 max mass^2 %.1f"%(lg(max(int(s[1]) for s in st)),lg(max(F(s[0]) for s in st))))
E
python3 -I scripts/cert_stats.py; grep -n 'exact equations\|def constraint\|len(' out/verify.py | head
````

### TOOL RESULT  2026-12-26T00:08:56

````
#### math-ph/9906008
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
== determinate if and only
== point mass
== mu(\\{
== Christoffel
== pure point
#### math/9907110
cache file: /PAPERS/math_9907110.txt (765 lines)
# Small eigenvalues of large Hankel matrices:The indeterminate case

arXiv:math/9907110 (fetched 2026-12-25)

## Abstract

In this paper we characterise the indeterminate case by the eigenvalues of the Hankel matrices being bounded below by a strictly positive constant. An explicit 

Full text source: arxiv html

section headings:
   11: # Small eigenvalues of large Hankel matrices: The indeterminate case
   21: ###### Abstract
   29: ## 1 Introduction
   68: ###### Theorem 1.1
  202: ###### Theorem 1.2
  252: ## 2 Indeterminate Moment Problems
  315: ## 3 Examples
  690: ## References
== determinate if and only
== point mass
== mu(\\{
== Christoffel
== pure point
#### 2008.12698
  540: This lecture is concerned with the determinacy question for one-dimensional Hamburger and Stieltjes moment problems. The Carleman condition (a sufficient condition for determinacy) and the Krein condition (a sufficient condition for indeterminacy) are developed.
  591: ### 5 Carleman’s condition for the Hamburger moment problem
  593: The following important result is the Carleman theorem .
  598: If $s$ satisfies the Carleman condition
  612: standard proof of Theorem 5.1 derives the assertion from the Denjoy–Carleman theorem
  618: The Carleman condition ( 19 ) requires that the moment sequence is not growing to fast.
  629: then Carleman’s condition ( 19 ) holds and $s$ is determinate.
  637: Thus, Carleman’s condition ( 19 ) is satisfied, so Theorem 5.1 (i) applies.
#### names
out/README.md:10:2. lambda_N <= (pi^{5/2}/8)/sum_{k<=N} 1/(2k+1). So V(n_max) decreases to sqrt(2/3), and it stays above it for every finite n_max.
out/README.md:19:(Rounded up. The decrease is slow.)
out/proof.md:41:**Theorem 2.** lambda_N <= (pi^{5/2}/8) / sum_{k=0}^N 1/(2k+1). Hence V(n_max) decreases to sqrt(2/3) as n_max -> inf.
out/proof.md:144:S_N diverges like (1/2) log N, so lambda_N -> 0. The sequence lambda_N does not increase by definition. So V(n_max) decreases to sqrt(2/3). As lambda_N > 0, V(n_max) > sqrt(2/3) for every finite n_max. QED
out/proof.md:146:The bound decays only like 1/log n_max. This agrees with the slow numerical convergence reported in arXiv:2606.19420.
out/verify.py:141:    report(2, ok, "lambda_N <= (pi^{5/2}/8)/sum_{k<=N} 1/(2k+1) -> 0, so V(n_max) decreases to sqrt(2/3)")
out/verify.py:185:        print(f"    n_max={nmax} M'^2={X0}: {len(st)} states, {cnt} exact equations, b2={mp.nstr(b2,13)}, V(n_max)={mp.nstr(lim,13)}, {'ok' if good else 'BAD'}")
out/summary.json:7: "result": "The conjectured limit is true. Let N = floor((n_max-1)/2) and lambda_N = 1/(H^{-1})_{00} with H_ij = ((i+j)!)^2 for 0 <= i,j <= N. As M'/m_rho -> inf at fixed 
[... 1893 more characters cut ...]
````

### TOOL RESULT  2026-12-26T00:08:57

````
2 equations 2 rank 1
3 equations 6 rank 3
4 equations 11 rank 6
5 equations 18 rank 10
6 equations 26 rank 15
7 equations 36 rank 21
8 equations 47 rank 28
2 4 log10 max spin 150.0  log10 max mass^2 250.0
2 10000 log10 max spin 150.0  log10 max mass^2 250.0
3 4 log10 max spin 60.0  log10 max mass^2 119.4
3 10000 log10 max spin 60.0  log10 max mass^2 119.4
4 4 log10 max spin 150.0  log10 max mass^2 299.4
4 10000 log10 max spin 150.0  log10 max mass^2 299.4
5 4 log10 max spin 60.0  log10 max mass^2 119.6
5 10000 log10 max spin 60.0  log10 max mass^2 119.6
6 4 log10 max spin 150.0  log10 max mass^2 299.6
6 10000 log10 max spin 150.0  log10 max mass^2 299.6
7 4 log10 max spin 60.0  log10 max mass^2 119.7
7 10000 log10 max spin 60.0  log10 max mass^2 119.7
8 4 log10 max spin 150.0  log10 max mass^2 299.7
8 10000 log10 max spin 150.0  log10 max mass^2 299.7
24:    n = len(A); M = [list(map(F, A[i]))+[F(b[i])] for i in range(n)]
40:    r = [F(0)]*(len(a)+len(b)-1)
67:    while len(seq[-1]) > 1:
69:        while len(a) >= len(b):
70:            f = a[-1]/b[-1]; sh = len(a)-len(b)
87:    rts = mp.polyroots([mpq(k*d[k]) for k in range(len(d)-1, 0, -1)], maxsteps=2000, extraprec=2000)
185:        print(f"    n_max={nmax} M'^2={X0}: {len(st)} states, {cnt} exact equations, b2={mp.nstr(b2,13)}, V(n_max)={mp.nstr(lim,13)}, {'ok' if good else 'BAD'}")
208:    r = [F(0)]*(len(p)+1)
224:            for j in range(min(len(b), n-i)): r[i+j] += x*b[j]
````

## ASSISTANT  2026-12-26T00:09:02

The ranks confirm the reviewer's 28 independent constraints at n_max = 8. Now I'm looking for the exact statement of the classical theorem in a source I can open.

### TOOL CALL Bash  2026-12-26T00:09:04

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"
$P math/9907110 --lines 29-110 | cut -c1-900; $P math/9907110 --lines 252-314 | grep -v '^ *[0-9]*: *$' | cut -c1-700
ls -la /PAPERS | grep -i 9906008; python3 -I -c "
for m in ('fitz','pypdf','PyPDF2','pdfminer'):
    try: __import__(m); print(m)
    except Exception as e: pass"
sed -n 150,186p out/verify.py | cut -c1-200
````

### TOOL RESULT  2026-12-26T00:09:04

````
29: ## 1 Introduction
   30: 
   31: Let $\alpha$ be a positive measure on R with infinite support
   32: and finite moments of all orders
   33: 
   34: (1.1)
   35: 
   36: $\displaystyle s_{n}=s_{n}(\alpha)=\int_{\bf R}x^{n}d\alpha(x).$
   37: 
   38: With $\alpha$ we associate
   39: the infinite Hankel matrix ${\cal H}_{\infty}=\{H_{jk}\}$,
   40: 
   41: (1.2)
   42: 
   43: $\displaystyle H_{jk}=s_{j+k}.$
   44: 
   45: Let ${\cal H}_{N}$ be the $(N+1)\times(N+1)$ matrix whose entries are $H_{jk},0\leq j,k\leq N$. Since ${\cal H}_{N}$ is positive definite, then all its
   46: eigenvalues are positive. The large $N$ asymptotics of
   47: the smallest eigenvalue, denoted as $\lambda_{N}$, of the Hankel matrix
   48: ${\cal H}_{N}$ has been studied in papers by Szegö [ 11 ] ,
   49: Widom and Wilf [ 13 ] , Chen and
   50: Lawrence [ 6 ] . See also the monograph by Wilf [ 14 ] .
   51: All the cases considered
   52: by these authors are determinate moment problems, and it was shown in
   53: each case that
   54: $\lambda_{N}\to 0$, and asymptotic results were obtained about how fast $\lambda_{N}$
   55: tends to zero.
   56: 
   57: The smallest eigenvalue can be obtained from the classical Rayleigh
   58: quotient:
   59: 
   60: (1.3)
   61: 
   62: $\displaystyle\lambda_{N}={\rm min}\left\{\sum_{j=0}^{N}\sum_{k=0}^{N}\;s_{j+k}v_{j}v_{k}:\sum_{k=0}^{N}v_{j}^{2}=1,v_{j}\in{\bf R},\;0\leq j\leq N\right\}.$
   63: 
   64: It follows that $\lambda_{N}$ is a decreasing function of $N.$
   65: 
   66: The main result of this paper is Theorem 1.1, which we state next.
   67: 
   68: ###### Theorem 1.1
   69: 
   70: The moment problem associated with the moments (1.1) is determinate if
   71: and only if $\lim_{N\to\infty}\lambda_{N}=0$.
   72: 
   73: We shall compare this result with a theorem of Hamburger [ 8 , Satz XXXI] ,
   74: cf. [ 1 , p.83] or [ 10 , p.70]
   75: 
   76: Let $\mu_{N}$ be the minimum of the Hankel form ${\cal H}_{N}$ on the hyper-plane
   77: $v_{0}=1$, i.e.
   78: 
   79: (1.4)
   80: 
   81: $\displaystyle\mu_{N}={\rm min}\left\{\sum_{j=0}^{N}\sum_{k=0}^{N}\;s_{j+k}v_{j}v_{k}:v_{0}=1,v_{j}\in{\bf R},\;0\leq j\leq N\right\}.$
   82: 
   83: and let $\mu_{N}^{\prime}$ be the corresponding minimum for the moment sequence
   84: $s_{n}^{\prime}=s_{n+2},n\geq 0$, i.e.
   85: 
   86: $\displaystyle\mbox{}\mu_{N}^{\prime}$
   87: $\displaystyle=$
   88: $\displaystyle{\rm min}\left\{\sum_{j=0}^{N}\sum_{k=0}^{N}\;s_{j+k+2}v_{j}^{\prime}v_{k}^{\prime}:v_{0}^{\prime}=1,v_{j}^{\prime}\in{\bf R},\;0\leq j\leq N\right\}$
   89: 
   90: $\displaystyle=$
   91: $\displaystyle{\rm min}\left\{\sum_{j=0}^{N+1}\sum_{k=0}^{N+1}\;s_{j+k}v_{j}v_{k}:v_{0}=0,v_{1}=1,v_{j}\in{\bf R},\;0\leq j\leq N+1\right\}.$
   92: 
   93: The theorem of Hamburger can be stated that the moment problem is determinate
   94: if and only if at least one of the limits $\lim_{N\to\infty}\mu_{N}$,
   95: $\lim_{N\to\infty}\mu_{N}^{\prime}$ are zero.
   96: 
   97: It is clear from (1.3), (1.4) that $\mu_{N}\geq\lambda_{N}$ and similarly
   98: $\mu_{N}^{\prime}\geq\lambda_{N+1}$. From these inequalities and Hamburger’s theorem, we
   99: obtain the “only if”   statement in Theorem 1.1.
  100: The “if”
  101: statement will be proved by finding a positive lower bound for
  102: the eigenvalues $\lambda_{N}$, cf. Theorem 1.2 below.
  103: 
  104: We think that Theorem 1.1 has the advantage over the theorem of Hamburger
  105: that it involves only the moment sequence $(s_{n})$ and not the shifted
  106: sequence $(s_{n+2})$. In section 2 we give another proof of the “only if”  statement to make the proof of Theorem 1.1 independent of
  107: Hamburgers theorem.
  108: 
  109: If
  110: 
  252: ## 2 Indeterminate Moment Problems
  254: In this section we shall give a proof of Theorem 1.1 which is independent
  255: of Hamburgers result.
  256: We have already
  257: established that if $\lim_{N\to\infty}\lambda_{N}=0$, then the problem is
  258: det
[... 4527 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-26T00:09:05

````
query:
Christoffel function at a point tends to mass of the measure at the point determinate moment problem theorem "1/\sum |p_n(x)|^2" mu({x}) arXiv Hankel matrices determinate Berg

mode:
standard
````

### TOOL RESULT  2026-12-26T00:09:12

````
Web search results for query: "Christoffel function at a point tends to mass of the measure at the point determinate moment problem theorem "1/\sum |p_n(x)|^2" mu({x}) arXiv Hankel matrices determinate Berg"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1812.06560"},{"title":"Perturbations of Christoffel-Darboux kernels. I: detection of outliers","url":"https://ar5iv.arxiv.org/html/1812.06560"},{"title":"unirioja.es","url":"https://investigacion.unirioja.es/documentos/5bbc69bcb750603269e8208a/f/5ddc083e52922232560fc712.pdf"},{"title":"Orthogonal polynomials in several variables for measures with mass points","url":"https://arxiv.org/pdf/0911.2818"},{"title":"A determinant characterization of moment sequences with finitely many mass-points","url":"https://arxiv.org/pdf/1405.7267"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/1610.01699"},{"title":"Analytic Versus Algebraic Density of Polynomials","url":"https://arxiv.org/html/2502.12229v1"},{"title":"unirioja.es","url":"https://www.unirioja.es/cu/jvarona/downloads/CompletenessDeltas.pdf"},{"title":"Perturbations of Christoffel-Darboux kernels. I: detection of outliers","url":"https://www.arxiv-vanity.com/papers/1812.06560/"},{"title":"Sum-of-Squares Degree Barriers for the Reweighted-Hinge Method in Robust Halfspace Learning: A Christoffel-Function Characterization","url":"https://arxiv.org/pdf/2606.17215"}]

The search turned up the core result you're after, though nothing specifically about Hankel matrices.

- **Christoffel function as maximal mass:** The reciprocal 1/K_n(x,x), also known as the Christoffel function, gives a tight upper bound for the maximal mass a finite atomic measure with prescribed moments up to degree n can charge at the point x.
- **Limit in the determinate case:** A 1995 paper (Varona, *J. Comput. Appl. Math.* 58) states that if μ is determinate, the limit of 1/K_n(a,a) as n grows equals μ({a}) for every real a, and it cites a textbook corollary for this. For indeterminate μ, the same limit is strictly positive. (Source: unirioja.es/cu/jvarona/downloads/CompletenessDeltas.pdf)
- **Background on determinacy:** Every determinate measure is N-extremal, and every indeterminate N-extremal measure is a countable sum of Dirac deltas. The orthonormal polynomial system is complete in L²(μ) exactly when μ is N-extremal. (Source: the 1993 paper at unirioja.es, which studies how μ({a}), the kernels K_n(a,a), and completeness relate.)
- **Mass points and determinacy:** In the same 1995 paper, if μ is determinate and μ({a}) > 0, then adding a point mass at a keeps the measure determinate. (Source: unirioja.es/cu/jvarona/downloads/CompletenessDeltas.pdf)
- **Recent survey:** Beckermann, Putinar, Saff and Stylianopoulos (arXiv 1812.06560, "Perturbations of Christoffel-Darboux kernels I") note that the limit of 1/K_n(x,x) detects the point mass at x, and that the vanishing of the limit for a non-real point settles whether the moment problem is determinate. (Source: arxiv.org/pdf/1812.06560)

The results didn't include a Hankel-matrix formulation, so the Hankel angle would need a separate search. The 1995 Varona paper is the most direct source for the exact statement you asked about.


````

## ASSISTANT  2026-12-26T00:09:15

Two openable sources seem to state the theorem. I'm reading the exact statements rather than relying on the search summary.

### TOOL CALL Bash  2026-12-26T00:09:18

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"
$P 1812.06560 | grep -v '^ *$' | head -5 | cut -c1-200
for w in 'eterminate' 'point mass' 'Riesz' 'Akhiezer'; do echo "== $w"; $P 1812.06560 --grep "$w" | cut -c1-700 | head -7; done
mkdir -p dl/varona && curl -sL -m 40 -A 'Mozilla/5.0 (compatible; generic-research-client)' -o dl/varona/completeness.pdf https://www.unirioja.es/cu/jvarona/downloads/CompletenessDeltas.pdf; file dl/varona/completeness.pdf; ls -la dl/varona
/TOOLS/python3 -I -c "
for m in ('fitz','pypdf','PyPDF2','pdfminer'):
    try: __import__(m); print(m)
    except Exception as e: pass"; which pdftoppm mutool gs
````

### TOOL RESULT  2026-12-26T00:09:21

````
Exit code 1
cache file: /PAPERS/1812.06560.txt (2224 lines)
# Perturbations of Christoffel-Darboux kernels. I: detection of outliers
arXiv:1812.06560 (fetched 2026-12-26)
## Abstract
Two central objects in constructive approximation, the Christoffel-Darboux kernel and the Christoffel function, are encoding ample information about the associated moment data and ultimately about the
== eterminate
  103: The vanishing of the limit $r_{\infty}(z)=\lim_{n}r_{n}(z)$ for a single non-real $z$ resolves without ambiguity the delicate question whether the moment problem is determinate (has a unique solution).
  262: Henceforth $\mathbb{C}[z]$ stands for the algebra of polynomials with complex coefficients in the indeterminates $z=(z_{1},z_{2},\ldots,z_{d})$. Notice that every function continuous in $\mathbb{C}^{d}$ and vanishing $\mu$-almost everywhere has to vanish on $\supp(\mu)$, which actually shows that $\
== point mass
  111: detects the point mass charge at the point $x$ in the support of the original measure $\mu$, while $\frac{n}{K_{n}(x,x)}$ (seen as a function of $x$) gives the Radon-Nikodym derivative of $\mu$ with respect to
  147: The notion $\widetilde{\mu}\approx\mu$ in ( 1 ) means that the moments of both measures up to order $n$ are sufficiently close, measured in § 3.2 in terms of modified moments, to insure that $K_{n}^{\mu}(z,z)$ is sufficiently close to $K_{n}^{\widetilde{\mu}}(z,z)$ for all $z\in\mathbb{C}^{d}$. In o
  165: Adding point masses to a given measure and recording the change of orthogonal polynomials is not a new theme, see for instance the historical notes in [ 39 , p. 684] . The latter addresses measures on the unit circle, but the same applies to orthogonality on the real line. In case of several variabl
  175: where we discuss new upper and lower bounds for the change of the Christoffel-Darboux kernel after adding a finite number of point masses. A second main result given in § 5 deals with the special case $d=1$ of univariate polynomials and describes asymptotics for the change of the Christoffel-Darboux
  437: Notice that $\mathcal{N}(\mu)=\{0\}$ implies that $\mathcal{S}(\mu)=\mathbb{C}^{d}$. In case of an atomic measure $\mu$ with a finite number of point masses one can show that $\mathcal{S}(\mu)=\supp(\mu)$, but in general $\mathcal{S}(\mu)$ is larger than $\supp(\mu)$; see for instance Example 2.1 .
  809: (b) Consider the case $\nu=\mu+\sigma$ for some positive measure $\sigma$ with compact support; for instance, the case of adding a finite number of point masses.
 1030: Let $\supp(\mu)$ be an infinite set such that there exists an infinite number of orthogonal polynomials $p_{j}^{\mu}$ , and consider the case of adding $\ell$ disjoint point masses in the Zariski closure
== Riesz
== Akhiezer
dl/varona/completeness.pdf: PDF document, version 1.4, 6 pages
total 136
drwxrwxr-x 2 user user   4096 Dec 26 00:09 .
drwxrwxr-x 5 user user   4096 Dec 26 00:09 ..
-rw-rw-r-- 1 user user 127366 Dec 26 00:09 completeness.pdf
/usr/bin/gs
````

### TOOL CALL Bash  2026-12-26T00:09:25

````
command:
cd /WORK/dl/varona; gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=t.txt completeness.pdf 2>&1 | tail -2; wc t.txt; head -30 t.txt | cut -c1-160; grep -n -iE 'determinate|Corollary|Freud|Akh' t.txt | cut -c1-220 | head -30; cd ../..//PAPERS; ls -la | grep 9906008; mkdir -p ../PC-4375/dl/simon; gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=../PC-4375/dl/simon/s.txt math_ph_9906008.pdf 2>&1 | tail -2; cd ../PC-4375/dl/simon; wc s.txt; grep -n -iE 'mass at|µ\(\{|\(\{x|\(\{0|pure point|at most|Christoffel|Carleman' s.txt | cut -c1-200 | head -40
````

### TOOL RESULT  2026-12-26T00:09:28

````
323  2252 24152 t.txt
                           ONCOMPLETENESSOFORTHOGONALSYSTEMS
                                               ANDDIRACDELTAS
                                        ´
                              Mario Perez Riera and Juan L. Varona Malumbres
                        Given a positive measure µ supported on a set Ω ⊆ C, an orthonormal
                        system {ϕ }       and a point a ∈ Ω, we study the relationship among
                                   n n≥0                 P
                        µ({a}), the kernels K (a,a) =      n   ϕ (a)ϕ (a) and the denseness of
                                               n           k=0 k       k
                                           2             2
                        span{ϕ }      in L (µ) and in L (ν), where ν = µ+Mδ .
                               n n≥0                                             a
                                                   0. Introduction
                   Let µ be a positive measure supported on a subset Ω ⊆ C and {ϕ :Ω → C}               an
                                        2        2                                       n          n≥0
               orthonormal system in L (µ) = L (Ω,µ). Then
                                             Z ϕnϕmdµ=0, if n6=m;
                                              Ω               1,  if n = m.
                                                                2
               The system {ϕ }       is said to be complete in L (µ) if the set span{ϕ }    of ﬁnite linear
                              n n≥0       2                                         2 n n≥0
               combinations is dense in L (µ) or, in other terms, if for each Φ ∈ L (µ)
                                      Z Φϕndµ=0 ∀n≥0 ⇐⇒ Φ=0 µ-a.e.
                                       Ω
               (the orthogonality is not required here).
                                              n n                         o
                                                X                                        2
                   For each n ≥ 0, set Πn =         λkϕk;λ0,...,λn ∈ C . The best L (µ) approximant
                                                k=0
                                   2
85:            (2) can also be obtained as a corollary of lemma 1.
249:                  The measure µ is said to be determinate if there does not exist any other positive
253:              otherwise, µ is said to be indeterminate.
257:              Every determinate measure is N-extremal, and every indeterminate N-extremal measure
259:                  If µ is determinate, then
262:              (see, e.g., [6, p. 45, corollary 2.6]), while if µ is indeterminate then
265:              (see, e.g., [1, p. 50] and [6, p. 50, corollary 2.7]).
270:                  a) µ indeterminate N-extremal, µ({a}) = 0 =⇒ ν indeterminate not N-extremal.
271:                  b) µ indeterminate N-extremal, µ({a}) > 0 =⇒ ν indeterminate N-extremal.
272:                  c) µ indeterminate not N-extremal =⇒ ν indeterminate not N-extremal.
273:                  d) µ determinate, µ({a}) = 0 =⇒ ν determinate or indeterminate N-extremal.
274:                  e) µ determinate, µ({a}) > 0 =⇒ ν determinate.
275:                      Proof. a), b) and c): since µ is indeterminate, ν = µ + Mδa is also indeterminate.
282:                      d) and e): if µ is determinate, from (4) and theorem 1 it follows that the polynomials
284:                are dense in L (ν), so that ν is either determinate or indeterminate N-extremal. This
288:                indeterminate N-extremal, so that it is determinate.
294:                is either indeterminate N-extremal (every indeterminate N-extremal measure is of this
295:                form) or determinate (take, for example, {a }                bounded), it can be shown that the
301:                is determinate. A proof can be seen in [2]; it is also a cons
[... 1081 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T00:09:32

````
command:
cd /WORK; sed -n 240,268p dl/varona/t.txt; sed -n 306,322p dl/varona/t.txt; sed -n 30,62p dl/varona/t.txt; P="python3 -I /TOOLS/read_paper.py"; $P 2008.12698 --lines 588-612 | grep -v ': *$'| cut -c1-500
grep -n -a -iE 'ρ\(\{|\(\{x0|maximal mass|point mass|=0.*determinate' dl/simon/s.txt | cut -c1-200 | head -20; sed -n 142,150p out/proof.md; sed -n 36,60p out/README.md
````

### TOOL RESULT  2026-12-26T00:09:33

````
n∈Z
              Then, if we consider a ﬁnite positive measure µ supported on the unit circle and the
              orthonormal system {ϕ }     obtained from {zn}    , part b) in theorem 1 holds, so that
              part a) also holds.   n n∈Z                    n∈Z
                  In contrast, the real case is more interesting, as we see in the next section.
                               2. Orthogonal polynomials on the real line
                  In the following we will consider a system {p }   of polynomials (p  of degree n)
                                                              n n≥0                  n
              orthonormal with respect to some positive measure µ on R.
                  The measure µ is said to be determinate if there does not exist any other positive
              measure η on R such that
                                      Z   n         Z   n
                                       Rx dµ(x)= Rx dη(x)          ∀n≥0;
              otherwise, µ is said to be indeterminate.
                                                      2
                  The system {p }      is complete in L (dµ) if and only if µ is N-extremal (see [5]).
                                n n≥0
              Every determinate measure is N-extremal, and every indeterminate N-extremal measure
              is a countable sum of Dirac deltas (see [2]).
                  If µ is determinate, then
                                        lim    1     =µ({a})     ∀a ∈ R                         (4)
                                         n Kn(a,a)
              (see, e.g., [6, p. 45, corollary 2.6]), while if µ is indeterminate then
                                           lim    1    >0      ∀a ∈ C                           (5)
                                            n Kn(a,a)
              (see, e.g., [1, p. 50] and [6, p. 50, corollary 2.7]).
                  Now, the previous results provide a simple proof of the following:
                                                        5
                Theorem 2. Let {pn}n≥0 be a system of polynomials orthonormal with respect to a
                 [1] N. I. Akhiezer, The Classical Moment Problem (Oliver and Boyd, Edinburgh, 1965).
                 [2] C. Berg and J. P. R. Christensen, Density questions in the classical theory of moments,
                      Ann. Inst. Fourier 31 (1981), 99–114.
                 [3] T. S. Chihara, An Introduction to Orthogonal Polynomials (Gordon and Breach, New
                      York, 1978).
                 [4] P. Nevai, Orthogonal Polynomials, Mem. Amer. Math. Soc. 213 (1979).
                 [5] M. Riesz, Sur le probl`eme des moments et le th´eor`eme de Parseval correspondant,
                      Acta Litt. Ac. Sci. Szeged 1 (1923), 209–225.
                                                                    6
              [6] J. A. Shohat and J. D. Tamarkin, The Problem of Moments (Math. Surveys No. 1,
                  Amer. Math. Soc., Providence, RI, 1970).
              Mario P´erez Riera                         Juan L. Varona Malumbres
              Dpto. de Matem´aticas                      Dpto. de Matem´aticas y Computaci´on
              Universidad de Zaragoza                    Universidad de La Rioja
              50009 Zaragoza                             26004 Logrono˜
              Spain.                                     Spain.
                                           e-mail: [email redacted]
                                   2
               in Π of any f ∈ L (µ) is given by the n-th partial sum of its Fourier series with respect
                   n
               to the set {ϕ }    . Thus the best approximant is
                            n n≥0                               Z
                                               n
                                  S (f,x) = Xc (f)ϕ (x) =          f(y)K (x,y)dµ(y),
                                    n 
[... 5441 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T00:10:05

````
command:
cd /WORK; 
python3 -I - <<'E'
s=open('scripts/cert_stats.py').read()
i=s.index("import math\ndef lg")
head='"""Number of independent null constraints of order <= n_max, n_max = 2..8: rank modulo the prime 2^61-1 of the\nentries of 100 random states. Also the largest spin and mass squared in each certificate.\nRun from inside out/: python3 -I src/constraint_rank.py   (standard library only)"""\n'
s=head+s[:i]+s[i:].replace("f'out/cert/","f'cert/")
open('out/src/constraint_rank.py','w').write(s)
def sub(fn,pairs):
    t=open(fn).read()
    for a,b in pairs:
        assert t.count(a)>=1,(fn,a[:50]); t=t.replace(a,b)
    open(fn,'w').write(t)
sub('out/proof.md',[
("Hence V(n_max) decreases to sqrt(2/3) as n_max -> inf.","Hence V(n_max) does not increase with n_max and tends to sqrt(2/3) as n_max -> inf. (It is constant on each pair n_max = 2N+1, 2N+2.)"),
("So V(n_max) decreases to sqrt(2/3). As lambda_N > 0","So V(n_max) does not increase with n_max and tends to sqrt(2/3). As lambda_N > 0"),
("The bound decays only like 1/log n_max. This agrees with the slow numerical convergence reported in arXiv:2606.19420.",
"""The bound decays like 1/log n_max. It is an upper bound on lambda_N only. No lower bound of this kind is proved here, so it does not by itself explain the slow numerical convergence reported in arXiv:2606.19420.

*Remark (the limit without a rate).* That lambda_N -> 0 also follows from a classical theorem. If a measure mu on the real line is determinate and K_n is the kernel of its orthonormal polynomials, then 1/K_n(a,a) -> mu({a}) for every real a (M. Perez Riera and J. L. Varona, J. Comput. Appl. Math. 58 (1995) 225-231, eq. (4), where Shohat and Tamarkin, The Problem of Moments, p. 45, corollary 2.6, is given as the source). Apply it to the symmetric law mu of the variable +-sqrt(y), each sign with probability 1/2, with y distributed by nu. Its odd moments vanish and its moment of order 2n is (n!)^2. As (n!)^{-1/n} >= 1/n, Carleman's condition for the real line holds (arXiv:2008.12698, Theorem 5.1), so mu is determinate. A polynomial p of degree <= 2N with p(0) = 1 has an even part q(x^2) with deg q <= N and q(0) = 1, and dropping the odd part does not increase int p^2 dmu. So 1/K_{2N}(0,0) = lambda_N, and the limit is mu({0}) = 0. The proof above does not use this theorem. It gives the limit directly, with a rate."""),
("## 5. A crossing-symmetric amplitude with an exact gap\n","## 5. A crossing-symmetric amplitude with an exact gap\n\nSections 5 and 6 prove Theorem 4. It is an addition to the answer. Theorems 1 to 3 do not use it.\n"),
])
sub('out/README.md',[
("So V(n_max) decreases to sqrt(2/3), and it stays above it for every finite n_max.","So V(n_max) does not increase with n_max and tends to sqrt(2/3). It stays above sqrt(2/3) for every finite n_max, and it is equal for n_max = 2N+1 and 2N+2."),
("(Rounded up. The decrease is slow.)","(Rounded up, except that the limit is rounded to nearest. Claim 2 gives an upper bound on the rate, not the true rate.)"),
("So the two limits commute.\n","So the two limits commute. This claim is an addition to the answer, not part of it. Claims 1 to 4 do not use it. It rests on Proposition 5.1 of the proof, whose constants are not computed. The checker tests the identities behind that proposition on samples only.\n"),
("(needs mpmath, about 30 s, one core)","(needs Python 3 with mpmath, about 30 s, one core). Without mpmath it stops with a message and a nonzero exit code"),
("The checker tests every equation in exact arithmetic.","The checker tests every equation in exact arithmetic. The spectra are close to the limit, so they contain spins up to 10^150 and masses squared up to about 10^300 (in units of m_rho^2). This is expected. In the limit the heavy states go to infinite mass and infinite spin with J(J+1)/m^2 fixed at the Gauss nodes. For even n_max one more state has a large value of J(J+1)/m^2.\n- The number of \"exact equations\" printed by the checker includes dependent and trivially equal ones. For n_max = 2, ..., 8 the number of independent constraints is 1, 3, 6, 10, 15, 21, 28. So 63 printed equations at n_max = 8 stand for 28 independent ones. `src/constraint_rank.py` computes these ranks. Output in `runs/constraint_rank.log`."),
("- arXiv:2201.11575 has","- arXiv:2612.41357 finds a positive impact-parameter profile given by the Bessel function K_0, and the one-third share of the rho in pion scattering. The measure nu of the proof has the density 2K_0(2 sqrt y).\n- The limit lambda_N -> 0 without a rate also follows from the classical theorem on Christoffel functions of determinate measures (M. Perez Riera and J. L. Varona, J. Comput. Appl. Math. 58 (1995) 225-231, eq. (4)). See the remark in section 4 of the proof. The proof does not use it.\n- arXiv:2201.11575 has"),
])
sub('out/summary.json',[
("V(n_max) decreases to sqrt(2/3).","V(n_max) does not increase with n_max and tends to sqrt(2/3)."),
('"arXiv:2008.12698, https://arxiv.org/abs/2008.12698, Theorem 7.1, Carleman\'s condition"','"M. Perez Riera, J. L. Varona, On completeness of orthogonal systems and Dirac deltas, J. Comput. Appl. Math. 58 (1995) 225-231, https://www.unirioja.es/cu/jvarona/downloads/CompletenessDeltas.pdf, eq. (4), used only in a remark",\n  "arXiv:2008.12698, https://arxiv.org/abs/2008.12698, Theorems 5.1 and 7.1, Carleman\'s condition"'),
("is implicit in its eq. (44).","is implicit in its eq. (44). The limit lambda_N -> 0 without a rate also follows from the classical theorem on Christoffel functions of determinate measures."),
("The constants in the all-orders statement are not computed,","The all-orders amplitude is an addition to the answer and the other results do not use it. Its constants are not computed,"),
("in exact arithmetic, and the identities","in exact arithmetic (up to 63 equations each, of which 28 are independent at n_max = 8), and the identities"),
])
sub('out/verify.py',[
("so V(n_max) decreases to sqrt(2/3)","so V(n_max) does not increase and tends to sqrt(2/3)"),
("{cnt} exact equations,","{cnt} exact equations ({nmax*(nmax-1)//2} independent),"),
])
E
grep -n 'import' out/verify.py | head; grep -n '30 s' out/README.md
````

### TOOL RESULT  2026-12-26T00:10:05

````
4:import json, os, random, sys, time
5:from fractions import Fraction as F
6:from math import comb, factorial
7:import mpmath as mp
24:- `python3 -I verify.py` (needs Python 3 with mpmath, about 30 s, one core). Without mpmath it stops with a message and a nonzero exit code. It prints one line per claim and includes wrong inputs that must fail. Saved output: `check_output.txt`.
````

### TOOL CALL Bash  2026-12-26T00:10:17

````
command:
cd /WORK/out
python3 -I - <<'E'
t=open('verify.py').read()
t=t.replace("import mpmath as mp\n","try:\n    import mpmath as mp\nexcept ImportError:\n    sys.exit('verify.py needs the Python package mpmath. No claim was checked.')\n",1)
open('verify.py','w').write(t)
E
/TOOLS/python3 -I verify.py; echo "without mpmath: exit $?"
T=$(mktemp -d); cp -r verify.py cert $T/
(cd $T; timeout 300 python3 -I verify.py > o.txt 2>&1; echo $? > e.txt) & timeout 120 python3 -I src/constraint_rank.py > runs/constraint_rank.log 2>&1 & timeout 120 python3 -I src/identities.py > runs/identities.log 2>&1 &
wait; echo "checker exit $(cat $T/e.txt)"; cp $T/o.txt check_output.txt; grep -E '^(CLAIM|ALL)|n_max=8 M' check_output.txt | cut -c1-190; cat runs/identities.log; head -8 runs/constraint_rank.log; tail -1 runs/constraint_rank.log
cat >> sources.md <<'E'
- https://www.unirioja.es/cu/jvarona/downloads/CompletenessDeltas.pdf : M. Perez Riera and J. L. Varona, On completeness of orthogonal systems and Dirac deltas, J. Comput. Appl. Math. 58 (1995) 225-231. Section 2, eq. (4): for a determinate measure 1/K_n(a,a) tends to the mass at a. Used only in a remark. It cites Shohat and Tamarkin, p. 45, for this. That book was not opened.
- https://arxiv.org/abs/2008.12698 : also Theorem 5.1, Carleman's condition on the real line.
- https://arxiv.org/abs/math/9907110 : Berg, Chen and Ismail, introduction and part of section 2. Hamburger's determinacy criterion with the same minimum. Not used in the proof.
- https://arxiv.org/abs/math-ph/9906008 : word search only, for a statement on point masses. Not used.
- https://arxiv.org/abs/1812.06560 : abstract and word search only, on Christoffel functions and point masses. Not used.
E
D=$(date -u '+%Y-%m-%d %H:%M'); cat >> log.md <<E
- $D. Revision after an internal review, which found no error in the claims. Changes: (1) "decreases" replaced by "does not increase and tends to", because V is equal for n_max = 2N+1 and 2N+2. (2) The sentence that linked the 1/log bound to the slow numerical convergence was corrected. Only an upper bound on the rate is proved. (3) Remark added on the classical theorem for Christoffel functions, with an opened reference and the symmetrisation it needs. (4) arXiv:2612.41357 added to the closest results. (5) Size of spins and masses in the certificates explained. (6) The all-orders amplitude is marked as an addition with constants that are not computed. (7) Independent constraints counted (28 at n_max = 8) with a new program. (8) The checker stops with a clear message when mpmath is missing.
- $D. Checker rerun from a clean copy: exit $(cat $T/e.txt), all claims pass. Public issue search: no issue on this problem. The results did not change.
E
python3 -I -c "import json;d=json.load(open('summary.json'));print(len(d),d['setup field'],len(d['title']))"
grep -c ';' *.md summary.json; grep -rnlE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|notes\.md|list_issues\.py|[setup file]|user' .; grep -nE 'decreas' *.md summary.json verify.py | cut -c1-140
grep -i -m1 'berg' ..//PAPERS/math_9907110.txt; head -3 ../dl/varona/t.txt; du -sh runs; python3 -I /TOOLS/list_issues.py PC-4375 | head -3
````

### TOOL RESULT  2026-12-26T00:10:47

````
verify.py needs the Python package mpmath. No claim was checked.
without mpmath: exit 1
[1]   Done                    ( cd $T; timeout 300 python3 -I verify.py > o.txt 2>&1; echo $? > e.txt )
[2]-  Done                    timeout 120 python3 -I src/constraint_rank.py > runs/constraint_rank.log 2>&1
[3]+  Done                    timeout 120 python3 -I src/identities.py > runs/identities.log 2>&1
checker exit 0
CLAIM 1: PASS  dual functional: heavy states obey Phi >= -K/x, so b2^2 <= 2/(3-2 lambda_N) + O(1/M'^2)   [1s]
CLAIM 2: PASS  lambda_N <= (pi^{5/2}/8)/sum_{k<=N} 1/(2k+1) -> 0, so V(n_max) does not increase and tends to sqrt(2/3)   [21s]
    n_max=8 M'^2=10000: 436 states, 63 exact equations (28 independent), b2=1.0505120408, V(n_max)=1.0505120408, ok
    n_max=8 M'^2=4: 436 states, 63 exact equations (28 independent), b2=1.0505120408, V(n_max)=1.0505120408, ok
CLAIM 3: PASS  exact rational spectra with an exact gap reach V(n_max) (n_max=2..8), control rejected   [24s]
CLAIM 4: PASS  b1 = b2 = V(n_max) at the exact spectra, |b1-b2| <= 2 sqrt((eta+sqrt2/M'^2)/V) (worst ratio 0.549), F->-F reflects   [24s]
CLAIM 5: PASS  crossing-symmetric amplitude with a pure spin-one rho and exact gap: identities and estimates of the proof   [30s]
ALL CLAIMS PASS
rho, J=0 and order-2 entries: mismatches 0
identity (6.4): mismatches 0  negative U_K: 0  negative R_{n,J}: 0
2 equations 2 rank 1
3 equations 6 rank 3
4 equations 11 rank 6
5 equations 18 rank 10
6 equations 26 rank 15
7 equations 36 rank 21
8 equations 47 rank 28
2 4 log10 max spin 150.0  log10 max mass^2 250.0
8 10000 log10 max spin 150.0  log10 max mass^2 299.7
11 [setup value] 105
README.md:0
log.md:0
proof.md:0
sources.md:0
summary.json:0
log.md:18:- 2026-12-26 00:10. Revision after an internal review, which found no error in the claims. Changes: (1) "decreases" replaced by "d
Christian Berg
                           ONCOMPLETENESSOFORTHOGONALSYSTEMS
                                               ANDDIRACDELTAS
                                        ´
72K	runs
0 issue(s) name PC-4375
````

### TOOL CALL Bash  2026-12-26T00:10:51

````
command:
sed -n 1,28p /PAPERS/math_9907110.txt | grep -v '^$' | cut -c1-120; cd /WORK; echo "Revision after review done $(date -u '+%Y-%m-%d %H:%M') UTC, all 8 points fixed, checker passes." >> notes.md; sed -n 26,34p out/README.md | cut -c1-260
````

### TOOL RESULT  2026-12-26T00:10:51

````
# Small eigenvalues of large Hankel matrices:The indeterminate case
arXiv:math/9907110 (fetched 2026-12-25)
## Abstract
In this paper we characterise the indeterminate case by the eigenvalues of the Hankel matrices being bounded below by a 
Full text source: arxiv html
# Small eigenvalues of large Hankel matrices: The indeterminate case
Thanks: This research is partially supported by the EPSRC GR/M16580
and NSF grant DMS 99-70865
Christian Berg
Yang Chen
Mourad E. H. Ismail
###### Abstract
In this paper we characterise the indeterminate case
by the eigenvalues of the Hankel matrices being bounded below by a strictly
positive constant. An explicit lower bound is given in terms of the orthonormal
polynomials and we find expressions for this lower bound in a number of
indeterminate moment problems.
- The number of "exact equations" printed by the checker includes dependent and trivially equal ones. For n_max = 2, ..., 8 the number of independent constraints is 1, 3, 6, 10, 15, 21, 28. So 63 printed equations at n_max = 8 stand for 28 independent ones. `s
- `src/identities.py`: exact test of the identities of the proof, written separately. Output in `runs/identities.log`.
- `src/lp_check.py`: independent linear programs. Output in `runs/lp_check.log`.
- `src/build_cert.py`: the program that built the spectra.

What the checker does and does not do: the statements for all n_max, all levels and all spins rest on `proof.md`. The checker tests finite cases, the exact spectra, and samples of the estimates.
The linear programs use a finite grid, so they give lower bounds only. For n_max = 3 they lie between V^2 and the proved upper bound. For n_max = 4 they fall below V^2 (1.27778 against 1.33334 at M'^2 = 100), because the last moment needs very large impact par

## Closest earlier results
````

## ASSISTANT  2026-12-26T00:10:52

Done.
