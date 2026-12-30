# A black hole with the dominant energy condition whose photon period is shorter than the ring circumference

Units: G = c = 1, and lengths are measured in units of the areal radius of the photon ring of the background, so r_* = 1. A constant rescaling gives any other size.
"DEC" is the dominant energy condition. It says that for every future timelike u the vector $`-T^a{}_b u^b`$ is future causal or zero. All tensors below are $`G_{ab} = 8\pi T_{ab}`$. The factor $`8\pi`$ does not matter for the DEC.

## 1. The family

**Smooth step.** S(u) = 0 for u <= 0, S(u) = 1 for u >= 1, and $`S(u) = 1/(1+\exp(1/u - 1/(1-u)))`$ in between. S is smooth, nondecreasing, and S(u)+S(1-u) = 1.

**Mass function.** $`m'(r) = \frac{3}{10} S(50(r-\frac{12}{25})) (1-S(10(r-2)))`$ and $`m(1/2) = 11/60`$. Hence

- m = (9r+1)/30 for 1/2 <= r <= 2 (the "plateau"),
- m = m1 = 11/60 - (3/10)(1/50)(1/2) = 541/3000 for r <= 12/25,
- m = M = 19/30 + (3/10)(1/10)(1/2) = 389/600 for r >= 21/10.

The two integrals use that S has integral 1/2 over [0,1], by the symmetry of S.

**Background.** $`g_0 = -A^2dt^2 + dr^2/B + r^2d\theta^2 + r^2\sin^2\theta d\phi^2`$ on r > 2 m1, with B = 1-2m/r, (ln A)' = m/(r(r-2m)) and A -> 1 at infinity.

**Local coordinates at the ring.** x(r) is the solution of dx/dr = 1/(r sqrt B) with x(1) = 0, and y = theta - pi/2. Then $`dr^2/B + r^2d\theta^2 = r^2(dx^2+dy^2)`$. Put $`\rho^2 = x^2+y^2`$. On the plateau B = 2/5 - 1/(15r) and the solution is $`r = \frac16\cosh^2(z)`$, $`z = x/\sqrt{10} + \mathrm{artanh}\sqrt{5/6}`$.

**Beam profile.** Fix once and for all e = 1/100. For 0 < s < 1 let

```math
E(s) = \exp\Big(\frac{3s}{2} - \frac{s^2}{1-s^2}\Big),\qquad F(s) = \int_s^1 \frac{E(\sigma)}{\sigma}d\sigma,
```

and E = F = 0 for s >= 1. For a parameter 0 < d < 1 put $`s = \sqrt{\rho^2+d^2}`$ and h = e F(s).

**The metric.** With R = r sin(theta), W = A/R:

```math
g_d = g_0 + hR^2(d\phi - W dt)^2 .
```

The added term is a thin circular beam that moves along the photon ring. The number d is the radius of its core. The background, the mass M and the strength e are the same for all d.

## 2. Theorem

For every d with 0 < d < 1:

1. $`g_d`$ is a smooth, circular, stationary, axisymmetric, reflection symmetric, asymptotically flat black hole exterior with a connected regular horizon. It is exactly Schwarzschild (mass M) for r >= 21/10 and near the horizon (mass m1).
2. $`g_d`$ obeys the DEC at every point outside the horizon.
3. On the equator $`\Omega_+ = A(r)/r`$. Its unique global maximum is at r = 1, and this circle is a null geodesic.
4. With T = 2 pi/Omega_+(1) and L = 2 pi sqrt(C(1)), $`T/L = 1/(A(1)\sqrt{1+h_0})`$, h_0 = eF(d), where 9.789 <= 1/A(1)^2 <= 10.602 and ln(7/(10d)) <= 100 h_0 <= ln(1/d) + 5/2.

So T < L whenever ln(1/d) >= 961, and T > L whenever ln(1/d) <= 876. For the explicit mass function of Section 1 a floating point evaluation gives 1/A(1)^2 = 10.19114 and puts the change at ln(1/d) = 918.50. Further, T/L <= 0.982 for d = exp(-1000), T/L <= 0.497 for d = exp(-4200), and T/L -> 0 when d -> 0. The bound T >= L is false under the DEC, and no positive constant c gives T >= cL.

5. The same holds, including the strong energy condition, with a horizon of nonzero angular velocity (Section 8).

## 3. Lemma 1 (Einstein tensor)

