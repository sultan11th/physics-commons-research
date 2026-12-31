# Two-sided bounds for the connective constant mu(1,r) of weighted square-lattice self-avoiding walks

Vertical steps have weight r, horizontal steps have weight 1. The question asks for certified rational brackets of width at most 1/40 at r = 1/10 and at most 1/30 at r = 1/4, 1/2, 3/4, and for the full solution of width at most 1/30 at every 0 < r < 1.

**This is a partial result.** The width targets at r = 1/10 and r = 1/4 are met (0.023103 and 0.031242). The targets at r = 1/2 and r = 3/4 are not met (0.042287 and 0.052153), and no width bound for all r is claimed. In addition, for every r > 0 there are proved bounds that are strictly better than the span-1 partially directed bound P(r) = (1 + r + sqrt(1 + 6r + r^2))/2 from below and than the (4,10) matrix bound U_410(r) from above.

## Result

**For every r > 0:** P(r) < L_2(r) <= mu(1,r) <= U_10(r) < U_410(r).

- L_2(r) is the unique root m > P(r) of m(m-1)(m+1)^2(m^2-m-r)(m^2-m+r)(m^2-(1+r)m-r) = 2r^4(m^2+m+1)^2.
- U_k(r) is the growth rate of walks that visit no site twice within k steps. It is the spectral radius of an explicit finite matrix with entries that are sums of 1 and r.
- U_10(r) is not a closed form in r. It is an algebraic function of r, given as the Perron root of a finite matrix, as the reference bound U_410(r) is. L_2(r) is given by one explicit equation.
- For all r the lower bound is compared with the span-1 bound P(r) only. The comparison with sqrt(r) times the unweighted bound is made at the four ratios only.
- L_2 is the second member of a strictly increasing sequence L_s(r) (irreducible bridges of span at most s, vertical direction). Both L_s(r) and U_k(r) converge to mu(1,r) for every r > 0.

**Exact rational brackets** (L_12 and U_20, rounded outward):

| r | lower bound | upper bound | span-1 bound | sqrt(r) x unweighted bound | (4,10) bound |
|---|---|---|---|---|---|
| 1/10 | 1.235314 | 1.258417 | 1.184429 | 0.832730 | 1.284577 |
| 1/4 | 1.521979 | 1.553221 | 1.425391 | 1.316662 | 1.594024 |
| 1/2 | 1.926339 | 1.968626 | 1.780776 | 1.862042 | 2.023183 |
| 3/4 | 2.286368 | 2.338521 | 2.106107 | 2.280526 | 2.403980 |

The first two number columns are exact decimals. The last three are rounded comparison values. The checker compares with the exact quantities.

## Claims

1. For every r > 0, P(r) = L_1(r) < L_2(r) < L_3(r) < ... , all are lower bounds for mu(1,r), they converge to mu(1,r), and L_2(r) has the closed form above. Proved in `proof.md`, Section 1. The checker tests the finite facts: the strip matrix for all spans 1 to 12 against an independent enumeration of bridges up to 23 steps, and both closed forms against direct enumeration up to 13 steps.
2. For every r > 0 and k >= 10, mu(1,r) <= U_k(r) < U_410(r), and U_k(r) decreases to mu(1,r) (not necessarily strictly). Proved in `proof.md`, Section 3. The checker tests the finite facts: positivity of the squared zero pattern, the witness walk, and the automaton counts for memory 4, 6, 8 and 12 up to 10, 10, 12 and 14 steps.
3. The four lower bounds in the table hold. Certified by `verify.py` in integer arithmetic, with Lemmas 1, 2 and 6.
4. The four upper bounds in the table hold. Certified by `verify.py` in integer arithmetic, with Section 3. The checker also tests that the memory-20 automaton accepts exactly the self-avoiding walks up to 21 steps.
5. At each of the four ratios the lower bound is strictly above both lower comparison values, and the upper bound is strictly below the (4,10) bound. The width U - L is at most 1/40 at r = 1/10 and at most 1/30 at r = 1/4. Checked with exact fractions.

## How to reproduce

`python3 -I verify.py` runs all claims in about 2.5 minutes on one core with 1.4 GB of memory (Python 3 with numpy, scipy, sympy). The output is in `check_output.txt`. Floating point only proposes vectors. Every inequality that carries a bound is tested in integers. The run also contains negative controls that must fail.

`python3 -I verify.py --r 2/5` gives a certified rational bracket for another ratio r = p/q with 1/20 <= r <= 1 and p + q <= 268.

`src/` has independent programs: floating-point versions of both matrices in C++, a direct enumeration, an enumeration of bridges, and a test of the order of the bounds at 21 ratios between 0.001 and 1000. Their output is in `runs/`. The checker compares with these enumerations through a count and one weighted sum per span or per length, which are stored in `verify.py`.

## Earlier work and what is new

- The closest earlier result is He, arXiv:2508.01993. It gives upper bounds only, with closed forms up to (1,4) and plots up to (4,10), and names weighted lower bounds as an open direction (Section 5).
- The tools are known. Irreducible bridges as a lower-bound method go back to Kesten and are used by Jensen (cond-mat/0409381). Hernandez (Zenodo 24625408, unrefereed) evaluates unweighted irreducible bridges at one point with a strip transfer matrix. Finite-memory automata for upper bounds are due to Ponitz and Tittmann, with a later version by Couronne (arXiv:2211.16146). The equality of the bridge constant and mu for weighted walks is Theorem 2.5 of Grimmett and Li (arXiv:1804.05380). The comparison mu(1,r) >= sqrt(r) mu(1,1) follows from the log-convexity in Borgs, Chayes, King and Madras (Proposition 2.2(ii)) and the exchange of the axes. It is used only for comparison.
- New here: the weighted lower bounds for every r with the closed form for span 2, the strict inequality U_k(r) < U_410(r) for every r and every k >= 10, and the certified brackets.

## What stays open

The width targets at r = 1/2 and r = 3/4, and the full solution, which is width at most 1/30 for every 0 < r < 1. The brackets here have relative width below 2.3 percent. A lower bound that beats sqrt(r) times the best unweighted bound for every r up to 1 is not claimed. The exact value of mu(1,r) is not known for any r > 0.
