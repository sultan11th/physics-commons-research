# PC-90706: the localization length is beta N l with the Drude mean free path

**Result.** For the disordered tube of the question, for beta = 1 (no flux) and beta = 2 (flux pi/(2N)), and for every (E, h1, h2) with E != 0, condition (*) and the non-degeneracy condition (ND) for every N,

lim_N c_-(N) = lim_N c_+(N) = 1/(beta C_D), with C_D = (integral of v) / (integral of 1/v).

The limits are taken in the order of the question: length to infinity, then lambda to 0, then N to infinity. The covered set has full Lebesgue measure in the region (*), for both classes at once. For every single N >= 2 there is an explicit bound: c_-(N) and c_+(N) differ from 1/(beta C_{D,N}) by at most K/N. At (E, h1, h2) = (0.3137, 0.4111, 0.2345) the constant K is below 38.2 for beta = 1 and below 5.9 for beta = 2, for every N at which (ND) holds. These two numbers cover all N at once: K is monotone in the velocity range and in 1/tau (tau is the channel average of 1/v), tau differs from its continuum value by an exponentially small error (Lemma 13), and `verify.py` evaluates the result in interval arithmetic. No random phase or isotropy assumption is made.

**Size of the bound.** K is not optimized. The bound K/N is informative only for N of order K or larger. In the example it falls below the limit value itself from N = 126 on (beta = 1) and from N = 39 on (beta = 2). In simulations the true gap is much smaller: about 0.057 at N = 4, beta = 1, where K/N is about 9.1.

## Claims

1. In the channel basis the transfer matrix is exactly U exp(lambda X) with X^2 = 0. Under (ND) the phase average of the covariance of X is the explicit one of Lemma 4.
2. Every limit point of N gamma_min / lambda^2 as lambda tends to 0 is a stationary average over isotropic flags of q q'/2 (beta = 2) or q^2 - (1/2) sum x_m^2 p_m^2 (beta = 1). Here x = 1/v, p is the channel profile of the bottom direction and q = sum x_m p_m. This gives two-sided bounds of order one for every N.
3. The reflection profile and the profile of the bottom direction satisfy closed equations with explicit errors of order 1/N, for stationary measures.
4. The leading flow is an exact contraction on couplings. Its unique fixed point has q q' = 1/C_{D,N}.
5. So |c_+-(N) - 1/(beta C_{D,N})| <= K/N, with an explicit K, and both limits exist and equal 1/(beta C_D).
6. Almost every triple in the region (*) satisfies (ND) for all N and both fluxes.

All claims are proved in `proof.md`. `verify.py` checks the formulas: claims 2 and 3 in exact rational arithmetic on random flags for N = 2, 3, 4 and in floating point for N = 8, 12, 16, claim 1 with 50 digits, claims 4 to 6 numerically, and the constant K of the example with intervals. Claim 5 compares the growth rate of direct lattice products with the flag formula within 4.5 standard errors, without any additional tolerance. A term with mean zero is subtracted from the growth rate, which reduces its noise about tenfold.

## Reproduce

`python3 -I verify.py` from this folder. It needs numpy and mpmath and takes about 35 seconds. Its output is in `check_output.txt`. It contains negative controls: the random phase value is rejected, and a triple that violates (ND) is detected.

`src/lattice.c` multiplies the lattice transfer matrices for longer runs (`gcc -O3 -march=native -ffast-math -o lattice src/lattice.c -lm`, arguments: beta N lambda steps seed E h1 h2). Results are in `runs/`. In them "direct" is the growth rate, "cv" (only in `lattice_cv.log`) is the growth rate after subtracting the first order term of mean zero, "flag" is the average of claim 2, "drude" is 1/(beta C_{D,N}) and "rpp" is the value of an equidistant spectrum. These runs illustrate the theorem and are not part of the proof. Example at (1/2, 1/2, 1/5), beta = 2, N = 16, lambda = 0.1: flag average 0.1993 +- 0.0002, Drude value 0.1994, equidistant value 0.2423.

## Closest earlier result

Public solution #5951 (problem PC-90680) has the leading reflection equation, its long-length limit, the reset law, the moment identity for the Drude constant, and (ND) off a null set. It takes N to infinity first, at fixed length, and treats no Lyapunov exponent. Solution #6324 derives the same reflection equation. So the leading reflection equation in claim 3, the convergence and the constant in claim 4, and claim 6 are proved again here and are not claimed as new. The method of the limit lambda to 0 has a precedent in Sadel and Schulz-Baldes, arXiv:0802.2909, whose wire model has identical channels. New here are the exponent formula for unequal channels, the passage lambda to 0 for the exponent, the equation for the bottom direction, the contraction argument on couplings that gives control uniform in length, and the theorem with its rate.

## What stays open

Existence of the limit lambda to 0 at fixed N, the exact 1/N correction, the log-normal law, beta = 4, and fixed disorder with N to infinity.
