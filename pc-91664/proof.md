# Two-sided bounds for the connective constant of weighted square-lattice self-avoiding walks

## 0. Setting and results

A self-avoiding walk (SAW) on Z^2 has weight r^v, where v is its number of vertical steps and r > 0. The total weight of the n-step SAWs from the origin is c_n = c_n(1,r), and mu = mu(1,r) = lim c_n^(1/n) = inf c_n^(1/n). For a formal length variable z, write q = r z. A horizontal step has weight z and a vertical step has weight q.

P(r) = (1 + r + sqrt(1 + 6r + r^2))/2 is the bound from span-1 partially directed walks.

G = G(4,10)(r) is the 100 x 100 matrix indexed by the 4-step SAWs (up to translation). Its entry G_ij is the sum of r^(vertical steps among the last 6 steps) over the 10-step SAWs whose first 4 steps are i and whose last 4 steps are j. U_410(r) = rho(G)^(1/6), with rho the spectral radius. This is the (4,10) bound of He's method. (He groups walks by symmetry. The positive eigenvector of G is constant on the classes of a weight-preserving symmetry, so the grouped matrix has the same Perron root.)

**Bridges.** A bridge of span s >= 1 is a SAW with y(w_0) < y(w_i) <= y(w_n) for 1 <= i <= n and y(w_n) - y(w_0) = s. It is irreducible if there is no level h with y(w_0) < h < y(w_n) such that the walk is at height at most h up to some time and at height above h after that time. B_s(z) and A_s(z) are the generating functions (weights z and q) of all bridges and of the irreducible bridges of span s. Set S_s(z) = A_1(z) + ... + A_s(z).

**Memory-k walks.** A memory-k walk is a nearest-neighbour walk with w_i != w_j whenever 0 < |i - j| <= k. Its weight is again r^v. Let c_n^(k) be the total weight of the n-step ones from the origin, and U_k(r) = lim (c_n^(k))^(1/n). The limit exists because c^(k)_(m+n) <= c^(k)_m c^(k)_n.

**Theorem 1 (lower bounds, every r > 0).** For s >= 1 let z_s be the unique positive solution of S_s(z) = 1, and L_s(r) = 1/z_s. Then

P(r) = L_1(r) < L_2(r) < L_3(r) < ... , every L_s(r) <= mu(1,r), and L_s(r) -> mu(1,r).

L_2(r) is explicit. It is the unique root m > P(r) of

m (m-1) (m+1)^2 (m^2-m-r) (m^2-m+r) (m^2-(1+r)m-r) = 2 r^4 (m^2+m+1)^2.

**Theorem 2 (upper bounds, every r > 0).** mu(1,r) <= U_(k+1)(r) <= U_k(r) <= c_k(1,r)^(1/k), so U_k(r) -> mu(1,r). For every k >= 10, U_k(r) < U_410(r). U_k(r) is the spectral radius of an explicit finite matrix with entries that are polynomials in r (Section 3).

**Theorem 3 (rational brackets).**

| r | lower bound | upper bound |
|---|---|---|
| 1/10 | 1235314/10^6 | 1258417/10^6 |
| 1/4 | 1521979/10^6 | 1553221/10^6 |
| 1/2 | 1926339/10^6 | 1968626/10^6 |
| 3/4 | 2286368/10^6 | 2338521/10^6 |

Theorems 1 and 2 together give, for all 0 < r < 1, P(r) < L_2(r) <= mu(1,r) <= U_10(r) < U_410(r).

## 1. Proof of Theorem 1

**Lemma 1 (renewal).** With B_0 = 1, B_s = sum_{i=1..s} A_i B_(s-i) for s >= 1, as power series with nonnegative coefficients.