Let l, A > 0, R > 0, h >= 0 be functions of (x,y), W = A/R, and

```math
g = e^{2l}(dx^2+dy^2) - A^2dt^2 + R^2d\phi^2 + hR^2(d\phi-Wdt)^2 .
```

Let k = (d_t + W d_phi)/A and n = (d_t - W d_phi)/(2A) + (h/2)k. Put U = ln(A/R), V = ln(AR). Let D be the flat gradient and Lap the flat Laplacian in (x,y). Then k and n are null and future directed (dt(k) > 0, dt(n) > 0), k.n = -1, and the determinant of the t,phi block is $`-A^2R^2`$. The scaled components a = e^{2l}G(k,k), b = e^{2l}G(n,n), c = e^{2l}G(k,n) and S = (G_xx, G_xy, G_yy) are

- a = a0 - h |DU|^2,
- b = a0 (1-h^2)/4 - (Lap h)/2 - (DV.Dh)/2 + h|DU|^2/4 - h DU.Dh - h^3|DU|^2/4,
- c = c0 + (DU.Dh)/2 + h^2|DU|^2/4,
- S = S0 + [sym(DU Dh) - (DU.Dh/2) I] + (h^2/4)[2 DU DU - |DU|^2 I].

Here a0, c0, S0 are the values for h = 0, a0 = Lap U + DU.DV, and sym(u v) = (uv^T+vu^T)/2. Components that mix (t,phi) with (x,y) vanish.

*Proof.* Direct computation with general functions l, A, R, h. The program does it symbolically (Claim 1). QED

The first bracket in S has eigenvalues $`\pm|DU||Dh|/2`$ and the second term has eigenvalues $`\pm h^2|DU|^2/4`$. Indeed, for vectors u, v the trace of sym(uv) - (u.v/2)I is 0 and its determinant is $`-|u|^2|v|^2/4`$.

## 4. Lemma 2 (DEC from null components)

Let k, n be future null with k.n = -1, let T have components a, b, c on (k,n) as above, a symmetric block S on the orthogonal plane and no mixed components. If a, b, c >= 0 and c + sqrt(ab) >= |S| (operator norm), then the DEC holds. Conversely, the DEC implies these four inequalities. If the four inequalities hold and tr S >= 0, the strong energy condition holds.

*Proof.* A future causal u is u = αk + βn + z with α, β >= 0 and 2αβ >= |z|^2. The vector J = -T(u) is λk + νn - Sz with ν = αa + βc and λ = αc + βb, both >= 0. Then
2λν = 2(α²ac + β²bc + αβ(ab+c²)) >= 2αβ(ab + c² + 2c sqrt(ab)) = 2αβ (c+sqrt(ab))² >= |z|²|S|² >= |Sz|².
So J is causal with λ, ν >= 0, hence future directed or zero.
For the converse, the DEC extends to future null u by continuity. For u = k we get λ = c and ν = a, and for u = n we get λ = b and ν = c. So a, b, c >= 0. Let z be a vector with |Sz| = |S||z| and |z|² = 2αβ. Then 2λν >= |Sz|² reads α²ac + β²bc + αβ(ab+c²) >= αβ|S|². If ab > 0, take α = sqrt(b), β = sqrt(a). This gives (c+sqrt(ab))² >= |S|². If a = 0, divide by αβ and let β/α -> 0, which gives c² >= |S|². The case b = 0 is the same with α and β exchanged.
For the strong condition take u unit timelike, 2αβ = 1+|z|². Then T(u,u) + (tr T)/2 = aα² + bβ² + c|z|² + S(z,z) + (tr S)/2 >= sqrt(ab) + (sqrt(ab)+c-|S|)|z|² + (tr S)/2 >= 0. QED

## 5. Lemma 3 (background)

(a) $`G(g_0)`$ is diagonal in the static frame with energy density K = 2m'/r², radial pressure 0 and tangential pressures p = K m/(2(r-2m)).
(b) $`g_0`$ obeys the DEC and 2m < r for r > 2 m1. The horizon r = 2 m1 = 541/1500 is a regular Schwarzschild horizon.
(c) 3m - r has the sign of 1 - r. So A/r increases strictly for r < 1 and decreases strictly for r > 1.
(d) 9.789 <= 1/A(1)² <= 10.602.

