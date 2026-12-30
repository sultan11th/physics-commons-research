# Sharp constant in the prompt deficit of a lossless delay network

**Question.** For symmetric 2x2 rational inner matrices $`S`$ with $`|S_{12}|^2\ge9/10`$, delay in $`[9N/10,11N/10]`$ and winding $`N`$, let $`\Delta_N`$ be the loss in $`\sup|\det S(0)|=1/37`$ caused by the slot condition $`|t_N|^2\le1/2`$. Does $`N^2\Delta_N`$ converge, and to what?

**Answer.** Yes. The limit is

```math
L=\frac{1800}{31487}\cdot\frac{16}{\pi^2}K\,(E-(1-m)K)\in[0.03362104563,\ 0.03362104564],
```

where $`K,E`$ are complete elliptic integrals of parameter $`m=0.263188\ldots`$, the solution of $`\frac{2E}K-1=\mu=\frac{\sqrt5}3\cdot\frac{1369}{1404}`$. Equivalently $`L=\frac{1800}{31487}\min\langle\varphi'^2\rangle`$ over real $`2\pi`$-periodic $`\varphi`$ with $`|\langle e^{i\varphi}\rangle|\le\mu`$. The best phase modulation is one full period of a pendulum oscillation. The same formula is proved for every slot level $`P`$ between 0 and $`0.9466`$, with $`\mu=\sqrt P/0.97293\ldots`$ (exactly $`\mu^2=P/(\frac9{10}(\frac{1404}{1369})^2)`$).

## Claims

1. The limit exists and equals $`L`$ (Theorem 1 of `proof.md`). The program encloses the number $`L`$ in exact rational arithmetic. The limit statement, in particular the lower bound, rests on the written proof. A table at the start of `proof.md` lists each step, what it uses and which parts the program checks.
2. The exact constants of the proof: chain slope 20/361, cell curvature 207/1000, local cost 45/23, product 1800/31487, first transmission coefficient $`|t_1|^2=0.946607\ldots`$ (exact check).
3. Rigidity identity (Lemma 6), valid for every symmetric rational inner 2x2 matrix. It shows that a slope of $`|t|`$ cannot compensate a slope of the delay at the contacts. Proved in `proof.md`, tested to 30 digits on random matrices.
4. The variational problem is solved by one pendulum period (Lemma 12). Proved in `proof.md`. The program compares the other critical points exactly and runs a direct minimisation without elliptic functions.
5. Explicit admissible networks with $`|t_N|^2\le1/2`$ give $`N^2\Delta_N\le0.03464,\ 0.03433,\ 0.03417,\ 0.03401,\ 0.03392`$ for $`N=64,96,128,192,256`$. These are at most 1.0304, 1.0211, 1.0164, 1.0116, 1.0089 times $`L`$. All constraints are certified on the whole circle in integer arithmetic.

## How to reproduce

`python3 -I verify.py` inside this folder (about half a minute, one core, needs numpy, scipy, mpmath). It exits 0 only if all claims pass. Negative controls: no correction or half the correction of the delay floor is rejected, the uniform grid keeps more than 0.9 of the energy in slot $`N`$, a network with $`N=48`$ breaks the upper delay bound, and a spoiled residue breaks the identity. `src/build_certificates.py` made `certificates.json`. The checker does not trust it.

## What is new, and the closest earlier result

The closest earlier result is the analysis of the problem's authors, X. Zhang and Z. Cui, "Prompt scattering and the energy in a delayed pulse" (link in `sources.md`). They proved the sharp value 1/37, $`0\lt \liminf N^2\Delta_N\le\limsup N^2\Delta_N\lt 2.414`$, and the recovery of one transmission coefficient when the scaled deficit tends to zero. They state that convergence and the limit are not known. We use their two variances, their pole expansions, their pairing argument for one grid and the idea of composing a cell with a scalar inner function. New are the existence and value of the limit, the rigidity identity, the drift law, the lower bound at a fixed positive scaled deficit, and the optimal sequence. The limit is about 72 times smaller than their upper bound.

The elastica equation $`2E/K-1=\mu`$ is classical (K. Yoshizawa, arXiv 2103.11607, for pinned curves). The periodic case needed here has a different minimiser (a full period and not half a period).

## Numerical support that is not part of the proof

An optimisation without any ansatz (`src/ansatz_free_search.py`, no upper delay limit imposed, sampled constraints, local search) gave 0.9926, 0.9980, 0.9995 times $`L`$ at $`N=24,40,64`$. Runs at $`N=32`$ and $`48`$ stalled near the start. These are best values found in a search, not certified. As the upper delay limit was not imposed, they are not bounds on $`\Delta_N`$.

## What stays open

The rate of convergence, a certified lower bound at finite $`N`$, and other ripple limits than $`T=a=9/10`$, $`A=11/10`$ are not treated.
