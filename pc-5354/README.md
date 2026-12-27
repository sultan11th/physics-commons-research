# PC-5354: the beta-function mismatch at the two-flavor O(4) fixed point is exact decoupling at every derivative order

**Question** (arXiv:2404.00554, Sec. IV.2). With an infinitely heavy (eta, a) multiplet the local potential approximation gives beta_g1 = beta_a2 != beta_b1 and beta_l1 = beta_a3 != beta_b2 = beta_b3, while all were
"naively expected" to be equal. "It is not clear whether such a discrepancy is due to the LPA approximation."

**Answer.** It is not due to LPA. The mismatches persist with field renormalization and at every order of the derivative expansion, with the exact ratios

  g1 : g2 : a2 : b1 = 1 : 0 : 1 : 2 and l1 : l2 : a3 : b2 : b3 : b4 = 1 : 0 : 1 : 3 : 3 : 0.

With L = (sigma, pi) one has L^2/2 = (I1+D)/2. A decoupled potential depends on L^2 only, and the ratios are the coefficients of (I1+D)^2 and (I1+D)^3. The sums g1+a2+b1 and l1+a3+b2+b3 flow exactly as the couplings of the
separate O(4) model in the same field normalization. Equal sextic couplings would contain a light-heavy interaction, so the naive expectation is what contradicts decoupling.

## Claims (proof.md proves them, verify.py checks them)

1. Dictionary between (I1, I2, D) and (L^2, H^2, L.H). The reported equalities g1=a2 and (l1=a3, b2=b3) say that light-heavy terms are absent. Exact.
2. LPA with the source's regulator: ratios, sum rules, and the same with a uniform field renormalization for every eta. The anomaly-free part equals the printed Eqs. (17a)-(17e) of the source at N_f=2. Exact.
3. The O(4) fixed point at infinite heavy mass in the sextic LPA is m^2+a = -9/41 with closed-form couplings. It is unique up to the marginal (H^2)^3 coupling d, since the light-heavy stability determinants are 6669/1024 and -27/64. The coupling d enters no other flow, so there is a line of fixed points. The loop parts have the ratios for every d. The fixed-point values l1:a3:b2:b3 are 1:1:3:3 at d = 0 only. Exact.
4. Any derivative order: if L and H are decoupled, the form Gamma_1[L]+Gamma_2[H] is preserved by the exact flow equation at every heavy mass, and the light part gives the ratios. For arbitrary light-heavy couplings the sum rules still hold at infinite
   heavy mass, with error O(1/P^2). Proved. Tested on random truncations with up to six derivatives and three regulators.
5. The O(4) fixed point solved at order d^2 with nonzero eta (0.0437 and 0.0501 for two regulators) in a 25-coupling chiral truncation shows the ratios, the sum rules and no resonance. Numerical, with a second independent O(4) program.
6. In full-potential LPA, also with uniform Z, every light-heavy coupling is irrelevant once H is normalized to unit mass (proved, Theorem 4). This explains the negative eigenvalues found in earlier work. Exponents and critical trajectories are numerical.

## Conditions

- At an exact fixed point the full beta functions vanish. The ratios refer to the loop parts, to the full beta functions on the decoupled subspace, and to the fixed-point couplings (for the sextic ones with the free (H^2)^3 coupling of LPA set to zero).
- For generic light-heavy couplings only the sum rules hold. On a generic critical trajectory the ratios appear in the infrared when H is normalized to unit mass. With canonical normalization of H the raw ratios g1:a2:b1 go to 1:1:-2.

## Reproduce

`python3 -I verify.py` (Python 3 with numpy, scipy, sympy, under one minute on one core). Output in `check_output.txt`. `python3 -I verify.py 4 5` runs selected claims.

## Not proved

Uniqueness of the decoupled fixed point beyond LPA is proved only under a determinant condition, which is checked at order d^2. The extension of Theorem 4 to field-dependent derivative terms is not proved. The answer above does not depend on either.
The N_f=2 beta functions with anomaly in the Supplemental Material of the source could not be accessed, so the anomalous terms were not compared term by term. The beta functions here are derived from the flow equation stated in the paper.

## Closest earlier results

arXiv:1307.2184 (Sec. II.3) has the quartic LPA fixed point with a potential in sigma^2+pi^2 only. arXiv:1412.8026 has the one-loop version. Neither states the ratios, the sextic sector, or anything beyond these approximations. The sum rules are what general decoupling theorems (hep-th/9402117, hep-th/9404156) lead one to expect.
The core argument is short, and the quartic LPA part is a corollary of arXiv:1307.2184. New are the answer to the open sentence, the sextic sector, and the validity at all derivative orders. See proof.md, Section 7.
