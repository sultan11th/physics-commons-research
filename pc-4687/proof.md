# The change of the pinwheel strip counts between two rounds: sharp constants 2, 3, 4, 4, 4, ...

## 0. The question and the result

**Setting.** `P` is a convex `n`-gon, `n >= 3`, with no parallel sides (a *nice* polygon). `S_0, ..., S_{n-1}` are its open strips in cyclic
order of the unoriented edge directions. For consecutive strips, `v` is the vector (unique up to sign) such that (a) the translates of
either strip by `Zv` tile the plane, and (b) a far line parallel to `v` meets the two strips with no other strip in between. A step moves a point of the first
strip into the open next strip by the unique translation `mv`, `m` an integer. The list is traversed twice, and `N`, `N'` are the two values of `|m|` for the
same transition. The question is whether `|N-N'| <= 1` always. R. Schwartz asks it in his Luminy lecture notes, Section 3.5: "Experimentally, all the
entries in S(p) lie in {-1,0,1}, but I don't know if this always happens."

**Answer: no.** More precisely, let `c_n` be the largest value of `|N-N'|` over all nice `n`-gons, all transitions, all choices of the first strip
and all starts with defined iterates.

- **Theorem A (upper bounds).** `c_3 <= 2`, `c_4 <= 3`, and `c_n <= 4` for every `n >= 5`.
- **Theorem B (sharpness).** `c_3 = 2`, `c_4 = 3`, and `c_n = 4` for every `n >= 5`.
- **Theorem C (every polygon fails).** For every nice polygon and every choice of the first strip, the set of starts with `|N-N'| >= 2` for some
  transition has positive lower density in the first strip. In particular it contains points arbitrarily far from `P`.
- **Theorem D (far starts).** If `P` has rational vertices and some start has `|N-N'| = d >= 2` at a transition, where `d` is the maximal value for `P` at this transition, then
  starts with the value `d` at this transition exist arbitrarily far from `P`.

**A counterexample by hand.** `P` is the triangle `(0,0),(1,0),(0,1)`. The strips in cyclic order are `S_0: 0<y<2`, `S_1: 0<x<2`, `S_2: -1<x+y<1`. The vectors are
`v_0=(2,-2)`, `v_1=(2,0)`, `v_2=(0,2)` up to sign. Start at `(5/3,5/3)`, which lies in `S_0`.

| step | target strip | m times v | new point | count |
|---|---|---|---|---|
| 1 | `S_1` | none | `(5/3,5/3)` | 0 |
| 2 | `S_2` | `-2 (2,0)` | `(-7/3,5/3)` | 2 |
| 3 | `S_0` | none | `(-7/3,5/3)` | 0 |
| 4 | `S_1` | `2 (2,-2)` | `(5/3,-7/3)` | 2 |
| 5 | `S_2` | none | `(5/3,-7/3)` | 0 |
| 6 | `S_0` | `2 (0,2)` | `(5/3,5/3)` | 2 |

The counts are `(0,2,0)` and then `(2,0,2)`. Every transition changes by 2. All points are interior, so an open set of starts has the same counts.

**Which rounds are compared.** The question as stated compares the two visits of a transition when the list is traversed twice, so it compares consecutive rounds. This is the reading used in Sections 1 to 6.
The printed indices in Section 3.5 of the notes can also be read as a comparison two rounds apart. Section 7 shows by an exact example that the bound 1 fails for that reading too.

## 1. Notation

`cr(a,b) = a_1 b_2 - a_2 b_1`. The polygon is oriented counterclockwise. `theta_0 < ... < theta_{n-1} < theta_0 + pi` are the unoriented edge directions, and `d_i` is
the unit vector at angle `theta_i`. `E_i` is the counterclockwise edge vector of edge `i`, and `E_i = eps_i |E_i| d_i` with `eps_i = 1` or `-1`. `w_i` is the
vertex farthest from edge `i`. It is unique because no side is parallel to edge `i`. Put

`h_i = cr(E_i, w_i - tail_i) > 0` (twice the area of the triangle on edge `i` with apex `w_i`), and `H_i(x) = cr(E_i, x - tail_i) / (2 h_i)`.

So `H_i = 0` on the edge line, `H_i(w_i) = 1/2`, `S_i = {0 < H_i < 1}`, and `0 <= H_i <= 1/2` on `P`. We write `L_i` for the linear part of `H_i`.

**Extended list.** Put `theta_{i+n} = theta_i + pi`, so `d_{i+n} = -d_i`. The objects `E_i, w_i, h_i, H_i, S_i` have period `n`, and `eps_{i+n} = -eps_i`.

