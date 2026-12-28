# The printed Z_5 Tambara-Yamagami chain is a self-dual c = 1 compact boson without parity (two velocities), not the Z_5 parafermion CFT

**Question.** Is the thermodynamic limit of $`H=\sum_i[P_{3,i}+P_{4,i}+(3+\sqrt5)P_{2,i}]`$ (Eq. (127) of arXiv:2605.28946) along $`L\in10\mathbb N`$ the $`\mathbb Z_5`$ parafermion CFT with $`c=8/7`$?

**Answer.** No, for the operator as printed. Each of the two path components is a self-dual compact boson with $`c=1`$, two different velocities and a charge offset that is apparently incommensurate. With $`N=L/2`$ and integers $`q\equiv Q`$, $`d\equiv D`$ mod 5 (charge and twist, $`D=0`$ on the closed path) the levels are

```math
E=e_\infty N+\frac{2\pi}N\Big[v_R\Big(\frac{(q+d-2\rho N)^2}{20}+a-\frac1{24}\Big)+v_L\Big(\frac{(q-d)^2}{20}+b-\frac1{24}\Big)\Big]+O(N^{-2}),\qquad P=\frac{2\pi}N\Big(\frac{qd}5+a-b\Big),
```

with $`v_R\approx0.999`$, $`v_L\approx0.46`$, $`\rho\approx0.1980`$, $`e_\infty\approx0.4462`$ and partition-number multiplicities for the oscillator levels $`a,b`$. An exact duality fixes the radius (dimensions $`(q^2+d^2)/10`$). Because $`\rho N`$ mod 5 keeps moving, the scaled spectrum on the closed path has no single limit along $`L\in10\mathbb N`$. Every convergent subsequence has a $`c=1`$ limit.

The numbers of Fig. 21 of the source, which suggested $`c=8/7`$, belong to a different operator, $`-\sum_i(P_{1,i}+(3+\sqrt5)P_{2,i}+P_{3,i})`$. That one is the ferromagnetic Fateev-Zamolodchikov chain and is in the parafermion class.

**Status of the evidence.** The duality is proved for every $`N`$. The identification of the continuum limit is numerical, as the question allows. It is not a theorem.

## Claims

1. **Exact structure (proof, all N).** Charge sector $`Q`$ with twist $`D`$ is unitarily equivalent to charge $`D`$ with twist $`Q`$, with equal lattice momentum. The program tests $`N=3,4`$.
2. **Sector multiplicities.** For $`N=7,8,9,10`$ every level with $`N(E-E_{\min})\lt 5`$, in all 25 sectors and at all momenta (50 to 61 levels per size), matches the boson list one to one. The ring $`N=11`$ was not used in the fit and matches in the same way. At $`N=10`$ and 11 the match also holds up to 6.5 (92 and 98 levels), including second-level states.
3. **Central charge.** Ten joint fits up to $`N=40`$ give $`c`$ in $`[0.98,1.01]`$ and $`\rho`$ in $`[0.1979,0.1982]`$. Six of them include terms of order $`N^{-3}`$ ($`c`$ between 0.997 and 1.004). The four without such terms give $`c`$ between 0.985 and 0.992. Ratios of level differences, with no fit, give the self-dual radius within 0.011 of the expected 0.4 at $`N=11`$. With the radius left free and the velocities taken from descendant spacings only, $`c`$ is in $`[0.95,1.05]`$. These are spreads of fits, not rigorous bounds. Half-ring entropies at fixed densities give a slope in $`[0.96,1.06]`$.
4. **Prediction.** Parameters fitted to $`N\le10`$ only predict all computed sector minima at $`N=15`$ to 40 within 0.04 in $`N E`$, and their lattice momenta where measured. At $`N=40`$ all five $`D=0`$ sectors lie about 0.024 below the prediction. This is one common shift of $`e_\infty`$ by $`-1.5\times10^{-5}`$, not a shift of $`c`$. Six states (the five $`D=0`$ ground states at $`N=40`$ and one at $`N=20`$) are stored and contracted by the program. The $`D=0`$ ground state at $`N=20`$ has momentum $`4\cdot2\pi/20`$.
5. **Exclusion of the parafermion class.** The $`D=0`$ sector gaps miss the parafermion pattern by at least 28 percent (relative norm) at $`N=10,15,20,30,40`$, for the best velocity and any vacuum charge. The same holds for the boson formula on a grid of all offsets and $`v_L/v_R`$ from 0.1 to 1. The control chain passes the parafermion test level by level with no fitted number.
6. **Fig. 21 (supporting remark).** The operator with $`P_1`$ in place of $`P_4`$ and the opposite overall sign reproduces the figure within 0.01 at $`L=20,30,40`$. The printed operator misses the logarithm of the gap at $`L=20`$ by more than 0.5. The markers were digitised by us (reading error about 0.002), which no program can check, and the differences at $`L=40`$ (0.005 and 0.009) are several reading errors. The answer does not depend on this claim.

## Reproduce

`python3 -I verify.py` in this folder (numpy, scipy, about 2 minutes on one core). It recomputes the spectra for $`N\le8`$, spot checks the stored tables for $`N=9,10`$, contracts the six matrix product states in `states/`, and includes negative controls. `check_output.txt` is its output. The energies for $`N\ge15`$ are read from `runs/` and are variational. `src/dmrg_ring.py` produced them, `src/ed.cpp` produced the small-ring tables and `src/pack_state.py` packed the states. On this machine one $`N=40`$ run up to 300 bond states (the stored ones) took about 6 minutes and one up to 450 bond states about 12 minutes, on one core each with several runs in parallel. A run at $`N=20`$ took about 2 minutes. The stored states take 18 MB. `proof.md` has the proof, the derivation of the formula and all tables.

## Closest earlier results

* Public issue #8787 (partial) treats the same printed operator. It has the clock form, a boost obstruction, sector minima up to $`N=20`$ and the relabelled chain. It leaves the continuum limit open. New here: the continuum theory, $`c`$, both velocities, the offset law, the multiplicities, the momenta, and the operator behind Fig. 21.
* arXiv:2311.00057 argues for $`c=1`$ and the same radius in self-dual $`\mathbb Z_N`$ clock chains with $`N\gt 4`$ and parity. The printed chain breaks parity. This allows the right-moving current and produces the offset.
* hep-th/9210002 (Cardy) derives the self-dual chiral perturbation of the parafermion theory. arXiv:1710.09620 gives the continuum limits and velocities of the related $`so(5)_2`$ anyon chains, and names a $`\mathbb Z_2`$ orbifold at the antiferromagnetic point. The circle form for the clock chain rests on our data and on arXiv:1407.3790.

## What stays open

A mathematical proof of the continuum limit, a closed form for $`\rho`$, $`v_R`$, $`v_L`$, and the intended form of Eq. (127).
