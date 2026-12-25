# The one-zero Neumann cell inequality fails, and the infimum of R is 0

## 0. Setting and results

**Notation.** `D` is the unit disk, `r=|z|`, `rho(z)=4/(1-|z|^2)^2`, `dA=rho dx dy`. So `dA = 4 pi dA_H`, and area `1/2` for `dA_H` is area `2 pi` for `dA`.
Put `m(r) = 2r^2/(1-r^2)`. The disk `{|z|<r}` has `dA`-area `2 pi m(r)`. With `s=log r` one has

(0.1) `dm/ds = 4r^2/(1-r^2)^2 = m(m+2)`, and `dA = m(m+2) ds dtheta = dm dtheta`.

`grad`, `Delta` and `d_n` are Euclidean. Since `Delta_H u dA_H = Delta u dx dy/(4 pi)`, the cell problem is
`Delta u = 2 pi delta_a - rho` in `Omega`, `d_n u = 0` on the boundary. We always take `a=0`. The flat Dirichlet integral is conformally invariant, so
we use the coordinates `(s,theta)` freely: `int |grad f|^2 dx dy = int (f_s^2+f_theta^2) ds dtheta`.

**Weak form.** `Omega` is a bounded open set with closure in `D` and with `0` in `Omega`. A solution is `u = log|z| + h` with `h` in `H^1(Omega)` and

(0.2) `int_Omega grad u . grad phi dx dy = int_Omega phi dA - 2 pi phi(0)`

for every bounded `phi` in `H^1(Omega)` that is Lipschitz near `0`. If (0.2) holds, two solutions differ by a constant on a connected `Omega`: the difference `w` is in `H^1`, is
harmonic near `0`, and (0.2) with `phi=max(-k,min(w,k))` gives `int_{|w|<k}|grad w|^2=0` for all `k`. On a Lipschitz domain of area `2 pi`, a solution exists by the Riesz theorem and the Poincare
inequality, and it is enough to test with `phi` in `C^1` up to the boundary, because these functions are dense in `H^1(Omega)`. (Near `0` split `phi` with a cutoff. For a Lipschitz `psi` with compact support
`int grad log|z| . grad psi = -2 pi psi(0)`.) Taking `phi=1` shows that the area must be `2 pi`.

**The functional.** For a set of area `2 pi`,

(0.3) `R(Omega,0) = 1 - (int e^u dA)^2/(2 pi int e^{2u} dA) = min_{C>0} (1/2pi) int_Omega (C e^u - 1)^2 dA`.

So every single `C` gives an upper bound. The conjectured bound is `rho_* = 1-144(arctanh(1/sqrt3)-1/sqrt3)^2 = 0.0522117855...`.

**Theorem 1.** For every `eps>0` there is a simply connected domain `Omega`, bounded by a `C^infinity` Jordan curve in `D`, with `0` in `Omega`, of `dA_H`-area exactly `1/2`, and with `R(Omega,0)<eps`.
Hence the infimum of `R` over smooth Jordan domains is `0`. It is not attained, because `R=0` would force `e^u` to be constant.

**Theorem 2.** For every `eps>0` there is a polynomial `F` with a simple zero at `0` such that the gradient basin `B` of this zero for `U=log((1-|z|^2)|F|)` has compact closure in `D`,
is simply connected, has `dA_H`-area exactly `1/2`, satisfies the Neumann problem in the sense (0.2) with `u=U`, and has `R(B,0)<eps`.

**Theorem 3 (explicit cell).** Let `f(z) = z (1+(50z)^12) (1+(4z)^12)^(-97/100) exp(z^12)` and `U=log((1-|z|^2)|f|)`. Let `G` be the polygonal region of `certificate.json` (Section 5). The basin `B` of `0` in `G`
is simply connected, has `dA_H`-area exactly `1/2`, solves the Neumann problem in the sense (0.2), and `R(B,0) < 0.037 < rho_*`.

**Theorem 4 (no local minimum in area distance).** Let `D_*={|z|<1/sqrt3}`. For every `eta>0` there is a `C^infinity` Jordan domain `Omega` with `0` in `Omega`, `dA_H`-area `1/2`,
area of the symmetric difference with `D_*` below `eta`, and `R(Omega,0)<rho_*`.

Each of Theorems 1 to 4 refutes the inequality. The mechanism: `Omega` is a wheel. The pole sits in a small hub. Very many very thin spokes carry the flux from the hub to a thin ring at a large hyperbolic radius. The ring is cut
into rooms, so the domain is simply connected. The function `u` changes a lot along the spokes, but these have almost no area. On the ring `u` is almost constant.

