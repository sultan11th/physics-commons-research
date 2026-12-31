# Locality on the arcs min(|c|,|s|) >= 0.173 max(|c|,|s|) of the CHSH circle, for all finite angle lists

**Result (partial).** Let E_ij = c cos(alpha_i) cos(beta_j) + s sin(alpha_i) sin(beta_j) with c^2 + s^2 <= 1. If min(|c|,|s|) >= 0.173 max(|c|,|s|), then E is a convex combination of sign matrices u v^T for every pair of finite angle lists, of any length. By convexity the same holds on the convex hull of these arcs with (+-1,0) and (0,+-1). On the circle c^2 + s^2 = 1 this settles more than 78 percent of the points. It includes (4/5,3/5), the example named in the problem statement as outside the known octagon.

**Open.** The points with 0 < min(|c|,|s|) < 0.173 max(|c|,|s|) near the unit circle. No violation is known there. The whole question is therefore not settled here.

## Claims

1. (Combinatorial basis, checked.) The four types of walks used as strategies satisfy CHSH with equality at every angle, and the table of their signed jump pairs is correct.
2. (Numerical basis, checked.) The interval enclosures of the kernel coefficients, of the triangle masses, of their first two derivatives and of the end ratios contain the values computed with 50 digits at random arguments.
3. (Main claim, proof plus interval check.) The certificate conditions (C1) to (C5) of `proof.md` hold for every s/c in [0.173,1]. By the written proof this gives the theorem.
4. (Independent rebuild, floating point.) For 9 values of s/c the weights are turned into explicit sign vectors at the grid angles, and the weighted sum reproduces c cos cos + s sin sin there. This is a consistency test and not part of the proof.
5. (Negative controls.) Three damaged certificates are rejected.

Written proof only: Lemmas 1 to 5 in `proof.md`, and the step from the certificate conditions to all finite lists. The program does not test that step in general. Claim 4 tests it on examples.

## Idea

For c^2 + s^2 = 1 both parties can be described by one angle theta such that CHSH is saturated at every theta. The strategies are then walks on a cycle of length 8. A mixture of walks gives E as soon as its signed jump-pair measure has the right density K on a strip B' and at most K on a second strip B. This problem is linear. With a grid of 9 to 14 cells per quarter turn it becomes a finite list of equations and inequalities that hold exactly for continuous angles, so all lists are covered at once. The weights were found by linear programming with column generation. The checker verifies them for whole intervals of s/c.

## Reproduce

`python3 -I verify.py` inside this folder. It needs numpy and mpmath, takes about 6 minutes on one core and prints one line per claim. The saved output is `check_output.txt`. The data are in `certificates.npz` (47 windows in s/c). The search programs are in `src/`. The check does not rerun the search.

## Relation to earlier work

- S. Wu, arXiv:2611.24604, Proposition 2: locality when one list has at most three entries. The paper says that for n,m >= 4 the correlation polytope has other facets and that its Eq. (21) is open.
- A. Acin, N. Gisin, B. Toner, quant-ph/0606138, Theorem 2: the case |c| = |s|.
- Public issue #14638: all lists on the short arc 10000 (C - S) <= C + S, where C and S are the larger and the smaller of |c|, |s|. The present arcs contain it. In terms of S/C the arc grows from [0.9998,1] to [0.173,1].
- Public issue #14888: all lists for c^2 + s^2 <= 0.99931^2, and a closed-form region. That disc is not contained in the present region and does not contain it. The disc misses all points of the unit circle. The present region contains the disc of radius 0.9963. By convexity the hull of both regions is local too.
- Public issue #14906 and S. Putumbaka, Zenodo 25638210: one list with at most four entries.

New here: points on the unit circle itself away from |c| = |s|, for all finite lists. No earlier result is used in the proof.

Overlap of method with issue #14638: that proof also uses coordinates adapted to the CHSH extrema, matches a derivative of the correlation, and uses sign patterns with one, three or nine jumps per half turn, with a coupling of six spacings. The strategies used here (one or three jumps of each party per half turn) are of the same kind. The difference is the way the measure is found and checked. Here it is a mixture on a finite grid, with pair elements that carry the exact kernel near the diagonal and with stored certificates for intervals of s/c. This works far from |c| = |s|, where the explicit laws of #14638 are not claimed to work.
