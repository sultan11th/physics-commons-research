# Proof of the nodal-loop recursion for the right isosceles triangle

## 0. Statement

Let T be the open triangle 0 < y < x < π. Let m > n ≥ 1 be integers with gcd(m,n) = 1 and m+n odd, and let
φ(x,y) = sin(mx)sin(ny) − sin(nx)sin(my). I(m,n) is the number of components of the zero set of φ on the closed triangle that lie in T.
F(n,k,l) is the recursion of the problem (Eq. (2.3) of arXiv:1110.1521).

**Main Theorem.** Every such component is a simple closed curve, and I(m,n) = F(n,(m−n−1)/2,0) for all allowed (m,n).

**Theorem A (reduction).** I(m,n) depends only on r = m−n and n. Write I(m,n) = Λ(r,n) and r = 2k+1. Then

- (S0) Λ(1,n) = 0 and Λ(r,1) = 0.
- (S1) If 3 ≤ r < n, then Λ(r,n) = Λ(r,n−r) + k².
- (S2) If r > 2n, then Λ(r,n) = Λ(r−2n,n) + n(n−1)/2.
- (S3) If n < r < 2n, put g = r−n, c = 2n−r, k' = (c−1)/2 = n−k−1. Then
  Λ(r,n) = Λ(c,g) + (g−1)(g−2)/2 + (g−1)(c+1) + c + k'².

In terms of (m,n) the three right sides use the pairs (n, 2n−m), (m−2n, n) and (n, m−2n). (S2) is the relation
I(m+2n,n) − I(m,n) = (n²−n)/2, which arXiv:1404.5269, Eq. (4.2), reports as an observation.

Plan. The zero set is {f(x) = f(y)} for the circle valued map f = sin(mx)/sin(nx). Section 1 defines the loop number of such a map.
Section 2 proves three surgery lemmas. Section 3 finds the turning points of f and codes them by a rotation. Section 4 proves Theorem A.
Section 5 derives the recursion.

Conventions. S = R/Z is the circle. "Mod 1" is left out when it is clear. An arc is a set homeomorphic to an interval.

## 1. Zigzags and their loop number

**Definition.** A *zigzag* with N ≥ 1 laps is a continuous map f: [a,b] → S with a lift u: [a,b] → R and points a = t_0 < t_1 < … < t_N = b such
that u is strictly monotone on each *lap* [t_s,t_{s+1}], the direction alternates from lap to lap, and the N+1 values f(t_0),…,f(t_N) in S are
pairwise distinct. The points t_1,…,t_{N−1} are the (inner) *turning points*, each of type max or min (for u). t_0 and t_N are the *ends*.
The *length* of a lap is |u(t_{s+1}) − u(t_s)|. It is never an integer, because the two values are distinct in S.

Put X(f) = {(x,y): a ≤ y < x ≤ b, f(x) = f(y)}. A point (x,y) with y < x is in X(f) exactly when u(x) − u(y) is an integer.

**Lemma 1.** X(f) is a 1-manifold with boundary, and its boundary points are exactly its points with y = a or x = b.

*Proof.* Let (x,y) ∈ X(f). At most one of x, y is in {t_0,…,t_N}, because these points have distinct values and x ≠ y. If neither is, then u is a
local homeomorphism at both, and near (x,y) the set is the graph of a homeomorphism between intervals. If x is a turning point, then y is
not in {t_s}, u is a local homeomorphism at y, and near (x,y) the set is a graph of y as a continuous function of x, x in an open interval. The
same holds with x and y exchanged. If y = a, then x is not in {t_s} and near (x,a) the set is a graph of x as a function of y ∈ [a,a+ε). So
(x,a) is a boundary point. The case x = b is the same. ∎

**Definition.** The *loop number* c(f) is the number of components of X(f) that are homeomorphic to a circle. By Lemma 1 such a component has no
point with y = a or x = b. A circle contained in X(f) and without boundary points is open in X(f) (invariance of domain in dimension 1) and
compact, so it is a component.

**Lemma 2.** Let f and f* be zigzags with N laps, with points t_s and t*_s. Suppose h: S → S is a homeomorphism with h(f(t_s)) = f*(t*_s) for all
s, and for every s the laps number s of h∘f and of f* have the same direction and the same integer part of the length. Then c(f) = c(f*).
The integer part of the length of a lap is the same for f and for h∘f.

*Proof.* h has a lift H with H(z+1) = H(z) ± 1, strictly monotone. If a lap of f has length between the integers q and q+1, then so has its image
under H. This is the last statement. Let v be the lift of h∘f and u* a lift of f*. On lap s both v and u* are monotone, in the same
direction, with the same start and the same end mod 1, and with the same integer part of the length. So the lengths are equal and, after adding an
integer to u*, both map their laps homeomorphically onto the same interval. This gives an increasing homeomorphism g_s of the laps
with f*∘g_s = h∘f. The g_s fit together to an increasing homeomorphism g with f*∘g = h∘f. Then (x,y) → (g(x),g(y)) maps X(h∘f) = X(f)
homeomorphically onto X(f*). ∎

In particular c(−f) = c(f), so in proofs we may exchange max and min. The map (x,y) → (−y,−x) gives c(f∘ρ) = c(f) for the reversal ρ of the
interval.

## 2. Three surgery lemmas

For a lap of length D < 1 let A ⊂ S be the *open* arc that f runs through in the interior of this lap, and Ā its closure.

**Lemma 3 (cancellation of an inner lap).** Let f have N ≥ 3 laps and let [t_j,t_{j+1}], 1 ≤ j ≤ N−2, be a lap of length D < 1. Suppose every lap of
f has length at least D. Then there is a zigzag f' with N−2 laps, with the ends and turning points of f other than t_j, t_{j+1} and the same
values there. The laps j−1, j, j+1, of lengths L, D, L', are replaced by one lap of length L+L'−D, and all other laps are
unchanged. All laps of f' have length at least D. Moreover