(A planar wheel with a hub, very thin spokes and a tire is also the heuristic picture behind the counterexample of Burdzy and Werner to the hot spots conjecture, math/9803030, Section 2. Their problem is a different one, the second Neumann eigenfunction, and their
domain has two holes. Here the ring is cut, so the domain has no holes. The shape has this precedent. The use for the present functional is new.)

## 1. The wheel and its radial profile

Fix `0<r0<r1<1` and `0<beta<1/2`, write `m0=m(r0)`, `m1=m(r1)`, and assume `m0+beta(m1-m0)<1`. Define `r2>r1` through `m2=m(r2)` and

(1.1) `m0 + beta(m1-m0) + (1-beta)(m2-m1) = 1`.

For an integer `N` let `Omega_N` be the interior of the union of
- the hub `{r<=r0}`,
- the `N` spokes `{r0<=r<=r1, |theta-2 pi j/N| <= beta pi/N}`,
- the `N` rooms `{r1<=r<=r2, |theta-2 pi j/N| <= (1-beta) pi/N}`, `j=0,...,N-1`.

By (0.1) and (1.1) the area is `2 pi`. The boundary is one closed curve made of circular arcs and radial segments that meet at interior angles `pi/2` or `3pi/2`. So `Omega_N` is a Lipschitz Jordan domain. It is
invariant under rotation by `2 pi/N`. By uniqueness its solution `u=u_N` is invariant as well (the difference of `u` and its rotation is a constant, and it vanishes at `0` because `h` is continuous there).

**Radial profile.** Let `v=v(r)` be continuous with `v = log r + log(1-r^2)` on the hub and

(1.2) `dv/ds = 1-m` (hub), `dv/ds = (1-m0-beta(m-m0))/beta` (spokes), `dv/ds = m2-m` (rooms).

The hub formula agrees with `d/ds[s+log(1-e^{2s})] = 1-m`. By (1.1) all three right sides are nonnegative, so `v` increases. In each piece `Delta v=-rho` away from `0`, because `d/ds(dv/ds)=-dm/ds`. Since `v` is radial and
the angular fractions are `1`, `beta`, `1-beta`, the integrals `I_p = int_{Omega_N} e^{pv} dA` do not depend on `N`. Put

(1.3) `L(m0,m1,beta) = 1 - I_1^2/(2 pi I_2)`.

**Proposition 1.** With `r0,r1,beta` fixed, `limsup_{N->infinity} R(Omega_N,0) <= L(m0,m1,beta)`.

*Proof.* `C` denotes constants that depend on `r0,r1,beta` only. Let `N` be large.

*Step 1, a comparison flux.* On `s=s0=log r0` the outward flux density of `v` per unit of `theta` is `1-m0` from the hub side, while the gates of the spokes take `(1-m0)/beta` and the walls take `0`.
Let `g(theta)=(1-m0)(1_gate(theta)/beta - 1)`. It has mean zero over each sector `|theta-2 pi j/N|<pi/N`. For the sector `j=0` let `G(theta)=int_{-pi/N}^theta g`. So `G(+-pi/N)=0` and `|G|<=C/N`.
In the box `Q={s0-1/N<s<s0, |theta|<pi/N}` put `chi(s)=1+N(s-s0)` and let `tau` be the field with components `tau_s = chi(s) g(theta)`, `tau_theta = -N G(theta)`. It is divergence free,
`tau_theta=0` on the lateral sides, `tau_s=0` on `s=s0-1/N`, `tau_s=g` on `s=s0`, and `|tau|<=C`.
At `s=s1=log r1` do the same on the room side. The spokes deliver `(m2-m1)(1-beta)/beta` per unit of `theta` through the gates by (1.1) and (1.2). The profile in the rooms takes `m2-m1` on the whole inner side. So use
`g1=(m2-m1)((1-beta)/beta 1_gate - 1)`, which has mean zero over `|theta|<(1-beta)pi/N`, and the box `Q'={s1<s<s1+1/N, |theta|<(1-beta)pi/N}` with the cutoff `1-N(s-s1)` (then `tau_theta=+N G_1`).
Repeat this in all sectors and let `tau` be zero elsewhere. Put `sigma=grad v+tau`. Integrate by parts in each piece. The normal components match on the gates, and they vanish on the walls, on the radial sides and on `r=r2`. Hence

(1.4) `int sigma . grad phi = int phi dA - 2 pi phi(0)` for all `phi` in `C^1` up to the boundary.

