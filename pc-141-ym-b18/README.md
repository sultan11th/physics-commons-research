# PC-141, block YM-B18: the 3D U(1) string tension is at least an Ising interface tension

**Partial result.** For every $`b\gt 0`$ the U(1) string tension is at least the interface tension of the 3D Ising model at the coupling $`\kappa(b)=\frac12\log(I_0(b)/I_1(b))`$. This gives an explicit area law on a bounded range of $`b`$.
The block asks for an area law at every coupling $`b\gt 0`$ and invites sharper string-tension bounds. This result sharpens the bound. It does not give an area law for large $`b`$, where the Ising tension at $`\kappa(b)`$ is zero.

## Result

Compact U(1) on $`\mathbb{Z}^3`$, weight $`\exp(b\sum_p\cos\theta_p)`$, any free finite box, $`C`$ any coordinate rectangle $`R\times T`$ in it with $`R,T\ge1`$. Put $`\kappa(b)=\frac12\log(I_0(b)/I_1(b))`$ with Bessel functions $`I_0,I_1`$.

- **Comparison.** $`0\le\langle\cos\theta_C\rangle\le\exp(-\tau(\kappa(b))RT)`$ for every $`b\gt 0`$, where $`\tau(K)`$ is the usual interface tension of the 3D Ising model at coupling $`K`$ (Lemma 7 of `proof.md` identifies the slab definition used in the proof with it).
- **Explicit form.** $`\langle\cos\theta_C\rangle\le\exp(-s(b)RT)`$ with $`s(b)=2(\kappa(b)-K_c)^2/\kappa(b)`$ as long as $`\kappa(b)\gt K_c`$, the critical Ising coupling. With the Monte Carlo value of $`K_c`$ this is $`b\lt 1.7003`$.
- **Form without numerical input.** $`K_c`$ may be replaced by $`K_1\lt 0.25273101`$, half of the lattice Green integral. This covers $`0\lt b\le1.5290`$. The value of $`K_1`$ uses Watson's closed form, a quoted classical identity.

Known, for comparison: $`\langle\cos\theta_C\rangle\ge\exp(-2\kappa(b)RT)`$ for every $`b\gt 0`$. This is Theorem 2 (item 2) of issue #7343 and a classical consequence of Ginibre's inequality. It is not a result of this submission.

Lower bounds for the tension (rounded down):

| b | with $`K_1`$ (proved) | with $`K_c\le0.221655`$ (Monte Carlo) |
|---|---|---|
| 0.3 | 1.0312 | 1.1246 |
| 0.5 | 0.5861 | 0.6688 |
| 0.88 | 0.1802 | 0.2398 |
| 1.0 | 0.1124 | 0.1635 |
| 1.2 | 0.0395 | 0.0755 |
| 1.4 | 0.0055 | 0.0248 |
| 1.5 | 0.00027 | 0.0105 |

## Idea

By duality the loop is a ratio of partition functions of integer heights $`h`$. A trace inequality spreads the seam over a whole plane, where it becomes a boundary step from height 0 to height 1. Write $`h-\frac12=s\,a`$ with a sign $`s`$ and $`a\gt 0`$. Given $`a`$, the signs are an Ising ferromagnet, and log-concavity of $`n\mapsto I_n(b)`$ shows that every coupling is at least $`\kappa(b)`$, with equality when both heights are 0 or 1. The centre $`\frac12`$ matters. At an integer centre a coupling is zero as soon as one height sits at the centre, and no positive uniform bound is possible. Correlation inequalities do the rest.

## Claims

1. Comparison theorem at $`\kappa(b)`$. Proved in `proof.md`, Section 3. The program tests its two inequalities exactly on small systems.
2. Explicit area law with proved constants for $`0\lt b\le1.5290`$. Proved in Section 4. The program certifies the numbers. The end point 1.5290 has a margin of only $`5.0\cdot10^{-6}`$ in $`\kappa`$, so it rests on Watson's closed form of the lattice Green integral, a quoted classical identity. The program confirms it to 40 digits by a separate quadrature.
3. The range $`b\lt 1.7003`$ and the rates for $`K_c`$ in $`[0.221654,0.221655]`$. This interval is a Monte Carlo value, not a theorem.
4. $`I_1(b)/I_0(b)\lt \tanh(b/2)`$ for all $`b\gt 0`$. So the bound is stronger than the one through the subgroup $`\mathbb{Z}_4`$. Proved in Section 6.
5. The rate $`2\kappa-\log\coth\kappa`$ from the 2D Ising model for $`0\lt b\le0.9116`$, better than claim 2 for $`b`$ below about $`0.78`$. Proved in Section 5 from duality and the exact 2D correlation length, quoted from arXiv:1010.0526.
6. For closed groups $`G\subseteq U(n)`$ that contain the scalars, the same bounds with prefactor $`n`$ at $`b=n\beta`$. Proved in Section 7. The comparison with U(1) is Fröhlich's (1979) and is not new. We give a full proof with these constants, since Proposition 9.1 of arXiv:2611.38488 states it with $`2n`$ and $`2n\beta`$.

