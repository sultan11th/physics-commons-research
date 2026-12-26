# A one-term completion of the shock-wave helicity equations that gives the BER anomalous dimensions, and a two-loop test

## 0. Statement

Units and notation. `abar = alpha_s Nc/(2 pi)`, `n = Nf/Nc`, `w` is the moment index omega. Fixed coupling, double-logarithmic approximation (DLA), unpolarized S-matrices equal to one. `abar` is set to 1 and is restored by counting: a quantity of order `abar^i` is a polynomial of degree `2i` in the logarithmic variables, or `abar^i/w^(2i)` relative to its Born term. BER is Bartels, Ermolaev, Ryskin (hep-ph/9603204). "Shock wave" is the revised evolution in the form of arXiv:2304.06161 (large Nc) and arXiv:2508.00195 (large Nc and Nf).

**Result.** This is a partial result on the question which treatment is right and why they differ. It gives evidence in support of the BER coefficient 504 of `abar^4/w^7` and of the BER intercept `sqrt((17+sqrt(97))/2)`, which lies between 3.66393 and 3.66394. It does not prove that 504 is the QCD value, and it does not prove that 496 is wrong.

* *Proved (Theorems 1, 2 and 3).* Take the published shock-wave equations with constant initial conditions. Add one explicit term `E` to each equation for a neighbor dipole amplitude. Then the anomalous dimensions are equal to those of BER at every order, at large Nc and at large Nc and Nf. "Completed equations" below means the published equations plus `E`. The theorems show that `E` is sufficient. They do not show that it is the only term with this property, and another completion could give the same anomalous dimensions.
* *Proposed (section 2).* `E` is the contribution of an unpolarized gluon that is softer than the previous polarized gluon but lives longer. The published neighbor equations cut this region. The argument is a region argument at leading logarithmic accuracy. It is not a diagram calculation, so `E` is a candidate for the cause of the discrepancy and not an established cause.
* *Tested under assumptions (section 6).* Under two assumptions, (A1) and (A2), the exact two-loop gg to gg amplitude gives the second coefficient of the color-octet amplitude as `f_2 = 1`. This agrees with the BER octet input. It does not count against the shock-wave approach, which has no octet amplitude to compare with. The test fixes `f_2` only. The step from `f_2 = 1` to 504 needs the BER singlet equation as well.

No four-loop Feynman-diagram calculation is done here.

**Scheme.** At fixed coupling a change of factorization scheme acts as `gamma -> Z gamma Z^-1` with `Z(w, alpha_s)` independent of the scale. At large Nc without quarks `gamma_GG` is a single function, `Z` commutes with it, and 504 and 496 are both scheme independent. With quarks the eigenvalues are scheme independent. The comparison is therefore in a common convention.

## 1. Where the two approaches differ

**Common structure.** Both published large-Nc results have the form

`gamma (w - gamma) = 4 - 8 phi(w)/w`,  `phi = sum_k f_k / w^(2k+1)`,  `f_0 = 1`.  (1.1)

* BER: `phi` is the color-octet amplitude over its Born term and solves `w phi = 1 + phi' + 2 phi^2`. The solution is `phi = w/(w^2-1)`. Indeed `phi' = -(w^2+1)/(w^2-1)^2`, and `1 + phi' + 2 phi^2 = [(w^2-1)^2 - w^2 - 1 + 2 w^2]/(w^2-1)^2 = w^2 (w^2-1)/(w^2-1)^2 = w phi`. So `f = 1, 1, 1, 1, ...`
* Shock wave: `phi = delta^-_w` of eqs. (28), (29), (41a) of arXiv:2304.06161, which solves `w phi = 1 + phi^2`. So `f = 1, 1, 2, 5, 14, ...` (Catalan numbers).

Let `y` be conjugate to `w` and `f(y) = sum_k f_k y^(2k)/(2k)!`. Then

* BER: `f' = -y f + 2 f*f`, solution `cosh y`,
* shock wave: `f' = f*f`, solution `I_1(2y)/y`.

The difference of the two right-hand sides, on one and the same function `f`, is

`int_0^y du [ f(u) f(y-u) - f(y) ] = -y^3/6 + O(y^5)`.  (1.2)

This is a real term minus a virtual term. It has the form of an incomplete cancellation, and it first matters in `f_2`, which it lowers from 2 to 1.

**Expansion of (1.1).** `gamma = sum_k g_k/w^(2k+1)` with `g_0 = 4` and `g_k = -8 f_(k-1) + sum_(i<k) g_i g_(k-1-i)`. So

* `g_1 = 16 - 8 f_0 = 8`,
* `g_2 = 64 - 8 f_1 = 56`,
* `g_3 = 512 - 8 f_2`, which is 504 for `f_2 = 1` and 496 for `f_2 = 2`.  (1.3)

So the two *formulas* differ at four loops only through `f_2`. This is a statement about the formulas. In BER `f` is the color-octet amplitude. In the shock-wave result `f` is only a way to write the published solution, and it has not been shown to be an octet amplitude of that approach.

## 2. The proposed term

This section motivates the term `E`. Nothing in sections 3 to 5 depends on it, because the theorems hold for the equations as they are written there.

**The published equation.** Let gluon 2 be the previous (polarized) emission, with momentum fraction `z'` and `x21 << x10`. The neighbor amplitude `Gamma(x10^2, x21^2, z's)` describes dipole 10 when all later polarized emissions must live shorter than gluon 2. In eq. (9b) of arXiv:2304.06161 every term of the next step, with gluon 3 at `z'' < z'`, is integrated over

`1/(z''s) < x32^2 < min[ x10^2, x21^2 z'/z'' ]`.  (2.1)