The boxes have total `(s,theta)`-area at most `C/N`. So `int |tau|^2 <= C/N`.

*Step 2, energy.* Let `w=u-v`. It is in `H^1(Omega_N)` because `v-log|z|` is Lipschitz. Subtract (1.4) from (0.2): `int grad w . grad phi = int tau . grad phi`. By density `phi=w` is allowed. So `int|grad w|^2 <= int|tau|^2 <= C/N`.
By rotation invariance

(1.5) the energy of `w` in one sector is at most `C/N^2`.

*Step 3, `w` is small.* Normalise the additive constant of `u` so that `w` has mean `0` (for `ds dtheta`) over the ring `{s0-1/N<s<s0}`. By rotation invariance the mean over each box `Q` is `0`.
The boxes `Q` and `Q'` with their gates are, for all `N`, scaled copies of fixed rectangles with fixed segments on one side. The scale-invariant Poincare and trace inequalities on them say that the mean of `w` over `Q` (or `Q'`),
over the gate, and over the full side that contains the gate differ by at most `C||grad w||_{L^2(box)} <= C/N`.
Let `W(s)` be the mean of `w` over the cross section of a spoke or room at `s`. The width is comparable to `1/N`. So by Cauchy-Schwarz and (1.5) `|W(s)-W(s')| <= (C N)^{1/2} ||grad w||_{L^2(sector)} <= C N^{-1/2}`.
Go from the box `Q` through the gate, along the spoke, through the second gate, and along the room. This gives `|W|<=C N^{-1/2}` everywhere outside the hub. The one-dimensional Poincare inequality on cross sections gives
`int |w-W|^2 ds dtheta <= C N^{-2} int|grad w|^2`. So `int_{r>r0} w^2 dA -> 0`.
In the hub, the circle means `w^(s)` satisfy `|w^(s)-w^(s')| <= |s-s'|^{1/2} ||grad w||`. So `|w^(s0)| <= C/N`, since the ring has thickness `1/N` and mean `0`. The Poincare inequality with a boundary mean on the
fixed disk `{r<r0}` gives `int_hub w^2 dA <= C(||grad w||^2+w^(s0)^2) -> 0`. Altogether

(1.6) `int_{Omega_N} w^2 dA -> 0` as `N->infinity`.

*Step 4, uniform integrability.* For `k>0` let `X_k=exp(min(u,k))`. The function `phi=X_k^2` is bounded, lies in `H^1`, is Lipschitz near `0`, and `phi(0)=0`. Moreover `grad u . grad phi = 2|grad X_k|^2`. So (0.2) gives

(1.7) `int|grad X_k|^2 dx dy = (1/2) B_k`, `B_k := int X_k^2 dA`.

(For smooth cells and without truncation this is identity (3.3.11) of arXiv:2611.09697 with exponent 2.) Let `Y=X_k/B_k^{1/2}`, so `int Y^2 dA=1` and `int|grad Y|^2=1/2`. We claim `int Y^4 dA<=C`, uniformly in `N` and `k`.
On the hub this is the Sobolev embedding `H^1 -> L^4` on a fixed disk. A spoke is a rectangle of fixed length and of width `2 pi beta/N` in `(s,theta)`. By rotation invariance `Y` has squared `H^1` norm at most `C/N` there. Reflect `Y` evenly and repeatedly in
`theta` until the copies cover a rectangle of width `1`. At most `C N` copies are needed. The extension has a bounded `H^1` norm on a fixed rectangle, so its `L^4` norm is bounded. The rectangle contains at least `N/C` full copies, so
`int Y^4 <= C/N` on one spoke. The rooms are treated in the same way. Sum over the `N` sectors.

*Step 5, conclusion.* Fix `t>0` and let `E={|w|>t}`. By (1.6) the area `|E|` tends to `0`. By Step 4 and Cauchy-Schwarz `int_E X_k^2 dA <= C B_k |E|^{1/2}`. On the complement `X_k <= e^u <= e^{t+v}`. Hence
`B_k(1-C|E|^{1/2}) <= e^{2t} I_2`. Let `k->infinity`: `limsup_N int e^{2u}dA <= e^{2t} I_2`. Also `int e^u dA >= e^{-t}(I_1 - |E| max e^v)`, so `liminf_N int e^u dA >= e^{-t} I_1`. Insert this in (0.3) and let `t->0`. QED

**Proposition 2.** `L(m0,m1,beta) <= 16/m1^4 + m0 + beta m1`.

