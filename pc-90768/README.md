# The bulk-edge Task as formalised (gap on $`L\times L`$ tori) is false: an explicit tuned model

**Result.** The Task as formalised is false. Its only bulk hypothesis is a uniform gap on $`L\times L`$ tori, and this hypothesis is too weak. The counterexample is tuned exactly ($`t=\pi|e_A|/4`$) to a point where two phases have equal energy per site. It is not a statement about gapped Chern insulators in general.

An explicit lattice fermion model with 8 components, nearest-neighbour hopping, density-density interaction of range 1 and plain open edges satisfies the bulk-gap hypothesis with gap at least 1 on every $`L\times L`$ torus, $`L\ge3`$. Its bulk Hall conductance is $`+1/(2\pi)`$. Its edge conductance, with $`L\to\infty`$ first and $`\beta\to\infty`$ second as in the problem, is $`0`$. So the displayed inequality fails for every $`\varepsilon\lt 1/(2\pi)`$.

**Idea.** A Chern insulator (phase A) and a stack of critical chains with extra free modes (phase B) have exactly equal energy per site. On every $`L\times L`$ torus the finite-size energy of the chains makes A the unique gapped ground state. At every low temperature, with $`L\to\infty`$ first, the entropy of B wins, and B has no edge current response.

## Claims

1. The model is in the stated class (M = 8, $`\mu=0`$, R = 1, no edge modification). Its labels are conserved and each label sector is a free fermion system.
2. For every $`L\ge3`$ the torus ground state is unique and the gap is at least 1.
3. $`\sigma_{12}(L)\to+1/(2\pi)`$.
4. On the cylinder, for $`\beta\ge5`$ and $`L\ge20\beta`$, each site is in phase A with probability at most $`23e^{-2(J-C)\beta}+7^{-L^2}`$, with $`2(J-C)\gt 5.9`$.
5. $`|G^a_{\beta,L}(\eta,p)|\le10(a_1+1)e^{-\beta/5}/\eta`$ for $`\beta\ge5`$, $`L\ge20\beta`$, all $`p`$, all $`a\gt a_1`$, all $`\eta\gt 0`$.
6. The Task is false for every $`\varepsilon\lt 1/(2\pi)`$, whatever $`a_1,a,p,\eta`$ are chosen.

All six are proved in `proof.md`. `verify.py` checks the constants with outward-rounded integer intervals and tests each step on finite systems, with negative controls.

## Reproduce

`python3 -I verify.py` (needs numpy, about 30 seconds on one core, exit code 0 if all claims pass). The saved output is `check_output.txt`.

- `src/test_enclosures.py`: tests the interval functions against mpmath with 80 digits. Output in `runs/enclosures.log`.
- `src/independent.py`: a second program without shared code (numerical time integration, determinants). Output in `runs/independent.log`.
- `src/cylinder_ground_state.py`: energies of the two phases on the open cylinder at zero temperature, for a remark in Section 7 of the proof. Output in `runs/cylinder_ground_state.log`.
- `src/explore.py`: first test of the constants. Output in `runs/explore.log`.

## What stays open

- The model is tuned to a point of equal energy densities. Nothing is claimed for generic models or for a gap that is stable under small perturbations.
- Milestones 1 to 3 of the problem are not settled. The proof has a remark, marked as not proved, on why Milestone 1 probably fails for the same model.
- The result uses the order of limits of the problem, $`L\to\infty`$ before $`\beta\to\infty`$. Nothing is claimed for the other order, where the conclusion would likely be different.
- The proof was written while the problem was a proposal. The problem was accepted on 24 December 2026 with the same wording. If its hypothesis is strengthened later (stable gap, or convergence of the cylinder bulk to the torus ground state), this result answers the accepted wording only.
- The hypothesis is tested on $`L\times L`$ tori, as the problem states it. Other torus shapes are not claimed.

## Closest earlier result

Bausch, Cubitt, Lucia, Perez-Garcia, Wolf, arXiv:1512.05687: spin models whose finite-size ground state differs from the thermodynamic limit, up to a threshold size. New here: the mismatch holds for all $`L\ge3`$ with a uniform torus gap, inside the fermion class of the problem, and it changes the edge conductance. The general principle that a unique periodic ground state does not fix the low-temperature state goes back to Aizenman and Lieb, J. Stat. Phys. 24, 279 (1981). We found no source that states this exact question as open. Theorems at weak coupling (arXiv:1708.08517, arXiv:2108.13708) are not contradicted.