The bound `x32^2 z'' < x21^2 z'` is the lifetime condition `tau_3 < tau_2`.

**Which terms need the bound.** The step contains two kinds of terms.

1. Gluon 3 is polarized (helicity-dependent emission). The bound is needed. Section II.4.1 of arXiv:1610.06197 examines a polarized emission that follows an unpolarized one and finds that it needs the ordering of light-cone energies.
2. Gluon 3 is unpolarized (eikonal). Section II.4.2 of arXiv:1610.06197 computes the lowest-order diagrams of this case, a soft polarized gluon followed by a softer unpolarized one, and finds that both orderings of the light-cone energies contribute. It says "we obtain LLA evolution in the dipole 03 without any ordering of the light-cone energies, as is normal for the LLA evolution."

**What the same source says next, and why this work disagrees.** The next sentence of the source is "Such contribution is included in Eqs. (16)." The source adds that for `V, V^pol = 1` the real and virtual corrections "cancel exactly". Both statements go against a missing term, so they need an answer.

* In eq. (16b) of the source the factor `theta(min[x02^2, x21^2 z'/z''] - x32^2)` multiplies the whole bracket, and this includes the unpolarized real and virtual terms. The later eq. (9b) of arXiv:2304.06161 has the same limit on all terms. The ordering of the light-cone energies that the source finds to be absent is therefore imposed in the equation. As the equations are written, the region with the opposite ordering is not in them.
* The exact cancellation for `V, V^pol = 1` is correct, and `E` respects it. In that case the amplitude after the emission of the unpolarized gluon is a constant. `E` contains the difference of the neighbor amplitude at two dipole sizes, so it vanishes on every amplitude that does not depend on the dipole size. The cancellation fails only when further evolution makes the neighbor amplitude depend on the size of its dipole. The diagrams of the source stop before that step, so its check cannot see the effect.

This is a reading of the published equations and of the lowest-order diagrams. A calculation of the diagrams with one more polarized emission, which would decide the point, is not in the source and is not done here.

If this reading is right, the region

`x21^2 z'/z'' < x_k^2 < x10^2`,  `z'' < z'`  (2.2)

is open for an unpolarized gluon `k`. It is double logarithmic: it is a finite area in the plane of `ln z''` and `ln x_k^2`. It is empty unless `z'' > z' x21^2/x10^2`.

**The contribution of the region.** The following steps are a leading-logarithmic argument. Gluon `k` lives longer than gluon 2, so in the light-cone wave function it is taken to be emitted first, from dipole 10, with the leading-order kernel

`(alpha_s Nc/(2 pi^2)) (dz''/z'') d^2x_k x10^2/(x_1k^2 x_k0^2)`.  (2.3)

* Region `x_k << x10` near the polarized line 1. The kernel is `1/x_1k^2` and the angular integral gives `(alpha_s Nc/2 pi) (dz''/z'') (dx_k^2/x_k^2)`, which is weight 1 in our units.
* Real emission. Dipole 10 becomes the dipoles (1k) and (k0). The polarized line is in (1k), and the S-matrix of (k0) is one. Gluon 2 is then emitted at `x21 << x_k` from dipole (1k). Its own dipole (12) is not changed by `k`. Its neighbor dipole now has the size `x_k` and not `x10`.
* Virtual correction. The neighbor dipole keeps the size `x10`. The weight is minus the real weight.
* In both cases the later polarized emissions, now with `z''' < z''`, must still live shorter than gluon 2. The neighbor amplitude at `z''` therefore carries a second argument `X` with `X^2 z'' = x21^2 z'`.
* For the dipole (12) real and virtual parts cancel, because its amplitude does not know about `k`. For the neighbor dipole they do not cancel, because the neighbor amplitude depends on the size of its dipole.
* Region `x_k >> x10`. The kernel falls as `x10^2/x_k^4` and there is no logarithm.
* The amplitude `Gamma_2`. The polarized-emission kernel for gluon 2 contracts the vector amplitude of the neighbor dipole and picks its variation with the position `x_2` near the polarized line. Because `k` is emitted first, its kernel (2.3) contains `x_1` and `x_0` but not `x_2`. This variation of the real term is then `Gamma_2` of the dipole of size `x_k`, with the same coefficient as `Gamma_2` of size `x10` in the virtual term. So `Gamma_2` receives the same term as `Gamma`.

The proposed extra term, for `X = Gamma` and for `X = Gamma_2`, is

`E[X](x10^2,x21^2,z's) = abar int_(z' x21^2/x10^2)^(z') dz''/z'' int_(x21^2 z'/z'')^(x10^2) dx_k^2/x_k^2 { X(x_k^2, x21^2 z'/z'', z''s) - X(x10^2, x21^2 z'/z'', z''s) }`.  (2.4)

In this argument the weight of the term is fixed by the kernel (2.3). In the logarithmic variables `s = s10`, `t = s21`, `e = eta'` of eq. (10) of arXiv:2304.06161,

`E[X](s,t,e) = int_(e-t+s)^e db int_s^u da [ X(a,u,b) - X(s,u,b) ]`,  `u = t - e + b`.  (2.5)

With quarks the same argument holds for the neighbor amplitudes of the fundamental and of the adjoint dipole, since in the planar limit the kernel (2.3) is the same next to a quark line and next to one color line of a gluon. The term is added to the equations for `Gamma-bar`, `Gamma-tilde` and `Gamma_2` in eqs. (10) of arXiv:2508.00195. The equations for `G`, `Q`, `G_2`, `Q-tilde` have no neighbor and do not change, except that they contain the neighbor amplitudes.