*Proof.* Use the scale `V=e^{v-v(r2)}`, so `0<=V<=1`. By (0.3) with `v` in place of `u`, `2 pi L <= int (V-1)^2 dA`. The hub and the spokes have area `2 pi(m0+beta(m1-m0))` and the integrand is at most `1` there.
In the rooms (1.2) and (0.1) give `v(r2)-v(r) <= (m2-m1) int_{m1}^{m2} dm/(m(m+2)) <= (m2-m1)^2/m1^2`. By (1.1) `m2-m1 <= 1/(1-beta) <= 2`. So `1-V <= 4/m1^2` in the rooms, whose area is at most `2 pi`. QED

Given `eps`, take first `m1` with `16/m1^4<=eps/3`, then `m0<=eps/3` and `beta<=eps/(3 m1)`, both small enough for the hypotheses of Section 1. Then `L<=eps`. With Proposition 1 this proves:

**Corollary 3.** For every `eps>0` there is a Lipschitz Jordan domain `Omega_N` as above with `R(Omega_N,0)<2 eps`.

## 2. Passage to smooth domains

**Lemma 4.** Let `Omega` be a Lipschitz Jordan domain with closure in `D`, `0` in `Omega`, area `2 pi`, and solution `u`. Let `Omega_k` be Lipschitz Jordan domains that converge to `Omega` in this sense: finitely many fixed coordinate cylinders cover all the
boundaries, in each cylinder `Omega` and `Omega_k` are the regions on one side of graphs of functions with one common Lipschitz constant, and these functions converge uniformly. Let `c_k->0` be numbers with
`area(Omega_k) = 2 pi + c_k length(boundary of Omega_k)`. Let `u_k` solve `Delta u_k = 2 pi delta_0 - rho` in `Omega_k`, `d_n u_k=-c_k` on the boundary. Then, after adding suitable constants to `u_k`, for every `C>0`
`int_{Omega_k}(C e^{u_k}-1)^2 dA -> int_Omega (C e^u-1)^2 dA`.

*Proof.* Let `kappa` be a smooth cutoff, equal to `1` near `0`, with support in a small ball. Put `S=kappa log|z|`, so `Delta S=2 pi delta_0+zeta` with `zeta` smooth and compactly supported away from `0`. Then `h_k=u_k-S` satisfies

(2.1) `int_{Omega_k} grad h_k . grad phi = int_{Omega_k} phi dA + int zeta phi dx dy - c_k int_{boundary of Omega_k} phi`.

