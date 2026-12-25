# The coupled cluster degree of the spinor variety S_+(2n), for all n (PC-90886)

This answers the question posed in issue 7725, accepted as PC-90886 on 2026-12-25. It is a full solution.

**Result.** Let r = floor(n/2), e = n - 2r, m = n(n-1)/2 and E_N(a) = sum_{i=0}^N a^i/i!. For all n >= 2

    sum_k c_{n,k} a^(m-k)/(m-k)!  =  F_n(a)  =  (1 / prod_{k=1}^{n-1} k!) * Pf[ (k-j) (j+k-1+2e)! E_{j+k+2e}(a) ]_{0<=j,k<=2r-1}

    CCdeg(S_+(2n)) = sum_k c_{n,k} = integral_0^infinity e^(-a) F_n(a) da

Here c_{n,k} are the bidegrees of the graph of the map from a skew matrix to all its sub-Pfaffians. The closed form is a single Pfaffian of
size 2 floor(n/2) whose entries are explicit polynomials in a. It is computable in time polynomial in n. Expanding the Pfaffian gives an explicit
finite sum over the (2r-1)!! perfect matchings with multinomial coefficients (Corollary 3 in `proof.md`). This sum is explicit but it is not the
polynomial-time route. No product formula is claimed.

The source of the map is P^m with points [1:T], as in the problem statement. arXiv:2505.17276 writes the source as P^{C(n,2)-1}. Theorem 4 is
proved directly in the setting of the problem.

| n | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|
| CCdeg | 13 | 98 | 2572 | 318118 | 226743809 | 1089767949616 | 40339700037836482 |

The values for n = 4 to 7 were known numerically. The others are new. `bidegrees.json` lists all c_{n,k} for n = 2 to 12.

## Claims

Claims 1 to 5 are proved in `proof.md`. The program checks them in finitely many cases. What each line of the check tests:
- CLAIM 1 computes ranks of the graph ring at random points modulo a prime, independently of the proof.
- The first line of CLAIM 2 only evaluates the formula (integrality, log-concavity, end values). The next line compares the Pfaffian with a
  term-by-term expansion of the integral (1) for n = 2 to 8. The `bidegrees.json` line is a consistency test of the stored table. The last line
  counts points of random linear sections of the graph modulo a prime. This independent count gives all c_{n,k} for n = 3, 4, 5 and
  c_{6,k} for k = 8 to 15 (including c_{6,8} = 164).
- CLAIM 3 compares the matching sum with the Pfaffian.
- CLAIM 4 compares with the published values and solves the CC equations for n = 4 by elimination (13 distinct solutions).
- CLAIM 5 only evaluates the formula for n = 4 to 12. Theorem 5 itself rests on the proof.

1. The part of bidegree (a,b) of the coordinate ring of the graph is the direct sum of the GL_n-modules S_(l1,l1,l2,l2,...) over partitions l
   with at most r parts and sum_i max(l_i - a, 0) <= b (Theorem 1).
2. The Pfaffian formula above gives every bidegree c_{n,k} (Theorem 2).
3. The explicit sum over perfect matchings gives the same numbers (Corollary 3).
4. For a generic complex matrix H all solutions of the CC equations are simple, and their number is the sum of the c_{n,k} (Theorem 4).
5. For n >= 4 the first six bidegrees c_{n,0}, ..., c_{n,5} all equal deg S_+(2n) (Theorem 5).

## Reproduce

`python3 -I verify.py` (Python 3 and numpy, about 4 minutes on one core). It exits 0 only if every claim passes. The output is in
`check_output.txt`. `python3 -I verify.py --claim N` runs one part. `src/ccdeg_spinor.py N` prints all c_{n,k} and CCdeg for n = 2 to N, using only the standard library. The program also contains negative controls that must fail.

## Relation to earlier work

- The question is left open in arXiv:2505.17276, end of Section 6. That paper has the four numerical values and the theorem that CCdeg is the
  total degree of the graph.
- Closest earlier result: the repository github.com/CXY-one/cc-truncation-geometry (public by 15 December 2026, the GitHub API gives created_at 2026-12-15T05:07:20Z) gives the analogous determinant for
  all minors of a general matrix, by the same route (Hilbert function, volume, Laplace transform). It does not treat Pfaffians or spinor varieties.
- The graph ring decomposition for ordinary Grassmannians is in arXiv:2610.40891. The integrand for Pfaffians of one fixed size is in arXiv:1308.0582.
- New here: the decomposition for all sub-Pfaffians, the formula for all c_{n,k} and for CCdeg(S_+(2n)), and the plateau. The method is not new.

## What stays open

- The flag variety, the other half of the open question in arXiv:2505.17276.
- Whether CCdeg(S_+(2n)) has a product formula without a sum or a Pfaffian.

The problem writes the c_{n,k} as coefficients of the class of the graph. That class has a different degree. We use c_{n,k} = integral of h1^k h2^(m-k)
over the graph, which matches all the values stated in the problem.
