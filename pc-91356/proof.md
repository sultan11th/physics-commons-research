# Standard triple bubbles are the unique perimeter minimizers in hyperbolic three-space

## 0. Statement, conventions, cited facts

**Theorem 1.** Let `v1,v2,v3` be any positive finite numbers. Let `E1,E2,E3` be disjoint measurable subsets of `H^3` with finite perimeter and volumes `v_i`, and let `E0` be the complement of their union. Then `P(E) = (1/2) sum_{i=0..3} Per(E_i) >= I(v)`, where `I(v)` is the perimeter of the standard triple bubble with these volumes. Equality holds only if `E` is, up to null sets, the image of the standard triple bubble under an isometry of `H^3`. The cells may be disconnected and unbounded.

**Model.** `R^{3,1}` has points `x=(X,t)` and the form `<x,y> = X.Y - t s`. `H^3 = {<x,x>=-1, t>0}`, with volume measure `dμ`, and `cosh d(x,y) = -<x,y>`. Put `o=(0,1)`, `J=diag(1,1,1,-1)`. A vector is future timelike if `t>|X|`. Two facts are used all the time. For future timelike `c` and `x` one has `<c,x><0`. Sums of future timelike vectors with positive coefficients are future timelike.

**Scores.** A score family is `s_i(x)=<c_i,x>+β_i`, `i=0..3`, with `c_0=0`, `β_0=0`. Its partition has the cells `E_i={s_i>s_j for all j≠i}`. We write `c_ij=c_i-c_j`, `β_ij=β_i-β_j`, and `Γ_ij` for the interface between `E_i` and `E_j`. On `H^3` the gradient of `s_i-s_j` has square length `<c_ij,c_ij>+<c_ij,x>^2`, which equals the constant `ℓ_ij^2=<c_ij,c_ij>+β_ij^2` on `Γ_ij`. We write `c` for the 3×4 matrix with rows `c_1,c_2,c_3`. In the splitting `R^3+Ro` we write `c_i=(σ_i,a_i)`, so `s_i=σ_i.X-a_i t+β_i`. For an edge `e={i,j}` of the complete graph on `{0,1,2,3}` let `e_e` in `R^3` be `e_i-e_j` with `e_0=0`, and for `z=(z_1,z_2,z_3)` put `z_e=z_i-z_j`, `z_0=0`.

**Standard bubbles.** The conformal sphere `S^3` is the projectivised null cone of `R^{3,1}+R`, and `H^3` is its slice `{(x,1)}`. A Möbius image of the regular four cell partition has interfaces orthogonal to unit vectors `n_ij=n_i-n_j`, `n_0=0`. So `<n_i,n_j>` is the matrix `(I+J_3)/2`, where `J_3` is the all ones matrix. Write `n_i=(c_i,κ_i)`. Then the bubble is the score partition with `β_i=κ_i`, the interface `ij` has `ℓ_ij=1` and mean curvature `2(κ_i-κ_j)`, and `C J C^T = g* := (I+J_3)/2-κκ^T` for the matrix `C` with rows `c_i`. Finite positive volumes of the cells 1,2,3 mean that the `c_i` are future timelike and `κ_i>1` (arXiv 2611.01367, Section 3. In the other cases the set `{s_i>0}`, which lies in the union of the three finite cells, is empty or has infinite volume). The cell `i` and its curvature determine `κ_i`, and by Witt's theorem two such families with the same `κ` differ by an isometry of `H^3`. So we can take

    c*_i=(σ*_i,κ_i),  β_i=κ_i,  σ*σ*^T=(I+J_3)/2.        (0.1)

All four scores vanish at `o`, so `o` is a quadruple point.

**Cited facts.**

- (S) Wang, arXiv 2611.01367, Theorem 3.2. The map `κ -> v(κ)` is a smooth diffeomorphism from `(1,∞)^3` onto `(0,∞)^3`, and `D_κ v=-L_w` for a grounded weighted Laplacian with positive weights. So for each `v` the standard bubble exists and is unique up to isometry.
- (R) Milman and Neeman, arXiv 2205.09102. In `R^3` standard triple bubbles minimize total perimeter for all volumes. Existence and uniqueness up to isometry of the standard bubble in `R^3` for all volumes is due to Montesinos Amilibia, as quoted there in Section 1.
- (B) Resende de Oliveira, arXiv 2006.14929, Theorem 3. Isoperimetric clusters in a manifold of bounded geometry are bounded (up to null sets).

Perimeters and volumes are not changed by null sets, and all uniqueness statements are up to null sets.

## 1. Moments, facet weights, the standard bubble

For a cluster with finite first moments (or densities `f=(f_1,f_2,f_3)`, `f_i>=0`, `sum f_i<=1`) put `N_i=3∫_{E_i} x dμ`, a future timelike vector, and `N` the matrix with rows `N_i`, `N_i=(X_i,T_i)`.

**Lemma 1.1 (bathtub).** Let `c_1,c_2,c_3` be distinct future timelike vectors and `v` in `(0,∞)^3`. Among densities `f` with `∫f_i=v_i` and finite first moments, `sum <c_i,N_i(f)>` has exactly one maximizer, and it is a score partition with sites `c_i`.

*Proof.* `s_i<0` outside a compact set because `a_i>|σ_i|`. So `Φ(β)=3∫max_i s_i dμ` (the maximum includes `s_0=0`) is finite, convex and C^1, and `∂Φ/∂β_i=3|E_i(β)|`. The function `Φ(β)-3β.v` tends to infinity as `|β|->∞`, because `Φ>=0` and `|E_i|` is unbounded as `β_i->∞`. At a minimizer `|E_i|=v_i`. For any `f`, `sum_i<c_i,N_i(f)>+3β.v=3∫sum f_i s_i <= Φ(β)`, with equality only if `f_i` is the indicator of `E_i` almost everywhere. Ties are null sets because `s_i-s_j` is a nonzero analytic function. ∎

In what follows a *score partition* always has distinct sites, `c_1,c_2,c_3` future timelike, and `|E_i|>0` for `i=1,2,3`.

**Lemma 1.2.** For a score partition `ℓ_ij^2>0` for all pairs `i≠j`.

*Proof.* If `<c_ij,c_ij>+β_ij^2<=0` then `c_ij` is timelike, or null with `β_ij=0`. In both cases `|<c_ij,x>|>=|β_ij|` on `H^3` with a fixed sign of `<c_ij,x>`, so `s_i-s_j` has a weak sign and one of the two cells is null. ∎

Let `A={y=(Y',s): <y,y><=-1, s>0}` be the solid region bounded by `H^3`. Extend the scores to `A` by the same affine formulas and put `P_ij={y in A: s_i=s_j>=s_k for all k}`, and

    w_ij=3∫_{P_ij} δ(s_i-s_j) dy,    L_E=sum_e w_e e_e e_e^T.

**Lemma 1.3.** `N=L_E c`, that is `N_i=sum_j w_ij c_ij`. For a vector `e` with `<e,c_i>=0` for all `i` and every pair, `3∫_{Γ_ij}<e,x>^2/ℓ_ij dA=w_ij<e,e>`.

*Proof.* The extended cell `𝓔_i` in `A` (`i>=1`) is bounded. Apply the divergence theorem to a constant field `e` on `𝓔_i`. Through the facet to `𝓔_j` the outward flux is `-<e,c_ij>∫_{P_ij}δ(s_i-s_j)`. Through `E_i` in `H^3` the outward unit normal is `-x`, and `e` has the component `<e,x>` along `-x` since `<x,x>=-1`. So the flux is `∫_{E_i}<e,x>dμ`. The sum is zero for all `e`, which is the first claim. For the second take the field `<e,y>e` on `P_ij`. It is tangent to the hyperplane and to all sides of `P_ij`, because `<e,c_k>=0`. Its divergence is `<e,e>`, and its flux through `H^3` is `∫_{Γ_ij}<e,x>^2/ℓ_ij dA`, since `δ(s_i-s_j)dμ=dA/ℓ_ij` on `H^3`. ∎

**Half ball coordinates.** Write `y=(ξ,1)/z`, `z>0`, `Y=(ξ,z)` in `R^4`. Then `A={|Y|<=1, z>0}`, `H^3={|Y|=1, z>0}`, `dy=z^{-5}dY`, and `s_i=ŝ_i/z` with `ŝ_i=σ_i.ξ-a_i+β_i z` affine in `Y`. So cells and facets become convex polyhedral sets intersected with the half ball. For `|ξ|<=1` and `z` small we have `ŝ_i<0` for `i>=1`, since `a_i>|σ_i|`. Hence all facets stay in `z>=z_0>0` and are compact. Also

    w_ij=3(|σ_ij|^2+β_ij^2)^{-1/2} ∫_{P_ij} z^{-4} dH^3(Y).        (1.1)

**Lemma 1.4.** `w_ij>0` if and only if `Γ_ij` has positive area.

*Proof.* If `Γ_ij` has positive area then near an interior point of `Γ_ij` the set `P_ij` has positive measure. Conversely let `P_ij` have positive 3-measure. In the hyperplane `{ŝ_i=ŝ_j}` of dimension 3 the set `K'={ŝ_i=ŝ_j>=ŝ_k,ŝ_l}` is given by two linear inequalities. So with each of its points `K'` contains a line, in a fixed direction. Start at an interior point of `P_ij` with `|Y|<1` and follow this line. It leaves the ball `|Y|<=1`. It cannot reach `z=0` inside the ball, because there `ŝ_0` is strictly larger than the other three. So it meets the sphere `|Y|=1` in `z>0`. Doing this for all starting points in a small open set gives positive area of `K'∩{|Y|=1, z>0}=Γ_ij`. ∎

**Lemma 1.5 (regularity).** Near a score partition the map `(c,β)->(|E_i|,N_i,L_E)` is continuous, and `(|E_i|,N_i)` is C^1. The function `Φ(c,β)=3∫max_i s_i dμ` is C^2, and for a C^2 path

    d²/dτ² ∫max_i s_i dμ = sum_i∫_{E_i} s̈_i dμ + sum_{i<j}∫_{Γ_ij}(ṡ_i-ṡ_j)^2/ℓ_ij dA.        (1.2)

With volumes `v` fixed, `β` is a C^1 function of `c`.

*Proof.* Let the scores depend on a parameter `u` (in the C^2 case, twice continuously differentiable). All integrals below are over a fixed compact set, because for `i>=1` the cells stay bounded for `u` near `u_0`, and the terms with `i=0` vanish since `s_0=0`.

