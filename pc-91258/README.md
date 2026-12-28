# Centrally symmetric magnetic billiards: circles of rotation number 1/4 and 3/4 coexist only in a disk

**Result.** Let the wall be a $`C^\infty`$ closed curve of positive curvature, centrally symmetric about the origin, and let the Larmor radius satisfy $`R\gt \max\rho`$. If the magnetic billiard map has, at this one value of $`R`$, an invariant essential circle of four-periodic states with rotation number 1/4 and another one with rotation number 3/4, then the wall is a circle. So the answer to the question is no: a noncircular wall of this class cannot carry both families. There is no closeness assumption and no extra condition on the field.

The question is item 1 of Section 14 of M. Bialy, *Magnetic billiards: duality and magnetic Radon property*, arXiv:2610.33782: "Can one find a construction producing billiard tables with coexisting invariant curves of rotation numbers 1/4 and 3/4?" It is answered here for centrally symmetric walls, which is the setting of the problem and of the magnetic Radon property.

The proof is computer assisted. `proof.md` reduces the theorem to explicit inequalities in at most four variables. `verify.py` proves these inequalities by interval arithmetic with outward rounding on the whole parameter range. It checks a stored certificate (`certificate.npz`) and does not search.

## Idea

Let $`b\lt a`$ be the extreme polar radii. Both circles together give two bounds $`F_+\le C_+`$ and $`F_-\le C_-`$ for all pairs of boundary points, and each point has a partner with $`F_+=C_+`$ (a plus contact).

- **Curvature.** At a minimum $`r''`$ is $`0`$ or exactly $`bd`$, $`d=(a^2-b^2)/(a^2+b^2)`$. This is less than for the ellipse with semi-axes $`a,b`$. So the wall starts slower than the ellipse, but it must reach the radius $`a`$ within a quarter turn. At the radius where it is most behind the ellipse, one keeps the partner of the plus contact and moves the point forward. This breaks $`F_-\le C_-`$ (region F).
- **Two steps.** For strongly noncircular parameters a comparison with the maximum and one intermediate point already breaks $`F_-\le C_-`$ (regions K and C). After rescaling this works uniformly down to zero field.

## Claims

1. At a minimum $`r''\in\{0,bd\}`$, and $`bd\lt b(a^2-b^2)/a^2`$, the value for the ellipse. Proved in `proof.md` (Lemma 4). The program confirms the identities in exact rational arithmetic at 66 parameter pairs.
2. All plus contacts lie in the range $`w\lt 0.54`$ of the contact variable. Lemma 7 reduces this to one sign on a face, which the program proves.
3. Region F: the hypotheses of the ellipse comparison (Lemma 10) hold. Interval proof.
4. Region K: the hypotheses of the two step comparison (Lemma 9) hold. Interval proof. The program also checks exactly that the regions F, K and C cover all parameters.
5. Region C (the weak field corner $`\sin^2m_0+2(1-\kappa)\le1/16`$, the limit of zero field included): the rescaled hypotheses of Lemma 9 hold. Interval proof.
6. Audit: the formulas and the interval code agree with the definition of the action at random parameters with 50 digits. This is a test and not a part of the proof.

The theorem follows from Claims 1 to 5 and the written lemmas. The PASS lines of the program cover only the inequalities, not the written lemmas.

## Reproduce

    cd out
    python3 -I verify.py            # checks certificate.npz, one core, about 80 seconds
    python3 -I verify.py --jobs 8   # the same check on 8 processes
    python3 -I verify.py --search   # finds the certificate again (overwrites the file), then checks it
    python3 -I src/identities.py    # exact test of the algebra, one second

Needs Python 3 with numpy and mpmath. The program prints one line per claim, runs six negative controls that must be rejected (two of them are damaged certificates), and exits with 0 only if everything is as expected. `check_output.txt` is the saved output. The certificate holds the bisection trees and the auxiliary choices, 359524 accepted boxes in total. The program rebuilds each box from its own list of cells and tests the inequalities on it. The choices are not trusted, and a wrong certificate can only make the check fail. The inequality functions are the same in the search and in the check.

Decimal parameters such as 0.54 mean the nearest binary double, the same one on both sides of each border. The theorem does not depend on them.

`src/identities.py` runs the formula functions of `verify.py` in exact arithmetic of a prime field and compares them with the formulas of `proof.md`. All 114 identities hold and six wrong variants are rejected (`runs/identities.txt`).

`src/independent_test.py` is a separate floating point test. It uses only the definition of the action and shares no formula with the proof. Its output for 2600 random parameters (no failure) is in `runs/independent_test.txt`.

## What was known, and what is new

- Bialy (arXiv:2610.33782) constructs noncircular centrally symmetric walls near circles with one of the two circles (Theorem 1.1). His Theorem 1.2 gives rigidity from one invariant circle of $`k`$-periodic orbits if the wall has the matching $`k`$-fold symmetry. For four-periodic orbits this is a quarter turn symmetry, which is not assumed here.
- The closest earlier result is by X. Zhang and Z. Cui (repository DelicateNorman/opposite-magnetic-fours, commit 62808fe, attached to the proposal of this problem). They derive the two bounds $`F_\pm\le C_\pm`$ and the perpendicular partners at extreme radii. They prove rigidity for $`a/b`$ close to 1 (not effective, $`a\le a_0\lt 1`$) and exclude the box $`a\in[0.58,0.62]`$, $`b\in[0.38,0.42]`$. They state that the general question remains open. The reduction is theirs and is repeated in `proof.md` with full proofs.
- New here: the exact curvature at the extrema, the ellipse comparison, the two step comparison with the rescaled corner, and with them the theorem for all $`(a,b)`$.

## What stays open

Walls without central symmetry. Bialy's item 1 does not mention central symmetry, and the argument here uses it from Lemma 2(c) on.
