# PC-3599: n equal-charge quasihole generators at every hierarchy level

Let $`e/q`$ be the smallest quasihole charge, $`K`$ the chiral hierarchy matrix with odd parent $`m\ge3`$ and even $`p_j\ge2`$, and $`n\ge2`$ the level.

**Result.**

- **At a large common charge: yes, for every state.** Every such state has $`n`$ explicit hole vertices in one topological sector with the same positive charge and integer spin differences. Their lowest-Landau-level correlators are polynomials and are linearly independent at a fixed hole position, modulo all derivatives and displacements of each other, for particle numbers that grow without bound. The common charge in this theorem is large ($`27e/5`$ at $`\nu=2/5`$). At such a charge the number of generators is not limited by $`n`$.
- **The smallest charge $`e/q`$: not for every state.** If all $`p_j=2`$ (for example $`\nu=2/5`$, $`3/7`$) there are $`n`$ generators at $`e/q`$, given by the unit vectors, with equal primary spins. At level two with $`p_1\ge4`$ there is exactly one. The counterexample $`\nu=4/11`$ has only the vector $`(0,1)`$ at $`e/11`$. The vector $`(1,-2)`$ is in the same sector with spin higher by 1, but its correlator has a pole of order 3 at the hole, and the pole does not cancel.
- **Level two completely.** The smallest charge with two generators is exactly $`(p_1-1)e/q`$, for example $`3e/11`$ at $`\nu=4/11`$ and $`e/5`$ at $`\nu=2/5`$.
- For $`m=1`$, $`n\ge2`$ the class is empty, because all homogeneous correlators vanish at large size.

**What is counted.** The count concerns the insertions that the question names: vertices labelled by lattice vectors, their hole derivatives and displaced copies, and finite combinations of these. Other descendants, for example current modes acting on a vertex, are not treated.

## Claims

1. Large charge, lattice part. The vectors $`l^j`$ of Theorem 1 are nonnegative, distinct, in one class modulo $`K\mathbb Z^n`$, with equal positive charge and integer spin differences. Electron number and highest power are equal (proof.md, section 2).
2. Walk lemma. The signed sum over all tied orders of removing the electron with the highest power is $`\pm`$ a product of nested determinants, and none of them vanishes (Propositions 4 and 5).
3. Large charge, every $`K`$. The $`n`$ correlators are independent at every size of the sequence, modulo all hole derivatives and displacements. All derivatives up to an order that grows linearly with the electron number are independent too (Theorem 1). The number of generators can be any $`J`$, so it is not limited by $`n`$.
4. Small charge, positive part. If $`p_1=\dots=p_{n-2}=2`$ and $`p_{n-1}=p`$, there are $`n`$ generators at charge $`(p-1)e/q\lt e`$, and all their nonzero hole derivatives are independent (Theorem 2). For all $`p_j=2`$ this is the smallest charge $`e/q`$.
5. Small charge, negative part. In the class of claim 4 every hole vector with a negative entry gives a singular correlator for strictly decreasing group sizes (Lemma 12). At level two with $`p_1\ge4`$ there is exactly one generator at each charge $`de/q`$ with $`d\le p_1-2`$, combinations of singular insertions and their derivatives do not help, and there are exactly two generators at $`(p_1-1)e/q`$ (Theorem 3).
6. Scope. For $`m=1`$, $`n\ge2`$ the filling is above 1 and all homogeneous correlators vanish at large size (Proposition 13). At $`\nu=2/5`$ the common charge of the construction in claim 3 is $`27e/5`$.

All claims are proved in `proof.md` for all parameters. `verify.py` checks them in finite ranges with exact integer and modular arithmetic. It evaluates the full antisymmetrized correlators from their definition for claims 3, 4 and 5.

## Reproduce

`python3 -I verify.py` (Python 3 with numpy, about 40 seconds). The output is in `check_output.txt`. Negative controls: $`m=1`$, removed derivatives, a single electron, and group sizes that are too small and not strictly decreasing (rank 2 of 3 and 1 of 3).

## What stays open

- For $`n\ge3`$ and some $`p_j\gt 2`$: the exact smallest charge with $`n`$ generators, state by state. At $`e/q`$ there are fewer than $`n`$ nonnegative vectors. Vectors with negative entries are proved singular only for the class of claim 4 and strictly decreasing group sizes. This does not affect the answers above, because one counterexample settles the statement for every state at $`e/q`$.
- Relations among only the very highest hole derivatives at large charge (Theorem 1, part 4). The question does not need them, because independence modulo derivatives of any order is proved.
- Descendants other than hole derivatives and displacements.
- Particle numbers outside the stated sequences in Theorems 1 and 2, and hierarchy states with quasihole condensation, whose $`K`$ is not of the chiral form used here.

## Earlier version

This revision replaces our own earlier version, issue #8690, which contained only the large-charge theorem. It is an update of that post and not a second, separate result.

## Closest earlier result

arXiv:1601.01697, section V.1.2, states the existence of $`n`$ equal-charge hole operators as a belief that was tested on several matrices of rank two and three. The sentence follows a remark on the minimal charge $`e/q`$ and does not name the common charge, so both readings are answered here. arXiv:0712.3848, section III, uses the highest-power rule for the thin-torus limit, breaks ties by convention and does not examine cancellation.
New here: the proof that tied orders do not cancel, the explicit generators at large charge for every $`K`$, the cluster lemma, the $`n`$ generators at charge $`(p-1)e/q`$, and the proof that $`e/q`$ carries only one generator at level two with $`p_1\ge4`$.