*Step 1, no degenerate junctions.* For `j≠k` both different from `i`, the set `{s_i=s_j=s_k}` is a null set in the surface `{s_i=s_j}` of `H^3`. Otherwise `s_i-s_k` vanishes on an open part of this surface. An open part of the surface spans the hyperplane `{s_i=s_j}` of `R^{3,1}`, so `s_i-s_k` is a multiple of `s_i-s_j`. Then `s_i,s_j,s_k` are, up to a common summand, three multiples of one function. At each point the one with the middle factor is not strictly the largest, so its cell is null. This is excluded for score partitions. In the same way `{s_i=s_j=s_k}` is null in the hyperplane `{s_i=s_j}` in `A`.

*Step 2, derivative of an integral over a cell.* Let `g=g(u,x)` be continuous and C^1 in `u`, and `Ψ_i(u)=∫_{E_i(u)}g dμ`. Let `χ_ε` be a smooth nondecreasing function on `R`, 0 for arguments below `-ε` and 1 above `ε`, and `Ψ_i^ε(u)=∫gΠ_{j≠i}χ_ε(s_i-s_j)dμ`. Then `Ψ_i^ε->Ψ_i`, and

    ∂_uΨ_i^ε=∫∂_ug Π_jχ_ε(s_i-s_j)dμ+sum_{j≠i}∫g(ṡ_i-ṡ_j)χ_ε'(s_i-s_j)Π_{k≠i,j}χ_ε(s_i-s_k)dμ.

By the coarea formula the j-th term is the average, with the weight `χ_ε'(λ)dλ` of total mass 1 on `|λ|<=ε`, of the integrals of `g(ṡ_i-ṡ_j)Π_kχ_ε(s_i-s_k)/|∇(s_i-s_j)|` over the surfaces `{s_i-s_j=λ}`. On such a surface `|∇(s_i-s_j)|²=<c_ij,c_ij>+(β_ij-λ)²`, which is bounded below by a positive constant for `u` near `u_0` and small `ε`, by Lemma 1.2. Let `u_n->u` and `ε_n->0`. The surfaces converge smoothly on compact sets, and the products of the `χ` converge to the indicator of `{s_i>s_k}` for all `k≠i,j`, except on the null set of Step 1. By dominated convergence the j-th term converges to `∫_{Γ_ij}g(ṡ_i-ṡ_j)/ℓ_ij dA`. Since this holds for all such sequences, `∂_uΨ_i^ε` converges locally uniformly in `u`, and the limit is continuous. So `Ψ_i` is C^1 and

    ∂_uΨ_i=∫_{E_i}∂_ug dμ+sum_{j≠i}∫_{Γ_ij}g(ṡ_i-ṡ_j)/ℓ_ij dA.

Triple lines and quadruple points need no further attention. They are null sets in the interfaces, and their motion does not enter the first derivative of an integral over a cell.

*Step 3, conclusions.* `g=1` and `g=x` give the statement for `|E_i|` and `N_i`. `max_is_i` is Lipschitz in `u`, and its derivative is `ṡ_i` on `E_i`, so the first derivative of `∫max_is_i` is `sum_i∫_{E_i}ṡ_i`. Step 2 with `g=ṡ_i`, summed over `i`, gives (1.2), because the pair `i,j` contributes `∫_{Γ_ij}(ṡ_i(ṡ_i-ṡ_j)+ṡ_j(ṡ_j-ṡ_i))/ℓ_ij`. All second derivatives are continuous, also mixed ones, by the same formula with two parameters. The weight `w_ij` is the integral over the part `P_ij` of the hyperplane `{s_i=s_j}` in `A`, with the constant density `3` over the Euclidean length of the gradient of `s_i-s_j`. This length is positive since the sites are distinct. The hyperplanes converge, and the indicators of `P_ij` converge outside the null set of Step 1, so `w_ij` is continuous. The Hessian of `Φ` in `β` is `3 sum_{i<j}(∫_{Γ_ij}1/ℓ_ij dA)e_e e_e^T`. If it is degenerate, then there is a proper subset of labels whose cells have no interface of positive area with the other cells. The union of these cells would have perimeter zero in the connected space `H^3`, which is impossible. So the Hessian is positive definite, and the last claim is the implicit function theorem. ∎

**Lemma 1.6 (standard bubble).** Let `E*` be the standard bubble (0.1) with volumes `v`, `L=L(v):=L_{E*}` with weights `w*_ij`, and `K=L^{-1}`. Then all `w*_ij>0`, all entries of `K` are positive, `D_κ v=-L`, `∇I=2κ`, `D²I=-2L^{-1}`, `N*=L c*`, and `I(v)=-tr(L g*)=-tr(K N*JN*^T)`.

*Proof.* At `o` all scores vanish and the vectors `σ*_i-σ*_j` are those of a regular simplex. So near `o` all six interfaces are present with positive area, and `w*_ij>0`. `L` is a grounded Laplacian with all weights positive, so `L` is an irreducible M-matrix and `K>0` entrywise. All scores vanish at `o`. So `P_ij` is a cone with apex `o`, cut by `A`. The flux of `y-o` through its sides is zero and its divergence in `P_ij` is 3. Hence `w*_ij=3∫_{P_ij}δ=∫_{Γ_ij}<x-o,x>dA=∫_{Γ_ij}(t-1)dA`, with `ℓ_ij=1`. If `κ` varies with `σ*` fixed, then `ṡ_i=-(t-1)κ̇_i`, so `v̇_i=-sum_j(κ̇_i-κ̇_j)∫_{Γ_ij}(t-1)dA=-(Lκ̇)_i`. The standard bubble is stationary, its interfaces have mean curvature `2(κ_i-κ_j)` and meet at 120 degrees, so the first variation of perimeter along any smooth variation is `sum_i 2κ_i v̇_i`. This gives `∇I=2κ` and `D²I=2Dκ/Dv=-2L^{-1}`. `N*=Lc*` is Lemma 1.3. For the field `∇t` on `H^3` one has `∇²t=t g`. The first variation of area is `2 sum_{i<j}∫_{Γ_ij}t`, and `v̇_i=3∫_{E_i}t=T*_i`. So `2sum∫_{Γ_ij}t=2κ.T*=2κ^TLκ=2sum_e w*_eκ_e^2`. Hence `-tr(Lg*)=-sum_e w*_e(1-κ_e^2)=sum_e∫_{Γ_e}(t-(t-1))=I(v)`. Finally `tr(KN*JN*^T)=tr(K L g* L)=tr(Lg*)`. ∎

**The functional.** For `v` in `(0,∞)^3`, `K=K(v)`, and densities `f` with volumes `v` put

    M(f)=tr(K N J N^T)=sum_ij K_ij<N_i,N_j>=-9 sum_ij K_ij ∬cosh d(x,y) f_i(x)f_j(y)dμdμ.

**Theorem M (moment inequality).** For every `v` and every cluster (or density) with volumes `v` and finite first moments, `M(f)<=-I(v)`. Equality holds only for isometric copies of the standard bubble.

Section 2 derives Theorem 1 from Theorem M. Sections 3 to 8 prove Theorem M.

## 2. Theorem M implies Theorem 1

**2.1 Reduction to bounded clusters.** Let `E` have finite perimeter and volumes `v`. For a sequence of radii `R->∞` the sphere slices `H^2(E_i∩∂B_R)` tend to 0, since their integral in `R` is finite. So the clusters `E_i∩B_R` have volumes tending to `v` and limsup of perimeters at most `P(E)`. `I` is continuous. So the inequality for bounded clusters gives it for all. If `P(E)=I(v)` then `E` is a minimizer, hence bounded by (B). So let `E` be bounded.

**2.2 The moving hyperbolic space.** Points of `S^3=R^3∪{∞}` are null rays of `R^{4,1}`. The point `X` is represented by `θ=(X,(1-|X|²)/2,(1+|X|²)/2)`. For `x` in `R^3`, `η>0` let `D(x,η)` be the ball with this centre and radius and

    y(x,η)=(x,(1-|x|²+η²)/2,(1+|x|²-η²)/2)/η.

A direct computation gives `<y,y>=1`, `<θ,y>=(η²-|X-x|²)/(2η)` and `<dy,dy>=(dx²-dη²)/η²`. So `(x,η)` is a chart of de Sitter space `dS_4`. Put `ρ=2η/(|X-x|²-η²)=-1/<θ,y>`. The complement of the closed ball `D(x,η)` with the metric `ρ|dX|` is a hyperbolic space `H_y`. Indeed `ρθ=x̂-y` with `x̂` orthogonal to `y`, `<x̂,x̂>=-1`, `x̂` future, so `x̂` is the point of the hyperboloid in `y^⊥=R^{3,1}` which belongs to `X`.

`E` is bounded in `H^3`. Move a point far from `E` to `∞`. Then we can identify `H^3` with `H_{y_0}`, `y_0=y(0,η_0)`, such that `E_1,E_2,E_3` are contained in a compact set of `R^3` at positive distance from the closed ball `D(0,η_0)`. For all `(x,η)` in `C={η>0, |x|+η<=η_0}` we have `D(x,η)⊂D(0,η_0)`. On `C` define

    V_i=∫_{E_i}ρ³dX,   P=(1/2)sum_i∫_{∂*E_i}ρ²dH²,   J=P-I(V).

`V_i>0` and `P` are volume and perimeter of the same fixed sets in the hyperbolic space `H_y`, and they are smooth in a neighbourhood of `C`. At `y_0` they are the given values.

**2.3 Differential inequality.** Let `□` be the wave operator of `dS_4`, `□u=-η²u_ηη+2ηu_η+η²Δ_x u`. Direct computation gives `□ρ³=0` and `□ρ²=2ρ²` (Claim 1 of the checker). So `□V_i=0`, `□P=2P`. In the direction `ẏ` in `y^⊥=T_y dS_4` we have `dρ³=3ρ²·ρ²<θ,ẏ>=3ρ³<x̂,ẏ>`. So `∇V_i=3∫_{E_i}x̂ dμ_y=N_i(E,y)`, the moment vector of `E` in `H_y`. By `D²I=-2K`,

    □I(V)=sum ∂_iI □V_i+sum (D²I)_ij<∇V_i,∇V_j>=-2sum K_ij<N_i,N_j>=-2M(E,y)>=2I(V)