*Proof.* (a) Direct computation (Claim 1, the dragged formula of Section 8 with w = 0).
(b) K >= 0, and 0 <= p <= K holds exactly when r >= 5m/2. Where K is not zero, r >= 12/25. On [12/25,1/2], m <= 11/60 and (5/2)(11/60) = 11/24 < 12/25. For r >= 1/2, m' <= 3/10 gives m <= (9r+1)/30, so m/r <= 3/10 + 1/(30r) <= 11/30 < 2/5. For r <= 12/25 the metric is Schwarzschild of mass m1, and 2 m1 < 12/25. There (ln A)' = m1/(r(r-2m1)), so A is a constant times sqrt(1-2m1/r). The constant is absorbed in the unit of t, and the usual Kruskal extension applies.
(c) (ln(A/r))' = (3m-r)/(r(r-2m)). On the plateau 3m - r = (1-r)/10. Since 0 <= m' <= 3/10, m >= (9r+1)/30 for r < 1/2 and m <= (9r+1)/30 for r > 2. So 3m-r >= (1-r)/10 for r <= 1 and 3m-r <= (1-r)/10 for r >= 1.
(d) A(1)² = exp(-2 ∫_1^∞ m/(r(r-2m)) dr), and the integrand increases with m. For r >= 1, (9 min(r,2)+1)/30 <= m <= (9 min(r,21/10)+1)/30. For the profile (9 min(r,r2)+1)/30 the integral is elementary. On [1,r2], m/(r(r-2m)) = (1-B)/(2rB) has the primitive (5/4) ln(6r-1) - (1/2) ln r. The part beyond r2 gives the factor B(r2) = (6r2-1)/(15 r2). With q = (6r2-1)/5 the result is A(1)² = q^{-5/2} r2 (6r2-1)/(15r2) = q^{-3/2}/3. The values r2 = 2 (q = 11/5) and r2 = 21/10 (q = 58/25) give the two bounds. QED

## 6. Lemma 4 (constants on the disc)

The disc ρ < 1 lies in 11/20 < r < 2, and x(1/2) < -1. On it, with s in [ρ,1):

(a) 4/15 <= B <= 11/30. The scaled background values are a0 = (3/5)(1+w), c0 = (3/10)(1-w), S0 = diag(0, 3w/5), with w = p/K = (1-B)/(4B) <= 11/16, and 0.859 <= a0 <= 1.0125.
(b) |DU| <= (ρ/s) tan s.
(c) |DV| <= v(s), v(s)² = V0² + tan² s, V0 = max (1+B)/(2 sqrt B) <= 1.2265.

*Proof.* B increases with r on the plateau, B(1/2) = 4/15, B(1) = 1/3, B(2) = 11/30. So -x(11/20) >= ln(20/11) sqrt 3 > 1.035 and x(2) >= ln 2/sqrt(11/30) > 1.14. This gives the location of the disc.
(a) r²K = 2m' = 3/5 and m/(r-2m) = (1-B)/(2B). The scaling factor is e^{2l} = r². So a0 = r²(K+p), c0 = r²(K-p)/2 and a0 = (3/20)(3+1/B), which is monotone in B.
(b) R = r cos y. Hence U_y = tan y and U_x = r sqrt(B) (3m-r)/(r(r-2m)) = (1-3B)/(2 sqrt B). With dB/dx = sqrt(B)(2/5-B) we get dU_x/dx = -(1+3B)(2/5-B)/(4B). Its absolute value decreases in B, so it is at most its value 0.225 at B = 4/15. Since U_x(0) = 0, |U_x| <= 0.225|x|. By convexity of tan, tan|y| <= (|y|/s) tan s, because |y| <= s. Also 0.225 <= 1 <= tan(s)/s. So |DU|² <= (x²+y²) tan² s/s².
(c) V_x = sqrt(B)(m/(r-2m)+1) = (1+B)/(2 sqrt B), which decreases for B < 1, and V_y = -tan y. QED

## 7. The DEC on the beam

**Lemma 5 (profile).** For every 0 < d < 1, h is a smooth function that vanishes for ρ² >= 1-d². Moreover, with Eprime = dE/ds and s < 1,

(a) |Dh| = eEρ/s² <= eE/s,
(b) -Lap h >= e Eprime/s,
(c) 0 <= h <= e(ln(1/s) + 5/2),
(d) E <= exp(9/16), E/(1-s²)² <= 4 exp(1/2), and s Eprime <= 2E.

