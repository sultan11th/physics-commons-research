# Four qubit isotropic copies: the Bell-fidelity endpoint does not have Schmidt number three

**Answer.** No. With $`\rho(F)=F\Phi+(1-F)(I-\Phi)/3`$ and $`F_B=3^{1/4}/2`$, the Schmidt number of $`\rho(F_B)^{\otimes4}`$ is 4, not 3. The largest fidelity $`F^*`$ with Schmidt number at most three on four copies obeys

```math
0.658036656\le F^*\lt 0.6580366801\lt F_B-3.263\cdot10^{-7}.
```

The reason is a separating linear inequality for all rank-three orthogonal projectors $`P`$ on four qubits. With $`A_j(P)=\sum_{wt(W)=j}|{\rm Tr}PW|^2`$,

    0.4016 A_1 + 0.3778 A_2 + 0.0556 A_3 - 0.8338 A_4  <=  12.7508678341,

but the profile needed at $`F_B`$ gives more than 12.7562.

The question is the one of proposal #11530.

## Claims

1. The space of functions on the rank-three projectors of $`\mathbb C^{16}`$ that have degree at most five and are invariant under local $`SU(2)`$ and qubit permutations has dimension 884. Its part that is even under the spin flip has dimension 541, and 541 stored rational projectors determine every even function.
2. $`h(P)\le12.7508678341`$ for every rank-three projector, where $`h`$ is the linear functional above plus the nonnegative term $`16\cdot0.0175\,({\rm Tr}PC^2-({\rm Tr}PC)^2/3)`$ defined in `proof.md`. This is a sum-of-squares certificate of degree five.
3. At $`F_B`$ the required profile violates the inequality by more than 0.0054. So the Schmidt number of $`\rho(F_B)^{\otimes4}`$ is at least 4. It is exactly 4, because two copies have Schmidt number at most 2 at this fidelity.
4. $`F^*\lt 0.6580366801`$, that is more than $`3.263\cdot10^{-7}`$ below the Bell value.
5. $`F^*\ge0.658036656`$, by an exact rational rank-three decomposition with five seeds.

Claims 2 to 5 use the lemmas proved in `proof.md`. The program checks the finite part with integers and fractions. The only rounded step is a lower bound of two smallest singular values in claim 1, with proved error bounds. The proof is computer assisted, and no step rests on a numerical optimisation.

## How to check

    python3 -I verify.py

This needs Python 3 and numpy and takes about 4 minutes on one core. `python3 -I verify.py --jobs 8` does the same test with 8 processes. The output of a run is in `check_output.txt`. Five controls are included, for example a changed certificate entry that must be rejected. One more line checks a remark of `proof.md` that no claim uses.

## Files

`proof.md` (full argument), `verify.py`, `cert.npz` (certificate), `lower_bound.json` (seeds), `src/` (search code, not needed for the check), `log.md`, `sources.md`.

## Closest earlier results and what is new

* Terhal and Horodecki (arXiv quant-ph/9911117): the Bell-overlap bound, here $`F^*\le F_B`$.
* Wang, main manuscript on isotropic states (Zenodo 25126037 and its repository): for **three** copies the Bell bound at rank three is not attained, by the inequality $`A_1-2A_3\le9`$. For five or more copies it is attained. This is the closest earlier result. The reduction to projectors and the scheme of the stability step are the same there, and they are not claimed as new.
* Wang, four-copy supplement of 28 December 2026: $`F^*\ge0.65803603703`$. It states "The exact unrestricted four-copy cutoff remains undetermined."

The three-copy theorem does not settle four copies. Tracing out one copy only gives $`F^*\le0.721118`$, which is weaker than the Bell bound. New here are the four-copy inequality with its certificate, the answer at the endpoint, an upper bound below the Bell value with a quadratic term built into the certificate, and a better lower bound. The gap between the bounds goes from $`9.7\cdot10^{-7}`$ to less than $`2.5\cdot10^{-8}`$.

## What stays open

The exact value of $`F^*`$ inside the interval above. A numerical search suggests 0.6580366562, which is not proved.
