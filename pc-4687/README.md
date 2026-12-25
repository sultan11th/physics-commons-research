# PC-4687: the unit bound on pinwheel strip-count differences is false

**Answer: no.** The triangle (0,0),(1,0),(0,1) with the start (5/3,5/3) has the strip counts (0,2,0) in the first round and (2,0,2) in the second.
The full picture is as follows. Let `c_n` be the largest `|N-N'|` over all convex n-gons without parallel sides, all transitions and all starts. Then
`c_3 = 2`, `c_4 = 3`, and `c_n = 4` for every `n >= 5`. Moreover every such polygon violates the bound 1, on a set of starts of positive lower density.

The question compares consecutive rounds, and all claims below use this reading. The printed indices of the source (Section 3.5) can also be read as a comparison two rounds apart. The bound 1 fails for that reading too:
the quadrilateral (4,0),(10,0),(0,10),(0,9) with the start (-799/2,5/2) has the count 20 at the first transition in round 1 and 22 in round 3. So the answer does not depend on the reading (`proof.md`, Section 7).

## Claims

1. **Identity and upper bounds.** The signed difference is an explicit affine function of the relative heights of the orbit points in their strips. With an area bound for the
   difference body this gives `|N-N'| <= 4` for every polygon, `<= 3` for quadrilaterals and `<= 2` for triangles. (Proof: Sections 2 and 3. The program tests the identity and the bounds exactly on random data.)
2. **Triangles.** The value 2 is attained, so `c_3 = 2`.
3. **Quadrilaterals.** The value 3 is attained, by (4,0),(10,0),(0,10),(0,9) with the start (39/2,39/2). So `c_4 = 3`.
4. **All n >= 5.** The value 4 is attained, by (23,0),(24,0),(21,22),(0,24),(0,21) with the start (287/2,95/2), and for every larger n by cutting off a small corner (Lemma 4). So `c_n = 4`. (The program checks explicit examples for n = 5 to 12. Those for n = 6 to 12 are made by cutting corners, and these cuts are not small.)
5. **Every polygon fails.** For every polygon without parallel sides and every first strip, the starts with `|N-N'| >= 2` have positive lower density. (Proof: Section 5. The program finds a violating start for each of 111 test polygons.)
6. **Far starts and outer billiards.** For polygons with rational vertices the maximal differences occur arbitrarily far away. The counts of six far starts agree with the numbers of iterates of the squared outer billiards map.

## Reproduce

`python3 -I verify.py` (standard library only, exact rational arithmetic, a few seconds). It reads `certificates.json`, prints one line per claim and one for the second reading, and runs negative controls (among them five wrong versions of the identity). The output is in `check_output.txt`.

- `proof.md`: full proofs.
- `src/search.py`, `runs/search_best.log`: the floating point search that suggested the examples.
- `src/make_certificates.py`, `runs/certificates.log`: construction of `certificates.json`. Run `python3 -I src/make_certificates.py PATH_OF_THIS_FOLDER`.
- `src/averages.py`, `runs/averages.log`: an illustration of the mean value argument behind claim 5 (floating point, not part of the proof).

- `src/two_rounds.py`, `runs/two_rounds.log`: floating point samples for both readings (numerical evidence only).

## What stays open

The exact maximum for one given polygon. The proof gives an explicit upper bound for it and the lower bound 2. For the comparison two rounds apart, the best constant is only known to lie between 2 and 7.

The source reports that experiments showed only the values -1, 0, 1. Our exact computations disagree. A possible reason is the second reading, since regular polygons gave at most 1 for it in our samples. We could not check this.

## Closest earlier result

R. Schwartz, arXiv 1006.2782, Section 2.3, remark (iii): for each fixed polygon the difference is bounded by a constant that depends on the polygon, with no value given.
New here are a bound independent of the polygon, the exact constants for every n, and the failure of the unit bound for every polygon.
The triangle example is elementary and close to classical facts on triangle orbits. The classical papers on quasi-rational polygons (Vivaldi and Shaidenko, Kolodziej, Gutkin and Simanyi) were not opened, because no accessible full text was found.
