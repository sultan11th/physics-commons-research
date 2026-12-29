# The submitted perturbative Yang-Mills reference is conventional Landau-gauge MS-bar

Problem PC-141, block YM-D8. All file names below refer to the pinned Lean repository `yang-mills-group/OpenAI-YM-20261104`, commit `c1bb5a5566b2bad9d593980d470439f815895317`. Several file names occur twice there. A path without a prefix is relative to `lean/YM/MS/`. The prefix `NS/` stands for `lean/YangMills/WilsonProof/NativeSupport/YM/MS/`. The prefix `PM/` stands for `lean/YangMills/PerturbativeMatching/`. Appendix A quotes the Lean statements on which (S4) to (S6) rest, with line numbers. "The assessment" is `november-matching-assessment.tex` in `yang-mills-group/submissions`, commit `923ac56b962c3981c9068f0b47ef47eb6ae3e9d7`.

## 0. Statement

Let G be an admitted (compact, simple) gauge group. Write D = 4 + 2z = 4 - 2e. Let n be the order in the coupling g.

**Theorem A (counterterms and amputated kernels).** At every order n the bulk counterterms of the source (`bulkCT`) are the MS-bar counterterms of massless Landau-gauge Yang-Mills theory in D dimensions, and for every operator label the mark counterterms of the source (`sectorCT`) are the MS-bar counterterms of the insertion of that operator, taken with the same D-dimensional representative. For Euclidean momenta p in R^4 with no vanishing proper partial sum, the renormalized source kernel at infrared length rho converges for rho to infinity to the conventional renormalized massless amputated connected kernel. For every eta > 0 the error is O(rho^(-2+eta)) for the bulk kernels (no operator inserted) and O(rho^(-1+eta)) for the kernels with one inserted operator of dimension h >= 1. In the second case no nonempty partial sum of the momenta may vanish.

**Theorem B (correlations).** For every finite set S of insertions at distinct points x_i in R^4, all operator labels and every order n, the submitted coefficient `irRemoved` (first z to 0 at finite rho, then rho to infinity) equals the conventional renormalized coefficient (first the massless D-dimensional integral, then z to 0). For at least two insertions the error at finite rho is O(rho^(-1+eta)) for every eta > 0, locally uniformly in the separated points and with all derivatives in the points. The same equality holds for the assembled moments `fullGraph`, that is for `graphCorrelation`.

**Corollary.** For each admitted gauge group, every fixed order, arity, finite input list, OPE output cutoff and separated shape, the submitted scheme-X coefficients C^X_{n,k} and the submitted OPE coefficients equal those computed from conventional Landau-gauge MS-bar with the same conversion into scheme X.

**Theorem C (evanescent freedom of the operator basis).** Let two D-dimensional representatives of one operator of dimension h agree at D = 4. Their MS-bar insertions differ by a finite combination, with constant coefficients of positive order in g, of the MS-bar insertions of the local monomials of dimension h. The coefficients do not depend on the momenta, the points, the infrared length or the renormalization mass.

What is used from the source is listed in Section 1. These are definitions and theorems that were read in the pinned repository. They were not recompiled here. Contact terms (coinciding points) are not covered. Section 11 lists the limits of the result.

## 1. The source objects

Kernels are functions of a list of legs (field component, colour, momentum). They are the coefficients of the logarithm of the density, with weight exp(-S). Fields are the gauge field A (mass 1), the ghost c (mass 1), the source K of the gauge field (mass 2) and the source of the ghost (mass 2). In Landau gauge K carries minus the derivative of the antighost. The mass of a list is the sum of the masses of its legs. A page l is a kernel with l explicit loop integrations.

**(S1) Lines.** `Tail` in `Swirl/LandLine.lean`: the gluon line is P_ij(k)/k^4 with P = k^2 delta - k k, and the line between c and K_j is i k_j/k^2. The line at infrared length rho is C_rho(k) = (1 - H(rho^2 k^2)) Tail(k), H(u) = (1+u) exp(-u). This is `Fuel` without its factor 1/2, and `swing` proves that its rho-derivative is `L0` (with the same factor). Since the integral of a exp(-a k^2) over a in [0,T] equals (1 - H(T k^2))/k^4,

    C_rho(k) = int_0^{rho^2} a N(k) exp(-a k^2) da,   N = P_ij(k)  or  N = i k^2 k_j .      (1.1)

The shell is C'_rho = d C_rho / d log rho = 2 rho^4 N(k) exp(-rho^2 k^2). Both vanish at k = 0.

**(S2) Vertices.** `Motif/Receipt.lean`: the interaction is g B_1 + g^2 B_2 with the cubic and quartic parts of -F^2/4 and the source terms K_i [A_i, c] and the source of c. The source of the ghost has no line.

**(S3) Bridge and closure.** `bridgeG` joins two kernels by one line with momentum fixed by conservation. `closeG` contracts two legs of one kernel. In test sector m the plane R^(4+2m) is integrated, and the loop momentum gets one extra radial component r in a new axis. The index trace runs over the axes of sector m+1 plus 2(z-m-1) times the value in one more axis. The radial integral is

    tenorK(z,y) gage(m) int_0^inf r^(2z+1) ((1/r) d/dr)^(m+1) f(r) dr,                      (1.2)

    gage(m) = 2 pi^(-m) (-1/2)^(m+1),
    tenorK(z,y) = exp(-2zy) (2 pi)^(-4) exp(z(log pi - 2 log 2pi)) / Gamma(z+1).

Every explicit loop has the factor exp(-2zy) with y = log mu + (gamma_E - log 4pi)/2. This is (mu^2 exp(gamma_E)/(4 pi))^e, the usual MS-bar factor.

**(S4) Bulk and mark flow.** `preparation` and `contracted` in `NS/Graphical/Leading.lean` prove `leader` and `comet` for the actual graph sums. By the structure `Joint` in `Dock/Earn.lean` this means the following, for z in a punctured neighbourhood of 0. Let X_n be the order-n bulk kernel at infrared length rho. Page l of X_n is rho^(mass - 4 - 2zl) X_{n,l}(rho k). Then

    d X_n / d log rho = Close(X_n) + (1/2) sum_{a+b=n, a,b<n} Bridge(X_a, X_b),   X_0 = 0,   (1.3)

with the shell C'_rho in both operations, and Close raises the page by one. For a mark of dimension h, page l is rho^(mass - h - 2zl) Y_{n,l}(rho k) and

    d Y_n / d log rho = Close(Y_n) + sum_{a+b=n, b<n} Bridge(X_a, Y_b).                    (1.4)

Moreover (toll) the sum over the pages has a finite limit for z to 0 at every rho and y. (ice, back) The counterterm P_n is a polynomial in 1/z without constant term, and its coefficients are homogeneous local polynomials in the momenta of degree 4 - mass (h - mass for marks). (sip) For rho to 0 the page 0 in physical units tends to B_n + P_n, where B_n is the bare vertex (the seed a_n for marks). All kernels are smooth with polynomially bounded derivatives (`kPrice`).

**(S5) Several marks.** `joined` in `NS/Graphical/ManyRoot.lean`: for a set S of at least two marks at distinct points, the cluster kernel X_S solves

    d X_{S,n} / d log rho = Close(X_{S,n}) + sum_{m<n} Bridge(X_{n-m}, X_{S,m})
        + sum_{S = S' + S''} sum_{a+b=n} Join(X_{S',a}, X_{S'',b}),                         (1.5)

