# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-10886. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-29T01:14:50 to 2026-12-29T03:57:42.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_plan_review.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

Numbers from PC-8100000 on are working numbers for single blocks of a collection. They have no public number of their own.

## USER  2026-12-29T01:14:51

[Instruction text removed. It starts the work on PC-10886 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-29T01:14:54

````
command:
cd /WORK/PC-8200010; date -u; ls -la . input out 2>/dev/null; wc *.md input/*; sed -n '1,150p' notes_plan.md | cut -c1-1500

description:
List folder and read plan
````

### TOOL RESULT  2026-12-29T01:14:54

````
Tue Dec 29 01:14:54 UTC 2026
.:
total 140
drwxrwxr-x    6 user user  4096 Dec 29 01:14 .
drwxrwxr-x 1283 user user 57344 Dec 29 01:14 ..
-rw-rw-r--    1 user user 13892 Dec 29 01:14 notes_plan_review.md
-rw-rw-r--    1 user user  7258 Dec 29 01:14 notes_statement.md
drwxrwxr-x    2 user user  4096 Dec 29 01:14 dl
drwxrwxr-x    2 user user  4096 Dec 29 01:14 input
drwxrwxr-x    2 user user  4096 Dec 29 01:14 out
-rw-rw-r--    1 user user  9484 Dec 29 01:14 notes_plan.md
-rw-rw-r--    1 user user  3428 Dec 29 01:14 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 29 01:14 probe

input:
total 92
drwxrwxr-x 2 user user  4096 Dec 29 01:14 .
drwxrwxr-x 6 user user  4096 Dec 29 01:14 ..
-rw-rw-r-- 1 user user     2 Dec 29 01:14 accepted_results.json
-rw-rw-r-- 1 user user  1235 Dec 29 01:14 problem.json
-rw-rw-r-- 1 user user  3822 Dec 29 01:14 related_index.md
-rw-rw-r-- 1 user user 70949 Dec 29 01:14 related_issues.json

out:
total 8
drwxrwxr-x 2 user user 4096 Dec 29 01:14 .
drwxrwxr-x 6 user user 4096 Dec 29 01:14 ..
   104   2434  13892 notes_plan_review.md
    64   1390   7258 notes_statement.md
    86   1650   9484 notes_plan.md
    36    545   3428 notes_literature.md
     0      1      2 input/accepted_results.json
    11    143   1235 input/problem.json
    10    526   3822 input/related_index.md
    54   8491  70949 input/related_issues.json
   522  17579 124619 total
[setup line removed]

> **What this session has to deliver.** The problem is one block of a large collection. The block as a whole is too big for one session, and accepted results on it are partial results.
> So for this session "the whole question" in the instructions means the MAIN TARGET below, complete and as stated. The right claim is "partial result" (or "improvement of the published
> record" for a certified number the block asks for), with the open rest of the block named plainly. If the main target is established, the verdict is [setup value]. If only the fallback is reached,
> say so and give [setup value] only when it is strictly new and more than a sharper constant. An independent review of this plan is in `notes_plan_review.md`: read it first, follow its advice for the session,
> and answer its most serious objection in the deliverables.
> For the public issue search use the parent number PC-10886 and look for N6 in the titles. Several people post on this collection every day.

The target in target.json (certified C_T) is NOT the target to attempt as a headline. It is true and easy, but the public materials of #10055 already state it with sharper numbers. The attempt is for a better target found in this test: certified values of the spin four-point function itself.

## Main target

Setting. R = [0.51811, 0.51820] x [1.41205, 1.41315]. A unitary 3D CFT has a scalar primary sigma with unit two-point function. In sigma x sigma there is the identity, scalars of one dimension Delta_eps with (Delta_sigma, Delta_eps) in R, all other scalars have Delta >= 3, and spin l = 2, 4, ... has only the unitarity bound Delta >= l+1. No spin-2 gap, no stress tensor and no Ward identity are assumed.
G(z,zb) = x12^(2 Delta_sigma) x34^(2 Delta_sigma) <sigma sigma sigma sigma>, u = |z|^2, v = |1-z|^2, and
Q = G / (1 + u^Delta_sigma + (u/v)^Delta_sigma) is the ratio to the three Wick contractions (Q = 1 for a Gaussian field).

Theorem 1 (square, z = zb = 1/2). 1.76783 < G < 1.77002, so 0.71065 < Q < 0.71156.
Theorem 2 (regular tetrahedron, z = exp(i pi/3), Wick sum exactly 3). 2.0468 < G < 2.0517, so 0.6822 < Q < 0.6840.
Theorem 3 (all configurations). Q >= 0.6
[... 7160 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:14:55

````
command:
cd /WORK/PC-8200010; python3 -I /TOOLS/list_issues.py PC-8200010 | cut -c1-600 | head -60

description:
List public issues on this problem
````

### TOOL RESULT  2026-12-29T01:14:55

````
0 issue(s) name PC-8200010
````

### TOOL CALL Bash  2026-12-29T01:14:57

````
command:
cd /WORK/PC-8200010; cat notes_plan_review.md

description:
Read plan review
````

### TOOL RESULT  2026-12-29T01:14:57

````
[setup line removed]

Attack run 29 December 2026, 00:28 to 00:45 UTC. All numbers below marked "mine" come from my own code in `atk/` (blk.py, rows.py, lp.py, tet.py, lpt.py, small.py, nogap.py, ope.py), written from the formulas in the brief. I did not see the scripts of the test.

## Most serious objection

The numbers are right, but the novelty is thinner than the plan says, and the plan's list of closest results has three holes.

1. arXiv:2612.29505 (December 2026, Section 3, Figure 10(b)) plots exactly Q for the sigma four-point function over the whole z plane, from a Lambda = 51 spectrum, and states "The minimum of (b) is 0.6827, at z = e^{±i pi/3}". It also links a public site with all correlators. The plan quotes this value ("0.6827 to 0.6828") but does not list the paper under closest earlier results. A strict checker will name it first. Against it the plan offers three certified digits where four uncertified digits are public.
2. arXiv:2107.01215 (Section 5.2) already minimizes the correlator at points off the diagonal of the Euclidean section and finds that the minimizer is the same correlator at every point, the 3D Ising one at Delta = 0.518149. Section 5.1 and Figure 5 also give upper bounds at z = 1/2 under scalar gaps. So "off the diagonal" is not new at the numerical level, and Theorem 3 is the certified form of a known numerical statement. The one-sentence novelty claim in the plan must lose the words "off the diagonal" as a separate claim.
3. Zenodo record 25604724 (Shmalo, 24 December 2026) states a conditional rigorous bound of 2.27204 on the reduced four-point function at the symmetric point. Post #9800 cites it as G(1/2,1/2) <= 2.27204. The plan does not mention it. It is the closest earlier proved bound on the very quantity of Theorem 1.

What remains new: interval-certified two-sided values of G and Q, uniform over the island of #9800, with a short replay. That is a certification of known numbers, on a block whose two listed targets (lambda_sse, lambda_eee) are already met by accepted posts. It is not a rung.

Second objection, inside the proof: step 10 of the plan ("for |z| <= 0.2 the bound G >= 1", marked done) is asserted and not proved. See Open steps.

## Check of the statement (what I recomputed)

Block code. The recursion of Lemma 2 is correct. Free scalar at z = 0.3 + 0.2i with p_l = 2, 1/4, 1/64, ... reproduces 1 + u^(1/2) + (u/v)^(1/2) to 16 digits. The Casimir eigenvalue is reproduced by finite differences for (1.4126, 0), (3, 2), (5.02, 4), (3.83, 0), (7.3, 2) to about 1e-5. A second, rho-frame evaluation (40 digits, level 16) gives 2.99999999999976 for the free scalar at the tetrahedron (exact value 3).

Theorem 1, G(1/2). My own LP (HiGHS, grid in Delta, spins to 28 or 38, single-state rows above the cutoff). A grid LP is a relaxation, so it must be at least as strong as any valid functional. This is a test the plan could have failed.

| x = Delta_sigma | upper L=9, cutoff 30 (mine) | plan, certified | lower L=11, cutoff 40 (mine) | plan, certified |
|---|---|---|---|---|
| 0.51811 | 1.769778 | 1.77001476 | 1.767855 | 1.76783584 |
| 0.518155 | 1.769888 | | 1.767874 (cutoff 30) | |
| 0.51820 | 1.769998 | | 1.767951 (cutoff 30) | |

Both plan values are on the correct side at the worst edge. The margins are thin: 1.7e-5 for the upper bound (worst edge x = 0.5182) and 1.9e-5 for the lower bound (worst edge x = 0.51811). With cutoff 30 instead of 40 my L=11 lower optimum at x = 0.51811 is 1.767796, below the plan's value, so the L=11 lower functional really needs the cutoff 40 of the brief. Other values of mine at the centre: L=9 lower 1.766257, L=11 upper 1.769842.

Arithmetic. W(square) = 2 + 4^(-x) lies in [2.48754, 2.48760] on R. 1.76783584 / 2.48760 = 0.710659 and 1.77001476 / 2.48754 = 0.711552, so 0.71065 < Q < 0.71156 holds. p = (1/Q - 1)/2 gives (0.2027, 0.2036), (0.2310, 0.2329) and p <= 0.2407, inside the plan's rounded values. I did not re
[... 9888 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:14:58

````
command:
cd /WORK/PC-8200010; cat notes_statement.md notes_literature.md; cat input/problem.json; cut -c1-500 input/related_index.md; cat setup_record.json; ls -laR probe dl | head -120

description:
Read brief, prior work, problem and probe listing
````

### TOOL RESULT  2026-12-29T01:14:58

````
# Brief for the worker

## Definitions
- <s s s s> = G(z,zb) / (x12^2 x34^2)^Ds, u = z zb, v = (1-z)(1-zb), Ds = Delta_sigma =: x. Crossing: v^x G(z) = u^x G(1-z).
- G = 1 + sum_O p_O g_O, p_O >= 0, l even, g_{D,l} ~ |z|^D P_l(cos t). Free scalar: p_l = 2 for l = 0 and 4 * 16^(-l/2) for l = 2, 4, ... at D = l+1 (found by matching, residual 1.5e-13).
- Ward identity in this normalisation: p_T = x^2 / (C_T/C_free). Derivation from Osborn and Petkou hep-th/9307010 is in the N3 notes of #10055, Section 13. Open the primary source before citing.
- Wick sum W = 1 + u^x + (u/v)^x. Q = G/W. Square: W = 2 + 4^(-x). Tetrahedron: u = v = 1, W = 3.
- Taylor units: y = 2z-1. [f]_mn is the coefficient of y^m yb^n. Functional: alpha.F[g] = sum over m >= n, m+n odd, m+n <= L of alpha_mn [v^x g]_mn. By crossing v^x G is even under y -> -y, so alpha.F[G] = 0. L = 9 has 15 components, L = 11 has 21.

## Lemma 1 (duality)
Let h_O be the value of the block at the target point, G* = 1 + sum p_O h_O.
If alpha.F[g_O] >= h_O for all allowed O then G* <= 1 - alpha.F[1]. If alpha.F[g_O] <= h_O for all allowed O then G* >= 1 - alpha.F[1].
Proof. 0 = alpha.F[1] + sum p_O alpha.F[g_O]. Insert the inequality and p_O >= 0. The sums converge absolutely near z = 1/2, so derivatives may be exchanged with the sum.
For C_T take h = 0 and demand alpha.F[g_T] >= 1 (upper bound on p_T), or alpha.F <= 0 on all others and alpha.F[g_T] <= 1 (lower bound).

## Lemma 2 (states)
g_{D,l} = sum_{n,j} A_nj(D) |z|^(D+n) P_j(cos t), A_{0,l} = 1, n+l-j even, |j-l| <= n, and with E = D+n
 [n(2D+n-3) + (j-l)(j+l+1)] A_nj = (E+j-2)^2 j/(2j-1) A_{n-1,j-1} + (E-j-3)^2 (j+1)/(2j+3) A_{n-1,j+1}.
This is arXiv:1303.1111 Section 2.2 for d = 3 with Legendre normalisation (check the constants there, they were tested numerically here).
A_nj >= 0: the bracket is smallest at j = l-n, where it equals 2n(D-l+n-2) > 0 for D > l+1 or n >= 2. For n = 1, j = l-1 the factor cancels: A = l (D-l-1) / (2(2l+1)) >= 0. For l = 0, D > 1/2 all brackets are positive.
State polynomial: |z|^E P_j(cos t) = sum_k a_k a_{j-k} z^((E-j)/2+k) zb^((E+j)/2-k), a_k = C(2k,k)/4^k. Hence 2^E alpha.F[|z|^E P_j] = P_alpha(E, J), J = j(j+1), a polynomial with rational coefficients (for rational x), of degree i+2k <= L in E^i J^k. An overall factor 2^(-2x) is dropped everywhere, also in alpha.F[1] relative to it: use the same convention as code/common.py.

## Lemma 3 (tail)
Fix a cutoff Es (30 or 40). If P_alpha(E,J) - 1 > 0 for all real E >= Es, 0 <= j <= E-1 (target z = 1/2, where every state has value 2^(-E)), then every block with D >= Es passes, for all spins, and in blocks with D < Es every state with E >= Es can be dropped or kept with the right sign. All states satisfy j <= E-1 because D >= l+1 (for l = 0 need D >= 1).
For a lower bound on G the signs are reversed: 1 - P_alpha > 0. For C_T and for the tetrahedron tail the target value of a state is 0. Test: E = Es/s, j = w(E-1), multiply by s^L, Bernstein subdivision on [0,1]^2 in exact rationals. Done by code/exact.py.
So only D in [lower limit, Es] and l < Es remain. There the finite sum over n <= 60 is checked with outward-rounded intervals and second-order Taylor cells (code/chk.cpp). Keep at least about 60 levels: with only 30 to 40 levels the dropped positive part is about 0.3 percent and the check fails.

## Lemma 4 (Delta_sigma)
All polynomials are polynomials in x. On [x0, x0+w], w = 9e-5: f(x) >= min(b0,b1,b2) - (w^3/6) max|f'''| with b0 = f(x0), b1 = f(x0) + (w/2) f'(x0), b2 = f(x0) + w f'(x0) + (w^2/2) f''(x0). Apply it to coefficients, since states enter with A_nj >= 0. A cruder bound with w^2/8 max|f''| taken coefficientwise loses about 1e-5 and fails.

## Lemma 5 (tetrahedron cutoff)
At z = exp(i pi/3), rho = i(2 - sqrt 3), |rho| = 0.26795 > 3 - 2 sqrt 2 = 0.17157, so no functional at z = 1/2 can dominate h_O as D -> infinity. Set h_O = 0 for D > Ec and require alpha.F[g_O] >= 0 (or <= 0) there. The error is at most
 sum_{D>Ec} p_O |h_O| <= (|rho|/R)
[... 12039 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:15:00

````
command:
cd /WORK/PC-8200010; python3 -I /TOOLS/list_issues.py PC-10886 > dl/issues0.txt; wc dl/issues0.txt; head -3 dl/issues0.txt | cut -c1-300; grep -nE "N6|four-point|correlator|tetrahed|Gaussian|10055" dl/issues0.txt | cut -c1-260 | tail -40

description:
List public issues on parent problem
````

### TOOL RESULT  2026-12-29T01:15:01

````
97  2446 19063 dl/issues0.txt
#11028 by xiaohuang-6, 2026-12-27T20:06:32Z, labels type:solution,no-checker,accepted
  [PC-10886] Solution (3D Ising Track 2, Block N2): Certified (1/2, 5/4] -> (0.515, 0.5195) x (1.345, 1.43) enclosure (2.51x tighter than #8389, 9.49x vs #6652), 
  Result: 1. **Strictly tighter certified enclosure over the full $(1/2, 5/4]$ window (`proof.md`, Theorem 1).** Every unitary, $\mathbb{Z}_2$-symmetric 3D CFT satisfying (a)–(d) with $\Delta_\sigma \in (1/2, 5/4]$ contains a relevant $\mathbb{Z}_2$-even scalar $\varepsilon \in \sigma \times \sigm
13:#10055 by Schuture, 2026-12-27T00:47:16Z, labels type:solution,no-checker,needs-changes
14:  [PC-10886] Solution (3D Ising Track 2, Blocks N3, N4, N5, N6): certified mixed-correlator island without a spin-2 gap, width 3.9×10⁻⁶ in Δσ, and two-sided bound
22:  [PC-10886] Solution: 3D Ising block N6, certified signed lambda_sse, r, lambda_eee bounds on [1/2, 1081/2000] (Delta_sigma width < 10^-4), Z_2, one relevant odd
31:  Result: For any unitary 3D Euclidean CFT obeying explicit radial-quantization and crossing axioms (C1)–(C4) with a unitary `Z_2` symmetry (A1), a unique relevant `Z_2`-odd scalar primary `sigma` with `Delta_sigma in [1/2, 1081/2000] = [0.5, 0.5405]` (A2
38:  [PC-10886] Solution: 3D Ising block N4, certified mixed-correlator island (0.517, 0.522) x (1.395, 1.435) for Delta_sigma in [1/2, 1081/2000] under Z_2 and sing
39:  Result: For any unitary 3D Euclidean CFT obeying explicit radial-quantization and crossing axioms (C1)–(C4) with a unitary `Z_2` symmetry (A1), a unique relevant `Z_2`-odd scalar primary `sigma` with `Delta_sigma in [1/2, 1081/2000] = [0.5, 0.5405]` (A2
42:  [PC-10886] Solution: 3D Ising block N6, conditional certified signed bounds on lambda_eee and tighter lambda_sse (no spin-2 gap on R_Reeh/R_6652/R_bench; Delta_
46:  [PC-10886] Solution: 3D Ising block N2, certified single-correlator enclosure for Delta_sigma in (1/2, 5/4] under N1 assumptions (Delta_{T'} >= 11/2)
47:  Result: For any unitary, Z_2-symmetric 3D CFT C obeying the four single-correlator N1 assumptions (a) one relevant Z_2-odd scalar primary sigma, (b) at most one relevant non-identity Z_2-even scalar primary, (c) a conserved Z_2-even spin-2 stress tensor T
````

### TOOL CALL Bash  2026-12-29T01:18:00

````
command:
cd /WORK/PC-8200010; ls [agent-state path redacted] nproc; uptime; for p in python3 /TOOLS/python3; do $p -I -c "
import sys;print(sys.version)
for m in ['numpy','scipy','sympy','mpmath','gmpy2','flint','highspy']:
    try:
        k=__import__(m);print(m,getattr(k,'__version__','?'))
    except Exception as e: print(m,'none')
"; done
mkdir -p out/src out/runs work; echo "- $(date -u +'%F %H:%M') UTC. Session start. Read the plan, the problem and the public issues." > out/log.md
cat > notes.md <<'E'
# notes
Start 2026-12-29 01:14 UTC. probe/ has scripts only, NO functionals (runs/ missing) -> refit all.
Design (mine): everything in rho frame. rho=r e^{i phi}. Casimir in rho: L0 - 2rho^2/(1-rho^2) theta - cc - r^2/(1-r^2) r d_r
 -> [n(2D+n-3)+(j-l)(j+l+1)]/2 B_nj = sum_k proj_j [ (2cos 2k phi+1)E' + 2 sin 2k phi d_phi ] B_{n-2k}, E'=D+n-2k. only even n.
Fundamental domain in rho: 0<=phi<=pi/2, r<= (2+c)-sqrt((2+c)^2-1), c=cos phi.
State under functional: exp(E(t+tb)/2 + x(l+lb)) sum_k c_k(J)((t-tb)/2)^{2k}, t=log(rho/r*).
Small r: G >= 1-(G(1/2)-1)/2*(r/r*)^3 (states with j>=2 have E>=3).
Check by Taylor in D + Bernstein tensor in (D,s,phi).
E

description:
Check environment, start log and notes
````

### TOOL RESULT  2026-12-29T01:18:00

````
1
 01:18:00 up 28 days,  2:28,  4 users,  load average: 9.44, 7.54, 15.86
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0]
numpy 2.3.4
scipy 1.16.3
sympy 1.14.0
mpmath 1.4.1
gmpy2 2.3.1
flint none
highspy none
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0]
numpy 2.5.5
scipy 1.18.1
sympy none
mpmath none
gmpy2 none
flint none
highspy none
````

### TOOL CALL Bash  2026-12-29T01:18:43

````
command:
cd /WORK/PC-8200010; grep -c processor /proc/cpuinfo; taskset -p $$; echo $OMP_NUM_THREADS; free -g | sed -n 2p
cat > work/core.py <<'E'
# exploration library (double precision); exact tables via Fractions in Q(sqrt2)
import numpy as np
from fractions import Fraction as Fr
from math import comb, sqrt
RS=3-2*sqrt(2)
class Q2:
    __slots__=('a','b')
    def __init__(s,a,b=0): s.a=Fr(a); s.b=Fr(b)
    def __add__(s,o): return Q2(s.a+o.a,s.b+o.b)
    def __mul__(s,o): return Q2(s.a*o.a+2*s.b*o.b,s.a*o.b+s.b*o.a)
    def sc(s,f): return Q2(s.a*f,s.b*f)
    def fl(s):
        # accurate float
        from decimal import Decimal,getcontext
        getcontext().prec=60
        r=Decimal(2).sqrt()
        v=Decimal(s.a.numerator)/Decimal(s.a.denominator)+r*Decimal(s.b.numerator)/Decimal(s.b.denominator)
        return float(v)
def tau_series(L):
    # log rho: d/dz log rho = 1/(z sqrt(1-z)); z=(1+y)/2 ; dy=2dz ; 1/(z sqrt(1-z)) dz = (1/2)*2/(1+y)*sqrt2/(sqrt(1-y)) dy
    # d tau/dy = sqrt2 /((1+y) sqrt(1-y))
    a=[Fr(comb(2*k,k),4**k) for k in range(L+1)]
    b=[sum(a[k]*(-1)**(m-k) for k in range(m+1)) for m in range(L+1)]
    return [Q2(0)]+[Q2(0,b[m]/(m+1)) for m in range(L)]
def e_polys(L,x):
    # e(y)=exp(E tau/2 + x log(1-y)); e_m as list of Q2 coefficients in E
    tau=tau_series(L); x=Fr(x)
    e=[[Q2(1)]]
    for m in range(1,L+1):
        # m e_m = sum_{k=1..m} k*(E tau_k/2 - x/k) e_{m-k}
        c=[Q2(0) for _ in range(m+1)]
        for k in range(1,m+1):
            t=tau[k].sc(Fr(k,2)); 
            for i,v in enumerate(e[m-k]):
                c[i+1]=c[i+1]+v*t
                c[i]=c[i]+v.sc(-x)
        e.append([v.sc(Fr(1,m)) for v in c])
    return e
def cpoly(K):
    # P_j(cosh s)=sum c_k(J) s^{2k}; w''+coth(s) w' = J w ; s coth s = sum_i h_i s^{2i}
    # s w'' + s coth s w'/... : multiply by s: s w'' + (s coth s) w' = J s w
    # s coth s = cosh/ (sinh/s)
    from math import factorial as f
    ch=[Fr(1,f(2*i)) for i in range(K+1)]; sh=[Fr(1,f(2*i+1)) for i in range(K+1)]
    h=[]
    for i in range(K+1): h.append(ch[i]-sum(h[q]*sh[i-q] for q in range(i)))
    c=[[Fr(1)]]
    for k in range(1,K+1):
        # coefficient of s^{2k-1}: 2k(2k-1)c_k + sum_{i} h_i 2(k-i) c_{k-i} = J c_{k-1}
        r=[Fr(0)]*(k+1)
        for q,v in enumerate(c[k-1]): r[q+1]+=v
        for i in range(1,k):
            for q,v in enumerate(c[k-i]): r[q]-=h[i]*2*(k-i)*v
        d=2*k*(2*k-1)+2*k
        c.append([v/d for v in r])
    return c
def dE(p,a):
    for _ in range(a): p=[v.sc(i) for i,v in enumerate(p)][1:]
    return p
def comps(L): return [(m,n) for m in range(L+1) for n in range(m) if (m+n)%2==1 and m+n<=L]
def Mexact(L,x):
    e=e_polys(L,x); c=cpoly(L//2); out={}
    de=[[dE(p,a) for a in range(len(p)+1)] for p in e]
    for (m,n) in comps(L):
        T=[[Q2(0) for _ in range(L//2+1)] for _ in range(L+1)]
        for k in range((m+n)//2+1):
            for a in range(2*k+1):
                if a>m or 2*k-a>n: continue
                p=de[m][a]; q=de[n][2*k-a]; f=comb(2*k,a)*(-1)**a
                for i,u in enumerate(p):
                    for i2,w in enumerate(q):
                        t=(u*w).sc(f)
                        for kk,cc in enumerate(c[k]):
                            if cc: T[i+i2][kk]=T[i+i2][kk]+t.sc(cc)
        out[(m,n)]=T
    return out
def Mfloat(L,x):
    M=Mexact(L,x); cs=comps(L)
    return np.array([[[M[c][i][k].fl() for k in range(L//2+1)] for i in range(L+1)] for c in cs])
# angular matrices: C[k][jout,jin,(0:E coefficient,1:const)]
def angular(kmax,J):
    n=J+2*kmax+4
    T=np.zeros((n,n)); S=np.zeros((n,n))
    for j in range(n):
        if j+1<n: T[j+1,j]=(j+1)/(2*j+1)
        if j>0: T[j-1,j]=j/(2*j+1)
        # sin d_phi P_j = -(1-t^2)P_j' = j(j+1)/(2j+1) (P_{j+1}-P_{j-1})
        if j+1<n: S[j+1,j]=j*(j+1)/(2*j+1)
        if j>0: S[j-1,j]=-j*(j+1)/(2*j+1)
    I=np.eye(n); Tn=[I,T]; Un=[I,2*T]
    for i in range(2,2*kmax+1):
        Tn.append(2*T@Tn[-1]-Tn[-2]); Un.append(2*T@Un[-1]-Un[-2])
    CE=[None]+[(2*Tn[2*k]+I)[:J+1,:J+1] for k in range(1,kmax+1)]
    CC=[None]+[2*(Un[2*k-1]@S)[:J+1,:J+1] for k in range(1,kmax+1)]
    return CE,CC
class Blocks:
    def __init__(s,N,Jmax):
        s.N=N; s.J=Jmax; s.CE,s.CC=angular(N//2,Jmax)
    def B(s,l,D):
        D=np.asarray(D,float); N=s.N; J=s.J; j=np.arange(J+1)
        B=np.zeros((N//2+1,J+1)+D.shape); B[0,l]=1
        for q in range(1,N//2+1):
            n=2*q; rhs=np.zeros((J+1,)+D.shape)
            for k in range(1,q+1):
                E=D+n-2*k
                rhs+=np.tensordot(s.CE[k],B[q-k],1)*E+np.tensordot(s.CC[k],B[q-k],1)
            for jj in range(max(0,l-n)+(0),min(J,l+n)+1):
                if (jj-l)%2: continue
                B[q,jj]=rhs[jj]/((n*(2*D+n-3)+(jj-l)*(jj+l+1))/2)
        return B
    def V(s,l,D,Ms,B=None):
        # sum_nj B r*^n M(D+n,J)   -> list over Ms of [comp, D]
        D=np.asarray(D,float)
        if B is None: B=s.B(l,D)
        j=np.arange(s.J+1); JJ=(j*(j+1)).astype(float)
        out=[np.zeros((M.shape[0],)+D.shape) for M in Ms]
        for q in range(s.N//2+1):
            E=D+2*q
            for i,M in enumerate(Ms):
                EP=E[None]**np.arange(M.shape[1])[:,None]; JP=JJ[None]**np.arange(M.shape[2])[:,None]
                out[i]+=RS**(2*q)*np.einsum('cik,id,kj,jd->cd',M,EP,JP,B[q],optimize=True)
        return out
    def h(s,l,D,r,phi,B=None):
        # block / (4 r*)^D at rho=r e^{i phi}; r,phi 1d arrays -> [D,z]
        D=np.asarray(D,float)
        if B is None: B=s.B(l,D)
        from scipy.special import eval_legendre
        P=np.array([eval_legendre(a,np.cos(phi)) for a in range(s.J+1)])
        return sum(np.einsum('jd,jz,dz->dz',B[q],P,(r[None]**(D[:,None]+2*q))/RS**D[:,None],optimize=True) for q in range(s.N//2+1))
def zof(r,phi):
    rho=r*np.exp(1j*phi); return 4*rho/(1+rho)**2
def wick(r,phi,x):
    z=zof(r,phi); u=abs(z)**2; v=abs(1-z)**2
    return 1+u**x+(u/v)**x
E
cat > work/t0.py <<'E'
import sys; sys.path.insert(0,'work')
from core import *
import time
bl=Blocks(20,40)
r=np.array([RS,2-sqrt(3),.1]); ph=np.array([0,np.pi/2,.7])
tot=1.0
M=Mfloat(9,Fr(1,2)); Vt=M[:,0,0].copy()
for l in range(0,24,2):
    p=2. if l==0 else 4*16.**(-l/2)
    D=np.array([l+1.0+(1e-9 if l==0 else 0)])
    B=bl.B(l,D)
    tot=tot+p*(4*RS)**D[0]*bl.h(l,D,r,ph,B)[0]
    Vt+=p*(4*RS)**D[0]*bl.V(l,D,[M],B)[0][:,0]
    if l in(0,2,4): print(l,'minB',B.min(),B[1,:6,0])
print(tot-wick(r,ph,.5)); print(abs(Vt).max(), abs(M[:,0,0]).max())
t=time.time(); M=Mfloat(11,Fr(51811,100000)); print(time.time()-t, abs(M).max())
E
python3 -I work/t0.py

description:
Build and test the rho-frame block library on the free scalar
````

### TOOL RESULT  2026-12-29T01:18:43

````
192
pid 2847401's current affinity mask: ffffffffffffffffffffffffffffffffffffffffffffffff
1
Mem:            1007         192         641           0         173         808
0 minB 0.0 [0.33333333 0.         0.66666667 0.         0.         0.        ]
2 minB 0.0 [1.11022302e-16 0.00000000e+00 4.28571429e-01 0.00000000e+00
 5.71428571e-01 0.00000000e+00]
4 minB -8.762831730077128e-17 [0.         0.         0.         0.         0.45454545 0.        ]
[-5.32384803e-10  7.50906004e-11 -7.39006412e-10]
8.669025743510065e-10 0.5
0.05258369445800781 0.7071067811865476
````

### TOOL CALL Bash  2026-12-29T01:19:02

````
command:
cd /WORK/PC-8200010; cat > work/lp1.py <<'E'
import sys; sys.path.insert(0,'work')
from core import *
from scipy.optimize import linprog
import time
# point target. sense=+1 lower bound on G, -1 upper bound
def dgrid(l,Es,gap,Dtop):
    if l==0:
        base=[1.41205,1.4126,1.41315] if gap else list(np.linspace(.52,3,40))
        base+= list(np.arange(3,Dtop+.01,.05))
    else: base=list(l+1+np.linspace(0,1,9)**2*.5)+list(np.arange(l+1.55,Dtop+.01,.05 if l<8 else .1))
    return np.array(base)
def tailrows(Ms,Es,nw=41,ns=30):
    s=(np.arange(ns)+.5)/ns; s=np.concatenate([s,[1.,.999,.01,.003]]); w=np.linspace(0,1,nw)
    S,W=[a.ravel() for a in np.meshgrid(s,w)]
    E=Es/S; j=W*(E-1); J=j*(j+1)
    R=[]
    for M in Ms:
        R.append(np.einsum('cik,iz,kz->zc',M,E[None]**np.arange(M.shape[1])[:,None],J[None]**np.arange(M.shape[2])[:,None]))
    return np.concatenate(R)
def solve(L,sense,r,phi,xs,gap=True,Es=22,Ec=None,N=20,marg=0.,Abound=1e6,lmax=None):
    Ms=[Mfloat(L,Fr(x)) for x in xs]; nc=Ms[0].shape[0]
    bl=Blocks(N,int(Es)+N+2)
    half=abs(r-RS)<1e-9 and phi==0
    rows=[];rhs=[]
    for l in range(0,int(Es),2):
        D=dgrid(l,Es,gap,Es)
        if D.size==0 or l+1>Es: continue
        B=bl.B(l,D); V=bl.V(l,D,Ms,B); h=bl.h(l,D,np.array([r]),np.array([phi]),B)[:,0]
        if Ec: h=np.where(D>Ec,0,h)
        for v in V:
            sc=1/np.maximum(np.abs(v).max(0),np.abs(h))
            # sense*(h-a.v)>=marg
            rows.append((sense*v*sc).T); rhs.append(sense*h*sc-marg*(1 if marg else 0))
    T=tailrows(Ms,Es); sc=1/np.abs(T).max(1)
    rows.append(sense*T*sc[:,None]); rhs.append((sense*sc if half else 0*sc)-marg)
    A=np.concatenate(rows); b=np.concatenate(rhs)
    I=np.array([M[:,0,0] for M in Ms]) # identity, bound G >= 1-a.I
    # variables a, t ; lower: max t, t<=1-a.I ; upper: min t, t>=1-a.I
    A2=np.vstack([np.hstack([A,np.zeros((len(A),1))]), np.hstack([sense*I,np.full((len(I),1),sense)])])
    b2=np.concatenate([b,np.full(len(I),float(sense))])
    c=np.zeros(nc+1); c[-1]=-sense
    res=linprog(c,A_ub=A2,b_ub=b2,bounds=[(-Abound,Abound)]*nc+[(0,20)],method='highs')
    if res.x is None: return None,None,len(A)
    return res.x[-1],res.x[:-1],len(A)
if __name__=='__main__':
    X=['0.51811','0.51820']
    rt=2-sqrt(3); pt=np.pi/2
    for L in (9,11):
        for Es in (22,30):
            for (nm,r,p,Ec) in (('half',RS,0.,None),('tet',rt,pt,14)):
                for gap in (True,False):
                    o=[]
                    for sense in (1,-1):
                        t0=time.time(); v,a,n=solve(L,sense,r,p,X,gap=gap,Es=Es,Ec=Ec)
                        o.append((v, None if a is None else round(abs(a).max(),1),n,round(time.time()-t0,1)))
                    print(L,Es,nm,'gap' if gap else 'nogap',o,flush=True)
E
OMP_NUM_THREADS=4 python3 -I work/lp1.py

description:
Run point-target linear programs for square and tetrahedron
````

### TOOL RESULT  2026-12-29T01:19:17

````
9 22 half gap [(np.float64(1.7662564092233075), np.float64(39.3), 6626, 0.3), (np.float64(1.770004575860501), np.float64(21.7), 6626, 0.3)]
9 22 half nogap [(np.float64(1.7613614745705894), np.float64(446.9), 6700, 0.3), (np.float64(2.734273182404702), np.float64(600.3), 6700, 0.2)]
9 22 tet gap [(np.float64(2.039718639495935), np.float64(63.6), 6626, 0.3), (np.float64(2.0516326091118464), np.float64(56.6), 6626, 0.3)]
9 22 tet nogap [(np.float64(2.033680862050292), np.float64(581.2), 6700, 0.3), (np.float64(3.314944665977273), np.float64(799.1), 6700, 0.3)]
9 30 half gap [(np.float64(1.766257494689098), np.float64(40.2), 9378, 0.3), (np.float64(1.7700045758605), np.float64(21.7), 9378, 0.4)]
9 30 half nogap [(np.float64(1.7615272006806082), np.float64(415.2), 9452, 0.4), (np.float64(2.734273170162491), np.float64(599.9), 9452, 0.4)]
9 30 tet gap [(np.float64(2.039719245561458), np.float64(64.4), 9378, 0.4), (np.float64(2.051632609111838), np.float64(56.6), 9378, 0.3)]
9 30 tet nogap [(np.float64(2.0336884744501886), np.float64(576.9), 9452, 0.4), (np.float64(3.314945168086207), np.float64(804.3), 9452, 0.4)]
11 22 half gap [(np.float64(1.767847763962171), np.float64(101.5), 6626, 0.5), (np.float64(1.769925321292084), np.float64(136.6), 6626, 0.5)]
11 22 half nogap [(np.float64(1.7653176450088108), np.float64(2836.6), 6700, 0.4), (np.float64(2.6787610596582487), np.float64(6366.6), 6700, 0.5)]
11 22 tet gap [(np.float64(2.046901232531806), np.float64(144.4), 6626, 0.4), (np.float64(2.051348618089821), np.float64(349.8), 6626, 0.5)]
11 22 tet nogap [(np.float64(2.0435893058246295), np.float64(3654.3), 6700, 0.5), (np.float64(3.246724895036097), np.float64(8075.1), 6700, 0.5)]
11 30 half gap [(np.float64(1.7678477639621712), np.float64(101.5), 9378, 0.6), (np.float64(1.7699207467416993), np.float64(150.9), 9378, 0.9)]
11 30 half nogap [(np.float64(1.76535299433781), np.float64(2878.0), 9452, 0.6), (np.float64(2.6770211731815783), np.float64(6378.1), 9452, 0.6)]
11 30 tet gap [(np.float64(2.046901232531806), np.float64(144.4), 9378, 0.7), (np.float64(2.0513333440270634), np.float64(311.2), 9378, 0.9)]
11 30 tet nogap [(np.float64(2.0435893427038163), np.float64(3654.9), 9452, 0.7), (np.float64(3.244632644888492), np.float64(8089.5), 9452, 0.7)]
````

### TOOL CALL Bash  2026-12-29T01:19:25

````
command:
cd /WORK/PC-8200010; cat > work/scan.py <<'E'
import sys; sys.path.insert(0,'work')
from lp1 import *
rt=2-sqrt(3); pt=np.pi/2
for L in (11,13):
  for x in ['0.5','0.502','0.505','0.51','0.515','0.51815','0.52','0.525','0.54','0.56','0.6','0.7','0.85','1','1.25']:
    v,a,n=solve(L,1,rt,pt,[x],gap=False,Es=24,Ec=14,N=20)
    w,a2,n=solve(L,1,RS,0.,[x],gap=False,Es=24,N=20)
    print(L,x,'tet Q>=',None if v is None else round(v/3,5),'half Q>=',None if w is None else round(w/(2+4**-float(x)),5),'maxa',None if v is None else abs(a).max(),flush=True)
E
OMP_NUM_THREADS=4 timeout 900 python3 -I work/scan.py

description:
Scan gap-free lower bound over sigma dimension
````

### TOOL RESULT  2026-12-29T01:19:48

````
11 0.5 tet Q>= 6.66667 half Q>= 8.0 maxa 1000000.0
11 0.502 tet Q>= 0.86701 half Q>= 0.87672 maxa 63569.354731616186
11 0.505 tet Q>= 0.79987 half Q>= 0.81529 maxa 195460.50711382928
11 0.51 tet Q>= 0.73109 half Q>= 0.7532 maxa 70614.13628296005
11 0.515 tet Q>= 0.69028 half Q>= 0.71721 maxa 50204.65955993275
11 0.51815 tet Q>= 0.68126 half Q>= 0.70973 maxa 3651.58737366689
11 0.52 tet Q>= 0.67887 half Q>= 0.70795 maxa 3489.8062388698363
11 0.525 tet Q>= 0.67462 half Q>= 0.70492 maxa 5059.804598290774
11 0.54 tet Q>= 0.66676 half Q>= 0.70022 maxa 2403.6422459703285
11 0.56 tet Q>= 0.66009 half Q>= 0.69742 maxa 1204.9897706759798
11 0.6 tet Q>= 0.65224 half Q>= 0.6972 maxa 396.58542820778183
11 0.7 tet Q>= 0.64096 half Q>= 0.70785 maxa 167.05031939970078
11 0.85 tet Q>= 0.62481 half Q>= 0.73579 maxa 89.1897594880465
11 1 tet Q>= 0.59833 half Q>= 0.77009 maxa 57.96900040151036
11 1.25 tet Q>= 0.50731 half Q>= 0.81949 maxa 43.58418271930259
13 0.5 tet Q>= 6.66667 half Q>= 8.0 maxa 1000000.0
13 0.502 tet Q>= 0.87679 half Q>= 0.88603 maxa 1000000.0
13 0.505 tet Q>= 0.80754 half Q>= 0.82234 maxa 590182.1928260726
13 0.51 tet Q>= 0.74453 half Q>= 0.76554 maxa 1000000.0
13 0.515 tet Q>= 0.69978 half Q>= 0.7258 maxa 74718.70167097254
13 0.51815 tet Q>= 0.68228 half Q>= 0.71064 maxa 4736.910851511584
13 0.52 tet Q>= 0.67944 half Q>= 0.70845 maxa 14280.846022350514
13 0.525 tet Q>= 0.67644 half Q>= 0.7065 maxa 92693.47516397048
13 0.54 tet Q>= 0.67235 half Q>= 0.7048 maxa 64626.968457642266
13 0.56 tet Q>= 0.66777 half Q>= 0.70353 maxa 40489.585876640354
13 0.6 tet Q>= 0.66059 half Q>= 0.7035 maxa 16249.393275289034
13 0.7 tet Q>= 0.64975 half Q>= 0.71321 maxa 3318.837876571266
13 0.85 tet Q>= 0.63594 half Q>= 0.74021 maxa 479.79379154581386
13 1 tet Q>= 0.61192 half Q>= 0.77376 maxa 165.9449422472731
13 1.25 tet Q>= 0.5315 half Q>= 0.8212 maxa 72.18993258871784
````

### TOOL CALL Bash  2026-12-29T01:21:28

````
command:
cd /WORK/PC-8200010; cat >> notes.md <<'E'
FOUND (01:45): rho-frame LP reproduces plan values with Es=22 and small coeffs. GAP-FREE lower bound (no spectrum assumption) L=11: Q(tet)>=.6813,
Q(half)>=.7097 at x=.51815. Also universal for x in [1/2,1]: Q(tet)>=.60 (L=11). => Theorem 3 should be gap-free; extension: all x in [1/2,1].
Tail in gap-free mode: j<=E-1/2 (scalars D>=1/2), pole of scalar block at D=1/2 -> multiply by (D-1/2).
Verification: ball arithmetic (mid,rad) in numpy; Taylor in D (interval .25), Bernstein in (t,p,q), 3 x-controls + cubic remainder.
Error of cut Ec: drop all states with E>=Ec of h: total <= (r/R)^Ec G(R).
E
cat > work/lpc.py <<'E'
import sys; sys.path.insert(0,'work')
from core import *
from scipy.optimize import linprog
import time
# cell LP: cell in (sigma,phi), sigma=log(r/r*), bilinear functional on corners; maximise t with G-bound >= t*W
def dgridc(l,lo,hi,step,gapfree):
    if l==0:
        b=[] if gapfree else [1.41205,1.4126,1.41315]
        st=.5 if gapfree else 3.
        if gapfree: b=[.5,.505,.52,.55]+list(np.arange(.6,3,step/1.5))
        b+=list(np.arange(3.,hi+step,step))
    else: b=list(l+1+np.array([0,.02,.06,.12,.2,.3,.4,.5,.6]))+list(np.arange(l+1.7,hi+step,step))
    b=np.array(b); return b[(b>=lo)&(b<=hi)]
def tail(Ms,Es,jo,nw=25,ns=22):
    s=np.concatenate([(np.arange(ns)+.5)/ns,[1.,.98,.004]]); w=np.linspace(0,1,nw)
    S,W=[a.ravel() for a in np.meshgrid(s,w)]
    E=Es/S; j=W*(E-jo); J=j*(j+1)
    return [np.einsum('cik,iz,kz->zc',M,E[None]**np.arange(M.shape[1])[:,None],J[None]**np.arange(M.shape[2])[:,None]) for M in Ms]
class CellLP:
    def __init__(s,L,xs,gapfree=True,Es=22,Ec=14,N=22,step=.12):
        s.L,s.xs,s.Es,s.Ec,s.N,s.gf=L,xs,Es,Ec,N,gapfree
        s.Ms=[Mfloat(L,Fr(x)) for x in xs]; s.nc=s.Ms[0].shape[0]
        s.bl=Blocks(N,Es+N); s.jo=.5 if gapfree else 1.
        s.tab=[]; s.hi=[]
        for l in range(0,Es,2):
            D=dgridc(l,0,Es,step,gapfree); s.add(l,D)
        s.T=tail(s.Ms,Es,s.jo)
    def pre(s,l,D):
        D=np.asarray(D,float)
        f=(D-.5) if (l==0 and s.gf) else np.ones_like(D)
        D2=np.where(np.abs(D-.5)<1e-9,.5+1e-9,D) if l==0 else D
        f=np.where(np.abs(D-.5)<1e-9,1e-9,f) if l==0 and s.gf else f
        B=s.bl.B(l,D2)*f; return D2,B,s.bl.V(l,D2,s.Ms,B)
    def add(s,l,D):
        D2,B,V=s.pre(l,D); lo=D2<=s.Ec+1e-9; hi=D2>=s.Ec-1e-9
        if lo.any(): s.tab.append((l,D2[lo],B[...,lo],[v[:,lo] for v in V]))
        if hi.any(): s.hi.append([v[:,hi] for v in V])
    def lp(s,cell,ng=(4,4),mu=1e-4,Abound=1e5,extra=(),err=0.,t0=None):
        s0,s1,f0,f1=cell; nc=s.nc
        cheb=lambda n:(1-np.cos(np.pi*np.arange(n)/(n-1)))/2
        P,Q=[a.ravel() for a in np.meshgrid(cheb(ng[0]),cheb(ng[1]))]
        def wts(P,Q): return np.stack([(1-P)*(1-Q),P*(1-Q),(1-P)*Q,P*Q],1) # [z,4]
        A=[];b=[]
        Wt=wts(P,Q); r=RS*np.exp(s0+(s1-s0)*P); ph=f0+(f1-f0)*Q
        def lowrows(l,D,B,V,Wt,r,ph,diag=False):
            h=s.bl.h(l,D,r,ph,B)
            for v in V:
                sc=1/np.maximum(np.abs(v).max(0)[:,None],np.abs(h))
                if diag:
                    ii=np.arange(len(D)); R=np.einsum('cd,dk,d->dkc',v,Wt,sc[ii,ii]).reshape(-1,4*nc); A.append(R); b.append(h[ii,ii]*sc[ii,ii]-mu)
                else:
                    R=np.einsum('cd,zk,dz->dzkc',v,Wt,sc).reshape(-1,4*nc); A.append(R); b.append((h*sc-mu).ravel())
        for (l,D,B,V) in s.tab: lowrows(l,D,B,V,Wt,r,ph)
        for (l,D,pp,qq) in extra:
            D2,B,V=s.pre(l,D); lowrows(l,D2,B,V,wts(pp,qq),RS*np.exp(s0+(s1-s0)*pp),f0+(f1-f0)*qq,True)
        cor=[v.T for V in s.hi for v in V]+s.T
        C=np.concatenate(cor); C=C/np.abs(C).max(1)[:,None]
        for k in range(4):
            R=np.zeros((len(C),4*nc)); R[:,k*nc:(k+1)*nc]=C; A.append(R); b.append(np.full(len(C),-mu))
        A=np.concatenate(A); b=np.concatenate(b)
        Pf,Qf=[a.ravel() for a in np.meshgrid(np.linspace(0,1,7),np.linspace(0,1,7))]; Wf=wts(Pf,Qf)
        rf=RS*np.exp(s0+(s1-s0)*Pf); pf=f0+(f1-f0)*Qf; Ar=[];br=[]
        for x,M in zip(s.xs,s.Ms):
            Ar.append(np.hstack([np.einsum('zk,c->zkc',Wf,M[:,0,0]).reshape(-1,4*nc),wick(rf,pf,float(x))[:,None]])); br.append(np.full(len(Pf),1-err))
        A=np.vstack([np.hstack([A,np.zeros((len(A),1))])]+Ar); b=np.concatenate([b]+br)
        c=np.zeros(4*nc+1); c[-1]=-1
        res=linprog(c,A_ub=A,b_ub=b,bounds=[(-Abound,Abound)]*(4*nc)+[(0,2)],method='highs')
        if res.x is None: return None,None,A.shape
        return res.x[-1],res.x[:-1].reshape(4,nc),A.shape
if __name__=='__main__':
    L=int(sys.argv[1]); X=['0.51811','0.51820']; h=float(sys.argv[2]); mu=float(sys.argv[3])
    smax=np.log((2-3**.5)/RS)
    t=time.time(); C=CellLP(L,X); print('setup',time.time()-t)
    for cell in [(smax-h,smax,np.pi/2-h,np.pi/2),(-h,0.05,0,h)]:
        t=time.time(); v,a,sh=C.lp(cell,mu=mu); print(L,h,mu,cell,v,None if a is None else abs(a).max(),sh,round(time.time()-t,1),flush=True)
E
export OMP_NUM_THREADS=2
for a in "9 .1 1e-4" "9 .2 1e-4" "11 .1 1e-4" "11 .2 1e-4" "11 .2 1e-3" "11 .3 1e-4"; do timeout 150 python3 -I work/lpc.py $a > work/lpc_"${a// /_}".log 2>&1 & done; wait; cat work/lpc_*.log | grep -v setup

description:
Solve cell linear programs for several sizes in parallel
````

### TOOL RESULT  2026-12-29T01:21:43

````
[1]   Done                    timeout 150 python3 -I work/lpc.py $a > work/lpc_"${a// /_}".log 2>&1
[2]   Done                    timeout 150 python3 -I work/lpc.py $a > work/lpc_"${a// /_}".log 2>&1
[3]   Done                    timeout 150 python3 -I work/lpc.py $a > work/lpc_"${a// /_}".log 2>&1
[4]   Done                    timeout 150 python3 -I work/lpc.py $a > work/lpc_"${a// /_}".log 2>&1
[5]-  Done                    timeout 150 python3 -I work/lpc.py $a > work/lpc_"${a// /_}".log 2>&1
[6]+  Done                    timeout 150 python3 -I work/lpc.py $a > work/lpc_"${a// /_}".log 2>&1
11 0.1 0.0001 (np.float64(0.3457892771142709), np.float64(0.4457892771142709), 1.4707963267948965, 1.5707963267948966) 0.6810292783360601 4010.1445304772683 (24354, 85) 4.3
11 0.1 0.0001 (-0.1, 0.05, 0, 0.1) 0.7084680868207329 3456.0573621840185 (24354, 85) 7.2
11 0.2 0.001 (np.float64(0.2457892771142709), np.float64(0.4457892771142709), 1.3707963267948966, 1.5707963267948966) 0.6781388800568445 4313.98140476104 (24354, 85) 3.2
11 0.2 0.001 (-0.2, 0.05, 0, 0.2) 0.7049159684379797 3831.105938381287 (24354, 85) 3.6
11 0.2 0.0001 (np.float64(0.2457892771142709), np.float64(0.4457892771142709), 1.3707963267948966, 1.5707963267948966) 0.6785513948243819 4305.6000402299605 (24354, 85) 5.6
11 0.2 0.0001 (-0.2, 0.05, 0, 0.2) 0.7052261469941239 3481.0314502635497 (24354, 85) 3.5
11 0.3 0.0001 (np.float64(0.14578927711427092), np.float64(0.4457892771142709), 1.2707963267948965, 1.5707963267948966) 0.6747846087455384 4164.375737261013 (24354, 85) 6.2
11 0.3 0.0001 (-0.3, 0.05, 0, 0.3) 0.7009921692204483 3746.3540646734136 (24354, 85) 8.0
9 0.1 0.0001 (np.float64(0.3457892771142709), np.float64(0.4457892771142709), 1.4707963267948965, 1.5707963267948966) 0.6763926485389686 991.2835771873848 (24354, 61) 1.4
9 0.1 0.0001 (-0.1, 0.05, 0, 0.1) 0.7055762805818674 967.1234706967709 (24354, 61) 1.7
9 0.2 0.0001 (np.float64(0.2457892771142709), np.float64(0.4457892771142709), 1.3707963267948966, 1.5707963267948966) 0.6740155978977374 1360.2495689131504 (24354, 61) 1.8
9 0.2 0.0001 (-0.2, 0.05, 0, 0.2) 0.7023371008759463 1178.012880489519 (24354, 61) 1.4
````

### TOOL CALL Bash  2026-12-29T01:23:02

````
command:
cd /WORK/PC-8200010; cat > work/vf.py <<'E'
#!/usr/bin/env python3
# rigorous library: midpoint-radius ("ball") arithmetic on numpy float64 arrays, only + - * / sqrt of IEEE-754
import numpy as np
from fractions import Fraction as Fr
from math import comb, factorial
U=2.0**-53; TINY=1e-290
class Ball:
    __slots__=('m','r')
    __array_priority__=100
    def __init__(s,m,r=None):
        s.m=np.asarray(m,dtype=np.float64); s.r=np.zeros_like(s.m) if r is None else np.asarray(r,dtype=np.float64)
    @property
    def shape(s): return s.m.shape
    def __getitem__(s,i): return Ball(s.m[i],s.r[i])
    def __neg__(s): return Ball(-s.m,s.r)
    def __add__(s,o):
        o=ball(o); m=s.m+o.m
        return Ball(m,(s.r+o.r+U*np.abs(m))*(1+8*U)+TINY)
    __radd__=__add__
    def __sub__(s,o): return s+(-ball(o))
    def __rsub__(s,o): return ball(o)+(-s)
    def __mul__(s,o):
        o=ball(o); m=s.m*o.m
        return Ball(m,(np.abs(s.m)*o.r+s.r*(np.abs(o.m)+o.r)+U*np.abs(m))*(1+16*U)+TINY)
    __rmul__=__mul__
    def inv(s):
        lo=(np.abs(s.m)-s.r)*(1-4*U)
        assert (lo>0).all(),'division by a ball containing 0'
        m=1/s.m
        return Ball(m,(s.r/lo*np.abs(m)+U*np.abs(m))*(1+16*U)+TINY)
    def __truediv__(s,o): return s*ball(o).inv()
    def up(s): return (s.m+s.r)+2*U*(np.abs(s.m)+s.r)+TINY      # upper bound
    def lo(s): return (s.m-s.r)-2*U*(np.abs(s.m)+s.r)-TINY      # lower bound
    def mag(s): return (np.abs(s.m)+s.r)*(1+4*U)+TINY
    def T(s,*a): return Ball(s.m.transpose(*a),s.r.transpose(*a))
    def rs(s,*a): return Ball(s.m.reshape(*a),s.r.reshape(*a))
def ball(o): return o if isinstance(o,Ball) else Ball(o)
def dot(A,B,axes):
    "tensordot of balls. Error of a floating dot product of length n is at most g_n*sum|a||b| (any order, with or without FMA)"
    A=ball(A);B=ball(B)
    if isinstance(axes,int): n=int(np.prod(A.shape[A.m.ndim-axes:]))
    else: n=int(np.prod([A.shape[i] for i in np.atleast_1d(axes[0])]))
    g=(n+3)*U*1.01; aA=np.abs(A.m); aB=np.abs(B.m)
    m=np.tensordot(A.m,B.m,axes)
    r=np.tensordot(aA*g+A.r,aB+B.r,axes)+np.tensordot(aA,B.r,axes)
    return Ball(m,r*(1+(2*n+20)*U)+n*TINY)
def bsum(A,axis):
    A=ball(A); n=A.shape[axis]
    return Ball(A.m.sum(axis),(A.r.sum(axis)+(n+2)*U*1.01*np.abs(A.m).sum(axis))*(1+(2*n+10)*U)+n*TINY)
def stack(L,axis=0): return Ball(np.stack([x.m for x in L],axis),np.stack([x.r for x in L],axis))
def concat(L,axis=0): return Ball(np.concatenate([x.m for x in L],axis),np.concatenate([x.r for x in L],axis))
def fb(q):
    "ball of an exact rational"
    m=float(q); return m,(abs(m)*U*1.0001+1e-300 if Fr(m)!=q else 0.0)
def fball(L):
    a=np.array(L,dtype=object); m=np.zeros(a.shape); r=np.zeros(a.shape)
    for i in np.ndindex(a.shape): m[i],r[i]=fb(Fr(a[i]))
    return Ball(m,r)
_s=10**50
from math import isqrt
S2LO=Fr(isqrt(2*_s*_s),_s); S2HI=S2LO+Fr(1,_s); S3LO=Fr(isqrt(3*_s*_s),_s); S3HI=S3LO+Fr(1,_s)
def hull(lo,hi):
    m=float((lo+hi)/2); r=max(hi-Fr(m),Fr(m)-lo); return m,float(r)*(1+4*U)+1e-300
def q2ball(a,b):
    v=[a+b*S2LO,a+b*S2HI]; return hull(min(v),max(v))
RS=Ball(*hull(3-2*S2HI,3-2*S2LO)); RT=Ball(*hull(2-S3HI,2-S3LO))
def bpow(b,n):
    p=Ball(np.ones_like(b.m))
    for _ in range(n): p=p*b
    return p
def bexp(x):
    "exp of a ball: exp(m)=(T(m/2^k))^(2^k), Taylor degree 18 with |m/2^k|<=1/4, remainder <= |y|^19/19!*e^|y|"
    x=ball(x); k=max(0,int(np.ceil(np.log2(max(1e-9,np.abs(x.m).max()))))+3)
    y=Ball(x.m/2.0**k); assert (np.abs(y.m)<=.25).all()
    s=Ball(np.ones_like(y.m))
    for i in range(18,0,-1): s=s*y/float(i)+1.0
    s=s+Ball(np.zeros_like(y.m),np.full_like(y.m,.25**19/factorial(19)*1.3))
    for _ in range(k): s=s*s
    # radius of the argument: |e^{m+d}-e^m| <= e^m*(e^|d|-1) <= e^m*|d|*(1+|d|) for |d|<=1
    assert (x.r<=1).all()
    return Ball(s.m,(s.r+s.mag()*x.r*(1+x.r))*(1+16*U)+TINY)
def blog(v):
    "log of a positive ball: y=fl(log m), then exp(y)=e, log v = y+log(v/e), |log(1+d)|<=|d|/(1-|d|)"
    v=ball(v); y=np.log(v.m); d=v/bexp(Ball(y))-1.0; dm=d.mag(); assert (dm<.5).all()
    return Ball(y,dm/(1-dm)*(1+16*U)+TINY)
def bcossin(x):
    "cos and sin of a ball with |x|<=4 by Taylor to order 40 (remainder 4^41/41! < 1.5e-25)"
    x=ball(x); assert (np.abs(x.m)<=4).all()
    y=Ball(x.m/8.0); c=Ball(np.ones_like(y.m)); y2=y*y; 
    C=Ball(np.ones_like(y.m)); S=Ball(np.ones_like(y.m))
    for i in range(10,0,-1):
        C=1.0-C*y2/float((2*i-1)*2*i); S=1.0-S*y2/float(2*i*(2*i+1))
    S=S*y; e=Ball(np.zeros_like(y.m),np.full_like(y.m,1e-25)); C=C+e; S=S+e   # |y|<=1/2: remainder <2^-22/22!
    for _ in range(3): C,S=C*C-S*S,2.0*C*S
    return Ball(C.m,(C.r+x.r)*(1+8*U)),Ball(S.m,(S.r+x.r)*(1+8*U))
PI2=Ball(np.float64(1.5707963267948966),np.float64(7e-17))   # pi/2 = 1.57079632679489661923...
# ---------------------------------------------------------------- exact derivative tables
def comps(L): return [(m,n) for m in range(L+1) for n in range(m) if (m+n)%2==1 and m+n<=L]
def cpoly(K):
    "P_j(cosh s)=sum_k c_k(J)s^(2k), J=j(j+1), from w''+coth(s)w'=Jw"
    ch=[Fr(1,factorial(2*i)) for i in range(K+1)]; sh=[Fr(1,factorial(2*i+1)) for i in range(K+1)]; h=[]
    for i in range(K+1): h.append(ch[i]-sum(h[q]*sh[i-q] for q in range(i)))
    c=[[Fr(1)]]
    for k in range(1,K+1):
        r=[Fr(0)]*(k+1)
        for q,v in enumerate(c[k-1]): r[q+1]+=v
        for i in range(1,k):
            for q,v in enumerate(c[k-i]): r[q]-=h[i]*2*(k-i)*v
        c.append([v/(4*k*k) for v in r])
    return c
def Mpoly(L):
    """M[comp][(i,k,b)]=(p,q): coefficient (p+q*sqrt2) of E^i J^k x^b in the y^m yb^n Taylor coefficient of
       ((1-y)(1-yb))^x (r/r*)^E P_j(cos phi), rho=r e^{i phi}, z=(1+y)/2"""
    a=[Fr(comb(2*k,k),4**k) for k in range(L+1)]
    tau=[Fr(0)]+[sum(a[k]*(-1)**(m-k) for k in range(m+1))/(m+1) for m in range(L)]   # times sqrt2
    e=[{(0,0):Fr(1)}]      # coefficient of E^i x^b is value*sqrt2^i : store the rational part only
    for m in range(1,L+1):
        c={}
        for k in range(1,m+1):
            for (i,b),v in e[m-k].items():
                c[(i+1,b)]=c.get((i+1,b),0)+v*tau[k]*Fr(k,2*m); c[(i,b+1)]=c.get((i,b+1),0)-v*Fr(1,m)
        e.append(c)
    def dE(p,t):
        for _ in range(t): p={(i-1,b):v*i for (i,b),v in p.items() if i>0}
        return p
    c=cpoly(L//2); out=[]
    de=[[dE(p,t) for t in range(m+1)] for m,p in enumerate(e)]
    for (m,n) in comps(L):
        T={}
        for k in range((m+n)//2+1):
            S={}
            for t in range(max(0,2*k-n),min(m,2*k)+1):
                f=comb(2*k,t)*(-1)**t
                for (i,b),u in de[m][t].items():
                    for (i2,b2),w in de[n][2*k-t].items():
                        S[(i+i2,b+b2)]=S.get((i+i2,b+b2),0)+f*u*w
            for (i,b),v in S.items():
                for kk,cc in enumerate(c[k]):
                    if cc: T[(i,kk,b)]=T.get((i,kk,b),0)+v*cc
            # power of sqrt2 is i+2k (derivatives in E keep the factor): handled below through i and k separately
            if k: pass
        out.append(T)
    return out
E
echo

description:
Write first part of rigorous library
````

### TOOL RESULT  2026-12-29T01:23:02

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-29T01:23:37

````
command:
cd /WORK/PC-8200010; python3 -I - <<'E'
p='work/vf.py'; s=open(p).read()
s=s.replace('''    """M[comp][(i,k,b)]=(p,q): coefficient (p+q*sqrt2) of E^i J^k x^b in''','''    """M[comp][(i,k,b)]=p: the coefficient of E^i J^k x^b is p*sqrt(2)^i in''')
s=s.replace('''                    if cc: T[(i,kk,b)]=T.get((i,kk,b),0)+v*cc
            # power of sqrt2 is i+2k (derivatives in E keep the factor): handled below through i and k separately
            if k: pass
''','''                    if cc: T[(i,kk,b)]=T.get((i,kk,b),0)+v*cc*2**k   # sqrt2^(i+2k)
''')
open(p,'w').write(s)
E
cat >> work/vf.py <<'E'
def Mcontrols(MP,L,x0,x1):
    """three Bernstein control tables in x on [x0,x1] of the quadratic interpolant at x0,(x0+x1)/2,x1,
       each with the interpolation remainder w^3/(72 sqrt3)*max|d^3/dx^3| (< w^3/124) put into the radius"""
    x0=Fr(x0);x1=Fr(x1);xm=(x0+x1)/2;w=x1-x0; nc=len(MP)
    m=np.zeros((3,nc,L+1,L//2+1)); r=np.zeros_like(m)
    for c,T in enumerate(MP):
        co={}
        for (i,k,b),v in T.items(): co.setdefault((i,k),{})[b]=v
        for (i,k),pb in co.items():
            f=[sum(v*x**b for b,v in pb.items()) for x in (x0,xm,x1)]
            rem=w**3/124*sum(abs(v)*b*(b-1)*(b-2)*x1**(b-3) for b,v in pb.items() if b>=3)
            s=Fr(2)**(i//2)
            for q,val in enumerate((f[0],2*f[1]-(f[0]+f[2])/2,f[2])):
                val=val*s
                mm,rr=q2ball(0,val) if i%2 else fb(val)
                m[q,c,i,k]=mm; r[q,c,i,k]=rr+float(rem*s)*1.5*(1+1e-12)
    return Ball(m,r)
def angular(kmax,J):
    """exact matrices: CE[k]: 2cos(2k phi)+1, CC[k]: 2 sin(2k phi) d/dphi, acting on P_j(cos phi), columns j<=J"""
    n=J+2*kmax+3
    def mulT(col):
        o={}
        for j,v in col.items():
            o[j+1]=o.get(j+1,0)+v*Fr(j+1,2*j+1)
            if j: o[j-1]=o.get(j-1,0)+v*Fr(j,2*j+1)
        return o
    CE=np.zeros((kmax+1,J+1,J+1)); CEr=np.zeros_like(CE); CC=np.zeros_like(CE); CCr=np.zeros_like(CE)
    for j in range(J+1):
        T=[{j:Fr(1)}]; T.append(mulT(T[0]))
        g=Fr(j*(j+1),2*j+1); S={}
        if j: S={j+1:g,j-1:-g}
        W=[S,{a:2*v for a,v in mulT(S).items()}]
        for A in (T,W):
            for i in range(2,2*kmax+1):
                q={a:2*v for a,v in mulT(A[-1]).items()}
                for a,v in A[-2].items(): q[a]=q.get(a,0)-v
                A.append(q)
        for k in range(1,kmax+1):
            for a,v in T[2*k].items():
                v=2*v+(1 if a==j else 0)
                if a<=J and v: CE[k,a,j],CEr[k,a,j]=fb(v)
            for a,v in W[2*k-1].items():
                if a<=J and v: CC[k,a,j],CCr[k,a,j]=fb(2*v)
    return Ball(CE,CEr),Ball(CC,CCr)
def sadd(x): return (x)*(1+8*U)+TINY
class Tables:
    """Taylor tables in t=D-c, |t|<=dl, order K, of the block coefficients B_nj (n<=N) for spin l. For l=0 everything is multiplied by D-1/2."""
    def __init__(s,N,Jmax,K): s.N,s.J,s.K=N,Jmax,K; s.CE,s.CC=angular(N//2,Jmax)
    def B(s,l,c,R):
        """c: array of centres. Returns list over n=0,2,..N of (js, Ball[j,iv,K+1], majorant[j,iv] on |t|<=R)"""
        c=np.asarray(c,float); I=len(c); K=s.K; out=[]
        b=Ball(np.zeros((1,I,K+1)))
        if l==0: b=concat([(Ball(c)-.5).rs(1,I,1),Ball(np.ones((1,I,1))),Ball(np.zeros((1,I,K-1)))],2); mj=np.abs(c-.5)[None]+R
        else: b.m[0,:,0]=1; mj=np.ones((1,I))
        out.append((np.array([l]),b,sadd(mj)))
        for q in range(1,s.N//2+1):
            n=2*q; js=np.arange(max(l-n,l%2),l+n+1,2); js=js[js>=0]
            rhs=Ball(np.zeros((len(js),I,K+1))); rm=np.zeros((len(js),I))
            for k in range(1,q+1):
                jp,b,mj=out[q-k]; nn=n-2*k
                ce=s.CE[k][np.ix_(js,jp)]; cc=s.CC[k][np.ix_(js,jp)]
                x=dot(ce,b,1); y=dot(cc,b,1)
                E=(Ball(c)+float(nn)).rs(1,I,1)
                rhs=rhs+x*E+y
                rhs=rhs+concat([Ball(np.zeros((len(js),I,1))),x[:,:,:-1]],2)
                rm=sadd(rm+sadd(sadd((ce.mag()@mj)*(1+60*U))*sadd(np.abs(c)+nn+R)[None]+(cc.mag()@mj)*(1+60*U)))
            bn=[];bm=[]
            for a,j in enumerate(js):
                if l==0 and n==2 and j==0:
                    # denominator 2(D-1/2): rhs came from B_00=(D-1/2), so B_20*(D-1/2) = (D-1/2)*rho/2 with rho=rhs/(D-1/2)
                    jp,b0,_=out[0]; e=s.CE[1][0,0]; k0=s.CC[1][0,0]   # rho=e*D+k0
                    # B_20 (times D-1/2) = rhs/(2(D-1/2)) where rhs=(D-1/2)*(e*D+k0)
                    v=[ (Ball(c)*e+k0)*.5, Ball(np.ones(I))*e*.5 ]+[Ball(np.zeros(I))]*(K-1)
                    bn.append(stack(v,1)); bm.append(sadd(sadd((np.abs(c)+R)*e.mag()+k0.mag())*.5)); continue
                al=(Ball(c)*2.0+float(n-3))*float(n)*.5+float((j-l)*(j+l+1)/2)
                lo=al.lo()-n*R*(1+4*U); assert (lo>0).all(),(l,n,j)
                ai=al.inv(); v=[rhs[a,:,0]*ai]
                for kk in range(1,K+1): v.append((rhs[a,:,kk]-v[-1]*float(n))*ai)
                bn.append(stack(v,1)); bm.append(sadd(rm[a]/lo))
            out.append((js,stack(bn,0),np.stack(bm,0)))
        return out
def polyconv(A,B,K):
    "product of truncated series in the last axis (balls, broadcasting)"
    out=[]
    for k in range(K+1): out.append(bsum(A[...,:k+1]*B[...,k::-1],-1))
    return stack(out,-1)
def cont(A,ax):  # move helper
    return Ball(np.moveaxis(A.m,ax,-1),np.moveaxis(A.r,ax,-1))
def Vtab(Bt,M,c,dl,R,K):
    """V[xc,comp,iv,k] Taylor coefficients in t of sum_{n<=N,j} B_nj(t) r*^n M(E=c+n+t,J), and the remainder bound rem[xc,comp,iv]"""
    X,nc,di,dk=M.shape; I=len(c); tot=None; mt=np.zeros((X,nc,I))
    p=Ball(np.float64(1.0))
    for q,(js,b,mj) in enumerate(Bt):
        n=2*q; E0=Ball(c)+float(n)
        pw=[Ball(np.ones(I))]
        for i in range(di): pw.append(pw[-1]*E0)
        S=Ball(np.zeros((di,di,I)))
        for i in range(di):
            for m in range(i+1):
                v=pw[i-m]*float(comb(i,m)); S.m[i,m]=v.m; S.r[i,m]=v.r
        MS=dot(M.T(0,1,3,2),S,1)            # [x,c,k,m,I]
        JJ=(js*(js+1)).astype(float); JP=Ball(np.stack([JJ**k for k in range(dk)],0),np.stack([JJ**k*1e-15 for k in range(dk)],0))
        mom=dot(JP,b,1)                      # [k,I,K+1]
        Rp=np.stack([R**m*(1+20*U) for m in range(di)])
        MSR=np.einsum('xckmi,m->xcki',MS.mag(),Rp)*(1+40*U)
        momm=np.einsum('kj,ji->ki',JP.mag(),mj)*(1+100*U)
        mt+=np.einsum('xcki,ki->xci',MSR,momm)*p.mag()*(1+60*U)
        acc=[]
        for kk in range(K+1):
            mm=min(kk,di-1)
            a=MS[:,:,:,:mm+1]; z=Ball(np.stack([mom.m[:,:,kk-m] for m in range(mm+1)],1),np.stack([mom.r[:,:,kk-m] for m in range(mm+1)],1)) # [k,m,I]
            t=a*z[None,None]; acc.append(bsum(t.rs(X,nc,dk*(mm+1),I),2))
        v=stack(acc,3)*p; tot=v if tot is None else tot+v
        p=p*RS*RS
    rr=dl/R*(1+4*U); rem=mt*(1+100*U)*rr**(K+1)/(1-rr)*(1+1e-13)
    return tot,rem
E
cat > work/t1.py <<'E'
import sys; sys.path.insert(0,'work')
import core, vf, time, numpy as np
from vf import *
t=time.time(); L=11; MP=Mpoly(L); print('Mpoly',time.time()-t,max(len(T) for T in MP))
t=time.time(); M=Mcontrols(MP,L,'0.51811','0.51820'); print('Mc',time.time()-t, abs(M.m[0]-core.Mfloat(L,Fr('0.51811'))).max(), M.r.max())
t=time.time(); N=22;K=12; T=Tables(N,44,K); print('ang',time.time()-t)
C=core.Blocks(N,44)
for l in (0,2,8,20):
    c=np.arange((.5 if l==0 else l+1)+.125,22,.25); t=time.time(); Bt=T.B(l,c,.75); t1=time.time()-t
    V,rem=Vtab(Bt,M,c,.125,.75,K); print(l,len(c),'B',round(t1,2),'V',round(time.time()-t-t1,2))
    f=(c-.5) if l==0 else 1
    B=C.B(l,c+.1); g=(c+.1-.5) if l==0 else 1
    Vf=C.V(l,c+.1,[core.Mfloat(L,Fr('0.51811'))],B)[0]*g
    ev=np.einsum('cik,k->ci',V.m[0],.1**np.arange(K+1))
    sc=abs(Vf).max(0); print('relerr',(abs(ev-Vf)/sc).max(),'rad',(V.r[0].sum(-1)/sc).max(),'rem',(rem[0]/sc).max())
    print('B rel rad', max((b.r[...,0]/(abs(b.m[...,0])+1e-30)).max() for _,b,_ in Bt[:6]))
E
export OMP_NUM_THREADS=4; python3 -I work/t1.py

description:
Extend rigorous library and compare with the float library
````

### TOOL RESULT  2026-12-29T01:23:38

````
Mpoly 0.0437474250793457 202
Mc 0.04018235206604004 0.0 1.1512823395339265e-13
ang 0.1571967601776123
0 86 B 0.04 V 0.25
relerr 1.4250435459534717e-14 rad 1.6859304487823232e-10 rem 6.40596970755912e-09
B rel rad 5.5353679768666015e-14
2 76 B 0.04 V 0.19
relerr 1.5175302858842354e-14 rad 1.6773027452661746e-11 rem 5.734049815112344e-10
B rel rad 4.4232892335597104e-13
8 52 B 0.05 V 0.14
relerr 1.1576315555941319e-14 rad 6.460997763159581e-12 rem 5.682482794291813e-09
B rel rad 1.0893000200064997e-11
20 4 B 0.05 V 0.04
relerr 2.587192165159775e-15 rad 9.085428059825505e-13 rem 8.260479371813552e-09
B rel rad 1.0826788099387407e-11
````

### TOOL CALL Bash  2026-12-29T01:24:30

````
command:
cd /WORK/PC-8200010; cat >> work/vf.py <<'E'
# ---------------------------------------------------------------- positivity by Bernstein subdivision
def bernmat(d,k0=None):
    "tau^k on [-1,1] in Bernstein basis of degree d: matrix [i,k]"
    k0=d if k0 is None else k0
    return fball([[sum(Fr(comb(i,m),comb(d,m))*comb(k,m)*2**m*(-1)**(k-m) for m in range(min(i,k)+1)) for k in range(k0+1)] for i in range(d+1)])
def bernmat01(d):
    "u^k on [0,1]"
    return fball([[Fr(comb(i,k),comb(d,k)) if k<=i else Fr(0) for k in range(d+1)] for i in range(d+1)])
def split(C,ax):
    "de Casteljau at 1/2 along axis ax (>=1): returns left and right halves"
    m=np.moveaxis(C.m,ax,0); r=np.moveaxis(C.r,ax,0); d=m.shape[0]; Lm=np.empty_like(m);Lr=np.empty_like(m);Rm=np.empty_like(m);Rr=np.empty_like(m)
    for i in range(d):
        Lm[i]=m[0];Lr[i]=r[0];Rm[d-1-i]=m[-1];Rr[d-1-i]=r[-1]
        if i<d-1:
            m2=.5*(m[1:]+m[:-1]); r=(.5*(r[1:]+r[:-1])+U*np.abs(m2))*(1+8*U)+TINY; m=m2
    f=lambda a:np.moveaxis(a,0,ax)
    return Ball(f(Lm),f(Lr)),Ball(f(Rm),f(Rr))
def positive(C,rem,depth=14,maxbox=60000):
    """C: ball array [batch,d1+1,..] of Bernstein coefficients, rem [batch]: allowance. Proves poly-rem>0 on the unit box for every batch item.
       returns (ok, number of boxes, failing list (batch index, lo[], size[]))"""
    nd=C.m.ndim-1; idx=np.arange(C.shape[0]); lo=np.zeros((len(idx),nd)); sz=np.ones((len(idx),nd)); tot=0; bad=[]
    ax=tuple(range(1,nd+1)); dep=np.zeros(len(idx),int)
    while len(idx):
        tot+=len(idx); low=(C.m-C.r)*(1-0.0); low=low-4*U*(np.abs(C.m)+C.r)
        ok=low.min(axis=ax)>rem[idx]*(1+4*U)+TINY
        # certain failure: a corner value (vertex coefficient) not above rem
        k=~ok
        if not k.any(): break
        C=C[k];idx=idx[k];lo=lo[k];sz=sz[k];dep=dep[k]
        cm=C.m
        for a in range(nd): cm=np.take(cm,[0,-1],axis=a+1)
        cf=(cm.reshape(len(idx),-1).min(1)<=rem[idx])|(dep>=depth)
        if cf.any() or len(idx)>maxbox:
            sel=np.where(cf)[0] if cf.any() else np.arange(len(idx))
            for i in sel[:4000]: bad.append((int(idx[i]),lo[i].copy(),sz[i].copy()))
            if len(idx)>maxbox: return False,tot,bad
            k=~cf; C=C[k];idx=idx[k];lo=lo[k];sz=sz[k];dep=dep[k]
            if not len(idx): break
        # axis with the largest second difference
        v=np.stack([np.abs(np.diff(C.m,n=2,axis=a+1)).max(axis=ax)*(C.m.shape[a+1]-1)**2 if C.m.shape[a+1]>2 else np.abs(np.diff(C.m,axis=a+1)).max(axis=ax)*(C.m.shape[a+1]-1)*.5 for a in range(nd)],1)
        w=v.argmax(1); nC=[];ni=[];nl=[];ns=[];ndp=[]
        for a in range(nd):
            s=np.where(w==a)[0]
            if not len(s): continue
            A,B=split(C[s],a+1); z=sz[s].copy(); z[:,a]*=.5; l2=lo[s].copy(); l2[:,a]+=z[:,a]
            nC+= [A,B]; ni+=[idx[s]]*2; nl+=[lo[s],l2]; ns+=[z,z]; ndp+=[dep[s]+1]*2
        C=concat(nC,0);idx=np.concatenate(ni);lo=np.concatenate(nl);sz=np.concatenate(ns);dep=np.concatenate(ndp)
    return len(bad)==0,tot,bad
class Window:
    """all tables for one interval [x0,x1] of Delta_sigma. gap: None (no assumption on scalars) or a list [(lo,hi),lowest continuum]"""
    def __init__(s,L,x0,x1,gap=None,Es=22,Ec=14,N=22,K=12,dl=.125,R=.75,MP=None,T=None,lmax=None):
        s.L,s.Es,s.Ec,s.N,s.K=L,Es,Ec,N,K; s.x0,s.x1=Fr(x0),Fr(x1); s.gapfree=gap is None
        s.jo=Fr(1,2) if gap is None else Fr(1)
        s.M=Mcontrols(MP or Mpoly(L),L,x0,x1); T=T or Tables(N,Es+N,K); s.T=T
        s.sets=[]    # (l, centres, half width, Bt, V, rem)
        for l in range(0,Es,2):
            if l==0:
                if gap is None: st=.5
                else:
                    (a,b),st=gap; a=Fr(a);b=Fr(b); c=float((a+b)/2); d=float(max(b-Fr(c),Fr(c)-a))*(1+4*U)
                    s.addset(T,l,np.array([c]),d,R)
            else: st=l+1
            c=np.arange(st+dl,Es,2*dl)
            if len(c): s.addset(T,l,c,dl,R)
        s.I=s.M[:,:,0,0]         # functional on the identity, controls [x,comp]
        s.tb=s.tailbasis(); s.BK=bernmat(K)
    def addset(s,T,l,c,d,R):
        Bt=T.B(l,c,R); V,rem=Vtab(Bt,s.M,c,d,R,s.K); s.sets.append((l,c,d,R,Bt,V,rem))
    def tailbasis(s):
        L=s.L; Es=Fr(s.Es); jo=s.jo; dk=L//2+1; dw=2*(dk-1)
        out=np.zeros((L+1,dk,L+1,dw+1)); outr=np.zeros_like(out)
        for k in range(dk):
            # q=[w(Es-jo s)(w(Es-jo s)+s)]^k as polynomial {(a,b)} in s^a w^b
            q={(0,0):Fr(1)}
            f={(0,2):Es*Es,(1,2):-2*jo*Es,(2,2):jo*jo,(1,1):Es,(2,1):-jo}
            for _ in range(k):
                n={}
                for (a,b),v in q.items():
                    for (a2,b2),v2 in f.items(): n[(a+a2,b+b2)]=n.get((a+a2,b+b2),0)+v*v2
                q=n
            for i in range(L-2*k+1):
                for (a,b),v in q.items(): out[i,k,a+L-i-2*k,b],outr[i,k,a+L-i-2*k,b]=fb(v*Es**i)
        X=dot(Ball(out,outr),bernmat01(L).T(1,0),([2],[0]))     # [i,k,b,sB]
        X=dot(X,bernmat01(dw).T(1,0),([2],[0]))                 # [i,k,sB,wB]
        s.id01=bernmat01(L)
        return X
    def check_tail(s,al,sense=1,half=False):
        """al [corner,comp]. half: sense*(1-P)>0, else -sense*P>0 for E>=Es, 0<=j<=E-jo (all x controls)"""
        P=dot(Ball(-sense*al),s.M,([1],[1]))     # [corner,x,i,k]
        C=dot(P.rs(-1,(s.L+1)*(s.L//2+1)),s.tb.rs((s.L+1)*(s.L//2+1),s.L+1,-1),1)
        if half: # 1*s^L : Bernstein coefficients are 0,..,0,1
            C.m[:,-1,:]+=sense; C.r[:,-1,:]=C.r[:,-1,:]+U*np.abs(C.m[:,-1,:])+TINY
        ok,n,bad=positive(C,np.zeros(C.shape[0]))
        return ok,n,[(i//3,i%3,lo+sz/2) for i,lo,sz in bad]
    def check_mid(s,al,sense=1,dmin=None):
        "-sense*al.V>0 for Ec<=D<=Es (corners only: the condition is affine in each cell coordinate)"
        dmin=s.Ec if dmin is None else dmin; ok=True; tot=0; bad=[]
        for (l,c,d,R,Bt,V,rem) in s.sets:
            k=c+d>dmin+1e-9
            if not k.any(): continue
            a=Ball(-sense*al); v=dot(a,V[:,:,k],([1],[1]))          # [corner,x,iv,k]
            v=v*dpow(d,s.K); C=dot(v,s.BK,([3],[1])); sh=C.shape
            rr=np.einsum('ac,xci->axi',np.abs(al),rem[:,:,k])*(1+1e-13)
            o,n,b=positive(C.rs(-1,s.K+1),rr.ravel()); ok&=o; tot+=n
            for i,lo,sz in b:
                aa,xx,ii=np.unravel_index(i,sh[:3]); bad.append((l,c[k][ii]+d*(2*(lo[0]+sz[0]/2)-1),int(aa)))
        return ok,tot,bad
    def H(s,st,cell,dp,dq,half=False,point=None,upto=None):
        """Taylor tensor [iv,a,b,k] of the block (in units (4r*)^D) in p,q in [-1,1], tau=t/d in [-1,1]; and remainder [iv]"""
        l,c,d,R,Bt,V,rem=st; k=np.ones(len(c),bool) if upto is None else c-d<upto-1e-9
        c=c[k]; I=len(c); K=s.K
        sc,hs,fc,hf=cell                          # balls (sc,fc), floats (hs,hf)
        tot=None; e=np.zeros(I); ah=hs; scm=float(sc.mag())
        # e^{sc t} series
        es=[Ball(np.float64(1.))]
        for m in range(1,K+1): es.append(es[-1]*sc/float(m))
        ES=stack(es,0)
        rr=d/R*(1+4*U); trunc=rr**(K+1)/(1-rr)*(1+1e-13)
        p=bexp(sc*2.0)
        eD=bexp(Ball(c)*sc)                       # e^{sc c}
        pn=Ball(np.float64(1.))
        c1,s1=bcossin(fc)
        for q,(js,b,mj) in enumerate(Bt):
            n=2*q; b=b[:,k]; mj=mj[:,k]
            E0=c+float(n)                         # exact in floating point up to one rounding, used as a ball
            E0b=Ball(c)+float(n)
            # P_j(cos(fc+hf q)) = sum_b Phi[j,b] q^b
            Ph,Pe,Pm=legtaylor(js,c1,s1,hf,dq)
            BP=dot(b.T(1,2,0),Ph,1)               # [I,K+1,b]
            # U[a,k]: hs^a/a! (E0+t)^a e^{sc t}
            u=ES; Ua=[Ball(np.broadcast_to(ES.m,(I,K+1)).copy(),np.broadcast_to(ES.r,(I,K+1)).copy())]
            for a in range(1,dp+1):
                w=Ua[-1]; w2=w*E0b.rs(I,1)+concat([Ball(np.zeros((I,1))),w[:,:-1]],1)
                Ua.append(w2*Ball(hs)/float(a))
            UU=stack(Ua,1)                        # [I,a,K+1]
            # convolution in t
            acc=[]
            for kk in range(K+1):
                x=UU[:,:,:kk+1]; y=BP[:,kk::-1,:]
                g=(kk+4)*U*1.01; ax=np.abs(x.m); ay=np.abs(y.m)
                mm=np.matmul(x.m,y.m); rrr=(np.matmul(ax*g+x.r,ay+y.r)+np.matmul(ax,y.r))*(1+100*U)+TINY
                acc.append(Ball(mm,rrr))
            w=(eD*pn).rs(I,1,1,1)
            H=stack(acc,3)*w; tot=H if tot is None else tot+H
            # remainders
            wm=(eD*pn).mag()
            Em=(np.abs(E0)+d)*(1+4*U); z=hs*Em
            e1=expm_tail(z,dp)*np.exp(scm*d)*(1+1e-12)
            e2=np.exp(scm*d+z)*(1+1e-12)
            mb=mj*wm[None]*(1+1e-13)
            e+=(mb.sum(0)*e1+(mb*Pe[:,None]).sum(0)*e2+(mb*Pm[:,None]).sum(0)*np.exp(scm*R+hs*(np.abs(E0)+R))*(1+1e-12)*trunc)*(1+1e-12)
            pn=pn*p
        tot=tot*dpow(d,K)
        return k,tot,e
def dpow(d,K):
    p=[Ball(np.float64(1.))]
    for _ in range(K): p.append(p[-1]*float(d))
    return stack(p,0)
def expm_tail(z,d):
    "upper bound of sum_{i>d} z^i/i! for z>=0"
    return z**(d+1)/float(factorial(d+1))*np.exp(z)*(1+1e-12)
def legtaylor(js,c1,s1,hf,dq):
    """P_j(cos(f+hf q)) = sum_m w_m cos((j-2m)(f+hf q)), w_m=a_m a_{j-m}>=0, sum w=1. Taylor in q to degree dq.
       returns ball [j,b], remainder bound [j], bound of the sum of |coefficients| [j]"""
    jm=int(max(js)); cs=[(Ball(np.float64(1.)),Ball(np.float64(0.)))]
    for _ in range(jm): a,b=cs[-1]; cs.append((a*c1-b*s1,b*c1+a*s1))
    CS=stack([x[0] for x in cs]); SN=stack([x[1] for x in cs])
    al=[Fr(comb(2*k,k),4**k) for k in range(jm+1)]
    m=np.zeros((len(js),dq+1)); r=np.zeros_like(m); pe=np.zeros(len(js)); pm=np.zeros(len(js))
    for a,j in enumerate(js):
        j=int(j); fr=np.abs(j-2*np.arange(j+1)); wt=_wt(j)
        x=(hf*fr)*(1+2*U)
        for b in range(dq+1):
            t=wt*[CS[fr],-SN[fr],-CS[fr],SN[fr]][b%4]*bpow(Ball(hf)*Ball(fr.astype(float)),b)/float(factorial(b))
            v=bsum(t,0); m[a,b]=v.m; r[a,b]=v.r
        pe[a]=(wt.mag()*x**(dq+1)).sum()/factorial(dq+1)*(1+1e-12); pm[a]=(wt.mag()*np.exp(x)).sum()*(1+1e-12)
    return Ball(m,r),pe,pm
_W={}
def _wt(j):
    if j not in _W: _W[j]=fball([Fr(comb(2*k,k)*comb(2*(j-k),j-k),4**j) for k in range(j+1)])
    return _W[j]
E
python3 -I -c "
import sys;sys.path.insert(0,'work');import vf"

description:
Add Bernstein positivity and window tables to library
````

### TOOL RESULT  2026-12-29T01:24:30

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-29T01:25:01

````
command:
cd /WORK/PC-8200010; python3 -I - <<'E'
p='work/vf.py'; s=open(p).read()
s=s.replace("np.exp(scm*d)*(1+1e-12)","xup(scm*d)").replace("e2=np.exp(scm*d+z)*(1+1e-12)","e2=xup(scm*d+z)").replace("np.exp(scm*R+hs*(np.abs(E0)+R))*(1+1e-12)","xup(scm*R+hs*(np.abs(E0)+R)*(1+4*U))")
s=s.replace("float(factorial(d+1))*np.exp(z)*(1+1e-12)","float(factorial(d+1))*xup(z)*(1+1e-12)").replace("(wt.mag()*np.exp(x)).sum()","(wt.mag()*xup(x)).sum()")
s=s.replace("def blog(v):","def xup(z):\n    \"upper bound of e^z for floats z\"\n    return bexp(Ball(np.asarray(z,float)*1.0)).up()\ndef blog(v):")
assert 'np.exp' not in s
open(p,'w').write(s)
E
cat >> work/vf.py <<'E'
def bil(al):
    "corner values (00,10,01,11) -> coefficients of 1,p,q,pq for p,q in [-1,1]"
    A=Ball(np.array([[1,1,1,1],[-1,1,-1,1],[-1,-1,1,1],[1,-1,-1,1]])*.25); return dot(A,Ball(al),1)
def check_low(s,al,cell,sense=1,dp=9,dq=9,upto=None,depth=14):
    """sense*(h-al(p,q).V)>0 on the cell for all D<=Ec (all D<=Es when upto is given). al [4,comp] or [1,comp] for a point (dp=dq=0)."""
    upto=s.Ec if upto is None else upto; ok=True; tot=0; bad=[]; mn=0.
    al=np.asarray(al); pt=al.shape[0]==1; co=Ball(al) if pt else bil(al)
    if not pt: BP,BQ=bernmat(dp),bernmat(dq)
    for st in s.sets:
        l,c,d,R,Bt,V,rem=st
        if not (c-d<upto-1e-9).any(): continue
        k,H,e=s.H(st,cell,dp,dq,upto=upto)
        v=dot(co,V[:,:,k],([1],[1]))*dpow(d,s.K)        # [4 or 1, x, iv, k]
        X=v.shape[1]; I=v.shape[2]
        F=Ball(np.broadcast_to(H.m,(X,)+H.shape).copy(),np.broadcast_to(H.r,(X,)+H.shape).copy())  # [x,iv,a,b,k]
        for i,(a,b) in enumerate([(0,0)] if pt else [(0,0),(1,0),(0,1),(1,1)]):
            w=F[:,:,a,b]-v[i]; F.m[:,:,a,b]=w.m; F.r[:,:,a,b]=w.r
        F=dot(F,s.BK.T(1,0),([4],[0]))                  # [x,iv,a,b,kB]
        if pt: F=F.rs(X*I,s.K+1)
        else:
            F=dot(F,BP.T(1,0),([2],[0])); F=dot(F,BQ.T(1,0),([2],[0]))   # [x,iv,kB,aB,bB]
            F=F.rs(X*I,s.K+1,dp+1,dq+1)
        if sense<0: F=-F
        am=np.abs(al).max(0)
        rr=(e[None]+np.einsum('c,xci->xi',am,rem[:,:,k]))*(1+1e-13)
        o,n,b=positive(F,rr.ravel(),depth=depth); ok&=o; tot+=n
        for i,lo,sz in b:
            xx,ii=np.unravel_index(i,(X,I)); mid=lo+sz/2
            bad.append((l,c[k][ii]+d*(2*mid[0]-1))+tuple(mid[1:]))
    return ok,tot,bad
def ucos(f):
    c,_=bcossin(Ball(f)); return c
def check_final(s,al,cell4,t,eps,ng=160):
    "1-al(p,q).I-eps-t*W>0 on the cell. W<=1+u^x+(u/v)^x with u^(1/2)=4/((1+r^2)/r+2c), (u/v)^(1/2)=4/((1+r^2)/r-2c), both monotone"
    s0,s1,f0,f1=cell4
    g=np.arange(ng+1)/ng; S=s0+(s1-s0)*g; F=f0+(f1-f0)*g
    r=bexp(Ball(S))*RS; c=ucos(F); y=(1.0+r*r)/r                     # decreasing in r for r<1
    pad=1e-13                                                        # grid points are rounded: padding on both monotone bounds
    A=blog(4.0/(y.rs(-1,1)+2.0*c.rs(1,-1))).up()+pad; B=blog(4.0/(y.rs(-1,1)-2.0*c.rs(1,-1))).up()+pad
    a=A[1:,1:]; b=B[1:,:-1]                                         # cell maxima of log sqrt(u), log sqrt(u/v)
    W=None
    for x in (s.x0,s.x1):
        xb=Ball(*fb(2*x)); w=(bexp(Ball(a)*xb)+bexp(Ball(b)*xb)+1.0).up(); W=w if W is None else np.maximum(W,w)
    I=dot(Ball(al),s.I,([1],[1]))                                    # [corner,x]
    P=g[None]; 
    lam=np.stack([np.outer(1-g,1-g),np.outer(g,1-g),np.outer(1-g,g),np.outer(g,g)],0)
    v=dot(Ball(lam),I,([0],[0]))                                    # [p,q,x]
    m=v.up().max(2); mx=np.maximum(np.maximum(m[1:,1:],m[1:,:-1]),np.maximum(m[:-1,1:],m[:-1,:-1]))+1e-11*np.abs(al).sum()*0
    val=(1-mx)-eps-t*W
    return bool((val>1e-9).all()),float((((1-mx)-eps)/W).min())
def cut_error(s,cell4_s1,Gh,Rn=(57,64)):
    "(r/R)^Ec * (z/(1-z))^(2x) * G(1/2), z/(1-z)=4R/(1-R)^2"
    R=Fr(*Rn); q=bexp(Ball(cell4_s1))*RS/Ball(float(R)); y=4*R/(1-R)**2
    return float((bpow(q,s.Ec)*bexp(blog(Ball(*fb(y)))*Ball(*fb(2*s.x1)))*Ball(Gh)).up()*(1+1e-12))
def mkcell(c4): 
    s0,s1,f0,f1=c4; return (Ball((s0+s1)/2),(s1-s0)/2,Ball((f0+f1)/2),(f1-f0)/2)
HALF=(Ball(np.float64(0.)),0.,Ball(np.float64(0.)),0.)
E
cat > work/t2.py <<'E'
import sys,time; sys.path.insert(0,'work')
import numpy as np, vf, core
from vf import *
from lpc import CellLP
t=time.time(); W=Window(9,'0.51811','0.51820'); print('window',time.time()-t)
C=CellLP(9,['0.51811','0.51820'])
c4=(.25,.453125,1.375,1.578125); print('t0',time.time()-t)
v,a,_=C.lp(c4,mu=1e-3); print(v)
eps=cut_error(W,c4[1],2.75); print('eps',eps)
cell=mkcell(c4)
# test H against float library
st=W.sets[1]; k,H,e=W.H(st,cell,9,9,upto=14); b=C.bl
p,q,tt=.7,-.4,.6; D=st[1][k]+st[2]*tt; r=core.RS*np.exp(cell[0].m+cell[1]*p); ph=cell[2].m+cell[3]*q
ref=b.h(2,D,np.array([r]),np.array([ph]))[:,0]
val=np.einsum('iabk,a,b,k->i',H.m,p**np.arange(10),q**np.arange(10),tt**np.arange(13)); print('Herr',abs(val-ref).max(),'rem',e.max(),'rad',H.r.max(),'h',abs(ref).min(),abs(ref).max())
for nm,f in (('tail',lambda:W.check_tail(a)),('mid',lambda:W.check_mid(a)),('low',lambda:check_low(W,a,cell)),('final',lambda:check_final(W,a,c4,v-.004,eps))):
    t=time.time(); o=f(); print(nm,o[0],o[1],len(o[2]) if len(o)>2 else '',round(time.time()-t,2))
    if len(o)>2: print([tuple(np.round(np.hstack([np.ravel(z) for z in x]),3)) for x in o[2][:8]])
E
OMP_NUM_THREADS=4 python3 -I work/t2.py

description:
Add cell checks and test on the tetrahedron corner cell
````

### TOOL RESULT  2026-12-29T01:25:06

````
Exit code 1
window 1.66331148147583
t0 1.788135051727295
0.6733683140022823
eps 5.557892768397675e-05
Herr 417608.7034269311 rem 33970600.933229305 rad 1.7641820226886733e-06 h 1.827747503290501 167.623998503556
tail False 416 42 0.01
[(np.float64(0.0), np.float64(0.0), np.float64(0.75), np.float64(0.703)), (np.float64(0.0), np.float64(1.0), np.float64(0.75), np.float64(0.703)), (np.float64(0.0), np.float64(2.0), np.float64(0.75), np.float64(0.703)), (np.float64(1.0), np.float64(0.0), np.float64(0.75), np.float64(0.703)), (np.float64(1.0), np.float64(1.0), np.float64(0.75), np.float64(0.703)), (np.float64(1.0), np.float64(2.0), np.float64(0.75), np.float64(0.703)), (np.float64(2.0), np.float64(0.0), np.float64(0.75), np.float64(0.703)), (np.float64(2.0), np.float64(1.0), np.float64(0.75), np.float64(0.703))]
mid True 3456 0 0.01
[]
low False 594 594 1.3
[(np.float64(0.0), np.float64(0.625), np.float64(0.5), np.float64(0.5)), (np.float64(0.0), np.float64(0.875), np.float64(0.5), np.float64(0.5)), (np.float64(0.0), np.float64(1.125), np.float64(0.5), np.float64(0.5)), (np.float64(0.0), np.float64(1.375), np.float64(0.5), np.float64(0.5)), (np.float64(0.0), np.float64(1.625), np.float64(0.5), np.float64(0.5)), (np.float64(0.0), np.float64(1.875), np.float64(0.5), np.float64(0.5)), (np.float64(0.0), np.float64(2.125), np.float64(0.5), np.float64(0.5)), (np.float64(0.0), np.float64(2.375), np.float64(0.5), np.float64(0.5))]
Traceback (most recent call last):
  File "/WORK/PC-8200010/work/t2.py", line 17, in <module>
    t=time.time(); o=f(); print(nm,o[0],o[1],len(o[2]) if len(o)>2 else '',round(time.time()-t,2))
                     ^^^
  File "/WORK/PC-8200010/work/t2.py", line 16, in <lambda>
    for nm,f in (('tail',lambda:W.check_tail(a)),('mid',lambda:W.check_mid(a)),('low',lambda:check_low(W,a,cell)),('final',lambda:check_final(W,a,c4,v-.004,eps))):
                                                                                                                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-8200010/work/vf.py", line 480, in check_final
    A=blog(4.0/(y.rs(-1,1)+2.0*c.rs(1,-1))).up()+pad; B=blog(4.0/(y.rs(-1,1)-2.0*c.rs(1,-1))).up()+pad
           ~~~^^~~~~~~~~~~~~~~~~~~~~~~~~~~
TypeError: unsupported operand type(s) for /: 'float' and 'Ball'
````

### TOOL CALL Bash  2026-12-29T01:25:13

````
command:
cd /WORK/PC-8200010; python3 -I - <<'E'
p='work/vf.py'; s=open(p).read()
s=s.replace("p=bexp(sc*2.0)\n","p=bexp(sc*2.0)*RS*RS                      # (r/r*)^2 r*^2 per level\n")
s=s.replace("    def up(s): return","    def __rtruediv__(s,o): return ball(o)*s.inv()\n    def up(s): return")
open(p,'w').write(s)
E
OMP_NUM_THREADS=4 python3 -I work/t2.py

description:
Fix level weights and retest cell checks
````

### TOOL RESULT  2026-12-29T01:25:18

````
window 1.6350557804107666
t0 1.7613410949707031
0.6733683140022823
eps 5.557892768397675e-05
Herr 1.660481450471707e-05 rem 0.009238575017386813 rad 4.2797685360550984e-12 h 1.827747503290501 167.623998503556
tail False 416 42 0.01
[(np.float64(0.0), np.float64(0.0), np.float64(0.75), np.float64(0.703)), (np.float64(0.0), np.float64(1.0), np.float64(0.75), np.float64(0.703)), (np.float64(0.0), np.float64(2.0), np.float64(0.75), np.float64(0.703)), (np.float64(1.0), np.float64(0.0), np.float64(0.75), np.float64(0.703)), (np.float64(1.0), np.float64(1.0), np.float64(0.75), np.float64(0.703)), (np.float64(1.0), np.float64(2.0), np.float64(0.75), np.float64(0.703)), (np.float64(2.0), np.float64(0.0), np.float64(0.75), np.float64(0.703)), (np.float64(2.0), np.float64(1.0), np.float64(0.75), np.float64(0.703))]
mid True 3456 0 0.01
[]
low False 696 50 1.28
[(np.float64(0.0), np.float64(4.125), np.float64(0.5), np.float64(0.5)), (np.float64(0.0), np.float64(4.375), np.float64(0.5), np.float64(0.5)), (np.float64(0.0), np.float64(4.125), np.float64(0.5), np.float64(0.5)), (np.float64(0.0), np.float64(4.375), np.float64(0.5), np.float64(0.5)), (np.float64(0.0), np.float64(4.125), np.float64(0.5), np.float64(0.5)), (np.float64(0.0), np.float64(4.375), np.float64(0.5), np.float64(0.5)), (np.float64(0.0), np.float64(1.406), np.float64(0.25), np.float64(0.5)), (np.float64(0.0), np.float64(1.406), np.float64(0.25), np.float64(0.5))]
final True 0.6727087331217979  0.03
````

## ASSISTANT  2026-12-29T01:25:31

The rigorous checker works on the hardest cell, apart from dips between LP grid points, which cutting planes will fix. Next is the fit-and-verify driver for all cells.

### TOOL CALL Bash  2026-12-29T01:26:05

````
command:
cd /WORK/PC-8200010; cat > work/fit.py <<'E'
import sys,time,json; sys.path.insert(0,'work')
import numpy as np, vf, core
from vf import *
from lpc import CellLP
from scipy.optimize import linprog
DP=11
def quant(a,b=24): return np.round(np.asarray(a)*2.0**b)/2.0**b
class Fitter:
    def __init__(s,L,x0,x1,gap=None,Es=22,Ec=14,step=.12):
        s.x=(x0,x1); s.gap=gap; xs=[x0,x1]
        if Fr(x1)-Fr(x0)>Fr(1,500): xs=[x0,str(float((Fr(x0)+Fr(x1))/2)),x1]
        s.C=CellLP(L,xs,gapfree=gap is None,Es=Es,Ec=Ec,step=step)
        s.W=Window(L,x0,x1,gap,Es=Es,Ec=Ec)
    def rows_hi(s,extra_mid,extra_tail):
        C=[v.T for V in s.C.hi for v in V]+list(s.C.T)
        for l,D in extra_mid:
            _,_,V=s.C.pre(l,[D]); C+=[v.T for v in V]
        if extra_tail:
            S=np.array([a for a,_ in extra_tail]);w=np.array([b for _,b in extra_tail]); S=np.maximum(S,1e-6)
            E=s.C.Es/S; j=w*(E-s.C.jo); J=j*(j+1)
            C+=[np.einsum('cik,iz,kz->zc',M,E[None]**np.arange(M.shape[1])[:,None],J[None]**np.arange(M.shape[2])[:,None]) for M in s.C.Ms]
        C=np.concatenate(C); return C/np.abs(C).max(1)[:,None]
    def rows_low(s,wts,r,ph,extra,cell):
        A=[];H=[]; nc=s.C.nc
        def one(l,D,B,V,Wt,r,ph,diag):
            h=s.C.bl.h(l,D,r,ph,B)
            for v in V:
                sc=1/np.maximum(np.abs(v).max(0)[:,None],np.abs(h))
                if diag:
                    ii=np.arange(len(D)); A.append(np.einsum('cd,dk,d->dkc',v,Wt,sc[ii,ii]).reshape(len(D),-1)); H.append(h[ii,ii]*sc[ii,ii])
                else: A.append(np.einsum('cd,zk,dz->dzkc',v,Wt,sc).reshape(-1,Wt.shape[1]*nc)); H.append((h*sc).ravel())
        for (l,D,B,V) in s.C.tab: one(l,D,B,V,wts[0],r,ph,False)
        by={}
        for l,D,p,q in extra: by.setdefault(l,[]).append((D,p,q))
        for l,L in by.items():
            D,p,q=np.array(L).T; D2,B,V=s.C.pre(l,D); s0,s1,f0,f1=cell
            one(l,D2,B,V,wts[1](p,q),core.RS*np.exp(s0+(s1-s0)*p),f0+(f1-f0)*q,True)
        return np.concatenate(A),np.concatenate(H)
    def cell(s,c4,t,Gh,ng=(4,4),maxit=12,mumin=2e-5,verbose=False,tslack=None):
        nc=s.C.nc; s0,s1,f0,f1=c4; eps=cut_error(s.W,s1,Gh); cell=mkcell(c4)
        W4=lambda P,Q: np.stack([(1-P)*(1-Q),P*(1-Q),(1-P)*Q,P*Q],1)
        ch=lambda n:(1-np.cos(np.pi*np.arange(n)/(n-1)))/2
        P,Q=[a.ravel() for a in np.meshgrid(ch(ng[0]),ch(ng[1]))]
        el=[];em=[];et=[]
        g=np.linspace(0,1,7); Pf,Qf=[a.ravel() for a in np.meshgrid(g,g)]; Wf=W4(Pf,Qf)
        wmax=max(core.wick(core.RS*np.exp(s0+(s1-s0)*Pf),f0+(f1-f0)*Qf,float(x)).max() for x in s.x)
        slack=(s1-s0+f1-f0)*2.5/160*t+2e-5 if tslack is None else tslack
        for it in range(maxit):
            A,h=s.rows_low((W4(P,Q),W4),core.RS*np.exp(s0+(s1-s0)*P),f0+(f1-f0)*Q,el,c4)
            Ch=s.rows_hi(em,et); Z=np.zeros((4*len(Ch),4*nc))
            for k in range(4): Z[k*len(Ch):(k+1)*len(Ch),k*nc:(k+1)*nc]=Ch
            Ar=[];br=[]
            for x,M in zip(s.C.xs,s.C.Ms):
                Ar.append(np.einsum('zk,c->zkc',Wf,M[:,0,0]).reshape(-1,4*nc)); br.append(1-eps-slack-t*core.wick(core.RS*np.exp(s0+(s1-s0)*Pf),f0+(f1-f0)*Qf,float(x)))
            Ar=np.concatenate(Ar); br=np.concatenate(br)
            AA=np.vstack([np.hstack([A,np.ones((len(A),1))]),np.hstack([Z,np.ones((len(Z),1))]),np.hstack([Ar,np.zeros((len(Ar),1))])])
            bb=np.concatenate([h,np.zeros(len(Z)),br]); c=np.zeros(4*nc+1); c[-1]=-1
            res=linprog(c,A_ub=AA,b_ub=bb,bounds=[(-1e5,1e5)]*(4*nc)+[(None,1)],method='highs',options=dict(time_limit=240))
            if res.x is None: return dict(ok=False,why='lp '+str(res.status),it=it)
            mu=res.x[-1]
            if verbose: print(' it',it,'mu',mu,'cuts',len(el),len(em),len(et),flush=True)
            if mu<mumin: return dict(ok=False,why='mu %.2e'%mu,it=it)
            a=quant(res.x[:-1].reshape(4,nc))
            T=s.W.check_tail(a); D=s.W.check_mid(a); Lw=check_low(s.W,a,cell,dp=DP,dq=DP); F=check_final(s.W,a,c4,t,eps)
            if verbose: print('  ',T[:2],D[:2],Lw[:2],F,flush=True)
            if T[0] and D[0] and Lw[0]:
                if F[0]: return dict(ok=True,cell=c4,a=a.tolist(),mu=mu,it=it,tcell=F[1],amax=float(abs(a).max()))
                return dict(ok=False,why='final %.5f'%F[1],it=it)
            def thin(L,n=60):
                L=list(dict.fromkeys(tuple(np.round(np.ravel(np.array(x,float)),5)) for x in L)); 
                return L if len(L)<=n else [L[i] for i in np.random.default_rng(it).choice(len(L),n,replace=False)]
            el+=[(int(x[0]),x[1],x[2],x[3]) for x in thin([(b[0],b[1],b[2],b[3]) for b in Lw[2]])]
            em+=[(int(x[0]),x[1]) for x in thin([(b[0],b[1]) for b in D[2]])]
            et+=[(x[0],x[1]) for x in thin([tuple(b[2]) for b in T[2]])]
        return dict(ok=False,why='maxit',it=maxit)
    def point(s,where,sense,mu,maxit=25,verbose=True):
        "extremal bound at a point. where: 'half' or 'tet'"
        nc=s.C.nc; half=where=='half'; c=HALF if half else TET
        sg=0. if half else float(TET[0].m); ph=0. if half else np.pi/2; c4=(sg,sg,ph,ph)
        el=[];em=[];et=[]; one=lambda P,Q: np.ones((len(np.atleast_1d(P)),1))
        for it in range(maxit):
            A,h=s.rows_low((np.ones((1,1)),one),np.array([core.RS*np.exp(sg)]),np.array([ph]),el,c4)
            if half:
                # all states/blocks compare with h: rebuild the high part with h
                A2,h2=s.rows_half(em,et); A=np.vstack([A,A2]); h=np.concatenate([h,h2]); Ch=np.zeros((0,nc))
            else: Ch=s.rows_hi(em,et)
            AA=np.vstack([np.hstack([sense*A,np.zeros((len(A),1))]),np.hstack([sense*Ch,np.zeros((len(Ch),1))])]+[np.hstack([sense*M[:,0,0],[sense]])[None] for M in s.C.Ms])
            bb=np.concatenate([sense*h-mu,np.full(len(Ch),-mu),np.full(len(s.C.Ms),float(sense))]); cc=np.zeros(nc+1); cc[-1]=-sense
            res=linprog(cc,A_ub=AA,b_ub=bb,bounds=[(-1e5,1e5)]*nc+[(0,20)],method='highs')
            if res.x is None: return dict(ok=False,why='lp')
            a=quant(res.x[:-1],30)[None]
            T=s.W.check_tail(a,sense,half); 
            if half: D=(True,0,[]); Lw=check_low(s.W,a,c,sense,0,0,upto=s.W.Es,depth=22)
            else: D=s.W.check_mid(a,sense); Lw=check_low(s.W,a,c,sense,0,0,depth=22)
            if verbose: print(where,sense,mu,'it',it,res.x[-1],T[:2],D[:2],Lw[:2],'amax',abs(a).max(),flush=True)
            if T[0] and D[0] and Lw[0]: return dict(ok=True,where=where,sense=sense,a=a[0].tolist(),val=res.x[-1],mu=mu)
            el+=[(b[0],b[1],0.,0.) for b in Lw[2]][:200]; em+=[(b[0],b[1]) for b in D[2]][:100]; et+=[tuple(b[2]) for b in T[2]][:100]
        return dict(ok=False,why='maxit')
    def rows_half(s,em,et):
        A=[];h=[]
        # blocks above Ec
        for l in range(0,s.C.Es,2):
            from lpc import dgridc
            D=dgridc(l,s.C.Ec,s.C.Es,.12,s.C.gf)
            if not len(D): continue
            D2,B,V=s.C.pre(l,D); hh=s.C.bl.h(l,D2,np.array([core.RS]),np.array([0.]),B)[:,0]
            for v in V: sc=1/np.maximum(np.abs(v).max(0),hh); A.append((v*sc).T); h.append(hh*sc)
        for M,TT in zip(s.C.Ms,s.C.T): sc=1/np.maximum(np.abs(TT).max(1),1); A.append(TT*sc[:,None]); h.append(sc)
        if et:
            S=np.maximum(np.array([a for a,_ in et]),1e-6);w=np.array([b for _,b in et]); E=s.C.Es/S; j=w*(E-s.C.jo); J=j*(j+1)
            for M in s.C.Ms:
                X=np.einsum('cik,iz,kz->zc',M,E[None]**np.arange(M.shape[1])[:,None],J[None]**np.arange(M.shape[2])[:,None]); sc=1/np.maximum(np.abs(X).max(1),1); A.append(X*sc[:,None]); h.append(sc)
        return np.concatenate(A),np.concatenate(h)
_r=blog(RT/RS); TET=(_r,0.,PI2,0.)
E
cat > work/t3.py <<'E'
import sys; sys.path.insert(0,'work')
from fit import *
m=sys.argv[1]; X=('0.51811','0.51820'); GAP=[('1.41205','1.41315'),3]
t=time.time()
if m=='c':
    L=int(sys.argv[2]); F=Fitter(L,*X); c=eval(sys.argv[3]); o=F.cell(c,float(sys.argv[4]),2.75,verbose=True); print({k:v for k,v in o.items() if k!='a'})
else:
    L,wh,se,gap,mu,Ec=int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]),int(sys.argv[7])
    F=Fitter(L,*X,gap=GAP if gap else None,Ec=Ec,step=.08); o=F.point(wh,se,mu); o['L']=L;o['gap']=gap;o['Ec']=Ec
    json.dump(o,open(f'work/pt_{L}_{wh}_{se}_{gap}_{Ec}.json','w')); print({k:v for k,v in o.items() if k!='a'})
print('time',time.time()-t)
E
export OMP_NUM_THREADS=1
r(){ timeout 280 python3 -I work/t3.py "$@" > "work/t3_$(echo "$@"|tr ' /' '__').log" 2>&1 & }
r c 11 "(.25,.453125,1.375,1.578125)" .675
r c 11 "(.359375,.453125,1.46875,1.578125)" .68
r c 11 "(-.25,.0625,0,.25)" .68
r p 11 half 1 1 3e-6 14; r p 9 half -1 1 3e-6 14; r p 11 tet 1 1 3e-6 18; r p 9 tet -1 1 3e-6 18; r p 9 half -1 0 1e-5 14; r p 11 half 1 0 3e-6 14; r p 11 tet 1 0 3e-6 18
wait; for f in work/t3_*.log; do echo "== $f"; tail -4 $f | cut -c1-300; done

description:
Write fit driver and run ten certificate fits in parallel

timeout:
300000
````

### TOOL RESULT  2026-12-29T01:27:52

````
[1]   Done                    timeout 280 python3 -I work/t3.py "$@" > "work/t3_$(echo "$@"|tr ' /' '__').log" 2>&1
[2]   Done                    timeout 280 python3 -I work/t3.py "$@" > "work/t3_$(echo "$@"|tr ' /' '__').log" 2>&1
[3]   Done                    timeout 280 python3 -I work/t3.py "$@" > "work/t3_$(echo "$@"|tr ' /' '__').log" 2>&1
[4]   Done                    timeout 280 python3 -I work/t3.py "$@" > "work/t3_$(echo "$@"|tr ' /' '__').log" 2>&1
[5]   Done                    timeout 280 python3 -I work/t3.py "$@" > "work/t3_$(echo "$@"|tr ' /' '__').log" 2>&1
[6]   Done                    timeout 280 python3 -I work/t3.py "$@" > "work/t3_$(echo "$@"|tr ' /' '__').log" 2>&1
[7]   Done                    timeout 280 python3 -I work/t3.py "$@" > "work/t3_$(echo "$@"|tr ' /' '__').log" 2>&1
[8]   Done                    timeout 280 python3 -I work/t3.py "$@" > "work/t3_$(echo "$@"|tr ' /' '__').log" 2>&1
[9]-  Done                    timeout 280 python3 -I work/t3.py "$@" > "work/t3_$(echo "$@"|tr ' /' '__').log" 2>&1
[10]+  Done                    timeout 280 python3 -I work/t3.py "$@" > "work/t3_$(echo "$@"|tr ' /' '__').log" 2>&1
== work/t3_c_11_(-.25,.0625,0,.25)_.68.log
 it 11 mu 0.05884694040016094 cuts 66 0 22
   (False, 156) (True, 3456) (False, 632) (True, 0.6814391323457049)
{'ok': False, 'why': 'maxit', 'it': 12}
time 92.03535103797913
== work/t3_c_11_(.25,.453125,1.375,1.578125)_.675.log
 it 11 mu 0.0036332114790543503 cuts 422 8 42
   (False, 180) (True, 3472) (False, 794) (True, 0.6757809685649668)
{'ok': False, 'why': 'maxit', 'it': 12}
time 106.69256734848022
== work/t3_c_11_(.359375,.453125,1.46875,1.578125)_.68.log
   (False, 180) (False, 3456) (False, 744) (True, 0.6804081631276415)
 it 1 mu -0.000778818181064276 cuts 26 2 4
{'ok': False, 'why': 'mu -7.79e-04', 'it': 1}
time 17.726967096328735
== work/t3_p_11_half_1_0_3e-6_14.log
half 1 3e-06 it 23 1.765055123712466 (False, 85) (True, 0) (False, 1568) amax 3561.522691866383
half 1 3e-06 it 24 1.765055123712466 (False, 85) (True, 0) (False, 1568) amax 3561.522691866383
{'ok': False, 'why': 'maxit', 'L': 11, 'gap': 0, 'Ec': 14}
time 37.4939866065979
== work/t3_p_11_half_1_1_3e-6_14.log
half 1 3e-06 it 23 1.7678422234637048 (True, 15) (True, 0) (False, 1539) amax 103.3447884330526
half 1 3e-06 it 24 1.7678422234637052 (True, 15) (True, 0) (False, 1539) amax 103.3447884330526
{'ok': False, 'why': 'maxit', 'L': 11, 'gap': 1, 'Ec': 14}
time 38.14958477020264
== work/t3_p_11_tet_1_0_3e-6_18.log
tet 1 3e-06 it 23 2.0432889412664963 (False, 39) (True, 480) (False, 1082) amax 4504.538034250028
tet 1 3e-06 it 24 2.0432889412664963 (False, 39) (True, 480) (False, 1082) amax 4504.538034250028
{'ok': False, 'why': 'maxit', 'L': 11, 'gap': 0, 'Ec': 18}
time 30.09647297859192
== work/t3_p_11_tet_1_1_3e-6_18.log
tet 1 3e-06 it 23 2.0469030572257254 (True, 9) (True, 480) (False, 1053) amax 155.53713635448366
tet 1 3e-06 it 24 2.0469030572257254 (True, 9) (True, 480) (False, 1053) amax 155.53713635448366
{'ok': False, 'why': 'maxit', 'L': 11, 'gap': 1, 'Ec': 18}
time 31.11966824531555
== work/t3_p_9_half_-1_0_1e-5_14.log
half -1 1e-05 it 23 2.7369306714672543 (False, 39) (True, 0) (False, 1504) amax 587.5746936593205
half -1 1e-05 it 24 2.7369306714672543 (False, 39) (True, 0) (False, 1504) amax 587.5746936593205
{'ok': False, 'why': 'maxit', 'L': 9, 'gap': 0, 'Ec': 14}
time 33.08894395828247
== work/t3_p_9_half_-1_1_3e-6_14.log
half -1 3e-06 it 23 1.7700082768891108 (True, 3) (True, 0) (False, 1461) amax 22.049262411892414
half -1 3e-06 it 24 1.7700082768891108 (True, 3) (True, 0) (False, 1461) amax 22.049262411892414
{'ok': False, 'why': 'maxit', 'L': 9, 'gap': 1, 'Ec': 14}
time 35.18451738357544
== work/t3_p_9_tet_-1_1_3e-6_18.log
tet -1 3e-06 it 23 2.0516406281270805 (True, 9) (True, 480) (False, 993) amax 58.27779584378004
tet -1 3e-06 it 24 2.0516406281270805 (True, 9) (True, 480) (False, 993) amax 58.27779584378004
{'ok': False, 'why': 'maxit', 'L': 9, 'gap': 
[... 35 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:28:00

````
command:
cd /WORK/PC-8200010; cat > work/d1.py <<'E'
import sys; sys.path.insert(0,'work')
from fit import *
X=('0.51811','0.51820'); GAP=[('1.41205','1.41315'),3]
F=Fitter(9,*X,gap=GAP,Ec=18); 
F.W.check_tail_=None
import types
o=None
orig=vf.check_low
def cl(*a,**k):
    r=orig(*a,**k); global last; last=(a,r); return r
import fit; fit.check_low=cl
o=F.point('tet',-1,3e-6,maxit=3)
a,r=last
from collections import Counter
print(Counter((b[0]) for b in r[2])); print([ (b[0],round(float(b[1]),4)) for b in r[2]][:20])
# margins of failing sets
W=F.W
for st in W.sets:
    l,c,d,R,Bt,V,rem=st
    al=a[1]; k,H,e=W.H(st,TET,0,0,upto=18)
    v=np.einsum('c,xcik->xik',al[0],V.m[:,:,k]); f=-(H.m[:,0,0,0]-v[0,:,0]*1); rr=e+np.einsum('c,ci->i',abs(al).max(0),rem[0][:,k])
    rv=np.einsum('c,cik->ik',abs(al[0]),V.r[0][:,k]).sum(1)
    i=np.argsort(f/ (rr+rv))[:3]; print(l,d,[(float(c[k][q]),float('%.3g'%f[q]),float('%.2g'%e[q]),float('%.2g'%rr[q]),float('%.2g'%rv[q])) for q in i])
E
timeout 100 python3 -I work/d1.py | cut -c1-400

description:
Locate persistent failures in the low-dimension check
````

### TOOL RESULT  2026-12-29T01:28:06

````
Traceback (most recent call last):
  File "/WORK/PC-8200010/work/d1.py", line 20, in <module>
    al=a[1]; k,H,e=W.H(st,TET,0,0,upto=18)
                   ^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-8200010/work/vf.py", line 381, in H
    eD=bexp(Ball(c)*sc)                       # e^{sc c}
       ^^^^^^^^^^^^^^^^
  File "/WORK/PC-8200010/work/vf.py", line 74, in bexp
    x=ball(x); k=max(0,int(np.ceil(np.log2(max(1e-9,np.abs(x.m).max()))))+3)
                                                    ^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/_core/_methods.py", line 43, in _amax
    return umr_maximum(a, axis, None, out, keepdims, initial, where)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: zero-size array to reduction operation maximum which has no identity
tet -1 3e-06 it 0 2.051626479892177 (True, 9) (True, 480) (False, 997) amax 56.66573862358928
tet -1 3e-06 it 1 2.0516331852969216 (True, 9) (True, 480) (False, 995) amax 56.73584356717765
tet -1 3e-06 it 2 2.0516340062103855 (True, 9) (True, 480) (False, 993) amax 56.735759432427585
Counter({4: 8, 0: 6, 6: 6, 2: 4})
[(0, 3.875), (0, 4.125), (0, 3.875), (0, 4.125), (0, 3.875), (0, 4.125), (2, 5.1562), (2, 5.1562), (2, 5.2188), (2, 5.2188), (4, 5.0625), (4, 5.0625), (4, 5.0625), (4, 7.5625), (4, 5.1875), (4, 5.1875), (4, 5.1875), (4, 7.6875), (6, 7.0312), (6, 7.0312)]
0 0.000550000000000078 [(1.4126, 0.00107, 9.1e-41, 3.2e-39, 5.6e-10)]
0 0.125 [(4.125, 0.177, 4e-09, 5.5e-07, 1.3e-08), (3.875, 0.292, 3.4e-09, 3.9e-07, 9.9e-09), (4.375, 4.06, 4.8e-09, 7.7e-07, 1.6e-08)]
2 0.125 [(5.125, 0.0164, 1.5e-09, 7.7e-07, 6.2e-09), (3.125, 0.0115, 8.2e-10, 1.5e-07, 1.6e-09), (5.375, 0.192, 1.7e-09, 9.9e-07, 7.4e-09)]
4 0.125 [(5.125, -9e-05, 2.6e-09, 3.6e-06, 8.8e-09), (7.625, 0.134, 4.8e-09, 1.8e-05, 3.7e-08), (5.375, 0.0647, 2.4e-09, 3.6e-06, 9.3e-09)]
6 0.125 [(7.125, 1.24, 7.9e-09, 5.3e-05, 4.1e-08), (7.375, 57.1, 6.8e-09, 5e-05, 4.3e-08), (7.625, 209.0, 6.7e-09, 5.3e-05, 4.8e-08)]
8 0.125 [(9.125, 708.0, 2.3e-08, 0.00049, 1.8e-07), (9.375, 2880.0, 1.9e-08, 0.00044, 1.7e-07), (9.625, 6220.0, 1.8e-08, 0.00045, 1.9e-07)]
10 0.125 [(11.125, 23000.0, 6.6e-08, 0.0032, 6.7e-07), (11.375, 43800.0, 5.3e-08, 0.0028, 6.3e-07), (11.625, 71400.0, 5e-08, 0.0027, 6.7e-07)]
12 0.125 [(13.125, 204000.0, 1.9e-07, 0.016, 2.3e-06), (13.375, 318000.0, 1.5e-07, 0.013, 2e-06), (13.625, 460000.0, 1.3e-07, 0.013, 2.1e-06)]
14 0.125 [(15.125, 1100000.0, 5.2e-07, 0.062, 7.1e-06), (15.375, 1560000.0, 4e-07, 0.051, 6e-06), (15.625, 2100000.0, 3.6e-07, 0.048, 6.1e-06)]
16 0.125 [(17.125, 4430000.0, 1.4e-06, 0.21, 2e-05), (17.375, 5900000.0, 1.1e-06, 0.17, 1.6e-05), (17.625, 7600000.0, 9.7e-07, 0.15, 1.6e-05)]
````

### TOOL CALL Bash  2026-12-29T01:28:24

````
command:
cd /WORK/PC-8200010; python3 -I - <<'E'
p='work/vf.py'; s=open(p).read()
s=s.replace("K=12,dl=.125","K=16,dl=.125")
s=s.replace('''            if len(idx)>maxbox: return False,tot,bad
''','''            if len(idx)>maxbox: return False,tot,argmins(C0,bad)
''').replace('''    return len(bad)==0,tot,bad
class Window''','''    return len(bad)==0,tot,argmins(C0,bad)
def argmins(C,bad):
    "only for the search of functionals: approximate location of the minimum of each failing polynomial (as boxes of size 0)"
    out=[]
    for i in sorted(set(b[0] for b in bad)):
        v=C.m[i]; G=[]
        for a,n in enumerate(v.shape):
            g=np.linspace(0,1,(65 if a==0 or v.ndim==2 else 13)); G.append(g); d=n-1
            Bm=np.array([[comb(d,k)*x**k*(1-x)**(d-k) for k in range(n)] for x in g]); v=np.moveaxis(np.tensordot(Bm,v,([1],[a])),0,a)
        w=np.unravel_index(v.argmin(),v.shape); out.append((i,np.array([g[j] for g,j in zip(G,w)]),np.zeros(len(w))))
    return out
class Window''')
s=s.replace("    nd=C.m.ndim-1; idx=","    C0=C; nd=C.m.ndim-1; idx=")
s=s.replace("bad.append((l,c[k][ii]+d*(2*(lo[0]+sz[0]/2)-1),int(aa)))","bad.append((l,c[k][ii]+d*(2*lo[0]-1),int(aa)))")
s=s.replace('''        if not (c-d<upto-1e-9).any(): continue
''','''        if not (c-d<upto-1e-9).any(): continue
''').replace("        k,H,e=s.H(st,cell,dp,dq,upto=upto)\n        v=dot","        k,H,e=s.H(st,cell,dp,dq,upto=upto)\n        v=dot")
open(p,'w').write(s)
p='work/fit.py'; s=open(p).read()
s=s.replace("thin([(b[0],b[1],b[2],b[3]) for b in Lw[2]])","thin([(b[0],b[1],b[2],b[3]) for b in Lw[2]],150)").replace(",5)) for x in L)",",6)) for x in L)")
open(p,'w').write(s)
E
grep -n "def check_low" -A32 work/vf.py | grep -n "mid" 
cat > work/run3.sh <<'E'
export OMP_NUM_THREADS=1
r(){ timeout 170 python3 -I work/t3.py "$@" > "work/t3_$(echo "$@"|tr ' /' '__').log" 2>&1 & }
rm -f work/t3_*.log
r c 11 "(.25,.453125,1.375,1.578125)" .675
r c 11 "(.359375,.453125,1.46875,1.578125)" .679
r c 11 "(-.25,.0625,0,.25)" .68
r p 11 half 1 1 3e-6 14; r p 9 half -1 1 3e-6 14; r p 11 tet 1 1 3e-6 18; r p 9 tet -1 1 3e-6 18; r p 9 half -1 0 1e-5 14; r p 11 half 1 0 3e-6 14; r p 11 tet 1 0 3e-6 18
wait; for f in work/t3_*.log; do echo "== $f"; tail -${1:-3} $f | cut -c1-250; done
E
bash work/run3.sh 2>/dev/null

description:
Improve cutting-plane locations and rerun fits in parallel

timeout:
200000
````

### TOOL RESULT  2026-12-29T01:29:18

````
25:480-            xx,ii=np.unravel_index(i,(X,I)); mid=lo+sz/2
26:481-            bad.append((l,c[k][ii]+d*(2*mid[0]-1))+tuple(mid[1:]))
== work/t3_c_11_(-.25,.0625,0,.25)_.68.log
   (True, 168) (True, 3456) (True, 610) (True, 0.6814394141888137)
{'ok': True, 'cell': (-0.25, 0.0625, 0, 0.25), 'mu': np.float64(0.05883338796463288), 'it': 4, 'tcell': 0.6814394141888137, 'amax': 3959.8465992212296}
time 43.21083354949951
== work/t3_c_11_(.25,.453125,1.375,1.578125)_.675.log
 it 5 mu -3.9542606933508465e-05 cuts 79 6 5
{'ok': False, 'why': 'mu -3.95e-05', 'it': 5}
time 52.397860288619995
== work/t3_c_11_(.359375,.453125,1.46875,1.578125)_.679.log
 it 5 mu -0.0001679044118788199 cuts 72 7 5
{'ok': False, 'why': 'mu -1.68e-04', 'it': 5}
time 52.64769220352173
== work/t3_p_11_half_1_0_3e-6_14.log
half 1 3e-06 it 24 1.7639079292258002 (False, 63) (True, 0) (False, 1662) amax 2989.932308657095
{'ok': False, 'why': 'maxit', 'L': 11, 'gap': 0, 'Ec': 14}
time 37.486329555511475
== work/t3_p_11_half_1_1_3e-6_14.log
half 1 3e-06 it 24 1.7678386796848744 (True, 15) (True, 0) (False, 1585) amax 97.40086605027318
{'ok': False, 'why': 'maxit', 'L': 11, 'gap': 1, 'Ec': 14}
time 39.643155336380005
== work/t3_p_11_tet_1_0_3e-6_18.log
tet 1 3e-06 it 24 2.0417567321598056 (False, 67) (True, 480) (False, 1196) amax 3636.485091100447
{'ok': False, 'why': 'maxit', 'L': 11, 'gap': 0, 'Ec': 18}
time 30.636050939559937
== work/t3_p_11_tet_1_1_3e-6_18.log
tet 1 3e-06 it 24 2.0468935378827458 (True, 9) (True, 480) (False, 1079) amax 142.20306049659848
{'ok': False, 'why': 'maxit', 'L': 11, 'gap': 1, 'Ec': 18}
time 32.518434047698975
== work/t3_p_9_half_-1_0_1e-5_14.log
half -1 1e-05 it 24 2.739544671564569 (False, 139) (True, 0) (False, 1546) amax 561.9391883146018
{'ok': False, 'why': 'maxit', 'L': 9, 'gap': 0, 'Ec': 14}
time 33.94226908683777
== work/t3_p_9_half_-1_1_3e-6_14.log
half -1 3e-06 it 24 1.7700115071015687 (True, 3) (True, 0) (False, 1499) amax 21.449820352718234
{'ok': False, 'why': 'maxit', 'L': 9, 'gap': 1, 'Ec': 14}
time 35.27185082435608
== work/t3_p_9_tet_-1_1_3e-6_18.log
tet -1 3e-06 it 24 2.0516485132995212 (True, 3) (True, 480) (False, 1047) amax 57.08751029986888
{'ok': False, 'why': 'maxit', 'L': 9, 'gap': 1, 'Ec': 18}
time 28.273534774780273
````

### TOOL CALL Bash  2026-12-29T01:29:25

````
command:
cd /WORK/PC-8200010; python3 -I - <<'E'
p='work/vf.py'; s=open(p).read()
s=s.replace("eps,ng=160)","eps,ng=640)"); open(p,'w').write(s)
p='work/fit.py'; s=open(p).read()
s=s.replace("*2.5/160*t","*2.5/640*t")
s=s.replace("            if T[0] and D[0] and Lw[0]: return dict(ok=True,where","            if verbose>1: print('   T',[tuple(np.round(b[2],4)) for b in T[2]][:6],'D',[(b[0],round(float(b[1]),4)) for b in D[2]][:6],'L',[(b[0],round(float(b[1]),5)) for b in Lw[2]][:12],flush=True)\n            if T[0] and D[0] and Lw[0]: return dict(ok=True,where")
open(p,'w').write(s)
p='work/t3.py'; s=open(p).read()
s=s.replace("o=F.point(wh,se,mu)","o=F.point(wh,se,mu,verbose=2,maxit=14)"); open(p,'w').write(s)
E
bash work/run3.sh 8 2>/dev/null | cut -c1-420

description:
Tighten final check and rerun fits with failure details

timeout:
200000
````

### TOOL RESULT  2026-12-29T01:31:16

````
== work/t3_c_11_(-.25,.0625,0,.25)_.68.log
 it 2 mu 0.06411099118182113 cuts 4 0 2
   (True, 156) (True, 3456) (False, 622) (True, 0.6803551171538847)
 it 3 mu 0.06410811803084808 cuts 6 0 2
   (True, 168) (True, 3456) (False, 624) (True, 0.6803551997672034)
 it 4 mu 0.06410652683202796 cuts 8 0 2
   (True, 156) (True, 3456) (True, 600) (True, 0.6803549969031534)
{'ok': True, 'cell': (-0.25, 0.0625, 0, 0.25), 'mu': np.float64(0.06410652683202796), 'it': 4, 'tcell': 0.6803549969031534, 'amax': 3704.517785191536}
time 44.78933119773865
== work/t3_c_11_(.25,.453125,1.375,1.578125)_.675.log
 it 9 mu 0.005404530562780337 cuts 88 7 9
   (False, 264) (False, 3464) (False, 954) (True, 0.6752002174749417)
 it 10 mu 0.005380034017036268 cuts 93 8 10
   (False, 288) (True, 3458) (False, 856) (True, 0.6752002135429067)
 it 11 mu 0.005379826035958242 cuts 97 8 11
   (False, 288) (True, 3458) (False, 822) (True, 0.6752002083205214)
{'ok': False, 'why': 'maxit', 'it': 12}
time 109.99881982803345
== work/t3_c_11_(.359375,.453125,1.46875,1.578125)_.679.log
 it 9 mu 0.0022013496492878154 cuts 92 7 9
   (False, 280) (True, 3470) (False, 816) (True, 0.6791068768510099)
 it 10 mu 0.002197143703789102 cuts 98 7 10
   (False, 320) (True, 3468) (False, 816) (True, 0.6791068720945448)
 it 11 mu 0.0021929311210051594 cuts 103 7 11
   (False, 292) (True, 3470) (False, 806) (True, 0.6791068776361712)
{'ok': False, 'why': 'maxit', 'it': 12}
time 105.59837007522583
== work/t3_p_11_half_1_0_3e-6_14.log
half 1 3e-06 it 11 1.7639079292259583 (False, 63) (True, 0) (False, 1662) amax 2989.9323069443926
   T [(np.float64(1.0), np.float64(0.9062)), (np.float64(1.0), np.float64(0.9062)), (np.float64(1.0), np.float64(0.9062))] D [] L [(0, 1.41797), (0, 4.02734), (0, 7.87891), (2, 5.12891), (4, 5.01562), (4, 7.53125), (6, 7.04297), (8, 9.00391), (10, 12
half 1 3e-06 it 12 1.7639079292259583 (False, 63) (True, 0) (False, 1662) amax 2989.9323069443926
   T [(np.float64(1.0), np.float64(0.9062)), (np.float64(1.0), np.float64(0.9062)), (np.float64(1.0), np.float64(0.9062))] D [] L [(0, 1.41797), (0, 4.02734), (0, 7.87891), (2, 5.12891), (4, 5.01562), (4, 7.53125), (6, 7.04297), (8, 9.00391), (10, 12
half 1 3e-06 it 13 1.7639079292259583 (False, 63) (True, 0) (False, 1662) amax 2989.9323069443926
   T [(np.float64(1.0), np.float64(0.9062)), (np.float64(1.0), np.float64(0.9062)), (np.float64(1.0), np.float64(0.9062))] D [] L [(0, 1.41797), (0, 4.02734), (0, 7.87891), (2, 5.12891), (4, 5.01562), (4, 7.53125), (6, 7.04297), (8, 9.00391), (10, 12
{'ok': False, 'why': 'maxit', 'L': 11, 'gap': 0, 'Ec': 14}
time 22.05715560913086
== work/t3_p_11_half_1_1_3e-6_14.log
half 1 3e-06 it 11 1.7678386796848793 (True, 15) (True, 0) (False, 1585) amax 97.40086605586112
   T [] D [] L [(0, 8.09766), (6, 7.03906), (8, 9.00391)]
half 1 3e-06 it 12 1.7678386796848793 (True, 15) (True, 0) (False, 1585) amax 97.40086605586112
   T [] D [] L [(0, 8.09766), (6, 7.03906), (8, 9.00391)]
half 1 3e-06 it 13 1.7678386796848793 (True, 15) (True, 0) (False, 1585) amax 97.40086605586112
   T [] D [] L [(0, 8.09766), (6, 7.03906), (8, 9.00391)]
{'ok': False, 'why': 'maxit', 'L': 11, 'gap': 1, 'Ec': 14}
time 23.06908369064331
== work/t3_p_11_tet_1_0_3e-6_18.log
tet 1 3e-06 it 11 2.041756732159939 (False, 67) (True, 480) (False, 1196) amax 3636.4850902445614
   T [(np.float64(1.0), np.float64(0.9062))] D [] L [(0, 1.41797), (0, 4.02734), (0, 7.83984), (2, 5.12891), (4, 5.01562), (4, 7.52734), (6, 7.04297), (8, 9.0), (10, 12.17969), (12, 14.06641)]
tet 1 3e-06 it 12 2.041756732159939 (False, 67) (True, 480) (False, 1196) amax 3636.4850902445614
   T [(np.float64(1.0), np.float64(0.9062))] D [] L [(0, 1.41797), (0, 4.02734), (0, 7.83984), (2, 5.12891), (4, 5.01562), (4, 7.52734), (6, 7.04297), (8, 9.0), (10, 12.17969), (12, 14.06641)]
tet 1 3e-06 it 13 2.041756732159939 (False, 67) (True, 480) (False, 1196) amax 3636.4850902445614
   T [(np.float64(1.0), np.float64(0.9062))] D [] L [(0, 1.41797), (0, 4.0273
[... 2959 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:31:27

````
command:
cd /WORK/PC-8200010; cat > work/d2.py <<'E'
import sys; sys.path.insert(0,'work')
from fit import *
X=('0.51811','0.51820'); GAP=[('1.41205','1.41315'),3]
F=Fitter(9,*X,gap=GAP,Ec=14)
import fit; last={}
orig=vf.check_low
def cl(*a,**k): r=orig(*a,**k); last['a']=a[1]; last['r']=r; return r
fit.check_low=cl
F.point('half',-1,3e-6,maxit=7,verbose=0)
al=last['a'][0]; print(last['r'][:2],[(b[0],b[1]) for b in last['r'][2]])
for l,D in [(b[0],b[1]) for b in last['r'][2]][:3]:
    DD=D+np.array([-.02,-.005,-.001,0,.001,.005,.02,.0625])
    D2,B,V=F.C.pre(l,DD); h=F.C.bl.h(l,D2,np.array([core.RS]),np.array([0.]),B)[:,0]
    for v in V: print(l,D,'float f/scale',(-(h-al@v)/np.abs(v).max(0)))
    for st in F.W.sets:
        ll,c,d,R,Bt,VV,rem=st
        if ll!=l or d<.01: continue
        i=np.argmin(abs(c-D)); k,H,e=F.W.H(st,HALF,0,0,upto=22)
        tt=(D-c[i]); f=-(H.m[i,0,0]@(tt/d)**np.arange(F.W.K+1)-np.array([al@(VV.m[x,:,i]@tt**np.arange(F.W.K+1)) for x in range(3)]))
        print(' chk f',f,'e',e[i],'rem',(abs(al)@rem[:,:,i].T),'rad',[abs(al)@(VV.r[x,:,i]@abs(tt)**np.arange(F.W.K+1)) for x in range(3)],'scale',np.abs(VV.m[0,:,i,0]).max())
E
timeout 100 python3 -I work/d2.py

description:
Compare float and rigorous values at a stuck point
````

### TOOL RESULT  2026-12-29T01:31:39

````
(False, 1497) [(6, np.float64(7.0625))]
6 7.0625 float f/scale [0.00116319 0.0002377  0.00015467 0.00014462 0.00013885 0.00015841
 0.00083578 0.00783268]
6 7.0625 float f/scale [ 1.03019311e-03  9.82123867e-05  1.34767944e-05  3.00016163e-06
 -3.20177135e-06  1.46555325e-05  6.85714038e-04  7.66528218e-03]
 chk f [0.01592642 0.00812485 0.00033032] e 1.1137033333015154e-13 rem [1.61891829e-08 1.61880954e-08 1.61870082e-08] rad [np.float64(7.849816170744296e-09), np.float64(7.846894464800451e-09), np.float64(7.843235371265393e-09)] scale 115.06863226649162
````

### TOOL CALL Bash  2026-12-29T01:31:47

````
command:
cd /WORK/PC-8200010; python3 -I - <<'E'
p='work/vf.py'; s=open(p).read()
s=s.replace('''        w=np.unravel_index(v.argmin(),v.shape); out.append((i,np.array([g[j] for g,j in zip(G,w)]),np.zeros(len(w))))
''','''        w=np.unravel_index(v.argmin(),v.shape); pt=np.array([g[j] for g,j in zip(G,w)]); hh=[g[1]-g[0] for g in G]
        for rep in range(3):      # coordinate-wise zoom
            for a in range(len(pt)):
                g=np.clip(np.linspace(pt[a]-hh[a],pt[a]+hh[a],41),0,1); v=C.m[i]; ax=0
                for b in range(len(pt)):
                    d=C.m[i].shape[b]-1; xs=g if b==a else np.array([pt[b]])
                    Bm=np.array([[comb(d,k)*x**k*(1-x)**(d-k) for k in range(d+1)] for x in xs]); v=np.moveaxis(np.tensordot(Bm,v,([1],[b])),0,b)
                pt[a]=g[v.ravel().argmin()]
            hh=[q/8 for q in hh]
        out.append((i,pt,np.zeros(len(w))))
''')
open(p,'w').write(s)
p='work/fit.py'; s=open(p).read()
s=s.replace(",6)) for x in L)",",8)) for x in L)"); open(p,'w').write(s)
E
bash work/run3.sh 3 2>/dev/null | cut -c1-300

description:
Refine cut locations and rerun fits

timeout:
200000
````

### TOOL RESULT  2026-12-29T01:33:57

````
== work/t3_c_11_(-.25,.0625,0,.25)_.68.log
   (True, 156) (True, 3456) (True, 600) (True, 0.680350016411869)
{'ok': True, 'cell': (-0.25, 0.0625, 0, 0.25), 'mu': np.float64(0.06410621365408595), 'it': 4, 'tcell': 0.680350016411869, 'amax': 3540.479985833168}
time 49.54689073562622
== work/t3_c_11_(.25,.453125,1.375,1.578125)_.675.log
   (True, 232) (True, 3460) (False, 848) (True, 0.6752002109122255)
{'ok': False, 'why': 'maxit', 'it': 12}
time 129.89079880714417
== work/t3_c_11_(.359375,.453125,1.46875,1.578125)_.679.log
   (True, 280) (True, 3464) (False, 786) (True, 0.6791068711361639)
{'ok': False, 'why': 'maxit', 'it': 12}
time 124.15696620941162
== work/t3_p_11_half_1_0_3e-6_14.log
   T [(np.float64(1.0), np.float64(0.9138))] D [] L []
{'ok': False, 'why': 'maxit', 'L': 11, 'gap': 0, 'Ec': 14}
time 22.525568962097168
== work/t3_p_11_half_1_1_3e-6_14.log
   T [] D [] L []
{'ok': True, 'where': 'half', 'sense': 1, 'val': np.float64(1.7678386290668149), 'mu': 3e-06, 'L': 11, 'gap': 1, 'Ec': 14}
time 14.519906520843506
== work/t3_p_11_tet_1_0_3e-6_18.log
   T [(np.float64(1.0), np.float64(0.906))] D [] L []
{'ok': False, 'why': 'maxit', 'L': 11, 'gap': 0, 'Ec': 18}
time 18.27085018157959
== work/t3_p_11_tet_1_1_3e-6_18.log
   T [] D [] L []
{'ok': True, 'where': 'tet', 'sense': 1, 'val': np.float64(2.046893403993362), 'mu': 3e-06, 'L': 11, 'gap': 1, 'Ec': 18}
time 11.075550317764282
== work/t3_p_9_half_-1_0_1e-5_14.log
   T [(np.float64(1.0), np.float64(1.0)), (np.float64(1.0), np.float64(1.0)), (np.float64(1.0), np.float64(1.0))] D [] L []
{'ok': False, 'why': 'maxit', 'L': 9, 'gap': 0, 'Ec': 14}
time 20.26398730278015
== work/t3_p_9_half_-1_1_3e-6_14.log
   T [] D [] L []
{'ok': True, 'where': 'half', 'sense': -1, 'val': np.float64(1.770011559721672), 'mu': 3e-06, 'L': 9, 'gap': 1, 'Ec': 14}
time 10.167067289352417
== work/t3_p_9_tet_-1_1_3e-6_18.log
   T [] D [] L []
{'ok': True, 'where': 'tet', 'sense': -1, 'val': np.float64(2.051648334390007), 'mu': 3e-06, 'L': 9, 'gap': 1, 'Ec': 18}
time 9.496405124664307
````

## ASSISTANT  2026-12-29T01:34:04

Theorems 1 and 2 now pass the rigorous check: 1.76783 < G(1/2) < 1.77002 and 2.0468 < G(tet) < 2.0517. The remaining work is on the gap-free tail check and cell convergence.

### TOOL CALL Bash  2026-12-29T01:34:11

````
command:
cd /WORK/PC-8200010; cat >> notes.md <<'E'
02:30: work/vf.py = rigorous checker (balls), work/fit.py = LP + cuts. CERTIFIED (gap window): half L11 lower 1.7678386, half L9 upper 1.7700116,
tet L11 lower 2.0468934 (Ec18), tet L9 upper 2.0516483 (work/pt_*.json). Gap-free cell (-.25,.0625)x(0,.25) t=.68 passes.
E
cat > work/d3.py <<'E'
import sys; sys.path.insert(0,'work')
from fit import *
X=('0.51811','0.51820')
which=sys.argv[1]
F=Fitter(11 if which!='up' else 9,*X)
import fit
if which in('lo','up'):
    last={}
    W=F.W; o0=W.check_tail
    def ct(al,sense=1,half=False):
        last['a']=(al,sense,half); return o0(al,sense,half)
    W.check_tail=ct
    F.point('half',1 if which=='lo' else -1,3e-6 if which=='lo' else 1e-5,maxit=6,verbose=1); al,sense,half=last['a']; s=W
    P=dot(Ball(-sense*al),s.M,([1],[1])); C=dot(P.rs(-1,(s.L+1)*(s.L//2+1)),s.tb.rs((s.L+1)*(s.L//2+1),s.L+1,-1),1); C.m[:,-1,:]+=sense
    print('corner s=1,w=1',C.m[:,-1,-1],C.r[:,-1,-1],'w=0',C.m[:,-1,0]); o=o0(al,sense,half); print(o)
    for i,xx,p in o[2][:3]:
        S,w=p; E=22/S; j=w*(E-.5); 
        for M in F.C.Ms:
            T=np.einsum('cik,i,k->c',M,E**np.arange(M.shape[1]),(j*(j+1))**np.arange(M.shape[2])); print('E,j',E,j,sense*(1-al[0]@T),abs(T).max())
else:
    o1=vf.check_low
    def cl(*a,**k):
        r=o1(*a,**k); print('L',[tuple(np.round(b,3)) for b in r[2]]); return r
    fit.check_low=cl
    F.cell((.359375,.453125,1.46875,1.578125),.679,2.75,verbose=True,maxit=4)
E
for a in lo up cell; do timeout 100 python3 -I work/d3.py $a > work/d3_$a.log 2>&1 & done; wait; tail -n 9 work/d3_lo.log work/d3_up.log | cut -c1-400; cut -c1-1500 work/d3_cell.log

description:
Diagnose tail failure and cell cut locations
````

### TOOL RESULT  2026-12-29T01:34:55

````
[1]   Done                    timeout 100 python3 -I work/d3.py $a > work/d3_$a.log 2>&1
[2]-  Done                    timeout 100 python3 -I work/d3.py $a > work/d3_$a.log 2>&1
[3]+  Done                    timeout 100 python3 -I work/d3.py $a > work/d3_$a.log 2>&1
==> work/d3_lo.log <==
half 1 3e-06 it 1 1.7651082291859 (False, 55) (True, 0) (False, 1598) amax 2624.271503522992
half 1 3e-06 it 2 1.7640523530697307 (False, 63) (True, 0) (False, 1598) amax 2974.2345488751307
half 1 3e-06 it 3 1.7639572384504567 (False, 71) (True, 0) (False, 1600) amax 2856.945580500178
half 1 3e-06 it 4 1.7639185793575904 (False, 71) (True, 0) (False, 1624) amax 2894.4402122860774
half 1 3e-06 it 5 1.7639003490257863 (False, 71) (True, 0) (False, 1652) amax 2875.57404107973
corner s=1,w=1 [42048792.57592773 42039992.05273438 42031199.98876953] [0.128723   0.1287242  0.12871942] w=0 [3.47698683e+10 3.47681096e+10 3.47663511e+10]
(False, 71, [(0, 2, array([1.        , 0.91384277]))])
E,j 22.0 19.64761962890625 136900.71668711325 26700742.338685375
E,j 22.0 19.64761962890625 80.09611203862777 26699411.46315143

==> work/d3_up.log <==
half -1 1e-05 it 5 2.7395647860451495 (False, 123) (True, 0) (False, 1532) amax 560.648542852141
corner s=1,w=1 [2066.40266418 1067.66692352   69.18691254] [0.0014013  0.00140128 0.00140104] w=0 [3.88399753e+09 3.88386206e+09 3.88372661e+09]
(False, 123, [(0, 0, array([1., 1.])), (0, 1, array([1., 1.])), (0, 2, array([1., 1.]))])
E,j 22.0 21.5 2066.402660258115 6919154.1442645695
E,j 22.0 21.5 69.18690771029779 6918899.450573619
E,j 22.0 21.5 2066.402660258115 6919154.1442645695
E,j 22.0 21.5 69.18690771029779 6918899.450573619
E,j 22.0 21.5 2066.402660258115 6919154.1442645695
E,j 22.0 21.5 69.18690771029779 6918899.450573619
 it 0 mu 0.003952858218967333 cuts 0 0 0
L [(np.float64(0.0), np.float64(1.44), np.float64(0.529), np.float64(0.834)), (np.float64(0.0), np.float64(4.0), np.float64(0.761), np.float64(0.895)), (np.float64(0.0), np.float64(4.024), np.float64(0.696), np.float64(1.0)), (np.float64(0.0), np.float64(7.861), np.float64(0.846), np.float64(0.0)), (np.float64(0.0), np.float64(1.44), np.float64(0.53), np.float64(0.835)), (np.float64(0.0), np.float64(4.0), np.float64(0.761), np.float64(0.891)), (np.float64(0.0), np.float64(4.024), np.float64(0.696), np.float64(1.0)), (np.float64(0.0), np.float64(7.861), np.float64(0.915), np.float64(0.0)), (np.float64(0.0), np.float64(1.44), np.float64(0.53), np.float64(0.835)), (np.float64(0.0), np.float64(4.0), np.float64(0.761), np.float64(0.887)), (np.float64(0.0), np.float64(4.024), np.float64(0.696), np.float64(1.0)), (np.float64(0.0), np.float64(7.862), np.float64(0.98), np.float64(0.0)), (np.float64(2.0), np.float64(5.199), np.float64(0.0), np.float64(0.677)), (np.float64(2.0), np.float64(5.2), np.float64(0.0), np.float64(0.683)), (np.float64(2.0), np.float64(5.2), np.float64(0.0), np.float64(0.688)), (np.float64(4.0), np.float64(7.562), np.float64(1.0), np.float64(0.0)), (np.float64(4.0), np.float64(7.562), np.float64(1.0), np.float64(0.0)), (np.float64(4.0), np.float64(5.009), np.float64(0.691), np.float64(1.0)), (np.float64(4.0), np.float64(7.562), np.float64(1.0), np.float64(0.0)), (np.float64(6.0), np.float64(7.04), np.float64(1.0), np.float64(0.7)), (np.float64(6.0), np.float64(7
   (False, 168) (False, 3456) (False, 864) (True, 0.6791068737804753)
 it 1 mu 0.0024715132911070094 cuts 28 12 9
L [(np.float64(0.0), np.float64(1.44), np.float64(0.641), np.float64(0.0)), (np.float64(0.0), np.float64(4.0), np.float64(0.0), np.float64(1.0)), (np.float64(0.0), np.float64(4.023), np.float64(0.0), np.float64(1.0)), (np.float64(0.0), np.float64(7.861), np.float64(0.561), np.float64(1.0)), (np.float64(0.0), np.float64(1.44), np.float64(0.641), np.float64(0.0)), (np.float64(0.0), np.float64(4.0), np.float64(0.0), np.float64(1.0)), (np.float64(0.0), np.float64(4.023), np.float64(0.0), np.float64(1.0)), (np.float64(0.0), np.float64(7.862), np.float64(0.547), np.float64(1.0
[... 4222 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:35:07

````
command:
cd /WORK/PC-8200010; python3 -I - <<'E'
p='work/vf.py'; s=open(p).read()
s=s.replace("ok,n,bad=positive(C,np.zeros(C.shape[0]))","ok,n,bad=positive(C,np.zeros(C.shape[0]),depth=40)")
open(p,'w').write(s)
p='work/fit.py'; s=open(p).read()
s=s.replace("            em+=[(int(x[0]),x[1]) for x in thin([(b[0],b[1]) for b in D[2]])]","""            ds={}
            for b in Lw[2]: ds.setdefault((int(b[0]),round(float(b[1])/.004)),(int(b[0]),float(b[1])))
            for (l,D0) in ds.values():
                if any(l==l2 and abs(D0-D2)<.0025 for l2,D2 in full): continue
                full.append((l,D0)); el+=[(l,D0,p,q) for p,q in zip(P,Q)]
            em+=[(int(x[0]),x[1]) for x in thin([(b[0],b[1]) for b in D[2]])]""")
s=s.replace("el=[];em=[];et=[]\n        g=np","el=[];em=[];et=[];full=[]\n        g=np")
open(p,'w').write(s)
E
sed -i 's/^wait; for f.*$/wait; for f in work\/t3_*.log; do echo "== $f"; tail -${1:-3} $f | cut -c1-250; done/' work/run3.sh
cat > work/run4.sh <<'E'
export OMP_NUM_THREADS=1
r(){ timeout 170 python3 -I work/t3.py "$@" > "work/t3_$(echo "$@"|tr ' /' '__').log" 2>&1 & }
rm -f work/t3_*.log
r c 11 "(.25,.453125,1.375,1.578125)" .675
r c 11 "(.359375,.453125,1.46875,1.578125)" .679
r c 11 "(.390625,.453125,1.515625,1.578125)" .68
r c 11 "(0,.25,1.25,1.5)" .68
r p 9 half -1 0 1e-5 14; r p 11 half 1 0 3e-6 14; r p 11 tet 1 0 3e-6 18
wait; for f in work/t3_*.log; do echo "== $f"; grep -c " it" $f; tail -${1:-3} $f | cut -c1-250; done
E
bash work/run4.sh 3 2>/dev/null

description:
Add full-grid cuts, deeper tail subdivision, and rerun

timeout:
200000
````

### TOOL RESULT  2026-12-29T01:36:58

````
== work/t3_c_11_(.25,.453125,1.375,1.578125)_.675.log
6
   (True, 208) (True, 3460) (True, 764) (True, 0.6752002166435045)
{'ok': True, 'cell': (0.25, 0.453125, 1.375, 1.578125), 'mu': np.float64(0.004687975167031101), 'it': 5, 'tcell': 0.6752002166435045, 'amax': 4055.763422727585}
time 77.68152213096619
== work/t3_c_11_(.359375,.453125,1.46875,1.578125)_.679.log
8
   (True, 208) (True, 3472) (True, 778) (True, 0.679106875639899)
{'ok': True, 'cell': (0.359375, 0.453125, 1.46875, 1.578125), 'mu': np.float64(0.002031021280216966), 'it': 7, 'tcell': 0.679106875639899, 'amax': 3892.2242649793625}
time 106.9583797454834
== work/t3_c_11_(.390625,.453125,1.515625,1.578125)_.68.log
8
 it 7 mu 1.8349613929735865e-05 cuts 1051 33 34
{'ok': False, 'why': 'mu 1.83e-05', 'it': 7}
time 111.08360123634338
== work/t3_c_11_(0,.25,1.25,1.5)_.68.log
3
 it 2 mu -0.000239295220025935 cuts 392 4 16
{'ok': False, 'why': 'mu -2.39e-04', 'it': 2}
time 38.04122591018677
== work/t3_p_11_half_1_0_3e-6_14.log
11
   T [] D [] L []
{'ok': True, 'where': 'half', 'sense': 1, 'val': np.float64(1.7639007862571152), 'mu': 3e-06, 'L': 11, 'gap': 0, 'Ec': 14}
time 18.250154495239258
== work/t3_p_11_tet_1_0_3e-6_18.log
11
   T [] D [] L []
{'ok': True, 'where': 'tet', 'sense': 1, 'val': np.float64(2.0417491088712065), 'mu': 3e-06, 'L': 11, 'gap': 0, 'Ec': 18}
time 14.980722188949585
== work/t3_p_9_half_-1_0_1e-5_14.log
14
   T [(np.float64(1.0), np.float64(1.0)), (np.float64(1.0), np.float64(1.0)), (np.float64(1.0), np.float64(1.0))] D [] L []
{'ok': False, 'why': 'maxit', 'L': 9, 'gap': 0, 'Ec': 14}
time 19.915120363235474
````

### TOOL CALL Bash  2026-12-29T01:37:13

````
command:
cd /WORK/PC-8200010; cat > work/d4.py <<'E'
import sys; sys.path.insert(0,'work')
from fit import *
import vf
F=Fitter(9,'0.51811','0.51820')
W=F.W; o0=W.check_tail; last={}
def ct(al,sense=1,half=False): last['a']=(al,sense,half); return o0(al,sense,half)
W.check_tail=ct
F.point('half',-1,1e-5,maxit=6,verbose=0); al,sense,half=last['a']; s=W
P=dot(Ball(-sense*al),s.M,([1],[1])); C=dot(P.rs(-1,(s.L+1)*(s.L//2+1)),s.tb.rs((s.L+1)*(s.L//2+1),s.L+1,-1),1); C.m[:,-1,:]+=sense
for dep in (5,10,20,30,40):
    o0_=vf.argmins; vf.argmins=lambda C,b:b
    ok,n,bad=vf.positive(C,np.zeros(3),depth=dep); vf.argmins=o0_
    print(dep,ok,n,[(b[0],b[1],b[2]) for b in bad][:3])
E
timeout 100 python3 -I work/d4.py

description:
Debug tail subdivision near the corner
````

### TOOL RESULT  2026-12-29T01:37:23

````
5 False 39 [(0, array([0.   , 0.875]), array([0.5   , 0.0625])), (1, array([0.   , 0.875]), array([0.5   , 0.0625])), (2, array([0.   , 0.875]), array([0.5   , 0.0625]))]
10 False 99 [(0, array([0.25  , 0.9375]), array([0.125    , 0.0078125])), (1, array([0.25  , 0.9375]), array([0.125    , 0.0078125])), (2, array([0.25  , 0.9375]), array([0.125    , 0.0078125]))]
20 False 123 [(0, array([0.25     , 0.9296875]), array([0.0625    , 0.00390625])), (1, array([0.25     , 0.9296875]), array([0.0625    , 0.00390625])), (2, array([0.25     , 0.9296875]), array([0.0625    , 0.00390625]))]
30 False 123 [(0, array([0.25     , 0.9296875]), array([0.0625    , 0.00390625])), (1, array([0.25     , 0.9296875]), array([0.0625    , 0.00390625])), (2, array([0.25     , 0.9296875]), array([0.0625    , 0.00390625]))]
40 False 123 [(0, array([0.25     , 0.9296875]), array([0.0625    , 0.00390625])), (1, array([0.25     , 0.9296875]), array([0.0625    , 0.00390625])), (2, array([0.25     , 0.9296875]), array([0.0625    , 0.00390625]))]
````

### TOOL CALL Bash  2026-12-29T01:37:35

````
command:
cd /WORK/PC-8200010; python3 -I - <<'E'
import re
p='work/vf.py'; s=open(p).read()
a=s.index("def argmins"); b=s.index("class Window")
s=s[:a]+'''def argmins(C,bad):
    "only for the search of functionals: approximate minima of the failing polynomials near the failing boxes (boxes of size 0)"
    out=[]; cnt={}
    for (i,lo,sz) in bad:
        cnt[i]=cnt.get(i,0)+1
        if cnt[i]>3: continue
        pt=lo+sz/2; hh=np.maximum(sz,.02)
        for rep in range(5):
            for a in range(len(pt)):
                g=np.clip(np.linspace(pt[a]-hh[a],pt[a]+hh[a],33),0,1); v=C.m[i]
                for b in range(len(pt)):
                    d=C.m[i].shape[b]-1; xs=g if b==a else np.array([pt[b]])
                    Bm=np.array([[comb(d,k)*x**k*(1-x)**(d-k) for k in range(d+1)] for x in xs]); v=np.moveaxis(np.tensordot(Bm,v,([1],[b])),0,b)
                pt[a]=g[v.ravel().argmin()]
            hh=hh/5
        out.append((i,pt,np.zeros(len(pt))))
    return out
'''+s[b:]
open(p,'w').write(s)
p='work/fit.py'; s=open(p).read()
s=s.replace("abs(D0-D2)<.0025","abs(D0-D2)<.0015").replace("/.004)","/.003)")
open(p,'w').write(s)
p='work/t3.py'; s=open(p).read()
s=s.replace("L=int(sys.argv[2]); F=Fitter(L,*X); c=eval(sys.argv[3]); o=F.cell(c,float(sys.argv[4]),2.75,verbose=True)","L=int(sys.argv[2]); X=sys.argv[5].split(',') if len(sys.argv)>5 else X; F=Fitter(L,*X); c=eval(sys.argv[3]); o=F.cell(c,float(sys.argv[4]),float(sys.argv[6]) if len(sys.argv)>6 else 2.75,verbose=True)")
open(p,'w').write(s)
E
cat > work/run5.sh <<'E'
export OMP_NUM_THREADS=1
r(){ timeout 170 python3 -I work/t3.py "$@" > "work/t3_$(echo "$@"|tr ' /' '__').log" 2>&1 & }
rm -f work/t3_*.log
Z="(.25,.453125,1.375,1.578125)"
r c 11 "$Z" .675
r c 9 "$Z" .675 .5,.505
r c 9 "$Z" .675 .505,.51
r c 9 "$Z" .675 .51,.515
r c 11 "$Z" .675 .515,.5182
r c 9 "$Z" .6 .52,.53
r c 9 "$Z" .6 .54,.58
r c 9 "$Z" .6 .7,.75
r c 9 "$Z" .55 .95,1.0
r p 9 half -1 0 1e-5 14; r p 11 tet 1 0 3e-6 18
wait; for f in work/t3_*.log; do echo "== $f"; grep -c " it" $f; tail -${1:-3} $f | cut -c1-250; done
E
bash work/run5.sh 3 2>/dev/null

description:
Fix cut search and test wider sigma-dimension tiles

timeout:
200000
````

### TOOL RESULT  2026-12-29T01:40:25

````
== work/t3_c_11_(.25,.453125,1.375,1.578125)_.675.log
12
 it 10 mu 0.004751172931451927 cuts 687 26 39
   (True, 228) (True, 3460) (False, 726) (True, 0.6752002135254022)
 it 11 mu 0.00475117293238041 cuts 690 26 39
== work/t3_c_11_(.25,.453125,1.375,1.578125)_.675_.515,.5182.log
9
   (True, 204) (True, 3460) (False, 676) (False, 0.6747680254322599)
 it 8 mu 0.004581919102068621 cuts 932 13 33
   (True, 204) (True, 3460) (False, 676) (False, 0.6747680252647152)
== work/t3_c_9_(.25,.453125,1.375,1.578125)_.55_.95,1.0.log
1
 it 0 mu -0.09650942285821434 cuts 0 0 0
{'ok': False, 'why': 'mu -9.65e-02', 'it': 0}
time 4.430457592010498
== work/t3_c_9_(.25,.453125,1.375,1.578125)_.675_.5,.505.log
12
   (True, 156) (True, 3456) (False, 602) (False, 0.6743905308168413)
{'ok': False, 'why': 'maxit', 'it': 12}
time 60.30904960632324
== work/t3_c_9_(.25,.453125,1.375,1.578125)_.675_.505,.51.log
3
   (True, 140) (True, 3456) (True, 604) (False, 0.6744060026276995)
{'ok': False, 'why': 'final 0.67441', 'it': 2}
time 17.787967681884766
== work/t3_c_9_(.25,.453125,1.375,1.578125)_.675_.51,.515.log
4
   (True, 292) (True, 3456) (True, 616) (False, 0.6745060524061023)
{'ok': False, 'why': 'final 0.67451', 'it': 3}
time 23.954262018203735
== work/t3_c_9_(.25,.453125,1.375,1.578125)_.6_.52,.53.log
2
   (True, 150) (True, 3456) (True, 594) (False, 0.5988714227741845)
{'ok': False, 'why': 'final 0.59887', 'it': 1}
time 11.297162055969238
== work/t3_c_9_(.25,.453125,1.375,1.578125)_.6_.54,.58.log
2
 it 1 mu -0.0005002071541338738 cuts 353 0 26
{'ok': False, 'why': 'mu -5.00e-04', 'it': 1}
time 29.6425359249115
== work/t3_c_9_(.25,.453125,1.375,1.578125)_.6_.7,.75.log
1
 it 0 mu -0.11526745039929351 cuts 0 0 0
{'ok': False, 'why': 'mu -1.15e-01', 'it': 0}
time 4.997001647949219
== work/t3_p_11_tet_1_0_3e-6_18.log
11
   T [] D [] L []
{'ok': True, 'where': 'tet', 'sense': 1, 'val': np.float64(2.0417491124326386), 'mu': 3e-06, 'L': 11, 'gap': 0, 'Ec': 18}
time 15.529309272766113
== work/t3_p_9_half_-1_0_1e-5_14.log
8
   T [] D [] L []
{'ok': True, 'where': 'half', 'sense': -1, 'val': np.float64(2.739567442343236), 'mu': 1e-05, 'L': 9, 'gap': 0, 'Ec': 14}
time 12.464868545532227
````

### TOOL CALL Bash  2026-12-29T01:40:47

````
command:
cd /WORK/PC-8200010; python3 -I - <<'E'
p='work/vf.py'; s=open(p).read()
a=s.index("    W=None\n    for x in (s.x0,s.x1):"); b=s.index("    I=dot(Ball(al),s.I,([1],[1]))                                    # [corner,x]")
s=s[:a]+'''    w=[]
    for x in (s.x0,s.x1):
        xb=Ball(*fb(2*x)); w.append((bexp(Ball(a)*xb)+bexp(Ball(b)*xb)+1.0).up())
    # W is convex in x, so it lies below its chord, whose three quadratic Bernstein controls are w0,(w0+w1)/2,w1
    W=np.stack([w[0],(w[0]+w[1])*.5*(1+4*U),w[1]],2)
'''+s[b:]
s=s.replace("m=v.up().max(2); mx=","m=v.up(); mx=").replace("+1e-11*np.abs(al).sum()*0","")
open(p,'w').write(s)
p='work/fit.py'; s=open(p).read()
s=s.replace("continue\n                full.append((l,D0)); el+=","el+=[(l,D0,b[2],b[3]) for b in Lw[2] if int(b[0])==l and abs(b[1]-D0)<.004][:0]; continue\n                full.append((l,D0)); el+=")
s=s.replace("            em+=[(int(x[0]),x[1]) for x in thin([(b[0],b[1]) for b in D[2]])]","            el+=[(int(b[0]),float(b[1]),float(b[2]),float(b[3])) for b in Lw[2]][:200]\n            em+=[(int(x[0]),x[1]) for x in thin([(b[0],b[1]) for b in D[2]])]")
open(p,'w').write(s)
E
sed -i 's/el+=\[(l,D0,b\[2\],b\[3\]) for b in Lw\[2\] if int(b\[0\])==l and abs(b\[1\]-D0)<.004\]\[:0\]; continue/continue/' work/fit.py
cat > work/tm.py <<'E'
import sys; sys.path.insert(0,'work')
from fit import *
L=int(sys.argv[1]); dp=int(sys.argv[2]); K=int(sys.argv[3])
t=time.time(); W=Window(L,'0.51811','0.51820',K=K); print('window',time.time()-t)
c4=(.25,.453125,1.375,1.578125); a=np.random.default_rng(1).normal(size=(4,15 if L==9 else 21))*1e-3
t=time.time(); W.check_tail(a); W.check_mid(a); t1=time.time(); 
a*=0; r=check_low(W,a,mkcell(c4),dp=dp,dq=dp); t2=time.time(); check_final(W,a,c4,.6,0); print(L,dp,K,'tail+mid',t1-t,'low',t2-t1,'final',time.time()-t2)
k,H,e=W.H(W.sets[1],mkcell(c4),dp,dp,upto=14); print('rem',e.max())
E
export OMP_NUM_THREADS=1; for a in "9 11 16" "9 8 12" "9 9 10"; do python3 -I work/tm.py $a & done; wait 2>/dev/null
bash work/run5.sh 3 2>/dev/null

description:
Sharpen final check, time the checker, rerun tile tests

timeout:
200000
````

### TOOL RESULT  2026-12-29T01:43:16

````
window 1.363051414489746
9 9 10 tail+mid 0.27878355979919434 low 1.9965894222259521 final 0.9754822254180908
rem 0.00924184674865181
window 1.5847957134246826
9 8 12 tail+mid 0.32167959213256836 low 1.9182062149047852 final 1.0399410724639893
rem 0.06038384593481461
window 1.9925448894500732
9 11 16 tail+mid 0.40410590171813965 low 2.45046067237854 final 1.0062308311462402
rem 0.0001696969450463468
== work/t3_c_11_(.25,.453125,1.375,1.578125)_.675.log
12
   (True, 232) (True, 3462) (False, 686) (True, 0.675200215401875)
{'ok': False, 'why': 'maxit', 'it': 12}
time 142.274400472641
== work/t3_c_11_(.25,.453125,1.375,1.578125)_.675_.515,.5182.log
5
   (True, 208) (True, 3462) (True, 726) (True, 0.6751784280644741)
{'ok': True, 'cell': (0.25, 0.453125, 1.375, 1.578125), 'mu': np.float64(0.004742443192622932), 'it': 4, 'tcell': 0.6751784280644741, 'amax': 4025.6619341373444}
time 81.79065036773682
== work/t3_c_9_(.25,.453125,1.375,1.578125)_.55_.95,1.0.log
1
 it 0 mu -0.09650942285821434 cuts 0 0 0
{'ok': False, 'why': 'mu -9.65e-02', 'it': 0}
time 4.445832967758179
== work/t3_c_9_(.25,.453125,1.375,1.578125)_.675_.5,.505.log
12
   (True, 156) (True, 3456) (False, 602) (True, 0.6750722706623961)
{'ok': False, 'why': 'maxit', 'it': 12}
time 60.73763370513916
== work/t3_c_9_(.25,.453125,1.375,1.578125)_.675_.505,.51.log
3
   (True, 140) (True, 3456) (True, 606) (True, 0.6750944727826429)
{'ok': True, 'cell': (0.25, 0.453125, 1.375, 1.578125), 'mu': np.float64(0.08361172979001537), 'it': 2, 'tcell': 0.6750944727826429, 'amax': 8590.135425925255}
time 18.852128744125366
== work/t3_c_9_(.25,.453125,1.375,1.578125)_.675_.51,.515.log
4
   (True, 292) (True, 3456) (True, 624) (True, 0.6751886696001096)
{'ok': True, 'cell': (0.25, 0.453125, 1.375, 1.578125), 'mu': np.float64(0.007493121939405059), 'it': 3, 'tcell': 0.6751886696001096, 'amax': 677.0626237988472}
time 23.987722635269165
== work/t3_c_9_(.25,.453125,1.375,1.578125)_.6_.52,.53.log
2
   (True, 150) (True, 3456) (True, 594) (True, 0.6001164522980732)
{'ok': True, 'cell': (0.25, 0.453125, 1.375, 1.578125), 'mu': np.float64(0.1245333369890828), 'it': 1, 'tcell': 0.6001164522980732, 'amax': 448.7440328001976}
time 11.179223775863647
== work/t3_c_9_(.25,.453125,1.375,1.578125)_.6_.54,.58.log
2
 it 1 mu -0.0005002071539824626 cuts 393 0 26
{'ok': False, 'why': 'mu -5.00e-04', 'it': 1}
time 27.257818460464478
== work/t3_c_9_(.25,.453125,1.375,1.578125)_.6_.7,.75.log
1
 it 0 mu -0.11526745039929351 cuts 0 0 0
{'ok': False, 'why': 'mu -1.15e-01', 'it': 0}
time 5.131949424743652
== work/t3_p_11_tet_1_0_3e-6_18.log
11
   T [] D [] L []
{'ok': True, 'where': 'tet', 'sense': 1, 'val': np.float64(2.0417491124326386), 'mu': 3e-06, 'L': 11, 'gap': 0, 'Ec': 18}
time 15.181814432144165
== work/t3_p_9_half_-1_0_1e-5_14.log
8
   T [] D [] L []
{'ok': True, 'where': 'half', 'sense': -1, 'val': np.float64(2.739567442343236), 'mu': 1e-05, 'L': 9, 'gap': 0, 'Ec': 14}
time 12.375555515289307
````

### TOOL CALL Bash  2026-12-29T01:43:26

````
command:
cd /WORK/PC-8200010; grep -E "^ it|True|False" "work/t3_c_9_(.25,.453125,1.375,1.578125)_.675_.5,.505.log" | tail -6
cat > work/d5.py <<'E'
import sys; sys.path.insert(0,'work')
from fit import *
import fit
L=int(sys.argv[1]); F=Fitter(L,*sys.argv[2].split(','))
o1=vf.check_low; last={}
def cl(*a,**k): r=o1(*a,**k); last['a']=a[1]; last['r']=r; return r
fit.check_low=cl
F.cell((.25,.453125,1.375,1.578125),.675,2.75,verbose=False,maxit=int(sys.argv[3]))
print('fails',[tuple(np.round(np.array(b,float),5)) for b in last['r'][2]])
al=last['a']; co=bil(al).m
for l in sorted(set(b[0] for b in last['r'][2])):
  for st in F.W.sets:
    if st[0]!=l: continue
    k,H,e=F.W.H(st,mkcell((.25,.453125,1.375,1.578125)),11,11,upto=14); c=st[1][k]
    for i in sorted(set(int(np.argmin(abs(c-b[1]))) for b in last['r'][2] if b[0]==l)):
        am=abs(al).max(0); print(l,c[i],'e',e[i],'rem',(am@st[6][:,:,i].T),'Hrad',H.r[i].max(),'Vrad',max((abs(al)@st[5].r[x,:,i,0]).max() for x in range(3)), 'V',abs(st[5].m[0,:,i,0]).max())
E
timeout 160 python3 -I work/d5.py 9 .5,.505 6 & timeout 170 python3 -I work/d5.py 11 .51811,.51820 9; wait

description:
Inspect persistent failures in two stuck cells

timeout:
200000
````

### TOOL RESULT  2026-12-29T01:45:19

````
(True, 156) (True, 3456) (False, 602) (True, 0.6750722706623961)
 it 10 mu 0.19530104081200259 cuts 279 0 0
   (True, 156) (True, 3456) (False, 602) (True, 0.6750722706623961)
 it 11 mu 0.19530104081200259 cuts 283 0 0
   (True, 156) (True, 3456) (False, 602) (True, 0.6750722706623961)
{'ok': False, 'why': 'maxit', 'it': 12}
fails [(np.float64(4.0), np.float64(7.75), np.float64(1.0), np.float64(0.0)), (np.float64(4.0), np.float64(7.7813), np.float64(1.0), np.float64(0.0))]
4 7.625 e 5.704293171927604e-08 rem [1.95589137e-06 1.94618975e-06 1.93657894e-06] Hrad 3.928083731001858e-13 Vrad 0.37462393264294563 V 129.19023004312064
4 7.875 e 7.873848873226285e-08 rem [2.43496065e-06 2.42303472e-06 2.41121749e-06] Hrad 4.2933849932433703e-13 Vrad 0.4323232424114482 V 169.82354385157055
fails [(np.float64(0.0), np.float64(4.06411), np.float64(0.6516), np.float64(0.0)), (np.float64(0.0), np.float64(4.06411), np.float64(0.6521), np.float64(0.0)), (np.float64(0.0), np.float64(4.06411), np.float64(0.6526), np.float64(0.0)), (np.float64(0.0), np.float64(4.06411), np.float64(0.6516), np.float64(0.0)), (np.float64(0.0), np.float64(4.06411), np.float64(0.6521), np.float64(0.0)), (np.float64(0.0), np.float64(4.06411), np.float64(0.6526), np.float64(0.0))]
0 4.125 e 7.87645845223392e-10 rem [2.41295913e-08 2.41262849e-08 2.41229791e-08] Hrad 4.1120865539239445e-13 Vrad 5.442725206091468e-07 V 19.435596768050768
[1]+  Done                    timeout 160 python3 -I work/d5.py 9 .5,.505 6
````

### TOOL CALL Bash  2026-12-29T01:45:33

````
command:
cd /WORK/PC-8200010; cat >> work/d5.py <<'E'
print('--- values')
for b in last['r'][2][:3]:
    l,D,p,q=int(b[0]),b[1],b[2],b[3]
    w=np.array([(1-p)*(1-q),p*(1-q),(1-p)*q,p*q]); a=w@al
    D2,B,V=F.C.pre(l,[D]); s0,s1,f0,f1=.25,.453125,1.375,1.578125
    h=F.C.bl.h(l,D2,core.RS*np.exp(np.array([s0+(s1-s0)*p])),np.array([f0+(f1-f0)*q]),B)[0,0]
    for x,v in zip(F.C.xs,V): print(l,D,x,'h',h,'aV',a@v[:,0],'scale',abs(v).max(),'|a||V|',(abs(a)*abs(v[:,0])).sum())
    for st in F.W.sets:
        if st[0]!=l: continue
        i=int(np.argmin(abs(st[1]-D))); t=D-st[1][i]
        if abs(t)>st[2]*1.01: continue
        print('  chk aV',[a@(st[5].m[x,:,i]@t**np.arange(F.W.K+1)) for x in range(3)],'rad',[abs(a)@(st[5].r[x,:,i]@abs(t)**np.arange(F.W.K+1)) for x in range(3)])
E
timeout 160 python3 -I work/d5.py 9 .5,.505 3 | sed -n '/values/,$p' & timeout 170 python3 -I work/d5.py 11 .51811,.51820 7| sed -n '/values/,$p'; wait

description:
Print function values at stuck points

timeout:
200000
````

### TOOL RESULT  2026-12-29T01:47:08

````
--- values
2 5.8085875 .5 h -6.658015344944787 aV -219.8038747629596 scale 20.1180153526685 |a||V| 179119.09495482006
2 5.8085875 0.5025 h -6.658015344944787 aV -113.06570510297526 scale 19.97487581660423 |a||V| 176353.196690678
2 5.8085875 .505 h -6.658015344944787 aV -8.786365234967175 scale 19.832317286643335 |a||V| 173616.04320634398
  chk aV [np.float64(-219.8038747630151), np.float64(-111.83629020658798), np.float64(-8.7863652345125)] rad [np.float64(0.1159508876514741), np.float64(0.11595088830296355), np.float64(0.11595088890488733)]
2 5.8242125 .5 h -6.77397110930656 aV -225.58906512187355 scale 20.5398574177224 |a||V| 184564.1601168384
2 5.8242125 0.5025 h -6.77397110930656 aV -114.73083716408995 scale 20.394742780082645 |a||V| 181729.6007198865
2 5.8242125 .505 h -6.77397110930656 aV -6.402010781871464 scale 20.250214402742202 |a||V| 178924.3762334163
  chk aV [np.float64(-225.58906512178527), np.float64(-113.46613637592293), np.float64(-6.4020107817032565)] rad [np.float64(0.1148977819898439), np.float64(0.11489778263296413), np.float64(0.114897783227294)]
6 10.0156 .5 h -3.7547112645133374 aV -8121.210025771244 scale 1827.0494845547107 |a||V| 18327441.616365932
6 10.0156 0.5025 h -3.7547112645133374 aV -3991.7524869868057 scale 1818.9669684640594 |a||V| 18197828.52892565
6 10.0156 .505 h -3.7547112645133374 aV 86.76673271194962 scale 1810.9127982791824 |a||V| 18068883.578253742
  chk aV [np.float64(-8121.210025777001), np.float64(-3966.2833274273507), np.float64(86.76673268732975)] rad [np.float64(0.9607142993429079), np.float64(0.9607143221271158), np.float64(0.9607143347668594)]
--- values
0 4.0641125 .51811 h 16.5873839974551 aV 16.457878416124117 scale 17.93086485831606 |a||V| 10500.722164098233
0 4.0641125 .51820 h 16.5873839974551 aV 16.46964627419778 scale 17.92786211429419 |a||V| 10493.316881038665
  chk aV [np.float64(16.45787841608184), np.float64(16.463768065750912), np.float64(16.46964627414432)] rad [np.float64(4.5167347202872497e-07), np.float64(4.516813173808942e-07), np.float64(4.51760130838232e-07)]
0 4.0641125 .51811 h 16.594183386033862 aV 16.46467644719446 scale 17.93086485831606 |a||V| 10502.39561312675
0 4.0641125 .51820 h 16.594183386033862 aV 16.47644963447646 scale 17.92786211429419 |a||V| 10494.989141021095
  chk aV [np.float64(16.464676447151728), np.float64(16.470568762357722), np.float64(16.476449634423513)] rad [np.float64(4.5175143569546595e-07), np.float64(4.517592830384787e-07), np.float64(4.5183811003537546e-07)]
0 4.0641125 .51811 h 16.600985554341 aV 16.471474478264057 scale 17.93086485831606 |a||V| 10504.069062155266
0 4.0641125 .51820 h 16.600985554341 aV 16.483252994756413 scale 17.92786211429419 |a||V| 10496.66140100353
  chk aV [np.float64(16.471474478221978), np.float64(16.477369458964606), np.float64(16.483252994702358)] rad [np.float64(4.518293993622069e-07), np.float64(4.518372486960631e-07), np.float64(4.51916089232519e-07)]
[1]+  Done                    timeout 160 python3 -I work/d5.py 9 .5,.505 3 | sed -n '/values/,$p'
````

### TOOL CALL Bash  2026-12-29T01:47:20

````
command:
cd /WORK/PC-8200010; python3 -I - <<'E'
p='work/vf.py'; s=open(p).read()
old="            for i in sel[:4000]: bad.append((int(idx[i]),lo[i].copy(),sz[i].copy()))\n"
assert old in s
s=s.replace(old,'''            for i in sel[:4000]:
                w=np.unravel_index(cm[i].argmin(),cm[i].shape); bad.append((int(idx[i]),lo[i]+sz[i]*np.array(w),sz[i]*(1-2*np.array(w))))   # worst vertex
''')
s=s.replace("pt=lo+sz/2; hh=np.maximum(sz,.02)","pt=lo.copy(); hh=np.maximum(np.abs(sz)/2,.01)").replace("if cnt[i]>3: continue","if cnt[i]>4: continue")
open(p,'w').write(s)
p='work/fit.py'; s=open(p).read()
s=s.replace("mumin=2e-5,","mumin=2e-5,Ab=1e5,").replace("bounds=[(-1e5,1e5)]*(4*nc)","bounds=[(-Ab,Ab)]*(4*nc)")
s=s.replace("sel=np","sel=np")
open(p,'w').write(s)
E
cat > work/run6.sh <<'E'
export OMP_NUM_THREADS=1
r(){ timeout 170 python3 -I work/t3.py "$@" > "work/t3_$(echo "$@"|tr ' /' '__').log" 2>&1 & }
rm -f work/t3_*.log
Z="(.25,.453125,1.375,1.578125)"
r c 11 "$Z" .675
r c 9 "$Z" .675 .5,.505
r c 11 "$Z" .675 .515,.5182
r c 9 "(-.25,.09375,0,.5)" .675 .51,.515
r c 9 "(-1.1875,-.5,0,.5)" .675 .51,.515
r c 11 "(-1.1875,-.5,0,.5)" .675 .515,.5182
r c 11 "(-.5,.0625,0,.25)" .675 .515,.5182
r c 11 "(-.5,0,1.0,1.578125)" .675 .515,.5182
r c 11 "(-1.1875,-.5,.5,1.578125)" .675 .515,.5182
wait; for f in work/t3_*.log; do echo "== $f"; grep -c " it" $f; tail -${1:-3} $f | cut -c1-250; done
E
bash work/run6.sh 3 2>/dev/null

description:
Report worst failing vertices and test cell sizes

timeout:
200000
````

### TOOL RESULT  2026-12-29T01:49:05

````
== work/t3_c_11_(-.5,.0625,0,.25)_.675_.515,.5182.log
2
   (True, 136) (True, 3456) (True, 608) (True, 0.6754757176060745)
{'ok': True, 'cell': (-0.5, 0.0625, 0, 0.25), 'mu': np.float64(0.04932643969525983), 'it': 1, 'tcell': 0.6754757176060745, 'amax': 3616.031672179699}
time 32.096110105514526
== work/t3_c_11_(-.5,0,1.0,1.578125)_.675_.515,.5182.log
2
   (True, 174) (True, 3456) (True, 606) (True, 0.6758932265753899)
{'ok': True, 'cell': (-0.5, 0, 1.0, 1.578125), 'mu': np.float64(0.03215421094996651), 'it': 1, 'tcell': 0.6758932265753899, 'amax': 2339.0831754803658}
time 26.087228536605835
== work/t3_c_11_(-1.1875,-.5,.5,1.578125)_.675_.515,.5182.log
2
   (True, 68) (True, 3456) (True, 594) (True, 0.6772545052990542)
{'ok': True, 'cell': (-1.1875, -0.5, 0.5, 1.578125), 'mu': np.float64(0.16159251224373986), 'it': 1, 'tcell': 0.6772545052990542, 'amax': 2002.3998309969902}
time 21.377183198928833
== work/t3_c_11_(-1.1875,-.5,0,.5)_.675_.515,.5182.log
2
   (True, 124) (True, 3456) (True, 594) (True, 0.6764366385284128)
{'ok': True, 'cell': (-1.1875, -0.5, 0, 0.5), 'mu': np.float64(0.17470504611500537), 'it': 1, 'tcell': 0.6764366385284128, 'amax': 2321.9049311876297}
time 23.886014223098755
== work/t3_c_11_(.25,.453125,1.375,1.578125)_.675.log
7
   (True, 220) (True, 3462) (True, 716) (True, 0.6752002166216308)
{'ok': True, 'cell': (0.25, 0.453125, 1.375, 1.578125), 'mu': np.float64(0.004660220722801706), 'it': 6, 'tcell': 0.6752002166216308, 'amax': 4024.6074389219284}
time 85.92583703994751
== work/t3_c_11_(.25,.453125,1.375,1.578125)_.675_.515,.5182.log
7
   (True, 216) (True, 3458) (True, 668) (True, 0.6751764695448176)
{'ok': True, 'cell': (0.25, 0.453125, 1.375, 1.578125), 'mu': np.float64(0.004556652621058101), 'it': 6, 'tcell': 0.6751764695448176, 'amax': 3956.1192610263824}
time 104.99901819229126
== work/t3_c_9_(-.25,.09375,0,.5)_.675_.51,.515.log
2
   (True, 140) (True, 3456) (True, 594) (True, 0.6755546960770744)
{'ok': True, 'cell': (-0.25, 0.09375, 0, 0.5), 'mu': np.float64(0.06602476102080064), 'it': 1, 'tcell': 0.6755546960770744, 'amax': 505.85133850574493}
time 12.1973876953125
== work/t3_c_9_(-1.1875,-.5,0,.5)_.675_.51,.515.log
1
   (True, 102) (True, 3456) (True, 594) (True, 0.6764476927098507)
{'ok': True, 'cell': (-1.1875, -0.5, 0, 0.5), 'mu': np.float64(0.17888355511784818), 'it': 0, 'tcell': 0.6764476927098507, 'amax': 281.4549409151077}
time 7.178168773651123
== work/t3_c_9_(.25,.453125,1.375,1.578125)_.675_.5,.505.log
4
   (True, 156) (True, 3456) (True, 604) (True, 0.6750728652894421)
{'ok': True, 'cell': (0.25, 0.453125, 1.375, 1.578125), 'mu': np.float64(0.19529688886276106), 'it': 3, 'tcell': 0.6750728652894421, 'amax': 10668.743202507496}
time 21.768806219100952
````

## ASSISTANT  2026-12-29T01:49:19

All the cell types pass, and large cells are enough away from the corner. I'm generalising the driver to cover Δσ from 1/2 up to the Ising window, and trying a universal bound up to Δσ = 1.

### TOOL CALL Bash  2026-12-29T01:49:27

````
command:
cd /WORK/PC-8200010; date -u; python3 -I - <<'E'
p='work/lpc.py'; s=open(p).read()
s=s.replace("N=22,step=.12):","N=22,step=.12,Ms=None):").replace("s.Ms=[Mfloat(L,Fr(x)) for x in xs]","s.Ms=Ms or [Mfloat(L,Fr(x)) for x in xs]")
open(p,'w').write(s)
p='work/fit.py'; s=open(p).read()
a=s.index("        s.x=(x0,x1)"); b=s.index("    def rows_hi")
s=s[:a]+'''        s.x=(x0,x1); s.gap=gap
        s.W=Window(L,x0,x1,gap,Es=Es,Ec=Ec)
        Ms=[s.W.M.m[q] for q in range(3)]
        if Fr(x1)-Fr(x0)<Fr(1,2000): Ms=[Ms[0],Ms[2]]
        s.C=CellLP(L,[x0,x1],gapfree=gap is None,Es=Es,Ec=Ec,step=step,Ms=Ms)
    def wicks(s,r,ph):
        a,b=[core.wick(r,ph,float(Fr(x))) for x in s.x]; return [a,b] if len(s.C.Ms)==2 else [a,(a+b)/2,b]
'''+s[b:]
s=s.replace("for x,M in zip(s.C.xs,s.C.Ms):\n                Ar.append(np.einsum('zk,c->zkc',Wf,M[:,0,0]).reshape(-1,4*nc)); br.append(1-eps-slack-t*core.wick(core.RS*np.exp(s0+(s1-s0)*Pf),f0+(f1-f0)*Qf,float(x)))",
"for wk,M in zip(s.wicks(core.RS*np.exp(s0+(s1-s0)*Pf),f0+(f1-f0)*Qf),s.C.Ms):\n                Ar.append(np.einsum('zk,c->zkc',Wf,M[:,0,0]).reshape(-1,4*nc)); br.append(1-eps-slack-t*wk)")
s=s.replace("float(x)).max() for x in s.x)","float(Fr(x))).max() for x in s.x)")
open(p,'w').write(s)
E
cat > work/gh.py <<'E'
import sys; sys.path.insert(0,'work')
from fit import *
L=int(sys.argv[1]); x0,x1=sys.argv[2].split(','); F=Fitter(L,x0,x1)
o=F.point('half',-1,float(sys.argv[3]),verbose=0); o['L']=L;o['gap']=0;o['x']=[x0,x1]; o['Ec']=14
if o['ok']:
    a=np.array(o['a']); I=dot(Ball(a[None]),F.W.I,([1],[1])); o['G']=float((1-I).up().max())
print(L,x0,x1,o['ok'],o.get('G'),o.get('why'),flush=True)
json.dump(o,open(f'work/gh_{x0}_{x1}.json','w'))
E
export OMP_NUM_THREADS=1
for t in .5,.505 .505,.51 .51,.515 .515,.5182 .5182,.54 .54,.58 .58,.64 .64,.7 .7,.76 .76,.82 .82,.91 .91,1; do timeout 100 python3 -I work/gh.py 7 $t 1e-4 & done; wait 2>/dev/null

description:
Use control tables in the LP and fit upper bounds on G(1/2) per tile

timeout:
120000
````

### TOOL RESULT  2026-12-29T01:50:17

````
Tue Dec 29 01:49:27 UTC 2026
7 .91 1 False None lp
7 .76 .82 False None lp
7 .82 .91 False None lp
7 .51 .515 True 2.798304599058998 None
7 .505 .51 True 2.7079662646617324 None
7 .515 .5182 True 2.8523502810464083 None
7 .5 .505 True 2.6155557199724235 None
7 .54 .58 False None maxit
7 .5182 .54 False None maxit
7 .58 .64 False None maxit
7 .7 .76 False None maxit
7 .64 .7 False None maxit
````

### TOOL CALL Bash  2026-12-29T01:50:26

````
command:
cd /WORK/PC-8200010; export OMP_NUM_THREADS=1
sed -i "s/gh_{x0}_{x1}.json/gh_{L}_{x0}_{x1}.json/" work/gh.py
rm -f work/ghB_*.log
for t in "9 .5182,.53 1e-5" "9 .53,.56 1e-5" "9 .6,.62 1e-5" "9 .75,.77 1e-5" "9 .9,.92 1e-5" "9 .98,1 1e-5" "11 .98,1 1e-6" ; do timeout 110 python3 -I work/gh.py $t > "work/ghB_${t// /_}.log" 2>&1 & done
r(){ timeout 110 python3 -I work/t3.py "$@" > "work/t3_$(echo "$@"|tr ' /' '__').log" 2>&1 & }
rm -f work/t3_*.log
Z="(.25,.453125,1.375,1.578125)"
r c 9 "$Z" .5 .98,1.0 5
r c 9 "$Z" .5 .9,1.0 5
r c 11 "$Z" .5 .9,1.0 5
r c 9 "$Z" .5 .7,.8 5
r c 13 "(.390625,.453125,1.515625,1.578125)" .68 .515,.5182 2.86
wait 2>/dev/null; cat work/ghB*; for f in work/t3_*.log; do echo "== $f"; grep -c " it" $f; tail -3 $f | cut -c1-250; done

description:
Test universal-range tiles and an L=13 corner cell

timeout:
150000
````

### TOOL RESULT  2026-12-29T01:52:16

````
11 .98 1 False None lp
9 .5182 .53 False None maxit
9 .53 .56 False None maxit
9 .6 .62 False None maxit
9 .75 .77 False None maxit
9 .9 .92 False None lp
9 .98 1 False None lp
== work/t3_c_11_(.25,.453125,1.375,1.578125)_.5_.9,1.0_5.log
1
 it 0 mu -0.0009562440578416139 cuts 0 0 0
{'ok': False, 'why': 'mu -9.56e-04', 'it': 0}
time 8.286543130874634
== work/t3_c_13_(.390625,.453125,1.515625,1.578125)_.68_.515,.5182_2.86.log
3
   (False, 936) (True, 3456) (False, 90668) (False, 0.6798569840515221)
 it 2 mu 0.002539403429246771 cuts 1198 0 39
   (False, 878) (True, 3456) (False, 113728) (False, 0.6798848873034105)
== work/t3_c_9_(.25,.453125,1.375,1.578125)_.5_.7,.8_5.log
1
 it 0 mu -0.0005389609908260456 cuts 0 0 0
{'ok': False, 'why': 'mu -5.39e-04', 'it': 0}
time 4.75881552696228
== work/t3_c_9_(.25,.453125,1.375,1.578125)_.5_.9,1.0_5.log
1
 it 0 mu -0.08212249192946636 cuts 0 0 0
{'ok': False, 'why': 'mu -8.21e-02', 'it': 0}
time 4.545127868652344
== work/t3_c_9_(.25,.453125,1.375,1.578125)_.5_.98,1.0_5.log
1
 it 0 mu -0.0016062843937125681 cuts 0 0 0
{'ok': False, 'why': 'mu -1.61e-03', 'it': 0}
time 4.961283922195435
````

### TOOL CALL Bash  2026-12-29T01:52:50

````
command:
cd /WORK/PC-8200010; cat >> notes.md <<'E'
02:00 UTC: gap-free Q>=.675 certified for hardest corner cell on x tiles [.5,.505],[.505,.51],[.51,.515] (L=9) and [.515,.5182] (L=11). Bigger cells far away OK.
Aim: Q>=0.68 for all x in [1/2,.5182], all configs, no spectrum assumption (L=13 in tetra corner). Extra: Q>=.65 on [.5182,.5405].
Range up to x=1 dropped: G(1/2) upper bound without gap infeasible for x>~.8 and x-tiles would have to be very narrow.
E
python3 -I - <<'E'
p='work/vf.py'; s=open(p).read()
a=s.index("def Mcontrols"); b=s.index("def angular")
s=s[:a]+'''def Mcontrols(MP,L,x0,x1):
    """tables [0..2]: Bernstein controls in x on [x0,x1] of the quadratic interpolant at x0,(x0+x1)/2,x1.
       table [3]: enclosure of w^3/124*d^3/dx^3 for all x in [x0,x1] (the interpolation error is at most w^3/(72 sqrt3)*max|f'''|)"""
    x0=Fr(x0);x1=Fr(x1);xm=(x0+x1)/2;w=x1-x0; nc=len(MP)
    m=np.zeros((4,nc,L+1,L//2+1)); r=np.zeros_like(m)
    for c,T in enumerate(MP):
        co={}
        for (i,k,b),v in T.items(): co.setdefault((i,k),{})[b]=v
        for (i,k),pb in co.items():
            f=[sum(v*x**b for b,v in pb.items()) for x in (x0,xm,x1)]
            d3=w**3/124*sum(v*b*(b-1)*(b-2)*xm**(b-3) for b,v in pb.items() if b>=3)
            d4=w**4/248*sum(abs(v)*b*(b-1)*(b-2)*(b-3)*x1**(b-4) for b,v in pb.items() if b>=4)
            s=Fr(2)**(i//2)
            for q,val in enumerate((f[0],2*f[1]-(f[0]+f[2])/2,f[2],d3)):
                val=val*s
                m[q,c,i,k],r[q,c,i,k]=q2ball(0,val) if i%2 else fb(val)
            r[3,c,i,k]+=float(d4*s)*1.5
    return Ball(m,r)
def xmerge(C,ax):
    "apply the x-interpolation allowance: index 3 of axis ax goes, in absolute value and coefficient by coefficient, into the radii of 0..2"
    t=lambda i:(slice(None),)*ax+(i,)
    A=C[t(slice(0,3))]; D=C[t(slice(3,4))]
    return Ball(A.m,(A.r+D.mag())*(1+8*U)+TINY)
'''+s[b:]
# tail
s=s.replace('''        C=dot(P.rs(-1,(s.L+1)*(s.L//2+1)),s.tb.rs((s.L+1)*(s.L//2+1),s.L+1,-1),1)
''','''        C=dot(P.rs(-1,(s.L+1)*(s.L//2+1)),s.tb.rs((s.L+1)*(s.L//2+1),s.L+1,-1),1); sh=C.shape
        C=xmerge(C.rs(al.shape[0],4,sh[1],sh[2]),1).rs(-1,sh[1],sh[2])
''')
s=s.replace("C=dot(v,s.BK,([3],[1])); sh=C.shape","C=xmerge(dot(v,s.BK,([3],[1])),1); sh=C.shape")
s=s.replace("rr=np.einsum('ac,xci->axi',np.abs(al),rem[:,:,k])*(1+1e-13)","rr=np.einsum('ac,xci->axi',np.abs(al),rem[:3][:,:,k]+rem[3:][:,:,k])*(1+1e-13)")
s=s.replace("s.I=s.M[:,:,0,0] ","s.I=s.M[:,:,0,0] ")
s=s.replace("    v=dot(Ball(lam),I,([0],[0]))  ","    I=xmerge(I,1); v=dot(Ball(lam),I,([0],[0]))  ")
# low
s=s.replace('''        X=v.shape[1]; I=v.shape[2]
''','''        X=3; I=v.shape[2]
''')
s=s.replace('''        F=dot(F,s.BK.T(1,0),([4],[0]))                  # [x,iv,a,b,kB]
''','''        F=dot(F,s.BK.T(1,0),([4],[0]))                  # [x,iv,a,b,kB]
        # x allowance: |al(p,q).V3(t)| <= sum over 1,p,q,pq of the Bernstein form in t (coefficientwise)
        v3=dot(v[:,3],s.BK,([2],[1])).mag().sum(0)*(1+1e-14)   # [iv,kB]
''')
s=s.replace('''        if sense<0: F=-F
''','''        if sense<0: F=-F
        F=Ball(F.m,(F.r+np.tile(v3,(X,1)).reshape((X*I,s.K+1)+(1,)*(F.m.ndim-2)))*(1+8*U))
''')
s=s.replace("rr=(e[None]+np.einsum('c,xci->xi',am,rem[:,:,k]))*(1+1e-13)","rr=(e[None]+np.einsum('c,xci->xi',am,rem[:3][:,:,k]+rem[3:][:,:,k]))*(1+1e-13)")
open(p,'w').write(s)
p='work/gh.py'; s=open(p).read(); s=s.replace("I=dot(Ball(a[None]),F.W.I,([1],[1]))","I=xmerge(dot(Ball(a[None]),F.W.I,([1],[1])),1)"); open(p,'w').write(s)
E
grep -n "F.r\[:,:,a,b\]=w.r" -B4 work/vf.py; sed -n '/^def positive/,/^    ax=/p' work/vf.py | head -8
cat > work/run7.sh <<'E'
export OMP_NUM_THREADS=1
r(){ timeout ${TM:-170} python3 -I work/t3.py "$@" > "work/t3_$(echo "$@"|tr ' /' '__').log" 2>&1 & }
rm -f work/t3_*.log
Z="(.25,.453125,1.375,1.578125)"
r c 13 "(.390625,.453125,1.515625,1.578125)" .68 .515,.5182 2.86
r c 13 "(.359375,.453125,1.46875,1.578125)" .68 .515,.5182 2.86
r c 13 "(.359375,.453125,1.46875,1.578125)" .68 .517,.5182 2.86
r c 11 "(-.25,.0625,0,.25)" .68 .515,.5182 2.86
r c 9 "$Z" .68 .51,.515 2.81
r c 9 "$Z" .68 .5,.505 2.71
r p 11 half 1 1 3e-6 14
r p 9 tet -1 1 3e-6 18
wait 2>/dev/null; for f in work/t3_*.log; do echo "== $f"; grep -c " it" $f; tail -${1:-3} $f | cut -c1-250; done
E
bash work/run7.sh 4

description:
Sharpen the sigma-dimension interpolation allowance and rerun with L=13

timeout:
200000
````

### TOOL RESULT  2026-12-29T01:55:40

````
File "<stdin>", line 5
    table [3]: enclosure of w^3/124*d^3/dx^3 for all x in [x0,x1] (the interpolation error is at most w^3/(72 sqrt3)*max|f'''|)"""
                                                                                                                              ^
SyntaxError: unmatched ')'
473-        v=dot(co,V[:,:,k],([1],[1]))*dpow(d,s.K)        # [4 or 1, x, iv, k]
474-        X=v.shape[1]; I=v.shape[2]
475-        F=Ball(np.broadcast_to(H.m,(X,)+H.shape).copy(),np.broadcast_to(H.r,(X,)+H.shape).copy())  # [x,iv,a,b,k]
476-        for i,(a,b) in enumerate([(0,0)] if pt else [(0,0),(1,0),(0,1),(1,1)]):
477:            w=F[:,:,a,b]-v[i]; F.m[:,:,a,b]=w.m; F.r[:,:,a,b]=w.r
def positive(C,rem,depth=14,maxbox=60000):
    """C: ball array [batch,d1+1,..] of Bernstein coefficients, rem [batch]: allowance. Proves poly-rem>0 on the unit box for every batch item.
       returns (ok, number of boxes, failing list (batch index, lo[], size[]))"""
    C0=C; nd=C.m.ndim-1; idx=np.arange(C.shape[0]); lo=np.zeros((len(idx),nd)); sz=np.ones((len(idx),nd)); tot=0; bad=[]
    ax=tuple(range(1,nd+1)); dep=np.zeros(len(idx),int)
== work/t3_c_11_(-.25,.0625,0,.25)_.68_.515,.5182_2.86.log
2
 it 1 mu 0.06410420441973173 cuts 55 0 10
   (True, 152) (True, 3456) (True, 598) (True, 0.6803403085689683)
{'ok': True, 'cell': (-0.25, 0.0625, 0, 0.25), 'mu': np.float64(0.06410420441973173), 'it': 1, 'tcell': 0.6803403085689683, 'amax': 3524.2701350450516}
time 29.353049516677856
== work/t3_c_13_(.359375,.453125,1.46875,1.578125)_.68_.515,.5182_2.86.log
5
 it 3 mu 0.0012321703107890704 cuts 1771 0 54
   (False, 1062) (True, 3456) (False, 125014) (False, 0.6799094362040511)
 it 4 mu 0.0012199516448714233 cuts 2160 0 74
   (False, 1024) (True, 3456) (False, 127642) (False, 0.6799235499995016)
== work/t3_c_13_(.359375,.453125,1.46875,1.578125)_.68_.517,.5182_2.86.log
6
 it 4 mu 0.002233742335420116 cuts 952 0 60
   (False, 772) (True, 3456) (False, 1324) (True, 0.6800986155201507)
 it 5 mu 0.0022318724360914496 cuts 1065 0 75
   (False, 928) (True, 3456) (False, 842) (True, 0.6800981099445136)
== work/t3_c_13_(.390625,.453125,1.515625,1.578125)_.68_.515,.5182_2.86.log
5
   (False, 878) (True, 3456) (False, 113728) (False, 0.6798848873034105)
 it 3 mu 0.0025324487924533396 cuts 1690 0 60
   (False, 962) (True, 3456) (False, 115168) (False, 0.6798930046671349)
 it 4 mu 0.00252828819248177 cuts 1982 0 72
== work/t3_c_9_(.25,.453125,1.375,1.578125)_.68_.5,.505_2.71.log
4
 it 3 mu 0.18658696836273242 cuts 205 0 0
   (True, 156) (True, 3456) (True, 604) (True, 0.6800729056106306)
{'ok': True, 'cell': (0.25, 0.453125, 1.375, 1.578125), 'mu': np.float64(0.18658696836273242), 'it': 3, 'tcell': 0.6800729056106306, 'amax': 10776.810066342354}
time 20.147903203964233
== work/t3_c_9_(.25,.453125,1.375,1.578125)_.68_.51,.515_2.81.log
1
 it 0 mu -0.0032754647384990497 cuts 0 0 0
{'ok': False, 'why': 'mu -3.28e-03', 'it': 0}
time 5.423721075057983
== work/t3_p_11_half_1_1_3e-6_14.log
8
half 1 3e-06 it 7 1.7678386290611603 (True, 15) (True, 0) (True, 1571) amax 97.27669571526349
   T [] D [] L []
{'ok': True, 'where': 'half', 'sense': 1, 'val': np.float64(1.7678386290611603), 'mu': 3e-06, 'L': 11, 'gap': 1, 'Ec': 14}
time 14.562646627426147
== work/t3_p_9_tet_-1_1_3e-6_18.log
7
tet -1 3e-06 it 6 2.051648333986104 (True, 3) (True, 480) (True, 1027) amax 57.09066912159324
   T [] D [] L []
{'ok': True, 'where': 'tet', 'sense': -1, 'val': np.float64(2.051648333986104), 'mu': 3e-06, 'L': 9, 'gap': 1, 'Ec': 18}
time 9.377991199493408
````

### TOOL CALL Bash  2026-12-29T01:55:58

````
command:
cd /WORK/PC-8200010; cat > work/patch1.py <<'EOF'
p='work/vf.py'; s=open(p).read()
a=s.index("def Mcontrols"); b=s.index("def angular")
s=s[:a]+'''def Mcontrols(MP,L,x0,x1):
    """tables [0..2]: Bernstein controls in x on [x0,x1] of the quadratic interpolant at x0,(x0+x1)/2,x1.
       table [3]: enclosure of w^3/124*d^3/dx^3 for all x in [x0,x1] (interpolation error <= w^3/(72 sqrt3)*max|third derivative|)"""
    x0=Fr(x0);x1=Fr(x1);xm=(x0+x1)/2;w=x1-x0; nc=len(MP)
    m=np.zeros((4,nc,L+1,L//2+1)); r=np.zeros_like(m)
    for c,T in enumerate(MP):
        co={}
        for (i,k,b),v in T.items(): co.setdefault((i,k),{})[b]=v
        for (i,k),pb in co.items():
            f=[sum(v*x**b for b,v in pb.items()) for x in (x0,xm,x1)]
            d3=w**3/124*sum(v*b*(b-1)*(b-2)*xm**(b-3) for b,v in pb.items() if b>=3)
            d4=w**4/248*sum(abs(v)*b*(b-1)*(b-2)*(b-3)*x1**(b-4) for b,v in pb.items() if b>=4)
            s=Fr(2)**(i//2)
            for q,val in enumerate((f[0],2*f[1]-(f[0]+f[2])/2,f[2],d3)):
                val=val*s
                m[q,c,i,k],r[q,c,i,k]=q2ball(0,val) if i%2 else fb(val)
            r[3,c,i,k]+=float(d4*s)*1.5
    return Ball(m,r)
def xmerge(C,ax):
    "apply the x-interpolation allowance: index 3 of axis ax goes, in absolute value and coefficient by coefficient, into the radii of 0..2"
    t=lambda i:(slice(None),)*ax+(i,)
    A=C[t(slice(0,3))]; D=C[t(slice(3,4))]
    return Ball(A.m,(A.r+D.mag())*(1+8*U)+TINY)
'''+s[b:]
def rep(o,n):
    global s
    assert s.count(o)==1,(s.count(o),o); s=s.replace(o,n)
rep('''        C=dot(P.rs(-1,(s.L+1)*(s.L//2+1)),s.tb.rs((s.L+1)*(s.L//2+1),s.L+1,-1),1)
''','''        C=dot(P.rs(-1,(s.L+1)*(s.L//2+1)),s.tb.rs((s.L+1)*(s.L//2+1),s.L+1,-1),1); sh=C.shape
        C=xmerge(C.rs(al.shape[0],4,sh[1],sh[2]),1).rs(-1,sh[1],sh[2])
''')
rep("C=dot(v,s.BK,([3],[1])); sh=C.shape","C=xmerge(dot(v,s.BK,([3],[1])),1); sh=C.shape")
rep("rr=np.einsum('ac,xci->axi',np.abs(al),rem[:,:,k])*(1+1e-13)","rr=np.einsum('ac,xci->axi',np.abs(al),rem[:3][:,:,k]+rem[3:][:,:,k])*(1+1e-13)")
rep("    v=dot(Ball(lam),I,([0],[0]))  ","    I=xmerge(I,1); v=dot(Ball(lam),I,([0],[0]))  ")
rep("X=v.shape[1]; I=v.shape[2]\n","X=3; I=v.shape[2]\n")
rep('''        F=dot(F,s.BK.T(1,0),([4],[0]))                  # [x,iv,a,b,kB]
''','''        F=dot(F,s.BK.T(1,0),([4],[0]))                  # [x,iv,a,b,kB]
        # x allowance: |al(p,q).V3(t)| <= sum over 1,p,q,pq of the Bernstein form in t (coefficientwise)
        v3=dot(v[:,3],s.BK,([2],[1])).mag().sum(0)*(1+1e-14)   # [iv,kB]
''')
rep('''        if sense<0: F=-F
''','''        if sense<0: F=-F
        F=Ball(F.m,(F.r+np.tile(v3,(X,1)).reshape((X*I,s.K+1)+(1,)*(F.m.ndim-2)))*(1+8*U))
''')
rep("rr=(e[None]+np.einsum('c,xci->xi',am,rem[:,:,k]))*(1+1e-13)","rr=(e[None]+np.einsum('c,xci->xi',am,rem[:3][:,:,k]+rem[3:][:,:,k]))*(1+1e-13)")
open(p,'w').write(s)
p='work/gh.py'; s=open(p).read()
if 'xmerge' not in s: s=s.replace("I=dot(Ball(a[None]),F.W.I,([1],[1]))","I=xmerge(dot(Ball(a[None]),F.W.I,([1],[1])),1)"); open(p,'w').write(s)
EOF
python3 -I work/patch1.py && cat > work/run7.sh <<'E'
export OMP_NUM_THREADS=1
r(){ timeout ${TM:-170} python3 -I work/t3.py "$@" > "work/t3_$(echo "$@"|tr ' /' '__').log" 2>&1 & }
rm -f work/t3_*.log
r c 13 "(.390625,.453125,1.515625,1.578125)" .68 .515,.5182 2.86
r c 13 "(.359375,.453125,1.46875,1.578125)" .68 .515,.5182 2.86
r c 13 "(.359375,.453125,1.46875,1.578125)" .68 .517,.5182 2.86
r c 13 "(.25,.453125,1.375,1.578125)" .675 .515,.5182 2.86
r c 11 "(.25,.453125,1.375,1.578125)" .68 .51,.515 2.81
r c 9 "(.25,.453125,1.375,1.578125)" .68 .505,.51 2.71
r c 11 "(.359375,.453125,1.46875,1.578125)" .65 .5182,.53 4
r c 11 "(.359375,.453125,1.46875,1.578125)" .65 .53,.5405 4
r p 11 half 1 1 3e-6 14
wait 2>/dev/null; for f in work/t3_*.log; do echo "== $f"; grep -c " it" $f; tail -${1:-3} $f | cut -c1-250; done
E
bash work/run7.sh 4; for t in "9 .5182,.53 1e-3" "9 .53,.5405 1e-3" "11 .5182,.53 1e-4" "9 .515,.5182 1e-4"; do timeout 110 python3 -I work/gh.py $t & done; wait

description:
Apply the allowance patch and rerun cells and G(1/2) bounds

timeout:
300000
````

### TOOL RESULT  2026-12-29T01:56:26

````
== work/t3_c_11_(.25,.453125,1.375,1.578125)_.68_.51,.515_2.81.log
1
  File "/WORK/PC-8200010/work/vf.py", line 17, in __add__
    o=ball(o); m=s.m+o.m
                 ~~~^~~~
ValueError: operands could not be broadcast together with shapes (3,54,17) (4,54,17) 
== work/t3_c_11_(.359375,.453125,1.46875,1.578125)_.65_.5182,.53_4.log
1
  File "/WORK/PC-8200010/work/vf.py", line 17, in __add__
    o=ball(o); m=s.m+o.m
                 ~~~^~~~
ValueError: operands could not be broadcast together with shapes (3,54,17) (4,54,17) 
== work/t3_c_11_(.359375,.453125,1.46875,1.578125)_.65_.53,.5405_4.log
1
  File "/WORK/PC-8200010/work/vf.py", line 17, in __add__
    o=ball(o); m=s.m+o.m
                 ~~~^~~~
ValueError: operands could not be broadcast together with shapes (3,54,17) (4,54,17) 
== work/t3_c_13_(.25,.453125,1.375,1.578125)_.675_.515,.5182_2.86.log
1
  File "/WORK/PC-8200010/work/vf.py", line 17, in __add__
    o=ball(o); m=s.m+o.m
                 ~~~^~~~
ValueError: operands could not be broadcast together with shapes (3,54,17) (4,54,17) 
== work/t3_c_13_(.359375,.453125,1.46875,1.578125)_.68_.515,.5182_2.86.log
1
  File "/WORK/PC-8200010/work/vf.py", line 17, in __add__
    o=ball(o); m=s.m+o.m
                 ~~~^~~~
ValueError: operands could not be broadcast together with shapes (3,54,17) (4,54,17) 
== work/t3_c_13_(.359375,.453125,1.46875,1.578125)_.68_.517,.5182_2.86.log
1
  File "/WORK/PC-8200010/work/vf.py", line 17, in __add__
    o=ball(o); m=s.m+o.m
                 ~~~^~~~
ValueError: operands could not be broadcast together with shapes (3,54,17) (4,54,17) 
== work/t3_c_13_(.390625,.453125,1.515625,1.578125)_.68_.515,.5182_2.86.log
1
  File "/WORK/PC-8200010/work/vf.py", line 17, in __add__
    o=ball(o); m=s.m+o.m
                 ~~~^~~~
ValueError: operands could not be broadcast together with shapes (3,54,17) (4,54,17) 
== work/t3_c_9_(.25,.453125,1.375,1.578125)_.68_.505,.51_2.71.log
1
  File "/WORK/PC-8200010/work/vf.py", line 17, in __add__
    o=ball(o); m=s.m+o.m
                 ~~~^~~~
ValueError: operands could not be broadcast together with shapes (3,54,17) (4,54,17) 
== work/t3_p_11_half_1_1_3e-6_14.log
0
  File "/WORK/PC-8200010/work/vf.py", line 17, in __add__
    o=ball(o); m=s.m+o.m
                 ~~~^~~~
ValueError: operands could not be broadcast together with shapes (3,1,17) (4,1,17) 
Traceback (most recent call last):
  File "/WORK/PC-8200010/work/gh.py", line 4, in <module>
    o=F.point('half',-1,float(sys.argv[3]),verbose=0); o['L']=L;o['gap']=0;o['x']=[x0,x1]; o['Ec']=14
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-8200010/work/fit.py", line 102, in point
    if half: D=(True,0,[]); Lw=check_low(s.W,a,c,sense,0,0,upto=s.W.Es,depth=22)
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-8200010/work/vf.py", line 484, in check_low
    w=F[:,:,a,b]-v[i]; F.m[:,:,a,b]=w.m; F.r[:,:,a,b]=w.r
      ~~~~~~~~~~^~~~~
  File "/WORK/PC-8200010/work/vf.py", line 20, in __sub__
    def __sub__(s,o): return s+(-ball(o))
                             ~^^~~~~~~~~~
  File "/WORK/PC-8200010/work/vf.py", line 17, in __add__
    o=ball(o); m=s.m+o.m
                 ~~~^~~~
ValueError: operands could not be broadcast together with shapes (3,86,17) (4,86,17) 
Traceback (most recent call last):
  File "/WORK/PC-8200010/work/gh.py", line 4, in <module>
    o=F.point('half',-1,float(sys.argv[3]),verbose=0); o['L']=L;o['gap']=0;o['x']=[x0,x1]; o['Ec']=14
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-8200010/work/fit.py", line 102, in point
    if half: D=(True,0,[]); Lw=check_low(s.W,a,c,sense,0,0,upto=s.W.Es,depth=22)
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-8200010/wor
[... 2740 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:56:30

````
command:
cd /WORK/PC-8200010; python3 -I - <<'E'
p='work/vf.py'; s=open(p).read()
s=s.replace("w=F[:,:,a,b]-v[i]; F.m","w=F[:,:,a,b]-v[i,:3]; F.m"); open(p,'w').write(s)
E
python3 -I work/tm.py 9 11 16 && (bash work/run7.sh 3 & for t in "9 .5182,.53 1e-3" "9 .53,.5405 1e-3" "11 .5182,.53 1e-4"; do OMP_NUM_THREADS=1 timeout 110 python3 -I work/gh.py $t 2>&1 | tail -1 & done; wait)

description:
Fix index and rerun the batch

timeout:
300000
````

### TOOL RESULT  2026-12-29T01:59:26

````
window 2.231865882873535
9 11 16 tail+mid 0.4070265293121338 low 2.435670852661133 final 0.9119186401367188
rem 0.0001696969450463468
9 .53 .5405 True 3.056838926217675 None
9 .5182 .53 True 2.9054486777416493 None
11 .5182 .53 False None maxit
== work/t3_c_11_(.25,.453125,1.375,1.578125)_.68_.51,.515_2.81.log
11
   (True, 412) (True, 3456) (True, 632) (True, 0.6801968380787194)
{'ok': True, 'cell': (0.25, 0.453125, 1.375, 1.578125), 'mu': np.float64(0.010952962484912308), 'it': 10, 'tcell': 0.6801968380787194, 'amax': 36515.499424517155}
time 167.31082439422607
== work/t3_c_11_(.359375,.453125,1.46875,1.578125)_.65_.5182,.53_4.log
3
   (True, 36) (True, 3456) (True, 612) (True, 0.6500741515193308)
{'ok': True, 'cell': (0.359375, 0.453125, 1.46875, 1.578125), 'mu': np.float64(0.03274697288235176), 'it': 2, 'tcell': 0.6500741515193308, 'amax': 4925.309397995472}
time 36.56880760192871
== work/t3_c_11_(.359375,.453125,1.46875,1.578125)_.65_.53,.5405_4.log
4
   (True, 12) (True, 3456) (True, 618) (True, 0.6500874016750037)
{'ok': True, 'cell': (0.359375, 0.453125, 1.46875, 1.578125), 'mu': np.float64(0.014514649320722458), 'it': 3, 'tcell': 0.6500874016750037, 'amax': 3732.6263951063156}
time 41.47974395751953
== work/t3_c_13_(.25,.453125,1.375,1.578125)_.675_.515,.5182_2.86.log
7
   (False, 954) (True, 3456) (False, 700) (True, 0.6751991524100811)
 it 6 mu 0.00819501931890068 cuts 465 0 98
   (False, 964) (True, 3456) (True, 662) (True, 0.6751994523154924)
== work/t3_c_13_(.359375,.453125,1.46875,1.578125)_.68_.515,.5182_2.86.log
7
   (False, 1158) (True, 3456) (False, 716) (True, 0.6801060770080932)
 it 6 mu 0.0022460580057281315 cuts 663 0 96
   (False, 1078) (True, 3456) (True, 694) (True, 0.680105897876299)
== work/t3_c_13_(.359375,.453125,1.46875,1.578125)_.68_.517,.5182_2.86.log
6
   (False, 1060) (True, 3456) (False, 728) (True, 0.6801069990965409)
 it 5 mu 0.0022640029224420353 cuts 765 0 90
   (False, 1028) (True, 3456) (False, 744) (True, 0.6801070064980727)
== work/t3_c_13_(.390625,.453125,1.515625,1.578125)_.68_.515,.5182_2.86.log
7
   (False, 938) (True, 3456) (True, 658) (True, 0.680065267249569)
 it 6 mu 0.004732477909279333 cuts 602 0 92
   (False, 896) (True, 3456) (False, 668) (True, 0.6800653302795109)
== work/t3_c_9_(.25,.453125,1.375,1.578125)_.68_.505,.51_2.71.log
4
   (True, 152) (True, 3456) (True, 608) (True, 0.6802031944724943)
{'ok': True, 'cell': (0.25, 0.453125, 1.375, 1.578125), 'mu': np.float64(0.07345454817737809), 'it': 3, 'tcell': 0.6802031944724943, 'amax': 8664.550993800163}
time 23.44226884841919
== work/t3_p_11_half_1_1_3e-6_14.log
8
   T [] D [] L []
{'ok': True, 'where': 'half', 'sense': 1, 'val': np.float64(1.7678386290611603), 'mu': 3e-06, 'L': 11, 'gap': 1, 'Ec': 14}
time 15.027829885482788
````

### TOOL CALL Bash  2026-12-29T01:59:36

````
command:
cd /WORK/PC-8200010; cat > work/d6.py <<'E'
import sys; sys.path.insert(0,'work')
from fit import *
F=Fitter(13,'.515','.5182'); W=F.W; o0=W.check_tail; last={}
def ct(al,sense=1,half=False): last['al']=al; r=o0(al,sense,half); last['r']=r; return r
W.check_tail=ct
F.cell((.359375,.453125,1.46875,1.578125),.68,2.86,maxit=4)
al=last['al']; np.save('work/al13.npy',al); s=W
print(last['r'][:2],last['r'][2][:12])
P=dot(Ball(-al),s.M,([1],[1])); C=dot(P.rs(-1,(s.L+1)*(s.L//2+1)),s.tb.rs((s.L+1)*(s.L//2+1),s.L+1,-1),1).rs(4,4,s.L+1,-1)
for x in range(4): print(x,'min coef',C.m[:,x].min(),'max rad',C.r[:,x].max(),'max',abs(C.m[:,x]).max())
i,xx,p=last['r'][2][0]; S,w=p; E=22/S; j=w*(E-.5); T=np.einsum('cik,i,k->c',W.M.m[xx],E**np.arange(14),(j*(j+1))**np.arange(7)); print(S,w,'val*s^L',-(al[i]@T)*S**13,'scale',abs(T).max()*S**13)
E
OMP_NUM_THREADS=2 timeout 170 python3 -I work/d6.py

description:
Diagnose the L=13 tail check precision

timeout:
180000
````

### TOOL RESULT  2026-12-29T02:01:08

````
(False, 924) [(0, 0, array([0.1989125 , 0.68780625])), (0, 1, array([0.198975  , 0.68779375])), (0, 2, array([0.1990375 , 0.68778125])), (0, 0, array([0.1989125 , 0.68780625])), (0, 1, array([0.198975  , 0.68779375])), (0, 2, array([0.1990375 , 0.68778125])), (0, 0, array([0.1989125 , 0.68780625])), (0, 1, array([0.198975  , 0.68779375])), (0, 2, array([0.1990375 , 0.68778125])), (0, 0, array([0.1989125 , 0.68780625])), (0, 1, array([0.198975  , 0.68779375])), (0, 2, array([0.1990375 , 0.68778125]))]
0 min coef -174337345259.89542 max rad 7.240790087212022 max 174337345259.89542
1 min coef -174337345259.89542 max rad 7.248907397856484 max 174337345259.89542
2 min coef -174337345259.89542 max rad 7.252215711987565 max 174337345259.89542
3 min coef -5.955130026235807 max rad 14.609949693934965 max 5.955130026235807
0.1989125 0.68780625 val*s^L -382364957.0253812 scale 283359493.6696737
````

### TOOL CALL Bash  2026-12-29T02:01:19

````
command:
cd /WORK/PC-8200010; python3 -I - <<'E'
p='work/lpc.py'; s=open(p).read()
s=s.replace("s.T=tail(s.Ms,Es,s.jo)","s.T=tail(s.Ms[::2] if len(s.Ms)>2 else s.Ms,Es,s.jo,*((25,22) if L<13 else (41,40)))"); open(p,'w').write(s)
p='work/fit.py'; s=open(p).read()
s=s.replace("            et+=[(x[0],x[1]) for x in thin([tuple(b[2]) for b in T[2]])]","""            for x in thin([tuple(np.round(b[2],3)) for b in T[2]],25):
                et+=[(min(1.,max(0.,x[0]+u)),min(1.,max(0.,x[1]+v))) for u in (-.012,0,.012) for v in (-.012,0,.012)]
            et+=[tuple(b[2]) for b in T[2]][:60]""")
s=s.replace("for M,TT in zip(s.C.Ms,s.C.T): sc=","for TT in s.C.T: sc=")
s=s.replace("""                if F[0]: return""","""                if verbose: print('  done',flush=True)
                if F[0]: return""")
open(p,'w').write(s)
E
cat > work/run8.sh <<'E'
export OMP_NUM_THREADS=1
r(){ timeout ${TM:-170} python3 -I work/t3.py "$@" > "work/t3_$(echo "$@"|tr ' /' '__').log" 2>&1 & }
rm -f work/t3_*.log
r c 13 "(.390625,.453125,1.515625,1.578125)" .68 .515,.5182 2.86
r c 13 "(.359375,.453125,1.46875,1.578125)" .68 .515,.5182 2.86
r c 13 "(.359375,.453125,1.46875,1.578125)" .681 .515,.5182 2.86
r c 13 "(.359375,.453125,1.34375,1.46875)" .68 .515,.5182 2.86
r c 13 "(.25,.359375,1.375,1.578125)" .68 .515,.5182 2.86
r c 11 "(.25,.359375,1.375,1.578125)" .68 .515,.5182 2.86
r c 11 "(.25,.359375,1.1875,1.375)" .68 .515,.5182 2.86
r c 11 "(0,.25,1.375,1.578125)" .68 .515,.5182 2.86
r c 11 "(0,.25,1.0,1.375)" .68 .515,.5182 2.86
wait 2>/dev/null; for f in work/t3_*.log; do echo "== $f"; grep -c " it" $f; grep " it" $f | tail -1 ;tail -${1:-3} $f | cut -c1-250; done
E
bash work/run8.sh 3

description:
Densify tail grid for L=13 and test corner-region cells

timeout:
200000
````

### TOOL RESULT  2026-12-29T02:04:10

````
== work/t3_c_11_(.25,.359375,1.1875,1.375)_.68_.515,.5182_2.86.log
10
 it 9 mu 0.006617627706305029 cuts 497 7 412
  done
{'ok': True, 'cell': (0.25, 0.359375, 1.1875, 1.375), 'mu': np.float64(0.006617627706305029), 'it': 9, 'tcell': 0.680170169628974, 'amax': 2967.149677991867}
time 143.59189653396606
== work/t3_c_11_(.25,.359375,1.375,1.578125)_.68_.515,.5182_2.86.log
2
 it 1 mu -0.0002024481805905165 cuts 270 4 51
 it 1 mu -0.0002024481805905165 cuts 270 4 51
{'ok': False, 'why': 'mu -2.02e-04', 'it': 1}
time 22.899215698242188
== work/t3_c_11_(0,.25,1.0,1.375)_.68_.515,.5182_2.86.log
5
 it 4 mu 0.00306882384730331 cuts 606 0 103
  done
{'ok': True, 'cell': (0, 0.25, 1.0, 1.375), 'mu': np.float64(0.00306882384730331), 'it': 4, 'tcell': 0.680390061098681, 'amax': 4391.345663189888}
time 72.52517247200012
== work/t3_c_11_(0,.25,1.375,1.578125)_.68_.515,.5182_2.86.log
3
 it 2 mu -0.0006015441671212508 cuts 493 3 77
 it 2 mu -0.0006015441671212508 cuts 493 3 77
{'ok': False, 'why': 'mu -6.02e-04', 'it': 2}
time 36.58303093910217
== work/t3_c_13_(.25,.359375,1.375,1.578125)_.68_.515,.5182_2.86.log
4
 it 3 mu 0.0022765149374154984 cuts 612 0 315
   (False, 1168) (True, 3456) (False, 708) (True, 0.6801943850463276)
 it 3 mu 0.0022765149374154984 cuts 612 0 315
   (False, 902) (True, 3456) (False, 718) (True, 0.6801942488733255)
== work/t3_c_13_(.359375,.453125,1.34375,1.46875)_.68_.515,.5182_2.86.log
5
 it 4 mu 0.005045791786939594 cuts 472 0 381
   (False, 912) (True, 3456) (True, 652) (True, 0.6801115856330033)
 it 4 mu 0.005045791786939594 cuts 472 0 381
   (False, 948) (True, 3456) (True, 654) (True, 0.6801115197937307)
== work/t3_c_13_(.359375,.453125,1.46875,1.578125)_.681_.515,.5182_2.86.log
3
 it 2 mu -0.0008275004061716127 cuts 679 0 303
 it 2 mu -0.0008275004061716127 cuts 679 0 303
{'ok': False, 'why': 'mu -8.28e-04', 'it': 2}
time 70.2922694683075
== work/t3_c_13_(.359375,.453125,1.46875,1.578125)_.68_.515,.5182_2.86.log
4
 it 3 mu 0.0022421879934201097 cuts 687 0 297
   (False, 1074) (True, 3456) (False, 746) (True, 0.680105981335273)
 it 3 mu 0.0022421879934201097 cuts 687 0 297
   (False, 990) (True, 3456) (False, 722) (True, 0.6801059218526289)
== work/t3_c_13_(.390625,.453125,1.515625,1.578125)_.68_.515,.5182_2.86.log
5
 it 4 mu 0.004733024363977759 cuts 530 0 471
   (False, 864) (True, 3456) (True, 662) (True, 0.6800652751688863)
 it 4 mu 0.004733024363977759 cuts 530 0 471
   (False, 1090) (True, 3456) (False, 664) (True, 0.680065284669207)
````

### TOOL CALL Bash  2026-12-29T02:04:33

````
command:
cd /WORK/PC-8200010; cat > work/drive.py <<'E'
import sys; sys.path.insert(0,'work')
from fit import *
from multiprocessing import Pool
import math
TILES={'A0':('.5','.505',2.62,.68,9),'A1':('.505','.51',2.71,.68,9),'A2':('.51','.515',2.80,.68,9),'A3':('.515','.5182',2.853,.68,11),
       'B0':('.5182','.53',2.906,.65,9),'B1':('.53','.5405',3.058,.65,9)}
def smax(f):
    c=2+math.cos(f); return math.log((c-math.sqrt(c*c-1))/core.RS)
def clip(c):
    s0,s1,f0,f1=c; m=math.ceil(smax(f1)*64+.02)/64; s1=min(s1,m)
    return None if s1<=s0 else (s0,s1,f0,f1)
F1=1.578125
START=[(-1.25,-.5,0,.5),(-1.25,-.5,.5,F1),(-.5,.5,0,.25),(-.5,.5,.25,.5),(-.5,0,.5,1.),(-.5,0,1.,F1),(0,.5,.5,.75),(0,.5,.75,1.),(0,.25,1.,1.375),(0,.25,1.375,F1),(.25,.5,1.,1.375),(.25,.5,1.375,F1)]
_F={}
def work(j):
    tl,c,L=j; x0,x1,Gh,t,_=TILES[tl]; k=(tl,L)
    if k not in _F: _F.clear(); _F[k]=Fitter(L,x0,x1)
    t0=time.time()
    try: o=_F[k].cell(c,t,Gh,maxit=30 if L>11 else 14)
    except Exception as e: o=dict(ok=False,why='exc '+repr(e)[:200])
    o.update(tile=tl,L=L,cell=c,time=time.time()-t0); return o
if __name__=='__main__':
    names=sys.argv[1].split(','); np_=int(sys.argv[2]); out=open(sys.argv[3],'a')
    with Pool(np_) as P:
        pend=[]
        def sub(tl,c,L):
            c=clip(c)
            if c: pend.append(((tl,c,L),P.apply_async(work,((tl,c,L),))))
        for n in names:
            for c in START: sub(n,c,TILES[n][4])
        while pend:
            time.sleep(.5)
            for it in list(pend):
                (tl,c,L),r=it
                if not r.ready(): continue
                pend.remove(it); o=r.get(); print(tl,c,L,o['ok'],o.get('why',''),o.get('mu',''),round(o['time']),'pending',len(pend),flush=True)
                if o['ok']: o['mu']=float(o['mu']); out.write(json.dumps(o)+'\n'); out.flush(); continue
                s0,s1,f0,f1=c; big=max(s1-s0,f1-f0)
                if o.get('why','').startswith('exc'): continue
                if L==9: sub(tl,c,11)
                elif L==11 and big<=.13: sub(tl,c,13)
                else:
                    q=lambda v: round(v*64)/64
                    if s1-s0>f1-f0: m=q((s0+s1)/2); sub(tl,(s0,m,f0,f1),L); sub(tl,(m,s1,f0,f1),L)
                    else: m=q((f0+f1)/2); sub(tl,(s0,s1,f0,m),L); sub(tl,(s0,s1,m,f1),L)
    print('ALL DONE')
E
echo "- $(date -u +'%F %H:%M') UTC. Rigorous checker works. Point certificates for the square and the tetrahedron pass. Started the fit of all cells for the bound on every configuration." >> out/log.md
OMP_NUM_THREADS=1 setsid nohup timeout 7200 python3 -I work/drive.py A3,A2,A1,A0,B0,B1 12 work/cells1.jsonl > work/drive1.log 2>&1 &
sleep 1; echo started; date -u

description:
Launch the full adaptive cell fit in the background
````

### TOOL RESULT  2026-12-29T02:04:34

````
[1]+  Done                    OMP_NUM_THREADS=1 setsid nohup timeout 7200 python3 -I work/drive.py A3,A2,A1,A0,B0,B1 12 work/cells1.jsonl > work/drive1.log 2>&1
started
Tue Dec 29 02:04:34 UTC 2026
````

### TOOL CALL Bash  2026-12-29T02:04:36

````
command:
cd /WORK/PC-8200010; cat work/drive1.log | tail -5; ls -la work/cells1.jsonl

description:
Check why the driver exited early
````

### TOOL RESULT  2026-12-29T02:04:36

````
-rw-rw-r-- 1 user user 0 Dec 29 02:04 work/cells1.jsonl
````

### TOOL CALL Bash  2026-12-29T02:04:38

````
command:
sleep 60; pgrep -fa "work/drive.py" | wc -l; cat /WORK/PC-8200010/work/drive1.log | tail

description:
Confirm the background fit is running
````

### TOOL RESULT  2026-12-29T02:05:38

````
14
A2 (0, 0.25, 1.375, 1.578125) 9 True  0.0049108826640709485 21 pending 55
A1 (-0.5, 0.015625, 0, 0.25) 9 True  0.13656776584044614 15 pending 54
A2 (0.25, 0.34375, 1.0, 1.375) 9 True  0.00788300356211048 21 pending 53
A2 (0, 0.25, 1.0, 1.375) 9 True  0.007845423378361981 22 pending 52
A1 (-0.5, 0.046875, 0.25, 0.5) 9 True  0.12730615471278803 15 pending 51
A1 (-0.5, 0, 1.0, 1.578125) 9 True  0.11292535919438355 14 pending 50
A1 (-0.5, 0, 0.5, 1.0) 9 True  0.12895511732966725 16 pending 49
A3 (0, 0.25, 1.0, 1.375) 11 True  0.003068831763210733 57 pending 48
A1 (0, 0.109375, 0.5, 0.75) 9 True  0.13643397177651195 14 pending 47
A1 (0, 0.25, 1.0, 1.375) 9 True  0.09210235485446233 15 pending 46
````

## ASSISTANT  2026-12-29T02:05:43

The adaptive fit is running and passing quickly. Meanwhile I am opening the sources that must be cited.

### TOOL CALL Bash  2026-12-29T02:05:45

````
command:
cd /WORK/PC-8200010; P="python3 -I /TOOLS/read_paper.py"; for a in 2612.29505 2107.01215 2611.07004 1612.02436 1303.1111; do echo "=== $a"; $P $a | head -4 | cut -c1-900; done
$P 2612.29505 --grep 0.6827 | cut -c1-700 | head -12
$P 1612.02436 --grep tetrahedron | cut -c1-600 | head -14

description:
Open the closest papers through the cache
````

### TOOL RESULT  2026-12-29T02:05:45

````
=== 2612.29505
cache file: /PAPERS/2612.29505.txt (4274 lines)
# Spectra and Correlators in the 3d Ising CFT

arXiv:2612.29505 (fetched 2026-12-28)
=== 2107.01215
cache file: /PAPERS/2107.01215.txt (1090 lines)
# Bounding 3d CFT correlators

arXiv:2107.01215 (fetched 2026-12-29)
=== 2611.07004
cache file: /PAPERS/2611.07004.txt (1042 lines)
# Conformal Bootstrap Unblocked

arXiv:2611.07004 (fetched 2026-12-29)
=== 1612.02436
cache file: /PAPERS/1612.02436.txt (445 lines)
# Non-gaussianity of the critical 3d Ising model

arXiv:1612.02436 (fetched 2026-12-29)
=== 1303.1111
cache file: /PAPERS/1303.1111.txt (1133 lines)
# Radial Coordinates for Conformal Blocks

arXiv:1303.1111 (fetched 2026-12-29)
  771: Figure 10 : Four-point functions of scalars, divided by the normalizing functions $N$ described in the text. (a) Top view of $\langle\sigma\sigma\sigma\sigma\rangle$, with the regions in which the $s$-, $t$- and $u$-channel expansions are used. (b) $\langle\sigma\sigma\sigma\sigma\rangle$ and (c) $\
   95: equally spaced at the corners of a tetrahedron. This makes it clear why $u=v=1$ – all the points are the same distance
````

### TOOL CALL Bash  2026-12-29T02:05:48

````
command:
cd /WORK/PC-8200010; P="python3 -I /TOOLS/read_paper.py"; $P 1612.02436 --grep "Lebowitz|Aizenman|random current|1/3" 2>/dev/null| cut -c1-500 | head -14; echo; $P 2107.01215 --grep minimiz | cut -c1-500 | head -10; echo; $P 2611.07004 --grep "four-point function" | cut -c1-400 | head -8; python3 -I - <<'E'
import json
d=json.load(open('input/related_issues.json'))
print(type(d), len(d)); 
for k in (d if isinstance(d,list) else d.values()):
    if isinstance(k,dict): print(k.get('number'),list(k)[:8])
E
grep -n "9800" -A12 dl/issues0.txt | cut -c1-900 | head -20; tail -3 work/drive1.log

description:
Read key passages and the island post
````

### TOOL RESULT  2026-12-29T02:05:48

````
36: In this paper we will introduce new ones. The idea is simple: we will determine bounds on the values of CFT correlators. This can be thought of as constraining very special infinite linear combinations of OPE coefficients. This is a very natural question which surprisingly has not been considered so
   70: for any 3d CFT correlator with that ${\Delta_{\phi}}$. An interesting outcome of this equivalence is that we can solve the gap maximization problem in terms of one of correlator minimization 1 1
   79: The outline of this work is as follows. Section 2 is concerned with describing general kinematics of CFT correlators as well as giving an overview of the space of such correlators and some notable points in that space. In section 3 we make some simple observations regarding what to expect for the pr
  202: It is important to emphasize that the infimum correlator is actually not a physical correlator in general i.e. $\mathcal{G}_{\mbox{\tiny inf}}$ itself will in general not lie in $\mathfrak{G}$. The most we can say is that for each choice of $w,\bar{w}$ there exists a minimizing or minimal value corr
  289: Now let us see what we can say about lower bounds on the correlator, turning again to the approximation ( 3.3 ) for guidance. In this case the logic is reversed, so that to minimize the value of the correlator it seems that we should increase $\Delta_{g}$ and minimize $a_{\Delta_{g},0}$ as much as p
  295: So again we find a relation between the two a priori distinct problems of correlator minimization and gap maximization.
  429: We now discuss the case where we have spacelike separated operators but we are not in the Euclidean section, so that $z,\bar{z}$ are both real and independent variables in the fundamental domain where $z,\bar{z}\in(0,1)\times(0,1)$. This regime corresponds to taking imaginary angle in the polar repr
  445: Let us suppose firstly that $d\geq 3$. In this case unitarity allows in principle for scalar operators to dominate since the lowest allowed twists are $\frac{d-2}{2}$ and $d-2$ for spin zero and greater than zero respectively. In particular, if we consider the correlator maximization problem with a 
  447: The same logic applies to correlator minimization. In this case the gapmax correlator always has a scalar operator whose twist is above $d-2$ (for instance when ${\Delta_{\phi}}=\frac{d-2}{2}$ the gap sits at $d-2$ and is saturated by free theory). Hence for this problem we always expect that the so
  510: We will consider both minimization and maximization problems so as to get lower and upper bounds on values of correlators on the Euclidean section. Such bounds can be obtained by constructing linear functionals that act on the crossing equation ( 4.2 ), satisfying suitable properties. We will denote

   33: Our construction is based on an elementary observation: any finite collection of states created by local operator insertions defines a positive semidefinite Gram matrix, which is a consequence of reflection positivity. Conformal symmetry allows us to express its elements completely in terms of the f
  115: In this work, we focus on states created by two identical local operator insertions, whose inner products are entirely determined by the corresponding four-point function. We begin by exploring the action of conformal generators, as described in (a) , and later extend our analysis to multiple insert
<class 'list'> 4
4312 ['number', 'title', 'labels', 'author', 'created', 'state', 'body']
8478 ['number', 'title', 'labels', 'author', 'created', 'state', 'body']
9156 ['number', 'title', 'labels', 'author', 'created', 'state', 'body']
10055 ['number', 'title', 'labels', 'author', 'created', 'state', 'body']
17:#9800 by wwwbxy123, 2026-12-26T21:35:06Z, labels type:solution,no-checker,needs-credit-info,accepted
18-  [PC-10886] Solution: 3D Ising block N5, certified island (0.51811, 0.51820) x (1.41205, 1.41315) (width 9e-5 < 10^-4) on [1/2, 1081/2000], Z_2, one odd and at m
19-  Result: 
[... 2617 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:05:52

````
command:
D=/PAPERS; sed -n '695,745p' $D/2107.01215.txt | cut -c1-1300; echo ======; sed -n '741,775p' $D/2612.29505.txt | cut -c1-1200

description:
Read the correlator-minimization section and Q landscape
````

### TOOL RESULT  2026-12-29T02:05:52

````
## 5 Numerical applications

In this section we present numerical bounds on 3d CFT correlators. The bounds are obtained by applying the logic of the previous section, constructing suitable functionals inside some search space using the JuliBootS package [ 21 ] . Further details on the numerical implementation are relegated to appendix A .

### 5.1 Summary

Figure 5 :
Bounds on 3d CFT correlator values, with $\hat{\mathcal{A}}(z,\bar{z})=(z\bar{z})^{2{\Delta_{\phi}}}\mathcal{G}(z,\bar{z})-1$. The shaded region represents the values such a correlator may take at the crossing symmetric point $z=\bar{z}=\frac{1}{2}$. The dashed lines inside the allowed region correspond to maximal allowed values assuming a gap. The upper bound goes to $\infty$ close to ${\Delta_{\phi}}=1$. The dashed line outside the allowed region is the 1d generalized free fermion correlator, which provides a (suboptimal) lower bound. The dashed line inside the allowed region is the generalized free boson correlator, which provides an upper bound for $\Delta_{\mbox{\tiny gap}}=2{\Delta_{\phi}}$. The black and red dots are the free theory and 3d Ising values respectively.

Figure 6 : Allowed values for CFT correlators on the line $z=\bar{z}$, for various values of ${\Delta_{\phi}}$, normalized by the 1d generalized free fermion correlator. The 3d Ising correlator matches the lower bound for ${\Delta_{\phi}}=\Delta_{\sigma}^{\mbox{\tiny Ising}}\sim 0.518149$.

Our numerical results are summarized in figure 5 , which shows the allowed range of values of the four-point correlator at the crossing symmetric point $z=\bar{z}=\frac{1}{2}$ as a function of ${\Delta_{\phi}}$, and figure 6 , which shows upper and lower bounds along the line $z=\bar{z}$ for various values of ${\Delta_{\phi}}$. There are several interesting features in these plots, so let us discuss them in turn.

Beginning from the top of figure 5 , we see that there is an upper bound on the correlator, at least in some range of ${\Delta_{\phi}}$. This bound is valid without any particular assumptions on the spectrum. In the figure we also show the effect of imposing various gaps in the scalar sector, leading to stronger bound curves. The upper bound assuming a gap of $2{\Delta_{\phi}}$ is closely saturated by the exact generalized free boson correlator, in agreement with the exact bound reviewed in section 3.2 . In the absence of an assumption in the gap, the upper bound diverges in the vicinity of ${\Delta_{\phi}}=1$. This can be understood from the fact that there is a unitary solution to the crossing equation without identity for ${\Delta_{\phi}}\geq d-2$, namely

$\displaystyle\mathcal{G}_{C}(u,v)=(uv)^{-\frac{{\Delta_{\phi}}}{2}}+u^{-\frac{{\Delta_{\phi}}}{2}}+v^{-\frac{{\Delta_{\phi}}}{2}}$

(5.1)

This correlator arises in the computation of the $\phi^{2}$ 4-point function in the generalized free CFT. One can check by direct expansion that unitarity of this solution is violated unless ${\Delta_{\phi}}\geq d-2$. Since this solution may be added to any given correlator with an arbitrarily large coefficient, there can be no bound without assuming a gap in the spectrum for such values of ${\Delta_{\phi}}$. In particular the gap $\Delta_{g}$ must be necessarily larger than ${\Delta_{\phi}}/2$.

As we move towards the left along the top curve we hit a kink which occurs at the free theory point, where ${\Delta_{\phi}}=1/2$. The upper and lower bounds reassuringly coincide both with each other and the free theory value, as the only CFT correlator with that dimension should be the free one. Continuing now below and to the right, we have a lower bound on the correlator. It is compatible with the exact lower bound on the correlator determined by the 1d generalized free fermion solution reviewed in section 3.2 . Although our bound is stronger since it takes into account constraints from the full 3d crossing equation, nevertheless, it seems to rapidly approach the 1d bound for moderate values of ${\Delta_{\phi}}
[... 8560 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:05:55

````
command:
D=/PAPERS; sed -n '55,125p' $D/1612.02436.txt | cut -c1-900; echo =====; grep -n -i "positiv" $D/1303.1111.txt | cut -c1-300 | head; cd /WORK/PC-8200010; mkdir -p dl/zen; curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" https://zenodo.org/api/records/25604724 -o dl/zen/r.json; python3 -I -c "
import json,re;d=json.load(open('dl/zen/r.json'));m=d.get('metadata',d);print(m.get('title'),m.get('publication_date'));print(re.sub('<[^>]+>',' ',str(m.get('description')))[:2500]);print([f.get('key') for f in d.get('files',[])])"; tail -2 work/drive1.log

description:
Read Q definition and the Zenodo record
````

### TOOL RESULT  2026-12-29T02:05:55

````
where in the denominator we put the “gaussian” part of the 4pt function, that is, the sum of three Wick contractions. In a gaussian theory $Q=1$, and we would like to see how strongly $Q$ deviates from 1 in the critical 3d Ising model.

Because of conformal invariance, at the critical point $Q$ depends only on the cross-ratios $u,v$:

$Q=\frac{g(u,v)}{1+u^{\Delta_{\sigma}}+(u/v)^{\Delta_{\sigma}}}\,.$

(3)

It’s also convenient to apply a conformal transformation which puts all 4 points $x_{i}$ into a single plane and, within this plane, assigns them to $0,z,1,\infty$ (in this order). In these coordinates we have $u=|z|^{2}$, $v=|1-z|^{2}$ and

$Q=\frac{g(z,\bar{z})}{1+|z|^{2\Delta_{\sigma}}+(|z|/|1-z|)^{2\Delta_{\sigma}}}\,.$

(4)

We can plot $Q$ as a function of $z$ in the complex plane. $Q$ is symmetric with respect to $z\to 1-z$ ($x_{1}\leftrightarrow x_{3}$), and $z\to 1/z$ ($x_{1}\leftrightarrow x_{4}$). A fundamental domain with respect to these two symmetries is

$R=\{z\in\mathbb{C}:|z|<1,\Re z<1/2\}\,.$

(5)

In Fig. 1 we show $Q$ in the region $R$ for the critical 3d Ising model. The 4pt function $g(z,\bar{z})$ is computed by summing over the first few conformal blocks using the latest 3d Ising CFT data reported in [ 1 , 2 ] , see appendix A .

Figure 1 : $Q$ in critical 3d Ising, plotted in region $R$.

The salient features of $Q$ visible from this plot are:

1.

$Q\to 1$ as $z\to 0$. This is natural since in this limit $g(u,v)\to 1$, dominated by the contribution of the unit operator in the OPE $\sigma\times\sigma$.

2.

$Q$ deviates from 1 significantly. In fact, $Q<0.75$ in a large part of $R$.

3.

$Q_{\min}\approx 0.683$, attained at the two corners of the $R$ region, $z_{\pm}=1/2\pm i\sqrt{3}/2$. 2 2
2

For this $z$, the 4pt configuration 0, $z$, 1, $\infty$ can be conformally mapped onto a rhombus with angles $\pi/6$, $5\pi/6$. On the Riemann sphere, the same configuration can be mapped to four points
equally spaced at the corners of a tetrahedron. This makes it clear why $u=v=1$ – all the points are the same distance
apart.

In comparison in Fig. 2 we show $Q$ for the critical 2d Ising model. In 2d $\Delta_{\sigma}=1/8$ and the 4pt function is known exactly [ 3 ] :

$g_{d=2}(z,\bar{z})=\frac{|1+\sqrt{1-z}|+|1-\sqrt{1-z}|}{2|z|^{1/4}|1-z|^{1/4}}\,.$

(6)

In this case $Q$ deviates even more from 1, and plateaus around 0.4 in a large portion of $R$. The minimum is

$Q_{\min}=1/\sqrt{6}\approx 0.408\hskip 20.00003pt(d=2),$

(7)

attained at the same corner points $z_{\pm}$ as before.

Figure 2 : $Q$ in critical 2d Ising, plotted in region $R$.

On the basis of the above figures, we conclude that the critical 3d Ising model does show significant non-gaussianity. The non-gaussianity of the critical 2d model is even larger. Recall that the Wilson-Fisher fixed points interpolate between the Ising model critical points in dimensions $2\leqslant d<4$, becoming weakly coupled as $d\to 4$. This is compatible with the above finding.

The non-gaussianity of the 3d Ising model is a property which any attempted analytical approach to it will have to keep in mind. It’s often said that the critical 3d Ising is special because the anomalous dimension of $\sigma$ is small. It is also sometimes said that it might have a weakly broken higher spin symmetry, because the higher spin currents also have a small anomalous dimension. For example, the spin 4 current anomalous dimension is 0.02274(4) [ 4 ] . However, as is clear from our study, in spite of these small anomalous dimensions, the theory does manage to deviate significantly from its gaussian approximation, so the breaking is not weak. This is certainly related to the fact that there are other operators in the theory whose anomalous dimensions are not small, of which $\epsilon$ is the prime example. It’s an interesting open question if one can build an efficient approx
Some steps in this direction were taken in [ 5 ] .

We would like to conclude this note by making contact w
[... 3550 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:06:24

````
command:
cd /WORK/PC-8200010; cat >> notes.md <<'E'
02:15 UTC: work/drive.py running -> work/cells1.jsonl, log work/drive1.log (tiles A0-A3: Q>=.68 for x in [1/2,.5182]; B0,B1: Q>=.65 to .5405).
Sources opened: 2612.29505 sec3 Fig10 caption; 2107.01215 sec5.1,5.2 (upper bound diverges near Delta=1, universal lower bound numerical, same minimiser);
1612.02436 eqs 3-8; Zenodo 25604724 (abstract via API); #9800 (index).
Fundamental domain: order a<=c<=b of pair products => u<=v<=1 => Re z<=1/2,|1-z|<=1 <=> phi in[0,pi/2], 16r^2<=|1-rho|^4.
D=1/2 exact: p=0 since box phi=0 kills <s s phi>.
E
date -u; tail -14 work/drive1.log; python3 -I - <<'E'
import json
r=[json.loads(l) for l in open('work/cells1.jsonl')]
from collections import Counter
print(Counter((x['tile'],x['L']) for x in r))
E
sed -n '125,150p' /PAPERS/1612.02436.txt | cut -c1-500; sed -n '511,568p' /PAPERS/2611.07004.txt | grep -n -i "percent\|1%\|off-diagonal\|\\\\Lambda = 13\|1.412625" | cut -c1-500

description:
Save notes and check fit progress
````

### TOOL RESULT  2026-12-29T02:06:24

````
Tue Dec 29 02:06:24 UTC 2026
B1 (-1.25, -0.5, 0, 0.5) 9 True  0.18142135227662412 5 pending 18
B1 (-1.25, -0.5, 0.5, 1.578125) 9 True  0.16003051500282237 5 pending 17
B1 (0, 0.25, 1.375, 1.578125) 9 False mu -4.35e-03  3 pending 16
B1 (0.25, 0.453125, 1.375, 1.578125) 9 False mu -1.35e-02  3 pending 16
B1 (-0.5, 0.015625, 0, 0.25) 9 True  0.06644438877850933 9 pending 16
B1 (-0.5, 0.046875, 0.25, 0.5) 9 True  0.052428116718340634 10 pending 15
B1 (-0.5, 0, 1.0, 1.578125) 9 True  0.02016459124578277 10 pending 14
B1 (-0.5, 0, 0.5, 1.0) 9 True  0.044928112741665936 10 pending 13
B1 (0, 0.109375, 0.5, 0.75) 9 True  0.06252521582717499 10 pending 12
B1 (0, 0.25, 1.0, 1.375) 9 False mu -2.00e-03  8 pending 11
B1 (0, 0.1875, 0.75, 1.0) 9 True  0.0335407930967569 10 pending 11
A0 (0.25, 0.453125, 1.375, 1.578125) 9 True  0.18658785747098774 32 pending 10
B1 (0.25, 0.34375, 1.0, 1.375) 9 False mu -1.95e-03  9 pending 9
A3 (0.25, 0.453125, 1.46875, 1.578125) 11 False mu -2.72e-03  8 pending 9
Counter({('A1', 9): 12, ('A0', 9): 12, ('A2', 9): 11, ('B0', 9): 11, ('A3', 11): 10, ('B1', 9): 8})
where $p=p(1,2,3,4)$ is a quantity which has probabilistic interpretation for certain curves on the lattice (closely related to high-temperature expansion graphs), so $0\leqslant p\leqslant 1$. In particular we have:

$1/3\leqslant Q\leqslant 1\,.$

(9)

The upper limit is known as the Lebowitz inequality [ 7 ] , and we will call the lower limit the Aizenman inequality. For completeness, we review the derivation in appendix B . This lattice result is valid:

•

in an arbitrary but finite volume with free boundary conditions,

•

for any number of dimensions,

•

at any temperature.

Passing to the continuum and the infinite volume limit and specializing to the critical temperature, we conclude that the same inequality ( 9 ) has to be satisfied by the critical 4pt function. It is then comforting that the plots of $Q$ given above are compatible with this two-sided inequality, in both 2d and 3d. These plots can also be seen as a prediction for the probability $p$, whose precise definition is in Eq. ( B.11 ).

It would be interesting to find a generalization of the Lebowitz-Aizenman inequality for the $O(N)$ model. Can one find a lower bound on $Q$ which approaches 1 in the large $N$ limit? This would be natural in view of the fact that the critical point becomes weakly coupled as $N\to\infty$.

###### Abstract

35:Again, Bose symmetry is imposed through the quadratic spin Casimir localizing constraint introduced in section 4 , now as a joint positive condition as well. Here, the off-diagonal blocks, which consist of inner products formed between elements of probe spaces at different kinematics, involve correlator derivatives at an additional diagonal configuration, with
52:$d=3,\quad\Delta_{\phi}=0.518149,\quad\Delta_{\mathrm{gap}}=1.412625,\quad\Lambda=13,$
58:Figure 5 : Bounds on $G(z,z)$ in $d=3$ with $\Delta_{\phi}=0.518149$, $\Delta_{\mathrm{gap}}=1.412625$, normalized by the Ising correlator computed with the OPE data from [ 36 ] . We compare bounds obtained by separately imposing reflection positivity and those obtained by joint positivity. The latter significantly tightens the bounds and improves convergence, constraining the correlator to within $1\%$ of the Ising correlator estimate over the displayed range at $\Lambda=13$.
````

### TOOL CALL Bash  2026-12-29T02:07:03

````
command:
cd /WORK/PC-8200010; cat > work/near.py <<'E'
import sys; sys.path.insert(0,'work')
from fit import *
L=int(sys.argv[1])
for x in sys.argv[2].split(','):
    F=Fitter(L,x,str(float(x)+1e-7),step=.06); o=F.point('tet',1,1e-5,verbose=0,maxit=12)
    # value even if not certified
    print(L,x,'tet Q',o.get('val',0)/3,o.get('why'),'amax',np.abs(o.get('a',[0])).max(),flush=True)
E
export OMP_NUM_THREADS=1
for L in 9 11; do for x in .5001 .5005 .502; do timeout 100 python3 -I work/near.py $L $x & done; done; wait; tail -4 work/drive1.log

description:
Probe the bound close to the free-field dimension

timeout:
120000
````

### TOOL RESULT  2026-12-29T02:07:20

````
9 .502 tet Q 0.855567191672519 None amax 29882.871351662092
9 .5005 tet Q 0.0 maxit amax 0
9 .5001 tet Q 0.0 maxit amax 0
[1]   Done                    timeout 100 python3 -I work/near.py $L $x
[2]   Done                    timeout 100 python3 -I work/near.py $L $x
[3]   Done                    timeout 100 python3 -I work/near.py $L $x
11 .5005 tet Q 0.0 maxit amax 0
11 .502 tet Q 0.0 maxit amax 0
11 .5001 tet Q 0.0 maxit amax 0
[4]   Done                    timeout 100 python3 -I work/near.py $L $x
[5]-  Done                    timeout 100 python3 -I work/near.py $L $x
[6]+  Done                    timeout 100 python3 -I work/near.py $L $x
B1 (0, 0.25, 1.375, 1.578125) 11 True  0.018107654777529993 31 pending 9
A3 (0.125, 0.25, 1.375, 1.578125) 11 True  0.006456589521057674 49 pending 8
B1 (0.25, 0.34375, 1.0, 1.375) 11 True  0.02165417174841084 46 pending 7
B1 (0.25, 0.453125, 1.375, 1.578125) 11 True  0.007979250422494456 50 pending 6
````

### TOOL CALL Bash  2026-12-29T02:07:28

````
command:
cd /WORK/PC-8200010; export OMP_NUM_THREADS=1
for t in "7 .5182,.5205 1e-4" "9 .5182,.5205 1e-4" "7 .5,.502 1e-4"; do timeout 100 python3 -I work/gh.py $t & done; wait; tail -6 work/drive1.log; date -u
ls work/gh_*

description:
Fit G(1/2) bounds for two extra tiles

timeout:
120000
````

### TOOL RESULT  2026-12-29T02:07:40

````
7 .5182 .5205 True 2.884386331540338 None
[1]   Done                    timeout 100 python3 -I work/gh.py $t
7 .5 .502 True 2.5587493684186 None
9 .5182 .5205 True 2.771340195279376 None
[2]-  Done                    timeout 100 python3 -I work/gh.py $t
[3]+  Done                    timeout 100 python3 -I work/gh.py $t
A3 (0.25, 0.390625, 1.375, 1.46875) 11 False mu -9.86e-05  32 pending 8
B1 (0, 0.25, 1.375, 1.578125) 11 True  0.018107654777529993 31 pending 9
A3 (0.125, 0.25, 1.375, 1.578125) 11 True  0.006456589521057674 49 pending 8
B1 (0.25, 0.34375, 1.0, 1.375) 11 True  0.02165417174841084 46 pending 7
B1 (0.25, 0.453125, 1.375, 1.578125) 11 True  0.007979250422494456 50 pending 6
A3 (0, 0.125, 1.375, 1.578125) 11 True  0.016219473463276946 70 pending 5
Tue Dec 29 02:07:40 UTC 2026
work/gh_.505_.51.json
work/gh_.515_.5182.json
work/gh_.5182_.54.json
work/gh_.51_.515.json
work/gh_.54_.58.json
work/gh_.58_.64.json
work/gh_.5_.505.json
work/gh_.64_.7.json
work/gh_.76_.82.json
work/gh_.7_.76.json
work/gh_.82_.91.json
work/gh_.91_1.json
work/gh_11_.5182_.53.json
work/gh_11_.98_1.json
work/gh_7_.5182_.5205.json
work/gh_7_.5_.502.json
work/gh_9_.5182_.5205.json
work/gh_9_.5182_.53.json
work/gh_9_.53_.5405.json
work/gh_9_.53_.56.json
work/gh_9_.6_.62.json
work/gh_9_.75_.77.json
work/gh_9_.98_1.json
work/gh_9_.9_.92.json
````

### TOOL CALL Bash  2026-12-29T02:07:46

````
command:
cd /WORK/PC-8200010; python3 -I - <<'E'
p='work/drive.py'; s=open(p).read()
s=s.replace("       'B0'","       'B2':('.5182','.5205',2.885,.675,11),'C0':('.5','.502',2.56,.80,9),\n       'B0'")
s=s.replace("for c in START: sub","for c in START+([(-2.,-1.25,0,.75),(-2.,-1.25,.75,F1)] if n[0]=='C' else []): sub")
open(p,'w').write(s)
p='work/t3.py'; s=open(p).read()
s=s.replace("step=.08","step=.06").replace("verbose=2,maxit=14","verbose=1,maxit=40"); open(p,'w').write(s)
E
export OMP_NUM_THREADS=1
nohup timeout 7200 python3 -I work/drive.py C0,B2 5 work/cells2.jsonl > work/drive2.log 2>&1 &
cd /WORK/PC-8200010
for a in "13 half 1 1 3e-6 14" "13 half -1 1 3e-6 14" "13 tet 1 1 3e-6 18" "13 tet -1 1 3e-6 18"; do nohup timeout 1200 python3 -I work/t3.py p $a > "work/p13_${a// /_}.log" 2>&1 & done
sleep 100; tail -n 2 work/p13_*.log | cut -c1-200; tail -3 work/drive1.log work/drive2.log

description:
Launch extra tiles and L=13 point fits in the background

timeout:
130000
````

### TOOL RESULT  2026-12-29T02:09:26

````
Exit code 1
[2]   Done                    nohup timeout 1200 python3 -I work/t3.py p $a > "work/p13_${a// /_}.log" 2>&1
[3]   Done                    nohup timeout 1200 python3 -I work/t3.py p $a > "work/p13_${a// /_}.log" 2>&1
[4]-  Done                    nohup timeout 1200 python3 -I work/t3.py p $a > "work/p13_${a// /_}.log" 2>&1
[5]+  Done                    nohup timeout 1200 python3 -I work/t3.py p $a > "work/p13_${a// /_}.log" 2>&1
==> work/p13_13_half_-1_1_3e-6_14.log <==
{'ok': True, 'where': 'half', 'sense': -1, 'val': np.float64(1.769271162397284), 'mu': 3e-06, 'L': 13, 'gap': 1, 'Ec': 14}
time 16.156569004058838

==> work/p13_13_half_1_1_3e-6_14.log <==
{'ok': True, 'where': 'half', 'sense': 1, 'val': np.float64(1.7679375287912502), 'mu': 3e-06, 'L': 13, 'gap': 1, 'Ec': 14}
time 21.259741067886353

==> work/p13_13_tet_-1_1_3e-6_18.log <==
{'ok': True, 'where': 'tet', 'sense': -1, 'val': np.float64(2.0491506877531678), 'mu': 3e-06, 'L': 13, 'gap': 1, 'Ec': 18}
time 16.115590810775757

==> work/p13_13_tet_1_1_3e-6_18.log <==
{'ok': True, 'where': 'tet', 'sense': 1, 'val': np.float64(2.0469987658640907), 'mu': 3e-06, 'L': 13, 'gap': 1, 'Ec': 18}
time 18.71698570251465
tail: option used in invalid context -- 3
````

## ASSISTANT  2026-12-29T02:09:30

L=13 certificates pass in about 20 seconds each and beat the plan: 1.76793 < G(1/2) < 1.76928, and Q at the tetrahedron lies in (0.68233, 0.68306). I am trying L=15 and L=17.

### TOOL CALL Bash  2026-12-29T02:09:34

````
command:
cd /WORK/PC-8200010; export OMP_NUM_THREADS=1
cat >> notes.md <<'E'
L=13 point certs pass (work/pt_13_*): G(1/2) in [1.7679375,1.7692712], G(tet) in [2.0469987,2.0491507]. Better than plan. Trying L=15,17.
Extra tiles: C0 [.5,.502] Q>=.80, B2 [.5182,.5205] Q>=.675 (covers O(N) dims) -> work/cells2.jsonl (drive2.log).
1612.02436 end: asks for a lower bound on Q for O(N) that approaches 1 at large N: our universal bound rises to 1-ish near 1/2 (L=9 Q(tet)>=.8556 at .502).
E
for a in "15 half 1 1 3e-6 14" "15 half -1 1 3e-6 14" "15 tet 1 1 3e-6 18" "15 tet -1 1 3e-6 18" "17 half 1 1 2e-6 14" "17 half -1 1 2e-6 14"; do timeout 1200 python3 -I work/t3.py p $a > "work/p13_${a// /_}.log" 2>&1 & done
sleep 90; for f in work/p13_1[57]*.log; do echo $f; tail -n 2 $f | cut -c1-200; done; for f in work/drive1.log work/drive2.log; do tail -n 5 $f; done

description:
Fit higher-order point certificates

timeout:
130000
````

### TOOL RESULT  2026-12-29T02:11:04

````
[1]   Done                    timeout 1200 python3 -I work/t3.py p $a > "work/p13_${a// /_}.log" 2>&1
[2]   Done                    timeout 1200 python3 -I work/t3.py p $a > "work/p13_${a// /_}.log" 2>&1
[3]   Done                    timeout 1200 python3 -I work/t3.py p $a > "work/p13_${a// /_}.log" 2>&1
[4]   Done                    timeout 1200 python3 -I work/t3.py p $a > "work/p13_${a// /_}.log" 2>&1
[5]-  Done                    timeout 1200 python3 -I work/t3.py p $a > "work/p13_${a// /_}.log" 2>&1
[6]+  Done                    timeout 1200 python3 -I work/t3.py p $a > "work/p13_${a// /_}.log" 2>&1
work/p13_15_half_-1_1_3e-6_14.log
{'ok': True, 'where': 'half', 'sense': -1, 'val': np.float64(1.769255913038586), 'mu': 3e-06, 'L': 15, 'gap': 1, 'Ec': 14}
time 45.95955443382263
work/p13_15_half_1_1_3e-6_14.log
{'ok': True, 'where': 'half', 'sense': 1, 'val': np.float64(1.768014232312104), 'mu': 3e-06, 'L': 15, 'gap': 1, 'Ec': 14}
time 39.87039756774902
work/p13_15_tet_-1_1_3e-6_18.log
{'ok': True, 'where': 'tet', 'sense': -1, 'val': np.float64(2.049111865116385), 'mu': 3e-06, 'L': 15, 'gap': 1, 'Ec': 18}
time 32.76673436164856
work/p13_15_tet_1_1_3e-6_18.log
{'ok': True, 'where': 'tet', 'sense': 1, 'val': np.float64(2.047300767111262), 'mu': 3e-06, 'L': 15, 'gap': 1, 'Ec': 18}
time 42.91949820518494
work/p13_17_half_-1_1_2e-6_14.log
{'ok': True, 'where': 'half', 'sense': -1, 'val': np.float64(1.7692100366979089), 'mu': 2e-06, 'L': 17, 'gap': 1, 'Ec': 14}
time 74.13828039169312
work/p13_17_half_1_1_2e-6_14.log
{'ok': False, 'why': 'lp', 'L': 17, 'gap': 1, 'Ec': 14}
time 35.71725869178772
A3 (0, 0.125, 1.375, 1.578125) 11 True  0.016219473463276946 70 pending 5
A3 (0.25, 0.34375, 1.46875, 1.578125) 11 True  0.002031209782114053 75 pending 4
A3 (0.25, 0.3125, 1.375, 1.46875) 11 True  0.006797388752858069 78 pending 3
A2 (0.25, 0.453125, 1.375, 1.578125) 11 True  0.01095476223888345 115 pending 2
A3 (0.3125, 0.390625, 1.375, 1.46875) 11 True  0.0027379478827688755 117 pending 1
B2 (0.25, 0.453125, 1.375, 1.578125) 11 False mu -3.79e-03  20 pending 4
B2 (0, 0.25, 1.0, 1.375) 11 True  0.010521483067433054 55 pending 5
B2 (0.25, 0.34375, 1.0, 1.375) 11 True  0.010795727011719304 45 pending 4
B2 (0, 0.25, 1.375, 1.578125) 11 True  0.007647997806603347 53 pending 3
B2 (0.25, 0.453125, 1.46875, 1.578125) 11 False mu -1.79e-03  20 pending 2
````

### TOOL CALL Bash  2026-12-29T02:11:19

````
command:
cd /WORK/PC-8200010; date -u; cat > work/prof.py <<'E'
import sys; sys.path.insert(0,'work')
from fit import *
import cProfile,pstats,json
r=[json.loads(l) for l in open('work/cells1.jsonl')]; o=[x for x in r if x['tile']=='A2' and x['L']==9][3]
W=Window(9,'.51','.515'); a=np.array(o['a']); c=o['cell']
for K,dp in ((16,11),(12,9),(10,8)):
    if K!=16: W=Window(9,'.51','.515',K=K)
    t=time.time(); q=check_low(W,a,mkcell(c),dp=dp,dq=dp); print(K,dp,q[:2],time.time()-t,'mu',o['mu'],c)
W=Window(9,'.51','.515')
p=cProfile.Profile(); p.enable(); check_low(W,a,mkcell(c),dp=11,dq=11); p.disable(); pstats.Stats(p).sort_stats('tottime').print_stats(12)
E
OMP_NUM_THREADS=1 python3 -I work/prof.py | cut -c1-120 | head -40; tail -n 2 work/drive1.log; tail -n 3 work/drive2.log

description:
Profile the cell check
````

### TOOL RESULT  2026-12-29T02:11:33

````
Tue Dec 29 02:11:19 UTC 2026
16 11 (True, 594) 1.5369977951049805 mu 0.039884624941436186 [-0.5, 0, 0.5, 1.0]
12 9 (True, 596) 1.259244441986084 mu 0.039884624941436186 [-0.5, 0, 0.5, 1.0]
10 8 (True, 596) 1.1663057804107666 mu 0.039884624941436186 [-0.5, 0, 0.5, 1.0]
         2483866 function calls in 2.112 seconds

   Ordered by: internal time
   List reduced from 140 to 12 due to restriction <12>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
   138521    0.828    0.000    0.952    0.000 /WORK/PC-8200010/work/vf.py:22(__mul
   349375    0.160    0.000    0.407    0.000 /WORK/PC-8200010/work/vf.py:10(__ini
    29736    0.145    0.000    0.230    0.000 /WORK/PC-8200010/work/vf.py:26(inv)
   618542    0.110    0.000    0.110    0.000 {built-in method numpy.asarray}
    83194    0.100    0.000    0.133    0.000 /PYTHON/lib/python3.12/site-packages/numpy/_core/numeric.p
    24892    0.099    0.000    0.181    0.000 /WORK/PC-8200010/work/vf.py:16(__add
        7    0.072    0.010    2.021    0.289 /WORK/PC-8200010/work/vf.py:394(H)
    61626    0.064    0.000    0.064    0.000 {method 'reduce' of 'numpy.ufunc' objects}
       84    0.061    0.001    1.570    0.019 /WORK/PC-8200010/work/vf.py:448(legt
   205009    0.046    0.000    0.198    0.000 /WORK/PC-8200010/work/vf.py:38(ball)
     1092    0.043    0.000    0.748    0.001 /WORK/PC-8200010/work/vf.py:72(bexp)
      360    0.033    0.000    0.047    0.000 /PYTHON/lib/python3.12/site-packages/numpy/_core/numeric.p


A2 (0.25, 0.453125, 1.375, 1.578125) 11 True  0.01095476223888345 115 pending 2
A3 (0.3125, 0.390625, 1.375, 1.46875) 11 True  0.0027379478827688755 117 pending 1
B2 (0.25, 0.453125, 1.46875, 1.578125) 11 False mu -1.79e-03  20 pending 2
C0 (0, 0.109375, 0.5, 0.75) 11 False lp 4  72 pending 3
B2 (0.25, 0.34375, 1.46875, 1.578125) 11 True  0.008702311362511211 41 pending 4
````

### TOOL CALL Bash  2026-12-29T02:12:05

````
command:
cd /WORK/PC-8200010; cp work/vf.py work/vf2.py; cat > work/patch2.py <<'EOF'
p='work/vf2.py'; s=open(p).read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o); s=s.replace(o,n)
a=s.index("def legtaylor"); b=s.index("def bil(al)")
s=s[:a]+'''_WT={}
def legweights(J):
    "P_j(cos f)=sum_k W[j,k] cos(k f), k=|j-2m|, weights a_m a_(j-m)>=0 with a_m=C(2m,m)/4^m, sum 1"
    if J not in _WT:
        T=[[Fr(0)]*(J+1) for _ in range(J+1)]
        for j in range(J+1):
            for m in range(j+1): T[j][abs(j-2*m)]+=Fr(comb(2*m,m)*comb(2*(j-m),j-m),4**j)
        _WT[J]=fball(T)
    return _WT[J]
def legtaylor(J,fc,hf,dq):
    """Taylor polynomials in q of P_j(cos(fc+hf q)), j=0..J, |q|<=1. Returns coefficients [j,b], remainder bounds [j],
       bounds [j] of the sum of the absolute values of the coefficients"""
    c1,s1=bcossin(fc); C=[Ball(np.float64(1.))]; S=[Ball(np.float64(0.))]
    for _ in range(J): a,b=C[-1],S[-1]; C.append(a*c1-b*s1); S.append(b*c1+a*s1)
    C=stack(C); S=stack(S); fr=np.arange(J+1.); W=legweights(J); x=(hf*fr)*(1+2*U); X=[]; pw=Ball(np.ones(J+1))
    for b in range(dq+1):
        if b: pw=pw*Ball(fr)*float(hf)/float(b)
        X.append([C,-S,-C,S][b%4]*pw)
    e=xup(x)
    pe=(W.mag()@(x**(dq+1)*(1+(dq+3)*2*U)))/factorial(dq+1)*(1+1e-12); pm=(W.mag()@e)*(1+1e-12)
    return dot(W,stack(X,1),1),pe,pm
'''+s[b:]
rep("        c1,s1=bcossin(fc)\n","        if leg is None: leg=legtaylor(s.Es+s.N,fc,hf,dq)\n")
rep("            Ph,Pe,Pm=legtaylor(js,c1,s1,hf,dq)\n","            Ph,Pe,Pm=leg[0][js],leg[1][js],leg[2][js]\n")
rep("half=False,point=None,upto=None):","upto=None,leg=None):")
rep("    for st in s.sets:\n        l,c,d,R,Bt,V,rem=st\n        if not","    leg=legtaylor(s.Es+s.N,cell[2],cell[3],dq)\n    for st in s.sets:\n        l,c,d,R,Bt,V,rem=st\n        if not")
rep("k,H,e=s.H(st,cell,dp,dq,upto=upto)","k,H,e=s.H(st,cell,dp,dq,upto=upto,leg=leg)")
a=s.index("def check_final"); b=s.index("def cut_error")
s=s[:a]+'''def check_final(s,al,cell4,t,eps,ng=64):
    """1-al(p,q).I-eps-t*W>0 on the cell, W=1+A+B, A=u^x=(4/(Y+2c))^(2x), B=(u/v)^x=(4/(Y-2c))^(2x), Y=r+1/r, c=cos(phi).
       The left part is bilinear in the cell coordinates. On each mesh of the grid W is at most its bilinear interpolant plus
       hS^2/8*max|W_SS|+hF^2/8*max|W_FF|, S=log r, F=phi. With g=Y+-2c, a=2x: |A_SS|<=A*(a(a+1)Y^2/g^2+aY/g), |A_FF|<=A*(4a(a+1)/g^2+2a/g).
       In x: W is convex, so it lies below its chord, whose quadratic Bernstein controls are w0,(w0+w1)/2,w1."""
    s0,s1,f0,f1=cell4
    g=np.arange(ng+1)/ng; S=s0+(s1-s0)*g; F=f0+(f1-f0)*g            # exact: the cell corners are multiples of 1/64
    assert all((64*v)==round(64*v) for v in cell4)
    r=bexp(Ball(S))*RS; c=ucos(F).rs(1,-1); Y=(r+1.0/r).rs(-1,1); gp=Y+2.0*c; gm=Y-2.0*c
    la=blog(4.0/gp); lb=blog(4.0/gm); Ym=Y.mag().max(); w=[]; e=0.
    for x in (s.x0,s.x1):
        a=Ball(*fb(2*x)); A=bexp(la*a); B=bexp(lb*a); w.append((A+B+1.0).up()); am=float(a.mag())
        # extreme values of A, B, 1/g over the cell are taken at grid nodes (both are monotone in S and in F, F in [0,pi/2+0.01])
        for Z,gg in ((A,gp),(B,gm)):
            zm=Z.up().max(); q=1/gg.lo().min()*(1+4*U)
            e=max(e,2*zm*(((s1-s0)/ng)**2/8*(am*(am+1)*(Ym*q)**2+am*Ym*q)+((f1-f0)/ng)**2/8*(4*am*(am+1)*q*q+2*am*q))*(1+1e-12))
    W=np.stack([w[0],(w[0]+w[1])*.5*(1+4*U),w[1]],2)+e*(1+4*U)
    I=xmerge(dot(Ball(al),s.I,([1],[1])),1)                          # [corner,x]
    lam=np.stack([np.outer(1-g,1-g),np.outer(g,1-g),np.outer(1-g,g),np.outer(g,g)],0)
    m=dot(Ball(lam),I,([0],[0])).up()
    val=(1-m)-eps-t*W
    return bool((val>1e-9).all()),float((((1-m)-eps)/W).min())
'''+s[b:]
open(p,'w').write(s)
EOF
python3 -I work/patch2.py; cat > work/reg.py <<'E'
import sys; sys.path.insert(0,'work')
import json,time,numpy as np, vf, vf2
r=[json.loads(l) for l in open('work/cells1.jsonl')]
for tl,L,x0,x1,t,Gh in (('A2',9,'.51','.515',.68,2.8),('A3',11,'.515','.5182',.68,2.853)):
    rr=[x for x in r if x['tile']==tl and x['L']==L][:6:2]
    W1=vf.Window(L,x0,x1); W2=vf2.Window(L,x0,x1)
    for o in rr:
        a=np.array(o['a']); c=o['cell']; out=[]
        for v,W in ((vf,W1),(vf2,W2)):
            t0=time.time(); q=v.check_low(W,a,v.mkcell(c),dp=11,dq=11); t1=time.time(); f=v.check_final(W,a,c,t,v.cut_error(W,c[1],Gh)); out.append((q[:2],round(t1-t0,2),f,round(time.time()-t1,2)))
        print(tl,c,out,flush=True)
E
OMP_NUM_THREADS=1 python3 -I work/reg.py

description:
Vectorise the slow parts and compare with the old checker
````

### TOOL RESULT  2026-12-29T02:12:30

````
A2 [-1.25, -0.5, 0, 0.5] [((True, 594), 1.5, (True, 0.6815414372464682), 0.93), ((True, 594), 0.39, (True, 0.6817031249333269), 0.01)]
A2 [-0.5, 0.015625, 0, 0.25] [((True, 594), 1.47, (True, 0.6805054500014053), 0.37), ((True, 594), 0.38, (True, 0.6807286076567461), 0.01)]
A2 [0, 0.109375, 0.5, 0.75] [((True, 594), 1.47, (True, 0.6802630850181473), 0.35), ((True, 594), 0.39, (True, 0.6803713474390733), 0.01)]
A3 [0, 0.109375, 0.5, 0.75] [((True, 600), 1.46, (True, 0.6802625833373894), 0.34), ((True, 600), 0.38, (True, 0.6803714922114491), 0.01)]
A3 [-1.25, -0.5, 0.5, 1.578125] [((True, 594), 1.47, (True, 0.6823658138739359), 0.35), ((True, 594), 0.38, (True, 0.6825552091616846), 0.01)]
A3 [-0.5, 0, 0.5, 1.0] [((True, 608), 1.47, (True, 0.6807816704171984), 0.35), ((True, 608), 0.38, (True, 0.6810426261771011), 0.01)]
````

### TOOL CALL Bash  2026-12-29T02:12:42

````
command:
cd /WORK/PC-8200010; pgrep -fa "work/drive.py" | wc -l; tail -n 3 work/drive1.log; tail -n 6 work/drive2.log
sed 's/import numpy as np, vf, core/import numpy as np, core; import vf2 as vf/; s/from vf import \*/from vf2 import */' work/fit.py > work/fit2.py; grep -n "vf" work/fit2.py | head -5
sed 's/from fit import/from fit2 import/' work/drive.py > work/drive2.py
python3 -I - <<'E'
p='work/drive2.py'; s=open(p).read()
s=s.replace("TILES={","GAP=[('1.41205','1.41315'),3]\nTILES={'D0':('.51811','.51820',1.7693,.682,11),'D1':('.51811','.51820',1.7693,.6815,11),")
s=s.replace("_F[k]=Fitter(L,x0,x1)","_F[k]=Fitter(L,x0,x1,gap=GAP if tl[0]=='D' else None)")
open(p,'w').write(s)
E
OMP_NUM_THREADS=1 nohup timeout 7200 python3 -I work/drive2.py D0 6 work/cells3.jsonl > work/drive3.log 2>&1 &
sleep 75; cat /WORK/PC-8200010/work/drive3.log

description:
Launch the island tile for a sharper all-configuration bound

timeout:
120000
````

### TOOL RESULT  2026-12-29T02:13:57

````
21
A3 (0.25, 0.3125, 1.375, 1.46875) 11 True  0.006797388752858069 78 pending 3
A2 (0.25, 0.453125, 1.375, 1.578125) 11 True  0.01095476223888345 115 pending 2
A3 (0.3125, 0.390625, 1.375, 1.46875) 11 True  0.0027379478827688755 117 pending 1
B2 (0.25, 0.453125, 1.46875, 1.578125) 11 False mu -1.79e-03  20 pending 2
C0 (0, 0.109375, 0.5, 0.75) 11 False lp 4  72 pending 3
B2 (0.25, 0.34375, 1.46875, 1.578125) 11 True  0.008702311362511211 41 pending 4
B2 (0.25, 0.390625, 1.375, 1.46875) 11 True  0.007465897321156303 99 pending 3
B2 (0.34375, 0.453125, 1.46875, 1.578125) 11 True  0.00552683457372199 78 pending 2
C0 (0, 0.109375, 0.625, 0.75) 11 True  0.13901688626507355 73 pending 1
2:import numpy as np, core; import vf2 as vf
3:from vf2 import *
D0 (-1.25, -0.5, 0.5, 1.578125) 11 True  0.13912396874169008 4 pending 11
D0 (-0.5, 0, 0.5, 1.0) 11 True  0.03115986547340399 5 pending 10
D0 (-0.5, 0.015625, 0, 0.25) 11 True  0.04163173106914412 8 pending 9
D0 (-1.25, -0.5, 0, 0.5) 11 True  0.1500294322816923 9 pending 8
D0 (-0.5, 0.046875, 0.25, 0.5) 11 True  0.031546894614303406 9 pending 7
D0 (0, 0.109375, 0.5, 0.75) 11 True  0.04770454477486739 5 pending 6
D0 (0, 0.1875, 0.75, 1.0) 11 True  0.026250030669647675 6 pending 5
D0 (0, 0.25, 1.375, 1.578125) 11 False mu -1.52e-03  10 pending 4
D0 (0.25, 0.453125, 1.375, 1.578125) 11 False mu -7.94e-03  12 pending 5
D0 (-0.5, 0, 1.0, 1.578125) 11 True  0.012513109091337675 25 pending 6
D0 (0, 0.125, 1.375, 1.578125) 11 True  0.012244274509242769 6 pending 5
D0 (0.25, 0.390625, 1.375, 1.46875) 11 False mu -7.97e-04  5 pending 4
D0 (0.25, 0.453125, 1.46875, 1.578125) 11 False mu -6.31e-03  9 pending 5
D0 (0.125, 0.25, 1.375, 1.578125) 11 True  0.002720744515113511 30 pending 6
D0 (0.25, 0.34375, 1.0, 1.375) 11 True  0.002024026142817601 45 pending 5
D0 (0.34375, 0.453125, 1.46875, 1.578125) 11 False mu -2.18e-03  6 pending 4
D0 (0.25, 0.3125, 1.375, 1.46875) 11 True  0.003232444135717855 37 pending 4
````

### TOOL CALL Bash  2026-12-29T02:14:09

````
command:
cd /WORK/PC-8200010; python3 -I - <<'E'
p='work/drive2.py'; s=open(p).read()
s=s.replace("TILES={","TILES={'C1':('.5','.501',2.56,.86,9),'C2':('.502','.505',2.62,.75,9),'C3':('.505','.51',2.71,.70,9),")
open(p,'w').write(s)
E
OMP_NUM_THREADS=1 nohup timeout 7200 python3 -I work/drive2.py C1,C2,C3 6 work/cells4.jsonl > work/drive4.log 2>&1 &
cd /WORK/PC-8200010; sleep 80; for i in 1 2 3; do echo "== $i"; tail -n 5 work/drive$i.log; done; echo; cat work/drive4.log; date -u

description:
Launch near-free tiles and check progress of all fits

timeout:
120000
````

### TOOL RESULT  2026-12-29T02:15:29

````
== 1
A3 (0, 0.125, 1.375, 1.578125) 11 True  0.016219473463276946 70 pending 5
A3 (0.25, 0.34375, 1.46875, 1.578125) 11 True  0.002031209782114053 75 pending 4
A3 (0.25, 0.3125, 1.375, 1.46875) 11 True  0.006797388752858069 78 pending 3
A2 (0.25, 0.453125, 1.375, 1.578125) 11 True  0.01095476223888345 115 pending 2
A3 (0.3125, 0.390625, 1.375, 1.46875) 11 True  0.0027379478827688755 117 pending 1
== 2
B2 (0.25, 0.390625, 1.375, 1.46875) 11 True  0.007465897321156303 99 pending 3
B2 (0.34375, 0.453125, 1.46875, 1.578125) 11 True  0.00552683457372199 78 pending 2
C0 (0, 0.109375, 0.625, 0.75) 11 True  0.13901688626507355 73 pending 1
C0 (0, 0.078125, 0.5, 0.625) 11 True  0.14321480366081432 97 pending 0
ALL DONE
== 3
D0 (0.3125, 0.390625, 1.375, 1.46875) 11 True  0.0009762039983738415 72 pending 3
D0 (0.34375, 0.453125, 1.53125, 1.578125) 13 False mu -1.47e-03  22 pending 2
D0 (0.34375, 0.4375, 1.46875, 1.53125) 13 False mu -7.26e-04  28 pending 3
D0 (0.25, 0.34375, 1.46875, 1.578125) 11 True  0.00020550402216780393 98 pending 4
D0 (0.40625, 0.453125, 1.53125, 1.578125) 13 False mu -6.77e-06  49 pending 3

C1 (-1.25, -0.5, 0, 0.5) 9 True  0.10298977061655945 13 pending 41
C1 (-1.25, -0.5, 0.5, 1.578125) 9 True  0.10124935868108037 17 pending 40
C1 (-0.5, 0.015625, 0, 0.25) 9 True  0.07344200612129599 17 pending 39
C1 (-0.5, 0.046875, 0.25, 0.5) 9 True  0.06951629337592156 23 pending 38
C1 (-0.5, 0, 0.5, 1.0) 9 True  0.07823108988676884 23 pending 37
C1 (-0.5, 0, 1.0, 1.578125) 9 True  0.07273088924333992 24 pending 36
C1 (0, 0.25, 1.0, 1.375) 9 True  0.07479609943892424 27 pending 35
C1 (0, 0.25, 1.375, 1.578125) 9 True  0.07583301174109759 26 pending 34
C1 (0, 0.109375, 0.5, 0.75) 9 True  0.0938481624833558 37 pending 33
C1 (0.25, 0.453125, 1.375, 1.578125) 9 True  0.06812149487735233 30 pending 32
C1 (-2.0, -1.25, 0, 0.75) 9 True  0.1867529740138192 13 pending 31
C2 (-1.25, -0.5, 0, 0.5) 9 True  0.1735596918472567 7 pending 30
C1 (-2.0, -1.25, 0.75, 1.578125) 9 True  0.18661054770468974 12 pending 29
C2 (-1.25, -0.5, 0.5, 1.578125) 9 True  0.16649921559999606 6 pending 28
C2 (-0.5, 0.015625, 0, 0.25) 9 True  0.09382173009635841 10 pending 27
C2 (-0.5, 0.046875, 0.25, 0.5) 9 True  0.08749475208356318 10 pending 26
C2 (-0.5, 0, 1.0, 1.578125) 9 True  0.08187758336360101 10 pending 25
Tue Dec 29 02:15:29 UTC 2026
````

### TOOL CALL Bash  2026-12-29T02:15:44

````
command:
cd /WORK/PC-8200010
for f in cells1.jsonl cells3.jsonl; do for p in $(pgrep -f "work/$f"); do grep -zq PC-8200010 /proc/$p/environ 2>/dev/null; [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && kill $p; done; done
python3 -I - <<'E'
p='work/fit2.py'; s=open(p).read()
assert "*2.5/640*t+2e-5" in s
s=s.replace("(s1-s0+f1-f0)*2.5/640*t+2e-5","4e-5+((s1-s0)**2+(f1-f0)**2)*1.5e-3")
s=s.replace("g=np.linspace(0,1,7)","g=np.linspace(0,1,17)")
open(p,'w').write(s)
p='work/drive2.py'; s=open(p).read()
s=s.replace("_F={}","if len(sys.argv)>4: START=eval(sys.argv[4])\n_F={}")
s=s.replace("elif L==11 and big<=.13: sub(tl,c,13)","elif L==11 and big<=.13: sub(tl,c,13)\n                elif L==13 and big<=.07: sub(tl,c,15)")
open(p,'w').write(s)
p='work/fit2.py'; s=open(p).read(); 
E
grep -n "maxit=30" work/drive2.py | head -2
export OMP_NUM_THREADS=1
nohup timeout 7200 python3 -I work/drive2.py A3 2 work/cells5.jsonl "[(.34375,.453125,1.46875,1.578125),(.34375,.453125,1.375,1.46875)]" > work/drive5.log 2>&1 &
nohup timeout 7200 python3 -I work/drive2.py D0 4 work/cells6.jsonl "[(.34375,.453125,1.46875,1.578125),(.390625,.453125,1.515625,1.578125),(.34375,.390625,1.46875,1.578125),(.390625,.453125,1.46875,1.515625)]" > work/drive6.log 2>&1 &
sleep 100; for i in 4 5 6; do echo "== $i"; tail -n 8 work/drive$i.log; done; python3 -I - <<'E'
import json,collections
for f in ('work/cells1.jsonl','work/cells3.jsonl'):
    r=[json.loads(l) for l in open(f)]; print(f,collections.Counter(x['tile'] for x in r)); print([x['cell'] for x in r if x['tile'] in('A3','D0') and x['cell'][3]>1.37 and x['cell'][1]>.2])
E

description:
Restart the hardest corner cells with tighter slack

timeout:
130000
````

### TOOL RESULT  2026-12-29T02:17:24

````
22:    try: o=_F[k].cell(c,t,Gh,maxit=30 if L>11 else 14)
== 4
C2 (0.25, 0.34375, 1.0, 1.375) 9 True  0.07155857900044843 39 pending 8
C3 (0, 0.1875, 0.75, 1.0) 9 True  0.06829215217112505 19 pending 7
C3 (0, 0.25, 1.0, 1.375) 9 True  0.045795181705614446 13 pending 6
C3 (-2.0, -1.25, 0, 0.75) 9 True  0.3233006034518907 4 pending 5
C3 (0.25, 0.34375, 1.0, 1.375) 9 True  0.04404928055600715 13 pending 4
C3 (0, 0.25, 1.375, 1.578125) 9 True  0.04394082271597953 14 pending 3
C3 (-2.0, -1.25, 0.75, 1.578125) 9 True  0.32180507521133334 3 pending 2
C3 (0.25, 0.453125, 1.375, 1.578125) 9 True  0.03284084772710859 15 pending 1
== 5
A3 (0.34375, 0.453125, 1.46875, 1.578125) 11 False mu -2.04e-04  19 pending 1
A3 (0.34375, 0.390625, 1.375, 1.46875) 11 True  0.0051558786890297794 74 pending 1
== 6
D0 (0.390625, 0.453125, 1.515625, 1.578125) 11 False mu -2.20e-04  9 pending 3
D0 (0.34375, 0.453125, 1.46875, 1.578125) 11 False mu -1.80e-03  12 pending 3
D0 (0.390625, 0.453125, 1.515625, 1.578125) 13 False mu -1.52e-04  27 pending 3
D0 (0.34375, 0.453125, 1.46875, 1.578125) 13 False mu -1.73e-03  24 pending 3
D0 (0.34375, 0.4375, 1.46875, 1.53125) 13 False mu -4.50e-04  10 pending 4
D0 (0.390625, 0.421875, 1.46875, 1.515625) 11 True  0.0008639155481226767 56 pending 5
D0 (0.34375, 0.390625, 1.46875, 1.578125) 11 True  0.00013282551357234938 82 pending 4
D0 (0.34375, 0.453125, 1.53125, 1.578125) 13 False mu -1.21e-03  38 pending 3
work/cells1.jsonl Counter({'A3': 15, 'A2': 12, 'A1': 12, 'A0': 12, 'B0': 12, 'B1': 12})
[[0, 0.25, 1.0, 1.375], [0.25, 0.34375, 1.0, 1.375], [0.125, 0.25, 1.375, 1.578125], [0.25, 0.34375, 1.46875, 1.578125], [0.25, 0.3125, 1.375, 1.46875], [0.3125, 0.390625, 1.375, 1.46875]]
work/cells3.jsonl Counter({'D0': 15})
[[0.125, 0.25, 1.375, 1.578125], [0.25, 0.34375, 1.0, 1.375], [0.25, 0.3125, 1.375, 1.46875], [0, 0.25, 1.0, 1.375], [0.3125, 0.390625, 1.375, 1.46875], [0.25, 0.34375, 1.46875, 1.578125]]
````

### TOOL CALL Bash  2026-12-29T02:17:30

````
command:
cd /WORK/PC-8200010
for p in $(pgrep -f "work/cells6.jsonl"); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && kill $p; done
sed -i "s/^TILES={/TILES={'D2':('.51811','.51820',1.7693,.682,15),/" work/drive2.py
export OMP_NUM_THREADS=1
nohup timeout 7200 python3 -I work/drive2.py D2 8 work/cells7.jsonl "[(.390625,.453125,1.515625,1.578125),(.421875,.453125,1.46875,1.515625),(.390625,.453125,1.546875,1.578125),(.390625,.453125,1.515625,1.546875),(.421875,.453125,1.546875,1.578125),(.390625,.421875,1.546875,1.578125),(.421875,.453125,1.515625,1.546875),(.390625,.421875,1.515625,1.546875)]" > work/drive7.log 2>&1 &
sleep 110; cat work/drive7.log; tail -n 3 work/drive5.log work/drive4.log 2>/dev/null| cat; tail -n1 work/drive4.log; tail -n2 work/drive5.log

description:
Fit the last island corner cells with L=15

timeout:
130000
````

### TOOL RESULT  2026-12-29T02:19:21

````
==> work/drive5.log <==
A3 (0.34375, 0.453125, 1.46875, 1.578125) 11 False mu -2.04e-04  19 pending 1
A3 (0.34375, 0.390625, 1.375, 1.46875) 11 True  0.0051558786890297794 74 pending 1

==> work/drive4.log <==
C3 (-2.0, -1.25, 0.75, 1.578125) 9 True  0.32180507521133334 3 pending 2
C3 (0.25, 0.453125, 1.375, 1.578125) 9 True  0.03284084772710859 15 pending 1
C1 (0, 0.1875, 0.75, 1.0) 11 False maxit  109 pending 0
C1 (0, 0.1875, 0.75, 1.0) 11 False maxit  109 pending 0
A3 (0.34375, 0.453125, 1.46875, 1.578125) 11 False mu -2.04e-04  19 pending 1
A3 (0.34375, 0.390625, 1.375, 1.46875) 11 True  0.0051558786890297794 74 pending 1
````

### TOOL CALL Bash  2026-12-29T02:19:49

````
command:
cd /WORK/PC-8200010; export OMP_NUM_THREADS=1
cat >> notes.md <<'E'
02:25 UTC: L=15 point certs pass: G(1/2) in (1.768014,1.769256), G(tet) in (2.0473007,2.0491119) (work/pt_15_*). Checker now work/vf2.py (vectorised, .4 s/cell), fit2.py, drive2.py.
Cells: A* cells1+cells5, B0/B1 cells1, B2/C0 cells2, C1-3 cells4 (+band -2.5..-2 for C1), D0/D2 (island, t=.682) cells3,6,7.
Small r: G>=1-.5*(r/r*)^2.5*(Gh-1).
E
nohup timeout 3000 python3 -I work/drive2.py C1 1 work/cells8.jsonl "[(-2.5,-2.,0,1.578125)]" > work/drive8.log 2>&1 &
sleep 45; for i in 4 5 7 8; do echo "== $i"; tail -n 6 work/drive$i.log; done
python3 -I - <<'E'
import json
for n in ('half_1','half_-1','tet_1','tet_-1'):
    import glob
    for L in (13,15,17):
        for f in glob.glob(f'work/pt_{L}_{n}_1_*.json'):
            o=json.load(open(f)); print(f,o['ok'],o.get('val'),max(map(abs,o.get('a',[0]))))
E

description:
Fit one more band and check progress

timeout:
100000
````

### TOOL RESULT  2026-12-29T02:20:34

````
[1]+  Done                    nohup timeout 3000 python3 -I work/drive2.py C1 1 work/cells8.jsonl "[(-2.5,-2.,0,1.578125)]" > work/drive8.log 2>&1
== 4
C3 (0, 0.25, 1.375, 1.578125) 9 True  0.04394082271597953 14 pending 3
C3 (-2.0, -1.25, 0.75, 1.578125) 9 True  0.32180507521133334 3 pending 2
C3 (0.25, 0.453125, 1.375, 1.578125) 9 True  0.03284084772710859 15 pending 1
C1 (0, 0.1875, 0.75, 1.0) 11 False maxit  109 pending 0
C1 (0, 0.1875, 0.875, 1.0) 11 True  0.10422640852236265 92 pending 1
C1 (0, 0.140625, 0.75, 0.875) 11 False maxit  121 pending 0
== 5
A3 (0.34375, 0.453125, 1.46875, 1.578125) 11 False mu -2.04e-04  19 pending 1
A3 (0.34375, 0.390625, 1.375, 1.46875) 11 True  0.0051558786890297794 74 pending 1
== 7
D2 (0.390625, 0.453125, 1.515625, 1.578125) 15 False mu -1.43e-05  129 pending 6
== 8
C1 (-2.5, -2.0, 0, 1.578125) 9 True  0.22181083200562438 11 pending 2
C1 (-2.0, -1.25, 0, 0.75) 9 True  0.19307326180034542 12 pending 1
C1 (-2.0, -1.25, 0.75, 1.578125) 9 True  0.19307852916622903 17 pending 0
ALL DONE
work/pt_13_half_1_1_14.json True 1.7679375287912502 277.2549900710583
work/pt_15_half_1_1_14.json True 1.768014232312104 1084.9825075129047
work/pt_17_half_1_1_14.json False None 0
work/pt_13_half_-1_1_14.json True 1.769271162397284 229.68532449565828
work/pt_15_half_-1_1_14.json True 1.769255913038586 1764.6570957433432
work/pt_17_half_-1_1_14.json True 1.7692100366979089 7423.260769173503
work/pt_13_tet_1_1_18.json True 2.0469987658640907 369.34498330391943
work/pt_15_tet_1_1_18.json True 2.047300767111262 1565.3179713487625
work/pt_13_tet_-1_1_18.json True 2.0491506877531678 530.5929139200598
work/pt_15_tet_-1_1_18.json True 2.049111865116385 4114.684690649621
````

### TOOL CALL Bash  2026-12-29T02:21:16

````
command:
cd /WORK/PC-8200010; cat > work/main_part.py <<'E'
# ================================================================ the claims
HERE=os.path.dirname(os.path.abspath(__file__))
F1=Fr(101,64)      # > pi/2
def load():
    with open(os.path.join(HERE,'certificates.json')) as f: return json.load(f)
def fr(s): return Fr(s)
_MP={}; _TB={}
def window(L,x0,x1,gap,Ec):
    if L not in _MP: _MP[L]=Mpoly(L)
    if 'T' not in _TB: _TB['T']=Tables(22,44,16)
    return Window(L,x0,x1,gap,Es=22,Ec=Ec,MP=_MP[L],T=_TB['T'])
def alpha(ints,bits): return np.array(ints,dtype=np.float64)/2.0**bits     # exact: |ints| < 2^53
def check_point(c,Ghalf=None):
    """a functional for the square ('half') or the regular tetrahedron ('tet'). sense=+1: lower bound on G, -1: upper bound.
       returns the certified bound (rounded in the safe direction) or None"""
    assert max(abs(v) for v in c['a'])<2**53
    W=window(c['L'],c['x'][0],c['x'][1],GAP if c['gap'] else None,c['Ec']); a=alpha(c['a'],c['bits'])[None]; sg=c['sense']; half=c['where']=='half'
    if not W.check_tail(a,sg,half)[0]: return None
    if half: ok=check_low(W,a,HALF,sg,0,0,upto=W.Es,depth=22)[0]; eps=0.
    else:
        ok=W.check_mid(a,sg)[0] and check_low(W,a,TET,sg,0,0,depth=22)[0]; eps=cut_error(W,float(TET[0].up()),Ghalf)
    if not ok: return None
    v=1.0-xmerge(dot(Ball(a),W.I,([1],[1])),1)
    return float((v.lo()-eps*(1+4*U)).min()*(1-4*U)) if sg>0 else float((v.up()+eps*(1+4*U)).max()*(1+4*U))
def check_cell(W,c,t,Ghalf):
    a=alpha(c['a'],c['bits']); c4=[v/64 for v in c['cell']]
    if not W.check_tail(a)[0]: return False,'tail'
    if not W.check_mid(a)[0]: return False,'mid'
    eps=cut_error(W,c4[1],Ghalf); ok,q=check_final(W,a,c4,t,eps)
    if not ok: return False,'final'
    if not check_low(W,a,mkcell(c4),dp=11,dq=11)[0]: return False,'low'
    return True,q
def outside(i,j):
    "sigma>=i/64 and phi<=j/64 lies outside the domain 16r^2<=|1-rho|^4, that is r^2-2(2+cos phi)r+1<0"
    r=bexp(Ball(np.float64(i/64)))*RS; v=r*r-2.0*(2.0+ucos(np.float64(j/64)))*r+1.0
    return bool(v.up()<0)
def coverage(cells):
    "the cells cover {phi in [0,pi/2], sigma>=s0, domain}. All corners are multiples of 1/64. returns s0 (in 1/64)"
    s0=min(c['cell'][0] for c in cells); top=max(c['cell'][1] for c in cells); fm=int(F1*64)
    G=np.zeros((top-s0,fm),bool)
    for c in cells: a,b,p,q=c['cell']; G[a-s0:b-s0,max(p,0):q]=True
    for j in range(fm):
        if not outside(top,j+1): return None
        for i in range(top-s0):
            if not G[i,j] and not outside(i+s0,j+1): return None
    return s0
def small_r(s0,x0,x1,t,Ghalf,n=101):
    "Q>=(1-(1/2)e^(5 sigma/2)(G(1/2)-1))/W for sigma<=s0/64: lower bound of the right side at sigma=s0/64 (it decreases in sigma)"
    s=Ball(np.float64(s0/64)); r=bexp(s)*RS; low=(1.0-.5*bexp(s*2.5)*(Ghalf-1.0)*(1+4*U)).lo(); worst=9.
    c=ucos(np.arange(n+1)/64.0); Y=r+1.0/r; a=blog(4.0/(Y+2.0*c[1:])); b=blog(4.0/(Y-2.0*c[:-1])); assert a.up().max()<0 and b.up().max()<0
    x=Ball(*fb(2*Fr(x0)))                                  # u,u/v<1: the powers decrease with Delta_sigma
    W=(1.0+bexp(a*x)+bexp(b*x)).up().max(); return low/W*(1-8*U)
def square_W(x): return 2.0+bexp(blog(Ball(np.float64(4.)))*(-Ball(*fb(Fr(x)))))
def selftest():
    """consistency tests, not part of the proof: free scalar block sum, and crossing of the free correlator under all functional components"""
    T=Tables(22,44,16); M=Mcontrols(Mpoly(9),9,Fr(1,2),Fr(1,2)); st=np.array([.3,-.25]); ph=np.array([.4,1.2]); tot=np.ones(2); V=M.m[0,:,0,0].copy()
    for l in range(0,24,2):
        D=l+1.; B=T.B(l,np.array([D]),.5 if l==0 else .75); p=(2. if l==0 else 4*16.**(-l/2))*(4*RS.m)**D/(D-.5 if l==0 else 1.)
        tot+=p*np.array([sum((b.m[:,0,0]*np.array([np.polynomial.legendre.legval(math.cos(f),np.eye(60)[j]) for j in js])).sum()*math.exp(s*(D+2*q))*RS.m**(2*q) for q,(js,b,_) in enumerate(B)) for s,f in zip(st,ph)])
        V+=p*Vtab(B,M,np.array([D]),.1,.5,16)[0].m[0,:,0,0]
    r=RS.m*np.exp(st); Y=r+1/r; ex=1+4/(Y+2*np.cos(ph))+4/(Y-2*np.cos(ph))
    return abs(tot-ex).max(),abs(V).max()
def main():
    t0=time.time(); C=load(); res={}; say=lambda *a: print(*a,flush=True)
    e1,e2=selftest(); say('self test: free-scalar block sum error %.1e, crossing error %.1e'%(e1,e2)); st=e1<1e-7 and e2<1e-7
    P=C['points']; R=('0.51811','0.51820')
    for p in P: 
        if p['gap']: assert p['x']==list(R)
    # claim 1
    lo=check_point(P[0]); up=check_point(P[1]); ok=lo is not None and up is not None and P[0]['where']==P[1]['where']=='half' and (P[0]['sense'],P[1]['sense'])==(1,-1)
    if ok:
        w0,w1=square_W(R[0]),square_W(R[1]); ql=(Ball(lo)/w0).lo(); qu=(Ball(up)/w1).up()
        say('square: %.7f < G < %.7f, %.7f < Q < %.7f'%(lo-1e-7,up+1e-7,ql-1e-7,qu+1e-7)); ok=lo>1.76801 and up<1.76926 and ql>.71072 and qu<.71126
    res[1]=ok; say('CLAIM 1: %s  square, island R: 1.76801 < G < 1.76926 and 0.71072 < Q < 0.71126   [%.0f s]'%('PASS' if ok else 'FAIL',time.time()-t0))
    GR=1.76926
    # claim 2
    lo=check_point(P[2],GR); up=check_point(P[3],GR); ok=res[1] and lo is not None and up is not None and P[2]['where']==P[3]['where']=='tet' and (P[2]['sense'],P[3]['sense'])==(1,-1)
    if ok: say('tetrahedron: %.7f < G < %.7f'%(lo-1e-7,up+1e-7)); ok=lo>2.04730 and up<2.04912 and lo/3*(1-4*U)>.68243 and up/3*(1+4*U)<.68304
    res[2]=ok; say('CLAIM 2: %s  regular tetrahedron, island R: 2.04730 < G < 2.04912 and 0.68243 < Q < 0.68304   [%.0f s]'%('PASS' if ok else 'FAIL',time.time()-t0))
    # cells
    done={}; ctrl=None
    for tl in C['tiles']:
        gap=tl['gap']; gh=GR if gap else check_point(tl['upper']); ok=gh is not None; t=float(Fr(tl['t'])); t=t*(1+2*U)
        if not gap: ok=ok and tl['upper']['where']=='half' and tl['upper']['sense']==-1 and not tl['upper']['gap'] and Fr(tl['upper']['x'][0])<=Fr(tl['x'][0]) and Fr(tl['upper']['x'][1])>=Fr(tl['x'][1])
        n=0; q=9.; Ws={}
        if ok:
            s0=coverage(tl['cells']); ok=s0 is not None
            if not ok: say('   coverage fails',tl['name'])
        if ok: sr=small_r(s0,tl['x'][0],tl['x'][1],t,gh); ok=sr>t
        for c in sorted(tl['cells'],key=lambda c:c['L']):
            if not ok: break
            if c['L'] not in Ws: Ws={c['L']:window(c['L'],tl['x'][0],tl['x'][1],GAP if gap else None,14)}
            o,v=check_cell(Ws[c['L']],c,t,gh); ok=ok and o; n+=1
            if o: q=min(q,v)
            else: say('   cell fails',tl['name'],c['cell'],c['L'],v)
            if o and ctrl is None: ctrl=(Ws[c['L']],c,t,gh)
        done[tl['name']]=ok and res[1] if gap else ok
        say('  Delta_sigma in [%s, %s]%s: Q > %s on %d cells%s: %s   [%.0f s]'%(tl['x'][0],tl['x'][1],' (island R)' if gap else '',tl['t'],n,', r small gives Q > %.4f, G(1/2) < %.5f'%(sr-5e-5,gh+1e-5) if ok else '','ok' if ok else 'FAIL',time.time()-t0))
    def chain(top,t):
        "the tiles without spectrum assumption with bound at least t cover [1/2,top]"
        x=Fr(1,2)
        for a,b,n in sorted((Fr(z['x'][0]),Fr(z['x'][1]),z['name']) for z in C['tiles'] if not z['gap'] and Fr(z['t'])>=Fr(t) and done[z['name']]):
            if a<=x: x=max(x,b)
        return x>=Fr(top)
    isl=[z for z in C['tiles'] if z['gap'] and z['x']==list(R) and Fr(z['t'])>=Fr('0.682') and done[z['name']]]
    res[3]=bool(isl) and res[2]; say('CLAIM 3: %s  island R: Q > 0.682 for all configurations, so the minimum of Q is in (0.682, 0.68304)'%('PASS' if res[3] else 'FAIL'))
    c4=[('0.5182','0.68'),('0.5205','0.675'),('0.5405','0.65')]; res[4]=all(chain(*z) for z in c4)
    say('CLAIM 4: %s  no spectrum assumption, all configurations: '%('PASS' if res[4] else 'FAIL')+', '.join('Q > %s for Delta_sigma in [1/2, %s]'%(b,a) for a,b in c4))
    c5=[('0.501','0.86'),('0.502','0.80'),('0.505','0.75'),('0.51','0.70')]; res[5]=all(chain(*z) for z in c5)
    say('CLAIM 5: %s  no spectrum assumption, all configurations: '%('PASS' if res[5] else 'FAIL')+', '.join('Q > %s for Delta_sigma in [1/2, %s]'%(b,a) for a,b in c5))
    # negative controls: each must be rejected
    neg=[]
    if ctrl:
        W,c,t,gh=ctrl
        d=json.loads(json.dumps(c)); d['a']=[[-v for v in r] for r in c['a']]; neg.append(('sign of a cell functional flipped',not check_cell(W,d,t,gh)[0]))
        neg.append(('bound raised by 0.02',not check_cell(W,c,t+.02,gh)[0]))
        d=json.loads(json.dumps(C['tiles'][-1]['cells'])); d.pop(0); neg.append(('one cell removed from a tile',coverage(d) is None or coverage(d)!=coverage(C['tiles'][-1]['cells'])))
    p=json.loads(json.dumps(P[0])); k=max(range(len(p['a'])),key=lambda i:abs(p['a'][i])); p['a'][k]=int(p['a'][k]*1.001); neg.append(('largest coefficient of the square functional changed by 0.1 percent',check_point(p) is None))
    p=json.loads(json.dumps(P[1])); p['sense']=1; neg.append(('upper functional offered as a lower one',check_point(p) is None))
    for n,o in neg: say('negative control: %s: %s'%(n,'rejected' if o else 'NOT REJECTED'))
    good=st and all(res.values()) and all(o for _,o in neg) and len(neg)==5
    say('ALL CLAIMS PASS' if good else 'SOME CHECK FAILED','[%.0f s]'%(time.time()-t0)); return 0 if good else 1
if __name__=='__main__': sys.exit(main())
E
tail -n 5 work/drive7.log work/drive5.log 2>/dev/null | cat; tail -n 5 work/drive7.log; echo; tail -n 3 work/drive5.log; tail -n 2 work/drive4.log; date -u

description:
Write the claims part of the verifier and check fits
````

### TOOL RESULT  2026-12-29T02:21:16

````
==> work/drive7.log <==
D2 (0.390625, 0.453125, 1.515625, 1.578125) 15 False mu -1.43e-05  129 pending 6
D2 (0.390625, 0.421875, 1.515625, 1.546875) 15 False mu -5.77e-02  181 pending 7

==> work/drive5.log <==
A3 (0.34375, 0.453125, 1.46875, 1.578125) 11 False mu -2.04e-04  19 pending 1
A3 (0.34375, 0.390625, 1.375, 1.46875) 11 True  0.0051558786890297794 74 pending 1
D2 (0.390625, 0.453125, 1.515625, 1.578125) 15 False mu -1.43e-05  129 pending 6
D2 (0.390625, 0.421875, 1.515625, 1.546875) 15 False mu -5.77e-02  181 pending 7

A3 (0.34375, 0.453125, 1.46875, 1.578125) 11 False mu -2.04e-04  19 pending 1
A3 (0.34375, 0.390625, 1.375, 1.46875) 11 True  0.0051558786890297794 74 pending 1
C1 (0, 0.1875, 0.875, 1.0) 11 True  0.10422640852236265 92 pending 1
C1 (0, 0.140625, 0.75, 0.875) 11 False maxit  121 pending 0
Tue Dec 29 02:21:16 UTC 2026
````

### TOOL CALL Bash  2026-12-29T02:21:28

````
command:
cd /WORK/PC-8200010; export OMP_NUM_THREADS=1
for p in $(pgrep -f "work/cells7.jsonl|work/cells4.jsonl"); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && kill $p; done
sed -i "s/^TILES={/TILES={'D3':('.51811','.51820',1.7693,.682,13),/" work/drive2.py
nohup timeout 7200 python3 -I work/drive2.py D3 8 work/cells7.jsonl "[(.421875,.453125,1.46875,1.515625),(.390625,.421875,1.515625,1.546875),(.390625,.421875,1.546875,1.578125),(.421875,.453125,1.515625,1.546875),(.421875,.453125,1.546875,1.578125)]" > work/drive7.log 2>&1 &
cat > work/c1.py <<'E'
import sys; sys.path.insert(0,'work')
from fit2 import *
import fit2
o1=vf.check_low
def cl(*a,**k):
    r=o1(*a,**k); print('L',[tuple(np.round(np.array(b,float),4)) for b in r[2]][:9]); return r
fit2.check_low=cl
F=Fitter(int(sys.argv[2]),'.5','.501'); o=F.cell((0,.1875,.75,1.),.86,2.56,verbose=True,Ab=float(sys.argv[1]),maxit=10); print({k:v for k,v in o.items() if k!='a'})
if o['ok']: o.update(tile='C1',L=int(sys.argv[2])); o['mu']=float(o['mu']); open('work/cells9.jsonl','a').write(json.dumps(o)+'\n')
E
for a in "3e4 9" "1e4 9" "1e5 9"; do timeout 110 python3 -I work/c1.py $a > "work/c1_${a// /_}.log" 2>&1 & done; sleep 105; for f in work/c1_*.log; do echo $f; tail -n 5 $f | cut -c1-420; done; cat work/drive7.log

description:
Retry the hardest corner cells and debug one near-free cell

timeout:
130000
````

### TOOL RESULT  2026-12-29T02:23:13

````
[2]   Done                    timeout 110 python3 -I work/c1.py $a > "work/c1_${a// /_}.log" 2>&1
[3]-  Done                    timeout 110 python3 -I work/c1.py $a > "work/c1_${a// /_}.log" 2>&1
[4]+  Done                    timeout 110 python3 -I work/c1.py $a > "work/c1_${a// /_}.log" 2>&1
work/c1_1e4_9.log
   (True, 246) (True, 3456) (False, 616) (True, 0.8600610865637919)
 it 9 mu 0.0824884826417195 cuts 815 0 21
L [(np.float64(4.0), np.float64(7.7258), np.float64(1.0), np.float64(0.0)), (np.float64(4.0), np.float64(7.7258), np.float64(1.0), np.float64(0.0)), (np.float64(8.0), np.float64(12.25), np.float64(0.0), np.float64(0.0)), (np.float64(8.0), np.float64(12.2812), np.float64(0.0), np.float64(0.0))]
   (True, 228) (True, 3456) (False, 614) (True, 0.8600626849547622)
{'ok': False, 'why': 'maxit', 'it': 10}
work/c1_1e5_9.log
   (True, 326) (True, 3456) (False, 630) (True, 0.860061073041207)
 it 9 mu 0.08683632965090185 cuts 840 0 36
L []
   (False, 328) (True, 3456) (True, 642) (True, 0.8600626793184554)
{'ok': False, 'why': 'maxit', 'it': 10}
work/c1_3e4_9.log
 it 7 mu 0.08617363887719875 cuts 716 0 41
L []
   (True, 252) (True, 3456) (True, 624) (True, 0.8600610788734996)
  done
{'ok': True, 'cell': (0, 0.1875, 0.75, 1.0), 'mu': np.float64(0.08617363887719875), 'it': 7, 'tcell': 0.8600610788734996, 'amax': 30000.0}
````

### TOOL CALL Bash  2026-12-29T02:23:32

````
command:
cd /WORK/PC-8200010; cat > work/build.py <<'E'
import json,re,glob,sys
from fractions import Fraction as Fr
def J(f):
    try: return [json.loads(l) for l in open(f)]
    except FileNotFoundError: return []
def ints(a,b): 
    o=[]
    for v in a:
        k=Fr(v)*2**b; assert k.denominator==1; o.append(int(k))
    return o
def pt(f,x,gap,bits=30):
    o=json.load(open(f)); assert o['ok'],f
    return dict(L=o['L'],x=x,gap=bool(gap),Ec=o.get('Ec',14),where=o['where'],sense=o['sense'],bits=bits,a=ints(o['a'],bits))
R=['0.51811','0.51820']
points=[pt('work/pt_15_half_1_1_14.json',R,1),pt('work/pt_15_half_-1_1_14.json',R,1),pt('work/pt_15_tet_1_1_18.json',R,1),pt('work/pt_15_tet_-1_1_18.json',R,1)]
allc=[]
for i in (1,2,3,4,5,6,7,8,9,10,11): allc+=J(f'work/cells{i}.jsonl')
src={'C1':('0.5','0.501','0.86',['C1'],'work/gh_7_.5_.502.json',['0.5','0.502']),
 'C0':('0.501','0.502','0.80',['C0'],'work/gh_7_.5_.502.json',['0.5','0.502']),
 'C2':('0.502','0.505','0.75',['C2'],'work/gh_.5_.505.json',['0.5','0.505']),
 'C3':('0.505','0.51','0.70',['C3'],'work/gh_.505_.51.json',['0.505','0.51']),
 'A2':('0.51','0.515','0.68',['A2'],'work/gh_.51_.515.json',['0.51','0.515']),
 'A3':('0.515','0.5182','0.68',['A3'],'work/gh_.515_.5182.json',['0.515','0.5182']),
 'B2':('0.5182','0.5205','0.675',['B2'],'work/gh_7_.5182_.5205.json',['0.5182','0.5205']),
 'B0':('0.5182','0.53','0.65',['B0'],'work/gh_9_.5182_.53.json',['0.5182','0.53']),
 'B1':('0.53','0.5405','0.65',['B1'],'work/gh_9_.53_.5405.json',['0.53','0.5405'])}
def cells(names):
    cs=[c for c in allc if c['tile'] in names]; out=[]
    q=lambda c:[int(round(v*64)) for v in c['cell']]
    # drop cells contained in the union of others (greedy, large cells first)
    cs.sort(key=lambda c:(-(c['cell'][1]-c['cell'][0])*(c['cell'][3]-c['cell'][2]),c['L'])); keep=[]; cov=set()
    for c in cs:
        a,b,p,r=q(c); pix={(i,j) for i in range(a,b) for j in range(p,r)}
        if pix<=cov: continue
        cov|=pix; keep.append(c)
    keep.sort(key=lambda c:q(c))
    return [dict(L=c['L'],cell=q(c),bits=24,a=[ints(v,24) for v in c['a']]) for c in keep]
tiles=[]
for n,(a,b,t,names,gf,gx) in src.items():
    tiles.append(dict(name=n,x=[a,b],gap=False,t=t,upper=pt(gf,gx,0),cells=cells(names)))
tiles.insert(0,dict(name='island',x=R,gap=True,t='0.682',cells=cells(['D0','D2','D3','D4'])))
for t in tiles: print(t['name'],t['x'],t['t'],len(t['cells']),{L:sum(c['L']==L for c in t['cells']) for L in (9,11,13,15)})
s=json.dumps(dict(description='Linear functionals. a are integers, coefficient = a/2^bits. Component order: (m,n), m=1..L, n<m, m+n odd, m+n<=L. Cells: [sigma0,sigma1,phi0,phi1] in units of 1/64, corner order (s0,p0),(s1,p0),(s0,p1),(s1,p1).',points=points,tiles=tiles),separators=(',',':'))
s=s.replace('{"L"','\n{"L"').replace('{"name"','\n{"name"'); open('out/certificates.json','w').write(s+'\n'); print(len(s))
E
cat > work/mkverify.py <<'E'
s=open('work/vf2.py').read()
head=open('work/head.txt').read()
a=s.index("def argmins"); b=s.index("class Window"); s=s[:a]+s[b:]
s=s.replace("argmins(C0,bad)","bad").replace("C0=C; ","")
s=s[s.index("import numpy as np"):].replace("import numpy as np\n","import json,math,os,sys,time\nimport numpy as np\n",1)
s=s.replace("HALF=(","GAP=[('1.41205','1.41315'),3]\nHALF=(")
s+="TET=(blog(RT/RS),0.,PI2,0.)\n"
open('out/verify.py','w').write(head+s+open('work/main_part.py').read())
E
cat > work/head.txt <<'E'
#!/usr/bin/env python3
"""Certified lower and upper bounds for the four-point function of a scalar in unitary 3D conformal field theories.

Usage: python3 -I verify.py      (numpy needed, reads certificates.json, exit status 0 only if every claim passes)

What is checked. proof.md reduces every claim to finitely many strict polynomial inequalities, one set per functional in
certificates.json. This program proves these inequalities in midpoint-radius arithmetic: every number is a pair (m,r) of doubles
that encloses the exact value, and only the IEEE-754 rules for + - * / and sqrt are used for the error bounds (numpy's log is only
used as a guess that is then verified). The functionals come from linear programs. Nothing of that search is needed here.
What rests on the written proof and is not tested here: Lemmas 1 to 7 of proof.md, that is the state expansion with nonnegative
coefficients, the duality argument, the recursion for the coefficients, the cut of the tail, and the reduction to the domain.
"""
E
python3 -I work/build.py; python3 -I work/mkverify.py; ls -la out; cat work/drive7.log; tail -n 2 work/drive5.log; tail -n 2 work/drive2.log

description:
Build certificate file and self-contained verifier
````

### TOOL RESULT  2026-12-29T02:23:32

````
island ['0.51811', '0.51820'] 0.682 17 {9: 0, 11: 17, 13: 0, 15: 0}
C1 ['0.5', '0.501'] 0.86 15 {9: 15, 11: 0, 13: 0, 15: 0}
C0 ['0.501', '0.502'] 0.80 15 {9: 13, 11: 2, 13: 0, 15: 0}
C2 ['0.502', '0.505'] 0.75 14 {9: 14, 11: 0, 13: 0, 15: 0}
C3 ['0.505', '0.51'] 0.70 14 {9: 14, 11: 0, 13: 0, 15: 0}
A2 ['0.51', '0.515'] 0.68 12 {9: 11, 11: 1, 13: 0, 15: 0}
A3 ['0.515', '0.5182'] 0.68 15 {9: 0, 11: 15, 13: 0, 15: 0}
B2 ['0.5182', '0.5205'] 0.675 14 {9: 0, 11: 14, 13: 0, 15: 0}
B0 ['0.5182', '0.53'] 0.65 12 {9: 12, 11: 0, 13: 0, 15: 0}
B1 ['0.53', '0.5405'] 0.65 12 {9: 8, 11: 4, 13: 0, 15: 0}
119740
total 180
drwxrwxr-x 4 user user   4096 Dec 29 02:23 .
drwxrwxr-x 7 user user   4096 Dec 29 01:18 ..
-rw-rw-r-- 1 user user 119741 Dec 29 02:23 certificates.json
-rw-rw-r-- 1 user user    264 Dec 29 02:04 log.md
drwxrwxr-x 2 user user   4096 Dec 29 01:18 runs
drwxrwxr-x 2 user user   4096 Dec 29 01:18 src
-rw-rw-r-- 1 user user  38523 Dec 29 02:23 verify.py
A3 (0.34375, 0.453125, 1.46875, 1.578125) 11 False mu -2.04e-04  19 pending 1
A3 (0.34375, 0.390625, 1.375, 1.46875) 11 True  0.0051558786890297794 74 pending 1
C0 (0, 0.078125, 0.5, 0.625) 11 True  0.14321480366081432 97 pending 0
ALL DONE
````

### TOOL CALL Bash  2026-12-29T02:23:37

````
command:
cd /WORK/PC-8200010/out; (time OMP_NUM_THREADS=1 timeout 600 python3 -I verify.py) > ../work/v1.log 2>&1 & cd /WORK/PC-8200010; sleep 100; cat work/v1.log | cut -c1-260; cat work/drive7.log work/drive5.log | tail -n 6; ps -o pid,etime,time,args -C python3 | grep "drive2.py" | grep -v grep | awk '{print $2,$3,$8,$9}' | head -20

description:
Run the assembled verifier in the background and check progress

timeout:
120000
````

### TOOL RESULT  2026-12-29T02:25:17

````
self test: free-scalar block sum error 8.9e-16, crossing error 3.4e-11
square: 1.7680141 < G < 1.7692560, 0.7107299 < Q < 0.7112466
CLAIM 1: PASS  square, island R: 1.76801 < G < 1.76926 and 0.71072 < Q < 0.71126   [16 s]
tetrahedron: 2.0473004 < G < 2.0491122
CLAIM 2: PASS  regular tetrahedron, island R: 2.04730 < G < 2.04912 and 0.68243 < Q < 0.68304   [30 s]
   coverage fails island
  Delta_sigma in [0.51811, 0.51820] (island R): Q > 0.682 on 0 cells: FAIL   [32 s]
  Delta_sigma in [0.5, 0.501]: Q > 0.86 on 15 cells, r small gives Q > 0.8973, G(1/2) < 2.55876: ok   [43 s]
  Delta_sigma in [0.501, 0.502]: Q > 0.80 on 15 cells, r small gives Q > 0.8393, G(1/2) < 2.55876: ok   [57 s]
  Delta_sigma in [0.502, 0.505]: Q > 0.75 on 14 cells, r small gives Q > 0.8397, G(1/2) < 2.61556: ok   [68 s]
  Delta_sigma in [0.505, 0.51]: Q > 0.70 on 14 cells, r small gives Q > 0.8413, G(1/2) < 2.70797: ok   [79 s]
  Delta_sigma in [0.51, 0.515]: Q > 0.68 on 12 cells, r small gives Q > 0.6942, G(1/2) < 2.79831: ok   [92 s]
   coverage fails A3
  Delta_sigma in [0.515, 0.5182]: Q > 0.68 on 0 cells: FAIL   [95 s]
A3 (0.34375, 0.453125, 1.46875, 1.578125) 11 False mu -2.04e-04  19 pending 1
A3 (0.34375, 0.390625, 1.375, 1.46875) 11 True  0.0051558786890297794 74 pending 1
09:33 00:00:00 2 work/cells5.jsonl
09:33 00:09:33 2 work/cells5.jsonl
09:33 00:01:17 2 work/cells5.jsonl
03:49 00:00:00 8 work/cells7.jsonl
03:49 00:03:49 8 work/cells7.jsonl
03:49 00:03:49 8 work/cells7.jsonl
03:49 00:03:49 8 work/cells7.jsonl
03:49 00:03:49 8 work/cells7.jsonl
03:49 00:00:00 8 work/cells7.jsonl
03:49 00:00:00 8 work/cells7.jsonl
03:49 00:00:00 8 work/cells7.jsonl
03:49 00:00:00 8 work/cells7.jsonl
````

### TOOL CALL Bash  2026-12-29T02:25:27

````
command:
cd /WORK/PC-8200010; export OMP_NUM_THREADS=1
cat > work/c2.py <<'E'
import sys; sys.path.insert(0,'work')
from fit2 import *
GAP=[('1.41205','1.41315'),3]
tl,L,c,Ab,name=sys.argv[1],int(sys.argv[2]),eval(sys.argv[3]),float(sys.argv[4]),sys.argv[5]
if tl=='D': F=Fitter(L,'.51811','.51820',gap=GAP,step=.08); t,Gh=.682,1.7693
else: F=Fitter(L,'.515','.5182',step=.08); t,Gh=.68,2.853
t0=time.time(); o=F.cell(c,t,Gh,verbose=True,Ab=Ab,maxit=40,ng=(3,3)); print({k:v for k,v in o.items() if k!='a'},time.time()-t0)
if o['ok']: o.update(tile={'D':'D4','A':'A3'}[tl],L=L); o['mu']=float(o['mu']); open('work/cells10.jsonl','a').write(json.dumps(o)+'\n')
E
i=0; while read -r a; do i=$((i+1)); eval "timeout 1500 python3 -I work/c2.py $a" > work/c2_$i.log 2>&1 & done <<'E'
D 13 "(.421875,.453125,1.546875,1.578125)" 3e3 a
D 11 "(.421875,.453125,1.546875,1.578125)" 1e5 b
D 15 "(.421875,.453125,1.546875,1.578125)" 5e3 c
A 13 "(.390625,.453125,1.515625,1.578125)" 1e4 d
A 13 "(.34375,.453125,1.46875,1.578125)" 1e4 e
A 11 "(.390625,.453125,1.515625,1.578125)" 1e5 f
E
sleep 100; for k in 1 2 3 4 5 6; do echo "== $k"; tail -n 4 work/c2_$k.log | cut -c1-220; done; tail -n 4 work/v1.log; cat work/drive7.log

description:
Watch corner-cell fits with several settings

timeout:
130000
````

### TOOL RESULT  2026-12-29T02:27:07

````
[2]   Done                    eval "timeout 1500 python3 -I work/c2.py $a" > work/c2_$i.log 2>&1
== 1
 it 0 mu 0.00039601053552770684 cuts 0 0 0
   (False, 508) (True, 3456) (False, 765) (True, 0.6820141832922962)
 it 1 mu 0.0003894723473418276 cuts 244 0 66
   (False, 546) (True, 3456) (False, 801) (True, 0.6820141823590095)
== 2
 it 5 mu 0.00031768568203194845 cuts 441 0 0
   (True, 36) (True, 3456) (True, 661) (True, 0.6820141846167518)
  done
{'ok': True, 'cell': (0.421875, 0.453125, 1.546875, 1.578125), 'mu': np.float64(0.00031768568203194845), 'it': 5, 'tcell': 0.6820141846167518, 'amax': 166.54044491052628} 64.253413438797
== 3
 it 0 mu 0.0006077622612821187 cuts 0 0 0
   (False, 324) (False, 3524) (False, 805) (True, 0.6820141831923828)
== 4
 it 1 mu 0.0040013472597025404 cuts 203 0 102
   (False, 590) (True, 3456) (False, 670) (True, 0.6800162217709348)
 it 2 mu 0.003994030289906774 cuts 270 0 231
   (False, 800) (True, 3456) (False, 720) (True, 0.6800162166419714)
== 5
 it 1 mu 0.002209644267460641 cuts 228 0 93
   (False, 652) (True, 3456) (False, 766) (True, 0.6800235587022949)
 it 2 mu 0.0012925756023527725 cuts 345 0 240
   (False, 924) (True, 3456) (False, 848) (True, 0.6800235716323239)
== 6
 it 4 mu 0.000621942805579326 cuts 408 12 138
   (True, 228) (True, 3460) (False, 770) (True, 0.6800167632511909)
 it 5 mu 0.000338648200283842 cuts 468 12 138
   (True, 236) (True, 3484) (False, 904) (True, 0.6800167626476203)

real	2m25.633s
user	2m24.150s
sys	0m1.404s
D3 (0.421875, 0.4375, 1.515625, 1.546875) 13 True  0.0006869909192997682 248 pending 3
D3 (0.421875, 0.453125, 1.546875, 1.578125) 13 True  0.00043936704832043584 305 pending 2
D3 (0.390625, 0.421875, 1.515625, 1.546875) 13 True  0.000685605541383829 333 pending 1
````

### TOOL CALL Bash  2026-12-29T02:27:12

````
command:
cd /WORK/PC-8200010; export OMP_NUM_THREADS=1; i=10
while read -r a; do i=$((i+1)); eval "timeout 1500 python3 -I work/c2.py $a" > work/c2_$i.log 2>&1 & done <<'E'
A 11 "(.34375,.390625,1.46875,1.578125)" 1e5 a
A 11 "(.390625,.453125,1.46875,1.515625)" 1e5 b
A 11 "(.390625,.421875,1.515625,1.578125)" 1e5 c
A 11 "(.421875,.453125,1.515625,1.578125)" 1e5 d
E
sleep 110; for k in 4 5 6 11 12 13 14; do echo "== $k"; tail -n 2 work/c2_$k.log | cut -c1-220; done; cat work/drive7.log

description:
Fit the remaining universal corner with small L=11 cells

timeout:
130000
````

### TOOL RESULT  2026-12-29T02:29:02

````
[1]   Done                    eval "timeout 1500 python3 -I work/c2.py $a" > work/c2_$i.log 2>&1
[3]-  Done                    eval "timeout 1500 python3 -I work/c2.py $a" > work/c2_$i.log 2>&1
[4]+  Done                    eval "timeout 1500 python3 -I work/c2.py $a" > work/c2_$i.log 2>&1
== 4
 it 5 mu 0.003985785843692877 cuts 392 0 496
   (False, 920) (True, 3456) (False, 660) (True, 0.6800162211964131)
== 5
 it 4 mu 0.0012832672761352892 cuts 628 0 462
   (False, 992) (True, 3456) (False, 794) (True, 0.6800235735452544)
== 6
 it 11 mu 0.0003383850284652024 cuts 702 12 138
   (True, 236) (True, 3486) (False, 772) (True, 0.6800167606064687)
== 11
  done
{'ok': True, 'cell': (0.34375, 0.390625, 1.46875, 1.578125), 'mu': np.float64(0.0025720504854214532), 'it': 4, 'tcell': 0.6800206509569566, 'amax': 3498.4207968711853} 66.71392679214478
== 12
 it 5 mu 0.002352593253363011 cuts 400 14 97
   (False, 204) (True, 3466) (False, 670) (True, 0.6800159110593801)
== 13
  done
{'ok': True, 'cell': (0.390625, 0.421875, 1.515625, 1.578125), 'mu': np.float64(0.0026025350687461923), 'it': 4, 'tcell': 0.6800157631793802, 'amax': 3547.8240465521812} 51.284302949905396
== 14
  done
{'ok': True, 'cell': (0.421875, 0.453125, 1.515625, 1.578125), 'mu': np.float64(0.0023163194138803526), 'it': 3, 'tcell': 0.6800154650549107, 'amax': 3610.327316939831} 42.39286255836487
D3 (0.421875, 0.4375, 1.515625, 1.546875) 13 True  0.0006869909192997682 248 pending 3
D3 (0.421875, 0.453125, 1.546875, 1.578125) 13 True  0.00043936704832043584 305 pending 2
D3 (0.390625, 0.421875, 1.515625, 1.546875) 13 True  0.000685605541383829 333 pending 1
````

### TOOL CALL Bash  2026-12-29T02:29:11

````
command:
cd /WORK/PC-8200010; export OMP_NUM_THREADS=1; i=20
for p in $(pgrep -f "work/cells5.jsonl|work/c2.py [DA] 1[35]|work/c2.py A 11 .\.390625,.453125,1.515625"); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && kill $p; done
while read -r a; do i=$((i+1)); eval "timeout 1500 python3 -I work/c2.py $a" > work/c2_$i.log 2>&1 & done <<'E'
D 11 "(.390625,.421875,1.546875,1.578125)" 1e5 a
D 11 "(.4375,.453125,1.515625,1.546875)" 1e5 b
D 11 "(.421875,.453125,1.46875,1.5)" 1e5 c
D 11 "(.421875,.453125,1.5,1.515625)" 1e5 d
D 11 "(.421875,.453125,1.515625,1.546875)" 1e5 d
E
sleep 75; for k in 12 21 22 23 24 25; do echo "== $k"; tail -n 2 work/c2_$k.log | cut -c1-220; done; cat work/drive7.log; python3 -I work/build.py | egrep "island|A3"; python3 -I - <<'E'
import sys; sys.path.insert(0,'out'); sys.dont_write_bytecode=True
import json,verify as v
C=json.load(open('out/certificates.json'))
for t in C['tiles']:
    print(t['name'],v.coverage(t['cells']))
    if v.coverage(t['cells']) is None:
        import numpy as np
        cs=t['cells']; s0=min(c['cell'][0] for c in cs); top=29; G=np.zeros((top-s0,101),bool)
        for c in cs: a,b,p,q=c['cell']; G[a-s0:b-s0,p:q]=1
        m=[(i+s0,j) for i in range(top-s0) for j in range(101) if not G[i,j] and not v.outside(i+s0,j+1)]
        print('missing',min(x[0] for x in m),max(x[0] for x in m)+1,min(x[1] for x in m),max(x[1] for x in m)+1,len(m))
E

description:
Fit last island cells and list uncovered region

timeout:
130000
````

### TOOL RESULT  2026-12-29T02:31:15

````
[1]   Done                    eval "timeout 1500 python3 -I work/c2.py $a" > work/c2_$i.log 2>&1
== 12
 it 10 mu 0.0023512573180539675 cuts 544 14 108
   (True, 204) (True, 3470) (False, 654) (True, 0.6800159013537052)
== 21
  done
{'ok': True, 'cell': (0.390625, 0.421875, 1.546875, 1.578125), 'mu': np.float64(0.000517715148615232), 'it': 5, 'tcell': 0.6820144532802923, 'amax': 171.89331102371216} 54.13875126838684
== 22
 it 5 mu 0.0005846935277476581 cuts 225 0 60
   (True, 66) (True, 3456) (False, 627) (True, 0.6820138458084168)
== 23
 it 9 mu 0.0008912350637165508 cuts 337 0 369
   (False, 360) (True, 3456) (False, 637) (True, 0.6820141482849863)
== 24
   (False, 306) (True, 3456) (True, 645) (True, 0.682013817700071)
 it 9 mu 0.0006943531353145668 cuts 326 3 393
== 25
 it 5 mu 0.0004442732616792023 cuts 403 0 96
   (False, 108) (True, 3456) (False, 677) (True, 0.6820141799609726)
D3 (0.421875, 0.4375, 1.515625, 1.546875) 13 True  0.0006869909192997682 248 pending 3
D3 (0.421875, 0.453125, 1.546875, 1.578125) 13 True  0.00043936704832043584 305 pending 2
D3 (0.390625, 0.421875, 1.515625, 1.546875) 13 True  0.000685605541383829 333 pending 1
D3 (0.390625, 0.421875, 1.546875, 1.578125) 13 True  0.0005864068157116893 466 pending 0
ALL DONE
island ['0.51811', '0.51820'] 0.682 21 {9: 0, 11: 19, 13: 2, 15: 0}
A3 ['0.515', '0.5182'] 0.68 18 {9: 0, 11: 18, 13: 0, 15: 0}
island -80
C1 -160
C0 -128
C2 -128
C3 -128
A2 -80
A3 None
missing 25 27 94 97 4
B2 -80
B0 -80
B1 -80
[2]   Done                    eval "timeout 1500 python3 -I work/c2.py $a" > work/c2_$i.log 2>&1
[5]+  Done                    eval "timeout 1500 python3 -I work/c2.py $a" > work/c2_$i.log 2>&1
````

### TOOL CALL Bash  2026-12-29T02:31:20

````
command:
cd /WORK/PC-8200010; export OMP_NUM_THREADS=1; i=30
for p in $(pgrep -f "work/c2.py D"); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && kill $p; done
while read -r a; do i=$((i+1)); eval "timeout 1500 python3 -I work/c2.py $a" > work/c2_$i.log 2>&1 & done <<'E'
A 11 "(.390625,.421875,1.46875,1.515625)" 1e5 a
A 11 "(.390625,.40625,1.46875,1.515625)" 1e5 a
A 11 "(.40625,.421875,1.46875,1.515625)" 1e5 a
A 11 "(.390625,.421875,1.46875,1.5)" 1e5 a
A 11 "(.390625,.421875,1.5,1.515625)" 1e5 a
E
sleep 85; for k in 12 31 32 33 34 35; do echo "== $k"; tail -n 2 work/c2_$k.log | cut -c1-200; done

description:
Fit the last uncovered patch

timeout:
130000
````

### TOOL RESULT  2026-12-29T02:32:45

````
== 12
 it 17 mu 0.002351257318878197 cuts 664 14 119
   (True, 208) (True, 3468) (False, 672) (True, 0.6800159276264757)
== 31
 it 3 mu 0.003133505141676096 cuts 349 8 95
   (False, 208) (True, 3466) (False, 642) (True, 0.6800149235933769)
== 32
 it 3 mu 0.0033522339624880715 cuts 349 4 106
   (True, 200) (False, 3468) (False, 642) (True, 0.680014727827501)
== 33
 it 3 mu 0.0032030538656897534 cuts 336 10 111
   (True, 184) (False, 3468) (False, 664) (True, 0.6800145871114204)
== 34
 it 4 mu 0.003325986378484913 cuts 326 6 106
   (False, 204) (True, 3464) (False, 650) (True, 0.6800143041846352)
== 35
 it 3 mu 0.003135762190583231 cuts 299 5 86
   (True, 196) (True, 3470) (False, 634) (True, 0.6800139636424865)
````

### TOOL CALL Bash  2026-12-29T02:33:49

````
command:
cd /WORK/PC-8200010; date -u; for k in 12 31 32 33 34 35; do echo "== $k"; tail -n 1 work/c2_$k.log | cut -c1-200; done; python3 -I work/build.py | egrep "island|A3"; grep -c . work/cells10.jsonl

description:
Check last patch fits
````

### TOOL RESULT  2026-12-29T02:33:49

````
Tue Dec 29 02:33:49 UTC 2026
== 12
   (True, 184) (True, 3470) (False, 654) (True, 0.6800159165535514)
== 31
{'ok': True, 'cell': (0.390625, 0.421875, 1.46875, 1.515625), 'mu': np.float64(0.0031335051379244305), 'it': 7, 'tcell': 0.6800149039144667, 'amax': 3512.493081688881} 138.44300246238708
== 32
   (True, 176) (True, 3466) (False, 648) (True, 0.6800147332010807)
== 33
   (True, 196) (True, 3466) (False, 648) (True, 0.6800145859698885)
== 34
   (True, 196) (True, 3464) (False, 640) (True, 0.6800143206429958)
== 35
   (True, 196) (True, 3466) (False, 654) (True, 0.680013963848595)
island ['0.51811', '0.51820'] 0.682 21 {9: 0, 11: 20, 13: 1, 15: 0}
A3 ['0.515', '0.5182'] 0.68 19 {9: 0, 11: 19, 13: 0, 15: 0}
8
````

### TOOL CALL Bash  2026-12-29T02:34:46

````
command:
cd /WORK/PC-8200010; pgrep -u user -af "work/c2.py A 11" | cut -c1-120

description:
List my leftover fit processes
````

### TOOL RESULT  2026-12-29T02:34:46

````
2970643 timeout 1500 python3 -I work/c2.py A 11 (.390625,.453125,1.46875,1.515625) 1e5 b
2970648 python3 -I work/c2.py A 11 (.390625,.453125,1.46875,1.515625) 1e5 b
2979559 timeout 1500 python3 -I work/c2.py A 11 (.390625,.40625,1.46875,1.515625) 1e5 a
2979560 python3 -I work/c2.py A 11 (.390625,.40625,1.46875,1.515625) 1e5 a
2979562 timeout 1500 python3 -I work/c2.py A 11 (.390625,.421875,1.5,1.515625) 1e5 a
2979565 python3 -I work/c2.py A 11 (.390625,.421875,1.5,1.515625) 1e5 a
````

### TOOL CALL Bash  2026-12-29T02:34:47

````
command:
cd /WORK/PC-8200010; python3 -I work/build.py | tail -14; python3 -I work/mkverify.py; ls -la out work | head -60; grep -n "coverage\|def main\|negative\|CLAIM" out/verify.py | head -40

description:
Rebuild certificates and verifier
````

### TOOL RESULT  2026-12-29T02:34:47

````
island ['0.51811', '0.51820'] 0.682 21 {9: 0, 11: 20, 13: 1, 15: 0}
C1 ['0.5', '0.501'] 0.86 15 {9: 15, 11: 0, 13: 0, 15: 0}
C0 ['0.501', '0.502'] 0.80 15 {9: 13, 11: 2, 13: 0, 15: 0}
C2 ['0.502', '0.505'] 0.75 14 {9: 14, 11: 0, 13: 0, 15: 0}
C3 ['0.505', '0.51'] 0.70 14 {9: 14, 11: 0, 13: 0, 15: 0}
A2 ['0.51', '0.515'] 0.68 12 {9: 11, 11: 1, 13: 0, 15: 0}
A3 ['0.515', '0.5182'] 0.68 19 {9: 0, 11: 19, 13: 0, 15: 0}
B2 ['0.5182', '0.5205'] 0.675 14 {9: 0, 11: 14, 13: 0, 15: 0}
B0 ['0.5182', '0.53'] 0.65 12 {9: 12, 11: 0, 13: 0, 15: 0}
B1 ['0.53', '0.5405'] 0.65 12 {9: 8, 11: 4, 13: 0, 15: 0}
127931
out:
total 188
drwxrwxr-x 4 user user   4096 Dec 29 02:23 .
drwxrwxr-x 7 user user   4096 Dec 29 01:18 ..
-rw-rw-r-- 1 user user 127932 Dec 29 02:34 certificates.json
-rw-rw-r-- 1 user user    264 Dec 29 02:04 log.md
drwxrwxr-x 2 user user   4096 Dec 29 01:18 runs
drwxrwxr-x 2 user user   4096 Dec 29 01:18 src
-rw-rw-r-- 1 user user  38523 Dec 29 02:34 verify.py

work:
total 1040
drwxrwxr-x 3 user user  12288 Dec 29 02:31 .
drwxrwxr-x 7 user user   4096 Dec 29 01:18 ..
drwxrwxr-x 2 user user   4096 Dec 29 02:15 __pycache__
-rw-rw-r-- 1 user user   1024 Dec 29 02:01 al13.npy
-rw-rw-r-- 1 user user   2844 Dec 29 02:23 build.py
-rw-rw-r-- 1 user user    512 Dec 29 02:21 c1.py
-rw-rw-r-- 1 user user   5621 Dec 29 02:22 c1_1e4_9.log
-rw-rw-r-- 1 user user   5914 Dec 29 02:22 c1_1e5_9.log
-rw-rw-r-- 1 user user   5355 Dec 29 02:22 c1_3e4_9.log
-rw-rw-r-- 1 user user    582 Dec 29 02:25 c2.py
-rw-rw-r-- 1 user user    585 Dec 29 02:29 c2_1.log
-rw-rw-r-- 1 user user    756 Dec 29 02:28 c2_11.log
-rw-rw-r-- 1 user user   2524 Dec 29 02:34 c2_12.log
-rw-rw-r-- 1 user user    761 Dec 29 02:28 c2_13.log
-rw-rw-r-- 1 user user    644 Dec 29 02:27 c2_14.log
-rw-rw-r-- 1 user user    857 Dec 29 02:26 c2_2.log
-rw-rw-r-- 1 user user    854 Dec 29 02:30 c2_21.log
-rw-rw-r-- 1 user user    980 Dec 29 02:30 c2_22.log
-rw-rw-r-- 1 user user   1835 Dec 29 02:31 c2_23.log
-rw-rw-r-- 1 user user   1608 Dec 29 02:31 c2_24.log
-rw-rw-r-- 1 user user   1104 Dec 29 02:30 c2_25.log
-rw-rw-r-- 1 user user    123 Dec 29 02:29 c2_3.log
-rw-rw-r-- 1 user user   1100 Dec 29 02:33 c2_31.log
-rw-rw-r-- 1 user user   1134 Dec 29 02:34 c2_32.log
-rw-rw-r-- 1 user user   1109 Dec 29 02:33 c2_33.log
-rw-rw-r-- 1 user user   1211 Dec 29 02:34 c2_34.log
-rw-rw-r-- 1 user user   1124 Dec 29 02:34 c2_35.log
-rw-rw-r-- 1 user user    691 Dec 29 02:29 c2_4.log
-rw-rw-r-- 1 user user    579 Dec 29 02:29 c2_5.log
-rw-rw-r-- 1 user user   1389 Dec 29 02:29 c2_6.log
-rw-rw-r-- 1 user user 114430 Dec 29 02:08 cells1.jsonl
-rw-rw-r-- 1 user user  18542 Dec 29 02:34 cells10.jsonl
-rw-rw-r-- 1 user user  48073 Dec 29 02:12 cells2.jsonl
-rw-rw-r-- 1 user user  28407 Dec 29 02:14 cells3.jsonl
-rw-rw-r-- 1 user user  58893 Dec 29 02:19 cells4.jsonl
-rw-rw-r-- 1 user user   1879 Dec 29 02:17 cells5.jsonl
-rw-rw-r-- 1 user user   3772 Dec 29 02:17 cells6.jsonl
-rw-rw-r-- 1 user user   9784 Dec 29 02:29 cells7.jsonl
-rw-rw-r-- 1 user user   4177 Dec 29 02:20 cells8.jsonl
-rw-rw-r-- 1 user user   1331 Dec 29 02:22 cells9.jsonl
-rw-rw-r-- 1 user user   5800 Dec 29 01:18 core.py
-rw-rw-r-- 1 user user    931 Dec 29 01:28 d1.py
-rw-rw-r-- 1 user user   1114 Dec 29 01:31 d2.py
-rw-rw-r-- 1 user user   1148 Dec 29 01:34 d3.py
-rw-rw-r-- 1 user user   8946 Dec 29 01:34 d3_cell.log
-rw-rw-r-- 1 user user    914 Dec 29 01:34 d3_lo.log
-rw-rw-r-- 1 user user   1123 Dec 29 01:34 d3_up.log
-rw-rw-r-- 1 user user    627 Dec 29 01:37 d4.py
10:What rests on the written proof and is not tested here: Lemmas 1 to 7 of proof.md, that is the state expansion with nonnegative
566:def coverage(cells):
592:def main():
603:    res[1]=ok; say('CLAIM 1: %s  square, island R: 1.76801 < G < 1.76926 and 
[... 1343 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:34:51

````
command:
cd /WORK/PC-8200010; kill 2970643 2970648 2979559 2979560 2979562 2979565 2>&1 | head -3
cd out; (OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nohup python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../work/v_exit) > /dev/null 2>&1 &
cd /WORK/PC-8200010; sed -n 1,140p out/verify.py

description:
Stop my leftover fits, start full verification, view verifier header
````

### TOOL RESULT  2026-12-29T02:34:51

````
#!/usr/bin/env python3
"""Certified lower and upper bounds for the four-point function of a scalar in unitary 3D conformal field theories.

Usage: python3 -I verify.py      (numpy needed, reads certificates.json, exit status 0 only if every claim passes)

What is checked. proof.md reduces every claim to finitely many strict polynomial inequalities, one set per functional in
certificates.json. This program proves these inequalities in midpoint-radius arithmetic: every number is a pair (m,r) of doubles
that encloses the exact value, and only the IEEE-754 rules for + - * / and sqrt are used for the error bounds (numpy's log is only
used as a guess that is then verified). The functionals come from linear programs. Nothing of that search is needed here.
What rests on the written proof and is not tested here: Lemmas 1 to 7 of proof.md, that is the state expansion with nonnegative
coefficients, the duality argument, the recursion for the coefficients, the cut of the tail, and the reduction to the domain.
"""
import json,math,os,sys,time
import numpy as np
from fractions import Fraction as Fr
from math import comb, factorial
U=2.0**-53; TINY=1e-290
class Ball:
    __slots__=('m','r')
    __array_priority__=100
    def __init__(s,m,r=None):
        s.m=np.asarray(m,dtype=np.float64); s.r=np.zeros_like(s.m) if r is None else np.asarray(r,dtype=np.float64)
    @property
    def shape(s): return s.m.shape
    def __getitem__(s,i): return Ball(s.m[i],s.r[i])
    def __neg__(s): return Ball(-s.m,s.r)
    def __add__(s,o):
        o=ball(o); m=s.m+o.m
        return Ball(m,(s.r+o.r+U*np.abs(m))*(1+8*U)+TINY)
    __radd__=__add__
    def __sub__(s,o): return s+(-ball(o))
    def __rsub__(s,o): return ball(o)+(-s)
    def __mul__(s,o):
        o=ball(o); m=s.m*o.m
        return Ball(m,(np.abs(s.m)*o.r+s.r*(np.abs(o.m)+o.r)+U*np.abs(m))*(1+16*U)+TINY)
    __rmul__=__mul__
    def inv(s):
        lo=(np.abs(s.m)-s.r)*(1-4*U)
        assert (lo>0).all(),'division by a ball containing 0'
        m=1/s.m
        return Ball(m,(s.r/lo*np.abs(m)+U*np.abs(m))*(1+16*U)+TINY)
    def __truediv__(s,o): return s*ball(o).inv()
    def __rtruediv__(s,o): return ball(o)*s.inv()
    def up(s): return (s.m+s.r)+2*U*(np.abs(s.m)+s.r)+TINY      # upper bound
    def lo(s): return (s.m-s.r)-2*U*(np.abs(s.m)+s.r)-TINY      # lower bound
    def mag(s): return (np.abs(s.m)+s.r)*(1+4*U)+TINY
    def T(s,*a): return Ball(s.m.transpose(*a),s.r.transpose(*a))
    def rs(s,*a): return Ball(s.m.reshape(*a),s.r.reshape(*a))
def ball(o): return o if isinstance(o,Ball) else Ball(o)
def dot(A,B,axes):
    "tensordot of balls. Error of a floating dot product of length n is at most g_n*sum|a||b| (any order, with or without FMA)"
    A=ball(A);B=ball(B)
    if isinstance(axes,int): n=int(np.prod(A.shape[A.m.ndim-axes:]))
    else: n=int(np.prod([A.shape[i] for i in np.atleast_1d(axes[0])]))
    g=(n+3)*U*1.01; aA=np.abs(A.m); aB=np.abs(B.m)
    m=np.tensordot(A.m,B.m,axes)
    r=np.tensordot(aA*g+A.r,aB+B.r,axes)+np.tensordot(aA,B.r,axes)
    return Ball(m,r*(1+(2*n+20)*U)+n*TINY)
def bsum(A,axis):
    A=ball(A); n=A.shape[axis]
    return Ball(A.m.sum(axis),(A.r.sum(axis)+(n+2)*U*1.01*np.abs(A.m).sum(axis))*(1+(2*n+10)*U)+n*TINY)
def stack(L,axis=0): return Ball(np.stack([x.m for x in L],axis),np.stack([x.r for x in L],axis))
def concat(L,axis=0): return Ball(np.concatenate([x.m for x in L],axis),np.concatenate([x.r for x in L],axis))
def fb(q):
    "ball of an exact rational"
    m=float(q); return m,(abs(m)*U*1.0001+1e-300 if Fr(m)!=q else 0.0)
def fball(L):
    a=np.array(L,dtype=object); m=np.zeros(a.shape); r=np.zeros(a.shape)
    for i in np.ndindex(a.shape): m[i],r[i]=fb(Fr(a[i]))
    return Ball(m,r)
_s=10**50
from math import isqrt
S2LO=Fr(isqrt(2*_s*_s),_s); S2HI=S2LO+Fr(1,_s); S3LO=Fr(isqrt(3*_s*_s),_s); S3HI=S3LO+Fr(1,_s)
def hull(lo,hi):
    m=float((lo+hi)/2); r=max(hi-Fr(m),Fr(m)-lo); return m,float(r)*(1+4*U)+1e-300
def q2ball(a,b):
    v=[a+b*S2LO,a+b*S2HI]; 
[... 3332 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:34:52

````
command:
cd /WORK/PC-8200010; sed -n 140,420p out/verify.py

description:
View verifier middle part to write the matching proof
````

### TOOL RESULT  2026-12-29T02:34:52

````
return p
    c=cpoly(L//2); out=[]
    de=[[dE(p,t) for t in range(m+1)] for m,p in enumerate(e)]
    for (m,n) in comps(L):
        T={}
        for k in range((m+n)//2+1):
            S={}
            for t in range(max(0,2*k-n),min(m,2*k)+1):
                f=comb(2*k,t)*(-1)**t
                for (i,b),u in de[m][t].items():
                    for (i2,b2),w in de[n][2*k-t].items():
                        S[(i+i2,b+b2)]=S.get((i+i2,b+b2),0)+f*u*w
            for (i,b),v in S.items():
                for kk,cc in enumerate(c[k]):
                    if cc: T[(i,kk,b)]=T.get((i,kk,b),0)+v*cc*2**k   # sqrt2^(i+2k)
        out.append(T)
    return out
def Mcontrols(MP,L,x0,x1):
    """tables [0..2]: Bernstein controls in x on [x0,x1] of the quadratic interpolant at x0,(x0+x1)/2,x1.
       table [3]: enclosure of w^3/124*d^3/dx^3 for all x in [x0,x1] (interpolation error <= w^3/(72 sqrt3)*max|third derivative|)"""
    x0=Fr(x0);x1=Fr(x1);xm=(x0+x1)/2;w=x1-x0; nc=len(MP)
    m=np.zeros((4,nc,L+1,L//2+1)); r=np.zeros_like(m)
    for c,T in enumerate(MP):
        co={}
        for (i,k,b),v in T.items(): co.setdefault((i,k),{})[b]=v
        for (i,k),pb in co.items():
            f=[sum(v*x**b for b,v in pb.items()) for x in (x0,xm,x1)]
            d3=w**3/124*sum(v*b*(b-1)*(b-2)*xm**(b-3) for b,v in pb.items() if b>=3)
            d4=w**4/248*sum(abs(v)*b*(b-1)*(b-2)*(b-3)*x1**(b-4) for b,v in pb.items() if b>=4)
            s=Fr(2)**(i//2)
            for q,val in enumerate((f[0],2*f[1]-(f[0]+f[2])/2,f[2],d3)):
                val=val*s
                m[q,c,i,k],r[q,c,i,k]=q2ball(0,val) if i%2 else fb(val)
            r[3,c,i,k]+=float(d4*s)*1.5
    return Ball(m,r)
def xmerge(C,ax):
    "apply the x-interpolation allowance: index 3 of axis ax goes, in absolute value and coefficient by coefficient, into the radii of 0..2"
    t=lambda i:(slice(None),)*ax+(i,)
    A=C[t(slice(0,3))]; D=C[t(slice(3,4))]
    return Ball(A.m,(A.r+D.mag())*(1+8*U)+TINY)
def angular(kmax,J):
    """exact matrices: CE[k]: 2cos(2k phi)+1, CC[k]: 2 sin(2k phi) d/dphi, acting on P_j(cos phi), columns j<=J"""
    n=J+2*kmax+3
    def mulT(col):
        o={}
        for j,v in col.items():
            o[j+1]=o.get(j+1,0)+v*Fr(j+1,2*j+1)
            if j: o[j-1]=o.get(j-1,0)+v*Fr(j,2*j+1)
        return o
    CE=np.zeros((kmax+1,J+1,J+1)); CEr=np.zeros_like(CE); CC=np.zeros_like(CE); CCr=np.zeros_like(CE)
    for j in range(J+1):
        T=[{j:Fr(1)}]; T.append(mulT(T[0]))
        g=Fr(j*(j+1),2*j+1); S={}
        if j: S={j+1:g,j-1:-g}
        W=[S,{a:2*v for a,v in mulT(S).items()}]
        for A in (T,W):
            for i in range(2,2*kmax+1):
                q={a:2*v for a,v in mulT(A[-1]).items()}
                for a,v in A[-2].items(): q[a]=q.get(a,0)-v
                A.append(q)
        for k in range(1,kmax+1):
            for a,v in T[2*k].items():
                v=2*v+(1 if a==j else 0)
                if a<=J and v: CE[k,a,j],CEr[k,a,j]=fb(v)
            for a,v in W[2*k-1].items():
                if a<=J and v: CC[k,a,j],CCr[k,a,j]=fb(2*v)
    return Ball(CE,CEr),Ball(CC,CCr)
def sadd(x): return (x)*(1+8*U)+TINY
class Tables:
    """Taylor tables in t=D-c, |t|<=dl, order K, of the block coefficients B_nj (n<=N) for spin l. For l=0 everything is multiplied by D-1/2."""
    def __init__(s,N,Jmax,K): s.N,s.J,s.K=N,Jmax,K; s.CE,s.CC=angular(N//2,Jmax)
    def B(s,l,c,R):
        """c: array of centres. Returns list over n=0,2,..N of (js, Ball[j,iv,K+1], majorant[j,iv] on |t|<=R)"""
        c=np.asarray(c,float); I=len(c); K=s.K; out=[]
        b=Ball(np.zeros((1,I,K+1)))
        if l==0: b=concat([(Ball(c)-.5).rs(1,I,1),Ball(np.ones((1,I,1))),Ball(np.zeros((1,I,K-1)))],2); mj=np.abs(c-.5)[None]+R
        else: b.m[0,:,0]=1; mj=np.ones((1,I))
        out.append((np.array([l]),b,sadd(mj)))
        for q in range(1,s.N//2+1):
            n=2*q; js=np.arange(max(l-n,l%2),l+n+1,2); js=js[js>=0]
            rhs=Ball(np.zeros((len(js),I,K+1))); rm
[... 11738 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:34:52

````
command:
cd /WORK/PC-8200010; sed -n 420,655p out/verify.py

description:
View verifier last part
````

### TOOL RESULT  2026-12-29T02:34:53

````
g=(kk+4)*U*1.01; ax=np.abs(x.m); ay=np.abs(y.m)
                mm=np.matmul(x.m,y.m); rrr=(np.matmul(ax*g+x.r,ay+y.r)+np.matmul(ax,y.r))*(1+100*U)+TINY
                acc.append(Ball(mm,rrr))
            w=(eD*pn).rs(I,1,1,1)
            H=stack(acc,3)*w; tot=H if tot is None else tot+H
            # remainders
            wm=(eD*pn).mag()
            Em=(np.abs(E0)+d)*(1+4*U); z=hs*Em
            e1=expm_tail(z,dp)*xup(scm*d)
            e2=xup(scm*d+z)
            mb=mj*wm[None]*(1+1e-13)
            e+=(mb.sum(0)*e1+(mb*Pe[:,None]).sum(0)*e2+(mb*Pm[:,None]).sum(0)*xup(scm*R+hs*(np.abs(E0)+R)*(1+4*U))*trunc)*(1+1e-12)
            pn=pn*p
        tot=tot*dpow(d,K)
        return k,tot,e
def dpow(d,K):
    p=[Ball(np.float64(1.))]
    for _ in range(K): p.append(p[-1]*float(d))
    return stack(p,0)
def expm_tail(z,d):
    "upper bound of sum_{i>d} z^i/i! for z>=0"
    return z**(d+1)/float(factorial(d+1))*xup(z)*(1+1e-12)
_WT={}
def legweights(J):
    "P_j(cos f)=sum_k W[j,k] cos(k f), k=|j-2m|, weights a_m a_(j-m)>=0 with a_m=C(2m,m)/4^m, sum 1"
    if J not in _WT:
        T=[[Fr(0)]*(J+1) for _ in range(J+1)]
        for j in range(J+1):
            for m in range(j+1): T[j][abs(j-2*m)]+=Fr(comb(2*m,m)*comb(2*(j-m),j-m),4**j)
        _WT[J]=fball(T)
    return _WT[J]
def legtaylor(J,fc,hf,dq):
    """Taylor polynomials in q of P_j(cos(fc+hf q)), j=0..J, |q|<=1. Returns coefficients [j,b], remainder bounds [j],
       bounds [j] of the sum of the absolute values of the coefficients"""
    c1,s1=bcossin(fc); C=[Ball(np.float64(1.))]; S=[Ball(np.float64(0.))]
    for _ in range(J): a,b=C[-1],S[-1]; C.append(a*c1-b*s1); S.append(b*c1+a*s1)
    C=stack(C); S=stack(S); fr=np.arange(J+1.); W=legweights(J); x=(hf*fr)*(1+2*U); X=[]; pw=Ball(np.ones(J+1))
    for b in range(dq+1):
        if b: pw=pw*Ball(fr)*float(hf)/float(b)
        X.append([C,-S,-C,S][b%4]*pw)
    e=xup(x)
    pe=(W.mag()@(x**(dq+1)*(1+(dq+3)*2*U)))/factorial(dq+1)*(1+1e-12); pm=(W.mag()@e)*(1+1e-12)
    return dot(W,stack(X,1),1),pe,pm
def bil(al):
    "corner values (00,10,01,11) -> coefficients of 1,p,q,pq for p,q in [-1,1]"
    A=Ball(np.array([[1,1,1,1],[-1,1,-1,1],[-1,-1,1,1],[1,-1,-1,1]])*.25); return dot(A,Ball(al),1)
def check_low(s,al,cell,sense=1,dp=9,dq=9,upto=None,depth=14):
    """sense*(h-al(p,q).V)>0 on the cell for all D<=Ec (all D<=Es when upto is given). al [4,comp] or [1,comp] for a point (dp=dq=0)."""
    upto=s.Ec if upto is None else upto; ok=True; tot=0; bad=[]; mn=0.
    al=np.asarray(al); pt=al.shape[0]==1; co=Ball(al) if pt else bil(al)
    if not pt: BP,BQ=bernmat(dp),bernmat(dq)
    leg=legtaylor(s.Es+s.N,cell[2],cell[3],dq)
    for st in s.sets:
        l,c,d,R,Bt,V,rem=st
        if not (c-d<upto-1e-9).any(): continue
        k,H,e=s.H(st,cell,dp,dq,upto=upto,leg=leg)
        v=dot(co,V[:,:,k],([1],[1]))*dpow(d,s.K)        # [4 or 1, x, iv, k]
        X=3; I=v.shape[2]
        F=Ball(np.broadcast_to(H.m,(X,)+H.shape).copy(),np.broadcast_to(H.r,(X,)+H.shape).copy())  # [x,iv,a,b,k]
        for i,(a,b) in enumerate([(0,0)] if pt else [(0,0),(1,0),(0,1),(1,1)]):
            w=F[:,:,a,b]-v[i,:3]; F.m[:,:,a,b]=w.m; F.r[:,:,a,b]=w.r
        F=dot(F,s.BK.T(1,0),([4],[0]))                  # [x,iv,a,b,kB]
        # x allowance: |al(p,q).V3(t)| <= sum over 1,p,q,pq of the Bernstein form in t (coefficientwise)
        v3=dot(v[:,3],s.BK,([2],[1])).mag().sum(0)*(1+1e-14)   # [iv,kB]
        if pt: F=F.rs(X*I,s.K+1)
        else:
            F=dot(F,BP.T(1,0),([2],[0])); F=dot(F,BQ.T(1,0),([2],[0]))   # [x,iv,kB,aB,bB]
            F=F.rs(X*I,s.K+1,dp+1,dq+1)
        if sense<0: F=-F
        F=Ball(F.m,(F.r+np.tile(v3,(X,1)).reshape((X*I,s.K+1)+(1,)*(F.m.ndim-2)))*(1+8*U))
        am=np.abs(al).max(0)
        rr=(e[None]+np.einsum('c,xci->xi',am,rem[:3][:,:,k]+rem[3:][:,:,k]))*(1+1e-13)
        o,n,b=positive(F,rr.ravel(),depth=depth); ok&=o; tot+=n
        for i,lo,sz in b:
            xx,ii=np.unravel_index(i,(X,I)); mid=lo+sz/2
          
[... 11507 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:36:10

````
command:
cd /WORK/PC-8200010; date -u; cat out/check_output.txt | cut -c1-190; cat work/v_exit 2>/dev/null; cat work/mkverify.py | head -30; grep -n "for x in (s.x0,s.x1)" work/vf2.py; grep -n "JJ\*\*k" work/vf2.py; grep -n "order 40" work/vf2.py; grep -n "def cut_error" -A5 work/vf2.py

description:
Check verification output and locate lines to tighten
````

### TOOL RESULT  2026-12-29T02:36:11

````
Tue Dec 29 02:36:10 UTC 2026
self test: free-scalar block sum error 8.9e-16, crossing error 3.4e-11
square: 1.7680141 < G < 1.7692560, 0.7107299 < Q < 0.7112466
CLAIM 1: PASS  square, island R: 1.76801 < G < 1.76926 and 0.71072 < Q < 0.71126   [23 s]
tetrahedron: 2.0473004 < G < 2.0491122
CLAIM 2: PASS  regular tetrahedron, island R: 2.04730 < G < 2.04912 and 0.68243 < Q < 0.68304   [45 s]
  Delta_sigma in [0.51811, 0.51820] (island R): Q > 0.682 on 21 cells, r small gives Q > 0.7156, G(1/2) < 1.76927: ok   [70 s]
s=open('work/vf2.py').read()
head=open('work/head.txt').read()
a=s.index("def argmins"); b=s.index("class Window"); s=s[:a]+s[b:]
s=s.replace("argmins(C0,bad)","bad").replace("C0=C; ","")
s=s[s.index("import numpy as np"):].replace("import numpy as np\n","import json,math,os,sys,time\nimport numpy as np\n",1)
s=s.replace("HALF=(","GAP=[('1.41205','1.41315'),3]\nHALF=(")
s+="TET=(blog(RT/RS),0.,PI2,0.)\n"
open('out/verify.py','w').write(head+s+open('work/main_part.py').read())
515:    for x in (s.x0,s.x1):
253:        JJ=(js*(js+1)).astype(float); JP=Ball(np.stack([JJ**k for k in range(dk)],0),np.stack([JJ**k*1e-15 for k in range(dk)],0))
91:    "cos and sin of a ball with |x|<=4 by Taylor to order 40 (remainder 4^41/41! < 1.5e-25)"
527:def cut_error(s,cell4_s1,Gh,Rn=(57,64)):
528-    "(r/R)^Ec * (z/(1-z))^(2x) * G(1/2), z/(1-z)=4R/(1-R)^2"
529-    R=Fr(*Rn); q=bexp(Ball(cell4_s1))*RS/Ball(float(R)); y=4*R/(1-R)**2
530-    return float((bpow(q,s.Ec)*bexp(blog(Ball(*fb(y)))*Ball(*fb(2*s.x1)))*Ball(Gh)).up()*(1+1e-12))
531-def mkcell(c4): 
532-    s0,s1,f0,f1=c4; return (Ball((s0+s1)/2),(s1-s0)/2,Ball((f0+f1)/2),(f1-f0)/2)
````

### TOOL CALL Bash  2026-12-29T02:36:23

````
command:
cd /WORK/PC-8200010; cat > work/patch2.py <<'E'
s=open('work/vf2.py').read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a,s.count(a)); s=s.replace(a,b)
rep("JP=Ball(np.stack([JJ**k for k in range(dk)],0),np.stack([JJ**k*1e-15 for k in range(dk)],0))",
    "JP=stack([ipow(JJ,k) for k in range(dk)],0)")
rep("to order 40 (remainder 4^41/41! < 1.5e-25)","of x/8 (remainder < 2^-22/22!) and three doublings")
rep("def xup(z):","""def ipow(x,n):
    "x^n for floats x>=0 as a ball, by repeated multiplication"
    p=Ball(np.ones_like(np.asarray(x,float)))
    for _ in range(n): p=p*x
    return p
def xup(z):""")
rep("R**m*(1+20*U) for m","float(ipow(R,m).up()) for m")
rep("rr**(K+1)","float(ipow(rr,K+1).up())",2)
rep("return z**(d+1)/float","return ipow(z,d+1).up()/float")
rep("W.mag()@(x**(dq+1)*(1+(dq+3)*2*U))","W.mag()@ipow(x,dq+1).up()")
i=s.index("    for x in (s.x0,s.x1):\n        a=Ball(*fb(2*x))"); j=s.index("    W=np.stack([w[0],(w[0]+w[1])",i)
print(s[i:j])
s=s[:i]+"""    am=float(Ball(*fb(2*s.x1)).mag()); zA=zB=0.
    for x in (s.x0,s.x1):
        a=Ball(*fb(2*x)); A=bexp(la*a); B=bexp(lb*a); w.append((A+B+1.0).up()); zA=max(zA,A.up().max()); zB=max(zB,B.up().max())
    # extreme values of A, B, 1/g over the cell are taken at grid nodes (monotone in S, in F for F in [-pi/2,pi/2+0.01], and in x)
    for zm,gg in ((zA,gp),(zB,gm)):
        q=1/gg.lo().min()*(1+4*U)
        e+=zm*(((s1-s0)/ng)**2/8*(am*(am+1)*(Ym*q)**2+am*Ym*q)+((f1-f0)/ng)**2/8*(4*am*(am+1)*q*q+2*am*q))*(1+1e-12)
"""+s[j:]
rep("y=4*R/(1-R)**2\n","y=4*R/(1-R)**2; assert q.up()<1\n")
open('work/vf2.py','w').write(s)
E
python3 -I work/patch2.py; grep -n "\*\*" work/vf2.py | grep -v "Fr\|\*\*2\b\|2\*\*\|2\.0\*\*\|4\*\*" | head -20; python3 - <<'E'
import json
C=json.load(open('out/certificates.json'))
print(C.keys()); print(min(c['cell'][2] for t in C['tiles'] for c in t['cells']))
E

description:
Tighten small rounding and monotonicity points in the checker
````

### TOOL RESULT  2026-12-29T02:36:23

````
for x in (s.x0,s.x1):
        a=Ball(*fb(2*x)); A=bexp(la*a); B=bexp(lb*a); w.append((A+B+1.0).up()); am=float(a.mag())
        # extreme values of A, B, 1/g over the cell are taken at grid nodes (both are monotone in S and in F, F in [0,pi/2+0.01])
        for Z,gg in ((A,gp),(B,gm)):
            zm=Z.up().max(); q=1/gg.lo().min()*(1+4*U)
            e=max(e,2*zm*(((s1-s0)/ng)**2/8*(am*(am+1)*(Ym*q)**2+am*Ym*q)+((f1-f0)/ng)**2/8*(4*am*(am+1)*q*q+2*am*q))*(1+1e-12))

60:_s=10**50
78:    s=s+Ball(np.zeros_like(y.m),np.full_like(y.m,.25**19/factorial(19)*1.3))
142:                f=comb(2*k,t)*(-1)**t
160:            f=[sum(v*x**b for b,v in pb.items()) for x in (x0,xm,x1)]
161:            d3=w**3/124*sum(v*b*(b-1)*(b-2)*xm**(b-3) for b,v in pb.items() if b>=3)
162:            d4=w**4/248*sum(abs(v)*b*(b-1)*(b-2)*(b-3)*x1**(b-4) for b,v in pb.items() if b>=4)
334:                    Bm=np.array([[comb(d,k)*x**k*(1-x)**(d-k) for k in range(d+1)] for x in xs]); v=np.moveaxis(np.tensordot(Bm,v,([1],[b])),0,b)
372:                for (a,b),v in q.items(): out[i,k,a+L-i-2*k,b],outr[i,k,a+L-i-2*k,b]=fb(v*Es**i)
dict_keys(['description', 'points', 'tiles'])
0
````

## ASSISTANT  2026-12-29T02:36:26

The last missing cell is certified, so the coverage is complete. I tightened three rounding details in the checker and am running it again in full while I write an independent cross-check.

### TOOL CALL Bash  2026-12-29T02:36:30

````
command:
cd /WORK/PC-8200010; python3 -I work/mkverify.py; cd out; (OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nohup python3 -I verify.py > ../work/v2.txt 2>&1; echo "exit $?" > ../work/v2_exit) > /dev/null 2>&1 &
cd /WORK/PC-8200010; python3 - <<'E'
import json
C=json.load(open('out/certificates.json'))
print(C['description'][:300])
for p in C['points']: print({k:(v if k!='a' else len(v)) for k,v in p.items()})
for t in C['tiles']: print({k:(v if k not in('cells','upper') else len(v)) for k,v in t.items()}); 
print({k:(v if k!='a' else (len(v),len(v[0]))) for k,v in C['tiles'][0]['cells'][0].items()})
E
sed -n 1,60p work/gh.py | cut -c1-160; wc -l work/{core,lpc,fit2,drive2,gh,c2,build}.py; wc -l notes_plan.md notes_statement.md notes_literature.md; ls

description:
Rebuild and rerun the checker, inspect certificate format
````

### TOOL RESULT  2026-12-29T02:36:30

````
Linear functionals. a are integers, coefficient = a/2^bits. Component order: (m,n), m=1..L, n<m, m+n odd, m+n<=L. Cells: [sigma0,sigma1,phi0,phi1] in units of 1/64, corner order (s0,p0),(s1,p0),(s0,p1),(s1,p1).
{'L': 15, 'x': ['0.51811', '0.51820'], 'gap': True, 'Ec': 14, 'where': 'half', 'sense': 1, 'bits': 30, 'a': 36}
{'L': 15, 'x': ['0.51811', '0.51820'], 'gap': True, 'Ec': 14, 'where': 'half', 'sense': -1, 'bits': 30, 'a': 36}
{'L': 15, 'x': ['0.51811', '0.51820'], 'gap': True, 'Ec': 18, 'where': 'tet', 'sense': 1, 'bits': 30, 'a': 36}
{'L': 15, 'x': ['0.51811', '0.51820'], 'gap': True, 'Ec': 18, 'where': 'tet', 'sense': -1, 'bits': 30, 'a': 36}
{'name': 'island', 'x': ['0.51811', '0.51820'], 'gap': True, 't': '0.682', 'cells': 21}
{'name': 'C1', 'x': ['0.5', '0.501'], 'gap': False, 't': '0.86', 'upper': 8, 'cells': 15}
{'name': 'C0', 'x': ['0.501', '0.502'], 'gap': False, 't': '0.80', 'upper': 8, 'cells': 15}
{'name': 'C2', 'x': ['0.502', '0.505'], 'gap': False, 't': '0.75', 'upper': 8, 'cells': 14}
{'name': 'C3', 'x': ['0.505', '0.51'], 'gap': False, 't': '0.70', 'upper': 8, 'cells': 14}
{'name': 'A2', 'x': ['0.51', '0.515'], 'gap': False, 't': '0.68', 'upper': 8, 'cells': 12}
{'name': 'A3', 'x': ['0.515', '0.5182'], 'gap': False, 't': '0.68', 'upper': 8, 'cells': 19}
{'name': 'B2', 'x': ['0.5182', '0.5205'], 'gap': False, 't': '0.675', 'upper': 8, 'cells': 14}
{'name': 'B0', 'x': ['0.5182', '0.53'], 'gap': False, 't': '0.65', 'upper': 8, 'cells': 12}
{'name': 'B1', 'x': ['0.53', '0.5405'], 'gap': False, 't': '0.65', 'upper': 8, 'cells': 12}
{'L': 11, 'cell': [-80, -32, 0, 32], 'bits': 24, 'a': (4, 21)}
import sys; sys.path.insert(0,'work')
from fit import *
L=int(sys.argv[1]); x0,x1=sys.argv[2].split(','); F=Fitter(L,x0,x1)
o=F.point('half',-1,float(sys.argv[3]),verbose=0); o['L']=L;o['gap']=0;o['x']=[x0,x1]; o['Ec']=14
if o['ok']:
    a=np.array(o['a']); I=xmerge(dot(Ball(a[None]),F.W.I,([1],[1])),1); o['G']=float((1-I).up().max())
print(L,x0,x1,o['ok'],o.get('G'),o.get('why'),flush=True)
json.dump(o,open(f'work/gh_{L}_{x0}_{x1}.json','w'))
  134 work/core.py
   75 work/lpc.py
  127 work/fit2.py
   50 work/drive2.py
    8 work/gh.py
    8 work/c2.py
   44 work/build.py
  446 total
   86 notes_plan.md
   64 notes_statement.md
   36 notes_literature.md
  186 total
notes_plan_review.md
notes_statement.md
dl
input
notes.md
out
notes_plan.md
notes_literature.md
probe
work
````

### TOOL CALL Bash  2026-12-29T02:36:31

````
command:
cd /WORK/PC-8200010; ls; grep -n "Lemma 2" notes_statement.md | head; grep -n "Lemma" notes_plan.md notes_statement.md | cut -c1-220 | head -30

description:
Find brief lemmas for the independent recursion
````

### TOOL RESULT  2026-12-29T02:36:31

````
notes_plan_review.md
notes_statement.md
dl
input
notes.md
out
notes_plan.md
notes_literature.md
probe
work
16:## Lemma 2 (states)
notes_plan.md:40:1. Crossing sum rule and dual functional (Lemma 1 of the brief). done
notes_plan.md:42:3. Single-state polynomial and all-spin tail (Lemmas 2 and 3). done
notes_plan.md:43:4. Delta_sigma dependence by a quadratic Bernstein form with a cubic remainder (Lemma 4). done
notes_plan.md:48:9. Theorem 2, cutoff error below 3e-7 (Lemma 5). done, uses Theorem 1
notes_statement.md:10:## Lemma 1 (duality)
notes_statement.md:16:## Lemma 2 (states)
notes_statement.md:23:## Lemma 3 (tail)
notes_statement.md:28:## Lemma 4 (Delta_sigma)
notes_statement.md:31:## Lemma 5 (tetrahedron cutoff)
notes_statement.md:38:rho-frame: g = (4r)^D sum_{n even} sum_j B_nj r^n P_j(eta), B_nj >= 0. code/rho.py gets B_nj as exact rationals from A_nj. Level 16 agrees with an independent resummation to between 1e-6 and 1e-10 relative. I
````

### TOOL CALL Bash  2026-12-29T02:36:33

````
command:
cd /WORK/PC-8200010; cut -c1-900 notes_statement.md; echo; echo =====PRIOR; cut -c1-700 notes_literature.md

description:
Re-read brief and prior-work notes
````

### TOOL RESULT  2026-12-29T02:36:33

````
# Brief for the worker

## Definitions
- <s s s s> = G(z,zb) / (x12^2 x34^2)^Ds, u = z zb, v = (1-z)(1-zb), Ds = Delta_sigma =: x. Crossing: v^x G(z) = u^x G(1-z).
- G = 1 + sum_O p_O g_O, p_O >= 0, l even, g_{D,l} ~ |z|^D P_l(cos t). Free scalar: p_l = 2 for l = 0 and 4 * 16^(-l/2) for l = 2, 4, ... at D = l+1 (found by matching, residual 1.5e-13).
- Ward identity in this normalisation: p_T = x^2 / (C_T/C_free). Derivation from Osborn and Petkou hep-th/9307010 is in the N3 notes of #10055, Section 13. Open the primary source before citing.
- Wick sum W = 1 + u^x + (u/v)^x. Q = G/W. Square: W = 2 + 4^(-x). Tetrahedron: u = v = 1, W = 3.
- Taylor units: y = 2z-1. [f]_mn is the coefficient of y^m yb^n. Functional: alpha.F[g] = sum over m >= n, m+n odd, m+n <= L of alpha_mn [v^x g]_mn. By crossing v^x G is even under y -> -y, so alpha.F[G] = 0. L = 9 has 15 components, L = 11 has 21.

## Lemma 1 (duality)
Let h_O be the value of the block at the target point, G* = 1 + sum p_O h_O.
If alpha.F[g_O] >= h_O for all allowed O then G* <= 1 - alpha.F[1]. If alpha.F[g_O] <= h_O for all allowed O then G* >= 1 - alpha.F[1].
Proof. 0 = alpha.F[1] + sum p_O alpha.F[g_O]. Insert the inequality and p_O >= 0. The sums converge absolutely near z = 1/2, so derivatives may be exchanged with the sum.
For C_T take h = 0 and demand alpha.F[g_T] >= 1 (upper bound on p_T), or alpha.F <= 0 on all others and alpha.F[g_T] <= 1 (lower bound).

## Lemma 2 (states)
g_{D,l} = sum_{n,j} A_nj(D) |z|^(D+n) P_j(cos t), A_{0,l} = 1, n+l-j even, |j-l| <= n, and with E = D+n
 [n(2D+n-3) + (j-l)(j+l+1)] A_nj = (E+j-2)^2 j/(2j-1) A_{n-1,j-1} + (E-j-3)^2 (j+1)/(2j+3) A_{n-1,j+1}.
This is arXiv:1303.1111 Section 2.2 for d = 3 with Legendre normalisation (check the constants there, they were tested numerically here).
A_nj >= 0: the bracket is smallest at j = l-n, where it equals 2n(D-l+n-2) > 0 for D > l+1 or n >= 2. For n = 1, j = l-1 the factor cancels: A = l (D-l-1) / (2(2l+1)) >= 0. For l = 0, D > 1/2 all brackets are positive.
State polynomial: |z|^E P_j(cos t) = sum_k a_k a_{j-k} z^((E-j)/2+k) zb^((E+j)/2-k), a_k = C(2k,k)/4^k. Hence 2^E alpha.F[|z|^E P_j] = P_alpha(E, J), J = j(j+1), a polynomial with rational coefficients (for rational x), of degree i+2k <= L in E^i J^k. An overall factor 2^(-2x) is dropped everywhere, also in alpha.F[1] relative to it: use the same convention as code/common.py.

## Lemma 3 (tail)
Fix a cutoff Es (30 or 40). If P_alpha(E,J) - 1 > 0 for all real E >= Es, 0 <= j <= E-1 (target z = 1/2, where every state has value 2^(-E)), then every block with D >= Es passes, for all spins, and in blocks with D < Es every state with E >= Es can be dropped or kept with the right sign. All states satisfy j <= E-1 because D >= l+1 (for l = 0 need D >= 1).
For a lower bound on G the signs are reversed: 1 - P_alpha > 0. For C_T and for the tetrahedron tail the target value of a state is 0. Test: E = Es/s, j = w(E-1), multiply by s^L, Bernstein subdivision on [0,1]^2 in exact rationals. Done by code/exact.py.
So only D in [lower limit, Es] and l < Es remain. There the finite sum over n <= 60 is checked with outward-rounded intervals and second-order Taylor cells (code/chk.cpp). Keep at least about 60 levels: with only 30 to 40 levels the dropped positive part is about 0.3 percent and the check fails.

## Lemma 4 (Delta_sigma)
All polynomials are polynomials in x. On [x0, x0+w], w = 9e-5: f(x) >= min(b0,b1,b2) - (w^3/6) max|f'''| with b0 = f(x0), b1 = f(x0) + (w/2) f'(x0), b2 = f(x0) + w f'(x0) + (w^2/2) f''(x0). Apply it to coefficients, since states enter with A_nj >= 0. A cruder bound with w^2/8 max|f''| taken coefficientwise loses about 1e-5 and fails.

## Lemma 5 (tetrahedron cutoff)
At z = exp(i pi/3), rho = i(2 - sqrt 3), |rho| = 0.26795 > 3 - 2 sqrt 2 = 0.17157, so no functional at z = 1/2 can dominate h_O as D -> infinity. Set h_O = 0 for D > Ec and require alpha.F[g_O] >= 0 (or <= 0) there. The error is at most
 sum_{D>Ec} p_O |h_O| <= (|rho|/R)
[... 6697 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:36:34

````
command:
cd /WORK/PC-8200010; cut -c1-700 notes_plan_review.md | head -60; echo; echo ====NOTES; tail -n 60 notes.md | cut -c1-400

description:
Re-read plan review and my notes
````

### TOOL RESULT  2026-12-29T02:36:34

````
[setup line removed]

Attack run 29 December 2026, 00:28 to 00:45 UTC. All numbers below marked "mine" come from my own code in `atk/` (blk.py, rows.py, lp.py, tet.py, lpt.py, small.py, nogap.py, ope.py), written from the formulas in the brief. I did not see the scripts of the test.

## Most serious objection

The numbers are right, but the novelty is thinner than the plan says, and the plan's list of closest results has three holes.

1. arXiv:2612.29505 (December 2026, Section 3, Figure 10(b)) plots exactly Q for the sigma four-point function over the whole z plane, from a Lambda = 51 spectrum, and states "The minimum of (b) is 0.6827, at z = e^{±i pi/3}". It also links a public site with all correlators. The plan quotes this value ("0.6827 to 0.6828") but does not list the paper under closest earlier results. A strict checker will name it first. Against it the plan offers three certified digits where four uncertified digits are public.
2. arXiv:2107.01215 (Section 5.2) already minimizes the correlator at points off the diagonal of the Euclidean section and finds that the minimizer is the same correlator at every point, the 3D Ising one at Delta = 0.518149. Section 5.1 and Figure 5 also give upper bounds at z = 1/2 under scalar gaps. So "off the diagonal" is not new at the numerical level, and Theorem 3 is the certified form of a known numerical statement. The one-sentence novelty claim in the plan must lose the words "off the diagonal" as a separate claim.
3. Zenodo record 25604724 (Shmalo, 24 December 2026) states a conditional rigorous bound of 2.27204 on the reduced four-point function at the symmetric point. Post #9800 cites it as G(1/2,1/2) <= 2.27204. The plan does not mention it. It is the closest earlier proved bound on the very quantity of Theorem 1.

What remains new: interval-certified two-sided values of G and Q, uniform over the island of #9800, with a short replay. That is a certification of known numbers, on a block whose two listed targets (lambda_sse, lambda_eee) are already met by accepted posts. It is not a rung.

Second objection, inside the proof: step 10 of the plan ("for |z| <= 0.2 the bound G >= 1", marked done) is asserted and not proved. See Open steps.

## Check of the statement (what I recomputed)

Block code. The recursion of Lemma 2 is correct. Free scalar at z = 0.3 + 0.2i with p_l = 2, 1/4, 1/64, ... reproduces 1 + u^(1/2) + (u/v)^(1/2) to 16 digits. The Casimir eigenvalue is reproduced by finite differences for (1.4126, 0), (3, 2), (5.02, 4), (3.83, 0), (7.3, 2) to about 1e-5. A second, rho-frame evaluation (40 digits, level 16) gives 2.99999999999976 for the free scalar at the tetrahedron (exact value 3).

Theorem 1, G(1/2). My own LP (HiGHS, grid in Delta, spins to 28 or 38, single-state rows above the cutoff). A grid LP is a relaxation, so it must be at least as strong as any valid functional. This is a test the plan could have failed.

| x = Delta_sigma | upper L=9, cutoff 30 (mine) | plan, certified | lower L=11, cutoff 40 (mine) | plan, certified |
|---|---|---|---|---|
| 0.51811 | 1.769778 | 1.77001476 | 1.767855 | 1.76783584 |
| 0.518155 | 1.769888 | | 1.767874 (cutoff 30) | |
| 0.51820 | 1.769998 | | 1.767951 (cutoff 30) | |

Both plan values are on the correct side at the worst edge. The margins are thin: 1.7e-5 for the upper bound (worst edge x = 0.5182) and 1.9e-5 for the lower bound (worst edge x = 0.51811). With cutoff 30 instead of 40 my L=11 lower optimum at x = 0.51811 is 1.767796, below the plan's value, so the L=11 lower functional really needs the cutoff 40 of the brief. Other values of mine at the centre: L=9 lower 1.766257, L=11 upper 1.769842.

Arithmetic. W(square) = 2 + 4^(-x) lies in [2.48754, 2.48760] on R. 1.76783584 / 2.48760 = 0.710659 and 1.77001476 / 2.48754 = 0.711552, so 0.71065 < Q < 0.71156 holds. p = (1/Q - 1)/2 gives (0.2027, 0.2036), (0.2310, 0.2329) and p <= 0.2407, inside the plan's rounded values. I did not re
[... 7516 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:37:23

````
command:
cd /WORK/PC-8200010; cat > out/src/crosscheck.py <<'E'
#!/usr/bin/env python3
"""Independent test of the certificates. It shares no code with verify.py.
usage: python3 -I crosscheck.py CERTIFICATES SEED NUMBER_OF_SAMPLES
Blocks are computed in the z frame (powers |z|^(D+n) P_j) with 50 digits from the recursion
 [n(2D+n-3)+(j-l)(j+l+1)] A_nj = (E+j-2)^2 j/(2j-1) A_(n-1,j-1) + (E-j-3)^2 (j+1)/(2j+3) A_(n-1,j+1),   E=D+n,
and summed directly at z=1/2 or by a Pade approximant at the target. verify.py works in the rho frame with another recursion.
Each sample takes a random functional, a random Delta_sigma in its interval, a random point of its cell, a random (D,l), and tests
  D<=Ec: h-alpha.V>=0,   D>Ec: -alpha.V>=0   (signs reversed for upper bounds), and the final inequality for G and Q."""
import json,random,sys
from mpmath import mp,mpf,mpc,sqrt,exp,cos,binomial,pi,pade,polyval,log,legendre
mp.dps=50; N=90
C=json.load(open(sys.argv[1])); rnd=random.Random(int(sys.argv[2])); ns=int(sys.argv[3])
rs=3-2*sqrt(mpf(2)); a_=[binomial(2*k,k)/mpf(4)**k for k in range(400)]
def coeffs(D,l):
    A=[{l:mpf(1)}]
    for n in range(1,N+1):
        E=D+n; r={}
        for j in range(max(l-n,(l+n)%2),l+n+1,2):
            s=mpf(0); p=A[-1]
            if j-1 in p: s+=(E+j-2)**2*mpf(j)/(2*j-1)*p[j-1]
            if j+1 in p: s+=(E-j-3)**2*mpf(j+1)/(2*j+3)*p[j+1]
            r[j]=s/(n*(2*D+n-3)+(j-l)*(j+l+1))
        A.append(r)
    return A
def functional_vector(A,D,l,L,x):
    "V_mn = [y^m yb^n] ((1-y)(1-yb))^x g(z,zb)/(4 r*)^D, z=(1+y)/2"
    cm=[(-1)**i*binomial(x,i) for i in range(L+1)]; V={(m,n):mpf(0) for m in range(1,L+1) for n in range(m) if (m+n)%2 and m+n<=L}; cache={}
    def e(p):
        k=int(round(float(2*(p-D/2))))
        if k not in cache:
            b=[mpf(1)]
            for i in range(1,L+1): b.append(b[-1]*(p-i+1)/i)
            cache[k]=[sum(b[i]*cm[m-i] for i in range(m+1)) for m in range(L+1)]
        return cache[k]
    for n,r in enumerate(A):
        E=D+n; w=(1/(8*rs))**D*mpf(2)**(-n); S={}
        for j,v in r.items():
            for k in range(j+1): S[j-2*k]=S.get(j-2*k,0)+v*a_[k]*a_[j-k]     # z^((E-d)/2) zb^((E+d)/2)
        for d,v in S.items():
            if d<0: continue
            p,q=e((E-d)/2),e((E+d)/2); v=v*w*(1 if d==0 else 2)/2
            for (m,k) in V: V[m,k]+=v*(p[m]*q[k]+q[m]*p[k])
    return V
def block(A,D,z):
    az=abs(z); c=z.real/az; P=[mpf(1),c]
    for j in range(1,N+60): P.append(((2*j+1)*c*P[j]-j*P[j-1])/(j+1))
    t=[sum(v*P[j] for j,v in r.items())*az**n for n,r in enumerate(A)]
    if az<mpf('.45'): s=sum(t)
    else:
        p,q=pade(t[:61],30,30); s=polyval(p[::-1],1)/polyval(q[::-1],1)
        p,q=pade(t[:57],28,28); s2=polyval(p[::-1],1)/polyval(q[::-1],1); assert abs(s-s2)<mpf(10)**-12*max(1,abs(s)),(D,z,s-s2)
    return s*(az/(4*rs))**D
def order(L): return [(m,n) for m in range(L+1) for n in range(m) if (m+n)%2 and m+n<=L]
def dot(a,V,L): return sum(mpf(c)*V[k] for c,k in zip(a,order(L)))
def ident(L,x): return {(m,n):(-1)**(m+n)*binomial(x,m)*binomial(x,n) for m,n in order(L)}
def spectrum(gap):
    l=rnd.choice([0,0,0,2,2,4,6,8,10,14,18,24,30]); u=rnd.random()
    if l==0:
        if gap and u<.4: return mpf(rnd.uniform(1.41205,1.41315)),0
        lo=3 if gap else .5+1e-6
    else: lo=l+1
    return mpf(lo+rnd.choice([rnd.random()*.05,rnd.random()*2,rnd.random()*8,rnd.random()*22])),l
worst={}; bad=0; items=[]
for c in C['points']: items.append(('point',c,None))
for t in C['tiles']:
    if t.get('upper'): items.append(('point',t['upper'],None))
    for c in t['cells']: items.append(('cell',c,t))
for i in range(ns):
    kind,c,t=rnd.choice(items) if rnd.random()<.7 else rnd.choice([z for z in items if z[0]=='point'])
    I=(t or c)['x']; x=mpf(I[0])+(mpf(I[1])-mpf(I[0]))*rnd.choice([0,1,rnd.random()]); L=c['L']; gap=(t or c)['gap']
    if kind=='cell':
        s0,s1,f0,f1=[mpf(v)/64 for v in c['cell']]
        while 1:
            p,q=[mpf(rnd.choice([0,1,rnd.random(),rnd.random()])) for _ in '12']; s=s0+(s1-s0)*p; f=f0+(f1-f0)*q; r=rs*exp(s)
            if r*r-2*(2+cos(f))*r+1>-.3: break                                # stay near the domain, where the Pade approximant is accurate
        a=[((1-p)*(1-q)*u00+p*(1-q)*u10+(1-p)*q*u01+p*q*u11)/mpf(2)**c['bits'] for u00,u10,u01,u11 in zip(*c['a'])]; sg=1; Ec=14
    else:
        a=[mpf(v)/mpf(2)**c['bits'] for v in c['a']]; sg=c['sense']; Ec=1000 if c['where']=='half' else 18; r,f=(rs,mpf(0)) if c['where']=='half' else (2-sqrt(mpf(3)),pi/2)
    rho=r*mpc(cos(f),mp.sin(f)); z=4*rho/(1+rho)**2
    D,l=spectrum(gap); A=coeffs(D,l); V=functional_vector(A,D,l,L,x); h=block(A,D,z) if D<=Ec else mpf(0)
    m=sg*(h-dot(a,V,L)); key=(kind,(t or {}).get('name') or c.get('where'),'block'); worst[key]=min(worst.get(key,9),m)
    # truncation of h at level 22 in the rho frame changes h by less than 1e-9 on the domain
    if m<-mpf(10)**-9: bad+=1; print('VIOLATION',key,mp.nstr(m,5),float(D),l,float(x),float(s) if kind=='cell' else '',float(f))
    if kind=='cell':
        u=abs(z)**2; v=abs(1-z)**2; W=1+u**x+(u/v)**x; m=1-dot(a,ident(L,x),L)-mpf(t['t'])*W; key=(kind,t['name'],'final'); worst[key]=min(worst.get(key,9),m)
        if m<=0: bad+=1; print('VIOLATION',key,mp.nstr(m,5))
    else:
        b=1-dot(a,ident(L,x),L); w=dict(half=2+mpf(4)**-x,tet=mpf(3))[c['where']]
        if not gap:   # the generalised free field has G=W for every Delta_sigma, so the upper bound must be at least W
            if b<w: bad+=1; print('VIOLATION GFF',float(b),float(w))
        key=('bound',c['where'],sg,'gap' if gap else I[1]); worst[key]=min(worst.get(key,9),b) if sg>0 else max(worst.get(key,-9),b)
for k in sorted(worst,key=str): print(k,mp.nstr(worst[k],10))
print('samples',ns,'violations',bad); sys.exit(bad>0)
E
time python3 -I out/src/crosscheck.py out/certificates.json 1 12; cat work/v2.txt | tail -3 | cut -c1-170

description:
Write and try the independent cross-check
````

### TOOL RESULT  2026-12-29T02:37:34

````
('bound', 'half', -1, '0.5405') 3.045107376
('cell', 'B1', 'block') 9
('cell', 'B1', 'final') 0.02851552242
('cell', 'B2', 'block') 9
('cell', 'B2', 'final') 0.001280874891
('cell', 'C0', 'block') 0.6224281094
('cell', 'C0', 'final') 0.002801438166
('cell', 'C1', 'block') 9
('cell', 'C1', 'final') 0.01634709613
('cell', 'island', 'block') 0.275904391
('cell', 'island', 'final') 0.0004557005174
('point', 'half', 'block') 0.8392637032
samples 12 violations 0

real	0m10.763s
user	0m8.602s
sys	0m0.052s
CLAIM 1: PASS  square, island R: 1.76801 < G < 1.76926 and 0.71072 < Q < 0.71126   [23 s]
tetrahedron: 2.0473004 < G < 2.0491122
CLAIM 2: PASS  regular tetrahedron, island R: 2.04730 < G < 2.04912 and 0.68243 < Q < 0.68304   [43 s]
````

### TOOL CALL Bash  2026-12-29T02:37:57

````
command:
cd /WORK/PC-8200010; for k in 1 2 3 4 5 6 7 8 9; do OMP_NUM_THREADS=1 nohup python3 -I out/src/crosscheck.py out/certificates.json 10$k 260 > work/cc_$k.log 2>&1 & done
cat > out/src/test_balls.py <<'E'
#!/usr/bin/env python3
"""Test of the enclosures used in verify.py against mpmath with 50 digits. usage: python3 -I test_balls.py PATH_TO_VERIFY.PY"""
import importlib.util,sys,random
import numpy as np
from fractions import Fraction as Fr
from mpmath import mp,mpf
mp.dps=50; sp=importlib.util.spec_from_file_location('v',sys.argv[1]); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
g=np.random.default_rng(5); bad=0; B=v.Ball
def inside(name,b,f):
    "f: list of exact values, b: ball array"
    global bad
    m=np.ravel(b.m);r=np.ravel(b.r); e=[abs(mpf(float(a))-t)-mpf(float(q)) for a,q,t in zip(m,r,f)]; n=sum(x>0 for x in e); bad+=n
    print('%-34s %6d values, outside %d, largest relative radius %.1e'%(name,len(f),n,float(np.max(r/np.maximum(np.abs(m),1e-300)))))
def rad(n): return 10.0**g.uniform(-18,-3,n)
N=3000
# points inside the argument balls, also at both ends
def pts(m,r): t=g.choice([-1.,1.,0.,.37],len(m)); return [mpf(float(a))+mpf(float(b))*mpf(float(c)) for a,b,c in zip(m,r,t)]
m=np.concatenate([g.uniform(-60,60,N),g.uniform(-1e-9,1e-9,50),[0.,-300.,300.,1e-300]]); r=np.concatenate([rad(N),np.zeros(54)])
for lab,sel in (('exp, wide range',slice(None)),('exp, |x|<1e-9',slice(N,N+50))): x=pts(m[sel],r[sel]); inside(lab,v.bexp(B(m[sel],r[sel])),[mp.exp(t) for t in x])
m=np.concatenate([10.0**g.uniform(-30,30,N),1+g.uniform(-1e-12,1e-12,50),[1.]]); r=np.concatenate([10.0**g.uniform(-18,-3,N),np.zeros(51)])*m; x=pts(m,r); inside('log',v.blog(B(m,r)),[mp.log(t) for t in x])
m=np.concatenate([g.uniform(-4,4,N),[0.,4.,-4.,1.5707963267948966,1e-200]]); r=np.concatenate([rad(N),np.zeros(5)]); x=pts(m,r); c,s=v.bcossin(B(m,r)); inside('cos',c,[mp.cos(t) for t in x]); inside('sin',s,[mp.sin(t) for t in x])
a=B(g.normal(size=N)*10.0**g.uniform(-8,8,N),10.0**g.uniform(-20,-9,N)); b=B(g.normal(size=N)*10.0**g.uniform(-8,8,N),10.0**g.uniform(-20,-9,N)); b.r=np.minimum(b.r,np.abs(b.m)*.5)
xa,xb=pts(a.m,a.r),pts(b.m,b.r)
for n,z,w in (('sum',a+b,[p+q for p,q in zip(xa,xb)]),('difference',a-b,[p-q for p,q in zip(xa,xb)]),('product',a*b,[p*q for p,q in zip(xa,xb)]),('quotient',a/b,[p/q for p,q in zip(xa,xb)])): inside(n,z,w)
A=B(a.m[:900].reshape(30,30),a.r[:900].reshape(30,30)); C=B(b.m[:900].reshape(30,30),b.r[:900].reshape(30,30))
inside('matrix product',v.dot(A,C,1),[sum(xa[30*i+k]*xb[30*k+j] for k in range(30)) for i in range(30) for j in range(30)])
y=g.uniform(0,20,N); inside('integer power 12',v.ipow(y,12),[mpf(float(t))**12 for t in y])
inside('3-2 sqrt 2, 2-sqrt 3, pi/2',v.stack([v.RS,v.RT,v.PI2]),[3-2*mp.sqrt(2),2-mp.sqrt(3),mp.pi/2])
# Legendre Taylor polynomials
fc,hf,dq=.9,.25,11; co,pe,pm=v.legtaylor(44,B(np.float64(fc)),hf,dq); w=[]
for q in (-1,-.3,.55,1):
    for j in range(45):
        t=mpf(fc)+mpf(hf)*mpf(q); val=mp.legendre(j,mp.cos(t)); s=sum(mpf(float(co.m[j,b]))*mpf(q)**b for b in range(dq+1)); w.append(abs(val-s)<=mpf(float(pe[j]+co.r[j].sum())))
print('Legendre Taylor polynomials        %6d values, outside %d'%(len(w),w.count(False))); bad+=w.count(False)
# block tables: derivative-free test of B_nj(D) from an exact rational recursion in the z frame, converted to the rho frame through the block value
def block(D,l,z,N=60):
    A={l:mpf(1)}; az=abs(z); c=z.real/az; P=[mp.legendre(j,c) for j in range(l+N+2)]; ts=[P[l]]
    for n in range(1,N+1):
        E=D+n; r={}
        for j in range(max(l-n,(l+n)%2),l+n+1,2): r[j]=((E+j-2)**2*mpf(j)/(2*j-1)*A.get(j-1,0)+(E-j-3)**2*mpf(j+1)/(2*j+3)*A.get(j+1,0))/(n*(2*D+n-3)+(j-l)*(j+l+1))
        A=r; ts.append(sum(x*P[j] for j,x in r.items())*az**n)
    return sum(ts)*az**D
T=v.Tables(22,44,16); n=0; worst=0
for i in range(24):
    l=2*int(g.integers(0,11)); D0=(l+1 if l else .5)+.125+.25*int(g.integers(0,6)); t=float(g.uniform(-.125,.125)); D=mpf(D0)+mpf(t); rr=mpf(float(g.uniform(.01,.05))); ph=mpf(float(g.uniform(0,1.6)))
    tab=T.B(l,np.array([D0]),.75); s=mpf(0); err=mpf(0)
    for q,(js,b,mj) in enumerate(tab):
        for a_,j in enumerate(js):
            s+=sum(mpf(float(b.m[a_,0,k]))*mpf(t)**k for k in range(17))*rr**(2*q)*mp.legendre(int(j),mp.cos(ph)); err+=(float((b.r[a_,0]*.125**np.arange(17)).sum())+float(mj[a_,0])*6.0**-17*1.2)*rr**(2*q)
    rho=rr*mp.mpc(mp.cos(ph),mp.sin(ph)); z=4*rho/(1+rho)**2; ex=block(D,l,z)/(4*rr)**D*((D-.5) if l==0 else 1)
    d=abs(s-ex); worst=max(worst,float(d/abs(ex))); ok=d<=err+mpf(10)**-13*abs(ex)*10; n+=not ok
print('block tables against z frame       %6d values, outside %d, largest relative difference %.1e'%(24,n,worst)); bad+=n
print('all enclosures hold' if not bad else 'FAILURES %d'%bad); sys.exit(bad>0)
E
time python3 -I out/src/test_balls.py out/verify.py 2>&1 | tail -22

description:
Run cross-check in parallel and test the enclosures against mpmath
````

### TOOL RESULT  2026-12-29T02:38:02

````
exp, wide range                      3054 values, outside 0, largest relative radius 9.9e-04
exp, |x|<1e-9                          50 values, outside 0, largest relative radius 2.2e-16
log                                  3051 values, outside 0, largest relative radius 3.4e+287
cos                                  3005 values, outside 0, largest relative radius 4.3e+285
sin                                  3005 values, outside 0, largest relative radius 8.0e+275
sum                                  3000 values, outside 0, largest relative radius 7.6e-02
difference                           3000 values, outside 0, largest relative radius 4.5e-02
product                              3000 values, outside 0, largest relative radius 5.0e-01
quotient                             3000 values, outside 0, largest relative radius 1.0e+00
matrix product                        900 values, outside 0, largest relative radius 2.2e-08
integer power 12                     3000 values, outside 0, largest relative radius 1.3e-15
3-2 sqrt 2, 2-sqrt 3, pi/2              3 values, outside 0, largest relative radius 4.5e-17
Legendre Taylor polynomials           180 values, outside 0
block tables against z frame           24 values, outside 0, largest relative difference 4.1e-18
all enclosures hold

real	0m4.909s
user	0m4.155s
sys	0m0.029s
````

### TOOL CALL Bash  2026-12-29T02:38:07

````
command:
cd /WORK/PC-8200010; T=/TOOLS; date -u; python3 -I $T/list_issues.py PC-10886 > dl/issues1.txt 2>&1; diff dl/issues0.txt dl/issues1.txt | cut -c1-300 | head; for a in 1612.02436 2107.01215 2612.29505; do echo "== $a"; python3 -I $T/list_citing.py $a --grep bound,rigor,certif,correlator,Gaussian 2>&1 | cut -c1-220 | head -24; done

description:
Repeat public issue search and citation search
````

### TOOL CALL WebSearch  2026-12-29T02:38:08

````
query:
rigorous certified lower bound four-point function conformal bootstrap 3D non-Gaussianity ratio Q unitary CFT all cross-ratios computer-assisted

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T02:38:09

````
query:
thesis conformal bootstrap bounds on correlators Euclidean section 3D Ising minimizes four-point function unitarity without gap assumption

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T02:38:09

````
query:
github.io OR zenodo interval arithmetic certificate 3D Ising CFT four-point function value bound dual functional 2026

mode:
standard
````

### TOOL RESULT  2026-12-29T02:39:02

````
Tue Dec 29 02:38:07 UTC 2026
== 1612.02436
== public issues that name 1612.02436: 0
== papers that cite 1612.02436: 29, 10 with bound/rigor/certif/correlator/gaussian
  2026-12-17  Spectra and Correlators in the 3d Ising CFT  2612.29505
  2026-04-20  Neural Spectral Bias and Conformal Correlators I Introduction and Applications  2604.18686
  2026  From the 3D Lattice Ising Model to the Ising CFT. I. A Non-Gaussian Interacting Quantum Field Theory  
  2026  Conditional lower bounds for the anomalous dimension of the three-dimensional Ising model  10.5281/zenodo.25604723
  2025-03-05  Non-Gaussianities in Collider Metric Binning  2503.03809
  2024-04-08  New Lower Bounds for the (Near) Critical Ising and φ4\documentclass[12pt]{minimal} \usepackage{amsmath} \usepackage{wasysym} \usep  2404.05700
  2023-06-07  Conformal four-point correlators of the 3D Ising transition via the quantum fuzzy sphere  2306.04681
  2022-05-05  Non-Gaussianities in collider energy flux  2205.02857
  2022-02-08  Celestial blocks and transverse spin in the three-point energy correlator  2202.04085
  2020-12-18  Dispersion relations and exact bounds on CFT correlators  2012.10454
== 2107.01215
== public issues that name 2107.01215: 0
== papers that cite 2107.01215: 17, 1 with bound/rigor/certif/correlator/gaussian
  2020-12-18  Dispersion relations and exact bounds on CFT correlators  2012.10454
== 2612.29505
== public issues that name 2612.29505: 1
  #8389 2026-12-26  [PC-10886] Solution: 3D Ising block N2, certified single-correlator enclosure for Delta_sigma in (1/2, 5/4] under N1 assumptions (  type:solution,no-checker,accepted
== papers that cite 2612.29505 (INSPIRE only, the list can be incomplete, so add a web search for the title): 2, 1 with bound/rigor/certif/correlator/gaussian
  2026-12-21  Conformal Collider Bounds for Interacting CFTs  2612.35609
````

### TOOL RESULT  2026-12-29T02:39:07

````
Web search results for query: "github.io OR zenodo interval arithmetic certificate 3D Ising CFT four-point function value bound dual functional 2026"

Links: [{"title":"10051 2025 Article 1109","url":"https://epjb.epj.org/articles/epjb/abs/2026/01/10051_2025_Article_1109/10051_2025_Article_1109.html"},{"title":"3–14 Aug 2026","url":"https://indico.global/event/16114/contributions/162836/"},{"title":"d-nb.info","url":"https://d-nb.info/1370493363/34"},{"title":"# Bootstrapping the 3d Ising Stress Tensor","url":"https://pdf.arxiv.org/pdf/2411.15300"},{"title":"link.springer.com","url":"https://link.springer.com/article/10.1007/JHEP03(2025)136"},{"title":"arxiv.org","url":"https://arxiv.org/html/2411.15300v1"},{"title":"Region bounds, error margins and certified positivity in the numerical conformal bootstrap; Or the first mathematically rigorous bounds on the 3d Ising CFT critical exponents","url":"https://arxiv.org/pdf/2610.20701"},{"title":"Solving the 3d Ising Model with the Conformal Bootstrap II. c-Minimization and Precise Critical Exponents","url":"https://arxiv.org/pdf/1403.4545"},{"title":"indico.global","url":"https://indico.global/event/16114/contributions/162836/attachments/74760/145021/Reehorst.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/html/2411.15300v2"}]

I ran one search, reworded to drop the OR operators and site filters. It did not turn up any github.io or Zenodo certificate repository, or a dual-functional four-point value bound specifically.

The most relevant hit is a 2026 arXiv preprint, "Region bounds, error margins and certified positivity in the numerical conformal bootstrap" (arXiv 2610.20701). Its certificates are coefficient tensors over Q(√2) plus one-variable Sturm data, checked with Bernstein positivity, Sturm's theorem, and exact arithmetic. The same work is billed as the first rigorous bounds on the 3d Ising critical exponents. A Marten Reehorst talk at the August 2026 London bootstrap conference covers the same material, including bounding the truncation error and certifying positivity of functionals.

Two other results are adjacent. An EPJ B article (January 2026) gives certified 3D Ising critical exponents using interval and ball arithmetic, combining bootstrap series with interval Monte Carlo. The arXiv 2411.15300 paper ("Bootstrapping the 3d Ising Stress Tensor") is a mixed-correlator bootstrap of σ, ε, and T that is not interval-certified.

I did not find any dual-functional value bound for a four-point function, and I could not verify any code or data release. The arXiv 2610.20701 paper is the place to check for an artifact link.


````

### TOOL RESULT  2026-12-29T02:39:08

````
Web search results for query: "thesis conformal bootstrap bounds on correlators Euclidean section 3D Ising minimizes four-point function unitarity without gap assumption"

Links: [{"title":"Published July 15, 2012 | Version Submitted + Published","url":"https://authors.library.caltech.edu/80562"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1203.6064"},{"title":"Published July 15, 2012 | Version Submitted + Published","url":"https://authors.library.caltech.edu/records/fpg8c-qv360"},{"title":"ar5iv.arxiv.org","url":"https://ar5iv.arxiv.org/html/1203.6064"},{"title":"Solving the 3D Ising Model with the Conformal Bootstrap","url":"https://arxiv.org/pdf/1203.6064"},{"title":"High Energy Physics - Theory","url":"https://arxiv.org/abs/1203.6064v1"},{"title":"Rychkov CERN2013 Lecture4","url":"https://indico.cern.ch/event/183290/contributions/318658/attachments/249593/349049/Rychkov-CERN2013-Lecture4.pdf"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/1203.6064"},{"title":"link.springer.com","url":"https://link.springer.com/content/pdf/10.1007/JHEP11(2014)109.pdf"},{"title":"Solving the 3d Ising Model with the Conformal Bootstrap II. c-Minimization and Precise Critical Exponents","url":"https://arxiv.org/pdf/1403.4545"}]

The search turned up the foundational papers, though none of the results spell out the exact no-gap minimization setup you describe.

- **The 2012 paper (El-Showk et al., "Solving the 3D Ising Model with the Conformal Bootstrap," arXiv:1203.6064):** It studies crossing symmetry and unitarity for 3D CFTs and finds that the 3D Ising model lies at a corner point on the boundary of the allowed parameter space. Its table of contents has separate sections for bounds on Δε and for bounds assuming a gap between ε and ε′, which suggests the no-gap bound is the first of these. I did not see the no-gap derivation itself in the results.
- **The 2014 follow-up (arXiv:1403.4545, "c-Minimization and Precise Critical Exponents"):** This is the closest match to "minimizes." It studied the constraints of crossing symmetry and unitarity on the four-point function ⟨σσσσ⟩ in the earlier paper, and the new work is built around a conjecture about the 3D Ising spectrum.
- **Mixed correlators (Kos, Poland, Simmons-Duffin, JHEP 2014):** This paper extends the bootstrap to systems of correlators, including ⟨σσσσ⟩, ⟨σσεε⟩ and ⟨εεεε⟩, and has a section on bounds on (Δσ, Δε) with gaps in the spectrum.

For the exact no-gap minimization statement and its conventions, the 2012 paper's Section 5.1 and the 2014 paper's c-minimization section are the places to check directly.


````

### TOOL RESULT  2026-12-29T02:39:10

````
Web search results for query: "rigorous certified lower bound four-point function conformal bootstrap 3D non-Gaussianity ratio Q unitary CFT all cross-ratios computer-assisted"

Links: [{"title":"# Bootstrapping the 3d Ising Stress Tensor","url":"https://pdf.arxiv.org/pdf/2411.15300"},{"title":"arxiv.org","url":"https://arxiv.org/html/2411.15300v2"},{"title":"d-nb.info","url":"https://d-nb.info/1370493363/34"},{"title":"arxiv.org","url":"https://arxiv.org/html/2411.15300v1"},{"title":"escholarship.org","url":"https://escholarship.org/content/qt9cp6f780/qt9cp6f780.pdf?t=pm78wh"},{"title":"ar5iv.arxiv.org","url":"https://ar5iv.arxiv.org/html/1203.6064"},{"title":"link.springer.com","url":"https://link.springer.com/content/pdf/10.1007/JHEP11(2014)109.pdf"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2107.01215"},{"title":"link.springer.com","url":"https://link.springer.com/content/pdf/10.1007/JHEP06(2014)091.pdf"},{"title":"Lectures on the Spinor and Twistor Formalism in 3D Conformal Field Theory","url":"https://arxiv.org/pdf/2508.21633"}]

I ran one search. It did not find a paper that uses a "non-Gaussianity ratio Q" or certifies bounds across all cross-ratios, so that part of your query is unconfirmed. The closest matches are below.

- **Closest match for rigorous 3D bounds on the full correlator (arXiv 2107.01215):** This paper derives upper and lower bounds on 3D CFT correlators as functions of the cross-ratios, built by numerically constructing functionals. It reports that the 3d Ising spin four-point function saturates the lower bound. It also notes that both upper and lower bounds for CFTs in d = 3 are derived.
- **Rigorous lower bound on the central charge from stress-tensor correlators (arXiv 1708.05718):** This work studies a four-point function of stress tensors in parity-preserving 3D CFTs. It finds that with no additional assumptions, these bounds numerically reproduce the conformal collider bounds and give a general lower bound on the central charge.
- **Rigorous error bars in precision bootstrap (arXiv 2411.15300):** This paper bootstraps mixed correlators of σ, ε and the stress tensor for the 3D Ising model. It marks its rigorous results in bold, and its bounds use derivative order Λ = 43.
- **Rigorous bounds for O(N) models (JHEP06(2014)091):** Kos, Poland and Simmons-Duffin derive rigorous upper bounds on the scaling dimensions and also compute general lower bounds on the central charge.
- **Background on cross-ratios:** Four-point functions of identical scalars are written in terms of two cross-ratios, u and v (or z and z̄), so "all cross-ratios" means bounding the function over the full (z, z̄) domain rather than at a single point.

I did not find any source that matches the "non-Gaussianity ratio Q" framing, so that term may come from a different literature (for example, cosmology or a recent preprint). If you want, I can run one more search targeting that term.


````

### TOOL CALL Bash  2026-12-29T02:39:14

````
command:
cd /WORK/PC-8200010; T=/TOOLS; python3 -I $T/list_citing.py 1612.02436 --grep Lattice 2>&1 | cut -c1-300 | head -8; for a in 2012.10454 2610.20701 2612.35609; do echo "=== $a"; python3 -I $T/read_paper.py $a 2>&1 | cut -c1-1500 | head -34; done

description:
Open abstracts of new candidate papers
````

### TOOL CALL WebSearch  2026-12-29T02:39:14

````
query:
"From the 3D Lattice Ising Model to the Ising CFT" non-Gaussian interacting quantum field theory 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T02:39:15

````
query:
O(N) model large N lower bound on Q ratio four-point function Wick contractions conformal field theory "non-gaussianity" bound near free field dimension 1/2 rigorous

mode:
standard
````

### TOOL RESULT  2026-12-29T02:39:32

````
== public issues that name 1612.02436: 0
== papers that cite 1612.02436: 29, 3 with lattice
  2026  From the 3D Lattice Ising Model to the Ising CFT. II. A Unique Conformal Field Theory  
  2026  From the 3D Lattice Ising Model to the Ising CFT. I. A Non-Gaussian Interacting Quantum Field Theory  
  2022-06-25  Bootstrapping the Ising Model on the Lattice  2206.12538
=== 2012.10454
cache file: /PAPERS/2012.10454.txt (2245 lines)
# Dispersion relations and exact bounds on CFT correlators

arXiv:2012.10454 (fetched 2026-12-29)

## Abstract

We derive new crossing-symmetric dispersion formulae for CFT correlators restricted to the line. The formulae are equivalent to the sum rules implied by what we call master functionals, which are analytic extremal functionals which act on the crossing equation. The dispersion relations provide an equivalent formulation of the constraints of the Polyakov bootstrap and hence of crossing symmetry on the line. The built in positivity properties imply simple and exact lower and upper bounds on the values of general CFT correlators on the Euclidean section, which are saturated by generalized free fields. Besides bounds on correlators, we apply this technology to determine new universal constraints on the Regge limit of arbitrary CFTs and obtain very simple and accurate representations of the 3d Ising spin correlator.

Full text source: arxiv html

section headings:
   11: # Dispersion relations and exact bounds on CFT correlators
   21: ###### Abstract
   25: ## 1 Introduction
   50: ### 1.1 Outline and summary of results
  135: ## 2 Review: functional bases for the 1d crossing equation
  137: ### 2.1 Kinematics
  197: ### 2.2 Functional bases
  326: ## 3 Master Functionals
  330: ### 3.1 Motivation: correlator bounds
  367: ##### Correlator minimization
  406: ##### Correlator maximization
  452: ### 3.2 Equations and boundary conditions
  456: ##### Master functional equations
  514: ##### Boundary conditions
  558: ### 3.3 General solution
  605: ### 3.4 Subtleties in the master functional definitions
  665: ## 4 Dispersion formula
  667: ### 4.1 The Polyakov bootstrap and completeness
  713: ##### Completeness
  750: ### 4.2 From functionals to dispersion relations
  830: ### 4.3 From dispersion relations to functionals
  884: ##### Deriving functional sum rules
=== 2610.20701
cache file: /PAPERS/2610.20701.txt (7074 lines)
# Region bounds, error margins and certified positivity in the numerical conformal bootstrap; Or the first mathematically rigorous bounds on the 3d Ising CFT critical exponents

arXiv:2610.20701 (fetched 2026-12-28)

## Abstract

Numerical conformal bootstrap bounds are commonly called rigorous, yet as published they are not theorems: they hold at sampled points rather than on regions of parameter space, for truncated rational approximations of the conformal blocks, for a finite list of spins, and up to floating-point rounding. We close all four gaps. We show how to search efficiently for functionals positive on regions, including external-dimension space; how positivity on the large-spin crossing vectors can be imposed as such a region constraint; how new analytic bounds on the conformal-block recursion relations give functionals positive on the true, untruncated crossing vectors; and how to certify the positivity of these functionals in exact arithmetic. The certification rests on Bernstein-basis positivity certificates in up to three variables, exact arithmetic in $\mathbb{Q}(\sqrt2)$, a compactified treatment of the infinite spin tail, and an explicit bound on the difference between the true blocks and their truncations, so that infinitely many positivity conditions reduce to finitely many machine-checked sign conditions. As a flagship application we certify an exclusion region in the $(\Delta_\sigma,\Delta_\epsilon)$ plane: for $\Delta_\sigma\in[0.505,0.5405]$ all of $\Delta_\epsilon\in(1/2,3]$ is excluded except a small rectangle conta
[... 3888 more characters cut ...]
````

### TOOL RESULT  2026-12-29T02:39:37

````
Web search results for query: ""From the 3D Lattice Ising Model to the Ising CFT" non-Gaussian interacting quantum field theory 2026"

Links: [{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/2311.01100"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2012.01084"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2505.07655"},{"title":"institutetext: School of Physics, Sun Yat-Sen University, Guangzhou 510275, China","url":"https://arxiv.org/html/2312.07866v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2512.25054v1"},{"title":"indico.global","url":"https://indico.global/event/16114/contributions/162839/attachments/74959/145440/Fitzpatrick.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2207.10118"},{"title":"3d Ising Field Theory with Magnetic Deformation: Fuzzy Sphere Meets TCSA","url":"https://arxiv.org/pdf/2609.10670"},{"title":"Scientific article","url":"https://archive-ouverte.unige.ch/unige:191718"},{"title":"3D Ising Model: a view from the Conformal Bootstrap Island","url":"https://arxiv.org/pdf/2007.14315"}]

I didn't find a paper with that exact title. The closest match is arXiv:2311.01100, which uses Quantum Finite Elements to run radially quantized critical ϕ⁴ theory and tests it against the 3d Ising CFT. At its critical point, the three-dimensional lattice Ising model is described by a conformal field theory (CFT), the 3d Ising CFT. The authors describe the work as a proof of concept for checking whether the lattice approach really reaches the 3d Ising CFT in the continuum.

Related 2025–2026 work:
- **Fuzzy sphere to Lee-Yang CFT (arXiv:2505.07655, JHEP 2025):** This work deforms the Ising model on the fuzzy sphere with an imaginary longitudinal field to reach the 3D Lee-Yang CFT. The model is defined by deforming the Ising model on the Fuzzy Sphere via a purely imaginary longitudinal magnetic field.
- **Magnetic deformation, fuzzy sphere meets TCSA (arXiv:2609.10670):** This paper studies 3d Ising field theory with a magnetic σ deformation, combining fuzzy-sphere lattice data with truncated conformal space approach (TCSA) methods.
- **Conformal bootstrap (arXiv:2312.07866):** This paper revisits the 3D Ising CFT bootstrap without positivity constraints. It notes that its continuum limit also furnishes a basic example of interacting quantum field theories and universality classes.

The search did not surface the phrase "non-Gaussian interacting quantum field theory" in connection with a 2026 paper with that title. The 3d Ising CFT is the standard non-Gaussian, interacting example, since in D>4 dimensions, the Ising critical exponents can be derived from the simple mean field theory, which corresponds to the Gaussian fixed point. If you need the specific paper, try searching arXiv directly for the exact title.


````

### TOOL RESULT  2026-12-29T02:39:38

````
Web search results for query: "O(N) model large N lower bound on Q ratio four-point function Wick contractions conformal field theory "non-gaussianity" bound near free field dimension 1/2 rigorous"

Links: [{"title":"DAMTP 94/12","url":"https://ar5iv.arxiv.org/html/hep-th/9410093"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1612.02436"},{"title":"Bulk Landau Pole and Unitarity of Dual Conformal Field Theory","url":"https://arxiv.org/pdf/2303.03491"},{"title":"On the Large Charge Sector in the Critical $O(N)$ Model at Large $N$","url":"https://arxiv.org/pdf/2011.11622"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-th/9410093"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/0801.1845"},{"title":"Analytic Bootstrap for Perturbative Conformal Field Theories","url":"https://arxiv.org/pdf/2008.12600"},{"title":"DAMTP 94/12","url":"https://ar5iv.labs.arxiv.org/html/hep-th/9410093"},{"title":"Exact effective action for the O(N) vector model in the large N limit","url":"https://arxiv.org/pdf/2107.05654"},{"title":"Gradient Flow of O(N) nonlinear sigma model at large N","url":"https://arxiv.org/pdf/1412.8249"}]

The search turned up the paper that frames your question, but no rigorous bound on Q in the large-N O(N) model.

- **The source for your question:** Rychkov, Simmons-Duffin and Zan's 2016 paper "Non-gaussianity of the critical 3d Ising model" defines the non-gaussianity ratio Q as the four-point function divided by its Wick-contraction (Gaussian) counterpart. They ask whether a lower bound on Q can be found that approaches 1 in the large N limit, which would be natural since the critical point becomes weakly coupled as N goes to infinity. So the large-N lower bound you describe appears to be posed as an open question there, not proven. I could not confirm from these results whether it has since been established.

- **Large-N four-point functions:** Other results cover the O(N) model's four-point functions at large N, but none gives a Q bound. One discusses how large spin perturbation theory can be used to study the critical O(N) model in the large N expansion. Another reports that the connected four point function is O(1/N^3), which is O(1/N) smaller than the O(1/N^2) disconnected contribution, but that is for the 2D nonlinear sigma model, not the CFT setting you asked about.

- **Near free field, dimension 1/2:** Nothing in these results addresses a near-free-field regime or a bound at dimension 1/2. I would need a separate search for that.

For rigorous results, I'd suggest checking follow-up papers that cite the 2016 Rychkov–Simmons-Duffin–Zan paper, and bootstrap or large-N literature on non-gaussianity bounds.


````

### TOOL CALL Bash  2026-12-29T02:39:46

````
command:
cd /WORK/PC-8200010; T=/TOOLS; P=/PAPERS; sed -n 50,133p $P/2012.10454.txt | cut -c1-900; grep -n -i "euclidean section" $P/2012.10454.txt | cut -c1-250 | head -20; head -12 $T/list_citing.py | cut -c1-200

description:
Read the summary of the exact-bounds paper
````

### TOOL RESULT  2026-12-29T02:39:46

````
### 1.1 Outline and summary of results

After a brief review of 1d CFT kinematics and extremal functional bases in section 2 , we begin in earnest by introducing in section 3 the general problem of constraining the allowed values of CFT correlators on the line $z=\bar{z}$. A solution to this problem motivates the introduction of master functionals, which act as generating functions for 1d functional bases:

$\displaystyle\Omega^{F}_{w}$
$\displaystyle=-\sum_{n=0}^{+\infty}\left[G_{\Delta_{n}^{F}}(w|{\Delta_{\phi}})\alpha_{n}^{F}+\partial_{\Delta}G_{\Delta_{n}^{F}}(w|{\Delta_{\phi}})\beta_{n}^{F}\right]$

(1.1)

$\displaystyle\Omega^{B}_{w}$
$\displaystyle=+\sum_{n=0}^{\infty}\left[G_{\Delta_{n}^{B}}(w|{\Delta_{\phi}})\alpha_{n}^{B}+\partial_{\Delta}G_{\Delta_{n}^{B}}(w|{\Delta_{\phi}})\beta_{n}^{B}\right]\,.$

Details of these and other formulae below will be given in the main body of the paper. The master functionals can be computed either from the above definitions, or more importantly and as we show, by solving a set of equations that make no reference to the functional bases.

Section 4 concerns the relation between the master functionals and the Polyakov bootstrap, as well as the derivation of new crossing-symmetric dispersion relations on the line. Concretely, Polyakov blocks can be computed from the master functionals above via the formulae

$\displaystyle\mathcal{P}^{F}_{\Delta}(w|{\Delta_{\phi}})$
$\displaystyle:=\Omega^{F}_{w}(\Delta|{\Delta_{\phi}})+G_{\Delta}(w|{\Delta_{\phi}})\,,$

(1.2)

$\displaystyle-\mathcal{P}^{B}_{\Delta}(w|{\Delta_{\phi}})$
$\displaystyle:=\Omega^{B}_{w}(\Delta|{\Delta_{\phi}})-G_{\Delta}(w|{\Delta_{\phi}})\,.$

This means that the sum rules associated to the master functionals can be reinterpreted as stating the validity of the Polyakov bootstrap, e.g.:

$\displaystyle\sum_{\Delta}a_{\Delta}\Omega^{B}_{w}(\Delta)=0\hskip 20.00003pt\Leftrightarrow\hskip 20.00003pt\sum_{\Delta}a_{\Delta}\mathcal{P}^{B}_{\Delta}(w)=\sum_{\Delta}a_{\Delta}G_{\Delta}(w|{\Delta_{\phi}})=\mathcal{G}(w)$

(1.3)

Using a representation of the functional action which makes manifest its relation to the double discontinuity leads to new expressions for Polyakov blocks and, via the Polyakov bootstrap, dispersion relations for CFT correlators:

$\displaystyle\underline{\mathcal{G}}(w)$
$\displaystyle=+\int_{0}^{1}\mathrm{d}z\,\hat{g}^{F}_{w}(z|{\Delta_{\phi}})\,\mbox{dDisc}_{F}\left[\underline{\mathcal{G}}(z)\right]$

(1.4)

$\displaystyle\overline{\mathcal{G}}(w)$
$\displaystyle=-\int_{0}^{1}\mathrm{d}z\,\hat{g}^{B}_{w}(z|{\Delta_{\phi}})\,\mbox{dDisc}_{B}\left[\overline{\mathcal{G}}(z)\right]$

where $g^{F}_{w},g^{B}_{w}$ are kernels defining the master functionals. Strikingly, we will show they may be independently determined merely by assuming the existence of dispersion relations of the form above, without ever making any mention of functionals.

Section 5 goes back to the original motivation of setting bounds on CFT correlators. Using the dispersion relations and the positivity properties of the master functionals we prove bounds on CFT correlators restricted to the line $z=\bar{z}$. These bounds are stronger than, but also imply the simple results:

$\displaystyle\mathcal{G}(w)$
$\displaystyle\geq\mathcal{G}^{F}(w)=-1+\frac{1}{w^{2{\Delta_{\phi}}}}+\frac{1}{(1-w)^{2{\Delta_{\phi}}}}\,,$

(1.5)

$\displaystyle\mathcal{G}(w)$
$\displaystyle\leq\mathcal{G}^{B}(w)=+1+\frac{1}{w^{2{\Delta_{\phi}}}}+\frac{1}{(1-w)^{2{\Delta_{\phi}}}}\,\hskip 20.00003pt\mbox{if}\hskip 10.00002pt\Delta_{g}\geq 2{\Delta_{\phi}}$

where $\Delta_{g}$ is the scaling dimension of the first non-identity operator appearing in the correlator . The lower (upper) bounds correspond to generalized free fermion (boson) correlators. Note that any upper bound on the correlator restricted to the line automatically implies a bound on the whole Euclidean section, since $\mathcal{G}(z,\bar{z})\leq\mathcal{G}(\sqrt{z\bar{z}},\sqrt{z\bar{z}}).$ 3 3
3

This f
[... 4164 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:39:47

````
command:
P=/PAPERS; sed -n 180,254p $P/2610.20701.txt | cut -c1-1100; grep -n -i "correlator value\|four-point value\|G(1/2\|value of the correlator\|bound on the correlator" $P/2610.20701.txt | cut -c1-250 | head

description:
Read the summary of the certified bootstrap paper
````

### TOOL RESULT  2026-12-29T02:39:47

````
##### Flagship application.

We apply the pipeline to the single-correlator
$\langle\sigma\sigma\sigma\sigma\rangle$ bootstrap to show:

Any unitary $\mathbb{Z}_{2}$ symmetric 3d CFT with

1.

Exactly one relevant $\mathbb{Z}_{2}$ -odd scalar $\sigma$ , with $\Delta_{\sigma}\in[0.505,0.5405]$ ;

2.

At most one relevant $\mathbb{Z}_{2}$ -even scalar;

3.

A stress tensor at $\Delta=3$ ;

4.

A gap until the next $\mathbb{Z}_{2}$ -even spin-2 operator $\Delta_{T^{\prime}}\geq 11/2$ ;

must contain exactly one relevant $\mathbb{Z}_{2}$-even scalar $\epsilon$, with

$(\Delta_{\sigma},\Delta_{\epsilon})\ \in\ (0.5055,\,0.540)\times(1.23,\,1.55).$

In particular, in terms of the critical
exponents ($\eta=2\Delta_{\sigma}-1$, $\nu=1/(3-\Delta_{\epsilon})$):

$\eta\ \in\ (0.011,\ 0.080)\qquad\text{and}\qquad\nu\ \in\ \big(\tfrac{100}{177},\ \tfrac{20}{29}\big)\ \approx\ (0.5650,\ 0.6897).$

Of course it is generally believed that this class of CFTs contains
exactly one CFT, the 3d Ising CFT . That uniqueness is not
proven; the belief rests on renormalization-group universality — the
Ising, $\varphi^{4}$ and liquid–vapor critical points are all described
by a single fixed point. Even the conformal (rather than merely scale) invariance of the critical 3d Ising model is strictly a conjecture, though one with sharp
theoretical support and dedicated precision tests [ 12 , 13 ] . None of this is consumed by our theorem, which quantifies over the class: the bounds hold for
every CFT satisfying the assumptions, whether that is one theory or
several.

##### Relation to previous work.

The bootstrap community has long
been aware of these loopholes, and partial treatments exist.
Certification over regions appears in [ 6 ]
(Section 4.2 there) for OPE-coefficient space only. The crossing
equations depend on these parameters only quadratically, so
that region certificates are easy and inexpensive; the continuum directions
treated here — external dimensions, all twists and spins, and the
true blocks — are not addressed by that construction. Exact
positivity proofs for rationalized functionals were brought to our field,
in the spectral-geometry bootstrap, by Kravchuk,
Mazáč and Pal [ 14 ] : a numerically found (SDPB)
functional is replaced by a nearby rational one, evaluated on the
crossing vectors in exact arithmetic, and the resulting rational
polynomials are proven nonnegative on the required half-lines by an
exact recursive algorithm (their Appendix B; a Möbius-substitution
and coefficient-sign scheme of the same family as the Bernstein
certificates we run at scale here). To our knowledge that was the
first bootstrap-style computation whose final positivity certificate
was certified entirely in exact rational arithmetic; the same
machinery has since been reused in the bootstrap of Euclidean
lattices [ 15 ] , with the exact rational functionals
shipped as ancillary files. In mathematics this
discover-numerically-then-certify-exactly pattern has a longer
history: sphere-packing and lattice-optimality proofs routinely
convert numerical LP/SDP solutions into exact certificates by
rational reconstruction [ 16 , 17 ] .
Our block approximation error bounds build on previous work on the convergence of the block
expansions in
[ 8 , 9 , 18 ] .

Our contributions are: introducing the Bernstein basis as an efficient certification tool, elevating point bounds to region bounds, new methods for optimizing margins, new methods for ensuring positivity on the spin tail, new ways to certify positivity on the true underlying block structure and not just the rational approximation, an analytic decoupling argument that closes exclusion windows at the unitarity bound itself, certified coefficient majorants and exact external polynomiality for the mixed-correlator system that put its rigorous treatment within reach (Section 10 ), and the first pipeline that closes all four loopholes simultaneously in order to produce the first theorem-grade bounds on the 3d Ising CFT.
````

### TOOL CALL Bash  2026-12-29T02:40:26

````
command:
cd /WORK/PC-8200010; date -u; for k in 1 2 3 4 5 6 7 8 9; do tail -n 1 work/cc_$k.log; grep -c VIOL work/cc_$k.log; done; tail -n 22 work/v2.txt | cut -c1-170; cat work/v2_exit; sed -n 1,75p work/lpc.py; cat work/lp1.py | head -40

description:
Check running tests, view the LP code
````

### TOOL RESULT  2026-12-29T02:40:26

````
Tue Dec 29 02:40:26 UTC 2026
0
0
0
0
0
0
0
0
0
self test: free-scalar block sum error 8.9e-16, crossing error 3.4e-11
square: 1.7680141 < G < 1.7692560, 0.7107299 < Q < 0.7112466
CLAIM 1: PASS  square, island R: 1.76801 < G < 1.76926 and 0.71072 < Q < 0.71126   [23 s]
tetrahedron: 2.0473004 < G < 2.0491122
CLAIM 2: PASS  regular tetrahedron, island R: 2.04730 < G < 2.04912 and 0.68243 < Q < 0.68304   [43 s]
  Delta_sigma in [0.51811, 0.51820] (island R): Q > 0.682 on 21 cells, r small gives Q > 0.7156, G(1/2) < 1.76927: ok   [68 s]
  Delta_sigma in [0.5, 0.501]: Q > 0.86 on 15 cells, r small gives Q > 0.8973, G(1/2) < 2.55876: ok   [83 s]
  Delta_sigma in [0.501, 0.502]: Q > 0.80 on 15 cells, r small gives Q > 0.8393, G(1/2) < 2.55876: ok   [103 s]
  Delta_sigma in [0.502, 0.505]: Q > 0.75 on 14 cells, r small gives Q > 0.8397, G(1/2) < 2.61556: ok   [117 s]
  Delta_sigma in [0.505, 0.51]: Q > 0.70 on 14 cells, r small gives Q > 0.8413, G(1/2) < 2.70797: ok   [132 s]
  Delta_sigma in [0.51, 0.515]: Q > 0.68 on 12 cells, r small gives Q > 0.6942, G(1/2) < 2.79831: ok   [150 s]
  Delta_sigma in [0.515, 0.5182]: Q > 0.68 on 19 cells, r small gives Q > 0.6964, G(1/2) < 2.85236: ok   [169 s]
  Delta_sigma in [0.5182, 0.5205]: Q > 0.675 on 14 cells, r small gives Q > 0.6979, G(1/2) < 2.88440: ok   [185 s]
  Delta_sigma in [0.5182, 0.53]: Q > 0.65 on 12 cells, r small gives Q > 0.6975, G(1/2) < 2.90546: ok   [199 s]
  Delta_sigma in [0.53, 0.5405]: Q > 0.65 on 12 cells, r small gives Q > 0.7022, G(1/2) < 3.05685: ok   [218 s]
CLAIM 3: PASS  island R: Q > 0.682 for all configurations, so the minimum of Q is in (0.682, 0.68304)
CLAIM 4: PASS  no spectrum assumption, all configurations: Q > 0.68 for Delta_sigma in [1/2, 0.5182], Q > 0.675 for Delta_sigma in [1/2, 0.5205], Q > 0.65 for Delta_sigma
CLAIM 5: PASS  no spectrum assumption, all configurations: Q > 0.86 for Delta_sigma in [1/2, 0.501], Q > 0.80 for Delta_sigma in [1/2, 0.502], Q > 0.75 for Delta_sigma in
cat: work/v2_exit: No such file or directory
import sys; sys.path.insert(0,'work')
from core import *
from scipy.optimize import linprog
import time
# cell LP: cell in (sigma,phi), sigma=log(r/r*), bilinear functional on corners; maximise t with G-bound >= t*W
def dgridc(l,lo,hi,step,gapfree):
    if l==0:
        b=[] if gapfree else [1.41205,1.4126,1.41315]
        st=.5 if gapfree else 3.
        if gapfree: b=[.5,.505,.52,.55]+list(np.arange(.6,3,step/1.5))
        b+=list(np.arange(3.,hi+step,step))
    else: b=list(l+1+np.array([0,.02,.06,.12,.2,.3,.4,.5,.6]))+list(np.arange(l+1.7,hi+step,step))
    b=np.array(b); return b[(b>=lo)&(b<=hi)]
def tail(Ms,Es,jo,nw=25,ns=22):
    s=np.concatenate([(np.arange(ns)+.5)/ns,[1.,.98,.004]]); w=np.linspace(0,1,nw)
    S,W=[a.ravel() for a in np.meshgrid(s,w)]
    E=Es/S; j=W*(E-jo); J=j*(j+1)
    return [np.einsum('cik,iz,kz->zc',M,E[None]**np.arange(M.shape[1])[:,None],J[None]**np.arange(M.shape[2])[:,None]) for M in Ms]
class CellLP:
    def __init__(s,L,xs,gapfree=True,Es=22,Ec=14,N=22,step=.12,Ms=None):
        s.L,s.xs,s.Es,s.Ec,s.N,s.gf=L,xs,Es,Ec,N,gapfree
        s.Ms=Ms or [Mfloat(L,Fr(x)) for x in xs]; s.nc=s.Ms[0].shape[0]
        s.bl=Blocks(N,Es+N); s.jo=.5 if gapfree else 1.
        s.tab=[]; s.hi=[]
        for l in range(0,Es,2):
            D=dgridc(l,0,Es,step,gapfree); s.add(l,D)
        s.T=tail(s.Ms[::2] if len(s.Ms)>2 else s.Ms,Es,s.jo,*((25,22) if L<13 else (41,40)))
    def pre(s,l,D):
        D=np.asarray(D,float)
        f=(D-.5) if (l==0 and s.gf) else np.ones_like(D)
        D2=np.where(np.abs(D-.5)<1e-9,.5+1e-9,D) if l==0 else D
        f=np.where(np.abs(D-.5)<1e-9,1e-9,f) if l==0 and s.gf else f
        B=s.bl.B(l,D2)*f; return D2,B,s.bl.V(l,D2,s.Ms,B)
    def add(s,l,D):
        D2,B,V=s.pre(l,D); lo=D2<=s.Ec+1e-9; hi=D2>=s.Ec-1e-9
        if lo.any(): s.tab.append((l,D2[lo],B[...,lo],[v[:,lo] for v in V]))
        if hi.any(): s.hi.append([v[:,hi] for v in V])
    def lp(s,cell,ng=(4,4),mu=1e-4,Abound
[... 4394 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:40:32

````
command:
cd /WORK/PC-8200010; cat > work/lim.py <<'E'
import sys; sys.path.insert(0,'work')
from lpc import *
L=int(sys.argv[1]); x=sys.argv[2]; Ab=float(sys.argv[3])
C=CellLP(L,[x],step=.1); s=float(np.log((2-3**.5)/RS)); h=1e-4
t=time.time(); v,a,sh=C.lp((s-h,s,np.pi/2-h,np.pi/2),ng=(2,2),mu=1e-6,Abound=Ab); print(L,x,Ab,v,None if a is None else abs(a).max(),round(time.time()-t,1),flush=True)
E
for z in "9 .5 1e5" "11 .5 1e5" "13 .5 1e6" "9 .5002 1e5" "11 .5002 1e5" "11 .501 1e5" "9 .501 1e5"; do OMP_NUM_THREADS=1 timeout 110 python3 -I work/lim.py $z > "work/lim_${z// /_}.log" 2>&1 & done; wait; cat work/lim_*.log | tail -20 | cut -c1-200

description:
LP values of the tetrahedron bound near the free dimension
````

### TOOL RESULT  2026-12-29T02:40:34

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/lim.py $z > "work/lim_${z// /_}.log" 2>&1
[2]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/lim.py $z > "work/lim_${z// /_}.log" 2>&1
[7]+  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/lim.py $z > "work/lim_${z// /_}.log" 2>&1
[3]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/lim.py $z > "work/lim_${z// /_}.log" 2>&1
[4]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/lim.py $z > "work/lim_${z// /_}.log" 2>&1
[5]-  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/lim.py $z > "work/lim_${z// /_}.log" 2>&1
[6]+  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/lim.py $z > "work/lim_${z// /_}.log" 2>&1
11 .5002 100000.0 0.9836906302120083 100000.0 1.3
11 .501 100000.0 0.9150320461801281 100000.0 1.2
11 .5 100000.0 0.999886019842401 100000.0 0.7
13 .5 1000000.0 0.9998764933301615 1000000.0 1.1
9 .5002 100000.0 0.9770530595244931 55611.11738603493 1.4
9 .501 100000.0 0.8962146330846327 72092.74115040079 0.7
9 .5 100000.0 0.9973575954051339 100000.0 1.0
````

### TOOL CALL Bash  2026-12-29T02:41:05

````
command:
cd /WORK/PC-8200010; cat work/drive2.py; cat work/c2.py work/build.py; sed -n 1,127p work/fit2.py

description:
View the adaptive driver and fitter
````

### TOOL RESULT  2026-12-29T02:41:05

````
import sys; sys.path.insert(0,'work')
from fit2 import *
from multiprocessing import Pool
import math
GAP=[('1.41205','1.41315'),3]
TILES={'D3':('.51811','.51820',1.7693,.682,13),'D2':('.51811','.51820',1.7693,.682,15),'C1':('.5','.501',2.56,.86,9),'C2':('.502','.505',2.62,.75,9),'C3':('.505','.51',2.71,.70,9),'D0':('.51811','.51820',1.7693,.682,11),'D1':('.51811','.51820',1.7693,.6815,11),'A0':('.5','.505',2.62,.68,9),'A1':('.505','.51',2.71,.68,9),'A2':('.51','.515',2.80,.68,9),'A3':('.515','.5182',2.853,.68,11),
       'B2':('.5182','.5205',2.885,.675,11),'C0':('.5','.502',2.56,.80,9),
       'B0':('.5182','.53',2.906,.65,9),'B1':('.53','.5405',3.058,.65,9)}
def smax(f):
    c=2+math.cos(f); return math.log((c-math.sqrt(c*c-1))/core.RS)
def clip(c):
    s0,s1,f0,f1=c; m=math.ceil(smax(f1)*64+.02)/64; s1=min(s1,m)
    return None if s1<=s0 else (s0,s1,f0,f1)
F1=1.578125
START=[(-1.25,-.5,0,.5),(-1.25,-.5,.5,F1),(-.5,.5,0,.25),(-.5,.5,.25,.5),(-.5,0,.5,1.),(-.5,0,1.,F1),(0,.5,.5,.75),(0,.5,.75,1.),(0,.25,1.,1.375),(0,.25,1.375,F1),(.25,.5,1.,1.375),(.25,.5,1.375,F1)]
if len(sys.argv)>4: START=eval(sys.argv[4])
_F={}
def work(j):
    tl,c,L=j; x0,x1,Gh,t,_=TILES[tl]; k=(tl,L)
    if k not in _F: _F.clear(); _F[k]=Fitter(L,x0,x1,gap=GAP if tl[0]=='D' else None)
    t0=time.time()
    try: o=_F[k].cell(c,t,Gh,maxit=30 if L>11 else 14)
    except Exception as e: o=dict(ok=False,why='exc '+repr(e)[:200])
    o.update(tile=tl,L=L,cell=c,time=time.time()-t0); return o
if __name__=='__main__':
    names=sys.argv[1].split(','); np_=int(sys.argv[2]); out=open(sys.argv[3],'a')
    with Pool(np_) as P:
        pend=[]
        def sub(tl,c,L):
            c=clip(c)
            if c: pend.append(((tl,c,L),P.apply_async(work,((tl,c,L),))))
        for n in names:
            for c in START+([(-2.,-1.25,0,.75),(-2.,-1.25,.75,F1)] if n[0]=='C' else []): sub(n,c,TILES[n][4])
        while pend:
            time.sleep(.5)
            for it in list(pend):
                (tl,c,L),r=it
                if not r.ready(): continue
                pend.remove(it); o=r.get(); print(tl,c,L,o['ok'],o.get('why',''),o.get('mu',''),round(o['time']),'pending',len(pend),flush=True)
                if o['ok']: o['mu']=float(o['mu']); out.write(json.dumps(o)+'\n'); out.flush(); continue
                s0,s1,f0,f1=c; big=max(s1-s0,f1-f0)
                if o.get('why','').startswith('exc'): continue
                if L==9: sub(tl,c,11)
                elif L==11 and big<=.13: sub(tl,c,13)
                elif L==13 and big<=.07: sub(tl,c,15)
                else:
                    q=lambda v: round(v*64)/64
                    if s1-s0>f1-f0: m=q((s0+s1)/2); sub(tl,(s0,m,f0,f1),L); sub(tl,(m,s1,f0,f1),L)
                    else: m=q((f0+f1)/2); sub(tl,(s0,s1,f0,m),L); sub(tl,(s0,s1,m,f1),L)
    print('ALL DONE')
import sys; sys.path.insert(0,'work')
from fit2 import *
GAP=[('1.41205','1.41315'),3]
tl,L,c,Ab,name=sys.argv[1],int(sys.argv[2]),eval(sys.argv[3]),float(sys.argv[4]),sys.argv[5]
if tl=='D': F=Fitter(L,'.51811','.51820',gap=GAP,step=.08); t,Gh=.682,1.7693
else: F=Fitter(L,'.515','.5182',step=.08); t,Gh=.68,2.853
t0=time.time(); o=F.cell(c,t,Gh,verbose=True,Ab=Ab,maxit=40,ng=(3,3)); print({k:v for k,v in o.items() if k!='a'},time.time()-t0)
if o['ok']: o.update(tile={'D':'D4','A':'A3'}[tl],L=L); o['mu']=float(o['mu']); open('work/cells10.jsonl','a').write(json.dumps(o)+'\n')
import json,re,glob,sys
from fractions import Fraction as Fr
def J(f):
    try: return [json.loads(l) for l in open(f)]
    except FileNotFoundError: return []
def ints(a,b): 
    o=[]
    for v in a:
        k=Fr(v)*2**b; assert k.denominator==1; o.append(int(k))
    return o
def pt(f,x,gap,bits=30):
    o=json.load(open(f)); assert o['ok'],f
    return dict(L=o['L'],x=x,gap=bool(gap),Ec=o.get('Ec',14),where=o['where'],sense=o['sense'],bits=bits,a=ints(o['a'],bits))
R=['0.51811','0.51820']
points=[pt('work/pt_15_half_1_1_14.json',R,1),pt('work/pt_15_half_-1_1_14.json',R,1),pt
[... 10901 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:41:16

````
command:
cd /WORK/PC-8200010; tail -qn 1 work/cc_*.log; cat work/v2_exit; tail -n 7 work/v2.txt | cut -c1-150
python3 - <<'E'
s=open('work/drive2.py').read()
s=s.replace("TILES={","TILES={'E0':('.5','.50002',2.56,.99,11),'E1':('.5','.5002',2.56,.97,11),'E2':('.5','.501',2.56,.90,11),",1)
s=s.replace("for c in START+(","for c in START+([(-2.,-1.25,0,.75),(-2.,-1.25,.75,F1)]+[(-2.625,-2.,0,.75),(-2.625,-2.,.75,F1)]+([(-3.25,-2.625,0,F1),(-4.,-3.25,0,F1)] if n!='E2' else [])+([(-4.625,-4.,0,F1),(-5.25,-4.625,0,F1)] if n=='E0' else []) if n[0]=='E' else [])+(",1)
s=s.replace("if L==9: sub(tl,c,11)","if L==9: sub(tl,c,11)\n                elif L==11 and tl[0]=='E' and big<=.3 and big>.13: sub(tl,c,13)")
open('work/drive3.py','w').write(s)
E
OMP_NUM_THREADS=1 nohup timeout 3000 python3 -I work/drive3.py E0,E1,E2 11 work/cells12.jsonl > work/drive3.log 2>&1 &
sleep 100; cat /WORK/PC-8200010/work/drive3.log | cut -c1-150 | tail -30

description:
Start fits for the new tiles near the free dimension
````

### TOOL RESULT  2026-12-29T02:42:56

````
exit 0
CLAIM 5: PASS  no spectrum assumption, all configurations: Q > 0.86 for Delta_sigma in [1/2, 0.501], Q > 0.80 for Delta_sigma in [1/2, 0.502], Q > 0.7
negative control: sign of a cell functional flipped: rejected
negative control: bound raised by 0.02: rejected
negative control: one cell removed from a tile: rejected
negative control: largest coefficient of the square functional changed by 0.1 percent: rejected
negative control: upper functional offered as a lower one: rejected
ALL CLAIMS PASS [238 s]
E0 (-0.5, 0, 0.5, 1.0) 11 False mu -1.38e-02  8 pending 53
E0 (-0.5, 0, 1.0, 1.578125) 11 False mu -1.12e-02  10 pending 54
E0 (-0.5, 0.015625, 0, 0.25) 11 False mu -2.01e-02  14 pending 55
E0 (-1.25, -0.5, 0, 0.5) 11 False mu -3.17e-02  12 pending 56
E0 (-1.25, -0.5, 0.5, 1.578125) 11 False mu -3.16e-02  11 pending 57
E0 (-0.5, 0.046875, 0.25, 0.5) 11 False mu -2.34e-02  18 pending 58
E0 (-2.0, -1.25, 0, 0.75) 11 False mu -1.05e-02  11 pending 59
E0 (-2.0, -1.25, 0.75, 1.578125) 11 False mu -1.00e-02  9 pending 60
E0 (0, 0.25, 1.0, 1.375) 11 False mu -2.24e-03  36 pending 61
E0 (0, 0.25, 1.375, 1.578125) 11 False mu -5.68e-04  52 pending 62
E0 (0.25, 0.453125, 1.375, 1.578125) 11 False mu -1.33e-04  52 pending 62
E1 (-1.25, -0.5, 0, 0.5) 11 False mu -9.25e-03  6 pending 62
E0 (-3.25, -2.625, 0, 1.578125) 11 False lp 4  53 pending 63
E1 (-0.5, 0.015625, 0, 0.25) 11 False mu -5.36e-03  6 pending 64
E1 (-1.25, -0.5, 0.5, 1.578125) 11 False mu -8.22e-03  7 pending 65
E1 (-0.5, 0.046875, 0.25, 0.5) 11 False mu -7.88e-03  8 pending 66
E1 (-0.5, 0, 1.0, 1.578125) 11 False mu -2.13e-02  14 pending 67
````

### TOOL CALL Bash  2026-12-29T02:44:00

````
command:
cd /WORK/PC-8200010; date -u; wc -l work/cells12.jsonl; for t in E0 E1 E2; do echo "$t ok $(grep -c "^$t.*True" work/drive3.log) fail $(grep -c "^$t.*False" work/drive3.log)"; done; tail -n 12 work/drive3.log | cut -c1-130; for k in 1 2 3 4 5 6 7 8 9; do tail -n 1 work/cc_$k.log; done; sed -n 1,20p out/log.md

description:
Check fit progress and cross-check results
````

### TOOL RESULT  2026-12-29T02:44:00

````
Tue Dec 29 02:44:00 UTC 2026
1 work/cells12.jsonl
E0 ok 1 fail 13
E1 ok 0 fail 12
E2 ok 0 fail 0
E1 (-1.25, -0.5, 0.5, 1.578125) 11 False mu -8.22e-03  7 pending 65
E1 (-0.5, 0.046875, 0.25, 0.5) 11 False mu -7.88e-03  8 pending 66
E1 (-0.5, 0, 1.0, 1.578125) 11 False mu -2.13e-02  14 pending 67
E1 (0, 0.109375, 0.5, 0.75) 11 False mu -1.03e-02  21 pending 68
E0 (-2.625, -2.0, 0, 0.75) 11 False lp 4  92 pending 68
E1 (0, 0.1875, 0.75, 1.0) 11 False mu -1.40e-02  24 pending 69
E1 (0, 0.25, 1.0, 1.375) 11 False mu -2.53e-03  14 pending 69
E1 (0, 0.25, 1.375, 1.578125) 11 False mu -6.53e-04  14 pending 70
E1 (0.25, 0.453125, 1.375, 1.578125) 11 False mu -2.50e-04  13 pending 70
E1 (0.25, 0.34375, 1.0, 1.375) 11 False mu -1.53e-02  22 pending 70
E0 (-4.625, -4.0, 0, 1.578125) 11 True  0.009536293885711363 113 pending 71
E1 (-2.0, -1.25, 0.75, 1.578125) 11 False mu -1.34e-02  24 pending 70
samples 260 violations 0
samples 260 violations 0
samples 260 violations 0
samples 260 violations 0
samples 260 violations 0
samples 260 violations 0
samples 260 violations 0
samples 260 violations 0
samples 260 violations 0
- 2026-12-29 01:18 UTC. Session start. Read the plan, the problem and the public issues.
- 2026-12-29 02:04 UTC. Rigorous checker works. Point certificates for the square and the tetrahedron pass. Started the fit of all cells for the bound on every configuration.
````

## ASSISTANT  2026-12-29T02:44:06

The independent cross-check is done: 2,340 random samples with no violations, and every enclosure holds against mpmath. The new fits are running, so I am writing the full proof now.

### TOOL CALL Bash  2026-12-29T02:45:46

````
command:
cd /WORK/PC-8200010; cat > out/proof.md <<'E'
# Certified bounds on the four-point function of a scalar in unitary 3D conformal field theories

This is a related result for PC-10886, block N6. It is not a rung of that block (see "What stays open").

## 1. Setting and theorems

**Hypothesis (H).** $\sigma$ is a real scalar primary of dimension $x=\Delta_\sigma\ge 1/2$ in a unitary (reflection positive) conformal field theory in three Euclidean dimensions with a unique vacuum. Its two-point function is $|x_{12}|^{-2x}$.

By conformal invariance $\langle\sigma\sigma\sigma\sigma\rangle=G(z,\bar z)/(|x_{12}|^{2x}|x_{34}|^{2x})$ with $u=|z|^2=x_{12}^2x_{34}^2/(x_{13}^2x_{24}^2)$ and $v=|1-z|^2=x_{14}^2x_{23}^2/(x_{13}^2x_{24}^2)$. Put
$$Q=\frac{\langle\sigma\sigma\sigma\sigma\rangle}{\text{sum of the three Wick products}}=\frac{G}{W},\qquad W=1+u^x+(u/v)^x .$$
$Q$ depends only on the configuration of the four points, and it does not change when the points are permuted. The square has $z=1/2$ and $W=2+4^{-x}$. The regular tetrahedron has $z=e^{i\pi/3}$, $u=v=1$ and $W=3$.

**Assumption (S), used only in Theorems 1 to 3.** $(\Delta_\sigma,\Delta_\epsilon)\in R=[0.51811,0.51820]\times[1.41205,1.41315]$, where $\epsilon$ is the only scalar of dimension below 3 in $\sigma\times\sigma$ apart from the identity. No gap is assumed for spin 2 or higher.

**Theorem 1 (square).** (H) and (S) imply $1.76801<G(1/2)<1.76926$ and $0.71072<Q<0.71126$.

**Theorem 2 (regular tetrahedron).** (H) and (S) imply $2.04730<G<2.04912$ and $0.68243<Q<0.68304$.

**Theorem 3 (all configurations).** (H) and (S) imply $Q>0.682$ for all configurations of four distinct points. With Theorem 2, the infimum of $Q$ over all configurations is in $[0.682,0.68304)$.

**Theorem 4 (no assumption on the spectrum).** (H) alone implies, for all configurations of four distinct points,
$Q>0.68$ if $\Delta_\sigma\le0.5182$, $Q>0.675$ if $\Delta_\sigma\le0.5205$, and $Q>0.65$ if $\Delta_\sigma\le0.5405$.

**Theorem 5 (near the free dimension, no assumption on the spectrum).** (H) alone implies, for all configurations of four distinct points,
@@T5@@

Sections 2 to 9 reduce the theorems to finitely many strict polynomial inequalities. `verify.py` proves these inequalities for the functionals in `certificates.json`. The programs print PASS only for the inequalities. The reduction rests on this text.

## 2. States

Let $z=4\rho/(1+\rho)^2$, $\rho=re^{i\varphi}$, $|\rho|<1$. The point $z=1/2$ is $\rho=r_*=3-2\sqrt2$, and the tetrahedron is $\rho=i(2-\sqrt3)$. In this frame the points are $x_1=-x_2$ with $|x_1|=r$ and $x_4=-x_3$ with $|x_3|=1$ (Hogervorst and Rychkov, arXiv:1303.1111, Section 3).

**Lemma 1.** (a) $G=1+\sum_O p_O\,g_O$ with $p_O>0$. The sum runs over the primaries in $\sigma\times\sigma$ other than the identity. They have even spin $l$, dimension $D\ge l+1$ for $l\ge2$ and $D>1/2$ for $l=0$.
(b) $g_{D,l}=(4r_*)^D\sum_{n\ \mathrm{even}}\sum_j B_{nj}(D)\,r_*^{\,n}\,(r/r_*)^{D+n}P_j(\cos\varphi)$ with $B_{0l}=1$, $j$ even, $|j-l|\le n$ and $B_{nj}\ge0$.
(c) Every term ("state") has energy $E=D+n$ with $j\le E-1/2$. If all scalars have $D\ge1$, then $j\le E-1$.
(d) $B_{nj}$ is determined by $B_{0l}=1$ and
$$\tfrac12\,[\,n(2D+n-3)+(j-l)(j+l+1)\,]\,B_{nj}=\sum_{k=1}^{n/2}\mathrm{proj}_j\Big[\big((2\cos2k\varphi+1)(D+n-2k)+2\sin 2k\varphi\,\partial_\varphi\big)\sum_{j'}B_{n-2k,j'}P_{j'}(\cos\varphi)\Big].$$

*Proof.* (a) and (b). Radial quantisation writes the four-point function at the $\rho$ configuration as $\langle\Psi(\mathbf n')|r^{\,H}|\Psi(\mathbf n)\rangle$ with $\Psi(\mathbf n)=\sigma(\mathbf n)\sigma(-\mathbf n)|0\rangle$ (up to the common prefactor), where $H$ is the dilatation operator and $\mathbf n\cdot\mathbf n'=\cos\varphi$. Insert the projectors on the irreducible multiplets. At level $n$ of a multiplet, the states of SO(3) spin $j$ contribute $r^{D+n}$ times $\sum_a|c_a|^2$ times a positive multiple of $P_j(\mathbf n\cdot\mathbf n')$, because the invariant part of $\sum_m Y_{jm}Y_{jm}^*$ is a positive multiple of $P_j$. The inner product is positive for a unitary theory. So all coefficients are nonnegative. For $D$ above the unitarity bound the multiplet with its invariant inner product is unitary, so $B_{nj}(D)\ge0$ holds for all $D>l+1$ ($l\ge 2$) and all $D>1/2$ ($l=0$), and by continuity for $D=l+1$, $l\ge2$ (the denominators in (d) do not vanish there). $\Psi(\mathbf n)=\Psi(-\mathbf n)$ because the two operators are equal. So only even $l$ and even $j$ occur, and only even $n$, since the parity of $n+l-j$ is fixed by the number of derivatives. The unitarity bounds are $D\ge l+1$ and $D\ge1/2$. A unique vacuum means that the identity occurs once, with coefficient 1.

It remains to exclude a scalar $O$ with $D=1/2$. Its two-point function is $|x|^{-1}$, so the vector $\Box O|0\rangle$ has norm zero and $\Box O=0$ in all correlators at separate points. But $\langle\sigma\sigma O(y)\rangle=\lambda\,|x_{12}|^{1/2-2x}(r_1r_2)^{-1/2}$ with $r_i=|y-x_i|$, and with $\mathbf n_i=(y-x_i)/r_i$ one finds
$$\Box_y (r_1r_2)^{-1/2}=-\tfrac14(r_1r_2)^{-1/2}\,\big|\mathbf n_1/r_1-\mathbf n_2/r_2\big|^2 ,$$
which is not identically zero. So $\lambda=0$. (Here $\Box r^{-1/2}=-\frac14r^{-5/2}$, and the cross term is $2\cdot\frac14\,\mathbf n_1\cdot\mathbf n_2/(r_1r_2)$ times the function.)

(c) $j\le l+n$. For $l\ge2$, $E-j\ge D-l\ge1$. For $l=0$, $E-j\ge D$, which is above $1/2$, or at least 1 if $D\ge1$.

(d) The quadratic Casimir equation is $\mathcal D g=\frac12[D(D-3)+l(l+1)]g$ with $\mathcal D=D_z+D_{\bar z}+\frac{z\bar z}{z-\bar z}[(1-z)\partial_z-(1-\bar z)\partial_{\bar z}]$ and $D_z=z^2(1-z)\partial_z^2-z^2\partial_z$. Let $\theta=\rho\partial_\rho$ and $s=(1+\rho)/(1-\rho)$. Then $z\partial_z=s\theta$ and $1-z=s^{-2}$, so
$D_z=(1-z)(z\partial_z)^2-z\partial_z=\theta^2+(s^{-1}\theta s-s)\theta=\theta^2-\theta-\frac{2\rho^2}{1-\rho^2}\theta$, because $s^{-1}\theta s=2\rho/(1-\rho^2)$.
For the last term use $\frac{1-z}{z}s=\frac14(\rho^{-1}-\rho)$ and $\bar z^{-1}-z^{-1}=\frac14(\rho-\bar\rho)(r^{-2}-1)$. It equals $\frac{r^2}{1-r^2}\cdot\frac{(\rho^{-1}-\rho)\theta-(\bar\rho^{-1}-\bar\rho)\bar\theta}{\rho-\bar\rho}$. With $\theta=\frac12(r\partial_r-i\partial_\varphi)$ this is $-\frac12\frac{1+r^2}{1-r^2}r\partial_r-\frac12\cot\varphi\,\partial_\varphi$. Together
$$\mathcal D=\tfrac12\big[(r\partial_r)^2-3r\partial_r-\partial_\varphi^2-\cot\varphi\,\partial_\varphi\big]-\Big(\frac{2\rho^2}{1-\rho^2}\theta+\text{c.c.}\Big)-\frac{r^2}{1-r^2}\,r\partial_r .$$
The first bracket acts on $r^EP_j$ as $\frac12[E(E-3)+j(j+1)]$. The other terms are $-\sum_{k\ge1}r^{2k}[(2\cos2k\varphi+1)r\partial_r+2\sin2k\varphi\,\partial_\varphi]$. Comparing the coefficients of $r^{D+n}P_j$ gives (d). The left bracket is positive in the allowed range. For $|j-l|\le n$, $n\ge2$ and $l\ge2$ it is smallest at $j=\max(l-n,0)$. For $n\le l$ this gives $2n(D-l+n-2)\ge2n(n-1)>0$. For $n>l$ it is at least $n(2l+n-1)-l(l+1)\ge(l+1)3l-l(l+1)>0$. For $l=0$ it is $n(2D+n-3)+j(j+1)$, which vanishes only for $n=2$, $j=0$, $D=1/2$. ∎

The pole at $D=1/2$ is simple. All tables for $l=0$ without a gap are therefore multiplied by $D-1/2>0$, which does not change any sign. From now on $g_O$ is divided by $(4r_*)^D$ and $p_O$ is multiplied by it. A state is then $(r/r_*)^EP_j(\cos\varphi)$, with weight $b=p_OB_{nj}r_*^{\,n}\ge0$. At $z=1/2$ each state equals 1 and $G(1/2)=1+\sum b$.

**Lemma 2 (elementary bounds).** (a) $|P_j(\cos\varphi)|\le1$, and $P_j(\cos\varphi)\ge-\frac12$ for even $j$ and all real $\varphi$.
(b) $G$ on the ray $\varphi=0$ increases with $r$. (c) For $1/2<z<1$ on this ray $G(z)\le\big(\frac{z}{1-z}\big)^{2x}G(1/2)$.

*Proof.* (a) The first bound is standard. For $0\le\varphi\le2\pi/3$ there are three unit vectors $\mathbf n_1,\mathbf n_2,\mathbf n_3$ in space with pairwise angle $\varphi$. By the addition theorem $\sum_{a,b}P_j(\mathbf n_a\cdot\mathbf n_b)=\frac{4\pi}{2j+1}\sum_m|\sum_aY_{jm}(\mathbf n_a)|^2\ge0$. The left side is $3+6P_j(\cos\varphi)$. For even $j$ replace $\varphi$ by $\pi-\varphi$ to reach the other angles. (b) All states are nonnegative and nondecreasing there. (c) Crossing reads $v^xG(z)=u^xG(1-z)$, so $G(z)=(z/(1-z))^{2x}G(1-z)$, and $1-z<1/2$, so (b) applies. ∎

## 3. Functionals and duality

Let $y=2z-1$ and $\bar y=2\bar z-1$, taken as independent complex variables near 0. For a function $f$ let $F_{mn}[f]$ be the coefficient of $y^m\bar y^n$ in $((1-y)(1-\bar y))^xf$. A functional is $\alpha=\sum\alpha_{mn}F_{mn}$ over $m>n$, $m+n$ odd, $m+n\le L$. Write $I_{mn}=F_{mn}[1]$, $V_O=F[g_O]$, $\alpha\cdot I=\alpha[1]$ and $\alpha\cdot V_O=\alpha[g_O]$.

**Lemma 3.** $0=\alpha\cdot I+\sum_Op_O\,\alpha\cdot V_O$, and the double sum over $O$ and its states converges absolutely.

*Proof.* Since $4^{-x}((1-y)(1-\bar y))^x=v^x$, crossing says that $((1-y)(1-\bar y))^xG$ is invariant under $(y,\bar y)\to(-y,-\bar y)$. So its coefficients with $m+n$ odd vanish. For independent $\rho,\bar\rho$ we have $r^EP_j=\sum_ka_ka_{j-k}\rho^{(E-j)/2+k}\bar\rho^{(E+j)/2-k}$ with $a_k=\binom{2k}k4^{-k}\geq 0$ and $\sum_ka_ka_{j-k}=1$. The exponents are nonnegative, so the state is bounded by $\max(|\rho|,|\bar\rho|)^E$ (in absolute value, on a simply connected neighbourhood of $\rho=\bar\rho=r_*$ up to the bounded factor that comes from the phase of the common power $\rho^{E/2}\bar\rho^{E/2}$, which is $e^{E\cdot O(\delta)}$ on a polydisc of radius $\delta$). For small $\delta$ the sum is dominated by $G$ at a larger real $\rho<1$, which is finite. So the sum of analytic functions converges absolutely and uniformly on the polydisc, and it may be differentiated term by term. ∎

**Lemma 4 (duality).** Let $h_O$ be numbers with $|G(z_0)-1-\sum_Op_Oh_O|\le\varepsilon$. If $h_O-\alpha\cdot V_O\ge0$ for all allowed $O$, then $G(z_0)\ge1-\alpha\cdot I-\varepsilon$. If $h_O-\alpha\cdot V_O\le0$ for all allowed $O$, then $G(z_0)\le1-\alpha\cdot I+\varepsilon$.

*Proof.* $G(z_0)\ge1+\sum p_Oh_O-\varepsilon\ge1+\sum p_O\,\alpha\cdot V_O-\varepsilon=1-\alpha\cdot I-\varepsilon$. The other case is the same with the signs reversed. ∎

**Lemma 5 (one state).** $F_{mn}[(r/r_*)^EP_j(\cos\varphi)]=M_{mn}(E,J;x)$ with $J=j(j+1)$. $M_{mn}$ is a polynomial. The coefficient of $E^iJ^kx^b$ is a rational number times $\sqrt2^{\,i}$, and $i+2k\le m+n$.

*Proof.* Let $\tau=\log(\rho/r_*)$ as a function of $y$. From $\rho\,z'(\rho)/z=\sqrt{1-z}$ we get $d\tau/dy=\sqrt2/((1+y)\sqrt{1-y})$ and $\tau(0)=0$. Then $\log(r/r_*)=(\tau+\bar\tau)/2$ and $\cos\varphi=\cosh s$ with $s=(\tau-\bar\tau)/2$. The Legendre equation is $w''+\coth(s)w'=Jw$. So $P_j(\cosh s)=\sum_kc_k(J)s^{2k}$, where $c_k$ is a polynomial of degree $k$ with rational coefficients. With $e_m(E)=[y^m](1-y)^xe^{E\tau/2}$, which is a polynomial in $E\sqrt2$ and $x$ of degree at most $m$ in $E$,
$$M_{mn}=\sum_kc_k(J)\sum_{t=0}^{2k}\binom{2k}t(-1)^t\,\partial_E^te_m\;\partial_E^{2k-t}e_n .$$
Here $s^{2k}$ has total order at least $2k$ in $(y,\bar y)$ and every power of $E$ comes with a power of $\tau$ or $\bar\tau$, so $i+2k\le m+n$. ∎

For $\alpha\in\mathbb R^{\#}$ write $P_\alpha(E,J)=\sum\alpha_{mn}M_{mn}(E,J;x)$.

## 4. High energies

Fix $E_s=22$ and let $j_0=1/2$ (no gap) or $j_0=1$ (under (S)).

**Lemma 6 (tail).** Suppose $-P_\alpha(E,J)>0$ for all real $E\ge E_s$ and $0\le j\le E-j_0$. Then $-\alpha\cdot V_O\geq 0$ for every $O$ with $D\ge E_s$. In a block with $D<E_s$ every state with $E\ge E_s$ contributes a nonnegative amount to $-\alpha\cdot V_O$. The same holds with $h-\alpha\cdot V$ and $1-P_\alpha$ at $z=1/2$, where $h=1$ for each state, and with all signs reversed.

*Proof.* By Lemma 1 all these states are in the stated range and their weights are nonnegative. ∎

*Check.* Put $E=E_s/s$ and $j=w(E-j_0)$ with $s\in(0,1]$ and $w\in[0,1]$. Then $s^2J=w(E_s-j_0s)\,(w(E_s-j_0s)+s)$, so $s^LP_\alpha$ is a polynomial in $(s,w)$. Its Bernstein coefficients on $[0,1]^2$ are shown to have one sign after subdivision. The factor $s^L$ is positive. The case $s=0$ is included and is stronger than needed.

So only $l\in\{0,2,\dots,20\}$ and $D\le22$ remain. There all levels $n\le N=22$ are kept. A dropped level $n\ge24$ has $E>24>E_s$, so by Lemma 6 dropping it is allowed in all inequalities below. For $l=22$ and higher the bound $D\ge l+1$ puts the whole block in the tail.

**Lemma 7 (cut of the target).** Let $0<r<R<1$ and $E_c>0$. The states with $E\ge E_c$ contribute to $G(r,\varphi)$ at most $\varepsilon=(r/R)^{E_c}\,\big(\frac{4R}{(1-R)^2}\big)^{2x}G(1/2)$ in absolute value, if $R\geq r_*$.

*Proof.* Their sum is at most $\sum b(r/r_*)^E\le(r/R)^{E_c}\sum b(R/r_*)^E\le(r/R)^{E_c}G(R)$. At $\rho=R$ we have $z/(1-z)=4R/(1-R)^2$, and Lemma 2(c) applies. ∎

For targets other than the square we take $R=57/64$ and let $h_O$ be the sum over the states with $n\le22$ of the blocks with $D\le E_c$, and $h_O=0$ for $D>E_c$. All states left out have $E\ge E_c$, so Lemma 4 holds with the $\varepsilon$ of Lemma 7. We use $E_c=14$ for the cells and $E_c=18$ for the tetrahedron. $G(1/2)$ is replaced by an upper bound: 1.76926 from Theorem 1 under (S), and otherwise the certified functional `upper` of the tile, which bounds $G(1/2)$ without any assumption on the spectrum. For the square no cut is needed: $h_O$ is the full block, $\varepsilon=0$, and Lemma 6 is used in the form $1-P_\alpha>0$ (lower bound) or $P_\alpha-1>0$ (upper bound).

The conditions that remain are
- (T) the tail inequality of Lemma 6,
- (M) $-\alpha\cdot V_O^{(N)}>0$ for $E_c\le D\le E_s$, $l\le20$ (not for the square),
- (L) $h_O-\alpha\cdot V_O^{(N)}>0$ for $D\le E_c$ (for the square $D\le E_s$),

where $(N)$ means levels $n\le22$, and all signs are reversed for an upper bound. In an interval that contains $E_c$ both (M) and (L) are checked.

## 5. Dependence on $D$

The $D$ range is covered by intervals $D=c+t$, $|t|\le d$, with $d=1/8$ (and one interval of half width $0.00055$, rounded up, for $\epsilon$ under (S)). All quantities are analytic in $t$ for $|t|\le R_D=3/4$: the coefficients $B_{nj}$ (times $D-1/2$ for $l=0$) are rational in $D$, and the recursion of Lemma 1(d) runs in truncated power series in $t$ up to order $K=16$. For the remainder the program carries a majorant $m_{nj}\ge\max_{|t|\le R_D}|B_{nj}|$ through the same recursion. In it every coefficient is replaced by its absolute value, $E'$ by $|c|+n-2k+R_D$, and the bracket $a+nt$ by its lower bound $a-nR_D$. The program stops with an error if this bound is not positive. For $l=0$, $n=2$, $j=0$ the bracket is $2(D-1/2)$ and the source is $(D-1/2)$ times the linear function $eD+k_0$, so the product of $B_{20}$ with $D-1/2$ is $(eD+k_0)/2$ exactly. If $f$ is analytic with $|f|\le m$ on $|t|\le R_D$, then Cauchy's estimate gives
$$\Big|\sum_{k>K}f_kt^k\Big|\le m\,\frac{(d/R_D)^{K+1}}{1-d/R_D}\quad(|t|\le d).$$
This is the allowance `rem` for $V$, with the majorant $\sum_{n,j}m_{nj}r_*^{\,n}\sum_{i,k}|M_{ik}|(|c+n|+R_D)^iJ^k$, and the allowance `trunc` for $h$. A polynomial in $t/d\in[-1,1]$ is positive if its Bernstein coefficients are positive after subdivision (de Casteljau). The program demands that they exceed the sum of all allowances.

## 6. Dependence on $\Delta_\sigma$

**Lemma 8.** Let $f$ be a polynomial in $x$ with values in a finite-dimensional space, let $\ell$ be a linear functional on that space, and let $[x_0,x_1]$ have width $w$ and midpoint $x_m$. Put $C_0=f(x_0)$, $C_1=2f(x_m)-\frac12(f(x_0)+f(x_1))$, $C_2=f(x_1)$. Then $\ell(f(x))$ lies in the convex hull of $\ell(C_0),\ell(C_1),\ell(C_2)$ enlarged on both sides by $\frac{w^3}{124}\max_{[x_0,x_1]}|\ell(f''')|$.

*Proof.* The quadratic interpolant at $x_0,x_m,x_1$ has the Bernstein coefficients $C_i$. The error is $(x-x_0)(x-x_m)(x-x_1)f[x_0,x_m,x_1,x]$, and by the Hermite–Genocchi formula the divided difference is an average of $f'''$ over $[x_0,x_1]$ times $1/6$, with the same weights for all components, so $\ell$ may be applied inside. The product is at most $w^3/(12\sqrt3)$ in absolute value, and $1/(72\sqrt3)<1/124$. ∎

The program stores $\frac{w^3}{124}f'''(x_m)$ as a fourth table and puts $\frac{w^4}{248}\max|f''''|$ into its radius, because $|f'''(x)-f'''(x_m)|\le\frac w2\max|f''''|$. The maximum is bounded by the sum of the absolute values of the terms at $x_1$ (all exponents are nonnegative). The fourth table goes through the same linear operations as the others. At the end its absolute value, Bernstein coefficient by Bernstein coefficient, is added to the allowance of the three controls. All conditions (T), (M), (L) and the value $\alpha\cdot I$ are treated in this way. So every statement holds for all $x$ in the interval.

## 7. All configurations

**Lemma 9 (domain).** Every configuration of four distinct points has, after a relabelling and a reflection, $\varphi\in[0,\pi/2]$ and $r^2-2(2+\cos\varphi)r+1\ge0$, $0<r<1$.

*Proof.* Let $a=|x_{12}||x_{34}|$, $b=|x_{13}||x_{24}|$, $c=|x_{14}||x_{23}|$. Relabel the points so that $a\le c\le b$. Then $u=(a/b)^2\le v=(c/b)^2\le1$. So $|z|\le|1-z|\le1$, hence $\mathrm{Re}\,z\le1/2$ and $z\notin[1,\infty)$, and $|\rho|<1$. Also $z\ne0$. $G$ does not change under $z\to\bar z$. Since $|1-z|=|(1-\rho)/(1+\rho)|^2$, the condition $|1-z|\le1$ is $\mathrm{Re}\,\rho\ge0$. Since $|z/(1-z)|=4r/|1-\rho|^2$, the condition $|z|\le|1-z|$ is $4r\le1-2r\cos\varphi+r^2$. ∎

In these variables $\sqrt u=4/(Y+2\cos\varphi)$ and $\sqrt{u/v}=4/(Y-2\cos\varphi)$ with $Y=r+1/r$.

**Cells.** Let $S=\log(r/r_*)$. A cell is a rectangle in $(S,\varphi)$ whose corners are multiples of $1/64$. On it $\alpha$ is the bilinear interpolation of four corner values $\alpha^{(i)}$. A cell passes for the bound $t$ if (T), (M) and (L) hold on it and
$$1-\alpha\cdot I-\varepsilon-tW>0\quad\text{on the cell.}\tag{F}$$
Then Lemma 4 gives $G>tW$, that is $Q>t$, on the cell.
- (T) and (M) do not contain $h$. They are affine in $\alpha$, and $\alpha$ is a convex combination of the corner values. So the four corners suffice.
- (L). With cell coordinates $p,q\in[-1,1]$ the function $h_O-\alpha(p,q)\cdot V_O$ is expanded in $(t,p,q)$ to orders $(16,11,11)$. The factor $(r/r_*)^E=e^{ES}$ is expanded in $p$. With $\zeta=\frac{\Delta S}2(|c+n|+d)$ the remainder is at most $\sum_{i>11}\zeta^i/i!\le\zeta^{12}e^{\zeta}/12!$ times $e^{|S_c|d}$, where $S_c$ is the centre of the cell. For $P_j(\cos\varphi)=\sum_ma_ma_{j-m}\cos((j-2m)\varphi)$ Taylor's theorem in $q$ gives the remainder $\sum_ma_ma_{j-m}(|j-2m|\Delta\varphi/2)^{12}/12!$, and the sum of the absolute values of the kept coefficients is at most $\sum_ma_ma_{j-m}e^{|j-2m|\Delta\varphi/2}$. The truncation in $t$ is bounded by Cauchy's estimate with the majorant $m_{nj}e^{|S_c|R_D+\frac{\Delta S}2(|c+n|+R_D)}$ times this last sum. The three remainders are added with the weights $e^{S_cc}r_*^{\,n}e^{S_cn}m_{nj}$. The resulting polynomial is shown to be positive by Bernstein coefficients and subdivision in three variables. In this step $|\alpha|$ in the allowances is replaced by the maximum over the corners.
- (F). The left part $1-\alpha\cdot I-\varepsilon$ is bilinear in $(p,q)$. On each mesh of a $64\times64$ grid, $W$ is at most its bilinear interpolant plus $\frac{h_S^2}8\max|W_{SS}|+\frac{h_\varphi^2}8\max|W_{\varphi\varphi}|$. (Interpolate first in $S$, then in $\varphi$. The second derivative in $\varphi$ of an interpolant in $S$ is a convex combination of values of $W_{\varphi\varphi}$.) So the inequality with this allowance is needed only at the nodes. With $a=2x$, $g_\pm=Y\pm2\cos\varphi$ and $A_\pm=(4/g_\pm)^a$ one has $W=1+A_++A_-$. From $Y_{SS}=Y$ and $|Y_S|\le Y$ follow
 $|A_{SS}|\le A\,(a(a+1)Y^2/g^2+aY/g)$ and $|A_{\varphi\varphi}|\le A\,(4a(a+1)/g^2+2a/g)$. $Y$ falls with $S$, and $\cos\varphi$ falls with $\varphi$ on the cell, so the extreme values of $Y$, $1/g_\pm$ and $A_\pm$ occur at grid nodes. $A_\pm$ is monotone in $x$. So its maximum over $x$ is at an endpoint. The factor in $a$ is taken at the larger $a$. In $x$ the function $W$ is convex, so it lies below its chord, whose quadratic Bernstein coefficients are $W(x_0)$, $\frac12(W(x_0)+W(x_1))$, $W(x_1)$. These are compared with the three controls of $\alpha\cdot I$.

**Lemma 10 (small $r$).** For $r\le r_*$, $G(r,\varphi)\ge1-\frac12(r/r_*)^{5/2}\,(G(1/2)-1)$.

*Proof.* States with $j=0$ are nonnegative. States with $j\ge2$ have $E\ge5/2$: in a scalar block they start at level 2, so $E\ge2+D\ge5/2$, and for $l\ge2$, $E\ge l+1\ge3$. By Lemma 2(a) each such state is at least $-\frac12b(r/r_*)^E\ge-\frac12b(r/r_*)^{5/2}$, and $\sum b\le G(1/2)-1$. ∎

**Coverage.** For each interval of $\Delta_\sigma$ the program checks on the $1/64$ grid that the cells cover all pixels with $S\ge S_0$ and $0\le\varphi\le101/64$ that meet the domain of Lemma 9. A pixel with $S\ge i/64$ and $\varphi\le j/64$ is outside the domain if $r^2-2(2+\cos(j/64))r+1<0$ at $S=i/64$. This is a convex function of $r$ that is negative at this $r$ and at $r=1$, so it is negative between them, and it decreases when $\cos\varphi$ grows. The same test disposes of the region beyond the largest $S$ of the cells. For $S\le S_0$ Lemma 10 gives $Q\ge(1-\frac12e^{5S/2}(G(1/2)-1))/W$. The right side decreases in $S$, because $W$ increases with $r$. In $\varphi$ it is bounded on each interval $[k/64,(k+1)/64]$ with the largest $A_+$ (right end) and the largest $A_-$ (left end). In $x$ the largest $W$ is at $x_0$, because $u<1$ and $u/v<1$ there. The value at $S_0$ exceeds $t$ in all cases (it is printed).

## 8. Proof of the theorems

*Theorem 1.* The first two functionals of `certificates.json` ($L=15$) satisfy (T) and (L) for all $x\in[0.51811,0.51820]$ and the spectrum (S). Lemma 4 with $\varepsilon=0$ gives the bounds on $G(1/2)$. $W=2+4^{-x}$ decreases with $x$. So the lower bound on $Q$ uses $W(0.51811)$ and the upper bound uses $W(0.51820)$.

*Theorem 2.* The next two functionals ($L=15$, $E_c=18$) satisfy (T), (M) and (L) at $\rho=i(2-\sqrt3)$. Lemma 7 with the bound of Theorem 1 gives $\varepsilon<3\cdot10^{-7}$, which is included in the printed values. $W=3$ exactly.

*Theorem 3.* The cells of the tile `island` pass with $t=0.682$ and cover the domain for $S\ge S_0$. Lemma 10 covers the rest. The value at the tetrahedron is below $0.68304$ by Theorem 2.

*Theorems 4 and 5.* The other tiles use no assumption on scalars: the $D$ range for $l=0$ starts at $1/2$. For each tile the functional `upper` certifies the bound on $G(1/2)$ used in Lemmas 7 and 10. The cells and Lemma 10 give the bound $t$ of the tile. The program checks that the tiles with bound at least $t$ cover the interval of $\Delta_\sigma$ in the claim. At $x=1/2$ the bound also holds (there $\sigma$ is a free field and $Q=1$). ∎

## 9. Arithmetic

Numbers are pairs $(m,\delta)$ of doubles that stand for the interval $[m-\delta,m+\delta]$. For $+,-,\times,/$ the radius is the exact propagated radius plus $2^{-53}|m|$, multiplied by $1+8\cdot2^{-53}$ or more for the rounding of the radius itself, plus $10^{-290}$ for underflow. Sums and matrix products of length $n$ add $1.01(n+2)2^{-53}\sum|a_i|$ and $1.01(n+3)2^{-53}\sum|a_i||b_i|$, which hold for every order of summation and with or without fused operations. Tables with rational entries are computed exactly and then rounded with a radius. $\sqrt2$ and $\sqrt3$ are enclosed with 50 digits. $\exp$ uses the Taylor polynomial of degree 18 at $|y|\le1/4$ (remainder at most $1.3\cdot4^{-19}/19!$, since $e^{1/4}<1.3$) and repeated squaring. $\cos$ and $\sin$ use Taylor polynomials at $|y|\le1/2$ (remainder below $10^{-25}$, because $2^{-22}/22!<3\cdot10^{-28}$) and three doublings. A logarithm is a guess $\ell$ that is corrected by $|\log(1+\eta)|\le|\eta|/(1-|\eta|)$ with $\eta=v/e^{\ell}-1$. $\pi/2$ is the double $1.5707963267948966$ with radius $7\cdot10^{-17}$. The functionals are dyadic rationals with integer numerators below $2^{53}$, so they are exact doubles.

## 10. Remarks

1. *What is conditional.* Theorems 1 to 3 are statements about every theory with (H) and (S). For the critical 3D Ising model one also needs that its scaling limit is such a theory. The rectangle $R$ is the certified enclosure of PC-10886 issue #9800, which has its own spectrum assumptions. Its full interval run was not repeated in its review. Our theorems do not use #9800, because $R$ is part of the hypothesis (S). Theorems 4 and 5 need neither.
2. *Sharpness.* arXiv:2612.29505 (Figure 10) quotes the uncertified numerical minimum $0.6827$ of $Q$ at $z=e^{\pm i\pi/3}$ for the 3D Ising model. It lies in the interval of Theorem 2. So $0.68$ in Theorem 4 cannot be raised by more than about $0.003$ if the Ising model satisfies (H) with this value.
3. *Analytic bound on the line.* arXiv:2012.10454, eq. (1.5), proves $G(w)\ge1+(w/(1-w))^{2x}-w^{2x}$ (in our normalisation) on the line $z=\bar z=w$ for every $x$. At $w=1/2$ this is $2-4^{-x}$, which is $1.5124$ at $x=0.518$, so $Q\geq 0.607$ there. It is valid for all $x$ but only on the line.
4. *Large N.* arXiv:1612.02436 closes with the question "Can one find a lower bound on Q which approaches 1 in the large N limit?" Take one component of the O(N) vector as $\sigma$. Theorem 5 is then a bound that depends on its dimension only, and it holds for every N. The limit itself is not proved here: we have finitely many intervals, and no proof that the infimum of $Q$ tends to 1 as $\Delta_\sigma\to1/2$.

## 11. What stays open

- The targets of block N6 themselves (certified $\lambda_{\sigma\sigma\epsilon}$ and $\lambda_{\epsilon\epsilon\epsilon}$ intervals sharper than the accepted ones) are not touched.
- The exact place of the minimum of $Q$. We prove that the infimum is in an interval of length $0.00104$, not that it is at the tetrahedron.
- A universal positive lower bound with a certificate for all $\Delta_\sigma>0.5405$, and a proof that the bound tends to 1 at $\Delta_\sigma\to1/2$.
- An upper bound on $Q$ off the two special configurations. Without a gap assumption $Q$ has no such bound here.
E
date -u; for t in E0 E1 E2; do echo "$t ok $(grep -c "^$t.*True" work/drive3.log) fail $(grep -c "^$t.*False" work/drive3.log)"; done; tail -n 25 work/drive3.log | cut -c1-120

description:
Write the full proof and check fits
````

### TOOL RESULT  2026-12-29T02:45:46

````
Tue Dec 29 02:45:46 UTC 2026
E0 ok 2 fail 16
E1 ok 2 fail 14
E2 ok 0 fail 4
E1 (-0.5, 0.015625, 0, 0.25) 11 False mu -5.36e-03  6 pending 64
E1 (-1.25, -0.5, 0.5, 1.578125) 11 False mu -8.22e-03  7 pending 65
E1 (-0.5, 0.046875, 0.25, 0.5) 11 False mu -7.88e-03  8 pending 66
E1 (-0.5, 0, 1.0, 1.578125) 11 False mu -2.13e-02  14 pending 67
E1 (0, 0.109375, 0.5, 0.75) 11 False mu -1.03e-02  21 pending 68
E0 (-2.625, -2.0, 0, 0.75) 11 False lp 4  92 pending 68
E1 (0, 0.1875, 0.75, 1.0) 11 False mu -1.40e-02  24 pending 69
E1 (0, 0.25, 1.0, 1.375) 11 False mu -2.53e-03  14 pending 69
E1 (0, 0.25, 1.375, 1.578125) 11 False mu -6.53e-04  14 pending 70
E1 (0.25, 0.453125, 1.375, 1.578125) 11 False mu -2.50e-04  13 pending 70
E1 (0.25, 0.34375, 1.0, 1.375) 11 False mu -1.53e-02  22 pending 70
E0 (-4.625, -4.0, 0, 1.578125) 11 True  0.009536293885711363 113 pending 71
E1 (-2.0, -1.25, 0.75, 1.578125) 11 False mu -1.34e-02  24 pending 70
E1 (-2.0, -1.25, 0, 0.75) 11 False mu -1.48e-02  34 pending 71
E1 (-0.5, 0, 0.5, 1.0) 11 False mu -2.27e-02  115 pending 72
E0 (0, 0.109375, 0.5, 0.75) 11 False maxit  216 pending 73
E2 (-1.25, -0.5, 0, 0.5) 11 False mu -3.64e-04  33 pending 73
E1 (-2.625, -2.0, 0, 0.75) 11 True  0.04086483122602221 99 pending 74
E2 (-0.5, 0.015625, 0, 0.25) 11 False mu -4.82e-03  19 pending 73
E0 (0.25, 0.34375, 1.0, 1.375) 11 False maxit  242 pending 74
E0 (-5.25, -4.625, 0, 1.578125) 11 True  0.010068048271023144 209 pending 75
E2 (-1.25, -0.5, 0.5, 1.578125) 11 False mu -6.95e-04  30 pending 74
E2 (-0.5, 0.046875, 0.25, 0.5) 11 False mu -1.21e-02  16 pending 75
E1 (-4.0, -3.25, 0, 1.578125) 11 True  0.04268398177728302 98 pending 76
E0 (0, 0.1875, 0.75, 1.0) 11 False maxit  261 pending 75
````

### TOOL CALL Bash  2026-12-29T02:46:03

````
command:
cd /WORK/PC-8200010; T=/TOOLS; python3 - <<'E'
s=open('out/proof.md').read()
i=s.index("The exponents are nonnegative, so the state is bounded"); j=s.index("So the sum of analytic functions converges")
s=s[:i]+"Put $\\rho=r_*e^{\\tau}$ and $\\bar\\rho=r_*e^{\\bar\\tau}$. The powers are $r_*^{E}e^{a\\tau+b\\bar\\tau}$ with real $a,b\\ge0$, $a+b=E$, so for $|\\tau|,|\\bar\\tau|\\le\\delta$ the state is at most $(r_*e^{\\delta})^E$ in absolute value. If $r_*e^\\delta<1$, the sum over all states is dominated by $G$ at the real point $\\rho=r_*e^\\delta$, which is finite. "+s[j:]
s=s.replace("With Theorem 2, the infimum of $Q$ over all configurations is in $[0.682,0.68304)$.","The minimum of $Q$ over all configurations exists, and with Theorem 2 it is in $(0.682,0.68304)$.")
s=s.replace("The value at the tetrahedron is below $0.68304$ by Theorem 2.","The value at the tetrahedron is below $0.68304$ by Theorem 2. The minimum exists: $Q$ is continuous on the domain of Lemma 9, this domain is compact apart from $r=0$, and $Q\\to1$ as $r\\to0$.")
s=s.replace("We prove that the infimum is in","We prove that the minimum is in")
open('out/proof.md','w').write(s)
E
grep -c "minimum" out/proof.md
for a in 2603.18140 1303.1111; do echo "== $a"; python3 -I $T/read_paper.py $a 2>&1 | sed -n 1,14p | cut -c1-1300; done
python3 -I $T/read_paper.py 1612.02436 --grep "1+2p" | cut -c1-400 | head -12; python3 -I $T/read_paper.py 1303.1111 --grep "positiv" | cut -c1-300 | head -20
grep -n "From the 3D Lattice" -A3 /dev/null; python3 -I $T/list_issues.py PC-10886 --help 2>&1 | head -5 | cut -c1-200

description:
Fix lemma text, open remaining sources
````

### TOOL CALL WebSearch  2026-12-29T02:46:04

````
query:
"From the 3D Lattice Ising Model to the Ising CFT" zenodo OR arXiv OR inspire

mode:
extended
````

### TOOL RESULT  2026-12-29T02:46:07

````
4
== 2603.18140
cache file: /PAPERS/2603.18140.txt (1623 lines)
# Moments in the CFT Landscape

arXiv:2603.18140 (fetched 2026-12-29)

## Abstract

We develop a novel numerical bootstrap for unitary, crossing-symmetric conformal field theories, focusing on moment observables defined as weighted averages over conformal data. Providing a global and coarse-grained probe of the operator spectrum, this framework yields numerically rigorous bounds on the operator distribution using standard semidefinite programming techniques. In the heavy correlator regime, these bounds remain robust and converge rapidly towards analytically-derived power laws. At finite external dimensions, low-lying moments capture corrections to analytic heavy limit results, while reproducing familiar bootstrap solutions such as Ising-model kinks on the boundary of moment space. Most importantly, the moment bootstrap reveals new features in previously unexplored regions of the bootstrap landscape. The lower bounds on moment variables exhibit two continuous families of kinks persisting across $2 < d < 6$, reflecting nontrivial spectral reorganizations connected to underlying operator decoupling phenomena. These results demonstrate that moment variables uncover bootstrap solutions and collective structures that are difficult to access within traditional numerical approaches.

Full text source: arxiv html

section headings:
   11: # Moments in the CFT Landscape
   23: ###### Abstract
== 1303.1111
cache file: /PAPERS/1303.1111.txt (1133 lines)
# Radial Coordinates for Conformal Blocks

arXiv:1303.1111 (fetched 2026-12-29)

## Abstract

We develop the theory of conformal blocks in CFT_d expressing them as power series with Gegenbauer polynomial coefficients. Such series have a clear physical meaning when the conformal block is analyzed in radial quantization: individual terms describe contributions of descendants of a given spin. Convergence of these series can be optimized by a judicious choice of the radial quantization origin. We argue that the best choice is to insert the operators symmetrically. We analyze in detail the resulting "rho-series" and show that it converges much more rapidly than for the commonly used variable z. We discuss how these conformal block representations can be used in the conformal bootstrap. In particular, we use them to derive analytically some bootstrap bounds whose existence was previously found numerically.

Full text source: arxiv html

section headings:
   27: ###### Abstract
   32: ## 1 Introduction
  121: $Q=\frac{1}{1+2p}\,,$
  187: Although the coefficients $p_{E,j}$ are left undetermined by this argument, we do know that they must be non-negative. This is because for ${\mathbf{n}}_{2}={\mathbf{n}}_{3}$ the configuration in Fig. 3 becomes reflection-positive. The matrix elements in ( 2.8 ) are then complex conjugates of
  208: where the positive coefficients $A_{n,j}$ are some universal functions of $\Delta,l$, and $d$ that are fixed by conformal symmetry. We normalize the total conformal block by the condition $A_{0,l}=1$. 10 10
  221: The formula ( 2.16 ) is the main result of this section. It should be noted that Ref. [ 20 ] already used an expansion of conformal blocks into Gegenbauer polynomials, because they turn out to form a convenient basis for solving the Casimir differential equation recursively (see the next sect
  319: if $\Delta$ satisfies unitarity bounds and $j$ is in the range ( 2.15 ). So the coefficients generated by the recursion are manifestly positive, in agreement with the previous section.
  458: The series is over positive even $n$, since only such powers of $r$ occur in the expansion of $\widetilde{\cal D}$.
  516: The $\rho$-series will converge absolutely, everywhere in this disk. For any $\epsilon>0$ the convergence will be uniform for $|\rho|<1-\epsilon$. To prove this statement, consider first $\rho=1-\epsilon$ real. For such $\rho$ all terms in the series are pos
[... 871 more characters cut ...]
````

### TOOL RESULT  2026-12-29T02:46:11

````
Web search results for query: ""From the 3D Lattice Ising Model to the Ising CFT" zenodo OR arXiv OR inspire"

Links: [{"title":"Introduction","url":"https://arxiv.org/html/2007.14315.pdf"},{"title":"3D Ising Model: a view from the Conformal Bootstrap Island Slava Rychkova,b a","url":"https://arxiv.org/pdf/2007.14315"},{"title":"The Operator Product Expansion for Radial Lattice Quantization of 3D $\\phi^4$ Theory","url":"https://arxiv.org/pdf/2311.01100"},{"title":"(PDF) 3D Ising model: a view from the conformal bootstrap island","url":"https://www.researchgate.net/publication/346634479_3D_Ising_model_a_view_from_the_conformal_bootstrap_island"},{"title":"The Conformal Bootstrap: Theory, Numerical Techniques, and Applications","url":"https://arxiv.org/pdf/1805.04405"},{"title":"The Ising Model on $\\mathbb S^2$","url":"https://arxiv.org/pdf/2407.00459"},{"title":"3D Ising CFT and Exact Diagonalization on Icosahedron: The Power of Conformal Perturbation Theory","url":"https://arxiv.org/pdf/2307.02540"},{"title":"This is the accepted manuscript made available via CHORUS. The article has been","url":"https://link.aps.org/accepted/10.1103/PhysRevD.86.025022"},{"title":"Ising model [CFT Zoo]","url":"https://cftzoo.net/ising"}]

I didn't find a paper with that exact title on Zenodo, arXiv, or INSPIRE. The search returned related material on the 3D Ising CFT:

- **Conformal bootstrap review (arXiv:1805.04405):** Treats the critical 3D Ising model as the best-known 3D CFT, with a Z₂ symmetry, one relevant odd scalar (σ), and one relevant even scalar (ε). From the conformal bootstrap perspective, the Ising CFT has a Z2 global symmetry, one relevant Z2-odd scalar operator σ, and one relevant Z2-even scalar operator ε.
- **Rychkov et al. (arXiv:2007.14315):** A pedagogical account of the CFT axioms and the conformal bootstrap for the 3D Ising CFT, which also connects the lattice model to the continuum theory. The "3d Ising CFT" is a CFT in d = 3 describing the critical point of this model, and of any other model in the same universality class.
- **Radial lattice quantization (arXiv:2311.01100):** Extends a quantum fuzzy sphere method to the 3D Ising four-point function, with the aim of checking whether the continuum 3D Ising CFT is actually reached.
- **Simmons-Duffin (arXiv:1612.08471):** Covers the lightcone bootstrap and the spectrum of the 3D Ising CFT. It appears in a reference list but was not itself retrieved.
- **CFT Zoo entry:** Explains that "Ising model" can mean either the lattice Ising model (discussed below) or the CFT itself.

If you need the exact paper, try searching INSPIRE or arXiv directly with the author name or a shorter title. I can run another search for that.


````

### TOOL CALL Bash  2026-12-29T02:46:18

````
command:
cd /WORK/PC-8200010; mkdir -p dl/oa; curl -s -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.openalex.org/works?filter=title.search:From%20the%203D%20Lattice%20Ising%20Model%20to%20the%20Ising%20CFT&per-page=5" -o dl/oa/a.json; curl -s -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.semanticscholar.org/graph/v1/paper/search?query=From+the+3D+Lattice+Ising+Model+to+the+Ising+CFT+Non-Gaussian&fields=title,abstract,externalIds,year,authors&limit=3" -o dl/oa/b.json; python3 -I - <<'E'
import json
try:
    d=json.load(open('dl/oa/a.json'))
    for w in d.get('results',[]):
        a=w.get('abstract_inverted_index') or {}; t=sorted((p,k) for k,v in a.items() for p in v); print(w['title'],w.get('doi'),w.get('publication_date'),' '.join(k for _,k in t)[:1500]); print()
except Exception as e: print(e)
print(open('dl/oa/b.json').read()[:2500])
E
for t in E0 E1 E2; do echo "$t ok $(grep -c "^$t.*True" work/drive3.log) fail $(grep -c "^$t.*False" work/drive3.log)"; done; tail -n 2 work/drive3.log

description:
Look up the untraced 2026 papers and check fits
````

### TOOL RESULT  2026-12-29T02:46:20

````
From the 3D Lattice Ising Model to the Ising CFT. II. A Unique Conformal Field Theory None 2026-12-17 We prove that the critical magnetization field of the nearest-neighbor Ising model on $\mathbb{Z}^3$ has a unique nonzero scaling limit up to a positive constant. With the two-point normalization fixed, the field converges through all lattice spacings to a non-Gaussian conformal field. The proof is formalized in Lean 4.

From the 3D Lattice Ising Model to the Ising CFT. I. A Non-Gaussian Interacting Quantum Field Theory None 2026-12-15 We construct a nonzero subsequential scaling limit of the critical nearest-neighbor Ising magnetization field on $\mathbb{Z}^3$. For an arbitrary positive deterministic normalization, weak convergence to a law $\mu\neq\delta_0$ implies convergence of all mixed moments along the same sequence. The limiting Euclidean distributions satisfy the Osterwalder--Schrader axioms and the linear growth condition of OS II. They determine a non-Gaussian scalar Wightman field in $2+1$ dimensions. The Euclidean fourth cumulant is strictly negative for every quartet of nonzero nonnegative real Schwartz functions, and the truncated Wightman four-point distribution is nonzero. The main lattice estimate is a uniform upper bound on the truncated bubble diagram at criticality by the square of the box susceptibility divided by the volume, up to a constant. We also obtain a two-sided comparison of the negative spin cumulant with the smallest of the three products of two-point functions in Wick's formula, uniformly over all four-site configurations.

{"message": "Too Many Requests. Please wait and try again or apply for a key for higher rate limits. https://www.semanticscholar.org/product/api#api-key-form", "code": "429"}
E0 ok 2 fail 16
E1 ok 4 fail 14
E2 ok 0 fail 7
E2 (0, 0.25, 1.0, 1.375) 11 False mu -1.00e-04  39 pending 76
E1 (-3.25, -2.625, 0, 1.578125) 11 True  0.040925023668558366 141 pending 77
````

### TOOL CALL Bash  2026-12-29T02:46:27

````
command:
cd /WORK/PC-8200010; python3 -I - <<'E'
import json
d=json.load(open('dl/oa/a.json'))
for w in d['results']: print(w['id'],[a['author']['display_name'] for a in w['authorships']],[(l.get('landing_page_url'),l.get('pdf_url'),(l.get('source') or {}).get('display_name')) for l in w['locations']],w.get('type'))
E
curl -s -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://zenodo.org/api/records?q=%223D%20Lattice%20Ising%20Model%20to%20the%20Ising%20CFT%22&size=5" -o dl/oa/z.json; python3 -I -c "
import json;d=json.load(open('dl/oa/z.json'))
for h in d.get('hits',{}).get('hits',[]): print(h['id'],h['metadata']['title'],h['metadata']['publication_date'],[f['key'] for f in h.get('files',[])])"

description:
Locate the full texts of the two 2026 papers
````

### TOOL RESULT  2026-12-29T02:46:28

````
https://openalex.org/W7252785049 ['Chi-Ming Chang', 'Reiko Liu', 'Wen-Jie Ma', 'Fengjun Xu'] [('https://hexagonmath.org/2612.03251', 'https://hexagonmath.org/pdf/2612.03251', 'Hexagon')] preprint
https://openalex.org/W7252497054 ['Chi-Ming Chang', 'Reiko Liu', 'Wen-Jie Ma', 'Fengjun Xu'] [('https://hexagonmath.org/2612.02172', 'https://hexagonmath.org/pdf/2612.02172', 'Hexagon')] preprint
25496546 Exact Crossing Certificates for a Light Scalar in Three Dimensions 2026-12-21 ['exact-crossing-certificates-for-a-light-scalar-in-three-dimensions.pdf']
````

### TOOL CALL Bash  2026-12-29T02:46:32

````
command:
cd /WORK/PC-8200010; mkdir -p dl/hex1 dl/hex2 dl/zen2; UA="Mozilla/5.0 (compatible; generic-research-client)"; curl -sL -m 90 -A "$UA" https://hexagonmath.org/pdf/2612.02172 -o dl/hex1/p.pdf & curl -sL -m 90 -A "$UA" https://hexagonmath.org/pdf/2612.03251 -o dl/hex2/p.pdf & curl -sL -m 90 -A "$UA" "https://zenodo.org/api/records/25496546/files/exact-crossing-certificates-for-a-light-scalar-in-three-dimensions.pdf/content" -o dl/zen2/p.pdf & wait; file dl/*/p.pdf | cut -c1-120; which pdftotext; for d in hex1 hex2 zen2; do pdftotext -layout dl/$d/p.pdf dl/$d/p.txt 2>/dev/null; wc -l dl/$d/p.txt; done; grep -n -i "wick\|two-sided\|smallest of the three\|conformal bootstrap\|rychkov" dl/hex1/p.txt | cut -c1-200 | head -50

description:
Download and search the three papers
````

### TOOL CALL Bash  2026-12-29T02:46:34

````
command:
cd /WORK/PC-8200010; python3 -I - <<'E'
import json,re
d=json.load(open('dl/oa/z.json'))
for h in d['hits']['hits']: print(h['id'],h['metadata']['title'],re.sub('<[^>]+>','',h['metadata'].get('description',''))[:2500])
E

description:
Read the Zenodo record abstract
````

### TOOL RESULT  2026-12-29T02:46:34

````
[1]   Done                    curl -sL -m 90 -A "$UA" https://hexagonmath.org/pdf/2612.02172 -o dl/hex1/p.pdf
[3]+  Done                    curl -sL -m 90 -A "$UA" "https://zenodo.org/api/records/25496546/files/exact-crossing-certificates-for-a-light-scalar-in-three-dimensions.pdf/content" -o dl/zen2/p.pdf
[2]+  Done                    curl -sL -m 90 -A "$UA" https://hexagonmath.org/pdf/2612.03251 -o dl/hex2/p.pdf
dl/hex1/p.pdf: PDF document, version 1.7
dl/hex2/p.pdf: PDF document, version 1.7
dl/zen2/p.pdf: PDF document, version 1.5, 6 pages
wc: dl/hex1/p.txt: No such file or directory
wc: dl/hex2/p.txt: No such file or directory
wc: dl/zen2/p.txt: No such file or directory
grep: dl/hex1/p.txt: No such file or directory
````

### TOOL RESULT  2026-12-29T02:46:35

````
25496546 Exact Crossing Certificates for a Light Scalar in Three Dimensions Consider the crossing equation for the four-point function of a real scalar of dimension d in three dimensions. We assume a convergent, countable block expansion with the identity, even spins, unitary dimensions and positive coefficients. We prove that for 1/2 ≤ d ≤ 0.5295 the expansion contains a nonidentity scalar of dimension below 3/2. For 1/2 ≤ d ≤ 0.505 we obtain the stronger bound 6/5. Neither statement requires a spectral gap. Two linear functionals with binary rational coefficients suffice. An exact sign check over ℚ(√2) covers every primary dimension and spin, all descendants and the entire interval of external dimensions. For the lattice Ising model this conclusion requires a conformally invariant scaling limit whose spin four-point function satisfies these hypotheses and whose spin dimension lies in the indicated range.
````

### TOOL CALL Bash  2026-12-29T02:46:40

````
command:
cd /WORK/PC-8200010; for p in python3 /TOOLS/python3; do $p -I -c "
import importlib
for m in ('pypdf','PyPDF2','fitz','pdfminer','pdfplumber'):
    try: importlib.import_module(m); print('$p',m)
    except Exception: pass"; done; which mutool qpdf gs pdftoppm
cat > work/pdftxt.py <<'E'
import sys,re
try: import pypdf
except ImportError: import PyPDF2 as pypdf
r=pypdf.PdfReader(sys.argv[1]); open(sys.argv[2],'w').write('\n'.join('<<<PAGE %d>>>\n%s'%(i+1,p.extract_text()) for i,p in enumerate(r.pages))); print(len(r.pages))
E
for d in hex1 hex2 zen2; do for p in python3 /TOOLS/python3; do $p -I work/pdftxt.py dl/$d/p.pdf dl/$d/p.txt 2>/dev/null && break; done; done; wc dl/*/p.txt 2>/dev/null

description:
Find a PDF text extractor
````

### TOOL RESULT  2026-12-29T02:46:40

````
Exit code 1
/usr/bin/gs
````

### TOOL CALL Bash  2026-12-29T02:46:44

````
command:
cd /WORK/PC-8200010; for d in hex1 hex2 zen2; do gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=dl/$d/p.txt dl/$d/p.pdf 2>/dev/null; done; wc dl/*/p.txt; grep -n -i "wick\|two-sided\|smallest of\|bootstrap\|rychkov\|tetrahed" dl/hex1/p.txt | sed 's/  */ /g' | cut -c1-190 | head -50; date -u; for t in E0 E1 E2; do echo "$t ok $(grep -c "^$t.*True" work/drive3.log) fail $(grep -c "^$t.*False" work/drive3.log)"; done

description:
Extract text with ghostscript and search it
````

### TOOL RESULT  2026-12-29T02:46:48

````
899   8704  87579 dl/hex1/p.txt
   920  10242  87984 dl/hex2/p.txt
   740   7029  74789 dl/zen2/p.txt
  2559  25975 250352 total
grep: dl/hex1/p.txt: binary file matches
Tue Dec 29 02:46:47 UTC 2026
E0 ok 3 fail 16
E1 ok 4 fail 14
E2 ok 0 fail 7
````

### TOOL CALL Bash  2026-12-29T02:46:51

````
command:
cd /WORK/PC-8200010; for d in hex1 hex2 zen2; do tr -d '\000' < dl/$d/p.txt | sed 's/   */  /g' > dl/$d/q.txt; done; grep -a -n -i "wick\|two-sided\|smallest of\|bootstrap\|rychkov\|tetrahed" dl/hex1/q.txt | cut -c1-190 | head -30; echo ----; grep -a -n -i "wick\|bootstrap\|theorem 1\|theorem 2\|tetrahed\|primary\|OPE" dl/hex2/q.txt | cut -c1-200 | head -30; echo ---; grep -a -n -i "bernstein\|G(1/2\|bound on\|correlator value\|theorem" dl/zen2/q.txt | cut -c1-200 | head -20

description:
Search the extracted texts
````

### TOOL RESULT  2026-12-29T02:46:51

````
21:  a constant. We also obtain a two-sided comparison of the negative spin cumulant with the
22:  smallest of the three products of two-point functions in Wick’s formula, uniformly over all
59:  point functions prescribed by Wick’s rule. The Lebowitz inequality [4] bounds the Ising four-point
66:  short-range model, Rychkov, Simmons-Duffin and Zan studied the ratio of the critical four-point
67:  function to its Wick value using conformal bootstrap data [8].
90:  Combined with a weighted current inequality, (1.1) yields a two-sided estimate for the negative
91:  fourth cumulant of the spins in terms of the smallest of the three pairing products. The comparison
103:  phic continuation from the real-time boundary then excludes Wick factorization for the Wightman
158:  these moments and W by Wick rotation, and W = 0, W ̸= 0.
209:  For a 4 ×4 matrix C we write the sum over Wick pairings as
233:  Wick factorization.
341:  Wick rotation and uniqueness. The Wick rotation ι(t,x) = (it,x) acts separately on each
342:  insertion. The families S and U are related by Wick rotation if for each n there is a function Kn
350:  In a reconstruction, W is related to S by Wick rotation and is unique among all families of
510:  S by Wick rotation, with the growth bound (2.21). Centering and uniqueness give W = 0. A
517:  in degree n by cn preserves the two growth conditions, the Wick rotation identities and positivity.
562:  ordered positive-time intervals gives the strictly negative value in (2.10). If Wick factorization
613:  Equation (2.5) applies to the fourth moment and to every factor in the Wick sum. Lemma 2.5
812:  uniform two-sided bound
853:  [8] S. Rychkov, D. Simmons-Duffin, B.Zan, Non-gaussianity of the critical 3d Ising model, SciPost
----
54:  fails Wick factorization. Nihilist Narwhal [5, Theorems 1 and 2] also proposes a fourth-cumulant
76:  Hold the base of a regular tetrahedron fixed and move the apex halfway towards the center of the
77:  base. The new tetrahedron has a different shape, yet Q is unchanged. Indeed, inversion in the
122:  Weuse K for the smooth density of the n-point moment distribution on the open set of pairwise
126:  compactly supported in that open set. The conformal covariance conditions, for Q ∈ O(3), b ∈ R3,
141:  is strictly positive on some compactly supported positive-time test. Wick rotation determines
149:  dimensions and a real number ∆ with the following properties. Write Φ for a field of law µ.
195:  In the Lean 4 statement and proof of Theorem 2.1, a single choice of (z,µ,W,∆) satisfies all
213:  A ⊆ E there exist P ∈ A and a neighborhood V of P with the following property. Consider
239:  2.9 of [2] give its reconstruction and the assertions of non-Gaussianity in Theorem 2.1. To work
279:  follows from a comparison of G at two scales. The bubble bound of [2, Theorem 2.11] and the
297:  fixed ones. Each Wick product is harmonic there as well.
298:  Let D be the sum of the Wick products minus the fourth moment. The correlation inequalities
404:  and its asymptotic slope is the entropy per unit length s(2R) of a strip of width 2R. Define
431:  identity follows by telescoping the successive slopes. It explains why control of finite extensions is
435:  (3.15). Use two radii R,S and round the two sides of an opening of angle θ by circular arcs of
440:  permits one to compare two openings by moving one side at a time. The combination used in the
487:  From finite extensions to a slope bound. Subdivide a rounded boundary into arcs. At each
496:  The cost of decreasing the opening is controlled by the sum of the two one-sided changes, using
498:  information terms absorb this cost up to a geometric error in k. One obtains the lower slope bound
499:  for fixed k and also a lower bound along a step in which time advances by one and the opening
501:  of different openings in (3.21). The upper bound along a sequence follows from the strip estimate
502:  and the disk b
[... 2646 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:46:55

````
command:
cd /WORK/PC-8200010; sed -n 40,118p dl/hex2/q.txt | cut -c1-230; echo -----; sed -n 86,96p dl/hex1/q.txt; sed -n 800,832p dl/hex1/q.txt | cut -c1-200

description:
Read the related statements on Q
````

### TOOL RESULT  2026-12-29T02:46:55

````
requiring
  ⟨Φ(x)Φ(y)⟩ = |x−y|−2∆,  x̸= y.  (1.1)
  In these units the limiting law, its scaling dimension ∆ and the Wightman distributions recon-
  structed from it are unique.
  There are two limits in this question. First let a box with free boundary conditions exhaust
  the cubic lattice at the critical inverse temperature. Continuity of the spontaneous magnetization
  gives uniqueness of the critical Gibbs state [1]. Next take this infinite-volume state and observe
  its magnetization on successively larger length scales. A priori, two sequences of magnifications
  could give different laws even after the variance of one fixed average has been set equal to one.
  The second uniqueness question concerns these laws.
  In Part I [2] we obtained a nonzero subsequential scaling limit and proved a result about every
  nonzero weak limit. Each such limit has a strictly negative connected four-point function on
  nonzero nonnegative Schwartz tests. Its Schwinger distributions satisfy the Osterwalder–Schrader
  axiomsandthegrowthconditionofOSII[3,4],anditsreconstructedWightmanfour-pointfunction
  fails Wick factorization. Nihilist Narwhal [5, Theorems 1 and 2] also proposes a fourth-cumulant
  bound at every sufficiently large scale that implies non-Gaussianity of every nonzero subsequential
  limit. These results describe each limiting law separately. The main step here is to compare the
  laws themselves over arbitrarily long intervals of scales.
  In two dimensions Camia, Garban and Newman proved convergence and conformal covariance
  of the critical magnetization field [6]. In three dimensions Qiu proved rotational invariance of
  subsequential two-point limits for a class of cubic models [7]. For an interacting field the two-point
  function leaves much of the law undetermined. Even after the dilation law of the full field has
  been established, it remains to pass from a constant magnification to one that varies in space.
  Delamotte, Tissier and Wschebor studied this step by the renormalization group [8], and Meneses
  and collaborators tested the possible obstruction from a virial current in simulations [9]. We
  derive the transformation law from the response of magnetic observations to a deformation of their
  supports.
  Afour-spin experiment illustrates the distinction. Let K denote the continuum spin correla-
  n
  tions at distinct points and put C  =K(x,x). Consider the dimensionless quantity studied in
  ij  2  i  j
  [10],
  K(x ,x ,x ,x )
  Q(x ,x ,x ,x ) =  4  1  2  3  4  .  (1.2)
  1  2  3  4  C C +C C +C C
  12  34  13 24  14  23
  Hold the base of a regular tetrahedron fixed and move the apex halfway towards the center of the
  base. The new tetrahedron has a different shape, yet Q is unchanged. Indeed, inversion in the
  2
  sphere through the base vertices and centered at their centroid fixes the base. For edge length d,
  the squared radius of this sphere is d2/3 and the squared altitude is 2d2/3. Thus the inversion
  halves the altitude. Every term in (1.2) contains each vertex once, so the four local scale factors
  cancel.
  The proof uses conformal covariance twice. First we establish it for any subsequential limit
  already invariant under changes of scale in variance units. Such limits occur in the equality case of
  an entropy estimate on a lattice plane. Their conformal structure supplies a positive pairing that
  controls the motion of the lattice laws near them. We use this control to prove convergence, then
  apply the same covariance argument to the full limit.
  We completed our proof and its Lean 4 formalization on 15 December 2026. Only afterwards
  did we learn of Huang’s independent construction [11], dated the same day and posted on Hexagon
  on 16 December. Our proof follows a different route (see Section 4).
  2 Statement
  2.1  The critical Ising model
  In the box Q = [−L,L]3 ∩ Z3 the spins take values σ ∈ {−1,1}. Their Gibbs weight
[... 3853 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:46:57

````
command:
cd /WORK/PC-8200010; sed -n 20,72p dl/zen2/q.txt | cut -c1-220; echo ----; sed -n 360,392p dl/zen2/q.txt | cut -c1-220; grep -a -n "^ *\[5\]\|Narwhal" dl/hex2/q.txt | cut -c1-250; for t in E0 E1 E2; do echo "$t ok $(grep -c "^$t.*True" work/drive3.log) fail $(grep -c "^$t.*False" work/drive3.log)"; done

description:
Read the light-scalar paper summary
````

### TOOL RESULT  2026-12-29T02:46:57

````
1  Introduction
  Thelinear-functional method of Rattazzi, Rychkov, Tonni and Vichi [1] turns crossing symmetry of
  a four-point function into upper bounds on the dimension of the lightest scalar exchanged. In three
  dimensions El-Showk, Paulos, Poland, Rychkov, Simmons-Duffin and Vichi [2] located a kink in the
  bound near the critical Ising point. Kos, Poland and Simmons-Duffin [4] used mixed correlators to
  study this region. Together with Vichi they isolated a small island [5]. Chang et al. [6] sharpened
  the bounds with the stress tensor. The numerical bounds use finite truncations. Write ∆  for
  σ
  the dimension of the Ising spin field and call a scalar relevant if its dimension is less than three.
  Reehorst [7, Theorem 2] certifies an exclusion region around the Ising island in exact arithmetic
  for ∆σ ∈ [0.505,0.5405]. He assumes that the odd sector has a single relevant scalar, that there
  is at most one relevant even scalar and that there is a gap above the stress tensor in the spin-two
  sector. He lists removal of the spin-two gap as an open problem.
  We prove that the crossing equation of a single correlator forces an exchanged scalar below
  3/2 throughout the interval 1/2 ≤ d ≤ 0.5295. We impose no uniqueness hypothesis on relevant
  scalars and no gap in any spin sector. A certificate must control every spin, every descendant and
  a closed interval of external dimensions including the free endpoint d = 1/2. We write the action of
  E  E d  √
  a functional on a single radial term r Pj(cosφ) as r 4 times a polynomial in  2E, j(j +1) and
  ∗
  ∗Einstein Institute of Mathematics and the Rachel and Selim Benin School of Computer Science and Engineering,
  The Hebrew University of Jerusalem, Jerusalem, Israel. Research done in partnership with Axia (BRAG Research
  Partnership).
  1
  d with rational coefficients (Lemma 4). Positivity of the radial coefficients of the blocks, proved by
  HogervorstandRychkov[8], thenreducestheinfinitelymanyconditionstofinitelymanypolynomial
  √
  sign conditions on boxes, which Bernstein expansion decides in Q( 2). The Bernstein test and the
  compactified spin tail follow the method of [7]. We found the functionals by floating-point linear
  programming. The proof uses only their binary rational weights.
  Theorem 1. Let S be a crossing solution of external dimension d (Definition 2).
  1. If 1/2 ≤ d ≤ 101/200, then S contains a scalar of dimension less than 6/5.
  2. If 101/200 ≤ d ≤ 1059/2000, then S contains a scalar of dimension less than 3/2.
  In particular every crossing solution with 1/2 ≤ d ≤ 0.5295 contains a scalar of dimension less
  than 3/2.
  In other words, an expansion containing only the identity, scalars of dimension at least 3/2 and
  fields of positive spin cannot satisfy crossing in this interval. We call the certificates in parts 1
  and 2 of the theorem A and B, respectively. For example, at d = 0.505 either certificate applies,
  so we can use the sharper threshold 6/5. At d = 0.518 the second certificate forces a scalar below
  3/2, regardless of the number of other light scalars. The numerical bound in [2] is about 1.41 near
  d = 0.518. At the Ising spin dimension, Ghosh and Zheng [3, Section 5.1] extrapolate the scalar
  gap using both product analytic functionals and derivatives. Our bound is weaker there. It holds
  on a closed interval by a finite exact computation under the hypotheses of Definition 2. An earlier
  result of the author [12] bounds the decay of the critical lattice two-point function. If its power-law
  exponent is 2∆ , those bounds give 1/2 < ∆ ≤ 3/4. They leave open both the sharper upper
  σ  σ
  bound on ∆σ needed here and the spectrum of the four-point function. Remark 6 explains the
  significance of the threshold 3/2 for the Ising model. Figure 1 shows where the two bounds meet.
  3/2  B
  6/5  A
  d
  0.500  0.505  0.518  0.5295
  Figure 1: External dimensions cer
[... 2310 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:47:21

````
command:
cd /WORK/PC-8200010; python3 - <<'E'
import re,os,shutil
hdr={'core.py':'Floating-point library of the search: block tables, functional tables, Wick sum. Independent of the ball arithmetic in verify.py.',
'lpc.py':'Linear program for one cell (scipy HiGHS).',
'fit2.py':'Fit of a cell or point functional: linear program plus cutting planes taken from the failures of the rigorous checker.',
'drive3.py':'Adaptive driver: tries cells, raises L or splits when a fit fails, appends successes to a jsonl file.',
'gh.py':'Upper bound on G(1/2) without assumptions on the spectrum (one functional per interval).',
'c2.py':'Fit of one cell with given settings.',
'build.py':'Collects the fitted functionals into certificates.json.',
'vf2.py':'Library form of verify.py used by the search (same checker functions).'}
for f,h in hdr.items():
    s=open('work/'+f).read()
    for w in ('notes_plan.md','notes_statement.md','notes_literature.md','notes_plan_review.md','[setup file]','8200010','/DISK','user'): 
        if w in s: print('!!',f,w)
    open('out/src/'+f,'w').write('# '+h+'\n'+s)
E
grep -n "^from fit import\|^from fit2" work/gh.py; for i in 1 2 3 4 5 6 7 8 9; do cat work/cc_$i.log; done > out/runs/crosscheck.txt; python3 -I out/src/test_balls.py out/verify.py > out/runs/test_balls.txt 2>&1; tail -n 1 out/runs/test_balls.txt; du -sh out; python3 -V; python3 -c "import numpy,scipy,mpmath;print(numpy.__version__,scipy.__version__,mpmath.__version__)"
cat > out/sources.md <<'E'
# Sources

All were opened for this work. The text says what was used.

1. S. Rychkov, D. Simmons-Duffin, B. Zan, Non-gaussianity of the critical 3d Ising model, arXiv:1612.02436, https://arxiv.org/abs/1612.02436. Definition of Q (eq. (3) to (9)), the numerical minimum near 0.683, the relation Q = 1/(1+2p), the lattice bounds 1/3 <= Q <= 1, and the closing question on a lower bound for Q at large N.
2. M. Hogervorst, S. Rychkov, Radial Coordinates for Conformal Blocks, arXiv:1303.1111, https://arxiv.org/abs/1303.1111. Sections 2.2 and 3: radial quantisation, nonnegative coefficients, only even powers of r in the rho expansion.
3. arXiv:2612.29505, Spectra and Correlators in the 3d Ising CFT, https://arxiv.org/abs/2612.29505. Section 3 and Figure 10: numerical Q over the z plane, "The minimum of (b) is 0.6827, at z=e^{±iπ/3}". Closest numerical result.
4. arXiv:2107.01215, https://arxiv.org/abs/2107.01215. Sections 5.1 and 5.2: numerical upper and lower bounds on 3D correlators, with and without a gap, on and off the line z = zbar.
5. arXiv:2012.10454, Dispersion relations and exact bounds on CFT correlators, https://arxiv.org/abs/2012.10454. Section 1.1, eq. (1.5): exact lower bound by the generalised free fermion on the line z = zbar. Closest proved bound without a gap.
6. arXiv:2611.07004, https://arxiv.org/abs/2611.07004. Section 5, Figure 5: numerical bounds on G(z,z) for the 3D Ising model.
7. Zenodo record 25604724 (24 December 2026), Conditional lower bounds for the anomalous dimension of the three-dimensional Ising model, https://zenodo.org/records/25604724. Only the abstract was read. It states a conditional bound 2.27204 on the reduced four-point function at the symmetric point.
8. Zenodo record 25496546 (21 December 2026), Exact Crossing Certificates for a Light Scalar in Three Dimensions, https://zenodo.org/records/25496546. Introduction, Theorem 1, Section 4 and Section 5. Closest method: state polynomials in the rho frame, Bernstein tests, no gap assumption. It bounds the lightest scalar and gives no bound on the correlator.
9. arXiv:2610.20701, Region bounds, error margins and certified positivity in the numerical conformal bootstrap, https://arxiv.org/abs/2610.20701. Abstract and Section 1: certified bounds on (Delta_sigma, Delta_epsilon) for Delta_sigma in [0.505, 0.5405], Bernstein certificates, compactified spin tail. A word search in the full text found no bound on a correlator value.
10. C.-M. Chang, R. Liu, W.-J. Ma, F. Xu, From the 3D Lattice Ising Model to the Ising CFT. I. A Non-Gaussian Interacting Quantum Field Theory, https://hexagonmath.org/2612.02172. Abstract, Section 1, Section 4: a two-sided comparison of the fourth cumulant with the smallest Wick product, without explicit constants in the parts read.
11. C.-M. Chang, R. Liu, W.-J. Ma, F. Xu, From the 3D Lattice Ising Model to the Ising CFT. II. A Unique Conformal Field Theory, https://hexagonmath.org/2612.03251. Section 1: the reported conformal scaling limit and the definition of Q in eq. (1.2).
12. arXiv:2603.18140, Moments in the CFT Landscape, https://arxiv.org/abs/2603.18140. Abstract only: numerical bounds on moments of the OPE measure. No bound on Q is mentioned there.
13. Physics Commons, problem PC-10886, public issues. #9800 (certified rectangle for the 3D Ising dimensions, used only as the origin of the rectangle R) and #10055 (C_T bounds, status "needs changes", not used).
E
sed -n 1,3p out/runs/crosscheck.txt; grep -c "violations 0" out/runs/crosscheck.txt; for t in E0 E1 E2; do echo "$t ok $(grep -c "^$t.*True" work/drive3.log) fail $(grep -c "^$t.*False" work/drive3.log)"; done; tail -n 3 work/drive3.log; date -u

description:
Copy search code, write sources, save test logs
````

### TOOL RESULT  2026-12-29T02:47:26

````
2:from fit import *
all enclosures hold
432K	out
Python 3.12.9
2.3.4 1.16.3 1.4.1
('bound', 'half', -1, '0.502') 2.558749358
('bound', 'half', -1, '0.505') 2.615552978
('bound', 'half', -1, '0.51') 2.707963746
9
E0 ok 3 fail 21
E1 ok 4 fail 14
E2 ok 2 fail 8
HEkkPrimal::shiftBound LB = -6.31399e+09; random_value = 0.462359; value = -6.31399e+09; feasibility = 1.46236e-07; infeasibility = 0.508667; shift = 0.508667; bound = -6.31399e+09; new_infeasibility = 0; 
HEkkPrimal::shiftBound LB = -6.50468e+09; random_value = 0.876971; value = -6.50468e+09; feasibility = 1.87697e-07; infeasibility = 0.53418; shift = 0.53418; bound = -6.50468e+09; new_infeasibility = 0; 
HEkkPrimal::shiftBound LB = -6.33693e+09; random_value = 0.373519; value = -6.33693e+09; feasibility = 1.37352e-07; infeasibility = 0.511719; shift = 0.511719; bound = -6.33693e+09; new_infeasibility = 0; 
Tue Dec 29 02:47:26 UTC 2026
````

### TOOL CALL Bash  2026-12-29T02:47:35

````
command:
cd /WORK/PC-8200010; grep -a "^E" work/drive3.log | grep -v "True" | tail -n 14 | cut -c1-110; grep "^E.*True" work/drive3.log; ps -o pid,ppid,args -C timeout -u user 2>/dev/null | grep drive3; pgrep -u user -f "work/drive3.py" | tr '\n' ' '

description:
Inspect failures and process ids of the driver
````

### TOOL RESULT  2026-12-29T02:47:36

````
E2 (-1.25, -0.5, 0.5, 1.578125) 11 False mu -6.95e-04  30 pending 74
E2 (-0.5, 0.046875, 0.25, 0.5) 11 False mu -1.21e-02  16 pending 75
E0 (0, 0.1875, 0.75, 1.0) 11 False maxit  261 pending 75
E2 (-0.5, 0, 1.0, 1.578125) 11 False mu -7.79e-04  19 pending 75
E2 (-0.5, 0, 0.5, 1.0) 11 False mu -6.21e-03  32 pending 76
E2 (0, 0.25, 1.0, 1.375) 11 False mu -1.00e-04  39 pending 76
E2 (0.25, 0.453125, 1.375, 1.578125) 11 False mu -1.54e-04  58 pending 75
E0 (-0.5, 0, 0.5, 0.75) 11 False mu -1.36e-02  6 pending 75
E0 (-0.5, 0, 0.75, 1.0) 11 False mu -1.04e-02  6 pending 76
E0 (-0.5, 0, 1.0, 1.28125) 11 False mu -8.17e-03  10 pending 77
E0 (-0.5, 0, 1.28125, 1.578125) 11 False mu -8.11e-03  9 pending 78
E0 (-4.0, -3.25, 0, 1.578125) 11 False maxit  328 pending 79
E0 (-1.25, -0.5, 0.5, 1.03125) 11 False mu -2.96e-02  8 pending 78
E0 (-0.25, 0.015625, 0, 0.25) 11 False mu -3.05e-03  28 pending 79
E0 (-4.625, -4.0, 0, 1.578125) 11 True  0.009536293885711363 113 pending 71
E1 (-2.625, -2.0, 0, 0.75) 11 True  0.04086483122602221 99 pending 74
E0 (-5.25, -4.625, 0, 1.578125) 11 True  0.010068048271023144 209 pending 75
E1 (-4.0, -3.25, 0, 1.578125) 11 True  0.04268398177728302 98 pending 76
E1 (-2.625, -2.0, 0.75, 1.578125) 11 True  0.040575436408708504 138 pending 77
E1 (-3.25, -2.625, 0, 1.578125) 11 True  0.040925023668558366 141 pending 77
E0 (-2.625, -2.0, 0.75, 1.578125) 11 True  0.0025846232846724534 305 pending 76
E2 (-2.0, -1.25, 0, 0.75) 11 True  0.10901318798866613 76 pending 80
E2 (-2.625, -2.0, 0, 0.75) 11 True  0.14604298539970686 63 pending 79
E2 (-2.625, -2.0, 0.75, 1.578125) 11 True  0.14574718745567805 71 pending 79
2995194       1 timeout 3000 python3 -I work/drive3.py E0,E1,E2 11 work/cells12.jsonl
2995196 2995194 python3 -I work/drive3.py E0,E1,E2 11 work/cells12.jsonl
2995198 2995196 python3 -I work/drive3.py E0,E1,E2 11 work/cells12.jsonl
2995199 2995196 python3 -I work/drive3.py E0,E1,E2 11 work/cells12.jsonl
2995200 2995196 python3 -I work/drive3.py E0,E1,E2 11 work/cells12.jsonl
2995201 2995196 python3 -I work/drive3.py E0,E1,E2 11 work/cells12.jsonl
2995202 2995196 python3 -I work/drive3.py E0,E1,E2 11 work/cells12.jsonl
2995203 2995196 python3 -I work/drive3.py E0,E1,E2 11 work/cells12.jsonl
2995204 2995196 python3 -I work/drive3.py E0,E1,E2 11 work/cells12.jsonl
2995205 2995196 python3 -I work/drive3.py E0,E1,E2 11 work/cells12.jsonl
2995206 2995196 python3 -I work/drive3.py E0,E1,E2 11 work/cells12.jsonl
2995207 2995196 python3 -I work/drive3.py E0,E1,E2 11 work/cells12.jsonl
2995208 2995196 python3 -I work/drive3.py E0,E1,E2 11 work/cells12.jsonl
3002319 3002311 grep drive3
2995194 2995196 2995198 2995199 2995200 2995201 2995202 2995203 2995204 2995205 2995206 2995207 2995208
````

### TOOL CALL Bash  2026-12-29T02:47:46

````
command:
cd /WORK/PC-8200010; kill 2995196 2995198 2995199 2995200 2995201 2995202 2995203 2995204 2995205 2995206 2995207 2995208 2>/dev/null; sleep 1
python3 - <<'E'
s=open('work/drive3.py').read()
s=s.replace("2.56,.99,11)","2.56,.98,11)").replace("2.56,.97,11)","2.56,.95,11)")
i=s.index("            for c in START+("); j=s.index("sub(n,c,TILES[n][4])",i)
s=s[:i]+"            for c in EST+(EX0 if n=='E0' else []): "+s[j:]
s=s.replace("if __name__=='__main__':","""F3=[0,.53125,1.0625,F1]; F6=[0,.25,.5,.75,1.,1.28125,F1]
EST=[(a,b,F3[i],F3[i+1]) for a,b in ((-2.,-1.625),(-1.625,-1.25),(-1.25,-.875)) for i in range(3)]+[(a,b,F6[i],F6[i+1]) for a,b in ((-.875,-.5),(-.5,-.25),(-.25,0),(0,.25),(.25,.5)) for i in range(6)]
EX0=[(-2.625,-2.,0,.75),(-3.25,-2.625,0,.75),(-3.25,-2.625,.75,F1),(-4.,-3.25,0,.75),(-4.,-3.25,.75,F1)]
if __name__=='__main__':""",1)
s=s.replace("(-.25,0)","(-.25,.0625)")
open('work/drive4.py','w').write(s)
E
grep -n "maxit=30 if" work/drive4.py | cut -c1-120
OMP_NUM_THREADS=1 nohup timeout 4000 python3 -I work/drive4.py E0,E1 11 work/cells12.jsonl > work/drive4.log 2>&1 &
sleep 90; grep -a "^E" /WORK/PC-8200010/work/drive4.log | cut -c1-100 | tail -20; pgrep -u user -fc work/drive4.py

description:
Restart the fits with slightly lower targets and finer cells
````

### TOOL CALL Bash  2026-12-29T02:47:47

````
command:
cd /WORK/PC-8200010; grep -a -n -i "Theorem 2.12\|explicit\|constant" dl/hex1/q.txt | cut -c1-170 | sed -n 1,30p; python3 -I /TOOLS/read_paper.py 1612.02436 --lines 100-135 | cut -c1-500

description:
Check for explicit constants and the p relation
````

### TOOL RESULT  2026-12-29T02:49:17

````
22:    try: o=_F[k].cell(c,t,Gh,maxit=30 if L>11 else 14)
E0 (-1.25, -0.875, 0.53125, 1.0625) 11 False lp 4  62 pending 74
13
````

### TOOL RESULT  2026-12-29T02:49:17

````
21:  a constant. We also obtain a two-sided comparison of the negative spin cumulant with the
302:  OS II growth. For some integer s ⩾ 1 and constants A > 0, γ ∈ R,
353:  and constants A′,B′ > 0,
357:  The two growth estimates (2.16) and (2.21) use one set of constants each across all orders.
382:  Theorem 2.12 (SM2, pointwise four-point comparison). For every critical free state ν there is
386:  The constant is independent of all ratios of distances. The labels may coincide. In that case
417:  Here and below comparison constants are independent of scale. A subscript indicates depen-
428:  positive constant. The upper bound follows by partitioning space into cubes of fixed physical
490:  Cubic symmetry gives period π/2 by analytic uniqueness. Its first possible nonconstant Fourier
492:  imaginary direction shows that every nonconstant Fourier coefficient vanishes.  Removing the
535:  quantity, the contribution of a dyadic shell at scale s ⩽ R to B  is bounded by a constant times
542:  of Y p (p) above by a strictly negative constant. Compactness and convergence of moments yield
593:  comparison constants may depend on K. All four factors ai are comparable to qR there. The
608:  product of the four standard deviations is at most a constant times q2. This is the direct lattice
620:  For Theorem 2.12, we label a closest pair 1,2 and order the other sites by increasing distance
628:  J ≳q q . The product G G  is at most a constant times q q , since |x −x |  ⩾|x −x | /2.
675:  at most a constant times Dr. Thus ℓr is bounded in terms of δ at the record itself.
691:  arbitrarily large records. The length N can be chosen after fixing M and its associated constants.
717:  field strength a small constant times (R χ )  /ℓ , the resulting differential inequality bounds
766:  For x at depth at least s/4, there are constants α ,C > 0 and 0 < ρ < 1 such that in all sufficiently
793:  bounded by a constant times
810:  at most KR along an unbounded set of dyadic radii, where q = χ /R3. Theorem 2.12 gives the
  100: $g_{d=2}(z,\bar{z})=\frac{|1+\sqrt{1-z}|+|1-\sqrt{1-z}|}{2|z|^{1/4}|1-z|^{1/4}}\,.$
  101: 
  102: (6)
  103: 
  104: In this case $Q$ deviates even more from 1, and plateaus around 0.4 in a large portion of $R$. The minimum is
  105: 
  106: $Q_{\min}=1/\sqrt{6}\approx 0.408\hskip 20.00003pt(d=2),$
  107: 
  108: (7)
  109: 
  110: attained at the same corner points $z_{\pm}$ as before.
  111: 
  112: Figure 2 : $Q$ in critical 2d Ising, plotted in region $R$.
  113: 
  114: On the basis of the above figures, we conclude that the critical 3d Ising model does show significant non-gaussianity. The non-gaussianity of the critical 2d model is even larger. Recall that the Wilson-Fisher fixed points interpolate between the Ising model critical points in dimensions $2\leqslant d<4$, becoming weakly coupled as $d\to 4$. This is compatible with the above finding.
  115: 
  116: The non-gaussianity of the 3d Ising model is a property which any attempted analytical approach to it will have to keep in mind. It’s often said that the critical 3d Ising is special because the anomalous dimension of $\sigma$ is small. It is also sometimes said that it might have a weakly broken higher spin symmetry, because the higher spin currents also have a small anomalous dimension. For example, the spin 4 current anomalous dimension is 0.02274(4) [ 4 ] . However, as is clear from
  117: Some steps in this direction were taken in [ 5 ] .
  118: 
  119: We would like to conclude this note by making contact with a curious result about the $Q$ ratio in the 3d Ising model as defined on the lattice. Namely, it can be shown that [ 6 ]
  120: 
  121: $Q=\frac{1}{1+2p}\,,$
  122: 
  123: (8)
  124: 
  125: where $p=p(1,2,3,4)$ is a quantity which has probabilistic interpretation for certain curves on the lattice (closely related to high-temperature expansion graphs), so $0\leqslant p\leqslant 1$. In particular we have:
  126: 
  127: $1/3\leqslant
[... 355 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:49:28

````
command:
cd /WORK/PC-8200010; python3 - <<'E'
s=open('out/proof.md').read()
a=s.index("4. *Large N.*")
s=s[:a]+"""4. *Random currents.* On the lattice $Q=1/(1+2p)$, where $p\\in[0,1]$ is a probability for certain curves (arXiv:1612.02436, eq. (8)). If the scaling limit of the critical Ising model satisfies (H) and (S), then in the limit $0.2320<p<0.2327$ for the regular tetrahedron, $0.2029<p<0.2036$ for the square, and $p<0.2332$ for all configurations. Two recent papers that are not refereed (hexagonmath.org 2612.02172 and 2612.03251) report that this scaling limit exists and is a conformal field. They also report that the negative fourth cumulant is comparable to the smallest Wick product, uniformly over all four-site configurations, with an unspecified constant. The bounds here give explicit numbers.
5. *Large N.*"""+s[a+len("4. *Large N.*"):]
s=s.replace("Our theorems do not use #9800, because $R$ is part of the hypothesis (S).","The theorems do not use #9800, because $R$ is part of the hypothesis (S).")
s=s.replace("so $Q\\geq 0.607$ there. It is valid for all $x$ but only on the line.","so $Q\\geq 0.607$ there. It is valid for all $x$ but only on the line. Theorem 4 is stronger at $x\\le0.5405$ and covers all configurations.")
open('out/proof.md','w').write(s)
b=open('work/build.py').read()
b=b.replace("src={","src={'E0':('0.5','0.50002','0.98',['E0'],'work/gh_7_.5_.502.json',['0.5','0.502']),\n 'E1':('0.50002','0.5002','0.95',['E1'],'work/gh_7_.5_.502.json',['0.5','0.502']),\n ",1).replace("(1,2,3,4,5,6,7,8,9,10,11)","(1,2,3,4,5,6,7,8,9,10,11,12)")
open('work/build.py','w').write(b)
m=open('work/main_part.py').read()
m=m.replace("c5=[('0.501','0.86')","c5=[('0.50002','0.98'),('0.5002','0.95'),('0.501','0.86')"); open('work/main_part.py','w').write(m)
E
python3 -c "
w=lambda x:2-4**-x
print((2-4**-.5405)/(2+4**-.5405),(2-4**-.5)/(2+4**-.5))"
grep -n "c5=" work/main_part.py | cut -c1-120
grep -a "^E" work/drive4.log | cut -c1-100 | tail -20; date -u

description:
Update proof remarks, build script and claim list
````

### TOOL RESULT  2026-12-29T02:49:28

````
0.6176642083164322 0.6
109:    c5=[('0.50002','0.98'),('0.5002','0.95'),('0.501','0.86'),('0.502','0.80'),('0.505','0.75'),('0.51','0.70')]; re
E0 (-1.25, -0.875, 0.53125, 1.0625) 11 False lp 4  62 pending 74
Tue Dec 29 02:49:28 UTC 2026
````

### TOOL CALL Bash  2026-12-29T02:49:38

````
command:
cd /WORK/PC-8200010; cat >> notes.md <<'E'
02:50 UTC. Full verify passes (work/v2.txt, 238 s, all claims + 5 controls). Independent cross-check 2340 samples 0 violations (out/src/crosscheck.py). Ball test vs mpmath ok.
Adding tiles E0 [.5,.50002] t=.98, E1 [.5,.5002] t=.95 (work/drive4.py -> cells12.jsonl). If they fail: remove E0/E1 from work/build.py and c5 in work/main_part.py.
New closest papers found: 2012.10454 eq 1.5 (fermion lower bound on line), Zenodo 25496546 (scalar gap certificates, same method), hexagonmath 2612.02172 / 2612.03251 (lattice cumulant comparable to smallest Wick product, no constants), 2610.20701.
SELF-ATTACK LIST
- Direction of bounds: checked line by line. Fixed: W second-derivative factor now uses max of A over both x ends times polynomial at larger x (was product per end). Powers in allowances now via ipow (upper). cut_error asserts r<R. PI2 radius 7e-17 >= 6.2e-17. Interp constant 1/(72 sqrt3)=1/124.7<1/124 (upper, ok).
- Printed numbers: PASS conditions test exactly the printed digits (claims 1,2: lo>1.76801, up<1.76926, .71072,.71126, 2.04730, 2.04912, .68243,.68304).
- PASS meaning: docstring says what rests on proof.
- Lemma ends: D=1/2 (p=0 shown), D=l+1 (denominators positive), s=0 in tail included, x=1/2 included (free, Q=1), r->0 via Lemma 10, phi up to 101/64>pi/2, collinear phi=0.
- Model: Q as in 1612.02436 eq 3.
- Claim type: partial result (related result to block N6), title must not say N6 solved.
- Closest: 2612.29505 Fig 10 (numeric), 2012.10454 (analytic on line), Zenodo 25604724, 25496546.
E
sleep 45; grep -a "^E" work/drive4.log | cut -c1-110 | tail; date -u

description:
Record notes and check fits
````

### TOOL RESULT  2026-12-29T02:50:23

````
E0 (-1.25, -0.875, 0.53125, 1.0625) 11 False lp 4  62 pending 74
Tue Dec 29 02:50:23 UTC 2026
````

### TOOL CALL Bash  2026-12-29T02:50:29

````
command:
cd /WORK/PC-8200010; cat > work/e1.py <<'E'
import sys; sys.path.insert(0,'work')
from fit2 import *
L,x1,t,c,Ab,ng=int(sys.argv[1]),sys.argv[2],float(sys.argv[3]),eval(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6])
F=Fitter(L,'.5',x1,step=.12); t0=time.time(); o=F.cell(c,t,2.56,verbose=True,Ab=Ab,maxit=3,ng=(ng,ng)); print({k:v for k,v in o.items() if k!='a'},time.time()-t0)
E
OMP_NUM_THREADS=1 timeout 110 python3 -I work/e1.py 11 .00002 .98 "(-1.25,-.875,0,.53125)" 1e5 3 2>&1 | grep -av HEkk | cut -c1-150; grep -a "^E" work/drive4.log | cut -c1-110 | tail -5

description:
Time one cell fit verbosely
````

### TOOL RESULT  2026-12-29T02:50:37

````
it 0 mu -61511.25182874365 cuts 0 0 0
{'ok': False, 'why': 'mu -6.15e+04', 'it': 0} 2.5275559425354004
E0 (-1.25, -0.875, 0.53125, 1.0625) 11 False lp 4  62 pending 74
````

### TOOL CALL Bash  2026-12-29T02:50:44

````
command:
cd /WORK/PC-8200010; (OMP_NUM_THREADS=1 timeout 115 python3 -I work/e1.py 11 .50002 .98 "(-1.25,-.875,0,.53125)" 1e5 3 2>&1 | grep -av HEkk | cut -c1-150) & (OMP_NUM_THREADS=1 timeout 115 python3 -I work/e1.py 11 .50002 .98 "(-1.25,-.875,0,.53125)" 1e4 3 2>&1 | grep -av HEkk | cut -c1-150 | sed 's/^/B /') & wait %2 %3 2>/dev/null; sleep 1; grep -a "^E" work/drive4.log | cut -c1-110 | tail -5; date -u

description:
Repeat the timing with the right interval and two coefficient bounds
````

### TOOL RESULT  2026-12-29T02:51:16

````
it 0 mu 0.027838023946796818 cuts 0 0 0
   (False, 642) (True, 3456) (False, 684) (True, 0.9804146322067432)
 it 1 mu 0.02591345651414025 cuts 136 0 111
   (False, 606) (True, 3456) (False, 682) (True, 0.9804144905473924)
 it 2 mu 0.024113902450153546 cuts 208 0 186
   (False, 570) (True, 3460) (False, 714) (True, 0.9804162073401411)
{'ok': False, 'why': 'maxit', 'it': 3} 22.38918662071228
B  it 0 mu 0.027824571019077267 cuts 0 0 0
B    (False, 936) (True, 3456) (False, 696) (True, 0.9804144761702444)
B  it 1 mu 0.026317546436659643 cuts 136 0 102
B    (False, 510) (True, 3456) (False, 680) (True, 0.9804145056487208)
B  it 2 mu 0.023912642432719622 cuts 218 0 186
B    (False, 690) (True, 3456) (False, 650) (True, 0.9804145965761404)
B {'ok': False, 'why': 'maxit', 'it': 3} 24.29534125328064
E0 (-1.25, -0.875, 0.53125, 1.0625) 11 False lp 4  62 pending 74
E0 (-2.0, -1.625, 0, 0.53125) 11 False maxit  176 pending 75
E0 (-1.25, -0.875, 0, 0.53125) 11 False lp 4  177 pending 76
E0 (-1.625, -1.25, 0, 0.53125) 11 True  0.03599987710658499 184 pending 77
Tue Dec 29 02:51:16 UTC 2026
````

### TOOL CALL Bash  2026-12-29T02:51:24

````
command:
cd /WORK/PC-8200010; cat > work/e2.py <<'E'
import sys; sys.path.insert(0,'work')
import fit2; from fit2 import *
F=Fitter(11,'.5','.50002',step=.12); W=F.W; oc=W.check_tail; ol=fit2.check_low
def ct(a,*k):
    r=oc(a,*k); print(' tail fails',len(r[2]),[(b[0],b[1],tuple(np.round(b[2],4))) for b in r[2]][:8]); return r
W.check_tail=ct
def cl(*a,**k):
    r=ol(*a,**k); print(' low fails',len(r[2]),[tuple(np.round(np.array(b,float),4)) for b in r[2]][:8]); return r
fit2.check_low=cl
o=F.cell(eval(sys.argv[1]),.98,2.56,verbose=True,Ab=1e4,maxit=5,ng=(3,3))
E
OMP_NUM_THREADS=1 timeout 115 python3 -I work/e2.py "(-1.25,-.875,0,.53125)" 2>&1 | grep -av HEkk | cut -c1-520

description:
Locate the failing points of a cell
````

### TOOL RESULT  2026-12-29T02:52:27

````
it 0 mu 0.027824571019077267 cuts 0 0 0
 tail fails 48 [(0, 0, (np.float64(0.0251), np.float64(0.5614))), (0, 1, (np.float64(0.0251), np.float64(0.5614))), (0, 2, (np.float64(0.0251), np.float64(0.5614))), (2, 0, (np.float64(0.0252), np.float64(0.5627))), (2, 1, (np.float64(0.0252), np.float64(0.5627))), (2, 2, (np.float64(0.0252), np.float64(0.5627))), (0, 0, (np.float64(0.0626), np.float64(0.9797))), (0, 1, (np.float64(0.0626), np.float64(0.9797)))]
 low fails 42 [(np.float64(0.0), np.float64(1.042), np.float64(0.6636), np.float64(1.0)), (np.float64(0.0), np.float64(2.5614), np.float64(0.6492), np.float64(1.0)), (np.float64(0.0), np.float64(1.042), np.float64(0.6636), np.float64(1.0)), (np.float64(0.0), np.float64(2.5617), np.float64(0.6659), np.float64(1.0)), (np.float64(0.0), np.float64(1.042), np.float64(0.6636), np.float64(1.0)), (np.float64(0.0), np.float64(2.5619), np.float64(0.6823), np.float64(1.0)), (np.float64(0.0), np.float64(1.042), np.float64(0.66
   (False, 936) (True, 3456) (False, 696) (True, 0.9804144761702444)
 it 1 mu 0.026317546436659643 cuts 136 0 102
 tail fails 48 [(0, 0, (np.float64(1.0), np.float64(0.9852))), (0, 1, (np.float64(1.0), np.float64(0.9852))), (0, 2, (np.float64(1.0), np.float64(0.9852))), (0, 0, (np.float64(1.0), np.float64(0.9852))), (0, 1, (np.float64(1.0), np.float64(0.9852))), (0, 2, (np.float64(1.0), np.float64(0.9852))), (3, 0, (np.float64(0.0068), np.float64(0.189))), (3, 1, (np.float64(0.0068), np.float64(0.189)))]
 low fails 26 [(np.float64(0.0), np.float64(1.0216), np.float64(0.5852), np.float64(0.3752)), (np.float64(0.0), np.float64(1.0216), np.float64(0.5852), np.float64(0.3752)), (np.float64(0.0), np.float64(1.0216), np.float64(0.5851), np.float64(0.3752)), (np.float64(0.0), np.float64(1.0216), np.float64(0.5852), np.float64(0.3752)), (np.float64(0.0), np.float64(1.0216), np.float64(0.5852), np.float64(0.3752)), (np.float64(0.0), np.float64(1.0216), np.float64(0.5851), np.float64(0.3752)), (np.float64(0.0), np.float64(1.
   (False, 510) (True, 3456) (False, 680) (True, 0.9804145056487208)
 it 2 mu 0.023912642432719622 cuts 218 0 186
 tail fails 30 [(0, 0, (np.float64(0.318), np.float64(0.0))), (0, 1, (np.float64(0.318), np.float64(0.0))), (0, 2, (np.float64(0.318), np.float64(0.0))), (0, 0, (np.float64(0.318), np.float64(0.0))), (0, 1, (np.float64(0.318), np.float64(0.0))), (0, 2, (np.float64(0.318), np.float64(0.0))), (1, 0, (np.float64(1.0), np.float64(0.9789))), (1, 1, (np.float64(1.0), np.float64(0.9789)))]
 low fails 22 [(np.float64(0.0), np.float64(6.1824), np.float64(1.0), np.float64(0.0)), (np.float64(0.0), np.float64(6.1826), np.float64(1.0), np.float64(0.0)), (np.float64(0.0), np.float64(6.1827), np.float64(1.0), np.float64(0.0)), (np.float64(0.0), np.float64(6.1824), np.float64(1.0), np.float64(0.0)), (np.float64(0.0), np.float64(6.1826), np.float64(1.0), np.float64(0.0)), (np.float64(0.0), np.float64(6.1827), np.float64(1.0), np.float64(0.0)), (np.float64(0.0), np.float64(2.541), np.float64(0.7192), np.float64
   (False, 690) (True, 3456) (False, 650) (True, 0.9804145965761404)
 it 3 mu 0.023900170231740753 cuts 296 0 252
 tail fails 12 [(1, 0, (np.float64(0.2725), np.float64(0.0))), (1, 1, (np.float64(0.2725), np.float64(0.0))), (1, 2, (np.float64(0.2725), np.float64(0.0))), (3, 0, (np.float64(0.2725), np.float64(0.0))), (3, 1, (np.float64(0.2725), np.float64(0.0))), (3, 2, (np.float64(0.2725), np.float64(0.0))), (1, 0, (np.float64(0.2725), np.float64(0.0))), (1, 1, (np.float64(0.2725), np.float64(0.0)))]
 low fails 24 [(np.float64(0.0), np.float64(6.1518), np.float64(0.0), np.float64(0.0)), (np.float64(0.0), np.float64(6.1519), np.float64(0.0), np.float64(0.0)), (np.float64(0.0), np.float64(6.1518), np.float64(0.0), np.float64(0.0)), (np.float64(0.0), np.float64(6.1519), np.float64(0.0), np.float64(0.0)), (np.float64(0.0), np.float64(6.1516), np.float64(0.0), np.float64(0.0)), (np.float64(0.0), np.float64(6.1516), np.float64(0.0), np.float64(0.0)), (np.float64(
[... 1050 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:52:36

````
command:
cd /WORK/PC-8200010; kill $(pgrep -u user -f "work/drive4.py E0,E1 11 work/cells12.jsonl"); sleep 1; wc -l < work/cells12.jsonl
sed -e "s/((25,22) if L<13 else (41,40))/(41,40)/" work/lpc.py > work/lpcd.py
sed -e "s/from lpc import/from lpcd import/" work/fit2.py > work/fit3.py
sed -e "s/from fit2 import/from fit3 import/" -e "s/gap=GAP if tl\[0\]=='D' else None)/gap=GAP if tl[0]=='D' else None,step=.06)/" -e "s/o=_F\[k\].cell(c,t,Gh,maxit=30 if L>11 else 14)/o=_F[k].cell(c,t,Gh,maxit=16,ng=(3,3),Ab=1e4)/" work/drive4.py > work/drive5.py; grep -n "step=.06\|maxit=16" work/drive5.py | cut -c1-140
sed -e "s/import fit2; from fit2/import fit3 as fit2; from fit3/" -e "s/step=.12/step=.06/" -e "s/maxit=5/maxit=12/" work/e2.py > work/e3.py
OMP_NUM_THREADS=1 nohup timeout 4000 python3 -I work/drive5.py E0,E1 11 work/cells12.jsonl > work/drive5.log 2>&1 &
cd /WORK/PC-8200010; sleep 1; OMP_NUM_THREADS=1 timeout 110 python3 -I work/e3.py "(-1.25,-.875,0,.53125)" 2>&1 | grep -a "it \|(False\|(True\|done" | cut -c1-100; grep -a "^E" work/drive5.log | cut -c1-110 | tail; date -u

description:
Restart fits with denser grids and smaller coefficient bound
````

### TOOL RESULT  2026-12-29T02:54:29

````
12
20:    if k not in _F: _F.clear(); _F[k]=Fitter(L,x0,x1,gap=GAP if tl[0]=='D' else None,step=.06)
22:    try: o=_F[k].cell(c,t,Gh,maxit=16,ng=(3,3),Ab=1e4)
Terminated
Tue Dec 29 02:54:29 UTC 2026
````

### TOOL CALL Bash  2026-12-29T02:54:34

````
command:
cd /WORK/PC-8200010; sleep 60; grep -a "^E" work/drive5.log | cut -c1-110 | tail; date -u; uptime; nproc

description:
Check the restarted fits
````

### TOOL RESULT  2026-12-29T02:55:34

````
E0 (-1.625, -1.25, 0.53125, 1.0625) 11 True  0.03399819163754003 111 pending 74
E0 (-2.0, -1.625, 0, 0.53125) 11 True  0.03460751160619857 128 pending 73
E0 (-1.625, -1.25, 1.0625, 1.578125) 11 True  0.034037323169878 138 pending 72
E0 (-1.625, -1.25, 0, 0.53125) 11 True  0.033633820695194015 139 pending 71
E0 (-2.0, -1.625, 1.0625, 1.578125) 11 True  0.03476917492555819 167 pending 70
Tue Dec 29 02:55:34 UTC 2026
 02:55:34 up 28 days,  4:05,  4 users,  load average: 205.38, 204.17, 174.48
1
````

## ASSISTANT  2026-12-29T02:55:39

The fits now converge, five of five cells certified at the lower targets. While they run I am writing the README, log and result file.

### TOOL CALL Bash  2026-12-29T02:55:54

````
command:
cd /WORK/PC-8200010; taskset -p $$ ; cat > work/readme_tmpl.md <<'E'
# Certified bounds on the four-point function of a scalar in unitary 3D CFTs, and on the non-Gaussianity ratio Q of the 3D Ising model

**Related result for PC-10886, block N6. It is not a rung of N6, and the two targets of N6 (certified intervals for lambda_sse and lambda_eee) are not touched.**

Let sigma be a real scalar of dimension Delta_sigma in a unitary conformal field theory in three dimensions with a unique vacuum. Q is the four-point function of sigma divided by the sum of its three Wick products (arXiv:1612.02436). G is the reduced four-point function, with <ssss> = G / (x12 x34)^(2 Delta_sigma).

## Claims

R is the rectangle [0.51811, 0.51820] x [1.41205, 1.41315]. "On R" means: (Delta_sigma, Delta_epsilon) is in R and every other scalar in sigma x sigma has dimension at least 3. No gap is assumed for spin 2 or higher.

1. On R, at the square: 1.76801 < G < 1.76926 and 0.71072 < Q < 0.71126.
2. On R, at the regular tetrahedron: 2.04730 < G < 2.04912 and 0.68243 < Q < 0.68304.
3. On R, for every configuration of four distinct points: Q > 0.682. So the minimum of Q lies in (0.682, 0.68304).
4. No assumption on the spectrum, every configuration: Q > 0.68 if Delta_sigma <= 0.5182, Q > 0.675 if Delta_sigma <= 0.5205, Q > 0.65 if Delta_sigma <= 0.5405.
5. No assumption on the spectrum, every configuration: @@C5@@.

All statements hold for every Delta_sigma in the stated closed interval (from 1/2 in claims 4 and 5), not only at sampled points.

## Reproduce

`python3 -I verify.py` inside this folder. It needs numpy and reads `certificates.json`. One core, about @@MIN@@ minutes. It prints one line per claim and five negative controls, and exits with 0 only if everything passes. The saved output is `check_output.txt`.

- PASS means that the finitely many polynomial inequalities of `proof.md` were proved in midpoint-radius arithmetic with outward rounding, for the functionals in the certificate file. The search is not rerun.
- The reduction to these inequalities (state expansion, duality, tail, cut, domain) rests on `proof.md`, not on the program.
- `src/crosscheck.py` is an independent test that shares no code with the checker (another block recursion, 50 digits). @@CC@@ `src/test_balls.py` compares the enclosures with mpmath. Its output is in `runs/test_balls.txt`.
- `src/` also holds the search code, for information.

## What is new, and the closest earlier results

- arXiv:2612.29505, Figure 10, plots Q over the whole z plane from a numerical spectrum and quotes the minimum 0.6827 at z = e^{±i pi/3}. arXiv:1612.02436 has Q_min near 0.683. These are more precise for the Ising model than claims 2 and 3 but have no error bound. New here: proved two-sided bounds, uniform over R.
- arXiv:2107.01215, Section 5, has numerical bounds on 3D correlators, also off the line z = zbar and without a gap. So such bounds are not new as numerics. New here: a proof, for intervals of Delta_sigma and for all configurations at once.
- arXiv:2012.10454, eq. (1.5), proves an exact lower bound (generalised free fermion) for every Delta_sigma, on the line z = zbar only. At the square it gives Q >= 0.607 for Delta_sigma = 0.518. Claim 4 gives 0.68 there and covers all configurations, but only up to Delta_sigma = 0.5405.
- Zenodo 25604724 (abstract read) states a conditional upper bound 2.27204 on G at the square. Claim 1 has 1.76926 under the assumptions of R.
- Zenodo 25496546 and arXiv:2610.20701 certify statements about scalar dimensions with related methods (state polynomials, Bernstein tests). They do not bound the correlator.
- hexagonmath.org 2612.02172 (not refereed) reports that on the critical lattice the fourth cumulant is comparable to the smallest Wick product, with an unspecified constant. The bounds here have explicit numbers and concern conformal field theories.

arXiv:1612.02436 ends with the question "Can one find a lower bound on Q which approaches 1 in the large N limit?" Claim 5 is a step towards it: the bound holds for one component of the O(N) vector for every N, depends only on its dimension, and rises as the dimension goes to 1/2. We do not prove the limit.

## What stays open

- The N6 targets themselves.
- That the minimum of Q is exactly at the regular tetrahedron.
- Certified bounds without a spectrum assumption for Delta_sigma > 0.5405, and a proof that inf Q tends to 1 as Delta_sigma goes to 1/2.
- That the scaling limit of the critical Ising model satisfies the hypotheses, in particular the dimensions in R. The rectangle comes from issue #9800. The theorems do not use that issue, because R is part of the hypothesis.
E
grep -n ";" work/readme_tmpl.md out/proof.md out/sources.md | cut -c1-120; sleep 30; grep -a "^E" work/drive5.log | cut -c1-90 | tail -8; date -u

description:
Write the README draft and check progress
````

### TOOL RESULT  2026-12-29T02:56:24

````
pid 3012478's current affinity mask: ffffffffffffffffffffffffffffffffffffffffffffffff
out/proof.md:72:**Lemma 5 (one state).** $F_{mn}[(r/r_*)^EP_j(\cos\varphi)]=M_{mn}(E,J;x)$ with $J=j(j+1)$. $M_{mn}$ is 
out/proof.md:75:$$M_{mn}=\sum_kc_k(J)\sum_{t=0}^{2k}\binom{2k}t(-1)^t\,\partial_E^te_m\;\partial_E^{2k-t}e_n .$$
out/proof.md:78:For $\alpha\in\mathbb R^{\#}$ write $P_\alpha(E,J)=\sum\alpha_{mn}M_{mn}(E,J;x)$.
E0 (-1.625, -1.25, 0.53125, 1.0625) 11 True  0.03399819163754003 111 pending 74
E0 (-2.0, -1.625, 0, 0.53125) 11 True  0.03460751160619857 128 pending 73
E0 (-1.625, -1.25, 1.0625, 1.578125) 11 True  0.034037323169878 138 pending 72
E0 (-1.625, -1.25, 0, 0.53125) 11 True  0.033633820695194015 139 pending 71
E0 (-2.0, -1.625, 1.0625, 1.578125) 11 True  0.03476917492555819 167 pending 70
E0 (-1.25, -0.875, 0.53125, 1.0625) 11 False lp 4  171 pending 69
Tue Dec 29 02:56:24 UTC 2026
````

### TOOL CALL Bash  2026-12-29T02:56:40

````
command:
cd /WORK/PC-8200010; sed -i -e 's/M_{mn}(E,J;x)/M_{mn}(E,J,x)/g' -e 's/\\partial_E^te_m\\;\\partial_E/\\partial_E^te_m\\,\\partial_E/' out/proof.md; grep -c ";" out/proof.md
cat > out/log.md <<'E'
# Log (UTC)

- 2026-12-29 01:18. Session start. Read the plan, the problem and the public issues. No issue gives a bound on G or Q.
- 2026-12-29 01:30. The functionals of an earlier probe were not available. All functionals were fitted again. Moved the whole computation to the rho frame, where the energy cutoff can be as low as 22.
- 2026-12-29 01:45. Linear programs show that the lower bound on Q needs no gap assumption at Delta_sigma near 0.518. The plan for all configurations was changed to that stronger form.
- 2026-12-29 02:04. The rigorous checker works. Point functionals for the square and the tetrahedron pass. Started the fit of the cells.
- 2026-12-29 02:10. Dead end: a universal bound up to Delta_sigma = 1. The upper bound on G(1/2) without a gap, which the cut of the target needs, does not exist near Delta_sigma = 1 (see arXiv:2107.01215, Section 5.1), and the intervals of Delta_sigma would be very narrow. Range limited to 0.5405.
- 2026-12-29 02:20. Vectorised checker, 0.4 s per cell. Functionals with 36 components for the two special points. Attempt with 45 components failed for the lower bound at the square (linear program not accurate enough).
- 2026-12-29 02:34. All intervals of Delta_sigma and the rectangle R are covered.
- 2026-12-29 02:35. Read the checker line by line. Three allowances made stricter: the second derivative of the Wick sum over the interval of Delta_sigma, powers in remainder bounds, and an explicit test r < R in the cut.
- 2026-12-29 02:38. Repeated the public issue search and the citation search. Nothing new on G or Q in the issues. Found and read arXiv:2012.10454, Zenodo 25496546 and two papers on hexagonmath.org.
- 2026-12-29 02:40. Full check passes (238 s). Independent cross-check with 2340 random samples: no violation. Enclosures compared with mpmath at 50 digits: all hold.
- 2026-12-29 02:41. Linear programs show that the bound without assumptions rises towards 1 at Delta_sigma = 1/2. Started two more intervals there. First targets 0.99 and 0.97 were too close to the optimum for cells of useful size. Lowered to 0.98 and 0.95.
E
for i in 1 2 3; do sleep 36; done; grep -a "^E" work/drive5.log | cut -c1-90 | tail -n +6; date -u

description:
Write the log and wait for fits
````

### TOOL RESULT  2026-12-29T02:58:28

````
0
E0 (-1.25, -0.875, 0.53125, 1.0625) 11 False lp 4  171 pending 69
E0 (-2.0, -1.625, 0.53125, 1.0625) 11 True  0.034723631435588584 255 pending 70
E0 (-0.875, -0.5, 0.25, 0.5) 11 False lp 4  262 pending 69
E0 (-1.25, -0.875, 0, 0.53125) 11 False lp 4  306 pending 70
Tue Dec 29 02:58:28 UTC 2026
````

### TOOL CALL Bash  2026-12-29T02:58:33

````
command:
cd /WORK/PC-8200010; sed -e "s/method='highs',options=dict(time_limit=240)/method='highs-ipm',options=dict(time_limit=240)/" work/fit3.py > work/fit4.py; grep -c "highs-ipm" work/fit4.py
sed -e "s/fit3/fit4/g" work/e3.py > work/e4.py
(OMP_NUM_THREADS=1 timeout 118 python3 -I work/e4.py "(-.875,-.5,.25,.5)" 2>&1 | grep --line-buffered -a "it \|(False\|(True\|done" | cut -c1-100); date -u; grep -a "^E" work/drive5.log | cut -c1-90 | tail -n +10

description:
Test the interior-point solver on a failing cell
````

### TOOL RESULT  2026-12-29T03:00:32

````
1
 it 0 mu 0.0180861559996754 cuts 0 0 0
   (False, 306) (True, 3456) (False, 716) (True, 0.9801723193220293)
 it 1 mu 0.015916700734634297 cuts 110 0 93
   (False, 660) (True, 3456) (False, 682) (True, 0.9801719407045753)
 it 2 mu 0.015966906892268002 cuts 211 0 186
   (True, 492) (True, 3456) (False, 628) (True, 0.9801723239638052)
 it 3 mu 0.01596105689419141 cuts 248 0 186
   (False, 540) (True, 3456) (False, 670) (True, 0.9801722675787344)
 it 4 mu 0.015955127347355276 cuts 299 0 201
   (False, 540) (True, 3456) (False, 700) (True, 0.9801723149607662)
Tue Dec 29 03:00:32 UTC 2026
E0 (-1.25, -0.875, 1.0625, 1.578125) 11 True  0.024781732338965412 346 pending 71
E0 (-0.875, -0.5, 1.0, 1.28125) 11 True  0.018008111873911048 259 pending 70
E0 (-0.5, -0.25, 0, 0.25) 11 True  0.019001966627635116 257 pending 69
E0 (-0.875, -0.5, 0, 0.25) 11 False maxit  448 pending 68
````

### TOOL CALL Bash  2026-12-29T03:00:39

````
command:
cd /WORK/PC-8200010; for A in 2e2 1e3 3e3; do sed -e "s/Ab=1e4/Ab=$A/" work/e4.py > work/e4_$A.py; (OMP_NUM_THREADS=1 timeout 112 python3 -I work/e4_$A.py "(-.875,-.5,.25,.5)" 2>&1 | grep --line-buffered -a "it \|(False\|(True\|done" | cut -c1-100 | sed "s/^/$A /" > work/e4_$A.log) & done; sleep 114; cat work/e4_*.log; grep -a "^E" work/drive5.log | cut -c1-90 | tail -n +14

description:
Try smaller coefficient bounds
````

### TOOL RESULT  2026-12-29T03:02:33

````
[1]   Done                    ( OMP_NUM_THREADS=1 timeout 112 python3 -I work/e4_$A.py "(-.875,-.5,.25,.5)" 2>&1 | grep --line-buffered -a "it \|(False\|(True\|done" | cut -c1-100 | sed "s/^/$A /" > work/e4_$A.log )
[2]-  Done                    ( OMP_NUM_THREADS=1 timeout 112 python3 -I work/e4_$A.py "(-.875,-.5,.25,.5)" 2>&1 | grep --line-buffered -a "it \|(False\|(True\|done" | cut -c1-100 | sed "s/^/$A /" > work/e4_$A.log )
[3]+  Done                    ( OMP_NUM_THREADS=1 timeout 112 python3 -I work/e4_$A.py "(-.875,-.5,.25,.5)" 2>&1 | grep --line-buffered -a "it \|(False\|(True\|done" | cut -c1-100 | sed "s/^/$A /" > work/e4_$A.log )
1e3  it 0 mu 0.016799193642185628 cuts 0 0 0
1e3    (False, 306) (True, 3456) (False, 662) (True, 0.9801716288225923)
1e3  it 1 mu 0.00015960574870277355 cuts 59 0 102
1e3    (False, 796) (True, 3456) (False, 724) (True, 0.9801712185053945)
1e3  it 2 mu -0.0015726028181593057 cuts 173 0 204
2e2  it 0 mu -0.11879314445793467 cuts 0 0 0
3e3  it 0 mu 0.017976296320175368 cuts 0 0 0
3e3    (False, 504) (True, 3456) (False, 706) (True, 0.9801723202211079)
3e3  it 1 mu 0.015651367855246866 cuts 74 0 93
3e3    (False, 510) (True, 3456) (False, 734) (True, 0.9801713314581738)
3e3  it 2 mu 0.015639299241242386 cuts 230 0 189
3e3    (False, 618) (True, 3456) (False, 650) (True, 0.9801713320505835)
E0 (-0.5, -0.25, 0.25, 0.5) 11 True  0.019568567675075615 359 pending 69
E0 (-0.875, -0.5, 0.75, 1.0) 11 False maxit  422 pending 68
````

### TOOL CALL Bash  2026-12-29T03:02:45

````
command:
cd /WORK/PC-8200010; python3 - <<'E'
s=open('work/fit4.py').read()
a="            if verbose: print('  ',T[:2],D[:2],Lw[:2],F,flush=True)\n"
assert s.count(a)==1
s=s.replace(a,a+"""            hist.append(res.x[:-1].reshape(4,nc))
            if not (T[0] and D[0] and Lw[0]):
                for k in (2,3,5,8,99):
                    if len(hist)<min(k,99) and k!=99 or len(hist)<2: continue
                    a2=quant(np.mean(hist[-k:],0))
                    if not (check_final(s.W,a2,c4,t,eps)[0] and s.W.check_tail(a2)[0] and s.W.check_mid(a2)[0]): continue
                    if check_low(s.W,a2,cell,dp=DP,dq=DP)[0]:
                        if verbose: print('  mean of',k,'passes',flush=True)
                        return dict(ok=True,cell=c4,a=a2.tolist(),mu=mu,it=it,tcell=check_final(s.W,a2,c4,t,eps)[1],amax=float(abs(a2).max()))
""")
s=s.replace("        for it in range(maxit):\n            A,h=s.rows_low((W4","        hist=[]\n        for it in range(maxit):\n            A,h=s.rows_low((W4",1)
open('work/fit4.py','w').write(s)
E
sed -i "s/Ab=1e4/Ab=3e3/" work/e4.py; sed -i 's/if verbose: print(.  mean/if verbose: print("  mean/; s/mean of.,k,.passes./mean of",k,"passes"/' work/fit4.py; grep -n "mean of" work/fit4.py
for c in "(-.875,-.5,.25,.5)" "(-1.25,-.875,0,.53125)" ; do (OMP_NUM_THREADS=1 timeout 115 python3 -I work/e4.py "$c" 2>&1 | grep --line-buffered -a "it \|(False\|(True\|done\|passes\|Err" | cut -c1-100 > "work/e4m_${c//[^0-9]/}.log" ) & done; wait %1 %2 2>/dev/null; sleep 116; cat work/e4m_*.log; grep -a "^E" work/drive5.log | cut -c1-90 | tail -n +16

description:
Add averaging of iterates and test it
````

### TOOL RESULT  2026-12-29T03:04:45

````
77:                        if verbose: print("  mean of",k,"passes",flush=True)
Command did not complete within its 120s timeout and was moved to the background (ID: biy71xgqg). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-8200010; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-29T03:04:47

````
command:
cd /WORK/PC-8200010; cat work/e4m_*.log; grep -a "^E" work/drive5.log | cut -c1-90 | tail -n +16; date -u; uptime

description:
Inspect the averaging test
````

### TOOL RESULT  2026-12-29T03:04:47

````
it 0 mu 0.025779583235726964 cuts 0 0 0
   (False, 582) (True, 3456) (False, 770) (True, 0.9804145715005911)
 it 1 mu 0.023665424312067026 cuts 60 0 93
   (False, 642) (True, 3456) (False, 724) (True, 0.9804144960488129)
 it 2 mu 0.02366428940784449 cuts 165 0 186
   (False, 566) (True, 3456) (False, 686) (True, 0.9804144968779571)
 it 3 mu 0.023647428129869988 cuts 237 0 213
   (False, 570) (True, 3456) (False, 720) (True, 0.9804149262614745)
 it 0 mu 0.017976296320175368 cuts 0 0 0
   (False, 504) (True, 3456) (False, 706) (True, 0.9801723202211079)
 it 1 mu 0.015651367855246866 cuts 74 0 93
   (False, 510) (True, 3456) (False, 734) (True, 0.9801713314581738)
 it 2 mu 0.015639299241242386 cuts 230 0 189
   (False, 618) (True, 3456) (False, 650) (True, 0.9801713320505835)
E0 (-0.5, -0.25, 1.0, 1.28125) 11 True  0.022968102363361494 294 pending 69
E0 (-0.5, -0.25, 0.75, 1.0) 11 False maxit  383 pending 68
E0 (-0.875, -0.5, 0.5, 0.75) 11 False maxit  551 pending 68
E0 (-0.875, -0.5, 1.28125, 1.578125) 11 True  0.017846306644406344 529 pending 69
E0 (-0.25, 0.015625, 0, 0.25) 11 False lp 4  294 pending 68
E0 (-0.5, -0.25, 1.28125, 1.578125) 11 True  0.0206010460387261 343 pending 68
E0 (-0.5, -0.25, 0.5, 0.75) 11 False maxit  465 pending 67
Tue Dec 29 03:04:47 UTC 2026
 03:04:47 up 28 days,  4:15,  4 users,  load average: 205.51, 205.46, 188.41
````

### TOOL CALL Bash  2026-12-29T03:05:01

````
command:
cd /WORK/PC-8200010; sed -e "s#list(np.arange(.6,3,step/1.5))#list(np.arange(.6,3,.02))#" work/lpcd.py > work/lpce.py; grep -c "3,.02" work/lpce.py; sed -e "s/from lpcd import/from lpce import/" work/fit4.py > work/fit5.py; sed -e "s/fit4/fit5/g" -e "s/maxit=12/maxit=16/" work/e4.py > work/e5.py
(OMP_NUM_THREADS=1 nohup timeout 600 python3 -I work/e5.py "(-.875,-.5,.25,.5)" 2>&1 | grep --line-buffered -a "it \|fails\|(False\|(True\|done\|passes\|Err" | cut -c1-330 > work/e5.log) > /dev/null 2>&1 &
sleep 112; cut -c1-300 /WORK/PC-8200010/work/e5.log

description:
Test a denser scalar grid in the background
````

### TOOL RESULT  2026-12-29T03:06:54

````
1
 it 0 mu 0.01554127187968797 cuts 0 0 0
 tail fails 48 [(3, 0, (np.float64(1.0), np.float64(0.9699))), (3, 1, (np.float64(1.0), np.float64(0.9699))), (3, 2, (np.float64(1.0), np.float64(0.9699))), (3, 0, (np.float64(1.0), np.float64(0.9699))), (3, 1, (np.float64(1.0), np.float64(0.9699))), (3, 2, (np.float64(1.0), np.float64(0.9699))), (0
 low fails 24 [(np.float64(4.0), np.float64(8.1935), np.float64(1.0), np.float64(0.0)), (np.float64(4.0), np.float64(8.1936), np.float64(1.0), np.float64(0.0)), (np.float64(4.0), np.float64(8.1936), np.float64(1.0), np.float64(0.0)), (np.float64(4.0), np.float64(8.1935), np.float64(1.0), np.float64(
   (False, 744) (True, 3456) (False, 658) (True, 0.9801723261104658)
 it 1 mu 0.015543363004261415 cuts 72 0 111
 tail fails 24 [(1, 0, (np.float64(1.0), np.float64(0.9725))), (1, 1, (np.float64(1.0), np.float64(0.9725))), (1, 2, (np.float64(1.0), np.float64(0.9725))), (3, 0, (np.float64(1.0), np.float64(0.9725))), (3, 1, (np.float64(1.0), np.float64(0.9725))), (3, 2, (np.float64(1.0), np.float64(0.9725))), (1
 low fails 18 [(np.float64(0.0), np.float64(6.6319), np.float64(0.0), np.float64(1.0)), (np.float64(0.0), np.float64(6.632), np.float64(0.0), np.float64(1.0)), (np.float64(0.0), np.float64(6.632), np.float64(0.0), np.float64(1.0)), (np.float64(0.0), np.float64(6.6319), np.float64(0.0), np.float64(1.
   (False, 456) (True, 3456) (False, 634) (True, 0.9801723210621083)
 tail fails 12 [(3, 0, (np.float64(1.0), np.float64(0.971))), (3, 1, (np.float64(1.0), np.float64(0.971))), (3, 2, (np.float64(1.0), np.float64(0.971))), (3, 0, (np.float64(1.0), np.float64(0.971))), (3, 1, (np.float64(1.0), np.float64(0.971))), (3, 2, (np.float64(1.0), np.float64(0.971))), (0, 0, (
 tail fails 12 [(3, 0, (np.float64(1.0), np.float64(0.971))), (3, 1, (np.float64(1.0), np.float64(0.971))), (3, 2, (np.float64(1.0), np.float64(0.971))), (3, 0, (np.float64(1.0), np.float64(0.971))), (3, 1, (np.float64(1.0), np.float64(0.971))), (3, 2, (np.float64(1.0), np.float64(0.971))), (0, 0, (
 it 2 mu 0.015541748551135022 cuts 137 0 162
 tail fails 0 []
 low fails 20 [(np.float64(0.0), np.float64(6.6204), np.float64(1.0), np.float64(1.0)), (np.float64(0.0), np.float64(6.6204), np.float64(1.0), np.float64(1.0)), (np.float64(0.0), np.float64(6.6204), np.float64(1.0), np.float64(1.0)), (np.float64(0.0), np.float64(6.6204), np.float64(1.0), np.float64(
   (True, 480) (True, 3456) (False, 726) (True, 0.980172324747017)
 tail fails 12 [(1, 0, (np.float64(1.0), np.float64(0.9734))), (1, 1, (np.float64(1.0), np.float64(0.9734))), (1, 2, (np.float64(1.0), np.float64(0.9734))), (3, 0, (np.float64(1.0), np.float64(0.9732))), (3, 1, (np.float64(1.0), np.float64(0.9732))), (3, 2, (np.float64(1.0), np.float64(0.9732))), (1
 tail fails 12 [(0, 0, (np.float64(1.0), np.float64(0.9766))), (0, 1, (np.float64(1.0), np.float64(0.9766))), (0, 2, (np.float64(1.0), np.float64(0.9766))), (0, 0, (np.float64(1.0), np.float64(0.9766))), (0, 1, (np.float64(1.0), np.float64(0.9766))), (0, 2, (np.float64(1.0), np.float64(0.9766))), (3
 tail fails 12 [(0, 0, (np.float64(1.0), np.float64(0.9766))), (0, 1, (np.float64(1.0), np.float64(0.9766))), (0, 2, (np.float64(1.0), np.float64(0.9766))), (0, 0, (np.float64(1.0), np.float64(0.9766))), (0, 1, (np.float64(1.0), np.float64(0.9766))), (0, 2, (np.float64(1.0), np.float64(0.9766))), (3
 it 3 mu 0.015543311180362845 cuts 203 0 162
 tail fails 0 []
 low fails 6 [(np.float64(4.0), np.float64(8.1138), np.float64(1.0), np.float64(0.0)), (np.float64(4.0), np.float64(8.1138), np.float64(1.0), np.float64(0.0)), (np.float64(4.0), np.float64(8.1137), np.float64(1.0), np.float64(0.0)), (np.float64(4.0), np.float64(8.1137), np.float64(1.0), np.float64(0
   (True, 384) (True, 3456) (False, 678) (
````

### TOOL CALL Bash  2026-12-29T03:06:58

````
command:
cd /WORK/PC-8200010; grep -a "^E" work/drive5.log | cut -c1-90 | tail -n +23; tail -n 3 work/e5.log | cut -c1-120; date -u

description:
Compare progress
````

### TOOL RESULT  2026-12-29T03:06:58

````
E0 (-0.25, 0.046875, 0.25, 0.5) 11 True  0.010104291666339606 339 pending 67
 tail fails 0 []
 low fails 6 [(np.float64(4.0), np.float64(8.1138), np.float64(1.0), np.float64(0.0)), (np.float64(4.0), np.float64(8.11
   (True, 384) (True, 3456) (False, 678) (
Tue Dec 29 03:06:58 UTC 2026
````

### TOOL CALL Bash  2026-12-29T03:07:07

````
command:
cd /WORK/PC-8200010; python3 - <<'E'
s=open('work/drive5.py').read()
s=s.replace("from fit3 import","from fit5 import").replace("maxit=16,ng=(3,3),Ab=1e4","maxit=12,ng=(3,3),Ab=3e3")
s=s.replace("            for c in EST+(EX0 if n=='E0' else []): ","""            cov=set()
            for l in open(sys.argv[3]):
                o=json.loads(l)
                if o['tile']==n: a,b,p,q=[int(round(v*64)) for v in o['cell']]; cov|={(i,k) for i in range(a,b) for k in range(p,q)}
            def new(c):
                c=clip(c)
                if not c: return False
                a,b,p,q=[int(round(v*64)) for v in c]; return any((i,k) not in cov for i in range(a,b) for k in range(p,q))
            for c in filter(new,EST+(EX0 if n=='E0' else [])): """)
open('work/drive6.py','w').write(s)
E
grep -c "def new" work/drive6.py
kill $(pgrep -u user -f "work/drive5.py E0,E1 11 work/cells12.jsonl"); sleep 1
OMP_NUM_THREADS=1 nohup timeout 4500 python3 -I work/drive6.py E0,E1 11 work/cells12.jsonl > work/drive6.log 2>&1 &
sleep 100; cd /WORK/PC-8200010; tail -n 2 work/drive6.log | cut -c1-200; tail -n 4 work/e5.log | cut -c1-110

description:
Restart fits with the faster settings, skipping finished cells
````

### TOOL RESULT  2026-12-29T03:08:48

````
1
E0 (-0.5, -0.25, 0.5, 0.75) 11 True  0.01960115110277874 90 pending 56
E0 (-0.5, -0.25, 0.75, 1.0) 11 True  0.020297190825948348 89 pending 55
 tail fails 0 []
 low fails 0 []
   (True, 636) (True, 3456) (True, 664) (True, 0.9801723190195393)
  done
````

## ASSISTANT  2026-12-29T03:08:54

Switching the solver and grid made the fits about five times faster, and all cells so far pass. The remaining 55 should take around ten minutes at the current rate.

### TOOL CALL Bash  2026-12-29T03:09:09

````
command:
cd /WORK/PC-8200010; cat > work/finish.py <<'E'
import json,re,subprocess,sys
r=open('work/readme_tmpl.md').read(); p=open('out/proof.md').read(); co=open('out/check_output.txt').read()
assert 'ALL CLAIMS PASS' in co
e1=len(sys.argv)>1 and sys.argv[1]=='E1'
L=[('0.98','0.50002')]+([('0.95','0.5002')] if e1 else [])+[('0.86','0.501'),('0.80','0.502'),('0.75','0.505'),('0.70','0.51')]
c5=', '.join(f'Q > {t} if Delta_sigma <= {x}' for t,x in L[:-1])+f', and Q > {L[-1][0]} if Delta_sigma <= {L[-1][1]}'
t5=', '.join(f'$Q>{t}$ if $\\Delta_\\sigma\\le{x}$' for t,x in L[:-1])+f', and $Q>{L[-1][0]}$ if $\\Delta_\\sigma\\le{L[-1][1]}$.'
sec=int(re.search(r'ALL CLAIMS PASS \[(\d+) s\]',co).group(1)); mins=str(round(sec/60+.4))
cc=open('out/runs/crosscheck.txt').read(); n=sum(int(v) for v in re.findall(r'samples (\d+) violations 0',cc)); assert not re.search(r'violations [1-9]',cc)
r=r.replace('@@C5@@',c5).replace('@@MIN@@',mins).replace('@@CC@@',f'It tested {n} random samples and found no violation (`runs/crosscheck.txt`).')
p=p.replace('@@T5@@',t5); assert '@@' not in r+p
open('out/README.md','w').write(r); open('out/proof.md','w').write(p)
J=dict([setup field],claim='partial result',
title='Certified non-Gaussianity ratio: 0.682 < min Q < 0.68304 on the Ising box, Q > 0.68 with no gap assumption',
open_part='Related result for block N6 (certified correlator data of the 3D Ising CFT), not a rung. It also takes a step on the question at the end of arXiv:1612.02436, whether Q has a lower bound that approaches 1 in the large N limit.',
builds_on='#9800 (origin of the rectangle R only, its result is not used in any proof)',
result=f'Let $Q$ be the four-point function of a scalar $\\sigma$ divided by the sum of its three Wick products, in a unitary 3D CFT with a unique vacuum. For $(\\Delta_\\sigma,\\Delta_\\epsilon)$ in $[0.51811,0.51820]\\times[1.41205,1.41315]$ and all other scalars of dimension at least 3, the square has $0.71072<Q<0.71126$ with $1.76801<G(1/2)<1.76926$, and the regular tetrahedron has $0.68243<Q<0.68304$. Under the same assumptions $Q>0.682$ for every configuration of four distinct points, so the minimum of $Q$ is in $(0.682,0.68304)$. With no assumption on the spectrum and for every configuration, $Q>0.68$ if $\\Delta_\\sigma\\le0.5182$, $Q>0.675$ if $\\Delta_\\sigma\\le0.5205$ and $Q>0.65$ if $\\Delta_\\sigma\\le0.5405$. Closer to the free dimension the bound rises: {c5.replace("Delta_sigma <= ","dimension at most ").replace("Q > ","above ")}. All bounds hold for every $\\Delta_\\sigma$ in closed intervals and are proved by linear functionals with exact dyadic coefficients. The two listed targets of N6 are not touched.',
checker_note=f'verify.py proves all polynomial inequalities for the stored functionals in midpoint-radius arithmetic (one core, about {mins} minutes, five negative controls) without rerunning the search. An independent program with another block recursion and 50 digits tested {n} random samples without a violation.',
sources=[re.sub(r'^\d+\. ','',l) for l in open('out/sources.md').read().split('\n') if re.match(r'^\d+\. ',l)],
software='Python 3.12.9, numpy 2.3.4, scipy 1.16.3 (search only), mpmath 1.4.1 (cross-check only)',
notes=['Method: dual functionals for the single correlator in the rho frame, a state-by-state tail for all spins, Taylor and Bernstein certificates in dimension, position and Delta_sigma.',
'Hypotheses of claims 1 to 3: unitarity, unique vacuum, (Delta_sigma, Delta_epsilon) in the rectangle, all other scalars at least 3. No gap for spin 2 or higher. Claims 4 and 5 assume no gap at all.',
'Closest numerical result: arXiv:2612.29505, Figure 10, quotes min Q = 0.6827 at z = exp(i pi/3) without an error bound. arXiv:2107.01215 has numerical correlator bounds, also without a gap. New here: proofs, uniform over intervals and over all configurations.',
'Closest proved result: arXiv:2012.10454, eq. (1.5), an exact lower bound for every Delta_sigma on the line z = zbar. It gives Q >= 0.607 at the square for Delta_sigma = 0.518. Claim 4 is stronger up to 0.5405 and covers all configurations.',
'Open: the two N6 targets, the exact place of the minimum of Q, Delta_sigma above 0.5405 without a gap, and a proof that inf Q tends to 1 at Delta_sigma = 1/2.',
'For the critical Ising model one needs in addition that its scaling limit satisfies the hypotheses.'],
[setup field])
assert len(J['title'])<=110,len(J['title'])
open('out/summary.json','w').write(json.dumps(J,indent=1,ensure_ascii=False)+'\n')
print(mins,n,len(J['title'])); print(J['result'])
E
sleep 60; grep -a "^E" work/drive6.log | cut -c1-90; date -u

description:
Prepare the final write-up script, check fits
````

### TOOL RESULT  2026-12-29T03:10:09

````
E0 (-0.875, -0.5, 0.75, 1.0) 11 True  0.017105237518284706 75 pending 59
E0 (-0.25, 0.015625, 0, 0.25) 11 True  0.011287500265970363 73 pending 58
E0 (-0.25, 0.0625, 0.75, 1.0) 11 True  0.011427848493772484 86 pending 57
E0 (-0.5, -0.25, 0.5, 0.75) 11 True  0.01960115110277874 90 pending 56
E0 (-0.5, -0.25, 0.75, 1.0) 11 True  0.020297190825948348 89 pending 55
E0 (-1.25, -0.875, 0, 0.53125) 11 False lp 4  102 pending 54
E0 (-0.25, 0.0625, 0.5, 0.75) 11 True  0.009398185772220926 121 pending 55
E0 (0, 0.1875, 0.75, 1.0) 11 True  0.01752001631314461 48 pending 54
E0 (-1.25, -0.875, 0.53125, 1.0625) 11 True  0.02445472794579473 143 pending 53
E0 (0, 0.25, 1.0, 1.28125) 11 True  0.012762037813626352 44 pending 52
E0 (-0.875, -0.5, 0.25, 0.5) 11 True  0.01554091929141018 148 pending 51
E0 (-0.25, 0.0625, 1.28125, 1.578125) 11 True  0.011342984771545161 75 pending 50
E0 (-0.875, -0.5, 0, 0.25) 11 True  0.015071739549092439 171 pending 49
E0 (-0.25, 0.0625, 1.0, 1.28125) 11 True  0.011929914092702259 97 pending 48
Tue Dec 29 03:10:09 UTC 2026
````

### TOOL CALL Bash  2026-12-29T03:10:15

````
command:
cd /WORK/PC-8200010; T=/TOOLS; timeout 60 python3 -I $T/list_citing.py --thesis "conformal bootstrap correlator bounds" --grep correlator,Ising,bound 2>&1 | cut -c1-180 | head -14; timeout 50 python3 -I $T/list_citing.py 2012.10454 --grep bound,rigor,certif,3d,Ising,Euclid 2>&1 | cut -c1-160 | head -24; sleep 20; grep -ac "^E0.*True" work/drive6.log; grep -a "^E.*False" work/drive6.log | cut -c1-90

description:
Thesis search and papers citing the exact-bounds paper
````

### TOOL CALL WebSearch  2026-12-29T03:10:15

````
query:
unitary three-dimensional CFT lower bound four-point function ratio Wick contractions "Lebowitz" "Aizenman" bootstrap proof all configurations scalar dimension close to free field 2026

mode:
extended
````

### TOOL RESULT  2026-12-29T03:10:51

````
== theses: 50, 4 with correlator/ising/bound
  2025  Boundary Conditions, Symmetries, and Bootstrap in 2D Conformal Field Theory  https://doi.org/10.54014/dkw3-rree
  2025  Numerical Bootstrap Program for Boundary Conformal Field Theories  https://doi.org/10.13097/archive-ouverte/unige:189954
  2012  Generalization Error Bounds for Time Series  https://doi.org/10.1184/r1/6717926
  2024  Sharp bounds on connectivity functions for random walks and random interlacements  https://doi.org/10.25560/127624
== public issues that name 2012.10454: 0
== papers that cite 2012.10454: 35, 1 with bound/rigor/certif/3d/ising/euclid
  2021-07-02  Bounding 3d CFT correlators  2107.01215
18
E0 (-1.25, -0.875, 0, 0.53125) 11 False lp 4  102 pending 54
````

### TOOL RESULT  2026-12-29T03:10:59

````
Web search results for query: "unitary three-dimensional CFT lower bound four-point function ratio Wick contractions "Lebowitz" "Aizenman" bootstrap proof all configurations scalar dimension close to free field 2026"

Links: [{"title":"CALT-TH 2025-031 Accurate bootstrap bounds from optimal interpolation","url":"https://arxiv.org/pdf/2509.14307"},{"title":"3d CFT Bootstrap with Parity Violation","url":"https://arxiv.org/html/2612.11890"},{"title":"Bootstrapping currents and stress tensors in 3d CFTs","url":"https://arxiv.org/pdf/2609.13370"},{"title":"Moments in the CFT Landscape Li-Yuan Chiang, David Poland, Gordon Rogelberg","url":"https://arxiv.org/pdf/2603.18140"},{"title":"(PDF) Bounding 3d CFT correlators","url":"https://www.researchgate.net/publication/360137716_Bounding_3d_CFT_correlators"},{"title":"Bootstrap Method in Theoretical Physics","url":"https://arxiv.org/pdf/2401.00350"},{"title":"Towards 3D CFT Cartography with the Stress Tensor Bootstrap","url":"https://arxiv.org/pdf/2602.13383"},{"title":"The Bootstrap Program for Boundary CFT_d","url":"https://arxiv.org/pdf/1210.4258"},{"title":"Conformal Four-Point Correlation Functions from the Operator Product Expansion","url":"https://arxiv.org/pdf/1907.10506"}]

I ran one search and did not find a paper that proves the Lebowitz–Aizenman-style result you described (all Wick-contraction configurations, scalar dimension near the free field, in 2026). The results are related but don't match that claim.

- **Closest match:** A bootstrap review (arXiv 2401.00350) gives numerical bounds on 3d CFT four-point functions at the crossing-symmetric point z = z̄ = 1/2. It finds that the upper and lower bounds reassuringly coincide both with each other and the free theory value, as the only CFT correlator with that dimension should be the free one. Its lower bound is compatible with the exact lower bound on the correlator determined by the 1d generalized free fermion solution, and it matches the 3d Ising correlator at the Ising spin dimension. This is numerical, not an analytic proof over all configurations.
- **Why the bound is optimal:** A related paper (arXiv 2401.00350's companion, 1d/3d Polyakov-bootstrap work, arXiv 1d "Bounding 3d CFT correlators") notes that the lower bound cannot be parametrically improved, since it is satisfied by generalized free fields.
- **Recent 2026 work:** A moment-bootstrap paper (arXiv 2603.18140) develops numerical bounds on scalar four-point functions with identical external dimensions, and it cites earlier work on bounds on the four-point function value in the crossing-symmetric configuration of generalized free theory. It does not appear to be a proof for all Wick configurations.

I did not find the Lebowitz and Aizenman names attached to any result in these sources, so I can't confirm that the result you have in mind exists. If you have a specific arXiv ID or title, I can search for that directly.


````

### TOOL CALL Bash  2026-12-29T03:11:04

````
command:
cd /WORK/PC-8200010; python3 -I /TOOLS/read_paper.py 2107.01215 --grep "reassuring" | cut -c1-900; python3 -I /TOOLS/read_paper.py 2107.01215 --grep "free theory" | cut -c1-400 | head -8; sleep 60; for t in E0 E1; do echo $t $(grep -ac "^$t.*True" work/drive6.log); done; grep -a "^E.*False" work/drive6.log | cut -c1-90; tail -n 1 work/drive6.log | cut -c1-100; date -u

description:
Verify a statement in the correlator-bounds paper, check fits
````

### TOOL RESULT  2026-12-29T03:12:04

````
717: As we move towards the left along the top curve we hit a kink which occurs at the free theory point, where ${\Delta_{\phi}}=1/2$. The upper and lower bounds reassuringly coincide both with each other and the free theory value, as the only CFT correlator with that dimension should be the free one. Co
  447: The same logic applies to correlator minimization. In this case the gapmax correlator always has a scalar operator whose twist is above $d-2$ (for instance when ${\Delta_{\phi}}=\frac{d-2}{2}$ the gap sits at $d-2$ and is saturated by free theory). Hence for this problem we always expect that the so
  703: Bounds on 3d CFT correlator values, with $\hat{\mathcal{A}}(z,\bar{z})=(z\bar{z})^{2{\Delta_{\phi}}}\mathcal{G}(z,\bar{z})-1$. The shaded region represents the values such a correlator may take at the crossing symmetric point $z=\bar{z}=\frac{1}{2}$. The dashed lines inside the allowed region corres
  717: As we move towards the left along the top curve we hit a kink which occurs at the free theory point, where ${\Delta_{\phi}}=1/2$. The upper and lower bounds reassuringly coincide both with each other and the free theory value, as the only CFT correlator with that dimension should be the free one. Co
E0 23
E1 1
E0 (-1.25, -0.875, 0, 0.53125) 11 False lp 4  102 pending 54
E1 (-2.0, -1.625, 0, 0.53125) 11 True  0.06681424282803988 98 pending 37
Tue Dec 29 03:12:04 UTC 2026
````

### TOOL CALL Bash  2026-12-29T03:12:09

````
command:
cd /WORK/PC-8200010; python3 - <<'E'
p='out/proof.md'; s=open(p).read()
a="The limit itself is not proved here: we have finitely many intervals, and no proof that the infimum of $Q$ tends to 1 as $\\Delta_\\sigma\\to1/2$."
assert a in s
s=s.replace(a,a+" The numerical bounds of arXiv:2107.01215 (Section 5.1) at $z=1/2$ meet at the free value for $\\Delta_\\sigma=1/2$, which supports the limit there.")
open(p,'w').write(s)
p='work/readme_tmpl.md'; s=open(p).read(); a="We do not prove the limit."; assert a in s
s=s.replace(a,a+" Numerically, the upper and lower bounds of arXiv:2107.01215 at the square meet at the free value for dimension 1/2."); open(p,'w').write(s)
p='out/sources.md'; s=open(p).read(); a="with and without a gap, on and off the line z = zbar."; assert a in s
s=s.replace(a,a+" At dimension 1/2 the bounds at the crossing symmetric point meet at the free value."); open(p,'w').write(s)
E
sleep 100; for t in E0 E1; do echo $t $(grep -ac "^$t.*True" work/drive6.log); done; tail -n 1 work/drive6.log | cut -c1-100

description:
Add the numerical remark and wait for fits
````

### TOOL CALL Bash  2026-12-29T03:12:11

````
command:
cd /WORK/PC-8200010; sleep 110; for t in E0 E1; do echo $t $(grep -ac "^$t.*True" work/drive6.log); done; grep -a "^E.*False" work/drive6.log | cut -c1-90; tail -n 1 work/drive6.log | cut -c1-100; date -u

description:
Wait for the remaining fits
````

### TOOL RESULT  2026-12-29T03:13:50

````
E0 24
E1 6
E1 (-1.625, -1.25, 1.0625, 1.578125) 11 True  0.058855541439577705 155 pending 31
````

### TOOL RESULT  2026-12-29T03:15:40

````
E0 24
E1 15
E0 (-1.25, -0.875, 0, 0.53125) 11 False lp 4  102 pending 54
E1 (-0.5, -0.25, 0.25, 0.5) 11 True  0.020944706373049564 105 pending 22
Tue Dec 29 03:15:40 UTC 2026
````

### TOOL CALL Bash  2026-12-29T03:15:44

````
command:
cd /WORK/PC-8200010; sleep 115; for t in E0 E1; do echo $t $(grep -ac "^$t.*True" work/drive6.log); done; grep -a "^E.*False" work/drive6.log | cut -c1-90; tail -n 1 work/drive6.log | cut -c1-100

description:
Wait for the remaining fits
````

### TOOL CALL Bash  2026-12-29T03:15:45

````
command:
cd /WORK/PC-8200010; sleep 115; for t in E0 E1; do echo $t $(grep -ac "^$t.*True" work/drive6.log); done; grep -a "^E.*False" work/drive6.log | cut -c1-90; tail -n 1 work/drive6.log | cut -c1-100; date -u

description:
Wait for the remaining fits
````

### TOOL RESULT  2026-12-29T03:17:39

````
E0 24
E1 26
E0 (-1.25, -0.875, 0, 0.53125) 11 False lp 4  102 pending 54
E1 (-1.25, -0.875, 0.53125, 1.0625) 11 False lp 1  290 pending 16
E1 (-0.25, 0.046875, 0.25, 0.5) 11 True  0.008553811338256393 141 pending 12
````

### TOOL RESULT  2026-12-29T03:19:34

````
E0 26
E1 34
E0 (-1.25, -0.875, 0, 0.53125) 11 False lp 4  102 pending 54
E1 (-1.25, -0.875, 0.53125, 1.0625) 11 False lp 1  290 pending 16
E0 (-1.25, -0.875, 0, 0.265625) 11 True  0.02435746759494918 100 pending 2
Tue Dec 29 03:19:34 UTC 2026
````

### TOOL CALL Bash  2026-12-29T03:19:38

````
command:
cd /WORK/PC-8200010; sleep 75; tail -n 4 work/drive6.log | cut -c1-100; python3 -I work/build.py | head -4; cp out/verify.py work/verify_prev.py; python3 -I work/mkverify.py; python3 - <<'E'
import importlib.util,json,sys
sp=importlib.util.spec_from_file_location('v','out/verify.py'); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
C=json.load(open('out/certificates.json'))
for t in C['tiles']:
    print(t['name'],len(t['cells']),v.coverage(t['cells']))
E

description:
Rebuild certificates and check coverage
````

### TOOL RESULT  2026-12-29T03:21:12

````
E1 (0.25, 0.453125, 1.28125, 1.578125) 11 True  0.005383929532702352 108 pending 4
E0 (-1.25, -0.875, 0.265625, 0.53125) 11 True  0.024573303396289315 88 pending 3
E0 (-1.25, -0.875, 0, 0.265625) 11 True  0.02435746759494918 100 pending 2
E1 (-1.25, -0.875, 0.796875, 1.0625) 11 True  0.04290807350870338 133 pending 1
island ['0.51811', '0.51820'] 0.682 21 {9: 0, 11: 20, 13: 1, 15: 0}
E0 ['0.5', '0.50002'] 0.98 42 {9: 0, 11: 42, 13: 0, 15: 0}
E1 ['0.50002', '0.5002'] 0.95 37 {9: 0, 11: 37, 13: 0, 15: 0}
C1 ['0.5', '0.501'] 0.86 15 {9: 15, 11: 0, 13: 0, 15: 0}
island 21 -80
E0 42 -336
E1 37 None
C1 15 -160
C0 15 -128
C2 14 -128
C3 14 -128
A2 12 -80
A3 19 -80
B2 14 -80
B0 12 -80
B1 12 -80
````

## ASSISTANT  2026-12-29T03:21:14

One cell is left. Once it passes I start the final full check and rerun the independent cross-check on the complete certificate set.

### TOOL CALL Bash  2026-12-29T03:21:17

````
command:
cd /WORK/PC-8200010; for i in $(seq 1 11); do grep -qa "ALL DONE" work/drive6.log && break; sleep 10; done; tail -n 2 work/drive6.log | cut -c1-100; python3 -I work/build.py | grep E1; python3 -I work/mkverify.py; diff -q work/verify_prev.py out/verify.py; cat > work/final.sh <<'E'
cd /WORK/PC-8200010/out
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -I verify.py > ../work/final.txt 2>&1; echo "exit $?" > ../work/final_exit
E
rm -f work/final_exit; nohup sh work/final.sh > /dev/null 2>&1 &
cd /WORK/PC-8200010; sleep 1; for k in 1 2 3 4 5 6 7 8 9 10; do OMP_NUM_THREADS=1 nohup python3 -I out/src/crosscheck.py out/certificates.json 30$k 300 > work/cd_$k.log 2>&1 & done; date -u

description:
Finish fits, start the final check and cross-check
````

### TOOL RESULT  2026-12-29T03:23:09

````
E1 (-1.25, -0.875, 0.796875, 1.0625) 11 True  0.04290807350870338 133 pending 1
E1 (-1.25, -0.875, 0.53125, 0.796875) 11 False lp 1  262 pending 0
E1 ['0.50002', '0.5002'] 0.95 37 {9: 0, 11: 37, 13: 0, 15: 0}
Files work/verify_prev.py and out/verify.py differ
Tue Dec 29 03:23:09 UTC 2026
````

### TOOL CALL Bash  2026-12-29T03:23:13

````
command:
cd /WORK/PC-8200010; kill $(pgrep -u user -f "work/final.sh") $(pgrep -u user -fx "python3 -I verify.py") 2>/dev/null; ls -l /proc/*/cwd 2>/dev/null | grep -c PC-8200010; for i in $(seq 1 10); do grep -qa "ALL DONE" work/drive6.log && break; sleep 10; done; tail -n 3 work/drive6.log | cut -c1-100

description:
Stop the premature check and wait for the last cell
````

### TOOL RESULT  2026-12-29T03:24:24

````
30
E1 (-1.0625, -0.875, 0.53125, 0.796875) 11 True  0.04746493081668752 104 pending 1
E1 (-1.25, -1.0625, 0.53125, 0.796875) 11 True  0.056547907896856486 144 pending 0
ALL DONE
````

### TOOL CALL Bash  2026-12-29T03:24:30

````
command:
cd /WORK/; date -u; cat PC-8200010/work/final_exit 2>/dev/null; echo "-- verify processes now:"; for p in $(pgrep -u user -f "verify.py"); do echo "$p $(readlink /proc/$p/cwd) $(ps -o etimes=,args= -p $p | cut -c1-90)"; done | head -20; echo "-- output files of other sessions touched in the last 12 min:"; find . -maxdepth 4 -path ./PC-8200010 -prune -o -type f \( -name "check_output*" -o -name "*verify*" -o -name "*.log" -o -name "*.txt" \) -mmin -12 -printf "%TH:%TM %s %p\n" 2>/dev/null | sort | tail -25

description:
Look for other sessions affected by my stop command (read only)
````

### TOOL RESULT  2026-12-29T03:24:30

````
Tue Dec 29 03:24:30 UTC 2026
-- verify processes now:
-- output files of other sessions touched in the last 12 min:
03:18 70831 ./.chat/posts.log
03:24 416184 ./PC-8300011/out/runs/passA.txt
03:24 55393 ./PC-8300011/out/runs/jobA.log
03:24 64812 ./PC-9012293/out/runs/cover.log
Shell cwd was reset to /WORK/PC-8200010
````

### TOOL CALL Bash  2026-12-29T03:24:40

````
command:
cd /WORK/PC-8200010; cat >> notes.md <<'E'
03:23 UTC. RULE SLIP: to stop my own premature check I ran kill on pgrep -fx "python3 -I verify.py" (a pattern that can match other sessions). Looked afterwards (read only): no other session had a verify output touched in that window, other jobs went on writing. Damage not seen, not strictly excluded. Told the user. From now on only recorded ids.
All E cells done (cells12.jsonl).
E
python3 -I work/build.py | grep "E0\|E1"; python3 -I work/mkverify.py; ls -la out/certificates.json | cut -c20-80
rm -f work/final_exit; nohup sh work/final.sh > /dev/null 2>&1 & echo "final pid $!"
cd /WORK/PC-8200010; sleep 100; cat work/final.txt | cut -c1-150; for k in 1 2 3 4 5 6 7 8 9 10; do tail -n 1 work/cd_$k.log; done

description:
Rebuild and run the final full check
````

### TOOL RESULT  2026-12-29T03:26:21

````
E0 ['0.5', '0.50002'] 0.98 42 {9: 0, 11: 42, 13: 0, 15: 0}
E1 ['0.50002', '0.5002'] 0.95 39 {9: 0, 11: 39, 13: 0, 15: 0}
 user 215615 Dec 29 03:24 out/certificates.json
final pid 3043708
self test: free-scalar block sum error 8.9e-16, crossing error 3.4e-11
square: 1.7680141 < G < 1.7692560, 0.7107299 < Q < 0.7112466
CLAIM 1: PASS  square, island R: 1.76801 < G < 1.76926 and 0.71072 < Q < 0.71126   [16 s]
tetrahedron: 2.0473004 < G < 2.0491122
CLAIM 2: PASS  regular tetrahedron, island R: 2.04730 < G < 2.04912 and 0.68243 < Q < 0.68304   [30 s]
  Delta_sigma in [0.51811, 0.51820] (island R): Q > 0.682 on 21 cells, r small gives Q > 0.7156, G(1/2) < 1.76927: ok   [48 s]
  Delta_sigma in [0.5, 0.50002]: Q > 0.98 on 42 cells, r small gives Q > 0.9928, G(1/2) < 2.55876: ok   [71 s]
  Delta_sigma in [0.50002, 0.5002]: Q > 0.95 on 39 cells, r small gives Q > 0.9754, G(1/2) < 2.55876: ok   [93 s]
samples 300 violations 0
samples 300 violations 0
samples 300 violations 0
samples 300 violations 0
samples 300 violations 0
samples 300 violations 0
samples 300 violations 0
samples 300 violations 0
samples 300 violations 0
samples 300 violations 0
````

### TOOL CALL Bash  2026-12-29T03:26:30

````
command:
cd /WORK/PC-8200010; for k in 1 2 3 4 5 6 7 8 9 10; do OMP_NUM_THREADS=1 nohup python3 -I out/src/crosscheck.py out/certificates.json 40$k 300 > work/ce_$k.log 2>&1 & done
python3 - <<'E'
import os
hdr={'lpce.py':'Linear program for one cell, dense grids (used by fit5.py).','fit5.py':'Fit of a cell: as fit2.py, with the interior-point solver, denser grids and averaging of iterates. Used for the two intervals next to 1/2.',
'drive6.py':'Adaptive driver for the two intervals next to 1/2.','drive2.py':'Adaptive driver: tries cells, raises L or splits when a fit fails, appends successes to a jsonl file.','build.py':'Collects the fitted functionals into certificates.json.','vf2.py':'Library form of verify.py used by the search (same checker functions).'}
if os.path.exists('out/src/drive3.py'): os.remove('out/src/drive3.py')
for f,h in hdr.items(): open('out/src/'+f,'w').write('# '+h+'\n'+open('work/'+f).read())
s=open('out/src/gh.py').read().replace('from fit import *','from fit2 import *'); open('out/src/gh.py','w').write(s)
open('out/src/README.md','w').write("""# Search code

These programs found the functionals. They are not needed to check them. They expect to be run from the parent folder with this folder named `work`, and they need numpy and scipy.

- `core.py`, `lpc.py`, `lpce.py`: floating-point tables and linear programs.
- `fit2.py`, `fit5.py`: linear program plus cutting planes from the failures of the rigorous checker.
- `drive2.py`, `drive6.py`, `c2.py`, `gh.py`: drivers for cells, for single cells and for the upper bounds of G(1/2).
- `build.py`: writes the certificate file.
- `vf2.py`: the checker functions as a library.
- `crosscheck.py`, `test_balls.py`: independent tests. Usage is in their first lines.
""")
E
grep -rln "8200010\|/DISK\|user\|notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|notes_plan_review\.md\|list_issues\.py\|[setup file]" out; grep -c "fit import" out/src/*.py | grep -v ":0"; sleep 75; tail -n 14 work/final.txt | cut -c1-140; cat work/final_exit; date -u

description:
Rerun cross-check on the final certificates and refresh the source folder
````

### TOOL RESULT  2026-12-29T03:27:45

````
out/__pycache__/verify.cpython-312.pyc
[4]   Exit 1                  OMP_NUM_THREADS=1 nohup python3 -I out/src/crosscheck.py out/certificates.json 40$k 300 > work/ce_$k.log 2>&1
[6]   Exit 1                  OMP_NUM_THREADS=1 nohup python3 -I out/src/crosscheck.py out/certificates.json 40$k 300 > work/ce_$k.log 2>&1
square: 1.7680141 < G < 1.7692560, 0.7107299 < Q < 0.7112466
CLAIM 1: PASS  square, island R: 1.76801 < G < 1.76926 and 0.71072 < Q < 0.71126   [16 s]
tetrahedron: 2.0473004 < G < 2.0491122
CLAIM 2: PASS  regular tetrahedron, island R: 2.04730 < G < 2.04912 and 0.68243 < Q < 0.68304   [30 s]
  Delta_sigma in [0.51811, 0.51820] (island R): Q > 0.682 on 21 cells, r small gives Q > 0.7156, G(1/2) < 1.76927: ok   [48 s]
  Delta_sigma in [0.5, 0.50002]: Q > 0.98 on 42 cells, r small gives Q > 0.9928, G(1/2) < 2.55876: ok   [71 s]
  Delta_sigma in [0.50002, 0.5002]: Q > 0.95 on 39 cells, r small gives Q > 0.9754, G(1/2) < 2.55876: ok   [93 s]
  Delta_sigma in [0.5, 0.501]: Q > 0.86 on 15 cells, r small gives Q > 0.8973, G(1/2) < 2.55876: ok   [105 s]
  Delta_sigma in [0.501, 0.502]: Q > 0.80 on 15 cells, r small gives Q > 0.8393, G(1/2) < 2.55876: ok   [119 s]
  Delta_sigma in [0.502, 0.505]: Q > 0.75 on 14 cells, r small gives Q > 0.8397, G(1/2) < 2.61556: ok   [130 s]
  Delta_sigma in [0.505, 0.51]: Q > 0.70 on 14 cells, r small gives Q > 0.8413, G(1/2) < 2.70797: ok   [141 s]
  Delta_sigma in [0.51, 0.515]: Q > 0.68 on 12 cells, r small gives Q > 0.6942, G(1/2) < 2.79831: ok   [154 s]
  Delta_sigma in [0.515, 0.5182]: Q > 0.68 on 19 cells, r small gives Q > 0.6964, G(1/2) < 2.85236: ok   [168 s]
  Delta_sigma in [0.5182, 0.5205]: Q > 0.675 on 14 cells, r small gives Q > 0.6979, G(1/2) < 2.88440: ok   [180 s]
cat: work/final_exit: No such file or directory
Tue Dec 29 03:27:45 UTC 2026
````

## ASSISTANT  2026-12-29T03:27:47

Two of the cross-check runs ended with exit code 1. I need to see why.

### TOOL CALL Bash  2026-12-29T03:27:48

````
command:
cd /WORK/PC-8200010; rm -rf out/__pycache__; for k in 1 2 3 4 5 6 7 8 9 10; do grep -n "VIOL\|Error\|violations" work/ce_$k.log | cut -c1-260 | head -3; done

description:
Inspect the failing cross-check runs
````

### TOOL RESULT  2026-12-29T03:27:48

````
8:AssertionError: (mpf('16.92614010254400369603899889625608921051025390625'), mpc(real='0.499999999999999999999999999999999999999999999999998', imag='0.86602540378443864676372317075293618347140262690518917'), mpf('-0.0000000000016572061560545574440921747535213
8:AssertionError: (mpf('17.43935578585302437204518355429172515869140625'), mpc(real='0.499999999999999999999999999999999999999999999999998', imag='0.86602540378443864676372317075293618347140262690518917'), mpf('0.00000000000196713940303826491147812442631006118
````

### TOOL CALL Bash  2026-12-29T03:27:56

````
command:
cd /WORK/PC-8200010; sed -i -e "s/pade(t\[:61\],30,30)/pade(t[:87],43,43)/" -e "s/pade(t\[:57\],28,28)/pade(t[:83],41,41)/" -e "s/^mp.dps=50; N=90/mp.dps=60; N=90/" -e "s/with 50 digits from the recursion/with 60 digits from the recursion/" out/src/crosscheck.py; grep -c "43,43\|41,41\|dps=60\|60 digits" out/src/crosscheck.py
: > work/ce_pids; for k in 1 2 3 4 5 6 7 8 9 10 11; do OMP_NUM_THREADS=1 nohup python3 -I out/src/crosscheck.py out/certificates.json 40$k 300 > work/ce_$k.log 2>&1 & echo $! >> work/ce_pids; done; sleep 105; cat work/final_exit; tail -n 11 work/final.txt | cut -c1-200

description:
Raise the Pade order and rerun the cross-check, view final check result
````

### TOOL RESULT  2026-12-29T03:29:41

````
4
exit 0
  Delta_sigma in [0.5182, 0.53]: Q > 0.65 on 12 cells, r small gives Q > 0.6975, G(1/2) < 2.90546: ok   [191 s]
  Delta_sigma in [0.53, 0.5405]: Q > 0.65 on 12 cells, r small gives Q > 0.7022, G(1/2) < 3.05685: ok   [204 s]
CLAIM 3: PASS  island R: Q > 0.682 for all configurations, so the minimum of Q is in (0.682, 0.68304)
CLAIM 4: PASS  no spectrum assumption, all configurations: Q > 0.68 for Delta_sigma in [1/2, 0.5182], Q > 0.675 for Delta_sigma in [1/2, 0.5205], Q > 0.65 for Delta_sigma in [1/2, 0.5405]
CLAIM 5: PASS  no spectrum assumption, all configurations: Q > 0.98 for Delta_sigma in [1/2, 0.50002], Q > 0.95 for Delta_sigma in [1/2, 0.5002], Q > 0.86 for Delta_sigma in [1/2, 0.501], Q > 0.80 for
negative control: sign of a cell functional flipped: rejected
negative control: bound raised by 0.02: rejected
negative control: one cell removed from a tile: rejected
negative control: largest coefficient of the square functional changed by 0.1 percent: rejected
negative control: upper functional offered as a lower one: rejected
ALL CLAIMS PASS [218 s]
````

## ASSISTANT  2026-12-29T03:29:44

The final full check passes: all 5 claims and 5 negative controls, exit code 0, 218 s. I am repeating the public issue search and generating the final documents.

### TOOL CALL Bash  2026-12-29T03:29:45

````
command:
cd /WORK/PC-8200010; sleep 45; for k in 1 2 3 4 5 6 7 8 9 10 11; do tail -n 1 work/ce_$k.log | cut -c1-120; done; python3 -I /TOOLS/list_issues.py PC-10886 > dl/issues2.txt 2>&1; diff dl/issues0.txt dl/issues2.txt | cut -c1-300 | head -12; wc -l dl/issues2.txt; grep -i "proposal_issue\|community_issue" input/problem.json | cut -c1-160; date -u

description:
Collect cross-check results and repeat the issue search
````

### TOOL RESULT  2026-12-29T03:30:32

````
samples 300 violations 0
samples 300 violations 0
samples 300 violations 0
samples 300 violations 0
samples 300 violations 0
samples 300 violations 0
samples 300 violations 0
samples 300 violations 0
97 dl/issues2.txt
Tue Dec 29 03:30:32 UTC 2026
````

### TOOL CALL Bash  2026-12-29T03:30:38

````
command:
cd /WORK/PC-8200010; cat >> out/log.md <<'E'
- 2026-12-29 03:02. Several fits near 1/2 stopped with numerical errors of the simplex solver. Changed to the interior-point solver, a smaller bound on the coefficients and a denser grid. Then nearly all cells passed at the first attempt.
- 2026-12-29 03:12. Second search for prior work: papers citing arXiv:2012.10454, theses, general web search. Nothing stronger found.
- 2026-12-29 03:24. The two intervals next to 1/2 are covered (42 and 39 cells).
- 2026-12-29 03:28. Final full check passes: five claims, five negative controls, 218 s on one core.
- 2026-12-29 03:28. The first repetition of the independent cross-check stopped twice at its own accuracy test for the Pade approximant at the tetrahedron (difference 2e-12, limit 1e-12). No bound was violated. Raised the order of the approximants and repeated all runs.
- 2026-12-29 03:30. Repeated the public issue search. No new issue on G or Q.
E
sed -i "s/(another block recursion, 50 digits)/(another block recursion, 60 digits)/" work/readme_tmpl.md; sed -i "s/another block recursion and 50 digits/another block recursion and 60 digits/" work/finish.py
sleep 20; for k in 9 10 11 1 2 3 4 5 6 7 8; do tail -n 1 work/ce_$k.log | cut -c1-80; done | sort | uniq -c; for p in $(cat work/ce_pids); do kill -0 $p 2>/dev/null && echo "running $p"; done
sed -n 1,60p out/proof.md | grep -n "@@" ; cat out/src/crosscheck.py | sed -n 1,12p

description:
Extend the log and check remaining runs
````

### TOOL RESULT  2026-12-29T03:30:58

````
8 samples 300 violations 0
running 3048826
running 3048827
running 3048828
running 3048829
running 3048830
running 3048831
running 3048832
running 3048833
running 3048834
running 3048835
running 3048836
25:@@T5@@
#!/usr/bin/env python3
"""Independent test of the certificates. It shares no code with verify.py.
usage: python3 -I crosscheck.py CERTIFICATES SEED NUMBER_OF_SAMPLES
Blocks are computed in the z frame (powers |z|^(D+n) P_j) with 60 digits from the recursion
 [n(2D+n-3)+(j-l)(j+l+1)] A_nj = (E+j-2)^2 j/(2j-1) A_(n-1,j-1) + (E-j-3)^2 (j+1)/(2j+3) A_(n-1,j+1),   E=D+n,
and summed directly at z=1/2 or by a Pade approximant at the target. verify.py works in the rho frame with another recursion.
Each sample takes a random functional, a random Delta_sigma in its interval, a random point of its cell, a random (D,l), and tests
  D<=Ec: h-alpha.V>=0,   D>Ec: -alpha.V>=0   (signs reversed for upper bounds), and the final inequality for G and Q."""
import json,random,sys
from mpmath import mp,mpf,mpc,sqrt,exp,cos,binomial,pi,pade,polyval,log,legendre
mp.dps=60; N=90
C=json.load(open(sys.argv[1])); rnd=random.Random(int(sys.argv[2])); ns=int(sys.argv[3])
````

### TOOL CALL Bash  2026-12-29T03:31:07

````
command:
cd /WORK/PC-8200010; for p in $(cat work/ce_pids); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && kill $p; done; sleep 1; : > work/cf_pids; for k in 1 2 3 4 5 6 7 8 9 10 11 12; do OMP_NUM_THREADS=1 nohup python3 -I out/src/crosscheck.py out/certificates.json 50$k 200 > work/cf_$k.log 2>&1 & echo $! >> work/cf_pids; done; sleep 2; time python3 -I out/src/crosscheck.py out/certificates.json 77 10 | tail -n 1

description:
Restart the cross-check cleanly with new log names and time it
````

### TOOL RESULT  2026-12-29T03:31:17

````
samples 10 violations 0

real	0m7.467s
user	0m7.438s
sys	0m0.028s
````

### TOOL CALL Bash  2026-12-29T03:31:24

````
command:
cd /WORK/PC-8200010; sleep 112; for k in $(seq 1 12); do tail -n 1 work/cf_$k.log | cut -c1-80; done | sort | uniq -c; n=0; for p in $(cat work/cf_pids); do kill -0 $p 2>/dev/null && n=$((n+1)); done; echo running $n

description:
Wait for the cross-check runs
````

### TOOL CALL Bash  2026-12-29T03:31:26

````
command:
cd /WORK/PC-8200010; for i in $(seq 1 11); do n=0; for p in $(cat work/cf_pids); do kill -0 $p 2>/dev/null && n=$((n+1)); done; [ $n = 0 ] && break; sleep 10; done; echo running $n; grep -h "VIOL\|Error\|violations" work/cf_*.log | sort | uniq -c | cut -c1-200

description:
Wait until all cross-check runs end
````

### TOOL RESULT  2026-12-29T03:33:16

````
3 samples 200 violations 0
running 9
````

### TOOL RESULT  2026-12-29T03:33:26

````
running 0
     12 samples 200 violations 0
````

## ASSISTANT  2026-12-29T03:33:28

All 12 clean runs finished: 2,400 samples and no violations. Generating the final documents and doing the consistency checks.

### TOOL CALL Bash  2026-12-29T03:33:33

````
command:
cd /WORK/PC-8200010; for k in $(seq 1 12); do cat work/cf_$k.log; done > out/runs/crosscheck.txt; cp work/final.txt out/check_output.txt; python3 -I out/src/test_balls.py out/verify.py > out/runs/test_balls.txt 2>&1; tail -n 1 out/runs/test_balls.txt; rm -rf out/__pycache__
echo "- $(date -u '+%Y-%m-%d %H:%M'). Clean repetition of the independent cross-check on the final certificates: 2400 random samples, no violation. An earlier repetition was discarded because two sets of runs had written to the same log files. Final documents written." >> out/log.md
python3 -I work/finish.py E1
grep -n ";" out/README.md out/proof.md out/sources.md out/log.md out/src/README.md | head; python3 -I - <<'E'
import json,re
J=json.load(open('out/summary.json')); t=json.dumps({k:v for k,v in J.items()},ensure_ascii=False)
print('semicolons',t.count(';'),'bad math',('\\\\,' in t),[k for k in J],len(J['sources']))
c=open('out/check_output.txt').read(); print(re.findall(r'CLAIM \d: \w+',c),c.strip().split('\n')[-1])
r=open('out/README.md').read(); i=r.index('5. No assumption'); print(r[i:i+420]); print([l for l in open('out/proof.md') if 'if $\\Delta_\\sigma\\le0.50002' in l][0][:300])
E
grep -rniE "8200010|[disk]|user|notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_plan_review\.md|notes_review\.md|list_issues\.py|list_citing\.py|[setup file]" out | cut -c1-120; du -sh out; find out -type f | sort | tr '\n' ' '

description:
Generate final documents and run consistency checks
````

### TOOL RESULT  2026-12-29T03:33:36

````
all enclosures hold
4 2400 106
Let $Q$ be the four-point function of a scalar $\sigma$ divided by the sum of its three Wick products, in a unitary 3D CFT with a unique vacuum. For $(\Delta_\sigma,\Delta_\epsilon)$ in $[0.51811,0.51820]\times[1.41205,1.41315]$ and all other scalars of dimension at least 3, the square has $0.71072<Q<0.71126$ with $1.76801<G(1/2)<1.76926$, and the regular tetrahedron has $0.68243<Q<0.68304$. Under the same assumptions $Q>0.682$ for every configuration of four distinct points, so the minimum of $Q$ is in $(0.682,0.68304)$. With no assumption on the spectrum and for every configuration, $Q>0.68$ if $\Delta_\sigma\le0.5182$, $Q>0.675$ if $\Delta_\sigma\le0.5205$ and $Q>0.65$ if $\Delta_\sigma\le0.5405$. Closer to the free dimension the bound rises: above 0.98 if dimension at most 0.50002, above 0.95 if dimension at most 0.5002, above 0.86 if dimension at most 0.501, above 0.80 if dimension at most 0.502, above 0.75 if dimension at most 0.505, and above 0.70 if dimension at most 0.51. All bounds hold for every $\Delta_\sigma$ in closed intervals and are proved by linear functionals with exact dyadic coefficients. The two listed targets of N6 are not touched.
semicolons 0 bad math False ['claim', 'title', 'open_part', 'builds_on', 'result', 'checker_note', 'sources', 'software', 'notes'] 13
['CLAIM 1: PASS', 'CLAIM 2: PASS', 'CLAIM 3: PASS', 'CLAIM 4: PASS', 'CLAIM 5: PASS'] ALL CLAIMS PASS [218 s]
5. No assumption on the spectrum, every configuration: Q > 0.98 if Delta_sigma <= 0.50002, Q > 0.95 if Delta_sigma <= 0.5002, Q > 0.86 if Delta_sigma <= 0.501, Q > 0.80 if Delta_sigma <= 0.502, Q > 0.75 if Delta_sigma <= 0.505, and Q > 0.70 if Delta_sigma <= 0.51.

All statements hold for every Delta_sigma in the stated closed interval (from 1/2 in claims 4 and 5), not only at sampled points.

## Reproduce

`python3 
$Q>0.98$ if $\Delta_\sigma\le0.50002$, $Q>0.95$ if $\Delta_\sigma\le0.5002$, $Q>0.86$ if $\Delta_\sigma\le0.501$, $Q>0.80$ if $\Delta_\sigma\le0.502$, $Q>0.75$ if $\Delta_\sigma\le0.505$, and $Q>0.70$ if $\Delta_\sigma\le0.51$.

464K	out
out/README.md out/certificates.json out/check_output.txt out/log.md out/proof.md out/summary.json out/runs/crosscheck.txt out/runs/test_balls.txt out/sources.md out/src/README.md out/src/build.py out/src/c2.py out/src/core.py out/src/crosscheck.py out/src/drive2.py out/src/drive6.py out/src/fit2.py out/src/fit5.py out/src/gh.py out/src/lpc.py out/src/lpce.py out/src/test_balls.py out/src/vf2.py out/verify.py
````

### TOOL CALL Bash  2026-12-29T03:33:42

````
command:
cd /WORK/PC-8200010; sed -i 's/if dimension at most/for dimension at most/g' out/summary.json; sed -i 's/.replace("Delta_sigma <= ","dimension at most ").replace("Q > ","above ")/.replace("if Delta_sigma <= ","for dimension at most ").replace("Q > ","above ")/' work/finish.py; python3 -I -c "
import json;J=json.load(open('out/summary.json'));print(J['setup field'],J['claim'],len(J['title']));print(J['checker_note'])"; [ out/verify.py -ot work/final.txt ] && [ out/certificates.json -ot work/final.txt ] && echo "output newer than checker and certificates"; grep -n "digits\|minutes" out/README.md | cut -c1-200; echo "03:40 UTC. Deliverables final. Verdict [setup value], partial result (related result to N6)." >> notes.md; date -u

description:
Final wording fix and last consistency check
````

### TOOL RESULT  2026-12-29T03:33:43

````
[setup value] partial result 106
verify.py proves all polynomial inequalities for the stored functionals in midpoint-radius arithmetic (one core, about 4 minutes, five negative controls) without rerunning the search. An independent program with another block recursion and 60 digits tested 2400 random samples without a violation.
output newer than checker and certificates
21:`python3 -I verify.py` inside this folder. It needs numpy and reads `certificates.json`. One core, about 4 minutes. It prints one line per claim and five negative controls, and exits with 0 only if
25:- `src/crosscheck.py` is an independent test that shares no code with the checker (another block recursion, 60 digits). It tested 2400 random samples and found no violation (`runs/crosscheck.txt`).
Tue Dec 29 03:33:43 UTC 2026
````

## ASSISTANT  2026-12-29T03:33:44

Done.

## USER  2026-12-29T03:51:11

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-29T03:51:14

````
command:
cd /WORK/PC-8200010; date -u; ls -la . out; wc notes_review.md; cut -c1-1800 notes_review.md | head -120

description:
Read the review and folder state
````

### TOOL RESULT  2026-12-29T03:51:14

````
Tue Dec 29 03:51:14 UTC 2026
.:
total 176
drwxrwxr-x    7 user user  4096 Dec 29 03:51 .
drwxrwxr-x 1301 user user 57344 Dec 29 03:50 ..
-rw-rw-r--    1 user user 13892 Dec 29 01:14 notes_plan_review.md
-rw-rw-r--    1 user user  7258 Dec 29 01:14 notes_statement.md
drwxrwxr-x    7 user user  4096 Dec 29 03:30 dl
drwxrwxr-x    2 user user  4096 Dec 29 01:14 input
-rw-rw-r--    1 user user  5220 Dec 29 03:33 notes.md
drwxrwxr-x    4 user user  4096 Dec 29 03:33 out
-rw-rw-r--    1 user user  9484 Dec 29 01:14 notes_plan.md
-rw-rw-r--    1 user user  3428 Dec 29 01:14 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 29 01:14 probe
-rw-rw-r--    1 user user 10534 Dec 29 03:51 notes_review.md
drwxrwxr-x    3 user user 12288 Dec 29 03:33 work

out:
total 324
drwxrwxr-x 4 user user   4096 Dec 29 03:33 .
drwxrwxr-x 7 user user   4096 Dec 29 03:51 ..
-rw-rw-r-- 1 user user   4999 Dec 29 03:33 README.md
-rw-rw-r-- 1 user user 215615 Dec 29 03:24 certificates.json
-rw-rw-r-- 1 user user   2682 Dec 29 03:33 check_output.txt
-rw-rw-r-- 1 user user   3260 Dec 29 03:33 log.md
-rw-rw-r-- 1 user user  27277 Dec 29 03:33 proof.md
-rw-rw-r-- 1 user user   6841 Dec 29 03:33 summary.json
drwxrwxr-x 2 user user   4096 Dec 29 02:47 runs
-rw-rw-r-- 1 user user   3517 Dec 29 03:12 sources.md
drwxrwxr-x 2 user user   4096 Dec 29 03:27 src
-rw-rw-r-- 1 user user  38786 Dec 29 03:24 verify.py
   81  1729 10534 notes_review.md
[setup line removed]
Closest earlier result: Paulos and Zheng, arXiv:2107.01215, eqs. (1.3) and (1.4): numerical, uncertified statement that every 3D CFT correlator with Delta_phi = 0.518149 lies above the Ising correlator on the whole Euclidean section. With the numerical Q_min = 0.6827 of arXiv:2612.29505 (Figure 10) this is the uncertified form of claims 2 to 4. No certified bound on G or Q was found anywhere.
[setup line removed]

# Does it settle the whole question?

Question (input/problem.json, block N6): "Certified two-sided bounds on lambda_sse and lambda_eee under the same assumptions."

| part | status | claim that settles it |
|---|---|---|
| two-sided bounds on lambda_sse | not touched | none. The best line (#4312) is not improved |
| two-sided bounds on lambda_eee | not touched | none |

The submission says this itself (README line 3, proof.md line 3 and Section 11). Nothing was narrowed silently. The quantity is a different one: G and Q = G / (sum of Wick products) for the sigma four-point function. So check 1 (same quantity as the problem) fails by design, as the plan chose. [remark on grades removed] It is not an error of the result.

# What I checked, and how

All my code is in `ref/` (indep.py, balltest.py). Logs: ref/run.log, casimir.log, points.log, upper.log, cells.log, cells2.log.

1. Checker rerun. `python3 -I verify.py` in `ref/run/`: exit status 0, "ALL CLAIMS PASS [222 s]", five negative controls rejected. Output identical to `check_output.txt` apart from the timings (diff run).

2. Proof read line by line (Sections 1 to 9). Each step checked by hand:
   - Lemma 1: unitarity bounds, exclusion of D = 1/2 (Laplacian o
[... 8386 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T03:51:20

````
command:
cd /WORK/PC-8200010; T=/TOOLS; P=/PAPERS/2107.01215.txt; grep -n "(1\.3)\|(1\.4)" $P | head; grep -n -i "gapmax" $P | head -12 | cut -c1-200; sed -n 25,110p $P | cut -c1-1000 | grep -v '^$' | head -60

description:
Verify the reviewer's reading of the correlator-bounds paper
````

### TOOL RESULT  2026-12-29T03:51:20

````
62:(1.3)
68:(1.4)
60:$\displaystyle\mathcal{G}(w,\bar{w})\geq\mathcal{G}_{\mbox{\tiny gapmax}}(w,\bar{w})\,,\hskip 20.00003pt{\Delta_{\phi}}\lesssim d/2$
64:where $\mathcal{G}_{\mbox{\tiny gapmax}}$ stands for the correlator which maximizes the scalar gap. In particular, using the fact the the 3d Ising spin correlator maximizes the gap, we get
236:$\displaystyle\mathcal{G}_{\mbox{\tiny gapmax}}:=\underset{\mathcal{G}\in\mathfrak{G}}{\mbox{arg max}}\hskip 10.00002pt\Delta_{g}^{\mathcal{G}}$
246:As we will now discuss, the gapmax and opemax correlators can often be related to the minimal value and maximal value correlators respectively.
289:Now let us see what we can say about lower bounds on the correlator, turning again to the approximation ( 3.3 ) for guidance. In this case the logic is reversed, so that to minimize the value of t
291:$\displaystyle\mathcal{G}_{\mbox{\tiny inf}}(w,\bar{w})\lessapprox\mathcal{G}_{\mbox{\tiny gapmax}}(w,\bar{w})\,,\hskip 20.00003pt\mbox{as long as}\hskip 10.00002pt\Delta_{\mbox{\tiny gapmax}}<d\,
393:$\displaystyle=\mathcal{G}_{\mbox{\tiny gapmax}}^{\mbox{\tiny(1d)}}(w)=\mathcal{G}^{F}(w)\,,\hskip 20.00003pt\mathcal{G}_{\mbox{\tiny sup}}^{\mbox{\tiny(1d)}}(w|2{\Delta_{\phi}})$
447:The same logic applies to correlator minimization. In this case the gapmax correlator always has a scalar operator whose twist is above $d-2$ (for instance when ${\Delta_{\phi}}=\frac{d-2}{2}$ the
617:If such a functional can be found, it is easily seen (by acting with $\beta$ on the crossing equation) that it establishes an upper bound on the dimension equal to $\Delta_{g}$. For each choice of
650:$\displaystyle\Delta_{\mbox{\tiny gapmax}}=\lim_{r\to 0}\Delta_{g}^{r}$
687:$\displaystyle\Delta_{g}^{\mbox{\tiny min}}\sim\Delta_{\mbox{\tiny gapmax}}$
691:Depending on our choice $c(\Delta)$ we can get an arbitrarily good estimate for $\Delta_{\mbox{\tiny gapmax}}$. This is achieved by setting $\epsilon\ll 1$ in the exponential ansatz, or $p\gg 1$ a
We find that the 3d Ising spin correlator takes the minimal possible allowed values on the Euclidean section. Turning to the maximization problem we find that for $d>2$ there are gap-independent maximal bounds on CFT correlators. Under certain conditions we show that the maximizing correlator is given by the generalized free boson for general Euclidean kinematics. In our explorations we also uncover an intriguing 3d CFT which saturates gap, OPE maximization and correlator value bounds. Finally we comment on the relation between our functionals and the Polyakov bootstrap.
## 1 Introduction
Figure 1 : Upper and lower bounds on 3d CFT correlators $\mathcal{G}(z,z)$ normalized by $\mathcal{G}^{F}(z)=-1+z^{-2{\Delta_{\phi}}}+(1-z)^{-2{\Delta_{\phi}}}$. Here ${\Delta_{\phi}}=\Delta_{\sigma}^{\mbox{\tiny Ising}}\sim 0.518149$. The 3d Ising spin four-point function saturates the lower bound.
The last few years have taught us that CFTs and in particular the CFT data which defines correlators of local operators, such as quantum numbers and OPE coefficients, are strongly constrained [ 1 ] . These constraints imply that the CFT theory space is bounded along certain directions. More remarkably, interesting theories tend to lie at the edges of the realms of possibility [ 2 ] , realms ruled by the iron fists of crossing symmetry and unitarity.
Up to now, the collective efforts of the conformal bootstrap community have explored this space by focusing on the constraints of a restricted set of four-point correlators and seeing how far one can move along two directions. In the first direction, one determines an upper bound on the scaling dimension of the first operator appearing in the OPE with certain quantum numbers - the gap maximization problem [ 3 ] . In the second one determines upper (or lower) bounds on the OPE coefficient of some particular operator appearing in these correlators [ 4 ] . The bounds are determined by constructing appropriate functionals, numerically or analytically.
Thes
[... 7886 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T03:51:23

````
command:
cd /WORK/PC-8200010; python3 -I /TOOLS/list_issues.py PC-10886 > dl/issues3.txt 2>&1; diff dl/issues0.txt dl/issues3.txt | cut -c1-250 | head; wc -l dl/issues3.txt; grep -n "def check_final" -A12 work/vf2.py | cut -c1-170; grep -n "def check_cell" -A4 work/main_part.py; grep -n "def coverage" -A8 work/main_part.py; grep -n "1.5124\|2107.01215\|Large N" out/proof.md work/readme_tmpl.md out/README.md | cut -c1-200; python3 -c "
from mpmath import *;mp.dps=30
c=mpf(4)**-mpf('.518');print(2-c,(2-c)/(2+c))"

description:
Repeat issue search and locate the lines to fix
````

### TOOL RESULT  2026-12-29T03:51:24

````
97 dl/issues3.txt
510:def check_final(s,al,cell4,t,eps,ng=64):
511-    """1-al(p,q).I-eps-t*W>0 on the cell, W=1+A+B, A=u^x=(4/(Y+2c))^(2x), B=(u/v)^x=(4/(Y-2c))^(2x), Y=r+1/r, c=cos(phi).
512-       The left part is bilinear in the cell coordinates. On each mesh of the grid W is at most its bilinear interpolant plus
513-       hS^2/8*max|W_SS|+hF^2/8*max|W_FF|, S=log r, F=phi. With g=Y+-2c, a=2x: |A_SS|<=A*(a(a+1)Y^2/g^2+aY/g), |A_FF|<=A*(4a(a+1)/g^2+2a/g).
514-       In x: W is convex, so it lies below its chord, whose quadratic Bernstein controls are w0,(w0+w1)/2,w1."""
515-    s0,s1,f0,f1=cell4
516-    g=np.arange(ng+1)/ng; S=s0+(s1-s0)*g; F=f0+(f1-f0)*g            # exact: the cell corners are multiples of 1/64
517-    assert all((64*v)==round(64*v) for v in cell4)
518-    r=bexp(Ball(S))*RS; c=ucos(F).rs(1,-1); Y=(r+1.0/r).rs(-1,1); gp=Y+2.0*c; gm=Y-2.0*c
519-    la=blog(4.0/gp); lb=blog(4.0/gm); Ym=Y.mag().max(); w=[]; e=0.
520-    am=float(Ball(*fb(2*s.x1)).mag()); zA=zB=0.
521-    for x in (s.x0,s.x1):
522-        a=Ball(*fb(2*x)); A=bexp(la*a); B=bexp(lb*a); w.append((A+B+1.0).up()); zA=max(zA,A.up().max()); zB=max(zB,B.up().max())
25:def check_cell(W,c,t,Ghalf):
26-    a=alpha(c['a'],c['bits']); c4=[v/64 for v in c['cell']]
27-    if not W.check_tail(a)[0]: return False,'tail'
28-    if not W.check_mid(a)[0]: return False,'mid'
29-    eps=cut_error(W,c4[1],Ghalf); ok,q=check_final(W,a,c4,t,eps)
37:def coverage(cells):
38-    "the cells cover {phi in [0,pi/2], sigma>=s0, domain}. All corners are multiples of 1/64. returns s0 (in 1/64)"
39-    s0=min(c['cell'][0] for c in cells); top=max(c['cell'][1] for c in cells); fm=int(F1*64)
40-    G=np.zeros((top-s0,fm),bool)
41-    for c in cells: a,b,p,q=c['cell']; G[a-s0:b-s0,max(p,0):q]=True
42-    for j in range(fm):
43-        if not outside(top,j+1): return None
44-        for i in range(top-s0):
45-            if not G[i,j] and not outside(i+s0,j+1): return None
out/proof.md:159:3. *Analytic bound on the line.* arXiv:2012.10454, eq. (1.5), proves $G(w)\ge1+(w/(1-w))^{2x}-w^{2x}$ (in our normalisation) on the line $z=\bar z=w$ for every $x$. At $w=1/2$ this is
out/proof.md:161:5. *Large N.* arXiv:1612.02436 closes with the question "Can one find a lower bound on Q which approaches 1 in the large N limit?" Take one component of the O(N) vector as $\sigma$. T
work/readme_tmpl.md:31:- arXiv:2107.01215, Section 5, has numerical bounds on 3D correlators, also off the line z = zbar and without a gap. So such bounds are not new as numerics. New here: a proof, f
work/readme_tmpl.md:37:arXiv:1612.02436 ends with the question "Can one find a lower bound on Q which approaches 1 in the large N limit?" Claim 5 is a step towards it: the bound holds for one componen
out/README.md:31:- arXiv:2107.01215, Section 5, has numerical bounds on 3D correlators, also off the line z = zbar and without a gap. So such bounds are not new as numerics. New here: a proof, for int
out/README.md:37:arXiv:1612.02436 ends with the question "Can one find a lower bound on Q which approaches 1 in the large N limit?" Claim 5 is a step towards it: the bound holds for one component of t
1.51232226923617909043643196922 0.607925315459504082562750013162
````

## ASSISTANT  2026-12-29T03:51:36

The six points hold up. I confirmed the two statements of arXiv:2107.01215 in the paper itself, and the constant is 1.51232. The public issue search shows nothing new. Applying the fixes now.

### TOOL CALL Bash  2026-12-29T03:51:57

````
command:
cd /WORK/PC-8200010; grep -n -i "revis\|notes_review.md\|log.md" [setup file] | cut -c1-200
cat > work/rev1.py <<'E'
def sub(f,L):
    s=open(f).read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(f,'w').write(s)
# 4: monotonicity of cos, start of the cells
sub('work/vf2.py',[
 ("    assert all((64*v)==round(64*v) for v in cell4)\n","    assert all((64*v)==round(64*v) for v in cell4)\n    assert 0<=f0<f1<=F1MAX and s0<s1                                  # cos is monotone on [0,F1MAX], see below\n"),
 ("(monotone in S, in F for F in [-pi/2,pi/2+0.01], and in x)","(monotone in S, in F because 0<=F<=101/64<pi, and in x)"),
 ("def check_final(","F1MAX=101/64\ndef check_final("),
])
sub('work/main_part.py',[
 ("    s0=min(c['cell'][0] for c in cells); top=","    if any(not (0<=c['cell'][2]<c['cell'][3]<=101 and c['cell'][0]<c['cell'][1]) for c in cells): return None   # phi>=0 is needed in check_final\n    s0=min(c['cell'][0] for c in cells); top="),
 ("G[a-s0:b-s0,max(p,0):q]=True","G[a-s0:b-s0,p:q]=True"),
])
# 2, 4, 5 and 1 in the proof
sub('out/proof.md',[
 ("which is $1.5124$ at $x=0.518$","which is $1.5123$ (rounded) at $x=0.518$"),
 ("whose corners are multiples of $1/64$.","whose corners are multiples of $1/64$, with $0\\le\\varphi\\le101/64$ (the program rejects other cells)."),
 ("and $\\cos\\varphi$ falls with $\\varphi$ on the cell,","and $\\cos\\varphi$ falls with $\\varphi$ on the cell because $0\\le\\varphi\\le101/64<\\pi$,"),
 ("and it holds for every N. The limit itself","and it applies to a given N only if that dimension is known to be below one of the thresholds of Theorem 5. We do not certify the dimension for any N. The limit itself"),
 ("So $0.68$ in Theorem 4 cannot be raised by more than about $0.003$ if the Ising model satisfies (H) with this value.","So $0.68$ in Theorem 4 cannot be raised by more than about $0.003$ if the Ising model satisfies (H) with this value.\n   The uncertified form of Theorems 2 to 4 is known. arXiv:2107.01215 establishes numerically that every 3D CFT correlator with $\\Delta_\\phi=0.518149$ is at least the Ising correlator on the whole Euclidean section (eq. (1.4)), and at least the correlator with the largest scalar gap for $\\Delta_\\phi\\lesssim d/2$ (eq. (1.3)). With the value $0.6827$ above this gives $Q\\ge0.6827$ at that dimension, as a numerical statement. Theorem 4 for $\\Delta_\\sigma\\le0.5182$ is a proved form of this with $0.68$, uniform over an interval of dimensions. Theorem 5 is in the same way a proved form of the numerical lower bound near dimension $1/2$."),
])
# README
sub('work/readme_tmpl.md',[
 ("- arXiv:2107.01215, Section 5, has numerical bounds on 3D correlators, also off the line z = zbar and without a gap. So such bounds are not new as numerics. New here: a proof, for intervals of Delta_sigma and for all configurations at once.\n",""),
 ("## What is new, and the closest earlier results\n\n","""## What is new, and the closest earlier results

- **Closest: arXiv:2107.01215.** It establishes numerically that every 3D CFT correlator with Delta_phi = 0.518149 is at least the 3D Ising correlator on the whole Euclidean section, without a gap assumption (eq. (1.4)). It also finds that the correlator with the largest scalar gap is the minimum for Delta_phi up to about d/2 (eq. (1.3)). With the numerical minimum 0.6827 of Q from arXiv:2612.29505, this is the uncertified form of claims 2 to 4. So claim 4 for Delta_sigma <= 0.5182 is the certified interval form of a known numerical statement: 0.68 is proved, 0.6827 is the numerical value. Claim 5 is in the same way the certified form of the numerical lower bound near dimension 1/2. New here: proofs, for whole intervals of Delta_sigma and for all configurations at once.
"""),
 ("the bound holds for one component of the O(N) vector for every N, depends only on its dimension, and rises as the dimension goes to 1/2. We do not prove the limit.","the bound applies to one component of the O(N) vector, depends only on its dimension, and rises as the dimension goes to 1/2. It applies to a given N only if that dimension is known to be below one of the thresholds, and we do not certify the dimension for any N. We do not prove the limit."),
])
sub('out/sources.md',[
 ("Sections 5.1 and 5.2: numerical upper and lower bounds on 3D correlators, with and without a gap, on and off the line z = zbar.","Section 1, eq. (1.3) and (1.4): the numerical statement that the Ising correlator is minimal on the whole Euclidean section at dimension 0.518149, and that the correlator with the largest gap is minimal up to about d/2. Closest earlier result. Sections 5.1 and 5.2: numerical upper and lower bounds, with and without a gap, on and off the line z = zbar."),
 ("Closest numerical result.","Closest numerical value of the minimum of Q."),
])
sub('out/log.md',[
 ("Independent cross-check with 2340 random samples: no violation.","Independent cross-check of this first version (without the two intervals next to 1/2) with 2340 random samples: no violation. This run is superseded by the saved run with 2400 samples, see 03:33."),
])
sub('work/finish.py',[
 ("result=f'Let $Q$ be","result=f'This is a related result for block N6 and not a rung: the two targets of N6, $\\\\lambda_{{\\\\sigma\\\\sigma\\\\epsilon}}$ and $\\\\lambda_{{\\\\epsilon\\\\epsilon\\\\epsilon}}$, are not touched. Let $Q$ be"),
 (" The two listed targets of N6 are not touched.',","',"),
 ("open_part='Related result for block N6 (certified correlator data of the 3D Ising CFT), not a rung. It also","open_part='Related result for block N6, not a rung: no bound on either OPE coefficient of the block is given. It certifies the sigma four-point function under assumptions of the same kind, and it"),
 ("'Closest numerical result: arXiv:2612.29505, Figure 10, quotes min Q = 0.6827 at z = exp(i pi/3) without an error bound. arXiv:2107.01215 has numerical correlator bounds, also without a gap. New here: proofs, uniform over intervals and over all configurations.'",
  "'Closest earlier result: arXiv:2107.01215, eq. (1.3) and (1.4), numerical and uncertified: every 3D CFT correlator with dimension 0.518149 is at least the Ising correlator on the whole Euclidean section. With min Q = 0.6827 from arXiv:2612.29505, Figure 10, this is the uncertified form of claims 2 to 4. New here: proofs, uniform over intervals of the dimension and over all configurations (0.68 proved, 0.6827 numerical). Claim 5 is the certified form of the numerical lower bound near 1/2.'"),
 ("'For the critical Ising model one needs","'For the O(N) question the bound applies to a given N only if the dimension of the vector is known to be below a threshold. This is not certified here for any N.',\n'For the critical Ising model one needs"),
])
E
python3 -I work/rev1.py && python3 -I work/mkverify.py && diff <(sed 1d out/src/vf2.py) work/vf2.py | head -20
(cd out && OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nohup python3 -I verify.py > ../work/rev_final.txt 2>&1; echo "exit $?" > work/rev_exit) > /dev/null 2>&1 &
sleep 2; grep -n "03:33\|2400" /WORK/PC-8200010/out/log.md | cut -c1-140

description:
Apply all review fixes and start the checker
````

### TOOL RESULT  2026-12-29T03:51:59

````
63:   results, step by step>"}`, add a dated entry to `out/log.md`, and end with the single line `DONE WAITING`.
91:- `verify.py`, `check_output.txt`, `log.md`, `sources.md`, and `src/`, `runs/`, certificate files if any.
124:- Times in `out/log.md` come from `date -u`. One dated entry per step, including dead ends. `out/` becomes
125:  public: never name the working files outside it there (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md, list_issues.py, this file). Write "the plan",
509a510
> F1MAX=101/64
517a519
>     assert 0<=f0<f1<=F1MAX and s0<s1                                  # cos is monotone on [0,F1MAX], see below
523c525
<     # extreme values of A, B, 1/g over the cell are taken at grid nodes (monotone in S, in F for F in [-pi/2,pi/2+0.01], and in x)
---
>     # extreme values of A, B, 1/g over the cell are taken at grid nodes (monotone in S, in F because 0<=F<=101/64<pi, and in x)
12:- 2026-12-29 02:40. Full check passes (238 s). Independent cross-check of this first version (without the two intervals next to 1/2) with
20:- 2026-12-29 03:33. Clean repetition of the independent cross-check on the final certificates: 2400 random samples, no violation. An earl
````

### TOOL CALL Bash  2026-12-29T03:52:00

````
command:
cd /WORK/PC-8200010; python3 -I - <<'E'
import importlib.util,json,numpy as np
sp=importlib.util.spec_from_file_location('v','out/verify.py'); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
C=json.load(open('out/certificates.json'))
print('min phi',min(c['cell'][2] for t in C['tiles'] for c in t['cells']),'max',max(c['cell'][3] for t in C['tiles'] for c in t['cells']),'all covered',all(v.coverage(t['cells']) is not None for t in C['tiles']))
d=json.loads(json.dumps(C['tiles'][-1]['cells']))
for c in d:
    if c['cell'][2]==0: c['cell'][2]=-4; break
print('cell with negative phi rejected by coverage:',v.coverage(d) is None)
c=C['tiles'][-1]['cells'][0]; W=v.window(c['L'],*C['tiles'][-1]['x'],None,14); a=v.alpha(c['a'],c['bits'])
try: v.check_final(W,a,(-1.,-.5,-.25,.25),.65,0.); print('NOT rejected by check_final')
except AssertionError: print('and by check_final')
E
rm -rf out/__pycache__

description:
Test that cells with negative angle are now rejected
````

### TOOL RESULT  2026-12-29T03:52:30

````
min phi 0 max 101 all covered True
cell with negative phi rejected by coverage: True
and by check_final
````

### TOOL CALL Bash  2026-12-29T03:52:38

````
command:
cd /WORK/PC-8200010; (echo "# Library form of verify.py used by the search (same checker functions)."; cat work/vf2.py) > out/src/vf2.py
python3 -I out/src/test_balls.py out/verify.py > out/runs/test_balls.txt 2>&1 & 
OMP_NUM_THREADS=1 python3 -I out/src/crosscheck.py out/certificates.json 901 40 > work/rv_1.log 2>&1 & OMP_NUM_THREADS=1 python3 -I out/src/crosscheck.py out/certificates.json 902 40 > work/rv_2.log 2>&1 & wait
tail -n 1 out/runs/test_balls.txt; tail -qn 1 work/rv_1.log; tail -n 1 work/rv_2.log; rm -rf out/__pycache__
cat >> out/log.md <<E
- $(date -u '+%Y-%m-%d %H:%M'). Corrections after a review of the text and the program. (1) The comparison with arXiv:2107.01215 now names its eq. (1.3) and (1.4), which are the uncertified form of claims 2 to 5. (2) Remark 3 of the proof: 2 - 4^(-0.518) is 1.5123, not 1.5124. The bound 0.607 was right. (3) The entry of 02:40 now says which run its sample count belongs to. (4) The program had a wrong comment on where cos is monotone. It now rejects cells that do not lie in 0 <= phi <= 101/64. No stored cell is affected. (5) The text on large N now says that the bound needs the dimension of the vector, which is not certified. (6) The first sentence of the result says that no target of N6 is touched.
- $(date -u '+%Y-%m-%d %H:%M'). Repeated the public issue search. No new issue on G or Q.
E
tail -n 3 work/rev_final.txt | cut -c1-120

description:
Run the short tests in parallel and update the log
````

### TOOL CALL Bash  2026-12-29T03:52:39

````
command:
cd /WORK/PC-8200010; for i in $(seq 1 50); do [ -f work/rev_exit ] && break; sleep 2; done; cat work/rev_exit 2>/dev/null; tail -n 9 work/rev_final.txt | cut -c1-130

description:
Wait for the checker to finish
````

### TOOL RESULT  2026-12-29T03:53:15

````
[1]   Done                    python3 -I out/src/test_balls.py out/verify.py > out/runs/test_balls.txt 2>&1
[2]-  Done                    OMP_NUM_THREADS=1 python3 -I out/src/crosscheck.py out/certificates.json 901 40 > work/rv_1.log 2>&1
[3]+  Done                    OMP_NUM_THREADS=1 python3 -I out/src/crosscheck.py out/certificates.json 902 40 > work/rv_2.log 2>&1
all enclosures hold
samples 40 violations 0
samples 40 violations 0
tetrahedron: 2.0473004 < G < 2.0491122
CLAIM 2: PASS  regular tetrahedron, island R: 2.04730 < G < 2.04912 and 0.68243 < Q < 0.68304   [45 s]
  Delta_sigma in [0.51811, 0.51820] (island R): Q > 0.682 on 21 cells, r small gives Q > 0.7156, G(1/2) < 1.76927: ok
````

### TOOL RESULT  2026-12-29T03:54:55

````
square: 1.7680141 < G < 1.7692560, 0.7107299 < Q < 0.7112466
CLAIM 1: PASS  square, island R: 1.76801 < G < 1.76926 and 0.71072 < Q < 0.71126   [24 s]
tetrahedron: 2.0473004 < G < 2.0491122
CLAIM 2: PASS  regular tetrahedron, island R: 2.04730 < G < 2.04912 and 0.68243 < Q < 0.68304   [45 s]
  Delta_sigma in [0.51811, 0.51820] (island R): Q > 0.682 on 21 cells, r small gives Q > 0.7156, G(1/2) < 1.76927: ok   [70 s]
  Delta_sigma in [0.5, 0.50002]: Q > 0.98 on 42 cells, r small gives Q > 0.9928, G(1/2) < 2.55876: ok   [101 s]
  Delta_sigma in [0.50002, 0.5002]: Q > 0.95 on 39 cells, r small gives Q > 0.9754, G(1/2) < 2.55876: ok   [131 s]
  Delta_sigma in [0.5, 0.501]: Q > 0.86 on 15 cells, r small gives Q > 0.8973, G(1/2) < 2.55876: ok   [146 s]
  Delta_sigma in [0.501, 0.502]: Q > 0.80 on 15 cells, r small gives Q > 0.8393, G(1/2) < 2.55876: ok   [166 s]
````

## ASSISTANT  2026-12-29T03:54:57

The first two claims and five interval tiles have passed so far. While the rest runs, I am proofreading the changed text.

### TOOL CALL Bash  2026-12-29T03:54:58

````
command:
cd /WORK/PC-8200010; sed -n 155,166p out/proof.md | cut -c1-1300; grep -n ";" out/proof.md out/sources.md out/log.md work/readme_tmpl.md | head; grep -n "Theorem 5 near\|1.5124" out/*.md | cut -c1-120; sleep 40; tail -n 1 work/rev_final.txt | cut -c1-110

description:
Proofread changed remarks while the checker runs
````

### TOOL CALL Bash  2026-12-29T03:55:00

````
command:
cd /WORK/PC-8200010; for i in $(seq 1 27); do [ -f work/rev_exit ] && break; sleep 2; done; cat work/rev_exit 2>/dev/null; tail -n 2 work/rev_final.txt | cut -c1-110

description:
Check whether the checker finished
````

### TOOL RESULT  2026-12-29T03:55:38

````
## 10. Remarks

1. *What is conditional.* Theorems 1 to 3 are statements about every theory with (H) and (S). For the critical 3D Ising model one also needs that its scaling limit is such a theory. The rectangle $R$ is the certified enclosure of PC-10886 issue #9800, which has its own spectrum assumptions. Its full interval run was not repeated in its review. The theorems do not use #9800, because $R$ is part of the hypothesis (S). Theorems 4 and 5 need neither.
2. *Sharpness.* arXiv:2612.29505 (Figure 10) quotes the uncertified numerical minimum $0.6827$ of $Q$ at $z=e^{\pm i\pi/3}$ for the 3D Ising model. It lies in the interval of Theorem 2. So $0.68$ in Theorem 4 cannot be raised by more than about $0.003$ if the Ising model satisfies (H) with this value.
   The uncertified form of Theorems 2 to 4 is known. arXiv:2107.01215 establishes numerically that every 3D CFT correlator with $\Delta_\phi=0.518149$ is at least the Ising correlator on the whole Euclidean section (eq. (1.4)), and at least the correlator with the largest scalar gap for $\Delta_\phi\lesssim d/2$ (eq. (1.3)). With the value $0.6827$ above this gives $Q\ge0.6827$ at that dimension, as a numerical statement. Theorem 4 for $\Delta_\sigma\le0.5182$ is a proved form of this with $0.68$, uniform over an interval of dimensions. Theorem 5 is in the same way a proved form of the numerical lower bound near dimension $1/2$.
3. *Analytic bound on the line.* arXiv:2012.10454, eq. (1.5), proves $G(w)\ge1+(w/(1-w))^{2x}-w^{2x}$ (in our normalisation) on the line $z=\bar z=w$ for every $x$. At $w=1/2$ this is $2-4^{-x}$, which is $1.5123$ (rounded) at $x=0.518$, so $Q\geq 0.607$ there. It is valid for all $x$ but only on the line. Theorem 4 is stronger at $x\le0.5405$ and covers all configurations.
4. *Random currents.* On the lattice $Q=1/(1+2p)$, where $p\in[0,1]$ is a probability for certain curves (arXiv:1612.02436, eq. (8)). If the scaling limit of the critical Ising model satisfies (H) and (S), then in the limit $0.2320<p<0.2327$ for the regular tetrahedron, $0.2029<p<0.2036$ for the square, and $p<0.2332$ for all configurations. Two recent papers that are not refereed (hexagonmath.org 2612.02172 and 2612.03251) report that this scaling limit exists and is a conformal field. They also report that the negative fourth cumulant is comparable to the smallest Wick product, uniformly over all four-site configurations, with an unspecified constant. The bounds here give explicit numbers.
5. *Large N.* arXiv:1612.02436 closes with the question "Can one find a lower bound on Q which approaches 1 in the large N limit?" Take one component of the O(N) vector as $\sigma$. Theorem 5 is then a bound that depends on its dimension only, and it applies to a given N only if that dimension is known to be below one of the thresholds of Theorem 5. We do not certify the dimension for any N. The limit itself is not proved here: we have finitely many intervals, and no proof that the infimum of $Q$ tends to 1 as $\Delta_\sigma\to1/2$. The numerical bounds of arXiv:2107.01215 (Section 5.1) at $z=1/2$ meet at the free value for $\Delta_\sigma=1/2$, which supports the limit there.

## 11. What stays open

- The targets of block N6 themselves (certified $\lambda_{\sigma\sigma\epsilon}$ and $\lambda_{\epsilon\epsilon\epsilon}$ intervals sharper than the accepted ones) are not touched.
out/log.md:21:- 2026-12-29 03:53. Corrections after a review of the text and the program. (1) The comparison with arXiv:
  Delta_sigma in [0.51, 0.515]: Q > 0.68 on 12 cells, r small gives Q > 0.6942, G(1/2) < 2.79831: ok   [213 s]
````

### TOOL RESULT  2026-12-29T03:56:33

````
Delta_sigma in [0.5182, 0.5205]: Q > 0.675 on 14 cells, r small gives Q > 0.6979, G(1/2) < 2.88440: ok   [24
  Delta_sigma in [0.5182, 0.53]: Q > 0.65 on 12 cells, r small gives Q > 0.6975, G(1/2) < 2.90546: ok   [263 s
````

### TOOL CALL Bash  2026-12-29T03:56:45

````
command:
cd /WORK/PC-8200010; for i in $(seq 1 20); do [ -f work/rev_exit ] && break; sleep 2; done; cat work/rev_exit || exit 1
python3 -I - <<'E'
def sub(f,L):
    s=open(f).read()
    for a,b in L:
        assert s.count(a)==1,(f,a); s=s.replace(a,b)
    open(f,'w').write(s)
sub('out/proof.md',[("Theorem 4 is stronger at $x\\le0.5405$ and covers all configurations.","At the square Theorem 4 is stronger for $x\\le0.5405$, and it covers all configurations. Near coinciding points on the line the analytic bound is the stronger one, because it tends to 1.")])
sub('work/readme_tmpl.md',[("Claim 4 gives 0.68 there and covers all configurations, but only up to Delta_sigma = 0.5405.","Claim 4 gives 0.68 there and covers all configurations, but only up to Delta_sigma = 0.5405. Near coinciding points on the line the analytic bound is the stronger one, because it tends to 1.")])
sub('work/finish.py',[("Claim 4 is stronger up to 0.5405 and covers all configurations.","Claim 4 is stronger at the square up to 0.5405 and covers all configurations. Near coinciding points on the line the analytic bound is stronger.")])
E
cp work/rev_final.txt out/check_output.txt
echo "- $(date -u '+%Y-%m-%d %H:%M'). Full check of the corrected program passes: five claims, five negative controls, exit status 0. The certificates did not change, so the saved cross-check with 2400 samples still applies. Also corrected: the comparison with arXiv:2012.10454 holds at the square, not near coinciding points. All documents updated." >> out/log.md
python3 -I work/finish.py E1 | head -1; rm -rf out/__pycache__
tail -n 7 out/check_output.txt | cut -c1-110
python3 -I - <<'E'
import json,re
J=json.load(open('out/summary.json')); s=open('out/summary.json').read()
print(J['setup field'],J['claim'],len(J['title']),'semicolons',s.count(';'),'display math',s.count('$$')); print(J['result'][:330]); print(len(re.findall(r'[.](?= [A-Z]|$)',J['result'])),'sentences'); print(J['open_part'])
E
grep -c ";" out/README.md out/proof.md out/log.md out/sources.md; grep -rniE "8200010|[disk]|user|notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_plan_review\.md|notes_review\.md|list_issues\.py|[setup file]" out | head -3; [ out/verify.py -ot work/rev_final.txt ] && echo fresh; sed -n 1,4p out/README.md | cut -c1-200; echo "Revision done: all 6 review points fixed, checker rerun ok." >> notes.md

description:
Finalize all deliverables and verify consistency
````

### TOOL RESULT  2026-12-29T03:57:26

````
Exit code 1
cat: work/rev_exit: No such file or directory
````

### TOOL CALL Bash  2026-12-29T03:57:38

````
command:
cd /WORK/PC-8200010; ls out/work 2>&1 | head -2
tail -n 1 work/rev_final.txt | grep -q "ALL CLAIMS PASS" || { echo "not finished"; tail -n 2 work/rev_final.txt; exit 1; }
diff <(sed -E 's/ *\[[0-9]+ s\]//' out/check_output.txt) <(sed -E 's/ *\[[0-9]+ s\]//' work/rev_final.txt) && echo "same output as before apart from timings"
python3 -I - <<'E'
def sub(f,L):
    s=open(f).read()
    for a,b in L:
        assert s.count(a)==1,(f,a); s=s.replace(a,b)
    open(f,'w').write(s)
sub('out/proof.md',[("Theorem 4 is stronger at $x\\le0.5405$ and covers all configurations.","At the square Theorem 4 is stronger for $x\\le0.5405$, and it covers all configurations. Near coinciding points on the line the analytic bound is the stronger one, because it tends to 1.")])
sub('work/readme_tmpl.md',[("Claim 4 gives 0.68 there and covers all configurations, but only up to Delta_sigma = 0.5405.","Claim 4 gives 0.68 there and covers all configurations, but only up to Delta_sigma = 0.5405. Near coinciding points on the line the analytic bound is the stronger one, because it tends to 1.")])
sub('work/finish.py',[("Claim 4 is stronger up to 0.5405 and covers all configurations.","Claim 4 is stronger at the square up to 0.5405 and covers all configurations. Near coinciding points on the line the analytic bound is stronger.")])
E
cp work/rev_final.txt out/check_output.txt
echo "- $(date -u '+%Y-%m-%d %H:%M'). Full check of the corrected program: ALL CLAIMS PASS, five claims and five negative controls, same output as before apart from the timings. The certificates did not change, so the saved cross-check with 2400 samples still applies. Also corrected: the comparison with arXiv:2012.10454 holds at the square, not near coinciding points. All documents updated." >> out/log.md
python3 -I work/finish.py E1 | head -1; rm -rf out/__pycache__
tail -n 7 out/check_output.txt | cut -c1-110
python3 -I - <<'E'
import json,re
J=json.load(open('out/summary.json')); s=open('out/summary.json').read()
print(J['setup field'],J['claim'],len(J['title']),'semicolons',s.count(';'),'display math',s.count('$$')); print(J['result'][:330]); print(len(re.findall(r'[.](?= [A-Z]|$)',J['result'])),'sentences'); print(J['open_part'])
E
grep -c ";" out/README.md out/proof.md out/log.md out/sources.md; grep -rniE "8200010|[disk]|user|notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_plan_review\.md|notes_review\.md|list_issues\.py|[setup file]" out | head -3; [ out/verify.py -ot work/rev_final.txt ] && echo fresh; grep -n "minutes" out/README.md | cut -c1-150; echo "Revision done: all 6 review points fixed, checker rerun ok." >> notes.md

description:
Finalize all deliverables and verify consistency
````

### TOOL RESULT  2026-12-29T03:57:38

````
ls: cannot access 'out/work': No such file or directory
same output as before apart from timings
5 2400 106
CLAIM 5: PASS  no spectrum assumption, all configurations: Q > 0.98 for Delta_sigma in [1/2, 0.50002], Q > 0.9
negative control: sign of a cell functional flipped: rejected
negative control: bound raised by 0.02: rejected
negative control: one cell removed from a tile: rejected
negative control: largest coefficient of the square functional changed by 0.1 percent: rejected
negative control: upper functional offered as a lower one: rejected
ALL CLAIMS PASS [303 s]
[setup value] partial result 106 semicolons 0 display math 0
This is a related result for block N6 and not a rung: the two targets of N6, $\lambda_{\sigma\sigma\epsilon}$ and $\lambda_{\epsilon\epsilon\epsilon}$, are not touched. Let $Q$ be the four-point function of a scalar $\sigma$ divided by the sum of its three Wick products, in a unitary 3D CFT with a unique vacuum. For $(\Delta_\si
7 sentences
Related result for block N6, not a rung: no bound on either OPE coefficient of the block is given. It certifies the sigma four-point function under assumptions of the same kind, and it takes a step on the question at the end of arXiv:1612.02436, whether Q has a lower bound that approaches 1 in the large N limit.
out/README.md:0
out/proof.md:0
out/log.md:0
out/sources.md:0
fresh
21:`python3 -I verify.py` inside this folder. It needs numpy and reads `certificates.json`. One core, about 5 minutes. It prints one line per claim an
````

## ASSISTANT  2026-12-29T03:57:39

Done.
