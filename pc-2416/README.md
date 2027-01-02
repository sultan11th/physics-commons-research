# Yes: every family in an open set has infinitely many sinks on a parameter set of codimension below 1/2

**Question** (Berger, "Wild dynamics on manifolds", arXiv 2510.12929, Problem 1.11, transcribed to ASCII): "Are there compact manifolds M, P and an open set U of smooth families f_P := (f_p)_{p in P} of maps f_p in C^infinity(M,M) such that: dim_HD Q(f_P) > dim P - 1/2 ?" Here Q(f) is the set of parameters with infinitely many attractors.

**Answer: yes.** Let M be any compact smooth surface, P any compact smooth manifold of dimension d >= 2, and s < 2/3. There is a nonempty C^2-open (hence C^infinity-open) set U of smooth families of self-maps of M such that **every** family f in U satisfies

    dim_H Q(f) >= d - 1 + s.

The attractors are attracting periodic orbits. With 1/2 < s < 2/3 the codimension is below 1/2, and it can be taken as close to 1/3 as wished.

**Why d - 1/2 is the bar.** Berger and De Simoi (arXiv 1404.2308) prove dimension at least 1/2 for generic one-parameter unfoldings. For d-parameter families with such one-parameter slices, slicing gives d - 1/2.

## Mechanism

* The phase space has an expanding direction x (rate D) with a quadratic fold, and a second direction y that is first contracted to a point depending on a parameter p and then expanded at a rate lambda < D. This makes the fold value move exponentially fast with p. Windows of sinks become shorter but more numerous, which raises the dimension.
* A second parameter q enters the expanding branches as y -> lambda y + i q, where i is the branch number. So the window curves of two different itineraries cross transversally, for every small perturbation of the family. A second moment estimate shows that the enlarged windows fill a fixed share of every small square. The mass transference principle and a slicing argument then give the dimension.

## Claims

1. **Theorem.** The statement above. Proved in `proof.md`. The program checks only the explicit one-step inequalities of the proof, in exact arithmetic.
2. **Window lemma** (Lemma 5). Every itinerary C A^m B_w gives, for each q, an interval of parameters p with an attracting orbit of period 1+m+m' and an explicit lower bound for its length. Proved. Tested on 6 random perturbed families.
3. **Transversality lemma** (Lemma 7). Curves of two words that first differ at digit i have slopes that differ by about lambda^-i, for every family in U. Proved. Tested on 12 random pairs. Control: without the term i q the test fails.
4. **Covering** (Proposition 8 and Corollary 9). Enlarged windows of radius (N lambda_-)^-m' fill a fixed share of every square for large m', and almost every parameter lies in infinitely many of them. Proved. Tested on small cases, with a control.
5. **Exponent.** With lambda = 4N, D = 8N, N = 2^j the limit value of the exponent is (2j+2)/(3j+8). It exceeds 1/2 exactly for j >= 5 and tends to 2/3. For N = 2^10, r = 1/100, eps = 2^-7000 the exponent is above 0.57. Exact arithmetic. This eps meets the explicit conditions, which are (3.2) and omega <= (log N)/100, and both are checked. The proof also uses a threshold eps_0(N) that is not computed.

**Range of the numerical tests.** The tests for claims 2, 3 and 4 use N = 5 or 8, eps = 1e-3 (some covering cases eps = 0) and hand-picked (m', m). For eps = 1e-3 condition (3.2) of the proof fails for every r in (0,1), so these tests lie outside the range in which the proof works. They are evidence only. The claims rest on the proof.

## Reproduce

`python3 -I verify.py` (numpy and mpmath, about 1 minute, one core). The output is in `check_output.txt`.

## Closest earlier results

* Berger and Biebler, arXiv 2612.43810, Theorem A: infinitely many sinks at almost every parameter, for a C^r-**generic** family of surface maps in an open set. It says nothing about every family in an open set, and it points to Problems 1.10 and 1.11 as open.
* Li and Turaev, arXiv 2612.22216: an open set of families in which a **generic** family has infinitely many sinks at every parameter, for finite r and dimension at least 3.
* Hexagon 2612.09446, the version for diffeomorphisms with infinitely many sinks. It is named in the reference list of arXiv 2612.43810 and was not opened here.
* Berger and De Simoi, arXiv 1404.2308: dimension at least 1/2 for generic one-parameter unfoldings of a homoclinic tangency of surface diffeomorphisms.
* arXiv 2611.29561, Theorem 10: a **dense** set of families with a ball of good parameters.
* "Newhouse laminations", arXiv 1811.00617, Conjecture 1.3: laminations of full Hausdorff dimension are conjectured.

New here: a lower bound for every family in an open set with codimension below 1/2, the contract-then-expand mechanism for it, and the transversality argument. The mass transference principle is used as a published theorem (Beresnevich and Velani, arXiv math/0412141, Theorem 2).

## What stays open

Nothing of the question as stated, which asks for the existence of M, P and U. Not treated: one-parameter families (d = 1), diffeomorphisms, positive measure of Q(f) (Problem 1.10 of the same paper), and upper bounds for the dimension.

The search for prior work was last repeated on 2027-01-02 (UTC). Several related papers appeared in December 2026, so it should be repeated on the day of release.
