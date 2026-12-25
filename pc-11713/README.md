# The nodal-loop recursion for the right isosceles triangle holds

**Result.** Let m > n ≥ 1, gcd(m,n) = 1, m+n odd. The number I(m,n) of closed nodal loops of sin(mx)sin(ny) − sin(nx)sin(my) inside the triangle
0 ≤ y ≤ x ≤ π equals F(n,(m−n−1)/2,0), where F is the integer recursion proposed in arXiv:1110.1521, Eq. (2.3). The answer to the question is
"proved", for every allowed pair. The proof is in `proof.md`.

**Idea.** The zero set is {f(x) = f(y)} for f = sin(mx)/sin(nx), a zigzag map to the circle with r = m−n laps. The turning points of f are coded by the
rotation s → −r+2ns mod 2r. Its Euclid algorithm removes laps of f, and three surgery lemmas say how many loops each removal costs.

## Claims

1. Turning data (Lemmas 7 to 9). f has r−1 turning points. The sign, the order of the sizes |f| and the number of poles in each lap are given by the
   residues of −r+2ns mod 2r.
2. Surgery lemmas for all circle valued zigzags (Lemmas 3 to 5): cancellation of a shortest inner lap, contraction of a shortest end lap, and
   shortening of all laps by one turn, each with the exact change of the loop number.
3. Theorem A. I(m,n) = Λ(m−n,n) depends on r = 2k+1 and n only, Λ(1,n) = Λ(r,1) = 0, and
   (S1) Λ(r,n) = Λ(r,n−r) + k² for 3 ≤ r < n,
   (S2) Λ(r,n) = Λ(r−2n,n) + n(n−1)/2 for r > 2n,
   (S3) Λ(r,n) = Λ(c,g) + (g−1)(g−2)/2 + (g−1)(c+1) + c + ((c−1)/2)² for n < r < 2n, with g = r−n, c = 2n−r.
4. F(n,k,l) = Λ(2k+1,n) + l(n−1)k for all n ≥ 1, k ≥ 0, l ≥ 0 with gcd(n,2k+1) = 1.
5. Main Theorem. I(m,n) = F(n,(m−n−1)/2,0) for all allowed (m,n).

All five are proved in `proof.md` for all parameters. `verify.py` tests each of them on finite ranges. The general statement
rests on the written proof, not on these finite tests. The proof has not yet been read by an outside expert.

## How to reproduce

`python3 -I verify.py` (Python 3 with numpy and scipy, one core, about 20 seconds). It prints one line for each claim. The saved output is `check_output.txt`.
Claim 5 is tested in two ways. The first is an exact count on the model zigzag Z(m−n,n), from the definition of the loop number (1002 pairs, m ≤ 70). It does not
use the surgery lemmas, but it uses the rotation code of Lemma 9, which claim 1 tests numerically against sin(mx)/sin(nx) for m ≤ 40. The second is contour tracing of
the mode itself on a grid (63 pairs, m ≤ 33, up to 81 loops). It uses nothing from the proof. Two negative controls must fail and do: a wrong end-lap rule, and the
recursion with l in place of l+1 in its last case.

## What was known, what is new

- arXiv:1110.1521 (Aronovitch, Band, Fajman, Gnutzmann) proposed the recursion from tables, checked it for 100,000 modes, and wrote "An obvious
  challenge is to prove this formula." This is the closest earlier result.
- arXiv:1404.5269 (Samajdar, Jain), Eq. (4.2), reports I(m+2n,n) − I(m,n) = (n²−n)/2 from data, with a heuristic argument. It is (S2) here.
- New: the proof for all allowed pairs, the surgery lemmas, the rotation code, and the meaning of the parameter l (claim 4).
- Not new: the absence of crossings in the zero set (Lemma 1 of arXiv:1110.1521), and the numerical confirmation of the recursion.

## What stays open

Nothing in the question as stated. Not treated: statistics of the loop number, other triangles, and an explicit formula without recursion.