*Uniform extension and traces.* We need operators `E_k: H^1(Omega_k)->H^1(R^2)` with a common bound, whose values are supported in one fixed ball, and a common bound for the trace on the boundary of `Omega_k`.
For one Lipschitz domain this is the classical theorem of Calderon and Stein (see J. Weber, Introduction to Sobolev Spaces, Theorem 5.2.1). We give the short argument, because we need that the bounds do not depend on `k`.
By assumption, and after passing to smaller cylinders, there are finitely many fixed open rectangles `T_i`, in rotated coordinates `T_i={|x|<a_i,|y|<b_i}`, such that `Omega_k` in `T_i` is `{y>psi_{k,i}(x)}` with `|psi_{k,i}|<b_i/4` and Lipschitz constant at most `M`.
There are also fixed smooth functions `chi_0,chi_1,...,chi_l` with sum `1` on a neighbourhood of the closure of `Omega`, with `chi_0` supported in a compact subset of `Omega` and `chi_i` supported in a compact part of `{|x|<a_i,|y|<b_i/2}`. Take `k` so large that the closure of `Omega_k` lies in this neighbourhood and the support of `chi_0` lies in `Omega_k`.
For `f` in `H^1(Omega_k)` extend `chi_i f` by even reflection across the graph, `(x,y) -> (x,2psi_{k,i}(x)-y)` for `y<psi_{k,i}(x)`. The support of the reflected function stays in `T_i`, because `|2psi_{k,i}-y|<b_i` for `|y|<b_i/2`. The reflection is a bi-Lipschitz map with constant depending only on `M` and with Jacobian `-1`. So the extension has `H^1` norm at most `C(M)||chi_i f||`. Add
`chi_0 f`, extended by `0`. The sum is `E_k f`, and its norm is at most `C||f||` with `C` depending on `M` and the `chi_i` only. For the trace, `|chi_i f|^2(x,psi_{k,i}(x)) <= 2 int |chi_i f||d_y(chi_i f)| dy`, and `ds<=(1+M^2)^{1/2}dx`. Integrate in `x` and sum over `i`.
Fix a ball `b` in `Omega` that lies in all `Omega_k`, and normalise `h_k` to have mean `0` on `b`.
*Uniform Poincare inequality:* `||h||_{L^2(Omega_k)}<=C||grad h||_{L^2(Omega_k)}` for all `h` in `H^1(Omega_k)` with mean `0` on `b`. If not, there are `h^k` with `L^2` norm `1`, gradients tending to `0`, and mean `0` on `b`. A subsequence of `E_k h^k` converges weakly in `H^1`
and strongly in `L^2` to some `g`. On `Omega` the gradient of `g` is `0`, since every compact part of `Omega` lies in `Omega_k` for large `k`. So `g=0` on `Omega`. But the area of the symmetric difference of `Omega_k` and `Omega` tends to `0`, so `1=int_{Omega_k}|E_k h^k|^2 -> int_Omega g^2=0`, a contradiction.
Now (2.1) with `phi=h_k` shows that `g_k=E_k h_k` is bounded in `H^1(R^2)`. Take a subsequence that converges weakly in `H^1`, strongly in `L^2` and almost everywhere to `g`. For `phi` in `C^1(R^2)` pass to the limit in (2.1). The left side converges because `1_{Omega_k}grad phi`
converges strongly in `L^2`. The boundary term tends to `0`. So `g` restricted to `Omega` solves the limit problem and has mean `0` on `b`. By uniqueness it is `u-S` for the right constant in `u`, and the whole sequence converges.
*Exponential integrals.* The `g_k` have support in a fixed ball of radius `q` and `||g_k||_{H^1}<=A`. Then `|g_k(z)| <= (1/2pi) int |grad g_k(y)|/|z-y| dy`. Young's inequality with `1/t=1/2+1/p` gives for `p>=2` `||g_k||_{L^p} <= C A || |z|^{-1} 1_{|z|<2q} ||_{L^t} <= C' A p^{1/2}`, because
`2-t=4/(p+2)` and `int_{|z|<2q}|z|^{-t}=2pi(2q)^{2-t}/(2-t)`. So `sum_p j^p||g_k||_{L^p}^p/p!` converges for each `j`, uniformly in `k`. Hence `int e^{j|g_k|}` over a fixed ball is bounded for each `j`, uniformly in `k` (this is the Trudinger inequality in a weak form).
So `|z|^j e^{j h_k}` for `j=1,2` (and `e^{jS}` in place of `|z|^j` away from `0`) are uniformly integrable on `Omega_k`, and Vitali's theorem gives the convergence of the integrals. QED

**Proof of Theorem 1.** Take `Omega_N` from Corollary 3. Its boundary is smooth except at finitely many corners.
Near a corner `p` the boundary is, in rotated coordinates, a graph `y=psi(x)`, `|x|<2d`, with `psi` Lipschitz with a constant `M` and smooth for `x` different from `0`, where `x=0` is the corner. Let `eta` be a fixed smooth cutoff with `eta=1` for `|x|<d/2` and `eta=0` for `|x|>d`. Let `psi^k` be the mollification of `psi` on the scale `1/k`. Replace `psi` by the glued function
`psi_k=(1-eta)psi+eta psi^k`. It equals `psi` for `|x|>d`, so it joins the unchanged boundary smoothly. It is smooth everywhere, since `eta=1` near `0` and `psi` is smooth away from `0`. Moreover `|psi^k-psi|<=M/k`, so `psi_k->psi` uniformly, and the Lipschitz constant of `psi_k` is at most `M+sup|eta'|M/k<=2M` for large `k`.
Do this at all corners, with `d` so small that the pieces are disjoint. Use one fixed finite system of coordinate rectangles that contains these corner pieces. In it all domains `Omega_k` and `Omega_N` are given by graphs with one common Lipschitz constant.
Then add on one outer arc, away from the corners, a smooth bump
`t_k omega` with a fixed profile `omega` and numbers `t_k->0`, chosen so that the area is exactly `2 pi`. This is possible because the area defect tends to `0` and the area depends continuously and strictly monotonically on `t_k`. The bumps tend to `0` with all derivatives, so the common Lipschitz bound remains. This gives `C^infinity` Jordan domains `Omega_k` that converge to `Omega_N` as in Lemma 4, with `c_k=0`. So `R(Omega_k,0) -> R(Omega_N,0) < 2 eps`. QED

## 3. Basins

