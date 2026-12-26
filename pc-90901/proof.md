# A translation-invariant local bath with entropy production of order 1/n^2

Logarithms are natural. `C`, `c` denote positive constants that do not depend on `L`. They may change from line to line. "Large L" means `L >= L_0` for a constant `L_0`.

## 0. Result

**Theorem.** Take `D = 2`, `r = 1`, `beta = 1`, `k = 64` and the classical nearest-neighbour term `h` of Section 1, with `||h|| <= 856`. Let `L` be odd, `n = 64 L^2`, and let `U_L` be the max-cooling permutation of Section 2. Then

1. `q_n <= exp(-2 (1/2 - 1/(1+e))^2 L^2) <= (1/2) n^-3` for every odd `L >= 17`.
2. `limsup n^2 Sigma_n <= C* < 3500` as `L` runs through the odd integers, with `C* = (ln 2)^2/2 * 64^2 * I(S) / m^4`. Here `I` is the Fisher information, `S = Delta_A (U_1+...+U_10) + Delta_B (V_1+...+V_10)` with independent uniform variables on [0,1], `Delta_A = (11/3) ln 2 - 2 ln 3`, `Delta_B = (81/17) ln 2 - ln 17`, and `m` in `[1 - 3e-15, 1]` is a magnetization.

Consequently, with `L_m = 2m + 15`, there is a constant `C` with `q_n <= (1/2) n^-3` and `Sigma_n <= C/n^2` for all `m >= 1`, and `C = 3500` works for all large `m`. (Every single `Sigma_n` is finite, so the finitely many remaining sizes only change the constant.) This settles the main task of the problem in the affirmative. The special case `k = 1`, which the statement lists separately as also open, is not addressed.

By the lower bound of Reeb and Wolf (arXiv:1306.4352, Theorem 6) the order `1/n^2` cannot be improved.

**Idea.** On a torus of odd width, an Ising layer that is antiferromagnetic along x cannot satisfy all bonds. At low temperature each layer has exactly one long domain wall, which winds along y. Take two independent layers `sigma`, `tau`. The sign `sigma tau` changes across each wall. Ancilla qubits see this sign. They have the same partition function for both signs but a different mean energy. So the relative position of the two walls is exactly uniform, while the bath energy is linear in it, over a range of order `L^2`. A sum of 20 such energies has a smooth law on the scale `n`, and a smooth law on the scale `n` gives `Sigma = O(1/n^2)`.

## 1. The bath

Every site `x` of `(Z/LZ)^2` carries 10 copies of type A, 10 copies of type B and 4 free qubits. A copy has three qubits: two spins `sigma, tau` in {+1,-1} and an ancilla bit `t` in {0,1}. So `k = 20*3 + 4 = 64`. Put `J = 10` for the bond cost. (Notation: in this text `J` always means this bond cost. The norm bound that the problem calls `J` is 856 here.) The local term `h` is diagonal and is the sum of

- for each copy and for `eta = sigma, tau`: `J * 1[eta(0) = eta(e1)] + J * 1[eta(0) != eta(e2)]`,
- for each copy: `e(t(0) | s)` with `s = sigma(0) tau(0)`. For `s = +`: `e = ln 2` for both `t`. For `s = -`: levels `ln 9, ln(9/8)` in type A and `ln 17, ln(17/16)` in type B,
- for the free qubits: `g_i * (occupation of qubit i)` with `g_i = 2^(i/4)`, `i = 0,1,2,3`.

All terms are nonnegative and `||h|| <= 10(40 + ln 9) + 10(40 + ln 17) + sum g_i < 856`. The term uses the sites `0, e1, e2` only and does not depend on `L`.

**Ancilla.** `sum_t exp(-e(t|s)) = 1` for `s = +` and `s = -`, since `1/2+1/2 = 1/9+8/9 = 1/17+16/17 = 1`. Hence, after summing over `t`, the layers `sigma` and `tau` are independent, and each has the law `P(eta) = exp(-J |E(eta)|)/Z`, where `E(eta)` is its set of unsatisfied bonds. Put `rho_s(theta) = sum_t exp(-e(t|s)) exp(i theta e(t|s))`. Then `rho_s(0) = 1`. The ancilla means are `ln 2` for `s = +` and `ln 2 - Delta` for `s = -`, with `Delta_A = ln 2 - (2 ln 3 - (8/3) ln 2) = (11/3) ln 2 - 2 ln 3 = 0.3443...` and `Delta_B = ln 2 - (ln 17 - (64/17) ln 2) = 0.4694...`.

The 20 copies and the `4 L^2` free qubits are independent. With `psi_A, psi_B` the characteristic functions of the energy of one copy, and `phi_g(theta) = (1 + e^{-g+i theta g})/(1+e^{-g})`, the bath energy `E` has

`Psi(theta) = <e^{i theta E}> = psi_A^10 psi_B^10 prod_i phi_{g_i}^{L^2}`.   (1.1)

## 2. The protocol

Let `d = 2^n`, let `E_0 <= E_1 <= ... <= E_{d-1}` be the bath energies and `p_j = e^{-E_j}/Z`. The permutation `U_L` sends the joint basis state `(b, j)` (system bit `b`, bath rank `j`) to `(0, 2j+b)` if `2j+b < d` and to `(1, 2j+b-d)` otherwise. This is a max-cooling permutation, since the weights `p_j/2` are sorted by `2j+b`.

**Lemma 2.1.** `q_n = P(j >= d/2)`. Put `x_{j,b} = E_{2j+b} - E_j - ln 2` for `j < d/2`. Then `x_{j,b} >= -ln 2`, and with `F(x) = x + e^{-x} - 1`,

`Sigma_n <= sum_{j<d/2, b} (p_j/2) F(x_{j,b}) + h_2(q_n) + q_n (E_{d-1} - E_0)`,

with `h_2` the binary entropy.

*Proof.* The final system state is diagonal with weight `q_n` on 1, so `Sigma_n = <E_target - E_j> + h_2(q_n) - ln 2`. The part of `<E_target - E_j - ln 2>` with `j >= d/2` is at most `q_n (E_{d-1}-E_0)`. For `j < d/2`: `sum (p_j/2) x = sum (p_j/2) F(x) - sum (p_j/2)(e^{-x} - 1)`. Since `(p_j/2) e^{-x_{j,b}} = p_{2j+b}`, the last sum equals `1 - (1-q_n) = q_n >= 0`. Finally `E_{2j+b} >= E_j`. QED

**Lemma 2.2.** `q_n <= exp(-2(1/2-p)^2 L^2)` with `p = 1/(1+e)`, and this is at most `(1/2) n^-3` for odd `L >= 17`.

*Proof.* `1 - q_n` is the sum of the `d` largest among the `2d` joint weights. So `1 - q_n` is at least the total weight of any `d` joint states. Let `z` be the string of the `L^2` free qubits with gap 1. Since `L^2` is odd, exactly half of all strings have `|z| <= (L^2-1)/2`. The joint states with this property (any system bit, any state of the other qubits) are exactly `d` many. Hence `q_n <= P(|z| > L^2/2)`. Under the Gibbs state `|z|` is binomial with parameters `L^2, p`, and Hoeffding's inequality gives the bound. With `a = 2(1/2-p)^2 > 0.1067`, the function `a L^2 - ln 2 - 3 ln(64 L^2)` is increasing for `L^2 > 3/a`, and it is positive at `L = 17`. QED

The bath energy range is at most `856 L^2 <= C n`. So the last two terms of Lemma 2.1 are exponentially small in `L^2`.

## 3. Reduction to a smooth energy law

Let `N(E) = #{j : E_j <= E}`. Fix a nonnegative even function `chi` in `C_c^infinity(-1,1)` with integral 1. Put `eps = n^-1.05`, `chi_eps(u) = chi(u/eps)/eps`, `N_s = N * chi_eps`. Then `N_s` is smooth and nondecreasing and `N(E-eps) <= N_s(E) <= N(E+eps)`. Define

`G(E) = e^{-E} N_s(E)/Z`,  `p~(E) = e^{-E} N_s'(E)/Z = G(E) + G'(E) >= 0`.

Since `e^{-E} N_s(E) = int_{u>0} e^{-u} e^{-(E-u)} N_s'(E-u) du`, we have `G(E) = int_0^infinity e^{-u} p~(E-u) du`. Moreover `p~ = P * chi~` with `P` the law of `E` and `chi~(u) = e^{-u} chi_eps(u)`. So the Fourier transform of `G` satisfies