*Proof.* E and all its derivatives tend to 0 at s = 1, so F is smooth on (0,∞). Since s >= d > 0, s is a smooth function of (x,y).
(a) dF/ds = -E/s and Ds = (x,y)/s.
(b) For a radial function, Lap h = (1/ρ) d/dρ(ρ dh/dρ), and ρ dh/dρ = -eEρ²/s² = -eE(1-d²/s²). With ds/dρ = ρ/s this gives -Lap h = e[2d²E/s⁴ + ρ² Eprime/s³]. The difference to e Eprime/s is e d²(2E - s Eprime)/s⁴ >= 0 by (d).
(c) E <= exp(3s/2), so F(s) <= ln(1/s) + ∫_0^1 (exp(3σ/2)-1)/σ dσ, and the integral is the sum over n >= 1 of (3/2)^n/(n n!) < 5/2.
(d) s²/(1-s²) >= s² and 3s/2 - s² <= 9/16. With u = 1/(1-s²), E u² = exp(3s/2) u² exp(1-u) <= exp(3/2) 4/e, because u² exp(-u) is largest at u = 2. Finally s Eprime/E = 3s/2 - 2s²u² < 2. QED

**Lemma 6.** On the disc a >= 0.924 a0 and 4b >= 0.62 a0, for every 0 < d < 1.

*Proof for a.* By Lemmas 1, 4(b), 5(c), a0 - a = h|DU|² <= e(ln(1/s)+5/2) tan² s. Since tan² s <= s² tan² 1 and s² ln(1/s) <= 1/(2 exp(1)), this is at most 0.0652. And 0.0652/0.859 < 0.076.

*Proof for b.* Drop the nonnegative term h|DU|²/4 in Lemma 1 and use Lemmas 4 and 5 for the others. With Eprime = E(3/2 - 2s/(1-s²)²),

b >= a0(1-h²)/4 + (eE/(2s)) (3/2 - v(s) - 2s/(1-s²)²) - ehE tan(s)/s - h³ tan²(s)/4.   (*)

The third term uses |h DU.Dh| <= h (ρ/s) tan s eEρ/s² <= ehE tan(s)/s.

*Case 1: exp(-15/2) <= s < 1.* By 5(c), h <= 1/10. Here V0 = 1.2264... < 3/2, so v(s) - 3/2 <= V0 + tan² s/(2V0) - 3/2 <= tan² s/(2V0). The second term of (*) is at least -e[E/(1-s²)² + E tan² s/(4 V0 s)] >= -e[4 exp(1/2) + exp(9/16) tan²(1)/(4V0)] > -0.0747, since tan² s/s <= tan² 1. The last two terms of (*) are at least -e exp(9/16) tan(1)/10 - tan²(1)/4000 > -0.0034. So 4b/a0 >= 1 - 1/100 - 4(0.0747+0.0034)/0.859 > 0.62.

*Case 2: 0 < s <= exp(-15/2).* Put λ = ln(1/s) >= 15/2. Then h <= (λ+5/2)/100 <= λ/75. Here E >= 1, and 3/2 - v(s) - 2s/(1-s²)² >= 0.27. So the second term of (*) is at least 0.00135 exp(λ) >= 0.04 λ², because exp(λ)/λ² increases for λ >= 2. The negative terms are bounded by a0h²/4 <= (1.0125/4)λ²/5625, ehE tan(s)/s <= λ (1.01)/7500 <= λ²(1.01)/56250, and h³tan²(s)/4, which is below 10^-6 λ². For the last one, h³ <= λ³/421875 and λ tan² s <= 10^-4 on this range. The sum is less than 0.0001 λ². So b >= a0/4. QED

The program evaluates these constants with intervals. As a second check it bounds the right side of (*) on Case 1 by 3000 interval boxes in s and finds 4b/a0 >= 0.78.

**Lemma 7.** $`g_d`$ obeys the DEC, and the strong energy condition, at every point outside the horizon.

*Proof.* Where h = 0 the metric is $`g_0`$ and Lemma 3 applies. (Strong condition: density and pressures are nonnegative.) On the disc write G = |DU||Dh|. By Lemmas 4(b) and 5(a), G <= eE tan(s)/s <= e exp(9/16) tan 1 < 0.0274. Lemma 1 gives c >= c0 - G/2 + h²|DU|²/4 and |S| <= 3w/5 + G/2 + h²|DU|²/4. The h² terms cancel in the difference. Lemma 6 gives sqrt(ab) >= τ a0/2 with τ = sqrt(0.924 · 0.62) > 0.756. Therefore

