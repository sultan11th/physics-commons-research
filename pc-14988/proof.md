# Slow escape in every direct tract: proof

## 0. Statement and conventions

**Direct tract.** D is an unbounded domain in C with unbounded complement. f is holomorphic in D and continuous on the closure cl(D). For some
R > 0 we have |f| = R on the boundary of D and |f| > R in D. Nothing else is assumed. In particular f need not extend beyond cl(D), and there
is no condition on the boundary, on critical points or on growth.

**Theorem 1.** Let D be a direct tract of f and let a_n > 0 with a_n -> infinity. Then there is z in D such that f^n(z) is in D for all n >= 0,
f^n(z) -> infinity, and |f^n(z)| <= a_n for all sufficiently large n.

This answers Question 5.15 of the survey arXiv 2507.11370 with yes, for all direct tracts.

The main tool is new as far as we know.

**Theorem 2 (Schottky theorem for tracts).** There are absolute constants C_0, C_5 >= 1 with the following property. Let D be a nonempty open
subset of C, D not C, let f be holomorphic in D and continuous on cl(D), with |f| = R on the boundary of D and |f| > R in D. Let B = B(z_0, rho)
be a disc such that B(z_0, rho/4) contains a point outside D. Suppose that f omits two values w_1, w_2 on D cut with B, where

    |w_1| >= C_0 R   and   |w_2| >= (3/2) |w_1|.

Then |f(z)| <= C_5 |w_2| for all z in D cut with B(z_0, rho/4).

The number of holes of D in B and their sizes and shapes do not enter.

Conventions. B(c, r) is the open disc, cl is closure. log is the natural logarithm. "Hyperbolic" always refers to curvature -1. The disc
{|z| < 1} has the metric 2|dz|/(1-|z|^2), the punctured disc {0 < |z| < a} has |dz|/(|z| log(a/|z|)), and the upper half plane H has |dz|/Im z.
A larger domain has a smaller hyperbolic density (Schwarz-Pick).

## 1. The hyperbolic metric of the plane minus two points

Let lambda be complex with |lambda| >= 3/2. Put Omega = C minus {1, lambda}, let sigma be its hyperbolic density, and Lam = 1 + log|lambda| >= 1.
Let rho01 be the hyperbolic density of C minus {0, 1}.

**Lemma 1.** Let K = Gamma(1/4)^4/(4 pi^2) = 4.37687... Then rho01(w) >= 1/(K |w| (1 + |log|w||)) for all w other than 0, 1. Moreover

- (a) sigma(w) <= 6/Lam for |w| <= 1/4,
- (b) sigma(w) >= 1/(5 K Lam) for |w| <= 1,
- (c) sigma(w) >= 1/(8 K Lam |w|) for 1 <= |w| <= e|lambda|,
- (d) sigma(w) >= 1/(2 K |w| (3 + log|w/lambda|)) for |w| >= |lambda|. In particular sigma(w) >= 1/(8 K |w|) for |lambda| <= |w| <= e|lambda|.

(At the points 1 and lambda, where sigma is infinite, the lower bounds are read as true.)

*Proof.* The bound for rho01 is classical and not new here. Hempel (J. London Math. Soc. 20 (1979) 435-445) and Jenkins (Canad. J. Math. 33 (1981) 559-562)
proved the sharp inequality rho01(w) >= 1/(|w| (|log|w|| + K)) with equality only at w = -1. We take it from Kim, Ma and Ma (Ann. Acad. Sci. Fenn. Math. 40 (2015)
875-887), equations (1.2) and (1.3), where the curvature is also -1. As K >= 1, it implies the stated form.

