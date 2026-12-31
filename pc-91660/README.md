# No: at arbitrarily small sleep rates the comb spine is denser than the interval

**Question.** For activated random walk on the comb and on the interval, do the limits of $`E T_n/n`$ (teeth), $`E B_n/n`$ (spine) and $`E I_n/n`$ (interval) exist and satisfy teeth < spine < interval for every sleep rate $`\lambda\gt 0`$? This is conjecture (2) in section 1.3 of Junge, Meisel and Morelli (arXiv:2508.14977): "We conjecture that these limits exist and satisfy the relations", followed by the display (2) $`\rho_{TEETH}(\lambda)\lt \rho_{SPINE}(\lambda)\lt \rho_{INTERVAL}(\lambda)`$.

**Answer.** No. There are arbitrarily small $`\lambda\gt 0`$ with $`\liminf_n E B_n/n\gt \lim_n E I_n/n`$. More precisely, every interval $`[x,2^{57}x]`$ with $`0\lt x\le10^{-7118}`$ contains such a $`\lambda`$, and the set of such $`\lambda`$ has lower logarithmic density at least 1/58 at zero. The conjectured inequality spine < interval fails at each of them, whether or not the comb limits exist. The interval limit exists by Hoffman, Johnson and Junge (arXiv:2406.01731, Theorem 1.1). The proof does not depend on this.

**Reason in short (heuristic, the proof is in `proof.md`).** At small $`\lambda`$ the comb behaves like an interval with sleep rate about $`2\lambda`$. The interval density is of order $`\sqrt\lambda`$, so the comb holds about $`\sqrt2`$ times as many sleepers, and 3/4 of them lie on the spine. The product $`\frac34\sqrt2\approx1.0607`$ exceeds 1. It is the heuristic limit of the ratio of spine to interval as $`\lambda\to0`$, not the expected value at a fixed rate.

## Claims

1. (Main theorem, written proof in `proof.md`.) The answer above. The program checks only the closing arithmetic of this proof, including the explicit threshold.
2. For all $`n,\lambda`$: $`E(T_n+B_n)(\lambda)\ge E I_n(\varphi(\lambda))`$ with $`\varphi(\lambda)=\lambda(4+3\lambda)/(2(1+\lambda))`$. Proved (Lemma 4), and tested exactly for $`n\le3`$.
3. On every finite graph with sinks, for any order of the sites of $`w`$, $`P(\text{final}=w)\le\prod_j\lambda\deg(y_j)R(y_j\leftrightarrow\{y_{j-1}\}\cup\text{sinks})`$. Proved (Lemma 5), and tested exactly on 20 graphs. On the comb it shows that close pairs of sleepers are rare (Lemma 6).
4. A tooth without another sleeper within distance $`K`$ is at most about $`\frac13+\frac2{3K}`$ times as likely to hold a sleeper as its spine site, for small $`\lambda`$. Proved (Lemmas 7 and 8). The finite form is tested exactly.
5. $`\frac16\sqrt\lambda\le\liminf_n E I_n/n`$ for $`\lambda\le1/100`$ and $`\liminf_n E I_n/n\le e\sqrt\lambda`$ for all $`\lambda`$. Proved (Lemma 9). The finite-volume estimates behind it are tested exactly.

## Reproduce

`python3 -I verify.py` (needs mpmath, about 15 seconds on one core). It computes final laws exactly in rational arithmetic on small graphs with a solver that does not use the lemmas, tests the lemmas on them, and runs six negative controls. Its output is in `check_output.txt`. These finite tests support the lemmas. The theorem for $`n\to\infty`$ rests on the written proof.

## Illustration (simulation, not part of the proof)

`src/sim.c`, $`\lambda=0.001`$, $`n=800`$, 1440 samples, average over the middle half of the system. The number in parentheses is one standard error in the last digits.

| quantity | density |
|---|---|
| teeth | 0.01752(15) |
| spine | 0.04400(17) |
| interval at $`\lambda`$ | 0.04100(13) |
| interval at $`\varphi(\lambda)`$ | 0.05923(14) |

The spine exceeds the interval by about 7 percent, about 14 standard errors. At this rate the system is not yet at the heuristic limit: the ratio is 1.07 and not 1.0607, and teeth to spine is 0.40 and not 1/3. The rate 0.001 is also far above the range covered by the proof (rates below $`10^{-7100}`$), so the table is evidence at that rate and not a consequence of the theorem. In shorter runs the order was the conjectured one at $`\lambda=1`$ and $`\lambda=0.1`$ (ratios 0.955 and 0.970).

## Closest earlier results

- arXiv:2508.14977, Theorems 1.1 and 1.2, bounds the combined comb density only. It states the ordering as a conjecture supported by simulations. New here: the ordering is false.
- Shmalo, Zenodo 25627137, Proposition 3.3, has an exact determinant formula from which a product bound like claim 3 also follows. Claim 3 is a tool with its own proof here and is not claimed as new.
- The order $`\sqrt\lambda`$ in claim 5 is known for the critical density on the line (arXiv:1907.12694, Theorem 1). Only the short proof with explicit constants is given here.

## What stays open

- A single explicit sleep rate with a proof. The proof only locates such rates up to the factor $`2^{57}`$, and only below $`10^{-7100}`$. The reversal at rates such as 0.001 is seen in simulation only.
- Whether the reversal holds for every small $`\lambda`$. This would follow from convergence of $`\rho_I(\lambda)/\sqrt\lambda`$ as $`\lambda\to0`$.
- Existence of the comb limits, and the true order at moderate $`\lambda`$.
