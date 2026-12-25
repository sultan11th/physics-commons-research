# PC-7267: gauging a cyclic group does not always exchange strict A_4 and S_4

**Answer: no.** For every odd $`N`$ with at least two distinct prime divisors, there are strict-$`A_4`$ transparent Haagerup-Izumi categories for $`\mathbb Z_N`$
whose $`\mathbb Z_N`$-gauging is strict $`A_4`$ again. The smallest such group is $`\mathbb Z_{15}`$. The strict-$`A_4`$ class is larger than the $`S_4`$ class by a factor of at least
$`2^\omega-1\ge3`$ ($`\omega`$ is the number of distinct primes dividing $`N`$), so no bijection of any kind exists for these $`N`$.

The question is stated as open in T.-C. Huang, arXiv 2609.15986, Section 1, just after Table 1. About Huang and Lin it says: "their proposed correspondence for arbitrary $`G`$ is conjectural".

**What is true for all odd $`N`$.** Gauging $`\mathbb Z_N`$ is a bijection between the $`S_4`$ class and the Izumi (Q-system) class. The Izumi class is always contained in the strict-$`A_4`$ class.
The proposed correspondence holds at $`N`$ exactly when the two are equal. It holds at $`N=3,5,7,9`$ by the published counts.

## Claims

1. Transparent solutions are the matrices $`A`$ with (E1) and the cubic equation (C). $`S_4`$ invariance is $`A(g,h)=A(h,g)`$.
2. The Izumi class is the class $`J`$ of solutions with $`A(g,h)=A(-h,-g)`$, for every odd $`N\ge3`$ and both values of $`d`$. Gauging exchanges $`J`$ and the $`S_4`$ class bijectively.
3. For the $`2^\omega`$ sign vectors $`e`$ ($`e^2=1`$ modulo $`N`$) the classes $`J_e=\{A(g,h)=A(eh,eg)\}`$ are pairwise disjoint and have equal nonzero size. Gauging sends $`J_e`$ to $`J_{-e}`$.
4. If $`N`$ is odd and not a prime power, the classes $`J_e`$ with $`e\ne\pm1`$ are strict $`A_4`$ and stay strict $`A_4`$ under gauging. So the correspondence fails.
5. The same failure occurs among unitary categories for $`N=15,21,33,35,39`$. At $`N=15`$ the construction gives 24 unitary $`S_4`$ solutions and 72 unitary strict-$`A_4`$ solutions.

All claims are proved in `proof.md`. Claim 5 uses the published table of unitary Izumi solutions as input.

## How to reproduce

`python3 -I verify.py` (numpy only, under one minute). It prints one PASS or FAIL line per claim and exits 0 only if all pass. The output is in `check_output.txt`.
The formal identities are tested exactly (integers or arithmetic modulo a prime). The explicit solutions are tested in double precision, which illustrates the proof and is not part of it.
`src/table1_rows.py` holds the phase vectors copied from the published table. The same data are embedded in `verify.py`.

## What the proof takes from the literature

The cubic criterion, the reconstruction theorem, the double-sine solution and the bimodule interpretation of the Hall transform (Gannon, Schopieray and Yadav, arXiv 2609.25185),
the equivalence and unitarity criteria (Evans and Gannon, arXiv 1506.03546, Theorem 2), and the transparent gauge with its automatic $`A_4`$ invariance (Huang and Lin, arXiv 2007.00670).

The dependence on the recent preprint 2609.25185 is limited as follows. That Hall transforms of solutions are solutions is proved in full in `proof.md` (Lemma 2.0). That full gauging is the full transform is taken from its Corollary E.16, which the problem
statement also accepts. Existence of a solution is taken from its Theorem 3.1 for general $`N`$. At $`N=15`$ existence also follows from the 2020 classification of Huang and Lin (Theorem 5.2(i)). The cubic criterion (Theorem 2.3) and the reconstruction (Theorem 2.5) are cited.

## Closest earlier result

Theorem 4.2, Lemma E.17 and Theorem E.23 of arXiv 2609.25185. They give the transform along a Hall subgroup, the exchange of the two complementary transforms under full gauging, and, for unitary categories, the fact that
the dual along a nontrivial Hall subgroup is not of Izumi type. That paper does not discuss tetrahedral symmetry or the correspondence.
New here: the link between the transforms and the two symmetry classes, the disjoint classes $`J_e`$ with the count and without assuming unitarity, the identification of the Izumi class with $`J`$ for both values of $`d`$, and the answer to the question.

## What stays open

Whether the correspondence holds at prime powers $`N\ge11`$. It is equivalent there to the statement that every strict-$`A_4`$ solution is of Izumi type.
