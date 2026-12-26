# PC-3599: n equal-charge quasihole generators at every hierarchy level

**Result.** Yes for $`m\ge3`$, and for $`m=1`$, $`n\ge2`$ the class is empty because all homogeneous correlators vanish at large size. In detail, for every positive definite chiral Haldane-Halperin hierarchy matrix with parent $`m\ge3`$ odd and even $`p_j\ge2`$, at every level $`n\ge2`$, there are $`n`$ explicit
hole vertices in one topological sector with the same positive charge and spins that differ by nonzero integers. For a sequence of particle numbers that grows without bound their lowest-Landau-level
correlators are polynomials and are linearly independent at a fixed hole position, also modulo all derivatives and displacements of each other.

**Size of the charge.** The question sets no bound on the charge, and the result uses this. The common charge is large: it is $`27e/5`$ at $`\nu=2/5`$, where the smallest charge is $`e/5`$.
At the smallest charge the count can fail: at $`\nu=4/11`$ there is only one nonnegative hole vector of charge $`e/11`$. The smallest charge that carries $`n`$ generators is open.
At a large charge the lattice part is easy, and plain linear independence follows from nonvanishing because the total degrees differ. The substance is the proof that the correlators do not vanish at arbitrarily large size, and their independence modulo derivatives.

**Construction.** Let $`M=np_1`$, $`Y=(m+n)M`$ and $`V_a=Y+K_{aa}+a-1`$. Take $`l^j=V-K((M-j)e_1+je_2)`$ for $`j=0,\dots,n-1`$, with group sizes $`(M-j)e_1+je_2+sR`$, $`s=0,1,2,\dots`$.
Here $`R`$ is the vector of relative group sizes of the hierarchy state ($`R_n=1`$, $`R_a=R_{a+1}+(p_a-2)\sum_{b\gt a}R_b`$). For these sizes the highest powers of all groups are exactly equal.

## Claims

1. The $`l^j`$ are nonnegative, distinct, in one class modulo $`K\mathbb Z^n`$, with equal positive charge and integer, strictly decreasing spins. All correlators have equal electron number and equal highest power (proof.md, section 2).
2. Walk lemma. Between two states with equal highest powers, the signed sum over all orders of removing the electron with the highest power is $`\pm`$ a product of nested determinants, and none of them vanishes (Propositions 4 and 5).
3. At the base sizes generator $`j`$ has a leading prefix that beats all smaller $`j`$, with coefficient $`\pm(m-1)^j`$ (Lemma 7).
4. The correlators are linearly independent at every $`s`$ and every fixed hole position, modulo all hole derivatives of any order and all displacements (Theorem, part 3).
5. All derivatives up to order $`\kappa_j=\sum_aN_a(l^j_a-a+1)`$ are independent as well. This bound grows linearly with the electron number (Theorem, part 4).
6. Scope. For $`m=1`$, $`n\ge2`$ the filling is above 1 and all homogeneous correlators vanish at large size, so this case contains no state to which the question applies. With nonnegative hole vectors the common charge cannot always be the smallest one: at $`\nu=4/11`$ only one such vector has charge $`e/11`$. At $`\nu=2/5`$ the common charge of the construction is $`27e/5`$.

Claims 1 to 6 are proved in `proof.md` for all parameters. `verify.py` checks them in finite ranges with exact arithmetic. For claims 4 and 5 it evaluates the full antisymmetrized correlators from their definition, without using the walk.

- Claim 2 also compares the walk with the full polynomial. In 7 cases the leading coefficient, found by exact interpolation, equals the walk value times the smaller correlator, and all larger prefixes vanish.
- Claim 4 uses the families of the theorem, with derivative orders above the largest difference of total degrees. So rows of equal degree from all generators are compared.
- Claim 5 uses the theorem family once (4 electrons, $`Y=20`$) and three cases with smaller $`Y`$ (11 or 12) and 3 electrons. The smaller cases test the bound $`\kappa_j`$, which does not depend on the choice of $`Y`$, and not the family of the theorem.

## Reproduce

`python3 -I verify.py` (Python 3 with numpy, about 25 seconds). The output is in `check_output.txt`. Negative controls: $`m=1`$, removed derivatives, a repeated generator, and a single electron.

## What stays open

- The smallest charge at which $`n`$ generators exist. The charge used here is large, and the same proof gives any number $`J`$ of generators at a charge that grows with $`J`$.
- Relations among the very highest hole derivatives (orders above $`\kappa_j`$). The question does not need them.
- Other particle numbers than the stated sequence, and hierarchy states with quasihole condensation, whose $`K`$ is not positive definite.

## Closest earlier result

arXiv:1601.01697, section V.1.2, states the claim as a belief that was tested on several matrices of rank two and three. arXiv:0712.3848, section III, uses the same highest-power rule for the thin-torus limit, breaks ties by convention and does not
examine cancellation. New here: the complete set of tied orders, the proof that their signed sum is not zero, the explicit generators, and the independence proof.
