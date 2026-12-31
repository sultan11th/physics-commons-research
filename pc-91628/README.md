# Yes: rare position tracking leaves a universal extrapolation length, $`\ell=2.324810\ldots`$

**Question.** A walker on sites $`0,\dots,N`$ takes steps $`e^{iA}`$. After each step sites $`0`$ and $`N`$ are tested, and on survival a full position measurement is made with probability $`p`$. Let $`h_{N,p}(j)`$ be the probability of stopping at $`N`$. Is there one constant $`0\lt \ell\lt \infty`$ with $`p(Nh_{N,p}(j)-j)\to\ell(1-2j/N)`$, uniformly in the bulk, when $`p\to0`$, $`N\to\infty`$ and $`Np\to\infty`$ jointly?

**Answer.** Yes. The limit holds along every joint sequence, with no order of limits assumed. The constant is explicit:

```math
\ell=1+\frac2\pi+\frac12\sum_{n\ge0}\langle\omega\,\mathcal T^n1\rangle,\qquad 2.32481022\lt \ell\lt 2.32481023 .
```

Here $`\langle\cdot\rangle`$ is the average over $`k`$ uniform on $`(0,\pi)`$, $`v=2\sin k`$, and
- $`\omega=vH^2(1-A)`$ and $`(\mathcal Tf)(v)=\frac12\langle\omega(k')f(k')/(v+v')\rangle_{k'}`$,
- $`H(k)=\sqrt{1+\sin k}\,\exp\big(\frac1\pi\int_0^k\log\cot\frac t2dt\big)`$,
- $`A(k)=2\sin k/|g|^2`$ is the probability that the detector absorbs a wave of momentum $`k`$, with $`|g|^2=(\frac12+\sin k)^2+(\chi-\cos k)^2`$, $`\chi=\sum_{n\ge1}[m(2\pi n-2\cos k)-m(2\pi n+2\cos k)]`$ and $`m(\zeta)=\frac12(\zeta-\sqrt{\zeta^2-4})`$.

The series has nonnegative terms. If it is cut after the term with index $`n`$, the error in $`\ell`$ (with the factor $`\frac12`$ included) is at most $`18e^{2G/\pi}(8/9)^{n+1}`$ ($`G`$ is Catalan's constant).

## Claims

1. **Limit theorem.** There is one constant $`0\lt \ell\lt \infty`$ such that the limit in the question holds for every $`0\lt \eta\lt 1/2`$. Proved in `proof.md`, Sections 2 to 6. The program only tests consistency on exact chains with $`1/p=8,16,32`$.
2. **One coherent interval.** In units of $`1/p`$ sites the law of one coherent interval near a detector converges in $`L^1`$ to one flight of a classical particle with speed $`2\sin k`$ that is absorbed at the detector with probability $`A(k)`$ and is reflected otherwise. Proved in Sections 3 to 5, tested numerically.
3. **Formula.** $`\ell`$ is given by the series above with the stated error bound. Proved in Sections 7 and 8, tested numerically against a discrete-ordinates solution and an exactly solvable family of walls.
4. **Value.** $`2.32481022\lt \ell\lt 2.32481023`$. Certified by interval arithmetic in the program, with the reduction proved in Section 9.
5. **Effect of reflection.** $`\ell\gt 1+2/\pi+0.68`$. The number $`1+2/\pi`$ is the value for a wall that absorbs everything. That number was known before (see below).

## Reproduce

`python3 -I verify.py` from this folder (numpy, mpmath, sympy, about 75 seconds on one core, about 1 GB of memory). It prints one line per claim and exits with 0 only if all pass. The output is in `check_output.txt`. The negative controls are swapped roles of the two bounding measures, shifted digits, a wrong reflection law and the value without reflection.

## What to expect at finite size

The theorem has no rate. In exact chains the bulk profile is close to $`h=(j+a)/(N+2a)`$ with $`pa=2.0576,\ 2.1911,\ 2.2579`$ at $`1/p=8,16,32`$ with $`N=480,640,1120`$. The value of $`pa`$ still depends slightly on $`N`$ at these sizes. The distance of $`pa`$ to $`\ell`$ halves when $`p`$ halves. For such a profile $`p(Nh-j)=\frac{pa}{1+2a/N}(1-2j/N)`$, so the approach to the limit in $`Np`$ is slow, of order $`1/(Np)`$. This paragraph is an observation, not a proved statement.

## Earlier work and what is new

- The proposers' note (github.com/DelicateNorman/tracked-quantum-exit, `proof.md`) proves $`|h-j/N|\le C/(Np)`$. It gives the scale but no coefficient and no profile.
- Closest exact analogue: Žnidarič, arXiv:1005.1271. A boundary-driven chain with continuous dephasing has an exactly linear profile with an explicit boundary offset. The dynamics and the boundary are different, and there is no projective detector.
- Closest kinetic result: d'Eon and McCormick, arXiv:1905.07825. The Milne problem in a two-dimensional half space has extrapolation distance $`0.8183098862`$, which is $`\frac12(1+\frac2\pi)`$, and a closed form of $`H`$. So $`1+2/\pi`$ and $`H`$ are not new. The wall there does not have the reflection law $`A(k)`$.
- Kinetic limits with a point absorber and reflector (Komorowski and Olla, arXiv:2010.04721) and their diffusive limit (Basile, Komorowski and Olla, arXiv:1903.02621) are known for oscillator chains, at leading order. The run-and-tumble picture under dephasing is in Coppola, arXiv:2501.12155.
- Repeated projective detection on a lattice: Dhar, Dasgupta, Dhar and Sen, arXiv:1410.8701, map the step followed by projection to an effective non-Hermitian Hamiltonian by perturbation theory. There is no position tracking, and we found no reflection law for step one there.
- New here: existence of the limit for this protocol in the full joint regime, the affine profile, the constant with its reflection term, and its certified value.

## What stays open

A rate of convergence, the next order in $`p`$, other time steps (the proof uses step one, where the band width 4 is below $`2\pi`$), and a closed form of $`\ell`$ without a series.
