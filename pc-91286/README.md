# Material changes in a growing harmonic insulator: the logarithmic bound is not approached

**Question.** Is the infimum of limsup J_N/log N, over all infinite designs with N G_N bounded, equal to 1/log(9/8)?

**Answer: no.** Every design with sup N G_N finite satisfies

limsup J_N/log N >= 1/log(9/8) + 1/log 2, a number in (9.932882, 9.932883).

The proposed value 1/log(9/8) lies in (8.490187, 8.490188). The gap 1/log 2 > 1.442695 does not depend on the bound on N G_N.
The question names exactly this (a positive gap independent of that finite bound) as the way to settle the negative side.

## Claims

1. Main theorem (proof.md, Theorem 1 with ratio 2). `verify.py` encloses the constants and certifies N G_N > 10^6 at an explicit length for five explicit designs whose J/log N is below the constant. The limit argument for all designs is a written proof.
2. Split identity. At any run, T = W / (1/T_U + (1-T_V)/T_V), where U and V are the parts before and after the run (proof.md, Lemma 3). Checked exactly at rational phases against the transfer matrices of the question.
3. The weight W is a probability density on the circle with no Fourier modes 1 to L-1, where L is the length of the run (Lemma 3). Checked exactly on 120 words.
4. For such a density the mean of log|1-wz|^2 is at most (2/L) log(1+|w|^L) (Lemma 4). The polynomial identity behind it is checked exactly for 130 parameter pairs. The two integrals in the proof are compared with rigorous step sums in 20 cases. The general statement is in proof.md.
5. Finite estimate. For J changes cut after the first j1, the phase mean of T is at least min(e^(-m-1), 2^(-(J-j1))) / (2(m+1)), with m = j1 log(9/8) + 2 log 2 (x_j1 - x_1)/L (Theorem 2). Proved for all words. Checked with exact means at 1449 cuts of 150 words with up to 46 changes, for five impedance ratios.
6. The same theorem for any two materials with impedance ratio rho: limsup >= 1/log((1+rho)^2/(4 rho)) + 1/|log rho|. `verify.py` encloses the constants and certifies four explicit designs, with ratios 3, 3/2, 10 and 1/2, as in claim 1. The proof is the same.

## Idea

If changes accumulate almost as slowly as 1/log(9/8) allows, then after about 85.5 percent of the changes there is a run that is long
compared with everything before it. Interference across this run gives a weight W that the earlier part cannot distinguish from the
uniform one. Under W the earlier part costs only its logarithmic mean, and the later changes cost at most a factor 2 each. This keeps the
transmission too high for the required 1/N law.

## Reproduce

`python3 -I verify.py` (a few seconds, needs mpmath). The saved output is `check_output.txt`.
Two floating point tests that are not part of the proof are in `src/`, with their output in `runs/`.
`src/independent_test.py` uses only the definitions in the question, on 1853 prefixes. The conductance was never below 6.8 times the bound.
`src/lemma_test.py` tests Lemmas 4 and 5 on 250 random words without a grid on the circle. A grid fails on very sharp peaks of W, which occur for large ratios.

## Closest earlier result and what is new

The closest earlier result is the analysis that comes with the problem itself (issue #11453,
https://github.com/DelicateNorman/phonon-switch-cost, proof.md, sections 2, 5 and 8). It proves the lower value 1/log(9/8) and for each fixed
bound C on N G_N a gap that vanishes as C grows. It states the uniform gap as open. New here is a gap that does not depend on C.
The density formula (for example R. V. Bessonov, arXiv:2104.11196, section 2) and an extremal majorant equivalent to claim 4 at |w| = 1 (Carneiro and
Vaaler, arXiv:0809.4050, Theorem 1.5) are known tools. Their use on this question, claim 5 and the theorem are new as far as the search showed.

## What stays open

The exact infimum. It is at least 9.932882. The problem's own analysis gives the upper bound 33.712597..., which was read but not rechecked here.
Nothing new is said about the liminf.