**Behaviour at the lifetime boundary, and the weakest step.** Compare the integrand of `E` with the published kernel at the boundary `x_k^2 z'' = x21^2 z'`, where the second argument of the neighbor amplitude is equal to `x_k`.

* `Gamma`. The integrand of `E[Gamma]` becomes `Gamma(x_k^2, x_k^2) - Gamma(x10^2, x_k^2) = G(x_k^2) - Gamma(x10^2, x_k^2)`. Eqs. (16a), (16b) of arXiv:1610.06197 contain the same real-minus-virtual combination, `G_12 - Gamma_(10,21)` for S = 1, on the other side of the boundary. So `E[Gamma]` continues a published term across the boundary.
* `Gamma_2`. The integrand becomes `G_2(x_k^2) - Gamma_2(x10^2, x_k^2)`. Eq. (11d) of arXiv:2304.06161 has no unpolarized real-minus-virtual term at `x_k < x10`. So `E[Gamma_2]` has no published counterpart, and the integrand jumps at the boundary.

This asymmetry makes the `Gamma_2` part the weakest step of the proposal. It is also the part that was added after the first comparison with BER, as described next. Without it the four-loop coefficient is 488.

**How the term was found.** The term was not written down in its final form before the comparison with BER, and this limits what the agreement at large Nc proves. The order was as follows.

| time (26 December, UTC) and step | added to | weights (real, virtual) | coefficients from four loops on |
|---|---|---|---|
| 13:25 scan | `Gamma` only | (0,1) | 472 |
| 13:25 scan, and the first argument | `Gamma` only | (1,1) | 488, 4744, 48616 |
| 13:26 scan | `Gamma` only | (1,0) | 512, 5160, 54920 |
| 13:26 scan | `Gamma` only | (2,1) | 504, 5032, 52872 |
| 13:28 after the mismatch | `Gamma` and `Gamma_2` | (1,1) in both | 504, 4920, 50552 |
| 13:28 for comparison | `Gamma_2` only | (1,1) | 512, 5000, 51648 |
| BER | | | 504, 4920, 50552 |

The first argument had left out `Gamma_2`. It gave 488, not 504. The weight (2,1) reproduces 504 but fails at five loops. The part for `Gamma_2` was added after these mismatches were seen. What was not adjusted: the form of the term was then kept fixed, and the agreement at six loops, the all-order Theorem 1, and the whole dependence on `Nf/Nc` in Theorem 2 followed without a further choice. This makes the proposal plausible. It does not replace a derivation from diagrams.

## 3. Preparations

**Setup.** Large Nc, eqs. (11) of arXiv:2304.06161 with inhomogeneous terms `G^(0) = 0`, `G_2^(0) = 1` as there, plus (2.5). With `K(s,a,b) = Gamma(s,a,b) + 3 G(a,b) + 2 G_2(a,b) + 2 Gamma_2(s,a,b)`,

* `Gamma(s,t,e) = [int_s^t da int_a^(e-t+a) db + int_t^e da int_a^e db] K(s,a,b) + E[Gamma]`,  (3.1)
* `Gamma_2(s,t,e) = 1 + 2 int_0^s da int_a^(e-t+a) db (G + 2 G_2)(a,b) + E[Gamma_2]`,  (3.2)
* `G(s,e) = Gamma(s,s,e)`, `G_2(s,e) = Gamma_2(s,s,e)`, for `0 <= s <= t <= e`.

Put `rho = e - t` and `tau = t - s`. A hat is the Laplace transform from `rho` to `w`.

**Iteration.** The solution is the sum of iterates. The iterate of order `i` is a homogeneous polynomial of degree `2i` in `(s,t,e)`. This follows by induction, since each term on the right contains two integrations with limits linear in the variables. All statements below are identities between such formal series. "Polynomial" means polynomial in `s` and `tau` at each order, with coefficients that are polynomials in `1/w`.

**Lemma 1.** `E[X](s,t,t+rho) = int_s^t du int_s^u da [X(a,u,u+rho) - X(s,u,u+rho)]`. Hence, at fixed `rho`, `d_t E[X] = int_s^t da [X(a,t,t+rho) - X(s,t,t+rho)]` and `d_s d_t E[X] = -(t-s) d_s X(s,t,t+rho)`. On the diagonal `t = s` the quantities `E`, `d_s E`, `d_t E` (at fixed `rho` or at fixed `e`) and `d_s d_t E` (at fixed `rho`) all vanish.

*Proof.* Change variables from `b` to `u = t-e+b = b-rho`. The limits `e-t+s` and `e` become `s` and `t`. The first derivative is the integrand at `u = t`. In the second derivative the lower limit gives `-[X(s)-X(s)] = 0` and the integrand gives `-int_s^t da d_sX(s,t,t+rho)`. `E` is an integral over a triangle with side `t-s`, and its integrand vanishes at the lower limit `a = s`, so `E = O((t-s)^3)`. All first derivatives and the mixed derivative at fixed `rho` then vanish at `t = s`. The derivative at fixed `e` is a combination of `d_t` and `d_rho` at fixed `t`, and both vanish. QED

**Lemma 2 (Gaussian lemma).** Let `D_2 = d_s Gamma_2`. Then `D_2(s,t,t+rho) = exp(-tau^2/2) h(s,rho)` with `h(s,rho) = d_s G_2(s,s+rho) = 2 int_s^(s+rho) db (G + 2 G_2)(s,b)`.

*Proof.* The first two terms of (3.2) depend on `s` and `rho` only. By Lemma 1, `d_t D_2 = -(t-s) D_2` at fixed `s, rho`. The solution is the Gaussian times the value at `t = s`. At `t = s`, `E` does not contribute to `D_2`, so the value is the `s` derivative of the first two terms, `2 int_s^(rho+s) db (G+2G_2)(s,b)`. The same expression is `d_s G_2(s,s+rho)`, because `G_2(s,s+rho) = 1 + 2 int_0^s da int_a^(a+rho) db (G+2G_2)(a,b)`. QED