`|G^(theta)| = |Psi(theta)| |chi~^(theta)| / |1 - i theta|`, `|chi~^(theta)| <= C_Q min(1, (eps |theta|)^{-Q})` for every `Q`.   (3.1)

**Lemma 3.1 (blurring the ranks).** For real `t` in `(0,d]` let `E~(t) = inf{E : N_s(E) >= t}`. If `t` is in `(j, j+1]` then `|E_j - E~(t)| <= eps`. For `t` in `(0,d/2]` put `x~(t) = E~(2t) - E~(t) - ln 2 >= -ln 2`. Then

`sum_{j<d/2,b} (p_j/2) F(x_{j,b}) <= e^{eps} int_0^{d/2} (e^{-E~(t)}/Z) [F(x~(t)) + 5 eps (|x~(t)| + 2 eps)] dt`.

*Proof.* `N_s(E) >= t > j` implies `N(E+eps) > j`, so `E + eps >= E_j`. Also `N_s(E_j+eps) >= N(E_j) >= j+1 >= t`. This gives the first claim. For `t` in the half interval `(j + b/2, j + (b+1)/2]` the number `2t` lies in `(2j+b, 2j+b+1]`. So the sum equals `int_0^{d/2} p_{j(t)} F(x(t)) dt` with `|x(t) - x~(t)| <= 2 eps`, and `p_{j(t)} <= e^{eps} e^{-E~(t)}/Z`. Both `x` and `x~` are at least `-ln 2`, and `|F'(y)| = |1 - e^{-y}| <= 2|y|` for `y >= -ln 2`. So `F(x) <= F(x~) + 2 eps * 2(|x~| + 2 eps)`. QED

The image of Lebesgue measure under `E~` is `dN_s`. So `int_0^{d/2} (e^{-E~(t)}/Z) f(E~(t)) dt = int f(E) p~(E) dE` over `E <= E~(d/2)`. Write `x~(E)` for `x~(N_s(E))`. By continuity of `N_s`, `N_s(E + ln 2 + x~(E)) = 2 N_s(E)`, that is

`G(E+Y) = e^{-x~} G(E)`, `Y = Y(E) = ln 2 + x~(E) >= 0`.   (3.2)

(For `dN_s`-almost every `E` one has `E~(N_s(E)) = E`.)

**Lemma 3.2 (bad energies).** There is a set `Bad` of energies with `int_Bad p~ dE <= exp(-c L^2)` such that `Y(E) <= 2` for all `E` outside `Bad` with `G(E) > 0`, for large `L`.

*Proof.* Let `N^<` and `N^>` count bath states with energy at most `E` for which the number `i` of excited gap-1 qubits is at most `0.3 L^2`, respectively larger. Exciting one more gap-1 qubit costs energy 1. A state with `i` excited qubits has `L^2 - i` such images, and each image arises from `i+1` states. For `i <= 0.3 L^2` and large `L` the ratio `(L^2-i)/(i+1)` is at least 2.3. Hence `N(E+1) >= 2.3 N^<(E)`. Let `Bad = {E : N(E+eps+1) < 2 N(E+eps)}`. Outside `Bad`, `N_s(E+2) >= N(E+2-eps) >= N(E+eps+1) >= 2N(E+eps) >= 2 N_s(E)`, so `Y <= 2`. If `E` is in `Bad` then `N^<(E+eps) < (2/2.3) N(E+eps)`, so `N(E+eps) <= 8 N^>(E+eps)`. Also `e^{-E'} N^>(E')/Z <= P(i > 0.3 L^2) =: P^>` for every `E'`, and `P^> <= exp(-c L^2)` by Hoeffding, since `1/(1+e) < 0.27`. Cover the energy range by `O(n)` unit intervals `[a,a+1]`. If `E'` in `Bad` is in `[a,a+1]`, then `int_{[a,E']} p~ <= e^{-a} N_s(E')/Z <= e^2 e^{-(E'+eps)} N(E'+eps)/Z <= 8 e^2 P^>`. Let `E'` tend to the supremum of `Bad` in the interval and sum over the intervals. QED

On `Bad` we use `F(x~) <= C n` and `|x~| <= C n`. This contributes `exp(-c L^2)`. Off `Bad`, `F(x~) <= x~^2`, because `F(x) <= (x^2/2) e^{max(-x,0)} <= x^2` for `x >= -ln 2`.

**Lemma 3.3.** `int_{not Bad, A} p~ x~^2 dE <= 2 e^2 int_{A+[0,2]} G'^2/G dE'` for every measurable set `A` of energies (over points with `G > 0`).

*Proof.* By (3.2), `-x~ = int_E^{E+Y} G'/G`. Cauchy-Schwarz and `Y <= 2` give `x~^2 <= 2 int_E^{E+2} (G'/G)^2`. Exchange the integrals and use `int_{E'-2}^{E'} p~ dE <= e^{2-E'} N_s(E')/Z = e^2 G(E')`. QED

**Proposition 3.4 (what is needed about the characteristic function).** Let `a_n` be real numbers and `gamma_n(u) = n G(n u + a_n)`. Suppose that `gamma_n -> f` in the sense that `gamma_n, gamma_n', gamma_n''` converge uniformly on R to `f, f', f''`, where `f` is a `C^2` probability density, positive exactly on a bounded open interval, unimodal, with finite `I(f) = int f'^2/f`. Then `limsup n^2 Sigma_n <= (ln 2)^2/2 * I(f)`.

*Proof.* In the variable `u` one has `int G'^2/G dE = n^-2 int gamma_n'^2/gamma_n du`. All energies with `G > 0` that matter lie in an interval of length `O(n)`, so `u` lies in a bounded interval `K` (it can be chosen independent of `n`, because `gamma_n -> f` forces `a_n` to be within `O(n)` of the energy range). For a nonnegative `C^2` function `g` on R, `g'^2 <= 2 g sup|g''|`. So `gamma_n'^2/gamma_n <= C`.

(a) *Small density.* Let `d0 > 0` and `A = {gamma_n < d0}`. Since `gamma_n'` is bounded, `gamma_n <= 2 d0` on `A + [0,2]` for large `n`. We claim `limsup int_{K, gamma_n <= 2 d0} gamma_n'^2/gamma_n du <= int_{0<f<=2 d0} f'^2/f du =: w(d0)`. Where `f > 0` this follows by bounded convergence (the set `f = 2 d0` is null for all but countably many `d0`). Consider points at distance at least `h` from the support of `f`. There `gamma_n, gamma_n', gamma_n''` tend to 0 uniformly. If `|g''| <= M` on `[u-h,u+h]` and `g >= 0`, then either `|g'(u)| <= M h` and `g'(u)^2 <= 2 M g(u)`, or `g(u) >= |g'(u)| h - M h^2/2 >= |g'(u)| h/2` and `g'^2/g <= 2|g'|/h`. So the integrand tends to 0 uniformly at these points. The remaining set has measure at most `2h` and the integrand is bounded by `C`. Let `h -> 0`. By Lemma 3.3 the part `A` contributes at most `2 e^2 (w(d0) + o(1)) n^-2` to `int p~ F(x~)`, and `w(d0) -> 0` as `d0 -> 0`.

(b) *Main part.* Let `gamma_n(u) >= d0`, `E = nu + a_n` not in `Bad`. On `[E,E+2]`, `gamma_n` changes by at most `C/n`, so `|G'/G| <= C(d0)/n` there and `|x~| <= C(d0)/n`. Hence `Y = ln 2 + O(1/n)`, `F(x~) <= (1/2 + o(1)) x~^2`, `x~^2 <= Y int_E^{E+Y} (G'/G)^2`, and `p~(E) = G(E)+G'(E) = (1+O(1/n)) G(E')` for `E'` in `[E,E+Y]`. Exchanging integrals gives a contribution of at most `(1/2+o(1)) (ln 2)^2 int_{gamma_n >= d0/2} G'^2/G dE'`, which is at most `((ln 2)^2/2 * I(f) + o(1)) n^-2`.

(c) *Blur.* By (a) and (b), `int p~ x~^2 = O(n^-2)` off `Bad`, so `int p~ |x~| = O(1/n)` and the blur terms in Lemma 3.1 are `O(eps/n + eps^2) = o(n^-2)`.

