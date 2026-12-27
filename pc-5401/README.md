# The iterated Copy Lemma is not contained in a single GMAXE instance

**Answer to the question: no.** There is an explicit homogeneous linear inequality (S) on 13 variables that is certified by a chain of two Copy Lemma steps. No single Generalized Maximum Entropy (GMAXE) instance certifies it, whatever the map, the number of transversals and the size of the ground set.

**Mechanism.** Let $`f`$ be a rank 3 matroid on 13 points that violates Desargues.
- Theorem 2: every simple rank 3 matroid has a polymatroid (even a matroid) extension for every GMAXE instance. So it satisfies every inequality that a single instance certifies.
- Theorem 1: two copy steps certify (S), and $`f`$ violates (S) by 1 (34 against 33).

**The inequality (S)**, with points $`A,B,C,a,b,c,o,p,q,r,s,t,u`$ and $`L=ABpstu`$, in the form "sum is at least 0":

```
 11h(L) -7h(cL) -2h(CL) -h(aL) -h(qL)
 +3h(cCs)+3h(ocs)+3h(cqt)+3h(act)+3h(CqA)+3h(oaA)+h(cru)+h(bcu)+h(CrB)+h(obB)
 -4h(cCq) -h(cCr) -h(pqr) +h(abp) -h(ab)
 -2h(c) -2h(o) -h(a) -3h(s) -3h(t) -3h(A) -h(u) -h(B)  >= 0
```

## Claims

1. $`f`$ is a simple rank 3 matroid on 13 points and violates (S). The value is exactly -1. (Checked exactly.)
2. (S) follows from the Shannon inequalities and the equalities of two copy steps: copy $`o,a,b,c`$ over $`L`$, then copy $`a',q`$ over $`c,c',o',C`$. (Proof in section 1 of `proof.md`. The integer identity in `certificate.json` is checked exactly.)
3. Sanity check: (S) holds on random linear polymatroids and is an equality on true Desargues configurations. (Tested on samples.)
4. Theorem 2: every simple rank 3 matroid on a finite set has an extension for every GMAXE instance. (Proved in sections 2 to 6 of `proof.md`. The construction of the proof is also run on random instances. Each test uses exact integers. For small instances all separations are tested, for larger ones a random sample, for example 223 separations of the instance with 36 elements. All Shannon inequalities are tested on the instances with at most 10 elements. These tests support the proof and do not replace it.)
5. Hence no single GMAXE instance certifies (S), and all of them together do not imply it. One copy step does not certify it either, so two steps are the least number. (Follows from claims 1, 2 and 4. For each of the 54 flats of $`f`$ the program also builds the full copy and tests its total rank exactly, and tests restrictions, Shannon inequalities and separations on random samples. This is a sanity check. The proof is Theorem 2.)

## Reproduce

`python3 -I verify.py` (standard library only, about 85 seconds, exit code 0 if all claims pass). The output is in `check_output.txt`. It is the same in every run. Times go to the error stream. Runs with other seeds and more instances are in `runs/seed11.log` to `runs/seed18.log`. The environment variables `SEED`, `NINST`, `NGRAPH` change the random tests. The certificate was made by `src/make_certificate.py` and `src/assemble_certificate.py`. The checker does not use them.

## Closest earlier results

- L. Csirmaz, Exploring the entropic region, arXiv:2509.12439, section 7.2. It asks the question. Claim 46 there shows that one natural simulation of the iterated copy by one GMAXE instance gives nothing new on four variables. It proves no separation.
- arXiv:2509.06302, Theorem 18 and Remark 19. Desargues for almost entropic polymatroids, with a lift by the copy lemma in rank 3. So the obstruction to $`f`$ being almost entropic was known. New here: the count of copy steps, the explicit inequality, Theorem 2 and the separation.
- arXiv:2002.08108, Proposition 3.17, and arXiv:2306.15085. Rank 3 matroids have the common information and Ahlswede-Körner extension properties. These statements do not concern copies or GMAXE.
- Tools that are classical and not claimed as new: the free extension of a partial plane (M. Hall 1943, see Definition 2.6 of arXiv:1811.03351) and the generalized parallel connection along a modular flat (Brylawski 1975, see 3.1 of arXiv:1304.6448).
- Physics Commons issue 10012 on the sister problem PC-5400. It concerns the converse direction, see below. It is not used here.

## What stays open

In the converse direction there is a partial result on the sister problem PC-5400 (Physics Commons issue 10012, accepted as a partial result): a finite copy tree of depth $`t`$ proves each fixed MAXE or GMAXE conclusion up to an additive slack of order $`1/t`$. The exact form with zero slack is open. Also open: whether a separation exists on four variables, and the smallest possible base set.
