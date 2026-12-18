# PC-90263: shorter certified Fibonacci braid words at eps <= 1e-8 and eps <= 1e-10

## 1. Setting (from SPEC.md of the pinned materials)

- omega = exp(i pi/5), tau = 1/phi = omega^2 - omega^3. Generator codes 0 = s1, 1 = s1^-1, 2 = s2, 3 = s2^-1.
- s1 = diag(omega^-4, omega^3), s2 = F s1 F with F = [[tau, sqrt(tau)], [sqrt(tau), -tau]].
- A word w = (g_0, ..., g_{L-1}) evaluates to M(w) = G_{g_0} G_{g_1} ... G_{g_{L-1}}, and U(w) = zeta_20^{e(w)} M(w) with e(w) the exponent sum.
- Error: eps(U, V) = sqrt(max(0, 1 - |Tr(U^dag V)|/2)). Targets: the 8 closed forms of SPEC section 4.
- A word is admissible if it is reduced (no g followed by its inverse).

## 2. What is claimed

The file `words.json` contains reduced words, one per target and tier. `verify.py` proves the following for every word. The precise numbers are in README.md and check_output.txt.

- (W1) The word is reduced.
- (W2) M(w) has the exact form [[a, b sqrt(tau)], [c sqrt(tau), d]] with a, b, c, d in Z[omega], and it satisfies the exact identities det M = omega^{-e}, |a|^2 + tau |c|^2 = 1, d = omega^{-e} conj(a), b = -omega^{-e} conj(c).
- (W3) eps(U(w), U_target) is at most a printed number, and that number is at most the tier tolerance (1e-8 or 1e-10).

These are statements about explicit finite objects. No optimality is claimed. All lengths are the best found in a search.

## 3. Why the checker's output proves (W1) to (W3)

**Lemma 1 (exact evaluation).**
- Hypotheses: elements of Z[omega] are stored as integer 4-tuples in the basis 1, omega, omega^2, omega^3. Multiplication reduces with omega^4 = omega^3 - omega^2 + omega - 1, which is the minimal polynomial Phi_10.
- Claim: the integer computation in `verify.py` returns the exact matrix M(w).
- Proof. Phi_10(x) = x^4 - x^3 + x^2 - x + 1 is irreducible over Q, so 1, omega, omega^2, omega^3 is a Z-basis of Z[omega]. Reduction modulo Phi_10 is exact. The generator matrices are built exactly in the same representation. s1 = (omega^6, 0, 0, omega^3) since omega^-4 = omega^6. F = (tau, 1, 1, -tau) in the [[a, b sqrt(tau)], [c sqrt(tau), d]] encoding.
- The product rule of two such matrices is [[a1 a2 + tau b1 c2, (a1 b2 + b1 d2) sqrt(tau)], [(c1 a2 + d1 c2) sqrt(tau), tau c1 b2 + d1 d2]]. This holds because sqrt(tau)^2 = tau.
- The program checks the identities in (W2) as equalities of integer tuples, so they hold exactly. It also asserts F F = I and s2 s2^-1 = I exactly. QED.

**Lemma 2 (certified bound).**
- Hypotheses: mpmath interval arithmetic (iv) returns, for each operation, an interval that contains the exact result of that operation on any points of the input intervals. This is the defining property of iv.
- Claim: the number printed as eps_upper is at least the exact eps.
- Proof. The entries of U(w) are computed as intervals from the exact integers of Lemma 1 and the interval values of cos(k pi/5), sin(k pi/5), sqrt(tau) and the phase exp(i pi e/10). The target entries are computed as intervals from their closed forms (iv.pi, iv.cos, iv.sin, iv.sqrt).
- By induction over the operations, the true trace t lies in the computed complex box, and |t| lies in the interval iv.sqrt(re^2 + im^2). So 1 - |t|/2 is at most the upper end x_hi of the interval 1 - |t|/2.
- If x_hi <= 0 then eps = 0. Otherwise eps <= sqrt(x_hi), and the program returns the upper end of the interval iv.sqrt(x_hi). This upper end is a binary floating-point number. The program converts it exactly to a rational number (mpmath.libmp.to_rational) and compares it with the tolerance as an exact fraction, so no rounding occurs in the decision. QED.
- Printed values: the program rounds each upper end upward to 7 significant digits, by exact rational arithmetic. Each printed value is therefore itself an upper bound on eps.

