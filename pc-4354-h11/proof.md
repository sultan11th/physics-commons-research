# Variational energy of the open 8 x 8 Hubbard lattice at U = 8 with 28 + 28 electrons

## 1. Statement

Sites are $`i=(x,y)`$ with $`x,y\in\{0,\dots,7\}`$, numbered $`i=x+8y`$. Bonds join nearest neighbours, with open edges (112 bonds).
The Hamiltonian is

```math
H=-\sum_{\langle ij\rangle,\sigma}(c^\dagger_{i\sigma}c_{j\sigma}+c^\dagger_{j\sigma}c_{i\sigma})+8\sum_i n_{i\uparrow}n_{i\downarrow},
```

restricted to 28 electrons of each spin. $`E_0`$ is its lowest eigenvalue divided by 64.

The states F1 to F5 are given by the text files `states/F1.par` to `states/F5.par` (Section 2). They have 9, 10, 11, 12 and 13 layers.
F5 is the headline state.

**Results.** The numbers are in the table of Section 6 and are recomputed from the raw bins by `verify.py`.

1. (Exact) For every state of the form of Section 2 the sampled quantity equals $`\langle\psi|H|\psi\rangle/\langle\psi|\psi\rangle`$
   with no time-step error, so its value is an upper bound of $`E_0`$ (Lemmas 1 to 4).
2. (Sampled) The energies per site of F1 to F5 with their standard errors.
3. (Estimate, not a theorem) A value of $`E_0`$ with a statistical and a separate systematic error (Section 7).

## 2. The states

A state file holds the line `8 8 28 8 n` and then $`n+1`$ rows of 304 numbers. Row 0 defines the determinant, row $`l`$ defines layer $`l`$.
Each row lists 112 bond numbers $`b_{ij}`$, 64 numbers $`\rho_i`$, 64 numbers $`m_i`$ and 64 numbers $`g_i`$. The bond order is: for $`y`$, for $`x`$,
first the bond to $`x+1`$, then the bond to $`y+1`$. For spin $`\sigma=\pm1`$ a row defines the real symmetric matrix

```math
K_\sigma=-\sum_{\langle ij\rangle}b_{ij}(e_ie_j^T+e_je_i^T)+\mathrm{diag}(\rho_i+\sigma m_i).
```

$`P_\sigma`$ is the $`64\times28`$ matrix of the eigenvectors of $`K^{(0)}_\sigma`$ with the 28 lowest eigenvalues, and $`|P\rangle`$ is the
Slater determinant with these orbitals. With $`W_l=\exp(-\sum_\sigma c_\sigma^\dagger K^{(l)}_\sigma c_\sigma)`$ and
$`V_l=\exp(-\sum_i g^{(l)}_i n_{i\uparrow}n_{i\downarrow})`$, all $`g\gt 0`$, the state is

```math
|\psi\rangle=W_nV_n\cdots W_1V_1|P\rangle .
```

The parameters are arbitrary real numbers as far as the bound is concerned. The first 6 layers come from an energy minimisation. The
remaining layers are plain Trotter layers with steps $`\tau`$ that shrink towards the end: (.04,.03,.02), (.06,.05,.04,.03),
(.08,.07,.055,.045,.03), (.1,.085,.07,.055,.04,.03) and
(.1,.095,.085,.075,.06,.05,.035), so $`g=8\tau`$ on every site and the hop number between two steps is their mean.

## 3. The upper bound

**Lemma 1.** If $`\psi\ne0`$ is real with 28 electrons of each spin, then $`\langle\psi|H|\psi\rangle/\langle\psi|\psi\rangle\ge64E_0`$.

*Proof.* $`H`$ conserves both electron numbers and is a real symmetric matrix on this finite-dimensional sector. Expand $`\psi`$ in an
orthonormal eigenbasis of $`H`$ in the sector. The quotient is a weighted mean of eigenvalues, all at least $`64E_0`$. ∎

$`\psi\neq0`$ here because $`|P\rangle\ne0`$ (the orbitals are orthonormal) and each $`V_l`$ and $`W_l`$ is invertible (an exponential of an operator).

## 4. The auxiliary field formula