Let `n -> infinity` and then `d0 -> 0`, and use Lemmas 2.1, 2.2, 3.1. QED

*Remark.* The link between Fisher information and the optimal cost for unrestricted reservoirs is due to K. Choi (Zenodo 25345168). Only the version for a given finite bath is proved here.

## 4. Contours of one layer

A layer is a configuration `eta` in {+1,-1}^(torus) with weight `e^{-J|E(eta)|}`, `J = 10`. Identify an unsatisfied bond with the dual edge that crosses it. Dual vertices are the plaquettes. x-bonds are crossed by vertical dual edges, y-bonds by horizontal ones.

**Lemma 4.1.** `E(eta)` is an even subgraph (all degrees even). Every row contains an odd number of its vertical edges and every column an even number of its horizontal edges. Every such edge set is `E(eta)` for exactly two `eta`, which differ by a global flip.

*Proof.* Around a plaquette the product of the four factors `eta eta'` is 1. Two bonds are satisfied by a differing pair and two by an equal pair, so the number of unsatisfied ones is even. Around a row the number of differing pairs is even and `L` is odd, so the number of equal pairs is odd. Around a column the number of differing pairs is even. Conversely these conditions say that the prescribed products are consistent on all closed loops of the torus. QED

For a mod 2 class we write (horizontal winding, vertical winding). `E(eta)` has class (0,1).

A *trail* is a walk in the dual graph with distinct edges. The number of trails of length `l` from a given vertex is at most `4*3^{l-1}`. A connected even graph has a closed trail through all its edges (Euler). *Displacement* of a trail is measured in the universal cover `Z^2`, with the l1 norm `|.|`.

**Lemma 4.2 (loop exchange).** Let `pi` be a set of edges and `s` a mod 2 chain such that `pi + s` (mod 2) is even with class (0,0). Then `P(E contains pi) <= e^{-J(|pi| - |s|)}`.

*Proof.* `E -> E + pi + s` (mod 2) is a bijection of the configurations of Lemma 4.1. If `E` contains `pi`, then the edges of `pi` outside `s` are removed and at most `|s| - |pi cap s|` edges are added. So `|E'| <= |E| - |pi| + |s|`. QED

Put `l0 = ceil(20 ln L)`.

**Definition.** A *wall* is a connected even subgraph `Gamma` with `|Gamma| < 5L/4`, whose Euler circuits have displacement `(0, +L)` or `(0,-L)`, and such that every trail in `Gamma` with length `l >= l0` has `l <= (5/4)|displacement|`. A *small contour* is a connected nonempty even subgraph with fewer than `l0` edges. Let `Good` be the event that `E(eta)` is the vertex-disjoint union of one wall and of small contours.

**Lemma 4.3.** `P(not Good) <= L^-15` for large `L`.

*Proof.* (i) A trail with `l >= l0` and displacement less than `4l/5` can be closed by a shortest path `s` in the cover, `|s| < 4l/5`, to a loop that is contractible. By Lemma 4.2 the probability that some such trail exists is at most `L^2 sum_{l>=l0} (4/3) 3^l e^{-10 l/5} <= 3 L^2 (3e^{-2})^{l0} <= 3 L^{-16}`, since `ln(e^2/3) > 0.9`.

(ii) Assume there is no such trail. Let `K` be a component with at least `l0` edges. Its Euler circuit has nonzero displacement, so `|K| >= L`. The probability that some component or some union of two components, each with at least `L` edges, has class (0,0) is at most `L^2 T + L^4 T^2` with `T = sum_{l>=L} (4/3) (3e^{-10})^l`, by Lemma 4.2 with `s` empty. This is exponentially small. Outside this event every long component has nonzero class. Vertex-disjoint closed curves on the torus have intersection number 0 mod 2, and two nonzero classes in `Z_2^2` with intersection number 0 are equal. So two long components would have a union of class (0,0). Hence there is at most one long component. Small contours are contractible, since a closed trail with fewer than `L` edges has displacement 0. The total class is (0,1), so there is exactly one long component `Gamma`, with class (0,1).

(iii) `P(|Gamma| >= 5L/4) <= L^2 sum_{l >= 5L/4} (4/3) 3^l e^{-10(l-L)} <= C L^2 exp(L(1.25 ln 3 + 10 - 12.5)) <= C L^2 e^{-L}`, by Lemma 4.2 with `s` a straight vertical dual line. If `|Gamma| < 5L/4`, the displacement `(aL,bL)` of an Euler circuit has `|a|+|b| <= 1` and `b` odd. QED

A small contour `gamma` lifts to the plane. Let `V(gamma)` be the set of sites in the lifted picture that are separated from infinity by an odd number of edges. `gamma` has a bounding box with sides `a, b` and `2(a+b) <= |gamma|`. So `V(gamma)` lies in a box of l1 diameter at most `|gamma|/2`, and `|V(gamma)| <= |gamma|^2/16`. If `E(eta) = Gamma + sum gamma` then `eta = eta_Gamma * prod_gamma (-1)^{1[x in V(gamma)]}`, where `eta_Gamma` is one of the two configurations with `E(eta_Gamma) = Gamma`. So on `Good`, given `Gamma` and the sign of `eta_Gamma`, the small contours form a gas with weights `e^{-J|gamma|}`, whose only constraint is vertex-disjointness from each other and from `Gamma`. The number of small contours of length `l` with `x` in `V(gamma)` is at most `l 3^l`: the half line from `x` to the right meets `gamma` within distance `l/2` in a vertical edge, and an Euler circuit can start with this edge.

## 5. Cluster expansion

Consider one or two layers. A small contour now carries a layer index. Let `z` be complex with `|z| <= e^{-9}`, and let `zeta` be a complex function on the sites. Let `A` be a set of allowed small contours. Define

`Xi_A(z,zeta) = sum over S of prod_{gamma in S} z^{|gamma|} prod_x (1 + zeta_x 1[x is odd in S])`,

where `S` runs over finite sets of allowed contours such that contours of the same layer are vertex-disjoint, and `x` is odd in `S` if an odd number of `gamma` in `S` (both layers together) has `x` in `V(gamma)`.

**Polymers.** A polymer is `X = (S_X, B_X)` with a finite nonempty set `S_X` of contours as above and a finite set `B_X` of sites that are odd in `S_X`, such that the graph on `S_X union B_X` that joins `x` and `gamma` when `x in V(gamma)` is connected. Its weight is `w(X) = prod z^{|gamma|} prod_{x in B_X} zeta_x`. `X` and `Y` are compatible if contours of the same layer in `S_X` and `S_Y` are vertex-disjoint, no site of `B_X` lies in `V(gamma)` for a `gamma` in `S_Y`, and the same holds with `X, Y` exchanged. Expanding `prod_x (1 + zeta_x 1[...])` over subsets `B` of the odd sites and splitting the graph on `S union B` into connected components gives exactly `Xi_A = sum over finite families of pairwise compatible polymers of prod w(X)`. (A site of `B` is odd for its own component, because all contours around it belong to this component.)

Let `a(X) = sum_{gamma in S_X} |gamma| + |B_X|`.

**Hypothesis (H).** `sum_{x in V(gamma)} |zeta_x| <= e^{-3} |gamma|/4` for every small contour `gamma`.

**Lemma 5.1.** Under (H), with `r = 3 e^{-6}`:
(a) `sum_{X : some contour of X in a given layer passes through a given dual vertex} |w(X)| e^{2a(X)} <= eta_1 := (4/3) r^4/(1-r) < 5e-9`,
(b) `sum_{X : x in B_X} |w(X)| e^{2a(X)} <= e^3 |zeta_x|`,
(c) `sum_{X : x in V(gamma) for some gamma in S_X} |w(X)| e^{2a(X)} <= eta_2 := 2 sum_{l>=4} l r^l < 3e-8`,
(d) `sum_{Y incompatible with X} |w(Y)| e^{2a(Y)} <= a(X)` for every polymer `X`.

