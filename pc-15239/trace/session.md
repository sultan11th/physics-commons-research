# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-15239. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-26T08:21:01 to 2026-12-26T09:27:13.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-26T08:21:02

[Instruction text removed. It starts the work on PC-15239 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-26T08:21:05

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null; wc *.md input/*; python3 -I /TOOLS/list_issues.py PC-15239 | head -40; cat [agent-state path redacted] 2>/dev/null | head -20
````

### TOOL RESULT  2026-12-26T08:21:05

````
Sat Dec 26 08:21:05 UTC 2026
.:
total 148
drwxrwxr-x   6 user user  4096 Dec 26 08:21 .
drwxrwxr-x 633 user user 36864 Dec 26 08:21 ..
-rw-rw-r--   1 user user  9305 Dec 25 19:45 notes_statement.md
drwxrwxr-x   5 user user  4096 Dec 26 02:27 dl
-rw-rw-r--   1 user user   752 Dec 25 19:45 fill.py
drwxrwxr-x   2 user user  4096 Dec 25 19:31 input
drwxrwxr-x   2 user user  4096 Dec 25 19:45 out
-rw-rw-r--   1 user user  8369 Dec 25 19:45 notes_plan.md
-rw-rw-r--   1 user user  5709 Dec 26 02:28 notes_literature.md
-rw-rw-r--   1 user user  1060 Dec 25 19:39 probe_bound.py
-rw-rw-r--   1 user user   876 Dec 25 19:36 probe_edge.py
-rw-rw-r--   1 user user   655 Dec 25 19:38 probe_edge_big.py
-rw-rw-r--   1 user user  1305 Dec 25 19:34 probe_identity.py
-rw-rw-r--   1 user user   727 Dec 25 19:36 probe_small.py
drwxrwxr-x   2 user user  4096 Dec 26 02:27 runs
-rw-rw-r--   1 user user   790 Dec 25 19:45 summarize.py

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 25 19:31 .
drwxrwxr-x 6 user user 4096 Dec 26 08:21 ..
-rw-rw-r-- 1 user user    2 Dec 26 06:21 accepted_results.json
-rw-rw-r-- 1 user user 3589 Dec 26 06:21 problem.json
-rw-rw-r-- 1 user user  102 Dec 26 06:21 related_index.md
-rw-rw-r-- 1 user user    2 Dec 26 06:21 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 25 19:45 .
drwxrwxr-x 6 user user 4096 Dec 26 08:21 ..
-rw-rw-r-- 1 user user 1529 Dec 26 02:28 log.md
-rw-rw-r-- 1 user user 2268 Dec 26 02:28 sources.md
   80  1664  9305 notes_statement.md
   73  1496  8369 notes_plan.md
   41   926  5709 notes_literature.md
    0     1     2 input/accepted_results.json
   80   417  3589 input/problem.json
    3    16   102 input/related_index.md
    0     1     2 input/related_issues.json
  417  6537 39307 total
0 issue(s) name PC-15239
````

### TOOL CALL Bash  2026-12-26T08:21:05

````
command:
cd /WORK; head -c 9000 notes_plan.md; echo; echo =======; head -c 12000 notes_statement.md
````

### TOOL RESULT  2026-12-26T08:21:05

````
[setup line removed]

## Main target
Theorem to prove. Let X = X^T be N x N with independent centered entries on and above the diagonal, a common off-diagonal law with E|X_ij|^2 = 1/N and E X_ij^2 = 0, a diagonal law on the same scale, and all moments of sqrt(N) X_ij bounded. Let |z0| = 1. For every f in C_c^2(C),
E sum_i f( sqrt(N) (conj(z0) sigma_i - 1) ) -> (1/pi) * integral over C of f(w) Theta(2 Re w) d^2w,
where Theta is the AI-dagger edge profile (formula in the brief). The limit is the one of the Gaussian ensemble, so the answer to the question is yes. The aim is an error N^(-c).

## What counts as settled
A complete written proof for all light-tailed laws in the statement, including scaled symmetric Bernoulli real and imaginary parts. Test functions are enough. A proof only for laws with a bounded density, or only with four matching moments, is partial and does not count.

## Routes
Notation: Y = X - z, R = (Y*Y + eta^2)^(-1), t = eta Tr R / N, h_eta = log det(Y*Y + eta^2), eta0 = N^(-3/4-delta).

Route 1 (best): Girko formula plus Green function comparison, as in Cipolloni, Erdos and Schroeder (arXiv 1908.00969).
1. Girko formula, E sum f = (1/4 pi) E int (Lap f) h_0. Known.
2. Local law for the Hermitization at | |z| - 1 | < C N^(-1/2). Known for independent entries (1907.13631, Theorem 5.2). For symmetric X the covariance has one extra term of size 1/N with a transpose. M and the leading stability operator do not change. Routine but long. Needs a written adaptation.
3. Gaussian lower tail, E #{singular values of X - z below eta} <= N^(3/2+eps) eta^2 for eta <= N^(-3/4). This was the hard step. The probe found a short proof (see Probe). It still needs a careful write-up.
4. Comparison flow for E t at eta0 and for the integral of (Lap f) h_eta0. Routine with one new point: G_{a,a+N} is of order one, and in the symmetric class it enters terms with a != b. Power counting is under Probe.
5. Polynomial lower bound for the smallest singular value of X - z for discrete laws, P(sigma_min <= N^(-A)) <= N^(-B). Nguyen (1102.1476, Theorem 1.5) proves it for symmetric matrices with iid upper entries and a symmetric shift. The complex case and a different diagonal law must be checked in the proof. Mostly known, with a gap to close.
6. Limit of the Gaussian density. Known (2511.21643, eq. (12) and (13)).
Open steps: none without an idea. Steps 2 and 5 carry the risk.

Route 2: run the loop equation of step 3 directly for general X, with cumulant errors. It removes the comparison for the lower tail. Third and fourth cumulant terms need step 2 anyway. Fallback for part of step 4.

Route 3: Dyson Brownian motion for the singular values of X - z (class CI) with relaxation at the cusp, then a short-time comparison. The relaxation step at the cusp is open for this class. Not preferred.

## Probe
**Lower tail (step 3).** For the Gaussian ensemble, integration by parts gives the exact identity
E[ t^2 + eta^2 Tr R^2 / N^2 ] = 1 - eta E t + E Re (z/N) Tr R Y*.
The law is invariant under rotation, so the last term equals -E N_eta(r)/N at |z| = r. Here N_eta(r) is the mass of (1/4 pi) Lap h_eta in the disc of radius r. So E t^2 <= a_eta(r), with a_eta(r) = 1 - E N_eta(r)/N. The function E h_eta is convex in log r. With r' = r exp(-N^(-1/2)) this gives
a_eta(r) <= a_0(r') + sqrt(N) * integral_0^eta E t_s(r') ds <= a_0(r') + sqrt(N) eta sup_{s <= eta} sqrt(a_s(r')).
The known Gaussian density gives a_0(r') <= C N^(-1/2) at the edge. For eta <= N^(-3/4), start from a <= 1 and iterate a fixed number of times. The result is E t^2 <= N^(-1/2+eps). Since t >= #{sigma_i <= eta}/(2 N eta), the tail bound follows. This is a derivation on paper, not yet refereed line by line.
- `probe_small.py`: N = 2, 5, 12, four seeds, 24 comparisons. Both sides agree, with differences up to about 2.4 standard errors and no consistent sign.
- `probe_identity.py`, `probe_bound.py`: N = 50 to 200 at |z| = 1. The count divide
[... 13676 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T08:21:06

````
command:
cd /WORK; head -c 9000 notes_literature.md; echo; echo ======; head -c 5000 input/problem.json
````

### TOOL RESULT  2026-12-26T08:21:06

````
[setup line removed]
Closest earlier result: arXiv 1908.00969, Theorem 1 (edge universality for iid entries, no symmetry). The nearest public hint for the symmetric case is arXiv 2404.17512, Section 2.2.1, footnote 8 (an expectation for correlated entries, with no proof).

Searched on 2026-12-26. "Not found" below means not found by these searches. It is not a proof of absence.

## Main target
**Abstract statement.** Let X = X^T have independent centered entries on and above the diagonal, E|X_ij|^2 = 1/N, E X_ij^2 = 0, all moments finite. Then the mean eigenvalue measure, rescaled by sqrt(N) at a point of the unit circle, has the same limit against C_c^2 test functions as for Gaussian entries.

**Status: open in every source opened. No proof found.**

What the sources say:
- 2511.21643 (cache lines 145 to 190): the profile is derived for Gaussian entries, eq. (13). For Bernoulli entries there are numerics only (line 188).
- 2606.03447, Section 2.3 (text lines 457 to 459): "we conjecture that Eqs. (2.21) and (2.23) hold universally".
- Oberwolfach report 2026 (text line 328): "a new edge-scaling limit which we conjecture to be universal".
- 2410.21032, closing questions (cache line 1902): "Can we analytically prove universality in these two cases by deforming the Gaussian ensembles considered so far?" The two cases are AI-dagger and AII-dagger.
- 2611.40872 (thesis, November 2026, cache lines 4490 to 4508): speaks of "three conjectured universality classes" and studies AI-dagger numerically. Read by keyword only.

**The closest hint, to be named in any write-up.** 2404.17512 proves edge universality for A + X with iid X (Theorem 2.9). Section 2.2.1 (cache lines 455 to 515) sketches an extension to correlated entries. Footnote 8 reads: "we expect that the stronger self-contained version of GFT with two moments matching still works showing that X with general non-Gaussian correlated entries has the same edge statistics as a Gaussian matrix with the same correlations."
- Taken formally for X = X^T, that expected step plus the Gaussian profile of 2511.21643 would give the main target.
- It is stated as an expectation. The paper says "We omit the details for brevity".
- Its second step splits off a small multiple of a full Ginibre matrix. A symmetric X has no such part, because X_ij = X_ji. So that step does not apply here (my reading, the paper does not discuss the symmetric case). The paper's limit is the Ginibre one, not the AI-dagger one.
- Consequence: the comparison strategy is not a new idea. The new content must be the full proof for the symmetric class.

## Parts of the proof (the plan names no separate fallback theorem)
1. **Gaussian lower tail.** Statement: for Gaussian X = X^T and |z| near 1, the expected number of singular values of X - z below eta is at most N^(3/2+eps) eta^2 for eta <= N^(-3/4). Not found. Known analogue: 1908.01653 for the shifted complex Ginibre matrix (seen in search results only, not opened). Looks new, but alone it is a partial result.
2. **Local law at the edge for X = X^T.** Not found. 1907.13631, Theorem 5.2 needs independent entries. 2102.03335, Remark 2.3 (cache lines 167 to 181) allows dependent pairs (x_ij, x_ji), but its Theorem 5.1 is inside the spectrum.
3. **Smallest singular value for discrete symmetric laws.** Mostly known: 1102.1476, Theorem 1.5. No source found that states the complex shifted case with a different diagonal law.
4. **Version with four matching moments.** No symmetric version found. It would be a small step beyond known methods, and the plan already says it does not count.
5. **No outliers.** 2609.27971 proves strong convergence for transpose-correlated families under a fourth moment bound. Its introduction (cache line 63) separates this from a circular law. It has no local eigenvalue statistics, so it does not touch the target.

## Searches
- **Web search, 14 queries.** Themes: edge universality for complex symmetric matrices, AI-dagger and AII-dagger with a four moment theorem, Green fun
[... 5272 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T08:29:12

````
command:
cd /WORK; T=/TOOLS/read_paper.py
cat > notes.md <<'E'
# Notes (session started 2026-12-26 08:21 UTC)
IDEA (new, replaces plan steps 2,3,5): exact identity d_s l = 1 - eta t - t^2 - Re Q, s=log|z|, l=h/(2N), t=d_eta l,
Q=(1/N)Tr X G21 + <G11><G22> is a fluctuation averaged error, |Q| <= N^xi ImG/(N eta).
-> characteristics (outward in r) give the averaged law at the edge WITHOUT cusp fluctuation averaging.
Phi=t(r^2-1+tau^2)-eta, tau=t+eta: d/ds(Phi e^-s)=e^-s q (r^2-1+tau^2+2 t tau), q=-d_eta Re Q.
-> lower tail for general X: integrate identity against window cutoff, move d_r on cutoff. E t^2<=N^(-1/2+), down to eta=N^(-1-c).
-> tiny singular values: Jensen from |z|=3 costs N^(1/2+xi) on the window, beaten by P(sigma_min<N^(-1-c))<=N^(-1/2-2c).
-> then GFT for E h_eta0 only (third cumulant isotropic sums, fourth cumulant leading term smooth in z).
E
python3 -I $T 1705.10661 | head -60; python3 -I $T 1705.10661 --grep "Theorem 4.1" | head -20
````

### TOOL RESULT  2026-12-26T08:29:12

````
cache file: /PAPERS/1705.10661.txt (3016 lines)
# Random Matrices with Slow Correlation Decay

arXiv:1705.10661 (fetched 2026-12-25)

## Abstract

We consider large random matrices with a general slowly decaying correlation among its entries. We prove universality of the local eigenvalue statistics and optimal local laws for the resolvent away from the spectral edges, generalizing the recent result of [ arXiv:1604.08188 ] to allow slow correlation decay and arbitrary expectation. The main novel tool is a systematic diagrammatic control of a multivariate cumulant expansion.

Full text source: arxiv html

section headings:
   31: ###### Abstract.
   38: ###### Key words and phrases:
   41: ###### 2010 Mathematics Subject Classification
   44: ## 1. Introduction
  165: ## 2. Main results
  207: ### 2.1. Notations and conventions
  226: ### 2.2. Assumptions
  230: ###### Assumption (A) (Bounded expectation) .
  234: ###### Assumption (B) (Finite moments) .
  246: ###### Assumption (CD) (P olynomially decaying metric correlation structure) .
  265: ###### Assumption (E) (Flatness) .
  276: ### 2.3. Local law
  291: ###### Theorem 2.1 (Local law outside of the spectrum and global law) .
  309: ###### Theorem 2.2 (Local law in the bulk of the spectrum) .
  331: ### 2.4. Delocalization, rigidity and universality
  337: ###### Corollary 2.3 (No eigenvalues outside the support of the self-consistent density) .
  345: ###### Corollary 2.4 (Bulk delocalization) .
  353: ###### Corollary 2.5 (Bulk rigidity) .
  367: ###### Assumption (F) (Fullness) .
  379: ###### Corollary 2.6 (Bulk universality) .
  389: ###### Remark 2.7 .
  404: ### 2.5. Relaxed assumption on correlation decay
  413: #### Cumulant norms
  454: ###### Remark 2.8 .
  468: ###### Assumption (C) ($\kappa$–correlation decay) .
  480: ###### Assumption (D) (Higher order correlation decay) .
  488: ###### Remark 2.9 .
  492: ### 2.6. Some examples
  497: ###### Example 2.10 (Polynomially decaying model) .
  505: ###### Example 2.11 (Block matrix) .
  518: ###### Example 2.12 (Correlated Gaussian matrix models) .
  526: ###### Example 2.13 (Fourfold symmetry) .
  536: ## 3. General multivariate cumulant expansion
  540: ### 3.1. Precumulants: Definition and relation to cumulants
  556: ###### Lemma 3.1 (Pre-cumulant Lemma) .
  587: ###### Proof.
  637: ### 3.2. Precumulant expansion formula
  649: ###### Proposition 3.2 (Multivariate cumulant expansion) .
  669: ###### Proof.
  702: ### 3.3. Toy model
  720: #### 3.3.1. Expansion of a weakly dependent function
  728: ###### Lemma 3.3 .
  734: ###### Proof.
  801: #### 3.3.2. Expansion of a product of weakly dependent functions and self-energy renormalization
  832: ## 4. Bound on the error matrix $D$ through a multivariate cumulant expansion
  840: ###### Theorem 4.1 (Bound on the Error) .
  860: ###### Remark 4.2 .
  874: ###### Remark 4.3 .
  490: For the proof of Theorem 2.2 we need Assumptions (B) , (C) and (D) only for finitely many values of $q,R$ up to some threshold, depending only on the parameters $D,\gamma,\epsilon$ in the statement and $\mu$ from Assumption (D) . This follows from the fact that the high moment bound from Theorem 4.1
  840: ###### Theorem 4.1 (Bound on the Error) .
  880: The main tool for proving Theorem 4.1 is the multivariate cumulant expansion from Proposition 3.2 . To connect to the toy model considered in Section 3.3 , we note that the self-energy renormalization of $N^{-1/2}WG$ is $-SS[G]G$, up to an irrelevant contribution from indices $j\not\in\mathcal{N}(i_
  925: Before going into the proof of Theorem 4.1 , we sketch the strategy.
 1719: ### 4.6. Proof of Theorem 4.1
 1721: We now have all the ingredients to complete the proof of Theorem 4.1 starting from ( 4.25 ), where we recall that $\mathcal{M}$ was defined in ( 4.18 ).
 1773: very similar to the averaged case above and completes the proof of Theorem 4.1 .
 1787: on top of any previous bounds we used so far. Since eac
[... 1344 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T08:29:13

````
command:
cd /WORK; T=/TOOLS/read_paper.py
python3 -I $T 2511.21643 | head -30; python3 -I $T 2511.21643 --lines 120-200 | cut -c1-1800
````

### TOOL RESULT  2026-12-26T08:29:13

````
cache file: /PAPERS/2511.21643.txt (1101 lines)
# Spectral Density and Eigenvector Nonorthogonality in Complex Symmetric Random Matrices

arXiv:2511.21643 (fetched 2026-12-25)

## Abstract

Non-Hermitian random matrices with statistical spectral characteristics beyond the standard Ginibre ensembles have recently emerged in the description of dissipative quantum many-body systems as well as in non-ergodic wave transport in complex media. We investigate the class AI$^†$ of complex symmetric random matrices, for which available analytic results remain scarce. Using a recently proposed framework by one of the authors, we analyze this class for Gaussian entries and derive an explicit, closed-form expression for the joint distribution of a complex eigenvalue and its right eigenvector for arbitrary matrix size $N\ge 2$ in the entire complex plane. From this, we obtain the distribution of the eigenvector non-orthogonality overlap and the mean eigenvalue density, both for finite $N$ and in the large-$N$ limit. Notably, at the spectral edge both the eigenvalue density and eigenvector statistics exhibits a limiting behavior that differs from the Ginibre universtality class. This behavior is expected to be universal, as further supported by numerical evidence for Bernoulli random matrices.

Full text source: arxiv html

section headings:
   11: # Spectral Density and Eigenvector Nonorthogonality in Complex Symmetric Random Matrices
   29: ###### Abstract
  196: ###### Acknowledgements.
  200: ## References
  601: ## I End Matter
  603: ### Appendix: Large $N$ asymptotics
  695: ## S-I Supersymmetry method and integral representation
  697: ### S-I.1 Ensemble averages
  787: ### S-I.2 Reduction to a Pfaffian problem
  841: ### S-I.3 Computation of the determinant
  923: ## S-II Integration over $\boldsymbol{k}$ and Wick’s theorem
  943: ### S-II.1 Normal coordinates and diagrammatic rules
 1015: ### S-II.2 Substitution rules for $\boldsymbol{k}$-integration
  120: Figure 1:
  121: The radial spectral density for increasing matrix size $N$. Histograms represent numerical simulations over $10^{6}$ realizations of Gaussian random matrices for class AI † . Solid lines show the exact result ( 9 ), while the dashed line indicates the large-$N$ approximation ( 12 ) for $N=50$. The dotted line marks the limiting triangular law for $\rho(r)$ as $N\to\infty$, corresponding to the circular law for $\rho(r)/r$.
  122: 
  123: Nonorthogonality statistics .— The distribution $P_{r}(t)$ of the nonnorthogonality parameter $t$ at a point
  124: with radial coordinate $r$ is determined, up to normalization, by the conditional probability $\int d^{2}\boldsymbol{v}\mathcal{P}(z,\boldsymbol{v})\delta(t+1-\frac{1}{|\boldsymbol{v}^{T}\boldsymbol{v}|^{2}})$. Using the integration identity ( 8 ), one arrives at
  125: 
  126: $P_{r}(t)=\frac{N^{2}r}{\Gamma(N+2)\rho(r)}g\left(\frac{Nr^{2}}{2},\frac{1}{1+t}\right)P_{0}(t)\,,$
  127: 
  128: (10)
  129: 
  130: where $g(x,y)$ is as defined in Eq. ( 7 ) and $P_{0}(t)$ denotes
  131: 
  132: $P_{0}(t)=\frac{N^{2}-1}{4(1+t)^{3}}\left(\frac{t}{1+t}\right)^{\frac{N-3}{2}}.$
  133: 
  134: (11)
  135: 
  136: Function $P_{0}(t)$ has the meaning of the distribution of nonnorthogonality parameter at the spectral origin.
  137: The distribution ( 11 ) has the mean $\left\langle t\right\rangle=(N-1)/2$, while all higher moments diverge due to a power-law tail $\sim t^{-3}$. The same tail persists for any value of $r$ (see also Eq. ( 14 ) below).
  138: 
  139: All the analytical results obtained above are valid for any matrix size $N\geq 2$. We have verified their validity for different values of $N$ by performing a detailed comparison with the results of Monte-Carlo simulations, shown in
  140: Figs. 1 and 2 .
  141: 
  142: Figure 2:
  143: The distribution of the (rescaled) nonorthogonality factor at the spectral origin for increasing matrix size $N$. Histograms stand for the numerics (the same as in Fig. 1
[... 8703 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T08:29:16

````
command:
cd /WORK; T=/TOOLS/read_paper.py
python3 -I $T 1705.10661 --lines 207-262 | cut -c1-1500; python3 -I $T 1705.10661 --lines 404-534 | cut -c1-2200
````

### TOOL RESULT  2026-12-26T08:29:16

````
207: ### 2.1. Notations and conventions
  208: 
  209: An inequality with a subscript indicates that we allow for a constant in the bound depending only on the quantities in the subscript. For example, $A(N,\epsilon)\leq_{\epsilon}B(N,\epsilon)$ means that there exists a constant $C=C(\epsilon)$, independent of $N$, such that $A(N,\epsilon)\leq C(\epsilon)B(N,\epsilon)$ holds for all $N$ and $\epsilon>0$. In many statements we will implicitly assume that $N$ is sufficiently large, depending on any other parameters of the model. Moreover, we will write $f\sim g$ if $f=\mathcal{O}\left(g\right)$ and $g=\mathcal{O}\left(f\right)$, if it is clear from the context in which regime we claim this comparability and how the implicit constant may depend on parameters.
  210: 
  211: An abstract index set $J$ of size $N$ labels the rows and columns of our matrix (generally one can think of $J=[N]\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=\{1,\dots,N\}$ but there is no need for having a (partial) order or a notion of distance on $J$). The elements of $J$ will be denoted by letters $a,b,\ldots$ and $i,j,\ldots$ from the beginning of the alphabet.
  212: We will use boldfaced letters $\mathbf{x},\mathbf{y},\mathbf{u},\mathbf{v},\ldots$ from the end of the alphabet to denote $J$-vectors with entries $\mathbf{x}=(x_{a})_{a\in J}$.
  213: We will denote the set of ordered pairs of indices by $I\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=J\times J$ and will often call the elements of $I$ labels to avoid confusion with other types of indices, and will denote them by Greek letters $\alpha=(a,b)\in I$. The matrix element $w_{ab}$ will thus often be denoted by $w_{\alpha}$. Summations of the form $\sum_{a}$ and $\sum_{\alpha}$ are always understood to sum over all $a\in J$ and $\alpha\in I$.
  214: 
  215: For indices $a,b\in J$ and vectors $\mathbf{x},\mathbf{y}\in\mathbb{C}^{J}$ we shall use the notations
  216: 
  217: $A_{\mathbf{x}\mathbf{y}}\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=\braket{\mathbf{x},A\mathbf{y}},\qquad A_{\mathbf{x}a}\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=\braket{\mathbf{x},Ae_{a}},\qquad A_{a\mathbf{x}}\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=\braket{e_{a},A\mathbf{x}},$
  218: 
  219: where $e_{a}$ is the $a$-th standard basis vector. We will frequently write $\Delta^{ab}=e_{a}e_{b}^{t}$ for the matrix of all zeros except a one in the $(a,b)$ entry.
  220: The normalized trace of an $N\times N$ matrix is denoted by $\braket{A}\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=N^{-1}\Tr A$. Sometimes we will also use the notation $\braket{z}\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=1+\left\lvert z\right\rvert$ for the complex number $z$, but this should not create confusions as it will only be used for $z$. We will furthermore use the maximum norm and the normalized Hilbert-Schmidt norm
  221: 
  222: $\left\lVert A\right\rVert_{\max}\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=\max_{a,b}\left\lvert A_{ab}\right\rvert,\quad\left\lVert A\right\rVert_{\text{hs}}\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=\Big[\frac{1}{N}\sum_{a,b}\left\lvert A_{ab}\right\rvert^{2}\Big]^{1/2}$
  223: 
  224: for an $N\times N$ matrix $A$.
  225: 
  226: ### 2.2. Assumptions
  227: 
  228: We now formulate our main assumptions on $W$ and $A$.
  229: 
  230: ###### Assumption (A) (Bounded expectation) .
  231: 
  232: There exists some constant $C$ such that $\left\lVert A\right\rVert\leq C$ for all $N$.
  233: 
  234: ###### Assumption (B) (Finite moments) .
  235: 
  236: For all $q\in\mathbb{N}$ there exists a constant $\mu_{q}$ such that $\E\left\lvert w_{\alpha}\right\rvert^{q}\leq\mu_{q}$ for all $\alpha.$
  237: 
  238: Next, we formulate our conditions on the correlation decay conveniently phrased in terms of the multivariate cumulants $\kappa$ of random variables of $\set{w_{\alpha}}{\alpha\in I}$. In Appendix A
  239: we reca
[... 22995 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T08:29:17

````
command:
cd /WORK; T=/TOOLS/read_paper.py
python3 -I $T 1705.10661 --lines 832-900 | cut -c1-2500; python3 -I $T 1705.10661 --lines 265-275 | cut -c1-900;  python3 -I $T 2511.21643 --lines 60-119 | cut -c1-1200;  python3 -I $T 2511.21643 --lines 601-694 | cut -c1-1200
````

### TOOL RESULT  2026-12-26T08:29:17

````
832: ## 4. Bound on the error matrix $D$ through a multivariate cumulant expansion
  833: 
  834: In this section we prove an isotropic and averaged bound on the error matrix $D$ defined in ( 2.4 ), in the form of high-moment estimates using the multivariate cumulant expansion. To formalize the bounds, we define the high-moment norms for random variables $X$ and random matrices $A$ by
  835: 
  836: $\left\lVert X\right\rVert_{p}\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=(\E\left\lvert X\right\rvert^{p})^{1/p},\quad\left\lVert A\right\rVert_{p}\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=\sup_{\left\lVert\mathbf{x}\right\rVert,\left\lVert\mathbf{y}\right\rVert\leq 1}\left\lVert\braket{\mathbf{x},A\mathbf{y}}\right\rVert_{p}=\Big[\sup_{\left\lVert\mathbf{x}\right\rVert,\left\lVert\mathbf{y}\right\rVert\leq 1}\E\left\lvert\braket{\mathbf{x},A\mathbf{y}}\right\rvert^{p}\Big]^{1/p},$
  837: 
  838: where the supremum is taken over deterministic vectors $\mathbf{x},\mathbf{y}$.
  839: 
  840: ###### Theorem 4.1 (Bound on the Error) .
  841: 
  842: Under Assumptions (A) , (B) and (D) , there exist a constant $C_{\ast}$ such that for any $p\geq 1,\epsilon>0$, $z$ with $\Im z\geq N^{-1}$, $B\in\mathbb{C}^{N\times N}$ and $\mathbf{x},\mathbf{y}\in\mathbb{C}^{N}$ it holds that
  843: 
  844: (4.1a)
  845: 
  846: $\displaystyle\frac{\left\lVert\braket{\mathbf{x},D\mathbf{y}}\right\rVert_{p}}{\left\lVert\mathbf{x}\right\rVert\left\lVert\mathbf{y}\right\rVert}$
  847: $\displaystyle\leq_{\epsilon,p}(1+\left\lvert\kern-1.07639pt\left\lvert\kern-1.07639pt\left\lvert SS\right\rvert\kern-1.07639pt\right\rvert\kern-1.07639pt\right\rvert+\left\lvert\kern-1.07639pt\left\lvert\kern-1.07639pt\left\lvert\kappa\right\rvert\kern-1.07639pt\right\rvert\kern-1.07639pt\right\rvert_{\leq R}^{\text{iso}})N^{\epsilon}\sqrt{\frac{\left\lVert\Im G\right\rVert_{q}}{N\Im z}}\Big(1+\left\lVert G\right\rVert_{q}\Big)^{\frac{C_{\ast}}{\mu}}\bigg(1+\frac{\left\lVert G\right\rVert_{q}}{N^{\mu}}\bigg)^{\frac{C_{\ast}p}{\mu}}$
  848: 
  849: (4.1b)
  850: 
  851: $\displaystyle\frac{\left\lVert\braket{BD}\right\rVert_{p}}{\left\lVert B\right\rVert}$
  852: $\displaystyle\leq_{\epsilon,p}(1+\left\lvert\kern-1.07639pt\left\lvert\kern-1.07639pt\left\lvert SS\right\rvert\kern-1.07639pt\right\rvert\kern-1.07639pt\right\rvert+\left\lvert\kern-1.07639pt\left\lvert\kern-1.07639pt\left\lvert\kappa\right\rvert\kern-1.07639pt\right\rvert\kern-1.07639pt\right\rvert_{\leq R}^{\text{av}})N^{\epsilon}\braket{z}\frac{\left\lVert\Im G\right\rVert_{q}}{N\Im z}\Big(1+\left\lVert G\right\rVert_{q}\Big)^{\frac{C_{\ast}}{\mu}}\bigg(1+\frac{\left\lVert G\right\rVert_{q}}{N^{\mu}}\bigg)^{\frac{C_{\ast}p}{\mu}},$
  853: 
  854: where $q=C_{\ast}p^{4}/(\mu^{2}\epsilon)$, $R=4p/\mu$, and for convenience we separately defined
  855: 
  856: (4.2)
  857: 
  858: $\displaystyle\left\lvert\kern-1.07639pt\left\lvert\kern-1.07639pt\left\lvert SS\right\rvert\kern-1.07639pt\right\rvert\kern-1.07639pt\right\rvert\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=\left\lvert\kern-1.07639pt\left\lvert\kern-1.07639pt\left\lvert\kappa\right\rvert\kern-1.07639pt\right\rvert\kern-1.07639pt\right\rvert_{2}^{\text{iso}}.$
  859: 
  860: ###### Remark 4.2 .
  861: 
  862: We remark that the size of $SS$ can be effectively controlled by $\left\lvert\kern-1.07639pt\left\lvert\kern-1.07639pt\left\lvert\kappa\right\rvert\kern-1.07639pt\right\rvert\kern-1.07639pt\right\rvert_{2}^{\text{iso}}$, justifying the definition of $\left\lvert\kern-1.07639pt\left\lvert\kern-1.07639pt\left\lvert SS\right\rvert\kern-1.07639pt\right\rvert\kern-1.07639pt\right\rvert$. To see this we note that due to
  863: 
  864: (4.3)
  865: 
  866: $\displaystyle SS[V]=\frac{1}{N}\sum_{\alpha_{1},\alpha_{2}}\kappa(\alpha_{1},\alpha_{2})\Delta^{\alpha_{1}}V\Delta^{\alpha_{2}}$
  867: 
  868: an arbitrary partition of $\kappa=\kappa_{c}+\kappa_{d}$ naturally induces a partition $SS=SS_{c}+SS_{d}$. Furthermore, it is
[... 17051 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T08:32:58

````
command:
cd /WORK; T=/TOOLS/read_paper.py
cat >> notes.md <<'E'
## Full skeleton (08:50 UTC) eta1=N^-3/4, eta0=N^(-3/4-delta), R0=10
G22^T=G11, m=<G11>=<G22>=it. D0=WG+mG, G=M(1-D0), M=(i tau-Z)/(r^2+tau^2), bounded. Complex identity: z d_z h = N(1-eta t-t^2-Q).
EKS 1705.10661 Thm 4.1 (no flatness needed) => |D0_xy|<sqrt(rho/(N eta)), |Q|<rho/(N eta), rho = whp bound for t (>=eta+1/(N eta)).
L.law: t_* solves t(r^2-1+(t+eta)^2)=eta. Start (r0,eta0), d eta/ds=2t+eta, dt/ds=-t+q, d tau/ds=tau+q, dPhi/ds=Phi+q(r^2-1+tau^2+2 t tau).
 Iterate t<=K rho_b (rho_b=t_*+1/(N eta)) => K'=N^2xi K^(1/2). Then accuracy |t-t_*|<N^xi/(N eta) for r>=1-K N^-1/2, eta>=N^-3/4.
 h_eta1(z)=2N log|z|+c_X+O(N^xi) (c_X random const from |z|=R0, angular derivative = 2N Im Q).
Jensen: disc centre 5z0 radius 4 => point z3 near z0 with v>=-N^(1/2+xi) => L^p of v on window <= N^(1/2+xi).
Lower tail: int phi N E t^2(eta) <= N^(-1/2+xi)(1+E Gamma^3), eta>=N^(-1-c), c=1/20 in two steps (first eta=N^-1).
Small eta: sigma_min>N^(-3/4-delta/2): N^-delta. middle: prob N^-delta. tiny: N^(1/2) * N^(-1/2-2c).
GFT along sqrt(1-s)X+sqrt(s)G: third order N^-1/2+psi^2+N^1/2 psi^3, psi=N^(-1/4+delta). fourth: leading term C z^-i zbar^-j smooth, costs 1/N.
delta=1/16 => rate N^(-1/16+xi).
E
grep -n -i "appendix\|Assumption (C)’\|(C)’" /PAPERS/1705.10661.txt | head -20
````

### TOOL RESULT  2026-12-26T08:32:58

````
149:They are reminiscent to the Wick polynomials, their relationship is explained in Appendix B .
238:Next, we formulate our conditions on the correlation decay conveniently phrased in terms of the multivariate cumulants $\kappa$ of random variables of $\set{w_{\alpha}}{\alpha\in I}$. In Appendix A
415:In order to formulate the conditions on the cumulants concisely, we from now on assume that $W$ is real symmetric. We refer the reader to Appendix C for the necessary modifications for the complex Hermitian case. In Appendix A we will recall the equivalent analytical and combinatorial definitions of $\kappa$ for the reader’s convenience (see also [ 41 ] ). We note that $\kappa$ is invariant under any permutation of its arguments. Here we recall one central property of cumulants (which is also proved in the appendix): If $w_{\alpha_{1}},\dots,w_{\alpha_{j}}$ are independent from $w_{\alpha_{j+1}},\dots,w_{\alpha_{k}}$ for some $1\leq j\leq k-1$, then $\kappa(\alpha_{1},\dots,\alpha_{k})$ vanishes. Intuitively, the $k$-th order cumulant $\kappa(\alpha_{1},\dots,\alpha_{k})$ measures the part of the correlation of $w_{\alpha_{1}},\dots,w_{\alpha_{k}}$, which is truly of $k$-body type. For our results, cumulants of order four and higher require simple $\ell^{1}$-type bounds, while the second and third order cumulants are controlled in specific, somewhat stronger norms. Finiteness of these norms imply a decay of correlation in a certain combinatorial sense even without a distance on the index set $I$. The isotropic and the averaged bound on $D$ require slightly different norms, so we define two sets of norms distinguished by appropriate superscripts and we also define their sums without superscript.
475:If the matrix $W$ is complex Hermitian we use Assumption (C) ’, as stated in Appendix C
634:where we used ( A.4 ) in the ultimate step, an identity that is equivalent to the analytical definition of the cumulant, see Appendix A for more details. This completes the proof of ( 3.1a ). Now ( 3.1b ) follows from first separating $b=0$ to produce the $X(\Pi\bm{Y})$ term and then separating the $\pi_{b+1}$ summation in ( 3.4b ) so that $\bm{Y}_{\pi_{b+1}}$ plays the role of $\bm{Y}^{\prime}$ for $\bm{Y}^{\prime}\not=\emptyset$. The sum over the remaining moments is exactly the cumulant $\kappa(X,\bm{Y}\setminus\bm{Y}^{\prime})$, see ( 3.5 ). Finally, the term $\bm{Y}^{\prime}=\emptyset$ in ( 3.1b ) cancels the first $\kappa(X,\bm{Y})$ term, completing the proof of ( 3.1b ). The identity ( 3.1c ) follows from ( 3.1b ) where $\bm{Y}$ plays the role of $\bm{Y}\sqcup\bm{Z}$. The $\bm{Z}^{\prime}=\bm{Z}$ term is considered separately, and then the identity ( 3.1b ) is used again, this time for $X$ and $\bm{Y}$.
2309:## Appendix A Cumulants
2407:## Appendix B Precumulants and Wick polynomials
2481:## Appendix C Modifications for complex Hermitian $W$
2535:## Appendix D Proofs of auxiliary results
````

### TOOL CALL Bash  2026-12-26T08:33:00

````
command:
cd /WORK; nproc; /TOOLS/python3 -c "import numpy,scipy,sympy,mpmath,sys;print(sys.version,numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; python3 -c "import numpy,mpmath,sympy;print('sys ok')"; cat out/sources.md | head -40; cat out/log.md
````

### TOOL RESULT  2026-12-26T08:33:00

````
1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'sympy'
sys ok
# Sources opened
- https://arxiv.org/abs/2511.21643 : Gaussian AI-dagger edge profile, eq. (12) and (13). Bernoulli numerics. Universality expected, not proved.
- https://arxiv.org/abs/2606.03447 : interpolating ensemble. Universality conjecture after Corollary 5, Section 2.3.
- https://arxiv.org/abs/2512.18717 : scattering resonances. Remark that its eq. (71) matches the AI-dagger edge law.
- https://arxiv.org/abs/2609.00164 : abstract and headings only. Exact joint densities for the Gaussian case.
- https://ems.press/content/serial-article-files/54363 : Oberwolfach report. States the edge universality conjecture for class AI-dagger.
- https://arxiv.org/abs/1908.00969 : edge universality for iid entries. Propositions 1 to 4, Lemmas 1, 2 and 5, Appendix A.
- https://arxiv.org/abs/1907.13631 : Theorem 5.2, local law for the Hermitization at the spectral edge.
- https://arxiv.org/abs/2102.03335 : local elliptic law. Theorem 5.1 and Remark 2.3, inside the spectrum only.
- https://arxiv.org/abs/1705.10661 : Theorem 4.1, error bounds for correlated matrices.
- https://arxiv.org/abs/1102.1476 : Theorem 1.5, least singular value of random symmetric matrices.
- https://arxiv.org/abs/1809.03971 : abstract only. Cusp local law for Wigner-type matrices.
- https://arxiv.org/abs/2603.28457 , https://arxiv.org/abs/2602.16878 : abstracts only. Not directly relevant.
- https://arxiv.org/abs/2404.17512 : Theorem 2.9 (edge universality for A + X with iid X), Section 2.2.1 and footnote 8 (expected extension to correlated entries, no proof).
- https://arxiv.org/abs/2410.21032 : closing questions. Asks for a proof of universality for classes AI-dagger and AII-dagger.
- https://arxiv.org/abs/2609.27971 : abstract and introduction. Strong convergence for transpose-correlated matrices, no local eigenvalue statistics.
- https://arxiv.org/abs/2611.40872 : keyword reading. Thesis with numerics for class AI-dagger, universality called conjectured.
- https://arxiv.org/abs/2609.00162 , https://arxiv.org/abs/2609.22079 , https://arxiv.org/abs/2503.22542 , https://arxiv.org/abs/2410.06813 , https://arxiv.org/abs/2609.11011 , https://arxiv.org/abs/2605.25736 : abstracts and headings only. None treats the edge of complex symmetric matrices with general entries.
# Log
- 2026-12-25 19:31 UTC. Read the problem entry. No proposal thread, no earlier issues, no accepted results.
- 2026-12-25 19:32 to 19:39 UTC. Opened the sources and the technique papers. Found the conjecture in arXiv 2606.03447, Section 2.3. Web searches found no proof for general entries.
- 2026-12-25 19:34 UTC. Tested the loop identity for the Gaussian ensemble at N = 50, 100, 200. Heavy tails make small eta noisy.
- 2026-12-25 19:36 UTC. Repeated it at N = 2, 5, 12 with four seeds. Both sides agree within noise.
- 2026-12-25 19:36 to 19:38 UTC. Edge density, Bernoulli against Gaussian, N = 100 and 400. Differences mostly shrink. The bin [0, 0.5] did not shrink clearly.
- 2026-12-25 19:38 to 19:45 UTC. Longer run at N = 200 and 1600. Differences agree with decay like N^(-1/2). No sign of a counterexample.
- 2026-12-25 19:39 UTC. Derived a bound on small singular values of the shifted Gaussian matrix at the edge from the loop identity and convexity. Checked its size at N = 50 to 200.
- Dead end: a single row Schur complement does not give the needed bound at the edge scale.
- 2026-12-25 19:45 UTC. Wrote up the result of this stage. Recommendation: attempt the full proof.
- 2026-12-26 02:28 UTC. Prior-work search: web, arXiv listing, Zenodo, GitHub and public issue search. No proof for complex symmetric matrices with general entries found. Closest hint: arXiv 2404.17512, Section 2.2.1, footnote 8, an expectation for correlated entries without proof. One paper (arXiv 2610.35808) could not be opened.
````

### TOOL CALL Bash  2026-12-26T08:33:04

````
command:
cd /WORK; T=/TOOLS/read_paper.py
taskset -pc $$; env | grep -i THREADS; lscpu | grep '^CPU(s)'; uptime; /TOOLS/python3 -c "import numpy,scipy,sympy,mpmath,sys;print(sys.version,numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)" 2>&1 | tail -1
python3 -I $T 1705.10661 --lines 2481-2534 | cut -c1-2600
````

### TOOL RESULT  2026-12-26T08:33:04

````
pid 3212254's current affinity list: 0-191
OMP_NUM_THREADS=1
CPU(s):                                  192
 08:33:04 up 25 days,  9:43,  4 users,  load average: 70.73, 61.52, 38.99
ModuleNotFoundError: No module named 'sympy'
 2481: ## Appendix C Modifications for complex Hermitian $W$
 2482: 
 2483: Our main arguments were carried out for the real symmetric case. We now explain how to modify our proofs
 2484: if $W$ is complex Hermitian. A quick inspection of the proofs shows that the only modification concerns
 2485: Proposition 3.2 where we have to replace the cumulant expansion by its complex variant. We reduce the problem to the real case by considering real and imaginary parts of each variable separately. Another option would have been to consider $w$ and $\overline{w}$ independent variables, but our choice seems to require the least modifications. In order to compute $\E w_{i_{0}}f(\bm{w})$ for a random vector $\bm{w}\in\mathbb{C}^{\mathcal{I}}$, $w_{i_{0}}\in\mathbb{C}$ and a function $f\colon\mathbb{C}^{\mathcal{I}}\to\mathbb{C}$, we can define $\widetilde{f}\colon\mathbb{R}^{\mathcal{I}\sqcup\mathcal{I}}\to\mathbb{C}$ by mapping $(\bm{w}^{\Re},\bm{w}^{\Im})\mapsto f(\bm{w}^{\Re}+i\bm{w}^{\Im})$, where the new index set $\mathcal{I}\sqcup\mathcal{I}$ should be understood as two copies of $\mathcal{I}$ in the sense that $\mathcal{I}\sqcup\mathcal{I}=\set{(i,\Re),(i,\Im)}{i\in\mathcal{I}}$. If we want to expand $w_{i_{0}}f(\bm{w})$ in the variables of some fixed index set $\mathcal{N}\subset\mathcal{I}$, we separately apply Proposition 3.2 to $\E\widetilde{w}_{(i_{0},\Re)}\widetilde{f}(\widetilde{\bm{w}})$ and $\E\widetilde{w}_{(i_{0},\Im)}\widetilde{f}(\widetilde{\bm{w}})$ in $\mathcal{N}\sqcup\mathcal{N}$, where $\widetilde{\bm{w}}=(\Re\bm{w},\Im\bm{w})$ and $\widetilde{w}_{(i,\Re)}=\Re w_{i}$, $\widetilde{w}_{(i,\Im)}=\Im w_{i}$. It follows that
 2486: 
 2487: (C.1)
 2488: 
 2489: $\displaystyle\E w_{i_{0}}\widetilde{f}(\widetilde{\bm{w}})=\sum_{l>0}\sum_{\widetilde{\bm{i}}\in(\mathcal{N}\sqcup\mathcal{N})^{l}}\frac{\kappa(\widetilde{w}_{(i_{0},\Re)},\widetilde{\bm{w}_{\widetilde{i}}})+\kappa(\mathrm{i}\widetilde{w}_{(i_{0},\Im)},\widetilde{\bm{w}_{\widetilde{i}}})}{l!}\partial_{\widetilde{\bm{i}}}(\E\widetilde{f})+\widetilde{\Omega}^{1}+\widetilde{\Omega}^{2},$
 2490: 
 2491: where the error terms are those from two applications of ( 3.7a ). We note that we can make sense of $\kappa$ with complex arguments directly through Definition ( A.4 ). We now want to go back to a summation over our initial index set $\mathcal{N}$ and therefore regroup the terms in ( C.1 ) according to the first indices of $\widetilde{\bm{i}}$. To formulate the result compactly we introduce the tensors
 2492: 
 2493: $\displaystyle\widetilde{\kappa}(w_{i_{0}},\dots,w_{i_{l}})\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=\kappa\Big[\begin{pmatrix}\Re w_{i_{0}}\\
 2494: \mathrm{i}\Im w_{i_{0}}\end{pmatrix}\otimes\dots\otimes\begin{pmatrix}\Re w_{i_{l}}\\
 2495: \mathrm{i}\Im w_{i_{l}}\end{pmatrix}\Big]\in(\mathbb{R}\times\mathrm{i}\mathbb{R})^{\otimes(l+1)}\quad\text{and}\quad\widetilde{\partial}_{\bm{i}}\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=\begin{pmatrix}\partial_{\Re w_{i_{1}}}\\
 2496: \partial_{\Im w_{i_{1}}}\end{pmatrix}\otimes\dots\otimes\begin{pmatrix}\partial_{\Re w_{i_{l}}}\\
 2497: \partial_{\Im w_{i_{l}}}\end{pmatrix},$
 2498: 
 2499: where the application of $\kappa$ is understood in an entrywise sense and the derivative tensor has dimension $(\mathbb{C}^{2})^{\otimes l}$. By saying that $\kappa$ is understood in an entrywise sense, we mean, by slight abuse of notation that, for example,
 2500: 
 2501: $\kappa\left(\begin{pmatrix}v_{1}\\
 2502: v_{2}\end{pmatrix}\otimes\begin{pmatrix}w_{1}\\
 2503: w_{2}\end{pmatrix}\right)=\kappa\bigg(\sum_{i,j=1}^{2}v_{i}w_{j}\,e_{i}\otimes e_{j}\bigg)\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=\sum_{i,j=1}^{2}\kappa(v_{i},w_{j})\,e_{i}\otimes e_{j},$
 2504: 
[... 3778 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T08:33:21

````
command:
cd /WORK; mkdir -p out/src out/runs
python3 -I -c "import numpy,scipy,sympy,mpmath,sys;print(sys.version.split()[0],numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"
cat > out/src/laws.py <<'E'
# Entry laws for complex symmetric X with E|X_ab|^2 = 1/N and E X_ab^2 = 0 off the diagonal.
import numpy as np
def offdiag(law, size, rng):
    if law == "gauss":
        return (rng.standard_normal(size) + 1j*rng.standard_normal(size))/np.sqrt(2)
    if law == "bern":
        return (rng.choice([-1., 1.], size) + 1j*rng.choice([-1., 1.], size))/np.sqrt(2)
    if law == "skew":   # three cube roots of unity: E x = E x^2 = 0, E x^3 = 1 (non zero third cumulant)
        return np.exp(2j*np.pi*rng.integers(0, 3, size)/3)
    if law == "skew2":  # real and imaginary parts independent, two-point law with values 2 (prob 1/5), -1/2 (prob 4/5)
        f = lambda: np.where(rng.random(size) < 0.2, 2.0, -0.5)
        return (f() + 1j*f())/np.sqrt(2)
    raise ValueError(law)
def diag(law, n, rng):
    if law == "gauss":
        return rng.standard_normal(n) + 1j*rng.standard_normal(n)      # variance 2/N
    if law == "bern":
        return offdiag("bern", n, rng)
    if law == "skew":
        return 1.5*rng.choice([-1., 1.], n)                            # real signs, E x^2 not 0
    if law == "skew2":
        return np.zeros(n)
def sample(law, N, rng):
    A = np.triu(offdiag(law, (N, N), rng), 1)
    return (A + A.T + np.diag(diag(law, N, rng)))/np.sqrt(N)
E
cat > runs/t1.py <<'E'
import sys, numpy as np
sys.path.insert(0, sys.argv[1])
from laws import sample
from multiprocessing import Pool
def tstar(r,eta):
    lo,hi=0.,1/eta
    lo=max(lo,np.sqrt(max(0,1-r*r))-eta)
    for _ in range(200):
        m=(lo+hi)/2
        if m*(r*r-1+(m+eta)**2)>eta: hi=m
        else: lo=m
    return (lo+hi)/2
def job(a):
    law,N,r,eta,n,seed=a
    rng=np.random.default_rng(seed); z=r*np.exp(0.7j); out=[]
    for _ in range(n):
        X=sample(law,N,rng); Y=X-z*np.eye(N)
        U,s,Vh=np.linalg.svd(Y)
        t=np.mean(eta/(s*s+eta*eta))
        # G21=R Y* = V s/(s^2+eta^2) U^*
        G21=(Vh.conj().T*(s/(s*s+eta*eta)))@U.conj().T
        Q=np.sum(X*G21.T)/N-t*t
        # isotropic entry deviation
        G12=(U*(s/(s*s+eta*eta)))@Vh
        M0=-z/(r*r+(t+eta)**2)
        dev=np.max(np.abs(G12-M0*np.eye(N)))
        out.append((abs(Q)**2,Q.real,Q.imag,t,t*t,s[-1]<eta,dev))
    return out
if __name__=="__main__":
    seed=0
    print("law N r-1 eta  rms|Q|N eta/(t)  EReQ*sqrtN  t/t*  rms(t-t*)N eta  sqrtN Et^2  P(smin<eta)/(N^.75eta)^2  dev*N^.25")
    with Pool(28) as P:
        for law in ["gauss","skew","skew2"]:
            for N,n in [(100,2000),(400,400),(1000,84)]:
                for dr,e in [(0,0),(1,0),(0,.125),(0,-.125)]:
                    r=1+dr*N**-.5; eta=N**(-.75-e)
                    seed+=100
                    L=[x for y in P.map(job,[(law,N,r,eta,max(1,n//28),seed+i) for i in range(28)]) for x in y]
                    L=np.array(L); ts=tstar(r,eta); t=L[:,3]
                    print(law,N,dr,e,"%.3f %.3f %.3f %.3f %.3f %.3f %.2f"%(np.sqrt(L[:,0].mean())*N*eta/t.mean(),L[:,1].mean()*N**.5,t.mean()/ts,np.sqrt(((t-ts)**2).mean())*N*eta,L[:,4].mean()*N**.5,L[:,5].mean()/(N**.75*eta)**2,L[:,6].mean()*N**.25),flush=True)
E
OMP_NUM_THREADS=1 timeout 1500 python3 -I runs/t1.py out/src > runs/t1.log 2>&1; cat runs/t1.log
````

### TOOL RESULT  2026-12-26T08:34:24

````
3.12.9 2.3.4 1.16.3 1.14.0 1.4.1
law N r-1 eta  rms|Q|N eta/(t)  EReQ*sqrtN  t/t*  rms(t-t*)N eta  sqrtN Et^2  P(smin<eta)/(N^.75eta)^2  dev*N^.25
gauss 100 0 0 0.978 0.269 0.946 0.298 0.867 0.342 3.12
gauss 100 1 0 1.296 0.073 1.114 0.194 0.256 0.072 2.43
gauss 100 0 0.125 0.999 0.316 0.884 0.236 0.653 0.396 4.15
gauss 100 0 -0.125 1.035 0.222 0.976 0.338 1.179 0.237 2.22
gauss 400 0 0 0.971 0.280 0.953 0.287 0.930 0.349 3.90
gauss 400 1 0 1.185 0.049 1.113 0.184 0.268 0.059 3.11
gauss 400 0 0.125 0.985 0.343 0.873 0.209 0.631 0.376 5.58
gauss 400 0 -0.125 1.026 0.209 0.985 0.339 1.456 0.195 2.55
gauss 1000 0 0 0.904 0.164 1.009 0.311 1.072 0.429 4.28
gauss 1000 1 0 1.184 0.040 1.154 0.210 0.301 0.095 3.45
gauss 1000 0 0.125 0.944 0.458 0.801 0.182 0.518 0.268 6.31
gauss 1000 0 -0.125 0.931 0.135 1.002 0.374 1.680 0.165 2.69
skew 100 0 0 0.983 0.240 0.962 0.295 0.895 0.352 2.98
skew 100 1 0 1.340 0.050 1.112 0.189 0.253 0.059 2.27
skew 100 0 0.125 0.981 0.299 0.905 0.233 0.676 0.410 4.03
skew 100 0 -0.125 1.035 0.175 0.992 0.328 1.216 0.244 2.13
skew 400 0 0 0.991 0.287 0.941 0.292 0.910 0.327 3.76
skew 400 1 0 1.287 0.074 1.095 0.181 0.260 0.046 2.99
skew 400 0 0.125 0.980 0.352 0.853 0.201 0.592 0.365 5.52
skew 400 0 -0.125 1.026 0.165 0.987 0.365 1.466 0.192 2.46
skew 1000 0 0 0.868 0.275 0.976 0.301 1.002 0.381 4.24
skew 1000 1 0 1.112 0.022 1.120 0.205 0.285 0.083 3.43
skew 1000 0 0.125 0.949 0.304 0.913 0.214 0.711 0.603 6.55
skew 1000 0 -0.125 1.022 0.227 0.981 0.313 1.604 0.165 2.62
skew2 100 0 0 0.985 0.250 0.890 0.289 0.765 0.298 2.82
skew2 100 1 0 1.310 0.060 1.043 0.167 0.221 0.050 2.14
skew2 100 0 0.125 0.987 0.286 0.839 0.232 0.592 0.347 3.73
skew2 100 0 -0.125 1.002 0.181 0.951 0.333 1.119 0.230 2.00
skew2 400 0 0 0.971 0.262 0.922 0.305 0.882 0.327 3.71
skew2 400 1 0 1.216 0.040 1.098 0.193 0.266 0.071 2.97
skew2 400 0 0.125 0.972 0.428 0.760 0.188 0.460 0.251 5.19
skew2 400 0 -0.125 1.021 0.191 0.973 0.340 1.420 0.193 2.41
skew2 1000 0 0 0.936 0.312 0.907 0.283 0.861 0.262 4.10
skew2 1000 1 0 1.233 0.116 1.010 0.128 0.217 0.012 3.33
skew2 1000 0 0.125 0.938 0.279 0.863 0.197 0.617 0.469 6.52
skew2 1000 0 -0.125 0.940 0.179 0.983 0.346 1.614 0.163 2.60
````

### TOOL CALL Bash  2026-12-26T08:35:25

````
command:
cd /WORK; cat > out/src/edge_test.py <<'E'
# usage: python3 -I edge_test.py SRC_DIR LAW N MATRICES SEED OUT    (28 worker processes)
# Mean eigenvalue density at the edge, all angles pooled, in bins of x = sqrt(N)(|lambda|-1).
import sys, numpy as np
sys.path.insert(0, sys.argv[1])
from laws import sample
from multiprocessing import Pool
E = np.arange(-1.5, 1.51, .5)
def job(a):
    law, N, n, seed = a
    rng = np.random.default_rng(seed); H = []
    for _ in range(n):
        l = np.linalg.eigvals(sample(law, N, rng)); x = np.sqrt(N)*(abs(l)-1)
        w = abs(x) < 1.5
        H.append(np.r_[np.histogram(x, E)[0], np.cos(3*np.angle(l[w])).sum(), np.cos(4*np.angle(l[w])).sum()]/np.sqrt(N))
    return np.array(H)
if __name__ == "__main__":
    law, N, n, seed, out = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    k = 4*7
    with Pool(7) as P: H = np.concatenate(P.map(job, [(law, N, n//k+1, seed+i) for i in range(k)]))
    m, s = H.mean(0), H.std(0)/np.sqrt(len(H))
    open(out, "w").write(f"{law} {N} {len(H)} " + " ".join("%.4f(%.4f)" % p for p in zip(m, s)) + "\n")
E
S=1; for c in "gauss 200 14000" "skew 200 14000" "skew2 200 14000" "bern 200 14000"; do set -- $c; S=$((S+1000)); OMP_NUM_THREADS=1 timeout 280 python3 -I out/src/edge_test.py out/src $1 $2 $3 $S out/runs/edge_$1_$2.txt & done; wait
for c in "gauss 800 700" "skew 800 700" "skew2 800 700" "bern 800 700"; do set -- $c; S=$((S+1000)); OMP_NUM_THREADS=1 timeout 280 python3 -I out/src/edge_test.py out/src $1 $2 $3 $S out/runs/edge_$1_$2.txt & done; wait
cat out/runs/edge_*; date -u
````

### TOOL CALL Bash  2026-12-26T08:35:27

````
command:
cd /WORK; T=/TOOLS/read_paper.py
python3 -I $T 1705.10661 --lines 276-344 | cut -c1-1500; python3 -I $T 1705.10661 --lines 165-206 | cut -c1-900; grep -n -i "general entries\|norm\b.*bounded\|‖X‖" /PAPERS/1907.13631.txt | cut -c1-200| head
````

### TOOL RESULT  2026-12-26T08:37:25

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 280 python3 -I out/src/edge_test.py out/src $1 $2 $3 $S out/runs/edge_$1_$2.txt
[2]   Done                    OMP_NUM_THREADS=1 timeout 280 python3 -I out/src/edge_test.py out/src $1 $2 $3 $S out/runs/edge_$1_$2.txt
[3]-  Done                    OMP_NUM_THREADS=1 timeout 280 python3 -I out/src/edge_test.py out/src $1 $2 $3 $S out/runs/edge_$1_$2.txt
[4]+  Done                    OMP_NUM_THREADS=1 timeout 280 python3 -I out/src/edge_test.py out/src $1 $2 $3 $S out/runs/edge_$1_$2.txt
Command did not complete within its 120s timeout and was moved to the background (ID: b6lu4a3g7). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````

### TOOL RESULT  2026-12-26T08:37:26

````
276: ### 2.3. Local law
  277: 
  278: We now formulate our main theorem on the isotropic and averaged local laws. They
  279: compare the resolvent $G$ with the (unique) solution to
  280: the MDE in ( 2.1 ) away from the spectral edges. To specify the range of spectral parameters $z$ we define two spectral domains specified via any given parameters $\delta,\gamma>0$.
  281: Outside of the self-consistent spectrum we will work on
  282: 
  283: $\mathbb{D}_{\text{out}}^{\delta}\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=\Set{z\in\mathbb{H}}{\left\lvert z\right\rvert\leq N^{C_{0}},\dist(z,\supp\mu)\geq N^{-\delta}}$
  284: 
  285: for some arbitrary fixed $C_{0}\geq 100$. Under Assumption (E) , which guarantees the existence of a density $\rho$, we consider the spectral domains
  286: 
  287: $\mathbb{D}_{\gamma}^{\delta}\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=\Set{z\in\mathbb{H}}{\left\lvert z\right\rvert\leq N^{C_{0}},\,\Im z\geq N^{-1+\gamma},\,\rho(\Re z)+\dist(\Re z,\supp\mu)\geq N^{-\delta}}$
  288: 
  289: that will be used away from the edges of the self-consistent spectrum.
  290: 
  291: ###### Theorem 2.1 (Local law outside of the spectrum and global law) .
  292: 
  293: Under Assumptions (A) , (B) and (CD) , the following statements hold: For any $\epsilon>0$ there exists $\delta>0$ such that for all $D>0$ we have the isotropic law away from the spectrum,
  294: 
  295: (2.6a)
  296: 
  297: $\displaystyle\mathbf{P}\left(\left\lvert\braket{\mathbf{x},(G-M)\mathbf{y}}\right\rvert\leq\left\lVert\mathbf{x}\right\rVert\left\lVert\mathbf{y}\right\rVert\frac{N^{\epsilon}}{\braket{z}^{2}\sqrt{N}}\quad\text{in}\quad\mathbb{D}_{\text{out}}^{\delta}\right)\geq 1-CN^{-D}$
  298: 
  299: for all deterministic vectors $\mathbf{x},\mathbf{y}\in\mathbb{C}^{N}$ and we have the averaged law away from the spectrum,
  300: 
  301: (2.6b)
  302: 
  303: $\displaystyle\mathbf{P}\left(\left\lvert\braket{B(G-M)}\right\rvert\leq\left\lVert B\right\rVert\frac{N^{\epsilon}}{\braket{z}^{2}N}\quad\text{in}\quad\mathbb{D}_{\text{out}}^{\delta}\right)\geq 1-CN^{-D}$
  304: 
  305: for all deterministic matrices $B\in\mathbb{C}^{N\times N}$. In fact, for small $\epsilon$, $\delta$ can be chosen such that $\delta=c\epsilon$ for some absolute constant $c>0$. Here $G=G(z)$, $M=M(z)$ and $C=C(D,\epsilon)$ is some constant, depending only on its arguments and the constants in Assumptions (A) – (CD) . Moreover, instead of Assumption (CD) it is sufficient to assume the more general Assumptions (C) (or (C) ’ for complex Hermitian matrices) and (D) , as stated in Section 2.5 .
  306: 
  307: If we additionally assume flatness in the form of Assumption (E) , then we also obtain an optimal local law away from the spectral edges, especially in the bulk,
  308: 
  309: ###### Theorem 2.2 (Local law in the bulk of the spectrum) .
  310: 
  311: Under Assumptions (A) , (B) , (CD) and (E) , the following statements hold: For any $\gamma,\epsilon>0$ there exists $\delta>0$ such that for all $D>0$ we have the isotropic law in the bulk,
  312: 
  313: (2.7a)
  314: 
  315: $\displaystyle\mathbf{P}\left(\left\lvert\braket{\mathbf{x},(G-M)\mathbf{y}}\right\rvert\leq\left\lVert\mathbf{x}\right\rVert\left\lVert\mathbf{y}\right\rVert\frac{N^{\epsilon}}{\sqrt{N\Im z}}\quad\text{in}\quad\mathbb{D}_{\gamma}^{\delta}\right)\geq 1-CN^{-D}$
  316: 
  317: for all deterministic vectors $\mathbf{x},\mathbf{y}\in\mathbb{C}^{N}$ and we have the averaged law in the bulk,
  318: 
  319: (2.7b)
  320: 
  321: $\displaystyle\mathbf{P}\left(\left\lvert\braket{B(G-M)}\right\rvert\leq\left\lVert B\right\rVert\frac{N^{\epsilon}}{N\Im z}\quad\text{in}\quad\mathbb{D}_{\gamma}^{\delta}\right)\geq 1-CN^{-D}$
  322: 
  323: for all deterministic matrices $B\in\mathbb{C}^{N\times N}$. In fact, $\delta$ can be chosen such that $\delta=c\min\{\epsilon,\gamma\}$ for some absolute constant $c>0$. Here $C=C(D,\epsilon,\gamma)$ is some constant, depending only on its ar
[... 5596 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T08:41:40

````
command:
cd /WORK; cat > out/proof.md <<'E'
# Edge universality of the mean eigenvalue density for complex symmetric matrices

## 0. Setting, result, conventions

**Model.** $X=X^T$ is $N\times N$. The entries $X_{ab}$, $a\le b$, are independent and centered. For $a<b$ they have a common law with $E|X_{ab}|^2=1/N$ and $E X_{ab}^2=0$. The diagonal entries have a common law with $E|X_{aa}|^2=v/N$ and $E X_{aa}^2=u/N$, where $v$ and $|u|\le v$ are bounded. All moments are finite: $E|\sqrt N X_{ab}|^p\le\mu_p$ for all $p$, with $\mu_p$ independent of $N$. No density, no symmetry of the law and no matching of third or fourth moments is assumed. The laws may depend on $N$. Eigenvalues are $\lambda_1,\dots,\lambda_N$.

The Gaussian reference $X^G$ has density proportional to $\exp(-N\mathrm{Tr}XX^*/2)$. It belongs to the model with $v=2$, $u=0$.

For $|z_0|=1$ and $f\in C_c^2(\mathbb C)$ put $f_{z_0}(z)=f(\sqrt N(\bar z_0z-1))$.

**Theorem 1.** For every $\xi>0$ there is $C$, depending on $\xi$, $f$ and the numbers $\mu_p$, such that for all $N$ and all $|z_0|=1$
$$\Big|E\sum_i f_{z_0}(\lambda_i(X))-E\sum_i f_{z_0}(\lambda_i(X^G))\Big|\le C N^{-1/16+\xi}.$$

**Theorem 2.** Let $\Theta(s)=\frac14\mathrm{erfc}(\frac s{\sqrt2})+\frac1{2\sqrt2}\mathrm{erfc}(-\frac s2)\big[e^{-s^2/4}-\sqrt{\tfrac\pi2}\,\tfrac s2e^{s^2/4}\mathrm{erfc}(\tfrac s{\sqrt2})\big]$. For every continuous $f$ with compact support
$$\lim_{N\to\infty}E\sum_if_{z_0}(\lambda_i(X))=\frac1\pi\int_{\mathbb C}f(w)\,\Theta(2\,\mathrm{Re}\,w)\,d^2w .$$

Theorem 1 is proved here. Theorem 2 is Theorem 1 together with the exact finite $N$ density of the Gaussian ensemble, which is due to Akemann, Fyodorov and Savin (arXiv 2511.21643, eq. (9)) and is quoted.

**Conventions.** $C,c>0$ are constants that may change from line to line. They depend only on the numbers $\mu_p$ and on fixed parameters. $N$ is large. An event has *very high probability* if its complement has probability at most $C_DN^{-D}$ for every $D$. For nonnegative $A,B$ (random or not) we write $A\prec B$ if for every $\xi>0$ the inequality $A\le N^\xi B$ has very high probability, uniformly in all parameters. If $A\le N^{C}$ always (or $E A^2\le N^C$) and $A\prec B$ with deterministic $B\ge N^{-C}$, then $EA\le N^{\xi}B$ for large $N$. We use this without comment. All random quantities below with $\eta\ge N^{-2}$ have such polynomial bounds. A bound $\prec$ that holds for each point of a parameter domain of polynomial size holds simultaneously on the domain if both sides are Lipschitz with polynomial constants. This follows from a union bound over a grid of spacing $N^{-C}$.

**Notation.** $Y=X-z$, $r=|z|$, $R_0=10$. $H=\begin{pmatrix}0&Y\\Y^*&0\end{pmatrix}=W-Z$ with $W=\begin{pmatrix}0&X\\X^*&0\end{pmatrix}$, $Z=\begin{pmatrix}0&z\\\bar z&0\end{pmatrix}$. $G=G(z,w)=(H-w)^{-1}$ for $\mathrm{Im}\,w>0$, with $N\times N$ blocks $G_{ij}$. Indices of the second block are written $\hat a=a+N$. We often take $w=i\eta$, $\eta>0$. The singular values of $Y$ are $\sigma_1,\dots,\sigma_N$, and the eigenvalues of $H$ are $\pm\sigma_i$. $R=(Y^*Y+\eta^2)^{-1}$, $\tilde R=(YY^*+\eta^2)^{-1}$,
$$h_\eta(z)=\log\det(Y^*Y+\eta^2)=\sum_i\log(\sigma_i^2+\eta^2),\quad h_0(z)=2\log|\det(X-z)|,\quad t(z,\eta)=\frac\eta N\mathrm{Tr}R=\frac1N\sum_i\frac{\eta}{\sigma_i^2+\eta^2},\quad\tau=t+\eta .$$
$\eta_1=N^{-3/4}$. $\langle A\rangle=\frac1{2N}\mathrm{Tr}A$ for $2N\times2N$ matrices.

## 1. Exact identities

**Lemma 1.1.** (a) $G_{11}=w(YY^*-w^2)^{-1}$, $G_{22}=w(Y^*Y-w^2)^{-1}$, $G_{12}=Y(Y^*Y-w^2)^{-1}$, $G_{21}=(Y^*Y-w^2)^{-1}Y^*$. (b) $G_{22}^T=G_{11}$. (c) With $m=m(z,w)=\frac1N\mathrm{Tr}G_{11}=\frac1N\mathrm{Tr}G_{22}$ we have $m(z,i\eta)=it(z,\eta)$. (d) $\eta\,t$ and $\eta\,\mathrm{Im}\,G_{xx}(i\eta)$ are nondecreasing in $\eta$, and $t/\eta$ is nonincreasing.

*Proof.* (a) $(H-w)(H+w)=H^2-w^2$ is block diagonal with blocks $YY^*-w^2$ and $Y^*Y-w^2$. (b) $Y^T=Y$, so $\bar Y=Y^*$ and $(Y^*Y)^T=Y^T\bar Y=YY^*$. (c) $YY^*$ and $Y^*Y$ have the same eigenvalues. (d) By the spectral theorem these are sums of nonnegative multiples of $\eta^2/(\lambda^2+\eta^2)$, respectively $1/(\sigma^2+\eta^2)$. $\square$

Define
$$Q(z,w)=\frac1N\mathrm{Tr}XG_{21}(z,w)+m(z,w)^2 .$$

**Lemma 1.2 (basic equation).** At $w=i\eta$, with $\partial_z=\frac12(\partial_x-i\partial_y)$,
$$\partial_\eta h_\eta=2Nt,\qquad z\,\partial_zh_\eta=N\big(1-\eta t-t^2-Q(z,i\eta)\big).$$
Hence for $\ell=h_\eta/(2N)$ and $s=\log r$ at fixed angle
$$\partial_\eta\ell=t,\qquad \partial_s\ell=1-\eta t-t^2-\mathrm{Re}\,Q,\tag{1.1}$$
and the angular derivative is $\partial_\theta h_\eta=2N\,\mathrm{Im}\,Q$.

*Proof.* $\partial_\eta h_\eta=2\eta\mathrm{Tr}R$. Since $\partial_zY=-1$ and $\partial_zY^*=0$, $\partial_zh_\eta=\mathrm{Tr}R\,\partial_z(Y^*Y)=-\mathrm{Tr}RY^*=-\mathrm{Tr}G_{21}$. The $(1,1)$ block of $HG=1+wG$ is $YG_{21}=1+wG_{11}$. So $\frac1N\mathrm{Tr}XG_{21}=1+wm+\frac zN\mathrm{Tr}G_{21}$. At $w=i\eta$ this reads $Q+t^2=1-\eta t-\frac1Nz\partial_zh_\eta$. For real $h$, $r\partial_rh=2\mathrm{Re}\,z\partial_zh$ and $\partial_\theta h=-2\mathrm{Im}\,z\partial_zh$. $\square$

Equation (1.1) is a Hamilton-Jacobi equation for $\ell$ in the variables $(s,\eta)$ with a small error $Q$. Differentiating the second equation in $\eta$ and using the first one,
$$\partial_st+(2t+\eta)\,\partial_\eta t=-t+q,\qquad q(z,\eta)=-\partial_\eta\mathrm{Re}\,Q(z,i\eta).\tag{1.2}$$

**Lemma 1.3 (characteristics).** Fix the angle of $z$. Let $s\mapsto\eta(s)$ solve $\eta'=2t+\eta$, where $t=t(e^se^{i\theta},\eta(s))$. Along this curve, with $\Phi=t(r^2-1+\tau^2)-\eta$,
$$t'=-t+q,\qquad\tau'=\tau+q,\qquad\Phi'=\Phi+q\,(r^2-1+\tau^2+2t\tau).$$

*Proof.* The first equation is (1.2). Then $\tau'=-t+q+2t+\eta=\tau+q$. Write $\Phi=t(r^2+\tau^2)-\tau$. With $(r^2)'=2r^2$ we get $\Phi'=(-t+q)(r^2+\tau^2)+t(2r^2+2\tau^2+2\tau q)-\tau-q=t(r^2+\tau^2)-\tau+q(r^2+\tau^2+2t\tau-1)$. $\square$

Finally put $D_0=WG+mG$. Since $WG=(H+Z)G=1+wG+ZG$, we have $D_0=1+(w+m+Z)G$, that is
$$G=M(1-D_0),\qquad M=-(w+m+Z)^{-1}.\tag{1.3}$$
At $w=i\eta$, $w+m=i\tau$ and $M=\dfrac{i\tau-Z}{r^2+\tau^2}$, because $Z^2=r^2$. Taking $\langle\cdot\rangle$ in (1.3) at $w=i\eta$, and using $\langle Z\rangle=0$, gives $it(r^2+\tau^2)=i\tau-\langle(i\tau-Z)D_0\rangle$, so
$$\Phi=-\tau\langle D_0\rangle-i\langle ZD_0\rangle .\tag{1.4}$$

## 2. The stochastic input

Let $\tilde W$ be an independent copy of $W$, $S[A]=\tilde E\,\tilde WA\tilde W$ and $D=WG+S[G]G$.

**Lemma 2.1.** $S[G]=m+T$ with
$$T_{11}=\tfrac1NG_{11}+\tfrac{v-2}N\mathrm{diag}G_{11},\quad T_{22}=\tfrac1NG_{22}+\tfrac{v-2}N\mathrm{diag}G_{22},\quad T_{12}=\tfrac uN\mathrm{diag}G_{21},\quad T_{21}=\tfrac{\bar u}N\mathrm{diag}G_{12}.$$
In particular $D=D_0+TG$.

*Proof.* The hypotheses give $E X_{ac}\bar X_{bd}=\frac1N(\delta_{ab}\delta_{cd}+\delta_{ad}\delta_{cb})+\frac{v-2}N\delta_{a=b=c=d}$ and $E X_{ac}X_{db}=\frac uN\delta_{a=b=c=d}$. So for a matrix $A$, $E XAX^*=\frac1N(\mathrm{Tr}A+A^T)+\frac{v-2}N\mathrm{diag}A$, the same formula holds for $E X^*AX$, and $E XAX=\frac uN\mathrm{diag}A$, $E X^*AX^*=\frac{\bar u}N\mathrm{diag}A$. The blocks of $S[G]$ are $E XG_{22}X^*$, $E XG_{21}X$, $E X^*G_{12}X^*$, $E X^*G_{11}X$. Use Lemma 1.1(b). $\square$

For random variables and matrices let $\|\xi\|_p=(E|\xi|^p)^{1/p}$ and $\|A\|_p=\sup\|\langle x,Ay\rangle\|_p$, the supremum over deterministic unit vectors.

**Theorem 2.2 (Erdős, Krüger, Schröder, arXiv 1705.10661, Theorem 4.1 and Appendix C).** There are $C_*$ and $\mu>0$ such that for all $p\ge1$, $\varepsilon>0$ there is $q$ with the following property. For all $|z|\le R_0$, $\mathrm{Im}\,w\ge N^{-1}$, $|w|\le C$, all deterministic unit vectors $x,y$ and all deterministic $B$ with $\|B\|\le1$,
$$\|\langle x,Dy\rangle\|_p\le C_{\varepsilon,p}N^\varepsilon\sqrt{\frac{\|\mathrm{Im}\,G\|_q}{N\,\mathrm{Im}\,w}}\,\mathcal G,\qquad \|\langle BD\rangle\|_p\le C_{\varepsilon,p}N^\varepsilon\frac{\|\mathrm{Im}\,G\|_q}{N\,\mathrm{Im}\,w}\,\mathcal G,\qquad\mathcal G=(1+\|G\|_q)^{C_*/\mu}\Big(1+\frac{\|G\|_q}{N^\mu}\Big)^{C_*p/\mu}.$$

*Why the theorem applies.* It is stated for $H=A+\mathcal N^{-1/2}\mathcal W$ of size $\mathcal N$ with $A$ deterministic, under their Assumptions (A) (bounded $\|A\|$), (B) (finite moments), (D) (decay of higher correlations), and with the cumulant norms of (C) (in the Hermitian case (C)') as prefactors. Flatness (E) is not assumed there. Here $\mathcal N=2N$, $A=-Z$ with $\|Z\|=r\le R_0$, and $\mathcal W=\sqrt{2N}W$. Each entry of $\mathcal W$ is identically zero or depends only on one variable $X_{ab}$, $a\le b$. The labels carrying the same variable (up to conjugation) as $\alpha=(a,\hat b)$ are $(a,\hat b),(b,\hat a),(\hat b,a),(\hat a,b)$. This is the orbit of $\alpha$ under the maps $(x,y)\mapsto(x,y),(\hat y,\hat x),(y,x),(\hat x,\hat y)$, where $\hat{\hat a}=a$. For (D) take the neighbourhood of $\alpha$ to be its orbit. Variables outside the orbit are independent of those inside, so the cumulants in (D) vanish. For (C)', cumulants of order $k$ are bounded and vanish unless all $k$ labels lie in one orbit, so for each label there are at most $4^{k-1}$ choices of the others. This bounds the norms $\|\kappa\|_k^{av}$ for $k=2$ and $k\ge4$ and $\|\kappa\|_k^{iso}$ for $k\ge3$. In the two remaining norms one splits $\kappa$ into finitely many parts according to whether pairs of labels are related by a map that keeps the order of the coordinates (direct, the maps $(x,y),(\hat x,\hat y)$) or reverses it (cross). For $k=2$ the direct part has $\|\kappa_d\|_d\le C$ and the cross part has $\|\kappa_c\|_c\le C$, because for a unit vector $x$ the matrix $A(i,j)=\|\sum_ax_a\kappa(ai,j\cdot)\|$ in the cross case (respectively with $\kappa(ai,\cdot j)$ in the direct case) is supported on $j\in\{i,\hat i\}$ with entries at most $C\|x\|$. For $k=3$, among the three pairs an even number is cross, so at least one pair is direct, and the four classes $dd,dc,cd,cc$ of that paper are exactly the possible patterns. In the norm of each class the double sum outside the square runs over one first and one second coordinate of a direct pair. Given these two coordinates at most $C$ terms remain in the inner sum, so the norm is at most $N^{-1}(CN^2)^{1/2}\le C$. The same structure is their Example 2.13 (fourfold symmetry), where they state that (C) and (D) hold. $\square$

**Lemma 2.3.** $\|X\|\le3$ with very high probability.

*Proof.* Apply Corollary 2.3 of the same paper to $W$, that is with $A=0$. It needs (A), (B), (C)', (D) and states that with very high probability $\mathrm{Spec}W$ lies in the $N^{-\delta}$ neighbourhood of the support of the measure $\mu$ belonging to the solution of $1+(w+S[M])M=0$, $\mathrm{Im}M>0$. By the proof of Lemma 2.1, $\|S[A]\|\le s\|A\|$ with $s=1+C/N$. For $|w|\ge5/2$ the map $M\mapsto-(w+S[M])^{-1}$ maps the ball $\|M\|\le4/5$ into itself, since $1/(5/2-\frac45s)\le4/5$, and it is a contraction with constant at most $\frac{16}{25}s<1$. So it has a unique fixed point there. The fixed point is analytic in $w$, and it is selfadjoint for real $w$ by uniqueness. For $\mathrm{Im}w\ge5/4$ the solution of the Dyson equation satisfies $\|M\|\le1/\mathrm{Im}w\le4/5$, so both agree there. By analytic continuation they agree on $\{\mathrm{Im}w>0,|w|>5/2\}$. Hence $\mathrm{Im}M$ vanishes at real $w$ with $|w|>5/2$, and $\mathrm{supp}\mu\subset[-5/2,5/2]$. $\square$

For $\eta>0$ let $U(\eta)=\{w:|w-i\eta|\le\eta/8\}$.

**Lemma 2.4.** For $w\in U(\eta)$ and $r\ge1/2$: (a) $\mathrm{Im}\,G_{xx}(w)\le2\,\mathrm{Im}\,G_{xx}(i\eta)$. (b) $\|M(z,w)\|\le3$.

*Proof.* (a) $\mathrm{Im}(\lambda-w)^{-1}=\mathrm{Im}w/|\lambda-w|^2$, $\mathrm{Im}w\le\frac98\eta$ and $|\lambda-w|\ge|\lambda-i\eta|-\frac\eta8\ge\frac78|\lambda-i\eta|$ for real $\lambda$. Note $\frac98(\frac87)^2<2$. (b) Write $w=i\eta'e^{i\beta}$ with $\eta'>0$. Then $|\sin\beta|\le1/8$. We have $m=w\frac1N\sum_i(\sigma_i^2+\eta'^2e^{2i\beta})^{-1}$. Each summand has argument between $0$ and $-2\beta$, so $w+m$ lies in the sector $\{i\rho e^{i\gamma}:\rho>0,|\gamma|\le3|\beta|\}$ and $3|\beta|<0.38$. The eigenvalues of $Z$ are $\pm r$, and the distance from $\pm r$ to this sector is at least $r\cos(0.38)>0.9r$. As $Z$ is Hermitian, $\|M\|\le1/(0.45)<3$. $\square$

**Proposition 2.5.** Let $1/2\le r\le R_0$ and $N^{-4/5}\le\eta\le1100$.

(a) $|\langle x,G(z,w)y\rangle|\prec1$ for $w\in U(\eta)$ and deterministic unit vectors $x,y$.

(b) Let $\varrho$ be a deterministic number with $\eta+\frac1{N\eta}\le\varrho\le N$ and $t(z,\eta)\prec\varrho$. Then for deterministic unit $x,y$, and for $w\in U(\eta)$,
$$\mathrm{Im}\,G_{xx}(z,w)\prec\varrho,\qquad|\langle x,D_0y\rangle|\prec\sqrt{\frac{\varrho}{N\eta}},\qquad|Q(z,w)|\prec\frac{\varrho}{N\eta},\qquad|q(z,\eta)|\prec\frac{\varrho}{N\eta^2}.$$

(c) If $4\le r\le R_0$ then $|\langle D_0\rangle|+|\langle ZD_0\rangle|+|Q(z,i\eta)|\prec1/N$.

*Proof.* We first bound $TG$. Since $G$ is normal, $\|Gy\|^2=\|G^*y\|^2=\mathrm{Im}G_{yy}/\mathrm{Im}w$. Let $P_1,P_2$ be the block projections. By Lemma 2.1, $\langle x,TGy\rangle$ is the sum of $\frac1N\sum_i\langle P_iG^*P_ix,Gy\rangle$ and of terms with diagonal matrices with entries $O(\max|G_{jk}|/N)$. So
$$|\langle x,TGy\rangle|\le\frac{C\sup_{x'}\mathrm{Im}G_{x'x'}}{N\,\mathrm{Im}w}+\frac CN\max_{jk}|G_{jk}|\Big(\frac{\mathrm{Im}G_{yy}}{\mathrm{Im}w}\Big)^{1/2},\tag{2.1}$$
where $x'$ runs over the unit vectors in the directions $P_ix$ and $y$. For $B\in\{P_1,1,Z\}$,
$$|\langle BTG\rangle|\le\frac{C}{N^2}\|G\|_{HS}^2+\frac CN\max_{jk}|G_{jk}|^2\le\frac{C\,\mathrm{Im}\,m}{N\,\mathrm{Im}w}+\frac CN\max_{jk}|G_{jk}|^2 .\tag{2.2}$$

(a) For $\mathrm{Im}w\ge\frac78$ we have $\|G\|\le2$. Let $\gamma>0$ be small and suppose the claim holds for all $\eta'\ge\tilde\eta$. Let $\eta\in[N^{-\gamma}\tilde\eta,\tilde\eta]$, $w=E+iy\in U(\eta)$ and $w'=E+iN^\gamma y$. Then $|E|\le\eta/8$ and $y\ge\frac78\eta$, so $w'\in U(N^\gamma y)$ because $|E|\le y/7\le N^\gamma y/8$ for large $N$. We may assume $N^\gamma y\ge\tilde\eta$, otherwise replace $\tilde\eta$ by $\frac78\tilde\eta$ in the induction. The function $y\mapsto y\,\mathrm{Im}G_{xx}(E+iy)$ is nondecreasing, and $|\partial_yG_{xy'}|\le\|G^*x\|\|Gy'\|=(\mathrm{Im}G_{xx}\mathrm{Im}G_{y'y'})^{1/2}/y$. Integrating from $y$ to $N^\gamma y$ gives $|G_{xy'}(w)|\le|G_{xy'}(w')|+N^\gamma\sup_{x''\in\{x,y'\}}\mathrm{Im}G_{x''x''}(w')\prec N^\gamma$. Hence $\|G(w)\|_q\le N^{2\gamma}$ for every fixed $q$. For $\gamma$ small, depending on $C_*$ and $\mu$, Theorem 2.2 gives $|\langle x,Dy\rangle|\prec N^{C\gamma}(N\eta)^{-1/2}\le N^{C\gamma-1/10}\le N^{-1/20}$, and (2.1) gives the same bound for $TG$. So $|\langle x,D_0y\rangle|\prec N^{-1/20}$. In (1.3), $M$ is a $2\times2$ matrix tensored with the identity, with entries at most $3$. Therefore $|G_{xy}|\le3\big(2+\sum|\langle x',D_0y\rangle|\big)$, where $x'$ runs over four deterministic vectors of norm at most one (the block components of $x$ placed in either block). So $|G_{xy}(w)|\prec1$. After $O(1/\gamma)$ steps all $\eta\ge N^{-4/5}$ are reached.

(b) First let $w=i\eta$. Suppose $\Theta\ge\varrho$ is deterministic with $\mathrm{Im}G_{xx}\prec\Theta\le N$ for all deterministic unit $x$. This holds with $\Theta=1+\varrho$ by (a). By Theorem 2.2, (a) and (2.1), $|\langle x,D_0y\rangle|\prec\sqrt{\Theta/(N\eta)}+\Theta/(N\eta)$. By (1.3), $\mathrm{Im}\langle x,Gx\rangle=\frac{\tau}{r^2+\tau^2}\|x\|^2-\mathrm{Im}\langle x,MD_0x\rangle$, because $\langle x,Zx\rangle$ is real. Hence $\mathrm{Im}G_{xx}\prec\varrho+\sqrt{\Theta/(N\eta)}+\Theta/(N\eta)$. Since $N\eta\ge N^{1/5}$, iterating this a fixed number of times replaces $\Theta$ by $N^{\xi}(\varrho+\frac1{N\eta})\le2N^\xi\varrho$ for any $\xi>0$. So $\mathrm{Im}G_{xx}(i\eta)\prec\varrho$. By Lemma 2.4(a) this holds for $w\in U(\eta)$. Now Theorem 2.2 and (2.1) give the bound on $D_0$, using $\varrho/(N\eta)\le C\sqrt{\varrho/(N\eta)}$. This last inequality holds when $\varrho\le N\eta$. If $\varrho>N\eta$ then the bound on $D_0$ follows from (a) and $D_0=1+(w+m+Z)G$ when $|m|\prec 1$, which is (a) again. Next, $\frac1N\mathrm{Tr}P_1D_0=\frac1N\mathrm{Tr}XG_{21}+m^2=Q$. So $|Q|\le2|\langle P_1D\rangle|+2|\langle P_1TG\rangle|\prec\frac\varrho{N\eta}+\frac1N$ by Theorem 2.2 and (2.2), and $\frac1N\le\frac{\varrho}{N\eta}$. Finally $Q(z,\cdot)$ is analytic, so by Cauchy's formula on $\partial U(\eta)$, $|q|\le|\partial_wQ(z,i\eta)|\le\frac8\eta\max_{\partial U(\eta)}|Q|$.

(c) On the event $\|X\|\le3$ all $\sigma_i\ge1$, so $\mathrm{Im}G_{xx}(i\eta)\le\eta$. The complement has very small probability and $\mathrm{Im} G\le1/\eta$, so $\|\mathrm{Im}G\|_q\le C\eta$. Theorem 2.2 and (2.2) with $\mathrm{Im}m\le\eta$ give the claim. $\square$

The bounds of Proposition 2.5 will be used simultaneously for all $z,\eta$ in the stated domain. This is allowed by the remark in Section 0, since $Q,q,t$ are Lipschitz with polynomial constants for $\eta\ge N^{-1}$.

## 3. The deterministic profile

Fix $K\ge1$, put $r_-=1-KN^{-1/2}$ and $\mathcal D=\{(r,\eta):r_-\le r\le R_0,\ N^{-3/4}\le\eta\le1100\}$. Constants may depend on $K$. For $(r,\eta)\in\mathcal D$ let $t_*=t_*(r,\eta)>0$ be the solution of
$$t\,(r^2-1+(t+\eta)^2)=\eta,\qquad a_*=r^2-1+(t_*+\eta)^2=\eta/t_* .$$

**Lemma 3.1.** (a) $t_*$ exists, is unique, and $a_*>0$, $t_*<1/\eta$. (b) $t_*$ is nonincreasing in $r$, $t_*/\eta$ is nonincreasing in $\eta$, $\eta t_*$ is nondecreasing in $\eta$. (c) $c\eta\le t_*\le C\eta^{1/3}\le C'$, and $t_*\le\eta/(r^2-1)$ if $r>1$. (d) $(1-r^2)_+\le C\eta^{2/3}$, and if $r<1$ then $\eta\le Ct_*^3$ and $1-r^2\le Ct_*^2$. (e) $\eta\le Ct_*\big((r^2-1)_++t_*^2\big)$. (f) $\log t_*$ is Lipschitz on $\mathcal D$ with constant $CN$. (g) $\partial_{\log r}t_*=\partial_\eta(-\eta t_*-t_*^2)$.

*Proof.* (a) Where $r^2-1+(t+\eta)^2\le0$ the left side is at most $0$. Where it is positive the left side is strictly increasing in $t$ and tends to infinity. If $t\ge1/\eta$ then $(t+\eta)^2>\eta^2+2$, so the left side exceeds $\eta^{-1}(\eta^2+1)>\eta$. (b) The first statement is clear from (a). Let $y=t_*/\eta=1/a_*$. Then $a_*=r^2-1+\eta^2(1+1/a_*)^2$. The right side is increasing in $\eta$ and decreasing in $a_*$, so $a_*$ is nondecreasing in $\eta$ and $y$ is nonincreasing. With $\kappa=r^2-1>-1$ the equation gives $\eta^2=(\frac1y-\kappa)(1+y)^{-2}$, so $\eta t_*=\eta^2y=(1-\kappa y)(1+y)^{-2}$, whose $y$-derivative is $(\kappa y-\kappa-2)(1+y)^{-3}$. Since $1-\kappa y=\eta t_*(1+y)^2>0$, we have $\kappa y<1$ and $\kappa y-\kappa-2<1+1-2=0$. (d), first part: $1-r^2\le2KN^{-1/2}\le2K\eta^{2/3}$. (c) The bound for $r>1$ holds since $a_*\ge r^2-1$. For $r\ge1$, $\eta\ge t_*^3$. For $r<1$ let $\tau_*=t_*+\eta$. If $\tau_*^2\ge2(1-r^2)$ then $a_*\ge\tau_*^2/2$ and $\eta\ge t_*^3/2$. Otherwise $t_*^2\le2(1-r^2)\le4K\eta^{2/3}$. So $t_*\le C\eta^{1/3}$. Then $a_*\le R_0^2+(t_*+\eta)^2\le C$ and $t_*=\eta/a_*\ge c\eta$. (e) $\eta=t_*a_*\le t_*((r^2-1)_++(1+1/c)^2t_*^2)$. (d), second part: use (e) with $(r^2-1)_+=0$ and the first part. (f) Differentiate $F=t(r^2-1+(t+\eta)^2)-\eta=0$. $F_t=a_*+2t_*\tau_*\ge a_*=\eta/t_*$, $|F_r|=2rt_*$, $|F_\eta|=|2t_*\tau_*-1|\le C$. So $|\partial_rt_*|+|\partial_\eta t_*|\le Ct_*/\eta$. (g) With $s=\log r$, $F_s=2r^2t_*$. The claim $\partial_st_*+(\eta+2t_*)\partial_\eta t_*+t_*=0$ is equivalent to $-2r^2t_*+(\eta+2t_*)(1-2t_*\tau_*)+t_*(a_*+2t_*\tau_*)=0$. Insert $r^2=a_*+1-\tau_*^2$ and $\eta+2t_*=\tau_*+t_*$. The left side becomes $-t_*a_*-t_*+\tau_*=-\eta-t_*+\tau_*=0$. $\square$

## 4. The local law at the edge

Let $\rho(r,\eta)=t_*(r,\eta)+\frac1{N\eta}$.

**Proposition 4.1.** Uniformly for $|z|=r$, $(r,\eta)\in\mathcal D$: $\ t(z,\eta)\prec\rho(r,\eta)$. If moreover $\eta\le50$ then $|t(z,\eta)-t_*(r,\eta)|\prec\dfrac1{N\eta}$.

*Proof.* **Step 1. Paths.** Work on the event $\|X\|\le3$. Fix the angle, a start $(r_0,\eta_0)\in\mathcal D$ with $\eta_0\le50$, and $t_0=t(z,\eta_0)$ at $|z|=r_0$. Solve the characteristic equation of Lemma 1.3 from $s_0=\log r_0$ to $s_1=\log R_0$, and put $\sigma=s-s_0\in[0,\log(2R_0)]$. Since $t\le1/\eta$, $(\eta^2)'\le4+2\eta^2$, so $\eta(s)^2\le(\eta_0^2+2)(2R_0)^2$ and $\eta(s)\le1100$. As $\eta$ and $r$ increase, the path stays in $\mathcal D$. Lemma 1.3 gives
$$\Phi(s_0)=e^{-(s_1-s_0)}\Phi(s_1)-\int_{s_0}^{s_1}e^{-(s-s_0)}q\,(r^2-1+\tau^2+2t\tau)\,ds.\tag{4.1}$$
By (1.4) and Proposition 2.5(c), $|\Phi(s_1)|\prec1/N$.

*Assume* $t_0\ge\frac12t_*(r_0,\eta_0)$ and $J:=2R_0\int|q|ds\le t_0/10$. Integrating $t'=-t+q$ gives $|e^\sigma t(s)-t_0|\le J$, so $ct_0\le t(s)\le1.1t_0$. From $\eta'=2t+\eta$ we get
$$\eta_0+ct_0\sigma\le\eta(s)\le C(\eta_0+t_0\sigma).\tag{4.2}$$
Write $\kappa_0=r_0^2-1$ and $t_{*0},a_{*0},\rho_0$ for the values at the start. Since $r_0^2\ge\frac12$, $r(s)^2-1\ge\kappa_0+\sigma$, and also $r(s)^2-1\le\kappa_0+C\sigma$. By Lemma 3.1(c), $\eta_0\le Ct_{*0}\le Ct_0$. We claim
$$t_*(r(s),\eta(s))\le Ct_0,\qquad\rho(r(s),\eta(s))\le\frac{\eta(s)}{\eta_0}\rho_0 .\tag{4.3}$$
The second bound holds because $t_*(r,\eta)\le t_*(r_0,\eta)\le\frac\eta{\eta_0}t_{*0}$ by Lemma 3.1(b), and $\frac1{N\eta}\le\frac1{N\eta_0}$. For the first one, Lemma 3.1(e) and monotonicity in $t_*$ give $\eta_0\le Ct_0(\kappa_0^++t_0^2)$, so $\eta(s)\le C_1t_0(\kappa_0^++t_0^2+\sigma)$ by (4.2). If $\kappa_0\ge0$ and $\kappa_0+\sigma\ge t_0^2$, then $t_*\le\eta(s)/(\kappa_0+\sigma)\le2C_1t_0$. If $\kappa_0\ge0$ and $\kappa_0+\sigma<t_0^2$, then $\eta(s)\le2C_1t_0^3$ and $t_*\le C\eta(s)^{1/3}\le Ct_0$. If $\kappa_0<0$, then $|\kappa_0|\le C_2t_0^2$ by Lemma 3.1(d). For $\sigma\ge2C_2t_0^2$ we have $r(s)^2-1\ge\sigma/2$ and $t_*\le2\eta(s)/\sigma\le Ct_0$. For $\sigma<2C_2t_0^2$ we have $\eta(s)\le Ct_0^3$ and again $t_*\le Ct_0$.

By (4.2) and $\tau=t+\eta\le C(t_0+\eta_0+t_0\sigma)\le Ct_0$, the weight in (4.1) satisfies
$$|r^2-1+\tau^2+2t\tau|\le|\kappa_0|+C\sigma+Ct_0^2 .\tag{4.4}$$
Also $ds=d\eta/(2t+\eta)\le C\,d\eta/t_0$ and $\sigma\le C\eta(s)/t_0$.

**Step 2. Upper bound.** Suppose that $t\prec N^\kappa\rho$ on $\mathcal D$ for some $\kappa\ge0$. We show $t\prec N^{\kappa/2}\rho$ on $\mathcal D$. For $\eta\ge1$ this is clear, because $t\le1\le C\rho$. Let $\eta_0<1$ and $\xi>0$. By Proposition 2.5(b) with $\varrho=CN^\kappa\rho$ (which is at least $\eta+\frac1{N\eta}$ by Lemma 3.1(c)), with very high probability
$$|q|\le N^{\xi}N^\kappa\frac{\rho}{N\eta^2}\quad\text{on }\mathcal D.\tag{4.5}$$
Let $K'=N^{\kappa/2+2\xi}$ and suppose $t_0\ge K'\rho_0$. Then $t_0\ge2t_{*0}$. As long as $J\le t_0/10$ (with the integral up to the current point), (4.3) gives
$$J\le C\int N^{\xi+\kappa}\frac{\rho_0}{N\eta_0\,\eta}\,\frac{d\eta}{t_0}\le CN^{\xi+\kappa}\log N\,\frac{\rho_0}{N\eta_0t_0}\le CN^{\xi+\kappa}\log N\,\frac{\rho_0^2}{t_0}\le CN^{-3\xi}\log N\;t_0 .$$
So by continuity $J\le t_0/10$ holds up to $s_1$, with this better bound. The part of (4.1) with weight $|\kappa_0|+Ct_0^2$ is at most $CN^{-3\xi}\log N\,t_0(|\kappa_0|+t_0^2)$. For the part with weight $C\sigma$ use $\rho(r(s),\eta(s))\le C t_0$, which follows from (4.3) and $\frac1{N\eta}\le\rho_0\le t_0$. It is at most
$$C\int N^{\xi+\kappa}\frac{t_0}{N\eta^2}\cdot\frac{\eta}{t_0}\cdot\frac{d\eta}{t_0}\le CN^{\xi+\kappa}\log N\,\frac1{Nt_0}.$$
Here $\frac1N=\frac{1}{N\eta_0}\,t_{*0}a_{*0}\le\rho_0^2a_{*0}\le\frac{t_0^2}{K'^2}a_{*0}$ and $a_{*0}\le|\kappa_0|+Ct_0^2$. So this part and $\Phi(s_1)$ are also at most $CN^{-3\xi}\log N\,t_0(|\kappa_0|+t_0^2)$. Altogether $|\Phi(s_0)|\le CN^{-3\xi}\log N\,t_0(|\kappa_0|+t_0^2)$. On the other hand, with $\tau_0=t_0+\eta_0$ and $\tau_{*0}=t_{*0}+\eta_0$,
$$\Phi(s_0)=t_0(\kappa_0+\tau_0^2)-t_{*0}(\kappa_0+\tau_{*0}^2)=(t_0-t_{*0})a_{*0}+t_0(\tau_0^2-\tau_{*0}^2)\ge\tfrac12t_0a_{*0}+\tfrac34t_0^3,$$
since $\tau_0^2-\tau_{*0}^2\ge t_0^2-t_{*0}^2\ge\frac34t_0^2$. If $\kappa_0\ge0$ then $a_{*0}\ge\kappa_0$. If $\kappa_0<0$ then $|\kappa_0|\le Ct_0^2$. In both cases $\Phi(s_0)\ge ct_0(|\kappa_0|+t_0^2)$, a contradiction for large $N$. So $t_0<K'\rho_0$ for all starts, on one event of very high probability. This proves the claim. Since $t\le1/\eta\le N^{3/4}\le N^{3/2}\rho$, we can start with $\kappa=3/2$. After $n$ steps $t\prec N^{3\cdot2^{-n-1}}\rho$. As $n$ is arbitrary, $t\prec\rho$.

**Step 3. Accuracy.** Let $\xi>0$ be small. By Step 2, (4.5) holds with $\kappa=0$ on an event of very high probability. We work on it. *Claim:* if $\eta_0\le50$, $\frac12t_{*0}\le t_0\le2t_{*0}$ and $N\eta_0t_{*0}\ge N^{4\xi}$, then $|t_0-t_{*0}|\le N^{2\xi}/(N\eta_0)$. Here $\rho_0\le2t_{*0}\le4t_0$. As in Step 2, $J\le CN^\xi\log N\,\rho_0/(N\eta_0t_0)\le CN^\xi\log N/(N\eta_0)\le t_0/10$. The part of (4.1) with weight $|\kappa_0|+Ct_0^2$ is at most $CN^\xi\log N(|\kappa_0|+t_0^2)/(N\eta_0)$. The part with weight $C\sigma$ is at most $CN^\xi\log N/(Nt_0)$, and $\frac1{Nt_0}=\frac{t_{*0}a_{*0}}{N\eta_0t_0}\le\frac{2a_{*0}}{N\eta_0}$. Also $|\Phi(s_1)|\le N^\xi/N=N^\xi t_{*0}a_{*0}/(N\eta_0)$. As before $|\kappa_0|\le C(a_{*0}+t_0^2)$. So $|\Phi(s_0)|\le CN^\xi\log N(a_{*0}+t_0^2)/(N\eta_0)$. And
$$|\Phi(s_0)|=|t_0-t_{*0}|\,\big(a_{*0}+t_0(t_0+t_{*0}+2\eta_0)\big)\ge|t_0-t_{*0}|(a_{*0}+t_0^2).$$
This proves the claim.

Now fix $z$ and vary $\eta$. At $\eta=50$, both $t$ and $t_*$ lie in $[0.018,0.02]$, because $\sigma_i\le13$ gives $t\ge\frac{50}{2500+169}$, and $a_*\le100+(50+\frac1{50})^2$. So $\frac12t_*<t<2t_*$ there. Let $\eta_c\in[N^{-3/4},50]$ be the smallest number such that $N\eta t_*\ge N^{4\xi}$ for $\eta\in[\eta_c,50]$. By Lemma 3.1(b) $\eta t_*$ is monotone, so either $\eta_c=N^{-3/4}$ or $N\eta_ct_*(\eta_c)=N^{4\xi}$. The set of $\eta\in[\eta_c,50]$ with $\frac12t_*\le t\le2t_*$ is closed. By the claim, on this set $|t-t_*|\le N^{-2\xi}t_*$, so the set is open in $[\eta_c,50]$. Hence it is all of $[\eta_c,50]$, and $|t-t_*|\le N^{2\xi}/(N\eta)$ there. For $\eta<\eta_c$ the monotonicity of $\eta t$ and $\eta t_*$ gives $N\eta t\le2N^{4\xi}$ and $N\eta t_*\le N^{4\xi}$, so $|t-t_*|\le3N^{4\xi}/(N\eta)$. $\square$

**Corollary 4.2.** Let $||z|-1|\le KN^{-1/2}$. (a) $t(z,\eta_1)\prec N^{-1/4}$. So the number of $\sigma_i\le\eta_1$ is $\prec1$, and $\sum_i(\sigma_i^2+\eta_1^2)^{-1}\prec N^{3/2}$. (b) Let $M_0(z)=-Z/|z|^2$ and $N^{-2}\le\eta\le\eta_1$. For deterministic unit vectors $x,y$,
$$|\langle x,(G(z,i\eta)-M_0(z))y\rangle|\prec\psi(\eta):=N^{-1/4}+\frac1{N\eta}.$$

*Proof.* (a) $t_*\le C\eta_1^{1/3}=CN^{-1/4}$ and $\frac1{N\eta_1}=N^{-1/4}$. The number of $\sigma_i\le\eta_1$ is at most $2N\eta_1t(z,\eta_1)$, and the sum equals $Nt(z,\eta_1)/\eta_1$. (b) At $\eta=\eta_1$ use Proposition 2.5(b) with $\varrho=CN^{-1/4}$. It gives $|\langle x,D_0y\rangle|\prec N^{-1/4}$. Also $\|M-M_0\|\le C\tau\prec N^{-1/4}$. So (1.3) gives the claim, and $\mathrm{Im}G_{xx}(i\eta_1)\prec N^{-1/4}$. For smaller $\eta$, $\mathrm{Im}G_{xx}(iy)\le\frac{\eta_1}y\mathrm{Im}G_{xx}(i\eta_1)$ and $|\partial_yG_{xx'}(iy)|\le(\mathrm{Im}G_{xx}\mathrm{Im}G_{x'x'})^{1/2}/y$. Integration from $\eta$ to $\eta_1$ gives a change $\prec\eta_1N^{-1/4}/\eta=1/(N\eta)$. $\square$

**Corollary 4.3.** There is a random number $c_X$, independent of $z$, such that for $r_-\le|z|\le R_0$
$$|h_{\eta_1}(z)-2N\log|z|-c_X|\prec1 .$$
Let $\mathsf v(z)=h_0(z)-2N\log|z|-c_X$. With very high probability $\mathsf v\le N^\xi$ for all $r_-\le|z|\le R_0$, and $\mathsf v\ge-N^\xi$ for all $4\le|z|\le R_0$.

*Proof.* Let $c_X=h_{\eta_1}(R_0)-2N\log R_0$. By Lemma 1.2 and Proposition 2.5(c), $|\partial_\theta h_{\eta_1}|\prec1$ on $|z|=R_0$, so the claim holds there. Fix the angle and use $\ell=h/(2N)$, $L=50$, $s_0=\log|z|$, $s_1=\log R_0$. By (1.1), going from $(s_0,\eta_1)$ up to $(s_0,L)$, then to $(s_1,L)$, then down to $(s_1,\eta_1)$,
$$\ell(s_1,\eta_1)-\ell(s_0,\eta_1)=\int_{\eta_1}^Lt(s_0,\eta)d\eta+\int_{s_0}^{s_1}(1-Lt-t^2-\mathrm{Re}Q)(s,L)\,ds-\int_{\eta_1}^Lt(s_1,\eta)d\eta .$$
Replace $t$ by $t_*$. By Proposition 4.1 the error is $\prec\int_{\eta_1}^L\frac{d\eta}{N\eta}+\frac1N\prec\frac1N$, and $|Q(\cdot,iL)|\prec\frac1N$ by Proposition 2.5(b). By Lemma 3.1(g) the form $t_*d\eta+(1-\eta t_*-t_*^2)ds$ is closed. So the result is $\int_{s_0}^{s_1}(1-\eta_1t_*-t_*^2)(s,\eta_1)ds$ up to an error $\prec\frac1N$. By Lemma 3.1(c), with $\kappa=r^2-1$, $\int t_*^2ds\le C\int_{-CN^{-1/2}}^{100}\min\big(\eta_1^{2/3},\eta_1^2/\kappa_+^2\big)d\kappa\le C(N^{-1/2}\eta_1^{2/3}+\eta_1^{4/3})\le C/N$, and $\eta_1\int t_*ds\le C\eta_1\cdot\eta_1^{1/3}\le C/N$. So $\ell(s_1,\eta_1)-\ell(s_0,\eta_1)=\log(R_0/|z|)+O_\prec(1/N)$. This is the first claim. The upper bound on $\mathsf v$ follows from $h_0\le h_{\eta_1}$. For $|z|\ge4$ all $\sigma_i\ge1$ on $\|X\|\le3$, so $h_{\eta_1}-h_0\le N\eta_1^2\le1$. $\square$

## 5. An $L^p$ bound for the log-determinant near the edge

**Lemma 5.1.** Let $v(z)=2\sum_{i=1}^N\log|z-\lambda_i|+g_0(z)$ with $g_0$ harmonic near the closed disc $\overline{D(\zeta,2\varrho)}$. Suppose $v\le A$ on this disc and $v(\zeta)\ge-A$, $A>0$. Then $\varrho^{-2}\int_{D(\zeta,\varrho)}|v|^pd^2z\le C_pA^p$ for every $p\ge1$.

*Proof.* We may take $\zeta=0$. Choose $\varrho'\in(\frac32\varrho,\frac74\varrho)$ with no $\lambda_i$ on $|z|=\varrho'$. For $|\lambda|<\varrho'$ let $B_\lambda(z)=\varrho'(z-\lambda)/(\varrho'^2-\bar\lambda z)$. Then $|B_\lambda|\le1$ on $D(0,\varrho')$ with equality on the boundary, and $v=2\sum_{|\lambda_i|<\varrho'}\log|B_{\lambda_i}|+g$ with $g$ harmonic on $D(0,\varrho')$. On the boundary $g=v\le A$, so $g\le A$. And $g(0)\ge v(0)\ge-A$. By Harnack's inequality for $A-g\ge0$ on $D(0,\varrho)$, $A-g\le5\cdot2A$. (The Harnack constant is $\frac{\varrho'+\varrho}{\varrho'-\varrho}\le5$.) So $|g|\le11A$ there. The number $n$ of $\lambda_i$ in $D(0,\varrho)$ is not enough, we need all in $D(0,\varrho')$: apply Jensen's formula on $|z|=\varrho''$ with $\varrho''\in(\frac{15}8\varrho,2\varrho)$. It gives $2n'\log(\varrho''/\varrho')\le A-v(0)\le2A$ for the number $n'$ of $\lambda_i$ in $D(0,\varrho')$. So $n'\le CA$. For $|z|<\varrho$, $|\varrho'^2-\bar\lambda z|\le2\varrho'^2$, so $0\le-\log|B_\lambda(z)|\le\log\frac{2\varrho'}{|z-\lambda|}$, whose $L^p(D(0,\varrho))$ norm is at most $C_p\varrho^{2/p}$. Minkowski's inequality gives the claim. $\square$

Fix $f$ and choose $k_f$ such that $f$ is supported in $|w|\le k_f$. Let $0\le\phi_0\le1$ be smooth, $\phi_0=1$ on $|w|\le k_f$, $\phi_0=0$ for $|w|\ge2k_f$, and $\phi(z)=\phi_0(\sqrt N(\bar z_0z-1))$. Then
$$|\Delta f_{z_0}|\le CN\phi,\qquad\int N\phi\,d^2z\le C .\tag{5.1}$$

**Lemma 5.2.** For every $p\ge1$ and $\xi>0$, with very high probability $\int N\phi\,|\mathsf v|^p\,d^2z\le N^{p/2+\xi}$, provided $K$ is large enough, depending on $k_f$.

*Proof.* Let $d=N^{-1/2}$ and $z_1=5z_0$. The disc $D(z_1,4)$ lies in $1\le|z|\le9$. There $\mathsf v$ is subharmonic, since $\log|z|$ is harmonic away from $0$. By Corollary 4.3, $\mathsf v\le N^\xi$ on it and $\mathsf v(z_1)\ge-N^\xi$. The mean of $\mathsf v$ over a circle $|z-z_1|=\varrho\le4$ is at least $\mathsf v(z_1)$, so the mean of the negative part $\mathsf v^-$ over it is at most $2N^\xi$. Integrating over $4-3d\le\varrho\le4-d$ gives $\int\mathsf v^-d^2z\le CdN^\xi$ over this annulus. The annulus contains $D(z_0(1+2d),d)$. So this small disc contains a point $z_3$ with $\mathsf v(z_3)\ge-CN^\xi/d=-CN^{1/2+\xi}$. Let $\varrho=(2k_f+4)d$. Then $D(z_3,\varrho)$ contains the support of $\phi$, and $D(z_3,2\varrho)$ lies in $|z|\ge r_-$ if $K\ge4k_f+8$. Apply Lemma 5.1 on $D(z_3,2\varrho)$ with $A=CN^{1/2+\xi}$. $\square$

## 6. Small singular values, for discrete laws included

For $\eta>0$ let $\Pi(\eta)=\int N\phi(z)\,P(\sigma_{\min}(X-z)\le\eta)\,d^2z$. Let $\Gamma_\eta(z)=1+\max_{j,k\le2N}|G_{jk}(z,i\eta)|$ and $c_1=1/20$.

**Lemma 6.1.** For $N^{-1-c_1}\le\eta\le\eta_1$ and $z$ in the support of $\phi$,
$$-\mathrm{Re}\,EQ(z,i\eta)\le CN^{-1/2+\xi}E\,\Gamma_\eta^3+CN^{-1},\qquad|EQ(z,i\eta_1)|\le N^{-1/2+\xi}.$$

*Proof.* We have $Q=\frac1N\sum_{a,b}X_{ab}(G_{21})_{ba}+m^2$. For fixed $(a,b)$ regard $F=(G_{21})_{ba}$ as a function $F(x)$ of the complex variable $x=X_{ab}=X_{ba}$, the others fixed. Taylor's formula at $0$, $Ex=0$ and independence give
$$E\,xF(x)=E|x|^2\,E\bar\partial F(0)+Ex^2\,E\partial F(0)+O\big(E|x|^3\sup|F''|\big),$$
the supremum over the segment from $0$ to $x$. Replacing $\bar\partial F(0),\partial F(0)$ by $\bar\partial F(x),\partial F(x)$ costs $O(N^{-1}E|x|\sup|F''|)$. The second derivatives of $F$ are sums of at most $C$ products of three entries of $G$, since $\partial G=-G(\partial H)G$ and $\partial H$ has at most two nonzero entries. By Corollary 4.2(b), $\Gamma_\eta\prec N^{c_1}$. If $|x|\le N^{-1/2+\xi}$, $\Gamma_\eta\le N^{1/8}$ and $G'$ is the resolvent with $x$ replaced by a point of the segment, then $G'=G-G(H'-H)G'$ gives $\max|G'_{jk}|\le2\max|G_{jk}|$. The complementary event has very small probability, and there we use $|G|\le\eta^{-1}\le N^2$. So the total error in $EQ$ is at most $\frac1N\cdot N^2\cdot CN^{-3/2+\xi}E\Gamma_\eta^3$ plus a negligible term. The first order terms are $\frac1N\sum_{ab}E\tilde E\,\tilde X_{ab}(\partial_{\tilde W}G_{21})_{ba}=-\frac1NE\,\mathrm{Tr}(S[G]G)_{11}$, where $\partial_{\tilde W}G=-G\tilde WG$. By Lemma 2.1 this is $-Em^2-\frac1NE\mathrm{Tr}(TG)_{11}$. The term $-Em^2$ cancels. And
$$-\frac1N\mathrm{Tr}(TG)_{11}=-\frac1{N^2}\mathrm{Tr}G_{11}^2+O\Big(\frac{\Gamma_\eta^2}N\Big)=\frac{\eta^2}{N^2}\mathrm{Tr}\tilde R^2+O\Big(\frac{\Gamma_\eta^2}N\Big).$$
The first term on the right is nonnegative, and it is at most $\frac{t}{N\eta}$. This gives the first claim. At $\eta=\eta_1$, $\Gamma\prec1$ and $\frac t{N\eta_1}\prec N^{-1/2}$, which gives the second one. $\square$

**Proposition 6.2.** For every $\xi>0$: $\Pi(\eta)\le N^{\xi}(N^{3/4}\eta)^2$ for $N^{-1}\le\eta\le\eta_1$, and $\Pi(N^{-1-c_1})\le N^{-1/2-2c_1+\xi}$.

*Proof.* On $\{\sigma_{\min}\le\eta\}$ we have $t(z,\eta)\ge\frac1{2N\eta}$. So $\Pi(\eta)\le4N^2\eta^2A(\eta)$ with $A(\eta)=\int N\phi\,E\,t(z,\eta)^2d^2z$. Take the expectation of (1.1) at $\eta$ and at $\eta_1$, subtract, multiply by $N\phi$ and integrate. Here $\partial_s=x\cdot\nabla$ with $x\in\mathbb R^2$ the position vector, so we may integrate by parts:
$$A(\eta)-A(\eta_1)=\int N\phi\,\big[\eta_1Et(\eta_1)-\eta Et(\eta)+\mathrm{Re}EQ(\eta_1)-\mathrm{Re}EQ(\eta)\big]d^2z+\int N\,E(\ell_\eta-\ell_{\eta_1})\,\nabla\!\cdot(x\phi)\,d^2z.$$
We have $|\nabla\cdot(x\phi)|\le CN^{1/2}$ on a set of area $C/N$. By Lemma 1.1(d), $t(z,y)\le\frac{\eta_1}yt(z,\eta_1)$ for $y\le\eta_1$, so
$$0\le\ell_{\eta_1}-\ell_\eta=\int_\eta^{\eta_1}t(z,y)dy\le\eta_1t(z,\eta_1)\log\frac{\eta_1}\eta\prec N^{-1}.$$
So the last integral is at most $N^{-1/2+\xi}$. By Corollary 4.2(a), $A(\eta_1)\le N^{-1/2+\xi}$ and $\eta_1Et(\eta_1)\le N^{-1+\xi}$. With Lemma 6.1 we get
$$A(\eta)\le N^{-1/2+\xi}\Big(1+\int N\phi\,E\Gamma_\eta^3d^2z\Big).\tag{6.1}$$
For $\eta\ge N^{-1}$ Corollary 4.2(b) gives $\Gamma_\eta\prec1$. So $A(\eta)\le N^{-1/2+\xi}$, which is the first claim. In particular $\Pi(N^{-1})\le N^{-1/2+\xi}$.

Let $\eta_b=N^{-1-c_1}$ and $\eta_a=N^{-1}$. If $\sigma_{\min}>\eta_a$, then for every eigenvalue $\lambda=\pm\sigma_i$ of $H$, $|\lambda-i\eta_b|\ge|\lambda|\ge\frac1{\sqrt2}|\lambda-i\eta_a|$, so
$$\Big|\frac1{\lambda-i\eta_b}-\frac1{\lambda-i\eta_a}\Big|\le\frac{\sqrt2\,\eta_a}{|\lambda-i\eta_a|^2},\qquad|G_{jk}(i\eta_b)-G_{jk}(i\eta_a)|\le\sqrt2\,(\mathrm{Im}G_{jj}\,\mathrm{Im}G_{kk})^{1/2}(i\eta_a),$$
and $\Gamma_{\eta_b}\le3\Gamma_{\eta_a}\prec1$. If $\sigma_{\min}\le\eta_a$ we only use $\Gamma_{\eta_b}\prec N^{c_1}$. So $\int N\phi E\Gamma_{\eta_b}^3\le N^\xi(1+N^{3c_1}\Pi(\eta_a))\le N^\xi(1+N^{3c_1-1/2+\xi})\le2N^\xi$. By (6.1) $A(\eta_b)\le N^{-1/2+2\xi}$, and $\Pi(\eta_b)\le4N^2\eta_b^2A(\eta_b)\le N^{-1/2-2c_1+3\xi}$. $\square$

## 7. Regularization of the log-determinant

Let $\delta=1/16$ and $\eta_0=N^{-3/4-\delta}$.

**Proposition 7.1.** $\displaystyle\int|\Delta f_{z_0}|\,E\,(h_{\eta_0}-h_0)\,d^2z\le N^{-\delta+\xi}$ for every $\xi>0$.

*Proof.* By (5.1) it suffices to bound $\int N\phi\,Eg\,d^2z$ with $g=h_{\eta_0}-h_0=\sum_i\log(1+\eta_0^2/\sigma_i^2)\ge0$. Let $\eta_2=N^{-3/4-\delta/2}$, $\eta_b=N^{-1-c_1}$.

*Case 1, $\sigma_{\min}>\eta_2$.* Then $\sigma_i^{-2}\le2N^\delta(\sigma_i^2+\eta_1^2)^{-1}$ for all $i$. So $g\le2N^\delta\eta_0^2\sum_i(\sigma_i^2+\eta_1^2)^{-1}\prec N^\delta N^{-3/2-2\delta}N^{3/2}=N^{-\delta}$ by Corollary 4.2(a).

*Case 2, $\eta_b<\sigma_{\min}\le\eta_2$.* The singular values above $\eta_1$ contribute $\prec\eta_0^2N^{3/2}\le1$. There are $\prec1$ others, each contributing at most $C\log N$. So $g\prec1$. The measure of this case is at most $\Pi(\eta_2)\le N^{-\delta+\xi}$.

*Case 3, $\sigma_{\min}\le\eta_b$.* By Corollary 4.3, with very high probability $g\le(h_{\eta_1}-2N\log|z|-c_X)-\mathsf v\le N^\xi+|\mathsf v|$ for all $z$ in the support of $\phi$. By Hölder's inequality on the product of the probability space and the plane with measure $N\phi\,d^2z$, Lemma 5.2 and Proposition 6.2, the contribution of this event is at most
$$N^\xi\Pi(\eta_b)+N^{1/2+\xi}\,\Pi(\eta_b)^{1-1/p}\le2N^{1/2+\xi}N^{-(1/2+2c_1-\xi)(1-1/p)} .$$
For $p$ large and $\xi$ small this is at most $N^{-2c_1+\xi'}=N^{-1/10+\xi'}$ with $\xi'$ arbitrarily small.

*Exceptional events.* Let $\mathcal E$ be an event with $P(\mathcal E)\le N^{-D}$ that may depend on nothing but $X$. Then $\int N\phi\,E1_{\mathcal E}(|h_{\eta_0}|+|h_0|)d^2z\le CP(\mathcal E)^{1/2}\big(\int N\phi\,E(|h_{\eta_0}|^2+|h_0|^2)d^2z\big)^{1/2}$. The last integral is at most $N^{C}$, since $\int N\phi\log^2|z-\lambda|\,d^2z\le C\log^2N\,(1+\log^2(1+|\lambda|))$ for all $\lambda$, and $E\log^2(1+\|X\|)$ is bounded by a power of $N$. The high probability statements used above hold simultaneously in $z$, so their exceptional events depend on $X$ only. $\square$

## 8. Comparison of the regularized log-determinants

Take $X$ and $X^G$ independent and $X_s=\sqrt{1-s}\,X+\sqrt s\,X^G$, $0\le s\le1$. Every $X_s$ belongs to the model of Section 0 with moment bounds independent of $s$. So all results above hold for $X_s$ uniformly in $s$.

**Proposition 8.1.** $\displaystyle\Big|\int\Delta f_{z_0}(z)\,E\big[h_{\eta_0}(z;X)-h_{\eta_0}(z;X^G)\big]d^2z\Big|\le N^{-1/4+3\delta+\xi}$ for every $\xi>0$.

*Proof.* Let $F(X)=h_{\eta_0}(z;X)=\log|\det(H-i\eta_0)|$ with $z$ in the support of $\phi$. Set $\psi=N^{-1/4+\delta}$. By Corollary 4.2(b), with $\frac1{N\eta_0}=N^{-1/4+\delta}$, for $X_s$ and deterministic unit vectors $x,y$
$$|\langle x,(G-M_0)y\rangle|\prec\psi,\qquad\Gamma:=\Gamma_{\eta_0}\prec1.\tag{8.1}$$

*Derivatives.* For $a<b$ let $\Delta_{ab}=\partial_{X_{ab}}H=e_ae_{\hat b}^T+e_be_{\hat a}^T$, $\Delta_{ab}^*=\bar\partial_{X_{ab}}H$, and $\Delta_{aa}=e_ae_{\hat a}^T$. For $k\ge1$ a derivative of order $k$ of $F$ in $X_{ab},\bar X_{ab}$ is $(-1)^{k-1}$ times a sum of terms $\mathrm{Tr}\,G\Delta^{(1)}G\Delta^{(2)}\cdots G\Delta^{(k)}$ with $\Delta^{(i)}\in\{\Delta_{ab},\Delta_{ab}^*\}$. Each term is a sum of at most $2^k$ products of $k$ entries of $G$, and it is bounded by $C_k\Gamma^k$.

*Expansion in one entry.* Let $x_s=\sqrt{1-s}\,x+\sqrt s\,x^G$ be the entry $(a,b)$ of $X_s$ and $\mu_{jk}(s)=E x_s^j\bar x_s^k$. By the chain rule $\frac d{ds}EF(X_s)$ is the sum over $a\le b$ of the derivatives in which only the $s$ in the entry $(a,b)$ is differentiated, that is of $E[\dot x_s\partial F+\dot{\bar x}_s\bar\partial F]$ with $\dot x_s=-\frac{x}{2\sqrt{1-s}}+\frac{x^G}{2\sqrt s}$. Expand $\partial F,\bar\partial F$ in $x_s$ at $0$ to order three. This gives
$$\sum_{2\le j+k\le4}\frac{\mu_{jk}'(s)}{j!\,k!}\,E\,\partial^j\bar\partial^kF\big|_{x_s=0}+O\big(E|\dot x_s||x_s|^4\sup|\nabla^5F|\big).$$
Since $x$ and $x^G$ are independent and centered, $\mu_{jk}(s)$ is a combination of $(1-s)^{i/2}s^{l/2}$ with $i+l=j+k$ and $i,l\ne1$. So $|\mu'_{jk}|\le CN^{-(j+k)/2}$. Next, $E\partial^j\bar\partial^kF|_{x_s=0}=E\partial^j\bar\partial^kF(X_s)+O(N^{-1}\cdots)$ for $j+k=3$ by a second order Taylor expansion, where the first order term vanishes because $Ex_s=0$ and $x_s$ is independent of the other entries. Here the dots stand for $\sup|\nabla^5F|$ with $N^\xi$ to spare. For $j+k=4$ the replacement costs $O(N^{-1/2}\sup|\nabla^5F|)$. As in Lemma 6.1 the suprema over the segment are $\prec1$ by (8.1), and exceptional events are negligible since all derivatives are bounded by powers of $\eta_0^{-1}$. So for $a<b$, where $\mu_{jk}'=0$ for $j+k=2$,
$$\text{contribution of }(a,b)=\sum_{3\le j+k\le4}\frac{\mu'_{jk}(s)}{j!k!}E\,\partial^j\bar\partial^kF(X_s)+O\big(N^{-5/2+\xi}(s^{-1/2}+(1-s)^{-1/2})\big).$$
The errors sum to $N^{-1/2+\xi}$ times an integrable function of $s$. The numbers $\mu'_{jk}$ do not depend on $(a,b)$, because the entries above the diagonal have a common law.

*Third order.* Let $j+k=3$. By symmetry in $a,b$ we may sum over $a\ne b$ with a factor $\frac12$. Each term is a product of three entries of $G$. The row and column indices of these entries are the ends of three matrices $\Delta^{(i)}$, and each $\Delta^{(i)}$ has one end in $\{a,\hat a\}$ and one in $\{b,\hat b\}$. So three of the six indices are of $a$-type and three of $b$-type. Call an entry *mixed* if it has one index of each type. The number of mixed entries is odd, so it is $1$ or $3$. For mixed entries $(M_0)_{jk}=0$ since $a\neq b$, so they are $\prec\psi$. Three mixed entries contribute to the sum over $a\ne b$ at most $N^{2+\xi}\psi^3$. With one mixed entry the term is $G_{xy}\,G_{x'x''}\,G_{y'y''}$ (or with $G_{yx}$, treated in the same way), where $x,x',x''\in\{a,\hat a\}$ and $y,y',y''\in\{b,\hat b\}$, and the choice of hats does not depend on $a,b$. Write $G_{x'x''}=\alpha+\Lambda_a$, $G_{y'y''}=\beta+\Lambda'_b$, where $\alpha,\beta$ are the corresponding entries of $M_0$. They do not depend on $a,b$, and $\Lambda_a,\Lambda_b'\prec\psi$. Let $e$ be the unit vector $N^{-1/2}\sum_be_y$ and $e'=N^{-1/2}\sum_ae_x$. Then $\sum_{b\ne a}G_{xy}=\sqrt N\,G_{xe}-O(\Gamma)$, and $|G_{xe}|\prec N^{-1/2}+\psi$ because $|(M_0)_{xe}|\le CN^{-1/2}$. So
$$\Big|\sum_{a\ne b}\alpha\beta G_{xy}\Big|\le CN|G_{e'e}|+CN\Gamma\prec N,\qquad\Big|\sum_{a\neq b}\beta\Lambda_aG_{xy}\Big|\prec N\psi(\sqrt N\psi+1)\le2N^{3/2}\psi^2,$$
the same for $\alpha\Lambda_b'$, and $|\sum_{a\ne b}\Lambda_a\Lambda'_bG_{xy}|\prec N^2\psi^3$. Since $|\mu'_{jk}|\le CN^{-3/2}$, the third order terms contribute
$$\prec N^{-1/2}+\psi^2+N^{1/2}\psi^3\le3N^{-1/4+3\delta}.$$

*Fourth order.* Let $j+k=4$. Now four indices are of $a$-type and four of $b$-type, so the number of mixed entries is even. Terms with at least two mixed entries contribute $\prec N^{-2}N^2\psi^2=\psi^2$. In terms without mixed entries replace each entry of $G$ by the entry of $M_0$. This costs $\prec\psi$. The entries of $M_0$ that occur are $(M_0)_{aa}=(M_0)_{\hat a\hat a}=0$, $(M_0)_{a\hat a}=-1/\bar z$, $(M_0)_{\hat aa}=-1/z$. So the leading part is $\sum_{i+j=4}C_{ij}(s,N)z^{-i}\bar z^{-j}$ with bounded $C_{ij}$, up to an error $\prec\psi+\psi^2$.

*Diagonal entries.* For $a=b$ the terms with $j+k\ge3$ and the remainders contribute $\prec N\cdot N^{-3/2}$. For $j+k=2$ we have $|\mu'_{jk}|\le C/N$, and the replacement of $x_s=0$ by $X_s$ costs $N\cdot N^{-1}\cdot N^{-1/2+\xi}$. The second derivatives are sums of products of two entries of $G$ with both indices in $\{a,\hat a\}$. Replace them by the entries of $M_0$ with an error $\prec\psi$. The leading part is $\sum_{i+j=2}C'_{ij}(s,N)z^{-i}\bar z^{-j}$.

*Conclusion.* We have shown $\frac d{ds}EF(X_s)=g_s(z)+O\big(N^{-1/4+3\delta+\xi}(s^{-1/2}+(1-s)^{-1/2})\big)$ uniformly on the support of $\phi$, where $g_s$ is a smooth function on $\frac12<|z|<2$ with derivatives bounded uniformly in $s$ and $N$. (Note $\psi=N^{-1/4+\delta}\le N^{-1/4+3\delta}$.) Integrate against $\Delta f_{z_0}$ and over $s$. The error contributes $CN^{-1/4+3\delta+\xi}$ by (5.1). The leading part contributes $\int f_{z_0}\Delta g_s\,d^2z=O(N^{-1})$, since $f_{z_0}$ is bounded with support of area $C/N$. $\square$

## 9. Proof of the theorems

*Proof of Theorem 1.* Since $\frac1{2\pi}\Delta\log|z-\lambda|=\delta_\lambda$ in the sense of distributions and $h_0(z)=2\sum_i\log|z-\lambda_i|$,
$$E\sum_if_{z_0}(\lambda_i)=\frac1{4\pi}\int\Delta f_{z_0}(z)\,Eh_0(z)\,d^2z .$$
The exchange of expectation and integral is justified by the last estimate in the proof of Proposition 7.1. Replace $h_0$ by $h_{\eta_0}$ for $X$ and for $X^G$ with Proposition 7.1, which holds for both. The error is $N^{-\delta+\xi}$. Compare $h_{\eta_0}$ for $X$ and $X^G$ with Proposition 8.1. The error is $N^{-1/4+3\delta+\xi}$. For $\delta=\frac1{16}$ both are $N^{-1/16+\xi}$. All bounds are uniform in $|z_0|=1$. For bounded $N$ the claim is trivial. $\square$

*Proof of Theorem 2.* Akemann, Fyodorov and Savin work with $\sqrt2X^G$, whose limiting spectrum has radius $\sqrt2$. For its radial density $\rho(r)$, normalized to total mass one, they prove with $x=\frac N2r^2$, $k(x)=x^{N/2}e^{-x/2}$
$$\rho(r)=\frac{2\sqrt N}{\Gamma(N+2)}\Big\{\sqrt{\tfrac x2}\Big[k^2+\Big(N-\frac x2\Big)\Gamma(N,x)\Big]+2^{N/2}\gamma\Big(\tfrac{N+3}2,\tfrac x2\Big)\Big[k+\frac{(N-1-x)\Gamma(N,x)}{2k}\Big]\Big\}.$$
Let $x=N+\sqrt N\varsigma$ with $\varsigma$ in a compact set. All limits below are uniform there. By Stirling's formula and the central limit theorem for Gamma variables (whose limit distribution function is continuous, so convergence is uniform), $\Gamma(N,x)/\Gamma(N)\to\frac12\mathrm{erfc}(\varsigma/\sqrt2)$, $\gamma(\frac{N+3}2,\frac x2)/\Gamma(\frac{N+3}2)\to\frac12\mathrm{erfc}(-\varsigma/2)$, $k(x)=N^{N/2}e^{-N/2}e^{-\varsigma^2/4}(1+o(1))$ and $\Gamma(N)=N^Ne^{-N}\sqrt{2\pi/N}(1+o(1))$. As $r\to\sqrt2$ and $\sqrt{x/2}=\sqrt Nr/2$, the first part of $\rho(r)/r$ is $\frac{N}{\Gamma(N+2)}[k^2+(N-\frac x2)\Gamma(N,x)]\to\frac14\mathrm{erfc}(\varsigma/\sqrt2)$, because $Nk^2/\Gamma(N+2)=O(N^{-1/2})$. In the second part
$$\frac{2\sqrt N}{\sqrt2\,\Gamma(N+2)}2^{N/2}\Gamma\Big(\frac{N+3}2\Big)N^{N/2}e^{-N/2}\to\frac1{\sqrt2},\qquad\frac{(N-1-x)\Gamma(N,x)}{2k\,N^{N/2}e^{-N/2}}\to-\sqrt{\frac\pi2}\,\frac\varsigma2\,e^{\varsigma^2/4}\mathrm{erfc}\Big(\frac\varsigma{\sqrt2}\Big).$$
So $\rho(r)/r\to\Theta(\varsigma)$. This is their eq. (12) and (13).

The mean density of $\sqrt2X^G$ per unit area is $N\rho(r)/(2\pi r)$. For $X^G$ at $z$ it is $\frac N\pi\,\rho(r)/r$ with $r=\sqrt2|z|$. At $z=z_0(1+N^{-1/2}w)$ we have $\varsigma=\sqrt N(|z|^2-1)=2\mathrm{Re}w+O(N^{-1/2})$ for $w$ in a compact set. After the change of variables the density in $w$ is $\frac1\pi\rho(r)/r\to\frac1\pi\Theta(2\mathrm{Re}w)$, uniformly on compact sets. This is Theorem 2 for $X^G$. With Theorem 1 it follows for $X$ and $f\in C_c^2$. For continuous $f$ with compact support, approximate $f$ uniformly by $C_c^2$ functions supported in a fixed ball, and dominate the indicator of that ball by a nonnegative $C_c^2$ function, whose expectation stays bounded. $\square$

## 10. Remarks

1. **What is used from the literature.** The bound on the error matrix (arXiv 1705.10661, Theorem 4.1, and Corollary 2.3 for the norm of $X$) and, only for Theorem 2, the exact Gaussian density (arXiv 2511.21643, eq. (9)). No least singular value theorem for discrete matrices is used. No comparison with the Gaussian ensemble is used for the small singular values.
2. **Closest earlier result.** Cipolloni, Erdős and Schröder, arXiv 1908.00969, Theorem 1, prove edge universality for matrices with independent identically distributed entries and no symmetry, for all correlation functions. The general strategy (Girko's formula, local law, Green function comparison) is theirs. The limit there is the Ginibre one. For correlated entries an extension is announced as an expectation in arXiv 2404.17512, Section 2.2.1, footnote 8, without proof. What is new here is the result for $X=X^T$, and three steps of the proof: the local law from the characteristics of (1.1) in the variable $\log|z|$ (Section 4), the bound on small singular values by integrating (1.1) over a window in $z$ (Section 6), and the removal of extremely small singular values by a subharmonicity argument (Section 5).
3. **Not covered.** Only the mean density is treated. Higher correlation functions, and laws without all moments, are not. The rate $N^{-1/16+\xi}$ is not claimed to be sharp.
E
grep -c . out/proof.md; grep -n ";" out/proof.md | head; cat out/runs/edge_*; date -u
````

### TOOL RESULT  2026-12-26T08:41:40

````
172
136:$$J\le C\int N^{\xi+\kappa}\frac{\rho_0}{N\eta_0\,\eta}\,\frac{d\eta}{t_0}\le CN^{\xi+\kappa}\log N\,\frac{\rho_0}{N\eta_0t_0}\le CN^{\xi+\kappa}\log N\,\frac{\rho_0^2}{t_0}\le CN^{-3\xi}\log N\;t_0 .$$
224:**Proposition 8.1.** $\displaystyle\Big|\int\Delta f_{z_0}(z)\,E\big[h_{\eta_0}(z;X)-h_{\eta_0}(z;X^G)\big]d^2z\Big|\le N^{-1/4+3\delta+\xi}$ for every $\xi>0$.
226:*Proof.* Let $F(X)=h_{\eta_0}(z;X)=\log|\det(H-i\eta_0)|$ with $z$ in the support of $\phi$. Set $\psi=N^{-1/4+\delta}$. By Corollary 4.2(b), with $\frac1{N\eta_0}=N^{-1/4+\delta}$, for $X_s$ and deterministic unit vectors $x,y$
bern 200 14028 0.8233(0.0018) 0.7799(0.0017) 0.6579(0.0016) 0.4432(0.0013) 0.2190(0.0010) 0.0720(0.0006) -0.0003(0.0015) -0.0602(0.0015)
bern 800 728 0.8586(0.0057) 0.8024(0.0055) 0.6688(0.0049) 0.4590(0.0041) 0.2329(0.0029) 0.0836(0.0020) 0.0036(0.0042) -0.0351(0.0043)
gauss 200 14028 0.8136(0.0018) 0.7737(0.0017) 0.6639(0.0016) 0.4706(0.0014) 0.2448(0.0010) 0.0889(0.0006) -0.0018(0.0014) 0.0012(0.0015)
gauss 800 728 0.8581(0.0055) 0.8027(0.0055) 0.6923(0.0050) 0.4740(0.0040) 0.2412(0.0031) 0.0843(0.0019) -0.0076(0.0044) -0.0038(0.0044)
skew2 200 14028 0.8128(0.0018) 0.7705(0.0017) 0.6433(0.0016) 0.4401(0.0013) 0.2175(0.0010) 0.0744(0.0006) 0.0012(0.0014) 0.0057(0.0015)
skew2 800 728 0.8661(0.0057) 0.8058(0.0055) 0.6686(0.0050) 0.4553(0.0041) 0.2304(0.0031) 0.0831(0.0020) 0.0033(0.0043) 0.0018(0.0042)
skew 200 14028 0.8232(0.0018) 0.7818(0.0017) 0.6656(0.0016) 0.4636(0.0013) 0.2375(0.0010) 0.0825(0.0006) 0.0005(0.0015) -0.0012(0.0015)
skew 800 728 0.8651(0.0056) 0.8037(0.0052) 0.6767(0.0050) 0.4696(0.0041) 0.2476(0.0031) 0.0846(0.0020) 0.0046(0.0042) 0.0011(0.0045)
Sat Dec 26 08:41:40 UTC 2026
````

### TOOL CALL Bash  2026-12-26T08:43:16

````
command:
cd /WORK; cat > runs/fix1.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:60]); s=s.replace(a,b)
rep(r"\log N\;t_0",r"\log N\,t_0")
rep(r"h_{\eta_0}(z;X)-h_{\eta_0}(z;X^G)",r"h_{\eta_0}^{X}(z)-h_{\eta_0}^{X^G}(z)")
rep(r"F(X)=h_{\eta_0}(z;X)=",r"F(X)=h_{\eta_0}^X(z)=")
rep(r"Let $\eta\in[N^{-\gamma}\tilde\eta,\tilde\eta]$, $w=E+iy\in U(\eta)$ and $w'=E+iN^\gamma y$. Then $|E|\le\eta/8$ and $y\ge\frac78\eta$, so $w'\in U(N^\gamma y)$ because $|E|\le y/7\le N^\gamma y/8$ for large $N$. We may assume $N^\gamma y\ge\tilde\eta$, otherwise replace $\tilde\eta$ by $\frac78\tilde\eta$ in the induction.",
r"Let $\eta\in[\frac87N^{-\gamma}\tilde\eta,\tilde\eta]$, $w=E+iy\in U(\eta)$ and $w'=E+iN^\gamma y$. Then $|E|\le\eta/8$ and $y\ge\frac78\eta$. So $N^\gamma y\ge\tilde\eta$, and $w'\in U(N^\gamma y)$ because $|E|\le y/7\le N^\gamma y/8$ for large $N$. So the claim holds at $w'$ by assumption (or trivially if $N^\gamma y\ge1$).")
rep(r"(b) First let $w=i\eta$. Suppose $\Theta\ge\varrho$ is deterministic with $\mathrm{Im}G_{xx}\prec\Theta\le N$ for all deterministic unit $x$. This holds with $\Theta=1+\varrho$ by (a). By Theorem 2.2, (a) and (2.1), $|\langle x,D_0y\rangle|\prec\sqrt{\Theta/(N\eta)}+\Theta/(N\eta)$.",
r"(b) By (a), $t\prec1$. So the hypothesis also holds with $\min(\varrho,1200)$ in place of $\varrho$, and this number is still at least $\eta+\frac1{N\eta}$. The conclusions become stronger. So we may assume $\varrho\le1200$. First let $w=i\eta$. Suppose $\varrho\le\Theta\le1200$ is deterministic with $\mathrm{Im}G_{xx}\prec\Theta$ for all deterministic unit $x$. This holds with $\Theta=1200$ by (a). By the Cauchy-Schwarz inequality for the positive matrix $\mathrm{Im}G$, $\|\mathrm{Im}G\|_q\le N^\varepsilon\Theta$ for all $q$, $\varepsilon$ and large $N$. By Theorem 2.2, (a) and (2.1), $|\langle x,D_0y\rangle|\prec\sqrt{\Theta/(N\eta)}+\Theta/(N\eta)\le C\sqrt{\Theta/(N\eta)}$, since $\Theta/(N\eta)\le1200$.")
rep(r"Hence $\mathrm{Im}G_{xx}\prec\varrho+\sqrt{\Theta/(N\eta)}+\Theta/(N\eta)$.",r"Hence $\mathrm{Im}G_{xx}\prec\varrho+\sqrt{\Theta/(N\eta)}$.")
rep(r"Now Theorem 2.2 and (2.1) give the bound on $D_0$, using $\varrho/(N\eta)\le C\sqrt{\varrho/(N\eta)}$. This last inequality holds when $\varrho\le N\eta$. If $\varrho>N\eta$ then the bound on $D_0$ follows from (a) and $D_0=1+(w+m+Z)G$ when $|m|\prec 1$, which is (a) again. Next,",
r"Now Theorem 2.2 and (2.1) give the bound on $D_0$ for $w\in U(\eta)$ in the same way. Next,")
rep(r"So this part and $\Phi(s_1)$ are also at most $CN^{-3\xi}\log N\,t_0(|\kappa_0|+t_0^2)$. Altogether $|\Phi(s_0)|\le CN^{-3\xi}\log N\,t_0(|\kappa_0|+t_0^2)$.",
r"So this part is also at most $CN^{-3\xi}\log N\,t_0(|\kappa_0|+t_0^2)$. By Proposition 2.5(a) we may assume $t_0\le N^\xi$, so $|\Phi(s_1)|\le N^\xi/N\le CN^{\xi}\frac{t_0^2}{K'^2}(|\kappa_0|+t_0^2)\le CN^{-2\xi}t_0(|\kappa_0|+t_0^2)$. Altogether $|\Phi(s_0)|\le CN^{-2\xi}\log N\,t_0(|\kappa_0|+t_0^2)$.")
rep(r"By Harnack's inequality for $A-g\ge0$ on $D(0,\varrho)$, $A-g\le5\cdot2A$. (The Harnack constant is $\frac{\varrho'+\varrho}{\varrho'-\varrho}\le5$.) So $|g|\le11A$ there. The number $n$ of $\lambda_i$ in $D(0,\varrho)$ is not enough, we need all in $D(0,\varrho')$: apply Jensen's formula on $|z|=\varrho''$ with $\varrho''\in(\frac{15}8\varrho,2\varrho)$. It gives $2n'\log(\varrho''/\varrho')\le A-v(0)\le2A$ for the number $n'$ of $\lambda_i$ in $D(0,\varrho')$. So $n'\le CA$.",
r"By Harnack's inequality for $A-g\ge0$, with constant $\frac{\varrho'+\varrho}{\varrho'-\varrho}\le5$, we have $A-g\le5\cdot2A$ on $D(0,\varrho)$. So $|g|\le9A$ there. Let $n'$ be the number of $\lambda_i$ in $D(0,\varrho')$. Jensen's formula on a circle $|z|=\varrho''$ with $\varrho''\in(\frac{15}8\varrho,2\varrho)$ gives $2n'\log(\varrho''/\varrho')\le A-v(0)\le2A$. As $\varrho''/\varrho'\ge\frac{15}{14}$, $n'\le CA$.")
rep(r"and $\Gamma_{\eta_b}\le3\Gamma_{\eta_a}\prec1$",r"and $\Gamma_{\eta_b}\le4\Gamma_{\eta_a}\prec1$")
rep(r"they prove with $x=\frac N2r^2$",r"they derive for every $N\ge2$, with $x=\frac N2r^2$,")
rep(r"Next, $E\partial^j\bar\partial^kF|_{x_s=0}=E\partial^j\bar\partial^kF(X_s)+O(N^{-1}\cdots)$ for $j+k=3$ by a second order Taylor expansion, where the first order term vanishes because $Ex_s=0$ and $x_s$ is independent of the other entries. Here the dots stand for $\sup|\nabla^5F|$ with $N^\xi$ to spare. For $j+k=4$ the replacement costs $O(N^{-1/2}\sup|\nabla^5F|)$.",
r"Next, for $j+k=3$ a Taylor expansion gives $E\partial^j\bar\partial^kF|_{x_s=0}=E\partial^j\bar\partial^kF(X_s)+O(E|x_s|^2\sup|\nabla^5F|)$. The first order term vanishes because $Ex_s=0$ and $x_s$ is independent of the other entries. For $j+k=4$ the replacement costs $O(E|x_s|\sup|\nabla^5F|)$.")
rep(r"The bounds of Proposition 2.5 will be used simultaneously for all $z,\eta$ in the stated domain. This is allowed by the remark in Section 0, since $Q,q,t$ are Lipschitz with polynomial constants for $\eta\ge N^{-1}$.",
r"The bounds of Proposition 2.5 will be used simultaneously for all $z,\eta$ in the stated domain. This is allowed by the remark in Section 0, since $Q,q,t$ are Lipschitz with polynomial constants for $\eta\ge N^{-1}$ on $\|X\|\le3$, and since the functions $\varrho=\varrho(r,\eta)$ used below change by a factor at most $2$ between neighbouring grid points (Lemma 3.1(f)).")
open(p,"w").write(s)
E
python3 -I runs/fix1.py out/proof.md && grep -n "reciprocal\|;" out/proof.md | head
cat >> notes.md <<'E'
09:00 UTC: out/proof.md written in full and revised once (all steps closed, rate N^(-1/16+xi)). Numerics t1.log OK. Edge runs out/runs/edge_*.txt OK.
Next: out/verify.py, README, summary.json, sources, log. Then second line-by-line attack and fresh prior-work search.
E
````

### TOOL RESULT  2026-12-26T08:43:16

````
(Bash completed with no output)
````

## ASSISTANT  2026-12-26T08:43:34

Proof revised. Now the checker: exact arithmetic for the identities and index counts, symbolic checks for the characteristics, and independent simulations with negative controls.

### TOOL CALL Bash  2026-12-26T08:44:39

````
command:
cd /WORK; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the edge universality theorem for complex symmetric matrices.
Run:  python3 -I verify.py     (numpy, scipy, sympy, mpmath). Exit code 0 only if every claim passes.
The theorems are proved in proof.md. This program checks the exact identities (rational arithmetic), the
characteristic calculus (symbolic), the index counting of Section 8 (complete enumeration), the exponents
(fractions), and tests the final statements on random matrices with discrete entry laws.
"""
import itertools, math, os, sys, time
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
from scipy.special import erfc, gammaincc, gammainc, gammaln
from scipy.integrate import quad, solve_ivp

T0 = time.time(); FAILED = []
def claim(n, ok, text):
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}  [{time.time()-T0:.0f}s]", flush=True)
    if not ok: FAILED.append(n)
def info(*a): print("   ", *a, flush=True)

# ---------------------------------------------------------------- entry laws
def offdiag(law, size, rng):
    if law == "gauss": return (rng.standard_normal(size)+1j*rng.standard_normal(size))/np.sqrt(2)
    if law == "bern":  return (rng.choice([-1., 1.], size)+1j*rng.choice([-1., 1.], size))/np.sqrt(2)
    if law == "skew":  return np.exp(2j*np.pi*rng.integers(0, 3, size)/3)      # E x^3 = 1
    if law == "skew2":
        f = lambda: np.where(rng.random(size) < .2, 2., -.5)
        return (f()+1j*f())/np.sqrt(2)
def diagonal(law, n, rng):
    if law == "gauss": return rng.standard_normal(n)+1j*rng.standard_normal(n)
    if law == "bern":  return offdiag("bern", n, rng)
    if law == "skew":  return 1.5*rng.choice([-1., 1.], n)
    if law == "skew2": return np.zeros(n)
def sample(law, N, rng):
    A = np.triu(offdiag(law, (N, N), rng), 1)
    return (A+A.T+np.diag(diagonal(law, N, rng)))/np.sqrt(N)
LAWS = ["bern", "skew", "skew2"]

# ---------------------------------------------------------------- limit profile and Gaussian finite N density
def Theta(s):
    return .25*erfc(s/np.sqrt(2))+erfc(-s/2)/(2*np.sqrt(2))*(np.exp(-s*s/4)-np.sqrt(np.pi/2)*s/2*np.exp(s*s/4)*erfc(s/np.sqrt(2)))
def rho_over_r(N, x):
    """Akemann-Fyodorov-Savin eq. (9) divided by r, x = N r^2/2, evaluated through logarithms."""
    lk = N/2*np.log(x)-x/2; lG = gammaln(N+2); r = np.sqrt(2*x/N)
    lQ = gammaln(N)+np.log(gammaincc(N, x)); lg = gammaln((N+3)/2)+np.log(gammainc((N+3)/2, x/2))
    a = np.sqrt(x/2)*(np.exp(2*lk-lG)+(N-x/2)*np.exp(lQ-lG))
    b = np.exp(N/2*np.log(2)+lg+lk-lG)+(N-1-x)/2*np.exp(N/2*np.log(2)+lg+lQ-lk-lG)
    return 2*np.sqrt(N)*(a+b)/r

# ================================================================ CLAIM 1
def claim1():
    # (i) complete enumeration of the index patterns of the derivatives of log|det(H - i eta)|
    # letters: a, A = a+N, b, B = b+N.  d/dX_ab H = E_aB + E_bA,  d/dconj(X_ab) H = E_Ba + E_Ab
    D = {"D": [("a", "B"), ("b", "A")], "S": [("B", "a"), ("A", "b")]}
    typ = lambda p: p.lower(); ok = True; seen = {}
    for k in (3, 4):
        for word in itertools.product("DS", repeat=k):
            for ch in itertools.product(range(2), repeat=k):
                e = [D[w][c] for w, c in zip(word, ch)]
                # Tr G D1 G D2 ... : entries G_{end of D_{i-1}, start of D_i}
                G = [(e[i-1][1], e[i][0]) for i in range(k)]
                mixed = [g for g in G if typ(g[0]) != typ(g[1])]
                seen.setdefault((k, len(mixed)), 0); seen[k, len(mixed)] += 1
                ok &= (len(mixed) % 2 == k % 2)
                if k == 3 and len(mixed) == 1:      # G_ab-type times one a-type and one b-type entry
                    rest = sorted(typ(g[0]) for g in G if typ(g[0]) == typ(g[1])); ok &= (rest == ["a", "b"])
    info("index patterns (order, number of mixed entries) -> count:", seen)
    ok &= set(seen) == {(3, 1), (3, 3), (4, 0), (4, 2), (4, 4)}
    # (ii) exponents, xi = 0
    d, c1 = Fr(1, 16), Fr(1, 20); psi = Fr(-1, 4)+d; h = Fr(1, 2)
    ex = {"third order, constants": -h, "third order, one fluctuation": 2*psi, "third order, rest": h+3*psi,
          "fourth order": psi, "fifth order": -h, "eta_0 removal, sigma>eta_2": -d, "eta_0 removal, middle": -d,
          "tiny singular values": h-(h+2*c1)}
    for k, v in ex.items(): info(f"exponent {k}: {v}")
    ok &= max(ex.values()) == Fr(-1, 16)
    ok &= -h+3*c1-h <= -h                    # Section 6: N^(3 c1) Pi(1/N) <= 1
    # (iii) independent test: eigenvalues of discrete matrices against the limit law
    N, n = 100, 1500; E = np.arange(-1.5, 1.51, .5); rng = np.random.default_rng(11)
    lim = np.array([quad(lambda x: 2*Theta(2*x)*(1+x/np.sqrt(N)), a, a+.5)[0] for a in E[:-1]])
    fin = np.array([quad(lambda x: 2*rho_over_r(N, N*(1+x/np.sqrt(N))**2)*(1+x/np.sqrt(N)), a, a+.5)[0] for a in E[:-1]])
    gin = np.array([quad(lambda x: erfc(np.sqrt(2)*x)*(1+x/np.sqrt(N)), a, a+.5)[0] for a in E[:-1]])
    tol = .6/np.sqrt(N)
    info("bins of sqrt(N)(|lambda|-1), Gaussian exact N=100:", np.round(fin, 3), " limit:", np.round(lim, 3))
    for law in ["gauss"]+LAWS:
        H = np.zeros((n, 6))
        for i in range(n):
            H[i] = np.histogram(np.sqrt(N)*(abs(np.linalg.eigvals(sample(law, N, rng)))-1), E)[0]/np.sqrt(N)
        m, s = H.mean(0), H.std(0)/np.sqrt(n)
        dev = np.max(abs(m-fin)); neg = np.max(abs(m-gin))
        info(f"law {law:6s}", np.round(m, 3), f"max dev from Gaussian {dev:.4f} (tolerance {tol:.3f}, s.e. {s.max():.4f}), from Ginibre {neg:.3f}")
        ok &= dev < (4*s.max() if law == "gauss" else tol)
        ok &= neg > 2*tol                    # negative control: the Ginibre edge profile is rejected
    claim(1, ok, "universality of the mean edge density (Theorem 1): index count, exponents, discrete laws, Ginibre rejected")

# ================================================================ CLAIM 2
def claim2():
    ok = True; s = np.linspace(-4, 4, 41); last = None
    for N in (10**2, 10**4, 10**6):
        err = np.max(abs(rho_over_r(N, N+np.sqrt(N)*s)-Theta(s))); info(f"N={N}: sup over |s|<=4 of |rho/r - Theta| = {err:.2e}, times sqrt(N) = {err*np.sqrt(N):.3f}")
        ok &= err*np.sqrt(N) < 1; ok &= last is None or err < last/5; last = err
    for N in (2, 3, 7, 40):
        I = quad(lambda r: r*rho_over_r(N, N*r*r/2), 1e-9, 1.5+6/np.sqrt(N)+1, limit=200)[0]; ok &= abs(I-1) < 1e-6
    # independent simulation of the finite N formula
    rng = np.random.default_rng(5)
    for N in (2, 3):
        n = 200000; A = offdiag("gauss", (n, N, N), rng); A = np.triu(A, 1); A = A+np.transpose(A, (0, 2, 1))
        dg = rng.standard_normal((n, N))+1j*rng.standard_normal((n, N)); A[:, range(N), range(N)] = dg
        r = np.sqrt(2)*abs(np.linalg.eigvals(A/np.sqrt(N))).ravel()
        for a, b in ((0, .7), (.7, 1.3), (1.3, 3)):
            p = quad(lambda r: r*rho_over_r(N, N*r*r/2), max(a, 1e-9), b)[0]; q = np.mean((r >= a) & (r < b))
            ok &= abs(p-q) < 4*np.sqrt(.25/n); info(f"N={N} P({a}<r<{b}) formula {p:.4f} simulation {q:.4f}")
    x = np.linspace(-3, 3, 13); neg = np.max(abs(.5*erfc(x/np.sqrt(2))-rho_over_r(10**6, 10**6+10**3*x)))
    ok &= neg > .05                          # negative control: Ginibre profile
    claim(2, ok, "limit profile (1/pi)Theta(2 Re w) (Theorem 2): exact Gaussian density converges to it, Ginibre profile rejected")

# ================================================================ CLAIM 3 (exact arithmetic)
class Q2:                                     # Gaussian rationals
    __slots__ = ("a", "b")
    def __init__(s, a, b=0): s.a, s.b = Fr(a), Fr(b)
    def __add__(s, o): o = q2(o); return Q2(s.a+o.a, s.b+o.b)
    __radd__ = __add__
    def __neg__(s): return Q2(-s.a, -s.b)
    def __sub__(s, o): return s+(-q2(o))
    def __rsub__(s, o): return q2(o)-s
    def __mul__(s, o): o = q2(o); return Q2(s.a*o.a-s.b*o.b, s.a*o.b+s.b*o.a)
    __rmul__ = __mul__
    def conj(s): return Q2(s.a, -s.b)
    def inv(s): n = s.a**2+s.b**2; return Q2(s.a/n, -s.b/n)
    def __eq__(s, o): o = q2(o); return s.a == o.a and s.b == o.b
def q2(x): return x if isinstance(x, Q2) else Q2(x)
def mul(A, B): return [[sum((A[i][k]*B[k][j] for k in range(len(B))), Q2(0)) for j in range(len(B[0]))] for i in range(len(A))]
def herm(A): return [[A[j][i].conj() for j in range(len(A))] for i in range(len(A[0]))]
def inv_det(A):
    n = len(A); M = [list(r)+[Q2(int(i == j)) for j in range(n)] for i, r in enumerate(A)]; det = Q2(1)
    for c in range(n):
        p = next(r for r in range(c, n) if not M[r][c] == 0)
        if p != c: M[c], M[p] = M[p], M[c]; det = -det
        det = det*M[c][c]; iv = M[c][c].inv(); M[c] = [x*iv for x in M[c]]
        for r in range(n):
            if r != c: f = M[r][c]; M[r] = [x-f*y for x, y in zip(M[r], M[c])]
    return [r[n:] for r in M], det
def tr(A): return sum((A[i][i] for i in range(len(A))), Q2(0))
def claim3():
    ok = True; rng = np.random.default_rng(3); rq = lambda: Fr(int(rng.integers(-9, 10)), int(rng.integers(1, 8)))
    neg = 0
    for N in (2, 3, 4):
        for _ in range(4):
            X = [[None]*N for _ in range(N)]
            for i in range(N):
                for j in range(i, N): X[i][j] = X[j][i] = Q2(rq(), rq())
            z = Q2(rq(), rq()+Fr(1, 3)); eta = Fr(int(rng.integers(1, 9)), 5)
            sh = lambda M, w: [[M[i][j]-(w if i == j else 0) for j in range(N)] for i in range(N)]
            Y, Xs = sh(X, z), herm(X); Ys = sh(Xs, z.conj())
            add = lambda M: [[M[i][j]+(eta**2 if i == j else 0) for j in range(N)] for i in range(N)]
            R, P0 = inv_det(add(mul(Ys, Y))); Rt, _ = inv_det(add(mul(Y, Ys)))
            ok &= all(R[i][j] == Rt[j][i] for i in range(N) for j in range(N))          # Lemma 1.1(b)
            G21 = mul(R, Ys); t = tr(R)*Q2(eta/N); Q = tr(mul(X, G21))*Q2(Fr(1, N))-t*t  # m^2 = -t^2
            # d/dz of log det((X*-zbar)(X-z)+eta^2), zbar kept fixed: the determinant is a polynomial of degree N in z.
            # Its derivative at z is obtained by exact interpolation from N+1 values, without the trace formula.
            pts = [Fr(j) for j in range(N+1)]; val = [P0]+[inv_det(add(mul(Ys, sh(X, z+Q2(p)))))[1] for p in pts[1:]]
            der = Q2(0)
            for j in range(N+1):              # derivative at 0 of the Lagrange basis polynomials
                den = Fr(1)
                for k in range(N+1):
                    if k != j: den *= pts[j]-pts[k]
                num = Fr(0)
                for l in range(N+1):
                    if l != j:
                        pr = Fr(1)
                        for k in range(N+1):
                            if k not in (j, l): pr *= -pts[k]
                        num += pr
                der = der+val[j]*Q2(num/den)
            lhs = z*der*P0.inv(); rhs = Q2(N)*(Q2(1)-Q2(eta)*t-t*t-Q)
            ok &= lhs == rhs; neg += (lhs == rhs+Q2(N)*Q)       # negative control: the equation without Q
    ok &= neg == 0
    # covariance operator by complete enumeration of a discrete law, N = 3: off-diagonal (+-1 +-i)/sqrt(2N), diagonal +-3/sqrt(2N)
    N = 3; A = rng.integers(-5, 6, (2*N, 2*N))+1j*rng.integers(-5, 6, (2*N, 2*N)); A22 = A[N:, N:]; A21 = A[N:, :N]
    S1 = np.zeros((N, N), complex); S2 = S1.copy(); cnt = 0; off = [1+1j, 1-1j, -1+1j, -1-1j]
    for e in itertools.product(off, repeat=3):
        for dg in itertools.product((3, -3), repeat=3):
            X = np.diag(np.array(dg, complex)); X[0, 1] = X[1, 0] = e[0]; X[0, 2] = X[2, 0] = e[1]; X[1, 2] = X[2, 1] = e[2]
            S1 += X@[email redacted]().T; S2 += X@A21@X; cnt += 1
    # entries times sqrt(2N) are Gaussian integers, so all sums are exact. v = u = 9/2.
    I = np.eye(N); full = 2*(np.trace(A22)*I+A22.T)+2*(4.5-2)*np.diag(np.diag(A22))
    ok &= np.array_equal(S1, cnt*full) and np.array_equal(S2, cnt*9*np.diag(np.diag(A21)))
    ok &= not np.array_equal(S1, cnt*(full-2*A22.T))            # negative control: transposed term left out
    claim(3, ok, "exact equation z d_z h = N(1 - eta t - t^2 - Q) and covariance operator S[G] (Lemmas 1.1, 1.2, 2.1), rational arithmetic")

# ================================================================ CLAIM 4
def tstar(r, eta):
    lo, hi = max(0., math.sqrt(max(0., 1-r*r))-eta), 1/eta
    for _ in range(200):
        mid = (lo+hi)/2
        if mid*(r*r-1+(mid+eta)**2) > eta: hi = mid
        else: lo = mid
    return (lo+hi)/2
def claim4():
    t, e, q, r2, s = sp.symbols("t eta q r2 s"); tau = t+e
    Phi = t*(r2-1+tau**2)-e
    d = sp.diff(Phi, t)*(-t+q)+sp.diff(Phi, e)*(2*t+e)+sp.diff(Phi, r2)*2*r2
    ok = sp.expand(d-Phi-q*(r2-1+tau**2+2*t*tau)) == 0          # Lemma 1.3
    F = t*(sp.exp(2*s)-1+tau**2)-e; Ft = sp.diff(F, t); ts, te = -sp.diff(F, s)/Ft, -sp.diff(F, e)/Ft
    ex = sp.together(ts+(e+2*t)*te+t); num = sp.numer(ex)
    ok &= sp.simplify(sp.expand(num.subs(sp.exp(2*s), (e/t)+1-tau**2))) == 0   # Lemma 3.1(g)
    ok &= sp.expand(sp.diff(Phi, t)*(-t+q)-Phi) != 0            # negative control: wrong characteristic
    # Lemma 3.1 on random arguments, constants for K = 3
    rng = np.random.default_rng(4); w = [0, 9, 0]
    for _ in range(4000):
        N = 10**rng.uniform(2, 9); eta = 10**rng.uniform(-.75*math.log10(N), 1.6); r = 1+(10**rng.uniform(-6, .95) if rng.random() < .6 else -3*rng.random()*N**-.5)
        x = tstar(r, eta); y = tstar(r, eta*1.01); u = tstar(r*1.001, eta)
        ok &= y/1.01 <= x*(1+1e-9) and 1.01*y >= x*(1-1e-9) and u <= x*(1+1e-9) and x < 1/eta
        w[0] = max(w[0], x/eta**(1/3)); w[1] = min(w[1], x/eta)
        w[2] = max(w[2], eta/(x*(max(r*r-1, 0)+x*x)) if eta < 1 else 0)
    info("Lemma 3.1: max t*/eta^(1/3) = %.2f, min t*/eta = %.4f, max eta/(t*((r^2-1)_+ + t*^2)) for eta<1 = %.2f" % tuple(w)); ok &= w[0] < 4 and w[1] > 1e-4 and w[2] < 50
    # formula (4.1) along a true characteristic of one matrix
    N = 40; X = sample("skew", N, rng); th = np.exp(.3j); I = np.eye(N)
    def parts(s, eta):
        z = np.exp(s)*th; Y = X-z*I
        def tQ(et):
            R = np.linalg.inv(Y.conj().T@Y+et*et*I); tt = et*np.trace(R).real/N
            return tt, (np.trace(X@[email redacted]().T)/N-tt*tt).real
        hh = 1e-4*eta; tt = tQ(eta)[0]; return tt, -(tQ(eta+hh)[1]-tQ(eta-hh)[1])/(2*hh)
    def rhs(s, y):
        eta = y[0]; tt, qq = parts(s, eta); ta = tt+eta; w = math.exp(2*s)-1+ta*ta+2*tt*ta
        return [2*tt+eta, math.exp(-s)*qq*w]
    s1 = math.log(10); sol = solve_ivp(rhs, (0, s1), [N**-.75, 0], rtol=1e-9, atol=1e-12)
    P = lambda s, eta: (lambda tt: tt*(math.exp(2*s)-1+(tt+eta)**2)-eta)(parts(s, eta)[0])
    a, b = P(0, N**-.75), math.exp(-s1)*P(s1, sol.y[0, -1])-sol.y[1, -1]
    info(f"formula (4.1) on one matrix: left {a:.8f} right {b:.8f}"); ok &= abs(a-b) < 1e-6
    # |t - t*| N eta and h - 2N log|z| - c on random matrices
    worst = {}
    for law in LAWS:
        for N, n in ((100, 60), (400, 6)):
            m1 = m2 = m3 = 0
            for _ in range(n):
                X = sample(law, N, rng); ph = np.exp(2j*np.pi*rng.random()); e1 = N**-.75
                H = []
                for r in (1-N**-.5, 1, 1+N**-.5, 1.3, 2, 5, 10):
                    sv = np.linalg.svd(X-r*ph*np.eye(N), compute_uv=False)
                    for eta in e1*np.array([1, 3, 10, 30]):
                        tt = np.mean(eta/(sv**2+eta**2)); m1 = max(m1, N*eta*abs(tt-tstar(r, eta))); m3 = max(m3, N*eta*abs(tt-tstar(math.sqrt(r*r+.5), eta)))
                    H.append(np.log(sv**2+e1**2).sum()-2*N*math.log(r))
                m2 = max(m2, np.ptp(H))
            info(f"law {law:6s} N={N}: max N eta|t-t*| = {m1:.2f}, spread of h - 2N log|z| = {m2:.2f}, control (r^2 shifted by 1/2) = {m3:.1f}")
            ok &= m1 < 3 and m2 < 12 and m3 > 3*m1
    claim(4, ok, "edge local law |t - t*| < N^xi/(N eta) (Proposition 4.1): characteristics symbolic, formula (4.1), discrete laws")

# ================================================================ CLAIM 5
def claim5():
    ok = True; rng = np.random.default_rng(8); N, n = 100, 4000; f = np.array([1, .5, .25])
    for law in LAWS:
        c = np.zeros(3); t2 = 0; b = np.zeros(3)
        for i in range(n):
            X = sample(law, N, rng); g = rng.normal(size=2)*.7
            z = np.exp(2j*np.pi*rng.random())*(1+(g[0]+1j*g[1])/np.sqrt(N))         # window of size N^(-1/2)
            s = np.linalg.svd(X-z*np.eye(N), compute_uv=False); c += s[-1] <= N**-.75*f
            eta = .25*N**-.75; t2 += np.mean(eta/(s*s+eta*eta))**2
            if i < 1000: b += np.linalg.svd(X-.3*z*np.eye(N), compute_uv=False)[-1] <= N**-.75*f
        rat = c/n/f**2; bul = b/1000/f**2
        info(f"law {law:6s} P(s_min<eta)/(N^(3/4) eta)^2 for eta N^(3/4) = 1, 1/2, 1/4:", np.round(rat, 3), f" sqrt(N) E t^2 = {t2/n*np.sqrt(N):.3f}", " bulk control:", np.round(bul, 2))
        ok &= rat.max() < 1.2 and t2/n*np.sqrt(N) < 2 and bul[2] > 2*rat[2]          # control: the edge exponent fails in the bulk
    # Lemma 5.1 on random data: disc centre 0, radius 1 (D(0,2) is the large disc), p = 4
    worst = 0; g = np.linspace(-1, 1, 161); Z = (g[:, None]+1j*g[None, :]); Z = Z[abs(Z) < 1]+1e-7
    big = np.concatenate([rr*np.exp(2j*np.pi*np.arange(400)/400) for rr in (2, 1.9)])
    for _ in range(300):
        k = int(rng.integers(1, 40)); lam = 2.5*np.sqrt(rng.random(k))*np.exp(2j*np.pi*rng.random(k)); a = rng.normal()*5+1j*rng.normal()*5
        v = lambda z: 2*np.log(abs(z[:, None]-lam[None, :])).sum(1)+(a*z).real
        M = v(big).max(); A = max((M-v(np.array([0j]))[0])/2, 1e-9); shift = (M+v(np.array([0j]))[0])/2
        worst = max(worst, (np.mean(abs(v(Z)-shift)**4))**.25/A)
    info(f"Lemma 5.1, p = 4: largest L^p norm over A in 300 random cases = {worst:.2f}"); ok &= worst < 30
    claim(5, ok, "small singular values at the edge, int N phi P(s_min<eta) < N^xi (N^(3/4) eta)^2 (Proposition 6.2), discrete laws")

for c in (claim3, claim2, claim4, claim5, claim1): c()
print("ALL CLAIMS PASS" if not FAILED else f"FAILED: {FAILED}"); sys.exit(bool(FAILED))
E
cd out && (time timeout 115 python3 -I verify.py) > ../runs/verify.log 2>&1; cat ../runs/verify.log
````

### TOOL RESULT  2026-12-26T08:45:39

````
CLAIM 3: PASS  exact equation z d_z h = N(1 - eta t - t^2 - Q) and covariance operator S[G] (Lemmas 1.1, 1.2, 2.1), rational arithmetic  [0s]
    N=100: sup over |s|<=4 of |rho/r - Theta| = 3.50e-02, times sqrt(N) = 0.350
    N=10000: sup over |s|<=4 of |rho/r - Theta| = 3.54e-03, times sqrt(N) = 0.354
    N=1000000: sup over |s|<=4 of |rho/r - Theta| = 3.54e-04, times sqrt(N) = 0.354
    N=2 P(0<r<0.7) formula 0.1549 simulation 0.1555
    N=2 P(0.7<r<1.3) formula 0.3037 simulation 0.3037
    N=2 P(1.3<r<3) formula 0.5182 simulation 0.5177
    N=3 P(0<r<0.7) formula 0.1755 simulation 0.1753
    N=3 P(0.7<r<1.3) formula 0.3457 simulation 0.3464
    N=3 P(1.3<r<3) formula 0.4727 simulation 0.4722
CLAIM 2: PASS  limit profile (1/pi)Theta(2 Re w) (Theorem 2): exact Gaussian density converges to it, Ginibre profile rejected  [1s]
    Lemma 3.1: max t*/eta^(1/3) = 2.27, min t*/eta = 0.0006, max eta/(t*((r^2-1)_+ + t*^2)) for eta<1 = 9.84
    formula (4.1) on one matrix: left 0.01671692 right 0.01671692
    law bern   N=100: max N eta|t-t*| = 1.14, spread of h - 2N log|z| = 11.69, control (r^2 shifted by 1/2) = 7.0
    law bern   N=400: max N eta|t-t*| = 0.71, spread of h - 2N log|z| = 7.70, control (r^2 shifted by 1/2) = 20.7
    law skew   N=100: max N eta|t-t*| = 1.36, spread of h - 2N log|z| = 13.49, control (r^2 shifted by 1/2) = 7.3
    law skew   N=400: max N eta|t-t*| = 0.82, spread of h - 2N log|z| = 10.63, control (r^2 shifted by 1/2) = 20.6
    law skew2  N=100: max N eta|t-t*| = 0.84, spread of h - 2N log|z| = 8.95, control (r^2 shifted by 1/2) = 7.1
    law skew2  N=400: max N eta|t-t*| = 0.55, spread of h - 2N log|z| = 6.96, control (r^2 shifted by 1/2) = 20.6
CLAIM 4: FAIL  edge local law |t - t*| < N^xi/(N eta) (Proposition 4.1): characteristics symbolic, formula (4.1), discrete laws  [7s]
    law bern   P(s_min<eta)/(N^(3/4) eta)^2 for eta N^(3/4) = 1, 1/2, 1/4: [0.322 0.405 0.436]  sqrt(N) E t^2 = 0.519  bulk control: [0.99 2.76 4.05]
    law skew   P(s_min<eta)/(N^(3/4) eta)^2 for eta N^(3/4) = 1, 1/2, 1/4: [0.362 0.482 0.616]  sqrt(N) E t^2 = 0.660  bulk control: [0.99 2.62 3.71]
    law skew2  P(s_min<eta)/(N^(3/4) eta)^2 for eta N^(3/4) = 1, 1/2, 1/4: [0.326 0.412 0.492]  sqrt(N) E t^2 = 0.538  bulk control: [0.99 2.66 4.24]
    Lemma 5.1, p = 4: largest L^p norm over A in 300 random cases = 1.68
CLAIM 5: PASS  small singular values at the edge, int N phi P(s_min<eta) < N^xi (N^(3/4) eta)^2 (Proposition 6.2), discrete laws  [23s]
    index patterns (order, number of mixed entries) -> count: {(3, 3): 16, (3, 1): 48, (4, 4): 32, (4, 2): 192, (4, 0): 32}
    exponent third order, constants: -1/2
    exponent third order, one fluctuation: -3/8
    exponent third order, rest: -1/16
    exponent fourth order: -3/16
    exponent fifth order: -1/2
    exponent eta_0 removal, sigma>eta_2: -1/16
    exponent eta_0 removal, middle: -1/16
    exponent tiny singular values: -1/10
    bins of sqrt(N)(|lambda|-1), Gaussian exact N=100: [0.776 0.75  0.65  0.461 0.244 0.09 ]  limit: [0.793 0.773 0.682 0.495 0.266 0.097]
    law gauss  [0.774 0.761 0.638 0.461 0.245 0.091] max dev from Gaussian 0.0124 (tolerance 0.060, s.e. 0.0062), from Ginibre 0.166
    law bern   [0.8   0.755 0.647 0.426 0.209 0.068] max dev from Gaussian 0.0359 (tolerance 0.060, s.e. 0.0064), from Ginibre 0.129
    law skew   [0.793 0.762 0.655 0.466 0.233 0.081] max dev from Gaussian 0.0172 (tolerance 0.060, s.e. 0.0064), from Ginibre 0.153
    law skew2  [0.782 0.748 0.629 0.424 0.203 0.07 ] max dev from Gaussian 0.0405 (tolerance 0.060, s.e. 0.0063), from Ginibre 0.123
CLAIM 1: PASS  universality of the mean edge density (Theorem 1): index count, exponents, discrete laws, Ginibre rejected  [59s]
FAILED: [4]

real	0m59.802s
user	0m59.647s
sys	0m0.124s
````

### TOOL CALL Bash  2026-12-26T08:45:50

````
command:
cd /WORK; cat > runs/hs.py <<'E'
import sys, math, numpy as np
sys.path.insert(0, sys.argv[1])
from laws import sample
from multiprocessing import Pool
RS=lambda N:(1-N**-.5,1,1+N**-.5,1.3,2,5,10)
def job(a):
    law,N,n,seed=a; rng=np.random.default_rng(seed); o=[]
    for _ in range(n):
        X=sample(law,N,rng); ph=np.exp(2j*np.pi*rng.random()); e1=N**-.75
        H=[np.log(np.linalg.svd(X-r*ph*np.eye(N),compute_uv=False)**2+e1**2).sum()-2*N*math.log(r) for r in RS(N)]
        o.append(np.array(H)-H[-1])
    return o
if __name__=="__main__":
    with Pool(28) as P:
        for law in ["gauss","skew"]:
            for N,n in [(50,4000),(100,2000),(200,1000),(400,400),(800,112),(1600,28)]:
                L=np.array(sum(P.map(job,[(law,N,max(1,n//28),7*N+i) for i in range(28)]),[]))
                sp=np.ptp(L,axis=1)
                print(law,N,len(L),"spread mean %.2f rms %.2f q99 %.2f max %.2f"%(sp.mean(),(sp**2).mean()**.5,np.quantile(sp,.99),sp.max()),"mean at r=1: %.2f sd %.2f"%(L[:,1].mean(),L[:,1].std()),flush=True)
E
OMP_NUM_THREADS=1 timeout 110 python3 -I runs/hs.py out/src | tee out/runs/h_spread.txt
````

### TOOL RESULT  2026-12-26T08:46:34

````
gauss 50 3976 spread mean 6.61 rms 6.83 q99 10.92 max 13.22 mean at r=1: 1.97 sd 2.19
gauss 100 1988 spread mean 6.82 rms 7.09 q99 11.93 max 15.59 mean at r=1: 2.04 sd 2.51
gauss 200 980 spread mean 7.05 rms 7.33 q99 12.31 max 13.84 mean at r=1: 2.16 sd 2.73
gauss 400 392 spread mean 7.13 rms 7.46 q99 12.77 max 14.19 mean at r=1: 2.22 sd 2.90
gauss 800 112 spread mean 7.52 rms 7.79 q99 12.01 max 14.86 mean at r=1: 2.33 sd 3.17
gauss 1600 28 spread mean 7.53 rms 7.85 q99 12.80 max 13.18 mean at r=1: 2.03 sd 3.97
skew 50 3976 spread mean 6.71 rms 6.90 q99 10.76 max 14.01 mean at r=1: 1.99 sd 2.36
skew 100 1988 spread mean 6.79 rms 7.02 q99 11.53 max 14.10 mean at r=1: 1.94 sd 2.71
skew 200 980 spread mean 6.88 rms 7.14 q99 11.98 max 13.87 mean at r=1: 1.90 sd 2.91
skew 400 392 spread mean 7.07 rms 7.35 q99 12.07 max 15.03 mean at r=1: 2.11 sd 3.07
skew 800 112 spread mean 7.49 rms 7.86 q99 13.78 max 15.72 mean at r=1: 2.06 sd 3.77
skew 1600 28 spread mean 6.85 rms 7.12 q99 10.73 max 10.86 mean at r=1: 1.66 sd 3.50
````

### TOOL CALL Bash  2026-12-26T08:46:50

````
command:
cd /WORK; cat > runs/fix2.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rep("""    worst = {}
    for law in LAWS:
        for N, n in ((100, 60), (400, 6)):
            m1 = m2 = m3 = 0
""","""    # Corollary 4.3 says that the spread of h - 2N log|z| over 1-N^(-1/2) <= |z| <= 10 does not grow like a power of N.
    # Test: its root mean square grows by less than 1.3 from N=100 to N=400. (Runs up to N=1600: runs/h_spread.txt.)
    for law in LAWS:
        rms = {}; ctl = {}
        for N, n in ((100, 100), (400, 20)):
            m1 = m2 = m3 = m4 = 0
""")
rep("""                m2 = max(m2, np.ptp(H))
""","""                m2 += np.ptp(H)**2/n
                m4 += np.ptp(np.array(H)+.1*N*np.log([1-N**-.5, 1, 1+N**-.5, 1.3, 2, 5, 10]))**2/n      # control: coefficient 1.9 N
""")
rep("""spread of h - 2N log|z| = {m2:.2f}, control""","""rms spread of h - 2N log|z| = {m2**.5:.2f} (with 1.9 N: {m4**.5:.1f}), control""")
rep("""            ok &= m1 < 3 and m2 < 12 and m3 > 3*m1
""","""            ok &= m1 < 3 and m3 > 3*m1; rms[N] = m2**.5; ctl[N] = m4**.5
        ok &= rms[400] < 1.3*rms[100] and ctl[400] > 2*ctl[100]
""")
open(p,"w").write(s)
E
python3 -I runs/fix2.py out/verify.py; (cd out; timeout 115 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -n "CLAIM\|FAIL\|rms" check_output.txt)
python3 -I /TOOLS/list_issues.py PC-15239 | tail -5; date -u
````

### TOOL CALL WebSearch  2026-12-26T08:46:51

````
query:
edge universality complex symmetric random matrices AI† non-Hermitian proof general entries Green function comparison

mode:
extended
````

### TOOL CALL WebSearch  2026-12-26T08:46:52

````
query:
complex symmetric random matrix edge density universality theorem github.io OR zenodo 2026 preprint "complex symmetric" eigenvalues non-Gaussian entries

mode:
standard
````

### TOOL CALL WebSearch  2026-12-26T08:46:53

````
query:
universality of edge statistics non-Hermitian random matrices with correlated entries local law Hermitization cusp "transpose" correlated elliptic edge theorem 2026 arXiv

mode:
standard
````

### TOOL CALL WebSearch  2026-12-26T08:46:53

````
query:
local law non-Hermitian random matrix proof by characteristics Hamilton-Jacobi equation in log|z| log determinant Hermitization spectral edge

mode:
standard
````

### TOOL RESULT  2026-12-26T08:48:02

````
exit 0
1:CLAIM 3: PASS  exact equation z d_z h = N(1 - eta t - t^2 - Q) and covariance operator S[G] (Lemmas 1.1, 1.2, 2.1), rational arithmetic  [0s]
11:CLAIM 2: PASS  limit profile (1/pi)Theta(2 Re w) (Theorem 2): exact Gaussian density converges to it, Ginibre profile rejected  [1s]
14:    law bern   N=100: max N eta|t-t*| = 1.14, rms spread of h - 2N log|z| = 6.61 (with 1.9 N: 21.7), control (r^2 shifted by 1/2) = 7.0
15:    law bern   N=400: max N eta|t-t*| = 1.12, rms spread of h - 2N log|z| = 7.49 (with 1.9 N: 89.4), control (r^2 shifted by 1/2) = 20.8
16:    law skew   N=100: max N eta|t-t*| = 1.46, rms spread of h - 2N log|z| = 7.32 (with 1.9 N: 21.5), control (r^2 shifted by 1/2) = 7.6
17:    law skew   N=400: max N eta|t-t*| = 1.27, rms spread of h - 2N log|z| = 7.58 (with 1.9 N: 90.3), control (r^2 shifted by 1/2) = 21.7
18:    law skew2  N=100: max N eta|t-t*| = 0.98, rms spread of h - 2N log|z| = 6.05 (with 1.9 N: 21.8), control (r^2 shifted by 1/2) = 7.1
19:    law skew2  N=400: max N eta|t-t*| = 1.28, rms spread of h - 2N log|z| = 7.41 (with 1.9 N: 89.5), control (r^2 shifted by 1/2) = 20.8
20:CLAIM 4: PASS  edge local law |t - t*| < N^xi/(N eta) (Proposition 4.1): characteristics symbolic, formula (4.1), discrete laws  [16s]
25:CLAIM 5: PASS  small singular values at the edge, int N phi P(s_min<eta) < N^xi (N^(3/4) eta)^2 (Proposition 6.2), discrete laws  [32s]
40:CLAIM 1: PASS  universality of the mean edge density (Theorem 1): index count, exponents, discrete laws, Ginibre rejected  [69s]
41:ALL CLAIMS PASS
0 issue(s) name PC-15239
Sat Dec 26 08:48:02 UTC 2026
````

### TOOL RESULT  2026-12-26T08:48:08

````
Web search results for query: "complex symmetric random matrix edge density universality theorem github.io OR zenodo 2026 preprint "complex symmetric" eigenvalues non-Gaussian entries"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2511.21643"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2603.28457"},{"title":"Edge Universality for Inhomogeneous Random Matrices","url":"https://arxiv.org/html/2508.17838v2"},{"title":"Spectral Density and Eigenvector Nonorthogonality in Complex Symmetric Random Matrices","url":"https://arxiv.org/pdf/2511.21643"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2604.20215"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2508.17838"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2511.21643v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1908.00969v1"},{"title":"Spectral Density and Eigenvector Nonorthogonality in Complex Symmetric Random Matrices","url":"https://arxiv.org/html/2511.21643v1"},{"title":"Interpolating non-Hermitian universality classes A and AI$^\\dagger$: eigenvalue density and transition regime","url":"https://arxiv.org/pdf/2606.03447"}]

The search found no github.io or zenodo pages, and no proven edge universality theorem for complex symmetric matrices with non-Gaussian entries. The closest hits are:

- **Akemann, Fyodorov, Savin (arXiv:2511.21643)**: exact results for complex symmetric (class AI†) Gaussian matrices. They performed numerical tests using a non-Gaussian ensemble, choosing complex symmetric random matrices with Bernoulli distributed entries. This is numerical evidence, not a theorem. The paper also notes that such a distinct edge behavior is thus the first clear manifestation of the different universality class of complex symmetric matrices.
- **arXiv:2606.03447**: To support this conjecture, we numerically generate matrices using two different non-Gaussian entry distributions, including Bernoulli and uniform, to test an interpolating edge density between the complex Ginibre and complex symmetric classes. This is also numerical support.
- **Edge Universality for Inhomogeneous Random Matrices (arXiv:2508.17838) and Part II (arXiv:2604.20215)**: rigorous, but for GOE/GUE-type Wigner-like Hermitian or real symmetric matrices with independent entries, not complex symmetric ones. Part II addresses critical statistics and Markov chain comparison.

So for a rigorous non-Gaussian edge result in the complex symmetric class, you may need to look further, since these hits are numerical or adjacent. The search tool may also not index github.io or zenodo well, so a direct search on those sites or on arXiv's math-ph and math.PR listings could help.


````

### TOOL RESULT  2026-12-26T08:48:08

````
Web search results for query: "universality of edge statistics non-Hermitian random matrices with correlated entries local law Hermitization cusp "transpose" correlated elliptic edge theorem 2026 arXiv"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1908.00969v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2603.28457"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2605.25736"},{"title":"Reuse & Permissions","url":"https://journals.aps.org/pre/abstract/10.1103/xtk6-6c34"},{"title":"xtk6 6c34","url":"https://journals.aps.org/pre/pdf/10.1103/xtk6-6c34"},{"title":"export.arxiv.org","url":"https://export.arxiv.org/pdf/2409.17030"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1908.00969v2"},{"title":"Edge universality for non-Hermitian random matrices","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7906960/"},{"title":"Random matrices: Universality of local spectral statistics of non-Hermitian matrices","url":"https://arxiv.org/pdf/1206.1893"},{"title":"CLT for LES of correlated Non-Hermitian Random Matrices","url":"https://arxiv.org/pdf/2503.22542"}]

I found no paper that matches the full combination of correlated entries, non-Hermitian edge universality, Hermitization, cusps, and 2026. The closest results are:

- **Marquis (2026, Phys. Rev. E):** Published 12 June, 2026. It studies non-Hermitian real random matrices whose entries exhibit long-range correlations decaying as |r−r'|^(-α), and it is a physics paper rather than an edge-universality proof.
- **Akemann et al. (arXiv:2603.28457, March 2026):** on three non-Hermitian random matrix universality classes of complex edge statistics. It is about edge classes, not correlated entries.
- **Cipolloni, Erdős, Ji:** for general large non–Hermitian random matrices X and deterministic normal deformations A, they prove that the local eigenvalue statistics of A+X close to the critical edge points of its spectrum are universal. This uses i.i.d. entries, and it applies Girko's Hermitization formula.
- **Cipolloni, Erdős, Schröder (2019/2020):** edge universality for i.i.d. entries, showing the edge statistics coincide with those of the Ginibre ensemble.
- **Rani (arXiv:2503.22542):** a CLT for linear eigenvalue statistics of correlated non-Hermitian random matrices. Its references include Alt–Erdős–Krüger–Schröder on band rigidity and edge universality for correlated (Hermitian) random matrices.

A proof of edge universality for non-Hermitian matrices with correlated entries, including any cusp or transpose-related result, may not exist yet or may not be indexed. A search of arXiv listings or Google Scholar for the 2026 period would be the next step.


````

### TOOL RESULT  2026-12-26T08:48:08

````
Web search results for query: "edge universality complex symmetric random matrices AI† non-Hermitian proof general entries Green function comparison"

Links: [{"title":"Interpolating non-Hermitian universality classes A and AI$^\\dagger$: eigenvalue density and transition regime","url":"https://arxiv.org/pdf/2606.03447"},{"title":"(PDF) Edge universality for non-Hermitian random matrices","url":"https://www.researchgate.net/publication/345491793_Edge_universality_for_non-Hermitian_random_matrices"},{"title":"[1908.00969] Edge Universality for non-Hermitian Random Matrices","url":"https://arxiv.org/abs/1908.00969"},{"title":"arXiv:1908.00969v3 [math.PR] 9 Sep 2020 EDGE UNIVERSALITY FOR NON-HERMITIAN","url":"https://arxiv.org/pdf/1908.00969"},{"title":"Bulk Universality for Complex non-Hermitian Matrices with Independent and Identically Distributed Entries","url":"https://arxiv.org/pdf/2310.11429"},{"title":"Bulk universality for complex eigenvalues of real non-symmetric random matrices with i.i.d. entries","url":"https://arxiv.org/pdf/2402.10197"},{"title":"On the spectral edge of non-Hermitian random matrices","url":"https://www.researchgate.net/publication/397607412_On_the_spectral_edge_of_non-Hermitian_random_matrices"},{"title":"Edge universality for non-Hermitian random matrices","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7906960/"},{"title":"Complex symmetric, self-dual, and Ginibre random matrices: analytical results for three classes of bulk and edge statistics - IOPscience","url":"https://iopscience.iop.org/article/10.1088/1751-8121/adbd9d"},{"title":"Edge universality for non-Hermitian random matrices","url":"https://research-explorer.ista.ac.at/record/8601"}]

The search didn't turn up a proof of edge universality for the complex symmetric (AI†) class with general entries. It did surface related work:

- **Class A (general i.i.d. non-Hermitian):** Cipolloni, Erdős and Schröder proved that the local eigenvalue statistics near the spectral edge match the Ginibre ensemble for general i.i.d. centred entries, including non-Gaussian ones. The paper's arXiv abstract is at arXiv:1908.00969, and the paper removes an earlier four-moment condition (arXiv v3). Their method avoids the Dyson Brownian motion approach, and the abstract notes that the edge result is the non-Hermitian analogue of Tracy–Widom universality.
- **AI† (complex symmetric), Gaussian case:** Päßler and coauthors computed expectations of characteristic polynomial pairs for the Ginibre, complex symmetric and complex self-dual ensembles, and derived edge and bulk results for classes AI† and AII† (IOPscience, J. Phys. A). This work uses Gaussian entries, not general ones.
- **Recent AI† work:** Savin (arXiv:2511.21643, 2025) covers spectral density and eigenvector nonorthogonality in complex symmetric matrices. A 2026 preprint (arXiv:2606.03447) studies interpolation between classes A and AI† for eigenvalue density and the transition regime. I haven't checked either paper's content beyond the reference lists returned.

So the general-entry edge universality proof is established for class A, while the AI† case appears to be covered only for Gaussian entries in what I found. I didn't run a search targeting the AI† general-entry Green function comparison directly. The 2026 preprint or Savin's paper would be the next places to check.


````

### TOOL RESULT  2026-12-26T08:48:08

````
Web search results for query: "local law non-Hermitian random matrix proof by characteristics Hamilton-Jacobi equation in log|z| log determinant Hermitization spectral edge"

Links: [{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2405.05045"},{"title":"Random matrices: Universality of local spectral statistics of non-Hermitian matrices","url":"https://arxiv.org/pdf/1206.1893"},{"title":"Optimal Delocalization for Non–Hermitian Eigenvectors","url":"https://arxiv.org/html/2509.15189v1"},{"title":"13 AOP876","url":"https://projecteuclid.org/journals/annals-of-probability/volume-43/issue-2/Random-matrices--Universality-of-local-spectral-statistics-of-non/10.1214/13-AOP876.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1708.06950"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2310.11429v3"},{"title":"export.arxiv.org","url":"https://export.arxiv.org/pdf/2409.17030"},{"title":"Local Circular Law for Random Matrices","url":"https://arxiv.org/pdf/1206.1449"},{"title":"Maximum of the Characteristic Polynomial of I.I.D. Matrices","url":"https://arxiv.org/pdf/2405.05045"},{"title":"Functional CLT for non-Hermitian random matrices","url":"https://arxiv.org/pdf/2112.11382"}]

The search didn't turn up a paper that explicitly frames the argument as a Hamilton-Jacobi equation for the log-determinant, but it did find closely related work.

- **Closest match (2025 optimal delocalization paper):** It proves a local law on logarithmic scales for non-Hermitian matrices, using the Hermitization and a dynamical approach based on Dyson Brownian motion. It leverages the method of characteristics, which was first introduced in an earlier work on edge universality for deformed Hermitian matrices. The authors note that the spectral edge adds difficulty because both the η and z parameters change as the time parameter changes along the characteristics. To handle this, they track the resolvent along the characteristics in three separate stages.
- **Log-determinant motivation (Tao–Vu, Annals of Probability):** For non-Hermitian instability reasons, the log-determinants log|det(M_n − z0)| are used in place of the Stieltjes transform, so that Girko's Hermitization method can be applied.
- **Hermitization identity:** Girko's Hermitization formula states that log|det(X−z)| equals one half of log|det H^z|, where H^z is the Hermitized matrix. The resolvent of H^z is linked to the log-determinant through an integral over the imaginary parameter η, as in Gaussian-divisible universality work (arXiv 2310.11429).
- **Characteristic polynomial fluctuations:** A 2024 paper on the maximum of the characteristic polynomial of i.i.d. matrices studies the log-characteristic polynomial and its logarithmically correlated covariance structure, and notes that the methods from earlier works do not apply directly to general non-Hermitian ensembles.

For the exact Hamilton-Jacobi framing, the 2025 delocalization paper (arXiv 2509.15189) is the most promising lead to check next.


````

## ASSISTANT  2026-12-26T08:48:12

No competing proof turned up, and the public issue list is still empty. I'm opening the two closest hits to state the comparison accurately, and repeating the Zenodo search.

### TOOL CALL Bash  2026-12-26T08:48:17

````
command:
cd /WORK; T=/TOOLS/read_paper.py
(python3 -I $T 2509.15189 | sed -n 1,14p | cut -c1-1500; python3 -I $T 2509.15189 --grep "characteristic" | cut -c1-420 | head -14) &
(python3 -I $T 2603.28457 | sed -n 1,12p | cut -c1-1600) & 
(python3 -I $T 2404.17512 --grep "same edge statistics" | cut -c1-900 | head -3; python3 -I $T 1908.00969 --grep "Theorem 1" | cut -c1-600 | head -6) &
wait
mkdir -p dl/zen; i=0
for q in '"complex symmetric" AND "random matrices" AND edge' '"complex symmetric" AND universality' '"non-Hermitian" AND "edge universality"' '"PC-15239" OR "PC-015239"' '"AI dagger" AND universality'; do i=$((i+1)); curl -s -m 30 -A 'Mozilla/5.0 (compatible; generic-research-client)' -G 'https://zenodo.org/api/records' --data-urlencode "q=$q" -d size=15 -d sort=mostrecent -o dl/zen/$i.json & done; wait
python3 -I - dl/zen <<'E'
import json,sys,glob
for f in sorted(glob.glob(sys.argv[1]+"/*.json")):
    try: d=json.load(open(f))["hits"]
    except Exception as e: print(f,"error",e); continue
    print(f,d["total"]); [print("   ",h["created"][:10],h["metadata"]["title"][:110]) for h in d["hits"][:8]]
E
````

### TOOL CALL WebSearch  2026-12-26T08:48:17

````
query:
December 2026 arXiv "complex symmetric" random matrices edge universality proof conjecture Akemann Fyodorov Savin class AI dagger rigorous

mode:
extended
````

### TOOL RESULT  2026-12-26T08:48:19

````
502: the stronger self-contained version of GFT with two moments matching still works showing that $X$ with general non-Gaussian correlated entries has the same edge statistics as a Gaussian matrix with the same correlations.
cache file: /PAPERS/2603.28457.txt (1818 lines)
# Three non-Hermitian random matrix universality classes of complex edge statistics: Spacing ratios and distributions

arXiv:2603.28457 (fetched 2026-12-25)

## Abstract

The conjectured three generic local bulk statistics amongst all non-Hermitian random matrix symmetry classes have recently been extended to three generic local edge statistics. We study analytically and numerically complex spacing ratios and nearest-neighbour (NN) spacing distributions that characterise such local statistics. We choose the three simplest representatives of these universality classes, given by the Gaussian ensembles of complex Ginibre, complex symmetric and complex self-dual matrices, denoted by class A, AI$^†$ and AII$^†$. In the first part, we analytically study the complex spacing ratio in class A, at finite matrix size $N$. Introducing a conditional point process, we simplify existing expressions and show why an uncontrolled approximation introduced earlier converges well in the large-$N$ limit in the bulk. When specifying to the elliptic Ginibre ensemble, we present a parameter-dependent $N=3$ surmise for the complex spacing ratio, interpolating to that of the Gaussian unitary ensemble (GUE), where such a surmise is very accurate. In the second numerical part, we compare complex spacing ratios, its moments, and NN spacing distributions for all three ensembles with that of uncorrelated points, the two-dimensional (2D) Poisson process, both in the bulk and at the edge. The varying degree of repulsion within these different edge universality classes can be well understood in terms of an effective 2D Coulomb gas description, at different values of inverse temperature $\beta$. We find indications that the complex spacing ratio does not fully unfold the l

Full text source: arxiv html

section headings:
  275: ###### Theorem 1 (Edge universality) .
  288: For the proof of Theorem 1 it is essential to study the linearized $2n\times 2n$ matrix $H^{z}$ defined in ( 1 ) with eigenvalues $\lambda_{1}^{z}\leq\dots\leq\lambda_{2n}^{z}$ and resolvent $G(w)=G^{z}(w):=(H^{z}-w)^{-1}$. We note that the block structure of $H^{z}$ induces a spectrum symmetric aro
  326: For the application of Proposition 1 towards the proof of Theorem 1 the special case of $R$ being the identity matrix, and $\bm{x},\bm{y}$ being either the standard basis vectors, or the vectors $\bm{1}_{\pm}$ of zeros and ones defined later in ( 58 ).
  349: We remark that the precise asymptotics of ( 15 ) are of no importance for the proof of Theorem 1 . Instead it would be sufficient to establish that for any $\epsilon>0$ there exists $\delta>0$ such that we have $\E\lvert\{i\nonscript\>|\allowbreak\nonscript\>\mathopen{}\lvert\lambda_{i}^{z}\rvert\le
  351: The paper is organized as follows: In Section 3 we will prove Proposition 2 by a Green function comparison argument, using the analogous bound for the Gaussian case, as recently obtained in [ 18 ] . In Section 4 we will then present the proof of our main result, Theorem 1 , which follows from combin
  525: In this section we prove our main edge universality result, as stated in Theorem 1 .
cache file: /PAPERS/2509.15189.txt (1617 lines)
# Optimal Delocalization for Non--Hermitian Eigenvectors

arXiv:2509.15189 (fetched 2026-12-26)

## Abstract

We prove an optimal order delocalization estimate for the eigenvectors of general $N \times N$ non-Hermitian matrices $X$: $\| {\bf v } \|_\infty \leq C \sqrt{\frac{\log N}{N}}$ with very high probability, for any right or left eigenvector ${\bf v}$ of $X$. This improves upon the previous tightest bound of Rudelson and Vershynin [ arXiv:1306.2887 ] of $\mathcal{O}( ( \log N)^{9/2}N^{-1/2})$, 
[... 5782 more characters cut ...]
````

### TOOL RESULT  2026-12-26T08:48:25

````
Web search results for query: "December 2026 arXiv "complex symmetric" random matrices edge universality proof conjecture Akemann Fyodorov Savin class AI dagger rigorous"

Links: [{"title":"Cusp Universality for Correlated Random Matrices","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12402049/"},{"title":"Correlated random matrices: Band rigidity and edge universality","url":"https://research-explorer.ista.ac.at/record/6184"},{"title":"Fluctuations in the spectrum of random matrices","url":"https://research-explorer.ista.ac.at/download/9022/9043/thesis.pdf"},{"title":"arXiv:1908.00969v3 [math.PR] 9 Sep 2020 EDGE UNIVERSALITY FOR NON-HERMITIAN","url":"https://arxiv.org/pdf/1908.00969"},{"title":"Universality of local spectral statistics of random matrices","url":"https://arxiv.org/pdf/1106.4986"},{"title":"Edge Universality for Inhomogeneous Random Matrices","url":"https://arxiv.org/html/2508.17838"},{"title":"Complex symmetric, self-dual, and Ginibre random matrices:","url":"https://arxiv.org/pdf/2410.21032"},{"title":"Correlated Random Matrices: Band Rigidity and Edge Universality","url":"https://arxiv.org/html/1804.07744"},{"title":"A NECESSARY AND SUFFICIENT CONDITION FOR EDGE UNIVERSALITY OF WIGNER MATRICES 1","url":"https://archive.ymsc.tsinghua.edu.cn/pacm_download/46/401-A_Necessary_and_Sufficient_Condition_for_Edge_Univ.pdf"}]

I ran one search and did not find a December 2026 arXiv paper proving edge universality for complex symmetric random matrices. The results point to a gap rather than a proof.

- **The conjecture is still open in the cited source.** An arXiv paper on complex symmetric, self-dual, and Ginibre ensembles (2410.21032) says the universality classes for these ensembles are conjectured from numerics and symmetry arguments, and it poses analytic proof as an open question. They are conjectured to be universal based on numerics and symmetry arguments. Its authors also ask whether universality can be proven analytically in these two cases.
- **Adjacent results exist for other classes.** Edge universality is established for real symmetric or complex Hermitian Wigner-type matrices with correlated entries (arXiv 1804.07744, Band Rigidity and Edge Universality), and for non-Hermitian i.i.d. matrices, where the edge universality is proven for any n × n random matrix X with centred i.i.d. entries (arXiv 1908.00969). Neither covers complex symmetric matrices directly.
- **Caveat on the query.** I could not confirm any Akemann, Fyodorov, or Savin paper in these results, and the search index did not show anything dated December 2026. If such a preprint exists, it would need a separate search to locate.


````

### TOOL CALL Bash  2026-12-26T08:48:38

````
command:
cd /WORK; T=/TOOLS/read_paper.py
python3 -I $T 2410.06813 | sed -n 1,12p | cut -c1-1200; python3 -I $T 2410.06813 --grep "latness\|ullness\|non-Hermitian" | cut -c1-500 | head -14
sed -n 495,506p /PAPERS/2404.17512.txt | cut -c1-1200
sed -n 275,287p /PAPERS/1908.00969.txt | cut -c1-900
grep -a -n "conjecture that Eqs" -A4 dl/a/2606.txt | head
````

### TOOL RESULT  2026-12-26T08:48:38

````
cache file: /PAPERS/2410.06813.txt (3085 lines)
# Cusp Universality for Correlated Random Matrices

arXiv:2410.06813 (fetched 2026-12-26)

## Abstract

For correlated real symmetric or complex Hermitian random matrices, we prove that the local eigenvalue statistics at any cusp singularity are universal. Since the density of states typically exhibits only square root edge or cubic root cusp singularities, our result completes the proof of the Wigner-Dyson-Mehta universality conjecture in all spectral regimes for a very general class of random matrices. Previously only the bulk and the edge universality were established in this generality [ arXiv:1804.07744 ], while cusp universality was proven only for Wigner-type matrices with independent entries [ arXiv:1809.03971 , arXiv:1811.04055 ]. As our main technical input, we prove an optimal local law at the cusp using the Zigzag strategy, a recursive tandem of the characteristic flow method and a Green function comparison argument. Moreover, our proof of the optimal local law holds uniformly in the spectrum, thus also re-establishing universality of the local eigenvalue statistics in the previously studied bulk [ arXiv:1705.10661 ] and edge [ arXiv:1804.07744 ] regimes.

Full text source: arxiv html

section headings:

In fact, modulo some technicalities (see footnotes), a similar argument
is expected to work for a much larger class of ensembles, in particular for matrices
with correlated entries 8 8
8

When $X$ has correlated entries we expect that
the stronger self-contained version of GFT with two moments matching still works showing that $X$ with general non-Gaussian correlated entries has the same edge statistics as a Gaussian matrix with the same correlations.
The latter then can be decomposed as in ( 2.14 ) and the second step of the argument above would complete the proof.
(e.g. for the non–Hermitian counterpart of [ 48 , Assumptions (A)–(F)] , as considered in
[ 10 ] ), and even more generally for matrices of the form $A+X$, with $X$ correlated
and $A$ being a deterministic
###### Theorem 1 (Edge universality) .

Let $X$ be an i.i.d. $n\times n$ matrix, whose entries satisfy Assumption (A) .
Then, for any fixed integer $k\geq 1$, and complex spectral parameters $z_{1},\dots,z_{k}$ such that $\lvert z_{j}\rvert^{2}=1$, $j=1,\dots,k$, and for any compactly supported smooth function $F\colon\mathbf{C}^{k}\to\mathbf{C}$, we have the bound

(8)

$\int_{\mathbf{C}^{k}}F({\bf w})\left[p_{k}^{(n)}\left({\bf z}+\frac{{\bf w}}{\sqrt{n}}\right)-p_{{\bf z}}^{(\infty,\mathrm{Gin}(\mathbf{F}))}({\bf w})\right]\,\operatorname{d}\!{}{\bf w}=\mathcal{O}(n^{-c}),$

where the constant in $\mathcal{O}(\cdot)$ may depend on $k$ and the $C^{2k+1}$ norm of $F$, and $c>0$ is a small constant depending on $k$.

### 2.1. Proof strategy

459:             and mathematical proofs [11, 24, 33, 41]. To this end, we conjecture that Eqs. (2.21) and (2.23) hold universally for
460-             strongly and weakly asymmetric non-Gaussian matrices X           generated according to Eq. (1.1), providing that such
461-                                                                           N
462-             matrices satisfy the correlation structure in Eq. (2.12).
463-                To support this conjecture, we numerically generate matrices using two different non-Gaussian entry distributions
````

## ASSISTANT  2026-12-26T08:48:41

Neither covers this case, since 2410.06813 concerns eigenvalues of Hermitian matrices. Now the remaining deliverables.

### TOOL CALL Bash  2026-12-26T08:49:04

````
command:
cd /WORK; cp runs/t1.py out/src/lemma_scales.py; cp runs/hs.py out/src/h_spread.py; cp runs/t1.log out/runs/lemma_scales.txt
cat > runs/fix3.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
a="and the removal of extremely small singular values by a subharmonicity argument (Section 5)."
assert s.count(a)==1
s=s.replace(a,a+" Characteristics are a known tool for local laws. For instance arXiv 2509.15189, Section 3, uses them for independent entries at the edge, along a stochastic flow of the matrix. Here the matrix is fixed and only $z$ and $\\eta$ move. Cusp universality for correlated Hermitian matrices (arXiv 2410.06813) concerns eigenvalues of Hermitian matrices and says nothing about the eigenvalues of $X$.")
open(p,"w").write(s)
E
python3 -I runs/fix3.py out/proof.md
cat > out/README.md <<'E'
# Edge universality of the mean eigenvalue density for complex symmetric matrices

**Answer to the question: yes.** Let X = X^T have independent centered entries on and above the diagonal, a common off-diagonal law with E|X_ab|^2 = 1/N and E X_ab^2 = 0, a common diagonal law with variance O(1/N), and all moments of sqrt(N) X_ab bounded. Discrete laws are allowed, for example real and imaginary parts that are independent symmetric Bernoulli variables. For every point z0 on the unit circle, the mean eigenvalue measure rescaled by z -> sqrt(N)(conj(z0) z - 1) converges locally (against continuous test functions with compact support) to the AI-dagger profile

(1/pi) Theta(2 Re w) d^2w, with Theta(s) = (1/4) erfc(s/sqrt2) + (1/(2 sqrt2)) erfc(-s/2) [exp(-s^2/4) - sqrt(pi/2) (s/2) exp(s^2/4) erfc(s/sqrt2)].

For test functions in C_c^2 the difference to the Gaussian ensemble is at most C N^(-1/16+xi) for every xi > 0, uniformly in z0.

## Claims

1. **Universality.** The difference between X and the Gaussian ensemble is O(N^(-1/16+xi)) for every f in C_c^2 (Theorem 1).
2. **Limit.** The limit is (1/pi) Theta(2 Re w) (Theorem 2). This uses the exact Gaussian density of Akemann, Fyodorov and Savin.
3. **Exact equation.** With h = log det(Y*Y + eta^2), Y = X - z, t = (eta/N) Tr (Y*Y + eta^2)^(-1), one has z d_z h = N(1 - eta t - t^2 - Q) with an explicit fluctuation term Q (Lemma 1.2). The covariance operator is computed in Lemma 2.1.
4. **Local law at the edge.** |t - t*| < N^xi/(N eta) for 1 - K N^(-1/2) <= |z| <= 10 and N^(-3/4) <= eta <= 50, with very high probability (Proposition 4.1).
5. **Small singular values.** Averaged over a window of size N^(-1/2) at the edge, P(s_min(X-z) <= eta) <= N^xi (N^(3/4) eta)^2 for N^(-1) <= eta <= N^(-3/4), and at eta = N^(-1.05) it is at most N^(-0.6+xi). Discrete laws are included (Proposition 6.2).

All five are proved in `proof.md`. The program checks the exact parts of the argument and tests the statements on random matrices. It does not replace the proof.

## How the proof works

Claim 3 is a Hamilton-Jacobi equation for h in the variables log|z| and eta. Its characteristics run outward from the edge to |z| = 10, where everything is explicit. This gives claim 4. Integrating the same equation over a small window in z gives claim 5. Extremely small singular values are handled with subharmonicity of log|det(X - z)|, so no least singular value theorem for discrete matrices is needed. Girko's formula and a Green function comparison finish the proof.

## Reproduce

`python3 -I verify.py` from this folder (numpy, scipy, sympy, mpmath stack, about 70 seconds on one core). The output is in `check_output.txt`. Each check has a negative control.
Further runs: `runs/edge_LAW_N.txt` (edge densities at N = 200 and 800, columns are six bins of sqrt(N)(|lambda|-1) from -1.5 to 1.5, then the sums of cos 3 theta and cos 4 theta, with standard errors), `runs/lemma_scales.txt`, `runs/h_spread.txt`. Programs are in `src/`.

## What is imported

- Erdős, Krüger, Schröder, arXiv 1705.10661: Theorem 4.1 (bound on the error matrix, no flatness assumption) and Corollary 2.3 (norm bound).
- Akemann, Fyodorov, Savin, arXiv 2511.21643, eq. (9): exact Gaussian density. Used only to identify the limit in claim 2.

## Closest earlier result, and what stays open

Cipolloni, Erdős and Schröder, arXiv 1908.00969, Theorem 1, prove edge universality for independent identically distributed entries without symmetry. The limit there is the Ginibre one. For complex symmetric matrices with general entries universality was a published conjecture (arXiv 2606.03447, Section 2.3), and arXiv 2404.17512, footnote 8, states an expectation for correlated entries without proof.
Open: correlation functions of two or more eigenvalues, laws without all moments, the optimal rate (simulations suggest N^(-1/2)), and the interpolating ensembles of arXiv 2606.03447.
E
cat >> out/sources.md <<'E'

Opened or reopened on 2026-12-26 for the proof:
- https://arxiv.org/abs/1705.10661 : Sections 2.1 to 2.6, Theorem 4.1, Remarks 4.2 and 4.3, Corollary 2.3, Example 2.13, Appendix C. The only probabilistic input of the proof.
- https://arxiv.org/abs/2511.21643 : eq. (6) to (13) and the End Matter. Exact finite N density (9), limit (12), (13).
- https://arxiv.org/abs/1908.00969 : Theorem 1. Closest earlier result.
- https://arxiv.org/abs/2404.17512 : Section 2.2.1, footnote 8.
- https://arxiv.org/abs/2606.03447 : Section 2.3, the conjecture.
- https://arxiv.org/abs/2509.15189 : abstract, Sections 1.1 and 3. Characteristics for a local law with independent entries, along a stochastic matrix flow.
- https://arxiv.org/abs/2410.06813 : abstract. Cusp universality for correlated Hermitian matrices.
- https://arxiv.org/abs/2603.28457 : abstract. Numerics and Gaussian ensembles for the three classes, universality called conjectured.
The least singular value theorem of arXiv 1102.1476 is not used in the proof.
E
cat >> out/log.md <<'E'
- 2026-12-26 08:21 UTC. Start. Public issue search: no issue on this problem.
- 2026-12-26 08:25 to 08:35 UTC. New idea: the trace identity is a Hamilton-Jacobi equation in log|z| and eta. Its characteristics give the edge local law. The same equation gives the bound on small singular values for general laws. Subharmonicity removes the need for a least singular value theorem. Checked that Theorem 4.1 of arXiv 1705.10661 needs no flatness.
- 2026-12-26 08:35 UTC. Tested the scales of all lemmas for Gaussian and two skewed discrete laws, N = 100 to 1000. All as predicted (runs/lemma_scales.txt).
- 2026-12-26 08:41 UTC. Edge density for four laws at N = 200 and 800. All approach the limit profile (runs/edge_*.txt). First full version of the proof.
- 2026-12-26 08:44 UTC. Line by line check of the proof. Corrected the induction range and the case of a large control parameter in Proposition 2.5, a lost factor N^xi in Step 2 of Proposition 4.1, and the wording of Lemma 5.1.
- 2026-12-26 08:46 UTC. First run of the checker. Claim 4 failed because of a guessed limit (12) for the largest spread of h - 2N log|z| (observed 13.5). A separate run from N = 50 to 1600 shows no growth with N (root mean square 6.8 to 7.9, runs/h_spread.txt). The check was replaced by a test of the growth from N = 100 to N = 400, with a negative control.
- 2026-12-26 08:48 UTC. All claims pass. Repeated the public issue search, five web searches and five Zenodo queries. No proof for complex symmetric matrices with general entries found.
E
date -u; grep -c "" out/proof.md; sed -n 84,100p out/proof.md | cut -c1-700
````

### TOOL RESULT  2026-12-26T08:49:04

````
Sat Dec 26 08:49:04 UTC 2026
266
(a) $|\langle x,G(z,w)y\rangle|\prec1$ for $w\in U(\eta)$ and deterministic unit vectors $x,y$.

(b) Let $\varrho$ be a deterministic number with $\eta+\frac1{N\eta}\le\varrho\le N$ and $t(z,\eta)\prec\varrho$. Then for deterministic unit $x,y$, and for $w\in U(\eta)$,
$$\mathrm{Im}\,G_{xx}(z,w)\prec\varrho,\qquad|\langle x,D_0y\rangle|\prec\sqrt{\frac{\varrho}{N\eta}},\qquad|Q(z,w)|\prec\frac{\varrho}{N\eta},\qquad|q(z,\eta)|\prec\frac{\varrho}{N\eta^2}.$$

(c) If $4\le r\le R_0$ then $|\langle D_0\rangle|+|\langle ZD_0\rangle|+|Q(z,i\eta)|\prec1/N$.

*Proof.* We first bound $TG$. Since $G$ is normal, $\|Gy\|^2=\|G^*y\|^2=\mathrm{Im}G_{yy}/\mathrm{Im}w$. Let $P_1,P_2$ be the block projections. By Lemma 2.1, $\langle x,TGy\rangle$ is the sum of $\frac1N\sum_i\langle P_iG^*P_ix,Gy\rangle$ and of terms with diagonal matrices with entries $O(\max|G_{jk}|/N)$. So
$$|\langle x,TGy\rangle|\le\frac{C\sup_{x'}\mathrm{Im}G_{x'x'}}{N\,\mathrm{Im}w}+\frac CN\max_{jk}|G_{jk}|\Big(\frac{\mathrm{Im}G_{yy}}{\mathrm{Im}w}\Big)^{1/2},\tag{2.1}$$
where $x'$ runs over the unit vectors in the directions $P_ix$ and $y$. For $B\in\{P_1,1,Z\}$,
$$|\langle BTG\rangle|\le\frac{C}{N^2}\|G\|_{HS}^2+\frac CN\max_{jk}|G_{jk}|^2\le\frac{C\,\mathrm{Im}\,m}{N\,\mathrm{Im}w}+\frac CN\max_{jk}|G_{jk}|^2 .\tag{2.2}$$

(a) For $\mathrm{Im}w\ge\frac78$ we have $\|G\|\le2$. Let $\gamma>0$ be small and suppose the claim holds for all $\eta'\ge\tilde\eta$. Let $\eta\in[\frac87N^{-\gamma}\tilde\eta,\tilde\eta]$, $w=E+iy\in U(\eta)$ and $w'=E+iN^\gamma y$. Then $|E|\le\eta/8$ and $y\ge\frac78\eta$. So $N^\gamma y\ge\tilde\eta$, and $w'\in U(N^\gamma y)$ because $|E|\le y/7\le N^\gamma y/8$ for large $N$. So the claim holds at $w'$ by assumption (or trivially if $N^\gamma y\ge1$). The function $y\mapsto y\,\mathrm{Im}G_{xx}(E+iy)$ is nondecreasing, and $|\partial_yG_{xy'}|\le\|G^*x\|\|Gy'\|=(\mathrm{Im}G_{xx}\mathrm{Im}G_{y'y'})^{1/2}/y$. Integrating from $y$ to $N^\gamma y$ gives $|G_{xy'}(w)|\le|G_{xy'}(w')|+N^

(b) By (a), $t\prec1$. So the hypothesis also holds with $\min(\varrho,1200)$ in place of $\varrho$, and this number is still at least $\eta+\frac1{N\eta}$. The conclusions become stronger. So we may assume $\varrho\le1200$. First let $w=i\eta$. Suppose $\varrho\le\Theta\le1200$ is deterministic with $\mathrm{Im}G_{xx}\prec\Theta$ for all deterministic unit $x$. This holds with $\Theta=1200$ by (a). By the Cauchy-Schwarz inequality for the positive matrix $\mathrm{Im}G$, $\|\mathrm{Im}G\|_q\le N^\varepsilon\Theta$ for all $q$, $\varepsilon$ and large $N$. By Theorem 2.2, (a) and (2.1), $|\langle x,D_0y\rangle|\prec\sqrt{\Theta/(N\eta)}+\Theta/(N\eta)\le C\sqrt{\Theta/(N\eta)}$, since $\Theta

(c) On the event $\|X\|\le3$ all $\sigma_i\ge1$, so $\mathrm{Im}G_{xx}(i\eta)\le\eta$. The complement has very small probability and $\mathrm{Im} G\le1/\eta$, so $\|\mathrm{Im}G\|_q\le C\eta$. Theorem 2.2 and (2.2) with $\mathrm{Im}m\le\eta$ give the claim. $\square$
````

### TOOL CALL Bash  2026-12-26T08:49:25

````
command:
cd /WORK; cat > runs/mk.py <<'E'
import json,sys
d={
[setup field],"claim":"full solution",
"title":"Yes: AI-dagger edge density is universal for complex symmetric matrices, Bernoulli included",
"open_part":"The whole question: does the mean eigenvalue measure, rescaled at an edge point exp(i theta), converge locally to the profile of the Gaussian complex symmetric ensemble for all light-tailed entry laws, discrete laws included. The answer is yes, with a complete proof.",
"builds_on":"None",
"result":"Let X be complex symmetric with independent centered entries on and above the diagonal, a common off-diagonal law with E|X_ab|^2 = 1/N and E X_ab^2 = 0, a common diagonal law with variance O(1/N), and all moments of sqrt(N) X_ab bounded. No density, symmetry or moment matching beyond this is assumed, so scaled Bernoulli real and imaginary parts are allowed. For every |z0| = 1 the mean eigenvalue measure pushed forward by z -> sqrt(N)(conj(z0) z - 1) converges against continuous test functions with compact support to (1/pi) Theta(2 Re w) d^2w, where Theta is the AI-dagger edge profile of Akemann, Fyodorov and Savin. For test functions in C_c^2 the difference to the Gaussian ensemble is at most $C N^{-1/16+\\xi}$ for every $\\xi>0$, uniformly in z0. The proof starts from an exact equation for log det((X-z)*(X-z) + eta^2), which is a Hamilton-Jacobi equation in log|z| and eta with a small fluctuation term. Its characteristics give an edge local law for symmetric X, and integrating it over a window in z bounds the small singular values of X - z for discrete laws too. A subharmonicity argument replaces any least singular value theorem, and a Green function comparison finishes the proof.",
"checker_note":"verify.py checks the exact identities in rational arithmetic, the characteristic calculus symbolically and the index counting of the comparison step by full enumeration. It also tests the local law, the singular value bound and the edge density on random matrices with three discrete laws, with negative controls (the Ginibre edge profile is rejected).",
"sources":[
"L. Erdős, T. Krüger, D. Schröder, Random matrices with slow correlation decay, https://arxiv.org/abs/1705.10661, Theorem 4.1, Corollary 2.3, Example 2.13 and Appendix C, the probabilistic input",
"G. Akemann, Y. V. Fyodorov, D. V. Savin, Spectral density and eigenvector nonorthogonality in complex symmetric random matrices, https://arxiv.org/abs/2511.21643, eq. (9), (12), (13), exact Gaussian density and limit profile",
"G. Cipolloni, L. Erdős, D. Schröder, Edge universality for non-Hermitian random matrices, https://arxiv.org/abs/1908.00969, Theorem 1, closest earlier result (independent identically distributed entries) and general strategy",
"arXiv 2606.03447, Interpolating non-Hermitian universality classes A and AI-dagger, https://arxiv.org/abs/2606.03447, Section 2.3, statement of the conjecture",
"arXiv 2404.17512, https://arxiv.org/abs/2404.17512, Section 2.2.1 and footnote 8, expected extension to correlated entries without proof",
"Optimal delocalization for non-Hermitian eigenvectors, https://arxiv.org/abs/2509.15189, abstract and Section 3, characteristics for a local law with independent entries",
"Cusp universality for correlated random matrices, https://arxiv.org/abs/2410.06813, abstract, Hermitian case only"],
"software":"Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0",
"notes":[
"Method: exact Hamilton-Jacobi equation for the log-determinant, characteristics in log|z|, subharmonicity, Girko formula, Green function comparison.",
"Hypotheses: independent entries up to symmetry, common off-diagonal law with E X^2 = 0, common diagonal law with variance O(1/N), all moments finite. Laws may depend on N.",
"Imported results: arXiv 1705.10661 (error matrix bound and norm bound) for universality, and arXiv 2511.21643, eq. (9), only to identify the limit.",
"Closest earlier result: arXiv 1908.00969, Theorem 1, for independent identically distributed entries without symmetry, with the Ginibre limit. New here: the symmetric class with its different limit, a local law by characteristics for a fixed matrix, and small singular value bounds for discrete symmetric laws without a least singular value theorem.",
"The simulations support the statements but are not part of the proof.",
"Open: correlation functions of two or more eigenvalues, laws without all moments, the optimal rate, and interpolating ensembles."],
[setup field]}
assert len(d["title"])<=110
for k,v in d.items():
    t=v if isinstance(v,str) else " ".join(v); assert ";" not in t,k; assert "\\," not in t and "\\\\" not in t,k
json.dump(d,open(sys.argv[1],"w"),indent=1,ensure_ascii=False)
E
python3 -I runs/mk.py out/summary.json
sed -i 's/(numpy, scipy, sympy, mpmath stack, about 70 seconds on one core)/(numpy, scipy and sympy, about 70 seconds on one core)/' out/README.md; sed -i 's/(numpy, scipy, sympy, mpmath)\./(numpy, scipy, sympy)./' out/verify.py
grep -n ";" out/*.md | head; grep -n -i "notes_plan\.md\|brief\|notes_literature\.md\|notes_review\.md\|list_issues\.py\|[setup file]" -r out | head; du -sh out; ls out out/src out/runs
(cd out; timeout 115 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep "CLAIM" check_output.txt | cut -c1-60)
python3 -I /TOOLS/list_issues.py PC-15239 | tail -3; rm -rf out/__pycache__ out/src/__pycache__
````

### TOOL CALL Bash  2026-12-26T08:49:26

````
command:
cd /WORK; sed -n 118,160p out/proof.md
````

### TOOL RESULT  2026-12-26T08:50:35

````
172K	out
out:
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/runs:
edge_bern_200.txt
edge_bern_800.txt
edge_gauss_200.txt
edge_gauss_800.txt
edge_skew2_200.txt
edge_skew2_800.txt
edge_skew_200.txt
edge_skew_800.txt
h_spread.txt
lemma_scales.txt

out/src:
__pycache__
edge_test.py
h_spread.py
laws.py
lemma_scales.py
exit 0
CLAIM 3: PASS  exact equation z d_z h = N(1 - eta t - t^2 - 
CLAIM 2: PASS  limit profile (1/pi)Theta(2 Re w) (Theorem 2)
CLAIM 4: PASS  edge local law |t - t*| < N^xi/(N eta) (Propo
CLAIM 5: PASS  small singular values at the edge, int N phi 
CLAIM 1: PASS  universality of the mean edge density (Theore
ALL CLAIMS PASS
0 issue(s) name PC-15239
````

### TOOL RESULT  2026-12-26T08:50:35

````
*Proof.* **Step 1. Paths.** Work on the event $\|X\|\le3$. Fix the angle, a start $(r_0,\eta_0)\in\mathcal D$ with $\eta_0\le50$, and $t_0=t(z,\eta_0)$ at $|z|=r_0$. Solve the characteristic equation of Lemma 1.3 from $s_0=\log r_0$ to $s_1=\log R_0$, and put $\sigma=s-s_0\in[0,\log(2R_0)]$. Since $t\le1/\eta$, $(\eta^2)'\le4+2\eta^2$, so $\eta(s)^2\le(\eta_0^2+2)(2R_0)^2$ and $\eta(s)\le1100$. As $\eta$ and $r$ increase, the path stays in $\mathcal D$. Lemma 1.3 gives
$$\Phi(s_0)=e^{-(s_1-s_0)}\Phi(s_1)-\int_{s_0}^{s_1}e^{-(s-s_0)}q\,(r^2-1+\tau^2+2t\tau)\,ds.\tag{4.1}$$
By (1.4) and Proposition 2.5(c), $|\Phi(s_1)|\prec1/N$.

*Assume* $t_0\ge\frac12t_*(r_0,\eta_0)$ and $J:=2R_0\int|q|ds\le t_0/10$. Integrating $t'=-t+q$ gives $|e^\sigma t(s)-t_0|\le J$, so $ct_0\le t(s)\le1.1t_0$. From $\eta'=2t+\eta$ we get
$$\eta_0+ct_0\sigma\le\eta(s)\le C(\eta_0+t_0\sigma).\tag{4.2}$$
Write $\kappa_0=r_0^2-1$ and $t_{*0},a_{*0},\rho_0$ for the values at the start. Since $r_0^2\ge\frac12$, $r(s)^2-1\ge\kappa_0+\sigma$, and also $r(s)^2-1\le\kappa_0+C\sigma$. By Lemma 3.1(c), $\eta_0\le Ct_{*0}\le Ct_0$. We claim
$$t_*(r(s),\eta(s))\le Ct_0,\qquad\rho(r(s),\eta(s))\le\frac{\eta(s)}{\eta_0}\rho_0 .\tag{4.3}$$
The second bound holds because $t_*(r,\eta)\le t_*(r_0,\eta)\le\frac\eta{\eta_0}t_{*0}$ by Lemma 3.1(b), and $\frac1{N\eta}\le\frac1{N\eta_0}$. For the first one, Lemma 3.1(e) and monotonicity in $t_*$ give $\eta_0\le Ct_0(\kappa_0^++t_0^2)$, so $\eta(s)\le C_1t_0(\kappa_0^++t_0^2+\sigma)$ by (4.2). If $\kappa_0\ge0$ and $\kappa_0+\sigma\ge t_0^2$, then $t_*\le\eta(s)/(\kappa_0+\sigma)\le2C_1t_0$. If $\kappa_0\ge0$ and $\kappa_0+\sigma<t_0^2$, then $\eta(s)\le2C_1t_0^3$ and $t_*\le C\eta(s)^{1/3}\le Ct_0$. If $\kappa_0<0$, then $|\kappa_0|\le C_2t_0^2$ by Lemma 3.1(d). For $\sigma\ge2C_2t_0^2$ we have $r(s)^2-1\ge\sigma/2$ and $t_*\le2\eta(s)/\sigma\le Ct_0$. For $\sigma<2C_2t_0^2$ we have $\eta(s)\le Ct_0^3$ and again $t_*\le Ct_0$.

By (4.2) and $\tau=t+\eta\le C(t_0+\eta_0+t_0\sigma)\le Ct_0$, the weight in (4.1) satisfies
$$|r^2-1+\tau^2+2t\tau|\le|\kappa_0|+C\sigma+Ct_0^2 .\tag{4.4}$$
Also $ds=d\eta/(2t+\eta)\le C\,d\eta/t_0$ and $\sigma\le C\eta(s)/t_0$.

**Step 2. Upper bound.** Suppose that $t\prec N^\kappa\rho$ on $\mathcal D$ for some $\kappa\ge0$. We show $t\prec N^{\kappa/2}\rho$ on $\mathcal D$. For $\eta\ge1$ this is clear, because $t\le1\le C\rho$. Let $\eta_0<1$ and $\xi>0$. By Proposition 2.5(b) with $\varrho=CN^\kappa\rho$ (which is at least $\eta+\frac1{N\eta}$ by Lemma 3.1(c)), with very high probability
$$|q|\le N^{\xi}N^\kappa\frac{\rho}{N\eta^2}\quad\text{on }\mathcal D.\tag{4.5}$$
Let $K'=N^{\kappa/2+2\xi}$ and suppose $t_0\ge K'\rho_0$. Then $t_0\ge2t_{*0}$. As long as $J\le t_0/10$ (with the integral up to the current point), (4.3) gives
$$J\le C\int N^{\xi+\kappa}\frac{\rho_0}{N\eta_0\,\eta}\,\frac{d\eta}{t_0}\le CN^{\xi+\kappa}\log N\,\frac{\rho_0}{N\eta_0t_0}\le CN^{\xi+\kappa}\log N\,\frac{\rho_0^2}{t_0}\le CN^{-3\xi}\log N\,t_0 .$$
So by continuity $J\le t_0/10$ holds up to $s_1$, with this better bound. The part of (4.1) with weight $|\kappa_0|+Ct_0^2$ is at most $CN^{-3\xi}\log N\,t_0(|\kappa_0|+t_0^2)$. For the part with weight $C\sigma$ use $\rho(r(s),\eta(s))\le C t_0$, which follows from (4.3) and $\frac1{N\eta}\le\rho_0\le t_0$. It is at most
$$C\int N^{\xi+\kappa}\frac{t_0}{N\eta^2}\cdot\frac{\eta}{t_0}\cdot\frac{d\eta}{t_0}\le CN^{\xi+\kappa}\log N\,\frac1{Nt_0}.$$
Here $\frac1N=\frac{1}{N\eta_0}\,t_{*0}a_{*0}\le\rho_0^2a_{*0}\le\frac{t_0^2}{K'^2}a_{*0}$ and $a_{*0}\le|\kappa_0|+Ct_0^2$. So this part is also at most $CN^{-3\xi}\log N\,t_0(|\kappa_0|+t_0^2)$. By Proposition 2.5(a) we may assume $t_0\le N^\xi$, so $|\Phi(s_1)|\le N^\xi/N\le CN^{\xi}\frac{t_0^2}{K'^2}(|\kappa_0|+t_0^2)\le CN^{-2\xi}t_0(|\kappa_0|+t_0^2)$. Altogether $|\Phi(s_0)|\le CN^{-2\xi}\log N\,t_0(|\kappa_0|+t_0^2)$. On the other hand, with $\tau_0=t_0+\eta_0$ and $\tau_{*0}=t_{*0}+\eta_0$,
$$\Phi(s_0)=t_0(\kappa_0+\tau_0^2)-t
[... 5052 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T08:51:13

````
command:
cd /WORK; grep -n "arxiv.org\|zenodo\|http" out/sources.md | cut -c1-330 | head -40; for a in 1705.10661 2511.21643 2606.03447 2404.17512 2509.15189 2410.06813 1908.00969; do echo "== $a"; python3 -I /TOOLS/read_paper.py $a 2>/dev/null | head -4 | cut -c1-200; done; grep -n mpmath out/*.md out/verify.py | head; sed -n 1,30p out/README.md | cut -c1-600
````

### TOOL CALL Bash  2026-12-26T08:51:14

````
command:
cd /WORK; sed -n 1,30p out/proof.md | cut -c1-900; python3 -I -c "
import json;p=json.load(open('input/problem.json'));print({k:str(v)[:1500] for k,v in p.items()})" | cut -c1-5000; tail -4 out/log.md | cut -c1-400
````

### TOOL RESULT  2026-12-26T08:51:14

````
2:- https://arxiv.org/abs/2511.21643 : Gaussian AI-dagger edge profile, eq. (12) and (13). Bernoulli numerics. Universality expected, not proved.
3:- https://arxiv.org/abs/2606.03447 : interpolating ensemble. Universality conjecture after Corollary 5, Section 2.3.
4:- https://arxiv.org/abs/2512.18717 : scattering resonances. Remark that its eq. (71) matches the AI-dagger edge law.
5:- https://arxiv.org/abs/2609.00164 : abstract and headings only. Exact joint densities for the Gaussian case.
6:- https://ems.press/content/serial-article-files/54363 : Oberwolfach report. States the edge universality conjecture for class AI-dagger.
7:- https://arxiv.org/abs/1908.00969 : edge universality for iid entries. Propositions 1 to 4, Lemmas 1, 2 and 5, Appendix A.
8:- https://arxiv.org/abs/1907.13631 : Theorem 5.2, local law for the Hermitization at the spectral edge.
9:- https://arxiv.org/abs/2102.03335 : local elliptic law. Theorem 5.1 and Remark 2.3, inside the spectrum only.
10:- https://arxiv.org/abs/1705.10661 : Theorem 4.1, error bounds for correlated matrices.
11:- https://arxiv.org/abs/1102.1476 : Theorem 1.5, least singular value of random symmetric matrices.
12:- https://arxiv.org/abs/1809.03971 : abstract only. Cusp local law for Wigner-type matrices.
13:- https://arxiv.org/abs/2603.28457 , https://arxiv.org/abs/2602.16878 : abstracts only. Not directly relevant.
14:- https://arxiv.org/abs/2404.17512 : Theorem 2.9 (edge universality for A + X with iid X), Section 2.2.1 and footnote 8 (expected extension to correlated entries, no proof).
15:- https://arxiv.org/abs/2410.21032 : closing questions. Asks for a proof of universality for classes AI-dagger and AII-dagger.
16:- https://arxiv.org/abs/2609.27971 : abstract and introduction. Strong convergence for transpose-correlated matrices, no local eigenvalue statistics.
17:- https://arxiv.org/abs/2611.40872 : keyword reading. Thesis with numerics for class AI-dagger, universality called conjectured.
18:- https://arxiv.org/abs/2609.00162 , https://arxiv.org/abs/2609.22079 , https://arxiv.org/abs/2503.22542 , https://arxiv.org/abs/2410.06813 , https://arxiv.org/abs/2609.11011 , https://arxiv.org/abs/2605.25736 : abstracts and headings only. None treats the edge of complex symmetric matrices with general entries.
21:- https://arxiv.org/abs/1705.10661 : Sections 2.1 to 2.6, Theorem 4.1, Remarks 4.2 and 4.3, Corollary 2.3, Example 2.13, Appendix C. The only probabilistic input of the proof.
22:- https://arxiv.org/abs/2511.21643 : eq. (6) to (13) and the End Matter. Exact finite N density (9), limit (12), (13).
23:- https://arxiv.org/abs/1908.00969 : Theorem 1. Closest earlier result.
24:- https://arxiv.org/abs/2404.17512 : Section 2.2.1, footnote 8.
25:- https://arxiv.org/abs/2606.03447 : Section 2.3, the conjecture.
26:- https://arxiv.org/abs/2509.15189 : abstract, Sections 1.1 and 3. Characteristics for a local law with independent entries, along a stochastic matrix flow.
27:- https://arxiv.org/abs/2410.06813 : abstract. Cusp universality for correlated Hermitian matrices.
28:- https://arxiv.org/abs/2603.28457 : abstract. Numerics and Gaussian ensembles for the three classes, universality called conjectured.
== 1705.10661
cache file: /PAPERS/1705.10661.txt (3016 lines)
# Random Matrices with Slow Correlation Decay

arXiv:1705.10661 (fetched 2026-12-25)
== 2511.21643
cache file: /PAPERS/2511.21643.txt (1101 lines)
# Spectral Density and Eigenvector Nonorthogonality in Complex Symmetric Random Matrices

arXiv:2511.21643 (fetched 2026-12-25)
== 2606.03447
== 2404.17512
cache file: /PAPERS/2404.17512.txt (4810 lines)
# On the spectral edge of non-Hermitian random matrices

arXiv:2404.17512 (fetched 2026-12-26)
== 2509.15189
cache file: /PAPERS/2509.15189.txt (1617 lines)
# Optimal Delocalization for Non--Hermitian Eigenvectors

arXiv:2509.15189 (fetched 2026-12-26)
== 2410.06813
cache file: /PAPERS/2410.068
[... 3426 more characters cut ...]
````

### TOOL RESULT  2026-12-26T08:51:14

````
# Edge universality of the mean eigenvalue density for complex symmetric matrices

## 0. Setting, result, conventions

**Model.** $X=X^T$ is $N\times N$. The entries $X_{ab}$, $a\le b$, are independent and centered. For $a<b$ they have a common law with $E|X_{ab}|^2=1/N$ and $E X_{ab}^2=0$. The diagonal entries have a common law with $E|X_{aa}|^2=v/N$ and $E X_{aa}^2=u/N$, where $v$ and $|u|\le v$ are bounded. All moments are finite: $E|\sqrt N X_{ab}|^p\le\mu_p$ for all $p$, with $\mu_p$ independent of $N$. No density, no symmetry of the law and no matching of third or fourth moments is assumed. The laws may depend on $N$. Eigenvalues are $\lambda_1,\dots,\lambda_N$.

The Gaussian reference $X^G$ has density proportional to $\exp(-N\mathrm{Tr}XX^*/2)$. It belongs to the model with $v=2$, $u=0$.

For $|z_0|=1$ and $f\in C_c^2(\mathbb C)$ put $f_{z_0}(z)=f(\sqrt N(\bar z_0z-1))$.

**Theorem 1.** For every $\xi>0$ there is $C$, depending on $\xi$, $f$ and the numbers $\mu_p$, such that for all $N$ and all $|z_0|=1$
$$\Big|E\sum_i f_{z_0}(\lambda_i(X))-E\sum_i f_{z_0}(\lambda_i(X^G))\Big|\le C N^{-1/16+\xi}.$$

**Theorem 2.** Let $\Theta(s)=\frac14\mathrm{erfc}(\frac s{\sqrt2})+\frac1{2\sqrt2}\mathrm{erfc}(-\frac s2)\big[e^{-s^2/4}-\sqrt{\tfrac\pi2}\,\tfrac s2e^{s^2/4}\mathrm{erfc}(\tfrac s{\sqrt2})\big]$. For every continuous $f$ with compact support
$$\lim_{N\to\infty}E\sum_if_{z_0}(\lambda_i(X))=\frac1\pi\int_{\mathbb C}f(w)\,\Theta(2\,\mathrm{Re}\,w)\,d^2w .$$

Theorem 1 is proved here. Theorem 2 is Theorem 1 together with the exact finite $N$ density of the Gaussian ensemble, which is due to Akemann, Fyodorov and Savin (arXiv 2511.21643, eq. (9)) and is quoted.

**Conventions.** $C,c>0$ are constants that may change from line to line. They depend only on the numbers $\mu_p$ and on fixed parameters. $N$ is large. An event has *very high probability* if its complement has probability at most $C_DN^{-D}$ for every $D$. For nonnegative $A,B$ (random or not) we write $A\prec B$ if for every $\xi>0$ the inequality $A\le N^\xi B$ has very high probability, uniformly in all parameters. If $A\le N^{C}$ always (or $E A^2\le N^C$) and $A\prec B$ with deterministic $B\ge N^{-C}$, then $EA\le N^{\xi}B$ for large $N$. We use this without comment. All random quantities below with $\eta\ge N^{-2}$ have such polynomial bounds. A bound $\prec$ that holds for each point of a parameter domain of polynomial size holds simultaneously on the domain if both sides are Lipschitz with polynomial constants. This follows from a union bound over a grid of spacing $N^{-C}$.

**Notation.** $Y=X-z$, $r=|z|$, $R_0=10$. $H=\begin{pmatrix}0&Y\\Y^*&0\end{pmatrix}=W-Z$ with $W=\begin{pmatrix}0&X\\X^*&0\end{pmatrix}$, $Z=\begin{pmatrix}0&z\\\bar z&0\end{pmatrix}$. $G=G(z,w)=(H-w)^{-1}$ for $\mathrm{Im}\,w>0$, with $N\times N$ blocks $G_{ij}$. Indices of the second block are written $\hat a=a+N$. We often take $w=i\eta$, $\eta>0$. The singular values of $Y$ are $\sigma_1,\dots,\sigma_N$, and the eigenvalues of $H$ are $\pm\sigma_i$. $R=(Y^*Y+\eta^2)^{-1}$, $\tilde R=(YY^*+\eta^2)^{-1}$,
$$h_\eta(z)=\log\det(Y^*Y+\eta^2)=\sum_i\log(\sigma_i^2+\eta^2),\quad h_0(z)=2\log|\det(X-z)|,\quad t(z,\eta)=\frac\eta N\mathrm{Tr}R=\frac1N\sum_i\frac{\eta}{\sigma_i^2+\eta^2},\quad\tau=t+\eta .$$
$\eta_1=N^{-3/4}$. $\langle A\rangle=\frac1{2N}\mathrm{Tr}A$ for $2N\times2N$ matrices.

## 1. Exact identities

**Lemma 1.1.** (a) $G_{11}=w(YY^*-w^2)^{-1}$, $G_{22}=w(Y^*Y-w^2)^{-1}$, $G_{12}=Y(Y^*Y-w^2)^{-1}$, $G_{21}=(Y^*Y-w^2)^{-1}Y^*$. (b) $G_{22}^T=G_{11}$. (c) With $m=m(z,w)=\frac1N\mathrm{Tr}G_{11}=\frac1N\mathrm{Tr}G_{22}$ we have $m(z,i\eta)=it(z,\eta)$. (d) $\eta\,t$ and $\eta\,\mathrm{Im}\,G_{xx}(i\eta)$ are nondecreasing in $\eta$, and $t/\eta$ is nonincreasing.

*Proof.* (a) $(H-w)(H+w)=H^2-w^2$ is block diagonal with blocks $YY^*-w^2$ and $Y^*Y-w^2$. (b) $Y^T=Y$, so $\bar Y=Y^*$ and $(Y^*Y)^T=Y^T\bar Y=YY^*$. (c) $YY^*$ and $Y^*Y$ have the same eigenvalues. (d) By the sp
[... 4459 more characters cut ...]
````

## ASSISTANT  2026-12-26T08:51:18

`summary.json` is in place and the checker passes. Before finalizing I'm rereading the rest of the proof once more, since nobody else has checked it.

### TOOL CALL Bash  2026-12-26T08:51:18

````
command:
cd /WORK; sed -n 160,266p out/proof.md
````

### TOOL RESULT  2026-12-26T08:51:18

````
Replace $t$ by $t_*$. By Proposition 4.1 the error is $\prec\int_{\eta_1}^L\frac{d\eta}{N\eta}+\frac1N\prec\frac1N$, and $|Q(\cdot,iL)|\prec\frac1N$ by Proposition 2.5(b). By Lemma 3.1(g) the form $t_*d\eta+(1-\eta t_*-t_*^2)ds$ is closed. So the result is $\int_{s_0}^{s_1}(1-\eta_1t_*-t_*^2)(s,\eta_1)ds$ up to an error $\prec\frac1N$. By Lemma 3.1(c), with $\kappa=r^2-1$, $\int t_*^2ds\le C\int_{-CN^{-1/2}}^{100}\min\big(\eta_1^{2/3},\eta_1^2/\kappa_+^2\big)d\kappa\le C(N^{-1/2}\eta_1^{2/3}+\eta_1^{4/3})\le C/N$, and $\eta_1\int t_*ds\le C\eta_1\cdot\eta_1^{1/3}\le C/N$. So $\ell(s_1,\eta_1)-\ell(s_0,\eta_1)=\log(R_0/|z|)+O_\prec(1/N)$. This is the first claim. The upper bound on $\mathsf v$ follows from $h_0\le h_{\eta_1}$. For $|z|\ge4$ all $\sigma_i\ge1$ on $\|X\|\le3$, so $h_{\eta_1}-h_0\le N\eta_1^2\le1$. $\square$

## 5. An $L^p$ bound for the log-determinant near the edge

**Lemma 5.1.** Let $v(z)=2\sum_{i=1}^N\log|z-\lambda_i|+g_0(z)$ with $g_0$ harmonic near the closed disc $\overline{D(\zeta,2\varrho)}$. Suppose $v\le A$ on this disc and $v(\zeta)\ge-A$, $A>0$. Then $\varrho^{-2}\int_{D(\zeta,\varrho)}|v|^pd^2z\le C_pA^p$ for every $p\ge1$.

*Proof.* We may take $\zeta=0$. Choose $\varrho'\in(\frac32\varrho,\frac74\varrho)$ with no $\lambda_i$ on $|z|=\varrho'$. For $|\lambda|<\varrho'$ let $B_\lambda(z)=\varrho'(z-\lambda)/(\varrho'^2-\bar\lambda z)$. Then $|B_\lambda|\le1$ on $D(0,\varrho')$ with equality on the boundary, and $v=2\sum_{|\lambda_i|<\varrho'}\log|B_{\lambda_i}|+g$ with $g$ harmonic on $D(0,\varrho')$. On the boundary $g=v\le A$, so $g\le A$. And $g(0)\ge v(0)\ge-A$. By Harnack's inequality for $A-g\ge0$, with constant $\frac{\varrho'+\varrho}{\varrho'-\varrho}\le5$, we have $A-g\le5\cdot2A$ on $D(0,\varrho)$. So $|g|\le9A$ there. Let $n'$ be the number of $\lambda_i$ in $D(0,\varrho')$. Jensen's formula on a circle $|z|=\varrho''$ with $\varrho''\in(\frac{15}8\varrho,2\varrho)$ gives $2n'\log(\varrho''/\varrho')\le A-v(0)\le2A$. As $\varrho''/\varrho'\ge\frac{15}{14}$, $n'\le CA$. For $|z|<\varrho$, $|\varrho'^2-\bar\lambda z|\le2\varrho'^2$, so $0\le-\log|B_\lambda(z)|\le\log\frac{2\varrho'}{|z-\lambda|}$, whose $L^p(D(0,\varrho))$ norm is at most $C_p\varrho^{2/p}$. Minkowski's inequality gives the claim. $\square$

Fix $f$ and choose $k_f$ such that $f$ is supported in $|w|\le k_f$. Let $0\le\phi_0\le1$ be smooth, $\phi_0=1$ on $|w|\le k_f$, $\phi_0=0$ for $|w|\ge2k_f$, and $\phi(z)=\phi_0(\sqrt N(\bar z_0z-1))$. Then
$$|\Delta f_{z_0}|\le CN\phi,\qquad\int N\phi\,d^2z\le C .\tag{5.1}$$

**Lemma 5.2.** For every $p\ge1$ and $\xi>0$, with very high probability $\int N\phi\,|\mathsf v|^p\,d^2z\le N^{p/2+\xi}$, provided $K$ is large enough, depending on $k_f$.

*Proof.* Let $d=N^{-1/2}$ and $z_1=5z_0$. The disc $D(z_1,4)$ lies in $1\le|z|\le9$. There $\mathsf v$ is subharmonic, since $\log|z|$ is harmonic away from $0$. By Corollary 4.3, $\mathsf v\le N^\xi$ on it and $\mathsf v(z_1)\ge-N^\xi$. The mean of $\mathsf v$ over a circle $|z-z_1|=\varrho\le4$ is at least $\mathsf v(z_1)$, so the mean of the negative part $\mathsf v^-$ over it is at most $2N^\xi$. Integrating over $4-3d\le\varrho\le4-d$ gives $\int\mathsf v^-d^2z\le CdN^\xi$ over this annulus. The annulus contains $D(z_0(1+2d),d)$. So this small disc contains a point $z_3$ with $\mathsf v(z_3)\ge-CN^\xi/d=-CN^{1/2+\xi}$. Let $\varrho=(2k_f+4)d$. Then $D(z_3,\varrho)$ contains the support of $\phi$, and $D(z_3,2\varrho)$ lies in $|z|\ge r_-$ if $K\ge4k_f+8$. Apply Lemma 5.1 on $D(z_3,2\varrho)$ with $A=CN^{1/2+\xi}$. $\square$

## 6. Small singular values, for discrete laws included

For $\eta>0$ let $\Pi(\eta)=\int N\phi(z)\,P(\sigma_{\min}(X-z)\le\eta)\,d^2z$. Let $\Gamma_\eta(z)=1+\max_{j,k\le2N}|G_{jk}(z,i\eta)|$ and $c_1=1/20$.

**Lemma 6.1.** For $N^{-1-c_1}\le\eta\le\eta_1$ and $z$ in the support of $\phi$,
$$-\mathrm{Re}\,EQ(z,i\eta)\le CN^{-1/2+\xi}E\,\Gamma_\eta^3+CN^{-1},\qquad|EQ(z,i\eta_1)|\le N^{-1/2+\xi}.$$

*Proof.* We have 
[... 16765 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T08:51:19

````
command:
cd /WORK; sed -n 31,117p out/proof.md
````

### TOOL RESULT  2026-12-26T08:51:19

````
Define
$$Q(z,w)=\frac1N\mathrm{Tr}XG_{21}(z,w)+m(z,w)^2 .$$

**Lemma 1.2 (basic equation).** At $w=i\eta$, with $\partial_z=\frac12(\partial_x-i\partial_y)$,
$$\partial_\eta h_\eta=2Nt,\qquad z\,\partial_zh_\eta=N\big(1-\eta t-t^2-Q(z,i\eta)\big).$$
Hence for $\ell=h_\eta/(2N)$ and $s=\log r$ at fixed angle
$$\partial_\eta\ell=t,\qquad \partial_s\ell=1-\eta t-t^2-\mathrm{Re}\,Q,\tag{1.1}$$
and the angular derivative is $\partial_\theta h_\eta=2N\,\mathrm{Im}\,Q$.

*Proof.* $\partial_\eta h_\eta=2\eta\mathrm{Tr}R$. Since $\partial_zY=-1$ and $\partial_zY^*=0$, $\partial_zh_\eta=\mathrm{Tr}R\,\partial_z(Y^*Y)=-\mathrm{Tr}RY^*=-\mathrm{Tr}G_{21}$. The $(1,1)$ block of $HG=1+wG$ is $YG_{21}=1+wG_{11}$. So $\frac1N\mathrm{Tr}XG_{21}=1+wm+\frac zN\mathrm{Tr}G_{21}$. At $w=i\eta$ this reads $Q+t^2=1-\eta t-\frac1Nz\partial_zh_\eta$. For real $h$, $r\partial_rh=2\mathrm{Re}\,z\partial_zh$ and $\partial_\theta h=-2\mathrm{Im}\,z\partial_zh$. $\square$

Equation (1.1) is a Hamilton-Jacobi equation for $\ell$ in the variables $(s,\eta)$ with a small error $Q$. Differentiating the second equation in $\eta$ and using the first one,
$$\partial_st+(2t+\eta)\,\partial_\eta t=-t+q,\qquad q(z,\eta)=-\partial_\eta\mathrm{Re}\,Q(z,i\eta).\tag{1.2}$$

**Lemma 1.3 (characteristics).** Fix the angle of $z$. Let $s\mapsto\eta(s)$ solve $\eta'=2t+\eta$, where $t=t(e^se^{i\theta},\eta(s))$. Along this curve, with $\Phi=t(r^2-1+\tau^2)-\eta$,
$$t'=-t+q,\qquad\tau'=\tau+q,\qquad\Phi'=\Phi+q\,(r^2-1+\tau^2+2t\tau).$$

*Proof.* The first equation is (1.2). Then $\tau'=-t+q+2t+\eta=\tau+q$. Write $\Phi=t(r^2+\tau^2)-\tau$. With $(r^2)'=2r^2$ we get $\Phi'=(-t+q)(r^2+\tau^2)+t(2r^2+2\tau^2+2\tau q)-\tau-q=t(r^2+\tau^2)-\tau+q(r^2+\tau^2+2t\tau-1)$. $\square$

Finally put $D_0=WG+mG$. Since $WG=(H+Z)G=1+wG+ZG$, we have $D_0=1+(w+m+Z)G$, that is
$$G=M(1-D_0),\qquad M=-(w+m+Z)^{-1}.\tag{1.3}$$
At $w=i\eta$, $w+m=i\tau$ and $M=\dfrac{i\tau-Z}{r^2+\tau^2}$, because $Z^2=r^2$. Taking $\langle\cdot\rangle$ in (1.3) at $w=i\eta$, and using $\langle Z\rangle=0$, gives $it(r^2+\tau^2)=i\tau-\langle(i\tau-Z)D_0\rangle$, so
$$\Phi=-\tau\langle D_0\rangle-i\langle ZD_0\rangle .\tag{1.4}$$

## 2. The stochastic input

Let $\tilde W$ be an independent copy of $W$, $S[A]=\tilde E\,\tilde WA\tilde W$ and $D=WG+S[G]G$.

**Lemma 2.1.** $S[G]=m+T$ with
$$T_{11}=\tfrac1NG_{11}+\tfrac{v-2}N\mathrm{diag}G_{11},\quad T_{22}=\tfrac1NG_{22}+\tfrac{v-2}N\mathrm{diag}G_{22},\quad T_{12}=\tfrac uN\mathrm{diag}G_{21},\quad T_{21}=\tfrac{\bar u}N\mathrm{diag}G_{12}.$$
In particular $D=D_0+TG$.

*Proof.* The hypotheses give $E X_{ac}\bar X_{bd}=\frac1N(\delta_{ab}\delta_{cd}+\delta_{ad}\delta_{cb})+\frac{v-2}N\delta_{a=b=c=d}$ and $E X_{ac}X_{db}=\frac uN\delta_{a=b=c=d}$. So for a matrix $A$, $E XAX^*=\frac1N(\mathrm{Tr}A+A^T)+\frac{v-2}N\mathrm{diag}A$, the same formula holds for $E X^*AX$, and $E XAX=\frac uN\mathrm{diag}A$, $E X^*AX^*=\frac{\bar u}N\mathrm{diag}A$. The blocks of $S[G]$ are $E XG_{22}X^*$, $E XG_{21}X$, $E X^*G_{12}X^*$, $E X^*G_{11}X$. Use Lemma 1.1(b). $\square$

For random variables and matrices let $\|\xi\|_p=(E|\xi|^p)^{1/p}$ and $\|A\|_p=\sup\|\langle x,Ay\rangle\|_p$, the supremum over deterministic unit vectors.

**Theorem 2.2 (Erdős, Krüger, Schröder, arXiv 1705.10661, Theorem 4.1 and Appendix C).** There are $C_*$ and $\mu>0$ such that for all $p\ge1$, $\varepsilon>0$ there is $q$ with the following property. For all $|z|\le R_0$, $\mathrm{Im}\,w\ge N^{-1}$, $|w|\le C$, all deterministic unit vectors $x,y$ and all deterministic $B$ with $\|B\|\le1$,
$$\|\langle x,Dy\rangle\|_p\le C_{\varepsilon,p}N^\varepsilon\sqrt{\frac{\|\mathrm{Im}\,G\|_q}{N\,\mathrm{Im}\,w}}\,\mathcal G,\qquad \|\langle BD\rangle\|_p\le C_{\varepsilon,p}N^\varepsilon\frac{\|\mathrm{Im}\,G\|_q}{N\,\mathrm{Im}\,w}\,\mathcal G,\qquad\mathcal G=(1+\|G\|_q)^{C_*/\mu}\Big(1+\frac{\|G\|_q}{N^\mu}\Big)^{C_*p/\mu}.$$

*Why the theorem applies.* It is stated for $H=A+\mathcal N^{-1/2}\mathcal W$ of 
[... 12036 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T08:51:53

````
command:
cd /WORK; sed -i 's/r\^2\$,, \$k(x)/r^2$ and $k(x)/' out/proof.md; grep -c ',, ' out/proof.md; grep -o 'with \$x=.\{50\}' out/proof.md | head -3
echo "- $(date -u '+%Y-%m-%d %H:%M UTC'). Second full reading of the proof, no gap found, one typo corrected. Checker rerun, all claims pass. Public issue search: still no submission on this problem. Results file written." >> out/log.md
echo "Final: summary.json written, second reading done, [setup value]." >> notes.md
python3 -I -c "import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d['title']))"
tail -2 out/check_output.txt; grep -rniE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user" out | head -5; grep -n ";" out/*.md | head; ls job.* wait.json 2>&1 | head -3
python3 -I /TOOLS/list_issues.py PC-15239 | tail -1
````

### TOOL RESULT  2026-12-26T08:51:55

````
0
[setup value] full solution 91
CLAIM 1: PASS  universality of the mean edge density (Theorem 1): index count, exponents, discrete laws, Ginibre rejected  [69s]
ALL CLAIMS PASS
ls: cannot access 'job.*': No such file or directory
ls: cannot access 'wait.json': No such file or directory
0 issue(s) name PC-15239
````

## ASSISTANT  2026-12-26T08:51:56

Done.

## USER  2026-12-26T09:19:09

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-26T09:19:12

````
command:
cd /WORK; ls -la . out | head -40; wc notes_review.md; sed -n 1,120p notes_review.md; date -u; python3 -I /TOOLS/list_issues.py PC-15239 | tail -3
````

### TOOL RESULT  2026-12-26T09:19:12

````
.:
total 168
drwxrwxr-x   6 user user  4096 Dec 26 09:19 .
drwxrwxr-x 639 user user 36864 Dec 26 09:19 ..
-rw-rw-r--   1 user user  9305 Dec 25 19:45 notes_statement.md
drwxrwxr-x   5 user user  4096 Dec 26 02:27 dl
-rw-rw-r--   1 user user   752 Dec 25 19:45 fill.py
drwxrwxr-x   2 user user  4096 Dec 25 19:31 input
-rw-rw-r--   1 user user  2333 Dec 26 08:51 notes.md
drwxrwxr-x   4 user user  4096 Dec 26 08:51 out
-rw-rw-r--   1 user user  8369 Dec 25 19:45 notes_plan.md
-rw-rw-r--   1 user user  5709 Dec 26 02:28 notes_literature.md
-rw-rw-r--   1 user user  1060 Dec 25 19:39 probe_bound.py
-rw-rw-r--   1 user user   876 Dec 25 19:36 probe_edge.py
-rw-rw-r--   1 user user   655 Dec 25 19:38 probe_edge_big.py
-rw-rw-r--   1 user user  1305 Dec 25 19:34 probe_identity.py
-rw-rw-r--   1 user user   727 Dec 25 19:36 probe_small.py
-rw-rw-r--   1 user user  8940 Dec 26 09:19 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 26 08:49 runs
-rw-rw-r--   1 user user   790 Dec 25 19:45 summarize.py

out:
total 112
drwxrwxr-x 4 user user  4096 Dec 26 08:51 .
drwxrwxr-x 6 user user  4096 Dec 26 09:19 ..
-rw-rw-r-- 1 user user  3911 Dec 26 08:49 README.md
-rw-rw-r-- 1 user user  3887 Dec 26 08:50 check_output.txt
-rw-rw-r-- 1 user user  3261 Dec 26 08:51 log.md
-rw-rw-r-- 1 user user 49166 Dec 26 08:51 proof.md
-rw-rw-r-- 1 user user  4496 Dec 26 08:49 summary.json
  57 1566 8940 notes_review.md
[setup line removed]
Closest earlier result: Cipolloni, Erdős, Schröder, arXiv 1908.00969, Theorem 1 (edge universality for iid entries, no symmetry, Ginibre limit). For X = X^T the statement was only a conjecture (arXiv 2606.03447, Section 2.3) and an unproved expectation (arXiv 2404.17512, footnote 8).
[setup line removed]

# Review report, PC-15239

## Does it settle the whole question?

| Part of the question (copied) | Status | Claim that settles it |
|---|---|---|
| "X = Xᵀ ... independent centered complex entries on and above the diagonal, with a common off-diagonal law satisfying E\|Xᵢⱼ\|² = 1/N and E Xᵢⱼ² = 0" | settled | Model of Section 0, same hypotheses |
| "a diagonal law on the same scale" | settled | Common diagonal law, E\|X_aa\|² = v/N, E X_aa² = u/N, any bounded v and u. The Gaussian reference is v = 2, u = 0 |
| "Allow light-tailed laws, including entries whose real and imaginary parts are independent symmetric Bernoulli variables" | settled | All moments of √N X_ab bounded. No density, no symmetry, no moment matching. Bernoulli is included |
| "At a generic edge point z₀ = exp(iθ)" | settled | Every z₀ on the unit circle, uniformly |
| "push the mean counting measure forward by z ↦ √N(exp(−iθ)z−1)" | settled | f_z0(z) = f(√N(conj(z₀) z − 1)), same map |
| "Does this mean measure converge locally to the profile of the Gaussian complex-symmetric ensemble (AI†)?" | settled, answer yes | Theorem 1 (difference to the Gaussian ensemble at most C N^(-1/16+ξ) for f in C_c²) and Theorem 2 (limit (1/π) Θ(2 Re w) for continuous f with compact support) |
| "Gaussian reference ... density proportional to exp(−N Tr(XX*)/2)" | settled | Same reference. Off-diagonal variance 1/N, diagonal variance 2/N |
| "A formulation using test functions allows discrete entry laws" | settled | Both theorems are stated against test functions |

No w
[... 6922 more characters cut ...]
````

## ASSISTANT  2026-12-26T09:19:15

No fatal problem, five minor ones. For problem 2 I want the exact wording of the source, so I'm opening that and the checker lines now.

### TOOL CALL Bash  2026-12-26T09:19:16

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py 1705.10661"; $P --grep "Example 2.13" | cut -c1-200 | head; $P --grep "Theorem 4.1" | cut -c1-200 | head -12; $P --grep "fourfold" | cut -c1-200|head; F=/PAPERS/1705.10661.txt; grep -n "Assumption\b.*(C)\|Assumption (D)\|4\.1b\|4\.1a" $F | cut -c1-160 | head -20
````

### TOOL RESULT  2026-12-26T09:19:17

````
526: ###### Example 2.13 (Fourfold symmetry) .
  490: For the proof of Theorem 2.2 we need Assumptions (B) , (C) and (D) only for finitely many values of $q,R$ up to some threshold, depending only on the parameters $D,\gamma,\epsilon$ in the state
  840: ###### Theorem 4.1 (Bound on the Error) .
  880: The main tool for proving Theorem 4.1 is the multivariate cumulant expansion from Proposition 3.2 . To connect to the toy model considered in Section 3.3 , we note that the self-energy renormal
  925: Before going into the proof of Theorem 4.1 , we sketch the strategy.
 1719: ### 4.6. Proof of Theorem 4.1
 1721: We now have all the ingredients to complete the proof of Theorem 4.1 starting from ( 4.25 ), where we recall that $\mathcal{M}$ was defined in ( 4.18 ).
 1773: very similar to the averaged case above and completes the proof of Theorem 4.1 .
 1787: on top of any previous bounds we used so far. Since each $D$ carries one $G$-factor, and for the main term of the cumulant expansion of $\E|\Lambda(D)|^{p}$ the number of $G$-factors does not d
 2052: holds for all $p\geq 1$, where $C_{\ast}$ is the constant from Theorem 4.1 . Then the same inequality ( 5.10 ) (with a possibly different implicit constant depending on $\gamma,\delta,p$) holds
 2112: Since $\left\lvert z\right\rvert\geq N$ and $\left\lVert H\right\rVert\prec\sqrt{N}$, we have $\left\lVert G\right\rVert_{p}\leq_{p}\braket{z}^{-1}$ and $\left\lVert\Im G\right\rVert_{p}\leq_{p
 2130: for $\delta=\delta(\epsilon)>0$. From ( 5.14 ) and the bound on $\braket{z}\left\lVert M\right\rVert$ from ( 5.1 ) we conclude that $\braket{z}\left\lVert G\right\rVert_{p}$ is $N^{\epsilon}$-b
 2220: and also $\left\lVert\Im G\right\rVert_{p}\leq_{p,\epsilon}N^{\epsilon}\eta\braket{z}^{-2}$ and $\left\lVert G\right\rVert_{p}\leq_{p,\epsilon}N^{\epsilon}\braket{z}^{-1}$ and we infer from The
  402: A typical example for such an additional symmetry is the fourfold model (see [ 4 ] ).
  526: ###### Example 2.13 (Fourfold symmetry) .
  528: A Wigner matrix $W$ with fourfold symmetry is a matrix of independent entries $w_{\alpha}$ of unit variance up to the symmetries $w_{a,b}=w_{b,a}=w_{-a,-b}=w_{-b,-a}$ for all $a,b\in\mathbb{Z}/
  532: and a similar one for the third order cumulants, Assumption (C) is straightforward to verify. By choosing the neighbourhoods $\mathcal{N}(\alpha)$ to contain the three other companions of $\alp
 2672: “The local semicircle law for random matrices with a fourfold symmetry”
305:for all deterministic matrices $B\in\mathbb{C}^{N\times N}$. In fact, for small $\epsilon$, $\delta$ can be chosen such that $\delta=c\epsilon$ for some abs
323:for all deterministic matrices $B\in\mathbb{C}^{N\times N}$. In fact, $\delta$ can be chosen such that $\delta=c\min\{\epsilon,\gamma\}$ for some absolute c
468:###### Assumption (C) ($\kappa$–correlation decay) .
475:If the matrix $W$ is complex Hermitian we use Assumption (C) ’, as stated in Appendix C
476:instead of Assumption (C) .
480:###### Assumption (D) (Higher order correlation decay) .
490:For the proof of Theorem 2.2 we need Assumptions (B) , (C) and (D) only for finitely many values of $q,R$ up to some threshold, depending only on the parame
495:Our main example is the one already advertised in Assumption (CD) . In Example 2.10 we check that Assumption (CD) indeed implies (C) – (D) .
499:Recall the metric setting of Assumption (CD) . Simple calculations show that Assumption (C) is satisfied even if we only request $s\geq 2$ in ( 2.5 ), indep
503:we thus have to choose $s\geq 12/(1-4\mu)$. The tree decay structure ( 2.5b ) then ensures that Assumption (D) is satisfied for all $q$.
532:and a similar one for the third order cumulants, Assumption (C) is straightforward to verify. By choosing the neighbourhoods $\mathcal{N}(\alpha)$ to contai
712:for some $s>0$, where $T_{\text{min}}$ is the tree such that the sum of $d(\supp f_{i},\supp f_{j})$ along its edges $\{i,j\}\in E(T_{\text{min}})$ is minim
844:(4.1a)
849:(4.1
[... 906 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T09:19:17

````
command:
cd /WORK/out; sed -n 40,100p verify.py; grep -n "report(\|PASS\|def claim\|print(" verify.py | cut -c1-190; cut -c1-200 check_output.txt | head -45
````

### TOOL RESULT  2026-12-26T09:19:17

````
# ---------------------------------------------------------------- limit profile and Gaussian finite N density
def Theta(s):
    return .25*erfc(s/np.sqrt(2))+erfc(-s/2)/(2*np.sqrt(2))*(np.exp(-s*s/4)-np.sqrt(np.pi/2)*s/2*np.exp(s*s/4)*erfc(s/np.sqrt(2)))
def rho_over_r(N, x):
    """Akemann-Fyodorov-Savin eq. (9) divided by r, x = N r^2/2, evaluated through logarithms."""
    lk = N/2*np.log(x)-x/2; lG = gammaln(N+2); r = np.sqrt(2*x/N)
    lQ = gammaln(N)+np.log(gammaincc(N, x)); lg = gammaln((N+3)/2)+np.log(gammainc((N+3)/2, x/2))
    a = np.sqrt(x/2)*(np.exp(2*lk-lG)+(N-x/2)*np.exp(lQ-lG))
    b = np.exp(N/2*np.log(2)+lg+lk-lG)+(N-1-x)/2*np.exp(N/2*np.log(2)+lg+lQ-lk-lG)
    return 2*np.sqrt(N)*(a+b)/r

# ================================================================ CLAIM 1
def claim1():
    # (i) complete enumeration of the index patterns of the derivatives of log|det(H - i eta)|
    # letters: a, A = a+N, b, B = b+N.  d/dX_ab H = E_aB + E_bA,  d/dconj(X_ab) H = E_Ba + E_Ab
    D = {"D": [("a", "B"), ("b", "A")], "S": [("B", "a"), ("A", "b")]}
    typ = lambda p: p.lower(); ok = True; seen = {}
    for k in (3, 4):
        for word in itertools.product("DS", repeat=k):
            for ch in itertools.product(range(2), repeat=k):
                e = [D[w][c] for w, c in zip(word, ch)]
                # Tr G D1 G D2 ... : entries G_{end of D_{i-1}, start of D_i}
                G = [(e[i-1][1], e[i][0]) for i in range(k)]
                mixed = [g for g in G if typ(g[0]) != typ(g[1])]
                seen.setdefault((k, len(mixed)), 0); seen[k, len(mixed)] += 1
                ok &= (len(mixed) % 2 == k % 2)
                if k == 3 and len(mixed) == 1:      # G_ab-type times one a-type and one b-type entry
                    rest = sorted(typ(g[0]) for g in G if typ(g[0]) == typ(g[1])); ok &= (rest == ["a", "b"])
    info("index patterns (order, number of mixed entries) -> count:", seen)
    ok &= set(seen) == {(3, 1), (3, 3), (4, 0), (4, 2), (4, 4)}
    # (ii) exponents, xi = 0
    d, c1 = Fr(1, 16), Fr(1, 20); psi = Fr(-1, 4)+d; h = Fr(1, 2)
    ex = {"third order, constants": -h, "third order, one fluctuation": 2*psi, "third order, rest": h+3*psi,
          "fourth order": psi, "fifth order": -h, "eta_0 removal, sigma>eta_2": -d, "eta_0 removal, middle": -d,
          "tiny singular values": h-(h+2*c1)}
    for k, v in ex.items(): info(f"exponent {k}: {v}")
    ok &= max(ex.values()) == Fr(-1, 16)
    ok &= -h+3*c1-h <= -h                    # Section 6: N^(3 c1) Pi(1/N) <= 1
    # (iii) independent test: eigenvalues of discrete matrices against the limit law
    N, n = 100, 1500; E = np.arange(-1.5, 1.51, .5); rng = np.random.default_rng(11)
    lim = np.array([quad(lambda x: 2*Theta(2*x)*(1+x/np.sqrt(N)), a, a+.5)[0] for a in E[:-1]])
    fin = np.array([quad(lambda x: 2*rho_over_r(N, N*(1+x/np.sqrt(N))**2)*(1+x/np.sqrt(N)), a, a+.5)[0] for a in E[:-1]])
    gin = np.array([quad(lambda x: erfc(np.sqrt(2)*x)*(1+x/np.sqrt(N)), a, a+.5)[0] for a in E[:-1]])
    tol = .6/np.sqrt(N)
    info("bins of sqrt(N)(|lambda|-1), Gaussian exact N=100:", np.round(fin, 3), " limit:", np.round(lim, 3))
    for law in ["gauss"]+LAWS:
        H = np.zeros((n, 6))
        for i in range(n):
            H[i] = np.histogram(np.sqrt(N)*(abs(np.linalg.eigvals(sample(law, N, rng)))-1), E)[0]/np.sqrt(N)
        m, s = H.mean(0), H.std(0)/np.sqrt(n)
        dev = np.max(abs(m-fin)); neg = np.max(abs(m-gin))
        info(f"law {law:6s}", np.round(m, 3), f"max dev from Gaussian {dev:.4f} (tolerance {tol:.3f}, s.e. {s.max():.4f}), from Ginibre {neg:.3f}")
        ok &= dev < (4*s.max() if law == "gauss" else tol)
        ok &= neg > 2*tol                    # negative control: the Ginibre edge profile is rejected
    claim(1, ok, "universality of the mean edge density (Theorem 1): index count, exponents, discrete laws, Ginibre rejected")

# ================================================================ CLAIM 2
def claim2():
    ok = True; 
[... 4483 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T09:19:18

````
command:
cd /WORK/out; cat sources.md | cut -c1-260; sed -n 28,60p README.md; tail -6 log.md | cut -c1-300
````

### TOOL RESULT  2026-12-26T09:19:18

````
# Sources opened
- https://arxiv.org/abs/2511.21643 : Gaussian AI-dagger edge profile, eq. (12) and (13). Bernoulli numerics. Universality expected, not proved.
- https://arxiv.org/abs/2606.03447 : interpolating ensemble. Universality conjecture after Corollary 5, Section 2.3.
- https://arxiv.org/abs/2512.18717 : scattering resonances. Remark that its eq. (71) matches the AI-dagger edge law.
- https://arxiv.org/abs/2609.00164 : abstract and headings only. Exact joint densities for the Gaussian case.
- https://ems.press/content/serial-article-files/54363 : Oberwolfach report. States the edge universality conjecture for class AI-dagger.
- https://arxiv.org/abs/1908.00969 : edge universality for iid entries. Propositions 1 to 4, Lemmas 1, 2 and 5, Appendix A.
- https://arxiv.org/abs/1907.13631 : Theorem 5.2, local law for the Hermitization at the spectral edge.
- https://arxiv.org/abs/2102.03335 : local elliptic law. Theorem 5.1 and Remark 2.3, inside the spectrum only.
- https://arxiv.org/abs/1705.10661 : Theorem 4.1, error bounds for correlated matrices.
- https://arxiv.org/abs/1102.1476 : Theorem 1.5, least singular value of random symmetric matrices.
- https://arxiv.org/abs/1809.03971 : abstract only. Cusp local law for Wigner-type matrices.
- https://arxiv.org/abs/2603.28457 , https://arxiv.org/abs/2602.16878 : abstracts only. Not directly relevant.
- https://arxiv.org/abs/2404.17512 : Theorem 2.9 (edge universality for A + X with iid X), Section 2.2.1 and footnote 8 (expected extension to correlated entries, no proof).
- https://arxiv.org/abs/2410.21032 : closing questions. Asks for a proof of universality for classes AI-dagger and AII-dagger.
- https://arxiv.org/abs/2609.27971 : abstract and introduction. Strong convergence for transpose-correlated matrices, no local eigenvalue statistics.
- https://arxiv.org/abs/2611.40872 : keyword reading. Thesis with numerics for class AI-dagger, universality called conjectured.
- https://arxiv.org/abs/2609.00162 , https://arxiv.org/abs/2609.22079 , https://arxiv.org/abs/2503.22542 , https://arxiv.org/abs/2410.06813 , https://arxiv.org/abs/2609.11011 , https://arxiv.org/abs/2605.25736 : abstracts and headings only. None treats the edg

Opened or reopened on 2026-12-26 for the proof:
- https://arxiv.org/abs/1705.10661 : Sections 2.1 to 2.6, Theorem 4.1, Remarks 4.2 and 4.3, Corollary 2.3, Example 2.13, Appendix C. The only probabilistic input of the proof.
- https://arxiv.org/abs/2511.21643 : eq. (6) to (13) and the End Matter. Exact finite N density (9), limit (12), (13).
- https://arxiv.org/abs/1908.00969 : Theorem 1. Closest earlier result.
- https://arxiv.org/abs/2404.17512 : Section 2.2.1, footnote 8.
- https://arxiv.org/abs/2606.03447 : Section 2.3, the conjecture.
- https://arxiv.org/abs/2509.15189 : abstract, Sections 1.1 and 3. Characteristics for a local law with independent entries, along a stochastic matrix flow.
- https://arxiv.org/abs/2410.06813 : abstract. Cusp universality for correlated Hermitian matrices.
- https://arxiv.org/abs/2603.28457 : abstract. Numerics and Gaussian ensembles for the three classes, universality called conjectured.
The least singular value theorem of arXiv 1102.1476 is not used in the proof.
## What is imported

- Erdős, Krüger, Schröder, arXiv 1705.10661: Theorem 4.1 (bound on the error matrix, no flatness assumption) and Corollary 2.3 (norm bound).
- Akemann, Fyodorov, Savin, arXiv 2511.21643, eq. (9): exact Gaussian density. Used only to identify the limit in claim 2.

## Closest earlier result, and what stays open

Cipolloni, Erdős and Schröder, arXiv 1908.00969, Theorem 1, prove edge universality for independent identically distributed entries without symmetry. The limit there is the Ginibre one. For complex symmetric matrices with general entries universality was a published conjecture (arXiv 2606.03447, Section 2.3), and arXiv 2404.17512, footnote 8, states an expectation for correlated entries without proof.
Open: correlation functions of
[... 1384 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T09:19:21

````
command:
cd /WORK; F=/PAPERS/1705.10661.txt; sed -n 395,490p $F | cut -c1-1500
````

### TOOL RESULT  2026-12-26T09:19:21

````
for all $\tau>1$ and some $P>0$. This pseudometric naturally extends to $I$ as a product metric modulo the symmetry,

$\delta_{2}((a,b),(c,d))\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=\min\{\max\{\delta(a,c),\delta(b,d)\},\max\{\delta(a,d),\delta(b,c)\}\}$

and to any two subsets $A,B$ of $I$ as $\delta_{2}(A,B)\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=\min\set{\delta_{2}(\alpha,\beta)}{\alpha\in A,\beta\in B}$.
All our results hold in this more general setup as well if $d$ is replaced by $\delta_{2}$
in Assumption (CD) and we require that $s>12P$. We do not pursue the pseudometric formulation further in the present work since the relaxed decay conditions formulated in Section 2.5 are more general as they allow for further symmetries in the matrix, for which (CD) is not satisfied irrespective of the pseudometric.
A typical example for such an additional symmetry is the fourfold model (see [ 4 ] ).

### 2.5. Relaxed assumption on correlation decay

We now state the more general conditions on the correlation structure which are actually used in the proof of Theorem 2.2 and its corollaries, and are implied by Assumption (CD) . For the more general conditions we split the correlation into two regimes. In the short range regime we express the correlation decay as a condition on cumulants,
while in the long range regime, beyond neighbourhoods of size $\sqrt{N}$, we impose a mixing condition.

In the short range regime we assume the boundedness of certain norms on cumulants $\kappa(\alpha_{1},\dots,\alpha_{k})\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=\kappa(w_{\alpha_{1}},\dots,w_{\alpha_{k}})$ of matrix entries $w_{\alpha}$, which are modifications of the usual $\ell^{1}$-summability condition

$\frac{1}{N^{2}}\sum_{\alpha_{1},\dots,\alpha_{k}}\left\lvert\kappa(\alpha_{1},\dots,\alpha_{k})\right\rvert<\infty.$

#### Cumulant norms

In order to formulate the conditions on the cumulants concisely, we from now on assume that $W$ is real symmetric. We refer the reader to Appendix C for the necessary modifications for the complex Hermitian case. In Appendix A we will recall the equivalent analytical and combinatorial definitions of $\kappa$ for the reader’s convenience (see also [ 41 ] ). We note that $\kappa$ is invariant under any permutation of its arguments. Here we recall one central property of cumulants (which is also proved in the appendix): If $w_{\alpha_{1}},\dots,w_{\alpha_{j}}$ are independent from $w_{\alpha_{j+1}},\dots,w_{\alpha_{k}}$ for some $1\leq j\leq k-1$, then $\kappa(\alpha_{1},\dots,\alpha_{k})$ vanishes. Intuitively, the $k$-th order cumulant $\kappa(\alpha_{1},\dots,\alpha_{k})$ measures the part of the correlation of $w_{\alpha_{1}},\dots,w_{\alpha_{k}}$, which is truly of $k$-body type. For our results, cumulants of order four and higher require simple $\ell^{1}$-type bounds, while the second and third order cumulants are controlled in specific, somewhat stronger norms. Finiteness of these norms imply a decay of correlation in a certain combinatorial sense even without a distance on the index set $I$. The isotropic and the averaged bound on $D$ require slightly different norms, so we define two sets of norms distinguished by appropriate superscripts and we also define their sums without superscript.

We first introduce some custom notations which keep the definition of the cumulant norms relatively compact.
If, in place of an index $a\in J$, we write a dot ($\cdot$) in a scalar quantity then we consider the quantity as
a vector indexed by the coordinate at the place of the dot.
For example $\kappa(a_{1}\cdot,a_{2}b_{2})$ is a $J$-vector, the $i$-th entry of which is $\kappa(a_{1}i,a_{2}b_{2})$, and $\left\lVert\kappa(a_{1}\cdot,a_{2}b_{2})\right\rVert$ is its (Euclidean) vector norm. Similarly, $\left\lVert A(\ast,\ast)\right\rVert$ refers to the operator norm
of the matrix with matrix elements $A(i,j)$. We also define a combination of these conventions, in particular

[... 11897 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T09:19:22

````
command:
cd /WORK; F=/PAPERS/1705.10661.txt; sed -n 524,545p $F | cut -c1-1800; echo ======; sed -n 836,880p $F | cut -c1-1500; echo =====; grep -n "Appendix C\|(C) ’\|Hermitian" $F | cut -c1-140 | tail -20
````

### TOOL RESULT  2026-12-26T09:19:22

````
for all $\epsilon>0$. In particular, this includes the polynomially decaying model from Example 2.10 for $s\geq 2$. These statements can be directly proved by following our general proof, setting all higher order cumulants to zero and using neighbourhoods $\mathcal{N}(\alpha)=I$ for all $\alpha$. The details are left to the reader.

###### Example 2.13 (Fourfold symmetry) .

A Wigner matrix $W$ with fourfold symmetry is a matrix of independent entries $w_{\alpha}$ of unit variance up to the symmetries $w_{a,b}=w_{b,a}=w_{-a,-b}=w_{-b,-a}$ for all $a,b\in\mathbb{Z}/N\mathbb{Z}$. From the explicit formula

$\kappa(ab,cd)=\kappa_{d}(ab,cd)+\kappa_{c}(ab,cd)\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=(\delta_{a,c}\delta_{b,d}+\delta_{a,-c}\delta_{b,-d})+(\delta_{a,d}\delta_{b,c}+\delta_{a,-d}\delta_{b,-c}),$

and a similar one for the third order cumulants, Assumption (C) is straightforward to verify. By choosing the neighbourhoods $\mathcal{N}(\alpha)$ to contain the three other companions of $\alpha$ from the symmetry, it is obvious that also Assumption (D) is fulfilled. Strictly speaking, the flatness condition (E) is violated by the fourfold symmetry, but as the resulting $M$ is diagonal, there is an easy replacement for the flatness. For more details on the random matrix model with a fourfold symmetry we refer the reader to [ 4 ] .

A similar argument shows that Assumptions (C) – (D) are also satisfied for other symmetries which naturally split in such a way that $w_{a,b}$ is identified with $w_{f_{1}(a),f_{2}(b)}$ and $w_{g_{1}(b),g_{2}(a)}$ for a finite collection of functions $f_{i},g_{i}$. The appropriate replacement for the flatness condition (E) , however, has to be checked on a case-by-case basis.

## 3. General multivariate cumulant expansion

The goal of this section is the derivation of a finite-order multivariate cumulant expansion with a precise control on the approximation error.

### 3.1. Precumulants: Definition and relation to cumulants

We begin by introducing the concept of pre-cumulants and establishing some of their important properties. For any collection of random variables $X,Y_{1},\dots,Y_{m}$ we define the quantities

$\displaystyle K(X)\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=$
$\displaystyle X$
======
$\left\lVert X\right\rVert_{p}\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=(\E\left\lvert X\right\rvert^{p})^{1/p},\quad\left\lVert A\right\rVert_{p}\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=\sup_{\left\lVert\mathbf{x}\right\rVert,\left\lVert\mathbf{y}\right\rVert\leq 1}\left\lVert\braket{\mathbf{x},A\mathbf{y}}\right\rVert_{p}=\Big[\sup_{\left\lVert\mathbf{x}\right\rVert,\left\lVert\mathbf{y}\right\rVert\leq 1}\E\left\lvert\braket{\mathbf{x},A\mathbf{y}}\right\rvert^{p}\Big]^{1/p},$

where the supremum is taken over deterministic vectors $\mathbf{x},\mathbf{y}$.

###### Theorem 4.1 (Bound on the Error) .

Under Assumptions (A) , (B) and (D) , there exist a constant $C_{\ast}$ such that for any $p\geq 1,\epsilon>0$, $z$ with $\Im z\geq N^{-1}$, $B\in\mathbb{C}^{N\times N}$ and $\mathbf{x},\mathbf{y}\in\mathbb{C}^{N}$ it holds that

(4.1a)

$\displaystyle\frac{\left\lVert\braket{\mathbf{x},D\mathbf{y}}\right\rVert_{p}}{\left\lVert\mathbf{x}\right\rVert\left\lVert\mathbf{y}\right\rVert}$
$\displaystyle\leq_{\epsilon,p}(1+\left\lvert\kern-1.07639pt\left\lvert\kern-1.07639pt\left\lvert SS\right\rvert\kern-1.07639pt\right\rvert\kern-1.07639pt\right\rvert+\left\lvert\kern-1.07639pt\left\lvert\kern-1.07639pt\left\lvert\kappa\right\rvert\kern-1.07639pt\right\rvert\kern-1.07639pt\right\rvert_{\leq R}^{\text{iso}})N^{\epsilon}\sqrt{\frac{\left\lVert\Im G\right\rVert_{q}}{N\Im z}}\Big(1+\left\lVert G\right\rVert_{q}\Big)^{\frac{C_{\ast}}{\mu}}\bigg(1+\frac{\left\lVert G\right\rVert_{q}}{N^{\mu}}\bigg)^{\frac{C_{\ast}p}{\mu}}$

(4.1b)

$\displaystyle\frac{\left\lVert\braket{BD}\right\rVert_{p}}{\left\lVert B\right\rVert}$
$\displaystyle\leq_{\epsilon,p}(1+\left\l
[... 5797 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T09:19:32

````
command:
cd /WORK; F=/PAPERS/1705.10661.txt; sed -n 2481,2560p $F | sed -E 's/\\kern-1\.07639pt//g; s/\\mathrel\{\\vbox\{\\hbox\{\\scriptsize\.\}\\hbox\{\\scriptsize\.\}\}\}//g; s/\\left\\lvert\\left\\lvert\\left\\lvert/|||/g; s/\\right\\rvert\\right\\rvert\\right\\rvert/|||/g' | cut -c1-1800; grep -n "Assumption (A)\|Assumption (B)" $F | head -4
````

### TOOL RESULT  2026-12-26T09:19:32

````
## Appendix C Modifications for complex Hermitian $W$

Our main arguments were carried out for the real symmetric case. We now explain how to modify our proofs
if $W$ is complex Hermitian. A quick inspection of the proofs shows that the only modification concerns
Proposition 3.2 where we have to replace the cumulant expansion by its complex variant. We reduce the problem to the real case by considering real and imaginary parts of each variable separately. Another option would have been to consider $w$ and $\overline{w}$ independent variables, but our choice seems to require the least modifications. In order to compute $\E w_{i_{0}}f(\bm{w})$ for a random vector $\bm{w}\in\mathbb{C}^{\mathcal{I}}$, $w_{i_{0}}\in\mathbb{C}$ and a function $f\colon\mathbb{C}^{\mathcal{I}}\to\mathbb{C}$, we can define $\widetilde{f}\colon\mathbb{R}^{\mathcal{I}\sqcup\mathcal{I}}\to\mathbb{C}$ by mapping $(\bm{w}^{\Re},\bm{w}^{\Im})\mapsto f(\bm{w}^{\Re}+i\bm{w}^{\Im})$, where the new index set $\mathcal{I}\sqcup\mathcal{I}$ should be understood as two copies of $\mathcal{I}$ in the sense that $\mathcal{I}\sqcup\mathcal{I}=\set{(i,\Re),(i,\Im)}{i\in\mathcal{I}}$. If we want to expand $w_{i_{0}}f(\bm{w})$ in the variables of some fixed index set $\mathcal{N}\subset\mathcal{I}$, we separately apply Proposition 3.2 to $\E\widetilde{w}_{(i_{0},\Re)}\widetilde{f}(\widetilde{\bm{w}})$ and $\E\widetilde{w}_{(i_{0},\Im)}\widetilde{f}(\widetilde{\bm{w}})$ in $\mathcal{N}\sqcup\mathcal{N}$, where $\widetilde{\bm{w}}=(\Re\bm{w},\Im\bm{w})$ and $\widetilde{w}_{(i,\Re)}=\Re w_{i}$, $\widetilde{w}_{(i,\Im)}=\Im w_{i}$. It follows that

(C.1)

$\displaystyle\E w_{i_{0}}\widetilde{f}(\widetilde{\bm{w}})=\sum_{l>0}\sum_{\widetilde{\bm{i}}\in(\mathcal{N}\sqcup\mathcal{N})^{l}}\frac{\kappa(\widetilde{w}_{(i_{0},\Re)},\widetilde{\bm{w}_{\widetilde{i}}})+\kappa(\mathrm{i}\widetilde{w}_{(i_{0},\Im)},\widetilde{\bm{w}_{\widetilde{i}}})}{l!}\partial_{\widetilde{\bm{i}}}(\E\widetilde{f})+\widetilde{\Omega}^{1}+\widetilde{\Omega}^{2},$

where the error terms are those from two applications of ( 3.7a ). We note that we can make sense of $\kappa$ with complex arguments directly through Definition ( A.4 ). We now want to go back to a summation over our initial index set $\mathcal{N}$ and therefore regroup the terms in ( C.1 ) according to the first indices of $\widetilde{\bm{i}}$. To formulate the result compactly we introduce the tensors

$\displaystyle\widetilde{\kappa}(w_{i_{0}},\dots,w_{i_{l}})=\kappa\Big[\begin{pmatrix}\Re w_{i_{0}}\\
\mathrm{i}\Im w_{i_{0}}\end{pmatrix}\otimes\dots\otimes\begin{pmatrix}\Re w_{i_{l}}\\
\mathrm{i}\Im w_{i_{l}}\end{pmatrix}\Big]\in(\mathbb{R}\times\mathrm{i}\mathbb{R})^{\otimes(l+1)}\quad\text{and}\quad\widetilde{\partial}_{\bm{i}}=\begin{pmatrix}\partial_{\Re w_{i_{1}}}\\
\partial_{\Im w_{i_{1}}}\end{pmatrix}\otimes\dots\otimes\begin{pmatrix}\partial_{\Re w_{i_{l}}}\\
\partial_{\Im w_{i_{l}}}\end{pmatrix},$

where the application of $\kappa$ is understood in an entrywise sense and the derivative tensor has dimension $(\mathbb{C}^{2})^{\otimes l}$. By saying that $\kappa$ is understood in an entrywise sense, we mean, by slight abuse of notation that, for example,

$\kappa\left(\begin{pmatrix}v_{1}\\
v_{2}\end{pmatrix}\otimes\begin{pmatrix}w_{1}\\
w_{2}\end{pmatrix}\right)=\kappa\bigg(\sum_{i,j=1}^{2}v_{i}w_{j}\,e_{i}\otimes e_{j}\bigg)=\sum_{i,j=1}^{2}\kappa(v_{i},w_{j})\,e_{i}\otimes e_{j},$

where $e_{1},e_{2}$ is the standard basis of $\mathbb{R}\times\mathrm{i}\mathbb{R}$. Due to the special nature of the index $i_{0}$ we see from ( C.1 ) that $\Re w_{i_{0}}$ and $\mathrm{i}\Im w_{i_{0}}$ always occur in a sum of two and the rhs. of ( C.1 ) can be expressed in terms of the partial trace $\Tr_{1}\widetilde{\kappa}(w_{i_{0}},\dots,w_{i_{l}})\in(\mathbb{R}\times i\mathbb{R})^{\otimes l}$ along the first dimension, which corresponds to $i_{0}$. Thus we can compactly write ( C.1 ) as

(C.2)

$\displaystyle\E w_{i_{0}}f(\bm{w})=\sum_{0\leq l<
[... 3633 more characters cut ...]
````

## ASSISTANT  2026-12-26T09:19:51

The norm check can be made complete instead of a sketch. One thing to settle first is what "symmetric" means in the paper's splitting of third order cumulants.

### TOOL CALL Bash  2026-12-26T09:19:54

````
command:
cd /WORK; F=/PAPERS/1705.10661.txt; clean(){ sed -E 's/\\kern-1\.07639pt//g; s/\\mathrel\{\\vbox\{\\hbox\{\\scriptsize\.\}\\hbox\{\\scriptsize\.\}\}\}//g; s/\\left\\lvert\\left\\lvert\\left\\lvert/|||/g; s/\\right\\rvert\\right\\rvert\\right\\rvert/|||/g; s/\\lvert\\lvert\\lvert/|||/g; s/\\rvert\\rvert\\rvert/|||/g'; }; grep -n "{cd}\|{dc}\|{cc}\|_{dd}" $F | cut -d: -f1 | tr '\n' ' '; echo; grep -n "symmetric function\|kappa_{dd}" $F | cut -c1-80; for l in $(grep -n "kappa_{dd}\|_{dd}" $F | cut -d: -f1 | awk '$1>460'); do echo "--$l"; sed -n "$((l-3)),$((l+3))p" $F | clean | cut -c1-1300; done | head -60; sed -n 230,242p $F | clean | cut -c1-500
````

### TOOL RESULT  2026-12-26T09:19:54

````
438 440 442 443 895 897 1393 
438:\left\lvert\kern-1.07639pt\left\lvert\kern-1.07639pt\left\lvert\kappa\right\
440:and the infimum is taken over all decompositions of $\kappa$ in four symmetr
2437:Our pre-cumulants $K(X;\bm{Y})$ and their centered versions $K(X;\bm{Y})-\k
###### Assumption (A) (Bounded expectation) .

There exists some constant $C$ such that $\left\lVert A\right\rVert\leq C$ for all $N$.

###### Assumption (B) (Finite moments) .

For all $q\in\mathbb{N}$ there exists a constant $\mu_{q}$ such that $\E\left\lvert w_{\alpha}\right\rvert^{q}\leq\mu_{q}$ for all $\alpha.$

Next, we formulate our conditions on the correlation decay conveniently phrased in terms of the multivariate cumulants $\kappa$ of random variables of $\set{w_{\alpha}}{\alpha\in I}$. In Appendix A
we recall the definition and some basic properties of multivariate cumulants. First we present a simple condition in terms of a tree type $\rho$-mixing decay of the cumulants with respect to the standard Euclidean metric on $[N]^{2}$. Later, in Section 2.5 , we formulate weaker and more general conditions which we actually use for the proof of our results but their formulation
is quite involved, so for
the sake of clarity we first rather state simpler but more restrictive assumptions.
````

### TOOL CALL Bash  2026-12-26T09:19:55

````
command:
cd /WORK; sed -n 144,197p out/verify.py; grep -n "Why the theorem applies" out/proof.md; grep -n "Closest earlier result\|Not covered" out/proof.md; wc -c out/summary.json; grep -n "error\|bounds quoted" out/proof.md | grep -n "4.1" | cut -c1-160
````

### TOOL RESULT  2026-12-26T09:19:55

````
def claim3():
    ok = True; rng = np.random.default_rng(3); rq = lambda: Fr(int(rng.integers(-9, 10)), int(rng.integers(1, 8)))
    neg = 0
    for N in (2, 3, 4):
        for _ in range(4):
            X = [[None]*N for _ in range(N)]
            for i in range(N):
                for j in range(i, N): X[i][j] = X[j][i] = Q2(rq(), rq())
            z = Q2(rq(), rq()+Fr(1, 3)); eta = Fr(int(rng.integers(1, 9)), 5)
            sh = lambda M, w: [[M[i][j]-(w if i == j else 0) for j in range(N)] for i in range(N)]
            Y, Xs = sh(X, z), herm(X); Ys = sh(Xs, z.conj())
            add = lambda M: [[M[i][j]+(eta**2 if i == j else 0) for j in range(N)] for i in range(N)]
            R, P0 = inv_det(add(mul(Ys, Y))); Rt, _ = inv_det(add(mul(Y, Ys)))
            ok &= all(R[i][j] == Rt[j][i] for i in range(N) for j in range(N))          # Lemma 1.1(b)
            G21 = mul(R, Ys); t = tr(R)*Q2(eta/N); Q = tr(mul(X, G21))*Q2(Fr(1, N))-t*t  # m^2 = -t^2
            # d/dz of log det((X*-zbar)(X-z)+eta^2), zbar kept fixed: the determinant is a polynomial of degree N in z.
            # Its derivative at z is obtained by exact interpolation from N+1 values, without the trace formula.
            pts = [Fr(j) for j in range(N+1)]; val = [P0]+[inv_det(add(mul(Ys, sh(X, z+Q2(p)))))[1] for p in pts[1:]]
            der = Q2(0)
            for j in range(N+1):              # derivative at 0 of the Lagrange basis polynomials
                den = Fr(1)
                for k in range(N+1):
                    if k != j: den *= pts[j]-pts[k]
                num = Fr(0)
                for l in range(N+1):
                    if l != j:
                        pr = Fr(1)
                        for k in range(N+1):
                            if k not in (j, l): pr *= -pts[k]
                        num += pr
                der = der+val[j]*Q2(num/den)
            lhs = z*der*P0.inv(); rhs = Q2(N)*(Q2(1)-Q2(eta)*t-t*t-Q)
            ok &= lhs == rhs; neg += (lhs == rhs+Q2(N)*Q)       # negative control: the equation without Q
    ok &= neg == 0
    # covariance operator by complete enumeration of a discrete law, N = 3: off-diagonal (+-1 +-i)/sqrt(2N), diagonal +-3/sqrt(2N)
    N = 3; A = rng.integers(-5, 6, (2*N, 2*N))+1j*rng.integers(-5, 6, (2*N, 2*N)); A22 = A[N:, N:]; A21 = A[N:, :N]
    S1 = np.zeros((N, N), complex); S2 = S1.copy(); cnt = 0; off = [1+1j, 1-1j, -1+1j, -1-1j]
    for e in itertools.product(off, repeat=3):
        for dg in itertools.product((3, -3), repeat=3):
            X = np.diag(np.array(dg, complex)); X[0, 1] = X[1, 0] = e[0]; X[0, 2] = X[2, 0] = e[1]; X[1, 2] = X[2, 1] = e[2]
            S1 += X@[email redacted]().T; S2 += X@A21@X; cnt += 1
    # entries times sqrt(2N) are Gaussian integers, so all sums are exact. v = u = 9/2.
    I = np.eye(N); full = 2*(np.trace(A22)*I+A22.T)+2*(4.5-2)*np.diag(np.diag(A22))
    ok &= np.array_equal(S1, cnt*full) and np.array_equal(S2, cnt*9*np.diag(np.diag(A21)))
    ok &= not np.array_equal(S1, cnt*(full-2*A22.T))            # negative control: transposed term left out
    claim(3, ok, "exact equation z d_z h = N(1 - eta t - t^2 - Q) and covariance operator S[G] (Lemmas 1.1, 1.2, 2.1), rational arithmetic")

# ================================================================ CLAIM 4
def tstar(r, eta):
    lo, hi = max(0., math.sqrt(max(0., 1-r*r))-eta), 1/eta
    for _ in range(200):
        mid = (lo+hi)/2
        if mid*(r*r-1+(mid+eta)**2) > eta: hi = mid
        else: lo = mid
70:*Why the theorem applies.* It is stated for $H=A+\mathcal N^{-1/2}\mathcal W$ of size $\mathcal N$ with $A$ deterministic, under their Assumptions (A) (bounded $\|A\|$), (B) (finite moments), (D) (decay of higher correlations), and with the cumulant norms of (C) (in the Hermitian case (C)') as prefactors. Flatness (E) is not assumed there. Here $\mathcal N=2N$, $A=-Z$ with $\|Z\|=r\le R_0$, and $\mathcal W=\sqrt{2N}W$. Each entry of $\mathcal W$ is identically zero or depends only on one variable $
[... 3532 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T09:20:02

````
command:
cd /WORK; F=/PAPERS/1705.10661.txt; clean(){ sed -E 's/\\kern-1\.07639pt//g; s/\\left\\lvert\\left\\lvert\\left\\lvert/|||/g; s/\\right\\rvert\\right\\rvert\\right\\rvert/|||/g; s/\\lvert\\lvert\\lvert/|||/g; s/\\rvert\\rvert\\rvert/|||/g'; }; sed -n 885,900p $F | clean | cut -c1-1800; echo ----; sed -n 1370,1400p $F | clean | cut -c1-1600; echo; sed -n 1,38p out/verify.py
````

### TOOL RESULT  2026-12-26T09:20:02

````
where $\eta=\Im z$. This identity follows directly from the spectral theorem. In the physics literature it is often called Ward identity and we will refer to it with this name. Notice that a sum of order $N$ is reduced to a $1/\eta$ factor, so the Ward identity effectively gains a factor of $1/(N\eta)$ over the naive power counting. However, this effect is available only if off-diagonal elements of the resolvent are summed up, the same reduction would not take place in the sum $\sum_{a}\left\lvert G_{aa}\right\rvert^{2}$ which remains of order $N$. So the precise index structure is important. The next calculation shows this effect in the simplest case.

#### Exemplary gain through self-energy renormalization

We now give a short calculation to
demonstrate the role of self-energy renormalization term $SS[G]G$ while computing $\E\braket{D}^{2}$.
Notice that

(4.4)

$\braket{D}=\frac{1}{N}\sum_{a}\big[\sum_{b}\frac{w_{ab}}{\sqrt{N}}G_{ba}+(SS[G]G)_{aa}\big]=\frac{1}{N}\sum_{a,b}\big[\frac{w_{ab}}{\sqrt{N}}G_{ba}-\sum_{c,d}\frac{\kappa(ab,cd)}{N}\partial_{cd}G_{ba}\big]$

is the sum of terms of the form $w_{i}f$ plus their self-energy renormalization $-N^{-1}\sum_{c,d}\kappa(ab,cd)\partial_{cd}G_{ba}$
where $i=(a,b)$ and $f=G_{ab}$. We note that ( 4.4 ) is the direct analogue of the self-energy renormalization in the toy-model discussed in Section 3.3 , see ( 3.18 ). In ( 4.4 ) we expanded $SS[V]=\sum_{\alpha,\beta}N^{-1}\kappa(\alpha,\beta)\Delta^{\alpha}V\Delta^{\beta}$ and used the fact that the resolvent derivative reads $\Delta_{\alpha}G=-G\Delta^{\alpha}G$. Thus one should think of $SS[G]G$ as being the matrix self-energy renormalization of $N^{-1/2}WG$. To present this example in the simplest form, we assume that $W$ is a Gaussian random matrix which automatically makes all higher order cumulants vanish. We find

$\E\braket{D}^{2}=N^{-1}\sum_{\alpha_{1},\beta_{1}}\kappa(\alpha_{1},\beta_{1})\E\braket{\Delta^{\alpha_{1}}G}\braket{\Delta^{\beta_{1}}G}+N^{-2}\sum_{\alpha_{1},\beta_{1}}\kappa(\alpha_{1},\beta_{1})\sum_{\alpha_{2},\beta_{2}}\kappa(\alpha_{2},\beta_{2})\E\braket{\Delta^{\alpha_{1}}G\Delta^{\beta_{2}}G}\braket{\Delta^{\alpha_{2}}G\Delta^{\beta_{1}}G},$
----

$\displaystyle\immediate\immediate\immediate\immediate\immediate\immediate\immediate\immediate\immediate\immediate\immediate\hbox{\lower 17.8341pt\hbox{{\lxSVG@includegraphics{}{}{graphs/tikz-figure42.pdf}}}}\Bigg|\immediate\immediate\immediate\immediate\immediate\immediate\immediate\immediate\immediate\immediate\immediate\hbox{\lower 17.8341pt\hbox{{\lxSVG@includegraphics{}{}{graphs/tikz-figure43.pdf}}}}\quad\Bigg|\immediate\immediate\immediate\immediate\immediate\immediate\immediate\immediate\immediate\immediate\immediate\hbox{\lower 17.8341pt\hbox{{\lxSVG@includegraphics{}{}{graphs/tikz-figure44.pdf}}}}$

and observe that in all but the fifth graph we can gain a factor of $\psi$ for every marked edge using the first term in the norm $|||\kappa|||_{3}^{\text{av}}$. For example, in the second graph this follows from

$\sum_{\alpha_{1},\alpha_{2},\alpha_{3}}\left\lvert\kappa(\alpha_{1},\alpha_{2},\alpha_{3})G_{ca_{3}}G_{b_{3}d}G_{b_{1}a_{1}}G_{b_{2}a_{2}}\right\rvert\lesssim|||\kappa|||_{3}^{\text{av}}\sqrt{\sum_{\alpha_{2}}\left\lvert G_{b_{2}a_{2}}\right\rvert^{2}}\sqrt{\sum_{\alpha_{3}}\left\lvert G_{ca_{3}}G_{b_{3}d}\right\rvert^{2}}\lesssim|||\kappa|||_{3}^{\text{av}}N^{2}\psi^{3}$

and in third graph from

$\sum_{\alpha_{1},\alpha_{2},\alpha_{3}}\left\lvert\kappa(\alpha_{1},\alpha_{2},\alpha_{3})G_{b_{1}a_{2}}G_{b_{2}a_{1}}G_{b_{3}a_{3}}\right\rvert\lesssim\sum_{\alpha_{2},\alpha_{3}}\left\lvert G_{b_{3}a_{3}}\right\rvert\sum_{\alpha_{1}}\left\lvert\kappa(\alpha_{1},\alpha_{2},\alpha_{3})\right\rvert\lesssim|||\kappa|||_{3}^{\text{av}}N^{2}\psi,$

where $c$ and $d$ are the connected indices from the white vertices in the graph. The computations for the other graphs are identical. We note that the markings we chose above are not the only ones possible. Fo
[... 3695 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T09:20:31

````
command:
cd /WORK; cat > out/src/edge_decay.py <<'E'
#!/usr/bin/env python3
"""Deviation of the edge density of X from the exact Gaussian density at the same N, for several N.
Run: python3 -I edge_decay.py VERIFY_PY OUTFILE [WORKERS]. Bins of sqrt(N)(|lambda|-1) from -1.5 to 1.5."""
import os, sys, importlib.util, time
os.environ["OMP_NUM_THREADS"] = "1"; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
from multiprocessing import Pool
from scipy.integrate import quad
src = open(sys.argv[1]).read().split("# ================================================================ CLAIM 1")[0]
exec(src)                                          # entry laws and the exact Gaussian density only
E = np.arange(-1.5, 1.51, .5)
def work(a):
    law, N, n, seed = a; rng = np.random.default_rng([seed, N, len(law), ord(law[-1])])
    H = np.array([np.histogram(np.sqrt(N)*(abs(np.linalg.eigvals(sample(law, N, rng)))-1), E)[0] for _ in range(n)])/np.sqrt(N)
    return law, N, n, H.sum(0), (H**2).sum(0)
def exact(N):
    return np.array([quad(lambda x: 2*rho_over_r(N, N*(1+x/np.sqrt(N))**2)*(1+x/np.sqrt(N)), a, a+.5)[0] for a in E[:-1]])
if __name__ == "__main__":
    sizes = {25: 60000, 50: 40000, 100: 24000, 200: 9000, 400: 3000}; W = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    jobs = [(law, N, n//60, s) for law in ["gauss"]+LAWS for N, n in sizes.items() for s in range(60)]
    jobs.sort(key=lambda j: -j[1]**3*j[2]); acc = {}
    with Pool(W) as p:
        for law, N, n, a, b in p.imap_unordered(work, jobs):
            c = acc.setdefault((law, N), [0, 0, 0]); c[0] += n; c[1] = c[1]+a; c[2] = c[2]+b
    with open(sys.argv[2], "w") as f:
        for law in ["gauss"]+LAWS:
            for N in sizes:
                n, a, b = acc[law, N]; m = a/n; se = np.sqrt((b/n-m*m)/n); d = m-exact(N); k = np.argmax(abs(d))
                f.write(f"{law:6s} N={N:4d} n={n:6d} dev={np.round(d,4)} se_max={se.max():.4f} maxdev={abs(d[k]):.4f} sqrt(N)*maxdev={np.sqrt(N)*abs(d[k]):.3f}\n")
E
nproc; uptime; time timeout 600 python3 -I out/src/edge_decay.py out/verify.py out/runs/edge_decay.txt 30 > runs/decay.log 2>&1; tail -3 runs/decay.log; cat out/runs/edge_decay.txt

timeout:
590000
````

### TOOL RESULT  2026-12-26T09:22:37

````
1
 09:20:31 up 25 days, 10:30,  4 users,  load average: 54.18, 60.18, 56.86

real	2m5.991s
user	61m52.165s
sys	0m43.308s
gauss  N=  25 n= 60000 dev=[-0.0028  0.0036 -0.0008 -0.0006 -0.0002  0.0007] se_max=0.0013 maxdev=0.0036 sqrt(N)*maxdev=0.018
gauss  N=  50 n= 39960 dev=[-0.0002  0.0002  0.0002 -0.0016  0.0014 -0.0001] se_max=0.0014 maxdev=0.0016 sqrt(N)*maxdev=0.011
gauss  N= 100 n= 24000 dev=[ 0.0012 -0.0012 -0.0002  0.0009 -0.001  -0.0002] se_max=0.0016 maxdev=0.0012 sqrt(N)*maxdev=0.012
gauss  N= 200 n=  9000 dev=[-0.0019 -0.0018 -0.0025  0.0011 -0.0012  0.0007] se_max=0.0022 maxdev=0.0025 sqrt(N)*maxdev=0.036
gauss  N= 400 n=  3000 dev=[-0.0017  0.0033  0.002   0.0015 -0.0001 -0.0016] se_max=0.0033 maxdev=0.0033 sqrt(N)*maxdev=0.065
bern   N=  25 n= 60000 dev=[ 0.049   0.0558  0.0281 -0.0325 -0.0644 -0.0448] se_max=0.0013 maxdev=0.0644 sqrt(N)*maxdev=0.322
bern   N=  50 n= 39960 dev=[ 0.0323  0.0324  0.0039 -0.0327 -0.0492 -0.0323] se_max=0.0014 maxdev=0.0492 sqrt(N)*maxdev=0.348
bern   N= 100 n= 24000 dev=[ 0.0214  0.0128 -0.0037 -0.0299 -0.0371 -0.0232] se_max=0.0016 maxdev=0.0371 sqrt(N)*maxdev=0.371
bern   N= 200 n=  9000 dev=[ 0.0078  0.0054 -0.0059 -0.0237 -0.0277 -0.0169] se_max=0.0022 maxdev=0.0277 sqrt(N)*maxdev=0.391
bern   N= 400 n=  3000 dev=[ 0.008  -0.0019 -0.0113 -0.0213 -0.0188 -0.0105] se_max=0.0032 maxdev=0.0213 sqrt(N)*maxdev=0.427
skew   N=  25 n= 60000 dev=[ 0.0241  0.0339  0.0298  0.0131 -0.0075 -0.011 ] se_max=0.0013 maxdev=0.0339 sqrt(N)*maxdev=0.169
skew   N=  50 n= 39960 dev=[ 0.0185  0.0227  0.0177  0.0002 -0.0105 -0.0094] se_max=0.0014 maxdev=0.0227 sqrt(N)*maxdev=0.160
skew   N= 100 n= 24000 dev=[ 0.0143  0.0137  0.0061 -0.0042 -0.0108 -0.0071] se_max=0.0016 maxdev=0.0143 sqrt(N)*maxdev=0.143
skew   N= 200 n=  9000 dev=[ 0.0093  0.0045  0.0015 -0.0045 -0.0073 -0.0057] se_max=0.0022 maxdev=0.0093 sqrt(N)*maxdev=0.132
skew   N= 400 n=  3000 dev=[ 0.0051  0.005  -0.0077 -0.0024 -0.0041 -0.0029] se_max=0.0032 maxdev=0.0077 sqrt(N)*maxdev=0.153
skew2  N=  25 n= 60000 dev=[ 0.0299  0.0136 -0.0267 -0.0662 -0.0712 -0.0415] se_max=0.0013 maxdev=0.0712 sqrt(N)*maxdev=0.356
skew2  N=  50 n= 39960 dev=[ 0.0146  0.0011 -0.0281 -0.0528 -0.0514 -0.0294] se_max=0.0014 maxdev=0.0528 sqrt(N)*maxdev=0.373
skew2  N= 100 n= 24000 dev=[ 0.006  -0.0076 -0.0235 -0.0378 -0.037  -0.021 ] se_max=0.0016 maxdev=0.0378 sqrt(N)*maxdev=0.378
skew2  N= 200 n=  9000 dev=[ 0.0019 -0.0089 -0.0179 -0.0292 -0.0262 -0.0153] se_max=0.0022 maxdev=0.0292 sqrt(N)*maxdev=0.414
skew2  N= 400 n=  3000 dev=[ 0.0026 -0.0084 -0.0133 -0.0261 -0.0145 -0.0121] se_max=0.0032 maxdev=0.0261 sqrt(N)*maxdev=0.522
````

### TOOL CALL Bash  2026-12-26T09:23:35

````
command:
cd /WORK; cat > runs/fix4.py <<'E'
import re
def sub(path, pairs):
    s=open(path).read()
    for a,b in pairs:
        assert s.count(a)==1,(path,s.count(a),a[:70]); s=s.replace(a,b)
    open(path,"w").write(s)
v=open("out/verify.py").read()
i=v.index("    # (iii) independent test: eigenvalues"); j=v.index("# ================================================================ CLAIM 2")
new='''    # (iii) simulation, independent of the proof: edge density of X minus the exact Gaussian density at the same N.
    # For discrete laws this deviation is a real finite N effect, many standard errors large. The theorem says that it tends
    # to 0, so the test is its decay: c = <dev_100, dev_25>/|dev_25|^2 is near 1 if the deviation persists.
    E = np.arange(-1.5, 1.51, .5); rng = np.random.default_rng(11)
    bins = lambda dens, N: np.array([quad(lambda x: dens(x, N)*(1+x/np.sqrt(N)), a, a+.5)[0] for a in E[:-1]])
    exact = {N: bins(lambda x, N: 2*rho_over_r(N, N*(1+x/np.sqrt(N))**2), N) for N in (25, 100)}
    gin = bins(lambda x, N: erfc(np.sqrt(2)*x), 100)
    info("bins of sqrt(N)(|lambda|-1), Gaussian exact N=100:", np.round(exact[100], 3))
    def ginibre(N): return offdiag("bern", (N, N), rng)/np.sqrt(N)          # no symmetry, outside the theorem
    for law in ["gauss"]+LAWS+["control"]:
        dev, se = {}, {}
        for N, n in ((25, 6000), (100, 1500)):
            H = np.array([np.histogram(np.sqrt(N)*(abs(np.linalg.eigvals(ginibre(N) if law == "control" else sample(law, N, rng)))-1), E)[0]
                          for _ in range(n)])/np.sqrt(N)
            m = H.mean(0); dev[N] = m-exact[N]; se[N] = H.std(0).max()/np.sqrt(n)
        big = {N: np.max(abs(dev[N])) for N in dev}; neg = np.max(abs(m-gin))
        c = dev[100]@dev[25]/(dev[25]@dev[25]); cs = se[100]/np.linalg.norm(dev[25])
        info(f"law {law:7s} max deviation N=25: {big[25]:.4f} = {big[25]/se[25]:.1f} s.e., N=100: {big[100]:.4f} = {big[100]/se[100]:.1f} s.e."
             + ("" if law == "gauss" else f", ratio c = {c:.2f} +- {cs:.2f}") + f", distance to the Ginibre profile {neg:.3f}")
        if law == "gauss": ok &= all(big[N] < 4*se[N] for N in big)
        elif law == "control": ok &= c > .85                                # negative control: here the deviation persists
        else: ok &= c < .75 and big[100] < big[25]
        if law != "control": ok &= neg > 2.5*big[100] and neg > 10*se[100]  # negative control: the Ginibre profile is rejected
    claim(1, ok, "consistency test of Theorem 1 (universality, proved in proof.md): index patterns by enumeration, exponent arithmetic of the proof recomputed, decay of the finite N deviation for three discrete laws. Not a verification of the theorem")

'''
v=v[:i]+new+v[j:]
open("out/verify.py","w").write(v)
sub("out/verify.py",[
("    # (ii) exponents, xi = 0\n","    # (ii) exponents, xi = 0. This recomputes the arithmetic of the proof. It is not an independent check of the estimates.\n"),
('claim(2, ok, "limit profile','claim(2, ok, "numerical check of the limit profile'),
('claim(4, ok, "edge local law','claim(4, ok, "consistency test of the edge local law'),
('claim(5, ok, "small singular values','claim(5, ok, "consistency test of the small singular value bound'),
('''    claim(3, ok, "exact equation z d_z h = N(1 - eta t - t^2 - Q) and covariance operator S[G] (Lemmas 1.1, 1.2, 2.1), rational arithmetic")''',
'''    ok &= cumulant_norms()
    claim(3, ok, "exact equation z d_z h = N(1 - eta t - t^2 - Q), covariance operator S[G] (Lemmas 1.1, 1.2, 2.1), rational arithmetic, and orbit counts of the cumulant norms (Lemma 2.2a), integer arithmetic")'''),
("def claim3():\n",'''def cumulant_norms():
    """Lemma 2.2a: norms (2.8b), (2.8c) of arXiv 1705.10661 for kappa = 1 on tuples of labels in one orbit, exact counts."""
    ok = True; ctrl = []
    for N in (2, 4, 8, 16):
        n = 2*N; hat = lambda x: (x+N) % n
        direct = lambda p: {p, (hat(p[0]), hat(p[1]))}
        orbit = lambda p: direct(p) | {(hat(p[1]), hat(p[0])), (p[1], p[0])}
        labels = [(x, y) for x in range(n) for y in range(n) if (x < N) != (y < N)]
        ty = lambda p, q: "d" if q in direct(p) else "c"
        out = {k: {} for k in ("dd", "dc", "cd", "cc")}; wrong = {}
        for p in labels:
            for q in orbit(p):
                ok &= ty(p, q) == ty(q, p)
                for r in orbit(p):
                    k = ty(p, q)+ty(p, r)
                    ok &= (ty(q, r) == "d") == (ty(p, q) == ty(p, r))       # number of cross pairs is even
                    key = {"dd": (q[1], r[0]), "cc": (q[1], r[0]), "cd": (r[1], p[0]), "dc": (p[1], q[0])}[k]
                    out[k][key] = out[k].get(key, 0)+1
                    if k == "cd": wrong[q[1], r[0]] = wrong.get((q[1], r[0]), 0)+1
        sq = {k: Fr(sum(c*c for c in o.values()), n*n) for k, o in out.items()}
        ok &= all(s <= 16 for s in sq.values())                              # each norm at most 4
        ctrl.append(Fr(sum(c*c for c in wrong.values()), n*n))
    info("cumulant norms of order 3, squared, N=16:", {k: float(s) for k, s in sq.items()}, " control (part cd in the norm dd), N=2,4,8,16:", [float(x) for x in ctrl])
    return ok and all(b > 1.5*a for a, b in zip(ctrl, ctrl[1:]))             # negative control: grows like N
def claim3():
'''),
])
p=open("out/proof.md").read().split("\n")
k=[i for i,l in enumerate(p) if l.startswith("*Why the theorem applies.*")]; assert len(k)==1
p[k[0]]=r"""*Form of the bounds in the source.* Theorem 4.1 there is stated under Assumptions (A) (bounded $\|A\|$), (B) (finite moments) and (D) (decay of higher correlations) for $H=A+\mathcal N^{-1/2}\mathcal W$ of size $\mathcal N$ with $A$ deterministic. Flatness (E) is not assumed. Its two bounds (4.1a) and (4.1b) carry the prefactors $1+\|\kappa\|_2^{iso}+\|\kappa\|^{iso}_{\le R}$ and $1+\|\kappa\|_2^{iso}+\|\kappa\|^{av}_{\le R}$ with $R=4p/\mu$, and (4.1b) also carries a factor $\langle w\rangle$, which is of the size $1+|w|$. For $|w|\le C$ this factor is bounded. The prefactors are bounded by a constant depending on $p$ by the next lemma. So all three are absorbed in $C_{\varepsilon,p}$, and the bounds take the form stated above.

Here $\mathcal N=2N$, $A=-Z$ with $\|Z\|=r\le R_0$, and $\mathcal W=\sqrt{2N}W$. So (A) and (B) hold. For complex Hermitian $\mathcal W$ the norms are applied to the cumulants of the real and imaginary parts (Appendix C there, (C.3) and Assumption (C)').

**Lemma 2.2a (cumulant norms).** For $\mathcal W=\sqrt{2N}W$, Assumption (D) holds for large $N$ with any fixed $\mu<\frac12$, and for every $k$ the norms $\|\kappa\|_k^{av}$ and $\|\kappa\|_k^{iso}$ of (2.8) in arXiv 1705.10661, applied as in (C.3), are at most $C_k$.

*Proof.* Write $\hat{\hat a}=a$. Labels $(x,y)$ with both indices in the same block have entry zero and are ignored. The labels that carry the variable $X_{ab}$ or its conjugate are $(a,\hat b),(b,\hat a),(\hat b,a),(\hat a,b)$. This is the orbit of $(a,\hat b)$ under the group of the four maps
$$(x,y)\mapsto(x,y),\quad(\hat x,\hat y),\quad(\hat y,\hat x),\quad(y,x).$$
Call two labels in one orbit *direct* if one of the first two maps relates them, and *cross* otherwise. The first two maps form a subgroup of index two, so being direct is an equivalence relation on an orbit with at most two classes. If $a=b$, the orbit has two labels and they are direct.

*Assumption (D).* Let all $\mathcal N_k(\alpha)$ be the orbit of $\alpha$. It has at most $4\le\mathcal N^{1/2-\mu}$ elements for large $N$. The function $f$ in (D) depends only on entries outside the orbits of $\alpha_1,\dots,\alpha_q$. It is independent of $g_1,\dots,g_q$, so the cumulant is zero.

*Notation.* Fix $k$ and a choice of real or imaginary part for each of the $k$ labels. There are $2^k$ choices, so it suffices to treat one. By (B), $|\kappa(\alpha_1,\dots,\alpha_k)|\le c_k$. The cumulant vanishes unless all $k$ labels lie in one orbit, because different orbits carry independent variables. So if one label is given, at most $4^{k-1}$ choices of the others give a nonzero term.

*Averaged norms, $k=2$ and $k\ge4$, and isotropic norms, $k\ge3$.* The norm $\|\kappa\|_2^{av}$ is the operator norm of the matrix $|\kappa(\alpha,\beta)|$, which has row and column sums at most $4c_2$. By Schur's test it is at most $4c_2$. For $k\ge4$, $\|\kappa\|_k^{av}=\mathcal N^{-2}\sum|\kappa|\le4^{k-1}c_k$. For $k\ge3$, $\|\kappa\|_k^{iso}$ is the operator norm of the matrix $\sum_{\alpha_1,\dots,\alpha_{k-2}}|\kappa(\alpha_1,\dots,\alpha_{k-2},\cdot,\cdot)|$. Its row and column sums are at most $4^{k-1}c_k$, and Schur's test applies again. The first term of $\|\kappa\|_3^{av}$ is bounded in the same way.

*Isotropic norm, $k=2$.* Let $\kappa_d$ be $\kappa$ restricted to direct pairs and $\kappa_c$ the rest. Let $\|x\|\le1$. For the direct part the matrix is $A(i,j)$, the Euclidean norm in $l$ of $\sum_ax_a\kappa_d(ai,lj)$. It vanishes unless $j\in\{i,\hat i\}$, and the component $l$ is at most $c_2(|x_l|+|x_{\hat l}|)$. So $A(i,j)\le2c_2$. The matrix has at most two nonzero entries in each row and column, and $\|A\|\le4c_2$. For the cross part it is $A(i,j)$, the norm in $l$ of $\sum_ax_a\kappa_c(ai,jl)$. A cross pair $(a,i),(j,l)$ has $(j,l)=(\hat i,\hat a)$ or $(i,a)$. So again $A(i,j)=0$ unless $j\in\{i,\hat i\}$, the component $l$ is at most $c_2(|x_l|+|x_{\hat l}|)$, and $\|A\|\le4c_2$.

*Second term of the averaged norm, $k=3$.* Split $\kappa=\kappa_{dd}+\kappa_{dc}+\kappa_{cd}+\kappa_{cc}$, where the first letter is the type of the pair $(\alpha_1,\alpha_2)$ and the second letter the type of $(\alpha_1,\alpha_3)$. Since there are at most two classes, $(\alpha_2,\alpha_3)$ is direct for $dd$ and for $cc$. With $\alpha_i=(a_i,b_i)$, the norms are $\mathcal N^{-1}$ times the square root of a sum over two outer indices of the square of an inner sum. The outer indices are $(b_2,a_3)$ for $dd$ and $cc$, $(b_3,a_1)$ for $cd$, and $(b_1,a_2)$ for $dc$. In each case they are one second coordinate and one first coordinate of the two labels of a *direct* pair. For a direct pair $(a,b),(a',b')$ we have $a\in\{a',\hat a'\}$ and $b'\in\{b,\hat b\}$, and $(a',b')$ is $(a,b)$ or $(\hat a,\hat b)$. So given $b$ and $a'$ there are at most two such pairs. The third label has at most two values, since its type is fixed. So the inner sum is at most $4c_3$, and the norm is at most $\mathcal N^{-1}(\mathcal N^2\cdot16c_3^2)^{1/2}=4c_3$. $\square$

The paper calls the four parts symmetric functions. Its proof (Section 4, the bound for the fifth graph after (4.34)) uses only the size of the four norms, so no further symmetry of the parts is needed. The third order cumulants of a Wigner matrix split in the same way. The authors treat this type of symmetry themselves. In the paragraph after Example 2.13 (fourfold symmetry) they state that (C) and (D) also hold for symmetries that identify $w_{a,b}$ with $w_{f_1(a),f_2(b)}$ and $w_{g_1(b),g_2(a)}$ for a finite collection of functions. Here $f_1,f_2,g_1,g_2$ are all the block swap $x\mapsto\hat x$, with a complex conjugation in the first case. They add that the replacement of flatness has to be checked case by case. Flatness is not used here, since Section 4 below replaces the stability analysis."""
open("out/proof.md","w").write("\n".join(p))
sub("out/proof.md",[
("All moments are finite: $E|","Light-tailed is taken to mean that all moments are bounded uniformly in $N$: $E|"),
("The rate $N^{-1/16+\\xi}$ is not claimed to be sharp.","The rate $N^{-1/16+\\xi}$ is not claimed to be sharp. In simulations the deviation from the Gaussian density at the same $N$ is much smaller and falls by a factor between 2.7 and 4.4 from $N=25$ to $N=400$ (file `runs/edge_decay.txt`)."),
])
sub("out/sources.md",[
("https://arxiv.org/abs/1907.13631 : ","https://arxiv.org/abs/1907.13631 : background only, not used in the final proof. "),
("https://arxiv.org/abs/1102.1476 : ","https://arxiv.org/abs/1102.1476 : background only, not used in the final proof. "),
("Theorem 4.1, Remarks 4.2 and 4.3, Corollary 2.3, Example 2.13, Appendix C.","Theorem 4.1, Remarks 4.2 and 4.3, Corollary 2.3, Example 2.13 and the paragraph after it, the use of the third order norm after (4.34), Appendix C."),
("The least singular value theorem of arXiv 1102.1476 is not used in the proof.","The final proof uses only arXiv 1705.10661 and, for the limit, arXiv 2511.21643. The local law of arXiv 1907.13631 and the least singular value theorem of arXiv 1102.1476 are background and are not used."),
])
sub("out/README.md",[
("and all moments of sqrt(N) X_ab bounded.","and light tails. Light-tailed is taken to mean that all moments of sqrt(N) X_ab are bounded uniformly in N."),
("All five are proved in `proof.md`. The program checks the exact parts of the argument and tests the statements on random matrices. It does not replace the proof.",
"All five are proved in `proof.md` (claim 2 with a quoted Gaussian density). The program does not replace the proof. For claim 3 it checks the identities in exact arithmetic. For claim 2 it checks the limit numerically. For claims 1, 4 and 5 it gives consistency tests, not verifications: it enumerates the index patterns, recomputes the exponents of the proof, and tests the statements on random matrices of moderate size. For discrete laws the edge density at finite N differs from the Gaussian one by a real finite N effect (for Bernoulli entries about 0.037 at N = 100, more than 5 standard errors in the checker). The checker therefore tests that this deviation decays with N."),
("`runs/lemma_scales.txt`, `runs/h_spread.txt`.","`runs/edge_decay.txt` (deviation from the exact Gaussian density at the same N, N = 25 to 400), `runs/lemma_scales.txt`, `runs/h_spread.txt`."),
("the optimal rate (simulations suggest N^(-1/2))","the optimal rate (N^(-1/16+xi) is not claimed to be sharp, and in simulations the deviation decays much faster, by a factor between 2.7 and 4.4 from N = 25 to N = 400)"),
("Theorem 4.1 (bound on the error matrix, no flatness assumption)","Theorem 4.1 (bound on the error matrix, no flatness assumption, its cumulant norm conditions are verified in Lemma 2.2a)"),
])
E
python3 -I runs/fix4.py && (cd out && time timeout 118 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -A3 "cumulant norms\|law gauss\|law control" check_output.txt | cut -c1-330; grep CLAIM check_output.txt | cut -c1-110)
````

### TOOL RESULT  2026-12-26T09:25:02

````
real	1m27.351s
user	1m27.178s
sys	0m0.120s
exit 0
    cumulant norms of order 3, squared, N=16: {'dd': 4.0, 'dc': 3.75, 'cd': 3.75, 'cc': 3.75}  control (part cd in the norm dd), N=2,4,8,16: [2.0, 9.0, 24.5, 56.25]
CLAIM 3: PASS  exact equation z d_z h = N(1 - eta t - t^2 - Q), covariance operator S[G] (Lemmas 1.1, 1.2, 2.1), rational arithmetic, and orbit counts of the cumulant norms (Lemma 2.2a), integer arithmetic  [0s]
    N=100: sup over |s|<=4 of |rho/r - Theta| = 3.50e-02, times sqrt(N) = 0.350
    N=10000: sup over |s|<=4 of |rho/r - Theta| = 3.54e-03, times sqrt(N) = 0.354
    N=1000000: sup over |s|<=4 of |rho/r - Theta| = 3.54e-04, times sqrt(N) = 0.354
--
    law gauss   max deviation N=25: 0.0039 = 1.0 s.e., N=100: 0.0096 = 1.5 s.e., distance to the Ginibre profile 0.170
    law bern    max deviation N=25: 0.0655 = 15.3 s.e., N=100: 0.0388 = 6.1 s.e., ratio c = 0.46 +- 0.06, distance to the Ginibre profile 0.125
    law skew    max deviation N=25: 0.0305 = 7.3 s.e., N=100: 0.0145 = 2.3 s.e., ratio c = 0.23 +- 0.13, distance to the Ginibre profile 0.156
    law skew2   max deviation N=25: 0.0726 = 17.5 s.e., N=100: 0.0404 = 6.3 s.e., ratio c = 0.52 +- 0.06, distance to the Ginibre profile 0.124
    law control max deviation N=25: 0.1637 = 37.7 s.e., N=100: 0.1662 = 26.2 s.e., ratio c = 1.00 +- 0.02, distance to the Ginibre profile 0.015
CLAIM 1: PASS  consistency test of Theorem 1 (universality, proved in proof.md): index patterns by enumeration, exponent arithmetic of the proof recomputed, decay of the finite N deviation for three discrete laws. Not a verification of the theorem  [87s]
ALL CLAIMS PASS
CLAIM 3: PASS  exact equation z d_z h = N(1 - eta t - t^2 - Q), covariance operator S[G] (Lemmas 1.1, 1.2, 2.1
CLAIM 2: PASS  numerical check of the limit profile (1/pi)Theta(2 Re w) (Theorem 2): exact Gaussian density co
CLAIM 4: PASS  consistency test of the edge local law |t - t*| < N^xi/(N eta) (Proposition 4.1): characteristi
CLAIM 5: PASS  consistency test of the small singular value bound at the edge, int N phi P(s_min<eta) < N^xi (
CLAIM 1: PASS  consistency test of Theorem 1 (universality, proved in proof.md): index patterns by enumeration
ALL CLAIMS PASS
````

## ASSISTANT  2026-12-26T09:25:12

The checker passes, and the control behaves as intended (ratio 1.00 without symmetry, at most 0.52 with it). Remaining: `summary.json`, the log, run times, and one fresh prior-work search.

### TOOL CALL Bash  2026-12-26T09:25:22

````
command:
cd /WORK; grep -n 'braket{z}.*=.*1+\|braket{z}\\mathrel' /PAPERS/1705.10661.txt | cut -c1-200 | head -4
cat > runs/fix5.py <<'E'
import json
def sub(path, pairs):
    s=open(path).read()
    for a,b in pairs:
        assert s.count(a)>=1,(path,a[:70]); s=s.replace(a,b)
    open(path,"w").write(s)
sub("out/README.md",[("about 70 seconds on one core","about 90 seconds on one core"),
 ("by a factor between 2.7 and 4.4 from N = 25 to N = 400)","by a factor of about 2.7 to 4.4 from N = 25 to N = 400 in the largest of six bins)")])
sub("out/proof.md",[("falls by a factor between 2.7 and 4.4 from $N=25$ to $N=400$ (file","falls by a factor of about 2.7 to 4.4 from $N=25$ to $N=400$ in the largest of six bins (file")])
sub("out/verify.py",[("(fractions), and tests the final statements on random matrices with discrete entry laws.",
 "(fractions), and tests the final statements on random matrices with discrete entry laws. The lines for claims 1, 4 and 5\nare consistency tests of theorems, not verifications of them.")])
d=json.load(open("out/summary.json"))
d["result"]=d["result"].replace("and all moments of sqrt(N) X_ab bounded.","and light tails, meaning that all moments of sqrt(N) X_ab are bounded uniformly in N.")
assert "light tails, meaning" in d["result"]
d["checker_note"]="The theorems are proved in proof.md. verify.py checks the identities of claim 3 in exact arithmetic and the Gaussian limit of claim 2 numerically, and for claims 1, 4 and 5 it gives consistency tests on random matrices with three discrete laws, with negative controls, not verifications."
d["notes"]=[n for n in d["notes"] if not n.startswith("The simulations support")]
d["notes"].insert(2,"The conditions of the imported theorem (cumulant norms and decay of correlations) are verified in full in Lemma 2.2a for the block matrix of a complex symmetric X.")
d["notes"].insert(3,"The simulations are not part of the proof. For discrete laws the edge density at finite N has a real deviation from the Gaussian one (about 0.037 for Bernoulli entries at N = 100), and the checker tests that it decays with N.")
d["notes"].insert(4,"The rate N^(-1/16+xi) is not claimed to be sharp. The deviation seen in simulations is much smaller.")
d["sources"][0]=d["sources"][0].replace("Example 2.13 and Appendix C","Example 2.13 with the paragraph after it, Section 4 and Appendix C")
assert "paragraph after it" in d["sources"][0]
for k,v in d.items():
    t=v if isinstance(v,str) else " ".join(v); assert ";" not in t and "\\," not in t and "\\\\" not in t,k
assert len(d["title"])<=110
json.dump(d,open("out/summary.json","w"),indent=1,ensure_ascii=False)
E
python3 -I runs/fix5.py; python3 -I -c "
import re;t=open('out/summary.json').read();import json;d=json.loads(t);print(len(re.findall(r'\.(?=\s|$)',d['result'])),d['checker_note'])"
cp -r out runs/outcopy_$$ && (cd runs/outcopy_$$ && timeout 118 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; tail -1 check_output.txt; cp check_output.txt ../../out/check_output.txt)
rm -r runs/outcopy_$$; grep -n "2.2a\|Lemma 2.2" out/proof.md | cut -c1-120; grep -nE "(^|[^&]);" out/*.md | head -5; du -sh out
````

### TOOL CALL WebSearch  2026-12-26T09:25:22

````
query:
edge universality complex symmetric random matrices proof AI† non-Hermitian spectral edge general entries 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-26T09:25:23

````
query:
github.io OR zenodo "complex symmetric" random matrix edge universality eigenvalue density Bernoulli entries local law

mode:
standard
````

### TOOL RESULT  2026-12-26T09:26:48

````
220:The normalized trace of an $N\times N$ matrix is denoted by $\braket{A}\mathrel{\vbox{\hbox{\scriptsize.}\hbox{\scriptsize.}}}=N^{-1}\Tr A$. Sometimes we will also use the notation $\braket{z}\mat
1073:$\displaystyle\left\lvert\Omega\right\rvert\leq_{p,\mu}N^{-p}\braket{z}^{-p}\bigg[\prod_{k=1}^{p}\lVert\Lambda^{(k)}\rVert\bigg](1+\left\lvert\kern-1.07639pt\left\lvert\kern-1.07639pt\left\lvert 
7 The theorems are proved in proof.md. verify.py checks the identities of claim 3 in exact arithmetic and the Gaussian limit of claim 2 numerically, and for claims 1, 4 and 5 it gives consistency tests on random matrices with three discrete laws, with negative controls, not verifications.
exit 0
ALL CLAIMS PASS
74:**Lemma 2.2a (cumulant norms).** For $\mathcal W=\sqrt{2N}W$, Assumption (D) holds for large $N$ with any fixed $\mu<
184K	out
````

### TOOL RESULT  2026-12-26T09:26:55

````
Web search results for query: "edge universality complex symmetric random matrices proof AI† non-Hermitian spectral edge general entries 2026"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2603.28457"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2603.28457v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.28457v1"},{"title":"pmc.ncbi.nlm.nih.gov","url":"https://pmc.ncbi.nlm.nih.gov/articles/PMC7906960"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2511.21643"},{"title":"Edge Universality for Inhomogeneous Random Matrices","url":"https://arxiv.org/html/2508.17838v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2511.21643v1"},{"title":"export.arxiv.org","url":"https://export.arxiv.org/pdf/2409.17030"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2508.17838"},{"title":"Cusp Universality for Random Matrices I: Local Law and the Complex Hermitian Case","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7426322/"}]

I found no proof of edge universality for complex symmetric (class AI†) random matrices with general entries. The closest results are a 2026 numerical and analytic study and earlier proofs for other non-Hermitian ensembles.

- **Recent 2026 paper:** Akemann and coauthors study complex spacing ratios and nearest-neighbour spacing distributions for three edge classes: complex Ginibre (A), complex symmetric (AI†), and complex self-dual (AII†). The varying degree of repulsion within these different edge universality classes can be well understood in terms of an effective 2D Coulomb gas. Their analytic work covers only class A at finite N, and the rest is numerical. The paper does not claim a proof for AI†.
- **Conjecture status:** The paper says the edge extension of the three-class picture is a conjecture. For class AII†, based on universality arguments the limiting density at the edge is conjectured.
- **Earlier proof for general i.i.d. entries:** Cipolloni, Erdős and Schröder proved edge universality for non-Hermitian matrices with centred i.i.d. entries in the edge regime, and removed the four moment matching condition. The abstract covers real or complex matrices, but I did not confirm from these results whether it covers complex symmetric matrices specifically.
- **Critical-edge result:** Cipolloni, Erdős and Ji prove universality for general large non–Hermitian random matrices X and deterministic normal deformations A near critical edge points. This is a different edge regime from the sharp edge in question.

I did not search for a 2026 paper that proves the AI† edge case directly, so one may exist that these results miss.


````

### TOOL RESULT  2026-12-26T09:26:55

````
Web search results for query: "github.io OR zenodo "complex symmetric" random matrix edge universality eigenvalue density Bernoulli entries local law"

Links: [{"title":"Spectral Density and Eigenvector Nonorthogonality in Complex Symmetric Random Matrices","url":"https://arxiv.org/pdf/2511.21643"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2511.21643"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2511.21643v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2603.28457"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1908.00969v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1908.00969v2"},{"title":"Random matrices: Universality of local eigenvalue statistics up to the edge","url":"https://arxiv.org/pdf/0908.1982"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/0908.1982v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2410.21032v2"},{"title":"Cusp Universality for Random Matrices I: Local Law and the Complex Hermitian Case","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7426322/"}]

Search results (I dropped the OR operators and site terms from your query, and nothing from github.io or Zenodo came back):

- **Akemann, Fyodorov, Savin (arXiv:2511.21643, Nov 2025)** is the most direct match. It studies complex symmetric (class AI†) Gaussian matrices and reports a radial density that is "triangular" on a disk of radius √2, the same global circular law as Ginibre. Its edge profile differs from Ginibre's, which the authors read as a different universality class. The paper also runs numerics on Bernoulli complex symmetric matrices with real and imaginary parts equal to ±1/√N, and presents this as evidence the behavior is universal.
- **Akemann, Aygün, Kieburg, Päßler (arXiv:2410.21032)** computes characteristic-polynomial expectations for complex symmetric, self-dual, and Ginibre ensembles, including edge and bulk limits. It reports that the three ensembles have different local statistics.
- **Akemann et al. (arXiv:2603.28457)** compares complex spacing ratios and nearest-neighbour spacing distributions for the three classes at the edge, using a 2D Coulomb gas picture.
- **Cipolloni, Erdős, Schröder (arXiv:1908.00969)** proves edge universality for i.i.d. non-Hermitian matrices, with edge statistics matching Ginibre for Gaussian entries. This is the general non-Hermitian background, not specific to complex symmetric matrices.
- **Erdős, Krüger, Schröder (Commun. Math. Phys., DOI 10.1007/s00220-019-03657-4)** proves an optimal local law near the cusp for complex Hermitian and real symmetric Wigner-type matrices, which is the local-law technique the other papers build on.

Gaps: I found no proof of a local law or edge universality specific to complex symmetric non-Gaussian (Bernoulli) ensembles. The 2511.21643 Bernoulli results are numerical. For a formal source, check that paper's references or search arXiv directly for "complex symmetric" with "local law."


````

## ASSISTANT  2026-12-26T09:26:57

No proof in the literature. One new hit (arXiv 2508.17838) needs a quick look before I close the log.

### TOOL CALL Bash  2026-12-26T09:26:59

````
command:
cd /WORK; python3 -I /TOOLS/read_paper.py 2508.17838 | head -14 | cut -c1-1500; python3 -I /TOOLS/read_paper.py 2508.17838 --grep "non-Hermitian" | cut -c1-250 | head -5; python3 -I /TOOLS/list_issues.py PC-15239 | tail -1; sed -n 60,72p out/proof.md | cut -c1-500
````

### TOOL RESULT  2026-12-26T09:27:02

````
cache file: /PAPERS/2508.17838.txt (5129 lines)
# Edge Universality for Inhomogeneous Random Matrices

arXiv:2508.17838 (fetched 2026-12-26)

## Abstract

We consider symmetric and Hermitian random matrices whose entries are independent and symmetric random variables with an arbitrary variance pattern. Under a novel Short-to-Long Mixing condition, which is sharp in the sense that it precludes a corrected shift at the spectral edge, we establish GOE/GUE edge universality for such inhomogeneous random matrices. This condition effectively reduces the universality problem to verifying the mixing properties of a random walk governed by the variance profile matrix.

Our universality results are applicable to a remarkably broad class of random matrix ensembles that may be highly inhomogeneous, sparse, or far beyond the mean-field setting of classical random matrix theory. Notable examples include:

1. Inhomogeneous Wishart-type random matrices;

2. Random band matrices whose entries are independent random variables with general variance profile, particularly with an optimal bandwidth in dimensions $d \le 2$;
 2439: These include non-Hermitian matrices $H_{N}$ in ( 6.1 ) chosen as random band matrices with independent entries and general variance profiles, as well as sparse random matrices with structured variance profiles.
 2646: Here every $H_{i}$ is an $M\times M$ Wigner matrix with $\theta$-sub-Gaussian entries and every $A_{i}$ is an independent non-Hermitian $M\times M$ matrix with i.i.d. $\theta$-sub-Gaussian entries, and all matrices are independent. This model 
 2977: Inhomogeneous non-Hermitian random matrices. In Theorem 6.7 , we establish the universality of the largest singular values for inhomogeneous non-Hermitian matrices. However, the precise conditions under which eigenvalue universality holds for 
 3357: Edge universality for non-Hermitian random matrices .
 3816: Outliers and bounded rank perturbation for non-hermitian random band matrices .
0 issue(s) name PC-15239
$$T_{11}=\tfrac1NG_{11}+\tfrac{v-2}N\mathrm{diag}G_{11},\quad T_{22}=\tfrac1NG_{22}+\tfrac{v-2}N\mathrm{diag}G_{22},\quad T_{12}=\tfrac uN\mathrm{diag}G_{21},\quad T_{21}=\tfrac{\bar u}N\mathrm{diag}G_{12}.$$
In particular $D=D_0+TG$.

*Proof.* The hypotheses give $E X_{ac}\bar X_{bd}=\frac1N(\delta_{ab}\delta_{cd}+\delta_{ad}\delta_{cb})+\frac{v-2}N\delta_{a=b=c=d}$ and $E X_{ac}X_{db}=\frac uN\delta_{a=b=c=d}$. So for a matrix $A$, $E XAX^*=\frac1N(\mathrm{Tr}A+A^T)+\frac{v-2}N\mathrm{diag}A$, the same formula holds for $E X^*AX$, and $E XAX=\frac uN\mathrm{diag}A$, $E X^*AX^*=\frac{\bar u}N\mathrm{diag}A$. The blocks of $S[G]$ are $E XG_{22}X^*$, $E XG_{21}X$, $E X^*G_{12}X^*$, $E X^*G_{11}X$. Use Lemma 1.1(b). $\square$

For random variables and matrices let $\|\xi\|_p=(E|\xi|^p)^{1/p}$ and $\|A\|_p=\sup\|\langle x,Ay\rangle\|_p$, the supremum over deterministic unit vectors.

**Theorem 2.2 (Erdős, Krüger, Schröder, arXiv 1705.10661, Theorem 4.1 and Appendix C).** There are $C_*$ and $\mu>0$ such that for all $p\ge1$, $\varepsilon>0$ there is $q$ with the following property. For all $|z|\le R_0$, $\mathrm{Im}\,w\ge N^{-1}$, $|w|\le C$, all deterministic unit vectors $x,y$ and all deterministic $B$ with $\|B\|\le1$,
$$\|\langle x,Dy\rangle\|_p\le C_{\varepsilon,p}N^\varepsilon\sqrt{\frac{\|\mathrm{Im}\,G\|_q}{N\,\mathrm{Im}\,w}}\,\mathcal G,\qquad \|\langle BD\rangle\|_p\le C_{\varepsilon,p}N^\varepsilon\frac{\|\mathrm{Im}\,G\|_q}{N\,\mathrm{Im}\,w}\,\mathcal G,\qquad\mathcal G=(1+\|G\|_q)^{C_*/\mu}\Big(1+\frac{\|G\|_q}{N^\mu}\Big)^{C_*p/\mu}.$$

*Form of the bounds in the source.* Theorem 4.1 there is stated under Assumptions (A) (bounded $\|A\|$), (B) (finite moments) and (D) (decay of higher correlations) for $H=A+\mathcal N^{-1/2}\mathcal W$ of size $\mathcal N$ with $A$ deterministic. Flatness (E) is not assumed. Its two bounds (4.1a) and (4.1b) carry the prefactors $1+\|\kappa\|_2^{iso}+\|\kappa\|^{iso}_{\le R}$ and $1+\|\kappa
[... 362 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T09:27:09

````
command:
cd /WORK; T=$(date -u '+%Y-%m-%d %H:%M UTC')
cat >> out/sources.md <<'E'
- https://arxiv.org/abs/2508.17838 : abstract and keyword reading. Edge universality for symmetric and Hermitian matrices with a variance pattern. Eigenvalues of complex symmetric matrices are not treated.
E
cat >> out/log.md <<E
- $T. Revision after a review report (no fatal problem, five minor points). (1) The checker lines of claims 1, 4 and 5 now say "consistency test". The loose tolerance in claim 1 was replaced by a test that the finite N deviation decays from N = 25 to N = 100, with a matrix without symmetry as negative control. New runs for N = 25 to 400 (runs/edge_decay.txt, src/edge_decay.py). (2) Theorem 2.2: the prefactors of the source are stated, the cumulant norms are now bounded in full in the new Lemma 2.2a, with an exact count in the checker (claim 3) and a pointer to the paragraph after Example 2.13. (3) Two sources marked as background. (4) The meaning of "light-tailed" is stated. (5) The remark that the rate is not sharp is kept.
- $T. Checker rerun in a clean copy: all claims pass, exit code 0. Two fresh web searches and the public issue search: no proof and no submission for this problem.
E
echo "Revision done $T: all 5 review points fixed (runs/fix4.py, runs/fix5.py), [setup value]." >> notes.md
grep -rniE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user" out | head; grep -nE ";" out/*.md | head -3; rm -rf out/__pycache__ out/src/__pycache__; tail -1 out/check_output.txt; python3 -I -c "import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'])"; ls out out/runs | tr '\n' ' '
````

### TOOL RESULT  2026-12-26T09:27:10

````
ALL CLAIMS PASS
[setup value] full solution
out: README.md check_output.txt log.md proof.md summary.json runs sources.md src verify.py  out/runs: edge_bern_200.txt edge_bern_800.txt edge_decay.txt edge_gauss_200.txt edge_gauss_800.txt edge_skew2_200.txt edge_skew2_800.txt edge_skew_200.txt edge_skew_800.txt h_spread.txt lemma_scales.txt
````

## ASSISTANT  2026-12-26T09:27:11

Done.