**Lemma 3.** Let `D = d_s Gamma` and `D-hat = exp(-tau^2/2) v(tau)`. Then

`v'' - (tau + w) v' + v + 2 h-hat = 0`.  (3.3)

*Proof.* At fixed `rho` differentiate the two integrals in (3.1) with respect to `t`. The first gives `int_t^(t+rho) db K(s,t,b)`. The second is `int_t^(t+rho) da int_a^(t+rho) db K(s,a,b)` and gives `-int_t^(t+rho) db K(s,t,b) + int_t^(t+rho) da K(s,a,t+rho)`. The sum is

`d_t Gamma = J + d_t E`,  `J(s,t,rho) = int_t^(t+rho) da K(s,a,t+rho)`.  (3.4)

Apply `d_s`. The terms `3G + 2G_2` in `K` do not depend on `s`. With Lemma 1, `(d_t + tau) D = int_t^(t+rho) da (D + 2 D_2)(s,a,t+rho)`. For any function `J` of this form with integrand `F`, `d_t J` at fixed `e` is `-F(s,t,e)`, and `d_t` at fixed `e` equals `d_t - d_rho` in the variables `(t,rho)`. So `(d_rho - d_t) J = F`. (3.5)
`J` vanishes at `rho = 0`, so `d_rho` becomes multiplication by `w`: `(w - d_t)(d_t + tau) D-hat = D-hat + 2 D_2-hat`. Insert the Gaussians. `(d_t+tau)` maps `exp(-tau^2/2) v` to `exp(-tau^2/2) v'`, and `(w-d_t)` maps that to `exp(-tau^2/2)(w v' + tau v' - v'')`. QED

**Lemma 4 (uniqueness).** Let `C` be a constant matrix and `c_0` a vector that does not depend on `tau`, both of order `abar`. The equation `v'' - (abar tau + w) v' + C v + c_0 = 0` has exactly one polynomial solution for each value `v(0)`.

*Proof.* Counting powers of `abar` as in section 0, at each order `v_i'' - w v_i' = (terms of lower order)`. The homogeneous equation has the solutions `1` and `exp(w tau)`. The second is not a polynomial in `tau`, so the polynomial solution at each order is unique up to a constant, and `v(0)` fixes the constant. A polynomial solution exists, because `d_tau (d_tau - w)` maps polynomials in `tau` onto polynomials in `tau`. QED

**Lemma 5 (diagonal).** `(d_s - w) G-hat = v(0)` and `w (d_s - w) G-hat = v'(0) - 4 G-hat - 4 G_2-hat`. Here `d_s` acts on `G-hat(s,w)`, the transform of `G(s,s+rho)`.

*Proof.* (i) `G(s,e) = Gamma(s,s,e)`, so `d_s G` at fixed `e` is `d_s Gamma + d_t Gamma` at fixed `e`, on the diagonal. At fixed `e`, `d_t` of the integrals in (3.1) is `int_t^e db K(s,t,b) - int_s^t da K(s,a,e-t+a) - int_t^e db K(s,t,b) = -int_s^t da K(s,a,e-t+a)`, which vanishes at `t = s`. `d_t E` vanishes by Lemma 1. So `d_s G|_e = D` on the diagonal. Also `d_s G|_e = (d_s - d_rho) G(s,s+rho)`, and `G(s,s) = 0`, so the transform is `(d_s - w) G-hat`. And `D-hat = v(0)` at `tau = 0`.
(ii) By (3.4) and Lemma 1, `d_t Gamma = J` on the diagonal, at fixed `rho`. So `d_s G-hat = v(0) + J-hat`, and by (i) `J-hat = w G-hat` on the diagonal. Differentiate this along the diagonal. `d_s J + d_t J` there is `d_s d_t Gamma + (d_rho J - K)`, where Lemma 1 removes `d_s d_t E` and (3.5) was used. `d_s d_t Gamma = d_t D` has the transform `v'(0)` at `tau = 0`, and `K = 4G + 4G_2` on the diagonal. So `w d_s G-hat = v'(0) + w^2 G-hat - 4 G-hat - 4 G_2-hat`. QED

## 4. Theorem 1 (large Nc)

**Theorem 1.** Let `G^(0) = 0` and `G_2^(0) = 1`. The solution of (3.1), (3.2), as a formal series, is `G_2-hat(s,w) = (1/w) exp(gamma s)`, where `gamma` is the solution with `gamma = 4/w + ...` of

`gamma (w - gamma) = 4 - 8/(w^2 - 1)`.

So the anomalous dimension is equal to the BER one (1.1) at every order. Without `E` the same steps give the published shock-wave result.

*Proof.* From Lemma 2, `h-hat = d_s G_2-hat = (2/w)(G-hat + 2 G_2-hat)`, so `G-hat = (w/2) d_s G_2-hat - 2 G_2-hat`.  (4.1)
The function `v = A (tau + w) - 2 h-hat` solves (3.3) for every `A(s,w)`, since `v'' = 0` and `-(tau+w)A + A(tau+w) - 2h-hat + 2h-hat = 0`. By Lemma 4 it is the solution, with `A = (v(0) + 2 h-hat)/w`. So `v'(0) = (v(0) + 2 h-hat)/w`. Write this as `v'(0) = (w - kappa)(v(0) + 2 h-hat)` with `kappa = w - 1/w`. Insert Lemma 5, (4.1) and `h-hat = d_s G_2-hat`:

`w (d_s - w) G-hat + 4 G-hat + 4 G_2-hat - (w - kappa)[(d_s - w) G-hat + 2 d_s G_2-hat] = 0`.

Substituting (4.1) the left side equals `(w kappa/2) [ d_s (d_s - w) + 4 - 8/(w kappa) ] G_2-hat`. (To see it, collect. The terms with `(d_s - w) G-hat` give `kappa (d_s - w)((w/2) d_s - 2) G_2-hat`, that is `kappa [(w/2) d_s (d_s-w) - 2 d_s + 2 w] G_2-hat`. The terms `4G-hat + 4G_2-hat` give `(2 w d_s - 4) G_2-hat`. The last term gives `-2(w - kappa) d_s G_2-hat`. The coefficients of `d_s` add to `-2 kappa + 2w - 2w + 2 kappa = 0`. The constants give `2 w kappa - 4`.) So `d_s (w - d_s) G_2-hat = [4 - 8/(w kappa)] G_2-hat`, and `w kappa = w^2 - 1`. This is a linear equation with constant coefficients in `s`. Its exponents are `gamma` and `w - gamma`. By the argument of Lemma 4, `exp((w-gamma)s)` starts with `exp(w s)` and is excluded. At `s = 0`, `G_2 = 1` gives `1/w`.

Without `E`. Lemma 2 becomes `D_2 = h`, and (3.3) becomes `D-hat'' - w D-hat' + D-hat + 2 h-hat = 0`. The polynomial solution is `D-hat = -2 h-hat + B exp(delta tau)` with `delta (w - delta) = 1`, `delta = 1/w + ...`. Then `v'(0)` is replaced by `delta (v(0) + 2 h-hat)`, that is `kappa = w - delta = 1/delta`. Lemma 5 holds unchanged. The result is `gamma (w - gamma) = 4 - 8 delta/w` with `w delta = 1 + delta^2`, the published result. QED

**Intercepts.** `gamma` has its rightmost branch point where `w^2 = 4 (4 - 8 phi/w)`. For BER this is `w^2 = 16 - 32/(w^2-1)`, or `w^4 - 17 w^2 + 48 = 0`, so `w^2 = (17 + sqrt(97))/2` and `w = 3.66393...`, which rounds to 3.66394. The polynomial `u^2 - 17u + 48` has only real roots, and this is the larger one, so there is no branch point further to the right. The value lies between 3.66393 and 3.66394.

For the shock-wave form put `phi = (16 - w^2) w/32` in `w phi = 1 + phi^2`, that is `q(w) = 1 + phi^2 - w phi = 0`. There is a root between 3.66074 and 3.66075, by the signs of `q` at the ends. It has `phi < 1`, so it lies on the perturbative branch. There is no larger real root. For `w >= 4`, `phi <= 0` and `q >= 1`. On `[3.66, 4]`, `phi >= 0` and `phi' = (16 - 3w^2)/32 < 0`, and `q' = (-phi')(w - 2 phi) - phi`. The functions `-phi'`, `w - 2 phi` and `-phi` increase there and the first two are positive, so `q'` is at least its value at 3.66, which is positive. So `q` increases and has one zero.

## 5. Theorem 2 (large Nc and Nf)

**BER in matrix form.** From hep-ph/9603204, section 2 and eqs. (3.12), (3.13), at large Nc and Nf, gluon entry first, divided by Nc:

`M_0 = [[4, -n],[1, 1/2]]`,  `M_8 = [[2, -n/2],[1, 0]]`,  `G_0 = diag(1, 1/2)`,

`gamma (w - gamma) = M_0 - (4/w) G_0 X`,  `w X = M_8 + X' + X^2`.  (5.1)

Write `X = M_8 Y`. `Y` is the power series in `1/w` with coefficients polynomial in `M_8` that solves `w Y = 1 + Y' + M_8 Y^2`, and `Y = 1/w + ...` is invertible also when `M_8` is singular.

**Theorem 2.** Take eqs. (10) of arXiv:2508.00195 with inhomogeneous terms `G_2^(0) = 1` and zero for the others, and add `E` to the equations for `Gamma-bar`, `Gamma-tilde` and `Gamma_2`. Then `(G_2-hat, -Q-tilde-hat/2)^T = exp(gamma s) (1/w, 0)^T` with the matrix `gamma` of (5.1), for every `n`. Without `E` the same holds with `Y` replaced by the solution of `w Y = 1 + (M_8 - 1) Y^2`.

*Proof.* The equations have the form of section 3 with the kernels

* `Gamma-tilde`: `K_1 = 3G + Gamma-tilde + 2 G_2 + (2 - n/2) Gamma_2 - (n/4) Gamma-bar - (n/2) Q-tilde`, plus `-(n/4) int_0^s da int_a^(e-t+a) db L_Q`,
* `Gamma-bar`: `K_2 = 2G + 2 Gamma-tilde + Q - Gamma-bar + 2 Gamma_2 + 2 G_2`, plus `(1/2)[int_0^t da int_a^(e-t+a) db + int_t^e da int_a^e db] L_Q`,
* `Gamma_2`: as (3.2), and `Q-tilde(s,e) = -int_0^s da int_a^(e-s+a) db L_Q`, with `L_Q = Q + 2 G_2`.

*Step 1, the equation in tau.* Let `D = d_s (Gamma-tilde, Gamma-bar)^T`. The functions `G`, `Q`, `G_2`, `Q-tilde`, `L_Q` in the kernels do not depend on `s`. At fixed `rho` the first extra term does not depend on `t`, and the second contributes to `d_t` a term that does not depend on `s`. So Lemmas 1 to 3 hold and give, with `h-hat = d_s G_2-hat`,