*Proof.* General fact: let a graph on a countable set of elements `e` with weights `y_e >= 0` and numbers `a_e >= 0` satisfy `sum_{e'~e} y_{e'} e^{a_{e'}} <= a_e` for all `e`. Then the sum of `prod y` over finite connected sets containing `e` is at most `y_e e^{a_e}`. This follows by induction on the maximal size: remove `e`, each remaining component contains a neighbour of `e`, so the sum is at most `y_e exp(sum_{e'~e} y_{e'} e^{a_{e'}})`. Apply it to the elements `gamma` with `y = (|z|e^2)^{|gamma|}`, `a_gamma = |gamma|`, and `x` with `y = e^2|zeta_x|`, `a_x = 1`. For `e = gamma` the condition is `sum_{x in V(gamma)} e^3 |zeta_x| <= |gamma|`, true by (H). For `e = x` it is `sum_{gamma: x in V(gamma)} (|z| e^3)^{|gamma|} <= eta_2 <= 1`, with both layers counted. The general fact gives (b), and (a) and (c) after summing `(|z|e^3)^{|gamma|}` over the contours through a vertex (at most `4*3^{l-1}` of length `l`) or around a site. For (d): `Y` incompatible with `X` has a contour that shares a vertex with a contour of `X` in the same layer, or a site of `B_Y` in some `V(gamma)`, `gamma in S_X`, or a contour around a site of `B_X`. The total is at most `sum_{gamma in S_X} (|gamma| eta_1 + sum_{x in V(gamma)} e^3|zeta_x|) + |B_X| eta_2 <= sum_{gamma} |gamma|(eta_1 + 1/4) + eta_2 |B_X| <= a(X)`. QED

By (d) the hypothesis of Theorem 1 of Ueltschi (arXiv:math-ph/0304003) holds for the weights `|w(X)| e^{a(X)}` and the function `a`. So

`log Xi_A = sum over clusters C = (X_1,...,X_k) of phi(C) prod w(X_i)`   (5.1)

converges absolutely. Clusters are sequences whose incompatibility graph is connected. Writing `w(C)` for the term of `C` and `a(C) = sum a(X_i)`, inequality (4) of that theorem gives, for any set `Q` of polymers,

`sum_{C with some X_i in Q} |w(C)| e^{a(C)} <= sum_{X in Q} |w(X)| e^{2a(X)}`.   (5.2)

**Geometry.** The bounding boxes of all contours of a cluster form a connected chain (incompatible polymers and linked contours have intersecting closed boxes, and each site of `B` lies in the box of a contour around it). So all contour vertices and `B`-sites of `C` lie in a set of l1 diameter at most `a(C)/2`. Clusters of diameter at least `R` carry a factor `e^{-2R}` in (5.2). Let `supp C` be the set of dual vertices on contours of `C`.

`log Xi_A` is an analytic function of `(z,zeta)` in the region where (H) holds with strict inequality and `|z| < e^{-9}`, as a uniform limit of polynomials.

**One layer, theta = 0.** Let `z = e^{-10}`. Let `b_L` be the probability that a site is odd in the one-layer gas on the torus with all small contours allowed. By translation invariance it does not depend on the site. Removing a contour shows `b_L <= sum_l l 3^l e^{-10 l} < 1.5e-15`. Put `m_L = 1 - 2 b_L`, so `m_L >= 1 - 3e-15`. By (5.1) and (5.2) `b_L` is a sum over clusters near the site, which converges to its infinite-volume value, so `m_L -> m` for some `m >= 1 - 3e-15`.

**Lemma 5.2 (bubbles around a wall).** Condition on `Good`, `Gamma` and the sign of `eta_Gamma`. Then

`|<eta(v)> - m_L eta_Gamma(v)| <= C e^{-dist(v,Gamma)}`, `|Cov(eta(v),eta(w))| <= C e^{-|v-w|}`.

*Proof.* `eta(v) = eta_Gamma(v)(1 - 2*1[v odd])`. Let `zeta` vanish except at `v` and `w`. Then (H) holds for `|zeta_v|,|zeta_w| <= 1/50`, because `2 e^3/50 < 1 <= |gamma|/4`. With `A` the contours vertex-disjoint from `Gamma`, `P(v odd) = d/dzeta_v log Xi_A` and `Cov(1[v odd],1[w odd]) = d^2/(dzeta_v dzeta_w) log Xi_A` at `zeta = 0`, for `v != w`. Only clusters with `v` in some `B` contribute to the first derivative. Those of diameter less than `dist(v,Gamma) - 1` consist of contours that are allowed with and without `Gamma`. So the difference to `b_L` comes from clusters of larger diameter, and (5.2), (b) and Cauchy's estimate on the disc of radius 1/50 bound it by `C e^{-dist}`. Only clusters containing both `v` and `w` in `B`-sets contribute to the mixed derivative, and they have diameter at least `|v-w|`. QED

## 6. The transfer matrix of one layer

Rows are configurations in {+1,-1}^L. Let `X_x, Y_x, Z_x` be Pauli matrices. The layer has `Z = Tr T^L` with

`T = V_1^{1/2} V_2 V_1^{1/2}`, `V_1 = exp(-J #{x : eta_x = eta_{x+1}}) = e^{-JL/2} exp(-K sum Z_x Z_{x+1})`, `V_2 = prod (1 + e^{-J} X_x) = (1-e^{-2J})^{L/2} exp(K* sum X_x)`,

`K = J/2`, `tanh K* = e^{-J} = e^{-2K}`. Hence `sinh 2K sinh 2K* = 1` and `0 < K* < K`. `T` is real symmetric, positive definite, and commutes with the flip `P = prod X_x`, the shift `U` and the reflection `x -> -x`.

**Lemma 6.1.** Let `Q_+ = (2 pi/L) Z / 2 pi Z` and `Q_- = (2 pi/L)(Z + 1/2)/2 pi Z`, and define `eps(q) > 0` by `cosh eps(q) = cosh 2K cosh 2K* - cos q`. On the sector `P = p` (`p = +1, -1`) the eigenvalues of `T` are `Lambda_p exp(-sum_{q in O} eps(q))`, where `O` runs over the subsets of `Q_p` with an odd number of elements, and `Lambda_p = kappa exp((1/2) sum_{q in Q_p} eps(q))` with a constant `kappa` that is the same for both sectors. The one-element sets give the *band*: `lambda_p(q) = Lambda_p e^{-eps(q)}`, `q in Q_p`. The band vector with label `q` can be chosen as an eigenvector of `U` with momentum `q` for `p = +` and `q + pi` for `p = -`.

*Proof.* Let `a_x = (prod_{y<x} X_y) Z_x`, `b_x = (prod_{y<x} X_y) Y_x`. These `2L` operators are self-adjoint, have square 1 and anticommute. One checks `X_x = i a_x b_x`, `Z_x Z_{x+1} = i b_x a_{x+1}` for `x < L`, and `Z_L Z_1 = -i P b_L a_1`. So on the sector `P = p`, `T` agrees with the operator `T_p` in which `sum Z_x Z_{x+1}` is replaced by `i sum b_x a_{x+1}` with `a_{L+1} := -p a_1`. `T_p` is a product of exponentials of quadratic forms, self-adjoint and positive. Conjugation `c -> T_p c T_p^{-1}` acts linearly on the span `W` of the `a_x, b_x`, preserves the anticommutator and is self-adjoint and positive for the inner product `2^{-L} Tr(c* c')`. In Fourier modes `a(k), b(k)` with `e^{ikL} = -p` conjugation by `V_2` acts as `[[c*, i s*],[-i s*, c*]]` and conjugation by `V_1` as `[[c, i s e^{ik}],[-i s e^{-ik}, c]]`, with `c = cosh 2K, s = sinh 2K, c* = cosh 2K*, s* = sinh 2K*`. Both have determinant 1, and the trace of the product is `2(c c* + s s* cos k) = 2(cosh 2K cosh 2K* + cos k)`. So the eigenvalues of the conjugation are `e^{+eps}, e^{-eps}` with `q = k - pi`. Since `L` is odd, `e^{ikL} = -p` means `e^{iqL} = p`, that is `q in Q_p`. Moreover `cosh eps >= cosh(2K - 2K*) > 1`.

