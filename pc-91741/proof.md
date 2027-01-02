# The three-class majority rule protects a bit on the octahedral sphere

## 0. Setting and theorem

**Sphere.** Fix n >= 1. The vertices of S are the integer points v = (v_1, v_2, v_3) with |v_1| + |v_2| + |v_3| = n. The surface |S| is the set of real
points with |x_1| + |x_2| + |x_3| = n. Each of its eight faces is cut into n^2 triangles in the usual way. So neighbours lie in a common face, and along an
edge two coordinates change by 1 in absolute value and the third stays. There are 4n^2 + 2 vertices. The six points (±n,0,0), (0,±n,0), (0,0,±n) have
degree 4 and are called apexes. All other vertices have degree 6.

**Classes.** The class of v is |v_1| - |v_2| mod 3. Inside the face with x_i >= 0 the three edge moves (-1,+1,0), (0,-1,+1), (+1,0,-1) change v_1 - v_2 by
-2, +1, +1, that is by +1 mod 3. So neighbours have different classes, each triangle has one vertex of each class, and the other faces follow by reflection.
This is the unique division of the problem, up to names.
Other names change nothing below. Exchanging coordinates 1 and 2 reverses the cyclic order of the classes, and a cyclic shift of the names only changes which class is updated at step 0, which is not used.

**Rule.** Steps are t = 0, 1, 2, ... At step t the vertices of class t mod 3 are updated together. Each takes the majority of the values of its neighbours of
class t - 1 mod 3, called its *voters*. A vertex of degree 6 has three voters. An apex has two voters, and its old value is the third vote. Around a vertex the
classes of the neighbours alternate, so exactly every second neighbour is a voter. Then noise acts. E is a random set of pairs (vertex, step) with
P(A ⊂ E) <= p^|A| for every finite set A of pairs. At the pairs in E an adversary who knows the whole history chooses the value. A pair in E may also
have a vertex that is not updated at this step. All values are 0 before step 0. (If the first step has another number, shift time. This changes nothing.)

**Theorem.** Let p_0 = 10^-30 and c = 1/50. For all p <= p_0, all n >= 1, all such noise sets and adversaries, all vertices v and all integers t with
0 <= t <= e^{cn}, the probability that v has the value 1 after step t is at most 10^-9. In particular it is at most 1/4.

So the answer to question (a) is yes. No independence, no monotonicity argument and no property of the adversary is used. The constants are not optimised.

**Idea.** The scheme is that of Gács for the flat torus, where explanation trees are built on the covering plane (arXiv:2105.05968, Definition 2.8 and Section 3). The new step is the cover used here. In the flat lattice the proof of Toom's theorem uses three linear functions with sum 0. Around an apex the total angle is 240 degrees, and a walk
around it permutes the three functions cyclically. On the 3-fold cover of the sphere that is branched at the six apexes the three functions are single valued
near every point, *including the lifted apexes*. And a single wrong voter of an apex lifts to three wrong voters, one in each of the three directions.
So the flat argument holds word for word on the universal cover of this surface. Small explanations there come down to the sphere with a loss of a factor of at most 3.

## 1. The branched cover

An edge of S between class i and class i+1 (mod 3) is directed from i to i+1. Then w is a voter of v exactly if there is a directed edge w -> v. The edges of
a triangle T form a directed cycle 0 -> 1 -> 2 -> 0. Orient |S|. Put eps(T) = +1 if this cycle runs counterclockwise and eps(T) = -1 otherwise. Two triangles with a common edge
have opposite signs, because both contain this edge with the same direction and lie on different sides of it.

**Definition of X.** Take three copies (T, f), f in Z_3, of every triangle T. In (T, f) the edge from class i to class i+1 gets the *label* f + i eps(T) in Z_3, i = 0, 1, 2. This is well defined on
the cycle because 3 eps = 0 mod 3. The three labels of a triangle are all different, and along the cycle they change by eps(T) at each edge. Glue (T, f) to (T', f') along a common
edge of T and T' if this edge has the same label in both. For each label there is exactly one copy of T and one of T', so X is a closed surface made of
triangles with labelled directed edges. Let pi: X -> S be the projection.

**Lemma 1.**
(a) A vertex v of degree 6 has three preimages of degree 6, and pi is a bijection near each of them. The three voters of such a preimage (sources of its incoming edges) have incoming
edges with the three different labels 0, 1, 2.
(b) An apex v with voters a and b has one preimage, of degree 12. It has six incoming edges. Three of them come from lifts of a and carry the three different labels 0, 1, 2. The same holds for b.

