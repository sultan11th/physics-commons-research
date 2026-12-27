# PC-91141: the bound d^8 <= C E holds at n=4, so among n>=4 the power 2n is right only for n=4

For images with identical two-photon signals the question asks, for each integer n>=4, whether d^(2n) <= C_n E with a finite constant.

- n=4: **yes** (new here). The power 8 is best possible.
- every n>=5: no. This is known from issue #10640 (n=5 and n=6) and issue #10666 (all n>=5).

Together this answers the question for every n. The text here contains a complete proof for every n.

## Claims

1. All pairs of images on a line with at most 4 sources and equal pair signals are classified: identical or mirror images, 2x2 products, four-site grids, and three explicit families F1, F2, F3. (New: the proof that the list is complete, also for arbitrary positions and equal supports, and the weights. The two pairs of distinct four-point supports {0,1,2,4}, {0,1,3,4} and {0,1,2,5}, {0,1,3,5} were already named in #10640, without proof.)
2. For n=4 there is a finite C_4 with d^8 <= C_4 E for all images in the disk with identical pair signals. The constant comes from compactness and is not computed. (New.)
3. The power 8 at n=4 cannot be lowered. (Known from the proposers' note, checked here on a rational pair.)
4. For every n>=5 there are two centered line images with exactly n sources, equal pair signals, and first moment discrepancy orders p, q in the two orientations with p+q=2n+2. So E(h) <= K h^(2n+2) and d(h) = h d(1) under contraction by h, and no finite C_n exists. (Same result and same factor degrees as #10666, found independently. The sign certificates hold for all m>=2, where n=2m+1 or n=2m+2.)
5. Numerical confirmation of claim 4 without the certificates. For n=5 to 24 the root is approximated by a 330-bit rational number. There U_2 vanishes to 85 digits, V_1 is exactly 0, and the other n weights of each image are positive. That each image has exactly n sources is the exact statement of claim 4. For n=5 to 8 a direct evaluation of the signals shows that d^(2n)/E grows by a factor close to 4 at each halving of the size.

## Comparison with earlier work

- The proposers' note (Zhang and Cui) gives the reduction to a line, the lemma on exponential sums, the tuned factors, the test p+q>2n, the case n=3, the case of factors with at most n+1 sites in total, and the general bound with the power 4n-4.
- Issue #10640 (Qian) refuted the bound at n=5 and n=6 by cancelling one site in each image of a product with a signed tuned factor. It leaves n=4 open. Section 5.2 of its proof names the two pairs of distinct four-point supports from an "exploratory classification", reports that neither gave p+q>8, and remarks that n=5 appears to be the threshold. It gives no proof, weights or estimate for n=4.
- Issue #10666 (Soga) was posted while this work was being written up. It proves the failure for every n>=5 and says that n=4 remains open.
- New beyond all of these: the bound is true at n=4. New parts are the proof that the classification of four-source pairs is complete, the weights F1, F2, F3, and an estimate that is uniform when sources collide or fluxes vanish.
- The example (1,4,3,0,4)/12, (2,5,0,3,2)/12 in section 13 of the proposers' note is the member t=beta=1/2 of F1, after a reflection.

## Reproduce

`python3 -I verify.py` (standard library only, about 20 seconds, exit code 0 if all claims pass). `python3 -I verify.py 1` runs claim 1 alone.
The output is in `check_output.txt`. The proofs are in `proof.md`. Claims 1 and 2 are proved there. The program checks their algebra exactly and runs independent finite tests. A PASS line for claims 1 and 2 is not a machine proof of these claims.
`src/stress4.py` is an adversarial search for small E/d^8 at n=4, with its result in `runs/stress4.txt`. The smallest value found in that search is 3.7668e-04. This is a test, not a bound.
`src/families4.py` tests the main estimate of section A5 of the proof at extreme parameters, with its result in `runs/families4.txt`.

## Open

The best power for n>=5. It lies between 2n+2 and 4n-4. An explicit C_4 is not given.