**Lemma 2.** Let $`g\gt 0`$ and $`\cosh a=e^{g/2}`$, $`a\gt 0`$. For $`n_\uparrow,n_\downarrow\in\{0,1\}`$,

```math
e^{-gn_\uparrow n_\downarrow}=\tfrac12\sum_{s=\pm1}e^{(as-g/2)n_\uparrow+(-as-g/2)n_\downarrow}.
```

*Proof.* For $`(0,0)`$ both sides are 1. For $`(1,0)`$ and $`(0,1)`$ the right side is $`e^{-g/2}\cosh a=1`$. For $`(1,1)`$ the terms $`\pm as`$ cancel
and the right side is $`e^{-g}`$. ∎

**Lemma 3.** For a real $`64\times64`$ matrix $`A`$ and a Slater determinant $`|\Phi\rangle`$ of the columns of a $`64\times28`$ matrix $`\Phi`$,
$`\exp(\sum_{ij}c_i^\dagger A_{ij}c_j)|\Phi\rangle`$ is the Slater determinant of the columns of $`e^A\Phi`$. For two such matrices
$`\langle\Phi|\Phi'\rangle=\det(\Phi^T\Phi')`$. If this is not zero,
$`\langle\Phi|c_i^\dagger c_j|\Phi'\rangle/\langle\Phi|\Phi'\rangle=G_{ji}`$ with $`G=\Phi'(\Phi^T\Phi')^{-1}\Phi^T`$.

*Proof.* Put $`X=\sum_{ij} c_i^\dagger A_{ij}c_j`$ and $`c^\dagger(\phi)=\sum_i\phi_ic_i^\dagger`$. Then $`[X,c^\dagger(\phi)]=c^\dagger(A\phi)`$. The function
$`F(t)=e^{tX}c^\dagger(\phi)e^{-tX}`$ solves $`F'=[X,F]`$ with $`F(0)=c^\dagger(\phi)`$, and so does $`c^\dagger(e^{tA}\phi)`$. Hence
$`e^{X}c^\dagger(\phi)e^{-X}=c^\dagger(e^A\phi)`$. Since $`X|0\rangle=0`$, applying $`e^X`$ to $`c^\dagger(\phi_1)\cdots c^\dagger(\phi_{28})|0\rangle`$ gives the
first claim. The overlap formula is the Cauchy-Binet formula, because the amplitude of $`|\Phi\rangle`$ on a set of 28 sites is the minor of
$`\Phi`$ on these rows. For the third claim take $`A=\varepsilon E_{ij}`$ with the matrix unit $`E_{ij}`$ and differentiate
$`\det(\Phi^Te^{\varepsilon E_{ij}}\Phi')`$ at $`\varepsilon=0`$. Jacobi's formula gives
$`\det(\Phi^T\Phi')\,\mathrm{tr}[(\Phi^T\Phi')^{-1}\Phi^TE_{ij}\Phi']=\det(\Phi^T\Phi')\,G_{ji}`$. ∎

Apply Lemma 2 to each site of each layer in the ket and in the bra. This gives $`2n\cdot64`$ signs $`s`$. For fixed $`s`$ the ket is a product of
one Slater determinant $`\Phi'_\sigma(s)`$ for each spin and the bra a product of $`\Phi_\sigma(s)`$. Put
$`w(s)=\prod_\sigma\det(\Phi_\sigma^T\Phi'_\sigma)`$ (the common factor $`2^{-128n}`$ cancels in all ratios).

**Lemma 4.** Let $`M(s)`$ be the matrix element of $`H`$ between the bra and the ket of the configuration $`s`$ (same common factor removed). Then

```math
\frac{\langle\psi|H|\psi\rangle}{\langle\psi|\psi\rangle}=\frac{\sum_sM(s)}{\sum_sw(s)},
```

and $`M(s)=w(s)e(s)`$ whenever $`w(s)\ne0`$, with $`G^\sigma`$ from Lemma 3 and

```math
e(s)=-\sum_{\langle ij\rangle,\sigma}(G^\sigma_{ij}+G^\sigma_{ji})+8\sum_iG^\uparrow_{ii}G^\downarrow_{ii}.
```