`v'' - (tau + w) v' + C v + c h-hat = 0`,  `C = [[1, -n/4],[2, -1]]`,  `c = (2 - n/2, 2)^T = C (2,2)^T`.  (5.2)

So `v = v_h - 2 h-hat (1,1)^T`, where `v_h` solves the homogeneous equation.

*Step 2, the ratio.* By Lemma 4 the homogeneous polynomial solution is linear in its initial value, so `v_h'(0) = R(w) v_h(0)`. The equation depends on `tau + w` only, so the logarithmic derivative of the matrix solution at `tau` is `R(w + tau)`, and `R` satisfies `w R = C + R' + R^2`, `R = C/w + ...`. This determines `R` uniquely order by order. Let `S = diag(1,2)`. Then `C = S (M_8 - 1) S^-1`. Claim: `R = w - S Y^-1 S^-1`. Proof of the claim: put `R = S r S^-1` and `r = w - Y^-1`. Everything commutes. `r' = 1 + Y^-2 Y'`, and `(M_8 - 1) + r' + r^2 - w r = M_8 + Y^-2 Y' + Y^-2 - w Y^-1 = Y^-2 (M_8 Y^2 + Y' + 1 - w Y) = 0`. Define `kappa = w - R = S Y^-1 S^-1`.

*Step 3, the diagonal.* Let `g = (G-hat, Q-hat)^T`, `y = (G_2-hat, Q-tilde-hat)^T`, `r_0 = (-n/4, 1/2)^T`. At fixed `e` and `t = s` the extra terms now give a contribution to `d_t`: for `Gamma-tilde` it is `(n/4) int_0^s da L_Q(a, a+rho)` and for `Gamma-bar` it is `-(1/2) int_0^s da L_Q(a, a+rho)`. Since `Q-tilde(s,s+rho) = -int_0^s da int_0^rho dq L_Q(a,a+q)`, `d_rho Q-tilde = -int_0^s da L_Q(a,a+rho)`, so the contribution is `r_0 d_rho Q-tilde`. All of `G`, `Q`, `Q-tilde` vanish at `rho = 0`. As in Lemma 5(i), `d_s g = v(0) + p` with `p = w g + w r_0 Q-tilde-hat`.  (5.3)
As in Lemma 5(ii), `p` is the transform of `d_t (Gamma-tilde, Gamma-bar)` at fixed `rho` on the diagonal, that is of `int_t^e da [K + (0, L_Q/2)]`, and

`d_s p = v'(0) + w p - K_diag - (0, 1/2)^T L_Q-hat`,  (5.4)

`K_diag = [[4, -n/4],[4, 0]] g + (4 - n/2, 4)^T G_2-hat + (-n/2, 0)^T Q-tilde-hat`.

*Step 4, elimination.* From the equations for `G_2` and `Q-tilde`, `d_s G_2-hat = (2/w)(G-hat + 2 G_2-hat)` and `d_s Q-tilde-hat = -(1/w) L_Q-hat`, so with `sigma = diag(1/2, -1)`

`g = w sigma d_s y - 2 G_2-hat (1,1)^T`,  `L_Q-hat = -w d_s Q-tilde-hat`.  (5.5)

Let `N = [[2, n/4],[2, -1/2]]`. Then `p = w (w sigma d_s - N) y`. Let `Z = sigma d_s (d_s - w) + N`. From (5.3) and (5.5), `v(0) + 2 h-hat (1,1)^T = w sigma d_s^2 y - p = w Z y`. Also `(d_s - w) p = w (w Z - N d_s) y`. By Steps 1 and 2, `v'(0) = R (v(0) + 2 h-hat (1,1)^T) = w R Z y`. Then (5.4) becomes

`w (w - R) Z y = w N d_s y - K_diag - (0,1/2)^T L_Q-hat`.

Insert (5.5) in `K_diag`. The result is `K_diag = w [[2, n/4],[2, 0]] d_s y - [[4, n/2],[4, 0]] y`. The derivative terms on the right are `w N d_s y - w [[2, n/4],[2, 0]] d_s y + (w/2)(0, d_s Q-tilde-hat)^T = 0`. So

`w kappa Z y = B y`,  `B = [[4, n/2],[4, 0]]`.  (5.6)

*Step 5, the BER form.* Multiply (5.6) by `sigma^-1 kappa^-1/w` with `kappa^-1 = S Y S^-1`:

`d_s (d_s - w) y = [ -sigma^-1 N + (1/w) sigma^-1 S Y S^-1 B ] y`.

Let `T = diag(1,-2)` and `y = T y_1`, so `y_1 = (G_2-hat, -Q-tilde-hat/2)^T`. Direct multiplication gives

* `sigma^-1 N = [[4, n/2],[-2, 1/2]] = T M_0 T^-1`,
* `S^-1 B = [[4, n/2],[2, 0]] = M_8 diag(2,-1)` and `diag(2,-1) T = 2`,
* `T^-1 sigma^-1 S = T^-1 diag(2,-2) = diag(2,1) = 2 G_0`.

So `d_s (w - d_s) y_1 = [ M_0 - (4/w) G_0 M_8 Y ] y_1`, which is (5.1). The polynomial solution is unique for a given value at `s = 0`, because the homogeneous leading-order equation has the extra solution `exp(w s)` only. `exp(gamma s) y_1(0)` with the series solution `gamma = M_0/w + ...` of (5.1) is such a solution, and `y_1(0) = (1/w, 0)^T`.