**Antipodal vertices.** For an angle `theta` that is not an edge direction mod `pi`, let `b(theta)` and `a(theta)` be the vertices where
`cr(d_theta, .)` is minimal and maximal on `P`. They are constant on each interval `(theta_i, theta_{i+1})`. Call them `b_i` and `a_i` there. When `theta` increases through
`theta_i` the following happens. If `eps_i = 1`, edge `i` is the minimal side, `b` moves from the tail to the head of `E_i`, and `a = w_i` on both sides. If
`eps_i = -1`, edge `i` is the maximal side, `a` moves from the tail to the head of `E_i`, and `b = w_i` on both sides. Hence

(1.1) `(b_i - a_i) - (b_{i-1} - a_{i-1}) = eps_i E_i`, and `a_{i+n} = b_i`, `b_{i+n} = a_i`.

Put `V_i = 2 (b_i - a_i)`. Then `V_{i+n} = -V_i`.

**Lemma 1.** `V_i` is, up to sign, the vector `v` of the question for the strips `S_i, S_{i+1}`. Moreover `L_i(V_i) = L_i(V_{i-1}) = -eps_i`.

*Proof.* If `eps_i = 1`, then `b_{i-1}` and `b_i` lie on edge `i` and `a_{i-1} = a_i = w_i`. So `L_i(V_i) = 2(0 - 1/2) = -1`, and the same holds for `V_{i-1}`. If `eps_i = -1`,
the roles of `a` and `b` are exchanged and the value is `+1`. In particular `|L_i(V_i)| = |L_{i+1}(V_i)| = 1`. The translates of `S_i` by `Zv` tile the plane exactly when
`|L_i(v)| = 1`. So (a) leaves exactly two vectors up to sign: `V_i`, and a vector `V'` with `L_i(V') = L_i(V_i)` and `L_{i+1}(V') = -L_{i+1}(V_i)`.

Consider the line `{x : cr(v,x) = c}`, with the coordinate `t = <x,v>/|v|^2` along it, for large `|c|`. A strip parallel to `v` does not meet it. Let `S_i` be not parallel to `v`, and let `alpha_i` in `(0,pi)` be the angle from `v` to the
unoriented direction of `S_i`, counted counterclockwise. The line meets `S_i` in an interval whose length does not depend on `c`. The centre line of `S_i` consists of the points `w_i + r u` with a unit vector `u` at the angle `alpha_i` from `v`. It meets the
line where `r |v| sin(alpha_i) = c - cr(v,w_i)`. There `t = r cos(alpha_i)/|v| + <w_i,v>/|v|^2 = c cot(alpha_i)/|v|^2 + O(1)`, with a bounded term that does not depend on `c`. The angles `alpha_i` are different and the cotangent is strictly decreasing on `(0,pi)`.
So for large `|c|` the intervals are disjoint, and they are ordered along the line by the angles `alpha_i` (in one or the other sense, according to the sign of `c`). If the direction of `v` is not in the closed wedge `[theta_i, theta_{i+1}]` mod `pi`, then `S_i` and `S_{i+1}` are neighbours in this order. If it is in the open
wedge, then `S_i` and `S_{i+1}` are the first and the last strip, and the other `n-2 >= 1` strips lie between them.

For `theta` in the closed wedge, `cr(d_theta, b_i - a_i)` is the minimum minus the maximum of `cr(d_theta, .)` on `P`, so it is negative. Hence no direction in the
closed wedge is parallel to `V_i`, and `V_i` satisfies (b). Since `L_i = eps_i |E_i| cr(d_i, .) / (2 h_i)`, the vector `V'` has
`cr(d_i, V')` and `cr(d_{i+1}, V')` of opposite signs. So some direction in the open wedge is parallel to `V'`, and `V'` fails (b). QED

**The orbit.** Let `p_0` be a start with defined iterates. Write `p_{i+1} = p_i + m_i V_i` for `0 <= i <= 2n-1`, with `p_i` in `S_i` and `m_i` an integer. For the transition
from `S_j` to `S_{j+1}` with `0 <= j <= n-1` we have `N = |m_j|` and `N' = |m_{j+n}|`. Put `D_j = m_j - m_{j+n}`. Then

(1.2) `|N - N'| <= |D_j|`, with equality when `m_j` and `m_{j+n}` do not have opposite signs.

Everything below uses only the points `p_j, ..., p_{j+n+1}`, and `j+n+1 <= 2n`. The extended list can be started at any index. So we take `j = 0` in the notation, and write `D = D_0`.

## 2. The difference identity

Put `x_i = H_i(p_i) - 1/2`, which lies in the open interval `(-1/2, 1/2)`. Let `Pi = S_0 cap S_1`, `A = area(Pi)/4`, and `k_i = h_i / A`. Note that `k_n = k_0`.