integrated from rho = 0 with zero start and no further subtraction (`pinTower`, `integratePins`). Join contracts one leg of each factor with the shell, with a D-dimensional integral over the line momentum q and the phase exp(i q (x_{S''} - x_{S'})) up to the sign convention. Single marks are those of (S4).

**(S6) The submitted number.** `irRemoved` is the limit for rho to infinity of the value at z = 0 of X_S without legs. `irRemoved` is defined in `Graphical/Panels.lean`. `screened` and `full_regulation` in `NS/Graphical/Panels.lean` prove that both limits exist. `fullGraph` is the exponential formula applied to `irRemoved`, and `graphCorrelation` in `PM/GraphCoefficients.lean` is this number with mu = 1.

**(S7) Determination.** The submitted OPE coefficients are a function of `graphCorrelation` alone (`msbarCoefficients` and `valid_iff_eq_reference` in `PM/Reference.lean`). The conversion into scheme X is a function of the raw coefficients and of the fixed position prescription (`ConversionValid` and `conversionValid_unique` in `lean/MSConversion.lean`).

The comment in `ScaleForest/Glue.lean` says about (1.2): "No claim about doing dimensional regularization some other way." The proof below supplies this comparison.

## 2. The conventional side

**(C1) Rules.** Massless lines Tail(k), the vertices of (S2), one D-dimensional momentum integral per independent loop with the measure factor of (S3), Gaussian integration by

    int d^Dq/(2pi)^D exp(-A q^2 + 2 J q) = (2pi)^(-D) (pi/A)^(D/2) exp(J^2/A)               (2.1)

and its J-derivatives, delta_ii = D. External momenta, polarizations and points are in R^4.

**(C2) Massless graphs.** Write each line as in (1.1) with T = infinity. After the Gaussian integrals a graph is a parametric integral. In general it has no common domain of convergence in z, since ultraviolet and infrared singularities need opposite signs of Re z. The standard definition is due to Speer. The powers of the lines get auxiliary exponents, and the integral is continued analytically in all exponents. It is described in Semenova, Smirnov and Smirnov, arXiv:1809.04325, Section 3: "even if there is no domain of ε where (1) is convergent" (their ε is e here, and their (1) is the Feynman integral). In sector variables this gives formulas (4.4) and (4.6) below, and this is the definition used here. Graphs with a line that carries momentum zero identically are zero. Graphs without external scale are zero.

**(C3) Minimal subtraction.** The conventional counterterms are the vertices added at each order that are (i) polynomials in 1/z without constant term, (ii) local, that is polynomials in the momenta, homogeneous of degree 4 - mass (h - mass for the insertion of an operator of dimension h), such that (iii) the sum of all massless graphs of that order is finite for z to 0 at all momenta in R^N, for every N = 4+2m, without vanishing proper partial sum (for insertions, without vanishing nonempty partial sum). Allowing every N, while the loop dimension is D, means that the tensors are kept in D-dimensional form and that the poles are removed from every tensor structure, also from those that vanish in four dimensions. In this text (i)-(iii) is the definition of minimal subtraction. Both existence and uniqueness of a solution are proved here and no outside renormalization theorem is used: Steps 1 to 3 of Section 7 show that the source counterterms are a solution, and Step 4 shows that there is no other. Relation to renormalization constants: suppose that a multiplicative scheme with constants of the form 1 plus polynomials in 1/z without constant term makes all massless graphs finite at these momenta. Products of such constants have the same form, so the renormalized action minus the bare action has properties (i) and (ii), and it has (iii) by assumption. By uniqueness it is then the solution found here. The usual formulation of MS-bar therefore gives the same counterterms whenever it exists.

**(C4) Correlations.** The conventional coefficient of a connected product of renormalized operators at distinct points is the limit for z to 0 of the sum of the massless graphs with these operators as external vertices at x_i and no other external legs, with the counterterms of (C3) for the action and for each operator. No subtraction for coinciding points enters.

A convention that places the powers of mu^e differently, by rescaling g, the fields and the operators by powers of exp(zy), multiplies the finite renormalized sum by a factor that tends to 1.

## 3. Closure rule and signs

**Lemma 1.** Let f(q) be a contraction of polynomials in q with exp(-A q^2 + 2 b q), A > 0, b in the plane R^(4+2m), all open indices in the plane. Then for Re z > -1/2 the rule (1.2) gives the D-dimensional Gaussian integral (2.1) with the measure factor exp(-2zy), for every m.

*Proof.* Decompose q = (q', q_perp) with q' in the plane of dimension N = 4+2m. The complement has formal dimension kappa = D - N = 2(z-m). By rotation invariance in the complement, open extra indices are absent, terms odd in q_perp vanish, and after contraction f is a polynomial in the components of q' and in r^2 = q_perp^2, times the exponential. Its value is found by putting q_perp = r u with a unit vector u and by tracing over the plane, the direction u and kappa - 1 = 1 + 2(z-m-1) further directions, which all give the same value. This is the trace in (S3). Let F(r) be the integral over q'. It is a finite sum of c_j r^(2j) exp(-A r^2). For Re z > m partial integration gives

    int_0^inf r^(2z+1) ((1/r) d/dr)^(m+1) F dr = (-2)^(m+1) z(z-1)...(z-m) int_0^inf r^(2z-2m-1) F dr.

The boundary terms vanish because r^(2z-2i) F and its analogues vanish at 0 for i <= m and at infinity. The product is (-2)^(m+1) Gamma(z+1)/Gamma(z-m). Multiplication by gage(m) and tenorK gives

    exp(-2zy) (2 pi)^(-D) * [2 pi^(kappa/2)/Gamma(kappa/2)] int_0^inf r^(kappa-1) F dr.

The bracket is the area of the unit sphere in kappa dimensions, so r^(2j) exp(-A r^2) contributes (pi/A)^(kappa/2) (kappa/2)_j A^(-j). These are the moments of (2.1). For integer kappa >= 1 this is ordinary integration. Both sides are the exponential factors times polynomials in kappa, so the identity of moments holds for Re z > m. Both sides are analytic for Re z > -1/2, since ((1/r) d/dr)^(m+1) F is smooth at r = 0 and decays. Hence the identity holds there. QED

Let Close_z denote this functional. From (1.2), for |Re z| <= 1/4 and every smooth f,

    |Close_z f| <= C_m sup_q (1+|q|)^(8+2m) sum_{|a| <= 2m+2} |d^a f(q)|.                     (3.1)

(((1/r)d/dr)^(m+1) of an even smooth function is bounded by its derivatives up to order 2m+2.) If f(q) = h(rho q), the factor rho^(-4-2z) comes out.

**Lemma 2.** With the bridge and closure signs of the source, the lines (S1) are minus the inverse of the quadratic part of the logarithm of the density, for the gluon on transverse fields and for the pair (K, c), where the quadratic parts are -(1/2) A (q^2 delta - q q) A and K_j d_j c. Hence tree joining and loop closing in the source are Wick contraction for the Landau-gauge weight exp(-S), with the usual sign -1 for a ghost loop.

*Proof.* The bridge of `bridgeTerm` contracts leg i of the first factor F and leg j of the second factor H with the line K_ij(q), where q is the momentum of leg i, and has the sign (-1)^(|j| |F - i|). This is the sign of the operator K_ij d_j d_i applied to the product F H with left derivatives. The sum of both orientations is the operator (1/2) sum K_ij d_j d_i of (S1) with its half. The closure uses the same operator inside one kernel. So the operations are the first and second order parts of one Gaussian contraction operator. A Gaussian contraction with covariance K belongs to the quadratic density Q exactly if contracting Q with Q gives -Q on the fields where K is invertible. More precisely (1/2) Bridge(Q,Q) = -Q, where Bridge sums both orientations. For the gluon Q = -(1/2) A P A with P = q^2 delta - q q. The derivative of Q is -P A, the line is P/q^4 and P^3 = q^4 P, so (1/2) (P A)(P/q^4)(P A) = (1/2) A P A = -Q. For the ghost take Q = K_j(-q) i q_j c(q). The left derivative with respect to c gives -K_j i q_j. The sign factor of the bridge is -1, since K remains in the first factor. The line is i q_l/q^2, and the derivative of the second factor with respect to K_l gives i q_l c. The product is K_j i q_j (i q_l)(i q_l)/q^2 c = -K_j i q_j c. This is -Q. The other orientation gives the same by symmetry, so half of the sum is -Q. The covariant derivative d c + [A, c] and the curvature dA - dA + [A, A] use the same structure constants and the same sign of A (`quill`, `blazeV`), so with K = -d(cbar) the density contains cbar d_j D_j c, the usual ghost term. QED

`verify.py` transcribes these rules for SU(2) in exact arithmetic. It checks the lines, the vertices, and the ghost loops with two and three gluons. The loop with three gluons fails if the sign of the ghost vertex is changed.

## 4. Parametric form and large infrared length

Let Gamma be a connected graph with E lines, built from bare vertices and counterterm vertices (fixed z-dependent factors, set aside here). Two cases occur.

* Case M: external momenta p in R^4 enter at vertices, no proper partial sum vanishes (for one inserted operator the operator vertex takes the momentum -sum p, and no nonempty partial sum vanishes).
* Case P: no external momenta, k >= 2 external vertices at distinct points x_i.

In case P let Gamma* be the graph in which the k external vertices are identified. In case M put Gamma* = Gamma. For a set c of lines let L(c) be the number of loops of c in Gamma*. Let L = L(all lines), T = rho^2, and give every line the parameter a_e in [0,T] by (1.1). The Gaussian integrals give

    I_T = int_{[0,T]^E} prod_e a_e da_e  U^(-D/2) R(a) exp(-S(a)),                          (4.1)

up to the constant (4 pi)^(-LD/2) and measure factors. Here U is the sum over spanning trees of Gamma* of the product of a_e over the lines outside the tree. R is polynomial in the external data and D, with coefficients that are polynomials in a divided by powers of U. The exponent is

    case M:  S(a) = min { sum_e a_e |k_e|^2 : flows k with the given external momenta },
    case P:  S(a) = (1/4) min { sum_e |f_v - f_w|^2/a_e : f : vertices -> R^4, f(x-vertex i) = x_i }.

Both follow by completing the square in (2.1). In case P one integrates the line momenta with the phases exp(i k_e (f_v-f_w)), which is the same as convolving Gaussians in position space, and the exponent does not see the extra dimensions because the points lie in R^4.

**Sectors.** Fix an ordering of the lines and put a_(i) = t_i t_(i+1) ... t_E for the i-th line, with t_j in [0,1] for j < E and t_E in [0,T]. The E! sectors a_(1) <= ... <= a_(E) cover the domain. The Jacobian is prod t_j^(j-1), and prod a_e = prod t_j^j. Let c_j be the set of the first j lines and L_j = L(c_j).

**Lemma 3.** (a) U = prod_j t_j^(L_j) U~, where U~ is a polynomial in t_1..t_(E-1) with U~ >= 1. (b) In case M let j* be the smallest j such that some flow with the given external momenta is supported on c_j. Then S = t_(j*) ... t_E W. (c) In case P let j* be the smallest j such that c_j connects two of the points. Then S = W/(t_(j*) ... t_E). In both cases W is smooth on the closed cube [0,1]^(E-1) and W >= w_0 > 0 there. In case P, w_0 and the bounds are locally uniform in the separated points.

*Proof.* (a) For a spanning tree the number of lines of c_j outside it is at least L_j. The tree built greedily along the ordering has equality for all j. So the monomials of U are divisible by prod t_j^(L_j), and one of the quotients is 1.
(b) Upper bound: a fixed flow on c_(j*) gives S <= C a_(j*), since a_(i) <= a_(j*) for i <= j*. Lower bound: no flow with these external momenta is supported on c_(j*-1). The set of all such flows is a closed affine space, so the maximum of |k_e| over e outside c_(j*-1) has a positive minimum over it. All those lines have a_e >= a_(j*). So S >= c a_(j*). Now V = U S is a polynomial in a, hence in t. The quotient V/(prod t_j^(L_j) t_(j*)...t_E) is bounded on (0,1]^E. A polynomial with this property is divisible by the monomial, since in each variable its order of vanishing at generic values of the others is at least the exponent. So W = V~/U~ with a polynomial V~ is smooth, and it is >= c on the open cube, hence on the closed cube.
(c) Lower bound: some path in c_(j*) joins two distinct points, so some line of c_(j*) has |f_v - f_w| >= c. Its parameter is at most a_(j*), so S >= c^2/(4 a_(j*)). Upper bound: c_(j*-1) does not connect different points. Choose f constant on its components. All other lines have a_e >= a_(j*), so S <= C/a_(j*). By the matrix tree theorem U S is a polynomial in a (S = sum over pairs i < j of |x_i - x_j|^2 N_ij/(4U), where N_ij is the sum over the spanning forests with k-1 components in which x_i and x_j share a component and all other points are apart, of the product of a_e over the lines outside the forest), and U S a_(j*)/prod t_j^(L_j) is bounded on (0,1]^E. The conclusion follows as in (b). QED

By Lemma 3 the contribution of a sector is a finite sum of terms

    int_0^T dt_E int_{[0,1]^(E-1)} prod_j t_j^(s_j - 1) G(t_1..t_(E-1)) exp(-S),   s_j = n_j - z L_j,   (4.2)

with integers n_j and smooth G. The variable t_E occurs in the prefactor only as a power, because U and R are homogeneous in a for a fixed monomial in the external data. If L_j = 0 then U and the denominators of R do not contain t_j, so s_j >= 2j >= 1. For Re z sufficiently negative the integrals over [0,T]^E converge absolutely. By Taylor expansion in t_j at 0 they continue to meromorphic functions of z with poles only where s_j is in {0,-1,-2,...} for some j with L_j >= 1. Let z_0 = 1/(4(1+L_max)), with L_max the largest number of loops at the order considered. In 0 < |z| < z_0 there is no pole, and neither z l nor 2 z l is an integer for 1 <= l <= L_max. This defines the cut-off graph for small z. It is also the value obtained by evaluating (1.2) loop by loop (Section 5).

**Lemma 4.** Let 0 < |z| < z_0. Then, for T to infinity and every R > 0,

    I_T = I_inf + sum_i c_i(z) T^(b_i) (log T)^(m_i) + O(T^(-R)),                          (4.3)

a finite sum with exponents b_i that are never 0. The term I_inf is the massless value of the graph in the sense of (C2). A graph that has a line with identically vanishing momentum gives I_T = I_inf = 0.

*Proof.* If a line carries momentum zero identically, the factor C_rho(0) = 0 makes the graph vanish. Assume that there is no such line. Put tau = product of t_j over j* <= j < E.

Claim: L_j < L for every j with j* <= j < E. Suppose L_j = L. Then after contraction of the components of c_j in Gamma* no loop is left, so every line outside c_j is a bridge of Gamma*. In case M the momentum of a bridge is determined by the external momenta. A flow supported on c_j exists and has momentum zero on it. So the bridge has momentum zero, which is excluded. (This also covers trees, where L = 0: then j* = E.) In case P the points form one vertex of Gamma*. A bridge separates a part that contains no external vertex, and there are no external momenta, so its momentum is zero, which is excluded.

Case M. Insert exp(-u) = (1/2 pi i) int Gamma(s) u^(-s) ds with u = t_E tau W. For Re z very negative choose the line Re s = 1/2. All integrals converge absolutely, because Re s_j >= 1 for all j. The t_E integral is T^(s_E - s)/(s_E - s). So

    I_T = (1/2 pi i) int ds Gamma(s) M(s) T^(s_E - s)/(s_E - s),
    M(s) = int_{[0,1]^(E-1)} prod_{j<j*} t_j^(s_j-1) prod_{j*<=j<E} t_j^(s_j-s-1) G W^(-s) dt.

M continues meromorphically in s and z by Taylor expansion in the t_j. Its poles in s are at s = s_j + k with j* <= j < E and k >= 0. Away from the poles M grows at most polynomially in Im s on vertical strips, since W^(-s) and its t-derivatives do, by w_0 <= W <= w_1. Gamma(s) decays exponentially. Now continue in z to the given value along a path on which no s_j or s_E with positive loop number takes a value in {0,-1,...}. The left poles s = -k of Gamma never meet the right poles s_j + k', s_E, so the contour can be deformed to separate them. Then move the contour to the right across all right poles with real part below a large number. The pole at s = s_E gives Gamma(s_E) M(s_E). The pole at s = s_j + k gives T^(s_E - s_j - k), with powers of log T if several poles coincide. Its exponent is

    b = n_E - n_j - k - z (L - L_j).

By the claim L - L_j >= 1. For 0 < |z| < z_0 the number z(L - L_j) is not an integer, so b is not 0. For the same reason M is regular at s_E. So

    I_inf = sum over sectors and terms of Gamma(s_E) M(s_E).                              (4.4)

This is the massless value: for T = infinity the t_E integral of t_E^(s_E - 1) exp(-t_E tau W) is Gamma(s_E)(tau W)^(-s_E), and (4.4) is the resulting projective integral with every power of t_j continued separately. If the lines get auxiliary exponents l_e (the factor a_e becomes a_e^(1+l_e)), then s_j is replaced by s_j + sum of l_e over c_j. The result is meromorphic in (l, z) jointly, with poles only on the hyperplanes s_j + k = 0 (j < j*), s_j - s_E + k = 0 (j* <= j < E) and s_E + k = 0, k >= 0. None of them contains the point (0, z), as shown above. By Lemma 4a below there is a nonempty open set of (l, z), common to all sectors and all terms of the numerator, where the integral over all a_e in [0,infinity) converges absolutely, and there it equals (4.4). The complement of the hyperplanes is connected. So (4.4) at l = 0 is the analytic continuation of (C2).

Case P. Now u = W/(tau t_E). Use Re s = c large. The integrals

    I_T = (1/2 pi i) int ds Gamma(s) M(s) T^(s_E + s)/(s_E + s),
    M(s) = int prod_{j<j*} t_j^(s_j-1) prod_{j*<=j<E} t_j^(s_j+s-1) G W^(-s) dt               (4.5)

converge for large c in the variables t_j with j >= j*, and are continued in s_j for j < j*. So (4.5) holds directly for 0 < |z| < z_0. Move the contour to the left. The pole at s = -s_E gives

    I_inf = sum of Gamma(-s_E) M(-s_E),                                                   (4.6)

which is the massless value as before. The hyperplanes are now s_j + k = 0 (j < j*), s_j - s_E + k = 0 (j* <= j < E) and -s_E + k = 0, and Lemma 4a gives the common domain. The other poles are at s = -k, with exponent b = n_E - k - zL, and at s = -s_j - k, with exponent b = n_E - n_j - k - z(L - L_j). Here L >= 1, since two identified points in a connected graph give a loop of Gamma*. By the claim the exponents are never 0, and M and Gamma are regular at -s_E. QED

**Lemma 4a (a common domain of convergence).** Call a line scaleless if it lies on no simple path of Gamma between two different external vertices. Suppose that Gamma has no scaleless line. For real alpha, beta > 0 let nu be the vector over the lines

    nu = alpha * mean over T of 1_(E minus T)  +  beta * mean over F of 1_(E minus F).      (4.7)

Here T runs over the spanning trees of Gamma*. In case M, F runs over the spanning forests with two components such that the external momentum flowing between them is not zero. In case P, F runs over the spanning forests of Gamma with k-1 components in which exactly two of the points share a component. Then for all sufficiently large K the integral over all a_e in [0,infinity), with a_e replaced by a_e^(1+l_e), converges absolutely in every sector and for every term of the numerator at (l, z) = K (nu, alpha+beta) and in a neighbourhood of this point.

*Proof.* Write h = alpha + beta, and let r(c) be the rank of a set c of lines in Gamma*, so L(c) = |c| - r(c). At (l, z) = K (nu, h) we have s_j = K (nu(c_j) - h L(c_j)) + O(1), where the O(1) covers the finitely many integers n_j of the terms of the numerator. By (4.4) and (4.6) absolute convergence needs the following. For nonempty c = c_j with j < j*: Re s_j > 0. For j* <= j < E: Re(s_j - s_E) > 0. For the last variable: Re s_E > 0 in case M and Re s_E < 0 in case P. So it suffices to show, for nonempty c,

    (1) nu(c) - h L(c) > 0 if c carries no flow (case M) or connects no two points (case P),
    (2) nu(E minus c) - h (L - L(c)) < 0 for all other c different from E,
    (3) nu(E) - h L = beta in case M and = -beta in case P.

A spanning tree T has |c minus T| >= L(c), because c and T meet in a forest. Equality for every T means that c is a union of blocks of Gamma* (a separator of its cycle matroid).

Case M. |E minus F| = L + 1 gives (3). As c and F meet in a forest, |c minus F| >= L(c). Suppose that c carries a flow with the external momenta and that |c minus F| = L(c). Then F contains a spanning forest of c, so F also carries such a flow, which contradicts the choice of F. So |c minus F| >= L(c) + 1 for these c. This gives (1) and (2) with >= and <=. Equality in (1) means that c is a union of blocks and that no F is obtained from a tree T by removing a line of c. So in every tree the lines of c carry momentum zero. Equality in (2) means the same for E minus c. A block whose lines carry momentum zero in every tree has all external vertices attached through one of its vertices, since no proper partial sum vanishes. So its lines are scaleless, which was excluded.

Case P. A forest F has one line more than a spanning tree of Gamma*, and its only cycle in Gamma* is the path in F between the two points that share a component. |E minus F| = L - 1 gives (3). If c connects no two points, then c and F meet in a forest of Gamma*, and |c minus F| >= L(c). Otherwise |c minus F| >= L(c) - 1. This gives (1) and (2) with >= and <=, since nu(E minus c) - h(L - L(c)) = -beta - (nu(c) - h L(c)). Equality in (1) means that c is a union of blocks of Gamma* that connects no two points. Equality in (2) means that c is a union of blocks and that the cycle of every F lies in c. Then E minus c connects no two points: otherwise take a path in it between two points that meets no third point, and extend it, without one of its lines, to a spanning tree. The tree with this line is an F with its cycle outside c. A union of blocks of Gamma* that connects no two points has only scaleless lines, which was excluded. All inequalities are open conditions, so they hold in a neighbourhood. QED

For scalar graphs with generic Euclidean momenta the convergence domain in (l, D) and its nonemptiness are known: Schultka, arXiv:1806.01086, Proposition 4.29 and Remark 4.30, who attributes the original result to Speer. Lemma 4a adds the numerators and case P. `verify.py` checks (1) to (3) exactly for all subsets of lines on random graphs. The strict inequalities hold for each graph without a scaleless line and fail for each graph with one. Graphs with scaleless lines are treated in the next remark.

Remark. If a graph contains a part without external data that is attached at one vertex only, the graph is a product, and that part is a constant times T^b with b = n - z l, l >= 1. All exponents of the product then keep a nonzero coefficient of z, so I_inf = 0. This is the usual rule that scaleless parts vanish.

Remark. Single graphs can have terms with positive real part of b. The first part of claim 4 in `verify.py` shows this for a two-loop graph, whose cut-off value grows while its constant term is the massless value. For the sum of all graphs of a given order such terms cancel. This will follow from the flow equation in Section 6.

**Lemma 5.** Let finitely many distinct b_i be nonzero and let I(T) = I_0 + sum_i Q_i(log T) T^(b_i) + o(1) with polynomials Q_i. If I(T) has a limit for T to infinity, the limit is I_0.

*Proof.* Terms with Re b_i < 0 tend to 0. Put x = log T. The function sum over Re b_i >= 0 of Q_i(x) exp(b_i x) converges to a constant q for x to infinity. Divide by x^m exp(b x), with b the largest real part and m the largest degree at this real part. The leading part is a trigonometric sum with distinct frequencies, whose mean square is the sum of the squares of its coefficients. If b > 0 or m > 0 the quotient tends to 0, so these coefficients vanish, a contradiction. So only terms with constant Q_i and purely imaginary nonzero b_i are left. Then sum q_i exp(b_i x) - q tends to 0, and its mean square is sum |q_i|^2 + |q|^2. So q_i = 0 and q = 0. QED

## 5. The source kernels are the cut-off D-dimensional graphs

Let V be the sum of the bare vertices and the source counterterms P(z). Let X^gr_n be the sum of all connected amputated graphs of order n with lines C_rho and vertices V, in D dimensions, with the usual symmetry factors. Page l collects the graphs with l loop integrals. Let Y^gr_n be the same with one mark and X^gr_S with marks at points.

**Proposition 6.** For small z != 0 and all rho, the source kernels on the conservation locus are X_n = X^gr_n and Y_n = Y^gr_n. For at least two marks at distinct points X_S = X^gr_S.

*Proof.* First let Re z be very negative, with P(z) replaced by free parameters. All graphs converge absolutely. The derivative d/d log rho of a graph replaces one line by the shell. If this line is a bridge of the graph, the graph falls into two connected graphs joined by it. If not, the graph is a connected graph of the same order with two more legs and one loop less, closed by the shell. With symmetry factors this is the standard identity d W = Close(W) + (1/2) Bridge(W, W) for W = log(exp(Delta_rho) exp V), and it follows from the identity for one Gaussian contraction operator, since d Delta_rho/d log rho commutes with Delta_rho and is of second order. By Lemma 2 the operations are those of the source, and by Lemma 1 the closure is the D-dimensional Gaussian integral. The parameter integrals and the closure integral are interchanged by absolute convergence. Both sides are meromorphic in z. Near z = 0 the closure of a continued kernel is again given by (1.2), because the continued kernel is a finite sum of parameter integrals of t-derivatives of polynomials times exp(-quadratic form), and the shell supplies Gaussian decay in the loop momentum. So (1.3), (1.4) and (1.5) hold for the graphs for 0 < |z| < z_0. A graph with l loops scales as rho^(mass - 4 - 2zl) times a function of rho k, by a -> a rho^2 and by the homogeneity of the vertices, so the pages scale as in (S4). The page functions are smooth with polynomially bounded derivatives, uniformly for z on compact subsets of 0 < |z| < z_0.

Bulk. Argue by induction on n and then on the page l. The right side of (1.3) for page l of order n contains lower orders and page l - 1 of order n. So the difference d of the two page-l kernels satisfies d/d log rho [rho^(mass-4-2zl) d(rho k)] = 0. Hence d(rho k) = rho^(4 - mass + 2zl) d(k) for all rho > 0. For l >= 1 the exponent is not an integer when 0 < |z| < z_0. A smooth function at k = 0 with this property vanishes: divide by rho^N for an integer N above the real part of the exponent, and compare with the Taylor polynomial of degree N at 0. Every homogeneous Taylor term must vanish since its degree is an integer. The remainder is O(rho^(N+1)) for rho to 0, so d(k) = O(rho^(N+1-Re(4-mass+2zl))) tends to 0. For l = 0 the difference is a homogeneous polynomial by the same argument, and its value is its limit for rho to 0 in physical units. By (sip) the source gives B_n + P_n. The graphs of page 0 are trees, their lines tend to 0 with rho at fixed momenta, and only the single vertex B_n + P_n remains. So the difference is 0. The mark case is the same with h in place of 4.

Several marks. Argue by induction on |S| and n. For fixed S and n, induct on the number of legs from above. The number of legs is bounded at given order, so for the largest number Close does not contribute. The right sides of (1.5) agree by induction. The source starts from zero at rho = 0. The graphs also tend to zero for rho to 0: by Lemma 3 the exponent S is at least w_0/rho^2 in every sector (legs only add a nonnegative quadratic form and phases), and exp(-w_0/(2 rho^2)) dominates all powers of rho, also after the Taylor expansion in the variables t_j, j < j*. QED

## 6. Infrared bounds from the flow

Fix an order and a number d with 0 < d < z_0, and let |z| = d. All kernels up to this order are finite for these z. Constants C, K, c do not depend on z on the circle and on rho >= 1. The constant c d collects the real parts of the finitely many exponents 2zl and of the loop measures. It can be made as small as we like by the choice of d. A value of c may increase from line to line, finitely often. The momenta of soft legs may lie in R^N for any N = 4+2m, since the closure of a kernel needs a kernel in sector m+1. The number of legs is bounded at each order, so only finitely many N occur.

Notation: M is the total mass of the soft legs. By (S4), for a kernel with only soft legs k, for rho >= 1,

    bulk:       |d^a X_rho(k)| <= C rho^(|a| + M - 4 + c d) (1 + rho|k|)^K,               (6.1)
    one mark:   |d^a Y_rho(k)| <= C rho^(|a| + M - h + c d) (1 + rho|k|)^K.               (6.2)

The shell between legs of masses m, m' satisfies |d^a C'_rho(q)| <= C rho^(|a| + 4 - m - m') (1+rho|q|)^K exp(-rho^2 q^2). For the gluon 2 rho^4 q^2 = 2 rho^2 (rho q)^2 and 4 - 1 - 1 = 2. For the ghost 2 rho^4 q^3 = 2 rho (rho q)^3 and 4 - 1 - 2 = 1.

**Proposition 7.** Let p = (p_1..p_N), N >= 2, be hard momenta in R^4 with sum zero and no vanishing proper partial sum. Let k = (k_1..k_r) be soft momenta with sum zero, r = 0 or r >= 2. For r >= 2 and rho >= 1

    |d_k^a X_rho(p | k)| <= C rho^(|a| + M - 2 + c d) (1 + rho|k|)^K                        (6.3)

(derivatives along the plane sum k = 0), and for r = 0

    |d X_rho(p)/d log rho| <= C rho^(-2 + c d).                                             (6.4)

*Proof.* Induct on the order n, and for fixed n on the number of soft legs from above. At rho = 1 the bound (6.3) is the polynomial bound on the smooth kernel. We bound the right side of (1.3). Let e_0 > 0 be the minimum of |sum of p over A| over nonempty proper A.

(i) Bridges with hard legs on both sides. The line momentum is q = -(p_A + k_B), with |p_A| >= e_0. The two factors are bounded by C rho^C (1+rho|k|)^K, by (S4) and |p| <= C. If |k_B| <= e_0/2, then |q| >= e_0/2 and the shell is at most C rho^C exp(-rho^2 e_0^2/8). If |k_B| > e_0/2, then 1 <= (2 rho|k|/(e_0 rho))^J for every J, which trades powers of rho for a larger K. In both cases the term is at most C_J rho^(-J) (1+rho|k|)^(K_J). The same holds with derivatives.

(ii) Bridges with all hard legs on one side and a set B of soft legs on the other side. The line momentum is minus or plus k_B = sum of k over B. If B is empty or B is the set of all soft legs, then the line momentum is 0 and the shell vanishes. Otherwise the hard factor has the soft legs outside B and one more soft leg with momentum k_B. These are at least two legs, with sum zero. By induction (both orders are smaller than n) the term is at most

    C rho^(M_out + m - 2 + c d) rho^(m' + M_B - 4 + c d) rho^(4 - m - m') (1+rho|k|)^K = C rho^(M - 2 + c d)(1+rho|k|)^K,

and every derivative costs one power of rho. The momentum k_B is linear in k, so (1+rho|k_B|)^K is absorbed.

(iii) Closure. The kernel has two more soft legs with momenta q, -q, so the sum is still zero and r + 2 >= 2. By induction (6.3) holds for it. By (3.1) with scaling, the closure is at most C rho^(-4 + c d) rho^(4 - m - m') rho^(M + m + m' - 2 + c d) (1+rho|k|)^K = C rho^(M - 2 + c d)(1+rho|k|)^K.

So the right side of (1.3) is at most C rho^(M-2+cd)(1+rho|k|)^K. For r = 0 there are no soft legs, M = 0, (ii) is absent, and this is (6.4). For r >= 2 we have M >= 2. Integrate from 1 to rho. For s <= rho we have (1+s|k|) <= (1+rho|k|), and the integral of s^(|a|+M-2+cd) ds/s is at most C rho^(|a|+M-2+cd), since the exponent is positive. This gives (6.3). QED

**Proposition 8.** (a) One mark of dimension h >= 1 and hard momenta p_1..p_N in R^4, N >= 1, with no vanishing nonempty partial sum. For r >= 1 soft legs with arbitrary momenta and rho >= 1

    |d_k^a Y_rho(p | k)| <= C rho^(|a| + M - 1 + c d)(1+rho|k|)^K,   and for r = 0:  |d Y_rho(p)/d log rho| <= C rho^(-1 + c d).

(b) A set S of marks of dimensions h_i >= 1 at distinct points, no hard legs. For r >= 1 and rho >= 1

    |d_k^a X_{S,rho}(k)| <= C rho^(|a| + M - 1 + c d)(1+rho|k|)^K,   and for r = 0, |S| >= 2:  |d X_{S,rho}/d log rho| <= C rho^(-1 + c d).

For |S| = 1 and r = 0 the kernel is at most C rho^(-h+cd). In (b) the constants are locally uniform in the separated points, also for derivatives in the points.

*Proof.* (a) Induct as before with (1.4). At rho = 1 the bound is clear. A bridge joins a bulk kernel and a mark kernel. The line momentum is minus the total momentum of the outer legs of the bulk kernel. If this set contains a hard leg, then the momentum is p_A + k_B with A nonempty, and p_A != 0, also when A contains all hard legs. As in (i) the term is smaller than every power. If all hard legs are at the mark, the term is at most C rho^(M_out + m - 1 + cd) rho^(m' + M_B - 4 + cd) rho^(4-m-m')(1+rho|k|)^K = C rho^(M-1+cd)(1+rho|k|)^K, where B is not empty (for empty B the line has momentum zero). The mark kernel has at least one soft leg, so the induction applies. The closure gives rho^(-4+4-m-m'+M+m+m'-1+cd) = rho^(M-1+cd). For r >= 1 we have M >= 1. The integral from 1 to rho gives the bound, since M - 1 + cd > 0. For r = 0 only the closure and the exponentially small terms remain, and M = 0.

(b) For |S| = 1 use (6.2) and h >= 1. For |S| >= 2 induct on |S|, the order and the number of legs from above. At rho = 1 the kernels are finite and smooth with polynomial bounds, as shown below. Bulk bridges and closures are estimated as in (a). For Join(X_{S'}, X_{S''}) each factor has the contracted leg, so it has at least one leg and the bounds hold. The term is at most

    C rho^(-4+cd) rho^(M' + m - 1 + cd) rho^(M'' + m' - 1 + cd) rho^(4-m-m') (1+rho|k|)^K = C rho^(M - 2 + cd)(1+rho|k|)^K.

The phase exp(i q x) costs a factor |x| <= C <= C rho per q-derivative, which is within the allowed cost. A derivative in x gives a factor q, which costs nothing after scaling for rho >= 1. Integration from 1 gives the claim.

It remains to bound the kernels for rho <= 1. We show |d^a X_{S,rho}(k)| <= C_J rho^J (1+|k|)^(K_J) for every J and |S| >= 2. In a join of two factors, integrate by parts in q along the direction of x = x_{S''} - x_{S'} != 0. For single marks a q-derivative of the factors or of the shell costs at most C rho (1+rho|q|+rho|k|)^K, by the scaling of the pages. So each step gains rho/|x|, and J' steps give rho^(J'), which beats the fixed negative powers of rho. If a factor has at least two marks it is already small by induction. In (3.1) the direction x lies in R^4, hence in the plane, so ordinary partial integration in the plane applies. Bulk bridges and closures cost fixed powers of rho and keep the smallness. Integration of (1.5) from 0 gives the bound. QED

## 7. Proof of Theorem A

**Step 1. The limit exists on a circle.** Let |z| = d with c d < 1. By (6.4) and Proposition 8(a) the kernels X_rho(p) and Y_rho(p) without soft legs converge for rho to infinity, uniformly on the circle, with error O(rho^(-2+cd)) and O(rho^(-1+cd)).

**Step 2. The limit is the massless sum.** By Proposition 6 the kernel is the sum of the cut-off graphs. By Lemma 4 it is the massless sum plus terms with nonzero exponents plus o(1). By Lemma 5 the limit is the massless sum with the counterterms P(z) of the source.

**Step 3. The limit is regular at z = 0.** For fixed rho the kernel is meromorphic in |z| < z_0 with a pole at most at 0. By (toll) it has a finite limit at 0, so it is holomorphic in |z| < z_0. By Cauchy's formula uniform convergence on |z| = d gives uniform convergence on |z| <= d, with the same rate, to a holomorphic function X_inf(z, p). The massless sum is meromorphic in |z| < z_0 with a pole at most at 0 and equals X_inf on the circle, so it equals X_inf for 0 < |z| <= d. Hence the massless sum with the source counterterms is finite for z to 0, and its limit is the limit of the source kernels at z = 0 for rho to infinity. Since d can be chosen as small as we like, the rate is O(rho^(-2+eta)) for every eta > 0 (for marks O(rho^(-1+eta))).

**Step 4. The counterterms are the conventional ones.** By (ice, back) and Step 3 the source counterterms satisfy (i), (ii) and (iii) of (C3). Let P' be another solution and n the first order with P'_n != P_n. All graphs of order n with a counterterm of order below n agree. A counterterm of order n occurs in order n only as a single vertex, since every other vertex has positive order (for marks, every bulk vertex). Lines from this vertex to itself give scaleless integrals, which are zero in the massless sum. So the difference of the two massless sums of order n is P'_n - P_n, evaluated at the external momenta. It is finite for z to 0 and a polynomial in 1/z without constant term. So it vanishes at all momenta without vanishing partial sums. These are dense in the conservation plane when there are at least three legs, or two legs with p != 0, and for marks with at least one leg. So the polynomial vanishes. The cases with fewer legs are a bulk vertex with one leg, which is a homogeneous polynomial of degree 3 or 2 at momentum 0, and a mark vertex without legs, which is a homogeneous polynomial of degree h >= 1 in no variables. Both are zero. The argument is made with momenta in R^N for every N, so the counterterms agree also in the tensor structures that vanish in four dimensions. So P' = P. QED

For momenta in R^N the proofs of Sections 4 to 6 and Steps 1 to 3 apply without change.

## 8. Proof of Theorem B

Let S be a set of marks at distinct points and take no legs. Operators of dimension 0 are multiples of the unit, have no legs, and factor out on both sides in the same way. So let all h_i >= 1.

For |S| = 1 the kernel tends to 0 by Proposition 8(b) on |z| = d, and by Step 3 of Section 7 also at z = 0. The conventional one-point graphs have no scale and are 0.

Let |S| >= 2. For fixed rho the kernel X_{S,rho}(z) is holomorphic in |z| < z_0. The single marks and the bulk kernels are holomorphic there by (toll). The right side of (1.5) and its integral from 0 converge uniformly for z in compact subsets of |z| < z_0. For this the bounds for rho <= 1 in Proposition 8 are applied on a circle and extended to the disc by the maximum principle. By Proposition 8(b) X_{S,rho}(z) converges for rho to infinity uniformly on |z| = d, with error O(rho^(-1+cd)). By Cauchy's formula the convergence is uniform on |z| <= d and the limit is holomorphic. By Proposition 6, Lemma 4 (case P) and Lemma 5 the limit on the circle, and then for 0 < |z| <= d, is the sum of the massless graphs with the source counterterms. By Theorem A these are the conventional counterterms. So

    lim_{rho to inf} X_{S,rho}(0) = lim_{z to 0} (massless D-dimensional sum with MS-bar counterterms).

The left side is `irRemoved` by (S6). The right side is the conventional coefficient (C4). Local uniformity and derivatives in the points follow from the same statements in Proposition 8. Moments are obtained from connected coefficients by the same exponential formula on both sides. QED

## 9. Proof of the Corollary

The conventional OPE coefficients are defined from the conventional correlations by the same reading as in the source: for given input and output cutoff they are the coefficients for which the product, tested against further separated insertions, has the short-distance expansion through that cutoff. By (S7) the submitted OPE coefficients are the unique family determined in this way by `graphCorrelation`. By Theorem B the raw correlations agree for all orders, arities, labels and separated points. So the OPE coefficients agree for every output cutoff. Also by (S7) the conversion into scheme X (coupling series and field frame) is determined by the raw coefficients and by the fixed position prescription. Equal raw coefficients give the same conversion and the same converted coefficients C^X_{n,k} and OPE^X. The gauge group enters only through its structure constants and its metric, so the argument applies to each admitted group. QED

Powers of the coupling: a connected graph of order n without legs for k marks, with bare vertices only and with r_i legs at mark i, has 2E = sum r_i + sum over vertices of (order + 2) and L = E minus the number of vertices. So L = (n + sum r_i)/2 with n the order carried by the bulk vertices. For two insertions of tr F^2 the leading term has two lines and L = 1. The interaction parts of tr F^2 of relative order j have 2 + j legs, so odd total orders vanish and the leading correction is of relative order g^2.

## 10. Proof of Theorem C

Let a and a' be local polynomial seeds of dimension h, given in every dimension N = 4+2m, that agree for momenta and polarizations in R^4. An example is a pair of expressions that are related by an identity valid only in four dimensions. For seeds independent of z the renormalized insertion exists by (S4). The proof also covers seeds that are analytic in z with a(0) = a'(0) on R^4 (such as a factor D/4) whenever the renormalized insertion in the sense of (C3) exists. Let Y and Y' be the renormalized mark kernels at infrared length rho, and let D_n = Y'_n - Y_n at z = 0 on R^4.

**The flow at z = 0 closes in four dimensions.** The total kernels are holomorphic at z = 0, and so are the coefficients of (1.4). Take m = 0 in (1.2) and let z tend to 0. The radial part is gage(0) int_0^inf r (1/r) F'(r) dr = -(F(inf) - F(0)) = F(0). At r = 0 the extra directions are equivalent, and their weights 1 + 1 + 2(z-1) add up to 0. The factor tenorK is (2 pi)^(-4). So the rule becomes integration over R^4 with trace 4, applied to the restriction of the total kernel to R^4. The kernels are holomorphic in z with uniform polynomial bounds, so the limit can be taken inside. So D satisfies the linear equation (1.4) at D = 4 with the common renormalized bulk kernels.

**A scale-independent kernel is local.** The total kernel at z = 0 has the form rho^(mass-h) u(y + log rho, rho k), where u(t,k) is a polynomial in t with coefficients smooth in k. This comes from the pages exp(-2zl(y + log rho)) and the cancellation of the poles. Suppose such a kernel does not depend on rho. Then u(y+s, k) = e^(s(h-mass)) u(y, e^(-s) k). Compare Taylor coefficients of degree j in k at 0. The left side is a polynomial in s, the right side is exp(s(h - mass - j)) times a constant. So only j = h - mass remains, and its coefficient does not depend on y. Subtract this Taylor term. The remainder v vanishes to order h - mass + 1 at k = 0 (to order 0 if h < mass), satisfies the same relation, and v(y+s,k) = O(e^(-s)) for s to infinity (or O(e^(s(h-mass))) with h < mass). A polynomial in s that tends to 0 is 0. So the kernel is a homogeneous polynomial of degree h - mass, independent of rho and y.

**Order 0.** At order 0 there are no bulk vertices, and the kernel is exp(Delta_rho) a. Each closure of a polynomial with one line contributes an independent integral over a in [0,rho^2] of a^(-b/2 - z - 1) with an integer b >= 2, the mass removed by the closure. Its value has the factor 1/(-b/2 - z), regular at z = 0. So there are no poles and no counterterms, and D_0 is obtained by four-dimensional closures from a'(0) - a(0) = 0. So D_0 = 0.

**Induction.** Let n >= 1 and suppose that constants have been found such that D - sum_{m<n} g^m sum_j c_j^(m) Y[m_j] vanishes below order n, where m_j runs over a basis of the local monomials of dimension h with fixed D-dimensional lifts, and Y[m_j] is the renormalized insertion. Call the order-n part of this difference D_n again. By (1.4) its derivative in log rho is Close(D_n), since the bridge terms contain lower orders. Consider the largest number of legs for which D_n is not zero. There the derivative is 0, so this component is a homogeneous polynomial of degree h - mass. It is a combination of the monomials m_j with this number of legs. Subtract g^n sum c_j^(n) Y[m_j] with these constants. This changes order n by the zero-order kernels exp(Delta_rho) m_j, which have the same component at this number of legs and otherwise fewer legs. So the largest number of legs drops. After finitely many steps D_n = 0. The constants do not depend on rho and y.

Hence Y' = Y + sum_{n>=1} g^n sum_j c_j^(n) Y[m_j]. The equation (1.5) is linear in each single mark, so the same relation holds for all correlations at separated points. QED

In words: a conventional calculation that uses other D-dimensional representatives of the operators, for example another way to write the traces, is related to the submitted basis by a constant invertible matrix of the form 1 + O(g) on the space of all local monomials of dimension h. This is the finite renormalization usually used to treat evanescent operators. In Theorem B the same representatives are used on both sides, so no such matrix is needed.

## 11. What is and what is not covered

* Covered: every admitted gauge group, every order, arity, finite input list, output cutoff, separated points. Overlapping and nested subtractions are covered because no graphwise forest formula is needed. The counterterm sum is characterized by finiteness and locality.
* The proof uses the source theorems listed in (S1)-(S7) as they stand in the pinned repository. They were read by hand, not recompiled, and the translation into (1.1)-(1.5) is not machine checked. The whole result rests on this reading. Appendix A quotes the statements so that it can be checked.
* The points are distinct. Contact terms at coinciding points, exceptional momenta and on-shell limits are not covered.
* The operator labels are those of the source, including gauge-variant local monomials in Theorem C. No statement is made here that a particular conventional basis (for example one adapted to the equations of motion or to the stress tensor) has particular Ward identities. Such identities hold on one side exactly if they hold on the other, since the coefficients are equal.
* The equality concerns the perturbative reference. The distance between this reference and the nonperturbative Wilson construction is the subject of YM-D16 and is not discussed.

## 12. Earlier statements and what is new

* The informal manuscript of the group (Sections 82 and 85.2, Theorem 87.1) claims agreement with MS-bar at every order. Section 85.2 already states the equality of the two orders of limits for separated correlations: "For the separated physical correlations considered here, the two orders of limits agree." It also says that "our results use exactly full-space DR integrations in the stated massless, separated convention" and that "specializing and taking the ordinary IR limit commute for these pinned products". Its argument uses power bounds in the infrared length on a small disc in e and Cauchy's integral. Propositions 7 and 8 and Steps 1 and 3 of Section 7 re-derive this outline for the flow of the Lean source, and the idea is not claimed as new. The massless integral of the manuscript is the limit of integrals with a temporary end of the Schwinger scales, with the short scales continued first. It adds: "We don't claim results for arbitrary other prescriptions resolving that ambiguity". New here are the identification of the objects defined in the Lean files, the proof that the infrared limit is Speer's analytic continuation (Lemmas 4, 4a and 5), the uniqueness argument that identifies all counterterms without graph counting, the statement for amputated kernels, and Theorem C.
* The assessment says: "The remaining all-order comparison with conventional dimensional renormalization is not finished."
* Public issue #6433 withdrew an earlier all-order identification and states that "equating `City.L0` with conventional unbounded Landau-gauge MS-bar remains open" (MS-bar is typeset with an overline there). Theorems A and B prove this equality. The cut-off 1 - H on the full transverse line, which was the obstacle named there, is (1.1).
* Published work. Froeb, Holland and Hollands (arXiv:1511.09425) prove all-order bounds and Ward identities for correlation functions of composite operators in Yang-Mills theory with flow equations, at separated points. Their scheme is fixed by boundary conditions of the flow, and no comparison with MS-bar is made. This is the closest published theorem on the flow side. Efremov, Guida and Kopper (arXiv:1704.06799) prove renormalizability of SU(2) Yang-Mills theory with flow equations and bounds for massless correlation functions at nonexceptional momenta. They use momentum cut-offs. The bounds in Section 6 are of this type, but at fixed complex dimension and for the source flow. Kopper and Smirnov (Z. Phys. C 59 (1993) 641) treat analytic regularization and minimal subtraction with flow equations. That paper could not be opened. A search listing describes it as restricted to massive Euclidean phi^4 theory. Sonoda (arXiv:hep-th/0612294) conjectures the equivalence of a flow-equation parameterization with MS for the phi^4 theory. Baldazzi, Percacci and Zambelli (arXiv:2009.03255) reproduce MS-bar for scalar theories at one and two loops with special regulators. Trinchero (arXiv:2202.03294) uses a momentum measure tied to dimensional regularization for a scalar theory. None of the opened papers treats this reference or all-order MS-bar in Yang-Mills theory with an infrared cut-off.
* Public issue #7308 compares the source line with the Schwinger form of the Landau propagator exactly, with its infrared remainder, and proves all-order identities that assume a scheme conversion. Public issue #8892 computes a two-loop nested ghost self-energy and the infrared asymptotics of the source line. Its overlap with the two-loop test of claim 3 is acknowledged. Public issues #4998 and #6848 give one-loop results. #7308 and #8892 state that the all-order equivalence of the source subtraction with MS-bar is still open, and #4998 and #6848 do not claim it. None of these results is used in the proof.

## Appendix A. Lean statements behind (S4) to (S6)

The lines are copied from the pinned commit with their line numbers. Comments in the code are those of the source. `Mob G` is a family of kernels, one for each test sector m, on lists of legs. `dotty` is the punctured neighbourhood filter of 0, and its variable is z.

**A.1 Scaling of the pages.** With s = log rho, `plow a s F` is rho^(a + mass) F(rho k). `vamp z h l` is -h - 2zl. So page l at scale s is rho^(mass - h - 2zl) F_l(rho k), as in (S4), and `hikeP` adds the factor exp(-2zly). `Trail F J a` says that the s-derivative of `plow a s F` is `plow a s J`.

`lean/YM/MS/Alps/Easy.lean`

      11  def amount (a:ℂ)(t:ℝ): ℂ:= Complex.exp ((t:ℂ)*a)
      12  def mass (l:Legs (Mode (Cfield G m) P)): ℤ:= fieldDim wfield l
      13  def sr (t:ℝ) : Legs (Mode A P)→ Legs (Mode A P):= List.map (fun i=> (i.1,Real.exp t • i.2))
      14  def plow (a:ℂ)(t:ℝ)(F:Mob G): Mob G := fun _ l=> amount (a+(mass l:ℂ)) t * F _ (sr t l)

`lean/YM/MS/Hem/Choose.lean`

       4  def toll (z:ℂ)(ℓ:ℕ): ℂ:= -(2:ℂ)*z*ℓ
       5  def vamp (z:ℂ)(h ℓ:ℕ): ℂ:= -(h:ℂ)+toll z ℓ

`lean/YM/MS/Hem/Goal.lean`

      25  structure Trail (F J:Mob G)(a:ℂ): Prop where
      26     derive s: speed (fun s=> plow a s F) ( plow a s J) s

`lean/YM/MS/Pearl/Broach.lean`

      17  def weight (x:ℂ)(ℓ:ℕ)(y:ℝ): ℂ:=amount (toll x ℓ) y
      18  def hikeP (x:ℂ)(h ℓ:ℕ)(y t:ℝ)(f:Mob G): Mob G:= weight x ℓ y • plow (vamp x h ℓ) t f

`lean/YM/MS/Pearl/Flats.lean`

      11  abbrev Coat (G:Gauge):=ℂ→Mob G
      12  abbrev Flats (G:Gauge):= ℕ →₀ Coat G
      13  def Parade (F:Flats G)(h:ℕ)(y s:ℝ): Coat G:= fun i=> F.sum (fun ℓ F=> hikeP i h ℓ y s (F i))

**A.2 The four properties of a solution.** `Joint` collects them. `advance` is the flow equation for each page. `toll` is the finite limit of the sum of the pages for z to 0, for every y and s, on one disc for all sectors. `ice` says that the counterterm is a combination of z^(-m) with m > 0. `back` says that it is invariant under `plow (-h)`, so it is homogeneous of degree h - mass. A smooth homogeneous function of this kind is a polynomial, by the Taylor argument in the proof of Proposition 6. `sip` is the limit of page 0 for rho to 0.

`lean/YM/MS/Dock/Earn.lean`

      15  abbrev Return (F:Flats G)(f:Coat G)(h:ℕ): Prop:= ∀ᶠ i in dotty, Wind (fun t=>plow (-(h:ℂ)) t (F 0 i)) atBot (f i)
      16  abbrev Count (p:Coat G)(h:ℕ): Prop:= ∀ i, Home (p i) h
      17  structure Joint (h:ℕ)(J X: Flats G)(B P:Coat G): Prop where
      18      advance: Vibe h X J -- yes order
      19      toll: Stay h X
      20      wet: Merg X
      21      ice: Cool P
      22      worth: mer P
      23      back: Count P h
      24      sip: Return X (B+P) h

`lean/YM/MS/Pearl/Ivy.lean`

      12  abbrev Vibe (h:ℕ)(F H: Flats G): Prop:=∀ᶠ i in dotty, ∀ ℓ,Mell.Trail (F ℓ i) (H ℓ i) (vamp i h ℓ)
      13  abbrev Stay (h:ℕ)(F: Flats G): Prop:= ∀ y t,Live (Parade F h y t)

`lean/YM/MS/Shine/Heart.lean`

      11  abbrev Lift (f:ℂ→Mob G)(H:Mob G): Prop:=∃ g:ℂ→Mob G,∃ R:ℝ,0<R ∧ Hol (disc R) g ∧ g=ᶠ[dotty] f ∧ g 0=H
      12  abbrev Live (f:ℂ→Mob G): Prop:=∃ H:Mob G, Lift f H

`lean/YM/MS/Shine/Purity.lean`

      10  def Ice (m:ℕ)(F:Mob G)(i:ℂ): Mob G:= i⁻¹^m • F

`lean/YangMills/WilsonProof/NativeSupport/YM/MS/Shine/Purity.lean`

      15  def cone (G:Gauge): Submodule ℂ (ℂ→Mob G):= Submodule.span ℂ { f| ∃ m:ℕ,0<m ∧∃ F:Mob G,f=Ice m F}
      16  abbrev Cool (f:ℂ→ Mob G): Prop:= f∈cone G

`lean/YM/MS/Hem/Foundation.lean`

      38  def Home (F:Mob G)(h:ℕ): Prop:= ∀ t:ℝ, plow (-(h:ℂ)) t F=F

`lean/YangMills/WilsonProof/NativeSupport/YM/MS/Shine/Perch.lean`

      23  def Wind (a:I→Mob G)(f:Filter I)(F:Mob G): Prop:=∀ m w, Tendsto (fun i=> a i m w) f (𝓝 (F m w))

**A.3 The recursion.** `program` is half the sum over ordered pairs of bridges and `platform` is the sum of bridges with a bulk factor. `Bob` puts `J + step0 G X` in the first place of `Joint`, where `step0` is the closure with the shell at rho = 1, which raises the page by one. The pin `i=0` in `leader` says X_0 = 0. This is (1.3) and (1.4).

`lean/YM/MS/Dock/Recipes.lean`

       6  def shortB (n:ℕ) := (antidiagonal n).filter fun p=> p.1<n ∧ p.2<n
       7  def shortM (n:ℕ) := (antidiagonal n).filter fun p=> p.2<n

`lean/YangMills/WilsonProof/NativeSupport/YM/MS/Dock/Recipes.lean`

      17  def program (G:Gauge) : Drive G:= fun k X=> (2:ℂ)⁻¹ • ∑ i∈ shortB k, drive0 G ( X i.1) ( X i.2)
      18  def platform (F:T (Flats G)): Drive G:= fun k X=> ∑ i∈ shortM k,drive0 G ( F i.1) (X i.2)
      29  abbrev leader (G:Gauge)(X:T (Flats G))(B q:T (Coat G)):= LPT (program G) (fun i=>i=0) true 0 4 B X q
      30  abbrev comet (h:ℕ)(g:ℤ)(B:T (Flats G))(a:T (Coat G))(X:T (Flats G))(q:T (Coat G)):= LPT (platform B) (fun _=>False) false g h a X q

`lean/YM/MS/Dock/Make.lean`

      26  abbrev step0 (G:Gauge):= CycleN (A0 G 0)
      32  abbrev Bob (b:Bool)(n:ℕ)(i:ℤ)(r:ℤ)(J X:Flats G)(f p:Coat G): Prop:= Joint n (J+step0 G X) X f p∧ ClockD b i r X∧ Cap0 b i r p

`lean/YM/MS/Dock/Dance.lean`

      23  abbrev drive0 (G:Gauge):= TreeN (A0 G 0)

`lean/YM/MS/Train/Profile.lean`

      14  def swamp (U:Rip G) : MH (Coat G) := tapeL fun i=> feeD i • port i U
      15  def CycleN (U:Rip G) : MH (Flats G):= blast 1 (swamp U)
      16  def TreeN (U:Rip G) : Signal.Pair (Flats G) := explode (tapeB ( squad U))

`lean/YM/MS/Dock/Assembly.lean`

      15  def sings (b:Bool) (t:ℤ) (h:ℕ) (f:Coat G) (C: Prop) (J:Flats G)(X:Flats G)(p:Coat G): Prop:= ((∃ r:ℤ,Bob b h t r J X f p)) ∧ (C→ X=0)
      16  abbrev PathD (D:Drive G)(p:ℕ→ Flats G)(a: T (Coat G))(P:T (Coat G))(K:Pin)(b:Bool)(t:ℤ)(h:ℕ)(i:ℕ) : Prop := sings b t h (a i) (K i) (D i p) (p i) (P i)
      34  abbrev LPT (D:Drive G)(K:Pin)(b:Bool)(t:ℤ)(h:ℕ)(B: T (Coat G))(F:T ( Flats G))(q:T (Coat G)): Prop:= ∀ n:ℕ, PathD D F B q K b t h n

`lean/YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Leading.lean`

     109  theorem preparation : leader G (bulk G) (gloss (pulseX G)) (bulkCT G) := fun n=>
     132  theorem contracted (a : ℕ → Mob G) (hp : ∀ i, VertexOK false h (a i)) :
     133      comet h 0 (bulk G) (gloss a) (sectorMark G h a) (sectorCT G h a) := fun n=>

**A.4 Several marks.** `mend` is the integral over scales from minus infinity to x, and nothing is subtracted. `pinTower` sums the iterated closures, so `joined` is the integrated form of (1.5).

`lean/YM/MS/Hem/Glory.lean`

      10  def mend (U: ℝ→Mob G)(x:ℝ): Mob G:= fun m l=> ∫ t in Iic x,U t m l

`lean/YM/MS/Graphical/IntegratePins.lean`

      14  def integratePins (F : Schedule G) : Schedule G := fun t z=> mend (fun x=> F x z) t

`lean/YM/MS/Graphical/DeepClusters.lean`

      12  def runCloses (y : ℝ) (F : Schedule G) (n : ℕ) := (integratePins ∘ closeAt y)^[n] (integratePins F)
      13  def pinTower (y : ℝ) (F : Schedule G) (n : ℕ) := ∑ i∈ Finset.range (n+1), runCloses y F i

`lean/YM/MS/Graphical/ManyRoot.lean`

      24  abbrev groupedTree (bulk side : ℕ → Schedule G) (n : ℕ) := ∑ i ∈ Domain.paths n 0,
      25     treeAt (bulk (n-i)) (side i)
      26  abbrev Packets (G : Gauge) (I : Type):= Finset I → ℕ→ Schedule G
      27  def touchPair (T : Packets G I) (s t : Finset I) (n : ℕ) : Schedule G :=
      28    ∑ i ∈ antidiagonal n, joinAt (X.sepCost s t) X.y (T t i.1) (T (s \ t) i.2)
      29  def links (side : ℕ→Schedule G) (T : Packets G I) (s : Finset I) (n : ℕ) :=
      30    groupedTree X.bulk side n + ∑ t ∈ picks s, touchPair X T s t n

`lean/YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/ManyRoot.lean`

      71  lemma joined (hp : 2 ≤ s.card) (n : ℕ) : X.clusters s n=
      72      pinTower X.y (X.links (X.clusters s) X.clusters s n) (X.budget n s) := by

**A.5 The submitted number.** `regularPart` is the limit for z to 0 at fixed scale. `irRemoved` then lets the scale t = log rho go to infinity, without legs. This is the order of limits in Theorem B.

`lean/YM/MS/Graphical/PricePin.lean`

      13  def regularPart (F : Schedule G) (t : ℝ) : Mob G := fun m w=> limUnder dotty (fun z=> F t z m w)

`lean/YM/MS/Graphical/Panels.lean`

      27  def irRemoved (x : I→Tone.QP) (s : Finset I) (k : ℕ): ℂ := limUnder atTop (fun t:ℝ=> regularPart (Population.clusters (allScale X u y x) s k) t 0 [])
      28  
      29  def fullGraph (x : I→Tone.QP) := Puff.Mom.bouquet (irRemoved X u y x)

**A.6 Smoothness and growth.** `kPrice` is the bound `fell` with constant scale and constant cost 1. `Bound` controls every derivative by a power of the weight 1 + |p|.

`lean/YM/MS/Rock/StarRy.lean`

      17  abbrev kPrice (F:Mob G): Prop:= fell 0 (fun _:Unit=> 1) (fun _=>F)

`lean/YM/MS/Rock/Fell.lean`

      13  def fell (z:UScale I)(a:I→ℝ)(f:I→Mob G): Prop:= ∀ m (E:Type)[NormedAddCommGroup E][NormedSpace ℝ E][FiniteDimensional ℝ E], ∀ w:Wire (Cfield G m) E (SectorP m), veg z (fun i=>fieldVal (f i m) w) a

`lean/YM/MS/Arc/Terrain.lean`

      19  abbrev veg (z: UScale I)(f: I→ E→F) := Bound (path z) f

`lean/YM/MS/Symbol.lean`

      66  abbrev Bound (f : Kern ι E F) (g : ι → ℝ) := Costs S.full S f (fun i _ => g i)