*Without `E`.* Then `D_2 = h` and `D-hat'' - w D-hat' + C D-hat + c h-hat = 0`. The homogeneous polynomial solution is `exp(R tau)` with `R (w - R) = C`. With `R = S r S^-1` and `Y = (w - r)^-1`, `r = (M_8 - 1) Y`, and `1 = (w - r) Y` is `w Y = 1 + (M_8 - 1) Y^2`. Steps 3 to 5 do not change. QED

**Four loops with quarks.** The coefficients of `abar^4/w^7` in `gamma_GG` are `(2016 - 557 n + 20 n^2)/4` for BER and for the completed equations, and `(1984 - 549 n + 20 n^2)/4` for the published equations. The second one is eq. (106b) of arXiv:2508.00195.

**Basis.** `y_1` is the basis in which the matrix is literally the BER matrix. The gluon and quark helicity distributions are proportional to `G_2` and to `n Q-tilde`. In that basis the matrix is conjugate to the one here. All eigenvalues, and so the leading small-x powers, are the same.

**Independent check with quarks.** The program `src/grid_check.py` solves the integral equations with quarks at finite coupling on a grid, with the trapezoidal rule and Richardson extrapolation. It uses no expansion in the coupling and none of the steps above. For `n` = 0.4, 1 and 2 the solution with `E` agrees with `exp(gamma s)` from (5.1), and the solution without `E` agrees with the shock-wave form, each to a relative accuracy better than `1e-5`. The other form is off by more than `1e-3` each time. The output is in `runs/grid_check.txt`. This is a numerical check and not part of the proof.

**Theorem 3 (constant initial conditions).** Let the inhomogeneous terms of the equations of Theorem 2 be arbitrary constants `g_0` (for `G`, `Gamma-tilde`), `q_0` (for `Q`, `Gamma-bar`), `k_0` (for `G_2`, `Gamma_2`) and `u_0` (for `Q-tilde`). Then

`d_s (w - d_s) y_1 = [ M_0 - (4/w) G_0 M_8 Y ] y_1 + (1/w) (2 c_1, c_2/2)^T`,  `(c_1, c_2) = (g_0 - n u_0/4, q_0 + u_0/2)`,  (5.7)

with the BER `Y` if `E` is present and the shock-wave `Y` if it is not. The source does not depend on `s`. So the solution is `exp(gamma s)` times a constant vector plus a constant vector, with the same matrix `gamma` as in Theorem 2. At large Nc without quarks the same holds for `G_2-hat` alone, with the source `2 g_0/w`.

*Proof.* `E` vanishes on constants. Lemmas 1 to 4, Steps 1 and 2, and (5.5) contain only derivatives of the amplitudes with respect to `s`, or the vanishing of `J` at `rho = 0`. The constants do not enter there. They enter in Step 3 through the boundary values at `rho = 0`, which are `G(s,s) = g_0`, `Q(s,s) = q_0`, `Q-tilde(s,s) = u_0`, since all integrals vanish at `rho = 0`. The transform of `d_rho g` is `w g - (g_0, q_0)^T`, and that of `d_rho Q-tilde` is `w Q-tilde-hat - u_0`. So (5.3) becomes `d_s g = v(0) + p` with `p = w g + w r_0 Q-tilde-hat - c`, `c = (g_0, q_0)^T + r_0 u_0 = (c_1, c_2)^T`. Equation (5.4) keeps its form for this `p`, because `p` is the transform of an integral that vanishes at `rho = 0`. In Step 4, `v(0) + 2 h-hat (1,1)^T = w Z y + c` and `(d_s - w) p = w (w Z - N d_s) y + w c`. The terms with `c` add `w c` on the left of the elimination and `R c` on the right, so (5.6) becomes `w kappa Z y = B y - kappa c`. Step 5 multiplies by `sigma^-1 kappa^-1/w` and by `T^-1`. The new term is `-(1/w) T^-1 sigma^-1 c` in `d_s (d_s - w) y_1`, and `T^-1 sigma^-1 = diag(2, 1/2)`. This is (5.7). The matrix on the right of (5.7) is `4 + O(1/w^2)` in the gluon entry and has the leading part `M_0`, whose determinant is `2 + n > 0`, so it has an inverse as a formal series. Hence a constant particular solution exists. The remaining part is a polynomial solution of the homogeneous equation, which is `exp(gamma s)` times a constant vector by the uniqueness argument of Step 5. For large Nc without quarks repeat this with Lemma 5 and one component. There `kappa` is a scalar and `(w kappa/2)[d_s(d_s - w) + 4 - 8/(w kappa)] G_2-hat + kappa g_0 = 0`. QED

## 6. Test of one BER input with the exact two-loop amplitude

**What is tested.** The second coefficient `f_2` of the helicity-odd color-octet amplitude, which is an input of the BER singlet equation. BER has `f_2 = 1`. The shock-wave formula (1.1) corresponds to 2. This section uses the exact two-loop gg to gg amplitudes (Bern, De Freitas, Dixon, hep-ph/0201161).

**What is not tested.** The singlet equation (1.1) itself. Appendix A of arXiv:2304.06161 raises doubts about the infrared evolution equations from order `alpha_s^4` on, and a value of `f_2` does not remove them.

**Data.** `x = t/s`, `y = -1 - x`, `L = ln(s/(-t))`, so `X = ln(-x) = -L`. Coefficients of `X^2` (one loop) and `X^4` (two loops) of the leading-color partial amplitude with color trace 1234, read from the equations named.