The checker works at 160 significant digits. The largest integer coefficient in any of the 16 words has 38 decimal digits, so the interval widths are tiny compared to the gap between eps_upper and the tolerance. The same words also pass at 80 digits, the precision of the problem's own check.py. In any case Lemma 2 does not depend on the width. A wide interval could only make a claim fail, never pass wrongly.

As a cross-check, `verify.py` compares the closed-form targets with the pinned 50-digit `targets.json` of the problem. They agree to better than 1e-45.

## 4. How the words were found (construction, not needed for the proof)

### 4.1 Single rotation plus a searched braid (eps <= 1e-8, general targets)

**Lemma 3.**
- Hypotheses: U, g, C in SU(2), and z the north pole of the Bloch sphere. Assume R(C)^{-1} z = R(U)^{-1} R(g) z, where R is the rotation of the Bloch sphere.
- Claim: g^{-1} U C^{-1} = +-Rz(alpha) for some real alpha.
- Proof. Let V = g^{-1} U C^{-1}. Then R(V) z = R(g)^{-1} R(U) R(C)^{-1} z = R(g)^{-1} R(g) z = z. A rotation that fixes z is a rotation about the z axis. The preimages in SU(2) of a rotation about z by angle alpha are +-Rz(alpha). QED.
- If the two Bloch points differ by an angle delta instead, then the rotation by angle delta that takes one point to the other gives the same conclusion up to that rotation. The resulting error is sqrt(1 - cos(delta/2)), about 0.354 delta.

Search procedure.
- Write C = A B. The condition becomes A^{-1} z = B (U^{-1} g z).
- `src/mitm3.c` stores the Bloch points A^{-1} z for all distinct elements A of length <= 29. That is 787860408 elements after float deduplication.
- It queries the points B U^{-1} g z for all B of length <= 28 and 7 short left factors g (empty, s2, s2^-1, s2^2, s2^-2, s1 s2, s1^-1 s2^-1). It reports pairs with angle <= 2.7e-8.
- `src/combine.py` takes each match and computes alpha = -2 arg((g^{-1} U C^{-1})_{00}) and eps_C exactly at 60 digits.
- It then synthesizes Rz(alpha) with my KBS implementation within 0.999e-8 - eps_C. The function f(theta) = sqrt(2) sin(theta/4) is concave and increasing, and the rotation angle is subadditive. So the error of a product is at most the sum of the errors.
- Finally it forms g + word(Rz(alpha)) + A + B, applies free reduction and the exact peephole of 4.4, and keeps the word only if its error at 200 digits is <= 0.9995e-8. Final certification is by verify.py.

### 4.2 Two rotations (eps <= 1e-10, general targets)

**Lemma 4.**
- Hypotheses: W, C1 in SU(2) with |W_00| = |(C1)_00|, and W_01 != 0.
- Claim: W = Rz(a) C1 Rz(b) for some real a, b.
- Proof. Write C1 = [[p, q], [-conj q, conj p]] and W = [[x, y], [-conj y, conj x]]. Here |x| = |p| and |y| = |q|, since |x|^2 + |y|^2 = 1 = |p|^2 + |q|^2. Then Rz(a) C1 Rz(b) = [[e^{-i(a+b)/2} p, e^{-i(a-b)/2} q], ...]. Choose a + b = -2(arg x - arg p) and a - b = -2(arg y - arg q). The first row of the product then equals (x, y). An SU(2) matrix is determined by its first row. QED.
- The search uses W = U C2^{-1}. It matches |(C1)_00| against |(U C2^{-1})_00| for C1 of length <= 28 and C2 of length <= 14. Both rotations are then synthesized within (0.999e-10 - eps_C)/2 each.

### 4.3 Single rotation synthesis (src/kbs.py, my own code following arXiv:1310.4150)