*Proof.* Let w be a bridge with y(w_0) = 0 and span s. Call h in {1,...,s-1} a cut level if there is a time i with y(w_j) <= h for j <= i and y(w_j) > h for j > i. Then the step after time i goes from height h to height h+1, so y(w_i) = h. The walk up to time i is a bridge of span h, since its heights are positive after time 0 and at most h = y(w_i). The walk from time i on is a bridge of span s-h. Let h be the smallest cut level, or s if there is none. A cut level of the first piece would be a cut level of w, so the first piece is irreducible. Conversely, take an irreducible bridge of span i and a bridge of span s-i and join them. The first piece lies at heights at most i and the second one, after its first site, at heights above i. The result is self-avoiding, it is a bridge, i is a cut level, and there is no smaller one. Weights multiply. QED

**Lemma 2 (criterion of Kesten type).** If z > 0 and S_s(z) >= 1 for some s, then mu >= 1/z.

*Proof.* Suppose mu < 1/z. Then sum_n c_n z^n converges. Bridges are SAWs, so the sum of all bridge weights is finite. By Lemma 1, applied repeatedly, sequences of irreducible bridges of span at most s correspond one to one to distinct bridges. Hence sum_{j>=0} S_s(z)^j is finite, so S_s(z) < 1. This is a contradiction. QED

**Lemma 3 (rationality).** B_s and A_s are rational functions of z with nonnegative Taylor coefficients at 0. S_s is continuous and strictly increasing on [0,R_s), where R_s is its radius of convergence, R_s <= 1, and S_s(z) -> infinity as z -> R_s.

*Proof.* Section 2 writes B_s as q times a matrix element of sum_n T^n, with T a finite matrix whose entries are polynomials in z without negative coefficients. So B_s is rational. By Lemma 1, A_s is a polynomial in B_1,...,B_s, so it is rational too. Its coefficients count walks with positive weights. A nonconstant rational power series with nonnegative coefficients and finite radius of convergence R has a singularity at R (Pringsheim), which is a pole, so the series tends to infinity there. S_s contains A_1 = q(1+z)/(1-z) (Lemma 4), so R_s <= 1. QED

So z_s exists and is unique. By Lemma 2, L_s <= mu.

*Strict growth.* For s >= 2 there is an irreducible bridge of span s: s steps up, one step right, s-1 steps down, one step right, s-1 steps up. It uses each vertical gap between consecutive levels in {1,...,s} three times, so no h in {1,...,s-1} is a cut level. So A_s(z) > 0 for z > 0. If z_s >= R_(s+1), then z_(s+1) < R_(s+1) <= z_s. Otherwise S_(s+1)(z_s) = 1 + A_(s+1)(z_s) > 1, hence z_(s+1) < z_s. In both cases L_(s+1) > L_s.

**Lemma 4 (spans 1 and 2).** With a = z/(1-z) and F = z(1+z+z^2)/((1-z)^2(1+z)),

A_1 = q (1+z)/(1-z), and A_2 = 2 q^4 F^2 / (1 - q^2 a^2).

*Proof.* A bridge of span 1 is one vertical step followed by a straight horizontal run of length j >= 0. Runs with j >= 1 have two directions. So A_1 = q(1 + 2a) = q(1+z)/(1-z). There are no cut levels.

A bridge of span 2 is one vertical step to level 1 followed by a SAW from level 1 to level 2 inside the two levels. Let k be the number of vertical steps of that SAW between levels 1 and 2. It is odd. If k = 1, then 1 is a cut level. If k >= 3, the gap is used more than once and the bridge is irreducible. So we need the SAWs with odd k >= 3. Let x_1,...,x_k be the abscissas of these vertical steps in order. They are distinct, because both sites of a vertical step are used up. By reflection we may assume x_1 < x_2 and multiply by 2.

*Claim: x_1 < x_2 < ... < x_k.* Suppose x_1 < ... < x_j with 2 <= j < k. After step j the walk is at abscissa x_j on some level. On that level it has already used the site x_(j-1), and on the other level it has used the whole segment from x_(j-1) to x_j. If it turned left, it would stay strictly between x_(j-1) and x_j, and each vertical step there would hit the used segment on the other level. So the next vertical step has x_(j+1) > x_j.

