# The single source sandpile avalanche ends at most 16 n^(3/2) rounds after its centre count

Put n grains on the origin of Z^2 and topple all unstable sites once per round. T(n) is the number of rounds, u_n(0) the number of topplings at the origin.

**Result.** For every n >= 1: u_n(0) <= T(n) <= u_n(0) + 16 n^(3/2), and u_n(0) <= (n+1) sqrt(n)/4. So T(n) <= 17 n^(3/2).
This is an upper bound T(n) = O(n^a) with a = 3/2 < 2, the third form of answer named in the question. The bound known before was O(n^2).
This is a partial result: parts (a) and (b) of the question are not decided.

**What stays open.** Part (a), T(n) - u_n(0) = o(n ln n), and part (b), T(n) - u_n(0) = O(n), are not decided. The exponent 3/2 is too large for both.
Claim 5 shows why: with at most 3 grains on all sites but one, a box of side about R can need order R^3 rounds. So a proof of (a) or (b) must use the pattern that the single source produces.
In the table of the proposal (3000 <= n <= 500000) the difference T(n) - u_n(0) lies between 0.03 n and 0.07 n. At n = 60000 we find 3248. So the bound is probably far from sharp for the single source.

## Claims

1. If R is the largest coordinate of a toppled site, all sites with |x_1|+|x_2| <= R topple, and 4(R+1)^2 <= n. Also u_n(0) <= (n+1) sqrt(n)/4.
2. The origin pauses for the first time after at most u_n(0) rounds. From then on every site holds at most 7 grains.
3. For any m sites in the box [-R,R]^2 there is an integer superharmonic function between 0 and 4(R+1) sqrt(m), strictly superharmonic at the m sites. So a configuration with at most 7 grains per site and m unstable sites topples each site at most 16(R+1) sqrt(m) times.
4. Every configuration with at most 7 grains per site in [-R,R]^2 stops within 32(R+1)(2R+1)^2 rounds. The same holds if only the sites of a subset of the box topple, for example a disc. Together with claims 1 and 2 this gives T(n) <= u_n(0) + 16 n^(3/2).
5. The order R^3 in claim 4 is optimal. For R = 3b there is a configuration with one site of 4 grains and at most 3 grains elsewhere that needs at least (16/27) R^3 rounds, and at least (8/9) R^2 times the number of topplings of its source.

All claims are proved for all sizes in `proof.md`. `verify.py` tests the inequalities on finite instances (all n <= 400 and nine larger n up to 60000, 66 point sets, 42 boxes and 84 subsets of boxes, slow configurations up to R = 15). A PASS line refers to these instances only.

## Reproduce

`python3 -I verify.py` (numpy and scipy, about 20 seconds on one core). Exit code 0 means that all checks passed. The output is in `check_output.txt`. Three negative controls must fail and do.

## Closest earlier results

- The draft LIMIT_PROOF.md in the repository ParkerGrootenhuis/sandpiles (unrefereed) treats an endless source. It notes that heights stay in 0..7, that the missing topplings are o(n) per site when the source stops, and that the remaining time is therefore o(n^2). It gives no exponent below 2. Its Lemma 3 bounds the settling time of a patch of radius K by O(K^4). Their patch is a disc in which only the sites of the disc topple. Claim 4 covers this case and gives O(K^3). Claim 5 shows that the order is sharp for boxes. Sharpness for discs is not claimed.
- The proposal proves T(n) <= u_n(0) + C n B_n with the burning time B_n, which gives O(n^2).
- Kominers and Kominers (arXiv:0807.4655) bound the rounds of parallel chip-firing on finite graphs with many chips. Their condition does not hold here. Bu, Choi and Xu (Arch. Math. 119, 2022) also bound the rounds, for more than 3|E|-|V| or fewer than |E| chips. We had no access to the full text and do not know the size of their bound. A bound of the form |V| d c (vertices, diameter, chips), as in Kominers and Kominers, would give order n^(5/2) here, which is weaker than n^(3/2). A smaller bound in that paper is not excluded.
- Kalinin and Shkolnikov (arXiv:1502.06284) use tropical polynomials with least action for a fixed set of points. Kalinin and Prieto (arXiv:1906.02802) expect degree of order sqrt(m) for m random points. New here is a proof for every finite set, uniform in m, and its use for the duration.