c + sqrt(ab) - |S| >= (3/10)[(1-w) + τ(1+w) - 2w] - G = (3/10)[(1+τ) - (3-τ)w] - G.

This decreases in w. At w = 11/16 it is (3/10)(27τ/16 - 17/16) - G > 0.0643 - 0.0274 > 0.036. Also c >= (3/10)(5/16) - 0.0137 > 0.08, and a, b > 0. Lemma 2 gives the DEC. The trace of S is 3w/5 >= 0, so the strong condition holds too. QED

**Proof of the Theorem, parts 1, 3, 4.**

*Part 1.* The beam term is smooth with support in a torus inside 11/20 < r < 2, away from the axis and the horizon. It is even in y. The metric $`g_0`$ is spherically symmetric and smooth, and the axis and the horizon are not touched by the beam. The t,phi block has determinant -A²R² < 0 away from the axis, so g is Lorentzian. From g^{tt} = -(1+h)/A² < 0, t is a time function and there are no closed causal curves. The t,phi block has the form -α²dt² + C(dφ-ωdt)² with C = R²(1+h) and α = AR/sqrt(C) > 0. So d_t + ωd_φ + εd_r is future timelike for small ε of either sign. Every point with r > 2 m1 can therefore send signals to and receive signals from large r. The exterior is r > 2 m1, and its horizon is the single sphere r = 2 m1. For r >= 21/10 the metric is Schwarzschild in the usual static time, so t is proper time at infinity in a nonrotating frame.

*Part 3.* On the equator the null directions of the t,phi block solve g_tt + 2g_{tφ}Ω + g_{φφ}Ω² = 0. One root is W, since k is null. The product of the roots is g_tt/g_φφ = W²(h-1)/(1+h), so the other root is W(h-1)/(h+1) < W. So Ω_+ = W = A/r exactly, for every h. Lemma 3(c) gives the unique global maximum at r = 1. For momentum p_t = -Ω_+(1) p_φ, p_r = p_θ = 0, the Hamiltonian g^{ab}p_ap_b/2 = -(p_φ²/(2α²))(Ω_+(1)-Ω_+(r))(Ω_+(1)-Ω_-(r)) vanishes at r = 1 together with its r-derivative, because Ω_+' (1) = 0. Its θ-derivative vanishes on the equator by reflection symmetry. So the circle is a null geodesic.

*Part 4.* At r = 1, C = 1+h_0 and Ω_+ = A(1). So T/L = 1/(Ω_+ sqrt C) = 1/(A(1) sqrt(1+h_0)). This is the reciprocal of α + ω sqrt C there. On (0,7/10], E >= 1, because s/(1-s²) <= 70/51 < 3/2. So F(d) >= ln(7/(10d)) (for d >= 7/10 the right side is not positive). The upper bound is 5(c). For d = exp(-1000), T/L <= sqrt(10.602/(1+(1000+ln 0.7)/100)) <= 0.982. For d = exp(-4200) the same formula gives 0.497. In general T/L <= 33/sqrt(ln(1/d)), which tends to 0. T/L increases with d, because h_0 decreases. At ln(1/d) = 961 the lower bound for h_0 gives 1+h_0 > 10.606 > 1/A(1)², so T < L there and for all smaller d. At ln(1/d) = 876 the upper bound gives 1+h_0 <= 9.785 < 1/A(1)², so T > L there and for all larger d. For the explicit mass function, F(d) = ln(1/d) + 0.61265 up to terms that vanish with d, and T < L is the condition h_0 > 1/A(1)² - 1 = 9.19114 (floating point values), that is ln(1/d) > 918.50. QED

## 8. A horizon that rotates

Let χ(r) = S(40(r-1/2)) S(40(11/20-r)), J = 1/2000, and

```math
w(r) = J\int_r^\infty \frac{A\chi}{\sqrt B r'^4}dr' .
```

Replace dφ by dφ - w dt in $`g_0`$ and leave the beam term as it is. The supports of dw and of h are disjoint, and w = 0 on the beam and for r >= 11/20. For r <= 1/2, w is a constant w0 > 0. The added terms w r² sin²θ dφ dt and w² r² sin²θ dt² are smooth at the axis. For r <= 1/2 the angle φ - w0 t is the one of the static background, so the horizon is regular and has angular velocity w0 > 0.