*Modes.* Let `a(k) = L^{-1/2} sum_x e^{-ikx} a_x` and `b(k)` likewise, so `a(k)^* = a(-k)`. For `q in Q_p` put `k = q + pi` and let `eta_q^*` be the vector in the block `span(a(k), b(k))` with `T_p eta_q^* T_p^{-1} = e^{-eps(q)} eta_q^*`. It is unique up to a factor, because the block has the two different eigenvalues `e^{eps}` and `e^{-eps}`. Its adjoint `eta_q` lies in the block `-k` and has the eigenvalue `e^{+eps(q)}`. Normalize by `{eta_q, eta_q^*} = 1`. For `q != q'` the vectors `eta_q^*, eta_{q'}^*` lie in different blocks, so they are orthogonal for the inner product, which means `{eta_q, eta_{q'}^*} = 0`. Conjugation by `T_p` preserves anticommutators and multiplies `{eta_q^*, eta_{q'}^*}` by `e^{-eps(q)-eps(q')} != 1`, so these anticommutators vanish. Hence the `eta_q` are `L` canonical fermion modes that span `W` together with their adjoints. Then `T_p exp(sum eps(q) n_q)`, `n_q = eta_q^* eta_q`, commutes with all of `W`, so it is a scalar `Lambda_p`. Taking determinants, and using that the exponents `Z Z` and `X` are traceless, gives `Lambda_p = kappa exp((1/2) sum eps)`, `kappa = e^{-JL/2}(1-e^{-2J})^{L/2}`. `P` anticommutes with all of `W`, so `P = +-prod_q (1 - 2 n_q)`. Hence on `P = p` the sets `O` of occupied modes are either all sets of even size or all sets of odd size.

To decide the parity replace `K*` by `u K*`, `u in (0,1]`. All `eps` stay positive, because `cosh eps >= cosh(2K - 2uK*) > 1`, so the parity is constant in `u`. As `u -> 0` the operator tends to a multiple of `V_1`. Its largest eigenvalue on `P = p` has multiplicity `L >= 3`, from the `2L` rows with exactly one equal pair. In the even case the largest eigenvalue would be simple, and separated from the rest by a factor tending to `e^{-4K}`. So the parity is odd.

Momentum: on `P = p`, `U` maps products of two operators of `W` to the shifted products, with the convention `c_{L+1} = -p c_1`. For instance `U a_x a_L U^{-1} = Z_{x+1} (prod_{y>x} X_y) Z_1 = -P a_{x+1} a_1`. The twisted shift `c_x -> c_{x+1}` is a linear map of `W` and multiplies `a(k)` and `b(k)` by `e^{ik}`. So it multiplies `eta_{q'}^*` by `e^{i(q'+pi)}` and `eta_q` by `e^{-i(q+pi)}`. Therefore, on `P = p`,

`U eta_{q'}^* eta_q U^{-1} = e^{i(q'-q)} eta_{q'}^* eta_q`.

Let `|q>` be the band vector in which only the mode `q` is occupied. Then `|q'>` is a multiple of `eta_{q'}^* eta_q |q>`. If `U|q> = e^{i mu}|q>`, then `U|q'> = e^{i(mu + q' - q)}|q'>`. So there is one number `phi_p` for each sector such that the momentum of label `q` is `q + phi_p` for all `q in Q_p`, with the same sign of `q` in both sectors. The reflection maps momentum to its negative and preserves the eigenvalue. The band is separated from the other eigenvalues of the sector, because `3 eps(0) > eps(pi)` (see below). So the reflection maps the band vector with label `q` to the one with label `q' = -q - 2 phi_p`, and `eps(q') = eps(q)` forces `q' = +-q`. Take `q = 0` for `p = +` and `q = pi` for `p = -` (`pi` lies in `Q_-` because `L` is odd). In both cases `q = -q`, so `2 phi_p = 0` mod `2 pi`. `U^L = 1` gives `e^{iL(q + phi_p)} = 1`. For `p = +` this means `e^{iL phi} = 1`, so `phi = 0`. For `p = -` it means `e^{iL phi} = -1`, so `phi = pi`. QED

**Constants.** `eps` is even, real-analytic, increasing on `[0,pi]`, with `c q^2 <= eps(q) - eps(0) <= C q^2` and `|eps'(q)| <= C|q|`. `eps(0) = 2K - 2K*`, `eps(pi) = 2K + 2K*`. By Poisson summation `ln(Lambda_+/Lambda_-) = (1/2)(sum_{Q_+} eps - sum_{Q_-} eps) = O(L^{-3})`, since the Fourier coefficients of a smooth function decay faster than any power. So for large `L` every eigenvalue outside the band is at most `e^{-g}` times every band eigenvalue of either sector, with `g = 3 eps(0) - eps(pi) - 1 = 2J - 8K* - 1 > 18`.

**Lemma 6.2.** Let `u(x) = (-1)^x e^{i pi x/L}`. This is `L`-periodic, because `L` is odd. Let `S(y) = sum_x u(x) eta(x,y)` and `D(y) = E|S(y) - S(0)|^2`. There is `C` with `D(y) <= C L ln L` for all `y`.

*Proof.* First step, `y <= y0 := ceil(ln L)`. On `Good` let `S_Gamma(y) = sum_x u(x) eta_Gamma(x,y)`. Given `Gamma` and the sign, Lemma 5.2 bounds the variance of `S(y)` by `C L`, and `|<S(y)> - m_L S_Gamma(y)| <= C N_y` with `N_y = sum_x e^{-dist((x,y),Gamma)}`. We have `N_y <= C L` and `sum_y N_y <= C|Gamma| <= C L`. By translation invariance `E N_y <= C`, so `E N_y^2 <= C L`. Hence

`E[1_Good |S(y) - m_L S_Gamma(y)|^2] <= C L` for every `y`.   (6.1)

`|S_Gamma(y) - S_Gamma(0)|` is at most twice the number of columns `x` with `eta_Gamma(x,y) != eta_Gamma(x,0)`, which is at most the number `H` of horizontal edges of `Gamma` between these rows. `H <= |Gamma| <= 5L/4` and `E H <= C y` by translation invariance. So `E H^2 <= C L y`. With `|S| <= L` and Lemma 4.3 on the complement of `Good`, `D(y) <= C L (1+y)`.

Second step, `y0 <= y <= L/2`. (The rest follows from `D(L-y) = D(y)`.) We have `D(y) = 2 f(0) - 2 Re f(y)`, `f(y) = E[S(y) conj S(0)] = sum_{a,b} |S_ab|^2 lambda_a^{L-y} lambda_b^y / Z`, over an eigenbasis of `T` that is compatible with `P` and `U`, with `S = sum u(x) Z_x`. The reflection commutes with `T` and maps `S` to `S^*`, since `u(-x) = conj u(x)`. So the sums of `|S_ab|^2` over pairs of eigenspaces are symmetric, and `f(y) = sum |S_ab|^2 w_ab(y)` with `w_ab(y) = (lambda_a^{L-y} lambda_b^y + lambda_b^{L-y} lambda_a^y)/(2Z) >= 0`. Therefore

`f(y0) - f(y) <= sum_{a,b in band} |S_ab|^2 (w_ab(y0) - w_ab(y)) + sum_{a or b not in band} |S_ab|^2 w_ab(y0)`.

Note `sum_b |S_ab|^2 <= ||S||^2 <= L^2`. If exactly one of `a, b` is in the band, say `a`, then `w_ab(y0) <= e^{-g y0} lambda_a^L/Z`. These terms sum to at most `2 L^2 e^{-g y0} <= C`. If none is in the band, the sum is at most `2 L^2 sum_{a not in band} lambda_a^L/Z`. In each sector the ratio of the non-band part to the band part of `Tr T^L` is at most `X^2 e^X` with `X = sum_q e^{-L eps(q)} <= L e^{-L eps(0)}`. So this is exponentially small.

For the band: `S` flips the sign of `P`, so `S_ab` is nonzero only for `a, b` in different sectors. `S` changes the momentum by `+-(pi + pi/L)`. By the momenta in Lemma 6.1 the labels satisfy `q_b - q_a = +-pi/L` mod `2 pi`. With `delta = ln(lambda_a/lambda_b)`,

`w_ab(y0) - w_ab(y) = (lambda_a lambda_b)^{L/2} [cosh((L/2-y0) delta) - cosh((L/2-y) delta)]/Z <= (lambda_a lambda_b)^{L/2} (cosh(L delta/2) - 1)/Z`,