**Lemma 2.** `D = (eps_0 - eps_1)/2 + eps_0 x_0 + eps_0 (1 - k_0) x_n - eps_1 (1 - k_1) x_1 - eps_1 x_{n+1} + sum_{i=2}^{n-1} eps_i k_i x_i`.

*Proof.* Let `F_i(x) = cr(V_i, x)`. Then `F_i(p_{i+1}) = F_i(p_i)` and `F_{i+n} = -F_i`. By (1.1),

`F_i(x) - F_{i-1}(x) = 2 eps_i cr(E_i, x) = 4 eps_i h_i (H_i(x) - 1/2) + 2 eps_i cr(E_i, w_i)`.

If `eps_i = 1`, then `eps_i cr(E_i, w_i) = cr(b_i - b_{i-1}, a_i)`. If `eps_i = -1`, it is `-cr(a_i - a_{i-1}, b_i)`. In both cases it equals
`cr(b_i, a_i) - cr(b_{i-1}, a_{i-1})`, which telescopes. Therefore

`F_n(p_n) - F_0(p_0) = sum_{i=1}^n (F_i(p_i) - F_{i-1}(p_i)) = 4 sum_{i=1}^n eps_i h_i x_i + 2 (cr(b_n,a_n) - cr(b_0,a_0))`,

and the last term is `4 cr(a_0, b_0)`, because `a_n = b_0` and `b_n = a_0`. The left side is `-F_0(p_0 + p_n)`. Also `F_0(a_0 + b_0) = 2 cr(b_0 - a_0, a_0 + b_0) = -4 cr(a_0, b_0)`. With
`z = p_0 + p_n - a_0 - b_0` this gives

(2.1) `F_0(z) = -4 sum_{i=1}^n eps_i h_i x_i`.

For both `i = 0` and `i = 1`, one of `a_0, b_0` is `w_i` and the other lies on edge `i`, so `H_i(a_0) + H_i(b_0) = 1/2`. Hence `L_0(z) = x_0 + x_n + 1/2`. The vector
`z' = p_1 + p_{n+1} - a_0 - b_0` equals `z + (m_0 - m_n) V_0 = z + D V_0`, since `V_n = -V_0`. So `L_1(z) = L_1(z') + eps_1 D = x_1 + x_{n+1} + 1/2 + eps_1 D`.

By Lemma 1, `eps_0 L_0` and `eps_1 L_1` both equal `-1` at `V_0`. So `eps_1 L_1 - eps_0 L_0 = lambda F_0` for a constant `lambda`. Evaluate at `d_0`. There `L_0(d_0) = 0`, and
`eps_1 L_1(d_0) = |E_1| cr(d_1, d_0)/(2 h_1) = -|E_1| s/(2 h_1)` with `s = sin(theta_1 - theta_0) > 0`, and `F_0(d_0) = 2 cr(d_0, a_0 - b_0) = 2 h_0/|E_0|`. So
`lambda = -s |E_0||E_1| / (4 h_0 h_1)`. The strips have widths `2h_0/|E_0|` and `2h_1/|E_1|`, so `area(Pi) = 4 h_0 h_1/(|E_0||E_1| s)` and `lambda = -1/area(Pi) = -1/(4A)`. Apply the relation to `z`:

`eps_1 (x_1 + x_{n+1} + 1/2) + D - eps_0 (x_0 + x_n + 1/2) = (1/A) sum_{i=1}^n eps_i h_i x_i`.

Solve for `D` and use `eps_n = -eps_0`, `k_n = k_0`. This is the claim. QED

## 3. The area lemma and Theorem A

**Lemma 3.** (i) `sum_{i=0}^{n-1} h_i = area(P - P)`, where `P - P` is the difference body. (ii) `sum_{i=0}^{n-1} k_i <= 4`. (iii) `k_0 <= 1` and `k_1 <= 1`.

*Proof.* (i) `P` has no parallel sides, so `P - P` is a centrally symmetric `2n`-gon with edges `+-E_i`. The distance from the origin to an edge line parallel to `E_i` is the width of `P` orthogonal to
`E_i`, which is `h_i/|E_i|`. Summing the `2n` triangles with apex at the origin gives `2 sum (1/2) |E_i| h_i/|E_i|`.
(ii) `P` lies in the parallelogram `Q = {0 <= H_0 <= 1/2, 0 <= H_1 <= 1/2}`, which has area `A`. So `P - P` lies in `Q - Q`, which has area `4A`.
(iii) Edge 0 lies on the side of `Q` on the line `H_0 = 0`. Let this side have length `l`. The height of `Q` over it is `h_0/|E_0|`, so `A = l h_0/|E_0|` and
`k_0 = |E_0|/l <= 1`. The same argument works for `k_1`. QED

Let `R = (1/2)(2 + (1-k_0) + (1-k_1) + sum_{i=2}^{n-1} k_i)`. All `x_i` lie in the open interval `(-1/2,1/2)`, and the coefficient of `x_0` is not zero. So Lemma 2 gives

