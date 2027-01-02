# PC-4481: temperature at the zero-temperature spin-glass fixed point in a field

**Answer. No, temperature is not irrelevant. In the M-layer expansion near D = 8 it is relevant, with y_T = theta. The leading value 2 is computed here, and the published T=0 exponents give theta = 2 - eps/4 + O(eps^2) with eps = 8 - D. The T>0 critical branch near the endpoint is not in the basin of the zero-temperature fixed point. It leaves it at a length of order T^(-1/theta), and for small eps it goes to the Gaussian fixed point.**

The reason lies in the loops of the critical (replicon) sector. At T=0 the interaction of two parallel connections, in units of their own critical functions, grows as r^theta. This growth is what produces the fixed point below D=8. At every T>0 it is bounded by 12/(5T). In the random-field Ising model the same quantity is zero in the critical sector at every T, so the mechanism is absent there.

## Claims

Notation: c is the connected correlation of two sites, J(T) is the effective coupling of the two sites at temperature T, J0 is its value at T=0, a_q is the integral of sech^(2q), H_n is the harmonic number, M0 = P(J0 != 0) is minus the integrated disconnected sector, M1 = E|J0| is the connected sector.

1. **Exact identity.** For every sample, every graph and every T>0, the integral of c^q over the two local fields is a_q T^2 sgn(J)^q F_q(2|J|/T), with F_1 = a, F_2 = a coth a - 1 and F_(q+1) = coth(a) F_q - F_q'/q.
2. **First order in T.** On every finite graph, K_q/(2 a_q T) = M1 - (T/2) H_(q-1) M0 + o(T), where K_q is the disorder average of claim 1. The remainder is not uniform in the distance. The law holds for the random-field Ising model too, so it does not decide relevance by itself.
3. **Critical sector.** For two independent parallel connections A and B, the replicon function X satisfies 0 <= X(A) + X(B) - X(AB) <= (12/(5T)) X(A) X(B) at every T>0, where AB is the joined graph. The constant comes from the sharp inequality with 6/5. As T -> 0 the middle term tends to E min(|J_A|,|J_B|).
4. **Eigenvalue and basin (perturbative, leading order).** The one-loop formula at T>0 reproduces the published T=0 susceptibility and, at first order in T, the published disconnected one. Temperature is relevant in the critical sector with leading value y_T = 2. The value y_T = theta = 2 - eps/4 + O(eps^2) follows from the published T=0 exponents through claim 2. For 6 < D < 8 and any T>0 the loop correction to the exponent of the replicon susceptibility decays as xi^(-(D-6))/T, while at T=0 it grows as xi^(8-D). So the nearby T>0 branch is not in the basin.
5. **Dictionary.** As T -> 0: E[c^2]/T gives the connected function (nu, eta). E[c_ij c_jk c_ki]/T gives the three-point function, and T chi_3^2/chi_2^3 ~ xi^(D-theta) gives theta. W = (3/4)E[c^2] - (35/32)E[c^4], divided by T^2, tends to the disconnected sector and gives etabar directly. W/(T E[c^2]), with both summed over sites, grows as xi^theta. This holds for xi, L << T^(-1/theta).

## What is proved, what is used, what stays open

- Claims 1, 2, 3 and the limits in claim 5 are theorems. Plain averages in claim 5 need Gaussian random fields. For Gaussian couplings in a uniform field the limits are proved only with averages over a probe field, not for plain averages. Bimodal couplings in a uniform field are not covered.
- Claim 4 is a perturbative calculation at leading order in eps, like the fixed point itself. It uses the diagram and the small-coupling approximations of the source paper. It is not a mathematical proof.
- The sign of y_T and its leading value 2 follow from claim 3 and the one-loop formula. The one-loop formula does not fix the term -eps/4 in the critical sector. This term is theta from the published one-loop exponents at T=0 (Eqs. 28 and 30 of the source), carried over by claim 2. That the critical sector depends on the same variable T xi^theta beyond leading order uses the zero-temperature scaling law of J (Eq. 7 of the source).
- The matching at the length T^(-1/theta) is a heuristic crossover argument. The size of the Gaussian basin is not compared quantitatively with a coupling of order eps. The other cubic couplings and the diagrams of chi_3 at T>0 are not computed.
- That T times the loop term depends on T and L only through TL is seen in the chain numbers, with corrections of order T. It is not proved and not needed. The argument uses the proved bound and the T=0 limit.
- The scaling of the combinations in claim 5 is the zero-temperature scaling of the source, carried over by the proved limits.
- Open: orders beyond those computed, the destination of the flow for D <= 6, and the existence of a T>0 transition in a given finite dimension.

## Closest earlier results

- Angelini, Palazzi, Parisi, Rizzo (arXiv:2502.21089): the T=0 fixed point. Irrelevance of T is quoted there as common folklore, and no finite-temperature function for the disconnected sector was known to them.
- Angelini et al. (arXiv:2103.17080): the three eigenvalues merge at T=0, only the replicon is critical at T>0, and the limits do not commute. No eigenvalue for T.
- Morone, Parisi, Ricci-Tersenghi (arXiv:1308.2037): random-field Ising model on the Bethe lattice, with the T=0 law of J on a chain, the linear number of pairs with nonzero J, the moment spectrum at T>0, and the gauge map to the spin glass.
- Public issue #18661 (accepted): first finite-temperature estimator of the disconnected density, by a different combination. It leaves relevance and basin open.
- Public issue #7540 (accepted): the length T^(-1/theta) as a heuristic, with irrelevance of T assumed. The answer given here contradicts that assumption. The length itself is the same.
- Public issue #6108 (not accepted): y_T = -theta by assumption.
- New here: the identity, the first-order law, the sharp bound in the critical sector, the one-loop formula at T>0 with the sign and leading value of y_T, the exit from the basin, and the connected-only estimator W.

## Reproduce

`python3 -I verify.py` (numpy only, about 15 seconds). Output in `check_output.txt`. The program tests the claims by full enumeration of graphs with loops, by a transfer calculation on chains up to length 160 (equal and unequal arms), by numerical integration of the one-loop formula at D = 7, and by exact fractions for the arithmetic on published coefficients. It includes random-field Ising controls. PASS means that these tests passed. The arguments are in `proof.md`.