*Proof.* Go counterclockwise around a preimage of v. Edges that leave v and edges that enter v alternate. Let e and e' be consecutive edges, in the triangle (T, f). If eps(T) = +1, the
counterclockwise triangle is v -> w -> w' -> v, so e leaves v and e' enters v. On the cycle, e' comes two places after e, so its label is label(e) + 2 = label(e) - 1. If eps(T) = -1,
then e enters v and e' leaves v, and e' follows e on the cycle, so its label is label(e) + eps(T) = label(e) - 1. So each counterclockwise step
lowers the label by 1. After one turn around v, which has d steps, the label has changed by -d. For d = 6 this is 0 mod 3, so the walk closes after one turn. There are
18 labelled edges at v, hence three preimages of degree 6. Incoming edges are two steps apart, so the labels of the three incoming edges are m, m - 2, m - 4, which are all different mod 3.
For d = 4 one turn changes the label by -4 = -1 mod 3. So the walk closes only after three turns, and there is one preimage of degree 12. The edges over a fixed
voter a are 4 steps apart. Their labels are m, m - 4, m - 8, which are all different mod 3. ∎

**Universal cover.** Let Y be the universal cover of a connected component of X, with the lifted triangles, directions and labels. Y is simply connected. The map Y -> X is a bijection near every vertex, so Lemma 1 also describes the
vertices of Y. We also write pi for the map Y -> S.

**Lemma 2.** There are functions L_0, L_1, L_2 from the vertices of Y to the integers such that for every directed edge y -> x with label l
L_i(x) - L_i(y) = 2 if i = l, and = -1 if i ≠ l, and such that L_0 + L_1 + L_2 = 0 at every vertex.

*Proof.* Fix i. Prescribe the increments 2 and -1 as stated. The sum over the directed boundary cycle of a triangle is 2 - 1 - 1 = 0, because the three labels are different. So the increments form a closed
1-cochain. Y is simply connected, so it is the coboundary of a function L_i, unique up to a constant. Along each edge the sum of the three increments is 2 - 1 - 1 = 0, so L_0 + L_1 + L_2 is constant on the connected Y. Choose the
constants so that all three functions are 0 at one vertex. ∎

Consequence. If y is a voter of x in Y and the edge y -> x has label l, then
(1) L_i(y) = L_i(x) + 1 for i ≠ l, and L_l(y) = L_l(x) - 2. In all cases L_i(y) <= L_i(x) + 1.

## 2. Errors and excuses

Fix one realisation of the noise set and of all values. An *event* is a pair (x, s) with x a vertex of Y, s >= 0 and pi(x) of class s mod 3. It is *wrong* if pi(x) has the value 1 after step s. A wrong event is
a *noise event* if (pi(x), s) is in E.

**Lemma 3.** Let (x, s) be a wrong event that is not a noise event. Then s >= 1, and there are voters x_0, x_1, x_2 of x in Y, not necessarily different, such that (x_i, s-1) is wrong and L_i(x_i) = L_i(x) + 1 for i = 0, 1, 2.
If pi(x) is an apex, we can take x_0, x_1, x_2 to be three lifts of one voter.

*Proof.* The value of pi(x) after step s is the majority at step s. The voters were updated at step s - 1, and their values are read after step s - 1. For s = 0 all voters have the value 0. Then a vertex of degree 6 gets 0, and an apex gets
0 too because at most one of its three votes is 1. So s >= 1. If pi(x) has degree 6, at least two voters are wrong. By Lemma 1(a) their lifts next to x have different labels, so for each i one of them has a label different from i. By (1) this one can serve as x_i. If pi(x) is an
apex, at least two of the three votes are 1, and only one of them is the old value. So at least one voter a is wrong. By Lemma 1(b) x has three voters over a, with labels 0, 1, 2, and all three are wrong. Take
for x_i the one with label i + 1 mod 3. ∎

For each wrong event that is not a noise event fix such a choice, the *excuses* of the event. Draw an *arrow* from (x, s) to each of its excuses (x_i, s-1). Noise events have no arrows to step s - 1. If (x_i, s-1) ≠ (x_j, s-1), call the pair a *fork*.
Both ends of a fork are voters of the same x, so by (1), for any choice of z_0, z_1, z_2 among the two ends,
(2) L_0(z_0) + L_1(z_1) + L_2(z_2) <= L_0(x) + L_1(x) + L_2(x) + 3 = 3.

