# PC-91005: a perfect cradle whose intermediate masses all exceed one third

## 1. Statement

This answers problem PC-91005 of Physics Commons (proposed in issue #8994, https://github.com/OpenRSI-Foundation/physics-commons/issues/8994).

**Setting.** Particles 0, 1, ..., n lie on a line from left to right (n >= 2), with masses m_0 = m_n = 1 and 0 < m_i < 1 for 0 < i < n. All initial gaps are positive. The initial velocities are (1, 0, ..., 0). Particles move freely between binary elastic collisions. When neighbours with masses a, b meet with velocities u > v they leave with

    u' = u - J/a,   v' = v + J/b,   J = 2ab(u - v)/(a + b).

One pair collides at a time and all collision times are distinct. A transfer is *perfect* if after finitely many collisions the velocities are exactly (0, ..., 0, 1). Let Lambda be the supremum of min(m_1, ..., m_{n-1}) over all perfect transfers. The question is whether a perfect transfer can have every intermediate mass strictly between 1/3 and 1. Equivalently, it asks whether Lambda = 1/3.

**Theorem.** Yes. There is a perfect transfer with 38 particles and 117 collisions whose intermediate masses all lie in the interval [0.3333473943, 0.6666526077]. The masses are symmetric (m_{n-i} = m_i) and the initial gaps are explicit positive rational numbers. A longer example with 80 particles and 205 collisions has all intermediate masses in [0.3343050767, 0.6657044287]. Hence Lambda > 0.3343050 > 1/3.

The example with 38 particles is in `counterexample_n37.json`. It has the fewest particles, and its least mass exceeds 1/3 by more than 0.0000140. The example with 80 particles is in `counterexample_n79.json`. It has the widest margin, more than 0.0009717. A third example with even n is in `counterexample_n40.json` (41 particles, 116 collisions, all intermediate masses in [0.3336797035, 0.6663215087]). All three are certified by exactly the same steps, so the proof below is written for one record with n, d, p, w as parameters.

**What is exact and what is computed.** The gaps and the collision order are written out exactly. The masses are real algebraic numbers. They are specified as the unique zero of an explicit system of rational equations inside an explicit box of half-width 10^-70 around stored decimals. Existence and uniqueness of that zero are proved by an interval test. The final velocities are then exactly (0, ..., 0, 1) by a symmetry argument, not only up to rounding.

## 2. Notation

Contact i means a collision of particles i and i+1 (0 <= i < n). A word is a finite list of contacts in chronological order. For fixed masses let C_i be the linear map on velocity vectors that applies the collision rule to the entries i, i+1 and leaves the others unchanged. For the word w = (w_1, ..., w_L) put C_w = C_{w_L} ... C_{w_1} (the first contact acts first).

Let R be the reflection (Rv)_i = v_{n-i}. For a word w let w* be the mirrored reversed word: read w backwards and replace every i by n-1-i.

## 3. Lemmas

**Lemma 1 (one collision).** C_i is an involution, that is C_i C_i = 1. If m_{n-j} = m_j for all j, then R C_i R = C_{n-1-i}. If m_i = m_{i+1}, then C_i exchanges the entries i and i+1.

*Proof.* Let V = (a u + b v)/(a + b). The rule gives u' = u - 2b(u - v)/(a + b) = 2V - u and v' = v + 2a(u - v)/(a + b) = 2V - v. The momentum a u' + b v' = 2(a + b)V - (a u + b v) = (a + b)V is unchanged, so V is unchanged, and a second application returns u and v. The formulas u' = 2V - u, v' = 2V - v are symmetric under the exchange of the two particles together with their masses, so reflection turns contact i into contact n-1-i when the masses are symmetric. For a = b we have 2V = u + v, hence u' = v and v' = u. QED

**Lemma 2 (mirror completion of velocities).** Let the masses be symmetric and let e = (1, 0, ..., 0). Let p be a word such that s = C_p e satisfies s_i = s_{n-i} for all i with 0 <= i < d, where d = floor(n/2). Let W = p p* if n is even, and W = p (d) p* if n is odd. Then C_W e = (0, ..., 0, 1).

*Proof.* If n is even, the entry d is its own mirror image, so Rs = s. By Lemma 1, C_{p*} = R (C_p)^{-1} R. Indeed p* applies the contacts n-1-p_L, ..., n-1-p_1 in this order, and each C_{n-1-j} = R C_j R with C_j its own inverse. Hence C_{p*} s = R (C_p)^{-1} R s = R (C_p)^{-1} s = R e = (0, ..., 0, 1).

If n is odd, then n = 2d + 1 and the particles d and d+1 are mirror images with equal masses. The hypothesis gives s_i = s_{n-i} for i < d. By Lemma 1 contact d exchanges s_d and s_{d+1}. So C_d s = R s, because all other entries are already symmetric. Therefore C_{p*} C_d s = R (C_p)^{-1} R R s = R (C_p)^{-1} s = R e. QED

**Lemma 3 (exchange of distant contacts).** Let w and w' be words in which every contact occurs equally often, and suppose that for each i with 0 <= i < n-1 the subword of w formed by the letters i and i+1 equals that of w'. Then C_w = C_{w'}.

*Proof.* Induction on the length L. For L = 0 there is nothing to prove. Let j be the first letter of w. It occurs in w'. Consider the first occurrence of j in w'. No letter j-1 or j+1 stands before it. Otherwise the subword of w' in {j-1, j} or in {j, j+1} would begin with a letter other than j, whereas the same subword of w begins with j. So all letters before it differ from j by at least 2. The corresponding maps act on disjoint pairs of particles and commute with C_j. Move j to the front of w' without changing C_{w'}. Delete the first letter j from both words. The hypotheses still hold, and the lengths are L-1. QED

**Lemma 4 (what certifies a trajectory).** Fix masses, positive initial gaps g_0, ..., g_{n-1} and a word w_1, ..., w_L. Define gaps and velocities step by step. Suppose that at step k, with the current gaps and velocities, the pair i = w_k has u_i > u_{i+1} and positive gap, put t_k = gap_i/(u_i - u_{i+1}), and suppose that t_k > 0 and that after the time t_k all other gaps are strictly positive. Then the pair i collides, its gap becomes 0, the velocities change by C_i, and the next step begins. If this holds for k = 1, ..., L then the true motion has exactly the first L collisions w_1, ..., w_L, at strictly increasing times. If moreover the velocities after step L are (0, ..., 0, 1), there are no further collisions.

*Proof.* Between collisions every gap is an affine function of time. At step k consider a pair j different from i. Its gap is nonnegative at the beginning of the step and strictly positive at the end. If it is positive at the beginning, it is positive throughout. If it is zero at the beginning, then j collided in the previous step, and an affine function that is 0 at the start and positive at the end is positive at all later times of the step. So pair j does not collide during the step or at its end. The gap of pair i is positive at the beginning and first vanishes at the end. (The pair i did not collide in the previous step, since a gap equal to 0 is excluded by hypothesis.) So the next collision is contact i alone, at a time t_k > 0 later. Suppose now that the velocities after step L are (0, ..., 0, 1). The pair w_L has a nonzero relative velocity after its collision, so w_L is the pair n-1, n. Its gap grows from 0. All other gaps are positive and constant. So no further collision occurs. QED

## 4. The example

Write d = floor(n/2). The record contains

- decimals c_1, ..., c_d for the masses m_1, ..., m_d (the rest follow from m_{n-i} = m_i),
- positive integers G_0, ..., G_{n-1}, and the initial gaps are G_i/10^6,
- a prefix p and a full chronological order w.

**Step 1 (the masses exist).** For x in (0,1)^d let f(x) in R^d be the vector with entries f_i = s_i - s_{n-i} (0 <= i < d), where s = C_p e is computed with the symmetric masses given by x. Each f_i is a rational function of x with rational coefficients whose denominators are products of sums of masses, so f is smooth. Let X be the box |x_i - c_i| <= 10^-70. The checker encloses the derivative matrix of f over X in an interval matrix J, takes a fixed rational matrix Y, and evaluates

    K = c - Y f(c) + (1 - Y J)(X - c).

It verifies that K lies in the interior of X.

*Why this proves a unique zero.* (The checker replaces X by a box X' that contains X and whose endpoints are dyadic rationals. The argument below holds for any box that contains c, so we write X for the box really used. Let w_i > 0 be the half-width of its side i.)

Let g(x) = x - Y f(x). For x, x' in X the mean value theorem, applied to each f_i on the segment from x' to x, gives g(x) - g(x') = (1 - Y A)(x - x'), where row i of the real matrix A is the gradient of f_i at some point of X. So A has entries in J. With x' = c this shows that g(X) is contained in K, hence in the interior of X. By Brouwer's theorem g has a fixed point x* in X.

Now let A be any real matrix with entries in J and put N = 1 - Y A. The interval K_i contains the number c_i - (Y f(c))_i + sum_k N_ik y_k for every y in X - c. The coordinate y_k ranges over an interval of length 2 w_k, and the coordinates vary independently. So these numbers fill an interval of length 2 sum_k |N_ik| w_k. It lies in the interior of side i of X, which has length 2 w_i. Hence sum_k |N_ik| w_k < w_i for every i, that is, N has norm below 1 in the norm ||y|| = max_i |y_i|/w_i.

It follows that Y A = 1 - N is invertible, so Y is invertible. Then g(x*) = x* gives Y f(x*) = 0 and f(x*) = 0. If f(x) = f(x') = 0 for two points of X, then x - x' = g(x) - g(x') = N(x - x') for such an N, so ||x - x'|| <= ||N|| ||x - x'|| with ||N|| < 1, and x = x'. QED

From now on m denotes these exact masses.

*The masses are algebraic numbers.* The box X has rational endpoints and f has rational coefficients. The denominators of f are positive on X. So the statement "there is x in X with f(x) = 0" is a first-order sentence in the language of ordered fields, with rational constants. It holds in the real numbers. By Tarski's transfer principle it holds in the real closed field of real algebraic numbers. So f has a zero in X with algebraic entries, and by uniqueness this zero is m. By the primitive element theorem all masses lie in one number field Q(theta).

*Form of the witness.* The system f = 0 together with the box X is therefore an exact description of the masses. It determines them uniquely, and it gives every digit by Newton's method. The proof below needs nothing else. We do not give theta or its minimal polynomial. For the example with 38 particles a numerical PSLQ search found no integer polynomial with root m_1 of degree up to 20 with coefficients up to 10^12 (`src/small_polynomial.py`, results in `runs/small_polynomial.txt`). The same program finds x^2 + 4x - 1 for the known three-particle mass sqrt(5) - 2. This search is a numerical test and not part of the proof.

The box shows that every intermediate mass lies in [0.3333473943, 0.6666526077], inside (1/3, 1), for the main record. This is an exact comparison of rational numbers.

**Step 2 (exact final velocities of the symmetric word).** By Step 1 the state C_p e satisfies the hypothesis of Lemma 2 exactly. So the word W of Lemma 2 maps (1, 0, ..., 0) to exactly (0, ..., 0, 1).

**Step 3 (the gaps produce the motion).** The checker follows the order w from the rational gaps, with interval enclosures of all masses, gaps and velocities. At every step it certifies the hypotheses of Lemma 4: the pair approaches, its gap and the waiting time are positive, and all other gaps are positive when it collides. Hence the true motion with the exact masses starts with the collisions w (117 of them in the main record), in this order and at distinct times. The least waiting time between consecutive collisions is above 0.04901 in the main record.

**Step 4 (conclusion).** The checker compares w with W. All contact counts agree, and so do all subwords in two neighbouring letters. By Lemma 3, C_w = C_W. So after the last collision of w the velocities are exactly (0, ..., 0, 1). By Lemma 4 no collision follows. This is a perfect transfer, and all intermediate masses are in (1/3, 1). The theorem follows. QED

The checker also encloses the final velocities directly. The enclosures contain the exact values (0, ..., 0, 1), as they must.

## 5. Consistency with what was known

The proposers' note proves that a perfect chain in which no pair meets more than twice has a least intermediate mass below 1/3, and that no chain with at most eight particles improves on 1/3. The examples agree with this. They have more than eight particles, and some pairs meet three or more times. Issue #9758 of Physics Commons (https://github.com/OpenRSI-Foundation/physics-commons/issues/9758), posted shortly before this text was finished, states a stronger exclusion: no perfect transfer with all intermediate masses in [1/3, 1) has at most eleven particles. We did not check that proof and nothing here depends on it. It says that the threshold for arbitrary numbers of particles remains open. The examples here have 38, 41 and 80 particles, so they are compatible with it. The contacts per pair in the main example are, from left to right,

    2 2 2 2 2 2 2 2 2 3 3 2 3 3 5 7 8 5 3 5 8 7 5 3 3 2 3 3 2 2 2 2 2 2 2 2 2

The idea of completing a mirror-symmetric velocity state by the mirrored reversed prefix is in Section 10 of that note, where it was tried for 5, 7 and 9 particles. The note warns that symmetric velocities alone do not give compatible positions. That warning matters. Many velocity-only solutions found in our search, some with least mass above 0.3343050, admit no positive gaps at all, and they are not used here.

## 6. How the example works (explanation, not part of the proof)

The list below describes what the simulations show. None of it is used in the proof.

- **Launcher.** From the left end up to the central section every pair meets exactly twice. The projectile is turned into a pair of moving neighbours. Let mu = m_1. The sum S of the two speeds keeps the value (3 - mu)/(1 + mu), and the masses approach 1/S. For mu = 1/3 this is the limiting case S = 2 of the known family, with masses k/(2k+1) and (k+1)/(2k+1).
- **The obstacle at 1/3.** For mu > 1/3 we have S < 2 and the leading pulse is faster than the following one. Two contacts per pair can never change that. The mirrored second half needs the opposite, a leading pulse that is slower.
- **Central section.** The middle of the chain contains groups of lighter particles. When the leading pulse enters such a group it leaves a small forward velocity behind, and when it exits it sends a small backward velocity into the group. The following pulse arrives later and absorbs both small velocities at the opposite faces of the group. So the leading pulse loses speed, the following one gains speed, and nothing stays in motion. These extra encounters are the third, fourth and fifth contacts of the central pairs.
- **Trade-off.** A single light group between masses near 1/2 changes the speed difference by an amount of order (1/2 - c)^2, where c is its mass. Several groups together allow a larger mu for the same c. The search found larger minima for longer chains, which fits this picture.

## 7. What stays open

The value of Lambda is not determined. The number 0.3343050 comes from the best chain found in a search. It is not claimed to be optimal, and no upper bound below 1 is proved here. The smallest number of particles that allows all intermediate masses above 1/3 is also open. The proposers' note shows that it is at least nine. If the exclusion stated in issue #9758 is correct, it is at least twelve. The main example has 38 particles. The search looked only at chains with symmetric masses and with a symmetric velocity state after a prefix.
