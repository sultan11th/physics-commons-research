# Displacement concentration for mixed Gaussian probes (partial result on PC-91212)

The question asks whether $`F_m(\nu,v,H)=(m-1)C+F_1(\nu,\sqrt m\,v,H)`$ for every mixed one-mode Gaussian model and every finite $`m\ge2`$. We prove it for two copies of every model, and for every number of copies when $`\nu\le\sqrt3`$. The example in the problem ($`\nu=2`$, $`m=4`$) is outside these two cases. It is settled by public issue #11452. For all other models we prove an explicit gap bound. The full question stays open, and we found no counterexample.

## Claims

Write $`\mathrm{RHS}_m=(m-1)C+F_1(\nu,\sqrt m\,v,H)`$. Let $`h_+,h_-`$ be the eigenvalues of $`H`$ and $`\theta`$ the angle between $`v`$ and an eigenvector of $`H`$.

1. **Two copies.** $`F_2=\mathrm{RHS}_2`$ for every $`\nu\gt 1`$, every $`v`$ and every $`H`$. The proof gives more. Take two modes with the same $`\nu`$, different matrices $`H_1,H_2`$, and the objective $`\mathrm{Tr}(L_1K_{11})+\mathrm{Tr}(L_2K_{22})+\frac12\mathrm{Tr}[(K(H_1\oplus H_2))^2]`$ with arbitrary symmetric $`L_1,L_2`$. Then coupled Gaussian measurements never beat products of one-mode measurements. The linear part must have no cross term between the modes. This holds after concentration, where only one mode carries the mean. Without this condition the statement is false (see the remark below). As a consequence, for the model of the question and every $`m`$, measurements that split into blocks of at most two output modes after a real beam-splitter network never exceed $`\mathrm{RHS}_m`$.
2. **Low noise.** $`F_m=\mathrm{RHS}_m`$ for every $`m\ge2`$, every $`v`$ and every $`H`$ if $`1\lt \nu\le\sqrt3`$.
3. **Gap bound.** For every $`m\ge2`$ and every model, $`0\le F_m-\mathrm{RHS}_m\le\sin^2(2\theta)\,(h_+-h_-)^2/(8\nu^2)`$.
4. **Identity.** An exact formula for the coupling norm of a joint measurement in terms of the one-mode statistics of its output modes (Theorem 4 in `proof.md`). It is the source of the factor $`\sin^2(2\theta)`$.
5. **Numerical evidence, not a proof.** Local searches with $`m=3,4`$ and $`\nu\ge1.74`$ found no value above the formula (tolerance $`10^{-8}`$). A larger run (6000 models, 60000 searches, $`m=3,4,5`$) is in `runs/search_open_range.txt`. Its largest difference to the formula is below $`10^{-14}`$.

**Remark on claim 1.** Claim 1 does not say that joint measurements are useless on unrotated copies. Two modes with mean derivatives $`d_1,d_2`$ have the linear part $`2(d_1,d_2)^TK(d_1,d_2)`$, which contains the cross term $`4d_1^TK_{12}d_2`$. For two identical copies with $`\nu=2`$, $`v=(1/5,1/5)`$, $`H=\mathrm{diag}(1,-1)`$, separate measurements reach $`0.3364`$ and the best joint one reaches about $`0.3532`$, which is $`\mathrm{RHS}_2`$. This is the known superadditivity, and concentration attains it. The common $`\nu`$ also matters. For some pairs of modes of unequal width, arXiv:2610.02625 proves a joint gain even when only the covariance changes. There is no conflict, because claim 1 needs equal $`\nu`$.

## How to reproduce

`python3 -I verify.py` from inside this folder. It needs numpy, scipy and sympy and takes under one minute. The output is stored in `check_output.txt`.

- Claims 1 to 4 rest on the written proofs in `proof.md`. The program tests them.
- For claim 1 the program builds the decoupled measurements of the proof for 1500 rational two-mode measurements. All comparisons are exact, in rational numbers extended by one square root.
- For claim 2 it checks the final inequality of the proof exactly on 700 rational measurements, and the scalar identities symbolically.
- The coupling identity behind claim 4 is checked exactly on rational measurements with $`m=2,3,4`$. Claims 3 and 4 as stated are checked exactly on two-mode measurements in a basis where $`A_w`$ is diagonal. They are also tested in floating point for more modes. For claim 3 the program also maximises the excess of the bound inside the proof over measurements for 24 models, and it stays at zero up to rounding.
- Each of claims 1 to 4 has a control that must fail. For claim 1 one control is the mean part with a cross term, where joint measurements do beat separate ones.

## What stays open

Models with $`m\ge3`$ and $`\nu\gt \sqrt3`$, outside these families known from earlier public work: $`v`$ an eigenvector of $`H`$, $`H`$ of rank one, $`v_\perp^THv_\perp=0`$, $`\mathrm{Tr}H=0`$ with $`\nu\le2`$, and copy numbers above the explicit threshold of #11452. In the open range the gap is at most the bound of claim 3. The proof of claim 1 does not extend directly, because one sign condition can fail for $`m\ge3`$ (example printed by `verify.py`).

## Closest earlier results

- **Public issue #11452** (hmyuuu, 2026-12-28), a partial result on the same problem. It proves the formula for $`2m|v|^2`$ above an explicit threshold, for $`v`$ an eigenvector of $`H`$, for $`v_\perp^THv_\perp=0`$, and for $`\mathrm{Tr}H=0`$ with $`\nu\le2`$. It proves the gap bound $`(h_+-h_-)^2/(8\nu^2)`$. It settles the example in the problem, $`F_4=147/200`$, which has $`\nu=2`$ and is not covered by claims 1 and 2. New here beyond it: every model for $`m=2`$, every $`H`$ and $`v`$ for $`\nu\le\sqrt3`$, and the factor $`\sin^2(2\theta)`$ in the gap. Our inequality (10), when only the diagonal entry $`Z_{11}^2=\bar y^2`$ of the bright output is kept from $`\|Z\|^2`$, is the same as its inequality (3). `proof.md` compares them term by term. Theorem 2 adds a new one-mode comparison on top of this inequality. Theorem 1 does not use it. We found it independently, but #11452 was public first. No proof here depends on #11452.
- **Manuscript "mixed-gaussian-finite-copy"** (EDGE-Public repository, unrefereed). It proves the formula for all $`m`$ when $`H`$ has rank one or $`v`$ is an eigenvector of $`H`$. It states: "The exact-value question for general full-rank, nonaligned tangents at weak and moderate signal remains open." It mentions unpublished predecessors on traceless, balanced and strong-signal regimes, which we could not read.
- **Navarro, Morelli, Sanz, Mehboudi, arXiv:2512.20534.** Source of the concentration construction and of the lower bound. It states: "It is still an open problem to find the optimal global Gaussian strategies in the limit of few copies."
