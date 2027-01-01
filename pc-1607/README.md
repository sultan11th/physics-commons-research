# Yes: the orbit that carries the min-max level $`c_N`$ is irrationally elliptic (Assumption A, $`C^2`$ convex, $`n\ge3`$)

Let $`\Sigma\subset\mathbb R^{2n}`$, $`n\ge3`$, be a compact $`C^2`$ hypersurface with positive definite second fundamental form, $`0`$ inside, and finitely many prime closed characteristics. Take any $`a\in A(v)`$ and a tuple $`(N,m_1,\dots,m_q)`$ of Liu and Ou, Theorem 2.4, with $`\epsilon,\delta`$ small and $`N`$ large. Let $`x_{j(1)}`$ be the orbit that carries the min-max level $`c_N`$: its iterate $`x_{j(1)}^{2m_{j(1)}}`$ is the one on this level with nonzero $`S^1`$-equivariant critical module. Then $`x_{j(1)}`$ is irrationally elliptic. Its monodromy is symplectically conjugate to $`N_1(1,1)\diamond R(\theta_1)\diamond\cdots\diamond R(\theta_{n-1})`$ with all $`\theta_l/2\pi`$ irrational. This is Assumption A of Liu and Ou (arXiv:2603.12656, Remark 1.4). No nondegeneracy is assumed.

Explicit thresholds: $`2M_0D_j\epsilon+2n\delta\lt 2`$ for all $`j`$, $`\delta\lt \frac12`$ and $`\delta`$ smaller than the distance of every $`\theta/2\pi`$ to $`\mathbb Z`$ ($`\theta`$ the rotation angles of the listed orbits), all $`m_j\ge1`$, and $`N`$ beyond the finitely many levels carried by orbits that carry only finitely many levels. Here $`M_0`$ is the integer $`M`$ in the tuple of Liu and Ou. For every $`a`$ infinitely many tuples satisfy this.

## Idea

1. The position of $`2N-2+n`$ in the index interval forces it to be the top of the interval. This is known (Liu and Ou, Theorem 3.6). The degenerate blocks that remain possible are counted by a number $`\delta\ge0`$.
2. For $`C^2`$ convex $`\Sigma`$ with finitely many orbits every sublevel of the dual action is a rational homology sphere. So each level $`c_k`$ carries exactly one iterate with a nonzero equivariant critical module, and this module has one degree, $`2k-2`$.
3. Take a time $`T`$ at which all orbits almost return. Count levels on both sides of $`T`$ for $`x_{j(1)}`$ and for the orbit of least action. The first count gives $`\delta=n-c`$ and the second gives $`c\ge n`$, where $`c`$ is the number of orbits with a visible iterate at $`T`$. So $`\delta=0`$.
4. With $`\delta=0`$ only irrational rotations are left, and the monodromy is diagonalisable. So it is conjugate to rotations.

## Claims

1. Theorem A: $`x_{j(1)}`$ is irrationally elliptic for every $`a\in A(v)`$, every $`n\ge3`$, in class $`C^2`$. Proved in `proof.md`, Section 6. The program checks index arithmetic only: which normal forms with $`n\le6`$ fit the index position, and the values of $`c`$ that equation (5.1) gives for 800 leading and 800 minimal forms. Equation (5.1) and the theorem rest on the written proof.
2. The index identities of Lemmas 4 and 5. Proved in Section 2. The program tests them exactly on 3300 random normal forms.
3. Sublevels of the dual action are rational homology spheres, and levels correspond one to one to visible iterates (Proposition 9, Theorem B). Proved in Sections 1, 3 and 4. The program checks only the concatenation identity used for the null-homotopy.
4. At every recurrence event exactly $`n`$ prime orbits are visible. So there are at least $`n`$ prime closed characteristics (for smooth dynamically convex hypersurfaces this is Theorem A of arXiv:2410.13093, here in class $`C^2`$ for convex ones), and at least two of them are irrationally elliptic. Proved in Sections 5 and 6. The program checks ranks, degrees and counts exactly on ellipsoids with $`n=3,4,5`$.
5. The second variation of the dual functional for $`H=j^\alpha`$ has the index of the quadratic functional used in the proof, and its nullity is smaller by one (Lemma 1). Proved in Section 1. The program tests it in floating point on a body in $`\mathbb R^4`$ that is not an ellipsoid.

## Reproduce

`python3 -I verify.py` (numpy and sympy needed, about 10 seconds). It prints one line per claim and runs four negative controls. The saved output is `check_output.txt`. A PASS line covers what the program tests. The theorem itself rests on the written proof.

## The assignment

The iterate assigned to $`c_N`$ is the critical point at which the Fadell-Rabinowitz index of the sublevels jumps from $`N-1`$ to $`N`$. This is the one with nonzero critical module, and it is unique. Definition 0.4 of Long and Zhu lists only two numerical properties (the level and the index interval). A second, degenerate orbit with zero critical module and exactly the same action could share these numbers. The min-max principle does not select such an orbit. This case is not covered: we do not prove that such an orbit cannot exist, and we do not claim the conclusion for it (Remark 6.3 in `proof.md`). The orbit that carries $`c_N`$ has both numerical properties, so it is an admissible value of the map $`p`$ of Long and Zhu, and Theorem 1.5 of Liu and Ou needs nothing more.

## Closest earlier results

- Public issue #16056 (on problem PC-11361): for dynamically convex flows with finitely many prime orbits on the standard contact sphere, at least $`r`$ primes are strongly nondegenerate and irrationally elliptic, where $`r`$ is the rational rank of the reciprocal periods. Degeneracy is allowed. It uses local symplectic homology.
- Cineli, Ginzburg, Gurel, arXiv:2611.17542, Theorem D: at least two nondegenerate irrationally elliptic orbits for smooth dynamically convex flows. The idea of comparing the two sides of a recurrence event is there.
- Li, Liu, Wang, arXiv:2510.06597, Theorem 1.8 and Section 5.2: the endpoint argument for star-shaped domains.
- Cineli, Ginzburg, Gurel, arXiv:2410.13093: Theorem C (one-dimensional filtered symplectic homology), Theorem E (degree bijection) and Theorem A, part (M1) (at least $`n`$ prime closed orbits), for smooth dynamically convex hypersurfaces. The order of the argument for Proposition 9 (bounded bars, Smith inequality, recurrence) follows that paper.
- arXiv:2410.13673, Theorems C.1 and C.2: for smooth nondegenerate strongly convex domains the homology of the sublevels of Clarke's dual functional is the filtered positive symplectic homology. So for such domains Proposition 9 corresponds to Theorem C of arXiv:2410.13093.

In the smooth case the main ingredients are therefore public. The step beyond them is the $`C^2`$ proof and the identification of the orbit.

New here: the statement for the Long-Zhu orbit $`x_{j(1)}`$ and every direction $`a`$, the whole argument for $`C^2`$ convex hypersurfaces with the classical dual action in place of symplectic homology, and a short count that gives $`\delta=n-c`$ and $`c\ge n`$.

## What stays open

- Whether all closed characteristics are irrationally elliptic (Conjecture 2 in arXiv:2603.12656).
- Whether extra orbits with zero critical module can exist, in particular one with exactly the action of the carrier of $`c_N`$.
- The $`C^2`$ star-shaped dynamically convex case. The proof uses convexity through the dual action.