*Einstein tensor on 1/2 <= r <= 11/20.* In the frame e0 = (d_t + w d_φ)/A, e1 = sqrt(B) d_r, e2 = d_θ/r, e3 = d_φ/(r sin θ), with P = r sin θ sqrt(B) w'/A, the only nonzero components are T00 = K - P²/4, T11 = P²/4, T22 = p - P²/4, T33 = p - 3P²/4 and T03 = j, j = sqrt(B) sin θ (r⁴ sqrt(B) w'/A)'/(2r³) (Claim 1). By the choice of w, P = -J sin θ χ/r³ and j = -J sqrt(B) sin θ χ'/(2r³).

*Bound on S'.* On (0,1), S' = S(1-S)(1/u²+1/(1-u)²). By symmetry let u <= 1/2. Then 1/(1-u)² <= 4 and S(1-S) <= 1/4 bound the second part by 1. Also S <= exp(-1/u+1/(1-u)) <= exp(2-1/u), and exp(-1/u)/u² <= 4 exp(-2), which bounds the first part by 4. So S' <= 5. The two factors of χ are not both different from 1 at the same r, so |χ'| <= 200.

*DEC.* Here r >= 1/2 and B <= 1/3, so |P| <= 8J = 0.004 and |j| <= J · 200 · 4/sqrt 3 < 0.231. Also K = 3/(5r²) >= 1.98 and p <= 11K/16. Let k = (e0+e3)/sqrt 2 and n = (e0-e3)/sqrt 2. Then ab = (T00+T33)²/4 - j², a and b are (T00+T33)/2 ± j, and c = (T00-T33)/2 > 0. So a, b > 0 and c + sqrt(ab) >= T00 - |j|. The needed inequality T00 - |j| >= |T11|, |T22| follows from K - p - |j| - P² > 0.38. Lemma 2 gives the DEC. The block S = diag(T11,T22) has trace p >= 0, so Lemma 2 also gives the strong energy condition in this window. Outside the window the metric is, in the angle φ - w0 t or φ, the one of Lemma 7.

*Maximum.* For r <= 11/20 the equator has Ω_+ = w + A/r. By Lemma 3(c) and the closed form, A/r <= (23/50)^{5/4}(11/20)^{-3/2} A(1) < 0.929 A(1). Also w <= J(1/20)(16/sqrt(4/15)) A(11/20) < 0.0008 A(1). So Ω_+ < 0.93 A(1) there. Elsewhere nothing has changed. The maximum, T and L are those of the Theorem. QED

## 9. Remarks

- **Why the beam works.** The beam moves along k. Since k stays null, the coordinate period 2 pi/W is the same as in the background. Only the length of the ring grows. The background has T/L = 1/A(1) > 3. The term h must exceed 1/A(1)² - 1 at the ring. In two transverse dimensions a source of fixed strength e gives a logarithmic profile, so h_0 grows like e ln(1/d) while every other term of the tensor stays bounded or is dominated by -Lap h.
- **The margins are the true ones.** By the converse in Lemma 2, c + sqrt(ab) - |S| measures the DEC exactly. The proof gives 0.036 for it. At the sample points of the program it is never below 0.20, so the constants of the proof are not tight.
- **Role of the slope 3/2 in E.** It must exceed |DV| = 2/sqrt 3 at the ring. The program shows as a negative control that slope 0 violates the DEC.
- **Ergoregion.** g_tt = A²(h-1) on the equator. The members that violate the bound have h_0 > 8.7, so they have a toroidal ergoregion around the ring, separate from the horizon. The question does not exclude this. We do not claim stability.
- **Relation to Olum (gr-qc/9805003).** Olum proves that superluminal travel needs a violation of the weak energy condition. In that definition a signal reaches a destination surface earlier than along all neighbouring paths. Nothing of this kind is claimed here. The ring period is that of the background. The proper length of the ring is larger.
- **Static spherical metrics.** Newton (Zenodo 25165003) shows that static spherical exteriors with nonnegative mass at the ring and ρ + p_r >= 0 outside it obey T >= L. Our background is of that type. The beam, which is neither static nor spherical, is essential.
- **What is not settled.** Whether the bound holds under the DEC together with further assumptions (no ergoregion outside the horizon neighbourhood, a specific field-theory matter model, stability) is open. The violating members given here have extremely small cores (ln(1/d) above about 918.5, with d in units of the ring radius). We did not try to find the largest possible core.