*Free choices.* Between vertical steps j and j+1 with 2 <= j <= k-2 there is a horizontal run of length d >= 1, weight a in total. These are k-3 runs. For the first gap, let d = x_2 - x_1 >= 1, weight z^d. The starting site on level 1 is either at distance l >= 0 to the left of x_1 (total weight 1/(1-z)), or at distance l to the right of x_1. In the second case the walk first runs left. The site (x_2, level 1) is used by the second vertical step and the walk leaves it to the right, so exactly 1 <= l <= d-1 is allowed. The factor for the first gap is

sum_{d>=1} z^d (1/(1-z) + (z - z^d)/(1-z)) = (1/(1-z)) ( (1+z) z/(1-z) - z^2/(1-z^2) ) = z(1+z+z^2)/((1-z)^2(1+z)) = F.

Reversal of the walk and exchange of the levels turns the last gap into the first gap, so its factor is F too. For k >= 3 the first and last gaps are different, and the two choices do not interact: the sites chosen at the start have abscissa below x_2 and those at the end have abscissa above x_(k-1) >= x_2. All combinations give SAWs. Hence

A_2 = q * 2 * sum_{k=3,5,...} q^k F^2 a^(k-3) = 2 q^4 F^2/(1 - q^2 a^2). QED

*Consequences.* Put m = 1/z. Then A_1 = r(m+1)/(m(m-1)), so A_1 = 1 is m^2 - (1+r)m - r = 0. The positive root is P(r), and L_1 = P. Also

A_2 = 2 r^4 (m^2+m+1)^2 / ( m^2 (m-1)^2 (m+1)^2 (m^2-m-r)(m^2-m+r) ), and 1 - A_1 = (m^2-(1+r)m-r)/(m(m-1)).

Multiplying 1 - A_1 = A_2 by the denominator of A_2 gives the equation in Theorem 1. For m >= P(r) we have m^2 - m >= r(m+1) > r, so the denominator is positive and q a = r/(m^2-m) < 1, that is, z = 1/m is inside the region of convergence. There A_1 + A_2 is strictly decreasing in m. It exceeds 1 at m = P(r) and tends to 0 as m -> infinity, so the root m > P(r) is unique and equals L_2(r).

**Lemma 5 (bridges have the full growth rate).** Let b_n be the total weight of the n-step bridges from the origin, b_0 = 1. Then b_n^(1/n) -> mu.

This is a case of Theorem 2.5 of Grimmett and Li (arXiv:1804.05380). The argument of Hammersley and Welsh, with weights, is as follows.

*Proof.* Let h_n be the total weight of the n-step SAWs from the origin with y(w_i) > y(w_0) for i >= 1, h_0 = 1. Let D_n be the number of finite strictly decreasing sequences of positive integers with sum at most n (the empty one included). Such a sequence has at most sqrt(2n) terms, each in {1,...,n}, so D_n <= (n+1)^(sqrt(2n)+1).

*Step 1: h_n <= D_n b_n.* Let w be such a walk, n >= 1. Let A_1 be the maximal height above y(w_0) and n_1 the last time it is attained. If n_1 = n the walk is a bridge. Otherwise reflect the part after n_1 in the horizontal line through w_(n_1). That part was strictly below the line, so the new walk is self-avoiding, and it is still above y(w_0). Its maximal height is A_1 + A_2, where A_2 is the largest depth below the line reached after n_1, and 1 <= A_2 < A_1 because the old walk stayed above y(w_0). Let n_2 be the last time the new maximum is attained and repeat. The sites after n_2 lie strictly above the old line, so the next depth A_3 satisfies A_3 < A_2. The procedure stops with a bridge of span A_1 + ... + A_j <= n, with A_1 > ... > A_j >= 1. Given the sequence, the walk can be recovered: the last reflection happened at the last visit of the final bridge to height A_1 + ... + A_(j-1), and so on backwards. Reflections in horizontal lines keep the number of vertical steps, so weights are kept. This proves Step 1.

*Step 2.* Let w be an n-step SAW and m the last time at which its height is minimal. The part from time m on is counted in h_(n-m). The part before, reversed, with the site w_m - (0,1) put in front, is counted in h_(m+1), with one extra vertical step. So