(3.1) `|D - (eps_0 - eps_1)/2| < R`, and `2R = 4 - 2k_0 - 2k_1 + sum_{i=0}^{n-1} k_i <= 8 - 2k_0 - 2k_1 < 8`.

Call the transition *opposite* if `eps_0 != eps_1` and *equal* otherwise.

**All n.** For an equal transition `|D| < 4`, so `|D| <= 3`. For an opposite transition `|D| < 5`, so `|D| <= 4`. By (1.2), `c_n <= 4`.

**Coordinates for an opposite transition.** The cases `eps_0 = 1` and `eps_0 = -1` are exchanged by a rotation of `P` by `pi`, which changes no count. So let `eps_0 = 1`, `eps_1 = -1`.
Then `b_0` is the head of `E_0` and `b_0 = w_1`. Also `a_1 = a_0 + E_1`, so `a_0` is the tail of `E_1`, and `a_0 = w_0`. Use the affine coordinates `X = 2H_1`, `Y = 2H_0`. The numbers `k_i` are ratios of areas, so
they do not change. Now `Q` is the unit square, `A = 1`, `b_0 = (1,0)`, `a_0 = (0,1)`, edge 0 goes from `(1-s,0)` to `(1,0)`, and edge 1 goes from `(0,1)` to `(0,1-t)`, with `k_0 = s` and `k_1 = t`. Along the boundary there are
`u >= 1` edges from `b_0` to `a_0` and `u' >= 0` edges from the head of `E_1` to the tail of `E_0`, and `u + u' = n - 2`.

**n = 3.** Two different edges of a triangle have different farthest vertices. If `eps_0 = eps_1 = 1`, then `w_0 = a_0 = w_1`, a contradiction. If both are `-1`, then `w_0 = b_0 = w_1`, a contradiction. So every transition is opposite,
`u = 1`, `u' = 0`, and edges 0 and 1 meet at `(0,0)`. Hence `s = t = 1`, `P` is half of the unit square, all `k_i = 1`, and `R = 3/2`. So `|D| < 5/2` and `c_3 <= 2`.

**n = 4.** Equal transitions give `|D| <= 3`. For an opposite transition there are two cases.
If `u = 2` and `u' = 0`, then edges 0 and 1 meet at `(0,0)`, so `s = t = 1` and `2R <= 8 - 4 = 4` by (3.1). Hence `|D| < 3`.
If `u = u' = 1`, then `P` has the vertices `(1-s,0), (1,0), (0,1), (0,1-t)` with `0 < s, t < 1`. For the edge from `(1,0)` to `(0,1)`, the values of `cr(E, . - tail)` at the two other vertices are `s` and `t`. So its `h`
is `max(s,t)`. For the edge from `(0,1-t)` to `(1-s,0)` the values at `(1,0)` and `(0,1)` are `s(1-t)` and `t(1-s)`, so its `h` is the larger one. By symmetry let `s >= t`. Then
`2R = 4 - s - t + s + s(1-t) = 4 - t + s(1-t) <= 5`. Hence `|D| < 7/2`, so `|D| <= 3`.
In all cases `|D| <= 3`, and `c_4 <= 3`. This completes the proof of Theorem A. QED

## 4. Theorem B

**Base cases.** The following exact data are in `certificates.json`, and `verify.py` checks them from the definitions in rational arithmetic. The first strip belongs to the horizontal edge in each case.

| n | polygon | start | counts, round 1 | counts, round 2 | change at the first transition |
|---|---|---|---|---|---|
| 3 | (0,0),(1,0),(0,1) | (5/3, 5/3) | 0,2,0 | 2,0,2 | 2 |
| 4 | (4,0),(10,0),(0,10),(0,9) | (39/2, 39/2) | 0,2,3,2 | 3,1,2,4 | 3 |
| 5 | (23,0),(24,0),(21,22),(0,24),(0,21) | (287/2, 95/2) | 2,2,4,5,1 | 6,0,6,5,1 | 4 |

**Lemma 4 (corner cutting).** Let `P` be a nice `n`-gon with a start that has `|N - N'| = d` at the transition from `S_0` to `S_1`. Then there is a nice `(n+1)`-gon with a start that has `|N - N'| = d` at its first transition.

*Proof.* For a vertex `q` with incoming edge `E` and outgoing edge `E'`, the exterior arc is the open arc of directions from `E` to `E'`, counterclockwise. The closed exterior arcs cover the circle of
directions. The closed wedge `[theta_0, theta_1]` and its opposite do not cover the circle. So we can choose a direction `phi`, not in the wedge or its opposite, not parallel to any edge, in the open exterior arc of a vertex `q`.
For small `t > 0` let `P_t` be `P` with the corner `q` cut off by a line of direction `phi` at distance `t` from `q`. This is a nice `(n+1)`-gon with one new short edge.

