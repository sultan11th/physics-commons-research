# Which lower bounds on the singular orbit force $`\lambda e^z`$ to be non-ergodic

Let $`f(z)=\lambda e^z`$, $`s_n=f^n(0)`$, $`|s_n|\to\infty`$. The question asks for which $`G`$ the bound $`|s_n|\ge G(n)`$ for all large $`n`$ forces $`f`$ to be non-ergodic, with no other assumption, and how slowly such $`G`$ can grow. The answer here is an exact criterion for every $`G`$ that is attained by at least one $`\lambda`$.

**In short.** $`\exp(\exp(n^{\alpha}))`$ forces non-ergodicity for every $`\alpha\gt 0`$. $`\exp(n^{\alpha})`$ does not, for any $`\alpha`$. The boundary lies between
$`E_3(\log n/(\log\log n)^C)`$, which forces for every $`C`$, and $`E_3(\log n\cdot\exp(-(\log\log\log n)^{1+\varepsilon}))`$, which does not, where $`E_3=\exp\exp\exp`$.

**The criterion.** Let $`N_G(r)`$ count the $`n`$ with $`\log G(n)\le r`$ (for irregular $`G`$ see the definition in `proof.md`). Let $`L(r)=\log\log r`$, $`M_0(r)=r`$ and $`M_{j+1}(r)=\exp(L(r)M_j(L(r)))`$. The depth $`\ell_G(r)`$ is the least $`j`$ with $`N_G(r)\ge M_j(r)`$. Let $`H`$ be the height, $`H(e^x)=H(x)+1`$.
A sequence $`r_1\lt r_2\lt \dots`$ of finite depths is admissible if $`H(r_{i+1})-2\ell_G(r_{i+1})\ge H(r_i)+1`$ for all $`i`$.

## Claims

1. If $`\sum_i2^{-\ell_G(r_i)}\lt \infty`$ for every infinite admissible sequence, then every $`f`$ with $`|s_n|\to\infty`$ and $`|s_n|\ge G(n)`$ for all large $`n`$ is non-ergodic. (`proof.md`, Sections 1, 2 and 4)
2. If the sum is infinite for some admissible sequence, then there is an ergodic $`f`$ with $`|s_n|\to\infty`$ and $`|s_n|\ge G(n)`$ for all large $`n`$. (Sections 3 and 5 to 8)
3. Let $`d`$ be non-decreasing with $`d(k)\le k/4`$. If $`\sum_k2^{-d(k)}/(d(k)+1)`$ converges and $`N_G\le M_{d(\lfloor H\rfloor)}`$ for large $`r`$, the bound forces non-ergodicity. If the sum diverges and $`N_G\ge M_{d(\lfloor H\rfloor)}`$ for large $`r`$, it does not. (Section 9)
4. $`|s_n|\ge E_3(\log n/(\log\log n)^C)`$ forces non-ergodicity for every $`C\gt 0`$. So does $`|s_n|\ge\exp(\exp(n^\alpha))`$ for every $`\alpha\gt 0`$. (Section 9)
5. $`|s_n|\ge E_3(\log n\cdot\exp(-(\log\log\log n)^{1+\varepsilon}))`$ does not, for any $`\varepsilon\gt 0`$. Neither does $`E_3((\log n)^\beta)`$ with $`\beta\lt 1`$, nor $`\exp(n^\alpha)`$. The critical depth is $`\log_2H+\log_2\log_2\log_2H`$. (Section 9)
6. For prescribed moduli (Lemma 15) a parameter $`\lambda`$ exists, and the returns of a typical orbit follow an explicit chain with error $`O(e^{-\tau})`$ (Lemma 6). (Sections 2 and 5)

## How to check

`python3 -I verify.py` (numpy and mpmath, about 70 seconds on one core). It prints one line per claim, runs negative controls and exits with 0 only if all pass. The saved output is `check_output.txt`.

Claims 1 to 6 are proved in `proof.md`. The program does not prove or test the asymptotic theorems. A line `CLAIM n: PASS` means that the supporting checks for claim n passed. These are: exact counting inequalities in rational arithmetic, the decoder inequality on random data, the recursion of widths, the merging estimate, and the landing law on a true map in high precision.

`src/merging_true_map.py` is a separate test by plain iteration of true maps. After a plateau in $`|s_n|`$ the second return level does not remember the start box (Kolmogorov distance 0.039, noise level 0.073). Without a plateau it does (0.590, noise level 0.074). The output is in `runs/merging_true_map.txt`.

**Where a critical reader should start.** The exactness of the criterion rests on Lemma 12 and on the paragraph "Gaps between labels" in the proof of Lemma 13. Their scales are iterated exponentials, so they cannot be tested numerically. The checker covers only the counting step (4.8) that follows them.

**Thresholds.** All claims are for large $`n`$, and no explicit threshold is claimed. In claim 5 the onset is very late for small $`\varepsilon`$. For $`\varepsilon=0.05`$ the comparison used in the proof starts near $`\log\log q=e^{963}`$, where $`q=\log\log r`$.

## Closest earlier result

The Hexagon preprint 2612.06509v1 (AI-generated) treats regular sequences. Its Theorem C gives non-ergodicity for fast regular escape and its Theorem B gives a dichotomy below that. It says: "We do not know what happens for irregular sequences, or for speeds between those in (F) and that of e^z." New here are the criterion without any regularity, the proof that it is exact, and the position of the boundary. Its Corollary 1.2 (orbits between $`\exp(n^\alpha)`$ and $`\exp(n^\beta)`$ are non-ergodic) does not conflict with claim 5. The ergodic maps in claim 5 are above $`\exp(n^\alpha)`$ but have large irregular jumps.
The arguments of Lemmas 7 and 15 follow that preprint, which no expert has checked. Both are proved in full here, so nothing depends on it being right.
Lyubich (1987) proved that $`e^z`$ is not ergodic. Cui and Wang (arXiv:2308.10565) constructed ergodic escaping maps.

## What stays open

- The question as stated is answered. There is no slowest forcing $`G`$, and Theorem 1 describes the class.
- The criterion concerns bounds. It does not decide ergodicity of one given $`f`$ whose orbit lies above a bound that is not forcing.
- Other families of entire functions are not treated.
- The proof has not been read by an outside expert.
- Some older papers could not be read for the prior-work search. They are listed in `sources.md`.