**Lemma 5.** Let `G` be a Jordan domain with closure in `D`, `0` in `G`, whose boundary is piecewise `C^1` with nonzero corner angles different from `2 pi`. Let `F` be holomorphic near the closure of `G`, with a simple zero at `0` and no other zero in the closure. Let `U=log((1-|z|^2)|F|)`. Assume `d_n U<0`
on the closed smooth arcs of the boundary, for the outward normal of `G` (at a corner, for both one-sided normals). Let `B` be the set that consists of `0` and of all points of `G` whose trajectory for `-grad U` stays in `G` and tends to `0`. Then
1. `B` is open, simply connected, and has area `2 pi`,
2. `U` satisfies (0.2) on `B`,
3. `2 pi R(B,0) <= int_G (C e^U-1)^2 dA` for every `C>0`.

If `F` is holomorphic in all of `D`, then `B` is the full basin of `0` in `D`.

*Proof.* `log|F|` is harmonic away from `0` and `Delta log(1-|z|^2)=-rho`. So `Delta U=2 pi delta_0-rho`, and `U=log|z|+` smooth near `0`. Fix `q>0` with `D_q={|z|<q}` compactly inside `G`, with `d_r U>0` for `0<|z|<=q`, and with area below `2 pi`. Let `Z=rho^{-1}grad U`, with the
flow `Phi_t`. This is the gradient for the curvature `-1` metric. It has the same trajectories as `grad U`.
Trajectories of `Z` that start in the closure of `D_q` without `0` stay in `G` for all `t>=0`: on the boundary of `G` the field points strictly into `G`, also at corners, and `Z` is bounded and smooth on the closure of `G` minus `D_q`. Trajectories do not return to the closure of `D_q` after they leave it, since `d_r U>0` on its boundary.
Let `gamma=boundary of D_q` and `B_T = D_q` together with all `Phi_t(gamma)`, `0<=t<=T`. The map `(t,p)->Phi_t(p)` on `[0,T] x gamma` is injective (if `Phi_t(p)=Phi_{t'}(p')` with `t>=t'`, then `Phi_{t-t'}(p)=p'` lies on `gamma`, so `t=t'` and `p=p'`). It is an immersion, because `Z` is transverse to `gamma`
and the flow keeps this. So its image is a closed annulus bounded by `gamma` and the smooth Jordan curve `gamma_T=Phi_T(gamma)`. Hence `B_T` is the closed region inside `gamma_T`, and `Z` points out of it along `gamma_T`, so `d_n U>0` on `gamma_T`.
A point of `G` other than `0` is in `B` if and only if its backward trajectory reaches the closure of `D_q`. So `B` is the increasing union of the interiors of the `B_T`. It is open and simply connected.
Let `A(T)` be the area of `B_T`. The outward normal speed of `gamma_T` is `rho^{-1}d_n U`, so `A'(T)=int_{gamma_T} d_n U ds`. The divergence theorem on `B_T` gives

(3.1) `int_{gamma_T} d_n U ds = 2 pi - A(T)`.

So `A'=2 pi-A` and `A(T)=2 pi-(2 pi-A(0))e^{-T} -> 2 pi`. This is item 1. For item 2 let first `phi` be bounded, smooth in `B` minus `0`, Lipschitz near `0`, and in `H^1(B)`. Then
`int_{B_T} grad U . grad phi = int_{B_T} phi dA - 2 pi phi(0) + int_{gamma_T} phi d_n U ds`. The last term is at most `sup|phi| (2 pi-A(T)) -> 0` in absolute value, because `d_n U>0` on `gamma_T`. Since `grad U` is bounded on `B` minus `D_q`, let `T->infinity`. Let now `phi` in `H^1(B)` be bounded and Lipschitz near `0`,
and let `kappa` be a smooth cutoff, equal to `1` near `0`, with small support. For the compactly supported Lipschitz function `kappa phi` the identity is classical. The function `(1-kappa)phi` vanishes near `0`. It is the limit in `H^1(B)` of bounded smooth functions that vanish near `0` (Meyers and Serrin), and
`grad U` is bounded where they do not vanish. Item 3 is (0.3) together with `B` contained in `G` and an integrand that is nonnegative.
If `F` is holomorphic in `D`, let `p` in `D` have a trajectory of `-grad U` that tends to `0`. If this trajectory were not contained in `G`, it would enter `G` through the boundary for good at some time. But `-grad U` points strictly out of `G` there, a contradiction. QED

(The area law is the one used for zeros of entire functions by Nazarov, Sodin and Volberg, math/0510654, Section 8.)