c(f) = c(f') + #{ s : 1 ≤ s ≤ N−1, s ≠ j, j+1, f(t_s) ∈ A }.

*Proof.* Let t_j be a max (otherwise use −f). Put M = u(t_j) and μ = u(t_{j+1}) = M − D. Lap j−1 rises to M and has length ≥ D. Its start value is not
μ, since the values are distinct mod 1. So there is p ∈ (t_{j−1},t_j) with u(p) = μ. In the same way there is q ∈ (t_{j+1},t_{j+2}) with
u(q) = M. Let P = [p,q]. On P the lift u goes up from μ to M, down to μ, and up to M. Let u' = u outside P and let u' increase
homeomorphically from μ to M on P. This is the lift of f', and the statements on laps are clear (L+L'−D ≥ D).

*The set E.* Let J = [a,b] \ (p,q) and E = {z ∈ J : f(z) ∈ Ā}. This set is the same for f and f'. For z < p near p we have u(z) slightly
below μ, and since D < 1, f(z) ∉ Ā. So {p} is a component of E, and so is {q}. Let I be any other component of E. Then p,q ∉ I, and
u(I) ⊂ [μ,M]+ν for one integer ν. A point z of I which is not in {t_s} and has u(z) ∈ {μ,M}+ν is not isolated in E, so I is an interval
[α,β] with α < β. The values of f at t_s, s ≠ j,j+1, are not the end values of A. If I contains such a point t_s, then u(t_s) lies in the open interval
(μ,M)+ν. Each lap at t_s has length ≥ D, so u leaves [μ,M]+ν before the lap ends, or I has ended before that because J ends
at p or q. The second is impossible, as then p or q would be in I. So I contains at most one of the points t_s, and an end point of I that is not a or b
has u-value μ+ν or M+ν. This leaves three cases.

 (a) I contains no t_s. Then u maps I homeomorphically onto [μ,M]+ν.
 (b) I contains exactly one turning point t_s, inside. Then f(t_s) ∈ A and u(α) = u(β), equal to μ+ν (t_s is a max) or to M+ν (t_s is a min).
 (c) I contains the end a or b of the interval. Then its f-value is in A, u is monotone on I, and the other end point of I has u-value μ+ν or M+ν.

Conversely each t_s with s ≠ j,j+1 and f(t_s) ∈ A lies in exactly one such I.

*Splitting X(f).* Let Q = X(f) ∩ (P×P). For a component I ≠ {p},{q} of E let X_I be the set of points of X(f) with one coordinate in P and the other in I
(if I is left of p the coordinate in P is x, if I is right of q it is y). Let R be the set of points of X(f) with no coordinate in P. A
point of X(f) with exactly one coordinate in P has its other coordinate in E \ {p,q}. So X(f) is the disjoint union of Q, R and the
finitely many compact sets X_I. The same holds for f' with Q', X'_I and the same R.

*Q is one component of X(f) and is not a circle.* On P the lift u takes values in an interval of length D < 1, so Q = {(x,y) ∈ P² : x > y, u(x) = u(y)}. For
z ∈ [μ,M] let x_1(z) ≤ x_2(z) ≤ x_3(z) be the preimages in [p,t_j], [t_j,t_{j+1}], [t_{j+1},q]. They depend continuously on z. Q is the
union of {(x_2,x_1)(z) : z < M}, {(x_3,x_1)(z) : μ ≤ z ≤ M} and {(x_3,x_2)(z) : z > μ}. The first two meet only at z = μ, in the point (t_{j+1},p). The
last two meet only at z = M, in the point (q,t_j). So Q is an arc without its end points. Q is closed in X(f). It is also open: a
point of Q with a coordinate p or q is (t_{j+1},p) or (q,t_j), and since p and q are isolated in E no point of X(f) near it has a coordinate
outside P. So Q is a component of X(f). For f' we have Q' = ∅, because u' is injective on P with range of length < 1.