*Proof.* The numerator and the denominator on the left are finite sums over $`s`$ by Lemma 2. For fixed $`s`$ the bra and the ket factorise between
the two spins, so the matrix element of $`n_{i\uparrow}n_{i\downarrow}`$ is the product of the two single-spin values, and Lemma 3 gives each term. ∎

No step used a small time step, so there is no Trotter error in this statement. The Trotter layers only define which state is measured.

## 5. Sampling

`src/fast.cpp` visits the slices up and down in turn and updates each sign with a heat-bath step. The weight ratio of a flip is
exact by the rank-one determinant formula. Slice $`n`$ next to the middle is treated in a special way. The configurations are drawn there from

```math
Q(s)=|w(s)|+\sum_{i=1}^{64}|w(s^{(i)})|,
```

where $`s^{(i)}`$ is $`s`$ with sign $`i`$ of this slice flipped.

This is done as follows. The heat-bath chain has the stationary law $`|w|/Z`$. At a measurement, one of the 65 choices "no flip, flip site 1, ..., flip
site 64" is drawn uniformly and applied to a copy of the configuration. The copy has the law $`Q(s)/(65Z)`$, because it is reached from $`s`$ itself and
from each $`s^{(i)}`$ with probability $`1/65`$. The chain then continues from the original configuration.

**Lemma 5.** For $`Q(s)\gt 0`$ put $`N(s)=[M(s)+\sum_iM(s^{(i)})]/Q(s)`$ and $`D(s)=[w(s)+\sum_iw(s^{(i)})]/Q(s)`$. If $`M`$ vanishes on every
configuration with $`Q=0`$, then the ratio of the means of $`N`$ and $`D`$ under $`Q`$ equals the quotient of Lemma 4.

*Proof.* The sum over $`s`$ of $`Q(s)N(s)`$ counts each term $`M(s)`$ exactly 65 times, because $`s\mapsto s^{(i)}`$ is a bijection
for each $`i`$. The same holds for $`D`$. ∎

The condition concerns only configurations where $`w`$ vanishes together with its 64 neighbours. This needs 65 exact zeros of polynomials
in the entries of the stored matrices. We did not prove that this never happens for the stored parameters, and we saw no sign of it (the largest
$`|N|`$ is recorded in every bin). $`M(s)`$ is evaluated through $`w(s^{(i)})e(s^{(i)})`$ as a polynomial in the flip changes, so a small $`w(s^{(i)})`$ does no harm.
The numpy sampler in `verify.py` uses the simpler estimator $`\mathrm{sign}(w)e`$ under $`|w|`$ and agrees.

**Rounding.** All operations are in double precision and the layers are multiplied without stabilisation. This was tested on F5 in three ways.

- Once per bin the program compares the updated Green function with a fresh one. In 215506 such checks (`runs/update_error_F5.txt`) the relative difference
  has median 7.831e-08, 99 percent point 2.992e-06, 99.9 percent point 1.111e-05 and maximum 3.616e-04. The production run warns above $`10^{-4}`$. One of the 27
  walkers did so, with a largest value of $`1.1\cdot10^{-4}`$. Without this walker the F5 energy is -0.69980(13).
- 438 configurations sampled by the C++ program were stored with their sign and local energy, taken from the updated matrices. `verify.py` contains an
  independent evaluation with 200 binary digits, including the orbitals, the exponentials $`e^{-K}`$ and the constants $`a`$. All 438 signs agree. The local
  energy per site differs by at most $`6.8\cdot10^{-8}`$, and by $`1.9\cdot10^{-10}`$ on average. The standard error of F5 is $`1.3\cdot10^{-4}`$.
- The method has a limit. On 4 x 3 sites with 5 + 5 electrons and strong random layers ($`g`$ from .8 to 1.6) the sampler was compared with exact many-body energies
  (`runs/stress/`):

| layers | exact | sampler | sign | median update error | largest update error |
|---|---|---|---|---|---|
| 6 | -0.599618 | -0.59959(8) | 0.72 | 1.4e-12 | 1.5e-8 |
| 10 | -0.610110 | -0.61011(25) | 0.43 | 8.3e-10 | 9.9e-5 |
| 13 | -0.616920 | -0.61691(54) | 0.24 | 2.3e-7 | 9.9e-2 |
| 16 | -0.600391 | -0.60210(61) | 0.14 | 3.2e-5 | sign errors |