| | `- - + +` | `- + - +` |
|---|---|---|
| tree (2.22) | `-1/x` | `-y^2/x` |
| one loop, Nc (3.40), (3.45) | `-1/(2x)` | `-(1-xy)^2/(2 x y^2)` |
| two loops, Nc^2 (A.31), (A.46) | `(x^2+6y^2-3xy)/12 + y(y^2-3xy+6x^2)/(8x)` | `-(1+x^2)(3/x - 2/y^2)/24` |
| one loop, Nf (3.42), (3.48) | `0` | `x/(2y^2) - 1/4` |
| two loops, Nc Nf (A.34), (A.51) | `(2x^2-6xy+3y^2)/24` | `-(1+x^2)/(16 y^2)` |

The expansion parameter of these remainders is `alpha_s/(2 pi)` per loop, eq. (3.27), so a power of Nc per loop turns it into `abar`. Terms with `X + i pi` have the same leading coefficient.

**Assumptions.** Neither of them is proved here.

* (A1) Soft gluons below the scale `-t` factor out and do not depend on helicity. The leading-power amplitude, a reggeized gluon exchange, has no other double logarithm at the infrared scale `-t`. So its double logarithms `H` are the conversion factor from the finite remainder to an amplitude with infrared cutoff `-t`.
* (A2) The helicity-odd part of the leading-color partial amplitude with color trace 1234 is identified with the BER octet partial wave. No projection on signature and no projection on the t-channel octet is carried out. At relative order `t/s`, the helicity-odd part over `H` is `alpha + beta f(L)`. The constant `alpha` is the subleading part of the same gluon exchange. `f` is the octet amplitude of section 1.

(A1) passes one consistency check: at leading power both helicity configurations give `H = 1 + L^2/2 + L^4/8`, equal to `exp(L^2/2)` to this order. The constants `alpha`, `beta` are fixed at tree level and one loop, where BER and the shock wave agree on `f_0 = f_1 = 1`. They are fitted, so the tree and one-loop values of the pure-gluon part are not tests. (A2) is a physical picture and has no derivation here.

**Evaluation at x -> 0.** Odd part, `(- + - +)` minus `(- - + +)` at order `x^0`:

* tree: `-2`,
* one loop: `0`,
* two loops: `1/12 - (-1/4) = 1/3`.

Dividing by `H`: `odd/H = -2 + L^2 + L^4/12 + ...`

With `f = 1 + L^2/2 + f_2 L^4/24` this gives `beta = 2`, `alpha = -4`, and `beta f_2/24 = 1/12`. So

**under (A1) and (A2), `f_2 = 1`, as in BER. The value 2 would require `L^4/6`.**

The four-loop coefficient `512 - 8 f_2 = 504` follows from this only if the singlet equation (1.1) with the physical octet amplitude is accepted. That is the BER equation. The other support for 504 is Part I, which rests on the proposed term `E`.

*Remark.* The fitted value `alpha = -4` agrees with a partial-wave estimate. For t-channel helicities `(2, +-2)` the function is `((1 +- z)/2)^2 P_(J-2)` with a Jacobi polynomial of indices `(0,4)` or `(4,0)`, and its two leading terms are `z^J (1 +- 4/(J z))`. At `J = 1` a pole `C z` with `z = 2s/t` and `C z = -s/t` has `C = -1/2`, and the difference between the two configurations is `8 C = -4`.

**Second number, with quarks.** No constant is left to fit. The octet amplitude is `M_8 Y`, and its gg entry over Born is

* BER: `1, 1 - n/4, 1 - 3n/4`,
* shock wave: `1, 1 - n/4, 2 - n`.

The part linear in `n` of `H (alpha + beta f)` is `beta (-n/4) L^2/2 = -(n/4) L^2` at one loop. The amplitude gives `-1/4`. At two loops it is `beta [f_2^(n)/24 + (-1/4)(1/2)(1/2)] L^4`, that is

* BER: `-1/16 - 1/8 = -3/16`,
* shock wave: `-1/12 - 1/8 = -5/24`,
* exact amplitude: `-1/16 - 1/8 = -3/16`.

Under the same assumptions the amplitude agrees with the BER octet input. The numbers for the shock wave in this section result from reading its formula (1.1) as if `f` were an octet amplitude. That approach does not define one, so the difference is not evidence against it.

**Strength of the test.** It consists of two two-loop numbers, 1/12 against 1/6 and -3/16 against -5/24. The one-loop Nf number -1/4 agrees with both approaches. The redundancy is low. A three-loop test with no constant left to fit is described in section 8. It was not done.

## 7. Relation to the doubts about BER

Appendix A of arXiv:2304.06161 suggests that the infrared evolution equations may miss hard non-ladder gluons from order `alpha_s^4`. This work does not disprove that. If the proposed term `E` is the right completion, then a different formalism gives the BER anomalous dimensions, and nothing would be missing in BER at large Nc or at large Nc and Nf. This conclusion is as strong as the argument for `E` in section 2.

## 8. What stays open

* Whether 504 is the QCD value. A direct four-loop calculation of the polarized splitting function would decide it. None is done here.
* A diagram calculation of the region of section 2, with one more polarized emission after the unpolarized gluon. It would confirm or refute `E`.
* A proof of (A1) and (A2), including the signature and color projection.
* The three-loop amplitude test. With (A1), (A2) the coefficient of `L^6` in `odd/H` is `2 f_3/720`, which is `1/360` for BER (`f_3 = 1`) and `1/72` for the shock-wave form (`f_3 = 5`). No constant is left to fit. The exact three-loop amplitudes are public (arXiv:2112.11097), but their expressions are in ancillary files that were not available in this work. The test was not done.
* The term `E` with saturation (S different from 1) and at finite Nc.
* Whether `E` is the only completion that gives the BER anomalous dimensions.
* Initial conditions that depend on the dipole size or the energy. Theorem 3 covers constants only.
* Single logarithms and running coupling.
