# Relativistic Coulomb systems at critical charge: alpha_c <= 0.643, and stability of all two-nucleus systems for alpha <= 1/4

Model: N electrons with kinetic energy |p+A|, K fixed nuclei, charges alpha Z_k <= 2/pi, all Coulomb terms, any vector potential A. alpha_c is the largest coupling with H >= 0 for all systems.

This is a partial result. It settles the milestone alpha_c <= 1 with the certified value 0.643, a factor 4.2 below the older bound 128/(15 pi) = 2.716, and it gives a certified enclosure of the constant C
that Daubechies and Lieb defined in 1983 without a value. The bound alpha_c >= 1/10 for all N and K is **not** proved here. It is proved for two nuclei (any N, with 1/4 in place of 1/10) and for at most three electrons (any K).

## Claims

1. For every K, all alpha Z_k = z_k <= 2/pi and every A: |p+A| - sum z_k/|x-R_k| >= -pi sum_{k<l} z_k z_l/|R_k-R_l|. Hence H >= 0 if N pi alpha <= 1. So N <= 3 electrons are stable at alpha = 1/10 with any number of nuclei.
   Daubechies and Lieb (1983) had 3 pi in place of pi.
2. Two nuclei: H >= 0 for every N, every A, all charges up to the critical one and all alpha <= 1/4. No statistics is needed.
3. One electron and two critical nuclei: stable for alpha <= 0.71, unstable for alpha >= 0.718. The constant C of Daubechies and Lieb (infimum -C/R of the electronic energy) satisfies 0.56451 <= C <= 0.57083.
4. alpha_c <= 0.643. At this coupling two electrons and three nuclei with alpha Z = 2/pi (Z about 0.99) at (0,0,0), (1,0,0), (1/2,4/5,0) have negative energy. The older upper bound is 128/(15 pi) = 2.716.
   The two upper bounds are not of the same kind. The older instability above 128/(15 pi) holds for every nuclear charge Z > 0, with sufficiently many nuclei. The bound 0.643 uses critical charges alpha Z = 2/pi only. Both bound alpha_c as it is defined here, because critical charges are allowed.
5. The constant pi in Claim 1 cannot be replaced by a number below 1.392.

Together: the critical coupling of all systems with two nuclei lies in [1/4, 0.718].

## How to check

    python3 -I verify.py

It needs numpy, runs in about one minute on one core and exits with 0 only if every claim and every negative control passes. The output is in `check_output.txt`.
Claims 2 and 3 (lower part) are interval checks of one explicit positive trial function each. Claims 3 (upper part), 4 and 5 are interval evaluations of explicit Gaussian trial states. No search is rerun.
Claim 1 is proved in `proof.md`. For it the program only runs a sampling test of the pointwise inequality, which is not a proof.

## Files

- `proof.md`: full statements and proofs. `verify.py`, `check_output.txt`: the check. `cert/`: the four certificates (coefficients).
- `src/`, `runs/`: the search programs and their raw output. They are not needed for the proof.
- `log.md`, `sources.md`: work log and sources.

## Closest earlier results

- Daubechies and Lieb, Commun. Math. Phys. 90 (1983) 497-510: Claim 1 with 3 pi, the constant C without a value, and the criterion "unstable if 4/(pi^2 alpha) < C".
- Lieb and Yau 1988 (as quoted in math-ph/0610062): stability for alpha <= 1/94 with A = 0, and instability above 128/(15 pi). Frank, Lieb and Seiringer, math-ph/0610062: stability for alpha <= 1/133 with any A. These hold for all N and K.
- Lieb, Loss and Siedentop (cond-mat/9608060) prove stability for alpha < 0.77 and q = 2 "if Z is not too large". This does not conflict with alpha_c <= 0.643. Their value is for small nuclear charges, and the instability here uses critical charges alpha Z = 2/pi, which the definition of alpha_c in this problem allows.

## Limits of the literature check

- Lieb and Yau 1988 could not be opened (every address tried returned a web page, not the paper). It is quoted through math-ph/0610062 and cond-mat/9608060. So we cannot exclude that it contains a one-electron constant better than 3 pi. No later paper that was opened mentions one.
- Claim 1 has a short proof. No earlier statement of it was found, but it may exist where the searches did not reach. Claims 2 to 4 do not depend on it.

## What stays open

- alpha_c >= 1/10 for N >= 4 and K >= 3. For general N and K the best lower bounds remain 1/133 (any A) and 1/94 (A = 0).
- The exact critical couplings. 1/4, 0.71, 0.718 and 0.643 are certified values, not optimal ones.