1. Find u in Z[omega] with Re(u r) >= 1 - eps^2 for the rotation phase r, and xi = phi (1 - |u|^2) totally positive. This uses a weighted 4D lattice (exact integer LLL) and a box enumeration around the Babai point.
2. Keep u only if N(xi) is a prime p = 1 mod 10. Then solve |v|^2 = xi with LLL in the ideal (p, omega - r0), where r0 is a 10th root of unity mod p with xi(r0) = 0 mod p, and test the result exactly.
3. Exact synthesis: greedy or beam reduction of |gal(u)|^2 (gal: omega -> omega^3) by left moves s2^{+-1} s1^m. When the lower-left entry is 0, the rest is a power of s1 times a root of unity.
- For X the same steps run with the roles of u and v swapped (target Rz(0) X, one KBS step).

### 4.3b Target symmetries for the single-rotation targets (src/sym.py, added after the second review)

**Lemma 5.**
- Hypotheses: W is a word, U = U(W) in SU(2) up to a phase. D is a diagonal target (T or Rz_pi_3), and X = [[0, 1], [1, 0]] up to a phase. S = s1^m for an integer m.
- Claim: (a) the reversed word evaluates to U^T (with the same exponent sum). (b) eps(U^T, D) = eps(U, D) and eps(S U S^{-1}, D) = eps(U, D). (c) eps(U^T, X) = eps(U^{-1}, X) = eps(S U S, X) = eps(U, X).
- Proof. (a) s1 is diagonal, and s2 = F s1 F with F real symmetric, so s2^T = F^T s1^T F^T = s2. The inverses are also symmetric. The transpose of a product is the product of the transposes in reverse order. The exponent sum does not depend on the order.
- (b) For V with V^T = V: Tr((U^T)^dag V) = Tr(conj(U) V) = Tr((conj(U) V)^T) = Tr(V^T U^dag) = Tr(V U^dag) = Tr(U^dag V). Diagonal D is symmetric. For conjugation: Tr((S U S^{-1})^dag D) = Tr(S U^dag S^{-1} D) = Tr(U^dag S^{-1} D S) = Tr(U^dag D), since diagonal matrices commute.
- (c) X^T = X, so the transpose case follows as in (b). For the inverse, U^{-1} = U^dag, and Tr(U X) is the complex conjugate of Tr((U X)^dag) = Tr(X U^dag) = Tr(U^dag X). So |Tr(U X)| = |Tr(U^dag X)|. For S = diag(s, t) unitary: Tr((S U S)^dag X) = Tr(U^dag S^dag X S^dag), and S^dag X S^dag = conj(s) conj(t) X, a unit multiple of X. So the absolute value of the trace is unchanged. QED.
- Use: for each candidate word the program forms all images under (a) to (c) with m = 0..9, frees them of cancellations, applies the exact peephole, and keeps the shortest. The error is unchanged by Lemma 5, and verify.py recomputes it from scratch in any case.
- Wider candidate search: src/single_search.py runs the KBS candidate search of 4.3 for many lattice weights (r = 1 to 1024 in units of eps^-1.5) and box sizes 4 to 8, with beam widths 1, 8 and 32 in the exact synthesis. src/single_final.py applies Lemma 5 and the deeper peephole (table to length 14, windows to 26) to the shortest words found. Up to 46 processes ran at once.

### 4.4 Exact peephole (src/peep.py)

- A table holds the shortest word for every distinct PSU(2) element of length <= 12 (16704 classes). The key is the lexicographically smallest of omega^k M for k = 0..9.
- Any window of up to 22 letters whose element has a shorter table word is replaced. The replacement equals the window exactly up to a root of unity, so the projective error is unchanged.
- A last pass (src/repeep.py) uses a table to length 14 and windows of up to 26 letters. It changed one word (Rz_pi_3 at 1e-10, 114 to 112) and asserts exact PSU(2) equality before and after.

## 5. Hypotheses and limits

- The claims are about the 16 explicit words in words.json and the metric of SPEC section 3. They need no unproved assumption. The float deduplication and float matching in the search only affect which candidates were tried.
- Not shown: optimality of any length, any lower bound, and the exact values L*_i asked in the problem statement.

## 6. Results (from check_output.txt)

