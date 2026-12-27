# A cubic tip patch above the threshold is stable at every drag strength

Problem PC-91028 (accepted from proposal issue 9174 of the Physics Commons).

**Result (positive answer to the whole question).** Let $`\lambda\gt \lambda_*=0.317784377\ldots`$. There is $`\varepsilon_0(\lambda)\gt 0`$ such that the
patched Beck column with $`h=\lambda\varepsilon^3`$ is stable for every $`0\lt \varepsilon\lt \varepsilon_0`$, every $`s\in[\varepsilon/2,\varepsilon]`$ and every
$`\gamma\gt 0`$. There is no upper bound on $`\gamma`$, and the full spectrum is covered. The full proof is in `proof.md`.

## Claims

1. **Stability at every strength.** The statement above, for the follower load 1 of the problem. (Theorem 1. Finite tests in the checker.)
2. **No crossing, uniformly in the load.** For the same geometries no mode lies on the imaginary axis for any $`\gamma\gt 0`$ and any follower load
   in $`[0,1]`$. Stability then follows by deforming the load from 0 (energy argument) to 1 at fixed $`\gamma`$. (Theorem 2, Section 7.)
3. **Strength only helps.** For any fixed $`\lambda\gt 0`$, crossings at frequencies $`k^2`$ with $`k\to\infty`$, $`\varepsilon\to0`$ have $`\gamma/k`$ bounded, $`ks\to L_0`$ with
   $`\cos L_0-\sin L_0+e^{-L_0}=0`$, and $`\lambda\sqrt{1+g^2G^2}\le\Phi(L_0)\le\lambda_*`$, where $`G=\lim\gamma/k`$,
   $`g=\frac12e^{-L_0}(\sinh L_0+\sin L_0)`$ and $`\Phi(t)=\sqrt3e^{-t}/(2|\sin t|t^3)`$. (Theorem 3.)
4. **Low frequencies.** For loads in $`[0,1]`$ a clamped beam with $`u=u''=0`$ at the loaded end has $`|u'''|\gt 7|u'|`$ there, and direct and adjoint
   modes do not vanish at the tip. (Lemmas 1 to 4.)
5. **Exact identities.** The flux identity, the pairing identity and the tip determinants used in the proof, checked symbolically and on a true
   crossing below the threshold.

## Reproduce

`python3 -I verify.py` from this folder (numpy, scipy, mpmath, sympy, one core, about one minute). It prints one line per claim and exits 0
only if all pass. Negative controls: two known unstable examples below the threshold, a load beyond the flutter load, and a flux identity with
1 percent too much drag. The saved output is `check_output.txt`.

What the checker does and does not do. **Claims 1 and 2 cannot be confirmed by the program alone.** They and claim 3 are limit statements and
rest on the written proof, which a reader has to check. The checker tests them on 400 random
finite geometries (400 root counts with $`\gamma`$ from $`10^{-3}`$ to $`10^{12}`$, double precision, not interval arithmetic) and on crossings
of the full equation. The threshold constant and the bound for later nodes are checked in exact rational arithmetic.
`src/campaign.py` and `runs/campaign.txt` hold 3579 further random counts, all zero.

## Closest earlier result

The proposers' note (Zhang and Cui, 26 December 2026, github.com/DelicateNorman/beck-patch-flutter) argues stability for
$`0\lt \gamma h\log(2/h)\le c(\lambda)`$ and instability at weak drag for $`\lambda\lt \lambda_*`$. It says "The high-gain regime above the threshold remains
open in this work." New here: all strengths, by a different argument that does not use the note's bounded range, uniformity in the load on $`[0,1]`$, and the
strength-dependent bound of claim 3.

## What stays open

Nothing of the stated question. The proof is by compactness and gives no explicit $`\varepsilon_0(\lambda)`$ and no decay rate. The instability below
$`\lambda_*`$ is claimed in the note, which is not peer reviewed, and it is not reproved here. The answer to the question does not depend on it.