In the list for `P_t` the new strip `S^t` is inserted between `S_r` and `S_{r+1}` for one index `r` in `{1,...,n-1}` (here `S_n = S_0`, and `r != 0` by the choice of `phi`). As `t -> 0`, the vertices of `P_t`
converge to vertices of `P`. So the old strips converge. The strip `S^t` converges to the strip `S*` with one boundary line through `q` in direction `phi` and its centre through the vertex of `P` farthest from this line. This has positive width. By Lemma 1,
the vector of a transition of `P_t` is twice the difference of the antipodal vertices for the directions in the corresponding wedge. So the vectors of the old transitions other than `r` converge to `V_i`, and the vectors of both new transitions `S_r -> S^t` and
`S^t -> S_{r+1}` converge to `V_r`. Passing to the limit in Lemma 1, the linear form of `S*` has absolute value 1 at `V_r`.

The starts with the given integers `m_0, ..., m_{2n-1}` form an open set. Choose `p_0` in it such that no point `p_r + k V_r` and no point `p_{r+n} + k V_r`, `k` an integer, lies on the boundary of `S*`. This excludes only countably many lines.
Then there is a unique integer `m'` with `p_r + m' V_r` in `S*`, and with `m'' = m_r - m'` we have `p_r + m' V_r + m'' V_r = p_{r+1}` in `S_{r+1}`. The same holds in the second round. All these points lie in open strips, and there are finitely many of
them. So for small `t` the orbit of `p_0` for `P_t` has the integers `m_i` at the old transitions `i != r, r+n`. In particular `m_0` and `m_n` do not change. QED

Starting from the pentagon in the table, Lemma 4 gives `c_n >= 4` for every `n >= 5`. With Theorem A this proves Theorem B. QED

(`certificates.json` also holds explicit polygons for `n = 6, ..., 12`. They are made by cutting corners one after the other. These cuts are not small, so Lemma 4 is not used for them. Each polygon is checked exactly.)

## 5. Theorem C: every nice polygon violates the unit bound

Constants `C`, `C'`, ... depend only on `P`. Since `eps_n = -eps_0`, some transition `j` in `{0,...,n-1}` is opposite. Shift the notation so that `j = 0`. The first strip of the list is then some `S_{-r}` with `0 <= r <= n-1`. We first study starts `p_0` in `S_0`
and return to `S_{-r}` at the end.

For `rho > 0` let `B_i(rho) = {x in S_i : |F_i(x)| < rho}`. `V_i` is not parallel to `S_i`, so this is a parallelogram with area proportional to `rho`. Let `psi_i : S_i -> S_{i+1}` be the step. Both strips are fundamental domains for `Z V_i`, so `psi_i` is
a bijection up to null sets, and it preserves area because it is a piecewise translation. It preserves `F_i`. On `S_{i+1}` the function `F_{i+1} - F_i` is bounded, because it is an affine function of `H_{i+1}` by Section 2. So, up to null sets, the points `p_i` with `p_0` in `B_0(rho)` fill a set
`Omega_i` with

(5.1) `B_i(rho - C)` contained in `Omega_i`, and `Omega_i` contained in `B_i(rho + C)`, for `0 <= i <= n+1`.

**Lemma 5 (mean value).** Let `D' = eps_0 D`. Then the absolute value of the integral of `D' - 1` over `B_0(rho)` is at most `C`, for all `rho`.

*Proof.* Here `eps_1 = -eps_0`, so Lemma 2 reads

(5.2) `D' - 1 = x_0 + (1-k_0) x_n + (1-k_1) x_1 + x_{n+1} + eps_0 sum_{i=2}^{n-1} eps_i k_i x_i`.

The integral of `x_i` over `p_0` in `B_0(rho)` equals the integral of `H_i - 1/2` over `Omega_i`. Over the parallelogram `B_i(rho - C)` this integral is 0 by symmetry. The rest of `Omega_i` has bounded area by (5.1), and `|H_i - 1/2| <= 1/2`. QED