**Clusters.** Let G_s be the graph of all wrong events at steps <= s with the arrows as undirected edges. A *cluster* at step s is the set K of all step-s events in one component C(K) of G_s that contains an event of step s.
Different clusters at the same step have disjoint components. If a cluster contains a noise event, it consists of this event alone, because a noise event of step s is isolated in G_s.

**Lemma 4.** Let K be a cluster at step s without noise events. Let V_K be the set of clusters at step s - 1 that contain an excuse of an event of K. Join two different clusters in V_K if a fork made of two excuses of one event of K has one end in each. Then this graph H_K is connected, and
C(R) ⊂ C(K) for each R in V_K.

*Proof.* The inclusion holds because an arrow joins K and R. Let R, R' be in V_K with arrows from k and k' in K into R and R'. There is a path in G_s from k to k'. Start with the arrow from k into R and then follow the path, first going back to k, and end with the
arrow from k' into R'. We get a walk in G_s from R to R'. Cut it at its visits to step s. Arrows only join consecutive steps, so each part between two consecutive visits, and the first and last part, stays at steps <= s - 1, and
begins and ends at step s - 1. So it lies in one component of G_{s-1}, and its two ends are in one cluster of V_K. At a visit to an event k'' of step s, the walk comes from one excuse of k'' and goes to an excuse of k''. These two are equal or form a fork. So consecutive parts belong to the same cluster or
to clusters joined in H_K. ∎

## 3. Small explanations

**Lemma 5 (telescoping).** Let H be a finite tree. Its nodes R are pairwise disjoint sets of vertices of Y. Each edge e of H between R and R' carries a pair {y, y'} with y in R and y' in R'. Let u_i be in a node R_i for i = 0, 1, 2, and let each leaf of H be one of the R_i. (If H has one node, this is R_0 = R_1 = R_2.)
For a node R let w_i(R) = u_i if R = R_i, and otherwise let w_i(R) be the end in R of the first edge on the path in H from R to R_i. For an edge e let w_i(e) be the end of e that is nearer to R_i. Then
sum over nodes R and i of L_i(w_i(R)) + sum over edges e and i of L_i(w_i(e)) = L_0(u_0) + L_1(u_1) + L_2(u_2).
Moreover, each end in R of an edge at R is one of w_0(R), w_1(R), w_2(R).