and `|L delta| <= C(|q_a| + 1/L)`. So the difference is at most `C (q_a^2 + L^{-2}) (lambda_a^L + lambda_b^L)/Z`. The band part is at most `C L^2 (sum q^2 e^{-L(eps(q)-eps(0))}/sum e^{-L(eps(q)-eps(0))} + L^{-2})`, where the sums run over `Q_+` or `Q_-`. The quadratic bounds on `eps` show that the ratio is at most `C/L`. So the band part is at most `C L`.

Hence `D(y) <= D(y0) + C L <= C L ln L`. QED

## 7. The wall is narrow

The *width* `w(Gamma)` of a wall is the difference between its largest and its smallest horizontal coordinate in the cover (one period of the lifted wall). At least `L` edges of `Gamma` are vertical, so `w < L/4`.

**Proposition 7.1.** `E[1_Good w(Gamma)] <= C L^{2/3} (ln L)^{1/2}`.

*Proof.* *Position of a row.* Lift `Gamma` to a curve with period `(0,L)`. Let `c_1 < ... < c_p`, `p` odd, be the half-integer columns of the vertical edges in row `y`. In the cover write `eta_Gamma(x,y) = (-1)^x eta'(x)`. Then `eta'` changes sign exactly at the `c_i` and satisfies `eta'(x+L) = -eta'(x)`. Summation by parts gives

`2i sin(pi/2L) S_Gamma(y) = sum_x eta'(x)[e^{i pi(x+1/2)/L} - e^{i pi(x-1/2)/L}] = 2 eta'_0 sum_i (-1)^{i+1} e^{i pi c_i/L}`,

where `eta'_0` is the value to the left of the wall. It is the same for all rows: between the lifted wall and its previous period there are more than `L/2` columns that the walls do not meet, `eta'` is constant on this strip of columns, and in row `y` there is no vertical edge between the strip and `c_1(y)`. (The sum runs over a period of `x` that starts in this strip.) Fix a reference column `c*` in the range of `Gamma` and let `t(y) = sum_i (-1)^{i+1} sin(pi(c_i-c*)/L)`. All arguments lie in `[-pi/4, pi/4]`, where the sine is increasing. So the alternating sum lies between its first and last sine, and there is a real `e(y)` in `[c_1(y), c_p(y)]` with `sin(pi(e(y)-c*)/L) = t(y)`. Since `sin(pi/2L) <= pi/2L` and the cosine is at least `1/sqrt 2` on this range,

`|e(y) - e(y')| <= sqrt 2 (L/pi)|t(y)-t(y')| <= (sqrt 2/2) |S_Gamma(y) - S_Gamma(y')|`.   (7.1)

*Selected rows.* Let `y1 = ceil(L^{2/3})`, and let `0 = y_0 < y_1 < ... < y_{M-1} < L` be multiples of `y1`, `M <= L^{1/3} + 1`. All gaps, also the last one around the torus, are at most `y1`. Let `W = max_k |e(y_k) - e(y_0)|`. By (7.1), (6.1) and Lemma 6.2, `E[1_Good W^2] <= sum_k E[1_Good |S_Gamma(y_k)-S_Gamma(0)|^2] <= C M L ln L`. So `E[1_Good W] <= C L^{2/3} (ln L)^{1/2}`.

*Between the rows.* Shift the horizontal coordinate so that `e(y_0) = 0`. Let `B` and `-B'` be the largest and smallest coordinate of `Gamma`. We claim

`2B <= (9/4) W + B'/4 + (5/4) y1 + 2 l0 + 2`.   (7.2)

The same with left and right exchanged gives, after addition, `(7/4)(B+B') <= (9/2) W + (5/2) y1 + 4 l0 + 4`. So `w = B + B' <= 3W + 2 y1 + 3 l0 + 3`, and the proposition follows.

Proof of (7.2). Walk along the Euler circuit of `Gamma` in the cover, in the direction of increasing height, periodically with period `Pi = |Gamma| < 5L/4` in time and `(0,L)` in space. Let `v_k` be the lower end point of the leftmost vertical edge of row `y_k`. Its column `c_1(y_k)` is at most `e(y_k) <= W` and at least `-B'`. The lifted walk visits every lift `v_k + (0, jL)`, `j` an integer, because it visits `v_k` modulo the period and moves by `(0,L)` in each period. For `k = 0..M-1` let `t_k` be a time at which the lifted walk is at the lift of `v_k` with height exactly `y_k - 1/2`, where `0 <= y_k < L` is the representative fixed above. Extend by `y_{k+M} = y_k + L` and `t_{k+M} = t_k + Pi`. Then for every integer `k` the walk at time `t_k` has height `y_k - 1/2`, and the column is `c_1(y_k)` with `k` taken mod `M`. Let `t_p` be a time at which the column is `B`. Since `t_k -> +-infinity` as `k -> +-infinity`, there is an integer `k` with `t_k <= t_p <= t_{k+1}`. Put `l = t_{k+1} - t_k`. The height difference `h = y_{k+1} - y_k` between the two positions satisfies `0 < h <= y1`.

We show `l < Pi`. Otherwise `l = j Pi + l'` with `j >= 1`, `0 <= l' < Pi`. The part of the walk from `t_k` to `t_k + l'` has vertical displacement `h - jL`, and the part from `t_k + l'` to `t_k + Pi` has vertical displacement `(j+1)L - h`. So `Pi >= (jL - h) + ((j+1)L - h) >= 3L - 2y1 > 5L/4`, a contradiction.

So the walk between `t_k` and `t_{k+1}` is a trail. Let `c, c'` be the larger and the smaller of the columns of `v_k, v_{k+1}`. The trail passes the column `B`, so `l >= 2B - c - c'`. If `l < l0`, then `B <= W + l0`, and (7.2) holds. Otherwise the wall property gives `l <= (5/4)(c - c' + y1)`, and `2B <= (9/4)c - c'/4 + (5/4)y1 <= (9/4)W + B'/4 + (5/4)y1`. QED

## 8. The characteristic function of one copy

Consider one copy of type `i` in {A,B}. Let `psi_i(theta)` be the characteristic function of its energy. Fix `kappa_max = (7 ln L / c_2)^{1/2}` with `c_2 = 2p(1-p)/pi^2`, `p = 1/(1+e)`.

**Proposition 8.1.** There are functions `D_i(theta)`, analytic near 0 and depending on `L`, such that, with `r_i = exp(2L D_i(theta))`,

`|psi_i(theta)| <= C/(L |1 - r_i|) + C L^{-1/3}(ln L)^{1/2}` for real `0 < |theta| <= kappa_max/L`,   (8.1)

`|D_i(theta) + i theta Delta_i m_L^2| <= C theta^2 (ln L)^2`.   (8.2)

*Proof.* *Conditioning.* Up to an error `2L^{-15}` restrict to `Good` for both layers. Given the walls `Gamma_sigma, Gamma_tau` and the signs of `sigma_Gamma, tau_Gamma`, put `s0 = sigma_Gamma tau_Gamma`. The conditional expectation of `e^{i theta E}` on `Good` is

`F = e^{i theta J(|Gamma_sigma|+|Gamma_tau|)} prod_x rho_{s0(x)}(theta) * Xi_A(z,zeta)/Xi_A(e^{-J},0)`,   (8.3)

where `Xi_A` is the two-layer sum of Section 5, `z = e^{-J(1-i theta)}`, `zeta_x = rho_{-s0(x)}(theta)/rho_{s0(x)}(theta) - 1`, and `A` consists of the contours that are vertex-disjoint from the wall of their own layer. Indeed the sign at `x` is `s0(x)` if `x` is even in `S` and `-s0(x)` if it is odd. As a conditional expectation, `|F| <= 1` for real `theta`. There is a constant `C_1` with `|zeta_x| <= C_1|theta|` for complex `|theta| <= 1/10`. For `|theta| <= theta_L := min(1/10, 1/(6 C_1 l0))` hypothesis (H) holds, because `|V(gamma)| <= |gamma| l0/16` and `1/96 < e^{-3}/4`, and `|z| <= e^{-9}`.

*Bulk functions.* Let `f_+(theta)` and `f_-(theta)` be defined by `log Xi = L^2 f_s` for the two-layer sum on the torus with all small contours allowed and `s0 = s` constant. By translation invariance `f_s = sum_{C : v in supp C} w(C)/|supp C|` for every dual vertex `v`. By (5.2) and Lemma 5.1(a), `|f_s| <= 2 eta_1`. Put

