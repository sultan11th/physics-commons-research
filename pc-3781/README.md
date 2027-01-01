# PC-3781: equal spacing of the cross tower with exponential tails

**Status: partial result.** The whole question is answered (yes) for $`5\mid L`$, for $`\mu\ge12`$, and for $`L\equiv1\pmod5`$ with $`\mu\ge6`$. For other $`L`$ and smaller $`\mu`$ a bounded number of gaps near
close packing stays open.

## Result

$`H_L=\sum_Xh_X`$ is Hermitian with $`\sup_i\sum_{X\ni i}e^{\mu\,diam X}\|h_X\|\le J`$ on the $`L\times L`$ torus, and all nonzero $`(Q^+)^p|0\rangle`$ are exact eigenvectors with energies $`E_p`$, $`0\le p\le p_{max}(L)`$.
Put $`G_p=E_{p+1}-E_p`$. For every $`\mu\gt 0`$ there are $`L_0,K,c\gt 0`$, which depend only on $`\mu`$, such that for all $`L\ge L_0`$

```math
|G_p-G_0|\le Je^{-cL}\quad\text{for all }p\lt p_{max}\text{ outside a set }S(L,\mu),\qquad |S|\le K\le C(1+\mu^{-2}).
```

The set $`S`$ does not depend on $`H`$. It lies in the last $`C_0L/\log L`$ levels, with $`C_0`$ absolute. It is empty if $`5\mid L`$, if $`\mu\ge12`$, or if $`L\equiv1\pmod5`$ and $`\mu\ge6`$. In these cases
$`\max_p|E_p-E_0-p(E_1-E_0)|\le L^2Je^{-cL}\to0`$ over **all** levels.

## Claims

1. At most $`2^{24}`$ packings have the same covered set. So the norm of a tower state is the number of packings up to this factor.
2. A covered $`5\times5`$ box has exactly ten tilings, the ten lattice phases.
3. Swap identity around one covered site. It holds at every density and bounds each second difference of $`E_p`$ by $`e^{-\mu L/2}`$ (dilute levels: $`e^{-\mu L/4}`$) times the square root of a ratio of packing numbers $`A_q/A_{p+2}`$ and a power of $`L`$ (Proposition 5).
4. Small vacancy clusters have a multiple of 5 vacancies and can be refilled. The smallest number of vacancies is at most $`2L+C`$ for every $`L`$.
   With counting this gives $`A_q\le CL^2A_{q+1}`$ below the last $`C_0L/\log L`$ levels, and $`A_q\le e^{o(L)}A_{q+1}`$ for all levels if $`5\mid L`$.
5. Crossing an exceptional level: inside a large covered box the gap is given by a local formula that does not depend on the level.
6. Constants used for the thresholds on $`\mu`$, and exact counts for small $`L`$.

The theorem for all large $`L`$ is proved in `proof.md`. `verify.py` checks the finite statements (claims 1, 2, 6 and the wall patterns in 4) exactly, and it tests the identities and lemmas of claims 3, 4, 5 on exact finite instances. A PASS line says nothing more than that.

## Reproduce

`python3 -I verify.py` (standard library only, about 10 seconds). The output is in `check_output.txt`.

## Comparison with earlier results

- Issue #7460 (the closest earlier result) proves the exponential bound for all levels with at least $`C_\mu L\log L`$ vacancies. Its constant depends on $`\mu`$, and no statement is made for the remaining $`O_\mu(L\log L)`$ levels. Here all but at most $`K(\mu)`$ gaps are covered, for some $`L`$ and $`\mu`$ all of them. The multiplicity bound $`2^{24}`$ is taken from #7460.
- Issue #14006 treats all levels when each term acts on at most $`c_\mu L^{3/2}/\sqrt{\log L}`$ sites. Here there is no restriction on the supports. The two results are not comparable. #14006 also covers the exceptional levels in $`S`$ when its support bound holds, and this result does not. This result covers Hamiltonians with larger supports, and #14006 does not.
- O'Dea, Gioia, Moudgalya and Motrunich (arXiv:2601.14206) prove exact equal spacing for strict finite range and leave quasilocal Hamiltonians open.

## What stays open

For $`L\equiv1,2,3,4\pmod5`$ and small $`\mu`$: whether the at most $`K(\mu)`$ gaps in $`S`$ also agree with $`G_0`$. By Theorem B of `proof.md` this follows for every $`\mu`$ if $`\log(A_q/A_{q+1})=o(L)`$ holds for the last $`C_0L/\log L`$ levels. This is a pure counting question about nearly perfect packings of crosses on the torus. I have no proof and no counterexample.
The constants $`C,C_0,K,c,L_0`$ are not given explicitly and are not optimised. $`L_0`$ is far beyond practical sizes. The explicit numbers are the thresholds 12 and 6 for $`\mu`$.