c_n <= (1/r) sum_{m=0..n} h_(n-m) h_(m+1) <= (1/r)(n+1) D_(n+1)^2 b_(n+1),

where b_i b_j <= b_(i+j) (join two bridges) was used. Since b_n <= c_n and D_n^(1/n) -> 1, the claim follows. QED

*Convergence L_s -> mu.* Let z > 1/mu. By Lemma 5, sum_n b_n z^n = infinity. By Lemma 1, this sum is sum_j A(z)^j with A(z) = sup_s S_s(z). So A(z) >= 1. For z' > z, A(z') > 1 (it is infinite, or strictly larger than A(z)), so S_s(z') > 1 for some s, and L_s >= 1/z'. Since z' > 1/mu was arbitrary and L_s <= mu, L_s -> mu. This completes the proof of Theorem 1.

## 2. The lower bounds in Theorem 3

**The strip matrix.** A bridge of span s is one vertical step followed by a SAW inside the strip with levels 1,...,s from level 1 to level s, up to horizontal translation. So B_s = q C_s, where C_s is the weighted sum of these SAWs. We scan the sites (x,i) of the strip in the order x = 0,1,2,..., and i = 1,...,s for each x. The translation is fixed by requiring that the first column x = 0 contains a site of the walk. After each site, record for the s+1 edges that join scanned to unscanned sites whether they are unused (0), are the first or second end of the same scanned path piece (1 and 2, as brackets), or belong to the piece with the starting site (3) or the final site (4) of the walk. Pieces in the plane do not cross, so the brackets determine the pairing.

At a site with incoming edges a (from level i-1) and b (from column x-1) the possibilities are as follows.
- a = b = 0: the site is unused, or it is a new piece with two outgoing edges, or it is the starting site (only i = 1, if no 3 is present), or the final site (only i = s, if no 4 is present), with one outgoing edge. For s = 1 it can be both, and then the walk is complete.
- Exactly one is used: the walk goes on through one of the two outgoing edges, or the site is the starting or the final site (same restrictions) and the other end of the piece gets label 3 or 4. If the piece already has the other end of the walk, the walk is complete.
- Both are used: the two pieces are joined and the labels at the far ends are updated. Joining the two ends of one piece (a = 1, b = 2) is forbidden. If both labels are 3 or 4, the walk is complete.

A complete walk is accepted only if no other edge is in use. An outgoing edge above level s is not allowed. A column that ends with no used edge and no complete walk is dropped, so column 0 must contain a site. Each outgoing edge along the strip has weight z and each outgoing edge across has weight q. Every SAW from level 1 to level s determines its sequence of transitions, and every accepted sequence gives one such SAW: all sites have degree 2 except the starting and the final site, no closed piece occurs, and there is one piece. So C_s = e (sum_n T^n) f, where T is the finite transition matrix over all positions i, e is the unit vector at the empty word before site (0,1), and f is the 0-1 vector of accepted completions. The checker compares this matrix with a direct list of all bridges with at most 13 steps for spans 1 to 6, coefficient by coefficient. For every span from 1 to 12 it also compares with an independent enumeration of all bridges with at most 23 steps (`src/bridge_enum.cpp`, `runs/bridges23.txt`), by their number and by one weighted sum modulo 2^61 - 1. These tests guard against programming errors. The proof does not rest on them.

**Lemma 6 (certificates).** Let T_lo <= T <= T_hi entrywise, all nonnegative. Let X be a vector with positive entries and eta > 0 with X >= e + X T_hi + eta (entrywise). Let Y >= 0 with Y <= e + Y T_lo. Then Y f <= C_s <= X f, and C_s is finite.

*Proof.* X >= e + X T. By iteration X >= e(1 + T + ... + T^(n-1)) + X T^n for every n. So the sum converges and is at most X. Next, X T <= X - eta <= (1-c) X with c = eta/max(X), and 0 < c <= 1. Hence X T^n <= (1-c)^n X -> 0. Since X is positive, Y <= K X for some K, so Y T^n -> 0. Iterating Y <= e + Y T gives Y <= e(1 + ... + T^(n-1)) + Y T^n, and n -> infinity gives Y <= e sum T^n. QED

**From C_s to A_1 + ... + A_12.** Let z = 1/L with L from the table. The checker gets rational bounds B_s^lo <= B_s <= B_s^hi for s <= 12 and uses Lemma 1 in the form A_s = B_s - sum_{i<s} A_i B_(s-i):

A_s^lo = max(0, B_s^lo - sum A_i^hi B_(s-i)^hi), A_s^hi = B_s^hi - sum A_i^lo B_(s-i)^lo.

These are bounds because all quantities are nonnegative and finite. If the sum of the A_s^lo, s <= 12, is at least 1, then mu >= L by Lemma 2. The results are as follows.

| r | L | bounds for A_1 + ... + A_12 at z = 1/L |
|---|---|---|
| 1/10 | 1.235314 | 1.000006 to 1.000025 |
| 1/4 | 1.521979 | 1.000001 to 1.000014 |
| 1/2 | 1.926339 | 1.000003 to 1.000014 |
| 3/4 | 2.286368 | 1.0000001 to 1.00001 |

**Arithmetic.** X and Y are proposed in floating point and rounded to integers in units of 2^-54. The weights z, q, zq are replaced by integers in units of 2^-31, rounded down for T_lo and up for T_hi. Each product of an entry and a weight is computed exactly in two 31-bit halves and rounded down for Y and up for X. The two inequalities of Lemma 6 are then tested as integer inequalities, with eta equal to one unit. The allowances in the floating-point step (a factor 1 +- 1e-11 and 32 units per entry) only help the proposal to pass. No bound relies on them. After this, all numbers are exact fractions.

## 3. Proof of Theorem 2 and the upper bounds in Theorem 3

**Elementary part.** SAWs are memory-(k+1) walks and memory-(k+1) walks are memory-k walks. So c_n <= c_n^(k+1) <= c_n^(k), and mu <= U_(k+1) <= U_k. A memory-k walk of jk steps splits into j pieces of k steps, and each piece is self-avoiding. So c_(jk)^(k) <= c_k^j and U_k <= c_k^(1/k). Since c_k^(1/k) -> mu, U_k -> mu.

**Lemma 7.** For every r > 0 and k >= 10, U_k(r) < U_410(r).

*Proof.* As U_k <= U_10 it suffices to treat k = 10. Let H be the 100 x 100 matrix whose entry H_ij is the sum of r^(vertical steps among the last 12 steps) over the 16-step memory-10 walks with first 4 steps i and last 4 steps j. A memory-10 walk of 4 + 12n steps is covered by n blocks of 16 steps, and consecutive blocks share 4 steps. So c^(10)_(4+12n) <= K 1^T H^n 1, with K the largest weight of a 4-step SAW, and U_10 <= rho(H)^(1/12).

*H <= G^2 entrywise.* In a 16-step memory-10 walk the first 10 steps and the last 10 steps are self-avoiding. They share steps 7 to 10, which form a 4-step SAW l. The pair determines the walk. The pair is counted in G_il G_lj, with weight r to the number of vertical steps among steps 5 to 10 and 11 to 16, which are the last 12 steps. So H_ij <= sum_l G_il G_lj.

*H != G^2.* Take the walk E E E E E E N N W W W S S E E N (E, N, W, S are the unit steps). Its first 10 and its last 10 steps are self-avoiding, so it contributes a positive weight to an entry of G^2. Its steps 4 to 13 form a closed loop of 10 steps, so it is not a memory-10 walk. Hence that entry of H is strictly smaller, for every r > 0.

*G^2 is positive.* The entry G_ij is a polynomial in r with nonnegative coefficients. Whether it vanishes does not depend on r > 0. The checker lists the 44100 SAWs with 10 steps and finds that the square of the zero pattern of G has no zero.

*Conclusion.* Let M = G^2 > 0, H <= M, H != M. Suppose rho(H) = rho(M) = rho. Then rho > 0. Let u >= 0, u != 0, be a left eigenvector of H for rho, and let y > 0 be the right Perron eigenvector of M. Then u M >= u H = rho u, and (u M - rho u) y = rho u y - rho u y = 0. As y > 0, u M = rho u, and u M > 0 since M > 0, so u > 0. Now u (M - H) = 0 with u > 0 and M - H >= 0 forces M = H, a contradiction. By monotonicity rho(H) <= rho(M), so rho(H) < rho(G)^2, and U_10 <= rho(H)^(1/12) < rho(G)^(1/6) = U_410. QED

**The automaton.** For a memory-k walk ending at w_n, keep the pairs (w_j - w_n, k - (n-j)) for the earlier times j with 1 <= n-j <= k-1 for which the L1 norm of w_j - w_n is at most k - (n-j). The second entry is the number of later steps during which a return to w_j is still forbidden. A step onto a kept site is forbidden, since it closes a loop of length n-j+1 <= k. All other steps are allowed. A dropped pair never matters again: the distance falls by at most 1 per step and the second entry falls by 1 per step. So the number of allowed continuations, with weights, depends only on the set of kept pairs. The next set is computed from the current set and the step. Reflections in the two axes keep all weights, so sets that differ by a reflection are identified. This gives finitely many states and a matrix T_k with entries that are sums of 1 and r, with c_n^(k) = (T_k^n 1)(empty set). Every state is reached from the empty set, so U_k = rho(T_k).

As a test of the program, the checker compares the automaton with direct lists of memory-k walks for k = 4, 6, 8, 12 up to 10, 10, 12, 14 steps. For k = 20 a loop has an even number of steps, so a memory-20 walk of at most 21 steps is self-avoiding. The checker confirms that the automaton for k = 20 gives the number of SAWs, and a sum weighted by 5^v modulo 2^31 - 1, for every length up to 21 (`src/enum.cpp`, `runs/enum21.txt`). The automaton for k = 18 accepts more walks at 20 steps, as it must.

**Certificate.** If V is a vector with positive entries and T_k V <= U V, then c_n^(k) = (T_k^n 1)(empty) <= (T_k^n V)(empty)/min V <= U^n V(empty)/min V, so mu <= U_k <= U. The checker builds the automaton for k = 20 (3947021 states), proposes V in floating point, rounds it to positive integers, and tests q' (T_20 V) 10^6 <= (10^6 U) q' V in 64-bit integers without overflow, where r = p'/q'. Where the rounded vector fails, the entry is replaced by the rounded-up value of (T V)/U, and the whole test is run again. Only the final full test counts.

## 4. Comparisons and widths

At each of the four ratios the checker tests with exact fractions:
- L > P(r), in the form L^2 - (1+r)L - r > 0 with L > 0.
- L > sqrt(r) * 2^64/7005116370000000000, by squaring.
- U < the lower end of the bracket for U_410(r) in the problem statement. The checker confirms these brackets on the rebuilt G by the inequalities lo^6 X < G X < hi^6 X with a positive integer vector X.

The number 2^64/7005116370000000000 is an unrefereed unweighted bound of Kamieth. It is used only as a number to compare with. No proof here uses it. The comparison mu(1,r) >= sqrt(r) mu(1,1) itself follows from the convexity of log mu in the logarithms of the weights (Borgs, Chayes, King and Madras, Proposition 2.2(ii)) and the exchange of the axes. No proof here uses that either.

## 5. What stays open

We know of no exact value of mu(1,r) for any r > 0. The brackets of Theorem 3 have relative width below 2.3 percent. For r close to 1, L_12(r) is below sqrt(r) mu(1,1). A lower bound above that comparison for every r in (0,1) would need nearly the best unweighted bound.

The question asks for width at most 1/40 at r = 1/10 and at most 1/30 at r = 1/4, 1/2 and 3/4, and in full for width at most 1/30 at every r in (0,1). The widths in Theorem 3 are 0.023103, 0.031242, 0.042287 and 0.052153. So the targets at r = 1/10 and r = 1/4 are met. Those at r = 1/2 and r = 3/4 and the statement for all r stay open.