*Proof.* Fix i. Each node R ≠ R_i has exactly one first edge toward R_i, and each edge e is the first edge for exactly one node, namely for its node farther from R_i. So e contributes L_i at its far end (through the node) and L_i at its near end (through w_i(e)). Together these are L_i(y) + L_i(y'), and this does not depend on
which end is near. So the left side is the sum of all L_i(u_i) plus the sum over edges of [sum over i of L_i(y)] + [sum over i of L_i(y')] = 0 + 0. For the last statement, let e be an edge at R. If e is removed, the part of H without R contains a leaf of H. This leaf is some R_i, and e is the first edge on the path from R to it. So w_i(R) is the end of e in R. ∎

**Lemma 6 (explanation).** Let K be a cluster at step s and v_0, v_1, v_2 in K, not necessarily different. There is a finite connected graph Gamma with these properties. Its vertices are events in C(K), and (v_i, s) are among them. Its edges are
arrows and forks. If N is the number of its noise events, F the number of its forks and A the number of its arrows, then there is an integer m >= 0 with
N = F + 1, A <= 3m, and L_0(v_0) + L_1(v_1) + L_2(v_2) + 3m <= 3F.

*Proof.* Induction on s. If K contains a noise event, then K is this one event, v_0 = v_1 = v_2, the sum of the L_i is 0, and Gamma is this single vertex with N = 1, F = A = m = 0. By Lemma 3 this covers s = 0.
Otherwise let u_i be the excuse number i of (v_i, s), so L_i(u_i) = L_i(v_i) + 1. Let R_i be the cluster that contains u_i. By Lemma 4 the graph H_K is connected. Let H be a smallest (finite) subtree of H_K that contains R_0, R_1, R_2. Then each leaf of H is one of the R_i. Each edge of H carries a fork.
Apply Lemma 5. For each node R of H apply the induction hypothesis to R with the events w_i(R), and get Gamma_R with N_R, F_R, A_R, m_R. The sets C(R) are disjoint for different R, so the graphs Gamma_R are disjoint. Let Gamma be the union of all Gamma_R, the forks on the edges of H, the events (v_i, s) and the
arrows from (v_i, s) to (u_i, s-1). By Lemma 5 the ends of the forks are vertices of the graphs Gamma_R, and so are the u_i. So Gamma is connected, and its vertices lie in C(K). Let h be the number of edges of H. The forks on H join different clusters, so they are not in any Gamma_R. Hence F = h + sum F_R. The events (v_i, s) are not noise events, so N = sum N_R = sum F_R + (h + 1) = F + 1.
Put m = 1 + sum m_R. Then A <= 3 + sum 3 m_R = 3m. By (2) each edge e of H has sum_i L_i(w_i(e)) <= 3. So by Lemma 5
sum_i L_i(v_i) + 3m = sum_i L_i(u_i) + 3 sum m_R = sum_R [ sum_i L_i(w_i(R)) + 3 m_R ] + sum_e sum_i L_i(w_i(e)) <= sum_R 3 F_R + 3h = 3F. ∎

Take v_0 = v_1 = v_2 = x for a wrong event (x, s). The sum of the L_i is 0, so m <= F and A + F <= 4F. This gives

**Corollary.** Every wrong event (x, s) lies in a connected graph Gamma of arrows and forks with N >= 1 different noise events and at most 4(N - 1) edges.

(This is the explanation tree of Gács, arXiv:2105.05968, Section 3, after Toom, Berman and Simon. The proof is given in full because the points live on Y and because the tree lemma is arranged differently.)

## 4. Back to the sphere

The noise events of Gamma are different in Y x time. Their projections to S x time may coincide.

**Lemma 7.** (a) Let T be a connected graph of arrows and forks with M edges and 2M < n/3. Then each pair (v, s) is the projection of at most three vertices of T.
(b) Let n >= 2 and fix a pair (v, s). Consider all trees T of arrows and forks with M edges that have a vertex over (v, s), for all realisations of noise and values. Let Q_T be the set of the projections of the noise events of T. Then at most 2 · 96^M different sets Q_T occur.

*Proof.* (a) Let x be the space part (in Y) of one vertex of T. Some coordinate of pi(x) has absolute value >= n/3. By symmetry let it be the first one, and positive. An arrow corresponds to one edge of Y, and a fork to a path of two edges of Y through the common reader of its two ends. So every vertex of T is joined to x by a path in Y with at most 2M < n/3 edges.
Along an edge of S a coordinate changes by at most 1, and linearly in between. So the projections of all these paths stay in O = {points of |S| with first coordinate > 0}. O is an open disc and contains one apex, a = (n, 0, 0). (For n >= 1 the other apexes have first coordinate 0 or -n.) The preimage O' of O in X is a 3-fold cover of O branched only at a, where by Lemma 1 all three sheets meet.
So O' without the point over a is a connected 3-fold cover of a punctured disc, hence a punctured disc, and O' is a disc. It is simply connected. So each component of the preimage of O' in Y is mapped bijectively to O', and contains at most three points over each point of O. The space parts of all vertices of T lie in one such component.
(b) Let (y, r) be an event with y in Y, v = pi(y). The projection of a neighbour of (y, r) by an arrow or a fork is one of at most 12 pairs. Arrows to step r - 1 lead to a voter of v, at most 3 choices. Arrows from step r + 1 come from a vertex with voter v, at most 3 choices. A fork goes through a common reader z of its two ends, and pi(z) is one of at most 3 vertices. If pi(z) has degree 6,
the other end projects to one of the two other voters of pi(z). If pi(z) is an apex, both ends are lifts of one voter by Lemma 3, so the other end projects to v itself. This gives at most 6 choices.
Walk around T by depth first search from the given vertex. The walk has 2M moves, each forward or back, so there are at most 4^M patterns. Each of the M forward moves has at most 12 projections, so there are at most 12^M choices. Finally mark which of the M + 1 vertices are noise events, 2^(M+1) choices. These data determine the projections of all vertices of T and the set Q_T. The product is 2 · 96^M. ∎

**Lemma 8 (cutting).** Let T be a finite tree with at least k >= 1 edges. Its edges can be divided into connected parts with at least k and at most 3k - 2 edges each.

*Proof.* Choose a root. Let v be a vertex farthest from the root among those with at least k edges below them. For each child w of v the branch, made of the edge vw and all edges below w, has at most k edges, because w has at most k - 1 edges below it. Collect branches at v one after the other until there are at least k edges. The collection is connected and has at most (k - 1) + k = 2k - 1 edges. Remove it. The rest is a tree
that contains the root and v. Repeat while the rest has at least k edges. At the end at most k - 1 edges are left. Add them to the part removed last. This part contains its vertex v, which belongs to the rest, so the union is connected. It has at most 3k - 2 edges. At least one part was removed, because T has at least k edges. ∎

## 5. Proof of the theorem

Let p <= p_0 = 10^-30, c = 1/50, t <= e^{n/50}, and q = 96 p^{1/12}. Let Q = 0.304. Then q <= Q because 96^12 · 10^-30 <= 0.304^12.

**Case n <= 1000.** If v has the value 1 after step t, then E contains a pair with step <= t, since without noise all values stay 0. There are at most (4n^2 + 2)(t + 1) such pairs, each with probability at most p. So the probability is at most (4 · 1000^2 + 2)(e^20 + 1) 10^-30 <= 10^-14.

**Case n >= 1000.** Let s be the last step <= t at which v is updated. Then s >= t - 2. If v has the value 1 after step t, then one of the (at most two) pairs (v, r) with s < r <= t is in E, or v has the value 1 after step s. The first has probability at most 2p. If v was never updated up to step t, only the first can happen, with at most two pairs.
In the second case choose a vertex x of Y over v. (x, s) is a wrong event. Let Gamma be its graph from the corollary and let T be a spanning tree of Gamma. T contains all N noise events and has M <= 4(N - 1) edges. Let k = ceil(n/18) - 1. Then k >= n/18 - 1 > 54 and 6k < n/3.

*(A) M < k.* By Lemma 7(a), which applies because 2M < 6k < n/3, the set Q_T of projected noise events has at least N/3 >= (M/4 + 1)/3 elements. All of them are in E. By Lemma 7(b), applied at (v, s), and the condition on E, the probability that this happens for some T is at most
sum over M >= 0 of 2 · 96^M p^{(M/4 + 1)/3} = 2 p^{1/3} sum q^M <= 2 p^{1/3} / (1 - Q).

*(B) M >= k.* Cut T by Lemma 8 into parts T_j with M_j edges, k <= M_j <= 3k - 2. Let N_j be the number of noise events in T_j. Each vertex of T is in some part, so sum N_j >= N >= M/4 + 1 > sum M_j/4. So some part has N_j > M_j/4. Since 2 M_j < 6k < n/3, Lemma 7(a) gives more than M_j/12 different projected noise events, all in E.
The part has a vertex that projects to one of the at most (4n^2 + 2)(t + 1) pairs (vertex, step <= t). By Lemma 7(b) the probability of (B) is at most
(4n^2 + 2)(t + 1) sum over M >= k of 2 · 96^M p^{M/12} <= (4n^2 + 2)(e^{n/50} + 1) · 2 Q^k / (1 - Q) <= B(n), where B(n) = (4n^2 + 2)(e^{n/50} + 1) · 2 Q^{n/18 - 1} / (1 - Q).

*Numbers.* Let r = 0.937. Then r^18 >= Q, so Q^{1/18} <= r. Also e^{1/50} <= 1.0203. For n >= 1000 we have (4(n+1)^2 + 2)/(4n^2 + 2) <= ((n+1)/n)^2 <= 1.001^2 and (e^{(n+1)/50} + 1)/(e^{n/50} + 1) <= e^{1/50}. So B(n+1)/B(n) <= 1.001^2 · 1.0203 · 0.937 < 1, and B(n) <= B(1000) <= (4 · 1000^2 + 2)(e^20 + 1) · 2 · r^1000 / (Q (1 - Q)) <= 10^-11.
In (A), 2 · 10^-10 / (1 - 0.304) + 2p <= 3 · 10^-10. The total is at most 3 · 10^-10 + 10^-11 <= 10^-9. The program checks these inequalities with exact fractions (claim 4). ∎

## 6. Remarks

1. *Both bits.* The majority rule commutes with the exchange of 0 and 1. So the theorem also holds for the start with 1 everywhere and noise that writes 0.
2. *What is used at an apex.* Only this: without noise an apex becomes 1 only if at least one of its two voters is 1. So the same proof covers, for example, the rule in which an apex becomes 1 as soon as one voter is 1.
3. *A wrong face.* A whole wrong face of the sphere persists without noise. This is no contradiction. Its lift to Y is an infinite set, because the lifts of the face are joined at the lifted apexes. An explanation of it in Y uses the same noise events of S x time again and again through different lifts. Lemma 7(a) excludes this below size n/3, and this is where the restriction t <= e^{cn} enters.
4. *Not settled here.* Question (b), the icosahedron, is not treated. There the angle at a special vertex is 300 degrees, a walk around it turns directions by 60 degrees, and the classes do not exist. Simulations suggest that the true threshold of the rule is far above 10^-30. No attempt is made to find it.