**Proof of Theorem 2.** By Theorem 1 there are a smooth Jordan domain `Omega` of area `2 pi` and `C>0` with `int_Omega (C e^u-1)^2 dA < 2 pi eps`. Let `Omega_k={dist(z,Omega)<1/k}`. For large `k` these are `C^infinity` Jordan domains that converge to `Omega` as in Lemma 4, and
`c_k=(area(Omega_k)-2 pi)/length` is positive and tends to `0`. By Lemma 4 we can fix `k` with `int_{Omega_k}(C e^{u_k}-1)^2 dA < 2 pi eps`. By elliptic regularity `u_k` is `C^infinity` up to the boundary, away from `0`, and `d_n u_k=-c_k<0`.
The function `u_k-log|z|-log(1-|z|^2)` is harmonic in `Omega_k`, which is simply connected. So it is `Re H` with `H` holomorphic in `Omega_k` and `C^infinity` up to the boundary. By Mergelyan's theorem there are polynomials `q_j` that converge uniformly to `(e^H)'` on the closure of `Omega_k`.
Let `P_j(z)=e^{H(0)}+int_0^z q_j`. Two points of the closure of a smooth Jordan domain can be joined in it by a path of bounded length. So `P_j->e^H` and `P_j'->(e^H)'` uniformly on the closure. For large `j` the polynomial `P_j` has no zero there, and `F_j=zP_j` satisfies: `log((1-|z|^2)|F_j|)-u_k` and its gradient
tend to `0` uniformly on the closure of `Omega_k`. So for large `j` the hypotheses of Lemma 5 hold with `G=Omega_k`, and `int_{Omega_k}(C(1-|z|^2)|F_j|-1)^2 dA<2 pi eps`. Lemma 5 gives the theorem. QED

## 4. The disk is not a local minimiser in area distance

For `mu>=0` let `X_mu(m)=x^{1+mu}(1-x^2)` with `x=(m/(m+2))^{1/2}`, `J_p(mu)=int_mu^{1+mu} X_mu(m)^p dm`, and `g(mu)=1-J_1(mu)^2/J_2(mu)`.

**Step 1.** `g(0)=rho_*`. Indeed `1-x^2=2/(m+2)`, so `J_2(0)=int_0^1 4m/(m+2)^3 dm=1/9`. With `dm=4x dx/(1-x^2)^2` one gets `J_1(0)=int_0^{1/sqrt3} 4x^2/(1-x^2) dx = 4(arctanh(1/sqrt3)-1/sqrt3)`. So `J_1(0)^2/J_2(0)=144(arctanh(1/sqrt3)-1/sqrt3)^2`.

**Step 2.** `g` has a right derivative at `0`, and `g'(0)<-0.886`. We have `X_mu^p=X_0^p x^{p mu}`. The functions `X_0^p log x` and `X_0^p log^2 x` are bounded, and `X_mu(m)<=m^{1/2}`. So
`J_p(mu)-J_p(0) = mu X_0(1)^p + p mu L_p + O(mu^{3/2})` with `L_p=int_0^1 X_0^p log x dm`. Here `X_0(1)=2/(3 sqrt3)`,

`L_2 = int_0^{1/sqrt3} 4x^3 log x dx = -(log 3)/18-1/36`, and `L_1 = int_0^{1/sqrt3} 4x^2 log x/(1-x^2) dx = 4 sum_{k>=1} int_0^{1/sqrt3} x^{2k} log x dx`.

With `J_1'=X_0(1)+L_1` and `J_2'=X_0(1)^2+2L_2`, `g'(0)=-2J_1J_1'/J_2+J_1^2J_2'/J_2^2`. The checker encloses this number by interval arithmetic: `g'(0)` lies in `[-0.88604468,-0.88604463]`.

**Step 3.** Let `m1=mu` be fixed and let `m0->0`, `beta->0` in (1.3). By (1.1) `m2->1+mu`. In the rooms `V=e^{v-v(r2)}` satisfies `d log V/ds=m2-m`, and `d log X_mu/ds=(1+mu)-m`. So `V` converges uniformly to `X_mu(m)/X_mu(1+mu)` in the rooms. In the hub and the spokes `0<=V<=1` and the area tends to `0`.
Hence `L(m0,mu,beta)->g(mu)`.

