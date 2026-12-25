# Closed-form Lax operator of the double golden chain

**Question.** Find the regular range-four Lax operator of the Rydberg-constrained double golden chain (arXiv:2405.15848, eq. (148)) in closed form in the spectral parameter $`u`$, in the normalization of the perturbative ansatz (151), (154). It should reproduce the Taylor coefficients through $`u^{10}`$ and give commuting transfer matrices. Name the function class.

**Answer.** Every entry has the form $`A(u,z)+B(u,z)\sqrt{D(u,z)}`$ with explicit rational $`A,B`$ and one explicit quartic $`D`$ in $`u`$. The curve $`s^2=D(u,z)`$ has genus 1, so the function class is **elliptic**. Exactly at the two critical couplings $`z^2=\varphi^3`$ and $`z^2=\varphi^{-1}`$ the curve degenerates, and $`u`$ and $`\sqrt D`$ become rational functions of an exponential of the uniformizing variable. Explicit parametrizations are in Section 7 of `proof.md`. The model is an $`r=5`$ Andrews-Baxter-Forrester (ABF) model with a half-period shift: up to an explicit gauge transformation the checked Lax operator is $`X_2(x-\frac{\pi}{2})X_3(x)X_2(\frac{\pi}{2})`$ with elliptic face operators $`X_i`$.

**Which nome.** With crossing $`\frac\pi5`$ and shift $`\frac\pi2`$, a real or imaginary nome $`q`$ gives only $`0\lt z^2\lt 1`$. For real $`z^2\gt 1`$ the modular parameter $`\tau`$ in these formulas is complex and can be close to the real axis (for example $`\tau\approx0.18614+0.05079i`$ for $`z\approx1.68082`$). Equivalently, the nome is real and the shift is one of the other two half periods: $`\frac{\pi(1+\tau)}2`$ for $`1\lt z^2\lt \varphi^3`$ and $`\frac{\pi\tau}2`$ for $`z^2\gt \varphi^3`$.

The table of entries is in Section 1 of `proof.md` and in `lax_entries.json`. The Taylor coefficients for $`k=0,\dots,10`$ as functions of $`z`$ are in `taylor_coefficients.json`.

## Claims

1. The closed form is regular, has linear term $`h`$, fits the nine-operator ansatz, and its $`u^2`$ coefficients equal the published ones. The ansatz has a unique solution at every order for every $`z\ne0,\pm1`$, so all orders agree, including $`k=2,\dots,10`$.
2. $`[t(u),t(v)]=0`$ for every chain length and all $`z`$ with $`z(z^4-1)\ne0`$. The proof is in `proof.md`. The program tests it exactly modulo $`2^{61}-1`$ for 4 to 9 sites.
3. The five-site intertwiner of the GLL relation is explicit: $`G=X_3(d-\frac\pi2)X_2(d)X_4(d)X_3(d+\frac\pi2)`$ with $`d=x-y`$. It follows from the Yang-Baxter equation and $`X(x+\pi)=-X(x)`$. By eq. (21) of arXiv:1110.0719 this operator has the form of the composite R-matrix used there at $`\phi=\frac\pi2`$, so the operator itself is not new. New is its role as intertwiner of a one-site Lax operator.
4. The closed form equals the gauge-transformed product of ABF operators. This is an exact identity over $`\mathbb Q(z^2)`$ in the function field of a curve with a point of order 10, and $`z^2=2d-1`$ for its standard parameter $`d`$.
5. $`\mathrm{disc}_uD=256(z^2+1)^5(z^4-4z^2-1)(z^4+z^2-1)^2/(z^4(z^2-1)^7)`$. For real $`z\ne0,\pm1`$ the genus is 1 except at $`z^2=\varphi^3`$ and $`z^2=\varphi^{-1}`$, where explicit trigonometric parametrizations of $`s^2=D`$ are given.
6. With $`c_k=\vartheta_1(k\pi/10,q)`$: $`z^2=c_1^2c_4^3/(c_2^3c_3^2)`$, $`u(x)`$ is an explicit quotient of squared theta functions, and $`\sqrt D=u'(x)/u'(0)`$.

## Reproduce

`python3 -I verify.py` (sympy and mpmath, about 45 seconds on one core). It prints one line per claim and exits 0 only if all pass. Each claim has a negative control or a check that a wrong input fails. The output is in `check_output.txt`.

`src/` holds the exploratory programs (series modulo a prime, reconstruction of the entries, search for the gauge). They are not needed for the proof. `runs/independent_dense_test.log` is a floating-point test that builds the operators from Pauli matrices and permutations, literally as in the paper.

## Limits

- The published paper prints the coefficients only for $`k=2`$. For $`k=3,\dots,10`$ the agreement rests on the uniqueness proved in Claim 1. No numbers were compared for these orders. The paper mentions an auxiliary notebook for the operators of two other sections. It is not listed on the arXiv abstract page or on the journal page, so it was not used.
- The entries depend on the normalization of the ansatz. Another gauge or spectral parameter changes them.
- At $`z=\pm i`$ some entries of the closed form have a vanishing denominator, and this case is not treated. The density itself has poles at $`z=0,\pm1`$.
- Not addressed: the conformal field theories at the two critical points.

## Closest earlier result

P. Kakashvili and E. Ardonne, arXiv:1110.0719, build composite height models from the ABF weights with a shift by the half period $`K`$ (here $`\frac\pi2`$) and a real nome. In the relation of Claim 6 their range $`0\le p\le1`$, $`p=q^2`$, corresponds to $`\varphi^{-1}\le z^2\lt 1`$ only. Their composite R-matrix, eq. (21), at $`\phi=\frac\pi2`$ is the operator $`G`$ of Claim 3. They write the resulting range-4 anyon chain at the critical point only and do not treat the double golden chain. New here are the closed form in the requested normalization, the identification at every generic coupling with the relation between $`z`$ and the nome, the one-site Lax operator valid for odd lengths too, and the proof that the known composite R-matrix is its intertwiner.