## Reproduce

`python3 -I verify.py` in this folder. Python 3.12, numpy, mpmath, about 30 to 80 seconds on one core, depending on the load of the machine. The output is in `check_output.txt`. A PASS line covers what its text says. The theorems rest on `proof.md`. `src/link_mc.py` is an independent Monte Carlo illustration on link angles (output in `runs/`), not evidence for the proof.

## What is known and what is new

- Area law at every $`b`$ with explicit but extremely small constants: claimed by Tomar, arXiv:2611.38488, Theorem 1.2 (not verified here). Its bound (1.3) reads $`\sigma(b)\ge5.4\cdot10^{-24}(Kb)^{-1/2}e^{-2.49436Kb}`$ for $`K\gt 377.38`$ and $`b\ge\beta_0(K)`$, and for smaller $`b`$ it uses the value at $`\beta_0(K)`$. Issue #7432 claims the condition $`K\gt 14.60`$ in place of $`K\gt 377.38`$ (not verified here).
- Strong coupling: issue #7343 (area law for $`b\le0.0424`$, and the bound on the other side for every $`b`$) and issue #8703 ($`b\le0.480`$, with a perimeter constant). Slicing to the 2D XY model (arXiv:2602.00436 has the slicing) together with the Aizenman-Simon rotor comparison should reach about $`b\lt 0.88`$. That is a short composition, and we have not found it written down.
- **Closest earlier result**: a composition of known parts. Ginibre's inequality bounds the U(1) loop by the $`\mathbb{Z}_4`$ loop. The $`\mathbb{Z}_4`$ model is two $`\mathbb{Z}_2`$ gauge models (Grosse, Lang, Nicolai 1981, and arXiv:2402.06374). The 3D $`\mathbb{Z}_2`$ model has an area law below its critical point with the Ising surface tension (Lebowitz and Pfister 1981, as described in arXiv:2509.02850, Theorems 8.2 and 9.1). We did not find this composition written down for U(1). The derivative bound of our Section 4 is that of Lebowitz and Pfister. The gain over the composition:

| | range, proved constants | range, Monte Carlo $`K_c`$ | rate at $`b=1`$, proved |
|---|---|---|---|
| through $`\mathbb{Z}_4`$ (rounded up) | $`b\lt 1.3965`$ | $`b\lt 1.5229`$ | 0.0920 |
| here (rounded down) | $`b\le1.5290`$ | $`b\lt 1.7003`$ | 0.1124 |

- **Closest earlier use of the method**: E. Rivera Ferraiuoli and R. Nissim, On height functions and 3D U(1) lattice gauge theory (MIT SPUR 2024). They study the integer heights dual to 3D U(1) and look for a new proof of the area law. Their Lemma 3.5 says that, given $`|h-a|`$ for an integer $`a`$, the signs of $`h-a`$ are an Ising model with couplings of the same form as ours. Their Section 4.1 says that domination by one fixed model seems unlikely, since several couplings are expected to be zero. They do not obtain a bound on the string tension. The Ising law of the signs given $`|h|`$ is used earlier by Lammers and Ott, arXiv:2101.05139, centred at 0.
- New here: the half-integer centre, at which no coupling vanishes, the uniform lower bound $`\kappa(b)`$ on the couplings from log-concavity of the Bessel weights, its use for the step free energy, and so the inequality between the U(1) and the Ising tension at $`\kappa(b)`$ with the closed formula. We found no earlier bound of comparable size for $`0.88\lt b\lt 1.70`$.
- The absence of a prefactor and of a perimeter term is a standard effect of reflection positivity and is not claimed as an advance.

## What stays open

Every $`b\ge1.7004`$ (with proved constants every $`b\ge1.5291`$). The bound is not sharp near the end of its range, where it tends to 0. The verification of the all-coupling theorem of arXiv:2611.38488 is not addressed. Matter fields and loops of higher charge are not treated.