**Proof of Theorem 4.** By Steps 1 and 2 choose `mu>0` with `g(mu)<rho_*` and `4 pi mu<eta/3`. By Step 3 choose `m0,beta` with `L(m0,mu,beta)<rho_*` and `4 pi(m2-1)<eta/2`. By Proposition 1 choose `N` with `R(Omega_N,0)<rho_*`. The disk `D_*` is `{m<1}`, and `Omega_N` lies in `{m<m2}`.
So the part of `Omega_N` outside `D_*` has area at most `2 pi(m2-1)`. Both sets have area `2 pi`, so the symmetric difference has area at most `4 pi(m2-1)<eta/2`. The smoothing in the proof of Theorem 1 changes the area by as little as we like and keeps `R<rho_*`. QED

This does not contradict Proposition 3.3.2 of arXiv:2611.09697. That result is about smooth graph perturbations of the rim with the pole fixed. The spokes and the hub are not of this type.

## 5. The explicit cell of Theorem 3

Put `n=12`, `zeta=-z^12`, `P=50^{-12}`, `Q=4^{-12}`. Up to a constant factor `f` is `z (zeta-P)(zeta-Q)^{-97/100}e^{-zeta}`, and

`U = s+log(1-e^{2s})+log|1-zeta/P|-(97/100)log|1-zeta/Q|-Re zeta`.

`U` is invariant under rotation by `2 pi/12` and under reflection in the rays `zeta>0` (the axes of the removed channels) and `zeta<0`. Let `phi` be the angle from an axis `zeta>0`, and `q=12 phi/pi`. A half sector is `0<=q<=1`, and `zeta=e^{12s}e^{i pi q}`.

**Certificate.** `certificate.json` holds 2595 points `(s,q)` with 9 decimals. They are the vertices of a polygonal line (straight in the coordinates `(s,phi)`) from the axis `q=0` to the axis `q=1`. The checker proves, with exact integers and outward-rounded intervals:
(a) the line is simple, starts on `q=0` at `s_t<log(1/50)`, ends on `q=1`, and has `0<q<1` in between,
(b) on each edge the derivative of `U` in the direction of the normal that points away from the side of the pole is negative,
(c) the integral bound (5.1) below.

The checker also tests with exact numbers that the first edge has constant `s` and the last edge has constant `s`.

By (a), the 24 images of the line under rotations and reflections form a Jordan curve. The first edge is perpendicular to the axis `q=0` and the last edge is perpendicular to the axis `q=1`, so no corner arises there. Let `G` be its interior. It contains `0`. The part `s>s_t` of the axis `q=0` lies outside `G`. All zeros of
`1+(50z)^12` and `1+(4z)^12` are on this part. So `f` is holomorphic near the closure of `G` (choose the branch of the power on this simply connected set) and `0` is its only zero there. By (b) Lemma 5 applies.

**The integral.** By (0.1) and symmetry `(1/2pi) int_G F dA = int int F dm dq` over the part `G'` of `G` in a half sector. With `C=e^{-29.575291}` the checker proves

(5.1) `R(B,0) <= int int_{G'} (C e^U-1)^2 dm dq <= 0.036895 < 0.037`.

It covers `G'` by columns `[s_i,s_{i+1}]` and, in each column with `s_i>s_t`, by `q_i<=q<=1`, where `q_i` is a lower bound for `q` on the polygonal line above the column. This is a cover: the points of the column with `0<q<q_i` form a connected set that does not meet the line and touches the axis `q=0` outside `G`. In each cell `U` is
enclosed by its value at the centre, its gradient there, and a bound for its second derivatives. With `W=s+i phi` the complex derivative of `sum a_k log(1-zeta/P_k)` is `n sum a_k z_k/(z_k-1)`, `z_k=zeta/P_k`, and its derivative is `-n^2 sum a_k z_k/(z_k-1)^2`. The metric term contributes `-4r^2/(1-r^2)^2`. For `s<-5.6` the checker proves
`0<C e^U<=2`, so the integrand is at most `1` there. The same bound for second derivatives is used in (b). QED

By Lemma 5 the domain `B` itself has area exactly `1/2`. No numerical area enters. A separate floating-point integration along the boundary streamline of `B` gives `R(B,0)=0.03301`.

## 6. What this does and does not show

- The inequality `R>=rho_*` is false for smooth Jordan domains and for gradient basins of polynomial one-forms. No positive lower bound that holds for every cell can replace `rho_*`.
- The bound `rho_H>=rho_*` for the hyperbolic discrepancy density is not disproved here. That quantity averages over many cells of one form. The results only show that it cannot be obtained cell by cell from a bound on the shape of single cells.
- Open: whether the inequality holds in a restricted class, for example for cells that are convex, or star-shaped about the zero. The wheels are neither.
- Theorem 3 does not state boundary regularity for its basin `B`. The smooth examples are those of Theorems 1 and 4.
