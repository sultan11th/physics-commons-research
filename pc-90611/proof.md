# Missed boundary events beyond outer-face planar graphs

## 0. Setting and notation

G=(V,E) is a finite multigraph without loops. Edges are open independently, edge e with probability p_e in (0,1) (the problem has all p_e equal). The configuration is omega. A function of omega is *increasing* if opening an edge never lowers it. o is the origin and B a set of vertices. Each b in B carries an event A_b for which f_b(omega)=P(A_b | omega) is increasing and P(A_b) >= 1-eps, with 0<eps<1. Put D_b = complement of A_b. So P(D_b | omega) is decreasing and P(D_b) <= eps. The A_b may share any extra randomness. Let H={o <-> B}, assume P(H)>0, and let

  delta = P( D_b holds for every b in B with o <-> b | H ).

Let rho(d) = d+(1-d)log(1-d) for 0<=d<1 and rho(1)=1. This is continuous and strictly increasing from 0 to 1. Let psi=rho^{-1}. With d=1-e^{-m}, rho(d)=1-(1+m)e^{-m}. The power series is rho(d)=sum_{j>=2} d^j/(j(j-1)). All its terms are nonnegative, so rho(d) >= d^2/2 and

  psi(eps) <= sqrt(2 eps).   (0.1)

If o is in B, then failure forces D_o, P(H)=1 and delta <= eps <= psi(eps) (because rho(d)<=d). So assume o is not in B.

**Known (Badalov, Theorem 1, sharpening Flammant, Theorem 2.3).** If G is planar with o and B on the outer face, then delta <= psi(eps), and finite trees show that psi(eps) cannot be lowered.

## 1. Exit regions

Let Z be a subset of V\B. For z in Z let K_z be the connected component of z in the graph induced by G on (V \ (B u Z)) u {z}. An *exit edge* of K_z is an edge (u,b) with u in K_z and b in B. Let M_z be the set of the endpoints u of exit edges. Let K_z^+ be the graph K_z with one new vertex "inf", joined to z and to every vertex of M_z.

