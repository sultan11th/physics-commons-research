# Range-five integrable Hamiltonians on the Rydberg-blockaded chain

**Result.** The question asks for all real solutions of the projected Reshetikhin condition in the 14-parameter range-five ansatz, and for each family whether it has the full commuting hierarchy. Both parts are settled.

* The solutions are the eleven rows of the table in `proof.md` (Theorem A). This list was first published in issue #8786. It is derived again here with independent exact code.
* Rows 1 and 3 to 11 have the full hierarchy for all their parameters: commuting transfer matrices with finite auxiliary space for every length $`N\geq2w-2`$, where $`w`$ is the window width (so $`N\ge4`$, 6 or 8 depending on the row), and local charges of unbounded range (Theorem B). For row 11 the Hamiltonian contains the third charge, and its identification is stated for $`N\ge12`$.
* Row 2 is the chain of uniform flips with couplings $`a,b,c`$. It has the hierarchy exactly on the line $`c=0`$, $`ab+b^2=1`$. For all other real $`a,b,c`$ it has no translation invariant local charge of any range except multiples of $`H`$ and constants, on every ring with $`N\geq2k+6`$ for range $`k`$ (Theorem C).
* So the projected condition $`[Q_2,Q_3]=0`$ is not sufficient for integrability at range five, and row 2 is the only family where it fails. The reason why the test can pass there is known: issue #8786 (section 4) noted that the third charge of row 2 can be made identically zero, so the test is vacuous and cannot certify integrability. New here is the proof that row 2 has no further local charge at all.
* Theorem C also covers the larger spaces of solutions that appear if the correction term may violate the blockade before projection.

## Claims

1. The eleven rows are exactly the real solutions of the condition. Checked exactly: 442 polynomial equations of weight three, symbolic sufficiency for each row, recorded rational certificates for the branch $`z\neq0`$, Groebner bases for $`z=0`$.
2. Rows 4, 5, 8, 9 and 10 have closed window operators with exact local intertwiners. Checked over fields of rational functions, for all parameters.
3. Row 7 has a window operator that is quadratic in the spectral parameter, inside a Temperley-Lieb algebra with loop value $`\varphi=(1+\sqrt5)/2`$. The certificate `cert/R7.json` is checked exactly in $`\mathbb Z[\sqrt\varphi]`$.
4. The golden line has an exact intertwiner for all $`b`$. Row 3 is conjugate to it. Row 11 equals an explicit combination of its first three charges for all $`v\ne0`$ and all $`x`$. Row 6 is the double golden chain of issue #7878.
5. Row 2 off the golden line has no further local charge. The proof for all ranges is section 6 of `proof.md`. The program solves the full linear systems for every range up to 9. It also inserts the values of the written proof into the exact equations at sample ranges up to 17. Row 2 needs only Case I and Case II with $`r=3`$ of that section. Case II with $`r=4`$ and Cases III, IV and V are needed only for the larger solution spaces.
6. The local charges of the hierarchies have unbounded range. The proof is Lemmas 4 to 6 of `proof.md`. The program tests the longest-word coefficients for small order, and tests $`[t(u),H]=0`$ on rings of 8 and 9 sites.

The passage from an intertwiner to all lengths (section 2), the general range in claim 5 and the general order in claim 6 rest on the written proof. The all-length commutation of row 6 is the theorem of issue #7878. The program matches the density of row 6 exactly and tests the intertwiner at three random points modulo a prime. It does not reprove the theorem. No other row depends on #7878.

## Reproduce

`python3 -I verify.py` inside this folder. It needs numpy and sympy, takes about three minutes on one core and prints one line per claim. The output is in `check_output.txt`. The files in `cert/` are read by the program. They were found by a search, and the check does not repeat that search. `src/ring_count.py` counts the local charges on rings of 14, 16 and 18 sites without the word algebra. Its output is in `runs/` and agrees with Theorem C.

## Earlier results and what is new

* The closest earlier result is issue #8786. It has the list, the hierarchy of row 3 and the golden line, and it says that the integrability of the list remains open in general.
* arXiv:2405.15848 posed the question. Its Appendix A has rows 3, 4, 8, 9 and 10 as solutions of the condition. Row 5 is the constrained XXZ chain (also arXiv:0706.2178). Row 11 for the third golden charge is its Eq. (191).
* arXiv:2403.02335 proves absence of local charges at the PXP point $`a=b=c=0`$. Issue #7378 excludes short charges in a deformation plane of PXP.
* New here: the hierarchies of rows 4, 7, 8, 9 and 10, the exact match of row 11 including the free $`x`$, and the absence theorem for row 2 and its extensions for all ranges.

## Relation to known models

* Row 7: the window operator is built from the known Temperley-Lieb generators of the golden chain. We do not know whether it is a gauge transform of a product of face operators, as row 6 is. A numerical search over products of four or five faces with real coefficients found only two isolated operators that commute with $`H`$, and no one-parameter family. The same search does find the family of row 6 at $`z^2=1/\varphi`$. This is evidence, not a proof (`src/row7_composite_search.py`, output in `runs/`).
* Rows 4, 8 and 10 may be the XXZ or folded XXZ chain in other variables. In row 8 particles hop by two sites, so the parity of each gap is conserved. In row 10 the hop amplitude is $`n_{i-2}+n_{i+3}-1`$, which vanishes if exactly one of the two outer neighbours is occupied, as in folded XXZ up to signs. Related models are in arXiv:2108.13724. We did not construct or exclude such maps. We claim commuting transfer matrices for these Hamiltonians, not a new universality class.

## What stays open

Nothing of the stated question. We do not claim that the auxiliary spaces are minimal or that different rows are inequivalent, or that a row is inequivalent to a known chain. Quasi-local charges and charges without translation invariance are not discussed.