The rest of this text uses only that some absolute constant K >= 1 exists, not its value. For the convenience of the reader here is a short proof of that weaker fact. The function u(w) = |w| rho01(w) (1 + |log|w||) is continuous and positive on C minus {0,1}. The map w -> 1/w is an
automorphism of C minus {0,1}, so |w| rho01(w), and hence u, is invariant under it. It is enough to bound the limits of u at 0 and at 1 from below.
Let l(tau) be the elliptic modular function, a universal covering of C minus {0,1} by H with l(tau) = 16 q + O(q^2), q = exp(pi i tau), as
Im tau -> infinity. For w = l(tau) we have rho01(w) = 1/(Im tau |l'(tau)|). As Im tau -> infinity, l/l' -> 1/(pi i), so
|w| rho01(w) = |l/l'|/Im tau is asymptotic to 1/(pi Im tau), and log(1/|w|) = pi Im tau - log 16 + o(1). Every w near 0 is of this form with Im tau
large. So u -> 1 at 0. By the automorphism w -> 1-w, rho01(w) -> infinity as w -> 1, so u -> infinity at 1. Hence inf u > 0.

Scaling. The map w -> (w-1)/(lambda-1) sends Omega to C minus {0,1}. Hence

    sigma(w) = rho01((w-1)/(lambda-1))/|lambda-1| >= 1/(K h(|w-1|)),   h(x) = x (1 + |log(x/|lambda-1|)|).

The function h is nondecreasing on (0, infinity): for x < |lambda-1| its derivative is log(|lambda-1|/x) >= 0, and for x > |lambda-1| it
is 2 + log(x/|lambda-1|) > 0. So sigma(w) >= 1/(K h(1+|w|)). Since |lambda| >= 3/2 we have |lambda|/3 <= |lambda-1| <= (5/3)|lambda|.

(b) For |w| <= 1, h(1+|w|) <= h(2) = 2(1 + |log(2/|lambda-1|)|). Here 2/|lambda-1| <= 6/|lambda| <= 4 and |lambda-1|/2 <= |lambda|. So
h(2) <= 2(1 + log 4 + log|lambda|) <= 5 Lam.

(c) For 1 <= |w| <= e|lambda|, h(1+|w|) <= h(2|w|) = 2|w|(1 + |log(2|w|/|lambda-1|)|). Here 2|w|/|lambda-1| <= 6e, and log(6e) < 2.8. Also
|lambda-1|/(2|w|) <= (5/6)|lambda| <= |lambda|. So h(2|w|) <= 2|w|(1 + 2.8 + log|lambda|) <= 8|w| Lam, because 2(3.8 + x) <= 8(1 + x) for x >= 0.

(d) For |w| >= |lambda| we have 2|w|/|lambda-1| >= 6/5 > 1 and 2|w|/|lambda-1| <= 6|w/lambda|. As log 6 < 2, h(2|w|) <= 2|w|(3 + log|w/lambda|).
For |w| <= e|lambda| the bracket is at most 4.

(a) Let |w| <= 1/4. If |lambda| < 4, then {|w| < 1} is contained in Omega, so sigma(w) <= 2/(1 - 1/16) < 2.14. Here Lam < 2.39, and 2.14 * 2.39 < 6.
If |lambda| >= 4, then |lambda-1| >= (3/4)|lambda| >= 3, and Omega contains the punctured disc {0 < |w-1| < |lambda-1|}. As 3/4 <= |w-1| <= 5/4,
sigma(w) <= 1/(|w-1| log(|lambda-1|/|w-1|)) <= (4/3)/log(0.6|lambda|). With x = log|lambda| >= log 4 the ratio (1+x)/(x + log 0.6) is decreasing and is
at most 2.387/0.875 < 2.8. So sigma(w) <= (4/3)(2.8)/Lam < 6/Lam. QED

## 2. Set-up for Theorem 2

A translation and scaling in z, and replacing f by f/w_1 and R by R/|w_1|, reduce Theorem 2 to z_0 = 0, rho = 1, w_1 = 1, w_2 = lambda with
|lambda| >= 3/2. We have to show |f| <= C_5 |lambda| on D cut with B(0, 1/4). Let

    c_0 = 1/(836 K^2),   C_0 = 2/c_0.

Then R <= c_0/2. Fix R' with R < R' <= c_0 such that f' has no zero on Y = {z in D : |f(z)| = R'}. This excludes only countably many values of R'
unless f is constant on a component of D. That cannot happen: a component on which f is constant has a boundary point (D is not C), where |f| = R by
continuity, against |f| > R. Note R' <= c_0 < 1/4.

Put D' = {z in D : |f(z)| > R'}. By continuity of |f| on cl(D) and |f| = R < R' on the boundary of D, the set {z in D : |f(z)| >= R'} is closed in C. So Y is
closed in C and is a one-dimensional real analytic submanifold, and the boundary of D' is contained in Y. Near a point of Y, D' lies on exactly
one side of Y.

**Sign rule.** Orient Y so that D' lies on the left. Then arg f is strictly decreasing along Y. Indeed log|f| is harmonic near Y, its derivative in the
direction pointing out of D' is negative (f' has no zero on Y), and by the Cauchy-Riemann equations this derivative equals the derivative of arg f along Y.

For 0 < r < 1 let B_r = B(0, r), S_r its boundary circle, and G_r = D' cut with B_r. The closure of G_r is a compact subset of D cut with B(0,1), where f omits
1 and lambda. By Sard's theorem applied to |z| on Y, for almost every r the circle S_r meets Y transversally, in finitely many points. Call such r generic.
For generic r the closure of G_r is a compact surface with piecewise analytic boundary and corners. So G_r has finitely many components, and each
component G is bounded by finitely many disjoint Jordan curves, an outer one Gam_0 and inner ones Gam_1, ..., Gam_p (p >= 0).