*The pieces X_I.* Write z for the coordinate in I and w for the coordinate in P. The points of X_I are the solutions of u(w) = u(z) − ν. Call a point
with w ∈ {p,q} a *port*. In the three cases:

 (a) z is a continuous function of w ∈ P. X_I is an arc from the port with w = p to the port with w = q. X'_I is an arc with the same two ports.
 (b) Let e = u(t_s) − ν ∈ (μ,M) and let t_s be a max. Then w runs over {w ∈ P : u(w) ≤ e} = [p,a_1] ∪ [b_1,b_2] with a_1 < t_j < b_1 < t_{j+1} < b_2,
 and z is one of two continuous functions of w (the two branches of u on I), which agree exactly when u(w) = e. Over [p,a_1] they agree only at a_1. This
 part is an arc between the two ports (p,α), (p,β) (coordinates in the order w,z). Over [b_1,b_2] they agree exactly at both ends. This part is a circle
 without ports. For f' the set {u' ≤ e} is one interval [p,a'], and X'_I is an arc between the same two ports. If t_s is a min, then
 {u ≥ e} = [a_1,a_2] ∪ [b_1,q] with t_j ∈ (a_1,a_2). The first part gives a circle and the second an arc between the ports (q,α), (q,β). X'_I is an
 arc between the same two ports.
 (c) Let e be the u-value at the end a or b, minus ν, and let the other end point of I have value μ+ν. Then z is one continuous function of
 w ∈ {u ≤ e} = [p,a_1] ∪ [b_1,b_2]. Over [p,a_1] we get an arc from the port with w = p to a boundary point of X(f). Over [b_1,b_2] we get an arc with both ends
 boundary points of X(f). X'_I is an arc from the same port to a boundary point. The case M+ν is the same with q in place of p.

*Comparison.* Remove from X(f) the component Q, the circle in every X_I of type (b), and the second arc in every X_I of type (c). All these are
unions of components (circles and arcs without ports, compact and at positive distance from R and from the rest of their X_I). What remains is R together with one
arc in every X_I. X(f') is R together with one arc X'_I for each I, with the same ports, and with one boundary point exactly when the arc in X_I has one. The ports are
the only points of these arcs in the closure of R. So the identity on R extends to a homeomorphism from what remains of X(f) onto X(f'). The removed
circles are in bijection with the t_s, 1 ≤ s ≤ N−1, s ≠ j,j+1, with f(t_s) ∈ A. The other removed components are not circles. ∎

**Lemma 4 (contraction of an end lap).** Let f have N ≥ 2 laps, let the first lap [t_0,t_1] have length D < 1, and suppose every lap has length
at least D. Let f' be the restriction of f to [t_1,t_N]. It is a zigzag with N−1 laps, and

c(f) = c(f') + #{ s : 2 ≤ s ≤ N−1, t_s of the type opposite to t_1, f(t_s) ∈ A }.

The same holds for the last lap, with t_1 replaced by t_{N−1}, 1 ≤ s ≤ N−2, and f' the restriction to [t_0,t_{N−1}].

*Proof.* By reversal it is enough to treat the first lap. Let t_1 be a min (otherwise use −f). Put M = u(t_0), μ = u(t_1) = M−D. As before there is
q ∈ (t_1,t_2) with u(q) = M. Clearly X(f') = X(f) ∩ {y ≥ t_1}. A circle component of X(f') has no point with y = t_1. It is a circle in X(f)
without boundary points of X(f), so it is a component of X(f). Hence c(f) − c(f') is the number of circle components of X(f) that contain a point with
y ≤ t_1. (A circle component of X(f) inside {y > t_1} is one of X(f').)

Let (x,y) be a point of X(f) with y ≤ t_1. Put P = [t_0,q]. Then f(x) = f(y) ∈ Ā.
If x ∈ P, the point is in Q = X(f) ∩ P². On P the lift goes down from M to μ and up to M. So Q consists of the points (x_2(z),x_1(z)), μ < z ≤ M, with
x_1 ∈ [t_0,t_1), x_2 ∈ (t_1,q]. This is a half open arc that starts at the boundary point (q,t_0). So its component is not a circle.
If x > q, let E = {x ∈ [q,t_N] : f(x) ∈ Ā}. As in Lemma 3, {q} is a component of E, and the component I = [α,β] of E with x ∈ I is of
type (a), (b) or (c) (now only the end t_N can occur in (c)). Let X_I be the set of points of X(f) with first coordinate in I and y ∈ P.

 (a) X_I is an arc, a graph over y ∈ P. It contains a boundary point with y = t_0. So its component is not a circle.
 (b) with t_s a max, e = u(t_s) − ν: here {y ∈ P : u(y) ≤ e} is an interval [b_1,b_2] with b_1 < t_1 < b_2, and X_I is a circle, as in Lemma 3. It contains
 points with y = t_1.
 (b) with t_s a min: {y ∈ P : u(y) ≥ e} = [t_0,a_1] ∪ [b_1,q] with a_1 < t_1 < b_1. Our point is over [t_0,a_1]. This part of X_I is an arc and contains
 boundary points with y = t_0. So its component is not a circle.
 (c) x is a continuous function of y on {u ≤ e} = [b_1,b_2] or on {u ≥ e} = [t_0,a_1] ∪ [b_1,q]. The part that contains our point is an arc with a
 boundary point x = t_N. So its component is not a circle.

So the circles to count are in bijection with the turning points t_s, s ≥ 2, that are maxima with f(t_s) ∈ A. ∎

**Lemma 5 (shortening).** Let f have N laps, all of length greater than 1. Let f° be a zigzag with lift u° and the same N, such that
u°(t_s) = u(t_s) − 1/2 if t_s is the upper end of its laps, and u°(t_s) = u(t_s) + 1/2 if it is the lower end (this includes s = 0 and s = N). So each lap gets
shorter by 1. Then c(f) = c(f°) + (number of pairs of inner turning points of opposite type). If N = 2k+1 this number is k².

*Proof.* f° is a zigzag, since its values at the t_s are f(t_s) + 1/2. We cut X(f) along the lines x = t_s and y = t_s. For j ≤ i let C_{ij} be the set of
(x,y), y < x, x in lap i, y in lap j (lap i is [t_i,t_{i+1}]). Use the coordinates α = u(x) ∈ [μ_i,M_i] and β = u(y) ∈ [μ_j,M_j]. Then X(f) ∩ C_{ij} is the union of
the segments α − β = ν, ν an integer, with α from max(μ_i, μ_j+ν) to min(M_i, M_j+ν).

*Corners.* A corner of the rectangle is a point (t_s,t_{s'}). If s ≠ s' it is not on an integer level. If s = s' it is on level 0 and is
not in X(f), since x > y there. This happens only for the corner (t_i,t_i) of C_{i,i−1}, where α and β are both maximal or both minimal, and for two corners of the diagonal cells.
In particular the levels M_i − μ_j and μ_i − M_j of the two *extreme corners* are not integers if i ≠ j.

*Segments for i ≠ j.* A segment of level ν has α-length
min(M_i−μ_i, M_j−μ_j, M_i−μ_j−ν, M_j−μ_i+ν). (1)
It is present (nondegenerate) if and only if this is positive. For f° the numbers μ go up by 1/2 and the numbers M go down by 1/2. So every number in (1) goes down by 1.
The segment of level ν is present for f° if and only if (1) is greater than 1. The first two numbers are greater than 1. The last two are not integers. So the
segments present for f and not for f° are exactly the one with the greatest level below M_i−μ_j (*top* segment) and the one with the smallest
level above μ_i−M_j (*bottom* segment). They are different, because the interval (μ_i−M_j, M_i−μ_j) has length greater than 2 and so contains at least two integers.
The lower end of a segment is on the side α = μ_i or on the side β = μ_j, according to which of μ_i, μ_j+ν is greater. The upper end is on α = M_i or
β = M_j, according to which of M_i, M_j+ν is smaller. The same comparisons hold for f°. So a segment present for both has its ends on the same sides. (Equality means that the
end is the corner (t_i,t_i), for both maps.)

*Segments in a diagonal cell.* Let i = j and let lap i be increasing with length ℓ > 1. C_ii is α > β, and the levels are ν = 1,2,…,⌊ℓ⌋. The segment has
α from μ_i+ν to M_i, β from μ_i to M_i−ν, and length ℓ−ν. For f° the levels are 1,…,⌊ℓ⌋−1. So exactly the segment ν = ⌊ℓ⌋ is lost. It cuts off the corner
(t_{i+1},t_i), and it joins the sides α = M_i and β = μ_i. If lap i is decreasing the same holds with levels −1,…,−⌊ℓ⌋, the corner (t_{i+1},t_i), and
the sides α = μ_i, β = M_i. All other segments keep the sides of their ends.

*Gluing.* On a side {x = t_s, y ∈ lap j} the level ν has at most one point, β = u(t_s) − ν. So the end of a segment is determined by its side and its
level. Two segments of neighbouring cells share an end if and only if they have the same level and end on the common side. An end which is on a side with x = t_s,
0 < s < N, is shared by the segments of the two cells at this side, because this point of X(f) is not a corner and lies in both closed cells. The same is true for
y = t_s. The same rules hold for f°. So X(f°) is obtained from X(f) by deleting segments and keeping the gluing of the others. (The shared ends of the others
are shared for both maps.)

*The deleted segments form full components.* A deleted segment belongs to exactly one extreme corner (t_s,t_{s'}), s > s'. The points t_s and t_{s'} are of opposite
kind (upper and lower end of their laps). For a top segment in C_{ij} the third number in (1) is less than 1 and is the smallest, so its ends are on α = M_i and on
β = μ_j, that is on x = t_s and on y = t_{s'}. For a bottom segment the ends are on α = μ_i and β = M_j, again x = t_s and y = t_{s'}. The cells around
the corner (t_s,t_{s'}) in y < x are C_{ij} with i ∈ {s−1,s}, j ∈ {s'−1,s'}, as far as these laps exist. They all satisfy j ≤ i, since s' ≤ s−1. For all of them
the deleted segment at this corner has the same level. If t_s is an upper end, it is the greatest integer below u(t_s) − u(t_{s'}). If t_s is a lower end, it is the smallest
integer above u(t_s) − u(t_{s'}). If t_s and t_{s'} are both inner turning points, the four segments are glued in a cycle, and
they form a circle. If t_s = t_N or t_{s'} = t_0, at most two cells exist and the segments form an arc with ends on x = t_N or y = t_0. In both cases the
deleted segments at the corner form one full component of X(f), and different corners give different components. So
c(f) − c(f°) is the number of pairs s > s' of inner turning points of opposite type. For N = 2k+1 there are 2k inner turning points, k of each type,
so the number is k². ∎

## 3. The map sin(mx)/sin(nx)

Let v(x) = sin(mx)/sin(nx) on [0,π], with values in R ∪ {∞}, v(0) = m/n and v(π) = −m/n (the limits, since (−1)^{m+n} = −1). Identify R ∪ {∞} with S by the increasing
odd homeomorphism θ(v) = arctan(v)/π mod 1, θ(0) = 0, θ(∞) = 1/2. Put f = θ∘v. Since (−1)^{m+n} = −1,
v(π−x) = −v(x). (2)

**Lemma 6.** If f is a zigzag, then every component of the zero set of φ that lies in T is a simple closed curve, and I(m,n) = c(f).

*Proof.* sin(mx) and sin(nx) have no common zero in (0,π), because gcd(m,n) = 1. For (x,y) ∈ T the equation φ = 0 says that the nonzero vectors
(sin mx, sin nx) and (sin my, sin ny) are parallel, that is f(x) = f(y). So the zero set in T is X(f) without its boundary points. φ is zero on
the boundary ∂T of the triangle. By the cell description in the proof of Lemma 5 (which for this purpose needs no condition on the length of laps) X(f) is a finite union of
segments, so it has finitely many components. By Lemma 1 a component of X(f) is a circle, or it is an arc. An arc component is a finite chain of
segments. Each of its two ends is an end of a segment that is not shared with another segment. By the gluing rules in that proof there are only two possibilities. The end is on x = π or y = 0, and then it is a boundary point of X(f). Or it is a corner on
an integer level, and then it is a point (t_s,t_s) of the diagonal with 0 < s < r. This happens only for the level 0 segment in the cell C_{s,s−1} of two neighbouring laps, which runs into the corner (t_s,t_s), because the segments in a diagonal cell have levels ν ≠ 0 and do
not meet the diagonal. The point (t_s,t_s) is not in X(f), but it is the limit of the component at this end. In both cases its closure meets ∂T, so in the closed triangle it is connected to ∂T. A circle
component has no point on ∂T. It is compact and open in X(f), so it is a component of the full zero set. So the components in T are exactly the circle components of X(f). ∎

Let W(x) = m cos(mx) sin(nx) − n sin(mx) cos(nx). Then v' = W/sin²(nx), W' = −(m²−n²) sin(mx) sin(nx), and the angle of the vector (sin nx, sin mx) has derivative
W/(sin²mx + sin²nx) in (0,π). So f moves up (in the direction of increasing v) where W > 0 and down where W < 0, also at the poles of v.
Let I_i = [iπ/m,(i+1)π/m], 0 ≤ i ≤ m−1. The poles of v are jπ/n, 1 ≤ j ≤ n−1. None is an end point of an I_i, and each I_i contains at most one, since 1/m < 1/n.

**Lemma 7.** (i) W < 0 on (0,π/m] and on [π−π/m,π). I_0 and I_{m−1} contain no pole. (ii) If I_i, 1 ≤ i ≤ m−2, contains a pole, W has no zero in I_i. (iii) If I_i, 1 ≤ i ≤ m−2,
contains no pole, then W has exactly one zero in I_i. It is in the interior, and W changes sign there. v is zero at both ends of I_i. The zero of W is a local max of v if v > 0 inside I_i
and a local min if v < 0 inside I_i.

*Proof.* (i) No pole is in I_0 as π/n > π/m. W(0) = 0 and W' < 0 on (0,π/m). By (2) v'(π−x) = v'(x), so W(π−x) = W(x), which gives the other interval.
At x = iπ/m, 1 ≤ i ≤ m−1, W = m(−1)^i sin(nx). Inside I_i the sign of sin(mx) is (−1)^i.
(iii) sin(nx) has one sign ε on I_i. W has the signs (−1)^i ε and (−1)^{i+1} ε at the two ends, and W' has constant sign inside. So W is strictly monotone with exactly one zero. The
rest is clear.
(ii) Let the pole be x_0, and let ε be the sign of sin(nx) left of x_0 in I_i. At the left end W has the sign η = (−1)^i ε. At the right end it has the sign (−1)^{i+1}(−ε) = η. At x_0,
W = −n sin(mx_0) cos(nx_0) has the sign −(−1)^i(−ε) = η, because sin(nx) goes from sign ε to −ε at x_0, so cos(nx_0) has sign −ε. W' has constant sign on each side of x_0. So W is monotone
between two values of sign η on each side, and it has no zero. ∎

**Lemma 8 (heights).** For each i let ρ_i be the residue of n(2i+1) mod 2m in (−m,m]. Then ρ_i ≠ m, and ρ_0 = n, ρ_{m−1} = −n. Interval I_i contains a pole if and only if |ρ_i| < n. For
1 ≤ i ≤ m−2 without a pole, n < |ρ_i| < m. Let x_i be the zero of W in I_i. Then 1 < |v(x_i)| < m/n, and |v(x_i)| = H(|ρ_i|) for a strictly decreasing function H on the integers d ≡ n (mod 2) with
n < d < m. Set H(n) = m/n. Then H is still strictly decreasing.

*Proof.* n(2i+1) ≡ n (mod 2) and 2m is even, so ρ_i ≡ n, and ρ_i ≠ m since m+n is odd. The centre of I_i is c_i = (2i+1)π/(2m), and n c_i/π = j + ρ_i/(2m) for an integer j. As |ρ_i|/(2m) < 1/2, the nearest point
of Zπ/n to c_i is jπ/n, at distance (π/n)|ρ_i|/(2m). This is less than half of the length of I_i if and only if |ρ_i| < n. It is equal to it if and only if an end point of I_i is in Zπ/n, which happens only
for i = 0 and i = m−1. Points 0 and π are not in I_i for 1 ≤ i ≤ m−2. This gives the statements on poles.

At x_i neither cosine is zero. If cos(nx_i) = 0, then W = 0 gives cos(mx_i) sin(nx_i) = 0, so cos(mx_i) = 0. Then x_i = (2a+1)π/(2n) = (2b+1)π/(2m), so m(2a+1) = n(2b+1). By coprimality m divides 2b+1
and n divides 2a+1, so m and n are both odd, a contradiction. If cos(mx_i) = 0, then sin(mx_i) cos(nx_i) = 0, so cos(nx_i) = 0 and we are in the first case. So W = 0 means
tan(mx_i)/m = tan(nx_i)/n. Call this number t. It is not 0, since sin(nx_i) ≠ 0. From sin² = tan²/(1+tan²),

v(x_i)² = (m²/n²)(1+n²t²)/(1+m²t²). (3)

This is strictly decreasing in |t|, with limits m²/n² at 0 and 1 at ∞. So 1 < |v(x_i)| < m/n, and |v(x_i)| is a strictly decreasing function of |tan(nx_i)|.

By (2) and ρ_{m−1−i} ≡ −ρ_i we may take ρ = ρ_i > 0. (The reflection keeps |v(x_i)| and |tan(nx_i)|.) So n < ρ < m. Write x = jπ/n + s. The left end of I_i is s = s_0 = π(ρ−n)/(2mn) > 0. For s ∈ (0,π/(2n)) let
A(s) = ms − arctan((m/n) tan(ns)). With τ = tan²(ns) we get A'(s) = m − m(1+τ)/(1+(m/n)²τ) > 0. So A increases strictly, from the limit 0 at s = 0 to the limit
mπ/(2n) − π/2 = π(m−n)/(2n) at s = π/(2n). Since 0 < m s_0 = π(ρ−n)/(2n) < π(m−n)/(2n), there is exactly one s = s(ρ) ∈ (0,π/(2n)) with A(s) = m s_0, and s(ρ) is strictly increasing in ρ. For this s we have
m(s−s_0) = arctan((m/n)tan(ns)) ∈ (0,π/2). So the point x = jπ/n + s is in I_i. At the left end of I_i mx is a multiple of π, so tan(mx) = tan(m(s−s_0)) = (m/n) tan(ns) = (m/n) tan(nx), that is W(x) = 0. By
Lemma 7 this x is x_i. So |tan(nx_i)| = tan(n s(ρ)) is strictly increasing in ρ, and |v(x_i)| is strictly decreasing in ρ. ∎

**Lemma 9 (rotation code).** Let r = m−n. The points t_0 = 0, t_r = π and the zeros t_1 < … < t_{r−1} of W make f a zigzag with r laps. For 0 < s < r let τ_s be the residue of −r+2ns mod 2r in (−r,r),
and let τ_0 = −r, τ_r = r. Then for 0 ≤ s ≤ r

- θ(v(t_s)) = (−1)^s η(|τ_s|) mod 1, for a strictly increasing function η from the odd integers in [1,r] to (1/4,1/2),
- the lap [t_s,t_{s+1}] goes down if s is even and up if s is odd, and it contains p_s = (2n+τ_s−τ_{s+1})/(2r) poles,
- its length is p_s + η(|τ_s|) + η(|τ_{s+1}|).

The numbers τ_1,…,τ_{r−1} are the r−1 odd integers in (−r,r), each once. Also τ_{r−s} = −τ_s. So each of the 2(r+1)/2 = r+1 pairs (sign, odd integer in [1,r]) occurs exactly once as ((−1)^s, |τ_s|), 0 ≤ s ≤ r.

*Proof.* First the numbers. r is odd and gcd(n,r) = 1. So −r+2ns is odd, and for 0 ≤ s < r these numbers are distinct mod 2r. They are the r odd classes mod 2r, and s = 0 gives the class of r. So for 0 < s < r the
τ_s run once through the odd integers in (−r,r). −r+2n(r−s) ≡ −(−r+2ns) mod 2r gives τ_{r−s} = −τ_s. As r is odd, s and r−s have different parity. So for each odd a in [1,r] the value |τ_s| = a occurs once with an even s and once with an odd s
(for a = r these are s = 0 and s = r).

Now the turning points. Put σ_i = ρ_i − m if ρ_i > 0 and σ_i = ρ_i + m if ρ_i ≤ 0. So σ_i ≡ n(2i+1) − m ≡ −r − 2ri (mod 2m), since 2n ≡ −2r. We have |σ_i| = m − |ρ_i|, so |ρ_i| ≥ n if and only if |σ_i| ≤ r. By Lemma 8, I_i is one of I_0,
I_{m−1} or contains a zero of W exactly when Y_i = −r−2ri has a residue mod 2m in [−r,r], and that residue is σ_i. Here Y_0 = −r, and for i ≥ 1 the residue −r does not occur, since ρ_i = n only for i = 0 (the ρ_i are distinct,
because m | n(i−i') forces i = i'). The Y_i go down in steps of 2r, which is the length of the half open window (−r,r]. So for each s ≥ 1 there is exactly one i = i_s > 0 with
Y_i ∈ (−r−2ms, r−2ms]. Since Y_{m−1} = r−2mr, the indices i ≤ m−1 correspond to s = 1,…,r, with i_r = m−1. Put i_0 = 0. For s ≥ 1 the residue is Y_{i_s} + 2ms ≡ −r+2ms ≡ −r+2ns (mod 2r), it is in (−r,r], and it is r for s = r. For
0 < s < r it is not r, because −r+2ns is not ≡ r. So the residue is τ_s. This also holds for s = 0. Hence there are r−1 zeros of W, t_s is in I_{i_s}, and from Y_{i_s} = τ_s − 2ms we get
i_{s+1} − i_s = (2m + τ_s − τ_{s+1})/(2r). Each of the i_{s+1}−i_s−1 intervals between contains exactly one pole, and I_{i_s}, I_{i_{s+1}} contain none. So p_s = (2m+τ_s−τ_{s+1})/(2r) − 1, which is the stated number.

By Lemma 7 W changes sign exactly at t_1,…,t_{r−1} and W < 0 near 0. So f goes down on lap 0, and the direction alternates. t_s is a min for odd s and a max for even s, 0 < s < r. By Lemma 7 (iii) v(t_s) has the sign (−1)^s. This is
also true for s = 0 and s = r, as v(0) = m/n, v(π) = −m/n. By Lemma 8 |v(t_s)| = H(|ρ_{i_s}|) = H(m−|τ_s|), and this is strictly increasing in |τ_s|, with values in (1,m/n]. Put η(a) = θ(H(m−a)) ∈ (1/4,1/2). By the first part the r+1 values at the t_s are
distinct. So f is a zigzag.
Lap s goes monotonically from (−1)^s η(|τ_s|) to −(−1)^s η(|τ_{s+1}|) and passes 1/2 (a pole of v) p_s times. Say s is even, so it goes down from η(|τ_s|) ∈ (0,1/2) and ends at a lift of −η(|τ_{s+1}|) ∈ (−1/2,0). A path that goes down from η(|τ_s|) to −η(|τ_{s+1}|) − q, q ≥ 0
an integer, passes the points −1/2, −3/2, …, exactly q of them. So q = p_s, and the length is as stated. The case of odd s is the same. ∎

## 4. Proof of Theorem A

**The model Z(r,n).** Let r ≥ 1 be odd, n ≥ 1, gcd(r,n) = 1. Define τ_s and p_s by the formulas of Lemma 9. The p_s are integers, since τ_{s+1} ≡ τ_s+2n (mod 2r), and p_s > −1, since τ_s − τ_{s+1} ≥ −2r. So p_s ≥ 0.
Let Z(r,n) be a zigzag with r laps, first lap down, values (−1)^s η(|τ_s|) and lap lengths p_s + η(|τ_s|) + η(|τ_{s+1}|), where η is any strictly increasing function from the odd integers in [1,r] to (0,1/2). The values are distinct, by the first part
of the proof of Lemma 9, which uses only r odd and gcd(n,r) = 1. For any two choices of η there is an increasing odd homeomorphism of S that fixes 0 and 1/2 and carries one set of values to the other. Lap s passes 1/2 exactly p_s times and passes 0 exactly p_s+1 times
for both choices. This homeomorphism therefore carries laps to laps of the same direction and length, and Lemma 2 shows that Λ(r,n) := c(Z(r,n)) does not depend on η. By Lemmas 6 and 9, I(m,n) = Λ(m−n,n).

From now on take η(a) = 1/4 + a/(8r). So η + η' ∈ (1/2,3/4], and a lap with p_s = 0 has length less than 1. A lap with p_s ≥ 1 has length greater than 1.

We also use the *wrap number*: define integers e_s by −r+2ns = τ_s + 2r e_s. Then e_0 = 0 and
p_s = e_{s+1} − e_s. (4)

**(S0).** If r = 1 there is one lap and u is strictly monotone. Each component of X(f) is a graph x = u^{−1}(u(y)+ν) over an interval of values y. So there is no circle and Λ(1,n) = 0. For n = 1 and r ≥ 3, (S2) below gives Λ(r,1) = Λ(r−2,1). So
Λ(r,1) = Λ(1,1) = 0.

**(S1).** Let 3 ≤ r < n. Then 2n + τ_s − τ_{s+1} ≥ 2n − 2r > 0, so all p_s ≥ 1, and all laps are longer than 1. For n−r in place of n the residues τ_s are the same and all p_s are smaller by 1. Shorten all laps by 1 (Lemma 5). The values become f(t_s) + 1/2, the directions are the
same, and the lap lengths are p_s − 1 + η + η'. Rotating S by 1/2 gives exactly the data of Z(r,n−r). By Lemma 2, Λ(r,n) = Λ(r,n−r) + k², k = (r−1)/2.

**(S2).** Let r > 2n. Since τ_s + 2n < 3r, p_s is 0 or 1, and p_s = 0 if and only if τ_{s+1} = τ_s + 2n.

*Shortest laps.* Call lap s *low* if −2n < τ_s < 0. The τ_s run through the odd numbers, so there are n low laps. s = 0 is not low, as τ_0 = −r < −2n. For a low lap 0 < τ_s+2n < 2n < r, so τ_{s+1} = τ_s+2n and s+1 < r. The low laps are inner laps, and they are pairwise disjoint as
τ_{s+1} > 0. Each has length D = 1/2 + (|τ_s|+|τ_{s+1}|)/(8r) = 1/2 + 2n/(8r) < 1. Every other lap has length at least D: if p_s = 1 it is longer than 1. If p_s = 0 and lap s is not low, then τ_s ≥ 0 or τ_s ≤ −2n, so τ_s and τ_{s+1} = τ_s+2n are both ≥ 0 or both ≤ 0, and the greater of
|τ_s|, |τ_{s+1}| is at least 2n.

*Arcs.* A low lap has one end with positive value η(a) and one with negative value −η(2n−a), a odd, 0 < a < 2n. Its open arc is (−η(2n−a),η(a)), because p_s = 0. Different low laps have different a, by Lemma 9. If a < a' belong to two low laps, then η(a') is not in the arc of a, while −η(2n−a') is, since 2n−a' < 2n−a. In
the same way −η(2n−a) is not in the arc of a', while η(a) is. So exactly one of the two turning points of either lap has its value in the arc of the other. All other inner turning points have |τ| > 2n, so their values are not in any of these arcs.

*Cancellation.* Cancel the n low laps one after the other with Lemma 3. The hypotheses hold at each stage, since all laps keep length at least D and the other low laps stay laps. When a low lap is cancelled, each low lap still present contributes exactly 1, and nothing else contributes. The total loss is
(n−1)+(n−2)+…+0 = n(n−1)/2. Let f_1 be the zigzag that is left. It has r' = r−2n laps, and its ends and turning points are the t_s with |τ_s| > 2n.

*Identification of f_1 with Z(r',n).* Consider the sequence V_s = −r+2ns on the real line and the *bands* (−2n,2n)+2rZ, of length 4n. V_s is odd, so it is never an end point or the centre of a band. As the step is 2n, the sequence visits each half (length 2n) of each band that it crosses exactly once.
It starts at V_0 = −r and ends at V_r = r+2r(n−1), outside the bands. So each band crossed takes exactly two consecutive members of the sequence, and these are the two ends of a low lap. Contract each band to a point: for V outside the bands, V = τ+2re with |τ| ≤ r and |τ| > 2n, put V' = τ'+2r'e with
τ' = τ − 2n if τ > 0 and τ' = τ + 2n if τ < 0. (For |τ| = r the two ways to write V give the same V'.) Then V' is V minus 4n times the number of bands between the start and V, up to a constant. If between two consecutive remaining members of the sequence j bands are crossed, V grows by 2n(1+2j), so V' grows by
2n(1+2j) − 4nj = 2n. The first value is V'_0 = −r+2n = −r'. So the remaining members, numbered s' = 0,…,r', have V'_{s'} = −r'+2ns'. Hence their numbers τ' are the τ-numbers of Z(r',n), and their wrap numbers are the old wrap numbers e.

Turning points were removed in neighbouring pairs, so the parity of the index, and with it the sign of the value and the direction of the laps, is the one of Z(r',n). The value at s' is (−1)^{s'} η(|τ'|+2n), and a → η(a+2n) is strictly increasing on the odd integers in [1,r']. By Lemma 3 the length
of a new lap that replaces laps s,…,s+2j is the alternating sum of the old lengths. The low laps in it have p = 0 and enter with the sign minus. The inner values η cancel in pairs. So the length is η(|τ_s|) + η(|τ_{s+2j+1}|) + Σ p, the sum over all laps s,…,s+2j. By (4) Σ p is the difference of the
wrap numbers e, so it is the number p' of Z(r',n). So f_1 has the data of Z(r',n), and Λ(r,n) = Λ(r−2n,n) + n(n−1)/2.

**(S3).** Let n < r < 2n, g = r−n, c = 2n−r. Then g ≥ 1, c ≥ 1 is odd, r = c+2g, and gcd(c,g) = gcd(n,r−n) = 1. Again p_s ∈ {0,1}. p_s = 0 means τ_{s+1} = τ_s+2n, which is the case if and only if τ_s+2n ≤ r, that is −r ≤ τ_s ≤ −c. (If τ_s = −c then τ_s+2n = r. This is s = r−1, since then −r+2n(s+1) ≡ r.) Then
c ≤ τ_{s+1} ≤ r, and |τ_s| + |τ_{s+1}| = 2n. So all laps with p_s = 0 have the same length D = 1/2 + 2n/(8r) < 1, and all others are longer than 1. As τ_1 = −r+2n = c and τ_{r−1} = −c, the first and the last lap are among them. They are different laps, and t_1, t_{r−1} are inner turning points, since r ≥ 3.

*Inner laps with p_s = 0.* These are the g−1 laps with −r < τ_s < −c, τ_s odd. Then c < τ_{s+1} < r, so they are pairwise disjoint and do not contain t_0, t_1, t_{r−1}, t_r. Their arcs are (−η(2n−a),η(a)), a odd in (c,r), with different a. As in (S2), exactly one turning point of each has its value in the arc of any other. The other inner turning
points have |τ| ≤ c. There are c+1 of them, one of each sign for every odd integer in [1,c]. Since η(|τ|) ≤ η(c) < η(a) and < η(2n−a), their values are in all these arcs. Cancel the g−1 laps one after the other with Lemma 3. The total loss is (g−1)(g−2)/2 + (g−1)(c+1).
What is left is a zigzag with c+2 laps, all of length at least D. Its first lap [t_0,t_1] and its last lap [t_{r−1},t_r] are unchanged.

*First and last lap.* t_1 is a min with value −η(c), and the arc of the first lap is (−η(c),η(r)). By Lemma 4 contracting it loses one loop for each maximum among the c+1 inner turning points with value in this arc. All (c+1)/2 = k'+1 maxima have values η(|τ|) ≤ η(c) < η(r). So the loss is k'+1. Now t_1 is an end.
There are c+1 ≥ 2 laps left, and the last one still has length D. t_{r−1} is a max with value η(c), and the arc of the last lap is (−η(r),η(c)). By Lemma 4 the loss is the number of minima among the inner turning points with values in this arc. The inner minima are now those with |τ| < c, since the one with |τ| = c is t_1. There are k' of
them, and all are in the arc. The loss is k'. Together the two contractions lose 2k'+1 = c loops. Let f_2 be the zigzag that is left. It has c laps, the ends t_1, t_{r−1}, and the turning points with |τ| < c.

*Identification.* Put ω_s = −τ_s, 1 ≤ s ≤ r−1. Then ω_1 = −c, ω_{r−1} = c and ω_{s+1} ≡ ω_s − 2n ≡ ω_s + 2g (mod 2r). Consider the real sequence U_s = −c+2g(s−1) ≡ ω_s (mod 2r), 1 ≤ s ≤ r−1. Its *bands* are
(c,2r−c)+2rZ, of length 2r−2c = 4g. The centre of the band (c,2r−c) is r, and r = c+2g. So each half of a band has length 2g, equal to the step. For 1 ≤ s ≤ r−1 the number U_s is not ≡ r, since |τ_s| < r. It is ≡ c only for s = r−1, and ≡ −c only for s = 1, since
the τ_s are distinct. So a member of the sequence is never a centre of a band, and it is an end point of a band only at the start (upper end, ≡ −c) and at the end (lower end, ≡ c). Suppose a member is below a band and the next one is not. Then the next one is in the open first half of this band, or it
is the last member and equal to the lower end of the band. In the first case the member after it is in the open second half, and the one after that is above the band (possibly in the first half of the next band). So each band crossed takes exactly two consecutive members. For the first of them τ is
in (−r,−c), and for the second τ is in (c,r). So they are the ends of one of the g−1 cancelled laps, with p = 0. The sequence does not end between them, since U_{r−1} ≡ c. All other laps from t_1 to t_{r−1} have p = 1.

Contract each band to a point. For U = ω+2re outside the bands, |ω| ≤ c, put U' = ω+2ce. If j bands are crossed between two consecutive remaining members, U grows by 2g(1+2j) and U' grows by 2g(1+2j) − 4gj = 2g. So the remaining members, numbered s' = 0,…,c, have U'_{s'} = −c+2gs'. Hence their ω are the τ-numbers of Z(c,g), and by
(4), applied to Z(c,g), j is the number p'_{s'} of Z(c,g), because e grows by j. The lap of f_2 from s' to s'+1 replaces 1+2j laps, of which j were cancelled (p = 0) and 1+j were kept (p = 1). As in (S2) its length is 1 + j + η(|ω|) + η(|ω'|), where ω, ω' belong to its two ends. So all laps of f_2 are longer than 1. The
turning point t_1 is a min, so the signs of f_2 are −(−1)^{s'}, and the first lap goes up.
By Lemma 5 we may shorten all laps of f_2 by 1, with the loss k'², as c = 2k'+1. The new values are the old ones plus 1/2, and the new lengths are j + η(|ω|) + η(|ω'|). Rotate S by 1/2 and then apply the reflection z → −z. This gives a zigzag with values (−1)^{s'} η(|ω_{s'}|), first lap down, and lap lengths p'_{s'} + η + η'. These are the data of Z(c,g). By
Lemma 2 its loop number is Λ(c,g). Adding the losses gives (S3). ∎ (Theorem A)

## 5. From Theorem A to the recursion

**Proposition.** For all n ≥ 1, k ≥ 0, l ≥ 0 with gcd(n,2k+1) = 1, F(n,k,l) = Λ(2k+1,n) + l(n−1)k.

*Proof.* Put r = 2k+1. Induction on n+k. If n = 1 or k = 0 both sides are 0, by (S0). Let n ≥ 2 and k ≥ 1. Then r ≥ 3, r ≠ n by coprimality, and r ≠ 2n as r is odd.

*r < n.* Let q = ⌊n/r⌋ and n' = n mod r. n' ≥ 1 by coprimality. Applying (S1) q times gives Λ(r,n) = Λ(r,n') + qk² (each time the second argument is still greater than r). By induction
F(n,k,l) = q(lk+(2l+1)k²) + Λ(r,n') + l(n'−1)k = Λ(r,n) + l[qk + 2qk² + (n'−1)k] = Λ(r,n) + l[qr + n'−1]k = Λ(r,n) + l(n−1)k.

*r > 2n.* This means k ≥ n. Let q = ⌊k/n⌋ and k_1 = k mod n. r−2nj = 2(k−nj)+1 is greater than 2n if and only if k−nj ≥ n. So (S2) can be applied exactly q times, and Λ(r,n) = Λ(2k_1+1,n) + qn(n−1)/2. By induction
F(n,k,l) = q(2l+1)n(n−1)/2 + Λ(2k_1+1,n) + l(n−1)k_1 = Λ(r,n) + l(n−1)(qn+k_1) = Λ(r,n) + l(n−1)k.

*n < r < 2n.* Let g = r−n = 2k+1−n and k' = n−k−1. So c = 2n−r = 2k'+1 and g−1 = 2k−n. By induction (g+k' = k < n+k) F(g,k',l+1) = Λ(c,g) + (l+1)(g−1)k'. So
F(n,k,l) = l[2k²+n²−n−2nk+k + (g−1)k'] + (2k²+n²−n−2nk+2k)/2 + (g−1)k' + Λ(c,g).
Here (g−1)k' = (2k−n)(n−k−1) = 3nk − 2k² − 2k − n² + n. So the bracket is nk − k = (n−1)k. The part without l is
(2k²+n²−n−2nk+2k)/2 + 3nk−2k²−2k−n²+n = −k² + 2nk − n²/2 − k + n/2. (5)
The loss in (S3) is, with c+1 = 2(n−k) and c = 2n−2k−1,
(2k−n)(2k−n−1)/2 + 2(2k−n)(n−k) + (2n−2k−1) + (n−k−1)².
The four terms are 2k²−2nk+n²/2−k+n/2, then 6nk−4k²−2n², then 2n−2k−1, then n²+k²−2nk−2n+2k+1. Their sum is −k² + 2nk − n²/2 − k + n/2, which is (5). So F(n,k,l) = Λ(r,n) + l(n−1)k. ∎

**Proof of the Main Theorem.** For allowed (m,n) put r = m−n, which is odd, and k = (r−1)/2. gcd(n,r) = gcd(n,m) = 1. By Lemmas 6 and 9, all components of the zero set in T are simple closed curves and I(m,n) = Λ(r,n). By the Proposition with l = 0 this is F(n,k,0). ∎

## 6. Remarks

1. The parameter l only records the linear term l(n−1)k. So the recursion is the Euclid type algorithm (S1), (S2), (S3) for the pair (m−n,n).
2. Example. (m,n) = (9,4): r = 5, k = 2, g = 1, c = 3, k' = 1. (S3) gives Λ(5,4) = Λ(3,1) + 0 + 0 + 3 + 1 = 4.
3. Lemmas 3, 4 and 5 hold for all zigzags, not only for sin(mx)/sin(nx).
4. The number ν of nodal domains is not treated here. arXiv:1110.1521 relates it to I(m,n) in its Eqs. (2.1) and (2.2).
5. That the zero set has no crossing in T is Lemma 1 of arXiv:1110.1521. It is proved again here (Lemmas 1 and 9).