`D = (ln rho_- + f_-) - (ln rho_+ + f_+)`.

`D` is analytic and bounded for `|theta| < theta_L`, and `D(0) = 0`, since `rho_s(0) = 1` and `zeta = 0` at `theta = 0`. *Derivative at 0:* `L^2 f_s'(0)` is the derivative of the logarithm of the partition sum. The factor `z^{|gamma|}` contributes the same amount for `s = +` and `s = -`. The factor `zeta` contributes `zeta'(0) L^2 P(x odd)`, with `zeta'(0) = i(mu_- - mu_+)` for `s = +` and the negative of this for `s = -`, where `mu_s` is the ancilla mean. The two layers are independent at `theta = 0`, so `P(x odd) = 2 b_L(1-b_L)`. Hence `D'(0) = i(mu_- - mu_+)(1 - 4 b_L(1-b_L)) = -i Delta m_L^2`. Cauchy's estimates on the disc of radius `theta_L >= c/ln L` give (8.2) for `|theta| <= theta_L/2`, which holds for `|theta| <= kappa_max/L` and large `L`.

*Shifting one wall.* Let `R = ceil(3 ln L)`. Let `I_sigma, I_tau` be the arcs of columns covered by the walls, enlarged by `2R` on both sides. So a vertex in the columns `I_sigma` has distance more than `2R` from `Gamma_tau` when the arcs are disjoint, and a vertex outside both arcs has distance more than `2R` from both walls. Suppose that `I_sigma` and `I_tau` are disjoint. They leave two arcs of columns `G_1, G_2`. On each of them `s0` is constant, and the two signs are opposite, since each row crosses each wall an odd number of times. For a dual vertex `v` let `g(v) = sum_{C : v in supp C} w(C)/|supp C|`, so `log Xi_A = sum_v g(v)`. Clusters through `v` with diameter at least `R` contribute at most `C e^{-2R} <= C L^{-6}`. The other ones see only the walls and the function `s0` within distance `R` of `v`. If `v` is not on a wall, `s0` is constant on the four sites around `v`, because all bonds around `v` are satisfied in both `sigma_Gamma` and `tau_Gamma`. So `s0` is constant on a neighbourhood of radius `R` of every `v` in the columns `G_1` and `G_2`, and there `g(v) = f_{s0} + O(L^{-6})`. For `v` in the columns `I_sigma`, the clusters of diameter less than `R` through `v` stay at distance more than `R` from `Gamma_tau`. So `g(v)` depends up to `O(L^{-6})` only on `Gamma_sigma` and on `s0` within distance `R` of `v`. On these sites `s0` is determined by `Gamma_sigma` and by the two signs on `G_1` and `G_2`, since `Gamma_tau` does not come near. The same holds with `sigma` and `tau` exchanged.

Now replace the layer `tau` by its translate by `2 e1`. This preserves the weights and the event `Good`. Assume that the arcs are disjoint before and after the shift. Away from the wall, `tau_Gamma` is invariant under a shift by two columns. So `s0` does not change within distance `R` of the columns `I_sigma`, it is translated within distance `R` of the columns `I_tau`, one of `G_1, G_2` gains two columns and the other loses two columns, and the signs on them stay the same. Therefore the product of the `rho` factors and `exp(sum_v g(v))` change exactly by the factor `r = exp(2L D)` or by `1/r`, according to which sign gains, up to a factor `exp(O(L^{-4}))`. The other factors in (8.3) do not change.

*Averaging.* The joint law of the two layers is invariant under translations of `tau` alone. So `psi(theta) = E[1_Good (1/L) sum_{j=0}^{L-1} F_j] + O(L^{-15})`, where `F_j` belongs to `tau` shifted by `2j e1`. Since `L` is odd, `2j` runs once through all residues. The number of `j` for which the arcs meet is at most `w(Gamma_sigma) + w(Gamma_tau) + 8R + 4`. The remaining `j` form at most three runs of consecutive integers, and in a run no wall is passed. In a run of length `N'`, `F_j = F_{j0} r^{+-(j-j0)}(1 + O(L^{-3}))` and `|F_j| <= 1`. So the sum over the run is at most `C/|1 - r| + O(L^{-2})`. (If the ratio is `1/r`, use `|1 - 1/r| = |1-r|/|r|` and `|r| = 1 + o(1)`.) With Proposition 7.1 this gives (8.1). QED

**Lemma 8.2 (two speeds).** There are constants `kappa_1, c, C > 0` such that for large `L`:
(a) if `L^{-1} <= L|theta| <= kappa_1` then `|1 - r_i| >= c L|theta|` for `i = A, B`,
(b) if `kappa_1 <= L|theta| <= kappa_max` then `max(|1-r_A|, |1-r_B|) >= exp(-C (ln L)^{1/2})`.

*Proof.* Let `kappa = L|theta|`. By (8.2), `r_i = exp(-+ 2 i kappa Delta_i m_L^2 + O(kappa^2 (ln L)^2/L))`, and `|1 - e^{x+iy}| >= 2 e^{x/2}|sin(y/2)|`. The error is at most `C kappa (ln L)^3/L`. Choose `kappa_1` with `2 kappa_1 Delta_B <= 1`. This gives (a). For (b) let `delta` be the larger of the distances of `2 kappa Delta_A m_L^2` and `2 kappa Delta_B m_L^2` to `2 pi Z`, with nearest multiples `2 pi n_A`, `2 pi n_B`. If `n_A = 0` or `n_B = 0`, then `delta >= c`. Otherwise eliminate `kappa`: `|n_A Delta_B - n_B Delta_A| <= delta`. The number `51(n_A Delta_B - n_B Delta_A) = n_A(243 ln 2 - 51 ln 17) - n_B(187 ln 2 - 102 ln 3)` is the logarithm of a rational number. This number is not 1, because the exponent `-51 n_A` of the prime 17 is not 0. Its numerator and denominator are at most `e^{C(n_A+n_B)} <= e^{C kappa}`. A rational number `p/q != 1` satisfies `|ln(p/q)| >= 1/max(p,q)`. So `delta >= e^{-C kappa} >= e^{-C (ln L)^{1/2}}`. This is much larger than the error `(ln L)^4/L`. QED

**Lemma 8.3 (free qubits).** (a) `|phi_1(theta)|^{L^2} <= exp(-c_2 L^2 theta^2)` for `|theta| <= pi`. (b) `prod_i |phi_{g_i}(theta)|^{L^2} <= exp(-c L^2 |theta|^{-2/3})` for `|theta| >= pi`.

*Proof.* With `p_g = 1/(1+e^g)`, `|phi_g|^2 = 1 - 2p_g(1-p_g)(1 - cos g theta) <= exp(-(4/pi^2) p_g(1-p_g) dist(g theta, 2 pi Z)^2)`, since `1 - cos y >= 2y^2/pi^2` for `|y| <= pi`. This gives (a). For (b) it suffices to show that `delta := max_i dist(g_i theta/2pi, Z) >= c|theta|^{-1/3}`. Let `theta >= pi` and let `n_i` be the nearest integers. If `delta >= 1/4` we are done. Otherwise `n_0 >= 1`. Let `N = max n_i <= C theta` and `A = ceil((4N)^{1/3})`. The `(A+1)^4` vectors in `{0,...,A}^4` have at most `4AN+1 < (A+1)^4` different values of `a.n`. So there is an integer vector `a != 0` with `|a_i| <= A` and `a.n = 0`. The number `beta = sum a_i 2^{i/4}` is a nonzero algebraic integer in the field of degree 4 generated by `2^{1/4}`. Its conjugates have modulus at most `7A`, and its norm is a nonzero integer. So `|beta| >= (7A)^{-3}`. Now `0 = a.n = (theta/2pi) beta + O(4A delta)`. Hence `delta >= c theta A^{-4} >= c theta^{-1/3}`. QED

## 9. End of the proof

**Proposition 9.1.** With suitable real `a_n`, `gamma_n(u) = n G(nu + a_n)` converges as required in Proposition 3.4, and `f` is the density of `-(m^2/64) S` with `S` as in the Theorem.

*Proof.* The Fourier transform of `gamma_n` at `t` has modulus `|G^(t/n)|`. It is enough to show that it converges pointwise (after the shift by `a_n`) to the characteristic function of `-(m^2/64)S`, and that