**Lemma 6 (D' is not constant).** There is `eta > 0`, depending only on `P` and the transition, such that the set of `p_0` in `B_0(rho)` with `D' != 1` has area at least `eta rho - C`.

*Proof.* Use the point `p_1` in `S_1` instead of `p_0`, and the affine coordinates `(h, y) = (H_0(p_1), H_1(p_1))` with `0 < y < 1`. If `h` is fixed and `y` varies, `p_1` moves in the direction `d_0`. By Lemma 1, `L_i(V_i)` and `L_i(V_{i-1})` are `+-1`. So, with `{.}` the fractional part,

(5.3) `x_0 = {h} - 1/2`, `x_1 = y - 1/2`, `x_i = {H_i(p_{i-1})} - 1/2` for `2 <= i <= n+1`, where `H_n = H_0` and `H_{n+1} = H_1`.

*Interval remark.* An interval `I` of length `l` contains a subinterval of length `min(l,1)/4` at distance at least `min(l,1)/8` from all integers. To see this, take a subinterval `I'` of `I` of length `l' = min(l,1)`. If an integer lies in the interior of `I'`,
replace `I'` by the longer of the two parts, which has length at least `l'/2` and no integer in its interior. Take the middle half.

*Step 1.* Fix an integer `k`. We choose intervals `(0,1) = J_1`, `J_2`, ..., `J_{n-1}`, each inside the one before, such that for `h = k` and `y` in `J_i` the numbers `H_2(p_1), ..., H_i(p_{i-1})` stay at distance at least `delta_1` from the integers. Suppose `J_{i-1}` is chosen.
The line `h = k` serves only as a reference inside the box. For `h = k` the point `p_0` would lie on the boundary of `S_0`, but `p_1` is an interior point of `S_1`. In this step `p_2, ..., p_{n-1}` are computed from `p_1` alone, and `p_0` is not used. Step 3 uses only points with `h != k`, where `p_0` is defined.
Then `m_1, ..., m_{i-2}` are constant for `h = k`, `y` in `J_{i-1}`, so `p_{i-1} - p_1` is constant. For `2 <= i <= n-1` the edge direction `d_i` is not parallel to `d_0`. So `H_i(p_{i-1})` is an affine function of `y` with slope `g_i != 0` that
depends only on `P`. The interval remark gives `J_i`, with length bounded below by a constant that depends only on `P`. The number `delta_1 > 0` also depends only on `P`.

Let `K` be the largest absolute value of the derivative of `H_i` with respect to `h` at constant `y`, `2 <= i <= n-1`. Put `K = 0` if there is no such `i`. For `delta` with `K delta <= delta_1/2`, the numbers `H_i(p_{i-1})`, `2 <= i <= n-1`, stay at distance at least `delta_1/2` from the integers for all
`(h,y)` with `|h - k| < delta` and `y` in `J_{n-1}`. So on this box `p_{n-1} = p_1 + tau` with a constant vector `tau`.

*Step 2.* On the box, `H_0(p_{n-1}) = h + r` with `r = L_0(tau)`. The next step is discontinuous where `h + r` is an integer. Let `delta < 1/4`. There are two cases.

- Case I: there is a number `k*` with `k* + r` an integer and `|k* - k| < delta/2`. Then `k*` is unique in `(k-delta, k+delta)`. Let the left part be `k - delta < h < k - delta/2` and the right part `k + delta/2 < h < k + delta`. Pair `(h,y)` in the left part with `(h + 3 delta/2, y)` in the right part.
- Case II: there is no such number. Let the left part be `k - delta/2 < h < k` and the right part `k < h < k + delta/2`. Pair `(h,y)` with `(h + delta/2, y)`.

In both cases `p_n - p_1` is constant on the left part and constant on the right part. In Case II the two constants agree. So on each part `H_1(p_n)` equals `y` plus a constant. Apply the interval remark twice, once for each part, and get an interval `J` inside `J_{n-1}`, of length bounded below, such that for `y` in `J` the
number `H_1(p_n)` has distance at least `delta_2` from the integers on both parts. Here `delta_2` in `(0,1/2)` depends only on `P`.

*Step 3.* Compare the right side of (5.2) at paired points with `y` in `J`. Write `Delta` for the value at the right point minus the value at the left point. Then `Delta x_1 = 0`. For `2 <= i <= n-1` no integer is crossed, so `|Delta x_i| <= 2 K delta`. By (5.3), `Delta x_0 <= -1 + 3 delta/2` because `h` crosses the integer `k`.

- Case I: `h + r` crosses exactly one integer, so `Delta x_n = -1 + 3 delta/2 < 0`. Both values of `{H_1(p_n)}` lie in `[delta_2, 1 - delta_2]`, so `Delta x_{n+1} <= 1 - 2 delta_2`. Since `1 - k_0 >= 0` and `sum k_i <= 4` by Lemma 3, the change of (5.2) is at most
  `-1 + 3 delta/2 + 0 + 1 - 2 delta_2 + 8 K delta = -2 delta_2 + (3/2 + 8K) delta`.
- Case II: no integer is crossed by `h + r`, so `Delta x_n = delta/2`. The numbers `H_1(p_n)` agree at paired points, so `Delta x_{n+1} = 0`. The change of (5.2) is at most `-1 + 3 delta/2 + delta/2 + 8 K delta`.

Why no integer is crossed in Case II: `h + r` is an integer for no `h` with `|h - k| < delta/2`.

Now fix `delta` so small that both bounds are negative and the earlier conditions hold. It depends only on `P`. Then `D' - 1` takes different values at paired points, so `D' != 1` at one of them. Pairing is a translation in `(h,y)`. So in each box
`|h - k| < delta`, `y` in `J`, the set `D' != 1` has area at least `eta_0 > 0`, with `eta_0` independent of `k`. The boxes for different `k` are disjoint.

*Step 4.* The points `p_1` with `p_0` in `B_0(rho)` fill `{x in S_1 : |F_0(x)| < rho}` up to null sets. In the coordinates, `F_0 = alpha h + beta y + gamma`. So this set contains the box of every integer `k` with `|alpha|(|k|+1) + |beta| + |gamma| < rho`. Here `alpha != 0`, because `V_0` is not parallel to `d_1`. There are at least
`rho/|alpha| - C` such `k`. The step from `p_0` to `p_1` preserves area, which proves the lemma. QED

**Proof of Theorem C.** By Lemmas 5 and 6, the integrals of `(D'-1)^+` and `(D'-1)^-` over `B_0(rho)` differ by at most `C`. Their sum is at least `eta rho - C`, because `D'` is an integer. So the integral of `(D'-1)^+` is at least `eta rho/2 - C`. By Theorem A `D' - 1 <= 3`. So the set of `p_0` in
`B_0(rho)` with `D' >= 2` has area at least `eta rho/6 - C`.

Next, `|m_0| >= |H_1(p_0)| - 1`, since `|L_1(V_0)| = 1` and `H_1(p_1)` is in `(0,1)`. So `|m_0| >= 5` outside a bounded part of `S_0`. There `|m_0 - m_n| <= 4` forces `m_0` and `m_n` to have the same sign, and (1.2) gives `|N - N'| = |D|`. Hence the set `G` of
`p_0` in `S_0` with `|N - N'| >= 2` at the opposite transition satisfies `area(G cap B_0(rho)) >= eta rho/6 - C'`.

Finally let the list start at `S_{-r}`. The map from the start to `p_0` is a composition of at most `n-1` steps. It is an area preserving bijection up to null sets, and it carries `B_{-r}(rho)` into `B_0(rho + C)` and onto a set that contains `B_0(rho - C)`. So the starts in `B_{-r}(rho)` that violate the unit bound have area at least
`eta rho/6 - C''`. The area of `B_{-r}(rho)` is a constant times `rho`. In a strip, `|F_{-r}(x)|` and `|x|` have a quotient that tends to a positive constant at infinity, so the lower density is positive also when measured by disks. QED

## 6. Theorem D and true outer billiards

**Proof of Theorem D.** Let `P` have rational vertices. Replace `d_i` by the rational vector `D_i = eps_i E_i`, a positive multiple of `d_i`, for `0 <= i <= 2n`. Then `F_i(D_i) != 0`. For a real number `c` put `g_i = c D_i/F_i(D_i)`. Then `F_i(g_i) = c`. The linear form `F_i - F_{i-1} = 2 cr(eps_i E_i, .)`
vanishes on `D_i`, so `F_{i-1}(g_i) = c` too. Hence `F_i(g_{i+1} - g_i) = 0`, and `g_{i+1} - g_i = t_i V_i` with `t_i = c t_i'`, `t_i'` rational. It is not zero, because `g_i` and `g_{i+1}` are not parallel. Take `c` to be a multiple of a common denominator of the `t_i'`. Then all `t_i` are integers. The vector `g_i` is parallel to `S_i`, so
`p_i + g_i` lies in `S_i`, and `(p_i + g_i) + (m_i + t_i) V_i = p_{i+1} + g_{i+1}`. So `p_0 + g_0` has the integers `m_i + t_i`. From `D_{i+n} = -D_i` and `F_{i+n} = -F_i` we get `g_{i+n} = -g_i` and then `t_{i+n} = t_i`. So `D_j = m_j - m_{j+n}` does not change. For large `|c|` the integers `m_j + t_j` and
`m_{j+n} + t_j` have the same sign, and `|N - N'| = |D_j|` for the new start. This is at least the old value `d` by (1.2), so it equals `d` because `d` is maximal. The new starts `p_0 + g_0` leave every bounded set as `|c|` grows. QED

In particular the values 2, 3 and 4 occur arbitrarily far from the polygons in the table of Section 4.

**Outer billiards.** Schwartz states (Luminy notes, Section 3.3, Theorem 3.4 and the text before it, with proofs in arXiv 1004.3025) that far from `P` the square of the outer billiards map moves a point of one strip by single steps `+-v` until it reaches the next strip. So for far starts the counts `N` are
numbers of iterates of the squared outer billiards map. By Theorems C and D the violations are visible in outer billiards itself. `verify.py` confirms this for six far starts (`n = 3, 4, 6`) by iterating the squared map in exact arithmetic.
For example, the hexagon `(29,0),(30,0),(26,29),(0,30),(0,29),(1,4)` with start `(3595/2, 105/2)` has the counts 29 and 33 at the first transition.

## 7. The comparison two rounds apart

In Section 3.5 of the notes, `N_k` is introduced through `p_{2k+2} - p_{2k}`, but the spectrum is written as `(N_0 - N_{2n}, N_2 - N_{2n+2}, ..., N_{2n-2} - N_{4n-2})`. The strips there are `X_0, X_2, ..., X_{2n-2}`. If the subscript of `N` is the index of the point
or strip, then `N_0` and `N_{2n}` belong to the same transition in consecutive rounds. This is the question as stated at the top, and it is also the comparison of `m_k` and `m_{k+n}` in arXiv 1006.2782. If `N_k` is taken literally from `p_{2k+2} - p_{2k}`, then `N_0` and `N_{2n}` are two rounds apart.

**The bound 1 fails for the second reading too.** Take the quadrilateral `(4,0),(10,0),(0,10),(0,9)`, the first strip of the horizontal edge, and the start `(-799/2, 5/2)`. The counts in four rounds are

`20,16,31,35`, then `20,16,33,35`, then `22,16,33,37`, then `21,17,34,37`.

The first transition changes from 20 in round 1 to 22 in round 3. `verify.py` checks this exactly, and also that the 16 counts are those of the squared outer billiards map. So the answer to the question is no for both readings.

**What is known for the second reading.** Continue the orbit for four rounds with `V_{i+n} = -V_i`. Then `m_0 - m_{2n} = D_0 + D_n` with `D_0 = m_0 - m_n` and `D_n = m_n - m_{2n}`.

- *At most 7 for every polygon.* The constant term of `D_n` in Lemma 2 is `(eps_n - eps_{n+1})/2 = -(eps_0 - eps_1)/2`, and the number `R` is the same for both. So (3.1) gives `|D_0 + D_n| < 2R < 8`, and the difference is at most 7. We do not claim that 7 is sharp.
- *Zero for triangles.* The vertices `a_i, b_i` are `w_i` and `w_{i+1}` in some order, by Section 3. So `V_i` is parallel to edge `i+2`, and the step from `S_i` to `S_{i+1}` fixes `H_{i+2}`. The sum `H_0 + H_1 + H_2` is constant (it is 1/2 at each vertex). So the step changes `H_i` and `H_{i+1}` by opposite integers.
  Write `H_i = r_i + q_i` with `0 < r_i < 1` and integers `q_i`. The `r_i` never change. In `S_0` we have `q_0 = 0`, and one round takes `(0,q_1,q_2)` to `(q_1,0,q_2)`, `(q_1,q_2,0)` and `(0,q_2,q_1)`. So one round exchanges `q_1` and `q_2`, two rounds give the identity, and all counts repeat.
- *Samples.* In floating point samples (`src/two_rounds.py`) the regular polygons with 3, 5, 7, 9, 11 and 13 sides gave at most 1 for this reading, and 2 for consecutive rounds. Kites gave 2 for both readings. This is numerical evidence only.

## 8. Relation to earlier work

- Schwartz, *Outer Billiards, Arithmetic Graphs, and the Octagon* (arXiv 1006.2782), Section 2.3, remark (iii), notes that for each fixed polygon the difference is bounded by some constant that depends on the polygon. No value is given. New here are a bound
  that does not depend on the polygon, the exact constants for every `n`, and the failure of the bound 1 for every polygon.
- The Luminy notes report experiments in which only the values -1, 0, 1 appeared. Our computations disagree, also for true outer billiards orbits. A possible reason is the reading of Section 7. If the program behind the notes
  compares counts two rounds apart and was used mostly with regular polygons, then our samples would agree with the reported observation. We could not check this, so the reason stays unknown.
- The boundedness proofs for quasi-rational polygons (Vivaldi and Shaidenko, Kolodziej, Gutkin and Simanyi, cited as [VS], [Ko], [GS] in the Luminy notes) were not opened, because we found no accessible full text. Triangles are quasi-rational and their orbits are classical. The triangle example is elementary, and
  counts of the form `K, K+2` may be implicit in the classical picture. We make no claim of depth for `n = 3`. The new content is mainly the uniform bound 4, the exact constants for `n >= 4`, and Theorem C.

## 9. What stays open

The exact maximum for one given polygon is not determined. For it we have only the bound (3.1), and Theorem C shows that it is at least 2. For the comparison two rounds apart the best constant is not known. By Section 7 it is between 2 and 7.