| Target | 1e-8 length | eps_upper | best public 1e-8 | 1e-10 length | eps_upper | best public 1e-10 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| H | 144 | 8.171068e-09 | 229 (2715) | 266 | 2.288305e-11 | 301 (2715) |
| T | 90 | 4.812310e-09 | 91 (2715) | 113 | 9.425743e-11 | 116 (2715) |
| X | 111 | 4.398993e-09 | 110 (2715) | 144 | 7.484072e-11 | 144 (2715) |
| Rz_pi_3 | 94 | 6.951646e-09 | 93 (2715) | 112 | 4.241937e-11 | 110 (2715) |
| R_phi | 139 | 4.066546e-09 | 233 (2715) | 270 | 4.655907e-11 | 290 (2715) |
| Ry_pi_4 | 140 | 5.496911e-09 | 241 (2715) | 278 | 5.902241e-11 | 290 (2715) |
| H_T | 127 | 3.497003e-09 | 239 (2715) | 269 | 6.825441e-11 | 305 (2715) |
| U_euler | 129 | 6.731165e-09 | 250 (2715) | 256 | 4.265652e-11 | 297 (2715) |
| TOTAL / MAX | 974 / 144 | | 1486 / 250 | 1708 / 278 | | 1853 / 305 |

- The eps values are the printed upper bounds, rounded upward to 7 significant digits. Each is below the tier tolerance.
- "2715" is issue 2715, independent concurrent work posted at 2026-12-18T05:17:54Z. Its lengths are taken from its issue text. The proposer's lengths (L1/L2 at 1e-8, L3 at 1e-10) are all longer than issue 2715's, so the best public length is issue 2715's in every row.
- 12 of the 16 words are strictly shorter than every public word: the five general targets at both tiers, and T at both tiers. The other 4 are not: X at 1e-8 (111 against 110), Rz_pi_3 at 1e-8 (94 against 93), X at 1e-10 (144, a tie) and Rz_pi_3 at 1e-10 (112 against 110). All 16 are shorter than the proposer's words.
- Relation to the proposer's words, tested exactly in PSU(2) (src/same_element.py, output in runs/same_element.txt): none of the 16 words is the same group element as any proposer word (baseline, L1, L2, L3). The earlier X word at 1e-8 (116 letters), which was the proposer's own element, has been replaced by a 111-letter word with a different error (4.398993e-09 against 4.914073e-09).
- X at 1e-10 (144) is a Lemma 5 image of my earlier 146-letter word. That word is a different element from the proposer's L3 X word (154), but the two errors agree to at least 20 significant digits (7.4840716455042119548e-11 at 150 digits). I did not analyse why, so the X saving at 1e-10 should not be read as a better approximation.

## 7. Closest earlier result and what is new

- Closest: issue 2715 (independent, concurrent). TOTAL_LEN 1486 at 1e-8 and 1853 at 1e-10, MAX_LEN 250 and 305. Its general-target words have lengths 229 to 250 and 290 to 305. It is shorter than this result for X and Rz_pi_3 at both tiers (by 1 to 2 letters), and ties X at 1e-10.
- Also close: the proposer's pinned submissions. At 1e-8 the general targets have lengths 306, 288, 317, 308, 310 (L2), with U_euler 304 in L1. At 1e-10 they have 392, 388, 396, 396, 390 (L3). These use three KBS rotations per general target, following arXiv:1310.4150 Lemma 2.
- New: the general targets need only one synthesized rotation at 1e-8, or two at 1e-10. The remaining degrees of freedom are absorbed by an exact braid found by a meet-in-the-middle search (Lemmas 3 and 4).
- Against issue 2715 the general-target words are 37 to 49 percent shorter at 1e-8 and 4 to 14 percent shorter at 1e-10. The totals are about 34 percent shorter (1486 to 974) and about 7 percent shorter (1853 to 1708). Against the proposer the totals are about 47 percent and about 27 percent shorter.
- The T words (90 and 113) are also below every public word, by 1 and 3 letters.
- The ingredients (KBS synthesis, Euler-type decompositions, meet-in-the-middle search, symmetries, peephole) are known. The contribution is the certified words and the record totals on this benchmark.