Let K_z^# be K_z together with its exit edges, where each exit edge f=(u,b) ends in its own new leaf l_f. So two exit edges with the same b have different leaves. Edges of K_z^# are edges of G and keep their states. Let

  H_z = { z is joined to some leaf by an open path of K_z^# }.

A leaf l_f, or the exit f, is *reached* if it is joined to z in this way. If f=(u,b) is reached then z <-> b in G. Let Fail_z be the event that H_z holds and D_b holds for every reached exit f=(u,b).

## 2. Theorem A (weighted bound for one exit region)

**Theorem A.** Let z in Z, let K_z^+ be planar, and let g >= 0 be an increasing function of the whole configuration omega with E[g 1_{H_z}] > 0. Then

  E[g 1_{Fail_z}] <= psi(eps) E[g 1_{H_z}].

For g=1, Z={o} and G itself planar with o and B on the outer face, this is the known bound. The weight g may depend on all edges of G, also on those outside K_z^#.

### 2.1 Drawing and exploration

Embed K_z^+ in the sphere and remove a small open disc around inf that meets only the edges at inf, each in one segment. This gives a drawing of K_z in a closed disc Delta together with disjoint arcs to the circle, one from z (the *stub*, ending at a point s of the circle) and one from each u in M_z. If u has several exit edges, replace its arc by that many close parallel arcs. These arcs represent the exit edges and their end points on the circle are the leaves. So K_z^# is drawn in Delta, its leaves are on the circle and z is joined to s by the stub. (Parallel edges of K_z are drawn as close parallel arcs.) Order the leaves clockwise along the circle, starting from s. Write f<f' for this order.

*Left-first depth-first search.* z is discovered first and its arrival edge is the stub. The search keeps a stack, which is an open path from z to the current vertex. At the current vertex w with arrival edge a_w, the other edges at w are examined in clockwise order, starting just after a_w. If the other endpoint of the examined edge is already discovered, the edge is skipped. Otherwise its state is revealed. If it is open, the other endpoint is discovered through it and becomes the current vertex. When all edges at w have been examined, w is *finished* and removed from the stack. The search ends when z is finished. It discovers exactly the open cluster of z in K_z^#. F_t is the information after t revealed edges, and tau_f is the time at which leaf l_f is discovered (infinite if never).

**Fact 1.** If w is finished at some time and an edge (w,y) is open, then y is discovered by that time. Indeed the edge was examined. If it was skipped, y was discovered. If it was revealed, it was found open and y was discovered through it.

**Lemma 1 (growth).** Fix a possible history up to time t, and let e be the next edge to be revealed. Let omega^0 and omega^1 agree with this history, agree outside e, and have e closed and open respectively. Let f be an exit whose leaf is not discovered in the history. If f is the last reached exit in omega^0, then f is the last reached exit in omega^1.

*Proof.* Let C be the open cluster of z in K_z^# in omega^0. Write e=(u,v), where u is the current vertex. So u is in C and v is undiscovered. f stays reached in omega^1. Suppose an exit f'>f is reached in omega^1. Then l_{f'} is not in C. Take an open path in omega^1 from z to l_{f'}, and its last vertex in C. The next edge on the path joins C to its complement, so it is closed in omega^0. Hence it is e, traversed from u to v. So there is a path Q from v to l_{f'} that is open in omega^1 and disjoint from C.

Let P be the stack path from z to u. It lies in C. Therefore J = (stub from s to z) + P + e + Q is a simple arc in Delta. It joins two points of the circle and has no other point on the circle (interior vertices of Q are not leaves, as leaves have degree one). So J divides Delta into two sides. Call left the side whose boundary contains the clockwise arc from s to l_{f'}. Since f<f', the leaf l_f is on the left side.

Take an open path R in omega^0 from z to l_f. All its vertices are in C. Let w be its last vertex on J. The vertices of J that lie in C are those of P, so w is in P. The part of R after w does not meet J and ends on the left side. So its first edge r=(w,w') leaves w into the left side. At w the arc J uses the arrival edge a_w (the stub if w=z) and an edge c_w, which is the next stack edge if w is not u, and e if w=u. The edges leaving w to the left are those met when turning clockwise from a_w to c_w. So r comes before c_w in the order at w. As c_w is the edge currently being examined at w, r has been examined already. Since r is open and is not e, w' is discovered in the history. Moreover w' is not on J, so it is not on the stack, and hence it is finished. By Fact 1 the next vertex of R is discovered in the history. It is also not on J, hence finished. Continuing along R, the leaf l_f is discovered in the history. This contradicts the assumption. QED

### 2.2 The mean estimate

Let f* be the last reached exit on H_z. For an exit f=(u,b) put X_f(t)=P(D_b | F_t) and W_f(t)=E[g 1{f*=f} | F_t].

**Lemma 2.** E[ g X_{f*}(tau_{f*}) 1_{H_z} ] <= eps E[g 1_{H_z}].

*Proof.* Fix f=(u,b). Consider a history with t revealed edges in which l_f is undiscovered, and let e be the next edge to be revealed, open with probability p. Given the history, the unrevealed edges are independent with their original probabilities. Let X^1, X^0 and W^1, W^0 be the values after e is revealed open or closed. X^1 <= X^0 since P(D_b | omega) is decreasing. By Lemma 1, 1{f*=f}(omega^1) >= 1{f*=f}(omega^0), and g(omega^1) >= g(omega^0) >= 0. So W^1 >= W^0. Hence

  p W^1X^1+(1-p)W^0X^0 = (pW^1+(1-p)W^0)(pX^1+(1-p)X^0) + p(1-p)(W^1-W^0)(X^1-X^0) <= W_f(t) X_f(t).

So W_f X_f, stopped at tau_f, is a supermartingale. If tau_f is infinite, the final value of W_f is 0. If tau_f is finite, W_f(tau_f)X_f(tau_f)=E[g 1{f*=f} X_f(tau_f) | F_{tau_f}]. Therefore E[g 1{f*=f} X_f(tau_f)] <= W_f(0)X_f(0) <= eps E[g 1{f*=f}]. Sum over f. QED

### 2.3 End of the proof of Theorem A

On H_z let Y be the minimum of X_f(tau_f) over the reached exits f. By Lemma 2, E[gY 1_{H_z}] <= eps E[g 1_{H_z}]. Let P_g be the probability measure with density g 1_{H_z}/E[g 1_{H_z}] and let d=P_g(Fail_z). (P_g acts on the marks through their conditional law given omega.) Fix 0<=lambda<1. On {H_z, Y<=lambda} let f_lambda be the first discovered exit with X_f(tau_f)<=lambda. The event {f_lambda=f} is determined by F_{tau_f}. Given F_{tau_f}, the unrevealed edges are independent, g is increasing in them and P(D_b | omega) is decreasing. The Harris inequality gives, on {f_lambda=f},

  E[g 1_{D_b} | F_{tau_f}] <= E[g | F_{tau_f}] X_f(tau_f) <= lambda E[g | F_{tau_f}].

On Fail_z the event D_b holds for f_lambda. Summing over f, E[g 1_{Fail_z} 1_{Y<=lambda}] <= lambda E[g 1_{H_z} 1_{Y<=lambda}]. So 1-d >= (1-lambda)P_g(Y<=lambda), that is, P_g(Y>lambda) >= (d-lambda)/(1-lambda) for lambda<d. Integrating,

  eps >= E_g[Y] >= int_0^d (d-lambda)/(1-lambda) d lambda = d+(1-d)log(1-d) = rho(d).

Hence d <= psi(eps). QED

The integration of thresholds is Badalov's. The mean estimate for g=1 is Flammant's. A topological proof of the planar monotonicity step for g=1 was also given by Shmalo (Proposition 5 there). New here are the weight g and the splitting of B into exits.

## 3. Theorem B (k vertices in front of planar exit regions)

**Theorem B.** Let Z be a set of k vertices of V\B that meets every path from o to B (for example, any Z containing o). Suppose K_z^+ is planar for every z in Z. Then, with N the number of z in Z for which {o <-> z} and H_z both hold,

  delta <= psi(eps) E[N | H] <= k psi(eps) <= k sqrt(2 eps).

There is no condition on the edges among vertices of B, on the part of G that is reached from o only through B, on the edges between different vertices of Z, or on parts of G from which B can be reached only through Z.

*Proof.* Claim: H is the union over z in Z of ({o <-> z} and H_z). If o <-> z and H_z holds, some exit (u,b) is reached from z, so o <-> b. Conversely, on H take a simple open path from o to B and stop it at its first vertex b in B. By assumption it contains a vertex of Z. Let z be the last one. After z the path stays in V \ (B u Z) until its last edge (u,b). So its vertices from z to u lie in K_z, and the last edge is an exit edge of K_z. Hence H_z holds and o <-> z.

If o <-> z, H_z holds and D_b holds for every b with o <-> b, then Fail_z holds, because every exit (u,b) reached from z has o <-> b. The indicator g_z=1{o <-> z} (open paths in all of G) is increasing. If E[g_z 1_{H_z}]=0 the term for z is zero. Otherwise Theorem A applies. So

  delta P(H) <= sum_z E[g_z 1_{Fail_z}] <= psi(eps) sum_z P(o <-> z, H_z) = psi(eps) E[N 1_H] <= k psi(eps) P(H).

The last bound is (0.1). QED

**Corollary 1 (k=1, exact value).** Let o not in B, and let K be the component of o in G-B. If K with a new vertex joined to o and to all neighbours of B in K is planar, then delta <= psi(eps). Over this class the supremum is exactly psi(eps), because it contains the finite rooted trees with B the set of leaves, which Badalov used for the lower bound. *Attribution.* The upper bound for k=1 with Z={o} is a short consequence of Badalov's theorem. His events only need an increasing conditional probability, so the edges outside the exit region can be treated as extra randomness on the planar graph K^# with leaves. We state the case because it is the base of Theorem B. It allows arbitrary connections among and behind the vertices of B, but this freedom is not a new idea of this note. The weight g of Theorem A is needed for z different from o, because {o <-> z} depends on edges inside K_z. The new parts of Sections 2 and 3 are this weight, the case k >= 2 and Corollary 2.

**Corollary 2 (planar graphs, any position of o, several faces).** Let G be drawn in the sphere, and let B be the union of B_1,...,B_m, where B_i lies on the boundary of a face F_i. Suppose that for each i there is a simple curve from o to a point of F_i that meets the drawing only in vertices, avoids B_i, and passes through k_i vertices, o included. Then

  delta <= (k_1+...+k_m) psi(eps).

*Proof.* Let H_i={o <-> B_i}. H is the union of the H_i. Failure on H implies, for some i, that H_i holds and all reached b in B_i fail. So it suffices to show P(H_i and all reached b in B_i fail) <= k_i psi(eps) P(H_i). This is Theorem B for the boundary set B_i, once its hypothesis is checked. (If P(H_i)=0 there is nothing to prove.) Stop the curve when it first enters F_i. This does not increase k_i. Let Z be the set of vertices on the curve and let z be in Z. Delete the other vertices of Z with their edges. The part of the curve after z now meets the drawing in no point except z. Put inf at the end of the curve in F_i. The curve from z to inf is then an edge that crosses nothing. Inside the face F_i, which the curve enters only in its last piece, inf can also be joined by disjoint arcs to all vertices of B_i. (F_i is open and connected, and finitely many accessible boundary points can be joined to an interior point by arcs that meet only there.) The resulting graph is planar. Contract every edge between inf and B_i. The contracted graph is planar and contains K_z^+ for the boundary set B_i, because each exit edge (u,b) has become an edge from u to inf. QED

For o on the outer face and B on the outer face and one further face F, this gives delta <= (1+k) psi(eps), where k is the number of vertices on such a curve from o to F. This is a uniform bound for two faces at bounded distance. Shmalo's Open problem 2 asks for a bound with no condition on the distance. That remains open.

## 4. Theorem C (a sufficient criterion with no planarity)

Here Z={o} and K^# is formed as in Section 1 for z=o. Its leaves are the exits. In this section a *step* chooses an undiscovered vertex v of K^#, and tests all still untested edges between v and the discovered set S at once. If at least one of them is open, v is discovered. Otherwise all of them are closed. S starts as {o}. The choice of v may depend on the history and on extra randomness that is independent of omega and of the marks. Let h be the probability of H.

A *monotone weight* assigns to every history numbers w_f >= 0, one for each undiscovered exit f, such that:

1. (mean) For each exit f that is undiscovered before a step, w_f before the step is the average of its values after the step. The average is over the choice of v first. Then, for each choice, it is p w_f^1+(1-p)w_f^0, where p is the probability that the test succeeds. If the step discovers f itself, w_f^1 denotes a number assigned to that step.
2. (monotone) w_f^1 >= w_f^0 for each such f and each choice of v.
3. (mass) Let a successful step discover exit f. If no exit was discovered before, then w_f^1 plus the sum of w_{f'}^1 over the undiscovered f' is 1. Otherwise this sum is at most 1. 
4. (end) If exit f cannot be discovered any more, w_f=0.

For the average over the choice of v, the weights after the choice may depend on v. The history includes the choice.

**Theorem C.** If (G,o,B) has a monotone weight, then delta <= psi(eps), for all events A_b as in Section 0.

*Proof.* Let X_f=P(D_b | history) for f=(u,b). Given the history, the tested groups of edges and the untested edges are independent, and the untested edges have their original law. Let X^1 and X^0 be the values after a success or a failure of a test. In the failure case all edges of the tested group are closed. As P(D_b | omega) is decreasing, X^1 <= X^0. The choice of v does not change X_f. Let R be the set of discovered exits, Y the minimum of X_f at the discovery time of f over f in R, and r=1-(sum of w_f over undiscovered f) if R is not empty. By (mass) and (mean), r >= 0 whenever R is not empty. Indeed, right after a discovery r >= w_f^1 >= 0. In later steps without discovery, (mean) and (end) show that the sum of the undiscovered weights is the conditional expectation of the sum at the next discovery (without the newly found exit) plus the weight given to the new exit, or 0 if there is no further discovery. This is at most 1 by (mass). Define

  Phi = sum over undiscovered f of w_f X_f, plus r Y if R is not empty.

Phi is a supermartingale. The choice of v preserves the mean of Phi by (mean), as X_f and Y do not change. For the test with success probability p, each undiscovered f satisfies p w^1X^1+(1-p)w^0X^0 <= w_f X_f by (monotone), as in Lemma 2. It remains to treat the discovered part.
- No exit is discovered in case of success. If R is not empty, then r is a mean-preserving quantity and Y does not change. If R is empty there is no such part.
- The success discovers exit f and R was empty. Then the new r is w_f^1 by (mass), and the new Y is X_f^1. So the new part is w_f^1X_f^1, which is the term already counted for f.
- The success discovers exit f and R was not empty. The new r is r' = 1-(sum over the remaining undiscovered f' of w_{f'}^1), and r'-w_f^1 >= 0 by (mass). The new Y is at most the old Y and at most X_f^1. So the new part is at most w_f^1X_f^1+(r'-w_f^1)Y. The first term is the term counted for f. The quantity equal to r'-w_f^1 on success and to the new r on failure is 1 minus the sum of all weights of exits undiscovered before the step, so its mean is the old r.

At the start Phi is the sum of w_f(start)P(D_b) <= eps sum_f w_f(start). By (mean), (mass) and (end), the sum of the w_f before the first discovery of an exit is the conditional probability of H. So sum_f w_f(start)=h. At the end all undiscovered weights are 0, so Phi=Y 1_H. Hence E[Y 1_H] <= eps h. The threshold argument of 2.3 with g=1 uses only that X_f at discovery is the conditional probability of D_b given the history. It gives rho(delta) <= eps. QED

By Theorem C, the bound delta <= psi(eps) for all finite graphs (Shmalo's Open problem 1, and with it Flammant's conjecture) would follow from the purely combinatorial statement that every (G,o,B) has a monotone weight. We do not prove that statement.

## 5. Proposition D (a core that is not covered by planarity)

**Proposition D.** Let p=1/2. Let the component of o in G-B be the complete graph K4 on {0,1,2,3}, with o=0 and simple edges, and let each of 1,2,3 have exactly one edge to B and 0 have none. Then delta <= psi(eps), for every structure of G among and behind the vertices of B and all events A_b.

Here K_o^+ is the complete graph K5, which is not planar. So Theorem A does not apply with z=o.

*Proof.* The file `k4_certificate.json` lists a monotone weight, with exact rational numbers, for the three exits 4, 5, 6 at the vertices 1, 2, 3. The checker walks through the whole tree of histories and verifies conditions 1 to 4 in exact arithmetic. It does not use the linear program that found the weight. The starting weights are 63/512, 27/128 and 191/512, with sum 181/256=P(H). Theorem C gives the bound. QED

## 6. What is not proved

- Flammant's conjecture for all finite graphs stays open. Theorem B needs a bounded number k of vertices in front of planar exit regions. If k grows, its bound becomes trivial once k psi(eps) >= 1.
- For example, Theorem B gives nothing useful for large boxes of Z^d with d >= 3, the case that motivated the conjecture, because there no bounded number of vertices separates o from planar exit regions.
- We do not know whether the factor k in Theorem B is needed. None of our examples with k >= 2 comes close to the bound.
- The tools are known ones: Flammant's search, Badalov's integration of thresholds, the Harris inequality and a union bound.
- Numerical evidence only: a floating point linear program found a monotone weight for every one of the random graphs that were tried (`runs/criterion_feasibility.txt`). This is not a proof for those graphs and is not used above.