With 16 such layers the result is too low by 2.8 standard errors, so rounding can break the upper bound there. The update errors show the failure.
Deeper or stronger layers than those of F5 need a stabilised product.

**Errors.** Each row of the raw files holds the sums over consecutive measurements of one walker (4000 or more). Three errors of the ratio of sums are
computed: a delete-one jackknife over single rows, the same over blocks of 10 rows of one walker, and a delete-one jackknife over the independent walkers. The
largest of the three is quoted. These are standard errors of a sampled quantity, so the bound is a statement at a stated confidence level and not a
certified inequality.
The level is nominal: 27 walkers determine the standard error only to about $`1/\sqrt{52}`$, which is 14 percent.

## 6. Measured energies

| state | layers | last stage | sign | samples | energy per site | standard error | two standard errors above |
|---|---|---|---|---|---|---|---|
| F1 | 9 | 0.09 | 0.525 | 4e+07 | -0.69867 | 0.00009 | -0.69851 |
| F2 | 10 | 0.18 | 0.369 | 6.8e+07 | -0.69910 | 0.00005 | -0.69900 |
| F3 | 11 | 0.28 | 0.231 | 2.3e+06 | -0.69867 | 0.00044 | -0.69780 |
| F4 | 12 | 0.38 | 0.136 | 1.7e+08 | -0.69967 | 0.00011 | -0.69944 |
| F5 | 13 | 0.50 | 0.067 | 3.1e+08 | -0.69976 | 0.00013 | -0.69950 |

F5 was added after the data of F4 had been seen. It was named the headline state before its own production run started, so no choice among outcomes was made.
F4 alone supports the same conclusion. Its first and second half give -0.69975(18) and -0.69978(18). The energies of F4 and F5 are
below the tensor network value -0.69928(3), and both agree with the neural value -0.69952. F3 was measured only in the short first phase, so its error is large.
It lies 1.6 standard errors above the line through its neighbours.

*Remark (added after the data were seen).* $`E_0`$ is at most each of $`E_4`$ and $`E_5`$, so it is at most every weighted mean of them. The mean with
inverse variance weights is -0.69971(9). This is not used for the headline bound.

## 7. Estimate of $`E_0`$ (not a theorem)

Let $`E_1`$ and $`E_5`$ be the energies of F1 and F5. The two states differ only in the length of the last stage (.09 and .5). Put

```math
r=\frac{E_5-E_0}{E_1-E_5}.
```

On small lattices everything is computed exactly, with six plain steps of .12 on a mean-field determinant (staggered field 0, .2 or .4) followed by the same
last stages. The six lattices of the checker give 18 values of $`r`$. A seventh lattice, 2 x 6 with 5 + 5 electrons, gave 2.22 to 2.52 and is left out of the
checker because it is slow. For 8 x 8 we take $`E_0=E_5-r(E_1-E_5)`$ with the median of the 18 values. The whole range of $`r`$ is the systematic range. The
errors of $`E_1`$ and $`E_5`$ give the statistical error. The assumption is that $`r`$ for 8 x 8 lies in the range seen on the small lattices. This is
not proved. Gaps are smaller on a larger lattice, which favours large $`r`$, so the lower end of the range is the less safe one.

The ratios spread by a factor of 16, so the estimate is a rough guide.

**Result.** The gain from F1 to F5 is .00109. The median ratio is 1.38 and the range is .30 to 4.96. This gives $`E_0=-0.7013`$, statistical error 0.0004, systematic range
-0.7052 to -0.7000 (rounded outward).

## 8. Relation to earlier work

The method is not new. Variational projector Monte Carlo (arXiv 2612.03996) and variational auxiliary field Monte Carlo (arXiv 2101.07045) are
published. Public DMRG scripts for this lattice reach -0.69840 (github.com/hczhai/2d-hubbard-dmrg-2024). A tensor network paper with D = 40 (arXiv 2612.39653)
says that its energy matches the neural value, with the digits only in a figure. New here are the stored state, its error bar and the runnable code.
The published tensor network value -0.69928(3) (arXiv 2502.13454) has an error bar that is 4.3 times smaller than ours. The published neural value -0.69952
(arXiv 2507.02644) has no error bar.