**Inner curves lie in Y and in B_r.** If Gam_i (i >= 1) contained a point of S_r, then the connected set {|z| > r}, which is disjoint from cl(G) and has that point
in its closure, would lie in the bounded complementary component with boundary Gam_i. It is unbounded, a contradiction. So Gam_i lies in B_r, and
hence in Y.

Define for generic r

- A(r) = integral over G_r of sigma(f)^2 |f'|^2 dx dy (area with multiplicity),
- L(r) = integral over S_r cut with D' of sigma(f) |f'| |dz| (length of the image of the part of the circle in D'),
- m(r) = (1/(2 pi)) times the total variation of arg f along Y cut with B_r.

All are finite, because f(cl(G_r)) is a compact subset of Omega.

**Lifting.** Let pi : H -> Omega be a universal covering that is a local isometry. The disc E = {|w| < 1} is contained in Omega and is simply connected.
Let G be a component of G_r. The fundamental group of cl(G) is generated by loops freely homotopic to Gam_1, ..., Gam_p. The image f(Gam_i) lies in E, so it is
null-homotopic in Omega. Hence f restricted to cl(G) lifts to a continuous F : cl(G) -> H with pi o F = f, holomorphic in G. Near each boundary point of G,
f is holomorphic, so F extends holomorphically there. For i >= 1, F(Gam_i) is contained in one component of pi^{-1}(E), which pi maps homeomorphically to E.
Let U_i be the part of this component that lies over {|w| < R'}. Then F(Gam_i) is contained in the Jordan curve that bounds U_i. As arg f is strictly monotone
along Gam_i, F runs m_i >= 1 times around this curve, always in the same direction.

## 3. Area and length

**Lemma 2.** For generic r and every component G of G_r,

    area(G) + sum_i m_i area_H(U_i) <= length(Gam_0),

where area(G) is the part of A(r) over G and length(Gam_0) is the sigma-length of f along Gam_0.

*Proof.* On H with coordinate x+iy the area form is dx dy/y^2 = d(omega) with omega = dx/y, since d(dx/y) = -(1/y^2) dy^dx = dx^dy/y^2. The form omega has
norm at most 1 in the hyperbolic metric. By Stokes, with all curves Gam_j counterclockwise,

    area(G) = integral_{Gam_0} F*omega - sum_{i>=1} integral_{Gam_i} F*omega.

For i >= 1, G lies outside Gam_i, so the counterclockwise orientation has D' on the right. By the sign rule arg f increases along Gam_i. So F runs m_i
times counterclockwise around U_i (pi is conformal and orientation preserving), and integral_{Gam_i} F*omega = m_i area_H(U_i). Finally
integral_{Gam_0} F*omega <= length(Gam_0). QED

**Lemma 3.** For generic r, m(r) <= 11 K^2 A(r) + 2 K (Lam/R') L(r).

*Proof.* Let chi(w) = 1 for |w| <= |lambda|, chi(w) = 1 - log|w/lambda| for |lambda| <= |w| <= e|lambda|, and chi(w) = 0 for |w| >= e|lambda|. Put
eta = chi(w) d(arg w)/(2 pi) on {|w| >= R'}. This is a Lipschitz form, so Stokes applies to f*eta on the closure of G_r:

    integral_{G_r} f*(d eta) = integral_{S_r cut D'} f*eta + integral_{Y cut B_r} f*eta,

with the boundary oriented so that D' is on the left. By the sign rule and chi = 1 on |w| = R', the last integral is -m(r). Hence
m(r) <= integral_{S_r cut D'} |f*eta| + integral_{G_r} |f*(d eta)|.

Bound for eta. |eta| <= |dw|/(2 pi |w|), and eta = 0 for |w| >= e|lambda|. For R' <= |w| <= 1, Lemma 1(b) gives |eta| <= (5 K Lam/(2 pi R')) sigma|dw|. For
1 <= |w| <= e|lambda|, Lemma 1(c) gives |eta| <= (8 K Lam/(2 pi)) sigma|dw|. As R' < 1, both are at most 2 K (Lam/R') sigma|dw|.

Bound for d eta. d eta vanishes outside |lambda| < |w| < e|lambda|, and there its density is 1/(2 pi |w|^2). By Lemma 1(d) this is at most
(64 K^2/(2 pi)) sigma^2 <= 11 K^2 sigma^2. The two bounds prove the lemma. QED

**Lemma 4.** With C_2 = 154 K, A(r) <= C_2 L(r) for almost every r in (0,1).

*Proof.* Let r be generic. Sum Lemma 2 over the components G. The outer curves consist of arcs of S_r cut with D', of total length at most L(r), and of arcs
of Y cut with B_r. On |w| = R' we have sigma <= 6/Lam by Lemma 1(a), so the total length of the latter arcs is at most 2 pi m(r) R' * 6/Lam <= 38 R' m(r)/Lam. With
Lemma 3 and R' <= c_0 = 1/(836 K^2), Lam >= 1,

    A <= L + 38 (R'/Lam)(11 K^2 A + 2 K (Lam/R') L) <= L + (418 K^2 R') A + 76 K L <= (1 + 76 K) L + A/2.

So A <= 2(1 + 76 K) L <= 154 K L. QED

## 4. Proof of Theorem 2

In polar coordinates A(r) is the integral over (0, r) of A'(s) = integral_{S_s cut D'} sigma(f)^2|f'|^2 |dz|. It is locally absolutely continuous on (0,1). By
Cauchy-Schwarz L(r)^2 <= 2 pi r A'(r) for almost every r. With Lemma 4, A^2 <= 2 pi C_2^2 r A' almost everywhere. If A(1/2) > 0, integrate A'/A^2 >= 1/(2 pi C_2^2 r)
from 1/2 to r < 1 and let r -> 1. This gives 1/A(1/2) >= log 2/(2 pi C_2^2), so in all cases

    A(1/2) <= C_3 = 2 pi C_2^2/log 2.

Since A' has integral at most C_3 over (1/4, 1/2), the set of r in (1/4, 1/2) with A'(r) <= 5 C_3 has positive measure. So there is a generic r in (1/4, 1/2)
with L(r) <= C_4 = (5 pi C_3)^(1/2). Fix it.

Let z* be in D cut with B(0,1/4). If |f(z*)| <= R' there is nothing to prove, because R' < 1 < |lambda|. Otherwise z* lies in a component G of G_r. By the
maximum principle |f(z*)| <= max over the boundary of G of |f|. This maximum exceeds R', so it is attained at a point p of S_r cut with D'. We claim

    (*)  the sigma-distance in Omega from f(p) to {|w| <= R'} is at most C_4.

Case 1: the component of S_r cut with D' that contains p is not the whole circle. Then it is an open arc with an end point q on Y, and |f(q)| = R'. The
image of the arc from p to q has length at most L(r) <= C_4.

Case 2: S_r is contained in D'. Then a collar of S_r in B_r is connected, contained in G_r, and meets G, so it lies in G. Hence Gam_0 = S_r. By hypothesis there
is a point of B(0,1/4) outside D, so G is not B_r and there is at least one inner curve Gam_1. Let F be the lift on cl(G) and let P be the union of F(cl(G)) and
the sets cl(U_i), i >= 1. P is compact. We show that the boundary of P is contained in F(S_r). A point F(z) with z in G is interior, since F is open there.
Points of U_i are interior. Every point of the boundary of U_i is F(z) for some z in Gam_i. Near z the map F is a homeomorphism (f'(z) is not 0) that sends
Gam_i into the boundary of U_i and the side in G to the outside of cl(U_i), because |f| > R' in G. So a neighbourhood of F(z) is contained in F(cl(G)) united with
cl(U_i), and F(z) is interior. This proves the inclusion. The closed curve F(S_r) has length at most C_4 and passes through F(p). So it lies in the closed hyperbolic
disc Q of radius C_4 about F(p). The complement of Q in H is connected and unbounded and does not meet the boundary of P. If it met P it would be contained in P,
which is bounded. So P is contained in Q. In particular U_1 is contained in Q, and projecting by pi gives (*).

End of the proof. Suppose |f(p)| = |lambda| e^X with X > 0. A curve in Omega from f(p) to {|w| <= R'} contains a piece on which |w| takes all values from |lambda| to
|lambda|e^X while |w| >= |lambda|. By Lemma 1(d) its length is at least the integral from 0 to X of ds/(2K(3+s)) = (1/(2K)) log((3+X)/3). With (*),
X <= 3 exp(2 K C_4) (use lengths at most C_4 + epsilon and let epsilon -> 0). So |f(z*)| <= |f(p)| <= C_5 |lambda| with C_5 = exp(3 exp(2 K C_4)). QED

## 5. Reduction and growth

Now let D be a direct tract of f as in Theorem 1. Put v = log(|f|/R) in D and v = 0 outside D. This function is continuous and nonnegative on C, harmonic
in D and zero elsewhere, so it is subharmonic.

**Reduction.** v is not constant, so it is unbounded (a subharmonic function in C that is bounded above is constant). Choose R_1 > max(R, 1) such that f' has no zero on
{z in D : |f(z)| = R_1}. Let D_1 be a component of {z in D : |f| > R_1}. A boundary point of D_1 lies in D, since |f| = R < R_1 on the boundary of D, and there
|f| = R_1. D_1 is unbounded, since otherwise |f| <= R_1 in D_1 by the maximum principle. The complement of D_1 contains that of D, so it is unbounded. So D_1 is a direct
tract of f with constant R_1, and its boundary consists of analytic curves. An orbit in D_1 is an orbit in D, so nothing is lost. The analytic boundary is needed only for (F2)
below, and R >= 1 only for the inequalities log R >= 0 used in (F4) and for the nodes. So we may and do assume

    R >= 1 and the boundary of D consists of analytic curves.

**Notation.** For real t let Phi(t) = log R + max_{|z| = e^t} v(z). For a closed interval [x,y] let A[x,y] = {z : x <= log|z| <= y}. Let

    T = {log|z| : z not in D, z not 0}.

T is closed in R and unbounded above. If s is not in T, the circle |z| = e^s lies in D, and we put psi(s) = min_{|z| = e^s} log|f(z)|. Then log R < psi(s) <= Phi(s).

Facts:

- (F1) Phi is convex and nondecreasing, and log|f(z)| <= Phi(t) for z in D with |z| <= e^t (Hadamard's theorem and the maximum principle for v).
- (F2) Phi(t)/t -> infinity as t -> infinity. This is Theorem 2.1 of Bergweiler, Rippon and Stallard (arXiv 0704.2712), due to Fuchs.
  Their definition of a direct tract (Definition 2.1) asks for a boundary of piecewise smooth curves. The question does not. This is why the reduction above comes first: the tract to which
  their theorem is applied has an analytic boundary.
- (F3) Phi(t)/t is nondecreasing for large t. Indeed t Phi'(t) - Phi(t) (right derivative) is nondecreasing by convexity. If it were <= 0 for all t > 0,
  Phi(t)/t would be nonincreasing, against (F2). So it is positive from some point on. Hence Phi(s) >= (s/t) Phi(t) for s >= t large.
- (F4) If d > 0 and [s-d, s+d] does not meet T, then psi(s) >= exp(-2 pi/d) Phi(s). Proof: V(zeta) = v(exp zeta) is positive and harmonic in the strip
  |Re zeta - s| < d. Harnack's inequality in discs of radius d gives |grad log V| <= 2/d on Re zeta = s. Two points of the circle correspond to points
  on this line at distance at most pi. So min v >= exp(-2 pi/d) max v on the circle, and log R >= exp(-2 pi/d) log R as R >= 1.

## 6. Covering lemmas

All sets to which f is applied are compact subsets of cl(D). "E covers E'" means that f(E) contains E'.

**Lemma 5 (a circle in the tract).** Let s be outside T, let B(0, e^s) contain a point outside D, and let a < s with Phi(a) < psi(s). Then
cl(D) cut with A[a,s] covers A[Phi(a), psi(s)].

*Proof.* Let Phi(a) < log|w| < psi(s). Then |w| > R. Choose R'' with R < R'' < |w| and f' not 0 on Y'' = {z in D : |f| = R''}. On |z| = e^s we have
|f| > |w| > R''. So Y'' does not meet this circle, and Y'' cut with B(0,e^s) is a finite union of disjoint analytic Jordan curves. Let U = {z in D : |z| < e^s,
|f(z)| > R''}. It is bounded by the circle and by these curves. U is connected: a component of U whose closure does not meet the circle would have |f| = R'' on its whole
boundary, against the maximum principle, and near the circle U is a connected collar. So U is the part of the disc outside all these curves. There is at least one such curve, since B(0,e^s) contains a point outside D. The closure of U is a compact subset of D. The
argument principle for f - w and for f on U gives

    #{z in U : f(z) = w} = n_w - sum_j k_j(w),     0 = n_0 - sum_j k_j(0).

Here n_w and n_0 are the winding numbers of f along the circle about w and about 0, and k_j(w), k_j(0) are those along the j-th curve,
all curves counterclockwise. On the j-th curve |f| = R'' < |w|, so k_j(w) = 0. By the sign rule of Section 2, k_j(0) >= 1. (U lies outside each curve.) So n_0 >= 1. On the circle |f| > |w|, so n_w = n_0. Hence
f(z) = w has a solution z in D with |z| < e^s. By (F1), |z| > e^a. So w is covered. The image of a compact set is compact, so the closed annulus is covered too. QED

**Lemma 6 (an annulus in the tract).** Let x < s with [x,s] disjoint from T and Phi(x) < psi(s). Then A[x,s] covers A[Phi(x), psi(s)].

*Proof.* A[x,s] is a compact subset of D. By the open mapping theorem the boundary of f(A[x,s]) is contained in the image of the two boundary circles. There
log|f| <= Phi(x) or log|f| >= psi(s). So the connected set W = {Phi(x) < log|w| < psi(s)} does not meet the boundary of f(A[x,s]). By continuity of
|f| on a radius, f(A[x,s]) meets W. So it contains W, and by compactness its closure. QED

**Nodes.** Let t in T be so large that Phi(t) > log R (possible by (F2)). Put r = e^t and delta = r/100. Let z_m be a point with |z_m| = r and v(z_m) = Phi(t) - log R > 0. If the distance from z_m to the complement of D is
at most delta, put z_t = z_m. Otherwise move from z_m along the shorter arc of |z| = r to a point of the circle outside D (it exists as t is in T), and let z_t be
the first point whose distance to the complement is delta. On the way the distance is at least delta, so |grad log v| <= 2/delta by Harnack. The arc has length at most
pi r. So in both cases v(z_t) >= exp(-200 pi) v(z_m), and as log R >= 0,

    log|f(z_t)| >= 2 c_1 Phi(t),   c_1 = exp(-200 pi)/2,

and some point outside D has distance at most r/100 < r/40 from z_t. Put N_t = cl(D) cut with the closed disc of radius r/10 about z_t. All its points
satisfy 0.9 e^t <= |z| <= 1.1 e^t, so N_t is contained in A[t-1, t+1].

**Lemma 7.** There is t* such that for every t in T with t >= t*: if w_1, w_2 are not in f(N_t), |w_1| >= C_0 R and |w_2| >= (3/2)|w_1|, then log|w_2| > c_1 Phi(t).

*Proof.* Apply Theorem 2 with z_0 = z_t and rho = r/10. It gives 2 c_1 Phi(t) <= log|f(z_t)| <= log C_5 + log|w_2|. Take t* with c_1 Phi(t) > log C_5 for t >= t*. QED

We take t* so large that also e^(t*-1) >= C_0 R and c_1 Phi(t) >= t + 2 for t >= t*.

## 7. Holding an orbit back

**Lemma 8a (orbits).** Let E_0, E_1, ... be nonempty compact subsets of cl(D) cut with {|z| > R} and let E_n cover E_(n+1) for all n. Then there is z in D with f^n(z) in E_n cut with D for
all n >= 0.

*Proof.* K_n = {z in E_0 : f^j(z) in E_j for j <= n} is compact, nonempty (pull a point of E_n back step by step) and decreasing in n. Take z in the intersection.
Then |f(f^n(z))| = |f^(n+1)(z)| > R, and |f| = R on the boundary of D. So f^n(z) is in D. QED

A *chain* from E to E' is a finite sequence E = E_0, ..., E_k = E' (k >= 1) of compact subsets of cl(D), each covering the next. A *loop* at E is a chain from E to E.

**Lemma 8b (slow orbits).** Let E_0, E_1, ... be nonempty compact subsets of cl(D), each covering the next. Let k_1 < k_2 < ... and let Q_j be a loop at E_(k_j). Suppose all sets
lie in {|z| > R}, and min{|z| : z in E_n} -> infinity as n -> infinity, and the minimum of |z| over all sets of Q_j tends to infinity as j -> infinity. Then the conclusion of Theorem 1 holds for every
sequence a_n -> infinity.

*Proof.* Let M_j be the maximum of |z| over the sets E_i with k_j <= i <= k_(j+1) and the sets of Q_j and Q_(j+1). Choose n_1 < n_2 < ... with a_n >= M_j for n >= n_j. Follow E_0, E_1, ..., E_(k_1). Run
through Q_1 again and again until the time is at least n_1. Then follow E_(k_1), ..., E_(k_2), run through Q_2 until the time is at least n_2, and so on. Lemma 8a gives a
point z in D whose orbit stays in D and visits these sets in this order. From the time of leaving Q_j (at least n_j) to the time of leaving Q_(j+1) all sets are among those in the definition of M_j,
so |f^n(z)| <= M_j <= a_n. This holds for all j >= 1, so |f^n(z)| <= a_n for all n from the time of leaving Q_1 on. The minimum of |z| over the visited sets tends to infinity. QED

## 8. Proof of Theorem 1

Call t in T with t >= t* *stuck* if there is no chain from N_t to a node N_t' with t' in T and t' >= t+1 all of whose sets lie in {log|z| >= t-1}.

### Case 1: there is t_0 >= t* such that no t in T with t >= t_0 is stuck

We may take t_0 in T with t_0 - 1 > log R. There are t_0 < t_1 < t_2 < ... in T with t_(k+1) >= t_k + 1 and a chain from N_(t_k) to N_(t_(k+1)) in {log|z| >= t_k - 1}. Join these chains to one infinite sequence. Its minimum
modulus tends to infinity. For k >= 1 there is a loop at N_(t_k): suppose N_(t_k) covers neither N_(t_(k-1)) nor N_(t_k), and take w_1 in the first and w_2 in the
second set, both not in f(N_(t_k)). Then |w_1| >= C_0 R and |w_2|/|w_1| >= 0.9 e/1.1 > 3/2. By Lemma 7, c_1 Phi(t_k) < log|w_2| < t_k + 1, against the choice of t*. So N_(t_k) covers itself, which is a loop,
or it covers N_(t_(k-1)), and then the chain back to N_(t_k) closes a loop. All its sets lie in {log|z| >= t_(k-1) - 1}. Lemma 8b proves the theorem.

### Case 2: there are arbitrarily large stuck t

**Step 1: a long annulus.** Let X* >= 2500 be so large that Phi(s) >= 200 s and (F3) hold for s >= X*. Let t be a stuck point with t >= max(t*, X*), t - 1 > log R and
q = L/t >= 1024^3, where L = c_1 Phi(t). If T cut with [t+1, L-1] contained t', t'' with t'' >= t'+1, then N_t would cover neither N_t' nor N_t'' (t is stuck). As before this gives w_1, w_2
not in f(N_t) with |w_2| >= (3/2)|w_1| and log|w_2| <= L - 1 + log 1.1 < L, against Lemma 7. So T cut with [t+1, L-1] has diameter less than 1. (It may be empty.)

Let a = t q^(1/3), b = t q^(2/3) and consider the intervals [t+1, a-1], [a+1, b-1], [b+1, L-1]. In each the quotient of the end points is at least q^(1/3)/2 >= 512. They have
distance 2 from each other, so at most one of them meets T. By Lemma 7 at most one of the three annuli A[.,.] is not covered by N_t, because two missed points in different
annuli have quotient of moduli at least e^2. So for one of the intervals, call it [x_0, y_0], we have

    [x_0, y_0] is disjoint from T,  N_t covers A[x_0, y_0],  y_0 >= 512 x_0,  x_0 >= t+1.

**Step 2: the levels.** Put beta_0 = 8 x_0, alpha_0 = 64 x_0, and as long as [x_k, y_k] is disjoint from T,

    x_(k+1) = Phi(x_k) + 1,   y_(k+1) = psi(y_k - y_k^(1/2)) - 1,   beta_(k+1) = psi(beta_k),   alpha_(k+1) = Phi(alpha_k).

**Lemma 8.** Suppose [x_j, y_j] is disjoint from T for 0 <= j <= k. Then the levels with index at most k+1 are defined, and

    beta_j >= 4 x_j,  alpha_j >= 4 beta_j,  y_j >= 4 alpha_j   (0 <= j <= k+1),      beta_(j+1) >= 4 alpha_j   (0 <= j <= k).

*Proof.* Let eps_j = 10 x_j^(-1/2). As x_(j+1) >= 200 x_j, and x_0 >= 2500, the sum of all eps_j is at most (10/50)/(1 - 200^(-1/2)) < 1/4, so the product of all (1 - eps_j) is at least 3/4. We show that each of
the four quotients

    beta_j/x_j,   alpha_j/beta_j,   y_j/alpha_j,   beta_(j+1)/alpha_j

is multiplied by at least 1 - eps_j when j increases by 1. The first three start with 8, 8 and at least 8. For the fourth, (F4) with d = beta_0/2 gives
beta_1/alpha_0 >= (1/2) Phi(beta_0)/(8 beta_0) >= 200/16 > 8. So all quotients stay at least 6, which is more than claimed. We argue by induction, so the four inequalities hold at index j. Write x, y, alpha, beta
for the levels with index j, and note x^(1/2) >= 50, Phi(x) >= 200 x.

First quotient. [beta/2, 3 beta/2] is contained in [x, y], so (F4) with d = beta/2 >= x^(1/2) and (F3) give beta_(j+1) >= exp(-2 pi x^(-1/2)) (beta/x) Phi(x). Divide by x_(j+1) = Phi(x)(1 + 1/Phi(x)). As
exp(-2 pi u)(1 - 1/Phi(x)) >= 1 - 2 pi u - u^2 >= 1 - 10 u for u = x^(-1/2), the claim follows.

Second quotient. alpha_(j+1)/beta_(j+1) >= Phi(alpha)/Phi(beta) >= alpha/beta by psi <= Phi and (F3).

Third quotient. Put s = y - y^(1/2). Then s - y^(1/2) >= y/2 >= x, so (F4) applies at s with d = y^(1/2) >= x^(1/2). Also s >= alpha. With (F3), and u = x^(-1/2),
y_(j+1) >= exp(-2 pi u)(1 - u)(y/alpha) Phi(alpha) - 1. Divide by Phi(alpha) >= Phi(x) >= 200/u^2. The result is at least (y/alpha)(1 - 2 pi u - u - u^2) >= (y/alpha)(1 - 10 u).

Fourth quotient (for j+1 <= k). (F4) applies at beta_(j+1) with d = beta_(j+1)/2 >= x^(1/2), because [x_(j+1), y_(j+1)] is disjoint from T and the first three inequalities hold at index j+1. So
beta_(j+2)/alpha_(j+1) >= exp(-2 pi u) Phi(beta_(j+1))/Phi(alpha) >= (1 - 10u) beta_(j+1)/alpha. QED

**Step 3: all intervals [x_k, y_k] are disjoint from T.** Suppose this holds up to index k. Lemma 6 with x = x_k and s = y_k - y_k^(1/2) shows that A[x_k, y_k] covers A[Phi(x_k), psi(s)], which is
A[x_(k+1) - 1, y_(k+1) + 1]. If T contained a point t' of [x_(k+1), y_(k+1)], then N_t' would be contained in this annulus. So N_t, A[x_0,y_0], ..., A[x_k,y_k], N_t' would be a chain. Its sets lie in
{log|z| >= t-1} and t' >= x_(k+1) >= t+1. This contradicts that t is stuck. So [x_(k+1), y_(k+1)] is disjoint from T.

So the levels are defined for all k, and Lemma 8 holds for all indices. In particular x_k -> infinity.

**Step 4: the sequence.** Let W_k = cl(D) cut with A[alpha_k, beta_(k+1)] for k >= 0. The number beta_(k+1) lies in [x_(k+1), y_(k+1)], so it is outside T. B(0, exp(beta_(k+1))) contains a point outside D with modulus e^t.
And Phi(alpha_k) = alpha_(k+1) < beta_(k+2) = psi(beta_(k+1)). So Lemma 5 with a = alpha_k and s = beta_(k+1) shows that W_k covers A[alpha_(k+1), beta_(k+2)], which contains W_(k+1). So

    W_0, W_1, W_2, ... each cover the next,

all sets are nonempty (the circle at beta_(k+1) lies in W_k), and the minimum modulus tends to infinity.

**Step 5: the loops.** T is unbounded above and does not meet the intervals [x_k, y_k]. As x_k -> infinity, there are infinitely many k >= 2 for which T contains a point t' with y_k < t' < x_(k+1). Fix such k and t'. By Lemma 8,
alpha_k <= y_k/4 <= t' - 1 and beta_(k+1) >= 4 x_(k+1) >= t' + 1. So N_t' is contained in W_k. Suppose f(N_t') contained neither W_(k-2) nor W_(k-1). Take missed points w_1 in W_(k-2) and w_2 in W_(k-1). Then
log|w_1| <= beta_(k-1) and log|w_2| >= alpha_(k-1) >= 4 beta_(k-1), so |w_2| >= (3/2)|w_1|. Also |w_1| >= C_0 R, because log|w_1| >= alpha_(k-2) >= t*. Lemma 7 gives log|w_2| > c_1 Phi(t') >= t' + 2. But
log|w_2| <= beta_k <= y_k < t'. This is a contradiction. So N_t', and with it W_k, covers W_(k-1) or W_(k-2). Together with W_(k-2) -> W_(k-1) -> W_k this closes a loop at W_k, all of whose sets are among W_(k-2), W_(k-1), W_k.

Lemma 8b proves the theorem in Case 2. The two cases are exhaustive. QED

## 9. Remarks

1. What is used from the literature: standard facts (Schwarz-Pick, Harnack, Stokes, Sard, the argument principle, the
   elliptic modular function), the classical density bound in Lemma 1, for which a weaker form with proof is enough, and (F2).
2. The exception in Lemma 7 is needed. For f(z) = w_0 + exp z the tract omits w_0, so a node can miss one target.
3. Theorem 2 has no analogue with one omitted value, by the same example.
4. The constants are absolute but very large. No attempt was made to improve them.
5. The proof does not control the orbit from below. A two-sided statement (|f^n(z)| comparable to a_n) is not claimed here.
