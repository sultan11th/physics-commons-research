# PC-90263: certified per-target lower bounds and new short words for Fibonacci braids

## 0. Results

Theorem A (lower bounds). Let $W$ be any braid word in $s_1^{\pm1}, s_2^{\pm1}$ (reduced or not).

1. If $|W| \le 66$, then $W$ has projective error $> 10^{-8}$ for each of the 8 targets H, T, X, Rz_pi_3, R_phi,
   Ry_pi_4, H_T, U_euler. So $L^*_i \ge b_i = 67$ for every target at $\epsilon \le 10^{-8}$.
2. If $|W| \le 77$, then $W$ has projective error $> 10^{-10}$ for each of the 8 targets. So $L^*_i \ge b_i = 78$ for
   every target at $\epsilon \le 10^{-10}$.

The counting bound in the problem statement is about 50 at $10^{-8}$ and about 63 at $10^{-10}$.

Scope relative to issue #3917. Issue #3917 (opened 2026-12-19, open and not yet reviewed when this was written) claims
$L^*_X \ge 91$ at $10^{-8}$ and $L^*_X \ge 115$ at $10^{-10}$ for the target X only, by a method special to X. For X,
Theorem A (67 and 78) is weaker than that claim. The new content of Theorem A is the bound for the other seven
targets H, T, Rz_pi_3, R_phi, Ry_pi_4, H_T and U_euler, for which we found no earlier per-target lower bound
(issues #2451, #2715, #2734, #3917, and the literature in Section 8), and the fact that one certified enumeration
covers all eight targets.

Theorem B (new words). The five reduced braid words in `words.json` reach error below $10^{-8}$ with these lengths:
H 92, R_phi 86, Ry_pi_4 88, H_T 84, U_euler 83 letters, with certified errors at most $9.09\cdot10^{-9}$,
$9.27\cdot10^{-9}$, $6.10\cdot10^{-9}$, $4.81\cdot10^{-9}$ and $3.15\cdot10^{-9}$ (upper ends rounded outward, Claim 5).
The best public words at $\epsilon \le 10^{-8}$ have 144, 139, 140, 127 and 129 letters (issues #2715, #2734).
So at $\epsilon \le 10^{-8}$: $67 \le L^*_i \le$ 92, 86, 88, 84, 83 for these five targets. Together with the public
words for T (90), X (110) and Rz_pi_3 (93), the total length over the 8 targets drops from 972 to 726 and the maximum
from 144 to 110. Here 972 = 144+90+110+93+139+140+127+129 is the sum of the best public word length for each target
(issues #2715 and #2734), and 726 = 92+90+110+93+86+88+84+83.

Theorem A rests on Lemmas 1 to 6 below and on a finite computation that `verify.py` redoes in full
(449 s on one core of a heavily loaded machine). Theorem B is checked directly by `verify.py` with 60-digit interval arithmetic.

## 1. Conventions (from the pinned repository of the problem)

$\omega = e^{i\pi/5}$, $\phi = (1+\sqrt5)/2$, $\tau = \phi - 1 = 1/\phi$. Words use ids 0, 1, 2, 3 for
$s_1, s_1^{-1}, s_2, s_2^{-1}$. A word $W$ has an exact form, a 4-tuple $(a,b,c,d) \in \mathbb{Z}[\omega]^4$ with
$\rho(W) = [[a, b\sqrt\tau],[c\sqrt\tau, d]]$. The product of tuples is
$(a,b,c,d)(a',b',c',d') = (aa'+\tau bc', ab'+bd', ca'+dc', \tau cb'+dd')$, which is the matrix product of the
$\rho$ images. The generators are $s_1 = (-\omega, 0, 0, \omega^3)$ and $s_2 = F s_1 F$ with $F = (\tau, 1, 1, -\tau)$.
$\rho(W)$ is unitary with $\det \rho(W) = \omega^{-e}$, where $e$ is the exponent sum of $W$. The SU(2) form is
$U_W = e^{i\pi e/10}\rho(W)$. The error against an SU(2) target $U_t$ is $\epsilon(W) = \sqrt{1 - |\mathrm{tr}(U_W^\dagger U_t)|/2}$.
The target formulas are those of `src/gates.py` of the pinned repository. `verify.py` checks that they agree with the
pinned `targets.json` to $6\cdot 10^{-51}$.

## 2. The Galois-conjugate representation

Let $g$ be the automorphism of $\mathbb{Q}(\omega)$ with $g(\omega) = \omega^3$. Then $g(\phi) = 2\cos(3\pi/5) = -\tau$
and $g(\tau) = -\phi$. The Galois group is abelian, so $g$ commutes with complex conjugation.

Lemma 1. Put $s = i\sqrt\phi$ and $\rho^c(W) = [[g(a), g(b)s],[g(c)s, g(d)]]$. Then $\rho^c$ is multiplicative, and
$\rho^c(W)/\lambda \in SU(1,1)$ for a number $\lambda$ with $|\lambda| = 1$. For $G = [[\alpha,\beta],[\bar\beta,\bar\alpha]] = \rho^c(W)/\lambda$
we have $|\alpha| = |g(a)|$ and $|\beta| = \sqrt\phi\,|g(c)|$.

Proof. $g$ is a ring homomorphism and $s^2 = -\phi = g(\tau)$. Each entry of $\rho^c(X)\rho^c(Y)$ is $g$ of the
corresponding entry of the tuple product, with the factor $s$ in the same places as $\sqrt\tau$. For example the
(1,1) entry is $g(a)g(a') + g(b)g(c')s^2 = g(aa' + \tau bc')$. So $\rho^c(XY) = \rho^c(X)\rho^c(Y)$.
Unitarity of $\rho(W)$ gives three identities in $\mathbb{Q}(\omega)$: $a\bar a + \tau c\bar c = 1$,
$\bar a b + \bar c d = 0$, $\tau b\bar b + d\bar d = 1$. Apply $g$ and use $g(\bar x) = \overline{g(x)}$:
$|g(a)|^2 - \phi|g(c)|^2 = 1$, $\overline{g(a)}g(b) + \overline{g(c)}g(d) = 0$, $-\phi|g(b)|^2 + |g(d)|^2 = 1$.
With $J = \mathrm{diag}(1,-1)$ and $\bar s = -s$ these say $\rho^c(W)^\dagger J \rho^c(W) = J$. The determinant is
$g(\omega^{-e}) = \omega^{-3e}$, of modulus 1. Let $\lambda$ be a square root of it. Then $\rho^c(W)/\lambda$ preserves $J$
and has determinant 1, so it lies in $SU(1,1)$ and has the stated form with $\alpha = g(a)/\lambda$ and
$\bar\beta = g(c)s/\lambda$. QED.

$SU(1,1)$ acts on the unit disk by Mobius maps, which are isometries of the metric $4|dz|^2/(1-|z|^2)^2$
(curvature $-1$). For $G$ as above, $G(0) = \beta/\bar\alpha$ and $d(0, G0) = 2\,\mathrm{artanh}(|\beta|/|\alpha|)$.
With $|\alpha|^2 - |\beta|^2 = 1$ this gives $\cosh(d(0,G0)/2) = |\alpha|$ and $\sinh(d(0,G0)/2) = |\beta|$. (*)

Lemma 2. Let $r = \mathrm{arccosh}\,\phi$ and $q = i/\sqrt\phi$. Under $\rho^c$:
(a) $s_1^{\pm1}$ act as rotations about $0$ by angle $\mp\pi/5$.
(b) $F$ acts as an involution that swaps $0$ and $q$, and $d(0,q) = 2r$.
(c) $s_2^{\pm1}$ act as rotations about $q$ by angle $\mp\pi/5$.
(d) Let $p$ be the midpoint of the geodesic segment from $0$ to $q$. Every generator $x \in \{s_1^{\pm1}, s_2^{\pm1}\}$
moves $p$ by exactly $d_0$, where $\sinh(d_0/2) = 1/(2\sqrt\phi)$, so $d_0 = 0.7671972\ldots$

Proof. (a) $\rho^c(s_1) = \mathrm{diag}(g(-\omega), g(\omega^3)) = \mathrm{diag}(\omega^8, \omega^9)$ acts as $z \mapsto \omega^{-1}z$.
The inverse acts as $z \mapsto \omega z$.
(b) $\rho^c(F) = [[-\phi, s],[s, \phi]]$ and $\rho^c(F)^2 = (\phi^2 + s^2)I = (\phi^2-\phi)I = I$. It maps $0$ to $s/\phi = q$,
so it also maps $q$ to $0$. $|q| = 1/\sqrt\phi = \tanh r$ because $\sinh r = \sqrt{\phi^2-1} = \sqrt\phi$. So
$d(0,q) = 2\,\mathrm{artanh}(\tanh r) = 2r$.
(c) The tuple identity $s_2^{\pm1} = F s_1^{\pm1} F$ is exact (`verify.py`, Claim 1), and $\rho^c$ is multiplicative.
Conjugating a rotation about $0$ by the isometric involution $F$ gives the rotation about $F(0) = q$ by the same angle.
(d) $p$ is at distance $r$ from $0$ and from $q$. A rotation by angle $\theta$ about a center $o$ moves a point $x$ with
$d(o,x) = \rho$ to a point at distance $\delta$ with $\sinh(\delta/2) = \sinh\rho\,\sin(\theta/2)$. (The bisector from $o$
splits the isosceles triangle $o, x, Rx$ into two right triangles with hypotenuse $\rho$, angle $\theta/2$ at $o$ and
opposite side $\delta/2$, and in a right hyperbolic triangle the sine of an angle is the ratio of the sinh of the opposite
side to the sinh of the hypotenuse.) Here $\rho = r$, $\theta = \pi/5$, $\sin(\pi/10) = \tau/2$, so
$\sinh(d_0/2) = \sqrt\phi\,\tau/2 = 1/(2\sqrt\phi)$. `verify.py` also computes $d(p, xp)$ for the four generators and
finds $d_0$ to 30 digits. QED.

Lemma 3 (displacement bound). The per-letter rate in this lemma is not new. Issue #3917 (materials at commit 3b50138e,
README Sec. 2) uses the same conjugate embedding into SU(1,1) and bounds the operator norm of each generator and
inverse by $\rho = \sqrt{1 + 1/(4\phi)} + 1/(2\sqrt\phi) = 1.4675563\ldots$, with base factor $\phi + \sqrt\phi$.
Since $\sinh(d_0/2) = 1/(2\sqrt\phi)$ gives $\cosh(d_0/2) = \sqrt{1 + 1/(4\phi)}$, this is $\rho = e^{d_0/2}$, and
$\phi + \sqrt\phi = e^r$. So the operator-norm bound of #3917 is $(\phi + \sqrt\phi)\rho^L = e^{r + L d_0/2}$,
the same rate as below. The proof given here
is an independent derivation through the displacement of one point of the hyperbolic disk. It gives the slightly
sharper constant $\cosh$ in place of $\exp$.
Statement. Let $W$ be a word of length $L$ with exact form $(a,b,c,d)$. Then
$d(p, \rho^c(W)p) \le L d_0$, $|g(a)| \le N_L := \cosh(r + L d_0/2)$ and $\sqrt\phi\,|g(c)| \le \sinh(r + L d_0/2)$.

Proof. Write $W = x_1 \cdots x_L$. The maps are isometries, so by the triangle inequality
$d(p, x_1\cdots x_L p) \le \sum_{j} d(x_1\cdots x_{j-1}p, x_1\cdots x_j p) = \sum_j d(p, x_j p) = L d_0$.
Then $d(0, W0) \le d(0,p) + d(p, Wp) + d(Wp, W0) \le 2r + L d_0$. Lemma 1 and (*) give the two inequalities. QED.

The bound has the sharp rate. Over all 16704 projective elements of word length at most 12, the largest value of
$d(p, Wp)/(L d_0)$ is exactly 1 (`verify.py`, Claim 1). In the triage BFS to length 19, $\max |g(a)|/N_L$ stayed near
0.765, so $\log N_L$ is off by a bounded amount only.

## 3. The necessary condition

Lemma 4. Let $(a_t, b_t)$ be the first column of the target $U_t \in SU(2)$. If $\epsilon(W) \le \epsilon$, there is
$k \in \{0, \ldots, 19\}$ with $k \equiv e \pmod{10}$ such that, with $z_k = e^{-i\pi k/10}a_t$ and
$w_k = e^{-i\pi k/10}b_t/\sqrt\tau$,
$|a - z_k|^2 + \tau|c - w_k|^2 \le 2\epsilon^2$. In particular $|a - z_k| \le \sqrt2\epsilon$ and $|c - w_k| \le \sqrt2\epsilon/\sqrt\tau$.

Proof. For SU(2) matrices with first columns $(A,B)$ and $(a_t,b_t)$, $\mathrm{tr}(U_W^\dagger U_t) = 2\,\mathrm{Re}(\bar A a_t + \bar B b_t)$.
So $\epsilon(W) \le \epsilon$ iff $|\mathrm{Re}(\bar A a_t + \bar B b_t)| \ge 1 - \epsilon^2$ iff
$\min_{\sigma = \pm1}\|(A,B) - \sigma(a_t,b_t)\|^2 \le 2\epsilon^2$. Here $(A,B) = e^{i\pi e/10}(a, c\sqrt\tau)$. Write
$\sigma e^{-i\pi e/10} = e^{-i\pi k/10}$ (so $k = e$ or $e+10$ modulo 20) and divide by the unit factor. QED.

Define, for $\kappa \in \mathbb{Z}/20$ and a level $L$, the finite set $S_\kappa(L)$ of pairs $(a, c) \in \mathbb{Z}[\omega]^2$ with
$|a - z_\kappa| \le \sqrt2\epsilon$, $|g(a)| \le N_L$, $|c - w_\kappa| \le \sqrt2\epsilon/\sqrt\tau$,
$|g(c)| \le \sinh(r + L d_0/2)/\sqrt\phi$, and $|a|^2 + \tau|c|^2 = 1$.
By Lemmas 3 and 4, a word of length at most $L$ with error at most $\epsilon$ gives a pair in some $S_\kappa(L)$.

Lemma 5 (phase reduction). $(a,c) \mapsto (\omega a, \omega c)$ is a bijection from $S_\kappa(L)$ onto $S_{\kappa-2}(L)$.
Moreover, if a word $W$ gives $(a_W, c_W) \in S_\kappa(L)$ and $m$ is chosen with $\kappa - 2m \equiv \kappa_0 \in \{0, 1\} \pmod{20}$,
then $\omega^m \rho(W)$ is the unique unitary $M(a,c,j) = [[a, -\omega^j\bar c\sqrt\tau],[c\sqrt\tau, \omega^j\bar a]]$ with
$(a,c) = \omega^m(a_W, c_W) \in S_{\kappa_0}(L)$ and $j \equiv -\kappa_0 \pmod{10}$.

Proof. $\omega z_\kappa = z_{\kappa-2}$, $\omega w_\kappa = w_{\kappa-2}$, $|g(\omega x)| = |\omega^3 g(x)| = |g(x)|$, and
$|\omega a|^2 + \tau|\omega c|^2 = |a|^2 + \tau|c|^2$. This gives the bijection. For the second part,
$\det(\omega^m\rho(W)) = \omega^{2m-e}$ and $\kappa \equiv e \pmod{10}$, so the determinant is $\omega^{-\kappa_0}$. A unitary
is fixed by its first column and its determinant, because the second column is a unit vector orthogonal to the first,
hence a phase times $(-\bar c\sqrt\tau, \bar a)$, and the determinant fixes that phase. QED.

Because $d(p, \cdot\, p)$ does not see scalar factors, a pair $(a,c) \in S_{\kappa_0}(L)$ can come from a word of length at most
$L$ with error at most $\epsilon$ only if (i) $|a - z_{\kappa_0}|^2 + \tau|c - w_{\kappa_0}|^2 \le 2\epsilon^2$ and
(ii) $d(p, \rho^c(M(a,c,-\kappa_0))p) \le L d_0$. A pair that fails (i) or (ii) is excluded.

## 4. Complete enumeration of $S_0(L)$ and $S_1(L)$

Lemma 6. The procedure `enum_list` returns every $x \in \mathbb{Z}[\omega]$ with $|x - z| \le \delta$ and $|g(x)| \le N$
(and possibly a few more points within a relative margin of $10^{-9}$).

Proof. $\omega^2 = \phi\omega - 1$, so $\mathbb{Z}[\omega] = \mathbb{Z}[\phi] \oplus \mathbb{Z}[\phi]\omega$ and every $x$ is uniquely
$u + v\omega$ with $u, v \in \mathbb{Z}[\phi] = \mathbb{Z} \oplus \mathbb{Z}\phi$. Then $\mathrm{Re}\,x = u + v\phi/2$,
$\mathrm{Im}\,x = v\sin(\pi/5)$, $\mathrm{Re}\,g(x) = g(u) - g(v)\tau/2$, $\mathrm{Im}\,g(x) = g(v)\sin(3\pi/5)$, and
$|x|^2 = u^2 + \phi uv + v^2 \in \mathbb{Z}[\phi]$.
So the two disk conditions imply $v \in [(\mathrm{Im}z - \delta)/\sin(\pi/5), (\mathrm{Im}z+\delta)/\sin(\pi/5)]$ and
$g(v) \in [-N/\sin(3\pi/5), N/\sin(3\pi/5)]$. For fixed $v$ they are equivalent to
$u \in [\mathrm{Re}z - v\phi/2 - h, \mathrm{Re}z - v\phi/2 + h]$ and $g(u) \in [g(v)\tau/2 - H, g(v)\tau/2 + H]$ with
$h = (\delta^2 - (v\sin(\pi/5) - \mathrm{Im}z)^2)^{1/2}$ and $H = (N^2 - (g(v)\sin(3\pi/5))^2)^{1/2}$.
Both steps are instances of the problem: list all $t \in \mathbb{Z}[\phi]$ with $t \in [A,B]$ and $g(t) \in [C,D]$
(`grid1d`). For any integer $k$, $t \mapsto \phi^k t$ is a bijection of $\mathbb{Z}[\phi]$ because $\phi$ is a unit, and
$g(\phi^k t) = (-\tau)^k g(t)$. So the scaled windows describe the same set. For a fixed $s_0 \in \mathbb{Z}[\phi]$ write
$\phi^k t = s_0 + m + n\phi$. With shifted windows $[a_1,b_1]$ and $[c_1,d_1]$ the conditions are $m + n\phi \in [a_1,b_1]$ and
$m - n\tau \in [c_1, d_1]$. Their difference gives $n\sqrt5 \in [a_1 - d_1, b_1 - c_1]$, and for each such $n$ the integer
$m$ runs over $[\max(a_1 - n\phi, c_1 + n\tau), \min(b_1 - n\phi, d_1 + n\tau)]$. The choice of $k$ and $s_0$ only
balances the windows. It does not affect which points are listed.
Rounding: the windows are computed with mpmath at 50 digits. All radii $\delta, N$ are first inflated by the factor
$1 + 10^{-9}$. The shifted windows are converted to double precision and widened by $10^{-6}$ before every floor and ceil.
The code asserts that all shifted endpoints are below $10^7$ in absolute value, so each double operation has absolute
error below $10^7 \cdot 2^{-52}$, and a few operations stay far below $10^{-6}$. So no lattice point is lost. QED.

Join. For the $a$-list the key is $1 - |a|^2$ and for the $c$-list it is $\tau|c|^2$, both exact elements of $\mathbb{Z}[\phi]$.
A pair satisfies $|a|^2 + \tau|c|^2 = 1$ iff the keys are equal. The program reduces both integer coordinates of each key
modulo $P = 1073741789$ and intersects the packed residues. Equal keys have equal residues, so every true pair is among
the residue collisions. All collisions are then recomputed with exact Python integers.

Checks of the enumerator (`verify.py`, Claim 2): agreement with brute force on three small windows, and two positive
controls. An exact 30-letter word used as its own target is found by the join, so the emptiness test correctly fails on
a reachable target. The counts also match the volume prediction $\pi^2\delta^2N^2/(\sqrt{125}/4)$ to about $10^{-4}$
relative (for example 14,427,943 points against 14,427,622 predicted at $\epsilon = 10^{-8}$, $L = 66$).
Second, independent enumerator (Claim 2, `fx_enum2` in `verify.py`). It shares no code with `grid1d` and `enum_list`.
It writes $x = u' + v'\omega^3$ with $u', v' \in \mathbb{Z}[\phi]$. This is also a basis because
$\omega^3 = \phi(\omega - 1)$ and $\phi$ is a unit, and $u = u' - \phi v'$, $v = \phi v'$. It uses exact integer
fixed-point arithmetic with scale $2^{200}$ (integer square roots, no floats), balances by bit lengths, and widens every
balanced window by $2^{-120}$. On two full-size lists of target H with the most extreme skew used in Theorem A it gives
the following. For the $a$-list at $10^{-8}$, $L = 66$, it finds 14,427,941 points in 6469 rows, against 14,427,943 from
the primary enumerator. For the $c$-list at $10^{-10}$, $L = 78$, it finds 14,370,420 points in 6455 rows, against
14,370,422. In each case no row of the primary list has fewer points than the second method finds. The two extra primary
points lie in the $10^{-6}$ safety margin. On the $a$-list of H at $10^{-10}$, $L = 70$ (skew $N/\delta$ about
$5\cdot10^{21}$, beyond that of Theorem A) the two exact point sets agree (31,041 points). Negative control: with the
radius widened by $0.1$ percent the second method finds points that the primary list lacks, so the comparison detects a
missing shell of points. These checks are controls. The proof of completeness is the rounding argument above.

## 5. Proof of Theorem A

By Lemmas 3 to 5 it suffices to show that every pair in $S_0(L)$ and $S_1(L)$ is excluded by (i) or (ii).

$\epsilon = 10^{-8}$, $L = 66$: the eight targets times two phase classes give 16 joins over about $4.6\cdot 10^8$ lattice
points in total. Fourteen joins are empty. Two contain one exact pair each.
- H_T, $\kappa_0 = 0$: $d(p, Mp)/d_0 = 69.15 > 66$. Excluded by (ii). (Its error is $4.80\cdot10^{-9}$, so it is a true
  approximant, but every word for it has at least 70 letters.)
- U_euler, $\kappa_0 = 1$: joint error $1.05\cdot10^{-8} > 10^{-8}$ and $d(p, Mp)/d_0 = 66.24 > 66$. Excluded by (i) and (ii).

$\epsilon = 10^{-10}$, $L = 77$: all 16 joins are empty.

`verify.py` (Claims 3 and 4) recomputes all 32 joins, compares the counts with `certificate.json`, and evaluates (i) and
(ii) for every pair found. QED.

## 6. Theorem B

The words were found as follows. Each genuine pair from the scans (H_T at $L = 66$, all others at $L = 70$, see
`runs/scan_a.jsonl` and `runs/scan_c.jsonl`) defines the exact unitary $M(a,c,-\kappa_0)$. Only pairs that pass
condition (i) are true approximants. Their number at $L = 70$: H 20, T 20, R_phi 24, Ry_pi_4 28, H_T 33, U_euler 33,
X 0, Rz_pi_3 0 (before condition (i)). All 20 pairs for T fail (i) (error $1.06\cdot10^{-8}$). A beam search (`src/zw.py`, width 3000) peels generators from the left while it keeps the
3000 states with the smallest $d(p, Xp)$, and it stops when the rest lies in a table of all elements of length at most 12.
`verify.py` (Claim 5) does not trust the search. It multiplies the words out exactly, checks that they are reduced,
and bounds the error with mpmath interval arithmetic at 60 digits against the exact target formulas. A word with one
changed letter is a negative control and fails.

## 7. Hypotheses, scope and what stays open

- The bounds hold for every word, reduced or not, and for the error measure and target formulas of the pinned repository.
  They are stated for $\epsilon \le 10^{-8}$ and $\epsilon \le 10^{-10}$ exactly as in the problem.
- The exact minimal lengths stay open. At $10^{-8}$ the gap is $67 \le L^*_i \le$ (92, 90, 110, 93, 86, 88, 84, 83)
  for (H, T, X, Rz_pi_3, R_phi, Ry_pi_4, H_T, U_euler).
  At $10^{-10}$ it is $78 \le L^*_i \le$ (266, 113, 144, 110, 270, 278, 269, 256). For X the lower ends would be
  91 and 115 if the claim of #3917 holds.
- Search evidence beyond the certified levels (src/scan.py, not rechecked by verify.py because a single core would need
  hours): at $10^{-8}$ the six targets H, T, X, Rz_pi_3, R_phi, Ry_pi_4 have no exact pair at all up to $L = 68$, and
  X and Rz_pi_3 none up to $L = 70$. At $10^{-10}$ all joins are empty up to $L = 80$. These are search results only.
- The method stops being useful where genuine approximants become common. For H_T and U_euler that is near $L = 68$ at
  $10^{-8}$. Beyond that one needs the exact word length of each candidate, not only the displacement bound.

## 8. Closest earlier results and what is new

- Counting bound (problem statement): about 50 at $10^{-8}$ and about 63 at $10^{-10}$, worst case over targets.
  Theorem A gives per-target bounds 67 and 78 for each of the 8 named targets.
- Issue #3917 (2026-12-19, open, not yet reviewed when this was written) is the closest earlier result. It claims
  $L^*_X \ge 91$ at $10^{-8}$ and $L^*_X \ge 115$ at $10^{-10}$ (118 for even length), for X only, with rational
  certificates. It uses the same Galois-conjugate embedding and the same per-letter rate
  $\rho = e^{d_0/2} = 1.4675563$ as Lemma 3 (see the remark at Lemma 3). For X our bounds 67 and 78 are weaker. Its method
  exploits the special form of X (one real coordinate must be close to its maximum to squared tolerance), and it states
  that its bounds concern only X.
- KBS, arXiv:1310.4150, Sec. III: the proof of the exact-synthesis theorem bounds the Gauss complexity
  $G(u) = |u|^2 + |u^\bullet|^2$ by a factor $(3\phi^2/2)(1+\sqrt\tau)^2 \approx 12.5$ per $\mathcal{F}\mathcal{T}^k$ step, so
  $\log G$ is at most linear in circuit length. Lemma 3 is a statement of the same type for braid words, with the sharp
  rate $e^{d_0}$ per letter for $|g(a)|^2$ (from the hyperbolic geometry of the conjugate action). The rate itself is
  also in #3917, and Lemma 3 is an independent derivation of it, not the new ingredient.
- What is new here: (i) per-target lower bounds 67 at $10^{-8}$ and 78 at $10^{-10}$ for the seven targets H, T,
  Rz_pi_3, R_phi, Ry_pi_4, H_T, U_euler, (ii) the use of a complete certified enumeration with the exact join on the norm
  equation $|a|^2 + \tau|c|^2 = 1$ for Fibonacci braids, with the displacement bound on word length in place of a
  T-count, redone in full by `verify.py` for every target, and (iii) the five shorter words of Theorem B.
- The general method (reduce optimal approximate synthesis to enumerating integer points in a bounded region and check
  them exactly) is that of arXiv:2510.05816, Sec. 3.1, for Clifford+T circuits with minimum T-count. It is not new here.
- arXiv:2610.37552 (2026), Lemma 3.2: for two-qubit Fibonacci braids, the Galois conjugate grows at most like $C^L$ with
  $C = 2.8901$ (operator norm of the conjugate generators), which gives an exponential lower bound on nonzero leakage.
  It is the same Galois-conjugate idea, used for leakage and with a non-sharp constant. It gives no length bound for
  single-qubit targets.
- Accepted issues #2715 and #2734 give the best public words. Theorem B shortens five of them at $10^{-8}$:
  H 144 to 92, R_phi 139 to 86, Ry_pi_4 140 to 88, H_T 127 to 84, U_euler 129 to 83.