`lim_{M->infinity} limsup_n int_{|t|>M} (1+t^2) |G^(t/n)| dt = 0`.   (9.1)

*Tails.* Put `t = n theta`. We use (1.1), (3.1).
- `M/n <= |theta| <= kappa_1/L`. By (8.1) and Lemma 8.2(a), `|psi_A psi_B|^10 <= C (L^2|theta|)^{-20} + C (L^{-1/3} (ln L)^{1/2})^{20}`. The first term gives `C int_{|t|>M} t^2 |t|^{-20} dt`, which is small for large `M`. The second gives at most `C L^3 L^{-20/3} (ln L)^{10} -> 0`.
- `kappa_1/L <= |theta| <= kappa_max/L`. By Lemma 8.2(b), `min(|psi_A|,|psi_B|) <= C L^{-1} e^{C (ln L)^{1/2}} + C L^{-1/3}(ln L)^{1/2} <= C L^{-1/3}(ln L)^{1/2}`. The tenth power, integrated against `t^2 dt` over `|t| <= C L (ln L)^{1/2}`, gives at most `C L^3 (ln L)^{3/2} L^{-10/3} (ln L)^5 -> 0`.
- `kappa_max/L <= |theta| <= pi`. By Lemma 8.3(a) and the choice of `kappa_max` the integrand is at most `L^{-7}`, and `int t^2 dt <= C n^3 = C L^6`. The product tends to 0.
- `pi <= |theta| <= n^{1.1}`. By Lemma 8.3(b), `|Psi| <= exp(-c L^2 n^{-0.74}) <= exp(-c L^{0.5})`, which beats every power of `n`.
- `|theta| >= n^{1.1}`. Here `|chi~^(theta)| <= C_Q (|theta| n^{-1.05})^{-Q}`. With `Q = 200` the contribution is at most `C n^3 int_{n^{1.1}}^infinity theta^2 (theta n^{-1.05})^{-200} dtheta <= C n^{6.3 - 10} -> 0`.

*Pointwise limit.* Fix `t` and let `theta = t/n = O(L^{-2})`. The free qubits have total energy variance `O(L^2)`, so after centering their characteristic function at `theta` tends to 1. The same holds for the factor `chi~^(theta)/(1-i theta)`. For a copy take `log F` from (8.3) on `Good`. The numbers of sites and of dual vertices within distance `R` of the walls are at most `C L R^2`. By Cauchy's estimate on the disc of radius `theta_L`, each `g(v)` differs from its value at `theta = 0` by at most `C|theta| ln L`. So these vertices contribute `O(L^{-1}(ln L)^3)`. The factor `e^{i theta J(|Gamma_sigma|+|Gamma_tau|)}` is `1 + O(1/L)`. The other vertices have `g(v) = f_{s0}(theta) + O(L^{-6})`. Let `N_-` be the number of sites with `s0 = -`. The number of dual vertices with sign `-` away from the walls differs from it by at most `C L(w + R^2)`, with `w` the sum of the two widths. Expand `ln rho_s + f_s` to first order at 0. The second order terms are `O(L^2 theta^2 (ln L)^2) = o(1)`, and `f_+(0) = f_-(0)`. This gives

`log F = i theta c_L L^2 - i theta Delta m_L^2 N_- + O(theta L w ln L) + o(1)`

with a real number `c_L` that does not depend on the walls. By Proposition 7.1, `w ln L / L -> 0` in probability. Under the average over relative shifts, `N_-/L^2` is, up to `O((w+R)/L)`, the relative distance of the two walls or 1 minus this distance. So its law tends to the uniform law on [0,1]. Hence the centered characteristic function of a copy tends to `E exp(-i t Delta m^2 U/64)`, and the product over the copies is the characteristic function of `-(m^2/64)S`.

By (9.1) and dominated convergence on `|t| <= M`, `gamma_n, gamma_n', gamma_n''` converge uniformly. The density `f` of a sum of 20 independent uniform variables with positive scales is `C^{18}`, positive exactly on an open interval, and log-concave, hence unimodal. `I(f)` is finite by Lemma 9.2. QED

**Lemma 9.2 (value of the constant).** `I(S) <= I_10/(Delta_A^2 + Delta_B^2)`, where `I_10` is the Fisher information of a sum of 10 independent uniform variables on [0,1], and `I_10 < 1.205`. So `C* < 3500`.

*Proof.* For independent `X, Y` with `C^1` densities the score of `X+Y` is the conditional expectation of `a s_X(X) + (1-a) s_Y(Y)` given `X+Y`, for every `a` in [0,1]. By Jensen `I(X+Y) <= a^2 I(X) + (1-a)^2 I(Y)`. The best `a` gives Stam's inequality `1/I(X+Y) >= 1/I(X) + 1/I(Y)`. With `I(Delta X) = I(X)/Delta^2` this is the first claim. For `I_10`: let `f_10` be the density. It is symmetric about 5 and equals `x^9/9!` on [0,1], so `int_0^1 f_10'^2/f_10 = 81/(8*9!)`. `f_10` is log-concave, so `(f_10'/f_10)^2` is nonincreasing on `(0,5]`. Hence on a cell `[a,b]` in `[1,5]` the integral is at most `(f_10'(a)/f_10(a))^2 int_a^b f_10`. The program evaluates the sum of these bounds over cells of length 1/1000 in rational arithmetic and obtains `I_10 < 1.205`. Finally `(ln 2)^2/2 * 4096 * 1.205/(Delta_A^2+Delta_B^2) < 3499` and `m^-4 < 1 + 2e-14`. QED

*Proof of the Theorem.* Part 1 is Lemma 2.2. Part 2 follows from Propositions 9.1 and 3.4, because the Fisher information of `-(m^2/64)S` is `64^2 I(S)/m^4`. QED

## 10. Scope

- The proof is for the torus with odd `L`. For even `L` no wall is forced and the argument does not apply. The question asks for one infinite sequence.
- `C = 3500` is proved for all sufficiently large odd `L`. No explicit threshold is computed, and 3500 is not claimed as a bound for all odd `L >= 17`. For all these sizes the statement holds with some finite constant that is not evaluated.
- At bond cost 10 a wall has a horizontal step with a rate of order `e^{-10}` per row. So the walls are practically straight up to sizes `L` of order `e^10`, and the wandering that Sections 6 and 7 control matters only for larger `L`. Numerical values at small `L` test the straight-wall regime only.
- Sections 3 to 9 are a proof on paper. The program checks constants, identities and finite instances, not the limit.
- `k = 64` is not optimized. The case `k = 1` stays open. So does the best constant for local baths.
- The bath is not close to a critical point. It is at low temperature, where two phases of the sign `sigma tau` have equal free energy and different energy density, and where the walls between them cannot be avoided.

## 11. Relation to earlier work

- Lipka-Bartosik and Perarnau-Llobet (arXiv:2411.00944) prove `Sigma = Omega(1/n)` for non-interacting baths and construct a non-local spectrum with about `2 pi^2/n^2`. In Section V they leave local baths open: "it would be interesting to explore the potential of locally interacting reservoirs, such as Ising models close to criticality."
- K. Choi (Zenodo 25345168) relates the optimal cost for unrestricted reservoirs to a Fisher information. The mechanism of Section 3 is therefore not new. No locality is imposed there.
- The ancilla with equal partition functions and different mean energies was proposed in the review thread of public issue #7733, together with a heuristic, not translation-invariant block construction. We use this idea.
- Public issue #8553 (partial progress) proves obstructions (clustering phases, one or two narrow energy peaks), a non-local bath with at most `20/n^2` and a conditional criterion. It leaves the existence question open. The bath here is consistent with these obstructions, since its energy law is spread over a range of order `n`.
- New here: the forced walls on an odd torus as a translation-invariant source of a broad energy law, the bound on the characteristic function by shifting one wall (Section 8), the width bound for the wall (Section 7), and the resulting proof that a fixed translation-invariant nearest-neighbour term reaches `O(1/n^2)`.
- Tools: the cluster expansion theorem is Theorem 1 of D. Ueltschi (arXiv:math-ph/0304003). The free-fermion diagonalization in Lemma 6.1 is classical (Kaufman, and Schultz, Mattis and Lieb). It is proved here for the odd antiferromagnetic ring.