by Theorem M in `H_y`, applied with the volumes `V(x,η)`. Therefore `□J<=2J`. Write `J=ηφ`. Then `□(ηφ)-2ηφ=-η³(φ_ηη-Δφ)`, so

    f:=φ_ηη-Δφ>=0 on C,   and η³f=2(-I(V)-M(E,y)).        (2.1)

**2.4 Initial values.** `V=η³W`, `P=η²Q` with `W,Q` smooth in `(x,η)` up to `η=0`, even in `η`. At `η=0`, `W_i` and `Q` are the volumes and the perimeter of `E` for the metric `2|dX|/|X-x|²`, which is the image of the Euclidean metric under an inversion. By (R) `D_E(x):=Q(x,0)-I_R(W(x,0))>=0`, where `I_R` is the profile of standard triple bubbles in `R^3`.

*Claim.* `G(w,η):=η^{-2}I(η³w)->I_R(w)` and `∂_wG->∇I_R(w)` as `η->0`, locally uniformly in `w` in `(0,∞)^3`. *Proof.* Let `u_η(k)=η^{-3}v(k/η)`. For `k` in a compact set the bubble with curvatures `k/η`, scaled by `1/η` around its quadruple point, converges smoothly to the Euclidean standard bubble with curvatures `k` and the same Gram matrix. So `u_η->v_R` and the scaled areas converge, uniformly on compact sets. Here `v_R` is the volume map of Euclidean standard bubbles. It has `Dv_R=-L_R` negative definite by the same computation as in Lemma 1.6 with `t-1` replaced by `|X|²/2`. So it is injective and open, and by (R) it is onto `(0,∞)^3`. `u_η` is a homeomorphism onto `(0,∞)^3` by (S). Let `𝒞` be a compact ball in `(0,∞)^3`, `𝒞'` a larger one, and `𝒦=v_R^{-1}(𝒞')`. For small `η` the degree of `u_η` on the interior of `𝒦` at each `w` in `𝒞` equals that of `v_R`, which is ±1. So `u_η^{-1}(w)` lies in `𝒦`, and `u_η^{-1}->v_R^{-1}` uniformly on `𝒞`. Hence `ηκ(η³w)->κ_R(w)`, the areas converge, and `∂_wG=ηI'(η³w)=2ηκ(η³w)->2κ_R(w)=∇I_R(w)`. ∎

`φ=η(Q-G(W,η))`, so `φ->0` and `∇_xφ=η(∇Q-∂_wG∇W)->0`. Next `ηG_η=-2G+3w.∂_wG->-2I_R+3w.∇I_R=0`, because `I_R` is homogeneous of degree 2/3. Therefore `φ_η=Q-G+η(Q_η-∂_wG.W_η)-ηG_η->D_E(x)`. All limits are uniform for `|x|<=η_0`.

**2.5 Kirchhoff formula.** `φ` is C^2 in a neighbourhood of `C∩{η>=ε}` for each `ε>0`, because `V` and `P` are smooth, `V_i>0`, and `I` is C^2 by Lemma 1.6. Let `0<ε<η_0` and `R=η_0-ε`. Kirchhoff's formula with Duhamel's term for `φ_ηη-Δφ=f` and data at `η=ε` is

    φ(0,η_0)=mean_{|x|=R}[φ(x,ε)+R ∂_rφ(x,ε)+R φ_η(x,ε)]+∫_{|x|<R}f(x,η_0-|x|)/(4π|x|)dx,

where `∂_r` is the radial derivative. It uses `φ` only at points with `|x|+η<=η_0`, `η>=ε`, which are in `C`. Now let `ε->0`, so `R->η_0`. By Section 2.4, uniformly for `|x|<=η_0`, `φ(x,ε)->0`, `∇_xφ(x,ε)->0` and `φ_η(x,ε)->D_E(x)`, and `D_E` is continuous. So the mean converges to `η_0` times the mean of `D_E` over `|x|=η_0`. The integrand of the second term is nonnegative and does not depend on `ε`, and the balls `|x|<R` increase. By monotone convergence

    φ(0,η_0)=η_0 · mean_{|x|=η_0} D_E(x) + ∫_{|x|<η_0} f(x,η_0-|x|)/(4π|x|) dx >= 0.

So `P(E)>=I(v)`. If equality holds, then `f=0` on the backward light cone of `(0,η_0)`, and by continuity `f(0,η_0)=0`. Then (2.1) gives `M(E)=-I(v)` at `y_0`, and by the equality case of Theorem M `E` is isometric to the standard bubble. This proves Theorem 1. ∎

## 3. Maximizers of M are critical score partitions

Fix `v`, `L=L(v)`, `K=L^{-1}`. Let `𝓕_v` be the set of densities `f` with `∫f_i=v_i` and `M(f)>-∞`. Since `K>0`, `M(f)>-∞` if and only if all `T_i` are finite.

**Lemma 3.1 (compactness).** Let `v^n->v` in `(0,∞)^3`, `f^n` in `𝓕_{v^n}`, and let `-M_{v^n}(f^n)` be bounded. After isometries a subsequence converges weakly* to some `f` in `𝓕_v`, without loss of mass, and `limsup M_{v^n}(f^n)<=M_v(f)`. In particular `M` has a maximizer in `𝓕_v`. If `M_{v^n}(f^n)->M_v(f)` then also `N(f^n)->N(f)`.

*Proof.* The entries of `K(v^n)` are bounded below by `k_0>0`. With `F^n=sum f^n_i`, `∬cosh d F^nF^n<=C`. So there is a point `x_n` with `∫cosh d(x_n,y)F^n(y)dμ<=C'`. Move `x_n` to `o`. Then `∫tF^n<=C'`, the sequence is tight, and a weak* limit keeps the masses. The kernel is positive and continuous, so the energy `-M` is lower semicontinuous. If the energies converge, then no energy is lost in the region `{d(o,y)>R}` uniformly as `R->∞`. Since `∫_{B_r}F^n` is bounded below for a fixed `r` and `cosh d(x,y)>=e^{-r}t(y)` for `x` in `B_r`, the integrals `∫_{t>R}tF^n` are uniformly small, so first moments converge. ∎

**Definition.** A *critical cluster* at `v` is a score partition `E` with volumes `v`, with sites `c=KN(E)`, and with `D:=L-L_E` positive semidefinite.

For such `E`, `Lc=N=L_Ec`, so `Dc=0`. The standard bubble is critical with `D=0`. For every `f` in `𝓕_v` the rows of `KN(f)` are future timelike because `K>0`.

**Lemma 3.2.** Let `f` in `𝓕_v` be a local maximizer of `M` on `𝓕_v` in the `L^1` distance. Then `f` is a critical cluster.

*Proof.* Let `c=KN(f)`. (a) *Sites are distinct.* `c_i≠0` for `i>=1`. Suppose `c_i=c_j`, `1<=i<j<=3`. Choose points `x≠y` and small sets `A` near `x`, `B` near `y` of positive measure with `f_j>=ε_0` on `A`, `f_i>=ε_0` on `B`. Let `φ=1_A-λ1_B` with `∫φ=0`, and replace `f_i,f_j` by `f_i+εφ,f_j-εφ`, `0<ε<<ε_0`. The sum does not change, and the densities stay admissible. The first order change of `M` is `2ε<c_i-c_j,n>=0`, `n=3∫φx dμ`. The second order term is `ε²(K_ii+K_jj-2K_ij)<n,n>`. For small `A,B`, `n` is close to `3|A|(x-y)`, and `<x-y,x-y>=2cosh d(x,y)-2>0`. Since `K` is positive definite, `M` increases, a contradiction. (b) *Score partition.* For `g` in `𝓕_v`, `f+ε(g-f)` is in `𝓕_v`, and the derivative of `M` is `2 sum<c_i,N_i(g)-N_i(f)><=0`. So `f` is the maximizer of Lemma 1.1.
(c) *`D>=0`.* The span of the rows of `c` has dimension at most 3 and contains a timelike vector. So there is a spacelike unit vector `n` orthogonal to all `c_i`. For `z` in `R^3` let `E^s` be the optimal score partition of Lemma 1.1 for the sites `c_i+s z_i n`, with `N^s`. By Lemma 1.5 `N^s` is C^1 in `s`, and `E^s->E` in `L^1`. The reflection `n->-n` maps `E^s` to `E^{-s}`. So the part of `N^s` orthogonal to `n` is even in `s` and changes by `o(s)`. By Lemma 1.3 the `n` component of `N^s` is `sL_{E^s}z=sL_Ez+o(s)`. Let `F(c)` be the maximum in Lemma 1.1. `F` is an upper envelope of functions linear in `c`, so `dF=tr(dc J N^T)` and `F(c^s)=F(c)+(s²/2)z^TL_Ez+o(s²)`. Also `F(c^s)=sum<c_i,N_i^s>+s² z^TL_Ez+o(s²)`. Hence `sum<c_i,N_i^s-N_i>=-(s²/2)z^TL_Ez+o(s²)`, and

    M(E^s)-M(E)=2sum<c_i,N_i^s-N_i>+tr(K(N^s-N)J(N^s-N)^T)=s²(z^TL_EKL_Ez-z^TL_Ez)+o(s²).

With `L_E=L-D`, `L_EKL_E-L_E=DKD-D`. So `DKD<=D`. An eigenvalue `δ` of `K^{1/2}DK^{1/2}` satisfies `δ²<=δ`, so `0<=δ<=1`, and `D>=0`. ∎

## 4. Structure of critical clusters

**Lemma 4.1.** Let `E` be a critical cluster and `r` the rank of `c`. Then all six weights `w_ij` of `E` are positive, and either

- `r=3` and `L_E=L`, or
- `r=2`, `D=μuu^T` with `μ>=0`, and `E` is a *ring*: there is a label `m` in `{1,2,3}` such that `c_m=sum_{i≠m}θ_i c_i` with `θ_i>0`, `sum_{i≠m}θ_i=1` (the sum runs over the three other labels, including 0). With `u_m=-1`, `u_i=θ_i`, the weights are `w_im=w*_im-μθ_i` and `w_ij=w*_ij+μθ_iθ_j`. Moreover `μθ_iθ_j<w_ij` for all `i,j≠m`.

