# Photon escape floor for stable spherical Kerr orbiters: the answer is yes

**Theorem.** Take any stable (or marginally stable) spherical timelike geodesic of Kerr with $`0\le a\le1`$, $`r\gt 1+\sqrt{1-a^2}`$, and any event on it off the axis. The fraction $`P`$ of isotropically emitted photons that reach future null infinity satisfies

```math
P\ \ge\ P_*+\tfrac1{25}\min(\sqrt{r-1},1),\qquad P_*=\frac5{12}+\frac1{2\pi}\sum_\pm\frac{\arctan(b_\pm/\sqrt3)}{b_\pm},\quad b_\pm=\sqrt{9\pm4\sqrt3}.
```

So $`P\gt P_*=0.539646758\ldots`$ for every source of the question. $`P_*`$ is the infimum and it is never attained. The whole question is settled, with an explicit margin.

## Claims

1. The source and photon identities behind the reduction hold (proof.md, sections 2 and 3, exact rational test).
2. The interval enclosures used are correct, and $`P_*`$ lies in $`[0.5396467581267844,\,0.5396467581267860]`$.
3. For $`r\ge24`$, $`P\ge4/5`$ (proof.md, section 8). This bound is from the proposal.
4. For $`r_+\lt r\le24`$, $`P\ge P_*+0.04\min(\sqrt{r-1},1)`$. This follows from Theorems A and B of proof.md and a cover of the parameter set by 864,473 boxes, each checked in outward rounded interval arithmetic.
5. An independent test agrees: 150 random sources, 1,200,000 rays from the rest sky, classified by the roots of the unfactored photon quartic. No ray counted as escaping in the proof is captured. This is a test and not part of the proof.
6. Negative controls (a larger constant, a damaged certificate, a wrong leaf label) are rejected.

## Reproduce

`python3 -I verify.py` in this folder. It needs numpy and mpmath, runs in about 45 seconds on one core and exits with 0 only if all claims pass. It reads the certificate `cover.bin` and does not rerun the search. The expected output is in `check_output.txt`.

A second implementation, `src/second_check.py`, uses the interval library mpmath.iv and shares no code with `verify.py`. It was run on all 864,473 leaves and none failed (`runs/second_check.txt`). One process tests every 400th leaf with `python3 -I src/second_check.py cover.bin 0 1 400 out.txt` in under a minute. The full run took 17 minutes with 12 processes.

The search that produced the certificate: `python3 -I src/drive.py TREEDIR`, then `python3 -I src/pack.py TREEDIR cover.bin` (a few minutes with 12 processes). After the certificate was made, one discard test in `verify.py` was written out explicitly. The search now gives a slightly different tree with 864,453 leaves, which also passes the checker. The shipped `cover.bin` is the one that both implementations tested in full.

## What is new and what is not

The question, the reduction to the Carter frame, the function behind $`P_*`$, the sharpness of $`P_*`$ as a limit, an unspecified neighbourhood of the horizon end without violations, and $`P\ge4/5`$ for $`r\ge24`$ are from the proposal (issue #10605, Zhang and Cui). It states that the middle region is unresolved. New here are two explicit lower bounds that together work for all $`r\le24`$ (one of them uniformly down to the horizon end), the cover, and the quantitative margin. The equatorial limit $`0.5464\ldots`$ is due to Igata, Nakashi and Ogasawara and to Gates, Hadar and Lupsasca.

## What stays open

The best constant in place of $`1/25`$. The expansion in the proposal shows that it is at most about $`0.07698`$. The proof for $`r\le24`$ is computer assisted. Sources on the axis, unstable orbits, plunging orbits and averages over an orbit are not treated.

## Files

`proof.md` (full proof), `verify.py` (checker), `cover.bin` (certificate), `check_output.txt`, `log.md`, `sources.md`, `src/` (search code and second implementation), `runs/search.log` (search log), `runs/second_check.txt` (output of the second implementation).