*Proof.* `Dc=0` and `D` is symmetric, so `rank D<=3-r`. If `r=3` then `D=0` and `w_ij=w*_ij>0`. Let `r=2`. Then `D=μuu^T`, `μ>=0`, where `u≠0` spans the left kernel of `c`. Put `u_0=-(u_1+u_2+u_3)`. Then `sum_α u_α=0`, `sum_α u_αc_α=0`. The numbers `u_α` (`α=0..3`) are the unique affine dependency of four distinct points which span a plane. Comparing entries and row sums of `L-L_E=μuu^T` gives for all pairs `α≠β`

    w_αβ=w*_αβ+μu_αu_β.        (4.1)

The function `k=sum_αu_αs_α=sum u_αβ_α` is constant.

*Two positive and two negative signs*, `u_α,u_β>0>u_γ,u_δ`. By (4.1) `w_αβ>0` and `w_γδ>0`. At a point of `P_αβ`, `s_α=s_β>=s_γ,s_δ`, so `k>=0`, with equality only if all four scores agree. At a point of `P_γδ`, `k<=0`. So `k=0` and on `P_αβ`, which has positive 3-measure, all four scores agree. Then all `s_α-s_β,s_α-s_γ,s_α-s_δ` vanish on the same hyperplane, so the four sites are collinear, which contradicts `r=2`.

*One zero*, `u_δ=0`. The three other points are collinear, say `u_α,u_γ>0>u_β`. By (4.1) `w_αγ>0` and `w_βδ=w*_βδ>0`. At a point of `P_αγ`, `k>=0`. At a point of `P_βδ`, `k<=0`. So `k=0` and `s_β` is a convex combination of `s_α,s_γ`. So it is never strictly the largest, and `E_β` is null, a contradiction. Two zeros are impossible for distinct points.

*Three signs equal.* After scaling, `u_m=-1`, the other `u_i=θ_i>0`, and `sumθ_i=1`. `m=0` is impossible, because a convex combination of future timelike vectors is not 0. (4.1) gives the formulas for the weights, and `w_ij-μθ_iθ_j=w*_ij>0`. In particular `w_ij>0` for the three outer pairs. That also `w_im>0` is shown in Lemma 4.2.

*Rank 1.* The four sites are distinct points on a line. Let `α` be an end point of the line order, and `β` its neighbour. Scores are affine functions of one linear function, and all cells have positive measure, so the cell `α` has an interface only with `β`. `L_E` and `L` extend to 4×4 Laplacians `𝓛_E,𝓛` with zero row sums, `𝓛-𝓛_E>=0`, and `Dc=0` becomes `(𝓛-𝓛_E)(c_α)=0`. With `c_j-c_α=τ_jb`, `τ_j>=τ_β>0`, the row `α` reads `w_αβτ_β=sum_{j≠α}w*_αjτ_j`. So `w_αβ>sum_{j≠α}w*_αj`, and the diagonal entry of `𝓛-𝓛_E` at `α` is negative, a contradiction. ∎

**Lemma 4.2 (ring coordinates).** Let `E` be a ring as in Lemma 4.1. The span of the `c_i` is a Lorentz plane. Choose coordinates so that it is the `(x,t)` plane, and let `q=t²-x²-1`, `𝒬={q>=0,t>0}`. Then all scores are functions of `(x,t)` in `𝒬`, and `dμ` projects to `2πdxdt`. Put `ℓ_i=s_i-s_m` for `i≠m`. Then

1. `sumθ_iℓ_i=-h` with `h>0`. The set `Δ={all ℓ_i<=0}` is a triangle. Let `p` be the point with all `ℓ_i=-h`, and `V_k` the vertex with `ℓ_i=ℓ_j=0`, `{i,j,k}` the three outer labels. Then `p=sumθ_kV_k`, `Δ` is contained in the interior of `𝒬`, and `E_m=Δ`.
2. The interface `im` is the side `V_jV_k`. The interface `ij` is the segment from `V_k` to `E_k=p+λ_k(V_k-p)`, where `λ_k>1` and `q(E_k)=0`. All six interfaces have positive area.
3. With `F=3v_m/h`, `w_im=Fθ_iQ_i` and `w_ij=Fθ_iθ_jD_k`, where `Q_i` is the mean of `q` on `V_jV_k` and `D_k=∫_1^{λ_k}q(p+λ(V_k-p))dλ`. For functions `g` of `(x,t)`, `3∫_{Γ_im}g/ℓ_im dA=2Fθ_i·mean(g on V_jV_k)` and `3∫_{Γ_ij}g/ℓ_ij dA=2Fθ_iθ_j(λ_k-1)·mean(g on V_kE_k)`.
4. `μ=Fμ'` with `0<=μ'<min_kD_k`.

*Proof.* For fixed `(x,t)` the other two coordinates run over a circle of radius `q^{1/2}`, and `dμ=dx dy_1dy_2/t=dx·(dq/2)dφ/t=dx dt dφ`. `sumθ_iℓ_i=sumθ_is_i-s_m` is constant, and it is negative at a point of `E_m`. The vectors `c_i-c_m` satisfy only the positive relation `sumθ_i(c_i-c_m)=0` and span the plane, so `Δ` is a triangle and `p` is an interior point. `ℓ_i(V_k)=0` for `i≠k` and `ℓ_k(V_k)=-h/θ_k`, so `ℓ_i(sumθ_kV_k)=-h` for all `i`, which gives `p=sumθ_kV_k`. The set `{ℓ_i=ℓ_j>=ℓ_k,0}` is the ray `R_k={p+λ(V_k-p):λ>=1}`. By Lemma 4.1 `w_ij>0`, and by Lemma 1.4 `Γ_ij` has positive area, so `R_k` contains a point `r_k=p+λ(V_k-p)`, `λ>=1`, in the interior of `𝒬`. `p` is a positive convex combination of `r_1,r_2,r_3` (renamed for the three outer labels), and `V_k` lies between `p` and `r_k`. So `Δ` is in the convex hull of the `r_k`, hence in the interior of the convex set `𝒬`. This proves 1. The interface `ij` is bounded because at least one of `i,j` is not 0 and `s_i<0` far out for `i>=1`. `𝒬` is convex, so `R_k∩𝒬` is the segment `V_kE_k`. This proves 2. For 3, `P_ij` is the set of `(x,t,y_1,y_2)` over the segment with `y_1²+y_2²<=q`, so `w_ij=3∫πqδ(s_i-s_j)dxdt`, and `3∫_{Γ_ij}g/ℓ=6π∫gδ(s_i-s_j)dxdt`. The mass of `δ(ℓ_i)` on the side `V_jV_k` is its length divided by `|∇ℓ_i|`. The height of `Δ` over this side is `h/(θ_i|∇ℓ_i|)`. So the mass is `2A θ_i/h`, `A` the area of `Δ`. In the coordinates `(ℓ_i,ℓ_j)` the triangle has vertices `(0,0)`, `(-h/θ_i,0)`, `(0,-h/θ_j)` and area `h²/(2θ_iθ_j)`, and the segment `pV_k` has `ℓ_i=ℓ_j` from `-h` to 0. So the mass of `δ(ℓ_i-ℓ_j)` on `pV_k` is `2Aθ_iθ_j/h`, and on `V_kE_k` it is `λ_k-1` times this. Finally `v_m=2πA`, so `6πA/h=F`. Item 4 is `μθ_iθ_j<w_ij`. ∎

## 5. Weighted concavity (Theorem A)

Fix `v` and `T` in `(0,∞)^3`. For a 3×3 matrix `σ` with rows `σ_i` let

    H(σ,T)=sup{sum σ_i.X_i(f): |f_i|=v_i, T_i(f)=T_i, f a density}.

Rotations of `R^3` do not change the constraints, so `H` depends only on `S=σσ^T`. We write `H(S,T)`. Since `|X_i|<=T_i`, `H` is Lipschitz in `σ`, and with `σ=S^{1/2}` it is continuous on the cone of positive semidefinite `S`. Let `𝒯` be the convex set of all pairs `(T(f),v(f))`.

**Theorem A.** Let `(T,v)` be an interior point of `𝒯`. Then `S->H(S,T)` is concave on the cone of positive semidefinite matrices.

**5.1 Dual problem.** Let `S` be positive definite, `σσ^T=S`, and

    G(σ,a,β)=3∫max(0,σ_i.X-a_it+β_i)dμ+a.T-3β.v.

*Claim.* `G(σ,.,.)` attains its minimum at some `(a,β)` with `a_i>|σ_i|`. The corresponding score partition `E` has volumes `v`, `T(E)=T`, it attains `H(S,T)`, and `H(S,T)=G(σ,a,β)`.

*Proof.* For every density `f`, `G>=sumσ_i.X_i(f)+a.(T-T(f))-3β.(v-v(f))`. So `G>=H`. Since `(T,v)` is interior, we can choose `f` such that `(T-T(f),v(f)-v)=r(a,3β)/|(a,3β)|` with fixed small `r`. Hence `G>=r|(a,3β)|-C`, and `G` is convex and lower semicontinuous. So a minimizer exists. If `a_i<|σ_i|` then `G=∞`. Suppose `a_i=|σ_i|` at the minimizer. `σ_i≠0`. With `x_1` the coordinate along `σ_i`, the i-th score is `-|σ_i|(t-x_1)+β_i`. If `β_i>0` it is positive on a horoball of infinite volume, and it exceeds `β_i/2` on a smaller horoball, so `G=∞`. So `β_i<=0`, and this score is negative everywhere. If `β_i<0`, then raising `β_i` to 0 lowers `G` by `3|β_i|v_i`. So `β_i=0`. Now set `a_i=|σ_i|+δ`, `β_i=b`, `δ=kb²` with small `b>0`. The i-th score becomes `-m cosh d(x,x_0)+b` with `m=(2|σ_i|δ+δ²)^{1/2}=b(2|σ_i|k+k²b²)^{1/2}`. Choose `k` such that for all small `b` it is positive only in a ball `B` of volume less than `v_i/2`. This changes `G` by at most `δT_i-3bv_i+3b|B|<=kb²T_i-(3/2)bv_i<0` for small `b`, a contradiction. So `a_i>|σ_i|`. There `G` is differentiable (the rows of `σ` are distinct and nonzero), and the derivatives give `T(E)=T`, `|E_i|=v_i`. For `f=E` all inequalities are equalities. ∎

**5.2 Second variation.** Let `S(τ)=S_0+τΔ` be a segment of positive definite matrices, `τ_0` a parameter, `σ` with `σσ^T=S(τ_0)`, and `E,a,β` from 5.1. Let `σ(τ)` be a smooth path with `σσ^T=S(τ)` through `σ`, and `ȧ` in `R^3`. Then `g(τ)=G(σ(τ),a+(τ-τ_0)ȧ,β)>=H(S(τ),T)` with equality at `τ_0`. From `S̈=0` we get `σ̈σ^T+2σ̇σ̇^T+σσ̈^T=0`, and Lemma 1.3 gives `X=L_Eσ`. So by (1.2)

    g''(τ_0)=3sum_e∫_{Γ_e}φ_e²/ℓ_e dA-sum_e w_e|σ̇_e|²,   φ_e=σ̇_e.X-ȧ_et.        (5.1)

**Lemma 5.1 (facet inequality).** Let `e` be a pair with `w_e>0` and suppose `∫_{Γ_e}φ_et/ℓ_e dA=0`. Then `3∫_{Γ_e}φ_e²/ℓ_e dA<=w_e(|σ̇_e|²-(σ̇_e.σ_e)²/(|σ_e|²+β_e²))`.

*Proof.* Use half ball coordinates. Let `Π={ŝ_i=ŝ_j}`, with unit normal `(σ_e,β_e)/(|σ_e|²+β_e²)^{1/2}` in `R^4`, `P=P_e={Y in 𝒦:|Y|<=1}`, where `𝒦` is the part of `Π∩{z>0}` with `ŝ_i>=ŝ_k` for the other `k`, and `ν=z^{-4}δ(|Y|²-1)` as a measure on `𝒦`. On `|Y|=1`, `φ_e=ψ/z` with `ψ=σ̇_e.ξ-ȧ_e`, and `t=1/z`. As in (1.1), `3∫_{Γ_e}g/ℓ_e dA=6(|σ_e|²+β_e²)^{-1/2}∫g z²dν` for `g` on `Γ_e`, because `dμ=2δ(<y,y>+1)dy`, `<y,y>+1=(|Y|²-1)/z²`, `dy=z^{-5}dY` and `δ(s_i-s_j)=zδ(ŝ_i-ŝ_j)`. Note `φ_e²=ψ²/z²` and `φ_et=ψ/z²`. So the hypothesis is `∫ψdν=0`, and `3∫φ_e²/ℓ_e=6(|σ_e|²+β_e²)^{-1/2}∫ψ²dν`. On `Π`, `ψ=ζ.Y+const` where `ζ` is the projection of `(σ̇_e,0)` to the direction space of `Π`, and `|ζ|²=|σ̇_e|²-(σ̇_e.σ_e)²/(|σ_e|²+β_e²)`. By (1.1) we have to show

    2∫ψ²dν<=|ζ|²∫_P z^{-4}dY.        (5.2)

Since `a_i>|σ_i|`, points of `𝒦` with `|Y|<=1+ε` have `z>=z_0>0` for small `ε>0`. Replace `𝒦` by its compact convex part `|Y|<=1+ε`. Let `p=∫_Pz^{-4}` and for `y` in the direction space of `Π`

    F(y)=min{∫_𝒦|Y-y|²f z^{-4}dY: 0<=f<=1, ∫_𝒦f z^{-4}=p}.

The minimizer is the indicator of `𝒦∩{|Y-y|<=R(y)}`, `R(0)=1`.

*`F` is convex near 0.* Let `f_0,f_1` be the (indicator) minimizers for `y_0,y_1`, and `𝒯r` the Knothe map (triangular, with positive diagonal derivatives `d_1,d_2,d_3`) which pushes `f_0z^{-4}dY` to `f_1z^{-4}dY`. The supports are convex bodies and the densities are smooth and positive there, so the map exists and the change of variables is valid. Let `Y_λ=(1-λ)Y+λ𝒯r(Y)`, and let `f_λz^{-4}dY` be the image of `f_0z^{-4}dY` under `Y->Y_λ`. It lives on `𝒦` and has mass `p`. With `ρ=z(𝒯r(Y))/z(Y)` the Jacobian equation is `d_1d_2d_3=ρ⁴` on the support, and `z(Y_λ)/z(Y)=(1-λ)+λρ`. By the inequality of arithmetic and geometric means (Minkowski's inequality for diagonal matrices) and by convexity of `s->s^{4/3}`,

    Π_k((1-λ)+λd_k) >= ((1-λ)+λρ^{4/3})³ >= ((1-λ)+λρ)⁴.

So `f_λ(Y_λ)=((1-λ)+λρ)⁴/Π_k((1-λ)+λd_k)<=1`, and `f_λ` is admissible for `y_λ=(1-λ)y_0+λy_1`. Since `|Y_λ-y_λ|²<=(1-λ)|Y-y_0|²+λ|𝒯r(Y)-y_1|²`, `F(y_λ)<=(1-λ)F(y_0)+λF(y_1)`.

*Second derivative.* `F(τζ)=max_λ[λp-∫_𝒦(λ-|Y-τζ|²)_+z^{-4}]`. Here `|Y-τζ|²=|Y|²-2τζ.Y+τ²|ζ|²`. The function in brackets is C^2 near `(0,1)`, and its second derivative in `λ` is `-ν(𝒦)<0`. So `F(τζ)` is C^2 and `d²/dτ²F(τζ)|_0=2|ζ|²p-∫(2ζ.Y+λ̇)²dν`, where `λ̇` is the constant for which `2ζ.Y+λ̇` has `ν`-mean zero. So `2ζ.Y+λ̇=2ψ`. Convexity gives `4∫ψ²dν<=2|ζ|²p`, which is (5.2). ∎

*Remark (no slack in (5.2)).* The inequality (5.2) is sharp. If no side of `P` cuts the ball, and `ζ` is orthogonal to the gradient of `z` in `Π`, then translations along `ζ` preserve the weight and the set `Π∩{z>0}`, so `F(τζ)` is constant for small `τ` and (5.2) is an equality. The strictness which is used in the equality case of Proposition B does not come from (5.2). It comes from the term `(σ̇_e.σ_e)²/(|σ_e|²+β_e²)`, the difference between `|σ̇_e|²` and `|ζ|²`, which is the right side of (5.3).

**Lemma 5.2 (circulations).** In (5.1) the path `σ(τ)` and `ȧ` can be chosen so that `∫_{Γ_e}φ_et/ℓ_e dA=0` for all six pairs.

*Proof.* For a pair `(i,j)` let `f_ij=3∫_{Γ_ij}φ_ijt/ℓ_ij dA`, an antisymmetric function on ordered pairs, zero if `Γ_ij` is null. Choose `ȧ` as the minimizer of the quadratic function `sum_e∫φ_e²/ℓ_e`. It exists, since this is a nonnegative quadratic polynomial. Then `sum_jf_ij=0` for `i=1,2,3`, hence also for `i=0`. So `f` is in the space `𝒵` of circulations on the graph of pairs with `w_e>0`. Replace `σ(τ)` by `σ(τ)e^{(τ-τ_0)A}` with a skew matrix `A`. This changes `σ̇_i` by `σ_iA` and `f_ij` by `f^A_ij=3∫_{Γ_ij}(σ_ijA.X)t/ℓ_ij dA`.

*Formula for `f^A`.* On `P_ij` take the field `W=(s·σ_ijA,0)` at `y=(Y',s)`. It is tangent to `{s_i=s_j}` because `σ_ijA.σ_ij=0`, and it has divergence zero. Its flux through `H^3` is `∫_{Γ_ij}t(σ_ijA.X)/ℓ_ij`. Its outward flux through the side `s_i=s_j=s_k` is `-∫_{P_ijk}s(σ_ijA.σ_ik)δ(s_i-s_j)δ(s_i-s_k)dy`. Let `R_ijk=∫_{P_ijk}s δδ dy>=0`, which is symmetric in the three labels, and `J_ij=σ_iA.σ_j=-J_ji`, `J_0j=0`. Then `σ_ijA.σ_ik=J_ij+J_jk+J_ki=:(dJ)_ijk`. So `f^A_ij=3sum_kR_ijk(dJ)_ijk`. Since `R` is symmetric and `dJ` antisymmetric, `f^A` is in `𝒵`.

*`A->f^A` is onto `𝒵`.* Suppose `g` in `𝒵` is orthogonal to all `f^A`. `σ` is invertible, so the matrices `(J_ij)_{1<=i,j<=3}` are all skew matrices. Every antisymmetric function on ordered pairs of `{0,1,2,3}` is the sum of such a `J` and a function `ψ_i-ψ_j`. So there is `A` with `dJ=dg`. Then `0=sum_{i<j}g_ijf^A_ij=3sum_{i<j<k}R_ijk(dg)_ijk²`, so `(dg)_ijk=0` for every triple with `R_ijk>0`. In half ball coordinates the cells are convex sets which fill the convex open set `Ω={|Y|<1,z>0}` of dimension 4. `σ` is invertible, so the three affine functions `ŝ_1,ŝ_2,ŝ_3` have independent linear parts. So the set where two score equalities hold, for three labels, has dimension 2, and the set where all four scores agree has dimension 1. Along a path in `Ω` in general position add `g_ij` for each passage from the cell `i` to the cell `j`. Two paths with the same end points are homotopic in `Ω` by a homotopy in general position, which meets only sets `P_ijk` with `R_ijk>0`, transversally, and misses the set of dimension 1. At `P_ijk` the sum changes by `±(dg)_ijk=0`. So the sum depends only on the end points. Cells are connected, so `g_ij=ψ_i-ψ_j` on all pairs with `w_ij>0`, for a function `ψ` on labels. Then `sum_{i<j}g_ij²=sum_{i<j}g_ij(ψ_i-ψ_j)=sum_iψ_isum_jg_ij=0`. So `g=0`.

Choose `A` with `f^A=-f`. ∎

**5.3 Proof of Theorem A.** With the choices of Lemma 5.2, (5.1) and Lemma 5.1 give

    g''(τ_0)<=-sum_e w_e(σ̇_e.σ_e)²/(|σ_e|²+β_e²)=-sum_e w_eΔ_e²/(4(|σ_e|²+β_e²))<=0,   Δ_e:=e_e^TΔe_e.        (5.3)

So the continuous function `h(τ)=H(S(τ),T)` has at every point a C^2 function above it, with equality at this point and second derivative `<=0` there. Such a function is concave. Otherwise there are `τ_1<τ_2` with `h-chord` negative somewhere between. For small `ε` the function `h-chord+ε(τ-τ_1)(τ_2-τ)` has a negative interior minimum `τ_0`. With `g` from `τ_0`, `g-chord+ε(τ-τ_1)(τ_2-τ)` has a local minimum there, so `g''(τ_0)>=2ε`, a contradiction. By continuity concavity extends to positive semidefinite `S`. ∎

If on an interval the numbers `w_e/(|σ_e|²+β_e²)` of the minimizers are bounded below by a constant for all six `e`, then (5.3) gives `g''<=-c|Δ|²` there, because `Δ_e=0` for all six pairs implies `Δ=0`. The same argument shows that `h+c|Δ|²τ²/2` is concave on this interval.

## 6. Comparison of two clusters

For `f` in `𝓕_v` with `c=KN(f)` let `C_f={(-<c_1,τ>,-<c_2,τ>,-<c_3,τ>): τ future timelike}`, an open cone in the column space of `c`, contained in `(0,∞)^3`.

**Proposition B.** Let `E` be a critical cluster at `v` and `f` in `𝓕_v`. If `C_E∩C_f` is not empty then `M(f)<=M(E)`, with equality only if `f` is an isometric copy of `E`.

*Proof.* (a) *Frames.* Let `-<c_i,τ>=-<c'_i,τ'>=b_i` with `c'=KN(f)`. There is a spacelike vector `n` orthogonal to all `c_i`. We may choose its sign so that `|τ+rn|²:=-<τ+rn,τ+rn>` decreases in `r>=0` to 0. So we can lower `|τ|` continuously to any positive value with the same `b`. The same holds for `τ'`. So we can assume `|τ|=|τ'|=λ`. Apply isometries so that `τ=τ'=λo`. Then `c_i=(σ_i,a_i)`, `c'_i=(σ'_i,a_i)` with the same `a=b/λ`. From `N=Lc`, `N(f)=Lc'` the time components are `T(E)=T(f)=La=:T`.

(b) *`(T,v)` is an interior point of `𝒯`.* Otherwise there are `(α,γ)≠0` in `R^3×R^3` such that `E` maximizes `∫sum f_i(γ_i-α_it)dμ` among all densities with finite first moments. Put `α_0=γ_0=0`. Then on both sides of `Γ_ij` the larger of `γ_i-α_it`, `γ_j-α_jt` is chosen, so `γ_ij-α_ijt=0` on `Γ_ij`. All six `Γ_ij` have positive area by Lemma 4.1. If `α_i=α_j` then `γ_i=γ_j`. So not all `α_i` are equal. If `α_i≠α_j` then `t` is constant on `Γ_ij`, so `s_i-s_j` is a multiple of `t-const` and `σ_i=σ_j`. The pairs with `α_i≠α_j` form a complete multipartite graph with at least two classes, which is connected. So all `σ_i=σ_0=0`, and `c` has rank 1. This contradicts Lemma 4.1.

(c) *Supergradient.* Let `S=σσ^T`, `S'=σ'σ'^T`, `h(τ)=H(S+τ(S'-S),T)` for `0<=τ<=1`. `E` is the score partition with sites `(σ,a)`. By Lemma 1.1 `h(0)=sumσ_i.X_i(E)=tr(L_ES)`. We claim `h'(0+)<=(1/2)tr(L_E(S'-S))`. Let `Δ=S'-S`. If `S` is positive definite, take a smooth path `σ(τ)` and use `h(τ)<=G(σ(τ),a,β)`, whose derivative at 0 is `sumσ̇_i.X_i=tr(σ̇^TL_Eσ)=(1/2)tr(L_EΔ)`. Let `S` be singular, `𝒩` its kernel, `d=dim 𝒩`. The rank of `σ` is `3-d`, so there are `d` orthonormal vectors `e^1,..,e^d` in `R^3` orthogonal to all `σ_i`, and as vectors `(e^k,0)` they are orthogonal to all `c_i`. Let `P` be the inclusion of `𝒩` and `Δ_𝒩=P^TΔP`. For `x` in `𝒩`, `x^TΔx=x^TS'x>=0`, and if it is 0 then `S'x=0` and `Δx=0`. So with `Z=ΔP(Δ_𝒩^+)^{1/2}` (pseudoinverse) and `Δ'=Δ-ZZ^T` we get `Δ'P=0`. `Z` has `d` columns `z^1,..,z^d`. Since `Δ'` vanishes on `𝒩`, `S+τΔ'` is for small `τ` a smooth family of matrices of constant rank `3-d` with kernel `𝒩`. So there is a smooth path `σ̂(τ)` from `σ` with rows in the row space of `σ` and `σ̂σ̂^T=S+τΔ'`. Put `σ(τ)=σ̂(τ)+√τ sum_kz^k⊗e^k`. Then `σ(τ)σ(τ)^T=S+τΔ`. `G` is C^2 near `(σ,a,β)` in `σ`, so by (1.2) and Lemma 1.3 (with polarization for the products of `e^k` and `e^l`), and with `σ̇` the derivative of `σ̂`,

    h(τ)<=G(σ(τ),a,β)=h(0)+τ tr(σ̇^TL_Eσ)+(τ/2)sum_kz^{kT}L_Ez^k+o(τ)=h(0)+(τ/2)tr(L_EΔ)+o(τ).

(d) *Conclusion.* By Theorem A `h` is concave, so `2H(S',T)<=2tr(L_ES)+tr(L_E(S'-S))`. `X(f)=Lσ'` gives `tr(KX(f)X(f)^T)=2sumσ'_i.X_i(f)-tr(LS')<=2H(S',T)-tr(LS')`. So with `L_E=L-D`, `D>=0`, `Dσ=0`

    M(f)=tr(KX(f)X(f)^T)-T^TKT<=tr(L_ES)-tr(DS')-T^TKT<=tr(LS)-a^TLa=M(E).

(e) *Equality.* We show that `h` is strictly below its tangent at 0 if `S'≠S`. At `τ=0` the minimizer `(a,β)` of `G(σ,.,.)` is unique. Indeed by (b) minimizers form a compact convex set, `(a,β)` of `E` is one, and the second derivative of `G` at it is `3sum_e∫_{Γ_e}(ȧ_et-β̇_e)²/ℓ_e`. If this is zero then `ȧ_e=β̇_e=0` for all `e` with `σ_e≠0`, because then `t` is not constant on `Γ_e`. These `e` form a connected graph as in (b). So `ȧ=β̇=0`. By coercivity and uniqueness the minimizers for `S+τΔ`, `τ->0+`, converge to `(a,β)` up to rotations, and their weights converge to those of `E`, which are all positive. If `S` is singular but `S+τΔ` is singular too, first replace `S'` by `S'+εI` and let `ε->0`, with constants uniform in `ε`. So by the remark after 5.3 `h+c|Δ|²τ²/2` is concave on some `[0,τ_0]`. Hence `h(1)<h(0)+h'(0+)` if `Δ≠0`. So equality in (d) forces `S'=S`, and then after a rotation `σ'=σ`, and `f` attains `H(S,T)=G(σ,a,β)`. So `f` is the score partition `E`. ∎

## 7. The ring form (Theorem R)

Let a ring be given by the data of Lemma 4.2, items 1 to 3 (critical or not), with outer labels `i,j,k` and centre label `m`. Consider variations `ċ_α=(σ̇_α,ȧ_α)` in the `(x,t)` plane and `β̇_α`, modulo a common variation. This is a space of dimension 9. Let `φ_e=σ̇_ex-ȧ_et+β̇_e` and for `μ'>=0`

    W_μ'=F^{-1}{3sum_e∫_{Γ_e}φ_e²/ℓ_e dA+sum_e w_e(ȧ_e²-σ̇_e²)}+μ'[(u.ȧ)²-(u.σ̇)²],   u.ȧ=sumθ_iȧ_i-ȧ_m.

By Lemma 4.2

    W_μ'=sum_iθ_i[2<φ_im²>+Q_i(ȧ_im²-σ̇_im²)]+sum_{k}θ_iθ_j[2(λ_k-1)<φ_ij²>+D_k(ȧ_ij²-σ̇_ij²)]+μ'[(u.ȧ)²-(u.σ̇)²],

where `<>` is the mean over the segment.

**Theorem R.** For every ring and every `0<=μ'<min_kD_k`, `W_μ'` has 6 positive, 2 negative and 1 zero eigenvalue. The kernel is the infinitesimal boost `σ̇_α=a_α, ȧ_α=σ_α, β̇=0`. So after minimization over `β̇` the form on `(σ̇,ȧ)` in `R^6` has signature 3 positive, 2 negative, 1 zero.

*Proof.* *Parameters.* Use the light cone coordinates `z_0=t+x`, `z_1=t-x`, so `q=z_0z_1-1`. The points `E_k` are `(e_k,1/e_k)`. By a boost and by naming the points in increasing order `e_0<e_1<e_3`, `e_0=1`, `e_1=1+a`, `e_3=1+a+b`, `a,b>0`. (In this section the three outer labels are 0,1,3 in this order. The order has nothing to do with which cell is the exterior.) From `p=sumθ_kV_k` and `V_k=p+(E_k-p)/λ_k` we get `p=sumω_kE_k`, `ω_k=(θ_k/λ_k)/sum_j(θ_j/λ_j)`. Put `ω_k=ϖ_k/(ϖ_0+ϖ_1+ϖ_3)`, `ϖ_3=1`, `λ_k=1+y_k`, `x_k=1/λ_k`. So a ring is given by `(a,b,ϖ_0,ϖ_1,y_0,y_1,y_3)` in `(0,∞)^7`, and every such point gives a ring, up to isometry and scaling of scores. All entries of `W_μ'` are rational functions of these numbers. An affine function `c_0z_0+c_1z_1-b` has mean square over a segment given by its two end values, and its `ȧ²-σ̇²` equals `4c_0c_1`.

*Basis.* With `S=sumω_jλ_j`, we use the variables `ψ=S·sum_iθ_i(φ_im)` (an affine function, three numbers) and the differences `φ_01,φ_31`. For the linear parts of the differences we use `φ_01=det(E_3-p,Yz)/(ω_0ω_1)`, `φ_31=-det(E_0-p,Yz)/(ω_1ω_3)` with a 2×2 matrix `Y`. The boost is `ψ=0`, `Y=diag(1,-1)`. That it lies in the kernel is checked as an identity (it also follows from the invariance of everything under isometries). We delete this basis vector and get an 8×8 matrix `𝓜(μ')`. The term with `μ'` adds `2μ'` to the entry `(ψ_0,ψ_1)` of `S²W`.

*Determinant.* On the three constants `S²W` is a sum of squares with positive coefficients, and its determinant is `8ϖ_0ϖ_1ϖ_3λ_0²λ_1²λ_3²/(ϖ_0+ϖ_1+ϖ_3)³>0`, so it is positive definite. After elimination of the constants a 5×5 matrix remains, and with `s=12μ'(sumϖ)²e_1e_3` (after scaling of rows and columns by positive functions) its determinant is a polynomial of degree 2 in `s`. So `det𝓜(μ')` is a positive function times `P_0/Λ_0+s(2P_1+sP_2)/Λ_1`, where `Λ_0,Λ_1` are positive functions and `P_0,P_1,P_2` are polynomials in `(a,b,ϖ_0,ϖ_1,y_0,y_1,y_3)` with integer coefficients. The program also compares the determinant of `𝓜(μ')`, computed by elimination, with the expression in `P_0,P_1,P_2` at random points of the field with `2^61-1` elements. This is a test of the polynomial arithmetic which does not use it. The exact computation (Claim 2 of the checker) gives

- all 772840 coefficients of `P_0` are positive,
- all 220989 coefficients of `P_1` are positive,
- with `s_1` the value of `s` at `μ'=D_1` (the middle point), all 349068 coefficients of the polynomial `λ_1²(2P_1+s_1P_2)/2` are positive. Here `6(sumϖ)²e_1e_3λ_1²D_1=y_1²(λ_1(3𝐪+𝐠)+2𝐠)` with `𝐪=(sumϖ)²e_1e_3q(p)` and `𝐠=-(sumϖ)²e_1e_3(e_1-p_0)(1/e_1-p_1)`, which are polynomials. This identity is also checked.

For `0<=μ'<=min_kD_k<=D_1` we have `0<=s<=s_1`. The function `2P_1+sP_2` is linear in `s` and nonnegative at both ends, so it is nonnegative. `P_0>0`. So `det𝓜(μ')>0`. The set of all `(a,b,ϖ,y,μ')` with `0<=μ'<min D_k` is connected, because each point is joined to `μ'=0` and the set of rings is connected. So the numbers of positive and negative eigenvalues of `𝓜` are constant. At one rational ring they are 6 and 2 by exact elimination (Claim 3). The full 9×9 form is `𝓜` plus the kernel vector. The form is positive definite on the constants `β̇`, so minimization over `β̇` removes three positive directions. ∎

*Remark.* The bound on `μ'` is needed. For a thin ring and very large `μ'` the signature is different (negative control in the checker).

## 8. Proof of Theorem M

Let `v^0` in `(0,∞)^3`, and `sv^0` for `0<s<=1`. Let `𝒮` be the set of `s` in `(0,1]` for which there is a critical cluster at `sv^0` which is not isometric to the standard bubble.

**Lemma 8.1.** If a critical cluster `E` and the standard bubble `E*` at the same `v` have `C_E∩C_{E*}≠∅`, then they are isometric.

*Proof.* `E*` is also critical. Proposition B in both directions gives `M(E)=M(E*)`, and then the equality case. ∎

**Lemma 8.2 (position).** Let `E` be a critical cluster at `v`. Then `E_1∪E_2∪E_3` is, up to a null set, the union of the three balls `B_i={s_i>0}`. They have volumes at most `v_1+v_2+v_3`, and they meet pairwise.

*Proof.* `E_0` is the set where all `s_i<0`. `B_i` is a ball because `c_i` is future timelike and `|E_i|>0`. `Γ_ij` for `1<=i<j<=3` has positive area by Lemma 4.1 and lies in the closure of `B_i∩B_j`. ∎

**Lemma 8.3.** `𝒮` contains no small `s`.

*Proof.* Let `ε=s^{1/3}`. By Section 2.4 (claim) `εκ(sv^0)` converges. So `κ_i<=C/ε`. By Lemma 8.2 a critical cluster `E` at `sv^0` lies in a ball of radius `r<=Cε`, whose centre we move to `o`. The standard bubble, in the position (0.1), lies in a ball of radius `Cε` around `o`. Put `v=sv^0`, `T=T(E)`, `T*=T(E*)`. Both `T_j-3v_j` and `T*_j-3v_j` lie in `[0,3v_j(cosh r-1)]`. From `T*=Lκ` and `T*_j>=3v_j` we get `κ_i=sum_jK_ijT*_j>=sum_jK_ij3v_j`. So for `a=KT=(-<c_i,o>)_i`

    |a_i-κ_i|=|sum_jK_ij(T_j-T*_j)|<=sum_jK_ij3v_j(cosh r-1)<=κ_i(cosh r-1)<=C'ε.

`C_{E*}` contains all `κ-σ*w` with `w` in `R^3`, `|w|<1` (take `τ=(w,1)`). `σ*` is invertible and fixed. So for small `ε` the vector `a` is in `C_{E*}`, and `a` is in `C_E`. Lemma 8.1 shows that `E` is standard. ∎

**Lemma 8.4.** `𝒮` is closed in `(0,1]`.

*Proof.* Let `s_n->s>0`, `E^n` nonstandard critical clusters at `v^n=s_nv^0`, `v=sv^0`. By Lemma 8.2 we can assume that all `E^n_i`, `i>=1`, lie in a fixed ball. `K(v^n)` converges, so the sites `c^n=K N^n` are bounded, and they stay in a compact set of future timelike vectors, because `<N_i,N_j><=-9v_iv_j`. `s_i` has zeros in a fixed ball, so the `β^n` are bounded. Pass to limits `c,β`.

*Limit sites are distinct.* Suppose not. Let `𝓘` be a maximal set of labels with the same limit site, `|𝓘|>=2`. `0` is not in `𝓘`, because the limits of `c_1,c_2,c_3` are timelike. By Lemma 4.1 each pair `i,j` in `𝓘` has an interface of positive area, and it lies in a fixed ball. There `s_i-s_j` has a zero, and `c^n_ij->0`, so `β^n_ij->0`. So the scores with labels in `𝓘` have the same limit `s_𝓘`. We work in half ball coordinates. The sites stay in a compact set of future timelike vectors, so there is `z_0>0` such that all extended cells `𝓔^n_i`, `i>=1`, lie in `z>=z_0`.

(i) *Small interfaces.* `D>=0` means `L_{E^n}<=L(v^n)`. For a pair `e` in `𝓘`, `e_e^TL_{E^n}e_e=sum_{e'}w_{e'}(e_{e'}.e_e)²>=4w_e`, so `w_e<=e_e^TL(v^n)e_e/4<=C`. By (1.1) and `z<=1`, the 3-measure of `P^n_e` is at most `∫_{P^n_e}z^{-4}=w_e(|σ_e|²+β_e²)^{1/2}/3`, which tends to 0.

(ii) *One cell takes everything.* Let `Ω_𝓘` be the set of points `Y` in the open half ball where the limit of `ŝ_𝓘` is strictly larger than the limits of all `ŝ_k`, `k` not in `𝓘`. It is open and convex. Suppose first that it is not empty. Let `B'` be an open convex set whose closure is a compact subset of `Ω_𝓘`. For large `n` the cells with labels outside `𝓘` do not meet `B'`. So up to a null set `B'` is the disjoint union of the sets `𝓔^n_i∩B'`, `i` in `𝓘`, and the boundary of each of them in `B'` is contained in the union of the `P^n_ij`, `j` in `𝓘`. The relative isoperimetric inequality in the convex body `B'` (dimension 4) reads

    min(|𝓔^n_i∩B'|,|B'-𝓔^n_i|)^{3/4}<=C(B') sum_{j in 𝓘}H^3(P^n_ij)->0.

So for each `i` in `𝓘` the measure of `𝓔^n_i∩B'` is close to 0 or close to `|B'|`. The sum over `i` is `|B'|`, so for large `n` exactly one label has the second property. Pass to a subsequence for which this label is a fixed `i_*` for one set `B'`. For every larger set `B''` the label is the same, because a cell which fills almost all of `B''` also fills almost all of `B'`. Exhaust `Ω_𝓘` by such sets. Then for every `j` in `𝓘`, `j≠i_*`, `|𝓔^n_j∩B'|->0` for all compactly contained convex `B'`. If `Ω_𝓘` is empty, take any `j` in `𝓘`.

(iii) *A cell vanishes.* The closures of the `𝓔^n_j` are compact convex sets in the closed half ball with `z>=z_0`. By Blaschke's theorem a subsequence converges in the Hausdorff distance to a compact convex set `𝒦_j`. On `𝒦_j` the limit scores satisfy `ŝ_𝓘>=ŝ_k` for all `k` not in `𝓘`. Suppose `𝒦_j` has an interior point. Near this point `ŝ_𝓘-ŝ_k` is a nonconstant affine function (the limit sites differ) and `>=0`, so it is positive there, and the point is in `Ω_𝓘`. Then `𝓔^n_j` contains a fixed small ball around it for large `n`, which contradicts (ii). So `𝒦_j` is contained in a hyperplane `Π`. For every `δ>0` and large `n` the cell `E^n_j`, as a subset of the unit sphere with `z>=z_0`, lies in the `δ`-neighbourhood of `Π`. The measure of the intersection of this neighbourhood with the sphere tends to 0 as `δ->0`, and on `z>=z_0` the hyperbolic volume is at most `z_0^{-3}` times the surface measure of the sphere. So `v^n_j=|E^n_j|->0`. This contradicts `v^n_j->v_j>0`.

So the limit sites are distinct. By dominated convergence the limit score partition `E` has volumes `v` and moments `lim N^n`, so `c=K(v)N(E)`. By Lemma 1.5 `L_{E^n}->L_E`, so `L(v)-L_E>=0`, and `E` is critical. Suppose `E` is standard. Then `c` has rank 3. Let `τ` be future timelike. `(-<c_i,τ>)` is an interior point of the open cone `C_E`. The standard bubbles at `v^n`, suitably placed, converge to `E`, so for large `n` a neighbourhood of this point is contained in their cones. The cones of `E^n` contain `(-<c^n_i,τ>)`, which converge to this point. So for large `n` the two cones meet, and by Lemma 8.1 `E^n` is standard, a contradiction. So `s` is in `𝒮`. ∎

**Lemma 8.5 (strict local maximum).** Let `E` be a critical cluster at `v`. There is `r>0` such that every `f` in `𝓕_v` with `L^1` distance less than `r` to the isometry orbit of `E` and `M(f)>=M(E)` belongs to this orbit.

*Proof.* Suppose `f^n` in `𝓕_v` are not in the orbit, `M(f^n)>=M(E)`, and, after isometries, `f^n->E` in `L^1`. Upper semicontinuity gives `M(f^n)->M(E)`, and Lemma 3.1 (its last statement needs no further isometries here, since `f^n->E`) gives `N(f^n)->N(E)`, so `c^n:=KN(f^n)->c`.

*Rank 3.* `C_E` is open and contains `(-<c_i,o>)`. So for large `n` it contains `(-<c^n_i,o>)`. Proposition B gives `M(f^n)<=M(E)` with equality only in the orbit. Contradiction.

*Ring.* Let `E` be a ring with `(x,t)` plane `𝒫`, and `o` in `𝒫`. Write `c^n=c+c'`, `c'->0`. *(Gauge.)* The space of variations `c'` of `c` in `R^{3×4}` contains the tangent space of the isometry orbit of `c`. It is spanned by the boost `(σ̇_x=a,ȧ=σ)` in `𝒫` and, for each direction `y_k`, `k=1,2`, by `ẏ_k=σ` and `ẏ_k=a`, where now `σ,a` in `R^3` are the two columns of `c`, which are independent and span `u^⊥`. By the implicit function theorem we can apply small isometries to `f^n` so that `c'` satisfies: `σ̇_x` is orthogonal to `a`, and the `y_k` columns of `c'` are multiples of `u`. So

    |ẏ|<=C|ξ_y|,   where ξ:=u^Tc' in R^{3,1}.

*(First case: `|ξ_t|<=(1/2)|ξ_X|` or `ξ=0`.)* Then there is a future timelike unit vector `τ` with `<ξ,τ>=0` in a fixed compact set of such vectors. `b^n=(-<c^n_i,τ>)` satisfies `u.b^n=-<u^Tc^n,τ>=-<ξ,τ>=0`, and `b^n-(-<c_i,τ>)->0`. `C_E` is an open cone in the plane `u^⊥`, and the points `(-<c_i,τ>)` stay in a compact subset of `C_E` (the projection of `τ` to `𝒫` is future timelike and in a compact set). So `b^n` is in `C_E∩C_{f^n}` for large `n`, and Proposition B gives a contradiction.

*(Second case: `|ξ_t|>(1/2)|ξ_X|`.)* Let `c^n=(σ^n,a^n)`, and let `ã` in `R^3` be close to `a`, `c̃=(σ^n,ã)`. With `F` from the proof of Lemma 3.2, `sumσ^n_i.X_i(f^n)-ã.T(f^n)<=F(c̃)`. With `X(f^n)=Lσ^n`, `T(f^n)=La^n` this gives

    M(f^n)=2sumσ^n_i.X_i(f^n)-tr(Lσ^nσ^{nT})-a^{nT}La^n<=𝒢(c̃)-(a^n-ã)^TL(a^n-ã),   𝒢(c̃)=2F(c̃)-tr(Lc̃Jc̃^T).

`𝒢` is C^2 near `c` by Lemma 1.5. `𝒢(c)=2tr(L_EcJc^T)-tr(LcJc^T)=M(E)`, and its first derivative is `2(N-Lc)=0`. By (1.2) the second order term of `F(c̃)-F(c)-dF` is half the minimum over `β̇` of `3sum_e∫φ_e²/ℓ_e`, `φ_e=<c̃'_e,x>+β̇_e`. So with `L=L_E+μuu^T`

    𝒢(c+c̃')=M(E)+min_β̇3sum_e∫_{Γ_e}φ_e²/ℓ_e+sum_ew_e(ȧ_e²-|σ̇_e|²)+μ[(u.ȧ)²-|u.σ̇|²]+o(|c̃'|²).

The reflections `y_k->-y_k` are symmetries of `E`. So the quadratic form splits into the part in `𝒫` and the parts in the directions `y_k`. In the direction `y_k` the minimum is at `β̇=0`, and `3∫_{Γ_e}(ẏ_e y_k)²/ℓ_e=w_eẏ_e²` by Lemma 1.3. So this part is exactly `-μ(u.ẏ_k)²=-μξ_{y_k}²`. The part in `𝒫` is `F_0W_μ'` of Section 7 with `F_0=3v_m/h`, minimized over `β̇`. By Lemma 4.2 (4) and Theorem R it has signature (3,2,1). On `σ̇_x=0` it is positive definite in `ȧ`, since it is at least `sum w_eȧ_e²`. So the minimum over `ȧ`, attained at `ȧ=ȧ*(σ̇_x)` (linear), is a form in `σ̇_x` in `R^3` with signature (0,2,1), whose kernel is `Ra`. On `σ̇_x⊥a` it is at most `-c_1|σ̇_x|²`. Choose `ã=a+ȧ*(σ̇_x)`. With `d=a^n-ã`, `c_2>0` and `|c̃'|<=C(|σ̇_x|+|ξ_y|)`

    M(f^n)-M(E)<=-c_1|σ̇_x|²-c_2|d|²-μ|ξ_y|²+o(|σ̇_x|²+|ξ_y|²).

`ξ_t=u.(ȧ*+d)`, so `|ξ_t|<=C(|σ̇_x|+|d|)`. In the second case `|ξ_y|<=2|ξ_t|`. So the right side is at most `-c_3(|σ̇_x|²+|d|²)` for large `n`. If it is not negative then `σ̇_x=0`, `d=0`, so `ξ_t=0`, which is not possible in the second case. So `M(f^n)<M(E)`, a contradiction. The case `μ=0` is included. ∎

**Lemma 8.6.** `𝒮` is open in `(0,1]`.

*Proof.* Let `s` in `𝒮`, `E` a nonstandard critical cluster at `v=sv^0`, `r` from Lemma 8.5. We can make `r` smaller, so that `r<min_iv_i/2`. Let `s_n->s`, `v^n=s_nv^0`. For a density `f` let `dist(f)` be the infimum of `‖f-1_{gE}‖_1=sum_i∫|f_i-1_{gE_i}|dμ` over isometries `g` of `H^3`. If `g` leaves every compact set, then this norm tends to `sum_i(∫f_i+v_i)>r`. It is continuous in `g`. So if `dist(f)<=r/2` then the infimum is attained. Let

    𝓑_n={f in 𝓕_{v^n}: dist(f)<=r/2}.

(i) *Tightness.* Let `f^k` be densities in sets `𝓕_{v^{n(k)}}` with `dist(f^k)<=r/2` and `-M(f^k)<=C` (the functional for the volumes `v^{n(k)}`, where `n(k)` is constant or tends to infinity). After isometries `‖f^k-1_E‖_1<=r/2`. Let `B` be a ball with centre `o` and radius `ρ` which contains `E_1,E_2,E_3`. Then `F^k=sum_if^k_i` has mass at least `sumv_i-r/2>=m_0>0` in `B`. The entries of `K(v^{n(k)})` are at least some `k_0>0`, and `cosh d(x,y)>=e^{-ρ}t(y)` for `x` in `B`. So

    C>=-M(f^k)>=9k_0∬cosh d(x,y)F^k(x)F^k(y)dμdμ>=9k_0m_0e^{-ρ}∫tF^k dμ.

So `∫tF^k` is bounded and the sequence is tight. A subsequence converges weakly* to a density `f` without loss of mass. Since `‖f-1_E‖_1=sum_i(∫_{E_i}(1-f_i)dμ+∫f_idμ-∫_{E_i}f_idμ)`, this norm passes to the limit, and `‖f-1_E‖_1<=r/2`. As in Lemma 3.1, `limsup M(f^k)<=M(f)`.

(ii) *Maximizers.* The set `𝓑_n` is not empty for large `n`, and `sup_{𝓑_n}M_{v^n}>=M_v(E)-o(1)`. Indeed, change the cells of `E` in small balls so that the volumes become `v^n`. This changes `E` by sets in a fixed ball whose measure tends to 0, and `K(v^n)->K(v)`. By (i), applied to a maximizing sequence with fixed `n`, `M_{v^n}` has a maximizer `f^n` on `𝓑_n`.

(iii) *Limit.* By (i), applied to the sequence `f^n`, after isometries a subsequence converges weakly* to some `f` in `𝓕_v` with `‖f-1_E‖_1<=r/2` and `M_v(f)>=limsup M_{v^n}(f^n)>=M_v(E)`. By Lemma 8.5 `f=1_{gE}` for an isometry `g`. By the formula for the norm in (i), with `gE` in place of `E`, `‖f^n-1_{gE}‖_1->‖f-1_{gE}‖_1=0`. So `dist(f^n)->0`.

(iv) *Conclusion.* For large `n` in the subsequence `dist(f^n)<r/2`. Then all densities in `𝓕_{v^n}` which are close to `f^n` in `L^1` are in `𝓑_n`. So `f^n` is a local maximizer of `M_{v^n}`, and by Lemma 3.2 it is a critical cluster. If `f^n` were standard for infinitely many `n`, then its `L^1` limit `gE` would be standard, since standard bubbles depend continuously on `v`. So `s_n` is in `𝒮` for infinitely many `n`. Every sequence `s_n->s` has this property, so a neighbourhood of `s` in `(0,1]` is contained in `𝒮`. ∎

**End of the proof of Theorem M.** `(0,1]` is connected, and `𝒮` is open, closed and does not contain small numbers. So `𝒮` is empty. In particular, at `v=v^0` every critical cluster is standard. By Lemma 3.1 `M` has a maximizer in `𝓕_v`, and by Lemma 3.2 every maximizer is a critical cluster, hence standard. So `M(f)<=M(E*)=-I(v)` by Lemma 1.6, with equality only for isometric copies of the standard bubble. ∎

## 9. What is proved by hand and what by computation

Only Theorem R uses a computer: three polynomials with integer coefficients have no negative coefficient, and one 9×9 rational matrix has inertia (6,2,1). Both are exact computations in `verify.py`. The program derives the matrix from the segment formulas of Section 7. A second construction of the form in other variables, by Simpson sums which are exact for quadratic functions, gives the inertia (6,2,1) at 360 further exact samples (Claim 3). Claims 4 and 5 of `verify.py` are floating point tests of Lemma 1.3, formula (1.2), Theorem A and Theorem M. The proof does not use them.
