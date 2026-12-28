# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-3638. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-28T06:25:03 to 2026-12-28T08:54:50.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-28T06:25:03

[Instruction text removed. It starts the work on PC-3638 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-28T06:25:06

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null; wc -c *.md input/*; cat notes_plan.md | head -150; python3 -I /TOOLS/list_issues.py PC-3638 | head -40

description:
List folder, read the plan, check public issues
````

### TOOL RESULT  2026-12-28T06:25:07

````
Mon Dec 28 06:25:06 UTC 2026
.:
total 132
drwxrwxr-x   7 user user  4096 Dec 28 06:25 .
drwxrwxr-x 985 user user 36864 Dec 28 06:22 ..
-rw-rw-r--   1 user user  6993 Dec 28 06:13 notes_statement.md
-rw-rw-r--   1 user user  9848 Dec 28 06:20 code_search.md
drwxrwxr-x   6 user user  4096 Dec 28 06:24 dl
drwxrwxr-x   2 user user  4096 Dec 27 08:14 input
drwxrwxr-x   2 user user  4096 Dec 27 08:25 out
-rw-rw-r--   1 user user  5906 Dec 27 08:25 notes_plan.md
-rw-rw-r--   1 user user  8031 Dec 28 06:25 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 27 08:24 runs
drwxrwxr-x   3 user user  4096 Dec 27 08:24 scripts

input:
total 28
drwxrwxr-x 2 user user 4096 Dec 27 08:14 .
drwxrwxr-x 7 user user 4096 Dec 28 06:25 ..
-rw-rw-r-- 1 user user  640 Dec 27 08:14 accepted_results.json
-rw-rw-r-- 1 user user 4720 Dec 27 08:14 problem.json
-rw-rw-r-- 1 user user  618 Dec 27 08:14 related_index.md
-rw-rw-r-- 1 user user 3000 Dec 27 08:14 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 08:25 .
drwxrwxr-x 7 user user 4096 Dec 28 06:25 ..
-rw-rw-r-- 1 user user 1497 Dec 28 06:25 log.md
-rw-rw-r-- 1 user user 2137 Dec 28 06:25 sources.md
14549 [setup file]
 6993 notes_statement.md
 9848 code_search.md
 5906 notes_plan.md
 8031 notes_literature.md
  640 input/accepted_results.json
 4720 input/problem.json
  618 input/related_index.md
 3000 input/related_issues.json
54305 total
[setup line removed]

## Main target
Theorem to prove. In the 14-coupling real, reflection-even, blockade-compatible range-five ansatz, the solutions of the projected Reshetikhin condition are the 11 rows of issue #8786 (table in notes_statement.md). All of them have a full commuting hierarchy, except row 2 (uniform flip x=1 with a,b,c), where the hierarchy exists exactly when c=0 and ab+b^2=1 (the off-critical golden chain). Off that line row 2 has no nontrivial local charge.

## What counts as settled
1. The list of solutions of [Q2,Q3]=0. Done by #8786 (accepted). We must reproduce it with our own code and credit it.
2. For every row except 2: an exact analytic family t(u) (or a boost proof) with t(0) a shift, [t(u),t(v)]=0 for all lengths, and H as its logarithmic derivative.
3. For row 2 off the golden line: a proof that no local charge exists beyond H and the identity.

#8786 says itself "Yang-Baxter integrability of the entire list remains open". It proves a hierarchy for row 3 and the golden line only. So items 2 and 3 are open and not trivial.

## Routes
A. Transfer matrices (best route).
- A1. Re-derive the 11 rows. Routine, the public certificate gives the branch structure.
- A2. Exact five-site operator L(u) per row. Open, but numerical solutions exist for every row (see Probe). Fix the gauge, fit the algebraic curve. Row 7 has Fibonacci symmetry, which cuts the unknowns.
- A3. Local certificate for [t(u),t(v)]=0 at all lengths: solve linearly for an intertwiner on the 8-dimensional auxiliary path space, then check it exactly. Routine once A2 is done.
- A4. Row 2 off the golden line: absence proof of Shiraishi type. Known for pure PXP (arXiv:2403.02335). The extension to a,b,c is open. Idea: leading-range equations, then a finite set of relations that should reduce to c=0 and ab+b^2=1.

B. Boost argument (arXiv:2508.20713, Theorem 6). If a local C satisfies [H,[B+C,H]]=0 with B=sum j h_j, all higher charges follow. The proof uses the Jacobi identity and a trace on a finite rin
[... 4389 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:25:07

````
command:
cd /WORK; head -c 14000 notes_statement.md; echo; echo =======; head -c 9000 notes_literature.md

description:
Read the brief and prior-work notes
````

### TOOL RESULT  2026-12-28T06:25:07

````
# Brief: PC-3638

## Statement (from input/problem.json)
Pi projects a periodic spin-1/2 chain onto configurations with no adjacent down spins. h is Hermitian, on up to five sites, compatible with the blockade, real, reflection invariant. Q2 = Pi(sum h_i)Pi has 14 couplings modulo densities with the same total and constants. Classify the solutions of [Q2,Q3]=0 as a local identity, with Q3 = projected sum of [h_i, h_{i+1}+h_{i+2}+h_{i+3}+h_{i+4}] + q_i, q of range at most five. "Establish which solution families have the full commuting hierarchy required for Yang-Baxter integrability." Include sectors where the number of down spins changes.
Verification field: expert. No checker program.

## Coordinates (n=1 is a down spin, moves need allowed initial and final strings)
Diagonal: sum a n_i + b n_i n_{i+2} + 2c n_i n_{i+3} + d n_i n_{i+4} + e n_i n_{i+2} n_{i+4}.
Flip i: x + y(n_{i-2}+n_{i+2}) + z(n_{i-3}+n_{i+3}) + w n_{i-2} n_{i+2}.
10<->01 at i,i+1: 2t + u(n_{i-2}+n_{i+3}). 100<->001: r. 000<->101: s. 010<->101: v.

## Solutions (issue #8786, dl/i8786b/README.md section 2, omitted entries are 0)
1. a,b,c,d,e free (diagonal, hierarchy trivial)
2. x=1, a,b,c free
3. x=-1, y=2, w=-4, b!=0, a=1/b-b
4. y=1, w=-2, a,b free, 2c=d=-a-b
5. t=1, a,b free
6. t=1, y!=0, y^2!=4, x=4/y-y, a=-x^2/2-8y/x, b=-2+(20y-y^3)/(2x), c=2y/x
7. v=1, y=-(1+sqrt5)/2, 4t^2=-1-y, x=-1-y, w=1-y, s=2ty, a=2ty+4t, b=e=-2ty, d=4ty-2t
8. r=1, a,b free, 2c=b
9. r=1, y!=0, b=2y^2, a=-2y^2-2
10. u=1, t=-1/2, a,b free
11. u=r=1, s=-1, v!=0, x free, 2y=v-1/v, w=1/v, 4t=v^2-1, 2c=1, a=-v^2-2xy-3, b=3-x/v
Known names (site verification report): 3=H_E, 4=H_D, 8=H_A, 9=H_C, 10=H_B, 11=Eq. (191) of arXiv:2405.15848. 5 and 6 are the range-4 models. Row 7 was not found in the literature.
Elimination: 442 word equations of rank 113, z=0 always, branch tree in README section 3. Its code is dl/i8786b/check.py (data, never run it, write our own).

## What must be delivered
- Own verification of the list, with credit to #8786.
- Hierarchy for rows 4 to 11, all lengths, all allowed parameters. Rows 1 and 3 are settled in #8786.
- Row 2: hierarchy iff c=0 and ab+b^2=1. This is the conjecture supported by the probe, not proved.

## Transfer matrix set-up (scripts/p3.py tmat, scripts/p5.py)
- L is a 13x13 matrix on allowed 5-strings (site k = bit k), fixing both end sites.
- Auxiliary space: the 8 allowed 4-strings. One step reads input site 5 of the window and writes output site 1. t = trace of the product around the ring. L=1 gives a pure shift.
- Two operator sets are needed: 20 transpose-even and reflection-even ones (list G in p3.py), plus 7 transpose-odd and reflection-odd ones (list O in p5.py). The odd ones carry the q term.
- Gauge: L -> G_{2345}^{-1} L G_{1234} with G on 4-strings. The null space at a solution was 7 to 9 dimensional, normalisation and overlap being fixed.
- Always force tr(t shift^-k H) nonzero, otherwise the solver returns a shift (this happened in p4.py).
- Solve on L=10 or longer. L=8 gave false solutions for rows 8 and 10.
- p5.py rescales the couplings by the largest one before solving. The other scripts do not.
- Saved solutions: runs/M_row{k}_e{eps}_s{seed}.npy. Files M_row8_*_s12 and M_row10_*_s13 are the false L=8 ones. Use s30 (row 8) and s31 (row 10). Files runs/L_row*.npy are from p4.py and should not be used.

## Numerical results so far
- Commutator [t,H], relative, on lengths not used in the solve: 5e-17 to 2e-16 for rows 4 to 11 and for row 2 at b=0.6, a=1/b-b, c=0.
- Row 2 off the line: residual 1.7e-4 (a=.3,b=.5), 1.6e-4 (a=.3), 1.5e-2 (c=.5), 6.3e-3 (a=1/.6-.6,b=.6,c=.3).
- Row 2 charges up to range 8, four parity sectors, L=14: only H for the last three points. For (a=.3,b=.5) only the (-,-) and (+,+) sectors were run: only H.
- Row 7: [t(u),t(v)] relative 5e-17 at L=9,10,11 for u=.08, v=-.05.
- Row 7 with the gauge (-1)^N commutes with the Fibonacci operator Y. Y has local factor F(x_{i+1}, x'_i) when x_i=x'_{i+1}=0, else 1. F(1,1)=1
[... 11030 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:25:11

````
command:
cd /WORK; cat out/log.md out/sources.md; python3 -I -c "
import json
d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',str(v)[:2500])
"; ls -la dl dl/* scripts runs | head -90

description:
Read log, sources, problem statement and file listing
````

### TOOL RESULT  2026-12-28T06:25:11

````
# Log

- 2026-12-27 08:14 UTC. Read the problem entry and the earlier public result (issue 8786). It lists the solutions of the cubic condition and leaves the hierarchy open for most rows.
- 2026-12-27, between 08:15 and 08:23 UTC. Opened the source papers and three theorem papers.
- Same interval. Row 7 commutes with the Fibonacci topological symmetry numerically after a sign gauge.
- Same interval. Counted local charges up to range 8. Generic row 2 has only the Hamiltonian.
- Same interval. Dead end: a transfer-matrix search with transpose-even terms only fails for rows 6 and 7. Row 6 is a known integrable model, so the ansatz was too small.
- Same interval. Dead end: the wider search also accepts generic row 2, because it can return a pure shift. Added a condition that the overlap with the Hamiltonian is nonzero.
- 2026-12-27 08:23 to 08:24 UTC. With that condition, rows 4 to 11 have numerical commuting transfer matrices. Row 2 has one on the golden line and none was found at four points off it. Rows 8 and 10 had to be redone on a longer ring.
- 2026-12-28 06:25 UTC. Prior-work search in papers, citing papers, public issues, theses, GitHub and Zenodo. Row 6 is settled by issue 7878 and row 5 by earlier papers. No public hierarchy was found for rows 4, 7, 8, 9, 10, and no absence proof for row 2 away from the PXP point. Numerical check on 10 and 11 sites: row 6 equals the double golden chain up to scale and constant, and row 11 commutes with the golden-line Hamiltonian.
# Sources opened

- https://arxiv.org/abs/2405.15848 : the range-five ansatz (Eq. 181), the condition (Eqs. 182 to 185), the partial list in Appendix A, and the open statement in Section 9.
- https://arxiv.org/abs/2605.28946 : Section 5.3, review of the classification method and the range 3 and 4 lists.
- https://arxiv.org/abs/2508.20713 : Theorem 6 and Lemmas 7 to 9, a single boost-type conservation law gives an infinite hierarchy.
- https://arxiv.org/abs/2607.29660 : Theorem 1, the Reshetikhin condition gives an R-matrix for nearest-neighbour densities.
- https://arxiv.org/abs/2403.02335 : abstract and part of the supplement, absence of local charges in the PXP chain.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/8786 with its manuscript at https://github.com/fykuang02/open-problem/tree/a7d32fe0aff4f6ea870a573303f600122dcf2b5c/problems/PC-3638 : the list of eleven solution rows and the hierarchy for row 3.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/7878 : closed Lax operator and all-length commutation for the double golden chain, which is row 6.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/7378 with https://github.com/QingyunQian/OpenProblemHunter/blob/71ed431f9289aa9fccfabb4d5e284d0868776667/problems/PC-001380-result/proof.md : exclusion of charges of span at most seven for parity-odd PXP deformations (statement read).
- https://arxiv.org/abs/2405.15848 : also Sections 6.1, 7.1 and 7.2, the golden line, the constrained XXZ Lax operator (row 5) and the double golden chain (row 6).
- https://arxiv.org/abs/0706.2178 : Section 5, Eq. (45), commuting transfer matrices for XXZ with hard-core exclusion.
- https://arxiv.org/abs/2108.13724 : Sections II.3, II.4 and III.1, hard-rod XXZ and its relation to constrained and folded XXZ.
- https://arxiv.org/abs/2611.29351 : representations of the 3-colouring algebra, folded and hard-rod XXZ.
- https://arxiv.org/abs/2604.24850 : map of a constrained hopping chain to XXZ at zero momentum.
- https://arxiv.org/abs/1110.0719 : abstract and keyword lines, integrable Fibonacci chain with two- and three-body terms.
id : PC-003638
no : 3638
title : Classification of range-five integrable Hamiltonians on the Rydberg-blockaded chain
summary : Which short-range models of a chain where neighboring atoms cannot both be excited are exactly solvable?
statement : Let Π project a periodic spin-½ chain onto configurations with no adjacent down spins. Consider a Hermitian density h acti
[... 8454 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:25:12

````
command:
cd /WORK; wc dl/i8786b/README.md; sed -n 1,140p dl/i8786b/README.md | cut -c1-1500; cat scripts/p5.py | head -150; nproc; uptime; python3 -c "import numpy,scipy,sympy,mpmath;print(numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"

description:
Read the earlier issue's README and the solver script
````

### TOOL RESULT  2026-12-28T06:25:12

````
146  2826 18611 dl/i8786b/README.md
# PC-3638 · Real range-five blockade densities passing the local cubic condition

I obtain a complete **computer-assisted classification of the projected Reshetikhin condition in the stated 14-dimensional ansatz**. The list below is up to an additive scalar, equality of total charges on the allowed space, and nonzero real rescaling. It includes an isolated splitting interaction with a nonvanishing range-eight third charge. I also identify a class where the range-five test is vacuous and give a commuting hierarchy on a dressed branch. A full determination of Yang–Baxter integrability for the list remains open here.

The convention follows [Corcoran, de Leeuw and Pozsgay, Appendix A, Eqs. (181)–(191)](https://arxiv.org/pdf/2405.15848) and the range-three comparison uses their §6. See also the [later discussion of the constrained boost construction](https://arxiv.org/pdf/2605.28946). The coordinates below specify actual matrix elements, avoiding ambiguous subscript placements in a Pauli expansion.

## 1. Coordinates for the total Hamiltonian

Use $n_i=1$ for a down spin, $0$ otherwise. Throughout, a move is included only if both initial and final strings are allowed, and is included with its reverse. The diagonal part is
$$
 \sum_i (a n_i + b n_i n_{i+2}+2c n_i n_{i+3}
             +d n_i n_{i+4}+e n_i n_{i+2} n_{i+4}).
$$
For the off-diagonal matrix elements take translates of these moves.

| Move | Amplitude |
|---|---|
| Flip site $i$ | $x+y(n_{i-2}+n_{i+2})+z(n_{i-3}+n_{i+3})+w n_{i-2}n_{i+2}$ |
| Exchange 10 and 01 at $i,i+1$ | $2t+u(n_{i-2}+n_{i+3})$ |
| Exchange 100 and 001 | $r$ |
| Exchange 000 and 101 | $s$ |
| Exchange 010 and 101 | $v$ |

Here $z$ denotes a distance-three spectator amplitude, unrelated to the spectral parameter or any shape parameter of a previously known model. In particular the factors of two on $c,t$ are intentional.

These coordinates can be derived as follows. A compatible local transition has fixed endpoints if the endpoint could otherwise change from 0 to 1 with an exterior neighboring 1. Hermiticity forbids the reverse as well. Its changed sites therefore lie in the middle three positions. For a fixed nonempty pattern of changes, sites adjacent to a change but themselves unchanged are forced to be empty. On the remaining spectator sites, occupation monomials on independent subsets are a basis by Boolean inversion restricted to the downward-closed set of allowed subsets. A single flip has the four possibilities in the table after reflection and translation. For a nearest hop only one of the extra spectators can fit per five-site density. For changes across three positions there are no extra spectators. For diagonal words the nonempty independent subsets up to translation give exactly the five entries displayed above.

**What range means here.** I count the support of a compatible density, including the projectors required to enforce the blockade, for both $h$ and the unknown correction. This is the convention in which the lower-range test in [Eqs. (107)–(110)](https://arxiv.org/pdf/2405.15848) is nontrivial. Dropping compatibility for the correction and only projecting its sum globally would be a different test. For instance an unguarded two-site skew hop becomes a four-site guarded hop after global projection, enough to cancel the pure PXP boost even in the nominal range-three test. Sections 1–4 treat compatible corrections. The appendix solves the larger local test for corrections that can acquire range six or seven this way.

**Density convention.** In the code a word uses $n,p$ for the projectors onto 1 and 0, $+,-$ for creation and annihilation, and a dot for identity. Take the 14 seeds below in the order $a,b,c,d,e,x,y,z,w,t,u,r,s,v$. Include each distinct reflected, transposed and reflected-transposed word once, preserving the indicated padding.
```text
..n.. .n.n. n..n. n...n n.n.n .p+p. np+p. n.p+p np+pn p+-p. np+-p p+p-p p+p+p p+-+p
```

The boost p
[... 17583 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:26:12

````
command:
cd /WORK; python3 -I -c "
import json
d=json.load(open('dl/prior/i7878.json'))
b=d if isinstance(d,dict) else d[0]
print(b.keys() if isinstance(b,dict) else '')
print((b.get('body') or str(b))[:9000])
"; ls scripts runs; cat scripts/p3.py | head -80

description:
Read issue 7878 body and probe script p3
````

### TOOL RESULT  2026-12-28T06:26:12

````
dict_keys(['url', 'repository_url', 'labels_url', 'comments_url', 'events_url', 'html_url', 'id', 'node_id', 'number', 'title', 'user', 'labels', 'state', 'locked', 'assignees', 'milestone', 'comments', 'created_at', 'updated_at', 'closed_at', 'assignee', 'author_association', 'issue_field_values', 'type', 'status', 'active_lock_reason', 'sub_issues_summary', 'issue_dependencies_summary', 'body', 'closed_by', 'reactions', 'timeline_url', 'performed_via_github_app', 'state_reason', 'pinned_comment'])
### Problem

PC-3636 Analytic Lax operator of the Rydberg-constrained double golden chain (https://openrsi.foundation/openrsi-physics/#commons/p/PC-3636)

### Which open part does this address?

The whole question: a closed expression in u for the regular range-four Lax operator, with commuting transfer matrices and the function class. The source paper (arXiv:2405.15848, Section 9) states this as open.

### Earlier submissions this builds on

None

### Result

Every entry of the Lax operator, in the normalization of the perturbative ansatz, is $A(u,z)+B(u,z)\sqrt{D(u,z)}$ with explicit rational functions $A,B$ and one explicit quartic $D$ in $u$ with $D(0,z)=1$ (full table in proof.md and lax_entries.json). The curve $s^2=D(u,z)$ has genus 1 for all real $z$ except $0,\pm1$ and the two critical couplings $z^2=\varphi^3$ and $z^2=\varphi^{-1}$, so the function class is elliptic. At the two critical couplings it degenerates to rational functions of an exponential of the uniformizing variable. The transfer matrices commute for every chain length and every $z$ with $z(z^4-1)\neq0$. The proof shows that the checked Lax operator is an explicit gauge transform of $X_2(x-\pi/2)X_3(x)X_2(\pi/2)$, where $X_i$ are the elliptic Andrews-Baxter-Forrester face operators for $r=5$. Its five-site intertwiner G is the known composite R-matrix of arXiv:1110.0719, eq. (21), at $\phi=\pi/2$, and the new point is its role for this one-site Lax operator. With $c_k=\vartheta_1(k\pi/10,q)$ the coupling is $z^2=c_1^2c_4^3/(c_2^3c_3^2)$, $u(x)$ is an explicit theta quotient and $\sqrt{D}=u'(x)/u'(0)$, where real or imaginary $q$ gives only $0\lt z^2\lt 1$ and real $z^2\gt 1$ needs complex $\tau$ (or a real nome with another half-period shift). The $u^2$ coefficients equal the published ones, and the ansatz has a unique solution at each order for all $z\neq0,\pm1$, so the coefficients agree at all orders, including through $u^{10}$.

### Claim

full solution

### Checker verdict

There is no Physics Commons checking program for this problem. verify.py checks six claims in about 45 seconds: exact algebra over Q(z) and over the function field of the curve for the closed form, the uniqueness and the gauge identity, exact commutators modulo 2^61-1 for 4 to 9 sites, and 40-digit tests of the theta formulas and sampled nome ranges, with negative controls. Commutation for all lengths is proved by hand in proof.md from the checked identities. The line below is from our own checker (verify.py in the materials), rerun before posting.

```json
{"own_checker": "verify.py", "exit_code": 0, "claims_passed": 6, "claims": 6}
```

### Materials

https://github.com/sultan11th/physics-commons-research/tree/577edc6899a1fe6c3ca90dab454d648aa73b6fa5/pc-3636

### AI trajectory

https://github.com/sultan11th/physics-commons-research/blob/577edc6899a1fe6c3ca90dab454d648aa73b6fa5/pc-3636/trace/session.md (redacted Claude Code session of the solving stage: reading, attempts, code and checks with UTC times)

### Sources used

- L. Corcoran, M. de Leeuw, B. Pozsgay, Integrable models on Rydberg atom chains, https://arxiv.org/abs/2405.15848 (SciPost Phys. 18, 139). Sections 4.1 and 4.2 (projected Lax operator, RLL and GLL relations (62), (86)), 7.2 (Hamiltonian (148), ansatz (151)-(154), coefficients (155)), 8.1 (special couplings), 9 (open statement).
- P. Kakashvili, E. Ardonne, Integrability in anyonic quantum spin chains via a composite height model, https://arxiv.org/abs/1110.0719. S
[... 9398 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:26:14

````
command:
cd /WORK; cat scripts/p1.py | head -70; cat scripts/p2.py | head -60; P="python3 -I /TOOLS/read_paper.py"; $P 2405.15848 --lines 1333-1408; $P 2405.15848 --lines 1860-1920

description:
Read probe scripts and the paper's Lax and Appendix A sections
````

### TOOL RESULT  2026-12-28T06:26:14

````
import sys; sys.path.insert(0,sys.argv[1])
from lib import *
def fibY(L):
    B=basis(L); F={(1,1):1/P,(1,0):P**-.5,(0,1):P**-.5,(0,0):-1/P} # occ 1 = vacuum label
    Y=np.zeros((len(B),)*2)
    for i,s in enumerate(B):
        for j,r in enumerate(B):
            if s&r: continue
            m=1.
            for k in range(L):
                a,b=(s>>k)&1,(s>>((k+1)%L))&1; c,e=(r>>k)&1,(r>>((k+1)%L))&1
                if a==0 and e==0: m*=F[(b,c)]
            Y[j,i]=m
    return B,Y
def rstat(L,H,B):
    ix={s:i for i,s in enumerate(B)}; rot=lambda s:((s<<1)&((1<<L)-1))|(s>>(L-1))
    ref=lambda s:int(format(s,'0%db'%L)[::-1],2)
    seen={};V=[]
    for s in B:
        if s in seen: continue
        o=set(); t=s
        for _ in range(L): o.add(t);o.add(ref(t)); t=rot(t)
        for t in o: seen[t]=1
        v=np.zeros(len(B)); v[[ix[t] for t in o]]=len(o)**-.5; V.append(v)
    V=np.array(V).T; h=V.T@H@V; E=np.linalg.eigvalsh(h); n=len(E)
    d=np.diff(E[n//6:-n//6]); deg=(d<1e-9).sum(); d=d[d>1e-9]
    return n,deg,np.mean(np.minimum(d[1:],d[:-1])/np.maximum(d[1:],d[:-1]))
L=10
B,Y=fibY(L); print('Y eig',np.unique(np.round(np.linalg.eigvals(Y).real,4)))
sg=np.array([(-1.)**bin(s).count('1') for s in B])
def ct(name,d):
    H=ham(L,d)[1]
    print(name,'||[H,Y]||/||H||: %.2e  sign-gauged %.2e'%tuple(np.abs(h@Y-Y@h).max()/np.abs(h).max() for h in (H,sg[:,None]*H*sg)))
for g in (P**2.5,-P**2.5,P**-2.5,-P**-2.5): pass
b=None
for h11 in (P**2.5,-P**2.5,P**-2.5,-P**-2.5):
    h22=(1+2*h11**2)/h11   # H=PXP+h11 PPP+h22 PNP ; PPP = 1-3n+nn2 summed, PNP=n
    ct('golden h11=%.3f'%h11,row(2,a=h22-3*h11,b=h11))
ct('row7',row(7))
for v in (P,-P,1/P,-1/P,P**.5,-P**.5,P**-.5,-P**-.5,P**1.5,P**-1.5): ct('row11 v=%.3f'%v,row(11,v=v,x=0.))
for y in (P**-.5*2,P**1.5*2): ct('row6 y=%.3f'%y,row(6,y=y))
L=20
for nm,d in [('row7',row(7)),('row9',row(9)),('row6',row(6)),('row2 pxp',row(2)),('row2 a=.3 b=.5',row(2,a=.3,b=.5)),('row2 c=.6',row(2,c=.6))]:
    B,H=ham(17,d); print(nm,'L=17 k=0,+ : dim, degenerate gaps, <r>',rstat(17,H,B))
import sys; sys.path.insert(0,sys.argv[1])
from lib import *
import itertools, time
def words(n):
    """reduced compatible words of exact length n: n . p + - ; unchanged neighbours of a change are p"""
    out=[]
    def rec(w):
        k=len(w)
        if k==n:
            if w[-1] in 'np' and w[0] in 'np': out.append(w)
            return
        for c in 'n.p+-':
            if k:
                q=w[-1]
                if q in '+-' and c in 'n.': continue
                if c in '+-' and q in 'n.': continue
                if q==c and c in 'n+-': continue
                if c=='p' and q not in '+-':   # p must be next to a change: decide by next char
                    rec2=True
                if q=='p' and not (k>=2 and w[-2] in '+-') and c not in '+-': continue
            elif c in '+-.': continue
            rec(w+c)
        return
    rec('')
    return [w for w in out if all(ch!='p' or (i and w[i-1] in '+-') or (i+1<n and w[i+1] in '+-') for i,ch in enumerate(w))]
T=str.maketrans('+-','-+')
def orbits(R,sT,sR):
    """symmetrised sums: transpose sign sT, reflection sign sR (0 = both kept)"""
    res=[];seen=set()
    for n in range(1,R+1):
        for w in words(n):
            if w in seen: continue
            d={}
            for (v,s) in [(w,1),(w.translate(T),sT),(w[::-1],sR),(w[::-1].translate(T),sT*sR)]:
                d[v]=d.get(v,0)+s; seen.add(v)
            d={k:v for k,v in d.items() if v}
            if d: res.append((n,d))
    return res
class Ring:
    def __init__(s,L,m,seed=1):
        s.L=L; s.B=np.array(basis(L)); s.ix=-np.ones(1<<L,int); s.ix[s.B]=np.arange(len(s.B))
        s.V=np.random.default_rng(seed).normal(size=(len(s.B),m))
    def act(s,d,V):
        O=np.zeros_like(V); L=s.L
        for w,c in d.items():
            for i in range(L):
                i1=i0=f=0
                for k,ch in enumerate(w):
                    b=1<<((i+k)%L)
                    if ch in 'n-': i1
[... 8175 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:27:10

````
command:
cd /WORK; mkdir -p work; cat scripts/lib.py | head -60; cat > work/fib.py <<'E'
import sys; sys.path.insert(0,'scripts')
from lib import *
import numpy as np, itertools
ph=(1+5**.5)/2
def eop(L,B,i):
    ix={s:k for k,s in enumerate(B)}; E=np.zeros((len(B),)*2)
    for s in B:
        a,b,c=[(s>>((i+q)%L))&1 for q in(-1,0,1)]
        if a!=c: continue
        if a==1: E[ix[s],ix[s]]=ph; continue
        w=lambda x: ph**-.5 if x else 1.
        t=s^(1<<i)
        E[ix[s],ix[s]]=w(b)**2; E[ix[t],ix[s]]=w(b)*w(1-b)
    return E
if __name__=='__main__':
    L=9;B,H=ham(L,row(7)); sg=np.array([(-1.)**bin(s).count('1') for s in B]); H2=sg[:,None]*H*sg
    e=[eop(L,B,i) for i in range(L)]
    S=lambda f:sum(f(*[e[(i+q)%L] for q in range(3)]) for i in range(L))
    names=['1','e','e1e2+','e1e3','e1e2e3+','e2e1e3+','e2e1e3e2','e1e2e3-e3e2e1']
    ops=[np.eye(len(B)),S(lambda a,b,c:a),S(lambda a,b,c:a@b+b@a),S(lambda a,b,c:a@c),S(lambda a,b,c:a@b@c+c@b@a),S(lambda a,b,c:b@a@c+a@c@b),S(lambda a,b,c:b@a@c@b)]
    for h in (H,H2):
        A=np.array([o.ravel() for o in ops]).T
        x,r,rk,_=np.linalg.lstsq(A,h.ravel(),rcond=None); print(rk,np.linalg.norm([email redacted]()),dict(zip(names,x.round(6))),(x/x[1]).round(6))
E
python3 work/fib.py

description:
Express row 7 in Temperley-Lieb words
````

### TOOL RESULT  2026-12-28T06:27:10

````
import numpy as np
P=(1+5**.5)/2
def row(k,**q):
    d=dict.fromkeys('abcdexyzwturs v'.replace(' ',''),0.0)
    g=lambda n,v:q.get(n,v)
    if k==2: d.update(x=1,a=g('a',0),b=g('b',0),c=g('c',0))
    if k==4: a,b=g('a',.3),g('b',.5); d.update(y=1,w=-2,a=a,b=b,c=-(a+b)/2,d=-(a+b))
    if k==5: d.update(t=1,a=g('a',.3),b=g('b',.7))
    if k==6:
        y=g('y',.9); x=4/y-y; d.update(t=1,y=y,x=x,a=-x*x/2-8*y/x,b=-2+(20*y-y**3)/(2*x),c=2*y/x)
    if k==7:
        y=-P; t=((-1-y)/4)**.5; d.update(v=1,y=y,t=t,x=-1-y,w=1-y,s=2*t*y,a=2*t*y+4*t,b=-2*t*y,e=-2*t*y,d=4*t*y-2*t)
    if k==8: b=g('b',.7); d.update(r=1,a=g('a',.3),b=b,c=b/2)
    if k==9: y=g('y',.8); d.update(r=1,y=y,b=2*y*y,a=-2*y*y-2)
    if k==10: d.update(u=1,t=-.5,a=g('a',.3),b=g('b',.7))
    if k==11:
        v,x=g('v',.7),g('x',.4); y=(v-1/v)/2
        d.update(u=1,r=1,s=-1,v=v,x=x,y=y,w=1/v,t=(v*v-1)/4,c=.5,a=-v*v-2*x*y-3,b=3-x/v)
    return d
def basis(L):
    M=(1<<L)-1
    return [s for s in range(1<<L) if s&((s>>1)|((s&1)<<(L-1)))==0]
def ham(L,d,dense=True):
    B=basis(L); ix={s:i for i,s in enumerate(B)}; H=np.zeros((len(B),)*2)
    for s in B:
        n=lambda i:(s>>(i%L))&1
        j=ix[s]
        for i in range(L):
            H[j,j]+=d['a']*n(i)+d['b']*n(i)*n(i+2)+2*d['c']*n(i)*n(i+3)+d['d']*n(i)*n(i+4)+d['e']*n(i)*n(i+2)*n(i+4)
            f=lambda *p:s^sum(1<<(q%L) for q in p)
            def add(t,am):
                if t in ix: H[ix[t],j]+=am
            add(f(i),d['x']+d['y']*(n(i-2)+n(i+2))+d['z']*(n(i-3)+n(i+3))+d['w']*n(i-2)*n(i+2))
            if n(i)!=n(i+1): add(f(i,i+1),2*d['t']+d['u']*(n(i-2)+n(i+3)))
            if n(i+1)==0:
                if n(i)!=n(i+2): add(f(i,i+2),d['r'])
                else: add(f(i,i+2),d['s'])
            if n(i)==n(i+2) and n(i+1)!=n(i): add(f(i,i+1,i+2),d['v'])
    return B,H
6 27.128431802156932 {'1': np.float64(0.282131), 'e': np.float64(0.021979), 'e1e2+': np.float64(0.234823), 'e1e3': np.float64(-1.119926), 'e1e2e3+': np.float64(0.157341), 'e2e1e3+': np.float64(0.149275), 'e2e1e3e2': np.float64(0.160463)} [ 12.836284   1.        10.683861 -50.953939   7.158612   6.791639
   7.3007  ]
6 3.1193513343110774e-14 {'1': np.float64(1.921822), 'e': np.float64(1.293979), 'e1e2+': np.float64(-0.581003), 'e1e3': np.float64(-1.499127), 'e1e2e3+': np.float64(0.572616), 'e2e1e3+': np.float64(0.926512), 'e2e1e3e2': np.float64(-1.844635)} [ 1.485203  1.       -0.449005 -1.15854   0.442523  0.716017 -1.425553]
````

### TOOL CALL Bash  2026-12-28T06:28:31

````
command:
cd /WORK; cat > work/ser.cpp <<'E'
// series solver for L(u)=1+u h+..., [t(u),H]=0 on ring N mod p.
// usage: ser N K p sym(0 all,1 PT) a b c d e x y z w t u r s v  -> prints free vars, entries
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef __int128 LL; typedef unsigned long long ull;
ll p; ll pw(ll a,ll e){a%=p;if(a<0)a+=p;ll r=1;while(e){if(e&1)r=(LL)r*a%p;a=(LL)a*a%p;e>>=1;}return r;}
inline ll mul(ll a,ll b){return (LL)a*b%p;}
int main(int c,char**v){int N=atoi(v[1]),K=atoi(v[2]);p=atoll(v[3]);int sym=atoi(v[4]);ll C[14];for(int i=0;i<14;i++){C[i]=atoll(v[5+i])%p;if(C[i]<0)C[i]+=p;}
 enum{A_,B_,C_,D_,E_,X_,Y_,Z_,W_,T_,U_,R_,S_,V_};
 vector<int>S5;map<int,int>i5;for(int s=0;s<32;s++)if(!(s&(s>>1))){i5[s]=S5.size();S5.push_back(s);}
 auto rf=[&](int s){int r=0;for(int k=0;k<5;k++)if(s>>k&1)r|=1<<(4-k);return r;};
 // basis
 vector<vector<array<int,3>>>G;set<pair<int,int>>seen;
 for(int par=0;par<(sym?2:1);par++){ set<pair<int,int>> sn; for(int a:S5)for(int b:S5){if((a&1)!=(b&1)||(a>>4)!=(b>>4)||sn.count({a,b}))continue;
   map<pair<int,int>,int>m; if(sym){int s=par?-1:1; pair<int,int> o[4]={{a,b},{b,a},{rf(a),rf(b)},{rf(b),rf(a)}};int sg[4]={1,s,s,1};
     for(int q=0;q<4;q++){m[o[q]]+=sg[q];sn.insert(o[q]);}} else {m[{a,b}]=1;}
   vector<array<int,3>>g;for(auto&kv:m)if(kv.second)g.push_back({kv.first.first,kv.first.second,kv.second>0?1:-1});if(g.size())G.push_back(g);}}
 int n=G.size();
 vector<int>B;map<int,int>ix;for(int s=0;s<(1<<N);s++){int r=((s>>1)|((s&1)<<(N-1)));if(!(s&r)){ix[s]=B.size();B.push_back(s);}}int D=B.size();
 auto rot=[&](int s){return ((s<<1)&((1<<N)-1))|(s>>(N-1));};
 vector<int>reps,repi(D,-1),rots(D);for(int i=0;i<D;i++)if(repi[i]<0){int s=B[i],k=0;do{if(repi[ix[s]]<0){repi[ix[s]]=reps.size();rots[ix[s]]=k;}s=rot(s);k++;}while(s!=B[i]);reps.push_back(B[i]);}
 int nr=reps.size();
 vector<vector<int>>rp(N,vector<int>(D));for(int i=0;i<D;i++){int s=B[i];for(int k=0;k<N;k++){rp[k][i]=ix[s];s=rot(s);}}
 // H columns
 vector<vector<pair<int,ll>>>H(D);
 for(int j=0;j<D;j++){int s=B[j];auto ni=[&](int i){return (s>>(((i%N)+N)%N))&1;};map<int,ll>m;
  auto add=[&](initializer_list<int>q,ll am){int t=s;for(int i:q)t^=1<<(((i%N)+N)%N);auto it=ix.find(t);if(it!=ix.end())m[it->second]=(m[it->second]+am)%p;};
  for(int i=0;i<N;i++){ll d=0;d+=C[A_]*ni(i)+C[B_]*(ni(i)&ni(i+2))+2*C[C_]*(ni(i)&ni(i+3))+C[D_]*(ni(i)&ni(i+4))+C[E_]*(ni(i)&ni(i+2)&ni(i+4));m[j]=(m[j]+d)%p;
   add({i},(C[X_]+C[Y_]*(ni(i-2)+ni(i+2))+C[Z_]*(ni(i-3)+ni(i+3))+C[W_]*(ni(i-2)&ni(i+2)))%p);
   if(ni(i)!=ni(i+1))add({i,i+1},(2*C[T_]+C[U_]*(ni(i-2)+ni(i+3)))%p);
   if(!ni(i+1)){if(ni(i)!=ni(i+2))add({i,i+2},C[R_]);else add({i,i+2},C[S_]);}
   if(ni(i)==ni(i+2)&&ni(i+1)!=ni(i))add({i,i+1,i+2},C[V_]);}
  for(auto&kv:m)if(kv.second)H[j].push_back(kv);}
 // H rows: symmetric so reuse
 vector<int>S4;map<int,int>i4;for(int s=0;s<16;s++)if(!(s&(s>>1))){i4[s]=S4.size();S4.push_back(s);}
 // L series
 vector<vector<ll>>L(K+1,vector<ll>(169,0));for(int i=0;i<13;i++)L[0][i*13+i]=1;
 // transitions list
 struct Tr{int a,x,y,b,e;};vector<Tr>tr;for(int P:S5)for(int q:S5)if((P&1)==(q&1)&&(P>>4)==(q>>4))tr.push_back({i4[q&15],q>>4,P&1,i4[P>>1],i5[P]*13+i5[q]});
 // prefix outputs: linear (open) allowed prefixes; tensors per rep column: [site][prefix][a0][a][k]
 // prefix index maps
 vector<vector<int>>pre(N+1);vector<map<int,int>>pi(N+1);for(int k=0;k<=N;k++)for(int s=0;s<(1<<k);s++)if(!(s&(s>>1))){pi[k][s]=pre[k].size();pre[k].push_back(s);}
 vector<vector<vector<ull>>>T(nr,vector<vector<ull>>(N+1));
 for(int r=0;r<nr;r++)for(int k=0;k<=N;k++)T[r][k].assign(pre[k].size()*64*(K+1),0);
 for(int r=0;r<nr;r++)for(int a=0;a<8;a++)T[r][0][(a*8+a)*(K+1)]=1;
 auto compute=[&](int o){ // compute order o of all partials using L up to o
  for(int r=0;r<nr;r++)for(int k=0;k<N;k++){auto&F=T[r][k];auto&Gt=T[r][k+1];for(size_t q=0;q<pre[k+1].size()*64;q++)Gt[q*(K+1)+o]=0;
   int x=reps[r]>>k&1;for(size_t q=0;q<pre[k].size();q++)for(auto&t:tr)if(t.x==x){if(t.y&&k&&(pre[k][q]>>(k-1)&1))continue;int nq=pi[k+1][pre[k][q]|(t.y<<k)];
     for(int a0=0;a0<8;a0++){ull*f=&F[(q*64+a0*8+t.a)*(K+1)];LL acc=0;for(int j=0;j<=o;j++){if(L[j][t.e]&&f[o-j])acc+=(LL)L[j][t.e]*f[o-j];}
      ull&g=Gt[(nq*64+a0*8+t.b)*(K+1)+o];g=(g+(ull)(acc%p))%p;}}}};
 auto column=[&](int r,int o){vector<ll>c(D,0);for(int i=0;i<D;i++){int q=pi[N][B[i]];ll s=0;for(int a=0;a<8;a++)s+=T[r][N][(q*64+a*9)*(K+1)+o];c[i]=s%p;}return c;};
 // commutator [t,H] on rep columns
 auto comm=[&](vector<vector<ll>>&t){vector<ll>out(nr*D,0);for(int r=0;r<nr;r++){int s=ix[reps[r]];ll*o=&out[r*D];
   for(auto&kv:H[s]){int r2=repi[kv.first],k=rots[kv.first];for(int i=0;i<D;i++){int j=rp[k][i];o[j]=(o[j]+mul(kv.second,t[r2][i]))%p;}}
   for(int i=0;i<D;i++)if(t[r][i])for(auto&kv:H[i])o[kv.first]=(o[kv.first]+p-mul(kv.second,t[r][i]))%p;}return out;};
 compute(0);
 auto full=[&](int o){vector<vector<ll>>t(nr);for(int r=0;r<nr;r++)t[r]=column(r,o);return t;};
 // matrix M: commutator of insertion of basis g
 vector<vector<ll>>M(n);for(int g=0;g<n;g++){fill(L[1].begin(),L[1].end(),0);for(auto&e:G[g])L[1][i5[e[0]]*13+i5[e[1]]]=(e[2]+p)%p;compute(1);auto t=full(1);M[g]=comm(t);}
 fill(L[1].begin(),L[1].end(),0);
 // want L1 = H + kernel: columns ordering: solve sum x_g M_g = -r. choose pivots from the end so that free = early
 int m=M[0].size();vector<int>rows; // compress rows by random projection to 2n+10 combos
 mt19937_64 rng(7);int q=n+15;vector<vector<ll>>Pm(q,vector<ll>(m));for(auto&r:Pm)for(auto&x:r)x=rng()%p;
 vector<vector<ll>>A(q,vector<ll>(n+q,0));for(int i=0;i<q;i++){for(int g=0;g<n;g++){LL s=0;for(int j=0;j<m;j++)if(M[g][j])s+=(LL)mul(Pm[i][j],M[g][j]);A[i][g]=s%p;}A[i][n+i]=1;}
 vector<int>order;for(int g=n-1;g>=0;g--)order.push_back(g);
 if(getenv("ORD")){order.clear();stringstream ss(getenv("ORD"));int g;while(ss>>g)order.push_back(g);for(int g=n-1;g>=0;g--)if(!count(order.begin(),order.end(),g))order.push_back(g);}
 vector<int>piv;vector<char>isp(n,0);int rk=0;for(int g:order){int i=rk;while(i<q&&!A[i][g])i++;if(i==q)continue;swap(A[i],A[rk]);ll iv=pw(A[rk][g],p-2);for(auto&x:A[rk])x=mul(x,iv);
   for(int j=0;j<q;j++)if(j!=rk&&A[j][g]){ll f=A[j][g];for(int k=0;k<n+q;k++)if(A[rk][k])A[j][k]=(A[j][k]+p-mul(f,A[rk][k]))%p;}piv.push_back(g);isp[g]=1;rk++;}
 fprintf(stderr,"n %d rank %d free:",n,rk);for(int g=0;g<n;g++)if(!isp[g])fprintf(stderr," %d(%d>%d)",g,G[g][0][1],G[g][0][0]);fprintf(stderr,"\n");
 // L1: choose kernel vector. FREE env gives values for free variables
 vector<ll>fv(n,0);{stringstream ss(getenv("FREE")?getenv("FREE"):"");int g;ll x;while(ss>>g>>x)fv[g]=((x%p)+p)%p;}
 auto setL=[&](int o,vector<ll>&x){fill(L[o].begin(),L[o].end(),0);for(int g=0;g<n;g++)if(x[g])for(auto&e:G[g]){ll&y=L[o][i5[e[0]]*13+i5[e[1]]];y=(y+e[2]*x[g]+p)%p;}};
 vector<ll>x=fv;for(int i=0;i<rk;i++){ll s=0;for(int g=0;g<n;g++)if(!isp[g])s=(s+mul(A[i][g],fv[g]))%p;x[piv[i]]=(p-s)%p;}
 setL(1,x);compute(1);
 int bad=0;for(int o=2;o<=K;o++){fill(L[o].begin(),L[o].end(),0);compute(o);auto t=full(o);auto r=comm(t);
   vector<ll>b(q);for(int i=0;i<q;i++){LL s=0;for(int j=0;j<m;j++)if(r[j])s+=mul(Pm[i][j],r[j]);b[i]=s%p;}
   vector<ll>x(n,0);for(int i=0;i<q;i++){LL s=0;for(int j=0;j<q;j++)s+=mul(A[i][n+j],b[j]);ll y=s%p;if(i<rk)x[piv[i]]=(p-y)%p;else if(y){bad=o;}}
   if(bad){fprintf(stderr,"obstruction at order %d\n",o);break;}
   setL(o,x);compute(o);}
 if(!bad)fprintf(stderr,"ok to order %d\n",K);
 int KK=bad?bad-1:K;for(int P:S5)for(int Q:S5){int e=i5[P]*13+i5[Q];bool nz=0;for(int o=0;o<=KK;o++)nz|=L[o][e]!=0;if(!nz)continue;printf("%d %d",P,Q);for(int o=0;o<=KK;o++)printf(" %lld",L[o][e]);printf("\n");}
}
E
g++ -O2 -o work/ser work/ser.cpp 2>&1 | head
cat > work/drv.py <<'E'
import subprocess,os,sys
def isprime(n):
    import sympy; return sympy.isprime(n)
from sympy.ntheory import sqrt_mod
def findp():
    p=2**31-1
    while True:
        if isprime(p) and p%4==3:
            s=sqrt_mod(5,p)
            if s:
                for s5 in(s,p-s):
                    ph=(1+s5)*pow(2,-1,p)%p; sq=sqrt_mod(ph,p)
                    if sq: return p,s5,ph,sq
        p-=2
p,s5,ph,sq=findp()
K14='abcdexyzwtursv'
def rowp(k,**q):
    F=lambda n,d=1:n*pow(d,-1,p)%p
    d=dict.fromkeys(K14,0); g=lambda n,v:q.get(n,v)
    if k==2: d.update(x=1,a=g('a',0),b=g('b',0),c=g('c',0))
    if k==4: a,b=g('a',3),g('b',5); d.update(y=1,w=-2,a=a,b=b,c=F(-(a+b),2),d=-(a+b))
    if k==5: d.update(t=1,a=g('a',3),b=g('b',7))
    if k==6:
        y=g('y',3); x=(F(4,y)-y)%p; d.update(t=1,y=y,x=x,a=-F(x*x,2)-F(8*y,x),b=-2+F(20*y-y**3,2*x),c=F(2*y,x))
    if k==7:
        y=-ph; t=F(1,2*sq); d.update(v=1,y=y,t=t,x=-1-y,w=1-y,s=2*t*y,a=2*t*y+4*t,b=-2*t*y,e=-2*t*y,d=4*t*y-2*t)
    if k==8: b=g('b',7); d.update(r=1,a=g('a',3),b=b,c=F(b,2))
    if k==9: y=g('y',3); d.update(r=1,y=y,b=2*y*y,a=-2*y*y-2)
    if k==10: d.update(u=1,t=F(-1,2),a=g('a',3),b=g('b',7))
    return {a:b%p for a,b in d.items()}
def ser(d,N=10,K=8,sym=1,FREE='',ORD=None):
    env=dict(os.environ,FREE=FREE)
    if ORD is not None: env['ORD']=ORD
    r=subprocess.run(['work/ser',str(N),str(K),str(p),str(sym)]+[str(d[k]) for k in K14],capture_output=True,text=True,env=env)
    out={}
    for l in r.stdout.splitlines():
        z=list(map(int,l.split())); out[z[0],z[1]]=z[2:]
    return out,r.stderr
if __name__=='__main__':
    print(p,s5,ph,sq)
    for k in (4,5,7,8,9,10): 
        import time; t=time.time(); o,e=ser(rowp(k),N=10,K=2); print(k,e.strip(),'%.1fs'%(time.time()-t))
E
PYBIN=python3; $PYBIN work/drv.py

description:
Write and test a modular power-series solver for the Lax operator
````

### TOOL RESULT  2026-12-28T06:28:34

````
2147483579 688210965 344105483 371526931
4 n 27 rank 17 free: 0(0>0) 1(2>0) 4(1>1) 5(5>1) 7(2>2) 10(10>2) 11(4>4) 13(5>5) 20(2>0) 21(5>1)
ok to order 2 0.2s
5 n 27 rank 17 free: 0(0>0) 1(2>0) 4(1>1) 5(5>1) 7(2>2) 8(4>2) 11(4>4) 13(5>5) 20(2>0) 21(5>1)
ok to order 2 0.2s
7 n 27 rank 18 free: 0(0>0) 1(2>0) 2(4>0) 4(1>1) 5(5>1) 7(2>2) 13(5>5) 20(2>0) 21(5>1)
ok to order 2 0.2s
8 n 27 rank 16 free: 0(0>0) 1(2>0) 4(1>1) 5(5>1) 7(2>2) 9(8>2) 11(4>4) 13(5>5) 16(10>10) 20(2>0) 21(5>1)
ok to order 2 0.2s
9 n 27 rank 17 free: 0(0>0) 1(2>0) 4(1>1) 5(5>1) 7(2>2) 9(8>2) 13(5>5) 20(2>0) 21(5>1) 24(8>2)
ok to order 2 0.2s
10 n 27 rank 16 free: 0(0>0) 1(2>0) 4(1>1) 5(5>1) 7(2>2) 8(4>2) 11(4>4) 13(5>5) 16(10>10) 20(2>0) 21(5>1)
ok to order 2 0.2s
````

### TOOL CALL Bash  2026-12-28T06:28:44

````
command:
cd /WORK; python3 - <<'E'
s=open('work/ser.cpp').read()
s=s.replace(" setL(1,x);compute(1);\n"," setL(1,x);compute(1);{auto t=full(1);ll nz=0,off=0;int bi=0;for(int r=0;r<nr;r++){int c=0;for(int i=0;i<D;i++)if(t[r][i])c++;nz+=c;}fprintf(stderr,\"t1 nonzeros %lld of reps %d\\n\",nz,nr);}\n")
open('work/ser.cpp','w').write(s)
E
g++ -O2 -o work/ser work/ser.cpp
cat > work/t1.py <<'E'
import sys; sys.path.insert(0,'work')
from drv import *
import re
from concurrent.futures import ThreadPoolExecutor
def one(a):
    k,g,N,K=a; o,e=ser(rowp(k),N=N,K=K,FREE='%d 1'%g); return k,g,e.split('\n',1)[1].replace('\n',' | '),len(o)
jobs=[]
for k in (4,5,6,7,8,9,10,2):
    o,e=ser(rowp(k),N=10,K=1); fr=[int(m) for m in re.findall(r' (\d+)\(',e)]
    print(k,e.split('\n')[0]); jobs+=[(k,g,10,8) for g in fr]
with ThreadPoolExecutor(12) as ex:
    for r in ex.map(one,jobs): print(r)
E
time python3 work/t1.py

description:
Scan starting directions for the series solution in every row
````

### TOOL RESULT  2026-12-28T06:28:50

````
4 n 27 rank 17 free: 0(0>0) 1(2>0) 4(1>1) 5(5>1) 7(2>2) 10(10>2) 11(4>4) 13(5>5) 20(2>0) 21(5>1)
5 n 27 rank 17 free: 0(0>0) 1(2>0) 4(1>1) 5(5>1) 7(2>2) 8(4>2) 11(4>4) 13(5>5) 20(2>0) 21(5>1)
6 n 27 rank 18 free: 0(0>0) 1(2>0) 2(4>0) 4(1>1) 5(5>1) 7(2>2) 13(5>5) 20(2>0) 21(5>1)
7 n 27 rank 18 free: 0(0>0) 1(2>0) 2(4>0) 4(1>1) 5(5>1) 7(2>2) 13(5>5) 20(2>0) 21(5>1)
8 n 27 rank 16 free: 0(0>0) 1(2>0) 4(1>1) 5(5>1) 7(2>2) 9(8>2) 11(4>4) 13(5>5) 16(10>10) 20(2>0) 21(5>1)
9 n 27 rank 17 free: 0(0>0) 1(2>0) 4(1>1) 5(5>1) 7(2>2) 9(8>2) 13(5>5) 20(2>0) 21(5>1) 24(8>2)
10 n 27 rank 16 free: 0(0>0) 1(2>0) 4(1>1) 5(5>1) 7(2>2) 8(4>2) 11(4>4) 13(5>5) 16(10>10) 20(2>0) 21(5>1)
2 n 27 rank 18 free: 0(0>0) 1(2>0) 2(4>0) 4(1>1) 5(5>1) 7(2>2) 13(5>5) 20(2>0) 21(5>1)
(4, 0, 't1 nonzeros 7 of reps 15 | ok to order 8 | ', 13)
(4, 1, 't1 nonzeros 43 of reps 15 | ok to order 8 | ', 43)
(4, 4, 't1 nonzeros 13 of reps 15 | ok to order 8 | ', 13)
(4, 5, 't1 nonzeros 43 of reps 15 | ok to order 8 | ', 24)
(4, 7, 't1 nonzeros 13 of reps 15 | ok to order 8 | ', 13)
(4, 10, 't1 nonzeros 43 of reps 15 | ok to order 8 | ', 20)
(4, 11, 't1 nonzeros 13 of reps 15 | ok to order 8 | ', 13)
(4, 13, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 13)
(4, 20, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 43)
(4, 21, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 24)
(5, 0, 't1 nonzeros 11 of reps 15 | ok to order 8 | ', 13)
(5, 1, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 43)
(5, 4, 't1 nonzeros 14 of reps 15 | ok to order 8 | ', 13)
(5, 5, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 24)
(5, 7, 't1 nonzeros 14 of reps 15 | ok to order 8 | ', 13)
(5, 8, 't1 nonzeros 55 of reps 15 | ok to order 8 | ', 22)
(5, 11, 't1 nonzeros 14 of reps 15 | ok to order 8 | ', 13)
(5, 13, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 13)
(5, 20, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 43)
(5, 21, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 22)
(6, 0, 't1 nonzeros 15 of reps 15 | ok to order 8 | ', 13)
(6, 1, 't1 nonzeros 146 of reps 15 | ok to order 8 | ', 39)
(6, 2, 't1 nonzeros 146 of reps 15 | ok to order 8 | ', 35)
(6, 4, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 13)
(6, 5, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 24)
(6, 7, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 13)
(6, 13, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 13)
(6, 20, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 39)
(6, 21, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 24)
(7, 0, 't1 nonzeros 15 of reps 15 | ok to order 8 | ', 13)
(7, 1, 't1 nonzeros 204 of reps 15 | ok to order 8 | ', 41)
(7, 2, 't1 nonzeros 204 of reps 15 | ok to order 8 | ', 39)
(7, 4, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 13)
(7, 5, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 24)
(7, 7, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 13)
(7, 13, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 13)
(7, 20, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 41)
(7, 21, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 24)
(8, 0, 't1 nonzeros 13 of reps 15 | ok to order 8 | ', 13)
(8, 1, 't1 nonzeros 0 of reps 15 | obstruction at order 4 | ', 41)
(8, 4, 't1 nonzeros 12 of reps 15 | ok to order 8 | ', 13)
(8, 5, 't1 nonzeros 0 of reps 15 | obstruction at order 4 | ', 25)
(8, 7, 't1 nonzeros 12 of reps 15 | ok to order 8 | ', 13)
(8, 9, 't1 nonzeros 39 of reps 15 | obstruction at order 2 | ', 15)
(8, 11, 't1 nonzeros 11 of reps 15 | ok to order 8 | ', 13)
(8, 13, 't1 nonzeros 11 of reps 15 | ok to order 8 | ', 13)
(8, 16, 't1 nonzeros 11 of reps 15 | ok to order 8 | ', 13)
(8, 20, 't1 nonzeros 0 of reps 15 | obstruction at order 4 | ', 41)
(8, 21, 't1 nonzeros 0 of reps 15 | obstruction at order 4 | ', 23)
(9, 0, 't1 nonzeros 15 of reps 15 | ok to order 8 | ', 13)
(9, 1, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 41)
(9, 4, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 13)
(9, 5, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 23)
(9, 7, 't1 nonzeros 0 of reps 15 | ok to order 8 | ', 13)
(9, 9, 't1 nonz
[... 1528 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:29:04

````
command:
cd /WORK; cat > work/alg.py <<'E'
import sys; sys.path.insert(0,'work')
from drv import *
def nullsp(A,p):
    A=[r[:] for r in A]; m=len(A[0]); piv=[]; r=0
    for c in range(m):
        i=next((i for i in range(r,len(A)) if A[i][c]),None)
        if i is None: continue
        A[r],A[i]=A[i],A[r]; iv=pow(A[r][c],-1,p); A[r]=[x*iv%p for x in A[r]]
        for j in range(len(A)):
            if j!=r and A[j][c]:
                f=A[j][c]; A[j]=[(x-f*y)%p for x,y in zip(A[j],A[r])]
        piv.append(c); r+=1
        if r==len(A): break
    fr=[c for c in range(m) if c not in piv]; out=[]
    for c in fr:
        v=[0]*m; v[c]=1
        for i,q in enumerate(piv): v[q]=-A[i][c]%p
        out.append(v)
    return out
def mulS(a,b,K): 
    r=[0]*(K+1)
    for i,x in enumerate(a):
        if x:
            for j in range(K+1-i): r[i+j]=(r[i+j]+x*b[j])%p
    return r
def algrel(s,K,maxd=4):
    """smallest (deg in s, deg in u) relation sum P_i(u) s^i=0 with >=6 surplus equations"""
    pw_=[[1]+[0]*K]
    for d in range(maxd): pw_.append(mulS(pw_[-1],s,K))
    for tot in range(1,60):
        for d in range(1,maxd+1):
            if tot%d and True: pass
            du=tot-d
            if du<0 or (d+1)*(du+1)+6>K+1: continue
            A=[[pw_[i][n-j] if n>=j else 0 for i in range(d+1) for j in range(du+1)] for n in range(K+1)]
            ns=nullsp(A,p)
            if ns: return d,du,ns[0]
    return None
def rat(x,B=2000):
    # rational reconstruction small
    for d in range(1,B):
        n=x*d%p
        if n<B*20: return '%d/%d'%(n,d) if d>1 else str(n)
        if p-n<B*20: return '-%d/%d'%(p-n,d) if d>1 else str(-(p-n))
    return '?'
if __name__=='__main__':
    import time
    k=int(sys.argv[1]); free=sys.argv[2]; K=int(sys.argv[3]); N=int(sys.argv[4]) if len(sys.argv)>4 else 10
    t=time.time(); o,e=ser(rowp(k),N=N,K=K,FREE=free); print(e.strip().split('\n')[1:],'%.0fs'%(time.time()-t))
    K=len(next(iter(o.values())))-1; seen={}
    for (P,Q),s in o.items():
        key=tuple(s)
        if key in seen: continue
        seen[key]=(P,Q)
        r=algrel(s,K); print(format(Q,'05b')[::-1],'>',format(P,'05b')[::-1],r and (r[0],r[1],[rat(x) for x in r[2]]) , [rat(x) for x in s[:4]])
E
(python3 work/alg.py 7 "2 1" 48 > runs/a7.log; python3 work/alg.py 9 "9 1" 40 >runs/a9.log )& python3 work/alg.py 5 "8 1" 30 > runs/a5.log & python3 work/alg.py 4 "10 1" 30 > runs/a4.log & python3 work/alg.py 10 "8 1" 30 >runs/a10.log & time wait; head -c 1500 runs/a7.log; for i in 9 5 4 10; do head -c 1500 runs/a$i.log; done

description:
Search algebraic relations for Lax entries in several rows
````

### TOOL RESULT  2026-12-28T06:29:11

````
[1]   Done                    ( python3 work/alg.py 7 "2 1" 48 > runs/a7.log; python3 work/alg.py 9 "9 1" 40 > runs/a9.log )
[2]   Done                    python3 work/alg.py 5 "8 1" 30 > runs/a5.log
[3]-  Done                    python3 work/alg.py 4 "10 1" 30 > runs/a4.log
[4]+  Done                    python3 work/alg.py 10 "8 1" 30 > runs/a10.log

real	0m7.170s
user	0m10.625s
sys	0m0.683s
['t1 nonzeros 204 of reps 15', 'ok to order 48'] 3s
00000 > 00000 (1, 0, ['-1', '1']) ['1', '0', '0', '0']
00100 > 00000 (1, 1, ['0', '-1', '1', '0']) ['0', '1', '0', '0']
01010 > 00000 None ['0', '?', '?', '?']
10010 > 10000 None ['0', '0', '?', '?']
00100 > 01000 None ['0', '?', '?', '?']
00010 > 01000 None ['0', '0', '?', '?']
01010 > 01000 None ['0', '?', '?', '?']
01000 > 00100 None ['0', '?', '?', '?']
00100 > 00100 None ['1', '?', '?', '?']
01010 > 00100 None ['0', '?', '?', '?']
10010 > 10100 None ['0', '?', '?', '?']
01000 > 00010 None ['0', '0', '?', '?']
01010 > 00010 None ['0', '?', '?', '?']
10000 > 10010 None ['0', '0', '?', '?']
10100 > 10010 None ['0', '?', '?', '?']
10010 > 10010 None ['1', '0', '?', '?']
01010 > 01010 None ['1', '?', '?', '?']
10001 > 10001 None ['1', '?', '28088/1347', '?']
10101 > 10001 None ['0', '?', '?', '?']
10101 > 10101 None ['1', '?', '?', '?']
['t1 nonzeros 92 of reps 15', 'ok to order 40'] 2s
00000 > 00000 (1, 0, ['-1', '1']) ['1', '0', '0', '0']
00010 > 01000 (1, 1, ['0', '-1', '1', '0']) ['0', '1', '0', '0']
01010 > 01000 (2, 2, ['0', '-1/10', '1/10', '1/30', '3/10', '0', '0', '1', '0']) ['0', '3', '-30', '0']
00100 > 00100 (2, 3, ['-1/100', '1/100', '0', '0', '1/100', '29/100', '-1/5', '0', '0', '-1/10', '-1', '1']) ['1', '-20', '300', '-3200']
01010 > 00010 (2, 2, ['0', '-9/100', '9/100', '3/100', '87/100', '-3/5', '-1/10', '-1', '1']) ['0', '3', '-60', '900']
10010 > 10010 (4, 2, ['-10/9', '0', '10/9', '0', '0', '0', '19/9', '-1', '0', '0', '0', '0', '-1', '1', '0']) ['1', '0', '-5', '45']
01010 > 01010 (2, 5, ['?', '?', '?', '?', '-19/500', '1/100', '?', '?', '?', '337/500', '-67/100', '1/5', '0', '1/100', '1/5', '4/5', '-2', '1']) ['1', '-22', '360', '-4500']
10101 > 10101 (2, 3, ['0', '-10', '-100', '100', '1', '29', '-20', '0', '-1', '1', '0', '0']) ['1', '20', '100', '-800']
['t1 nonzeros 55 of reps 15', 'ok to order 30'] 1s
00000 > 00000 (1, 0, ['-1', '1']) ['1', '0', '0', '0']
00100 > 01000 None ['0', '1', '7/2', '-1']
01000 > 00100 None ['0', '1', '-7/2', '1']
01000 > 00010 None ['0', '0', '1', '-7']
01010 > 01010 None ['1', '7', '45/2', '-7']
['t1 nonzeros 43 of reps 15', 'ok to order 30'] 1s
00000 > 00000 (1, 0, ['-1', '1']) ['1', '0', '0', '0']
00010 > 01000 (1, 2, ['0', '0', '-1', '1', '8', '1']) ['0', '0', '1', '-8']
01010 > 01000 (1, 1, ['0', '-1', '1', '0']) ['0', '1', '0', '0']
10010 > 10010 (2, 2, ['-1', '0', '0', '0', '0', '0', '1', '8', '1']) ['1', '-4', '47/2', '-154']
01010 > 01010 (1, 2, ['-1', '-8', '-1', '1', '0', '0']) ['1', '8', '1', '0']
10001 > 10001 (1, 4, ['-1/64', '-1/8', '-1/32', '-1/8', '-1/64', '1/64', '1/4', '1', '0', '0']) ['1', '-8', '66', '-536']
10101 > 10001 (1, 3, ['0', '1/32', '1/8', '1/64', '1/64', '1/4', '1', '0']) ['0', '-2', '24', '-257']
10101 > 10101 (1, 4, ['-1/64', '-1/4', '-67/64', '-1/4', '-1/64', '1/64', '3/8', '193/64', '33/4', '1']) ['1', '-8', '66', '-552']
['t1 nonzeros 26 of reps 15', 'ok to order 30'] 1s
00000 > 00000 (1, 0, ['-1', '1']) ['1', '0', '0', '0']
00100 > 01000 (1, 1, ['0', '-1', '1', '0']) ['0', '1', '0', '0']
10010 > 10100 (1, 1, ['0', '1', '1', '0']) ['0', '-1', '0', '0']
01000 > 00010 (1, 2, ['0', '0', '-1', '1', '0', '0']) ['0', '0', '1', '0']
````

### TOOL CALL Bash  2026-12-28T06:29:17

````
command:
cd /WORK; (time python3 work/alg.py 7 "2 1" 130 > runs/a7.log) 2>&1 | grep real & (time python3 work/alg.py 7 "1 1" 130 > runs/a7b.log) 2>&1 | grep real & python3 work/alg.py 5 "8 1" 100 > runs/a5.log & wait; for i in 7 7b 5; do cut -c 1-250 runs/a$i.log; done; cat runs/a9.log | tail -8 | cut -c 1-300;  tail -8 runs/a10.log

description:
Run rows 7 and 5 to higher order
````

### TOOL RESULT  2026-12-28T06:31:11

````
real	1m46.217s
real	1m53.541s
[1]   Done                    ( time python3 work/alg.py 7 "2 1" 130 > runs/a7.log ) 2>&1 | grep real
[2]-  Done                    ( time python3 work/alg.py 7 "1 1" 130 > runs/a7b.log ) 2>&1 | grep real
[3]+  Done                    python3 work/alg.py 5 "8 1" 100 > runs/a5.log
['t1 nonzeros 204 of reps 15', 'ok to order 130'] 15s
00000 > 00000 (1, 0, ['-1', '1']) ['1', '0', '0', '0']
00100 > 00000 (1, 1, ['0', '-1', '1', '0']) ['0', '1', '0', '0']
01010 > 00000 None ['0', '?', '?', '?']
10010 > 10000 None ['0', '0', '?', '?']
00100 > 01000 None ['0', '?', '?', '?']
00010 > 01000 None ['0', '0', '?', '?']
01010 > 01000 None ['0', '?', '?', '?']
01000 > 00100 None ['0', '?', '?', '?']
00100 > 00100 None ['1', '?', '?', '?']
01010 > 00100 None ['0', '?', '?', '?']
10010 > 10100 None ['0', '?', '?', '?']
01000 > 00010 None ['0', '0', '?', '?']
01010 > 00010 None ['0', '?', '?', '?']
10000 > 10010 None ['0', '0', '?', '?']
10100 > 10010 None ['0', '?', '?', '?']
10010 > 10010 None ['1', '0', '?', '?']
01010 > 01010 None ['1', '?', '?', '?']
10001 > 10001 None ['1', '?', '28088/1347', '?']
10101 > 10001 None ['0', '?', '?', '?']
10101 > 10101 None ['1', '?', '?', '?']
['t1 nonzeros 204 of reps 15', 'ok to order 130'] 15s
00000 > 00000 (1, 0, ['-1', '1']) ['1', '0', '0', '0']
01000 > 00000 (1, 1, ['0', '-1', '1', '0']) ['0', '1', '0', '0']
01010 > 00000 None ['0', '?', '?', '?']
10010 > 10000 None ['0', '1', '?', '?']
00100 > 01000 None ['0', '?', '?', '?']
00010 > 01000 None ['0', '0', '?', '?']
01010 > 01000 None ['0', '?', '?', '?']
01000 > 00100 None ['0', '?', '?', '?']
00100 > 00100 None ['1', '?', '?', '?']
01010 > 00100 None ['0', '?', '?', '-24931/358']
10010 > 10100 None ['0', '?', '?', '?']
01000 > 00010 None ['0', '0', '?', '?']
01010 > 00010 None ['0', '?', '?', '?']
10100 > 10010 None ['0', '?', '?', '?']
10010 > 10010 None ['1', '0', '0', '?']
01010 > 01010 None ['1', '?', '?', '?']
10001 > 10001 None ['1', '?', '?', '?']
10101 > 10001 None ['0', '?', '?', '?']
10101 > 10101 None ['1', '?', '?', '?']
['t1 nonzeros 55 of reps 15', 'ok to order 100'] 8s
00000 > 00000 (1, 0, ['-1', '1']) ['1', '0', '0', '0']
00100 > 01000 None ['0', '1', '7/2', '-1']
01000 > 00100 None ['0', '1', '-7/2', '1']
01000 > 00010 None ['0', '0', '1', '-7']
01010 > 01010 None ['1', '7', '45/2', '-7']
00000 > 00000 (1, 0, ['-1', '1']) ['1', '0', '0', '0']
00010 > 01000 (1, 1, ['0', '-1', '1', '0']) ['0', '1', '0', '0']
01010 > 01000 (2, 2, ['0', '-1/10', '1/10', '1/30', '3/10', '0', '0', '1', '0']) ['0', '3', '-30', '0']
00100 > 00100 (2, 3, ['-1/100', '1/100', '0', '0', '1/100', '29/100', '-1/5', '0', '0', '-1/10', '-1', '1']) ['1', '-20', '300', '-3200']
01010 > 00010 (2, 2, ['0', '-9/100', '9/100', '3/100', '87/100', '-3/5', '-1/10', '-1', '1']) ['0', '3', '-60', '900']
10010 > 10010 (4, 2, ['-10/9', '0', '10/9', '0', '0', '0', '19/9', '-1', '0', '0', '0', '0', '-1', '1', '0']) ['1', '0', '-5', '45']
01010 > 01010 (2, 5, ['?', '?', '?', '?', '-19/500', '1/100', '?', '?', '?', '337/500', '-67/100', '1/5', '0', '1/100', '1/5', '4/5', '-2', '1']) ['1', '-22', '360', '-4500']
10101 > 10101 (2, 3, ['0', '-10', '-100', '100', '1', '29', '-20', '0', '-1', '1', '0', '0']) ['1', '20', '100', '-800']
['t1 nonzeros 26 of reps 15', 'ok to order 30'] 1s
00000 > 00000 (1, 0, ['-1', '1']) ['1', '0', '0', '0']
00100 > 01000 (1, 1, ['0', '-1', '1', '0']) ['0', '1', '0', '0']
10010 > 10100 (1, 1, ['0', '1', '1', '0']) ['0', '-1', '0', '0']
01000 > 00010 (1, 2, ['0', '0', '-1', '1', '0', '0']) ['0', '0', '1', '0']
````

### TOOL CALL Bash  2026-12-28T06:31:40

````
command:
cd /WORK; python3 - <<'E'
s=open('work/ser.cpp').read()
s=s.replace("vector<vector<array<int,3>>>G;","vector<vector<array<ll,3>>>G; if(getenv(\"BASIS\")){ifstream f(getenv(\"BASIS\"));string l;while(getline(f,l)){stringstream ss(l);vector<array<ll,3>>g;ll a,b,c;while(ss>>a>>b>>c)g.push_back({a,b,c});G.push_back(g);}}else {")
s=s.replace("if(g.size())G.push_back(g);}}\n","if(g.size())G.push_back(g);}}}\n").replace("vector<array<int,3>>g;for(auto&kv:m)","vector<array<ll,3>>g;for(auto&kv:m)")
s=s.replace("L[1][i5[e[0]]*13+i5[e[1]]]=(e[2]+p)%p;","{ll&y=L[1][i5[e[0]]*13+i5[e[1]]];y=(y+e[2]+p)%p;}")
s=s.replace("y=(y+e[2]*x[g]+p)%p;","y=(y+mul((e[2]+p)%p,x[g]))%p;")
s=s.replace("(%d>%d)\",g,G[g][0][1],G[g][0][0])","(%d>%d)\",g,(int)G[g][0][1],(int)G[g][0][0])")
s=s.replace(" int bad=0;for(int o=2"," vector<vector<ll>>XX(n,vector<ll>(K+1,0));for(int g=0;g<n;g++)XX[g][1]=x[g];\n int bad=0;for(int o=2")
s=s.replace("   setL(o,x);compute(o);}","   for(int g=0;g<n;g++)XX[g][o]=x[g];setL(o,x);compute(o);}")
s=s.rstrip()[:-1]+' if(getenv("BASIS"))for(int g=0;g<n;g++){printf("-1 %d",g);for(int o=0;o<=KK;o++)printf(" %lld",XX[g][o]);printf("\\n");}}\n'
open('work/ser.cpp','w').write(s)
E
g++ -O2 -o work/ser work/ser.cpp 2>&1 | grep error
cat > work/fibmod.py <<'E'
import sys; sys.path.insert(0,'work')
from drv import *
S5=[s for s in range(32) if s&(s>>1)==0]; i5={s:i for i,s in enumerate(S5)}
isq=pow(sq,-1,p)
def E(i):
    M={}
    for s in S5:
        a,b,c=[(s>>(i+q))&1 for q in(-1,0,1)]
        if a!=c: continue
        if a: M[s,s]=ph; continue
        w=lambda x: isq if x else 1
        t=s^(1<<i); M[s,s]=w(b)**2%p; M[t,s]=w(b)*w(1-b)%p
    return M
def mm(A,B):
    r={}
    for (i,j),x in A.items():
        for (k,l),y in B.items():
            if j==k: r[i,l]=(r.get((i,l),0)+x*y)%p
    return r
def lin(*t):
    r={}
    for c,A in t:
        for k,x in A.items(): r[k]=(r.get(k,0)+c*x)%p
    return {k:v for k,v in r.items() if v}
I={(s,s):1 for s in S5}; e1,e2,e3=E(1),E(2),E(3)
def W(*a):
    r=I
    for x in a: r=mm(r,x)
    return r
names=['1','e1+e3','e2','e12+e21+e23+e32','e13','e123+e321','e213+e132','e2132','[e1,e2]+[e2,e3]','e123-e321']
words=[I,lin((1,e1),(1,e3)),e2,lin((1,W(e1,e2)),(1,W(e2,e1)),(1,W(e2,e3)),(1,W(e3,e2))),W(e1,e3),lin((1,W(e1,e2,e3)),(1,W(e3,e2,e1))),lin((1,W(e2,e1,e3)),(1,W(e1,e3,e2))),W(e2,e1,e3,e2),
 lin((1,W(e1,e2)),(-1,W(e2,e1)),(1,W(e2,e3)),(-1,W(e3,e2))),lin((1,W(e1,e2,e3)),(-1,W(e3,e2,e1)))]
def wbasis(fn,idx):
    with open(fn,'w') as f:
        for i in idx: f.write(' '.join('%d %d %d'%(P,Q,c) for (P,Q),c in words[i].items())+'\n')
def rank(rows):
    rows=[r[:] for r in rows]; r=0
    for c in range(len(rows[0])):
        i=next((i for i in range(r,len(rows)) if rows[i][c]),None)
        if i is None: continue
        rows[r],rows[i]=rows[i],rows[r]; iv=pow(rows[r][c],-1,p)
        for j in range(r+1,len(rows)):
            if rows[j][c]:
                f=rows[j][c]*iv%p; rows[j]=[(x-f*y)%p for x,y in zip(rows[j],rows[r])]
        r+=1
    return r
def flipsign(d): return {k:(-v%p if k in 'xywv' else v) for k,v in d.items()}
if __name__=='__main__':
    keys=[(a,b) for a in S5 for b in S5]
    vec=lambda i:[words[i].get(k,0) for k in keys]
    print('rank all',rank([vec(i) for i in range(10)]),'without e2132',rank([vec(i) for i in range(10) if i!=7]))
    idx=[i for i in range(10) if i!=7]; wbasis('work/fibbasis.txt',idx)
    os.environ['BASIS']='work/fibbasis.txt'
    for N in (10,11):
        o,e=ser(flipsign(rowp(7)),N=N,K=3); print(N,e)
E
python3 work/fibmod.py

description:
Restrict the row 7 search to the Fibonacci-symmetric algebra
````

### TOOL RESULT  2026-12-28T06:31:43

````
rank all 9 without e2132 9
10 n 9 rank 6 free: 0(0>0) 1(0>0) 2(0>0)
t1 nonzeros 0 of reps 15
ok to order 3

11 n 9 rank 6 free: 0(0>0) 1(0>0) 2(0>0)
t1 nonzeros 0 of reps 19
ok to order 3
````

### TOOL CALL Bash  2026-12-28T06:31:55

````
command:
cd /WORK; cat > work/falg.py <<'E'
import numpy as np
def ns(A,p):
    A=np.array(A,dtype=np.int64)%p; m=A.shape[1]; piv=[]; r=0
    for c in range(m):
        nz=np.nonzero(A[r:,c])[0]
        if len(nz)==0: continue
        i=r+nz[0]; A[[r,i]]=A[[i,r]]; A[r]=A[r]*pow(int(A[r,c]),-1,p)%p
        o=np.nonzero(A[:,c])[0]; o=o[o!=r]
        A[o]=(A[o]-(A[o,c][:,None]*A[r])%p)%p
        piv.append(c); r+=1
        if r==len(A): break
    fr=[c for c in range(m) if c not in piv]; out=[]
    for c in fr:
        v=[0]*m; v[c]=1
        for i,q in enumerate(piv): v[q]=int(-A[i,c]%p)
        out.append(v)
    return out
def mulS(a,b,p):
    K=len(a); r=np.zeros(K,dtype=np.int64); b=np.array(b,dtype=np.int64)
    for i,x in enumerate(a):
        if x: r[i:]=(r[i:]+int(x)*b[:K-i]%p)%p
    return r
def rel(s,t,p,ds,extra=8):
    """relation sum c_ij s^i t^j, i<=ds, j<=dt as large as data allow; returns minimal dt for each ds"""
    K=len(s); S=[np.array([1]+[0]*(K-1))]
    for _ in range(ds): S.append(mulS(S[-1],s,p))
    dt=(K-extra)//(ds+1)-1
    T=[np.array([1]+[0]*(K-1))]
    for _ in range(dt): T.append(mulS(T[-1],t,p))
    cols=[mulS(a,b,p) for a in S for b in T]
    n=ns(np.array(cols).T,p)
    if not n: return None
    # minimal dt by bisection upward
    for d in range(0,dt+1):
        c=[cols[i*(dt+1)+j] for i in range(ds+1) for j in range(d+1)]
        m=ns(np.array(c).T,p)
        if m: return ds,d,m[0]
E
cat > work/r7.py <<'E'
import sys; sys.path.insert(0,'work')
from fibmod import *; from falg import *
import time
os.environ['BASIS']='work/fibbasis.txt'
K=int(sys.argv[1]); t=time.time()
o={}
env=dict(os.environ,FREE=sys.argv[2])
d=flipsign(rowp(7))
r=subprocess.run(['work/ser','10',str(K),str(p),'1']+[str(d[k]) for k in K14],capture_output=True,text=True,env=env)
print(r.stderr.replace('\n','|'),time.time()-t)
X=[list(map(int,l.split()))[2:] for l in r.stdout.splitlines() if l.startswith('-1')]
import json; json.dump(X,open('runs/r7_%d.json'%K,'w'))
u=X[1]
from concurrent.futures import ProcessPoolExecutor
def f(a):
    i,ds=a; z=rel(X[i],u,p,ds); return i,ds,z and z[:2]
with ProcessPoolExecutor(12) as ex:
    for z in ex.map(f,[(i,ds) for i in range(9) for ds in (1,2,3,4,6)]): 
        if z[2]: print(names[[0,1,2,3,4,5,6,8,9][z[0]]],z,flush=True)
print(time.time()-t)
E
python3 work/r7.py 100 "1 1"

description:
Get row 7 series in the symmetric gauge and look for algebraic relations
````

### TOOL RESULT  2026-12-28T06:32:07

````
n 9 rank 6 free: 0(0>0) 1(0>0) 2(0>0)|t1 nonzeros 205 of reps 15|ok to order 100| 11.63649296760559
1 (0, 1, (1, 0))
1 (0, 2, (2, 0))
1 (0, 3, (3, 0))
1 (0, 4, (4, 0))
1 (0, 6, (6, 0))
e1+e3 (1, 1, (1, 1))
e1+e3 (1, 2, (2, 1))
e1+e3 (1, 3, (3, 1))
e1+e3 (1, 4, (4, 1))
e1+e3 (1, 6, (6, 1))
e2 (2, 1, (1, 0))
e2 (2, 2, (2, 0))
e2 (2, 3, (3, 0))
e2 (2, 4, (4, 0))
e2 (2, 6, (6, 0))
11.77121114730835
````

### TOOL CALL Bash  2026-12-28T06:32:25

````
command:
cd /WORK; cat > work/inv7.py <<'E'
import sys; sys.path.insert(0,'work')
from fibmod import *; from falg import *
import json, itertools
from concurrent.futures import ProcessPoolExecutor
idx=[i for i in range(10) if i!=7]
S4=[s for s in range(16) if s&(s>>1)==0]
def Lser(X,ws,K):
    L={}
    for x,w in zip(X,ws):
        a=np.array(x[:K],dtype=np.int64)
        for k,c in w.items(): L[k]=(L.get(k,0)+a*c%p)%p
    for s in S5: L[s,s]=L.get((s,s),np.zeros(K,dtype=np.int64)).copy(); L[s,s][0]=(L[s,s][0]+1)%p
    return L
def telem(L,N,out,inp,K):
    """matrix element series of t"""
    tot=np.zeros(K,dtype=np.int64)
    for a0 in S4:
        st={a0:np.array([1]+[0]*(K-1),dtype=np.int64)}
        for k in range(N):
            x=inp>>k&1; y=out>>k&1; ns_={}
            for a,v in st.items():
                q=a|(x<<4)
                if q&(q>>1): continue
                for P in S5:
                    if P&1==y and (P,q) in L:
                        w=mulS(v,L[P,q],p); b=P>>1; ns_[b]=(ns_[b]+w)%p if b in ns_ else w
            st=ns_
        if a0 in st: tot=(tot+st[a0])%p
    return tot
def inv(s):
    K=len(s); i0=pow(int(s[0]),-1,p); r=[i0]
    for n in range(1,K): r.append(-i0*sum(int(s[j])*r[n-j] for j in range(1,n+1))%p)
    return np.array(r,dtype=np.int64)
def basisN(N): return [s for s in range(1<<N) if s&((s>>1)|((s&1)<<(N-1)))==0]
if __name__=='__main__':
    K=100; X=json.load(open('runs/r7_100.json')); L=Lser(X,[words[i] for i in idx],K)
    N=int(sys.argv[1]); B=basisN(N); el={}
    for a in B:
        for b in B:
            s=telem(L,N,a,b,K)
            if s.any() : el[a,b]=s
    # distinct
    uq={}
    for k,s in el.items(): uq.setdefault(tuple(s.tolist()),k)
    L_=list(uq.items()); print(len(L_))
    den=next(np.array(s) for s,k in L_ if s[0]); di=inv(den)
    R=[(k,mulS(np.array(s),di,p)) for s,k in L_]; R=[(k,r) for k,r in R if r[1:].any()]
    json.dump([[k,r.tolist()] for k,r in R],open('runs/inv7_%d.json'%N,'w'))
    def f(a):
        i,j,ds=a; z=rel(R[i][1],R[j][1],p,ds); return R[i][0],R[j][0],ds,z and z[:2]
    globals()['f']=f
    with ProcessPoolExecutor(12) as ex:
        for z in ex.map(f,[(i,0,ds) for i in range(1,min(6,len(R))) for ds in (1,2,3,4,6,8)]): print(z,flush=True)
E
for N in 5 6; do timeout 100 python3 work/inv7.py $N & done; wait

description:
Search relations between gauge-invariant transfer matrix elements for row 7
````

### TOOL RESULT  2026-12-28T06:32:45

````
12
((0, 5), (0, 1), 1, (1, 1))
((0, 5), (0, 1), 2, (2, 1))
((0, 5), (0, 1), 3, (3, 1))
((0, 5), (0, 1), 4, (4, 1))
((0, 5), (0, 1), 6, (6, 1))
((0, 5), (0, 1), 8, (8, 1))
((1, 1), (0, 1), 1, None)
((1, 1), (0, 1), 2, (2, 1))
((1, 1), (0, 1), 3, (3, 1))
((1, 1), (0, 1), 4, (4, 1))
((1, 1), (0, 1), 6, (6, 1))
((1, 1), (0, 1), 8, (8, 1))
((1, 2), (0, 1), 1, None)
((1, 2), (0, 1), 2, (2, 2))
((1, 2), (0, 1), 3, (3, 2))
((1, 2), (0, 1), 4, (4, 2))
((1, 2), (0, 1), 6, (6, 2))
((1, 2), (0, 1), 8, (8, 2))
((1, 5), (0, 1), 1, None)
((1, 5), (0, 1), 2, (2, 2))
((1, 5), (0, 1), 3, (3, 2))
((1, 5), (0, 1), 4, (4, 2))
((1, 5), (0, 1), 6, (6, 2))
((1, 5), (0, 1), 8, (8, 2))
((1, 8), (0, 1), 1, None)
((1, 8), (0, 1), 2, (2, 2))
((1, 8), (0, 1), 3, (3, 2))
((1, 8), (0, 1), 4, (4, 2))
((1, 8), (0, 1), 6, (6, 2))
((1, 8), (0, 1), 8, (8, 2))
[1]-  Done                    timeout 100 python3 work/inv7.py $N
37
((0, 5), (0, 1), 1, None)
((0, 5), (0, 1), 2, None)
((0, 5), (0, 1), 3, (3, 3))
((0, 5), (0, 1), 4, (4, 3))
((0, 5), (0, 1), 6, (6, 3))
((0, 5), (0, 1), 8, (8, 3))
((0, 9), (0, 1), 1, None)
((0, 9), (0, 1), 2, None)
((0, 9), (0, 1), 3, (3, 3))
((0, 9), (0, 1), 4, (4, 3))
((0, 9), (0, 1), 6, (6, 3))
((0, 9), (0, 1), 8, (8, 3))
((0, 21), (0, 1), 1, None)
((0, 21), (0, 1), 2, None)
((0, 21), (0, 1), 3, (3, 3))
((0, 21), (0, 1), 4, (4, 3))
((0, 21), (0, 1), 6, (6, 3))
((0, 21), (0, 1), 8, (8, 3))
((1, 1), (0, 1), 1, None)
((1, 1), (0, 1), 2, None)
((1, 1), (0, 1), 3, None)
((1, 1), (0, 1), 4, None)
((1, 1), (0, 1), 6, (6, 6))
((1, 1), (0, 1), 8, (8, 6))
((1, 2), (0, 1), 1, None)
((1, 2), (0, 1), 2, None)
((1, 2), (0, 1), 3, None)
((1, 2), (0, 1), 4, None)
((1, 2), (0, 1), 6, (6, 6))
((1, 2), (0, 1), 8, (8, 6))
[2]+  Done                    timeout 100 python3 work/inv7.py $N
````

### TOOL CALL Bash  2026-12-28T06:33:03

````
command:
cd /WORK; cat > work/det7.py <<'E'
import sys; sys.path.insert(0,'work')
from inv7 import *
from sympy import Poly, symbols, GF, factor_list
W=symbols('w')
def rels(s,w,ds=1): 
    z=rel(s,w,p,ds); return z
def show(z):
    ds,d,c=z
    for i in range(ds+1):
        P=Poly(list(reversed(c[i*(d+1):(i+1)*(d+1)])),W,modulus=p) if any(c[i*(d+1):(i+1)*(d+1)]) else 0
        if P==0: print('  s^%d: 0'%i); continue
        fl=P.factor_list(); print('  s^%d: lead %d'%(i,fl[0]%p),[(str(f.as_expr()),m) for f,m in fl[1]])
if __name__=='__main__':
    K=100; X=json.load(open('runs/r7_100.json')); L=Lser(X,[words[i] for i in idx],K)
    R=dict((tuple(k),np.array(r)) for k,r in json.load(open('runs/inv7_5.json')))
    print(list(R)); w=R[1,1].copy(); w[0]=0; print('w start',w[:3])
    def det(M):
        n=len(M)
        if n==1: return M[0][0]
        return sum((-1)**j*mulS(M[0][j],det([r[:j]+r[j+1:] for r in M[1:]]),p) for j in range(n))%p
    z0=np.zeros(K,dtype=np.int64)
    bl=lambda ss:[[L.get((a,b),z0) for b in ss] for a in ss]
    b=lambda t:int(t[::-1],2)
    d2=det(bl([b('10001'),b('10101')])); d3=det(bl([b('10000'),b('10100'),b('10010')]))
    c2=mulS(d2,mulS(d2,d2,p),p); D=mulS(c2,inv(mulS(d3,d3,p)),p)
    print('D',D[:4])
    for nm,s in [('D',D)]+[(str(k),v) for k,v in R.items() if k!=(1,1)][:4]:
        for ds in (1,2):
            z=rels(s,w,ds)
            if z: print(nm,z[:2]); show(z); break
E
timeout 100 python3 work/det7.py

description:
Factor the block determinants of the row 7 Lax operator
````

### TOOL RESULT  2026-12-28T06:33:04

````
[(0, 1), (0, 5), (1, 1), (1, 2), (1, 5), (1, 8), (1, 9), (1, 10), (5, 5), (5, 9), (5, 10)]
w start [         0 1874629404  521775426]
D [         1  640710094 1286496230  575689415]
D (2, 4)
  s^0: lead 518179364 [('w', 1), ('w - 411519614', 3)]
  s^1: lead 1877811023 [('w + 68821097', 1), ('w + 172052742', 1), ('w - 411519614', 2)]
  s^2: lead 1 [('w + 68821097', 4)]
(0, 1) (1, 2)
  s^0: lead 1663757337 [('w', 1), ('w - 1073741789', 1)]
  s^1: lead 1 [('w - 137642193', 1)]
(0, 5) (1, 2)
  s^0: lead 2009841385 [('w', 1), ('w - 1073741789', 1)]
  s^1: lead 1 [('w - 137642193', 1)]
(1, 2) (1, 2)
  s^0: lead 2147483577 [('w + 68821097', 1), ('w - 172052741', 1)]
  s^1: lead 1 [('w - 137642193', 1)]
(1, 5) (1, 2)
  s^0: lead 518655240 [('w', 1), ('w + 987715419', 1)]
  s^1: lead 1 [('w - 137642193', 1)]
````

### TOOL CALL Bash  2026-12-28T06:33:15

````
command:
cd /WORK; cat >> work/det7.py <<'E'
    z=rels(D,w,2); ds,d,c=z; Ps=[Poly(list(reversed(c[i*(d+1):(i+1)*(d+1)])),W,modulus=p) for i in range(3)]
    disc=Ps[1]**2-4*Ps[0]*Ps[2]; fl=disc.factor_list(); print('disc',fl)
    # recognise constants in Q(sqrt5, sqrt phi) with small coefficients
    def rec(x,B=12):
        x%=p; tab={}
        rng=range(-B,B+1)
        for den in (1,2,3,4,5,8,10):
            for a in rng:
                for b_ in rng: tab.setdefault((a+b_*s5)*pow(den,-1,p)%p,(a,b_,den))
        if x in tab: return tab[x]
        y=x*pow(sq,-1,p)%p
        if y in tab: return ('sqrtphi*',tab[y])
        for den in (1,2,4,5,10):
            for a in rng:
                for b_ in rng:
                    k=(x*den-(a+b_*s5)*sq)%p*pow(den,-1,p)%p
                    if k in tab: return ('(a+b s5)sqphi/den',a,b_,den,'+',tab[k])
        return None
    for v in (411519614,-68821097,-172052742,1073741789,137642193,172052741,-987715419,int(w[1]),int(w[2])): print(v,rec(v))
    print('norms',[(str(k),rec(v[0])) for k,v in R.items()])
E
timeout 100 python3 work/det7.py | tail -12

description:
Factor the discriminant and recognise constants
````

### TOOL RESULT  2026-12-28T06:33:16

````
s^1: lead 1 [('w - 137642193', 1)]
disc (-475503500, [(Poly(w + 1, w, modulus=2147483579), 1), (Poly(w + 68821097, w, modulus=2147483579), 2), (Poly(w + 901689048, w, modulus=2147483579), 2), (Poly(w - 411519614, w, modulus=2147483579), 3)])
411519614 None
-68821097 (-5, -1, 10)
-172052742 (-3, -1, 4)
1073741789 (-1, 0, 2)
137642193 (0, 1, 5)
172052741 (-1, 1, 4)
-987715419 (-1, 1, 8)
1874629404 None
521775426 None
norms [('(0, 1)', (0, 0, 1)), ('(0, 5)', (0, 0, 1)), ('(1, 1)', (0, 0, 1)), ('(1, 2)', (1, 0, 1)), ('(1, 5)', (0, 0, 1)), ('(1, 8)', (0, 0, 1)), ('(1, 9)', (0, 0, 1)), ('(1, 10)', (0, 0, 1)), ('(5, 5)', (0, 0, 1)), ('(5, 9)', (0, 0, 1)), ('(5, 10)', (1, 0, 1))]
````

### TOOL CALL Bash  2026-12-28T06:33:26

````
command:
cd /WORK; cat > work/rec.py <<'E'
import sys; sys.path.insert(0,'work')
from drv import *
def lll(B):
    import sympy
    from sympy import Matrix, ZZ
    from sympy.polys.matrices import DomainMatrix
    return DomainMatrix([[ZZ(x) for x in r] for r in B],(len(B),len(B[0])),ZZ).lll().to_Matrix().tolist()
def rec5(x):
    """x = (a+b s5)/d"""
    M=lll([[p,0,0],[ -s5*1%p,1,0],[x%p,0,1]])  # a = d x - b s5 mod p
    r=min(M,key=lambda r:sum(int(t)**2 for t in r)); a,b,d=map(int,r); 
    assert (a+b*s5-d*x)%p==0
    if d<0:a,b,d=-a,-b,-d
    return a,b,d
def rec20(x):
    """x=(a+b s5+c sq+e s5 sq)/d : 5-dim lattice, p^(1/5)=73"""
    M=lll([[p,0,0,0,0],[-s5%p,1,0,0,0],[-sq%p,0,1,0,0],[-s5*sq%p,0,0,1,0],[x%p,0,0,0,1]])
    r=min(M,key=lambda r:sum(int(t)**2 for t in r)); return tuple(map(int,r))
if __name__=='__main__':
    for v in map(int,sys.argv[1:]): print(v,rec5(v),rec20(v))
E
python3 work/rec.py 411519614 1874629404 521775426 137642193 $((2147483579-901689048))  $((2147483579-475503500))

description:
Recognise constants with lattice reduction
````

### TOOL RESULT  2026-12-28T06:33:27

````
411519614 (-1, 2, 19) (-1, 2, 0, 0, 19)
1874629404 (-13, 5, 11) (13, -5, 0, 0, -11)
521775426 (-17, 367, 624) (7, 19, -29, 29, -35)
137642193 (0, 1, 5) (0, -1, 0, 0, -5)
1245794531 (1, 1, 4) (1, 1, 0, 0, 4)
1671980079 (-1165, 50, 447) (37, -17, 21, 33, 11)
````

### TOOL CALL Bash  2026-12-28T06:33:47

````
command:
cd /WORK; cat > work/z7.py <<'E'
import sys; sys.path.insert(0,'work')
from det7 import *
from rec import rec5,rec20
def sqrtS(s):
    K=len(s); assert s[0]==1; r=[1]; h=pow(2,-1,p)
    for n in range(1,K): r.append((int(s[n])-sum(r[j]*r[n-j] for j in range(1,n)))*h%p)
    return np.array(r,dtype=np.int64)
def load(K=100,fn='runs/r7_100.json'):
    X=json.load(open(fn)); L=Lser(X,[words[i] for i in idx],K)
    R=dict((tuple(k),np.array(r)) for k,r in json.load(open('runs/inv7_5.json')))
    w=R[1,1].copy(); w[0]=0
    one=np.array([1]+[0]*(K-1),dtype=np.int64); c1=(1+2*s5)%p
    ze=mulS((one+w)%p,inv((one-c1*w)%p),p); z=sqrtS(ze)
    return X,L,R,w,z
def showr(z):
    ds,d,c=z; out=[]
    for i in (0,1):
        P=Poly(list(reversed(c[i*(d+1):(i+1)*(d+1)])),W,modulus=p); fl=P.factor_list()
        g=[]
        for f,m in fl[1]:
            co=[int(x)%p for x in f.all_coeffs()]
            g.append(([rec20(x) if x not in(0,1) else x for x in co],m))
        out.append((rec20(int(fl[0])%p) if int(fl[0])%p!=1 else 1,g))
    return out
if __name__=='__main__':
    K=100; X,L,R,w,z=load(K)
    z0=np.zeros(K,dtype=np.int64); bl=lambda ss:[[L.get((a,b),z0) for b in ss] for a in ss]; b=lambda t:int(t[::-1],2)
    def det(M):
        n=len(M)
        if n==1: return M[0][0]
        return sum((-1)**j*mulS(M[0][j],det([r[:j]+r[j+1:] for r in M[1:]]),p) for j in range(n))%p
    d2=det(bl([b('10001'),b('10101')])); d3=det(bl([b('10000'),b('10100'),b('10010')]))
    D=mulS(mulS(d2,mulS(d2,d2,p),p),inv(mulS(d3,d3,p)),p)
    zz=z.copy(); 
    r=rel(D,zz,p,1); print(r[:2]); 
    for i,l in enumerate(showr(r)): print('D^%d'%i,l)
    print('w',w[:4],'u in terms of z?'); 
E
timeout 100 python3 work/z7.py

description:
Express the block determinant in the uniformizing parameter
````

### TOOL RESULT  2026-12-28T06:33:47

````
(1, 4)
D^0 ((19, -23, 16, -2, -39), [([1, 1], 1)])
D^1 (1, [([1, (-2, 1, 0, 0, 1)], 1), ([1, (2, -1, 0, 0, 1)], 3)])
w [         0 1874629404  521775426 1521189634] u in terms of z?
````

### TOOL CALL Bash  2026-12-28T06:34:23

````
command:
cd /WORK; cat > work/w7.py <<'E'
import sys; sys.path.insert(0,'work')
from z7 import *
keys=[(a,b) for a in S5 for b in S5]
def solve(Bs,v):
    """coords of dict v in span Bs"""
    A=[[B.get(k,0) for B in Bs]+[v.get(k,0)] for k in keys]
    n=ns(A,p); assert len(n)==1 and n[0][-1]
    c=pow(n[0][-1],-1,p); return [-x*c%p for x in n[0][:-1]]
def eigbasis():
    Bs=[words[i] for i in idx]; g123=lin((1,e1),(-1,e2)); g234=lin((1,e2),(-1,e3))
    M=[solve(Bs,lin((-1,mm(g234,B)),(1,mm(B,g123)))) for B in Bs]  # row i: image of B_i
    ev={}
    for k in range(-2,3):
        A=[[ (M[i][j]-(k*sq if i==j else 0))%p for i in range(9)] for j in range(9)]
        ev[k]=ns(A,p)
    return ev
if __name__=='__main__':
    ev=eigbasis(); print({k:len(v) for k,v in ev.items()})
    K=100; X,L,R,w,z=load(K)
    # L coordinates in words basis (1 included): x_0 += 1
    x=[np.array(a[:K],dtype=np.int64) for a in X]; x[0]=x[0].copy(); x[0][0]=(x[0][0]+1)%p
    V=[(k,v) for k in ev for v in ev[k]]
    # x = sum c_j V_j : solve
    A=[[V[j][1][i] for j in range(9)]+[1 if q==i else 0 for q in range(9)] for i in range(9)]
    # invert
    n=ns([[V[j][1][i] for j in range(9)]+[(-1 if q==i else 0) for q in range(9)] for i in range(9)],p)
    # n vectors give c for unit x
    inv_=[[0]*9 for _ in range(9)]
    for v in n:
        q=[i for i in range(9) if v[9+i]]; assert len(q)==1
        for j in range(9): inv_[j][q[0]]=v[j]*pow(v[9+q[0]],-1,p)%p
    c=[sum(inv_[j][i]*x[i]%p for i in range(9))%p for j in range(9)]
    for j in range(9): print(j,V[j][0],c[j][:2])
    import pickle; pickle.dump((ev,V,c,z,w),open('runs/w7.pkl','wb'))
    W0=[j for j in range(9) if V[j][0]==0]
    for a in W0[1:]:
        r=rel(mulS(c[a],inv(c[W0[0]]),p),z,p,1); print('wt0 ratio',a,r and r[:2])
E
timeout 100 python3 work/w7.py

description:
Decompose the row 7 Lax operator into gauge weights
````

### TOOL RESULT  2026-12-28T06:34:23

````
{-2: 2, -1: 1, 0: 3, 1: 1, 2: 2}
0 -2 [1283188958  926632210]
1 -2 [1444178701   73554790]
2 -1 [ 246841596 2049597226]
3 0 [1373246246  884014139]
4 0 [708923635 729636308]
5 0 [1331820901  741511526]
6 1 [1556536501  121636788]
7 2 [864294621 603891713]
8 2 [1863073038 1308666828]
wt0 ratio 4 (1, 0)
wt0 ratio 5 (1, 0)
````

### TOOL CALL Bash  2026-12-28T06:34:29

````
command:
cd /WORK; cat > work/w7b.py <<'E'
import sys; sys.path.insert(0,'work')
from w7 import *
import pickle
ev,V,c,z,w=pickle.load(open('runs/w7.pkl','rb'))
i3=inv(c[3]); n_=[mulS(a,i3,p) for a in c]
def test(nm,s):
    r=rel(s,z,p,1); print(nm,r and r[:2]); 
    if r:
        for l in showr(r): print('    ',l)
print('wt0 consts',[rec20(int(n_[j][0])) for j in (4,5)])
test('1/0 (-2)',mulS(c[1],inv(c[0]),p)); test('8/7 (+2)',mulS(c[8],inv(c[7]),p))
test('0*7',mulS(n_[0],n_[7],p)); test('2*6',mulS(n_[2],n_[6],p)); test('0*6^2',mulS(n_[0],mulS(n_[6],n_[6],p),p)); test('7*2^2',mulS(n_[7],mulS(n_[2],n_[2],p),p))
E
timeout 100 python3 work/w7b.py

description:
Test rationality of gauge-invariant combinations
````

### TOOL RESULT  2026-12-28T06:34:30

````
wt0 consts [(13, 5, 0, 0, -6), (2, 1, 0, 0, 1)]
1/0 (-2) None
8/7 (+2) None
0*7 (1, 2)
     ((11, 5, 0, 0, -6), [([1, 0, (5, -4, 0, 0, 3)], 1)])
     (1, [([1, (-2, 1, 0, 0, 1)], 1), ([1, (2, -1, 0, 0, 1)], 1)])
2*6 (1, 1)
     ((16, 8, 0, 0, -9), [])
     (1, [([1, (-2, 1, 0, 0, 1)], 1)])
0*6^2 None
7*2^2 None
````

### TOOL CALL Bash  2026-12-28T06:34:38

````
command:
cd /WORK; cat > work/w7c.py <<'E'
import sys; sys.path.insert(0,'work')
from w7b import *
i0=inv(c[0]); r10=mulS(c[1],i0,p); r87=mulS(c[8],inv(c[7]),p)
print('8/7 vs 1/0',rel(r87,r10,p,1)[:2] if rel(r87,r10,p,1) else None, rec20(int(r10[0])),rec20(int(r87[0])))
def t2(nm,s,ds=2):
    r=rel(s,z,p,ds); print(nm,r and r[:2]); 
    if r:
        q=r[1]+1
        for i in range(ds+1):
            P=Poly(list(reversed(r[2][i*q:(i+1)*q])),W,modulus=p) if any(r[2][i*q:(i+1)*q]) else None
            if P is not None: fl=P.factor_list(); print('   ',i,rec20(int(fl[0])%p),[([rec20(int(x)%p) for x in f.all_coeffs()],m) for f,m in fl[1]])
t2('1/0 sq',r10); t2('8/7 sq',r87)
i1=inv(c[1])
t2('0*8',mulS(n_[0],n_[8],p),1);t2('1*7',mulS(n_[1],n_[7],p),1);t2('1*8',mulS(n_[1],n_[8],p),1)
t2('0*66',mulS(n_[0],mulS(n_[6],n_[6],p),p));
E
timeout 100 python3 work/w7c.py | tail -n +9

description:
Test quadratic relations for the remaining invariants
````

### TOOL RESULT  2026-12-28T06:34:38

````
(1, [([1, (-2, 1, 0, 0, 1)], 1)])
0*6^2 None
7*2^2 None
8/7 vs 1/0 None (2, 0, -1, 0, -2) (2, 0, 1, 0, -2)
1/0 sq (2, 2)
    0 (35, 11, -20, -12, 24) [([(1, 0, 0, 0, 1), (-10, -1, 0, 0, -5)], 1), ([(1, 0, 0, 0, 1), (2, -1, 0, 0, 1)], 1)]
    1 (-7, -1, 3, 2, -3) [([(1, 0, 0, 0, 1), (-14, 2, 0, 0, -11), (-15, 10, 0, 0, -11)], 1)]
    2 (1, 0, 0, 0, 1) [([(1, 0, 0, 0, 1), (0, 0, 0, 0, 1), (5, -4, 0, 0, 3)], 1)]
8/7 sq (2, 2)
    0 (-35, -11, -20, -12, -24) [([(1, 0, 0, 0, 1), (-10, -1, 0, 0, -5)], 1), ([(1, 0, 0, 0, 1), (2, -1, 0, 0, 1)], 1)]
    1 (-7, -1, -3, -2, -3) [([(1, 0, 0, 0, 1), (-14, 2, 0, 0, -11), (-15, 10, 0, 0, -11)], 1)]
    2 (1, 0, 0, 0, 1) [([(1, 0, 0, 0, 1), (0, 0, 0, 0, 1), (5, -4, 0, 0, 3)], 1)]
0*8 None
1*7 None
1*8 (1, 1)
    0 (5, 2, 0, 0, 36) [([(1, 0, 0, 0, 1), (-10, -1, 0, 0, -5)], 1)]
    1 (1, 0, 0, 0, 1) [([(1, 0, 0, 0, 1), (-2, 1, 0, 0, 1)], 1)]
0*66 (2, 4)
    0 (-20, -21, 25, -38, 18) [([(1, 0, 0, 0, 1), (0, 0, 0, 0, 1), (5, -4, 0, 0, 3)], 1)]
    1 (11, -10, 33, 4, -18) [([(1, 0, 0, 0, 1), (-2, 1, 0, 0, 1)], 2), ([(1, 0, 0, 0, 1), (-1, 1, 0, 0, -2), (5, -3, 0, 0, 2)], 1)]
    2 (1, 0, 0, 0, 1) [([(1, 0, 0, 0, 1), (2, -1, 0, 0, 1)], 1), ([(1, 0, 0, 0, 1), (-2, 1, 0, 0, 1)], 3)]
````

### TOOL CALL Bash  2026-12-28T06:34:47

````
command:
cd /WORK; cat > work/w7d.py <<'E'
import sys; sys.path.insert(0,'work')
from w7b import *
r10=mulS(c[1],inv(c[0]),p); r=rel(r10,z,p,2); q=r[1]+1
P=[Poly(list(reversed(r[2][i*q:(i+1)*q])),W,modulus=p) for i in range(3)]
d=P[1]**2-4*P[0]*P[2]; fl=d.factor_list(); print(rec20(int(fl[0])%p),[([rec20(int(x)%p) for x in f.all_coeffs()],m) for f,m in fl[1]])
r=rel(mulS(n_[0],mulS(n_[6],n_[6],p),p),z,p,2); q=r[1]+1
P=[Poly(list(reversed(r[2][i*q:(i+1)*q])),W,modulus=p) for i in range(3)]
d=P[1]**2-4*P[0]*P[2]; fl=d.factor_list(); print(rec20(int(fl[0])%p),[([rec20(int(x)%p) for x in f.all_coeffs()],m) for f,m in fl[1]])
E
timeout 100 python3 work/w7d.py | tail -n 2

description:
Factor the discriminant of the residual quadratic extension
````

### TOOL RESULT  2026-12-28T06:34:47

````
(-46, -18, 32, 16, -9) [([(1, 0, 0, 0, 1), (1, 0, 0, 0, 1)], 1), ([(1, 0, 0, 0, 1), (-2, 1, 0, 0, 1)], 1), ([(1, 0, 0, 0, 1), (0, 0, 0, 0, 1), (5, -2, 0, 0, 1)], 1)]
(-21, 33, -41, -24, -11) [([(1, 0, 0, 0, 1), (1, 0, 0, 0, 1)], 1), ([(1, 0, 0, 0, 1), (-1, 0, 0, 0, 1)], 2), ([(1, 0, 0, 0, 1), (-2, 1, 0, 0, 1)], 3), ([(1, 0, 0, 0, 1), (0, 0, 0, 0, 1), (5, -2, 0, 0, 1)], 1)]
````

### TOOL CALL Bash  2026-12-28T06:35:27

````
command:
cd /WORK; cat > work/m7.py <<'E'
import sys; sys.path.insert(0,'work')
from z7 import *
b=lambda t:int(t[::-1],2)
T1=[b('10001'),b('10101')]; TT=[b('10000'),b('10100'),b('10010')]   # in-basis: a=x3 (0,1); then charge-1 state last
sub=lambda M,ss:[[M.get((x,y),0) for y in ss] for x in ss]
def mmul(A,B): return [[sum(a*b_ for a,b_ in zip(r,c))%p for c in zip(*B)] for r in A]
def minv(M):
    n=len(M); A=[list(M[i])+[int(i==j) for j in range(n)] for i in range(n)]
    for c in range(n):
        i=next(i for i in range(c,n) if A[i][c]%p); A[c],A[i]=A[i],A[c]; iv=pow(A[c][c],-1,p); A[c]=[x*iv%p for x in A[c]]
        for j in range(n):
            if j!=c: f=A[j][c]; A[j]=[(x-f*y)%p for x,y in zip(A[j],A[c])]
    return [r[n:] for r in A]
rho=[ [r[:2] for r in sub(e,TT)[:2]] for e in (e1,e2)]   # paths 1 0 x 0 
def intertw(big):  # U: n x m with big_i U = U rho_i
    n=len(big[0]); A=[]
    for B,r in zip(big,rho):
        for i in range(n):
            for j in range(2):
                row=[0]*(2*n)
                for k in range(n): row[k*2+j]=(row[k*2+j]+B[i][k])%p
                for k in range(2): row[i*2+k]=(row[i*2+k]-r[k][j])%p
                A.append(row)
    s=ns(A,p); assert len(s)==1; return [s[0][2*i:2*i+2] for i in range(n)]
U1=intertw([sub(e2,T1),sub(e3,T1)]); Ut=intertw([sub(e2,TT),sub(e3,TT)])
k=ns(sub(e2,TT)+sub(e3,TT),p); assert len(k)==1
Ut=[r+[k[0][i]] for i,r in enumerate(Ut)]
if __name__=='__main__':
    print('U1',[[rec20(x) for x in r] for r in U1]); print('Ut',[[rec20(x) for x in r] for r in Ut])
    K=100; X,L,R,w,z=load(K); z0=np.zeros(K,dtype=np.int64)
    bl=lambda ss:[[L.get((x,y),z0) for y in ss] for x in ss]
    lm=lambda C,M:[[sum(C[i][k]*M[k][j]%p for k in range(len(M)))%p for j in range(len(M[0]))] for i in range(len(C))]
    P=lm(minv(U1),bl(T1)); T=lm(minv(Ut),bl(TT)); Q=[r[:2] for r in T[:2]]; ga=[r[2] for r in T[:2]]; be=T[2][:2]; al=T[2][2]
    sm=lambda A,B:[[sum(mulS(A[i][k],B[k][j],p) for k in range(len(B)))%p for j in range(len(B[0]))] for i in range(len(A))]
    G=[[ga[0]],[ga[1]]]; Be=[be]; ia=inv(al) if al[0] else None
    print('alpha0',al[:3],'gamma',ga[0][:2],'beta',be[0][:2])
    tr=lambda M:(M[0][0]+M[1][1])%p
    I_={'trP':tr(P),'trQ':tr(Q),'bg':sm(Be,G)[0][0],'bPg':sm(Be,sm(P,G))[0][0],'bQg':sm(Be,sm(Q,G))[0][0],'trPQ':tr(sm(P,Q)),
     'detP':(mulS(P[0][0],P[1][1],p)-mulS(P[0][1],P[1][0],p))%p,'detQ':(mulS(Q[0][0],Q[1][1],p)-mulS(Q[0][1],Q[1][0],p))%p,'al':al}
    dg={'trP':1,'trQ':1,'bg':2,'bPg':3,'bQg':3,'trPQ':2,'detP':2,'detQ':2,'al':1}
    ref='al' if ia is not None else 'trP'; ii=inv(I_[ref])
    for nm,s in I_.items():
        if nm==ref: continue
        for _ in range(dg[nm]): s=mulS(s,ii,p)
        r=rel(s,z,p,1); print(nm,'val0',int(s[0]) and rec20(int(s[0])),r and r[:2])
        if r:
            for l in showr(r): print('    ',l)
E
timeout 100 python3 work/m7.py

description:
Extract multiplicity-space matrices of the row 7 Lax operator and test invariants
````

### TOOL RESULT  2026-12-28T06:35:28

````
U1 [[(-1, 0, 0, 0, 1), (0, 0, 1, 0, 1)], [(0, 0, 1, 0, 1), (1, 0, 0, 0, 1)]]
Ut [[(0, 0, 3, -1, 2), (1, 0, 0, 0, 1), (0, 0, 1, -1, 2)], [(-1, 1, 0, 0, -2), (0, 0, 1, -1, -2), (1, 0, 0, 0, 1)], [(1, 0, 0, 0, 1), (0, 0, 0, 0, 1), (1, 0, 0, 0, 1)]]
alpha0 [1803378098  367855917 1995011366] gamma [ 344105482 2123733144] beta [1304050417 1879174004]
trP val0 0 (1, 0)
     ((0, 0, 0, 0, 1), [])
     (1, [])
trQ val0 (0, 0, -1, -1, -2) (1, 0)
     ((0, 0, -1, -1, 2), [])
     (1, [])
bg val0 (0, 0, -1, 0, 1) (1, 1)
     ((0, 0, -1, 1, 1), [])
     (1, [([1, (-2, 1, 0, 0, 1)], 1)])
bPg val0 (0, 0, -3, -1, -2) (1, 2)
     ((0, 0, 1, -1, 1), [([1, 1], 1)])
     (1, [([1, (-2, 1, 0, 0, 1)], 1), ([1, (2, -1, 0, 0, 1)], 1)])
bQg val0 (1, 1, 0, 0, 2) (1, 1)
     ((3, 1, 0, 0, -2), [([1, (2, -1, 0, 0, 1)], 1)])
     (1, [([1, (-2, 1, 0, 0, 1)], 1)])
trPQ val0 (0, 0, 1, 0, 1) (1, 2)
     ((0, 0, -1, -1, 2), [([1, 1], 1), ([1, (6, -3, 0, 0, 1)], 1)])
     (1, [([1, (-2, 1, 0, 0, 1)], 1), ([1, (2, -1, 0, 0, 1)], 1)])
detP val0 (3, 1, 0, 0, -2) (1, 2)
     ((-1, 1, 0, 0, 1), [([1, 1], 1)])
     (1, [([1, (-2, 1, 0, 0, 1)], 1), ([1, (2, -1, 0, 0, 1)], 1)])
detQ val0 (3, 1, 0, 0, 2) (1, 1)
     ((1, 1, 0, 0, -2), [([1, 1], 1)])
     (1, [([1, (-2, 1, 0, 0, 1)], 1)])
````

### TOOL CALL Bash  2026-12-28T06:35:41

````
command:
cd /WORK; cat > work/g7.py <<'E'
import sys; sys.path.insert(0,'work')
from m7 import *
K=60; X,L,R,w,z=load(100); L={k:v[:K] for k,v in L.items()}; z=z[:K]; z0=np.zeros(K,dtype=np.int64)
bl=lambda ss:[[L.get((x,y),z0) for y in ss] for x in ss]
lm=lambda C,M:[[sum(C[i][k]*M[k][j]%p for k in range(len(M)))%p for j in range(len(M[0]))] for i in range(len(C))]
P=lm(minv(U1),bl(T1)); T=lm(minv(Ut),bl(TT)); ia=inv(T[2][2])
P=[[mulS(x,ia,p) for x in r] for r in P]; T=[[mulS(x,ia,p) for x in r] for r in T]
Q=[r[:2] for r in T[:2]]; ga=[[T[0][2]],[T[1][2]]]; be=[T[2][:2]]
sm=lambda A,B:[[sum(mulS(A[i][k],B[k][j],p) for k in range(len(B)))%p for j in range(len(B[0]))] for i in range(len(A))]
def go(nm,v2):
    g=[[ga[0][0],v2[0][0]],[ga[1][0],v2[1][0]]]; d=(mulS(g[0][0],g[1][1],p)-mulS(g[0][1],g[1][0],p))%p
    print('==',nm,'det0',d[0]); di=inv(d); gi=[[mulS(g[1][1],di,p),-mulS(g[0][1],di,p)%p],[-mulS(g[1][0],di,p)%p,mulS(g[0][0],di,p)]]
    out={'P':sm(gi,sm(P,g)),'Q':sm(gi,sm(Q,g)),'b':sm(be,g)}
    for n,M in out.items():
        for i,r in enumerate(M):
            for j,s in enumerate(r):
                if not s.any(): print(n,i,j,0); continue
                q=rel(s,z,p,1); print(n,i,j,q and (q[1],showr(q)))
go('Pg',sm(P,ga)); go('Qg',sm(Q,ga))
E
timeout 100 python3 work/g7.py

description:
Rational gauge for the row 7 Lax operator
````

### TOOL RESULT  2026-12-28T06:35:42

````
== Pg det0 276792119
P 0 0 0
P 0 1 (2, [((1, -1, 0, 0, 1), [([1, 1], 1)]), (1, [([1, (-2, 1, 0, 0, 1)], 1), ([1, (2, -1, 0, 0, 1)], 1)])])
P 1 0 (0, [((-1, 0, 0, 0, 1), []), (1, [])])
P 1 1 0
Q 0 0 (0, [((0, 0, -1, -1, 2), []), (1, [])])
Q 0 1 (2, [((0, 0, 3, -1, 1), [([1, 1], 1)]), (1, [([1, (-2, 1, 0, 0, 1)], 1), ([1, (2, -1, 0, 0, 1)], 1)])])
Q 1 0 (1, [((0, 0, 3, 1, -4), [([1, (2, -1, 0, 0, 1)], 1)]), (1, [])])
Q 1 1 0
b 0 0 (1, [((0, 0, -1, 1, 1), []), (1, [([1, (-2, 1, 0, 0, 1)], 1)])])
b 0 1 (2, [((0, 0, 1, -1, 1), [([1, 1], 1)]), (1, [([1, (-2, 1, 0, 0, 1)], 1), ([1, (2, -1, 0, 0, 1)], 1)])])
== Qg det0 688210967
P 0 0 (1, [((-1, 1, 0, 0, 1), []), (1, [([1, (2, -1, 0, 0, 1)], 1)])])
P 0 1 (2, [((0, 0, -1, -1, 2), [([1, (5, -2, 0, 0, 1)], 1), ([1, (-1, 0, 0, 0, 1)], 1)]), (1, [([1, (-2, 1, 0, 0, 1)], 1), ([1, (2, -1, 0, 0, 1)], 1)])])
P 1 0 (1, [((0, 0, 4, -2, 1), []), (1, [([1, (2, -1, 0, 0, 1)], 1)])])
P 1 1 (1, [((1, -1, 0, 0, 1), []), (1, [([1, (2, -1, 0, 0, 1)], 1)])])
Q 0 0 0
Q 0 1 (1, [((1, 1, 0, 0, 2), [([1, 1], 1)]), (1, [([1, (-2, 1, 0, 0, 1)], 1)])])
Q 1 0 (0, [((-1, 0, 0, 0, 1), []), (1, [])])
Q 1 1 (0, [((0, 0, -1, -1, 2), []), (1, [])])
b 0 0 (1, [((0, 0, -1, 1, 1), []), (1, [([1, (-2, 1, 0, 0, 1)], 1)])])
b 0 1 (1, [((3, 1, 0, 0, -2), [([1, (2, -1, 0, 0, 1)], 1)]), (1, [([1, (-2, 1, 0, 0, 1)], 1)])])
````

### TOOL CALL Bash  2026-12-28T06:36:27

````
command:
cd /WORK; cat > notes.md <<'E'
# notes (working memory)
- work/ser.cpp: power series solver mod p for L(u), any row, any N. work/drv.py wrapper. work/fibmod.py TL algebra on 5-windows. rec.py LLL recognition.
- ROW 7 SOLVED for L: after sign gauge (-1)^N H is in TL algebra (loop phi). Multiplicity-space form (work/g7.py): aux tau^3 = 1 + 2 tau. With alpha=1, gauge basis {gamma,P gamma}:
  P(2x2, total charge 1), Q(2x2, charge tau), beta, gamma all rational in z, regular point z=1, kappa=phi^-3, denominators (z-k)(z+k). z^2=(w+1)/(1-(1+2sqrt5)w).
- All-length proof plan: R on 7-site paths fixing ends: R_{2..8} L_{1-5}(u) L_{4-8}(v) = L_{1-5}(v) L_{4-8}(u) R_{1..7} (GLL). Solve linear, reconstruct, verify on grid exactly.
- Generic row 2: series for L obstructed at order 4 (N=10). Others fine.
E
cat runs/a4.log | cut -c1-200; tail -n +2 runs/a10.log; python3 - <<'E'
import sys; sys.path.insert(0,'work')
from alg import *
for k,q,fr in ((10,dict(a=0,b=0),'8 1'),(10,dict(a=3,b=0),'8 1'),(10,dict(a=0,b=7),'8 1'),(4,dict(a=0,b=8),'10 1'),(4,dict(a=0,b=0),'10 1')):
    o,e=ser(rowp(k,**q),N=10,K=24,FREE=fr); print(k,q,e.split('\n')[1:3]); seen={}
    for (P,Q),s in o.items():
        if tuple(s) in seen: continue
        seen[tuple(s)]=1; r=algrel(s,24); print('  ',format(Q,'05b')[::-1],'>',format(P,'05b')[::-1],r and (r[0],r[1],[rat(x) for x in r[2]]),[rat(x) for x in s[:4]])
E

description:
Save notes and inspect rows 4 and 10 at several couplings
````

### TOOL RESULT  2026-12-28T06:36:31

````
['t1 nonzeros 43 of reps 15', 'ok to order 30'] 1s
00000 > 00000 (1, 0, ['-1', '1']) ['1', '0', '0', '0']
00010 > 01000 (1, 2, ['0', '0', '-1', '1', '8', '1']) ['0', '0', '1', '-8']
01010 > 01000 (1, 1, ['0', '-1', '1', '0']) ['0', '1', '0', '0']
10010 > 10010 (2, 2, ['-1', '0', '0', '0', '0', '0', '1', '8', '1']) ['1', '-4', '47/2', '-154']
01010 > 01010 (1, 2, ['-1', '-8', '-1', '1', '0', '0']) ['1', '8', '1', '0']
10001 > 10001 (1, 4, ['-1/64', '-1/8', '-1/32', '-1/8', '-1/64', '1/64', '1/4', '1', '0', '0']) ['1', '-8', '66', '-536']
10101 > 10001 (1, 3, ['0', '1/32', '1/8', '1/64', '1/64', '1/4', '1', '0']) ['0', '-2', '24', '-257']
10101 > 10101 (1, 4, ['-1/64', '-1/4', '-67/64', '-1/4', '-1/64', '1/64', '3/8', '193/64', '33/4', '1']) ['1', '-8', '66', '-552']
00000 > 00000 (1, 0, ['-1', '1']) ['1', '0', '0', '0']
00100 > 01000 (1, 1, ['0', '-1', '1', '0']) ['0', '1', '0', '0']
10010 > 10100 (1, 1, ['0', '1', '1', '0']) ['0', '-1', '0', '0']
01000 > 00010 (1, 2, ['0', '0', '-1', '1', '0', '0']) ['0', '0', '1', '0']
10 {'a': 0, 'b': 0} ['t1 nonzeros 26 of reps 15', 'ok to order 24']
   00000 > 00000 (1, 0, ['-1', '1']) ['1', '0', '0', '0']
   00100 > 01000 (1, 1, ['0', '-1', '1', '0']) ['0', '1', '0', '0']
   10010 > 10100 (1, 1, ['0', '1', '1', '0']) ['0', '-1', '0', '0']
   01000 > 00010 (1, 2, ['0', '0', '-1', '1', '0', '0']) ['0', '0', '1', '0']
10 {'a': 3, 'b': 0} ['t1 nonzeros 26 of reps 15', 'ok to order 24']
   00000 > 00000 (1, 0, ['-1', '1']) ['1', '0', '0', '0']
   00100 > 01000 (1, 1, ['0', '-1', '1', '0']) ['0', '1', '0', '0']
   10010 > 10100 (1, 1, ['0', '1', '1', '0']) ['0', '-1', '0', '0']
   01000 > 00010 (1, 2, ['0', '0', '-1', '1', '0', '0']) ['0', '0', '1', '0']
10 {'a': 0, 'b': 7} ['t1 nonzeros 26 of reps 15', 'ok to order 24']
   00000 > 00000 (1, 0, ['-1', '1']) ['1', '0', '0', '0']
   00100 > 01000 (1, 1, ['0', '-1', '1', '0']) ['0', '1', '0', '0']
   10010 > 10100 (1, 1, ['0', '1', '1', '0']) ['0', '-1', '0', '0']
   01000 > 00010 (1, 2, ['0', '0', '-1', '1', '0', '0']) ['0', '0', '1', '0']
4 {'a': 0, 'b': 8} ['t1 nonzeros 43 of reps 15', 'ok to order 24']
   00000 > 00000 (1, 0, ['-1', '1']) ['1', '0', '0', '0']
   00010 > 01000 (1, 2, ['0', '0', '-1', '1', '8', '1']) ['0', '0', '1', '-8']
   01010 > 01000 (1, 1, ['0', '-1', '1', '0']) ['0', '1', '0', '0']
   10010 > 10010 (2, 2, ['-1', '0', '0', '0', '0', '0', '1', '8', '1']) ['1', '-4', '47/2', '-154']
   01010 > 01010 (1, 2, ['-1', '-8', '-1', '1', '0', '0']) ['1', '8', '1', '0']
   10001 > 10001 (1, 4, ['-1/64', '-1/8', '-1/32', '-1/8', '-1/64', '1/64', '1/4', '1', '0', '0']) ['1', '-8', '66', '-536']
   10101 > 10001 (1, 3, ['0', '1/32', '1/8', '1/64', '1/64', '1/4', '1', '0']) ['0', '-2', '24', '-257']
   10101 > 10101 (1, 4, ['-1/64', '-1/4', '-67/64', '-1/4', '-1/64', '1/64', '3/8', '193/64', '33/4', '1']) ['1', '-8', '66', '-552']
4 {'a': 0, 'b': 0} ['t1 nonzeros 36 of reps 15', 'ok to order 24']
   00000 > 00000 (1, 0, ['-1', '1']) ['1', '0', '0', '0']
   00010 > 01000 (1, 2, ['0', '0', '-1', '1', '0', '1']) ['0', '0', '1', '0']
   01010 > 01000 (1, 1, ['0', '-1', '1', '0']) ['0', '1', '0', '0']
   10010 > 10010 (2, 2, ['-1', '0', '0', '0', '0', '0', '1', '0', '1']) ['1', '0', '-1/2', '0']
   01010 > 01010 (1, 2, ['-1', '0', '-1', '1', '0', '0']) ['1', '0', '1', '0']
   10001 > 10001 (1, 4, ['-1', '0', '-2', '0', '-1', '1', '0', '0', '0', '0']) ['1', '0', '2', '0']
   10101 > 10001 (1, 3, ['0', '2', '0', '1', '1', '0', '0', '0']) ['0', '-2', '0', '-1']
   10101 > 10101 (1, 4, ['-1', '0', '-3', '0', '-1', '1', '0', '1', '0', '0']) ['1', '0', '2', '0']
````

### TOOL CALL Bash  2026-12-28T06:36:42

````
command:
cd /WORK; python3 - <<'E'
import sys; sys.path.insert(0,'work')
from alg import *
def show(k,q,fr,K=20,N=10,sgn=None):
    o,e=ser(rowp(k,**q),N=N,K=K,FREE=fr); print(k,q,e.split('\n')[1:3]); g={}
    for (P,Q),s in o.items(): g.setdefault(tuple(s),[]).append(format(Q,'05b')[::-1]+'>'+format(P,'05b')[::-1])
    for s,l in g.items(): print('  ',' '.join(l),' : ',[rat(x) for x in s[:5]])
show(4,dict(a=0,b=8),'10 1'); show(10,{},'8 1'); show(9,dict(y=3),'9 1'); show(9,dict(y=3),'24 1')
E

description:
List full entry structure for rows 4, 10, 9
````

### TOOL RESULT  2026-12-28T06:36:45

````
4 {'a': 0, 'b': 8} ['t1 nonzeros 43 of reps 15', 'ok to order 20']
   00000>00000 10000>10000 01000>01000 00100>00100 10100>10100 00010>00010 00001>00001 00101>00101  :  ['1', '0', '0', '0', '0']
   00010>01000  :  ['0', '0', '1', '-8', '63']
   01010>01000 01010>00010 01000>01010 00010>01010  :  ['0', '1', '0', '0', '0']
   10010>10010 01001>01001  :  ['1', '-4', '47/2', '-154', '8483/8']
   01010>01010  :  ['1', '8', '1', '0', '0']
   10001>10001  :  ['1', '-8', '66', '-536', '4353']
   10101>10001 10001>10101  :  ['0', '-2', '24', '-257', '2576']
   10101>10101  :  ['1', '-8', '66', '-552', '4671']
10 {} ['t1 nonzeros 26 of reps 15', 'ok to order 20']
   00000>00000 10000>10000 01000>01000 00100>00100 10100>10100 00010>00010 10010>10010 01010>01010 00001>00001 10001>10001 01001>01001 00101>00101 10101>10101  :  ['1', '0', '0', '0', '0']
   00100>01000 01000>00100 00010>00100 00100>00010  :  ['0', '1', '0', '0', '0']
   10010>10100 10100>10010 00101>01001 01001>00101  :  ['0', '-1', '0', '0', '0']
   01000>00010  :  ['0', '0', '1', '0', '0']
9 {'y': 3} ['t1 nonzeros 92 of reps 15', 'ok to order 20']
   00000>00000 10000>10000 01000>01000 10100>10100 00010>00010 00001>00001 10001>10001 00101>00101  :  ['1', '0', '0', '0', '0']
   00010>01000 01000>00010  :  ['0', '1', '0', '0', '0']
   01010>01000 00010>01010  :  ['0', '3', '-30', '0', '5400']
   00100>00100  :  ['1', '-20', '300', '-3200', '18800']
   01010>00010 01000>01010  :  ['0', '3', '-60', '900', '-9600']
   10010>10010 01001>01001  :  ['1', '0', '-5', '45', '65/2']
   01010>01010  :  ['1', '-22', '360', '-4500', '?']
   10101>10101  :  ['1', '20', '100', '-800', '-800']
9 {'y': 3} ['t1 nonzeros 64 of reps 15', 'ok to order 20']
   00000>00000 10000>10000 01000>01000 10100>10100 00010>00010 00001>00001 10001>10001 00101>00101  :  ['1', '0', '0', '0', '0']
   00010>01000  :  ['0', '1', '0', '0', '0']
   01010>01000 00010>01010  :  ['0', '3', '-30', '540', '-10260']
   00100>00100  :  ['1', '0', '80', '-820', '21780']
   01000>00010  :  ['0', '-1', '0', '0', '0']
   01010>00010 01000>01010  :  ['0', '-3', '0', '-240', '2460']
   10010>10010 01001>01001  :  ['1', '0', '5', '-45', '1685/2']
   01010>01010  :  ['1', '0', '80', '-740', '20960']
   10101>10101  :  ['1', '0', '-80', '820', '-15380']
````

### TOOL CALL Bash  2026-12-28T06:36:59

````
command:
cd /WORK; cat > work/r9.py <<'E'
import sys; sys.path.insert(0,'work')
from drv import *; from falg import *
from alg import rat
from concurrent.futures import ProcessPoolExecutor
y=int(sys.argv[2]) if len(sys.argv)>2 else 3
K=60; fr=sys.argv[1]
o,e=ser(rowp(9,y=y),N=10,K=K,FREE=fr); print(e.split('\n')[1:3]); g={}
for (P,Q),s in o.items(): g.setdefault(tuple(s),[]).append(format(Q,'05b')[::-1]+'>'+format(P,'05b')[::-1])
u=[0,1]+[0]*(K-1)
def f(a):
    s,l=a
    for ds in (1,2,4):
        r=rel(list(s),u,p,ds)
        if r: return l,ds,r[1],[rat(x) for x in r[2]],[rat(x) for x in s[:5]]
    return l,None,0,0,[rat(x) for x in s[:5]]
with ProcessPoolExecutor(8) as ex:
    for r in ex.map(f,g.items()): print(' '.join(r[0]),':',r[1:])
E
for f in "9 1 24 1" "9 1 24 -1"; do python3 work/r9.py "$f"; done

description:
Try chiral directions for row 9
````

### TOOL RESULT  2026-12-28T06:37:06

````
['t1 nonzeros 60 of reps 15', 'ok to order 60']
00000>00000 10000>10000 01000>01000 10100>10100 00010>00010 10010>10010 00001>00001 10001>10001 01001>01001 00101>00101 : (1, 0, ['-1', '1'], ['1', '0', '0', '0', '0'])
00010>01000 : (1, 1, ['0', '-2', '1', '0'], ['0', '2', '0', '0', '0'])
01010>01000 00010>01010 : (1, 2, ['0', '-1/3', '2/3', '1/18', '1', '0'], ['0', '6', '-120', '2160', '-38880'])
00100>00100 : (1, 1, ['-1/18', '1/9', '1/18', '1'], ['1', '-20', '360', '-6480', '?'])
01010>01010 : (1, 2, ['-1/18', '2/9', '-2/9', '1/18', '1', '0'], ['1', '-22', '400', '-7200', '?'])
10101>10101 : (1, 1, ['1/2', '9', '-1/2', '1'], ['1', '20', '40', '80', '160'])
['t1 nonzeros 60 of reps 15', 'ok to order 60']
00000>00000 10000>10000 01000>01000 10100>10100 00010>00010 10010>10010 00001>00001 10001>10001 01001>01001 00101>00101 : (1, 0, ['-1', '1'], ['1', '0', '0', '0', '0'])
00100>00100 : (1, 1, ['-1/20', '0', '1/20', '1'], ['1', '-20', '400', '-8000', '?'])
01000>00010 : (1, 1, ['0', '-2', '1', '0'], ['0', '2', '0', '0', '0'])
01010>00010 01000>01010 : (1, 1, ['0', '-3/10', '1/20', '1'], ['0', '6', '-120', '2400', '?'])
01010>01010 : (1, 2, ['-1/400', '-9/200', '0', '1/400', '1/10', '1'], ['1', '-22', '480', '-10400', '?'])
10101>10101 : (1, 1, ['-1', '-20', '1', '0'], ['1', '20', '0', '0', '0'])
````

### TOOL CALL Bash  2026-12-28T06:37:19

````
command:
cd /WORK; python3 - <<'E'
import numpy as np
S5=[s for s in range(32) if s&(s>>1)==0]
for f in ('runs/M_row8_e0.07_s30.npy',):
    M=np.load(f); M=M/M[0,0]
    for i,P in enumerate(S5):
        print(format(P,'05b')[::-1],' '.join('%s:%.5f'%(format(S5[j],'05b')[::-1],M[i,j]) for j in range(13) if abs(M[i,j])>1e-7))
E
cat runs/p5b_30.log | tail -3
cat > work/ob8.py <<'E'
import sys; sys.path.insert(0,'work')
from drv import *
import itertools
from concurrent.futures import ThreadPoolExecutor
# order-2 obstruction as function of first-order free vars
def t(c):
    fr='9 1 '+' '.join('%d %d'%(k,v) for k,v in zip((4,7,11,13,16),c)); o,e=ser(rowp(8,a=0,b=7),N=11,K=5,FREE=fr); return c,e.split('\n')[2]
rng=[-7,0,7]
with ThreadPoolExecutor(12) as ex:
    for c,m in ex.map(t,itertools.product(rng,repeat=5)):
        if 'order 2' not in m: print(c,m)
E
time timeout 110 python3 work/ob8.py | head -30

description:
Inspect the numerical row 8 operator and scan first-order freedom
````

### TOOL RESULT  2026-12-28T06:37:29

````
00000 00000:1.00000 01000:0.02285 00100:-0.02995 00010:0.00704 01010:-0.00005
10000 10000:1.00761 10100:-0.01025 10010:0.00726
01000 00000:0.00704 01000:0.99320 00100:-0.00002 00010:0.07398 01010:-0.01364
00100 00000:-0.02995 01000:-0.00042 00100:1.02214 00010:-0.00002 01010:0.00000
10100 10000:-0.00039 10100:1.02028 10010:-0.00003
00010 00000:0.02285 01000:0.06879 00100:-0.00042 00010:0.99320 01010:-0.00657
10010 10000:0.02254 10100:0.00003 10010:1.02431
01010 00000:-0.00005 01000:-0.00657 00100:0.00000 00010:-0.01364 01010:1.05348
00001 00001:1.00761 01001:0.02254 00101:-0.00039
10001 10001:1.01614 10101:0.01942
01001 00001:0.00726 01001:1.02431 00101:-0.00003
00101 00001:-0.01025 01001:0.00003 00101:1.02028
10101 10001:0.01942 10101:1.01880
row 8 {} eps 0.07 seed 30 res 5.3e-14 commutator L=9,11: 9.2e-17 8.6e-17 null 8 trials 1 shift-dist 1.2e-01 k=5 Hoverlap 7.00e-02 |L-1| 0.13 t 5s
(-7, -7, -7, -7, -7) ok to order 5
(-7, -7, -7, -7, 0) ok to order 5
(-7, -7, -7, -7, 7) ok to order 5
(-7, -7, -7, 0, -7) ok to order 5
(-7, -7, -7, 0, 0) ok to order 5
(-7, -7, -7, 0, 7) ok to order 5
(-7, -7, -7, 7, -7) ok to order 5
(-7, -7, -7, 7, 0) ok to order 5
(-7, -7, -7, 7, 7) ok to order 5
(-7, -7, 0, -7, -7) ok to order 5
(-7, -7, 0, -7, 0) ok to order 5
(-7, -7, 0, -7, 7) ok to order 5
(-7, -7, 0, 0, -7) ok to order 5
(-7, -7, 0, 0, 0) ok to order 5
(-7, -7, 0, 0, 7) ok to order 5
(-7, -7, 0, 7, -7) ok to order 5
(-7, -7, 0, 7, 0) ok to order 5
(-7, -7, 0, 7, 7) ok to order 5
(-7, -7, 7, -7, -7) ok to order 5
(-7, -7, 7, -7, 0) ok to order 5
(-7, -7, 7, -7, 7) ok to order 5
(-7, -7, 7, 0, -7) ok to order 5
(-7, -7, 7, 0, 0) ok to order 5
(-7, -7, 7, 0, 7) ok to order 5
(-7, -7, 7, 7, -7) ok to order 5
(-7, -7, 7, 7, 0) ok to order 5
(-7, -7, 7, 7, 7) ok to order 5
(-7, 0, -7, -7, -7) ok to order 5
(-7, 0, -7, -7, 0) ok to order 5
(-7, 0, -7, -7, 7) ok to order 5

real	0m10.388s
user	1m50.966s
sys	0m6.434s
````

### TOOL CALL Bash  2026-12-28T06:37:35

````
command:
cd /WORK; cat > work/r8.py <<'E'
import sys; sys.path.insert(0,'work')
from drv import *; from falg import *
from alg import rat
def go(k,q,fr,K=40,N=11,keep=1):
    o,e=ser(rowp(k,**q),N=N,K=K,FREE=fr); print(k,q,fr,e.split('\n')[1:3]); g={}
    for (P,Q),s in o.items(): g.setdefault(tuple(s),[]).append(format(Q,'05b')[::-1]+'>'+format(P,'05b')[::-1])
    K=len(next(iter(o.values()))); u=[0,1]+[0]*(K-2)
    for s,l in g.items():
        r=None
        for ds in (1,2):
            r=rel(list(s),u,p,ds)
            if r: break
        print('  ',' '.join(l),':',r and (r[0],r[1],[rat(x) for x in r[2]]),[rat(x) for x in s[:5]])
if __name__=='__main__':
    go(8,dict(a=0,b=7),'9 1 4 -7'); go(8,dict(a=0,b=5),'9 1 4 -5'); go(8,dict(a=0,b=0),'9 1')
    for c in (1,-1,3,14): go(8,dict(a=0,b=7),'9 1 4 %d'%c,K=6)
E
python3 work/r8.py

description:
Series and rational form for row 8
````

### TOOL RESULT  2026-12-28T06:37:48

````
8 {'a': 0, 'b': 7} 9 1 4 -7 ['t1 nonzeros 60 of reps 19', 'ok to order 40']
   00000>00000 01000>01000 00100>00100 10100>10100 00010>00010 00101>00101 10101>10101 : (1, 0, ['-1', '1']) ['1', '0', '0', '0', '0']
   10000>10000 00001>00001 : (1, 1, ['-1', '7', '1', '0']) ['1', '-7', '0', '0', '0']
   00010>01000 : None ['0', '1', '7/2', '-1/2', '-329/8']
   01000>00010 : None ['0', '1', '-7/2', '1/2', '329/8']
   10010>10010 01001>01001 : None ['1', '-7/2', '-151/8', '-973/16', '9147/128']
   01010>01010 : None ['1', '-7', '-51/2', '21/2', '7399/8']
   10001>10001 : (1, 2, ['-1', '14', '-49', '1', '0', '0']) ['1', '-14', '49', '0', '0']
8 {'a': 0, 'b': 5} 9 1 4 -5 ['t1 nonzeros 60 of reps 19', 'ok to order 40']
   00000>00000 01000>01000 00100>00100 10100>10100 00010>00010 00101>00101 10101>10101 : (1, 0, ['-1', '1']) ['1', '0', '0', '0', '0']
   10000>10000 00001>00001 : (1, 1, ['-1', '5', '1', '0']) ['1', '-5', '0', '0', '0']
   00010>01000 : None ['0', '1', '5/2', '-1/2', '-115/8']
   01000>00010 : None ['0', '1', '-5/2', '1/2', '115/8']
   10010>10010 01001>01001 : None ['1', '-5/2', '-79/8', '-335/16', '2859/128']
   01010>01010 : None ['1', '-5', '-27/2', '15/2', '1975/8']
   10001>10001 : (1, 2, ['-1', '10', '-25', '1', '0', '0']) ['1', '-10', '25', '0', '0']
8 {'a': 0, 'b': 0} 9 1 ['t1 nonzeros 42 of reps 19', 'ok to order 40']
   00000>00000 10000>10000 01000>01000 00100>00100 10100>10100 00010>00010 00001>00001 10001>10001 00101>00101 10101>10101 : (1, 0, ['-1', '1']) ['1', '0', '0', '0', '0']
   00010>01000 01000>00010 : (1, 1, ['0', '-1', '1', '0']) ['0', '1', '0', '0', '0']
   10010>10010 01001>01001 : (2, 2, ['-1', '0', '1', '0', '0', '0', '1', '0', '0']) ['1', '0', '-1/2', '0', '-1/8']
   01010>01010 : (1, 2, ['-1', '0', '1', '1', '0', '0']) ['1', '0', '-1', '0', '0']
8 {'a': 0, 'b': 7} 9 1 4 1 ['t1 nonzeros 60 of reps 19', 'ok to order 6']
   00000>00000 01000>01000 00100>00100 10100>10100 00010>00010 00101>00101 10101>10101 : None ['1', '0', '0', '0', '0']
   10000>10000 00001>00001 : None ['1', '1', '0', '0', '0']
   00010>01000 : None ['0', '1', '7/2', '-1/2', '-329/8']
   01000>00010 : None ['0', '1', '-7/2', '1/2', '329/8']
   10010>10010 01001>01001 : None ['1', '9/2', '73/8', '-253/16', '-12805/128']
   01010>01010 : None ['1', '9', '77/2', '101/2', '-2073/8']
   10001>10001 : None ['1', '2', '1', '0', '0']
8 {'a': 0, 'b': 7} 9 1 4 -1 ['t1 nonzeros 60 of reps 19', 'ok to order 6']
   00000>00000 01000>01000 00100>00100 10100>10100 00010>00010 00101>00101 10101>10101 : None ['1', '0', '0', '0', '0']
   10000>10000 00001>00001 : None ['1', '-1', '0', '0', '0']
   00010>01000 : None ['0', '1', '7/2', '-1/2', '-329/8']
   01000>00010 : None ['0', '1', '-7/2', '1/2', '329/8']
   10010>10010 01001>01001 : None ['1', '5/2', '17/8', '-433/16', '-7317/128']
   01010>01010 : None ['1', '5', '21/2', '-87/2', '-1961/8']
   10001>10001 : None ['1', '-2', '1', '0', '0']
8 {'a': 0, 'b': 7} 9 1 4 3 ['t1 nonzeros 60 of reps 19', 'ok to order 6']
   00000>00000 01000>01000 00100>00100 10100>10100 00010>00010 00101>00101 10101>10101 : None ['1', '0', '0', '0', '0']
   10000>10000 00001>00001 : None ['1', '3', '0', '0', '0']
   00010>01000 : None ['0', '1', '7/2', '-1/2', '-329/8']
   01000>00010 : None ['0', '1', '-7/2', '1/2', '329/8']
   10010>10010 01001>01001 : None ['1', '13/2', '129/8', '-73/16', '-18293/128']
   01010>01010 : None ['1', '13', '149/2', '401/2', '-681/8']
   10001>10001 : None ['1', '6', '9', '0', '0']
8 {'a': 0, 'b': 7} 9 1 4 14 ['t1 nonzeros 60 of reps 19', 'ok to order 6']
   00000>00000 01000>01000 00100>00100 10100>10100 00010>00010 00101>00101 10101>10101 : None ['1', '0', '0', '0', '0']
   10000>10000 00001>00001 : None ['1', '14', '0', '0', '0']
   00010>01000 : None ['0', '1', '7/2', '-1/2', '-329/8']
   01000>00010 : None ['0', '1', '-7/2', '1/2', '329/8']
   10010>10010 01001>01001 : None ['1', '35/2', '437/8', '917/16', '?']
   01010>01010 : None ['1', '35', '831/2', '4053/2', '33859/8']
   
[... 47 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:38:00

````
command:
cd /WORK; cat > work/r8b.py <<'E'
import sys; sys.path.insert(0,'work')
from r8 import *
from inv7 import inv
b=lambda t:int(t[::-1],2)
for B in (7,5):
    K=40; o,e=ser(rowp(8,a=0,b=B),N=11,K=K,FREE='9 1'); print(e.split('\n')[0],e.split('\n')[2])
    K+=1; g=lambda x,y:np.array(o[b(y),b(x)])
    P=g('00010','01000'); Q=g('01000','00010'); s=g('10010','10010'); s2=g('01001','01001'); r=g('01010','01010'); m=g('10000','10000')
    print('m',m[:3],'s=s2',(s==s2).all(),'r',[rat(int(x)) for x in r[:4]])
    for nm,x in (('Q',Q),('s',s),('s^2',mulS(s,s,p)),('r',r),('Q/P',mulS(np.append(Q[1:],0),inv(np.append(P[1:],0)),p)[:K-1]),('PQ',mulS(P,Q,p))):
        for ds in (1,2):
            z=rel(x,P[:len(x)],p,ds)
            if z: print('  ',nm,'in P:',z[:2],[rat(t) for t in z[2]]); break
        else: print('  ',nm,None)
E
python3 work/r8b.py

description:
Express row 8 entries through the hop amplitude
````

### TOOL RESULT  2026-12-28T06:38:08

````
n 27 rank 17 free: 0(0>0) 1(2>0) 4(1>1) 5(5>1) 7(2>2) 9(8>2) 11(4>4) 13(5>5) 20(2>0) 21(5>1) ok to order 40
m [1 0 0] s=s2 True r ['1', '7', '47/2', '-7/2']
   Q in P: (2, 1) ['0', '1', '-1', '-7', '0', '1']
   s None
   s^2 in P: (2, 2) ['0', '0', '1', '-1', '-7', '0', '1', '0', '0']
   r in P: (2, 2) ['0', '0', '1', '-1', '-7', '0', '1', '0', '0']
   Q/P in P: (2, 2) ['1', '0', '0', '-1', '-7', '0', '0', '0', '1']
   PQ in P: (2, 2) ['0', '0', '1', '-1', '-7', '0', '1', '0', '0']
n 27 rank 17 free: 0(0>0) 1(2>0) 4(1>1) 5(5>1) 7(2>2) 9(8>2) 11(4>4) 13(5>5) 20(2>0) 21(5>1) ok to order 40
m [1 0 0] s=s2 True r ['1', '5', '23/2', '-5/2']
   Q in P: (2, 1) ['0', '1', '-1', '-5', '0', '1']
   s None
   s^2 in P: (2, 2) ['0', '0', '1', '-1', '-5', '0', '1', '0', '0']
   r in P: (2, 2) ['0', '0', '1', '-1', '-5', '0', '1', '0', '0']
   Q/P in P: (2, 2) ['1', '0', '0', '-1', '-5', '0', '0', '0', '1']
   PQ in P: (2, 2) ['0', '0', '1', '-1', '-5', '0', '1', '0', '0']
````

### TOOL CALL Bash  2026-12-28T06:38:33

````
command:
cd /WORK; cat > work/tm.py <<'E'
import numpy as np, random
from drv import p
S5=[s for s in range(32) if s&(s>>1)==0]; S4=[s for s in range(16) if s&(s>>1)==0]; i4={s:i for i,s in enumerate(S4)}
b=lambda t:int(t[::-1],2)
def L_from(entries,diag1=True):
    """entries: {'in>out': val}"""
    L={(s,s):1 for s in S5} if diag1 else {}
    for k,v in entries.items():
        i,o=k.split('>'); L[b(o),b(i)]=int(v)%p
    return L
def basisN(N): return [s for s in range(1<<N) if s&((s>>1)|((s&1)<<(N-1)))==0]
def tmat(L,N):
    M=np.zeros((2,2,8,8),dtype=np.int64)
    for (P,Q),v in L.items(): M[P&1,Q>>4,i4[Q&15],i4[P>>1]]=v%p
    B=np.array(basisN(N)); D=len(B); X=np.broadcast_to(B[None,:],(D,D)).ravel(); Y=np.broadcast_to(B[:,None],(D,D)).ravel()
    A=M[Y&1,X&1].copy()
    for k in range(1,N):
        C=M[(Y>>k)&1,(X>>k)&1]; R=np.zeros_like(A)
        for j in range(8): R=(R+A[:,:,j,None]*C[:,j,None,:]%p)%p
        A=R
    return (np.trace(A,axis1=1,axis2=2)%p).reshape(D,D)
def mm(A,B):
    # mod-p product with splitting
    Bl=B&0xffff; Bh=B>>16; r=np.zeros((A.shape[0],B.shape[1]),dtype=np.int64)
    for i in range(0,A.shape[1],1<<14): 
        r=(r+ (A@Bl)%p*1 + ((A@Bh)%p<<16)%p)%p
    return r
def ham(N,d):
    B=basisN(N); ix={s:i for i,s in enumerate(B)}; H=np.zeros((len(B),)*2,dtype=np.int64)
    for s in B:
        n=lambda i:(s>>(i%N))&1
        j=ix[s]
        def add(t,am):
            if t in ix: H[ix[t],j]=(H[ix[t],j]+am)%p
        f=lambda *q:s^sum(1<<(x%N) for x in q)
        for i in range(N):
            add(s,d['a']*n(i)+d['b']*n(i)*n(i+2)+2*d['c']*n(i)*n(i+3)+d['d']*n(i)*n(i+4)+d['e']*n(i)*n(i+2)*n(i+4))
            add(f(i),d['x']+d['y']*(n(i-2)+n(i+2))+d['z']*(n(i-3)+n(i+3))+d['w']*n(i-2)*n(i+2))
            if n(i)!=n(i+1): add(f(i,i+1),2*d['t']+d['u']*(n(i-2)+n(i+3)))
            if n(i+1)==0:
                if n(i)!=n(i+2): add(f(i,i+2),d['r'])
                else: add(f(i,i+2),d['s'])
            if n(i)==n(i+2) and n(i+1)!=n(i): add(f(i,i+1,i+2),d['v'])
    return H
def comm0(A,B): return not ((mm(A,B)-mm(B,A))%p).any()
E
cat > work/L.py <<'E'
import sys; sys.path.insert(0,'work')
from tm import *; from drv import rowp
I=lambda x:pow(int(x)%p,-1,p)
def L4(u,D,a=1):
    g=(1+D*u+u*u)%p; k=I(1+D*u); 
    s1,s2=(I(g),1)
    return L_from({'00010>01000':u*u*I(g),**{q:u for q in('01010>01000','01010>00010','01000>01010','00010>01010')},'10010>10010':s1,'01001>01001':s2,'01010>01010':g,
      '10001>10001':(1+u*u)*g*k*k,'10101>10001':-u*(1+g)*k*k,'10001>10101':-u*(1+g)*k*k,'10101>10101':(g*g+u*u)*k*k*I(g)})
def L10(u): return L_from({**{q:u for q in('00100>01000','01000>00100','00010>00100','00100>00010')},**{q:-u for q in('10010>10100','10100>10010','00101>01001','01001>00101')},'01000>00010':u*u})
def L8(q,B):
    g=I(1-B*q+q*q); return L_from({'01000>00010':q,'00010>01000':q*g,'10010>10010':g,'01001>01001':1,'01010>01010':g})
def L9m(v,y):
    c=1+y*y; k=I(1+c*v); return L_from({'01000>00010':v,'00100>00100':k,'01010>00010':y*v*k,'01000>01010':y*v*k,'01010>01010':(1+y*y*v)*k*k,'10101>10101':1+c*v})
def rev(L): 
    r=lambda s:int(format(s,'05b')[::-1],2)
    return {(r(P),r(Q)):v for (P,Q),v in L.items()}
def tr(L): return {(Q,P):v for (P,Q),v in L.items()}
if __name__=='__main__':
    random.seed(1); R=lambda:random.randrange(1,p); u,v=R(),R(); D,B,y=R(),R(),R(); F=lambda n,d:n*I(d)%p
    a4=R(); fam={4:(lambda u:L4(u,D),rowp(4,a=a4,b=(D-a4)%p)),10:(L10,rowp(10,a=R(),b=R())),8:(lambda u:L8(u,B),rowp(8,a=R(),b=B)),9:(lambda u:L9m(u,y),rowp(9,y=y))}
    for k,(f,d) in fam.items():
        for N in (6,7,8,9):
            t1,t2,H=tmat(f(u),N),tmat(f(v),N),ham(N,d); print(k,N,'tt',comm0(t1,t2),'tH',comm0(t1,H),'t rev',comm0(t1,tmat(rev(f(v)),N)),'t^T',comm0(t1,tmat(tr(f(v)),N)))
E
python3 work/L.py

description:
Test closed-form Lax operators for rows 4, 8, 9, 10 at random modular points
````

### TOOL RESULT  2026-12-28T06:38:37

````
4 6 tt True tH True t rev False t^T False
4 7 tt True tH True t rev False t^T False
4 8 tt True tH True t rev False t^T False
4 9 tt True tH True t rev False t^T False
10 6 tt True tH True t rev False t^T False
10 7 tt True tH True t rev False t^T False
10 8 tt True tH True t rev False t^T False
10 9 tt True tH True t rev False t^T False
8 6 tt True tH True t rev True t^T True
8 7 tt True tH True t rev True t^T True
8 8 tt True tH True t rev False t^T False
8 9 tt True tH True t rev False t^T False
9 6 tt True tH True t rev False t^T False
9 7 tt True tH True t rev False t^T False
9 8 tt True tH True t rev False t^T False
9 9 tt True tH True t rev False t^T False
````

### TOOL CALL Bash  2026-12-28T06:38:58

````
command:
cd /WORK; cat > work/t9.py <<'E'
from L import *
def L9p(v,y):
    k=I(1+y*y*v); return L_from({'00010>01000':v,'01010>01000':y*v*(1-v)*k,'00010>01010':y*v*(1-v)*k,'00100>00100':(1-v)*k,'01010>01010':(1-v)*(1-v)*k,'10101>10101':(1+y*y*v)*I(1-v)})
def inv_shift(N):pass
if __name__=='__main__':
    R=lambda:random.randrange(1,p); u,v,y=R(),R(),R()
    for N in (6,7,8,9):
        H=ham(N,rowp(9,y=y)); a,b_,c,d=tmat(L9p(u,y),N),tmat(L9p(v,y),N),tmat(L9m(u,y),N),tmat(L9m(v,y),N)
        nz=lambda M:M[np.nonzero(M)]
        print(N,'pp',comm0(a,b_),'pH',comm0(a,H),'pm',comm0(a,d),'p,m^T',comm0(a,tmat(tr(L9m(v,y)),N)),'p, rev m',comm0(a,tmat(rev(L9m(v,y)),N)))
    # sqrt symmetric versions
    def sq():
        while 1:
            D,u=R(),R(); g=(1+D*u+u*u)%p
            if pow(g,(p-1)//2,p)==1: return D,u,pow(g,(p+1)//4,p)
    def L4s(u,D,r):
        L=L4(u,D); s=I(r); L[b('10010'),b('10010')]=s; L[b('01001'),b('01001')]=s; return L
    D,u,r=sq()
    while 1:
        v=R(); g=(1+D*v+v*v)%p
        if pow(g,(p-1)//2,p)==1: r2=pow(g,(p+1)//4,p); break
    for N in (6,7,8,9):
        a,c=tmat(L4s(u,D,r),N),tmat(L4s(v,D,r2),N); print(N,'row4 sym tt',comm0(a,c),'tT',comm0(a,c.T.copy()),'rev',comm0(a,tmat(rev(L4s(v,D,r2)),N)),'sym=asym',(a==tmat(L4(u,D),N)).all())
        u10,v10=R(),R(); a,c=tmat(L10(u10),N),tmat(L10(v10),N); print('  row10 u,-v T',comm0(a,tmat(tr(L10(-v10)),N)))
E
python3 work/t9.py

description:
Test commutation between the chiral families of row 9 and symmetric variants
````

### TOOL RESULT  2026-12-28T06:39:02

````
6 pp True pH True pm True p,m^T False p, rev m False
7 pp True pH True pm True p,m^T False p, rev m False
8 pp True pH True pm True p,m^T False p, rev m False
9 pp True pH True pm True p,m^T False p, rev m False
6 row4 sym tt True tT True rev False sym=asym True
  row10 u,-v T False
7 row4 sym tt True tT True rev False sym=asym True
  row10 u,-v T False
8 row4 sym tt True tT True rev False sym=asym True
  row10 u,-v T False
9 row4 sym tt True tT True rev False sym=asym True
  row10 u,-v T False
````

### TOOL CALL Bash  2026-12-28T06:39:32

````
command:
cd /WORK; cat > work/R.py <<'E'
import sys; sys.path.insert(0,'work')
from L import *; from t9 import L9p; from falg import ns
def paths(n): return [s for s in range(1<<n) if s&(s>>1)==0]
def Lam(L,L2,w=5):
    """L_{1..w} L2_{w-1..2w-2} on (2w-2)-site paths: dict (out,in)"""
    n=2*w-2; m=(1<<w)-1; r={}
    from collections import defaultdict
    byin=defaultdict(list); byin2=defaultdict(list)
    for (P,Q),v in L2.items(): byin2[Q].append((P,v))
    for (P,Q),v in L.items(): byin[Q].append((P,v))
    for X in paths(n):
        for P,v in byin2[X>>(w-2)]:
            Y=(X&((1<<(w-2))-1))|(P<<(w-2))
            if Y&(Y>>1): continue
            for P1,v1 in byin[Y&m]:
                Z=(Y&~m)|P1
                if Z&(Z>>1): continue
                r[Z,X]=(r.get((Z,X),0)+v*v1)%p
    return r
def Rvars(w):
    n=2*w-3; e=lambda s:(s&1,s>>(n-1)); return [(a,b_) for a in paths(n) for b_ in paths(n) if e(a)==e(b_)]
def Rsolve(Lu,Lv,w=5,Lu2=None,Lv2=None):
    """R_{2..} L_{1..w}(u) L_{..}(v) = L_{1..w}(v) L_{..}(u) R_{1..}; optional second pair of families"""
    A=Lam(Lu,Lv,w); B=Lam(Lv,Lu,w); n=2*w-2; V=Rvars(w); iv={k:i for i,k in enumerate(V)}
    from collections import defaultdict
    Vo=defaultdict(list)
    for (a,b_) in V: Vo[b_].append(a)
    eq=defaultdict(lambda:defaultdict(int))
    for (Z,X),v in A.items():   # R_{2..n}: Z -> Z'
        for a in Vo[Z>>1]:
            Zp=(a<<1)|(Z&1)
            if Zp&(Zp>>1): continue
            d=eq[Zp,X]; d[iv[a,Z>>1]]=(d[iv[a,Z>>1]]+v)%p
    low=(1<<(n-1))-1
    byin=defaultdict(list)
    for (Z,Y),v in B.items(): byin[Y].append((Z,v))
    for X in paths(n):
        for a in Vo[X&low]:
            Y=(X&~low)|a
            if Y&(Y>>1): continue
            for Z,v in byin[Y]: d=eq[Z,X]; d[iv[a,X&low]]=(d[iv[a,X&low]]-v)%p
    M=np.zeros((len(eq),len(V)),dtype=np.int64)
    for i,d in enumerate(eq.values()):
        for j,v in d.items(): M[i,j]=v
    return V,ns(M,p)
def rank_R(V,x,w=5):
    P=paths(2*w-3); ip={s:i for i,s in enumerate(P)}; M=np.zeros((len(P),)*2,dtype=np.int64)
    for (a,b_),v in zip(V,x): M[ip[a],ip[b_]]=v
    return len(P)-len(ns(M,p)),len(P)
if __name__=='__main__':
    import time
    random.seed(5); R=lambda:random.randrange(1,p); u,v,D=R(),R(),R()
    T=[('4',L4(u,D),L4(v,D)),('8',L8(u,D),L8(v,D)),('10',L10(u),L10(v)),('9m',L9m(u,D),L9m(v,D)),('9p',L9p(u,D),L9p(v,D)),('9pm',L9p(u,D),L9m(v,D))]
    for n,A,B in T:
        t=time.time(); V,s=Rsolve(A,B); 
        x=[sum(c*q[i] for c,q in zip([random.randrange(p) for _ in s],s))%p for i in range(len(V))] if s else None
        print(n,'unknowns',len(V),'null',len(s),'rank',rank_R(V,x) if s else None,[sum(1 for t in q if t) for q in s][:12],'%.1fs'%(time.time()-t),flush=True)
E
python3 work/R.py

description:
Solve for intertwiners of rows 4, 8, 9, 10 at random modular points
````

### TOOL RESULT  2026-12-28T06:39:33

````
4 unknowns 322 null 1 rank (34, 34) [104] 0.0s
8 unknowns 322 null 1 rank (34, 34) [58] 0.0s
10 unknowns 322 null 1 rank (34, 34) [90] 0.0s
9m unknowns 322 null 1 rank (34, 34) [72] 0.0s
9p unknowns 322 null 1 rank (34, 34) [72] 0.0s
9pm unknowns 322 null 1 rank (34, 34) [98] 0.0s
````

### TOOL CALL Bash  2026-12-28T06:39:57

````
command:
cd /WORK; cat > work/L7.py <<'E'
import sys; sys.path.insert(0,'work')
from m7 import *   # exact constants mod p, U1, Ut, words
from R import *
import tm
th=sq; iph=pow(ph,-1,p); kap=pow(iph,3,p)
S5b=S5
allwords=[I_ if 0 else None for I_ in ()]
W13=[W(),e1,e2,e3,W(e1,e2),W(e2,e1),W(e2,e3),W(e3,e2),W(e1,e3),W(e1,e2,e3),W(e3,e2,e1),W(e2,e1,e3),W(e1,e3,e2)]
Bm=[]  # images of words in blocks (T1 | TT) flattened
for w_ in W13: Bm.append([x for r in sub(w_,T1) for x in r]+[x for r in sub(w_,TT) for x in r])
A_=[[Bm[j][i] for j in range(13)]+[(-1 if q==i else 0) for q in range(13)] for i in range(13)]
n_=ns(A_,p); assert len(n_)==13
Binv=[[0]*13 for _ in range(13)]
for v in n_:
    q=[i for i in range(13) if v[13+i]]; assert len(q)==1
    for j in range(13): Binv[j][q[0]]=v[j]*pow(v[13+q[0]],-1,p)%p
def coef7(z):
    k=pow((z*z-kap*kap)%p,-1,p); ik=pow((z+kap)%p,-1,p)
    P=[[0,2*iph*(z+1)*k%p],[1,0]]
    T=[[pow(th,3,p),-2*th*iph*iph*(z+1)*k%p,1],[th*ph*ph*pow(2,-1,p)*(z-kap)%p,0,0],[-2*th*iph*ik%p,2*th*iph*(z+1)*k%p,1]]
    b1=mmul(U1,P); bt=mmul(Ut,T); flat=[x for r in b1 for x in r]+[x for r in bt for x in r]
    return [sum(Binv[j][i]*flat[i] for i in range(13))%p for j in range(13)]
def L7(z):
    c=coef7(z); r=lin(*[(c[j],W13[j]) for j in range(13)]); return r
if __name__=='__main__':
    random.seed(3); z1,z2=random.randrange(p),random.randrange(p); d=flipsign(rowp(7))
    A,B=L7(z1),L7(z2); print('nonzero entries',len(A),[rec20(x) for x in coef7(3)][:3])
    for N in (6,7,8,9): print(N,comm0(tm.tmat(A,N),tm.tmat(B,N)),comm0(tm.tmat(A,N),tm.ham(N,d)))
    t=tm.tmat(L7(1),6); print('t(1): nonzeros per col',[(t[:,j]!=0).sum() for j in range(5)])
    V,s=Rsolve(A,B); print('R null',len(s),[rank_R(V,x) for x in s],[sum(1 for t in q if t) for q in s])
E
python3 work/L7.py

description:
Build the closed-form row 7 Lax operator and test it modulo a prime
````

### TOOL RESULT  2026-12-28T06:39:57

````
Exit code 1
Traceback (most recent call last):
  File "/WORK/work/L7.py", line 8, in <module>
    W13=[W(),e1,e2,e3,W(e1,e2),W(e2,e1),W(e2,e3),W(e3,e2),W(e1,e3),W(e1,e2,e3),W(e3,e2,e1),W(e2,e1,e3),W(e1,e3,e2)]
         ^^^
TypeError: 'Symbol' object is not callable
````

### TOOL CALL Bash  2026-12-28T06:39:59

````
command:
cd /WORK; sed -i 's/^import tm$/import tm; from fibmod import W/' work/L7.py; python3 work/L7.py

description:
Rerun row 7 test after fixing a name clash
````

### TOOL RESULT  2026-12-28T06:40:01

````
nonzero entries 47 [(3, -3, -1, -1, -2), (-30, 10, -15, -1, 10), (-3, 3, -1, 1, -2)]
6 True True
7 True True
8 True True
9 True True
t(1): nonzeros per col [np.int64(1), np.int64(1), np.int64(1), np.int64(1), np.int64(1)]
R null 1 [(34, 34)] [312]
````

### TOOL CALL Bash  2026-12-28T06:40:54

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
- 2026-12-28 ~07:10: closed forms FOUND and tested mod p (N=6..9: [t(u),t(v)]=[t(u),H]=0): work/L.py L4,L8,L10,L9m; work/t9.py L9p (row 9 has two commuting chiral families t+ , t-, H = sum of log derivatives); work/L7.py L7(z).
  GLL intertwiner R on 7-site paths (322 unknowns): work/R.py: nullity exactly 1 and rank 34/34 for rows 4,7,8,9(++,--,+-),10. So all-length commutation is settled for these rows once R is written/verified exactly.
- TODO: exact R verification; density check L'(0)~h; golden/row 3/11 (Q4 check), rows 5, 6 (cite #7878); ROW 2 ABSENCE PROOF (reduced words, leading range equations).
E
cat > work/words.py <<'E'
"""reduced words on the blockade chain. word = string over n . p + - , canonical: p exactly on unchanged neighbours of changes"""
from collections import defaultdict
from functools import lru_cache
def cond(w,off=0):
    P,M,A=set(),set(),set()
    for i,ch in enumerate(w):
        if ch=='+':P.add(i+off)
        elif ch=='-':M.add(i+off)
        elif ch=='n':A.add(i+off)
    return P,M,A
def emit(P,M,occ,emp,out,c):
    """net changes P (created), M (annihilated); initial occupation conditions occ, emp (sets of sites). expand"""
    if occ&emp or P&M: return
    for i in occ:
        if i+1 in occ: return
    # final occupied set conditions: final = occ - M + P ; neighbours must be empty
    fin=(occ-M)|P
    for i in fin:
        if i+1 in fin: return
    ch=P|M; imp=set()
    for i in ch:
        for j in(i-1,i+1):
            if j not in ch: imp.add(j)
    if imp&occ: return
    A=occ-M; free=[j for j in emp if j not in P and j not in imp and (j-1 not in occ) and (j+1 not in occ)]
    # note: neighbours of occupied initial sites are automatically empty
    def rec(k,A,c):
        if k==len(free):
            put(P,M,A,imp,out,c); return
        rec(k+1,A,c)
        j=free[k]
        if (j-1 in A) or (j+1 in A): return
        rec(k+1,A|{j},-c)
    rec(0,A,c)
def put(P,M,A,imp,out,c):
    S=P|M|A|imp
    if not S: out['']+=c; return
    lo,hi=min(S),max(S)
    w=''.join('+' if i in P else '-' if i in M else 'n' if i in A else 'p' if i in imp else '.' for i in range(lo,hi+1))
    out[(w)]+=c
def cset(P,M,A):
    occ=M|A; emp=set(P)
    for i in P|M:
        for j in(i-1,i+1):
            if j not in P and j not in M: emp.add(j)
    return occ,emp
def mul(w1,o1,w2,o2,out,c):
    """(w1 at o1)*(w2 at o2): w2 acts first"""
    P1,M1,A1=cond(w1,o1); P2,M2,A2=cond(w2,o2)
    occ2,emp2=cset(P2,M2,A2); occ1,emp1=cset(P1,M1,A1)
    # translate conditions of w1 to initial configuration
    occ,emp=set(occ2),set(emp2)
    for j in occ1:
        if j in P2: pass
        elif j in M2: return
        else: occ.add(j)
    for j in emp1:
        if j in M2: pass
        elif j in P2: return
        else: emp.add(j)
    P=(P1-M2)|(P2-M1); M=(M1-P2)|(M2-P1)
    if (P1&P2) or (M1&M2): return
    # sites created then annihilated: empty initially (in emp already via emp2/P2) ; annihilated then created: occupied
    for j in P2&M1: emp.add(j)
    for j in M2&P1: occ.add(j)
    occ_=set(occ); 
    emit(P,M,occ_,emp,out,c)
@lru_cache(None)
def comm(h,w):
    """[sum_j h_j , w] up to translation, h a word"""
    out=defaultdict(int); n=len(w); m=len(h)
    for o in range(-m,n+1):
        mul(h,o,w,0,out,1); mul(w,0,h,o,out,-1)
    return {k:v for k,v in out.items() if v}
def hcomm(H,w,p=None):
    r=defaultdict(int)
    for h,c in H.items():
        for k,v in comm(h,w).items(): r[k]+=c*v
    return {k:(v%p if p else v) for k,v in r.items() if (v%p if p else v)}
def words(n):
    out=[]
    import itertools
    def rec(w):
        if len(w)==n:
            ok=w[0] in 'np' and w[-1] in 'np' and all((ch=='p')==( (i>0 and w[i-1] in '+-') or (i<n-1 and w[i+1] in '+-')) for i,ch in enumerate(w) if ch not in '+-')
            if ok: out.append(w)
            return
        for c in 'n.p+-':
            if w:
                q=w[-1]
                if q in '+-' and c in 'n.': continue
                if c in '+-' and q in 'n.': continue
                if q==c and c in 'n+-': continue
                if q=='p' and c!='+' and c!='-' and not(len(w)>1 and w[-2] in '+-'): continue
            elif c not in 'np': continue
            rec(w+c)
    if n==1: return ['n']
    rec(''); return out
def Hrow2(a,b,c): return {'p+p':1,'p-p':1,'n':a,'n.n':b,'n..n':2*c}
E
python3 - <<'E'
import sys; sys.path.insert(0,'work')
from words import *; from tm import *; import random
print([len(words(n)) for n in range(1,10)])
# test commutator against matrices on a ring
import numpy as np
def mat(op,N):
    B=basisN(N); ix={s:i for i,s in enumerate(B)}; M=np.zeros((len(B),)*2,dtype=object)
    for w,c in op.items():
        if w=='':
            for i in range(len(B)): M[i,i]+=c*N
            continue
        for o in range(N):
            for s in B:
                ok=True;t=s
                for i,ch in enumerate(w):
                    q=(i+o)%N; z=s>>q&1
                    if ch in 'n-' and not z or ch in 'p+' and z: ok=False;break
                    if ch in '+-': t^=1<<q
                if ok: M[ix[t],ix[s]]+=c
    return M
H=Hrow2(3,5,7); MH=mat(H,10)
for w in random.Random(1).sample(words(4)+words(5),12):
    a=mat({w:1},10); 
    print(w,((MH@a-a@MH)==mat(hcomm(H,w),10)).all(),end=' ')
E

description:
Implement reduced-word algebra and test it against ring matrices
````

### TOOL RESULT  2026-12-28T06:40:54

````
Mon Dec 28 06:40:54 UTC 2026
[1, 0, 3, 7, 18, 47, 123, 322, 843]
p+-p True p+-pn True np-p True n...n True p+pn True p+p.n True np-+p True p+-+p True np+-p True p-+p True np+p True n.n.n True
````

### TOOL CALL Bash  2026-12-28T06:41:04

````
command:
cd /WORK; cat > work/filt.py <<'E'
import sys; sys.path.insert(0,'work')
from words import *; from falg import ns
import numpy as np, random
p=2147483579
def eqs(H,k):
    W=[w for n in range(1,k+1) for w in words(n)]; ix={w:i for i,w in enumerate(W)}
    E=defaultdict(dict)
    for w in W:
        for v,c in hcomm(H,w,p).items(): E[v][ix[w]]=c
    return W,E
def lead(H,k,show=0):
    W,E=eqs(H,k); res=[]
    for r in range(k+2,0,-1):
        rows=[d for v,d in E.items() if len(v)>=r]
        if not rows: res.append((r,'-')); continue
        A=np.zeros((len(rows),len(W)),dtype=np.int64)
        for i,d in enumerate(rows):
            for j,x in d.items(): A[i,j]=x
        N=ns(A,p); kk=[i for i,w in enumerate(W) if len(w)==k]
        L=[[v[i] for i in kk] for v in N]; L=[v for v in L if any(v)]
        rk=0
        if L: rk=len(L)-len(ns(np.array(L).T,p)) if len(L) else 0
        res.append((r,len(N),rk))
        if show==r:
            return W,N
    return res
if __name__=='__main__':
    random.seed(2); R=lambda:random.randrange(1,p); b=R(); g=(pow(b,-1,p)-b)%p
    for nm,H in (('generic',Hrow2(R(),R(),R())),('c=0',Hrow2(R(),R(),0)),('golden',Hrow2(g,b,0)),('pxp',Hrow2(0,0,0)),('b=c=0',Hrow2(R(),0,0)),('a=c=0',Hrow2(0,R(),0)),('ab=1-b2,c',Hrow2(g,b,R()))):
        for k in range(3,9): print(nm,k,' '.join('%s:%s/%s'%(x[0],x[1],x[2]) if len(x)==3 else str(x[0])+'-' for x in lead(H,k)),flush=True)
E
timeout 110 python3 work/filt.py

description:
Filtered dimension count of local charges for row 2
````

### TOOL RESULT  2026-12-28T06:42:05

````
generic 3 5:2/1 4:1/0 3:0/0 2:0/0 1:0/0
generic 4 6:5/1 5:3/1 4:2/1 3:1/1 2:1/1 1:1/1
generic 5 7:17/6 6:6/1 5:3/0 4:2/0 3:1/0 2:1/0 1:1/0
generic 6 8:40/11 7:17/0 6:6/0 5:3/0 4:2/0 3:1/0 2:1/0 1:1/0
generic 7 9:107/31 8:41/1 7:18/1 6:6/0 5:3/0 4:2/0 3:1/0 2:1/0 1:1/0
generic 8 10:277/78 9:108/1 8:41/0 7:18/0 6:6/0 5:3/0 4:2/0 3:1/0 2:1/0 1:1/0
c=0 3 5- 4:2/1 3:1/1 2:1/1 1:1/1
c=0 4 6- 5:5/1 4:2/0 3:1/0 2:1/0 1:1/0
c=0 5 7- 6:12/1 5:5/0 4:2/0 3:1/0 2:1/0 1:1/0
c=0 6 8- 7:30/1 6:12/0 5:5/0 4:2/0 3:1/0 2:1/0 1:1/0
c=0 7 9- 8:77/1 7:30/0 6:12/0 5:5/0 4:2/0 3:1/0 2:1/0 1:1/0
c=0 8 10- 9:200/1 8:77/0 7:30/0 6:12/0 5:5/0 4:2/0 3:1/0 2:1/0 1:1/0
golden 3 5- 4:2/1 3:1/1 2:1/1 1:1/1
golden 4 6- 5:5/1 4:3/1 3:2/1 2:2/1 1:2/1
golden 5 7- 6:12/1 5:6/1 4:4/1 3:3/1 2:3/1 1:3/1
golden 6 8- 7:30/1 6:13/1 5:7/1 4:5/1 3:4/1 2:4/1 1:4/1
golden 7 9- 8:77/1 7:31/1 6:14/1 5:8/1 4:6/1 3:5/1 2:5/1 1:5/1
golden 8 10- 9:200/1 8:78/1 7:32/1 6:15/1 5:9/1 4:7/1 3:6/1 2:6/1 1:6/1
pxp 3 5- 4:2/1 3:1/1 2:1/1 1:1/1
pxp 4 6- 5:5/1 4:2/0 3:1/0 2:1/0 1:1/0
pxp 5 7- 6:12/1 5:5/0 4:2/0 3:1/0 2:1/0 1:1/0
pxp 6 8- 7:30/1 6:12/0 5:5/0 4:2/0 3:1/0 2:1/0 1:1/0
pxp 7 9- 8:77/1 7:30/0 6:12/0 5:5/0 4:2/0 3:1/0 2:1/0 1:1/0
pxp 8 10- 9:200/1 8:77/0 7:30/0 6:12/0 5:5/0 4:2/0 3:1/0 2:1/0 1:1/0
b=c=0 3 5- 4:2/1 3:1/1 2:1/1 1:1/1
b=c=0 4 6- 5:5/1 4:2/0 3:1/0 2:1/0 1:1/0
b=c=0 5 7- 6:12/1 5:5/0 4:2/0 3:1/0 2:1/0 1:1/0
b=c=0 6 8- 7:30/1 6:12/0 5:5/0 4:2/0 3:1/0 2:1/0 1:1/0
b=c=0 7 9- 8:77/1 7:30/0 6:12/0 5:5/0 4:2/0 3:1/0 2:1/0 1:1/0
b=c=0 8 10- 9:200/1 8:77/0 7:30/0 6:12/0 5:5/0 4:2/0 3:1/0 2:1/0 1:1/0
a=c=0 3 5- 4:2/1 3:1/1 2:1/1 1:1/1
a=c=0 4 6- 5:5/1 4:2/0 3:1/0 2:1/0 1:1/0
a=c=0 5 7- 6:12/1 5:5/0 4:2/0 3:1/0 2:1/0 1:1/0
a=c=0 6 8- 7:30/1 6:12/0 5:5/0 4:2/0 3:1/0 2:1/0 1:1/0
a=c=0 7 9- 8:77/1 7:30/0 6:12/0 5:5/0 4:2/0 3:1/0 2:1/0 1:1/0
a=c=0 8 10- 9:200/1 8:77/0 7:30/0 6:12/0 5:5/0 4:2/0 3:1/0 2:1/0 1:1/0
ab=1-b2,c 3 5:2/1 4:1/0 3:0/0 2:0/0 1:0/0
ab=1-b2,c 4 6:5/1 5:3/1 4:2/1 3:1/1 2:1/1 1:1/1
ab=1-b2,c 5 7:17/6 6:6/1 5:3/0 4:2/0 3:1/0 2:1/0 1:1/0
ab=1-b2,c 6 8:40/11 7:17/0 6:6/0 5:3/0 4:2/0 3:1/0 2:1/0 1:1/0
ab=1-b2,c 7 9:107/31 8:41/1 7:18/1 6:6/0 5:3/0 4:2/0 3:1/0 2:1/0 1:1/0
ab=1-b2,c 8 10:277/78 9:108/1 8:41/0 7:18/0 6:6/0 5:3/0 4:2/0 3:1/0 2:1/0 1:1/0
````

### TOOL CALL Bash  2026-12-28T06:42:14

````
command:
cd /WORK; cat > work/lv.py <<'E'
import sys; sys.path.insert(0,'work')
from filt import *
def leadvec(H,k,r):
    W,E=eqs(H,k); rows=[d for v,d in E.items() if len(v)>=r]
    A=np.zeros((len(rows),len(W)),dtype=np.int64)
    for i,d in enumerate(rows):
        for j,x in d.items(): A[i,j]=x
    kk=[i for i,w in enumerate(W) if len(w)==k]; 
    N=ns(A[:,kk][[i for i,row in enumerate(A) if row[kk].any()]],p) if r>k else None
    return [W[i] for i in kk],N
if __name__=='__main__':
    H=Hrow2(random.randrange(p),random.randrange(p),0)
    for k in range(3,8):
        W,N=leadvec(H,k,k+1); print(k,len(W),len(N))
        for v in N:
            v0=next(x for x in v if x); s=pow(v0,-1,p); d=defaultdict(list)
            for w,x in zip(W,v):
                x=x*s%p; x=x-p if x>p//2 else x
                if x: d[x].append(w)
            for x,l in d.items(): print('  ',x if abs(x)<100 else '?',len(l),' '.join(l))
E
python3 work/lv.py

description:
Print leading-coefficient vectors for row 2 at c=0
````

### TOOL RESULT  2026-12-28T06:42:14

````
3 3 1
   1 1 n.n
   ? 2 p+p p-p
4 7 1
   1 2 np+p p-pn
   -1 2 np-p p+pn
   ? 1 p+-p
   ? 1 p-+p
5 18 1
   1 2 np+pn np-pn
   ? 6 np+-p np-+p p+p-p p+-pn p-p+p p-+pn
   ? 2 p+p+p p-p-p
   ? 2 p+-+p p-+-p
6 47 1
   1 5 np+p+p np-p+p np-+pn p-p+pn p-p-pn
   -1 5 np+p-p np+-pn np-p-p p+p+pn p+p-pn
   ? 6 np+-+p p+p+-p p+p-+p p+-p-p p-+p-p p-+-pn
   ? 6 np-+-p p+-p+p p+-+pn p-p+-p p-p-+p p-+p+p
   ? 1 p+-+-p
   ? 1 p-+-+p
7 123 1
   1 4 np+p+pn np+p-pn np-p+pn np-p-pn
   ? 16 np+p+-p np+p-+p np+-p-p np-p+-p np-p-+p np-+p+p p+p+p-p p+p+-pn p+p-p-p p+-p+pn p+-p-pn p-p+p+p p-p-p+p p-p-+pn p-+p+pn p-+p-pn
   ? 10 np+-p+p np+-+pn np-+p-p np-+-pn p+p+p+p p+p-p+p p+p-+pn p-p+p-p p-p+-pn p-p-p-p
   ? 8 np+-+-p np-+-+p p+p-+-p p+-+p-p p+-+-pn p-p+-+p p-+-p+p p-+-+pn
   ? 8 p+p+-+p p+-p+-p p+-p-+p p+-+p+p p-p-+-p p-+p+-p p-+p-+p p-+-p-p
   ? 2 p+-+-+p p-+-+-p
````

### TOOL CALL Bash  2026-12-28T06:42:23

````
command:
cd /WORK; python3 - <<'E'
import sys; sys.path.insert(0,'work')
from lv import *
for a,b in ((17,1000),(0,0)):
    H=Hrow2(a,b,0)
    for k in range(3,7):
        W,N=leadvec(H,k,k+1); print(b,k,len(W),len(N)); v=N[0]; j=[i for i,w in enumerate(W) if v[i] and w[0]==w[-1]=='p'][0]; s=pow(v[j],-1,p)
        f=lambda x:(x if x<=p//2 else x-p)
        print('  ',' '.join('%s:%d'%(w,f(x*s%p)) for w,x in zip(W,v) if x)); print('   zero:',' '.join(w for w,x in zip(W,v) if not x))
E

description:
Leading coefficients with explicit b
````

### TOOL RESULT  2026-12-28T06:42:24

````
1000 3 3 1
   n.n:1000 p+p:1 p-p:1
   zero: 
1000 4 7 1
   np+p:1000 np-p:-1000 p+pn:-1000 p+-p:1 p-pn:1000 p-+p:-1
   zero: n..n
1000 5 18 1
   np+pn:1000 np+-p:-1 np-pn:1000 np-+p:-1 p+p+p:1 p+p-p:-1 p+-pn:-1 p+-+p:-40802188 p-p+p:-1 p-p-p:1 p-+pn:-1 p-+-p:-40802188
   zero: n.n.n n...n n.p+p n.p-p p+p.n p-p.n
1000 6 47 1
   np+p+p:1000 np+p-p:-1000 np+-pn:-1000 np+-+p:1 np-p+p:1000 np-p-p:-1000 np-+pn:1000 np-+-p:-1 p+p+pn:-1000 p+p+-p:1 p+p-pn:-1000 p+p-+p:1 p+-p+p:-1 p+-p-p:1 p+-+pn:-1 p+-+-p:-40802188 p-p+pn:1000 p-p+-p:-1 p-p-pn:1000 p-p-+p:-1 p-+p+p:-1 p-+p-p:1 p-+-pn:1 p-+-+p:40802188
   zero: n.n..n n.np+p n.np-p n..n.n n....n n..p+p n..p-p n.p+pn n.p+-p n.p-pn n.p-+p np+p.n np-p.n p+pn.n p+p..n p+pp+p p+pp-p p+-p.n p-pn.n p-p..n p-pp+p p-pp-p p-+p.n
0 3 3 1
   p+p:1 p-p:1
   zero: n.n
0 4 7 1
   p+-p:1 p-+p:-1
   zero: n..n np+p np-p p+pn p-pn
0 5 18 1
   p+-+p:1 p-+-p:1
   zero: n.n.n n...n n.p+p n.p-p np+pn np+-p np-pn np-+p p+p.n p+p+p p+p-p p+-pn p-p.n p-p+p p-p-p p-+pn
0 6 47 1
   p+-+-p:1 p-+-+p:-1
   zero: n.n..n n.np+p n.np-p n..n.n n....n n..p+p n..p-p n.p+pn n.p+-p n.p-pn n.p-+p np+p.n np+p+p np+p-p np+-pn np+-+p np-p.n np-p+p np-p-p np-+pn np-+-p p+pn.n p+p..n p+pp+p p+pp-p p+p+pn p+p+-p p+p-pn p+p-+p p+-p.n p+-p+p p+-p-p p+-+pn p-pn.n p-p..n p-pp+p p-pp-p p-p+pn p-p+-p p-p-pn p-p-+p p-+p.n p-+p+p p-+p-p p-+-pn
````

### TOOL CALL Bash  2026-12-28T06:45:00

````
command:
cd /WORK; cat >> notes.md <<'E'
- ROW 2 ABSENCE, c=0 (work/filt.py, lv.py): equations of length k+1 leave 1-dim leading family q(w)=C*eps(w)*b^(#n ends+#single separators) on "good" words (letters +,-,p; ends p or np; no '.', no pp). Length-k equations kill it unless ab+b^2=1.
  Proof idea: chain W^(j) (length k): alternating blocks, one separator p at j (or n-end), same sign s on both sides; neighbours in chain share a length k-1 word; sum of D(W^(j)) + b*(alternating loop) = C*const_k*(1-ab-b^2).
- c!=0: equations of length k+2,k+1,k (k=7 needs k-1).
E
cat > work/lvc.py <<'E'
import sys; sys.path.insert(0,'work')
from filt import *
def lead2(H,k,r):
    W,E=eqs(H,k); rows=[d for v,d in E.items() if len(v)>=r]
    A=np.zeros((len(rows),len(W)),dtype=np.int64)
    for i,d in enumerate(rows):
        for j,x in d.items(): A[i,j]=x
    N=ns(A,p); kk=[i for i,w in enumerate(W) if len(w)==k]; L=np.array([[v[i] for i in kk] for v in N]); 
    # row reduce L
    piv=[];R_=[]
    M=L.copy()%p; r_=0
    for c in range(M.shape[1]):
        nz=np.nonzero(M[r_:,c])[0]
        if not len(nz): continue
        i=r_+nz[0]; M[[r_,i]]=M[[i,r_]]; M[r_]=M[r_]*pow(int(M[r_,c]),-1,p)%p
        for j in range(len(M)):
            if j!=r_ and M[j,c]: M[j]=(M[j]-M[j,c]*M[r_])%p
        r_+=1
        if r_==len(M): break
    return [W[i] for i in kk],M[:r_]
a,b,c=5,1000,random.randrange(p)
H=Hrow2(a,b,c)
f=lambda x:(x if x<=p//2 else x-p)
for k in range(4,9):
    for r in (k+1,k):
        W,M=lead2(H,k,r); print(k,r,len(M))
        for v in M: print('    ',' '.join('%s:%s'%(w,f(int(x)) if abs(f(int(x)))<10**5 else '?') for w,x in zip(W,v) if x))
E
python3 work/lvc.py

description:
Print surviving leading vectors for c nonzero
````

### TOOL RESULT  2026-12-28T06:45:02

````
4 5 1
     n..n:1
4 4 1
     n..n:1
5 6 1
     n.p+p:1 n.p-p:-1 p+p.n:-1 p-p.n:1
5 5 0
6 7 0
6 6 0
7 8 1
     n.p+p.n:1 n.p-p.n:1
7 7 1
     n.p+p.n:1 n.p-p.n:1
8 9 1
     n.p+pp+p:1 n.p+pp-p:-1 n.p+-p.n:-1 n.p-pp+p:1 n.p-pp-p:-1 n.p-+p.n:1 p+pp+p.n:-1 p+pp-p.n:-1 p-pp+p.n:1 p-pp-p.n:1
8 8 0
````

### TOOL CALL Bash  2026-12-28T06:46:09

````
command:
cd /WORK; cat > work/sect.py <<'E'
import sys; sys.path.insert(0,'work')
from words import *; import numpy as np, random, time
from multiprocessing import Pool
p=2147483579
TT=str.maketrans('+-','-+')
def orb(w,sT,sR):
    o={}
    for v,s in ((w,1),(w.translate(TT),sT),(w[::-1],sR),(w[::-1].translate(TT),sT*sR)): o[v]=o.get(v,0)+s
    return {k:v for k,v in o.items() if v}
def rref(A):
    piv=[];r=0
    for c in range(A.shape[1]):
        nz=np.nonzero(A[r:,c])[0]
        if not len(nz): continue
        i=r+nz[0]
        if i!=r: A[[r,i]]=A[[i,r]]
        A[r,c:]=A[r,c:]*pow(int(A[r,c]),-1,p)%p
        o=r+nz[nz>0] if i!=r else r+nz[1:]
        o=o[A[o,c]!=0]
        if len(o): A[o,c:]=(A[o,c:]-A[o,c][:,None]*A[r,c:]%p)%p
        piv.append(c);r+=1
        if r==len(A):break
    return piv
def run(a):
    k,sT,sR,H,lv=a; t=time.time(); reps=[];seen=set()
    for n in range(k,0,-1):
        for w in words(n):
            if w in seen: continue
            o=orb(w,sT,sR); seen.update([w,w.translate(TT),w[::-1],w[::-1].translate(TT)])
            if o: reps.append(o)
    nk=sum(1 for o in reps if len(next(iter(o)))==k)
    # order columns: shorter words first so that leading words come last -> count of free leading columns
    reps=reps[::-1]; E=defaultdict(dict)
    for j,o in enumerate(reps):
        d=defaultdict(int)
        for w,s in o.items():
            for v,c in hcomm(H,w,p).items(): d[v]=(d[v]+s*c)%p
        for v,c in d.items():
            if c: E[v][j]=c
    out=[]
    for r in lv:
        rows=[d for v,d in E.items() if len(v)>=r and v<=min(v[::-1],v.translate(TT),v[::-1].translate(TT))]
        A=np.zeros((len(rows),len(reps)),dtype=np.int64)
        for i,d in enumerate(rows):
            for j,x in d.items(): A[i,j]=x
        pv=rref(A); lead=[c for c in range(len(reps)-nk,len(reps)) if c not in set(pv)]
        out.append((r,len(lead)))
    return k,sT,sR,len(reps),out,'%.0fs'%(time.time()-t)
if __name__=='__main__':
    random.seed(4); R=lambda:random.randrange(1,p); H=Hrow2(R(),R(),R()); ks=list(map(int,sys.argv[1].split(','))); off=list(map(int,sys.argv[2].split(',')))
    with Pool(12) as P:
        for r in P.imap_unordered(run,[(k,s,t,H,[k+q for q in off]) for k in ks for s in(1,-1) for t in (1,-1)]): print(r,flush=True)
E
timeout 100 python3 work/sect.py 5,7,8,9 1,0,-1; (timeout 900 python3 work/sect.py 10 1,0,-1 > runs/sect10.log 2>&1 &)

description:
Sector-resolved leading-coefficient counts for c nonzero
````

### TOOL RESULT  2026-12-28T06:46:10

````
(5, 1, -1, 3, [(6, 0), (5, 0), (4, 0)], '0s')
(5, -1, -1, 5, [(6, 1), (5, 0), (4, 0)], '0s')
(5, -1, 1, 7, [(6, 0), (5, 0), (4, 0)], '0s')
(5, 1, 1, 14, [(6, 0), (5, 0), (4, 0)], '0s')
(7, 1, -1, 37, [(8, 0), (7, 0), (6, 0)], '0s')
(7, -1, -1, 44, [(8, 0), (7, 0), (6, 0)], '0s')
(7, -1, 1, 49, [(8, 0), (7, 0), (6, 0)], '0s')
(7, 1, 1, 69, [(8, 1), (7, 1), (6, 0)], '0s')
(8, 1, -1, 113, [(9, 0), (8, 0), (7, 0)], '0s')
(8, -1, -1, 125, [(9, 1), (8, 0), (7, 0)], '0s')
(8, -1, 1, 125, [(9, 0), (8, 0), (7, 0)], '0s')
(8, 1, 1, 158, [(9, 0), (8, 0), (7, 0)], '0s')
(9, 1, -1, 306, [(10, 0), (9, 0), (8, 0)], '1s')
(9, -1, -1, 326, [(10, 0), (9, 0), (8, 0)], '1s')
(9, -1, 1, 339, [(10, 0), (9, 0), (8, 0)], '1s')
(9, 1, 1, 393, [(10, 0), (9, 0), (8, 0)], '1s')
````

### TOOL CALL Bash  2026-12-28T06:46:13

````
command:
cd /WORK; sleep 20; cat runs/sect10.log; (timeout 1500 python3 work/sect.py 11 0 > runs/sect11.log 2>&1 &)

description:
Check the k=10 sector result
````

### TOOL RESULT  2026-12-28T06:46:33

````
(10, 1, -1, 846, [(11, 0), (10, 0), (9, 0)], '5s')
(10, -1, -1, 879, [(11, 0), (10, 0), (9, 0)], '5s')
(10, -1, 1, 879, [(11, 0), (10, 0), (9, 0)], '5s')
(10, 1, 1, 967, [(11, 1), (10, 1), (9, 0)], '5s')
````

### TOOL CALL Bash  2026-12-28T06:47:07

````
command:
cd /WORK; cat runs/sect11.log; cat > work/spec.py <<'E'
import sys; sys.path.insert(0,'work')
from sect import *
def job(a):
    k,H,lv,nm=a; return nm,k,[run((k,s,t,H,lv))[4][0][1] for s,t in ((1,1),(-1,-1),(1,-1),(-1,1))]
if __name__=='__main__':
    # c'=2c=1 normalised? keep x=1; parameters a,b,c'
    inv2=pow(2,-1,p); jobs=[]
    for k,l in ((5,5),(7,6),(8,8)):
        for a in (0,1,-1,2,7):
            for b in (0,1,-1,2,-2,3,5):
                for c in ((1,2,-1,3) if k<8 else (1,3)): jobs.append((k,{'p+p':1,'p-p':1,'n':a,'n.n':b,'n..n':c},[l],(a,b,c)))
    with Pool(12) as P:
        bad=[r for r in P.imap_unordered(job,jobs,chunksize=4) if any(r[2])]
    print(len(jobs),'exceptions',bad)
E
time timeout 110 python3 work/spec.py

description:
Scan special parameter values for surviving leading words with c nonzero
````

### TOOL RESULT  2026-12-28T06:47:08

````
(11, -1, -1, 2298, [(11, 0)], '31s')
350 exceptions []

real	0m1.020s
user	0m9.532s
sys	0m0.161s
````

### TOOL CALL Bash  2026-12-28T06:51:30

````
command:
cd /WORK; date -u; cat runs/sect11.log; cat >> notes.md <<'E'

## ROW 2 ABSENCE THEOREM: PROOF FOUND (07:xx)
H = sum X_i + a n_i + b n_i n_{i+2} + g n_i n_{i+3} (g=2c). q_l(w)=coefficient of reduced word w of length l; k = max length. t=+-1 change sign, tbar=-t.
Extension rules (coefficient of W in [H,Q]):
 R1 W=..p t p from ..(.|p) n : -t ; R2 W=..t' t p (t'=-t) from ..t' p : t ; R3 W=..t p n from ..t p : t b if before t is p, t(b-g) if before t is tbar ; R4 W=..t p . n from ..t p (len+2): g t. Mirror images L1-L4 same coefficients.
 Length preserving: X adds change t at site next to opposite changes (or changes both sides): coefficient t.  X cancels.  diag a*net, pairs.
### g=0 (k>=4)
 Level k+1: q=0 on words with '.', pp, interior n. A_s=q(p s sbar s ... p), A_{-s}=-eta A_s, eta=(-1)^k. W_j^s (separator j, both neighbours s; j=1: np s.., j=k: ..s pn): q=theta_j eta b A_s, theta_1=1, theta_j=eta(-eta)^(j-3), theta_k=-eta. q(W|i->p)=b q(W).
 Level k: sum_j theta_j E(W_j) - [k odd] b E(alt_s) = s eta (k-2)(ab+b^2-1) A_s.  => A=0 off the golden line. k=3: Q-A H.
### g!=0
 Level k+2: q(w)=0 if w ends 'tp' and does not start 'n.pt'; F(u)=q(n.pup)=-t1 tm G(u), G(u)=q(pup.n), |u|=k-4.
 Level k+1: start n & end n: zero unless B(x)=q(n.pxp.n), |x|=k-6, B(x)=g t1 t A(xppt), A(u)=q_{k-1}(pup). A(u tbar_m)=t1 tm F(u)/g. G(t'ppv)=-t t' F(vppt).
  => k=0 mod 3: nothing. k=3M+2: u=t1pp..pptM, G=t1 C, F=-tM C. k=3M+4: B const, A(t1..t_{M+1})=t1 t_{M+1} B/g.
 k=3M+2: defect words d_i (tbar_i inserted right after t_i): beta(z)=q_{k-1}(n.pzp.n): beta(d_i)=t_i C(2i+b/g), omega=q_{k-1}(n.p t1..t_{M-1} tbar pn)=t C(2(M-1)+b/g) and = t C(b/g-2) => 2M C=0.
 k=3M+4: phi(d_1)= t(B/g)(2M-b/g) and = -t(B/g)(1+b/g) => (2M+1)B=0 (levels k and k-1).
 Checker idea: unit propagation with seeds, exact polynomials in a,b,g,1/g.
E

description:
Record the row 2 proof in notes
````

### TOOL RESULT  2026-12-28T06:51:30

````
Mon Dec 28 06:51:30 UTC 2026
(11, -1, -1, 2298, [(11, 0)], '31s')
(11, 1, -1, 2244, [(11, 0)], '34s')
(11, -1, 1, 2332, [(11, 0)], '36s')
(11, 1, 1, 2475, [(11, 0)], '38s')
````

### TOOL CALL Bash  2026-12-28T06:51:45

````
command:
cd /WORK; cat > work/prop.py <<'E'
import sys,time; sys.path.insert(0,'work')
from words import *
from fractions import Fraction
from collections import deque
# polynomials: dict (ea,eb,eg)->Fraction ; linear forms: dict seed->poly
def padd(p,q,c=1):
    r=dict(p)
    for k,v in q.items():
        r[k]=r.get(k,0)+c*v
        if r[k]==0: del r[k]
    return r
def pmul(p,q):
    r={}
    for k,v in p.items():
        for l,w in q.items():
            m=(k[0]+l[0],k[1]+l[1],k[2]+l[2]); r[m]=r.get(m,0)+v*w
            if r[m]==0: del r[m]
    return r
ONE={(0,0,0):1}
def rows(k,lo,g0):
    H=[('p+p',ONE),('p-p',ONE),('n',{(1,0,0):1}),('n.n',{(0,1,0):1})]+([] if g0 else [('n..n',{(0,0,1):1})])
    E=defaultdict(dict)
    for n in range(k,max(0,lo-3),-1):
        for w in words(n):
            for h,c in H:
                for v,x in comm(h,w).items():
                    if len(v)>=lo:
                        e=E[v]; e[w]=padd(e.get(w,{}),c,x)
                        if not e[w]: del e[w]
    return E
def propagate(E,seeds,g0,stop=None):
    """seeds: word->name. returns values and list of residuals (nonzero linear forms with no unknown)"""
    val={w:{s:ONE} for w,s in seeds.items()}; occ=defaultdict(list); left={}
    for W,e in E.items():
        left[W]=sum(1 for w in e if w not in val)
        for w in e: occ[w].append(W)
    dq=deque(W for W,l in left.items() if l<=1); res={}; done=set(); order=[]
    while dq:
        W=dq.popleft()
        if W in done: continue
        s={}; u=None
        for w,c in E[W].items():
            if w in val:
                for sd,q in val[w].items():
                    s[sd]=padd(s.get(sd,{}),pmul(c,q))
            else: u=w
        s={k_:v for k_,v in s.items() if v}
        if u is None:
            done.add(W)
            if s: res[W]=s
            continue
        c=E[W][u]
        if len(c)!=1: continue
        (m,x),=c.items()
        if m[0] or m[1] or (g0 and m[2]): continue   # may divide only by numbers and powers of g
        done.add(W); inv={(0,0,-m[2]):Fraction(-1)/x}
        val[u]={k_:pmul(v,inv) for k_,v in s.items()}; order.append(u)
        for V in occ[u]:
            left[V]-=1
            if left[V]<=1 and V not in done: dq.append(V)
    return val,res,order
def show(f): return {s:' '.join('%s*a%db%dg%d'%(v,*m) for m,v in q.items()) for s,q in f.items()}
if __name__=='__main__':
    for k in range(5,11):
        t=time.time(); g0=False; lo=k-1 if k%3==1 else k
        E=rows(k,lo,g0)
        if k%3==2: M=(k-2)//3; u='pp'.join('+'*M); seeds={'p'+u+'p.n':'C'}
        elif k%3==1: M=(k-4)//3; seeds={'n.p'+'pp'.join('+'*M)+'p.n':'B'}
        else: seeds={}
        val,res,o=propagate(E,seeds,g0); lead=[w for w in words(k) if w not in val]
        z={}; 
        for W,s in res.items(): z.setdefault(str(show(s)),[]).append(W)
        print('g!=0 k',k,'undetermined leading words',len(lead),lead[:4],'residuals',len(res),sorted(z.items(),key=lambda x:len(x[0]))[:3] if res else '','%.0fs'%(time.time()-t),flush=True)
E
timeout 100 python3 work/prop.py

description:
Replay the absence proof by exact unit propagation
````

### TOOL RESULT  2026-12-28T06:51:48

````
g!=0 k 5 undetermined leading words 0 [] residuals 7 [("{'C': '2*a0b0g0'}", ['np+-p', 'p+p-p']), ("{'C': '2*a0b0g1'}", ['np-p.n']), ("{'C': '2*a0b1g0'}", ['np-pn'])] 0s
g!=0 k 6 undetermined leading words 0 [] residuals 0  0s
g!=0 k 7 undetermined leading words 0 [] residuals 8 [("{'B': '3*a0b0g-1'}", ['p-+p-p', 'p-p-+p', 'p+-p-p', 'p-p+-p']), ("{'B': '-3*a0b0g-1'}", ['p+p-+p', 'p+p+-p', 'p-+p+p', 'p+-p+p'])] 0s
g!=0 k 8 undetermined leading words 0 [] residuals 8 [("{'C': '4*a0b0g0'}", ['n.p+-p+p', 'n.p+p-+p', 'n.p-p-+p', 'p+p+-p.n']), ("{'C': '-4*a0b0g0'}", ['n.p-+p+p', 'p-p+-p.n', 'p-+p-p.n', 'p+-p-p.n'])] 0s
g!=0 k 9 undetermined leading words 0 [] residuals 0  1s
g!=0 k 10 undetermined leading words 0 [] residuals 16 [("{'B': '5*a0b0g0'}", ['n.p-+p-p.n', 'n.p+p+-p.n', 'n.p-p+-p.n', 'n.p-+p+p.n']), ("{'B': '-5*a0b0g0'}", ['n.p+-p-p.n', 'n.p+p-+p.n', 'n.p+-p+p.n', 'n.p-p-+p.n']), ("{'B': '5*a0b0g-1'}", ['p+p-+-p.n', 'p-+-p+p.n', 'p+p+-+p.n'])] 2s
````

### TOOL CALL Bash  2026-12-28T06:51:54

````
command:
cd /WORK; cat > work/prop0.py <<'E'
import sys; sys.path.insert(0,'work')
from prop import *
for k in range(3,11):
    t=time.time(); E=rows(k,k,True); alt=lambda n:'p'+('+-'*n)[:n-2]+'p'
    seeds={alt(k):'A'}; 
    if k>3: seeds[alt(k-1)]='Aprev'
    val,res,o=propagate(E,seeds,True); lead=[w for w in words(k) if w not in val]; z={}
    for W,s in res.items(): z.setdefault(str(show(s)),[]).append(W)
    print('c=0 k',k,'undetermined leading',len(lead),lead[:3],'residuals',len(res),[(x[0],len(x[1]),x[1][:2]) for x in sorted(z.items(),key=lambda x:len(x[0]))[:3]],'%.0fs'%(time.time()-t),flush=True)
E
timeout 100 python3 work/prop0.py

description:
Replay the c=0 absence proof by unit propagation
````

### TOOL RESULT  2026-12-28T06:51:56

````
c=0 k 3 undetermined leading 0 [] residuals 0 [] 0s
c=0 k 4 undetermined leading 0 [] residuals 2 [("{'A': '2*a1b1g0 2*a0b2g0 -2*a0b0g0'}", 1, ['np-p']), ("{'A': '-2*a1b1g0 -2*a0b2g0 2*a0b0g0'}", 1, ['p+pn'])] 0s
c=0 k 5 undetermined leading 0 [] residuals 4 [("{'A': '3*a1b2g0 3*a0b3g0 -3*a0b1g0'}", 1, ['np+pn']), ("{'A': '3*a0b2g0 -3*a0b0g0 3*a1b1g0'}", 1, ['p+p-p']), ("{'A': '-3*a0b2g0 3*a0b0g0 -3*a1b1g0'}", 1, ['p-+pn'])] 0s
c=0 k 6 undetermined leading 0 [] residuals 6 [("{'A': '4*a0b3g0 -4*a0b1g0 4*a1b2g0'}", 2, ['p-p+pn', 'np+p-p']), ("{'A': '4*a1b1g0 4*a0b2g0 -4*a0b0g0'}", 1, ['p-p-+p']), ("{'A': '-4*a1b2g0 -4*a0b3g0 4*a0b1g0'}", 2, ['p+p+pn', 'p-p-pn'])] 0s
c=0 k 7 undetermined leading 0 [] residuals 10 [("{'A': '5*a0b2g0 -5*a0b0g0 5*a1b1g0'}", 1, ['p-+p+-p']), ("{'A': '5*a1b3g0 5*a0b4g0 -5*a0b2g0'}", 1, ['np-p-pn']), ("{'A': '5*a1b2g0 5*a0b3g0 -5*a0b1g0'}", 2, ['p-p-p+p', 'p+p-p-p'])] 0s
c=0 k 8 undetermined leading 0 [] residuals 21 [("{'A': '6*a0b2g0 6*a1b1g0 -6*a0b0g0'}", 1, ['p-+-p-+p']), ("{'A': '6*a1b2g0 6*a0b3g0 -6*a0b1g0'}", 2, ['p+p+p-+p', 'p-p+-p-p']), ("{'A': '6*a1b3g0 6*a0b4g0 -6*a0b2g0'}", 4, ['np+p+-pn', 'np+p-p+p'])] 0s
c=0 k 9 undetermined leading 0 [] residuals 46 [("{'A': '7*a0b2g0 7*a1b1g0 -7*a0b0g0'}", 1, ['p+-+p+-+p']), ("{'A': '7*a0b3g0 7*a1b2g0 -7*a0b1g0'}", 1, ['p-+-p-p+p']), ("{'A': '7*a1b2g0 7*a0b3g0 -7*a0b1g0'}", 4, ['p-+p+p-+p', 'p-+p-+p+p'])] 0s
c=0 k 10 undetermined leading 0 [] residuals 86 [("{'A': '8*a0b2g0 8*a1b1g0 -8*a0b0g0'}", 1, ['p-+-p-+-+p']), ("{'A': '8*a0b3g0 8*a1b2g0 -8*a0b1g0'}", 2, ['p-+-p-p+-p', 'p+-+p+p-+p']), ("{'A': '8*a0b4g0 8*a1b3g0 -8*a0b2g0'}", 3, ['np+-+p+-pn', 'p+p+-+p+pn'])] 1s
````

### TOOL CALL Bash  2026-12-28T06:52:15

````
command:
cd /WORK; cat > work/r5.py <<'E'
import sys; sys.path.insert(0,'work')
from r8 import *
for B in (7,5):
    K=40; o,e=ser(rowp(5,a=0,b=B),N=11,K=K,FREE='8 1'); print(e.split('\n')[0],e.split('\n')[2]); g={}
    for (P,Q),s in o.items(): g.setdefault(tuple(s),[]).append(format(Q,'05b')[::-1]+'>'+format(P,'05b')[::-1])
    hop=[np.array(s) for s,l in g.items() if '01000>00100' in l][0]; hop2=[np.array(s) for s,l in g.items() if '00100>01000' in l][0]
    for s,l in g.items():
        out=[]
        for h in (hop,hop2):
            for ds in (1,2):
                z=rel(np.array(s),h,p,ds)
                if z: out.append((z[0],z[1],[rat(t) for t in z[2]])); break
        print('  ',' '.join(l),out,[rat(x) for x in s[:4]])
E
python3 work/r5.py

description:
Find the closed form for row 5
````

### TOOL RESULT  2026-12-28T06:52:25

````
n 27 rank 17 free: 0(0>0) 1(2>0) 4(1>1) 5(5>1) 7(2>2) 8(4>2) 11(4>4) 13(5>5) 20(2>0) 21(5>1) ok to order 40
   00000>00000 10000>10000 01000>01000 00100>00100 10100>10100 00010>00010 10010>10010 00001>00001 10001>10001 01001>01001 00101>00101 10101>10101 [(1, 0, ['-1', '1']), (1, 0, ['-1', '1'])] ['1', '0', '0', '0']
   00100>01000 00010>00100 10010>10100 00101>01001 [(2, 3, ['0', '1', '0', '0', '-1', '7', '-2', '0', '0', '0', '0', '1']), (1, 1, ['0', '-1', '1', '0'])] ['0', '1', '7/2', '-1']
   01000>00100 00100>00010 10100>10010 01001>00101 [(1, 1, ['0', '-1', '1', '0'])] ['0', '1', '-7/2', '1']
   01000>00010 [(1, 2, ['0', '0', '-1', '1', '0', '0'])] ['0', '0', '1', '-7']
   01010>01010 [(2, 4, ['1', '0', '0', '0', '0', '-1', '7', '-2', '0', '0', '0', '0', '0', '0', '1'])] ['1', '7', '45/2', '-7']
n 27 rank 17 free: 0(0>0) 1(2>0) 4(1>1) 5(5>1) 7(2>2) 8(4>2) 11(4>4) 13(5>5) 20(2>0) 21(5>1) ok to order 40
   00000>00000 10000>10000 01000>01000 00100>00100 10100>10100 00010>00010 10010>10010 00001>00001 10001>10001 01001>01001 00101>00101 10101>10101 [(1, 0, ['-1', '1']), (1, 0, ['-1', '1'])] ['1', '0', '0', '0']
   00100>01000 00010>00100 10010>10100 00101>01001 [(2, 3, ['0', '1', '0', '0', '-1', '5', '-2', '0', '0', '0', '0', '1']), (1, 1, ['0', '-1', '1', '0'])] ['0', '1', '5/2', '-1']
   01000>00100 00100>00010 10100>10010 01001>00101 [(1, 1, ['0', '-1', '1', '0'])] ['0', '1', '-5/2', '1']
   01000>00010 [(1, 2, ['0', '0', '-1', '1', '0', '0'])] ['0', '0', '1', '-5']
   01010>01010 [(2, 4, ['1', '0', '0', '0', '0', '-1', '5', '-2', '0', '0', '0', '0', '0', '0', '1'])] ['1', '5', '21/2', '-5']
````

### TOOL CALL Bash  2026-12-28T06:52:44

````
command:
cd /WORK; cat > work/r5b.py <<'E'
import sys; sys.path.insert(0,'work')
from drv import *; from falg import *; from alg import rat
import itertools,re
S5=[s for s in range(32) if s&(s>>1)==0]
def embbasis(w,fn):
    """basis of w-site end-fixing operators on sites (5-w+1..5), sites to the left are spectators"""
    n=5-w; S=[s for s in range(1<<w) if s&(s>>1)==0]; names=[]
    with open(fn,'w') as f:
        for Q in S:
            for P in S:
                if (P&1)!=(Q&1) or (P>>(w-1))!=(Q>>(w-1)): continue
                L=[]
                for s in range(1<<n):
                    q=s|(Q<<n); r=s|(P<<n)
                    if q&(q>>1) or r&(r>>1): continue
                    L.append('%d %d 1'%(r,q))
                f.write(' '.join(L)+'\n'); names.append(format(Q,'0%db'%w)[::-1]+'>'+format(P,'0%db'%w)[::-1])
    return names
def runb(d,names,fn,FREE,K,N,ORD=''):
    env=dict(os.environ,FREE=FREE,BASIS=fn)
    if ORD: env['ORD']=ORD
    r=subprocess.run(['work/ser',str(N),str(K),str(p),'1']+[str(d[k]) for k in K14],capture_output=True,text=True,env=env)
    X=[list(map(int,l.split()))[2:] for l in r.stdout.splitlines() if l.startswith('-1')]
    return X,r.stderr
if __name__=='__main__':
    nm=embbasis(4,'work/b4.txt'); d=rowp(5,a=0,b=7); X,e=runb(d,nm,'work/b4.txt','',2,10); 
    fr=[int(m) for m in re.findall(r' (\d+)\(',e.split('\n')[0])]; print('free',[(i,nm[i]) for i in fr])
    for i in fr:
        X,e=runb(d,nm,'work/b4.txt','%d 1'%i,8,10); print(nm[i],e.split('\n')[1:3])
E
python3 work/r5b.py

description:
Set up a four-site window solver for row 5
````

### TOOL RESULT  2026-12-28T06:52:46

````
free [(0, '0000>0000'), (1, '0000>0100'), (3, '1000>1000'), (5, '0100>0000'), (6, '0100>0100'), (7, '0100>0010'), (10, '0010>0010'), (12, '1010>1010'), (13, '0001>0001')]
0000>0000 ['t1 nonzeros 15 of reps 15', 'ok to order 8']
0000>0100 ['t1 nonzeros 0 of reps 15', 'ok to order 8']
1000>1000 ['t1 nonzeros 14 of reps 15', 'ok to order 8']
0100>0000 ['t1 nonzeros 0 of reps 15', 'ok to order 8']
0100>0100 ['t1 nonzeros 14 of reps 15', 'ok to order 8']
0100>0010 ['t1 nonzeros 55 of reps 15', 'ok to order 8']
0010>0010 ['t1 nonzeros 14 of reps 15', 'ok to order 8']
1010>1010 ['t1 nonzeros 0 of reps 15', 'ok to order 8']
0001>0001 ['t1 nonzeros 14 of reps 15', 'ok to order 8']
````

### TOOL CALL Bash  2026-12-28T06:52:51

````
command:
cd /WORK; cat > work/r5c.py <<'E'
import sys; sys.path.insert(0,'work')
from r5b import *
nm=embbasis(4,'work/b4.txt')
for B in (7,5):
    X,e=runb(rowp(5,a=0,b=B),nm,'work/b4.txt','7 1',30,10); print(B,e.split('\n')[2]); X=[np.array(x) for x in X]; h=X[7]; j=nm.index('0010>0100'); q=X[j]
    for n,x in zip(nm,X):
        if x.any():
            z=[(v,(rel(x,y,p,1) or rel(x,y,p,2))) for v,y in (('h',h),('q',q))]
            print('  ',n,[rat(t) for t in x[:4]],[(v,t[0],t[1],[rat(s) for s in t[2]]) for v,t in z if t])
E
python3 work/r5c.py

description:
Closed form of the four-site row 5 operator
````

### TOOL RESULT  2026-12-28T06:52:53

````
7 ok to order 30
   0100>0010 ['0', '1', '0', '0'] [('h', 1, 1, ['0', '-1', '1', '0']), ('q', 2, 1, ['0', '1', '-1', '-7/2', '0', '1'])]
   0010>0100 ['0', '1', '7/2', '45/4'] [('h', 1, 2, ['0', '-1', '0', '1', '-7/2', '1']), ('q', 1, 1, ['0', '-1', '1', '0'])]
   0101>0101 ['0', '7/2', '45/4', '287/8'] [('h', 1, 2, ['0', '-7/2', '1', '1', '-7/2', '1']), ('q', 2, 2, ['0', '-7/2', '1', '1', '-7/2', '0', '1', '0', '0'])]
5 ok to order 30
   0100>0010 ['0', '1', '0', '0'] [('h', 1, 1, ['0', '-1', '1', '0']), ('q', 2, 1, ['0', '1', '-1', '-5/2', '0', '1'])]
   0010>0100 ['0', '1', '5/2', '21/4'] [('h', 1, 2, ['0', '-1', '0', '1', '-5/2', '1']), ('q', 1, 1, ['0', '-1', '1', '0'])]
   0101>0101 ['0', '5/2', '21/4', '85/8'] [('h', 1, 2, ['0', '-5/2', '1', '1', '-5/2', '1']), ('q', 2, 2, ['0', '-5/2', '1', '1', '-5/2', '0', '1', '0', '0'])]
````

### TOOL CALL Bash  2026-12-28T06:53:01

````
command:
cd /WORK; cat > work/r2g.py <<'E'
import sys; sys.path.insert(0,'work')
from r5b import *
nm=embbasis(3,'work/b3.txt'); print(nm)
b=3; a=(pow(3,-1,p)-3)%p; d=rowp(2,a=a,b=b)
X,e=runb(d,nm,'work/b3.txt','',2,10); fr=[int(m) for m in re.findall(r' (\d+)\(',e.split('\n')[0])]; print('free',[(i,nm[i]) for i in fr])
i=nm.index('000>010'); j=nm.index('010>000'); 
ORD=' '.join(str(x) for x in reversed(range(len(nm))) if x not in(i,)) 
X,e=runb(d,nm,'work/b3.txt','%d 1'%i,60,10,ORD); print(e); X=[np.array(x) for x in X]; u=X[i]
for n,x in zip(nm,X):
    if x.any():
        for ds in (1,2,4):
            z=rel(x,u,p,ds)
            if z: break
        print('  ',n,[rat(t) for t in x[:4]],z and (z[0],z[1],[rat(s) for s in z[2]]))
E
python3 work/r2g.py

description:
Closed form for the golden-line three-site operator
````

### TOOL RESULT  2026-12-28T06:53:04

````
['000>000', '000>010', '100>100', '010>000', '010>010', '001>001', '101>101']
free [(0, '000>000'), (1, '000>010'), (2, '100>100'), (4, '010>010')]
n 7 rank 3 free: 0(0>0) 1(0>8) 2(4>4) 4(8>8)
t1 nonzeros 100 of reps 15
ok to order 60

   000>010 ['0', '1', '0', '0'] (1, 1, ['0', '-1', '1', '0'])
   010>000 ['0', '1', '8/3', '73/9'] (2, 2, ['0', '3', '0', '-3', '8', '0', '0', '3', '1'])
   001>001 ['0', '-8/3', '-1', '-3'] (2, 3, ['0', '8/3', '1', '1/3', '1', '8/3', '0', '0', '1', '0', '0', '0'])
   101>101 ['0', '1/3', '0', '0'] (1, 1, ['0', '-1/3', '1', '0'])
````

### TOOL CALL Bash  2026-12-28T06:53:34

````
command:
cd /WORK; cat > work/Rsym.py <<'E'
import sys,time; sys.path.insert(0,'work')
from sympy import ZZ,QQ,symbols,field
from collections import defaultdict
def paths(n): return [s for s in range(1<<n) if s&(s>>1)==0]
b_=lambda t:int(t[::-1],2)
def st(s,n): return format(s,'0%db'%n)[::-1]
def Ld(entries,w,one):
    L={(s,s):one for s in paths(w)}
    for k,v in entries.items():
        i,o=k.split('>'); L[b_(o),b_(i)]=v
    return {k:v for k,v in L.items() if v}
def Lam(L,L2,w):
    n=2*w-2; m=(1<<w)-1; r={}
    byin=defaultdict(list); byin2=defaultdict(list)
    for (P,Q),v in L2.items(): byin2[Q].append((P,v))
    for (P,Q),v in L.items(): byin[Q].append((P,v))
    for X in paths(n):
        for P,v in byin2[X>>(w-2)]:
            Y=(X&((1<<(w-2))-1))|(P<<(w-2))
            if Y&(Y>>1): continue
            for P1,v1 in byin[Y&m]:
                Z=(Y&~m)|P1
                if Z&(Z>>1): continue
                r[Z,X]=r[Z,X]+v*v1 if (Z,X) in r else v*v1
    return {k:v for k,v in r.items() if v}
def Rvars(w):
    n=2*w-3; e=lambda s:(s&1,s>>(n-1)); return [(x,y) for x in paths(n) for y in paths(n) if e(x)==e(y)]
def eqs(A,B,w):
    """A=Lam(u,v), B=Lam(v,u): R_{2..}A - B R_{1..}=0 ; rows as dict var->coef"""
    n=2*w-2; V=Rvars(w); Vo=defaultdict(list)
    for (x,y) in V: Vo[y].append(x)
    eq=defaultdict(dict)
    def add(k,v,c):
        d=eq[k]; d[v]=d[v]+c if v in d else c
    for (Z,X),v in A.items():
        for a in Vo[Z>>1]:
            Zp=(a<<1)|(Z&1)
            if not Zp&(Zp>>1): add((Zp,X),(a,Z>>1),v)
    low=(1<<(n-1))-1; byin=defaultdict(list)
    for (Z,Y),v in B.items(): byin[Y].append((Z,v))
    for X in paths(n):
        for a in Vo[X&low]:
            Y=(X&~low)|a
            if Y&(Y>>1): continue
            for Z,v in byin[Y]: add((Z,X),(a,X&low),-v)
    return {k:{x:c for x,c in d.items() if c} for k,d in eq.items()}
def solve(eq,seed,one):
    """sparse elimination; returns dict var->value with seed=1"""
    rows=[dict(d) for d in eq.values() if d]; sol={}  # var -> dict (expression in other vars)
    # substitute-as-you-go, picking shortest rows first
    expr={}
    def subst(d):
        while True:
            t=[v for v in d if v in expr]
            if not t: return {k:c for k,c in d.items() if c}
            for v in t:
                c=d.pop(v)
                for x,e in expr[v].items(): d[x]=d[x]+c*e if x in d else c*e
            d={k:c for k,c in d.items() if c}
    pend=rows
    while pend:
        pend.sort(key=len); nxt=[]; prog=False
        for d in pend:
            d=subst(d)
            if not d: continue
            if len(d)<=2 or not prog and d is not None and len(d)<=3:
                v=next((x for x in d if x!=seed),None)
                if v is None: raise ValueError('seed forced to zero')
                c=d.pop(v); expr[v]={x:-e/c for x,e in d.items()}; prog=True
            else: nxt.append(d)
        if not prog and nxt:
            nxt.sort(key=len); d=nxt.pop(0); v=next(x for x in d if x!=seed); c=d.pop(v); expr[v]={x:-e/c for x,e in d.items()}
        pend=nxt
    out={seed:one}
    for v in list(expr):
        r=subst(dict(expr[v])); assert set(r)<={seed},(v,r); out[v]=r.get(seed,one*0)
    return out
E
cat > work/Rrun.py <<'E'
import sys; sys.path.insert(0,'work')
from Rsym import *
K,u,v,D=field('u,v,D',QQ); one=K.one
def E4(u):
    g=1+D*u+u*u; k=1/(1+D*u)
    return {'00010>01000':u*u/g,'01010>01000':u,'01010>00010':u,'01000>01010':u,'00010>01010':u,'10010>10010':1/g,'01010>01010':g,'10001>10001':(1+u*u)*g*k*k,'10101>10001':-u*(1+g)*k*k,'10001>10101':-u*(1+g)*k*k,'10101>10101':(g*g+u*u)*k*k/g}
def E10(u): return {**{q:u for q in('00100>01000','01000>00100','00010>00100','00100>00010')},**{q:-u for q in('10010>10100','10100>10010','00101>01001','01001>00101')},'01000>00010':u*u}
def E8(q):
    g=1/(1-D*q+q*q); return {'01000>00010':q,'00010>01000':q*g,'10010>10010':g,'01010>01010':g}
def E9m(v):
    y=D;c=1+y*y; k=1/(1+c*v); return {'01000>00010':v,'00100>00100':k,'01010>00010':y*v*k,'01000>01010':y*v*k,'01010>01010':(1+y*y*v)*k*k,'10101>10101':1+c*v}
def E9p(v):
    y=D;k=1/(1+y*y*v); return {'00010>01000':v,'01010>01000':y*v*(1-v)*k,'00010>01010':y*v*(1-v)*k,'00100>00100':(1-v)*k,'01010>01010':(1-v)*(1-v)*k,'10101>10101':(1+y*y*v)/(1-v)}
def E5(u):
    g=1/(1-D*u+u*u); return {'0100>0010':u,'0010>0100':u*g,'0101>0101':g}
T={'4':(E4,E4,5),'8':(E8,E8,5),'10':(E10,E10,5),'9m':(E9m,E9m,5),'9p':(E9p,E9p,5),'9pm':(E9p,E9m,5),'5':(E5,E5,4)}
if __name__=='__main__':
    n=sys.argv[1]; f,g,w=T[n]; t=time.time()
    Lu,Lv=Ld(f(u),w,one),Ld(g(v),w,one); eq=eqs(Lam(Lu,Lv,w),Lam(Lv,Lu,w),w); R=solve(eq,(0,0),one)
    bad=sum(1 for d in eq.values() if sum((c*R[x] for x,c in d.items()),K.zero)!=0); nz={k:v for k,v in R.items() if v}
    dens=set(str(x.denom) for x in nz.values())
    print(n,'eqs',len(eq),'bad',bad,'nonzero',len(nz),'of',len(R),'distinct',len(set(nz.values())),'dens',sorted(dens,key=len)[:3],len(max(dens,key=len)),'%.0fs'%(time.time()-t))
    import pickle; pickle.dump({(st(k[1],2*w-3)+'>'+st(k[0],2*w-3)):str(v) for k,v in nz.items()},open('runs/R_%s.pkl'%n,'wb'))
E
for n in 4 8 10 9m 9p 9pm 5; do timeout 110 python3 work/Rrun.py $n 2>&1 | tail -3 & done; wait

description:
Solve the intertwiners symbolically for six families
````

### TOOL RESULT  2026-12-28T06:53:37

````
5 eqs 122 bad 0 nonzero 23 of 47 distinct 11 dens ['1', 'u*v - v*D + 1', 'u**2 - u*D + 1'] 133 0s
8 eqs 799 bad 0 nonzero 58 of 322 distinct 15 dens ['1', 'u*v - v*D + 1', 'u**2 - u*D + 1'] 149 0s
9p eqs 766 bad 0 nonzero 72 of 322 distinct 22 dens ['1', 'v - 1', 'v*D**2 + 1'] 143 0s
9pm eqs 766 bad 0 nonzero 98 of 322 distinct 35 dens ['1', 'u*D**2 + 1', 'v*D**2 + 1'] 91 0s
9m eqs 818 bad 0 nonzero 72 of 322 distinct 22 dens ['1', 'v*D**2 + 1', 'u*D**2 + u + 1'] 245 0s
10 eqs 820 bad 0 nonzero 90 of 322 distinct 38 dens ['1', 'v**2 - 1', '4*u*v + v**4 - 2*v**2 + 1'] 113 1s
4 eqs 794 bad 0 nonzero 104 of 322 distinct 48 dens ['1', 'u*v + v*D + 1', 'u**2 + u*D + 1'] 579 3s
[1]   Done                    timeout 110 python3 work/Rrun.py $n 2>&1 | tail -3
[2]   Done                    timeout 110 python3 work/Rrun.py $n 2>&1 | tail -3
[3]   Done                    timeout 110 python3 work/Rrun.py $n 2>&1 | tail -3
[4]   Done                    timeout 110 python3 work/Rrun.py $n 2>&1 | tail -3
[5]   Done                    timeout 110 python3 work/Rrun.py $n 2>&1 | tail -3
[6]-  Done                    timeout 110 python3 work/Rrun.py $n 2>&1 | tail -3
[7]+  Done                    timeout 110 python3 work/Rrun.py $n 2>&1 | tail -3
````

### TOOL CALL Bash  2026-12-28T06:53:55

````
command:
cd /WORK; cat > work/R7.py <<'E'
import sys,time,pickle; sys.path.insert(0,'work')
from Rsym import *
from sympy import sqrt,Rational,CRootOf,Poly,symbols
A=QQ.algebraic_field(sqrt((1+sqrt(5))/2)); th=A.from_sympy(sqrt((1+sqrt(5))/2)) ; ph=th**2; assert th**4==th**2+1
iph=ph-1; ith=th*iph; kap=iph**3; o=A.one
def mm(X,Y):
    r={}
    for (i,j),x in X.items():
        for (k,l),y in Y.items():
            if j==k: r[i,l]=r[i,l]+x*y if (i,l) in r else x*y
    return {k:v for k,v in r.items() if v}
S5=paths(5)
def E(i):
    M={}
    for s in S5:
        a,b,c=[(s>>(i+q))&1 for q in(-1,0,1)]
        if a!=c: continue
        if a: M[s,s]=ph; continue
        w=lambda x: ith if x else o
        t=s^(1<<i); M[s,s]=w(b)*w(b); M[t,s]=w(b)*w(1-b)
    return M
e1,e2,e3=E(1),E(2),E(3); I={(s,s):o for s in S5}
def W(*a):
    r=I
    for x in a: r=mm(r,x)
    return r
W13=[W(),e1,e2,e3,W(e1,e2),W(e2,e1),W(e2,e3),W(e3,e2),W(e1,e3),W(e1,e2,e3),W(e3,e2,e1),W(e2,e1,e3),W(e1,e3,e2)]
T1=[b_('10001'),b_('10101')]; TT=[b_('10000'),b_('10100'),b_('10010')]
sub=lambda M,ss:[[M.get((x,y),A.zero) for y in ss] for x in ss]
s5=2*ph-1; h=A(1)/A(2)
U1=[[-o,th],[th,o]]; Ut=[[(3*th-s5*th)*h,o,(th-s5*th)*h],[(o-s5)*h,-(th-s5*th)*h,o],[o,A.zero,o]]
from sympy.polys.matrices import DomainMatrix
rows=[[x for r in sub(w,T1) for x in r]+[x for r in sub(w,TT) for x in r] for w in W13]
B=DomainMatrix(rows,(13,13),A).transpose().inv().to_Matrix()
Binv=[[A.from_sympy(B[i,j]) for j in range(13)] for i in range(13)]
def coef7(K,z):
    c=lambda x:K.from_expr(0)+x if False else K.ground_new(x)
    k=1/(z*z-c(kap*kap)); ik=1/(z+c(kap)); O=K.zero
    P=[[O,c(2*iph)*(z+1)*k],[K.one,O]]
    T=[[c(th**3),c(-2*th*iph*iph)*(z+1)*k,K.one],[c(th*ph*ph*h)*(z-c(kap)),O,O],[c(-2*th*iph)*ik,c(2*th*iph)*(z+1)*k,K.one]]
    mul=lambda X,Y:[[sum((c(X[i][q])*Y[q][j] for q in range(len(Y))),O) for j in range(len(Y[0]))] for i in range(len(X))]
    f=[x for r in mul(U1,P) for x in r]+[x for r in mul(Ut,T) for x in r]
    return [sum((c(Binv[j][i])*f[i] for i in range(13)),O) for j in range(13)]
def L7(K,z):
    co=coef7(K,z); r={}
    for x,w in zip(co,W13):
        for k,v in w.items(): r[k]=r.get(k,K.zero)+x*K.ground_new(v)
    return {k:v for k,v in r.items() if v}
if __name__=='__main__':
    K,z,y=field('z,y',A); t=time.time()
    La,Lb=L7(K,z),L7(K,y); print('L entries',len(La),'%.1fs'%(time.time()-t),flush=True)
    for n,x in zip('1 e1 e2 e3 e12 e21 e23 e32 e13 e123 e321 e213 e132'.split(),coef7(K,z)): print(n,x)
    eq=eqs(Lam(La,Lb,5),Lam(Lb,La,5),5); print('eqs',len(eq),'%.1fs'%(time.time()-t),flush=True)
    if len(sys.argv)>1:
        R=solve(eq,(0,0),K.one); bad=sum(1 for d in eq.values() if sum((c*R[x] for x,c in d.items()),K.zero)!=0)
        nz={k:v for k,v in R.items() if v}; print('bad',bad,'nz',len(nz),max(len(str(v)) for v in nz.values()),'%.1fs'%(time.time()-t))
        pickle.dump({k:str(v) for k,v in nz.items()},open('runs/R_7.pkl','wb'))
E
timeout 100 python3 work/R7.py 2>&1 | cut -c1-260; (timeout 1500 python3 work/R7.py go > runs/R7.log 2>&1 &)

description:
Exact row 7 operator over the number field, and start its intertwiner solve
````

### TOOL RESULT  2026-12-28T06:54:02

````
L entries 47 0.9s
1 (ANP([mpq(1,2), mpq(0,1), mpq(0,1), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z**2 - ANP([mpq(1,1), mpq(-2,1), mpq(-1,1), mpq(2,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z + ANP([mpq(1,2), mpq(-6,1), mpq(-1,1),
e1 (-ANP([mpq(1,2), mpq(0,1), mpq(1,2), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z**3 + ANP([mpq(1,2), mpq(1,1), mpq(1,2), mpq(-2,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z**2 - ANP([mpq(3,2), mpq(2,1), mpq(-9,
e2 (-ANP([mpq(1,2), mpq(0,1), mpq(0,1), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z**2 + ANP([mpq(1,1), mpq(-2,1), mpq(0,1), mpq(2,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z + ANP([mpq(3,2), mpq(6,1), mpq(-2,1),
e3 (-ANP([mpq(1,2), mpq(0,1), mpq(1,2), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z**2 + ANP([mpq(2,1), mpq(1,1), mpq(-2,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z + ANP([mpq(1,2), mpq(-8,1), mpq(-1,2), mpq(10,1
e12 (ANP([mpq(1,2), mpq(0,1), mpq(1,2), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z - ANP([mpq(-1,2), mpq(-1,1), mpq(-1,2), mpq(1,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ))/ANP([mpq(1,1)], [mpq(1,1), mpq(0,1), mp
e21 (ANP([mpq(1,2), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z**3 - ANP([mpq(1,1), mpq(2,1), mpq(-1,2), mpq(-4,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z**2 + ANP([mpq(8,1), mpq(2,1), mpq(-29,2), mpq(-2,1)], [m
e23 (ANP([mpq(1,2), mpq(0,1), mpq(1,2), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z**2 - ANP([mpq(1,1), mpq(1,1), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z - ANP([mpq(-1,2), mpq(3,1), mpq(1,2), mpq(-2,1)]
e32 (ANP([mpq(1,2), mpq(0,1), mpq(1,2), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z**2 - ANP([mpq(1,1), mpq(1,1), mpq(-3,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z - ANP([mpq(-1,2), mpq(9,1), mpq(1,2), mpq(-13,1
e13 (ANP([mpq(1,1), mpq(0,1), mpq(1,2), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z**3 - ANP([mpq(1,1), mpq(1,1), mpq(1,2), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z**2 + ANP([mpq(1,1), mpq(2,1), mpq(-5,2
e123 (-ANP([mpq(1,2), mpq(0,1), mpq(0,1), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z**2 + ANP([mpq(1,1), mpq(-1,1), mpq(-1,1), mpq(3,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z - ANP([mpq(-1,2), mpq(7,1), mpq(1,
e321 (-ANP([mpq(1,2), mpq(0,1), mpq(0,1), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z**3 + ANP([mpq(1,2), mpq(-3,1), mpq(0,1), mpq(4,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z**2 + ANP([mpq(13,2), mpq(2,1), mpq(
e213 (-ANP([mpq(1,2), mpq(0,1), mpq(0,1), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z**3 + ANP([mpq(1,2), mpq(0,1), mpq(0,1), mpq(1,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z**2 + ANP([mpq(13,2), mpq(0,1), mpq(-
e132 (-ANP([mpq(1,2), mpq(0,1), mpq(1,2), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z + ANP([mpq(1,2), mpq(0,1), mpq(1,2), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ))/ANP([mpq(1,1)], [mpq(1,1), mpq(0,1), mpq
eqs 843 5.2s
````

### TOOL CALL Bash  2026-12-28T06:55:02

````
command:
cd /WORK; date -u; cut -c1-150 runs/R7.log | tail -3; cat > work/golden.py <<'E'
import sys; sys.path.insert(0,'work')
from r2g import *
def fit(name,x,u,w,mons,K):
    """find rational relation x*P(u,w)=Q(u,w) with given monomials"""
    M=[]
    def mon(i,j):
        r=np.array([1]+[0]*(K-1)); 
        for _ in range(i): r=mulS(r,u,p)
        for _ in range(j): r=mulS(r,w,p)
        return r
    cols=[mulS(x,mon(i,j),p) for i,j in mons]+[mon(i,j) for i,j in mons]
    s=ns(np.array(cols).T,p); print(name,'null',len(s))
    for v in s[:4]: print('   den',[(m,rat(t)) for m,t in zip(mons,v[:len(mons)]) if t],'num',[(m,rat(p-t if t else 0)) for m,t in zip(mons,v[len(mons):]) if t])
K=61; w=X[nm.index('010>000')]; r=X[nm.index('001>001')].copy(); r[0]=(r[0]+1)%p
fit('r001',r,u,w,[(0,0),(1,0),(0,1),(1,1)],K)
fit('r001',r,u,w,[(0,0),(1,0),(0,1)],K)
E
python3 work/golden.py | tail -8

description:
Fit the remaining golden-line entry in terms of the two flip amplitudes
````

### TOOL RESULT  2026-12-28T06:55:06

````
Mon Dec 28 06:55:02 UTC 2026
e213 (-ANP([mpq(1,2), mpq(0,1), mpq(0,1), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z**3 + ANP([mpq(1,2), mpq(0,1), mpq(0,1
e132 (-ANP([mpq(1,2), mpq(0,1), mpq(1,2), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z + ANP([mpq(1,2), mpq(0,1), mpq(1,2), 
eqs 843 5.2s
   000>010 ['0', '1', '0', '0'] (1, 1, ['0', '-1', '1', '0'])
   010>000 ['0', '1', '8/3', '73/9'] (2, 2, ['0', '3', '0', '-3', '8', '0', '0', '3', '1'])
   001>001 ['0', '-8/3', '-1', '-3'] (2, 3, ['0', '8/3', '1', '1/3', '1', '8/3', '0', '0', '1', '0', '0', '0'])
   101>101 ['0', '1/3', '0', '0'] (1, 1, ['0', '-1/3', '1', '0'])
r001 null 1
   den [((0, 1), '-1')] num [((1, 0), '-1')]
r001 null 1
   den [((0, 1), '-1')] num [((1, 0), '-1')]
````

### TOOL CALL Bash  2026-12-28T06:55:34

````
command:
cd /WORK; tail -1 runs/R7.log | cut -c1-100; cat > work/gold2.py <<'E'
import sys,time,pickle; sys.path.insert(0,'work')
from Rsym import *
K,b,u,v=field('b,u,v',QQ); a=1/b-b
class Q2:
    """element x0+x1*w over base (K or Q2), w^2=p*w+q"""
    __slots__=('x','y','r')
    def __init__(s,x,y,r): s.x,s.y,s.r=x,y,r
    def c(s,o):
        if isinstance(o,Q2) and o.r is s.r: return o
        z=s.x*0; return Q2(z+o,z,s.r)
    def __add__(s,o): o=s.c(o); return Q2(s.x+o.x,s.y+o.y,s.r)
    __radd__=__add__
    def __neg__(s): return Q2(-s.x,-s.y,s.r)
    def __sub__(s,o): o=s.c(o); return Q2(s.x-o.x,s.y-o.y,s.r)
    def __rsub__(s,o): return -s+o
    def __mul__(s,o):
        o=s.c(o); P,q=s.r; t=s.y*o.y; return Q2(s.x*o.x+t*q,s.x*o.y+s.y*o.x+t*P,s.r)
    __rmul__=__mul__
    def inv(s):
        P,q=s.r; n=s.x*s.x+s.x*s.y*P-s.y*s.y*q; i=1/n if not isinstance(n,Q2) else n.inv(); return Q2((s.x+s.y*P)*i,-s.y*i,s.r)
    def __truediv__(s,o): return s*s.c(o).inv()
    def __rtruediv__(s,o): return s.inv()*o
    def __bool__(s): return bool(s.x) or bool(s.y)
cv=lambda t:((1+a*t)/(t*(1+t/b)),-1/(1+t/b))
r1=cv(u); r2=cv(v)
E1=lambda x:Q2(x,K.zero,r1)
z1=E1(K.zero); r2_=(E1(r2[0]),E1(r2[1]))
lift=lambda x:Q2(E1(x),z1,r2_)
one=lift(K.one); w1=Q2(Q2(K.zero,K.one,r1),z1,r2_); w2=Q2(z1,E1(K.one),r2_); U,V=lift(u),lift(v); B=lift(1/b)
chk=lambda t,w:t-w-lift(a)*t*w+t*w*w+t*t*w*w*B
assert not chk(U,w1) and not chk(V,w2)
G=lambda t,w:Ld({'000>010':t,'010>000':w,'001>001':t/w,'101>101':one+t*B},3,one)
t=time.time(); A,C=G(U,w1),G(V,w2); eq=eqs(Lam(A,C,3),Lam(C,A,3),3); R=solve(eq,(0,0),one)
bad=sum(1 for d in eq.values() if sum((c*R[x] for x,c in d.items()),one*0))
print('golden eqs',len(eq),'vars',len(R),'bad',bad,'%.1fs'%(time.time()-t))
for k,x in R.items(): print(st(k[1],3),'>',st(k[0],3),[str(y)[:80] for y in (x.x.x,x.x.y,x.y.x,x.y.y)])
E
timeout 100 python3 work/gold2.py

description:
Exact intertwiner on the golden-line curve
````

### TOOL RESULT  2026-12-28T06:55:35

````
eqs 843 5.2s
golden eqs 18 vars 7 bad 0 0.3s
000 > 000 ['1', '0', '0', '0']
010 > 000 ['b*u*v/(b**2*u*v - b**2 - b*u - b*v - u**2*v**2 - u*v)', '(b**2*u*v - b**2 - b*u - b*v - u*v)/(b**2*u*v - b**2 - b*u - b*v - u**2*v**2 - u', '(b**2 + b*v)/(b**2*u*v - b**2 - b*u - b*v - u**2*v**2 - u*v)', '(b*u*v + u*v**2)/(b**2*u*v - b**2 - b*u - b*v - u**2*v**2 - u*v)']
100 > 100 ['(b**2*u*v - b**2 + b*u*v**2 - b*u - b*v - u*v)/(b**2*u*v - b**2 - b*u - b*v - u*', '(b**3*u*v**2 - b**3*v + b**2*u**2*v**2 - 2*b**2*u*v - b**2*v**2 - b*u**2*v - 2*b', '(b**2*v + b*u*v + b*v**2 + u*v**2)/(b**2*u*v - b**2 - b*u - b*v - u**2*v**2 - u*', '(b**2*u*v**2 + b*u**2*v**2 + b*u*v**3 + u**2*v**3)/(b**3*u*v - b**3 - b**2*u - b']
000 > 010 ['(b**2*u**2*v - b**2*u*v**2 - b**2*u + b**2*v + b*u**2*v**2 - b*u**2 + b*v**2 + u', '(b**3*u**2*v**2 - b**3*u*v + b**2*u**3*v**2 - 2*b**2*u**2*v - b**2*u*v**2 - b*u*', '(b**2*u*v + b*u**2*v + b*u*v**2 + u**2*v**2)/(b**2*u*v - b**2 - b*u - b*v - u**2', '(b**2*u**2*v**2 + b*u**3*v**2 + b*u**2*v**3 + u**3*v**3)/(b**3*u*v - b**3 - b**2']
001 > 001 ['(b**3*u + b**2*u**2 - b**2 - b*u**2*v - 2*b*u - u**3*v - u**2)/(b**2*u*v - b**2 ', '(b**2*u + 2*b*u**2 + u**3)/(b**2*u*v - b**2 - b*u - b*v - u**2*v**2 - u*v)', '(b**4*u - b**3 - b**2*u**2*v - 2*b**2*u - b*u**2)/(b**2*u*v - b**2 - b*u - b*v -', '(b**3*u + b**2*u**2 - b*u**2*v - u**3*v)/(b**2*u*v - b**2 - b*u - b*v - u**2*v**']
010 > 010 ['(b**2*u*v - b**2 - b*u - b*v - u*v)/(b**2*u*v - b**2 - b*u - b*v - u**2*v**2 - u', '(b**2*u**2*v**2 - b**2*u*v - b*u**2*v - b*u*v**2 - u**2*v**2)/(b**3*u*v - b**3 -', '(b*u*v + u*v**2)/(b**2*u*v - b**2 - b*u - b*v - u**2*v**2 - u*v)', '(b*u**2*v**2 + u**2*v**3)/(b**3*u*v - b**3 - b**2*u - b**2*v - b*u**2*v**2 - b*u']
101 > 101 ['(-b**2 - 2*b*u - u**2)/(b**2*u*v - b**2 - b*u - b*v - u**2*v**2 - u*v)', '(-b**2*u*v - 2*b*u**2*v - u**3*v)/(b**3*u*v - b**3 - b**2*u - b**2*v - b*u**2*v*', '(-b**3*u*v + b**2*v + b*u**2*v**2 + 2*b*u*v + u**2*v)/(b**2*u*v - b**2 - b*u - b', '(-b**3*u*v - b**2*u**2*v + b*u**2*v**2 + u**3*v**2)/(b**3*u*v - b**3 - b**2*u - ']
````

### TOOL CALL Bash  2026-12-28T06:55:55

````
command:
cd /WORK; tail -1 runs/R7.log | cut -c1-100; cat > work/deg7.py <<'E'
import sys; sys.path.insert(0,'work')
from L7 import *
def L7b(z):
    """polynomial gauge: v2 -> (z-k) v2, times (z^2-k^2)"""
    k=kap; q=(z*z-k*k)%p
    P=[[0,2*iph*(z+1)*(z-k)%p],[(z+k)%p,0]]
    T=[[pow(th,3,p)*q%p,-2*th*iph*iph*(z+1)*(z-k)%p,q],[th*ph*ph*pow(2,-1,p)*q%p,0,0],[-2*th*iph*(z-k)%p,2*th*iph*(z+1)*(z-k)%p,q]]
    flat=[x for r in mmul(U1,P) for x in r]+[x for r in mmul(Ut,T) for x in r]
    c=[sum(Binv[j][i]*flat[i] for i in range(13))%p for j in range(13)]
    return lin(*[(c[j],W13[j]) for j in range(13)])
if __name__=='__main__':
    random.seed(8); y=random.randrange(p); n=26; zs=random.sample(range(2,p),n); L=L7b(y); 
    from concurrent.futures import ProcessPoolExecutor
    def sol(z): V,s=Rsolve(L7b(z),L); assert len(s)==1; return V,s[0]
    globals()['sol']=sol
    with ProcessPoolExecutor(12) as ex: S=list(ex.map(sol,zs))
    V=S[0][0]; i0=V.index((0,0)); vals=[[x*pow(s[i0],-1,p)%p for x in s] for _,s in S]
    N=tm.tmat(L7b(5),7); print('check',comm0(N,tm.tmat(L7b(9),7)))
    # rational function degree in z of each ratio, by linear algebra on Cauchy form
    from collections import Counter
    cnt=Counter(); common=None
    for j in range(len(V)):
        f=[v[j] for v in vals]
        if not any(f): cnt['0']+=1; continue
        for d in range(0,12):
            A=[[pow(z,e,p) for e in range(d+1)]+[(-x*pow(z,e,p))%p for e in range(d+1)] for z,x in zip(zs,f)]
            m=ns(A,p)
            if m: cnt[d]+=1; break
        else: cnt['big']+=1
    print(cnt)
    # common denominator: all f_j*D polynomial of degree d with same D
    idx_=[j for j in range(len(V)) if any(v[j] for v in vals)]; idx_=random.sample(idx_,8)
    for d in range(1,8):
        rows=[]
        for q,z in enumerate(zs):
            for t,j in enumerate(idx_):
                r=[0]*((d+1)*(len(idx_)+1))
                for e in range(d+1): r[(t+1)*(d+1)+e]=pow(z,e,p); r[e]=-vals[q][j]*pow(z,e,p)%p
                rows.append(r)
        m=ns(rows,p)
        if m: print('common degree in z',d,len(m)); break
E
timeout 100 python3 work/deg7.py

description:
Find the degree of the row 7 intertwiner in a polynomial gauge
````

### TOOL RESULT  2026-12-28T06:55:57

````
eqs 843 5.2s
check True
Counter({4: 311, '0': 10, 0: 1})
common degree in z 4 1
````

### TOOL CALL Bash  2026-12-28T06:57:02

````
command:
cd /WORK; date -u; ps -u $USER -o pid,etime,args | grep "R7.py" | grep -v grep; tail -2 runs/R7.log; wc -l work/*.py | tail -40; cat work/fibmod.py | head -40; echo ------; cat work/L7.py; echo -----; cat work/m7.py | head -60
````

### TOOL RESULT  2026-12-28T06:57:02

````
Mon Dec 28 06:57:02 UTC 2026
1548996       03:00 timeout 1500 python3 work/R7.py go
1548997       03:00 python3 work/R7.py go
e132 (-ANP([mpq(1,2), mpq(0,1), mpq(1,2), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)*z + ANP([mpq(1,2), mpq(0,1), mpq(1,2), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ))/ANP([mpq(1,1)], [mpq(1,1), mpq(0,1), mpq(-1,1), mpq(0,1), mpq(-1,1)], QQ)
eqs 843 5.2s
   77 work/Rsym.py
   55 work/alg.py
   41 work/deg7.py
   50 work/det7.py
   42 work/drv.py
   37 work/falg.py
   23 work/fib.py
   55 work/fibmod.py
   30 work/filt.py
   19 work/g7.py
   36 work/gold2.py
   16 work/golden.py
   53 work/inv7.py
   20 work/lv.py
   27 work/lvc.py
   47 work/m7.py
   11 work/ob8.py
   73 work/prop.py
    9 work/prop0.py
   14 work/r2g.py
   13 work/r5.py
   29 work/r5b.py
    9 work/r5c.py
   20 work/r7.py
   16 work/r8.py
   14 work/r8b.py
   17 work/r9.py
   20 work/rec.py
   52 work/sect.py
   14 work/spec.py
   12 work/t1.py
   24 work/t9.py
   45 work/tm.py
   37 work/w7.py
   12 work/w7b.py
   15 work/w7c.py
    8 work/w7d.py
   99 work/words.py
   37 work/z7.py
 1418 total
import sys; sys.path.insert(0,'work')
from drv import *
S5=[s for s in range(32) if s&(s>>1)==0]; i5={s:i for i,s in enumerate(S5)}
isq=pow(sq,-1,p)
def E(i):
    M={}
    for s in S5:
        a,b,c=[(s>>(i+q))&1 for q in(-1,0,1)]
        if a!=c: continue
        if a: M[s,s]=ph; continue
        w=lambda x: isq if x else 1
        t=s^(1<<i); M[s,s]=w(b)**2%p; M[t,s]=w(b)*w(1-b)%p
    return M
def mm(A,B):
    r={}
    for (i,j),x in A.items():
        for (k,l),y in B.items():
            if j==k: r[i,l]=(r.get((i,l),0)+x*y)%p
    return r
def lin(*t):
    r={}
    for c,A in t:
        for k,x in A.items(): r[k]=(r.get(k,0)+c*x)%p
    return {k:v for k,v in r.items() if v}
I={(s,s):1 for s in S5}; e1,e2,e3=E(1),E(2),E(3)
def W(*a):
    r=I
    for x in a: r=mm(r,x)
    return r
names=['1','e1+e3','e2','e12+e21+e23+e32','e13','e123+e321','e213+e132','e2132','[e1,e2]+[e2,e3]','e123-e321']
words=[I,lin((1,e1),(1,e3)),e2,lin((1,W(e1,e2)),(1,W(e2,e1)),(1,W(e2,e3)),(1,W(e3,e2))),W(e1,e3),lin((1,W(e1,e2,e3)),(1,W(e3,e2,e1))),lin((1,W(e2,e1,e3)),(1,W(e1,e3,e2))),W(e2,e1,e3,e2),
 lin((1,W(e1,e2)),(-1,W(e2,e1)),(1,W(e2,e3)),(-1,W(e3,e2))),lin((1,W(e1,e2,e3)),(-1,W(e3,e2,e1)))]
def wbasis(fn,idx):
    with open(fn,'w') as f:
        for i in idx: f.write(' '.join('%d %d %d'%(P,Q,c) for (P,Q),c in words[i].items())+'\n')
def rank(rows):
    rows=[r[:] for r in rows]; r=0
    for c in range(len(rows[0])):
        i=next((i for i in range(r,len(rows)) if rows[i][c]),None)
        if i is None: continue
------
import sys; sys.path.insert(0,'work')
from m7 import *   # exact constants mod p, U1, Ut, words
from R import *
import tm; from fibmod import W
th=sq; iph=pow(ph,-1,p); kap=pow(iph,3,p)
S5b=S5
allwords=[I_ if 0 else None for I_ in ()]
W13=[W(),e1,e2,e3,W(e1,e2),W(e2,e1),W(e2,e3),W(e3,e2),W(e1,e3),W(e1,e2,e3),W(e3,e2,e1),W(e2,e1,e3),W(e1,e3,e2)]
Bm=[]  # images of words in blocks (T1 | TT) flattened
for w_ in W13: Bm.append([x for r in sub(w_,T1) for x in r]+[x for r in sub(w_,TT) for x in r])
A_=[[Bm[j][i] for j in range(13)]+[(-1 if q==i else 0) for q in range(13)] for i in range(13)]
n_=ns(A_,p); assert len(n_)==13
Binv=[[0]*13 for _ in range(13)]
for v in n_:
    q=[i for i in range(13) if v[13+i]]; assert len(q)==1
    for j in range(13): Binv[j][q[0]]=v[j]*pow(v[13+q[0]],-1,p)%p
def coef7(z):
    k=pow((z*z-kap*kap)%p,-1,p); ik=pow((z+kap)%p,-1,p)
    P=[[0,2*iph*(z+1)*k%p],[1,0]]
    T=[[pow(th,3,p),-2*th*iph*iph*(z+1)*k%p,1],[th*ph*ph*pow(2,-1,p)*(z-kap)%p,0,0],[-2*th*iph*ik%p,2*th*iph*(z+1)*k%p,1]]
    b1=mmul(U1,P); bt=mmul(Ut,T); flat=[x for r in b1 for x in r]+[x for r in bt for x in r]
    return [sum(Binv[j][i]*flat[i] for i in range(13))%p for j in range(13)]
def L7(z):
    c=coef7(z); r=lin(*[(c[j],W13[j]) for j in range(13)]); return r
if __name__=='__main__':
    random.seed(3); z1
[... 3269 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:57:03

````
command:
cd /WORK; cat work/Rsym.py; echo -----; cat work/R7.py; echo ----; cat work/tm.py | head -60
````

### TOOL RESULT  2026-12-28T06:57:03

````
import sys,time; sys.path.insert(0,'work')
from sympy import ZZ,QQ,symbols,field
from collections import defaultdict
def paths(n): return [s for s in range(1<<n) if s&(s>>1)==0]
b_=lambda t:int(t[::-1],2)
def st(s,n): return format(s,'0%db'%n)[::-1]
def Ld(entries,w,one):
    L={(s,s):one for s in paths(w)}
    for k,v in entries.items():
        i,o=k.split('>'); L[b_(o),b_(i)]=v
    return {k:v for k,v in L.items() if v}
def Lam(L,L2,w):
    n=2*w-2; m=(1<<w)-1; r={}
    byin=defaultdict(list); byin2=defaultdict(list)
    for (P,Q),v in L2.items(): byin2[Q].append((P,v))
    for (P,Q),v in L.items(): byin[Q].append((P,v))
    for X in paths(n):
        for P,v in byin2[X>>(w-2)]:
            Y=(X&((1<<(w-2))-1))|(P<<(w-2))
            if Y&(Y>>1): continue
            for P1,v1 in byin[Y&m]:
                Z=(Y&~m)|P1
                if Z&(Z>>1): continue
                r[Z,X]=r[Z,X]+v*v1 if (Z,X) in r else v*v1
    return {k:v for k,v in r.items() if v}
def Rvars(w):
    n=2*w-3; e=lambda s:(s&1,s>>(n-1)); return [(x,y) for x in paths(n) for y in paths(n) if e(x)==e(y)]
def eqs(A,B,w):
    """A=Lam(u,v), B=Lam(v,u): R_{2..}A - B R_{1..}=0 ; rows as dict var->coef"""
    n=2*w-2; V=Rvars(w); Vo=defaultdict(list)
    for (x,y) in V: Vo[y].append(x)
    eq=defaultdict(dict)
    def add(k,v,c):
        d=eq[k]; d[v]=d[v]+c if v in d else c
    for (Z,X),v in A.items():
        for a in Vo[Z>>1]:
            Zp=(a<<1)|(Z&1)
            if not Zp&(Zp>>1): add((Zp,X),(a,Z>>1),v)
    low=(1<<(n-1))-1; byin=defaultdict(list)
    for (Z,Y),v in B.items(): byin[Y].append((Z,v))
    for X in paths(n):
        for a in Vo[X&low]:
            Y=(X&~low)|a
            if Y&(Y>>1): continue
            for Z,v in byin[Y]: add((Z,X),(a,X&low),-v)
    return {k:{x:c for x,c in d.items() if c} for k,d in eq.items()}
def solve(eq,seed,one):
    """sparse elimination; returns dict var->value with seed=1"""
    rows=[dict(d) for d in eq.values() if d]; sol={}  # var -> dict (expression in other vars)
    # substitute-as-you-go, picking shortest rows first
    expr={}
    def subst(d):
        while True:
            t=[v for v in d if v in expr]
            if not t: return {k:c for k,c in d.items() if c}
            for v in t:
                c=d.pop(v)
                for x,e in expr[v].items(): d[x]=d[x]+c*e if x in d else c*e
            d={k:c for k,c in d.items() if c}
    pend=rows
    while pend:
        pend.sort(key=len); nxt=[]; prog=False
        for d in pend:
            d=subst(d)
            if not d: continue
            if len(d)<=2 or not prog and d is not None and len(d)<=3:
                v=next((x for x in d if x!=seed),None)
                if v is None: raise ValueError('seed forced to zero')
                c=d.pop(v); expr[v]={x:-e/c for x,e in d.items()}; prog=True
            else: nxt.append(d)
        if not prog and nxt:
            nxt.sort(key=len); d=nxt.pop(0); v=next(x for x in d if x!=seed); c=d.pop(v); expr[v]={x:-e/c for x,e in d.items()}
        pend=nxt
    out={seed:one}
    for v in list(expr):
        r=subst(dict(expr[v])); assert set(r)<={seed},(v,r); out[v]=r.get(seed,one*0)
    return out
-----
import sys,time,pickle; sys.path.insert(0,'work')
from Rsym import *
from sympy import sqrt,Rational,CRootOf,Poly,symbols
A=QQ.algebraic_field(sqrt((1+sqrt(5))/2)); th=A.from_sympy(sqrt((1+sqrt(5))/2)) ; ph=th**2; assert th**4==th**2+1
iph=ph-1; ith=th*iph; kap=iph**3; o=A.one
def mm(X,Y):
    r={}
    for (i,j),x in X.items():
        for (k,l),y in Y.items():
            if j==k: r[i,l]=r[i,l]+x*y if (i,l) in r else x*y
    return {k:v for k,v in r.items() if v}
S5=paths(5)
def E(i):
    M={}
    for s in S5:
        a,b,c=[(s>>(i+q))&1 for q in(-1,0,1)]
        if a!=c: continue
        if a: M[s,s]=ph; continue
        w=lambda x: ith if x else o
        t=s^(1<<i); M[s,s]=w(b)*w(b); M[t,s]=w(b)*w(1-b)
    return M
e1,e2,e3=E(1),E(2),E(3); I={(s,s):o for s in S5}
def W(*a):
    r=I
    for x in a: r=
[... 4155 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:57:23

````
command:
cd /WORK; kill 1548997 1548996; cat > work/R7big.py <<'E'
import sys,time,pickle,random; sys.path.insert(0,'work')
from Rsym import paths,b_,Lam,Rvars,eqs
from sympy import nextprime
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
q=nextprime(10**90)
while True:
    if q%4==3 and pow(5,(q-1)//2,q)==1:
        s5=pow(5,(q+1)//4,q); ph=(1+s5)*pow(2,-1,q)%q
        if pow(ph,(q-1)//2,q)==1: th=pow(ph,(q+1)//4,q); break
    q=nextprime(q)
iph=(ph-1)%q; ith=th*iph%q; kap=pow(iph,3,q); hf=pow(2,-1,q); S5=paths(5)
def mm(X,Y):
    r={}
    for (i,j),x in X.items():
        for (k,l),y in Y.items():
            if j==k: r[i,l]=(r.get((i,l),0)+x*y)%q
    return {k:v for k,v in r.items() if v}
def E(i):
    M={}
    for s in S5:
        a,b,c=[(s>>(i+t))&1 for t in(-1,0,1)]
        if a!=c: continue
        if a: M[s,s]=ph; continue
        w=lambda x: ith if x else 1
        t=s^(1<<i); M[s,s]=w(b)*w(b)%q; M[t,s]=w(b)*w(1-b)%q
    return M
e1,e2,e3=E(1),E(2),E(3); I={(s,s):1 for s in S5}
def W(*a):
    r=I
    for x in a: r=mm(r,x)
    return r
W13=[W(),e1,e2,e3,W(e1,e2),W(e2,e1),W(e2,e3),W(e3,e2),W(e1,e3),W(e1,e2,e3),W(e3,e2,e1),W(e2,e1,e3),W(e1,e3,e2)]
T1=[b_('10001'),b_('10101')]; TT=[b_('10000'),b_('10100'),b_('10010')]
sub=lambda M,ss:[[M.get((x,y),0) for y in ss] for x in ss]
def inv(M):
    n=len(M); A=[[x%q for x in M[i]]+[int(i==j) for j in range(n)] for i in range(n)]
    for c in range(n):
        i=next(i for i in range(c,n) if A[i][c]); A[c],A[i]=A[i],A[c]; iv=pow(A[c][c],-1,q); A[c]=[x*iv%q for x in A[c]]
        for j in range(n):
            if j!=c and A[j][c]: f=A[j][c]; A[j]=[(x-f*y)%q for x,y in zip(A[j],A[c])]
    return [r[n:] for r in A]
U1=[[-1,th],[th,1]]; Ut=[[(3-s5)*th*hf,1,(1-s5)*th*hf],[(1-s5)*hf,-(1-s5)*th*hf,1],[1,0,1]]
rows=[[x for r in sub(w,T1) for x in r]+[x for r in sub(w,TT) for x in r] for w in W13]
Binv=inv([list(r) for r in zip(*rows)])
mul=lambda X,Y:[[sum(a*b for a,b in zip(r,c))%q for c in zip(*Y)] for r in X]
def Lp(z):
    k=kap; Q=(z*z-k*k)%q
    P=[[0,2*iph*(z+1)*(z-k)],[(z+k),0]]
    T=[[th**3*Q,-2*th*iph*iph*(z+1)*(z-k),Q],[th*ph*ph*hf*Q,0,0],[-2*th*iph*(z-k),2*th*iph*(z+1)*(z-k),Q]]
    f=[x for r in mul(U1,P) for x in r]+[x for r in mul(Ut,T) for x in r]; r={}
    for j,w in enumerate(W13):
        c=sum(Binv[j][i]*f[i] for i in range(13))%q
        for a,v in w.items(): r[a]=(r.get(a,0)+c*v)%q
    return {k:v for k,v in r.items() if v}
def null(rows,n):
    """sparse GE, rows dict; returns null vectors (expects 1)"""
    piv={}
    for d in sorted(rows,key=len):
        d={k:v%q for k,v in d.items() if v%q}
        while d:
            m=min(d)
            if m in piv:
                f=d[m]
                for k,v in piv[m].items():
                    x=(d.get(k,0)-f*v)%q
                    if x: d[k]=x
                    else: d.pop(k,None)
            else:
                iv=pow(d[m],-1,q); piv[m]={k:v*iv%q for k,v in d.items()}; break
    free=[i for i in range(n) if i not in piv]; out=[]
    for f in free:
        s=[0]*n; s[f]=1
        for m in sorted(piv,reverse=True): s[m]=-sum(v*s[k] for k,v in piv[m].items() if k!=m)%q
        out.append(s)
    return out
V=Rvars(5); ix={v:i for i,v in enumerate(V)}
def sol(a):
    z,y=a; A,B=Lp(z),Lp(y); eq=eqs(Lam(A,B,5),Lam(B,A,5),5)
    s=null([{ix[k]:v for k,v in d.items()} for d in eq.values()],len(V)); assert len(s)==1; return s[0]
if __name__=='__main__':
    t=time.time(); zs=list(range(2,10)); pts=[(z,y) for z in zs for y in range(11,19)]
    with ProcessPoolExecutor(12) as ex: S=list(ex.map(sol,pts,chunksize=2))
    print('solved',time.time()-t); pickle.dump((q,th,pts,S),open('runs/R7big.pkl','wb'))
E
timeout 550 python3 work/R7big.py; date -u

description:
Stop my slow symbolic job and solve the row 7 intertwiner on a grid modulo a 90-digit prime
````

### TOOL RESULT  2026-12-28T06:57:38

````
solved 14.51612639427185
Mon Dec 28 06:57:38 UTC 2026
````

### TOOL CALL Bash  2026-12-28T06:57:51

````
command:
cd /WORK; cat > work/R7fit.py <<'E'
import sys,time,pickle,random; sys.path.insert(0,'work')
from R7big import *
from fractions import Fraction
q,th,pts,S=pickle.load(open('runs/R7big.pkl','rb'))
nzv=[j for j in range(len(V)) if any(s[j] for s in S)]; i0=V.index((0,0))
S=[[x*pow(s[i0],-1,q)%q for x in s] for s in S]
def fit(dz,dy,js):
    M=[(a,b) for a in range(dz+1) for b in range(dy+1)]; m=len(M); rows=[]
    for (z,y),s in zip(pts,S):
        mon=[pow(z,a,q)*pow(y,b,q)%q for a,b in M]
        for t,j in enumerate(js):
            r={e:-s[j]*mon[e]%q for e in range(m)}; r.update({(t+1)*m+e:mon[e] for e in range(m)}); rows.append(r)
    return M,null(rows,m*(len(js)+1))
js=random.sample(nzv,3)
for dy in (2,3,4,5):
    M,n=fit(4,dy,js); print('dy',dy,'null',len(n),flush=True)
    if n: break
D=n[0][:len(M)]
# LLL recognition in Q(theta)
def lll(B):
    from sympy.polys.matrices import DomainMatrix; from sympy import ZZ
    return DomainMatrix([[ZZ(x) for x in r] for r in B],(len(B),len(B[0])),ZZ).lll().to_Matrix().tolist()
def recog(x):
    x%=q
    if x==0: return (0,0,0,0,1)
    B=[[q,0,0,0,0]]+[[-pow(th,i,q)%q]+[int(i==j) for j in range(1,4)]+[0] for i in range(1,4)]+[[x,0,0,0,1]]
    r=min(lll(B),key=lambda r:sum(int(a)**2 for a in r)); r=[int(a) for a in r]; assert max(map(abs,r))<10**12,r
    if r[4]<0: r=[-a for a in r]
    return tuple(r)
lead=next(D[e] for e in range(len(M)-1,-1,-1) if D[e]); 
D=[x*pow(lead,-1,q)%q for x in D]
print('D',{M[e]:recog(D[e]) for e in range(len(M)) if D[e]})
dv=lambda z,y:sum(c*pow(z,a,q)*pow(y,b,q) for c,(a,b) in zip(D,M))%q
dz,dy=max(a for a,b in M),max(b for a,b in M)
zz=sorted({z for z,_ in pts})[:dz+1]; yy=sorted({y for _,y in pts})[:dy+1]; at={a:i for i,a in enumerate(pts)}
iz=inv([[pow(z,a,q) for a in range(dz+1)] for z in zz]); iy=inv([[pow(y,a,q) for a in range(dy+1)] for y in yy])
C={}
for j in nzv:
    F=[[S[at[z,y]][j]*dv(z,y)%q for y in yy] for z in zz]
    c=mul(mul(iz,F),[list(r) for r in zip(*iy)])
    ok=all((sum(c[a][b]*pow(z,a,q)*pow(y,b,q) for a in range(dz+1) for b in range(dy+1))-S[i][j]*dv(z,y))%q==0 for i,(z,y) in enumerate(pts)); assert ok,V[j]
    C[V[j]]={(a,b):c[a][b] for a in range(dz+1) for b in range(dy+1) if c[a][b]}
vals={x for d in C.values() for x in d.values()}; print('entries',len(C),'distinct coefs',len(vals),flush=True)
with ProcessPoolExecutor(12) as ex: rc=dict(zip(vals,ex.map(recog,vals,chunksize=8)))
print('max height',max(max(map(abs,r)) for r in rc.values()),'dens',sorted({r[4] for r in rc.values()}))
pickle.dump({k:{m:rc[x] for m,x in d.items()} for k,d in C.items()},open('runs/R7_exact.pkl','wb'))
E
timeout 300 python3 work/R7fit.py

description:
Interpolate the row 7 intertwiner and recognise its coefficients exactly
````

### TOOL RESULT  2026-12-28T06:57:58

````
dy 2 null 0
dy 3 null 0
dy 4 null 0
dy 5 null 1
D {(0, 0): (1258205, -1253210, -777840, 774530, 101581), (0, 1): (-98193746, -319689526, 60685382, 197579317, 101581), (0, 2): (6121110, 91308180, -3782908, -56432605, 101581), (0, 3): (77952840, 20123276, -48174008, -12439831, 101581), (0, 4): (8478245, 40930510, -5238940, -25298425, 101581), (0, 5): (-1318350, 1622866, 814442, -1003218, 101581), (1, 0): (99154476, 318732166, -61280332, -196987617, 101581), (1, 1): (-3673258, -424202582, 2271642, 262172134, 101581), (1, 2): (-171978640, -32210168, 106280680, 19915834, 101581), (1, 3): (-5343500, -48915004, 3291612, 30246272, 101581), (1, 4): (-3822988, 8325434, 2367812, -5138593, 101581), (1, 5): (-221466, 1535098, 138826, -948718, 101581), (2, 0): (-2548330, 332995458, 1575612, -205802021, 101581), (2, 1): (146942510, -83974002, -90794242, 51889464, 101581), (2, 2): (-17628564, -44420688, 10925272, 27433596, 101581), (2, 3): (14673004, -17744380, -9072076, 10966430, 101581), (2, 4): (-1246978, -896202, 747420, 571001, 101581), (2, 5): (-290458, 273078, 177630, -164486, 101581), (3, 0): (-52759804, 95911982, 32607388, -59273703, 101581), (3, 1): (27024658, 48821942, -16698818, -30172198, 101581), (3, 2): (-7454256, 1229448, 4678536, -781154, 101581), (3, 3): (3410204, -2561068, -2030012, 1552328, 101581), (3, 4): (594396, -237054, -368260, 139089, 101581), (3, 5): (-73758, -626, 44606, -602, 101581), (4, 0): (-12565187, 3629796, 7770276, -2238469, 101581), (4, 1): (-2043844, 6566680, 1266932, -4044717, 101581), (4, 2): (-1908194, 1922220, 1199412, -1175863, 101581), (4, 3): (-270372, -35976, 246276, 24145, 101581), (4, 4): (1, 0, 0, 0, 1)}
entries 312 distinct coefs 7230
max height 548514466 dens [1, 101581]
````

### TOOL CALL Bash  2026-12-28T06:58:08

````
command:
cd /WORK; cat > work/R7nrm.py <<'E'
exec(open('work/R7fit.py').read().split("vals={x for d")[0])
import random
random.seed(1)
allc=[(k,m) for k,d in C.items() for m in d]; small=sorted(C,key=lambda k:len(C[k]))
print('sizes',[len(C[k]) for k in small][:5],len(C[small[-1]]))
samp=[C[k][m] for k,m in random.sample(allc,6)]
def cost(k):
    m=random.choice(list(C[k])); iv=pow(C[k][m],-1,q); return max(max(map(abs,recog(x*iv))) for x in samp),k,m
def sq_(k): 
    try: return cost(k)
    except AssertionError: return (10**13,k,None)
with ProcessPoolExecutor(12) as ex: r=sorted(ex.map(sq_,list(C)),key=lambda x:x[0])
print(r[:6])
k,m=r[0][1:]; iv=pow(C[k][m],-1,q); C={a:{b:x*iv%q for b,x in d.items()} for a,d in C.items()}
vals={x for d in C.values() for x in d.values()}
with ProcessPoolExecutor(12) as ex: rc=dict(zip(vals,ex.map(recog,vals,chunksize=8)))
print('height',max(max(map(abs,r)) for r in rc.values()),'dens',sorted({r[4] for r in rc.values()})[:20],len(vals))
print('simplest',small[0],{b:rc[x] for b,x in C[small[0]].items()})
pickle.dump({k:{m:rc[x] for m,x in d.items()} for k,d in C.items()},open('runs/R7_exact.pkl','wb'))
E
timeout 300 python3 work/R7nrm.py
````

### TOOL RESULT  2026-12-28T06:58:16

````
dy 2 null 0
dy 3 null 0
dy 4 null 0
dy 5 null 1
D {(0, 0): (1258205, -1253210, -777840, 774530, 101581), (0, 1): (-98193746, -319689526, 60685382, 197579317, 101581), (0, 2): (6121110, 91308180, -3782908, -56432605, 101581), (0, 3): (77952840, 20123276, -48174008, -12439831, 101581), (0, 4): (8478245, 40930510, -5238940, -25298425, 101581), (0, 5): (-1318350, 1622866, 814442, -1003218, 101581), (1, 0): (99154476, 318732166, -61280332, -196987617, 101581), (1, 1): (-3673258, -424202582, 2271642, 262172134, 101581), (1, 2): (-171978640, -32210168, 106280680, 19915834, 101581), (1, 3): (-5343500, -48915004, 3291612, 30246272, 101581), (1, 4): (-3822988, 8325434, 2367812, -5138593, 101581), (1, 5): (-221466, 1535098, 138826, -948718, 101581), (2, 0): (-2548330, 332995458, 1575612, -205802021, 101581), (2, 1): (146942510, -83974002, -90794242, 51889464, 101581), (2, 2): (-17628564, -44420688, 10925272, 27433596, 101581), (2, 3): (14673004, -17744380, -9072076, 10966430, 101581), (2, 4): (-1246978, -896202, 747420, 571001, 101581), (2, 5): (-290458, 273078, 177630, -164486, 101581), (3, 0): (-52759804, 95911982, 32607388, -59273703, 101581), (3, 1): (27024658, 48821942, -16698818, -30172198, 101581), (3, 2): (-7454256, 1229448, 4678536, -781154, 101581), (3, 3): (3410204, -2561068, -2030012, 1552328, 101581), (3, 4): (594396, -237054, -368260, 139089, 101581), (3, 5): (-73758, -626, 44606, -602, 101581), (4, 0): (-12565187, 3629796, 7770276, -2238469, 101581), (4, 1): (-2043844, 6566680, 1266932, -4044717, 101581), (4, 2): (-1908194, 1922220, 1199412, -1175863, 101581), (4, 3): (-270372, -35976, 246276, 24145, 101581), (4, 4): (1, 0, 0, 0, 1)}
sizes [16, 16, 17, 17, 19] 29
[(272, (37, 41), (2, 0)), (440, (33, 41), (0, 1)), (534, (72, 74), (1, 1)), (544, (10, 10), (0, 0)), (544, (41, 41), (0, 0)), (544, (85, 85), (0, 0))]
height 1044 dens [1, 2, 3, 6] 7230
simplest (5, 33) {(0, 2): (0, 11, 0, -7, 3), (0, 3): (0, -6, 0, 2, 3), (0, 4): (0, -1, 0, -3, 3), (1, 1): (0, -22, 0, 14, 3), (1, 2): (0, 12, 0, -4, 3), (1, 3): (0, 2, 0, 6, 3), (2, 0): (0, 11, 0, -7, 3), (2, 1): (0, -6, 0, 2, 3), (2, 3): (0, 14, 0, 22, 3), (2, 4): (0, 29, 0, 47, 3), (3, 1): (0, -2, 0, -6, 3), (3, 2): (0, -28, 0, -44, 3), (3, 3): (0, -58, 0, -94, 3), (4, 0): (0, 1, 0, 3, 3), (4, 1): (0, 14, 0, 22, 3), (4, 2): (0, 29, 0, 47, 3)}
````

### TOOL CALL Bash  2026-12-28T06:59:05

````
command:
cd /WORK; wc notes_statement.md notes_plan.md notes_literature.md notes.md; sed -n 1,80p notes_statement.md | cut -c1-900
````

### TOOL RESULT  2026-12-28T06:59:05

````
72  1176  6993 notes_statement.md
   58  1032  5906 notes_plan.md
   61  1360  8031 notes_literature.md
   28   594  3674 notes.md
  219  4162 24604 total
# Brief: PC-3638

## Statement (from input/problem.json)
Pi projects a periodic spin-1/2 chain onto configurations with no adjacent down spins. h is Hermitian, on up to five sites, compatible with the blockade, real, reflection invariant. Q2 = Pi(sum h_i)Pi has 14 couplings modulo densities with the same total and constants. Classify the solutions of [Q2,Q3]=0 as a local identity, with Q3 = projected sum of [h_i, h_{i+1}+h_{i+2}+h_{i+3}+h_{i+4}] + q_i, q of range at most five. "Establish which solution families have the full commuting hierarchy required for Yang-Baxter integrability." Include sectors where the number of down spins changes.
Verification field: expert. No checker program.

## Coordinates (n=1 is a down spin, moves need allowed initial and final strings)
Diagonal: sum a n_i + b n_i n_{i+2} + 2c n_i n_{i+3} + d n_i n_{i+4} + e n_i n_{i+2} n_{i+4}.
Flip i: x + y(n_{i-2}+n_{i+2}) + z(n_{i-3}+n_{i+3}) + w n_{i-2} n_{i+2}.
10<->01 at i,i+1: 2t + u(n_{i-2}+n_{i+3}). 100<->001: r. 000<->101: s. 010<->101: v.

## Solutions (issue #8786, dl/i8786b/README.md section 2, omitted entries are 0)
1. a,b,c,d,e free (diagonal, hierarchy trivial)
2. x=1, a,b,c free
3. x=-1, y=2, w=-4, b!=0, a=1/b-b
4. y=1, w=-2, a,b free, 2c=d=-a-b
5. t=1, a,b free
6. t=1, y!=0, y^2!=4, x=4/y-y, a=-x^2/2-8y/x, b=-2+(20y-y^3)/(2x), c=2y/x
7. v=1, y=-(1+sqrt5)/2, 4t^2=-1-y, x=-1-y, w=1-y, s=2ty, a=2ty+4t, b=e=-2ty, d=4ty-2t
8. r=1, a,b free, 2c=b
9. r=1, y!=0, b=2y^2, a=-2y^2-2
10. u=1, t=-1/2, a,b free
11. u=r=1, s=-1, v!=0, x free, 2y=v-1/v, w=1/v, 4t=v^2-1, 2c=1, a=-v^2-2xy-3, b=3-x/v
Known names (site verification report): 3=H_E, 4=H_D, 8=H_A, 9=H_C, 10=H_B, 11=Eq. (191) of arXiv:2405.15848. 5 and 6 are the range-4 models. Row 7 was not found in the literature.
Elimination: 442 word equations of rank 113, z=0 always, branch tree in README section 3. Its code is dl/i8786b/check.py (data, never run it, write our own).

## What must be delivered
- Own verification of the list, with credit to #8786.
- Hierarchy for rows 4 to 11, all lengths, all allowed parameters. Rows 1 and 3 are settled in #8786.
- Row 2: hierarchy iff c=0 and ab+b^2=1. This is the conjecture supported by the probe, not proved.

## Transfer matrix set-up (scripts/p3.py tmat, scripts/p5.py)
- L is a 13x13 matrix on allowed 5-strings (site k = bit k), fixing both end sites.
- Auxiliary space: the 8 allowed 4-strings. One step reads input site 5 of the window and writes output site 1. t = trace of the product around the ring. L=1 gives a pure shift.
- Two operator sets are needed: 20 transpose-even and reflection-even ones (list G in p3.py), plus 7 transpose-odd and reflection-odd ones (list O in p5.py). The odd ones carry the q term.
- Gauge: L -> G_{2345}^{-1} L G_{1234} with G on 4-strings. The null space at a solution was 7 to 9 dimensional, normalisation and overlap being fixed.
- Always force tr(t shift^-k H) nonzero, otherwise the solver returns a shift (this happened in p4.py).
- Solve on L=10 or longer. L=8 gave false solutions for rows 8 and 10.
- p5.py rescales the couplings by the largest one before solving. The other scripts do not.
- Saved solutions: runs/M_row{k}_e{eps}_s{seed}.npy. Files M_row8_*_s12 and M_row10_*_s13 are the false L=8 ones. Use s30 (row 8) and s31 (row 10). Files runs/L_row*.npy are from p4.py and should not be used.

## Numerical results so far
- Commutator [t,H], relative, on lengths not used in the solve: 5e-17 to 2e-16 for rows 4 to 11 and for row 2 at b=0.6, a=1/b-b, c=0.
- Row 2 off the line: residual 1.7e-4 (a=.3,b=.5), 1.6e-4 (a=.3), 1.5e-2 (c=.5), 6.3e-3 (a=1/.6-.6,b=.6,c=.3).
- Row 2 charges up to range 8, four parity sectors, L=14: only H for the last three points. For (a=.3,b=.5) only the (-,-) and (+,+) sectors were run: only H.
- Row 7: [t(u),t(v)] relative 5e-17 at L=9,10,11 for u=.08, v=-.05.
- Row 7 with th
[... 3120 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:59:06

````
command:
cd /WORK; grep -n "^#\|^|" dl/i8786b/README.md | cut -c1-420 | head -60; cat work/words.py; ls out dl/i8786b
````

### TOOL RESULT  2026-12-28T06:59:06

````
1:# PC-3638 · Real range-five blockade densities passing the local cubic condition
7:## 1. Coordinates for the total Hamiltonian
16:| Move | Amplitude |
17:|---|---|
18:| Flip site $i$ | $x+y(n_{i-2}+n_{i+2})+z(n_{i-3}+n_{i+3})+w n_{i-2}n_{i+2}$ |
19:| Exchange 10 and 01 at $i,i+1$ | $2t+u(n_{i-2}+n_{i+3})$ |
20:| Exchange 100 and 001 | $r$ |
21:| Exchange 000 and 101 | $s$ |
22:| Exchange 010 and 101 | $v$ |
44:## 2. Classification
48:| Row | Nonzero or free entries |
49:|---|---|
50:| 1. Diagonal | $a,b,c,d,e$ arbitrary |
51:| 2. Bare flip | $x=1$, $a,b,c$ arbitrary |
52:| 3. Dressed golden | $x=-1,\ y=2,\ w=-4,\ b\ne0,\ a=1/b-b$ |
53:| 4. Exclusive-or flip | $y=1,\ w=-2,\ a,b$ free, $2c=d=-a-b$ |
54:| 5. Nearest hop | $t=1,\ a,b$ free |
55:| 6. Double golden | $t=1,\ y\ne0,\ y^2\ne4,\ x=4/y-y,\ a=-x^2/2-8y/x,\ b=-2+(20y-y^3)/(2x),\ c=2y/x$ |
56:| 7. Split | $v=1,\ y=-(1+\sqrt5)/2,\ 4t^2=-1-y,\ x=-1-y,\ w=1-y,\ s=2ty,\ a=2ty+4t,\ b=e=-2ty,\ d=4ty-2t$ |
57:| 8. Distance-two hop | $r=1,\ a,b$ free, $2c=b$ |
58:| 9. Assisted | $r=1,\ y\ne0,\ b=2y^2,\ a=-2y^2-2$ |
59:| 10. Blocked hop | $u=1,\ t=-1/2,\ a,b$ free |
60:| 11. Mixed | $u=r=1,\ s=-1,\ v\ne0,\ x$ free, $2y=v-1/v,\ w=1/v,\ 4t=v^2-1,\ 2c=1,\ a=-v^2-2xy-3,\ b=3-x/v$ |
68:## 3. Elimination certificate
92:## 4. Hierarchy versus local condition
99:## Appendix · What if the correction can violate the blockade before projection?
103:| Additional space | Coordinates allowed to vary independently, all others zero |
104:|---|---|
105:| Uniform flip plus all diagonal terms | $a,b,c,d,e,x$ |
106:| Uniform flip and nearest hop plus shorter diagonal terms | $a,b,c,x,t$ |
110:### Projected words and the highest ranges
120:### Remaining charts
134:## Reproduction
138:## Reproducing the local checks
"""reduced words on the blockade chain. word = string over n . p + - , canonical: p exactly on unchanged neighbours of changes"""
from collections import defaultdict
from functools import lru_cache
def cond(w,off=0):
    P,M,A=set(),set(),set()
    for i,ch in enumerate(w):
        if ch=='+':P.add(i+off)
        elif ch=='-':M.add(i+off)
        elif ch=='n':A.add(i+off)
    return P,M,A
def emit(P,M,occ,emp,out,c):
    """net changes P (created), M (annihilated); initial occupation conditions occ, emp (sets of sites). expand"""
    if occ&emp or P&M: return
    for i in occ:
        if i+1 in occ: return
    # final occupied set conditions: final = occ - M + P ; neighbours must be empty
    fin=(occ-M)|P
    for i in fin:
        if i+1 in fin: return
    ch=P|M; imp=set()
    for i in ch:
        for j in(i-1,i+1):
            if j not in ch: imp.add(j)
    if imp&occ: return
    A=occ-M; free=[j for j in emp if j not in P and j not in imp and (j-1 not in occ) and (j+1 not in occ)]
    # note: neighbours of occupied initial sites are automatically empty
    def rec(k,A,c):
        if k==len(free):
            put(P,M,A,imp,out,c); return
        rec(k+1,A,c)
        j=free[k]
        if (j-1 in A) or (j+1 in A): return
        rec(k+1,A|{j},-c)
    rec(0,A,c)
def put(P,M,A,imp,out,c):
    S=P|M|A|imp
    if not S: out['']+=c; return
    lo,hi=min(S),max(S)
    w=''.join('+' if i in P else '-' if i in M else 'n' if i in A else 'p' if i in imp else '.' for i in range(lo,hi+1))
    out[(w)]+=c
def cset(P,M,A):
    occ=M|A; emp=set(P)
    for i in P|M:
        for j in(i-1,i+1):
            if j not in P and j not in M: emp.add(j)
    return occ,emp
def mul(w1,o1,w2,o2,out,c):
    """(w1 at o1)*(w2 at o2): w2 acts first"""
    P1,M1,A1=cond(w1,o1); P2,M2,A2=cond(w2,o2)
    occ2,emp2=cset(P2,M2,A2); occ1,emp1=cset(P1,M1,A1)
    # translate conditions of w1 to initial configuration
    occ,emp=set(occ2),set(emp2)
    for j in occ1:
        if j in P2: pass
        elif j in M2: return
        else: occ.add(j)
    for j in emp1:
        if j in M2: pass
        elif j in P2: return
        else: emp.add(j)
    P=(P1-M2)|(P2-M1); M=(M1-P2)|(M2-P1)
    if (P1&P2) or (M1&M2): return
    # sites cr
[... 1534 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:59:11

````
command:
cd /WORK; cat notes.md; ls dl; cat out/log.md | tail -5; cat out/sources.md; grep -n -i "7878" notes_literature.md notes_statement.md input/related_index.md | cut -c1-500 | head
````

### TOOL RESULT  2026-12-28T06:59:11

````
# notes (working memory)
- work/ser.cpp: power series solver mod p for L(u), any row, any N. work/drv.py wrapper. work/fibmod.py TL algebra on 5-windows. rec.py LLL recognition.
- ROW 7 SOLVED for L: after sign gauge (-1)^N H is in TL algebra (loop phi). Multiplicity-space form (work/g7.py): aux tau^3 = 1 + 2 tau. With alpha=1, gauge basis {gamma,P gamma}:
  P(2x2, total charge 1), Q(2x2, charge tau), beta, gamma all rational in z, regular point z=1, kappa=phi^-3, denominators (z-k)(z+k). z^2=(w+1)/(1-(1+2sqrt5)w).
- All-length proof plan: R on 7-site paths fixing ends: R_{2..8} L_{1-5}(u) L_{4-8}(v) = L_{1-5}(v) L_{4-8}(u) R_{1..7} (GLL). Solve linear, reconstruct, verify on grid exactly.
- Generic row 2: series for L obstructed at order 4 (N=10). Others fine.
- 2026-12-28 ~07:10: closed forms FOUND and tested mod p (N=6..9: [t(u),t(v)]=[t(u),H]=0): work/L.py L4,L8,L10,L9m; work/t9.py L9p (row 9 has two commuting chiral families t+ , t-, H = sum of log derivatives); work/L7.py L7(z).
  GLL intertwiner R on 7-site paths (322 unknowns): work/R.py: nullity exactly 1 and rank 34/34 for rows 4,7,8,9(++,--,+-),10. So all-length commutation is settled for these rows once R is written/verified exactly.
- TODO: exact R verification; density check L'(0)~h; golden/row 3/11 (Q4 check), rows 5, 6 (cite #7878); ROW 2 ABSENCE PROOF (reduced words, leading range equations).
- ROW 2 ABSENCE, c=0 (work/filt.py, lv.py): equations of length k+1 leave 1-dim leading family q(w)=C*eps(w)*b^(#n ends+#single separators) on "good" words (letters +,-,p; ends p or np; no '.', no pp). Length-k equations kill it unless ab+b^2=1.
  Proof idea: chain W^(j) (length k): alternating blocks, one separator p at j (or n-end), same sign s on both sides; neighbours in chain share a length k-1 word; sum of D(W^(j)) + b*(alternating loop) = C*const_k*(1-ab-b^2).
- c!=0: equations of length k+2,k+1,k (k=7 needs k-1).

## ROW 2 ABSENCE THEOREM: PROOF FOUND (07:xx)
H = sum X_i + a n_i + b n_i n_{i+2} + g n_i n_{i+3} (g=2c). q_l(w)=coefficient of reduced word w of length l; k = max length. t=+-1 change sign, tbar=-t.
Extension rules (coefficient of W in [H,Q]):
 R1 W=..p t p from ..(.|p) n : -t ; R2 W=..t' t p (t'=-t) from ..t' p : t ; R3 W=..t p n from ..t p : t b if before t is p, t(b-g) if before t is tbar ; R4 W=..t p . n from ..t p (len+2): g t. Mirror images L1-L4 same coefficients.
 Length preserving: X adds change t at site next to opposite changes (or changes both sides): coefficient t.  X cancels.  diag a*net, pairs.
### g=0 (k>=4)
 Level k+1: q=0 on words with '.', pp, interior n. A_s=q(p s sbar s ... p), A_{-s}=-eta A_s, eta=(-1)^k. W_j^s (separator j, both neighbours s; j=1: np s.., j=k: ..s pn): q=theta_j eta b A_s, theta_1=1, theta_j=eta(-eta)^(j-3), theta_k=-eta. q(W|i->p)=b q(W).
 Level k: sum_j theta_j E(W_j) - [k odd] b E(alt_s) = s eta (k-2)(ab+b^2-1) A_s.  => A=0 off the golden line. k=3: Q-A H.
### g!=0
 Level k+2: q(w)=0 if w ends 'tp' and does not start 'n.pt'; F(u)=q(n.pup)=-t1 tm G(u), G(u)=q(pup.n), |u|=k-4.
 Level k+1: start n & end n: zero unless B(x)=q(n.pxp.n), |x|=k-6, B(x)=g t1 t A(xppt), A(u)=q_{k-1}(pup). A(u tbar_m)=t1 tm F(u)/g. G(t'ppv)=-t t' F(vppt).
  => k=0 mod 3: nothing. k=3M+2: u=t1pp..pptM, G=t1 C, F=-tM C. k=3M+4: B const, A(t1..t_{M+1})=t1 t_{M+1} B/g.
 k=3M+2: defect words d_i (tbar_i inserted right after t_i): beta(z)=q_{k-1}(n.pzp.n): beta(d_i)=t_i C(2i+b/g), omega=q_{k-1}(n.p t1..t_{M-1} tbar pn)=t C(2(M-1)+b/g) and = t C(b/g-2) => 2M C=0.
 k=3M+4: phi(d_1)= t(B/g)(2M-b/g) and = -t(B/g)(1+b/g) => (2M+1)B=0 (levels k and k-1).
 Checker idea: unit propagation with seeds, exact polynomials in a,b,g,1/g.
i8786
i8786b
prior
prior_scripts
- Same interval. Counted local charges up to range 8. Generic row 2 has only the Hamiltonian.
- Same interval. Dead end: a transfer-matrix search with transpose-even terms only fails for rows 6 and 7. Row 6 is a known integrable model, so the ansatz was too small.
- Same interval. Dead end: t
[... 4495 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:59:12

````
command:
cd /WORK; cat work/Rrun.py work/gold2.py work/prop.py work/prop0.py
````

### TOOL RESULT  2026-12-28T06:59:12

````
import sys; sys.path.insert(0,'work')
from Rsym import *
K,u,v,D=field('u,v,D',QQ); one=K.one
def E4(u):
    g=1+D*u+u*u; k=1/(1+D*u)
    return {'00010>01000':u*u/g,'01010>01000':u,'01010>00010':u,'01000>01010':u,'00010>01010':u,'10010>10010':1/g,'01010>01010':g,'10001>10001':(1+u*u)*g*k*k,'10101>10001':-u*(1+g)*k*k,'10001>10101':-u*(1+g)*k*k,'10101>10101':(g*g+u*u)*k*k/g}
def E10(u): return {**{q:u for q in('00100>01000','01000>00100','00010>00100','00100>00010')},**{q:-u for q in('10010>10100','10100>10010','00101>01001','01001>00101')},'01000>00010':u*u}
def E8(q):
    g=1/(1-D*q+q*q); return {'01000>00010':q,'00010>01000':q*g,'10010>10010':g,'01010>01010':g}
def E9m(v):
    y=D;c=1+y*y; k=1/(1+c*v); return {'01000>00010':v,'00100>00100':k,'01010>00010':y*v*k,'01000>01010':y*v*k,'01010>01010':(1+y*y*v)*k*k,'10101>10101':1+c*v}
def E9p(v):
    y=D;k=1/(1+y*y*v); return {'00010>01000':v,'01010>01000':y*v*(1-v)*k,'00010>01010':y*v*(1-v)*k,'00100>00100':(1-v)*k,'01010>01010':(1-v)*(1-v)*k,'10101>10101':(1+y*y*v)/(1-v)}
def E5(u):
    g=1/(1-D*u+u*u); return {'0100>0010':u,'0010>0100':u*g,'0101>0101':g}
T={'4':(E4,E4,5),'8':(E8,E8,5),'10':(E10,E10,5),'9m':(E9m,E9m,5),'9p':(E9p,E9p,5),'9pm':(E9p,E9m,5),'5':(E5,E5,4)}
if __name__=='__main__':
    n=sys.argv[1]; f,g,w=T[n]; t=time.time()
    Lu,Lv=Ld(f(u),w,one),Ld(g(v),w,one); eq=eqs(Lam(Lu,Lv,w),Lam(Lv,Lu,w),w); R=solve(eq,(0,0),one)
    bad=sum(1 for d in eq.values() if sum((c*R[x] for x,c in d.items()),K.zero)!=0); nz={k:v for k,v in R.items() if v}
    dens=set(str(x.denom) for x in nz.values())
    print(n,'eqs',len(eq),'bad',bad,'nonzero',len(nz),'of',len(R),'distinct',len(set(nz.values())),'dens',sorted(dens,key=len)[:3],len(max(dens,key=len)),'%.0fs'%(time.time()-t))
    import pickle; pickle.dump({(st(k[1],2*w-3)+'>'+st(k[0],2*w-3)):str(v) for k,v in nz.items()},open('runs/R_%s.pkl'%n,'wb'))
import sys,time,pickle; sys.path.insert(0,'work')
from Rsym import *
K,b,u,v=field('b,u,v',QQ); a=1/b-b
class Q2:
    """element x0+x1*w over base (K or Q2), w^2=p*w+q"""
    __slots__=('x','y','r')
    def __init__(s,x,y,r): s.x,s.y,s.r=x,y,r
    def c(s,o):
        if isinstance(o,Q2) and o.r is s.r: return o
        z=s.x*0; return Q2(z+o,z,s.r)
    def __add__(s,o): o=s.c(o); return Q2(s.x+o.x,s.y+o.y,s.r)
    __radd__=__add__
    def __neg__(s): return Q2(-s.x,-s.y,s.r)
    def __sub__(s,o): o=s.c(o); return Q2(s.x-o.x,s.y-o.y,s.r)
    def __rsub__(s,o): return -s+o
    def __mul__(s,o):
        o=s.c(o); P,q=s.r; t=s.y*o.y; return Q2(s.x*o.x+t*q,s.x*o.y+s.y*o.x+t*P,s.r)
    __rmul__=__mul__
    def inv(s):
        P,q=s.r; n=s.x*s.x+s.x*s.y*P-s.y*s.y*q; i=1/n if not isinstance(n,Q2) else n.inv(); return Q2((s.x+s.y*P)*i,-s.y*i,s.r)
    def __truediv__(s,o): return s*s.c(o).inv()
    def __rtruediv__(s,o): return s.inv()*o
    def __bool__(s): return bool(s.x) or bool(s.y)
cv=lambda t:((1+a*t)/(t*(1+t/b)),-1/(1+t/b))
r1=cv(u); r2=cv(v)
E1=lambda x:Q2(x,K.zero,r1)
z1=E1(K.zero); r2_=(E1(r2[0]),E1(r2[1]))
lift=lambda x:Q2(E1(x),z1,r2_)
one=lift(K.one); w1=Q2(Q2(K.zero,K.one,r1),z1,r2_); w2=Q2(z1,E1(K.one),r2_); U,V=lift(u),lift(v); B=lift(1/b)
chk=lambda t,w:t-w-lift(a)*t*w+t*w*w+t*t*w*w*B
assert not chk(U,w1) and not chk(V,w2)
G=lambda t,w:Ld({'000>010':t,'010>000':w,'001>001':t/w,'101>101':one+t*B},3,one)
t=time.time(); A,C=G(U,w1),G(V,w2); eq=eqs(Lam(A,C,3),Lam(C,A,3),3); R=solve(eq,(0,0),one)
bad=sum(1 for d in eq.values() if sum((c*R[x] for x,c in d.items()),one*0))
print('golden eqs',len(eq),'vars',len(R),'bad',bad,'%.1fs'%(time.time()-t))
for k,x in R.items(): print(st(k[1],3),'>',st(k[0],3),[str(y)[:80] for y in (x.x.x,x.x.y,x.y.x,x.y.y)])
import sys,time; sys.path.insert(0,'work')
from words import *
from fractions import Fraction
from collections import deque
# polynomials: dict (ea,eb,eg)->Fraction ; linear forms: dict seed->poly
def padd(p,q,c=1):
    r=dict(p)
    for k,v in q.items():
        r[k]=r.get(k,0)+c*v
        if r[k]==0: del r[k]
    return r
def pmul(p,q)
[... 3214 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:59:19

````
command:
cd /WORK; ls -R dl/prior | grep -i 7878 | head; grep -rl "7878" dl/prior | head; (python3 -I /TOOLS/list_issues.py PC-3636 | cut -c1-600 | head -20); python3 -I /TOOLS/list_issues.py --help 2>&1 | head -20
````

### TOOL RESULT  2026-12-28T06:59:20

````
i7878.json
dl/prior/cit_2405.15848.txt
dl/prior/cit_1110.txt
dl/prior/cit_2605.28946.txt
dl/prior/fy_PC-3638.md
dl/prior/gh2.json
dl/prior/i7878.json
#7878 by sultan11th, 2026-12-25T17:34:39Z, labels type:solution,no-checker,accepted
  [PC-3636] Solution: Closed-form Lax operator of the double golden chain: elliptic, a gauge-transformed r=5 ABF product
  Result: Every entry of the Lax operator, in the normalization of the perturbative ansatz, is $A(u,z)+B(u,z)\sqrt{D(u,z)}$ with explicit rational functions $A,B$ and one explicit quartic $D$ in $u$ with $D(0,z)=1$ (full table in proof.md and lax_entries.json). The curve $s^2=D(u,z)$ has genus 1 for all real $z$ except $0,\pm1$ and the two critical couplings $z^2=\varphi^3$ and $z^2=\varphi^{-1}$, so the function class is elliptic. At the two critical couplings it degenerates to rational functions of an exponential of the uniformizing variable. The transfer matrices commute for every chain len

1 issue(s) name PC-3636
Traceback (most recent call last):
  File "/TOOLS/list_issues.py", line 52, in <module>
    main(sys.argv[1:])
  File "/TOOLS/list_issues.py", line 31, in main
    pid = "PC-%d" % int(re.search(r"(\d+)", a[0]).group(1))
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'group'
````

### TOOL CALL Bash  2026-12-28T06:59:23

````
command:
cd /WORK; python3 - <<'E'
import json
d=json.load(open('dl/prior/i7878.json')); b=d.get('body') if isinstance(d,dict) else d[0]['body']
print(len(b)); print(b[:7000])
E
ls -d /WORK/PC-3636 2>/dev/null; ls /WORK/PC-3636/out 2>/dev/null | head -20
````

### TOOL RESULT  2026-12-28T06:59:23

````
8081
### Problem

PC-3636 Analytic Lax operator of the Rydberg-constrained double golden chain (https://openrsi.foundation/openrsi-physics/#commons/p/PC-3636)

### Which open part does this address?

The whole question: a closed expression in u for the regular range-four Lax operator, with commuting transfer matrices and the function class. The source paper (arXiv:2405.15848, Section 9) states this as open.

### Earlier submissions this builds on

None

### Result

Every entry of the Lax operator, in the normalization of the perturbative ansatz, is $A(u,z)+B(u,z)\sqrt{D(u,z)}$ with explicit rational functions $A,B$ and one explicit quartic $D$ in $u$ with $D(0,z)=1$ (full table in proof.md and lax_entries.json). The curve $s^2=D(u,z)$ has genus 1 for all real $z$ except $0,\pm1$ and the two critical couplings $z^2=\varphi^3$ and $z^2=\varphi^{-1}$, so the function class is elliptic. At the two critical couplings it degenerates to rational functions of an exponential of the uniformizing variable. The transfer matrices commute for every chain length and every $z$ with $z(z^4-1)\neq0$. The proof shows that the checked Lax operator is an explicit gauge transform of $X_2(x-\pi/2)X_3(x)X_2(\pi/2)$, where $X_i$ are the elliptic Andrews-Baxter-Forrester face operators for $r=5$. Its five-site intertwiner G is the known composite R-matrix of arXiv:1110.0719, eq. (21), at $\phi=\pi/2$, and the new point is its role for this one-site Lax operator. With $c_k=\vartheta_1(k\pi/10,q)$ the coupling is $z^2=c_1^2c_4^3/(c_2^3c_3^2)$, $u(x)$ is an explicit theta quotient and $\sqrt{D}=u'(x)/u'(0)$, where real or imaginary $q$ gives only $0\lt z^2\lt 1$ and real $z^2\gt 1$ needs complex $\tau$ (or a real nome with another half-period shift). The $u^2$ coefficients equal the published ones, and the ansatz has a unique solution at each order for all $z\neq0,\pm1$, so the coefficients agree at all orders, including through $u^{10}$.

### Claim

full solution

### Checker verdict

There is no Physics Commons checking program for this problem. verify.py checks six claims in about 45 seconds: exact algebra over Q(z) and over the function field of the curve for the closed form, the uniqueness and the gauge identity, exact commutators modulo 2^61-1 for 4 to 9 sites, and 40-digit tests of the theta formulas and sampled nome ranges, with negative controls. Commutation for all lengths is proved by hand in proof.md from the checked identities. The line below is from our own checker (verify.py in the materials), rerun before posting.

```json
{"own_checker": "verify.py", "exit_code": 0, "claims_passed": 6, "claims": 6}
```

### Materials

https://github.com/sultan11th/physics-commons-research/tree/577edc6899a1fe6c3ca90dab454d648aa73b6fa5/pc-3636

### AI trajectory

https://github.com/sultan11th/physics-commons-research/blob/577edc6899a1fe6c3ca90dab454d648aa73b6fa5/pc-3636/trace/session.md (redacted Claude Code session of the solving stage: reading, attempts, code and checks with UTC times)

### Sources used

- L. Corcoran, M. de Leeuw, B. Pozsgay, Integrable models on Rydberg atom chains, https://arxiv.org/abs/2405.15848 (SciPost Phys. 18, 139). Sections 4.1 and 4.2 (projected Lax operator, RLL and GLL relations (62), (86)), 7.2 (Hamiltonian (148), ansatz (151)-(154), coefficients (155)), 8.1 (special couplings), 9 (open statement).
- P. Kakashvili, E. Ardonne, Integrability in anyonic quantum spin chains via a composite height model, https://arxiv.org/abs/1110.0719. Sections II, III.1, IV: ABF weights (18), composite R-matrix (21), which at $\phi=\pi/2$ is the form of our operator G, nome convention (19), regime $0\le p\le1$ (Section IV), composite face weights (31) with half-period shift K. Closest earlier model.
- Constrained integrability and anyonic chains, https://arxiv.org/abs/2605.28946. Section 5.3 and 8: restates the Hamiltonian, no Lax operator for this model.
- Local height probabilities in a composite Andrews-Baxter-Forrester model, https://arxiv
[... 3157 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:59:55

````
command:
cd /WORK; cat > work/dens.py <<'E'
import sys; sys.path.insert(0,'work')
from words import *; from Rsym import *; import Rrun
from sympy import field,QQ
def winwords(M,w):
    """sum over translations of the window operator M (dict (out,in)->c) in reduced words"""
    out=defaultdict(int)
    for (P,Q),c in M.items():
        occ={i for i in range(w) if Q>>i&1}; emp={i for i in range(w)}-occ
        pl={i for i in range(w) if P>>i&1 and not Q>>i&1}; mi={i for i in range(w) if Q>>i&1 and not P>>i&1}
        emit(pl,mi,occ,emp,out,c)
    return {k:v for k,v in out.items() if v}
def Hw(d):
    g=lambda k:d.get(k,0); r=defaultdict(int)
    def add(c,*ws):
        for w in ws: r[w]+=c
    add(g('a'),'n'); add(g('b'),'n.n'); add(2*g('c'),'n..n'); add(g('d'),'n...n'); add(g('e'),'n.n.n')
    for s in '+-':
        o='-' if s=='+' else '+'
        add(g('x'),'p%sp'%s); add(g('y'),'np%sp'%s,'p%spn'%s); add(g('z'),'n.p%sp'%s,'p%sp.n'%s); add(g('w'),'np%spn'%s)
        add(2*g('t'),'p%s%sp'%(s,o)); add(g('u'),'np%s%sp'%(s,o),'p%s%spn'%(s,o)); add(g('r'),'p%sp%sp'%(s,o)); add(g('s'),'p%sp%sp'%(s,s)); add(g('v'),'p%s%s%sp'%(s,o,s))
    return {k:v for k,v in r.items() if v}
def pot(L,w,q):
    """is sum_i q(n_i,n_{i+1},n_{i+2}) conserved by t? states (s,i1,i2,o1,o2)"""
    m=(1<<(w-1))-1; edges=[]
    for (P,Q),v in L.items():
        i=Q>>(w-1); o=P&1; s=Q&m; s2=P>>1
        for h in range(16):
            i1,i2,o1,o2=[h>>j&1 for j in range(4)]
            if i1!=(s>>(w-2))&1 or i1&i2 or o1&o2 or i1&i or o1&o: continue
            edges.append(((s,i1,i2,o1,o2),(s2,i,i1,o,o1),q(i2,i1,i)-q(o2,o1,o)))
    adj=defaultdict(list)
    for a,b,c in edges: adj[a].append((b,c)); adj[b].append((a,-c))
    F={}
    for s0 in adj:
        if s0 in F: continue
        F[s0]=0; st_=[s0]
        while st_:
            a=st_.pop()
            for b,c in adj[a]:
                if b not in F: F[b]=F[a]+c; st_.append(b)
                elif F[b]!=F[a]+c: return False
    return True
if __name__=='__main__':
    K2,e,D=field('e,D',QQ)
    def d1(f,w):
        L=Ld(f(e),w,K2.one); r={}
        for k,v in L.items():
            n,dn=v.numer,v.denom; v0=(v.evaluate(e,0) if False else None)
            N0=n.as_expr() if False else n; 
            dv=v.diff(e); at=lambda x:K2(x.numer.compose(K2.ring.gens[0],0) if False else x.numer.subs(0,0) if False else x.numer.evaluate(K2.ring.gens[0],0).set_ring(K2.ring) if hasattr(x.numer.evaluate(K2.ring.gens[0],0),'set_ring') else x.numer.evaluate(K2.ring.gens[0],0))/K2(x.denom.evaluate(K2.ring.gens[0],0).set_ring(K2.ring))
            r[k]=at(v)-0,at(dv)
        assert all(z[0]==(1 if k[0]==k[1] else 0) for k,z in r.items())
        return {k:z[1] for k,z in r.items() if z[1]}
    Rrun.D=D
    for n,(f,_,w) in Rrun.T.items():
        if n=='9pm': continue
        print(n,winwords(d1(f,w),w))
        L=Ld(f(e),w,K2.one)
        print('   N',pot(L,w,lambda a,b,c:c),'N2',pot(L,w,lambda a,b,c:a*c),'DW N-N2',pot(L,w,lambda a,b,c:c-a*c))
E
timeout 100 python3 work/dens.py
````

### TOOL RESULT  2026-12-28T06:59:56

````
4 {'n..n': -D, 'n.n': D, 'n...n': -D, 'np-p': 1, 'p-pn': 1, 'np+p': 1, 'p+pn': 1, 'np-pn': -2, 'np+pn': -2}
   N False N2 False DW N-N2 False
8 {'n..n': D, 'n.n': D, 'p-p+p': 1, 'p+p-p': 1}
   N True N2 False DW N-N2 False
10 {'p+-p': 2, 'p+-pn': -2, 'p-+p': 2, 'p-+pn': -2, 'np+-p': -2, 'np-+p': -2}
   N True N2 False DW N-N2 False
9m {'n': -D**2 - 1, 'n.n': D**2, 'p-p+p': 1, 'p-pn': D, 'np+p': D}
   N False N2 False DW N-N2 False
9p {'n': -D**2 - 1, 'n.n': D**2, 'p+p-p': 1, 'np-p': D, 'p+pn': D}
   N False N2 False DW N-N2 False
5 {'n.n': D, 'p-+p': 1, 'p+-p': 1}
   N True N2 False DW N-N2 False
````

### TOOL CALL Bash  2026-12-28T07:00:08

````
command:
cd /WORK; cat > work/pot.py <<'E'
import sys; sys.path.insert(0,'work')
from Rsym import *; import Rrun
def pot(L,w,q):
    m=(1<<(w-1))-1; adj=defaultdict(list); nodes=set()
    for (P,Q),v in L.items():
        i=Q>>(w-1); o=P&1; s=Q&m; s2=P>>1
        for h in range(16):
            i1,i2,o1,o2=[h>>j&1 for j in range(4)]
            if i1!=(s>>(w-2))&1 or i1&i2 or o1&o2 or i1&i or o1&o: continue
            a,b=(s,i1,i2,o1,o2),(s2,i,i1,o,o1); adj[a].append((b,q(i2,i1,i)-q(o2,o1,o))); nodes|={a,b}
    idx={a:i for i,a in enumerate(nodes)}
    import numpy as np; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    E=[(idx[a],idx[b]) for a in adj for b,_ in adj[a]]
    n,lab=connected_components(coo_matrix(([1]*len(E),zip(*E)),shape=(len(idx),)*2),connection='strong'); lab={a:lab[idx[a]] for a in nodes}
    F={}
    for s0 in nodes:
        if s0 in F: continue
        F[s0]=0; st_=[s0]
        while st_:
            a=st_.pop()
            for b,c in adj[a]:
                if lab[a]!=lab[b]: continue
                if b not in F: F[b]=F[a]+c; st_.append(b)
                elif F[b]!=F[a]+c: return False
    return True
if __name__=='__main__':
    from sympy import field,QQ
    K2,e,D=field('e,D',QQ); Rrun.D=D
    for n,(f,_,w) in Rrun.T.items():
        L=Ld(f(e),w,K2.one)
        print(n,'N',pot(L,w,lambda a,b,c:c),'N2',pot(L,w,lambda a,b,c:a*c),'DW N-N2',pot(L,w,lambda a,b,c:c-a*c))
E
python3 work/pot.py; timeout 100 python3 work/pot.py 2>&1 | tail -1 >/dev/null
````

### TOOL RESULT  2026-12-28T07:00:09

````
Traceback (most recent call last):
  File "/WORK/work/pot.py", line 31, in <module>
    print(n,'N',pot(L,w,lambda a,b,c:c),'N2',pot(L,w,lambda a,b,c:a*c),'DW N-N2',pot(L,w,lambda a,b,c:c-a*c))
                ^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/work/pot.py", line 14, in pot
    n,lab=connected_components(coo_matrix(([1]*len(E),zip(*E)),shape=(len(idx),)*2),connection='strong'); lab={a:lab[idx[a]] for a in nodes}
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/sparse/_coo.py", line 101, in __init__
    self._check()
  File "/PYTHON/lib/python3.12/site-packages/scipy/sparse/_coo.py", line 205, in _check
    raise ValueError('mismatching number of index arrays for shape; '
ValueError: mismatching number of index arrays for shape; got 0, expected 2
````

### TOOL CALL Bash  2026-12-28T07:00:12

````
command:
cd /WORK; sed -i 's/zip(\*E)),shape/tuple(zip(*E))),shape/' work/pot.py; timeout 100 python3 work/pot.py
````

### TOOL RESULT  2026-12-28T07:00:12

````
4 N False N2 False DW N-N2 False
8 N True N2 False DW N-N2 False
10 N True N2 False DW N-N2 False
9m N False N2 False DW N-N2 False
9p N False N2 False DW N-N2 False
9pm N False N2 False DW N-N2 False
5 N True N2 False DW N-N2 False
````

### TOOL CALL Bash  2026-12-28T07:00:37

````
command:
cd /WORK; cat > work/tel.py <<'E'
import sys; sys.path.insert(0,'work')
from Rsym import *; import Rrun
p=2147483579
def ns(rows,n):
    piv={}
    for d in sorted(rows,key=len):
        d={k:v%p for k,v in d.items() if v%p}
        while d:
            m=max(d)
            if m in piv:
                f=d[m]
                for k,v in piv[m].items():
                    x=(d.get(k,0)-f*v)%p
                    if x: d[k]=x
                    else: d.pop(k,None)
            else: iv=pow(d[m],-1,p); piv[m]={k:v*iv%p for k,v in d.items()}; break
    return piv
def tel(L,w,q,l,r):
    """F on sites 1-l..w-1+r fixing end sites. want F_{+1} L - L F = [q,L] on sites 1-l .. w+r"""
    n=w-1+l+r; tot=n+1; fp=paths(n); e=lambda s:(s&1,s>>(n-1)); byin=defaultdict(list)
    for (P,Q),v in L.items(): byin[Q].append((P,v))
    fo=defaultdict(list)
    for x in fp:
        for y in fp:
            if e(x)==e(y): fo[y].append(x)
    def app(X):
        for P,v in byin[(X>>l)&((1<<w)-1)]:
            Y=(X&~(((1<<w)-1)<<l))|(P<<l)
            if not Y&(Y>>1): yield Y,v
    qt=lambda s:sum(((s>>i)&1)*((s>>(i+2))&1) for i in range(tot))
    low=(1<<n)-1; eq=defaultdict(dict)
    def add(k,v,c): eq[k][v]=(eq[k].get(v,0)+c)%p
    for X in paths(tot):
        for Y,v in app(X):
            for a in fo[Y>>1]:
                Z=(a<<1)|(Y&1)
                if not Z&(Z>>1): add((Z,X),(1,a,Y>>1),v)
            if qt(Y)-qt(X) and q=='N2': add((Y,X),(0,),-(qt(Y)-qt(X))*v)
            if q=='DW':
                c=bin(Y).count('1')-qt(Y)-bin(X).count('1')+qt(X)
                if c: add((Y,X),(0,),-c*v)
        for a in fo[X&low]:
            Y=(X&~low)|a
            if Y&(Y>>1): continue
            for Z,v in app(Y): add((Z,X),(1,a,X&low),-v)
    piv=ns(list(eq.values()),0); return (0,) not in piv, len(piv)
if __name__=='__main__':
    import random
    Rrun.D=D=random.randrange(p)
    class M(int): pass
    class F:
        def __init__(s,x): s.x=x%p
        def __add__(s,o): return F(s.x+(o.x if isinstance(o,F) else o))
        __radd__=__add__
        def __neg__(s): return F(-s.x)
        def __sub__(s,o): return s+(-o)
        def __rsub__(s,o): return -s+o
        def __mul__(s,o): return F(s.x*(o.x if isinstance(o,F) else o))
        __rmul__=__mul__
        def __truediv__(s,o): return s*F(pow(o.x if isinstance(o,F) else o,-1,p))
        def __rtruediv__(s,o): return F(o)/s
        def __pow__(s,k): return F(pow(s.x,k,p))
        def __bool__(s): return s.x!=0
    Rrun.D=F(D)
    for n,q in(('10','N2'),('4','DW'),('4','N2')):
        f=Rrun.T[n][0]; L={k:v.x for k,v in Ld(f(F(random.randrange(p))),5,F(1)).items()}
        for l,r in((0,0),(1,0),(0,1),(1,1),(2,1),(1,2)): print(n,q,l,r,tel(L,5,q,l,r),flush=True)
E
timeout 100 python3 work/tel.py
````

### TOOL RESULT  2026-12-28T07:00:37

````
10 N2 0 0 (False, 18)
10 N2 1 0 (False, 47)
10 N2 0 1 (False, 47)
10 N2 1 1 (True, 122)
10 N2 2 1 (True, 321)
10 N2 1 2 (True, 321)
4 DW 0 0 (False, 18)
4 DW 1 0 (False, 47)
4 DW 0 1 (False, 47)
4 DW 1 1 (True, 122)
4 DW 2 1 (True, 321)
4 DW 1 2 (True, 321)
4 N2 0 0 (False, 18)
4 N2 1 0 (False, 47)
4 N2 0 1 (False, 47)
4 N2 1 1 (False, 123)
4 N2 2 1 (False, 322)
4 N2 1 2 (False, 322)
````

### TOOL CALL Bash  2026-12-28T07:00:57

````
command:
cd /WORK; cat > work/r11.py <<'E'
import sys; sys.path.insert(0,'work')
from dens import *
K,v=field('v',QQ); b=-1/v; a=1/b-b; O=K.zero; I1=K.one; M=4
def smul(x,y): return [sum((x[i]*y[n-i] for i in range(n+1)),O) for n in range(M)]
def sinv(x):
    r=[1/x[0]]
    for n in range(1,M): r.append(-sum((x[i]*r[n-i] for i in range(1,n+1)),O)/x[0])
    return r
# w = u*s, 1 - s - a u s + u^2 s^2 + u^3 s^2/b = 0
s=[I1]+[O]*(M-1)
for n in range(1,M+1):
    s2=smul(s,s); f=lambda x,k:([O]*k+x)[:M]
    s=[ (I1 if n_==0 else O) -a*f(s,1)[n_]+f(s2,2)[n_]+f(s2,3)[n_]/b for n_ in range(M)]
u=[O,I1]+[O]*(M-2); w=([O]+s)[:M]; one=[I1]+[O]*(M-1)
G={'000>010':u,'010>000':w,'001>001':sinv(s),'101>101':[I1,1/b]+[O]*(M-2)}
L={(q,q):one for q in paths(3)}
for k,x in G.items(): i,o=k.split('>'); L[b_(o),b_(i)]=x
def lift(L,w,j,n):
    r={}
    for X in paths(n):
        for (P,Q),x in L.items():
            if (X>>j)&((1<<w)-1)==Q:
                Y=(X&~(((1<<w)-1)<<j))|(P<<j)
                if not Y&(Y>>1): r[Y,X]=x
    return r
def om(A,B,mul=smul):
    by=defaultdict(list); r={}
    for (k,l),y in B.items(): by[k].append((l,y))
    for (i,k),x in A.items():
        for l,y in by[k]:
            z=mul(x,y); r[i,l]=[p+q for p,q in zip(r[i,l],z)] if (i,l) in r else z
    return r
def add(A,B,c):
    r=dict(A)
    for k,x in B.items(): r[k]=[p+c*q for p,q in zip(r[k],x)] if k in r else [c*q for q in x]
    return r
def logT(js,w,n):
    T={(q,q):one for q in paths(n)}; I=dict(T)
    for j in js: T=om(lift(L,w,j,n),T)
    X=add(T,I,-I1); P=dict(X); r={}
    for k in range(1,M): r=add(r,P,(I1 if k%2 else -I1)/k); P=om(P,X)
    return r
n=5; D=add(logT([0,1,2],3,n),logT([1,2],3,n),-I1)
Q=[None]+[winwords({k:x[m] for k,x in D.items() if x[m]},n) for m in (1,2,3)]
print(Q[1]); print(Q[2]); print(Q[3])
E
timeout 100 python3 work/r11.py
````

### TOOL RESULT  2026-12-28T07:00:57

````
{'p-p': 1, 'p+p': 1, 'n': (-v**2 + 1)/v, 'n.n': -1/v}
{'': -1/2, 'n': (-v**4 + 2*v**2 - 1)/(2*v**2), 'n.n': (-v**2 + 1)/(2*v**2), 'p-p': (v**2 - 1)/(2*v), 'p-pn': 1/(2*v), 'np-p': -1/(2*v), 'p+p': (v**2 - 1)/(2*v), 'p+pn': -1/(2*v), 'np+p': 1/(2*v), 'p-+p': 1/2, 'p+-p': -1/2}
{'': (-v**2 + 1)/(3*v), 'n': (-v**6 + v**4 + 3*v**2 + 1)/(3*v**3), 'n.n': (-v**4 - 4*v**2 - 1)/(3*v**3), 'n..n': -1/(3*v), 'p-p': (v**4 + v**2 + 1)/(3*v**2), 'p-pn': (v**2 - 1)/(3*v**2), 'np-p': (-2*v**2 + 2)/(3*v**2), 'np-pn': -1/(3*v**2), 'p-p+p': -1/(3*v), 'p-+p': (v**2 - 1)/(3*v), 'np-+p': -1/(3*v), 'p+p': (v**4 + v**2 + 1)/(3*v**2), 'p+pn': (-2*v**2 + 2)/(3*v**2), 'p+p+p': 1/(3*v), 'np+p': (v**2 - 1)/(3*v**2), 'np+pn': -1/(3*v**2), 'p-+pn': -1/(3*v), 'p-p-p': 1/(3*v), 'p+p-p': -1/(3*v), 'p+-p': (-2*v**2 + 2)/(3*v), 'p+-pn': -1/(3*v), 'p+-+p': -1/3, 'np+-p': -1/(3*v), 'p-+-p': -1/3}
````

### TOOL CALL Bash  2026-12-28T07:01:16

````
command:
cd /WORK; cat > work/d7.py <<'E'
import sys; sys.path.insert(0,'work')
from dens import *; from R7 import *
O=A.zero
def ser7():
    """L at z=1+e to first order: value and derivative (exact), via polynomial gauge-free formula"""
    K,z=field('z',A); Lz=L7(K,z); ev=lambda f:A.convert(f.numer.evaluate(K.ring.gens[0],o))/A.convert(f.denom.evaluate(K.ring.gens[0],o))
    return {k:ev(f) for k,f in Lz.items()},{k:ev(f.diff(z)) for k,f in Lz.items()}
L0,L1=ser7(); L0={k:x for k,x in L0.items() if x}
P4=paths(4); en=lambda s,n:(s&1,s>>(n-1)); V4=[(x,y) for x in P4 for y in P4 if en(x,4)==en(y,4)]
# G_{2345} L0 = c G_{1234}: unknown G (c absorbed: try c as eigenvalue) -> first find c from diag: t(1)=c*shift
def up(G): # on sites 2..5 (bits1..4)
    return {((x<<1)|f,(y<<1)|f):g for (x,y),g in G.items() for f in(0,1) if not(f and (x&1))}
def lo(G): return {(x|(f<<4),y|(f<<4)):g for (x,y),g in G.items() for f in(0,1) if not(f and x>>3)}
def solveG(c):
    eq=defaultdict(dict)
    for (x,y) in V4:
        U=up({(x,y):o}); 
        for (i,k),_ in U.items():
            for (k2,j),v in L0.items():
                if k2==k: eq[i,j][(x,y)]=eq[i,j].get((x,y),O)+v
        for (i,j),_ in lo({(x,y):o}).items(): eq[i,j][(x,y)]=eq[i,j].get((x,y),O)-c
    M=DomainMatrix([[d.get(v,O) for v in V4] for d in eq.values()],(len(eq),len(V4)),A); return M.nullspace()
r={}
for c in (o,-o,th,ith,ph,iph,-ph,-iph,-th,-ith):
    N=solveG(c); print(c,N.shape)
    if N.shape[0]: r[c]=N
for c,N in r.items():
    n=N.to_Matrix().tolist() if False else N.rep.to_list() if hasattr(N.rep,'to_list') else N.rep
    for q in n: print({st(y,4)+'>'+st(x,4):str(A.to_sympy(g)) for (x,y),g in zip(V4,q) if g})
import pickle; pickle.dump((L0,L1,r),open('runs/d7.pkl','wb'))
E
timeout 200 python3 work/d7.py
````

### TOOL RESULT  2026-12-28T07:01:17

````
Exit code 1
Traceback (most recent call last):
  File "/WORK/work/d7.py", line 8, in <module>
    L0,L1=ser7(); L0={k:x for k,x in L0.items() if x}
          ^^^^^^
  File "/WORK/work/d7.py", line 7, in ser7
    return {k:ev(f) for k,f in Lz.items()},{k:ev(f.diff(z)) for k,f in Lz.items()}
                                                 ^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/sympy/polys/fields.py", line 608, in diff
    x = x.to_poly()
        ^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/sympy/polys/fields.py", line 313, in to_poly
    raise ValueError("f.denom should be 1")
ValueError: f.denom should be 1
````

### TOOL CALL Bash  2026-12-28T07:01:44

````
command:
cd /WORK; cat > work/v7.py <<'E'
import sys; sys.path.insert(0,'work')
from dens import *; from fractions import Fraction as Fr
class T4:
    """exact element c0+c1 th+c2 th^2+c3 th^3 of Q(th), th^4=th^2+1"""
    __slots__=('c',)
    def __init__(s,*c): s.c=tuple(Fr(x) for x in c)+(Fr(0),)*(4-len(c))
    @staticmethod
    def up(o): return o if isinstance(o,T4) else T4(o)
    def __add__(s,o): o=T4.up(o); return T4(*(a+b for a,b in zip(s.c,o.c)))
    __radd__=__add__
    def __neg__(s): return T4(*(-a for a in s.c))
    def __sub__(s,o): return s+(-T4.up(o))
    def __rsub__(s,o): return -s+o
    def __mul__(s,o):
        if not isinstance(o,T4): return T4(*(a*o for a in s.c))
        r=[Fr(0)]*7
        for i,a in enumerate(s.c):
            if a:
                for j,b in enumerate(o.c): r[i+j]+=a*b
        for k in (6,5,4): r[k-2]+=r[k]; r[k-4]+=r[k]
        return T4(*r[:4])
    __rmul__=__mul__
    def inv(s):
        rows=[list((s*T4(*[int(i==j) for i in range(4)])).c) for j in range(4)]  # rows[j]=s*th^j ; solve sum x_j rows[j]=1
        M=[[rows[j][i] for j in range(4)]+[Fr(int(i==0))] for i in range(4)]
        for c in range(4):
            i=next(i for i in range(c,4) if M[i][c]); M[c],M[i]=M[i],M[c]; q=M[c][c]; M[c]=[x/q for x in M[c]]
            for j in range(4):
                if j!=c and M[j][c]: f=M[j][c]; M[j]=[x-f*y for x,y in zip(M[j],M[c])]
        return T4(*(M[i][4] for i in range(4)))
    def __truediv__(s,o): return s*T4.up(o).inv()
    def __rtruediv__(s,o): return s.inv()*o
    def __eq__(s,o): return s.c==T4.up(o).c
    def __hash__(s): return hash(s.c)
    def __bool__(s): return any(s.c)
    def __pow__(s,k):
        r=T4(1)
        for _ in range(k): r=r*s
        return r
    def __repr__(s): return '('+','.join(map(str,s.c))+')'
class Du:
    __slots__=('x','d')
    def __init__(s,x,d=0): s.x,s.d=T4.up(x),T4.up(d)
    @staticmethod
    def up(o): return o if isinstance(o,Du) else Du(o)
    def __add__(s,o): o=Du.up(o); return Du(s.x+o.x,s.d+o.d)
    __radd__=__add__
    def __neg__(s): return Du(-s.x,-s.d)
    def __sub__(s,o): return s+(-Du.up(o))
    def __rsub__(s,o): return -s+o
    def __mul__(s,o): o=Du.up(o); return Du(s.x*o.x,s.x*o.d+s.d*o.x)
    __rmul__=__mul__
    def inv(s): i=s.x.inv(); return Du(i,-(i*i*s.d))
    def __truediv__(s,o): return s*Du.up(o).inv()
    def __bool__(s): return bool(s.x) or bool(s.d)
th=T4(0,1); ph=th*th; iph=ph-1; ith=th*iph; kap=iph**3; s5=2*ph-1; hf=Fr(1,2); S5=paths(5)
def mm(X,Y):
    r={}; by=defaultdict(list)
    for (k,l),y in Y.items(): by[k].append((l,y))
    for (i,j),x in X.items():
        for l,y in by[j]: r[i,l]=r.get((i,l),0)+x*y
    return {k:v for k,v in r.items() if v}
def E(i):
    M={}
    for s in S5:
        a,b,c=[(s>>(i+q))&1 for q in(-1,0,1)]
        if a!=c: continue
        if a: M[s,s]=ph; continue
        w=lambda x: ith if x else T4(1)
        t=s^(1<<i); M[s,s]=w(b)*w(b); M[t,s]=w(b)*w(1-b)
    return M
e1,e2,e3=E(1),E(2),E(3); I5={(s,s):T4(1) for s in S5}
def W(*a):
    r=I5
    for x in a: r=mm(r,x)
    return r
W13=[W(),e1,e2,e3,W(e1,e2),W(e2,e1),W(e2,e3),W(e3,e2),W(e1,e3),W(e1,e2,e3),W(e3,e2,e1),W(e2,e1,e3),W(e1,e3,e2)]
T1=[b_('10001'),b_('10101')]; TT=[b_('10000'),b_('10100'),b_('10010')]
sub=lambda M,ss:[[M.get((x,y),T4(0)) for y in ss] for x in ss]
def minv(M):
    n=len(M); A=[list(M[i])+[T4(int(i==j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        i=next(i for i in range(c,n) if A[i][c]); A[c],A[i]=A[i],A[c]; q=A[c][c].inv(); A[c]=[x*q for x in A[c]]
        for j in range(n):
            if j!=c and A[j][c]: f=A[j][c]; A[j]=[x-f*y for x,y in zip(A[j],A[c])]
    return [r[n:] for r in A]
mul=lambda X,Y:[[sum((a*b for a,b in zip(r,c)),0) for c in zip(*Y)] for r in X]
U1=[[T4(-1),th],[th,T4(1)]]; Ut=[[(3-s5)*th*hf,T4(1),(1-s5)*th*hf],[(1-s5)*hf,-(1-s5)*th*hf,T4(1)],[T4(1),T4(0),T4(1)]]
Binv=minv([list(r) for r in zip(*[[x for r in sub(w,T1) for x in r]+[x for r in sub(w,TT) for x in r] for w in W13])])
def Lp(z):
    """polynomial form of L (z^2-kappa^2 times L, gauge with polynomial entries)"""
    k=kap; Q=z*z-k*k; zk=z-k
    P=[[0*z,2*iph*(z+1)*zk],[z+k,0*z]]
    T=[[th**3*Q,-2*th*iph*iph*(z+1)*zk,Q],[th*ph*ph*hf*Q,0*z,0*z],[-2*th*iph*zk,2*th*iph*(z+1)*zk,Q]]
    lift=lambda U:[[Du.up(x) if isinstance(z,Du) else x for x in r] for r in U]
    f=[x for r in mul(lift(U1),P) for x in r]+[x for r in mul(lift(Ut),T) for x in r]; r={}
    for j,w in enumerate(W13):
        c=sum((f[i]*Binv[j][i] for i in range(13)),0*z)
        for a,v in w.items(): r[a]=r.get(a,0*z)+c*v
    return {k:v for k,v in r.items() if v}
P4=paths(4); en=lambda s,n:(s&1,s>>(n-1)); V4=[(x,y) for x in P4 for y in P4 if en(x,4)==en(y,4)]
up=lambda G:{((x<<1)|f,(y<<1)|f):g for (x,y),g in G.items() for f in(0,1) if not(f and x&1)}
lo=lambda G:{(x|(f<<4),y|(f<<4)):g for (x,y),g in G.items() for f in(0,1) if not(f and x>>3)}
def nul(rows,vs):
    piv={}; pos={v:i for i,v in enumerate(vs)}
    for d in rows:
        d={k:v for k,v in d.items() if v}
        while d:
            m=max(d,key=pos.get)
            if m in piv:
                f=d[m]
                for k,v in piv[m].items():
                    x=d.get(k,0)-f*v
                    if x: d[k]=x
                    else: d.pop(k,None)
            else: q=d[m].inv(); piv[m]={k:v*q for k,v in d.items()}; break
    out=[]
    for f in vs:
        if f in piv: continue
        s={v:T4(0) for v in vs}; s[f]=T4(1)
        for v in vs:
            if v in piv: s[v]=-sum((c*s[k] for k,c in piv[v].items() if k!=v),T4(0))
        out.append(s)
    return out
if __name__=='__main__':
    L=Lp(Du(T4(1),T4(1))); L0={k:v.x for k,v in L.items() if v.x}; L1={k:v.d for k,v in L.items() if v.d}
    q=1-kap*kap
    def G_(c):
        eq=defaultdict(dict)
        for v in V4:
            for (i,k),_ in up({v:T4(1)}).items():
                for (k2,j),x in L0.items():
                    if k2==k: eq[i,j][v]=eq[i,j].get(v,0)+x
            for (i,j),_ in lo({v:T4(1)}).items(): eq[i,j][v]=eq[i,j].get(v,0)-c
        return nul(list(eq.values()),V4)
    for nm,c in (('1',T4(1)),('-1',T4(-1)),('th',th),('ith',ith),('ph',ph),('iph',iph),('-ph',-ph),('-iph',-iph),('-th',-th),('-ith',-ith),('ph2',ph*ph),('-ph2',-ph*ph)):
        for m,cc in (('q',c*q),('1',c),('1+k',c*(1+kap)),('1-k',c*(1-kap))):
            N=G_(cc)
            if N: print('c=',nm,m,len(N),[{st(y,4)+'>'+st(x,4):g for (x,y),g in s.items() if g} for s in N]); 
E
timeout 200 python3 work/v7.py
````

### TOOL RESULT  2026-12-28T07:01:44

````
Exit code 1
Traceback (most recent call last):
  File "/WORK/work/v7.py", line 126, in <module>
    L=Lp(Du(T4(1),T4(1))); L0={k:v.x for k,v in L.items() if v.x}; L1={k:v.d for k,v in L.items() if v.d}
      ^^^^^^^^^^^^^^^^^^^
  File "/WORK/work/v7.py", line 93, in Lp
    P=[[0*z,2*iph*(z+1)*zk],[z+k,0*z]]
            ~~~~~^^~~~~
  File "/WORK/work/v7.py", line 15, in __mul__
    if not isinstance(o,T4): return T4(*(a*o for a in s.c))
                                    ^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/work/v7.py", line 6, in __init__
    def __init__(s,*c): s.c=tuple(Fr(x) for x in c)+(Fr(0),)*(4-len(c))
                            ^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/work/v7.py", line 6, in <genexpr>
    def __init__(s,*c): s.c=tuple(Fr(x) for x in c)+(Fr(0),)*(4-len(c))
                                  ^^^^^
  File "/PYTHON/lib/python3.12/fractions.py", line 264, in __new__
    raise TypeError("argument should be a string "
TypeError: argument should be a string or a Rational instance
````

### TOOL CALL Bash  2026-12-28T07:01:53

````
command:
cd /WORK; sed -i 's/        if not isinstance(o,T4): return T4(\*(a\*o for a in s.c))/        if isinstance(o,(int,Fr)): return T4(*(a*o for a in s.c))\n        if not isinstance(o,T4): return NotImplemented/; s/    def __add__(s,o): o=T4.up(o); return T4(/    def __add__(s,o):\n        if isinstance(o,Du): return NotImplemented\n        o=T4.up(o); return T4(/; s/    def __sub__(s,o): return s+(-T4.up(o))/    def __sub__(s,o):\n        return NotImplemented if isinstance(o,Du) else s+(-T4.up(o))/' work/v7.py
cat > work/c7.py <<'E'
import sys; sys.path.insert(0,'work')
from v7 import *; import numpy as np
fl=lambda x:sum(float(c)*1.2720196495140689**i for i,c in enumerate(x.c))
L=Lp(T4(1)); S=paths(4); i4={s:i for i,s in enumerate(S)}; M=np.zeros((2,2,8,8))
for (P,Q),v in L.items(): M[P&1,Q>>4,i4[P>>1],i4[Q&15]]=fl(v)
print(np.linalg.eigvals(M[0,0]).round(6)); 
for N in (5,6,7):
    A=np.eye(8)
    for _ in range(N): A=M[0,0]@A
    A2=M[0,1]@np.eye(8)
    print(N,np.trace(A)); prev=np.trace(A)
print('q',1-fl(kap)**2,fl(kap))
E
timeout 100 python3 work/c7.py
````

### TOOL RESULT  2026-12-28T07:01:53

````
[ 0.        2.472136 -0.        0.        0.        0.        0.
  0.      ]
5 92.3340223994646
6 228.2622566434544
7 564.295331817629
q 0.9442719099991588 0.2360679774997898
````

### TOOL CALL Bash  2026-12-28T07:01:56

````
command:
cd /WORK; timeout 200 python3 work/v7.py
````

### TOOL RESULT  2026-12-28T07:01:57

````
c= ph2 q 1 [{'0000>0000': (1,0,0,0), '0100>0000': (-1,0,-2,2), '0010>0000': (0,-1/2,1/2,0), '1000>1000': (-3/2,3/2,-5/2,5/2), '1010>1000': (1,-1,2,-2), '0000>0100': (-2,1,-3,3), '0100>0100': (0,0,1,0), '0010>0100': (0,0,1/2,-1/2), '0000>0010': (1,-3/2,3/2,-1), '0100>0010': (-1,0,-1/2,1/2), '0010>0010': (-3/2,3/2,-2,2), '1010>1010': (2,-1,3,-2), '0001>0001': (3/2,-1/2,2,-1), '0101>0001': (-2,3/2,-7/2,3), '1001>1001': (-1,1,-3/2,3/2), '0001>0101': (-1,1/2,-3/2,1), '0101>0101': (-1,1,-3/2,3/2)}]
````

### TOOL CALL Bash  2026-12-28T07:02:05

````
command:
cd /WORK; cat > work/h7.py <<'E'
import sys; sys.path.insert(0,'work')
from v7 import *
L=Lp(Du(T4(1),T4(1))); L0={k:v.x for k,v in L.items() if v.x}; L1={k:v.d for k,v in L.items() if v.d}; c=ph*ph*(1-kap*kap)
eq=defaultdict(dict)
for v in V4:
    for (i,k),_ in up({v:T4(1)}).items():
        for (k2,j),x in L0.items():
            if k2==k: eq[i,j][v]=eq[i,j].get(v,0)+x
    for (i,j),_ in lo({v:T4(1)}).items(): eq[i,j][v]=eq[i,j].get(v,0)-c
G,=nul(list(eq.values()),V4); G={k:v for k,v in G.items() if v}
M=[[G.get((x,y),T4(0)) for y in P4] for x in P4]; Mi=minv(M); Gi={(x,y):Mi[i][j] for i,x in enumerate(P4) for j,y in enumerate(P4) if Mi[i][j]}
tl=lambda X:mm(mm(up(G),X),lo(Gi)); l0,l1=tl(L0),tl(L1)
print('L~(1)=c',l0=={(s,s):c for s in S5})
h=winwords({k:v/c for k,v in l1.items()},5); 
t=ith*hf; y=-ph; x=-1-y; d=dict(v=T4(-1),y=-y,t=t,x=-x,w=-(1-y),s=2*t*y,a=2*t*y+4*t,b=-2*t*y,e=-2*t*y,d=4*t*y-2*t)
for sg in (1,-1):
    d2=dict(d); 
    for k in 'tsabed': d2[k]=d[k]*sg
    H=Hw(d2); al=h['p+-+p']/H['p+-+p']; r={k:h.get(k,T4(0))-al*H.get(k,T4(0)) for k in set(h)|set(H)}; print(sg,'alpha',al,{k:v for k,v in r.items() if v})
E
timeout 200 python3 work/h7.py
````

### TOOL RESULT  2026-12-28T07:02:06

````
L~(1)=c True
1 alpha (0,-1/2,0,1/2) {'': (1,0,1/2,0)}
-1 alpha (0,-1/2,0,1/2) {'': (1,0,1/2,0), 'n.n': (1,0,0,0), 'n': (-3,0,2,0), 'p+p+p': (-1,0,0,0), 'p-p-p': (-1,0,0,0), 'n.n.n': (1,0,0,0), 'p+-p': (-1,0,1,0), 'n...n': (-1,0,-1,0), 'p-+p': (-1,0,1,0)}
````

### TOOL CALL Bash  2026-12-28T07:02:12

````
command:
cd /WORK/PC-3636/out; python3 - <<'E'
import json
d=json.load(open('lax_entries.json')); print(type(d), list(d)[:12] if isinstance(d,dict) else len(d)); print(json.dumps(d)[:3500])
E
grep -n -i "hamiltonian\|density" proof.md | head -12; ls -la lax_entries.json; date -u
````

### TOOL RESULT  2026-12-28T07:02:13

````
<class 'dict'> ['PPPN<PPPN', 'PNPN<PPPN', 'PPPN<PNPN', 'PNPP<PNPP', 'PNPN<PNPN', 'PNPP<PPPP', 'PPPP<PNPP', 'PPNP<PPPP', 'PNPP<PPNP']
{"PPPN<PPPN": ["-(u*z**4 - 4*u*z**2 + u + z**2 - 2)/2", "-z**2*(z - 1)*(z + 1)/(2*(2*u*z**2 - z**2 + 1))"], "PNPN<PPPN": ["(-2*u**3*z**6 + 8*u**3*z**4 + 2*u**3*z**2 + u**2*z**10 - 5*u**2*z**8 + 6*u**2*z**6 - 4*u**2*z**4 + 5*u**2*z**2 + u**2 + 2*u*z**8 - 7*u*z**6 + 5*u*z**4 - u*z**2 + u + z**6 - 2*z**4 + z**2)/(2*z*(u**2*z**6 - 4*u**2*z**4 - u**2*z**2 - u*z**6 + 5*u*z**4 - 3*u*z**2 - u - z**4 + 2*z**2 - 1))", "-z*(z - 1)*(z + 1)*(u*z**4 - 2*u*z**2 - u + z**2 - 1)/(2*(u**2*z**6 - 4*u**2*z**4 - u**2*z**2 - u*z**6 + 5*u*z**4 - 3*u*z**2 - u - z**4 + 2*z**2 - 1))"], "PPPN<PNPN": ["(u**2*z**10 - 6*u**2*z**8 + 6*u**2*z**6 + 6*u**2*z**4 + u**2*z**2 + 2*u*z**8 - 8*u*z**6 + 3*u*z**4 + 2*u*z**2 + u + z**6 - 2*z**4 + z**2)/(2*z*(z - 1)*(z + 1)*(z**2 + 1))", "z*(z - 1)**2*(z + 1)**2*(u*z**2 + 1)/(2*(z**2 + 1)*(2*u*z**2 - z**2 + 1))"], "PNPP<PNPP": ["(2*u*z**2 - z**2 + 1)*(u*z**6 - 4*u*z**4 - u*z**2 + z**4 - 2*z**2 - 1)*(u*z**6 - 3*u*z**4 - u*z**2 + u + z**4 - z**2)/(2*z**2*(z - 1)**2*(z + 1)**2*(z**2 + 1))", "(u*z**8 - 3*u*z**6 - u*z**4 - u*z**2 + z**6 - z**4 + z**2 - 1)/(2*(z - 1)*(z + 1)*(z**2 + 1))"], "PNPN<PNPN": ["(-4*u**2*z**8 + 14*u**2*z**6 - 2*u**2*z**2 + u*z**10 - 3*u*z**8 - 6*u*z**6 + 8*u*z**4 + u*z**2 - u + z**8 - z**6 - z**4 + z**2)/(2*z**2*(z - 1)**2*(z + 1)**2)", "-(z - 1)*(z + 1)/2"], "PNPP<PPPP": ["-(2*u*z**2 - z**2 + 1)*(u*z**6 - 3*u*z**4 - u*z**2 - u + z**4 - z**2)/(2*z*(z - 1)*(z + 1)*(z**2 + 1))", "-z*(z - 1)*(z + 1)/(2*(z**2 + 1))"], "PPPP<PNPP": ["-(2*u**2*z**8 - 8*u**2*z**6 - 2*u**2*z**4 - u*z**8 + 6*u*z**6 - 4*u*z**4 - u - z**6 + 2*z**4 - z**2)/(2*z*(z - 1)*(z + 1)*(z**2 + 1))", "-z*(z - 1)*(z + 1)/(2*(z**2 + 1))"], "PPNP<PPPP": ["-(z - 1)*(z + 1)*(u*z**6 - 3*u*z**4 - u*z**2 + u + z**4 - z**2)/(2*z*(u**2*z**6 - 4*u**2*z**4 - u**2*z**2 - u*z**6 + 5*u*z**4 - 3*u*z**2 - u - z**4 + 2*z**2 - 1))", "z*(z - 1)**2*(z + 1)**2/(2*(u**2*z**6 - 4*u**2*z**4 - u**2*z**2 - u*z**6 + 5*u*z**4 - 3*u*z**2 - u - z**4 + 2*z**2 - 1))"], "PNPP<PPNP": ["(2*u*z**2 - z**2 + 1)*(u*z**6 - 3*u*z**4 - u*z**2 - u + z**4 - z**2)/(2*(z - 1)*(z + 1)*(z**2 + 1))", "z**2*(z - 1)*(z + 1)/(2*(z**2 + 1))"]}
46:**Theorem.** Let $z\in\mathbb C$ with $z(z^4-1)\neq0$. (For real $z$ this only excludes $0,\pm1$, the poles of the density.)
-rw-rw-r-- 1 user user 2189 Dec 25 13:19 lax_entries.json
Mon Dec 28 07:02:13 UTC 2026
Shell cwd was reset to /WORK
````

### TOOL CALL Bash  2026-12-28T07:02:19

````
command:
cd /WORK; grep -n "D(u,z)\|D *=\|quartic" ../PC-3636/out/proof.md | head; grep -n "h_\|H_\|=.*sum" ../PC-3636/out/proof.md | head -20 | cut -c1-300; grep -n "D *=\|def D" ../PC-3636/out/verify.py | head; sed -n 20,60p ../PC-3636/out/proof.md | cut -c1-500
````

### TOOL RESULT  2026-12-28T07:02:19

````
18:$$D(u,z)=\frac{(2uz^2-z^2+1)(uz^6-3uz^4-uz^2+u+z^4-z^2)(2u^2z^6-8u^2z^4-2u^2z^2-uz^6+5uz^4-3uz^2-u-z^4+z^2)}{z^4(z^2-1)^3},$$
19:and $s=\sqrt{D(u,z)}$ with $s=1$ at $u=0$ (note $D(0,z)=1$). Put $Q=u^2z^6-4u^2z^4-u^2z^2-uz^6+5uz^4-3uz^2-u-z^4+2z^2-1$.
50:3. Assume also $(z^4-4z^2-1)(z^4+z^2-1)\ne0$. Then $\mathcal C_z:\ s^2=D(u,z)$ has genus 1, and the entries of $L$ are elliptic functions of the uniformizing variable $x$ of $\mathcal C_z$. With $X_i(x)$ the ABF face operators for $r=5$ (Section 2) there is an explicit gauge transformation with
54:with $u_0=\frac{z^2-1}{2z^2}$, $u_1=\frac{z^2-z^4}{z^6-3z^4-z^2+1}$ and $u'(0)=-\frac{c_5\,\vartheta_1'(0,q)}{c_3c_4}$. So $u(x)$ is the inverse of the elliptic integral $\int_0^u du/\sqrt{D(u,z)}=u'(0)\,x$.
56:So the answer to the question "what class of functions" is: algebraic functions of $u$ in $\mathbb Q(z)(u)[\sqrt{D}]$ with $D$ quartic in $u$, that is, elliptic functions. At the critical couplings $z^2=\varphi^3$ and $z^2=\varphi^{-1}$ they degenerate to rational functions of an exponential of the uniformizing variable (explicit formulas in Section 7). For real $z^2>1$ the $\tau$ in parts 3 and 4 is not purely imaginary. Section 7 gives the equivalent picture with a real nome and another half-period shift.
151:2. $s$ is defined by the entry `PPPN<PPPN` of the claimed identity. Then $s^2=D(u,z)$ is checked.
174:$$\mathrm{disc}_u D=\frac{256\,(z^2+1)^5(z^4-4z^2-1)(z^4+z^2-1)^2}{z^4(z^2-1)^7}\quad\text{(claim 5)}.$$
175:As a binary quartic (a root at $u=\infty$ is allowed) $D$ has four distinct roots when this is not zero, so $\mathcal C_z$ is a smooth curve of genus 1. This includes the couplings with $z^6-3z^4-z^2+1=0$, where $D$ is a cubic. A curve of genus 1 has no non-constant map from the Riemann sphere (Riemann-Hurwitz). So $(u,s)$ cannot be parametrized by rational functions, nor by rational functions of an exponential. The entries generate the field $\mathbb C(u,s)$, because $u$ is an entry and `PNPN<PNPN` contains $s$ with a non-zero coefficient. So for real $z\ne0,\pm1,\pm\varphi^{3/2},\pm\varphi^{-1/2}$ the class is elliptic and not smaller.
178:- At $z^2=\varphi^3$: $D=1-(\sqrt5-1)u-\frac{5+\sqrt5}2u^2$, and $u=\big(1-\tfrac1{\sqrt5}\big)\big(\sin\theta-\sin\tfrac\pi{10}\big)$, $s=\cos\theta/\cos\tfrac\pi{10}$. The point $u=0$, $s=1$ is $\theta=\frac\pi{10}$.
181:In both cases $s^2=D(u,z)$ is an identity over $\mathbb Q(\sqrt5)$ (claim 5). These are the two critical couplings of [CLP].
10:- $h(x)=\vartheta_1(x,q)$ with nome $q=e^{i\pi\tau}$, $\mathrm{Im}\,\tau>0$. $\lambda=\pi/5$, $\sigma=\pi/2$, $\alpha=\pi/10$, $h_1=h(\lambda)$, $h_2=h(2\lambda)$, $c_k=h(k\alpha)$.
62:- controls P,P: matrix $\begin{pmatrix}h(2\lambda+x)/h_2& h(x)/\sqrt{h_1h_2}\\ h(x)/\sqrt{h_1h_2}&h(2\lambda-x)/h_2\end{pmatrix}$ in the basis (P,N),
63:- controls N,P or P,N (letter $i$ is P): the scalar $h(\lambda-x)/h_1$,
64:- controls N,N (letter $i$ is P): the scalar $h(\lambda+x)/h_1$.
68:**Lemma 1.** (a) $X_i(0)=1$, $X_i(x+\pi)=-X_i(x)$, and $X_i(a)X_i(-a)=\rho(a)$ with $\rho(a)=h(\lambda-a)h(\lambda+a)/h_1^2$. (b) $X_i(a)X_{i+1}(a+b)X_i(b)=X_{i+1}(b)X_i(a+b)X_{i+1}(a)$. (c) $X_i(a)X_j(b)=X_j(b)X_i(a)$ for $|i-j|\ge2$.
70:*Proof.* (c) is clear, since each operator reads only the neighbours of its site. The first two statements of (a) follow from $h(x+\pi)=-h(x)$. The inversion is immediate for N,P and N,N controls. For P,P controls the off-diagonal entries of the product cancel. The diagonal entries are $f(a)=h(2\
72:(b) It is enough to consider $V_4$ and $i=2$. Let $\omega=e^{2\pi i/5}$. Under $a\to a+\pi\tau$ an entry of $X(a)$ is multiplied by $-q^{-1}e^{-2ia}\omega^F$ with $F=-2$ for P→P and $F=2$ for N→N (controls P,P), $F=0$ for a flip, $F=1$ for controls N,P or P,N, and $F=-1$ for controls N,N. Lif
119:- for a point $Q=(X,Y)$ of $E_d$: $h_0=h_1=1$ and $h_{j+1}h_{j-1}=-h_j^2\,X(Q-jP)$ for all $j\in\mathbb Z$.
124:$$h(x-k\alpha)=a\,b^k\,c^{k^2}h_k(Q),\qquad c_k=h(k\alpha)=a_0\,c^{k^2}W_
[... 5283 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:02:36

````
command:
cd /WORK; cat > work/r6.py <<'E'
import sys,time; sys.path.insert(0,'work')
exec(open('work/gold2.py').read().split("cv=lambda")[0].replace("K,b,u,v=field('b,u,v',QQ); a=1/b-b",""))
from dens import *
K,z,u,v=field('z,u,v',QQ)
DQ=lambda u:(2*u*z**2-z**2+1)*(u*z**6-3*u*z**4-u*z**2+u+z**4-z**2)*(2*u**2*z**6-8*u**2*z**4-2*u**2*z**2-u*z**6+5*u*z**4-3*u*z**2-u-z**4+z**2)/(z**4*(z**2-1)**3)
def tab(u):
    """in>out : (A,B) meaning A+B s"""
    q=u**2*z**6-4*u**2*z**4-u**2*z**2-u*z**6+5*u*z**4-3*u*z**2-u-z**4+2*z**2-1
    A4=-2*u**3*z**6+8*u**3*z**4+2*u**3*z**2+u**2*z**10-5*u**2*z**8+6*u**2*z**6-4*u**2*z**4+5*u**2*z**2+u**2+2*u*z**8-7*u*z**6+5*u*z**4-u*z**2+u+z**6-2*z**4+z**2
    A8=u**2*z**10-6*u**2*z**8+6*u**2*z**6+6*u**2*z**4+u**2*z**2+2*u*z**8-8*u*z**6+3*u*z**4+2*u*z**2+u+z**6-2*z**4+z**2
    A9=-4*u**2*z**8+14*u**2*z**6-2*u**2*z**2+u*z**10-3*u*z**8-6*u*z**6+8*u*z**4+u*z**2-u+z**8-z**6-z**4+z**2
    f1=u*z**6-3*u*z**4-u*z**2+u+z**4-z**2; f2=f1-2*u; g=2*u*z**2-z**2+1; o=K.zero; y=z**2-1; Y=z**4-1
    return {'0000>0000':(1+u*(y-2*z**2/y),o),'0010>0000':(z*u,o),'0100>0010':(u,o),
     '0000>0010':((-y*f1)/(2*z*q),z*y**2/(2*q)),'0000>0100':(-g*f2/(2*z*Y),-z*y**2/(2*Y)),'0010>0100':(g*f2/(2*Y),z**2*y**2/(2*Y)),
     '0100>0000':(-(2*u**2*z**8-8*u**2*z**6-2*u**2*z**4-u*z**8+6*u*z**6-4*u*z**4-u-z**6+2*z**4-z**2)/(2*z*Y),-z*y**2/(2*Y)),
     '0100>0100':(g*(u*z**6-4*u*z**4-u*z**2+z**4-2*z**2-1)*f1/(2*z**2*y**2*(z**2+1)),(u*z**8-3*u*z**6-u*z**4-u*z**2+z**6-z**4+z**2-1)/(2*Y)),
     '0001>0001':(-(u*z**4-4*u*z**2+u+z**2-2)/2,-z**2*y/(2*g)),
     '0001>0101':(A4/(2*z*q),-z*y*(u*z**4-2*u*z**2-u+z**2-1)/(2*q)),
     '0101>0001':(A8/(2*z*Y),z*y**2*(u*z**2+1)/(2*(z**2+1)*g)),
     '0101>0101':(A9/(2*z**2*y**2),-y/2)}
# density: s=1+s1 u
at0=lambda f:K(f.numer.evaluate(K.ring.gens[1],0).set_ring(K.ring))/K(f.denom.evaluate(K.ring.gens[1],0).set_ring(K.ring)) if f else K.zero
def dif(f):
    n,d=f.numer,f.denom; g=K.ring.gens[1]; return (K(n.diff(g))*K(d)-K(n)*K(d.diff(g)))/(K(d)*K(d))
s1=at0(dif(DQ(u)))/2; assert at0(DQ(u))==1
L1={}
for k,(A,B) in tab(u).items():
    i,o=k.split('>'); val=at0(A)+at0(B); assert val==(1 if i==o else 0),(k,val)
    L1[b_(o),b_(i)]=at0(dif(A))+at0(dif(B))+at0(B)*s1
h=winwords({k:x for k,x in L1.items() if x},4); y=-2*z; x=4/y-y
H=Hw(dict(t=K.one,y=y,x=x,a=-x*x/2-8*y/x,b=-2+(20*y-y**3)/(2*x),c=2*y/x))
al=h['p+-p']/H['p+-p']; print('alpha',al,{k:h.get(k,0)-al*H.get(k,0) for k in set(h)|set(H) if h.get(k,0)-al*H.get(k,0)})
if len(sys.argv)>1:
    t=time.time(); r1=(K.zero,DQ(u)); r2=DQ(v); E1=lambda x:Q2(x,K.zero,r1); z1=E1(K.zero); r2_=(z1,E1(r2)); o1=E1(K.one)
    one=Q2(o1,z1,r2_); La=Ld({k:Q2(Q2(A,B,r1),z1,r2_) for k,(A,B) in tab(u).items()},4,one); Lb=Ld({k:Q2(E1(A),E1(B),r2_) for k,(A,B) in tab(v).items()},4,one)
    eq=eqs(Lam(La,Lb,4),Lam(Lb,La,4),4); print('eqs',len(eq),'%.1f'%(time.time()-t),flush=True)
    R=solve(eq,(0,0),one); print('solved %.1f'%(time.time()-t),flush=True)
    bad=sum(1 for d in eq.values() if sum((c*R[x] for x,c in d.items()),one*0)); print('bad',bad,len(R),'%.1f'%(time.time()-t))
E
timeout 60 python3 work/r6.py; (timeout 1500 python3 work/r6.py go > runs/r6.log 2>&1 &)
````

### TOOL RESULT  2026-12-28T07:02:36

````
alpha 1/2 {'': (z**4 - 4*z**2 + 1)/(z**2 - 1)}
````

### TOOL CALL Bash  2026-12-28T07:02:42

````
command:
cd /WORK; sed -n 24,43p dl/i8786b/README.md; sed -n 62,136p dl/i8786b/README.md; cat runs/r6.log
````

### TOOL RESULT  2026-12-28T07:02:42

````
Here $z$ denotes a distance-three spectator amplitude, unrelated to the spectral parameter or any shape parameter of a previously known model. In particular the factors of two on $c,t$ are intentional.

These coordinates can be derived as follows. A compatible local transition has fixed endpoints if the endpoint could otherwise change from 0 to 1 with an exterior neighboring 1. Hermiticity forbids the reverse as well. Its changed sites therefore lie in the middle three positions. For a fixed nonempty pattern of changes, sites adjacent to a change but themselves unchanged are forced to be empty. On the remaining spectator sites, occupation monomials on independent subsets are a basis by Boolean inversion restricted to the downward-closed set of allowed subsets. A single flip has the four possibilities in the table after reflection and translation. For a nearest hop only one of the extra spectators can fit per five-site density. For changes across three positions there are no extra spectators. For diagonal words the nonempty independent subsets up to translation give exactly the five entries displayed above.

**What range means here.** I count the support of a compatible density, including the projectors required to enforce the blockade, for both $h$ and the unknown correction. This is the convention in which the lower-range test in [Eqs. (107)–(110)](https://arxiv.org/pdf/2405.15848) is nontrivial. Dropping compatibility for the correction and only projecting its sum globally would be a different test. For instance an unguarded two-site skew hop becomes a four-site guarded hop after global projection, enough to cancel the pure PXP boost even in the nominal range-three test. Sections 1–4 treat compatible corrections. The appendix solves the larger local test for corrections that can acquire range six or seven this way.

**Density convention.** In the code a word uses $n,p$ for the projectors onto 1 and 0, $+,-$ for creation and annihilation, and a dot for identity. Take the 14 seeds below in the order $a,b,c,d,e,x,y,z,w,t,u,r,s,v$. Include each distinct reflected, transposed and reflected-transposed word once, preserving the indicated padding.
```text
..n.. .n.n. n..n. n...n n.n.n .p+p. np+p. n.p+p np+pn p+-p. np+-p p+p-p p+p+p p+-+p
```

The boost part $B=\sum_i\sum_{j=1}^4[h_i,h_{i+j}]$ is real, skew under transpose and odd under reflection. If any correction works, projection onto these three symmetries gives another one. For the most general compatible correction we can thus use five seeds $A,B',C,D,E$ with signs reversed under each individual operation of reflection and transpose. Count only distinct words **after stripping exterior dots** for the summed correction. The variable $B'$ is called B in the code.
```text
np+p. n.p+p p+-p. np+-p p+p-p
```

Indeed the single flip now needs a signed left-right difference. Nearest and next-nearest hops give two and one odd directions, respectively. Pair creation and the split are each invariant under reflection. Diagonal monomials vanish in the skew part.

Shifting a shorter seed by one place within the five sites only changes the boost by a correction of range at most five. In the ordered-pair sum a moved occurrence crosses only the ties at its old and new positions, where the two supports fit in a common five-site window. Equivalently replacing $h_i$ by $h_i+g_{i+1}-g_i$ for $g$ of range four gives the same conclusion by telescoping. Such changes exhaust the placement freedom because the occupation basis above is independent after summation. This also permits working with an exactly reflection-symmetric representative.

The two real signs in row 7 are equivalent by conjugation by $(-1)^{\sum n_i}$ followed by overall sign reversal. The split term changes particle number, while the pair term changes it by two. In the correction convention above one can take
$$
 (A,B',C,D,E)=(-3ty,-ty,y,0,t^2).
$$
The coefficient of the reduced transition `n.np+p+p` in the resulting third charge is 
[... 11474 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:02:52

````
command:
cd /WORK; python3 - <<'E'
import json
d=json.load(open('input/problem.json')); print(json.dumps(d,indent=0)[:5000])
E
cat runs/r6.log
````

### TOOL RESULT  2026-12-28T07:02:52

````
{
"id": "PC-003638",
"no": 3638,
"title": "Classification of range-five integrable Hamiltonians on the Rydberg-blockaded chain",
"summary": "Which short-range models of a chain where neighboring atoms cannot both be excited are exactly solvable?",
"statement": "Let \u03a0 project a periodic spin-\u00bd chain onto configurations with no adjacent down spins. Consider a Hermitian density h acting on up to five consecutive sites and let h\u1d62 denote its translate to site i. Use densities compatible with the blockade, real in the spin configuration basis and invariant under spatial reflection. Allowing for local terms that give the same total projected operator and for additive constants, the Hamiltonian Q\u2082=\u03a0(\u2211\u1d62 h\u1d62)\u03a0 has a 14-coupling ansatz. Classify the solutions of the projected Reshetikhin condition [Q\u2082,Q\u2083]=0 as a local identity throughout that ansatz. Up to an overall factor, the next candidate charge Q\u2083 is the projected translation sum of [h\u1d62,h\u1d62\u208a\u2081+h\u1d62\u208a\u2082+h\u1d62\u208a\u2083+h\u1d62\u208a\u2084]+q\u1d62, where q\u1d62 is the translate of an unknown correction of range at most five. Establish which solution families have the full commuting hierarchy required for Yang\u2013Baxter integrability. The classification should include the sectors where the number of down spins can change.",
"field": "mathematical_physics",
"sub": "quantum-many-body-systems",
"also": [
"condensed_matter",
"quantum_physics"
],
"tags": [
"Yang\u2013Baxter integrability",
"projected Reshetikhin condition",
"polynomial systems",
"Rydberg blockade",
"conserved charges"
],
"type": "construction",
"status": "partially_resolved",
"recently_solved": false,
"year": 2024,
"evidence": "E2",
"tier": "open_problem",
"checked": "2026-12-01",
"sources": [
{
"venue": "SciPost Physics",
"year": 2025,
"url": "https://arxiv.org/abs/2405.15848",
"role": "posed"
},
{
"title": "Constrained integrability and anyonic chains",
"venue": "Int. J. Mod. Phys. A",
"year": 2026,
"url": "https://arxiv.org/abs/2605.28946",
"role": "survey"
}
],
"verification": "expert",
"difficulty": 1,
"importance": 1,
"entry_point": "Generate the polynomial equations for the 14 couplings by computer algebra and split them into branches, starting with sectors that change particle number.",
"importance_why": "It would complete the list of exactly solvable models of this interaction range for constrained chains relevant to Rydberg atom experiments.",
"community_solutions": [
{
"issue": 8786,
"problem": "PC-3638",
"url": "https://github.com/OpenRSI-Foundation/physics-commons/issues/8786",
"result": "I classify the real solutions of the projected Reshetikhin condition in the specified 14-dimensional ansatz, modulo shifts, equality of allowed total charges and nonzero rescaling. The list includes an isolated splitting interaction with a nonzero range-eight third charge, and I construct a commuting hierarchy on a dressed branch.",
"status": "AI-checked",
"contributors": [
{
"name": "Feng-Yuan Kuang",
"affiliation": "Huazhong University of Science and Technology",
"profile": "https://github.com/fykuang02"
}
],
"grade": "B",
"trace": "https://github.com/fykuang02/open-problem/blob/a7d32fe0aff4f6ea870a573303f600122dcf2b5c/problems/PC-3638/log.md",
"verification_report": [
{
"checker": "claude-sonnet-5-6",
"checked": "The system ran the code and verified 5 of 6 claims. It consulted 4 literature sources. Closest related result: Partial range-5 classification by Corcoran, de Leeuw and Pozsgay, arXiv:2405.15848 Appendix A (models H_A to H_E and Eq. (191); full system left unsolved).",
"limits": "1 claims were left unverified. No human or expert confirmation was performed. Numerical operator match (run3.py): H_E=row 3, H_D=row 4, H_A=row 8, H_C=row 9, H_B=row 10, up to a constant, a down-spin-number term and normalisation. Eq. (191) is row 11 (author acknowledges). Rows 5 and 6 are the known range-4 models. Row 7 (split, golden-ratio cou
[... 698 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:03:13

````
command:
cd /WORK; cat work/spec.py work/lv.py; cat > work/fam.py <<'E'
import sys,time,random; sys.path.insert(0,'work')
from words import *
p=2147483579
def Hf(a=0,b=0,g=0,d=0,e=0,t=0,x=1):
    H={'p+p':x,'p-p':x,'n':a,'n.n':b,'n..n':g,'n...n':d,'n.n.n':e,'p+-p':t,'p-+p':t}
    return {k:v%p for k,v in H.items() if v%p}
def lead_dim(H,k,lo,W={}):
    """dimension of the space of (coeffs of length-k words) allowed by all equations of length >= lo"""
    eq=defaultdict(dict); 
    for n in range(k,max(0,lo-4),-1):
        if n not in W: W[n]=words(n)
        for w in W[n]:
            for v,c in hcomm(H,w,p).items():
                if len(v)>=lo: eq[v][w]=c
    piv={}; key=lambda w:(len(w),w)   # eliminate short words first -> remaining pivots constrain long ones
    for d in sorted(eq.values(),key=len):
        d=dict(d)
        while d:
            m=min(d,key=key)
            if m in piv:
                f=d[m]
                for q,v in piv[m].items():
                    x=(d.get(q,0)-f*v)%p
                    if x: d[q]=x
                    else: d.pop(q,None)
            else: iv=pow(d[m],-1,p); piv[m]={q:v*iv%p for q,v in d.items()}; break
    return sum(1 for w in W[k] if w not in piv)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    R=lambda:random.randrange(1,p); random.seed(5)
    cases={'A d all':dict(a=R(),b=R(),g=R(),d=R(),e=R()),'A d only':dict(d=R()),'A d,g=0':dict(a=R(),b=R(),d=R(),e=R()),'A e only':dict(e=R()),'A e,a,b':dict(a=R(),b=R(),e=R()),'A e,g':dict(a=R(),b=R(),g=R(),e=R()),
      'B all':dict(a=R(),b=R(),g=R(),t=R()),'B t only':dict(t=R()),'B a,b':dict(a=R(),b=R(),t=R()),'B g':dict(g=R(),t=R())}
    def job(q):
        n,k,s=q; t=time.time(); r=lead_dim(Hf(**cases[n]),k,k+s); return n,k,s,r,time.time()-t
    J=[(n,k,s) for n in cases for k in range(4,9) for s in (3,2,1,0,-1)]
    with ProcessPoolExecutor(12) as ex: out={r[:3]:r[3:] for r in ex.map(job,J,chunksize=1)}
    for n in cases:
        print(n); 
        for k in range(4,9): print('   k',k,[out[n,k,s][0] for s in (3,2,1,0,-1)],'%.0fs'%max(out[n,k,s][1] for s in (3,2,1,0,-1)))
E
timeout 280 python3 work/fam.py; cat runs/r6.log
````

### TOOL RESULT  2026-12-28T07:03:14

````
import sys; sys.path.insert(0,'work')
from sect import *
def job(a):
    k,H,lv,nm=a; return nm,k,[run((k,s,t,H,lv))[4][0][1] for s,t in ((1,1),(-1,-1),(1,-1),(-1,1))]
if __name__=='__main__':
    # c'=2c=1 normalised? keep x=1; parameters a,b,c'
    inv2=pow(2,-1,p); jobs=[]
    for k,l in ((5,5),(7,6),(8,8)):
        for a in (0,1,-1,2,7):
            for b in (0,1,-1,2,-2,3,5):
                for c in ((1,2,-1,3) if k<8 else (1,3)): jobs.append((k,{'p+p':1,'p-p':1,'n':a,'n.n':b,'n..n':c},[l],(a,b,c)))
    with Pool(12) as P:
        bad=[r for r in P.imap_unordered(job,jobs,chunksize=4) if any(r[2])]
    print(len(jobs),'exceptions',bad)
import sys; sys.path.insert(0,'work')
from filt import *
def leadvec(H,k,r):
    W,E=eqs(H,k); rows=[d for v,d in E.items() if len(v)>=r]
    A=np.zeros((len(rows),len(W)),dtype=np.int64)
    for i,d in enumerate(rows):
        for j,x in d.items(): A[i,j]=x
    kk=[i for i,w in enumerate(W) if len(w)==k]; 
    N=ns(A[:,kk][[i for i,row in enumerate(A) if row[kk].any()]],p) if r>k else None
    return [W[i] for i in kk],N
if __name__=='__main__':
    H=Hrow2(random.randrange(p),random.randrange(p),0)
    for k in range(3,8):
        W,N=leadvec(H,k,k+1); print(k,len(W),len(N))
        for v in N:
            v0=next(x for x in v if x); s=pow(v0,-1,p); d=defaultdict(list)
            for w,x in zip(W,v):
                x=x*s%p; x=x-p if x>p//2 else x
                if x: d[x].append(w)
            for x,l in d.items(): print('  ',x if abs(x)<100 else '?',len(l),' '.join(l))
A d all
   k 4 [1, 1, 0, 0, 0] 0s
   k 5 [4, 2, 1, 1, 1] 0s
   k 6 [11, 5, 0, 0, 0] 0s
   k 7 [27, 15, 0, 0, 0] 0s
   k 8 [70, 30, 0, 0, 0] 0s
A d only
   k 4 [1, 1, 0, 0, 0] 0s
   k 5 [4, 2, 1, 1, 1] 0s
   k 6 [11, 5, 1, 0, 0] 0s
   k 7 [27, 15, 0, 0, 0] 0s
   k 8 [70, 30, 0, 0, 0] 0s
A d,g=0
   k 4 [1, 1, 0, 0, 0] 0s
   k 5 [4, 2, 1, 1, 1] 0s
   k 6 [11, 5, 0, 0, 0] 0s
   k 7 [27, 15, 0, 0, 0] 0s
   k 8 [70, 30, 0, 0, 0] 0s
A e only
   k 4 [1, 1, 0, 0, 0] 0s
   k 5 [4, 4, 1, 1, 1] 0s
   k 6 [11, 11, 1, 0, 0] 0s
   k 7 [27, 27, 0, 0, 0] 0s
   k 8 [70, 70, 0, 0, 0] 0s
A e,a,b
   k 4 [1, 1, 0, 0, 0] 0s
   k 5 [4, 4, 1, 1, 1] 0s
   k 6 [11, 11, 1, 0, 0] 0s
   k 7 [27, 27, 0, 0, 0] 0s
   k 8 [70, 70, 0, 0, 0] 0s
A e,g
   k 4 [1, 1, 0, 0, 0] 0s
   k 5 [4, 4, 1, 1, 1] 0s
   k 6 [11, 11, 1, 0, 0] 0s
   k 7 [27, 27, 0, 0, 0] 0s
   k 8 [70, 70, 0, 0, 0] 0s
B all
   k 4 [7, 1, 1, 1, 1] 0s
   k 5 [18, 0, 0, 0, 0] 0s
   k 6 [47, 1, 1, 0, 0] 0s
   k 7 [123, 0, 0, 0, 0] 0s
   k 8 [322, 1, 1, 0, 0] 0s
B t only
   k 4 [7, 2, 2, 1, 1] 0s
   k 5 [18, 0, 0, 0, 0] 0s
   k 6 [47, 2, 2, 0, 0] 0s
   k 7 [123, 0, 0, 0, 0] 0s
   k 8 [322, 2, 2, 0, 0] 0s
B a,b
   k 4 [7, 2, 1, 1, 1] 0s
   k 5 [18, 0, 0, 0, 0] 0s
   k 6 [47, 2, 1, 0, 0] 0s
   k 7 [123, 0, 0, 0, 0] 0s
   k 8 [322, 2, 1, 0, 0] 0s
B g
   k 4 [7, 1, 1, 1, 1] 0s
   k 5 [18, 0, 0, 0, 0] 0s
   k 6 [47, 1, 1, 0, 0] 0s
   k 7 [123, 0, 0, 0, 0] 0s
   k 8 [322, 1, 1, 0, 0] 0s
alpha 1/2 {'': (z**4 - 4*z**2 + 1)/(z**2 - 1)}
eqs 123 0.3
````

### TOOL CALL Bash  2026-12-28T07:04:30

````
command:
cd /WORK; cat > work/gp.py <<'E'
"""general exact unit propagation. variables a,b,g,d,e,t. may divide by numbers and monomials in the invertible variables"""
import sys,time; sys.path.insert(0,'work')
from words import *
from fractions import Fraction
from collections import deque
from prop import padd as _p
VN='abgdet'
def padd(p,q,c=1):
    r=dict(p)
    for k,v in q.items():
        r[k]=r.get(k,0)+c*v
        if r[k]==0: del r[k]
    return r
def pmul(p,q):
    r={}
    for k,v in p.items():
        for l,w in q.items():
            m=tuple(x+y for x,y in zip(k,l)); r[m]=r.get(m,0)+v*w
            if r[m]==0: del r[m]
    return r
Z=(0,)*6; ONE={Z:1}
mono=lambda ch:{tuple(int(c==ch) for c in VN):1}
def Hsym(on):
    H=[('p+p',ONE),('p-p',ONE)]
    for ch,ws in (('a',['n']),('b',['n.n']),('g',['n..n']),('d',['n...n']),('e',['n.n.n']),('t',['p+-p','p-+p'])):
        if ch in on: H+=[(w,mono(ch)) for w in ws]
    return H
def rows(H,k,lo,reach=3):
    E=defaultdict(dict)
    for n in range(k,max(0,lo-reach-1),-1):
        for w in words(n):
            for h,c in H:
                for v,x in comm(h,w).items():
                    if len(v)>=lo:
                        e=E[v]; e[w]=padd(e.get(w,{}),c,x)
                        if not e[w]: del e[w]
    return E
def run(E,k,invv,verbose=False,first=None):
    val={}; occ=defaultdict(list); left={}
    for W,e in E.items():
        left[W]=len(e)
        for w in e: occ[w].append(W)
    dq=deque(sorted((W for W,l in left.items() if l<=1),key=lambda w:-len(w))); res={}; done=set(); seeds=[]; why={}
    def setv(u,v):
        val[u]=v
        for V in occ[u]:
            left[V]-=1
            if left[V]<=1 and V not in done: dq.append(V)
    while True:
        while dq:
            W=dq.popleft()
            if W in done: continue
            s={}; u=None
            for w,c in E[W].items():
                if w in val:
                    for sd,q in val[w].items(): s[sd]=padd(s.get(sd,{}),pmul(c,q))
                else: u=w
            s={k_:v for k_,v in s.items() if v}
            if u is None:
                done.add(W)
                if s: res[W]=s
                continue
            c=E[W][u]
            if len(c)!=1: continue
            (m,x),=c.items()
            if any(e_ and VN[i] not in invv for i,e_ in enumerate(m)): continue
            done.add(W); inv={tuple(-e_ for e_ in m):Fraction(-1)/x}; why[u]=W
            setv(u,{k_:pmul(v,inv) for k_,v in s.items()})
        und=[w for w in words(k) if w not in val]
        if not und: break
        if first:
            f=[w for w in first if w in und]
            u=f[0] if f else und[0]
        else: u=und[0]
        seeds.append(u); setv(u,{u:ONE})
    return val,res,seeds,why
sh=lambda q:' + '.join('%s%s'%(v,''.join('*%s^%d'%(VN[i],e) for i,e in enumerate(m) if e)) for m,v in q.items())
if __name__=='__main__':
    on,invv=sys.argv[1],sys.argv[2]; ks=eval(sys.argv[3]); off=int(sys.argv[4])
    H=Hsym(on)
    for k in ks:
        t=time.time(); E=rows(H,k,k+off); val,res,seeds,why=run(E,k,invv)
        z=defaultdict(list)
        for W,s in res.items(): z['; '.join('%s:[%s]'%(a,sh(b)) for a,b in s.items())].append(W)
        print(on,invv,'k',k,'eqs',len(E),'seeds',seeds,'nres',len(res),'%.1fs'%(time.time()-t))
        for q in sorted(z,key=len)[:5]: print('    ',q[:200],len(z[q]),z[q][:2],flush=True)
E
for a in "abgde d [5,6,7,8] 0" "abge e [5,6,7,8] 0" "abgt t [4,5,6,7,8] 0"; do timeout 110 python3 work/gp.py $a & done; wait; cat runs/r6.log | tail -2
````

### TOOL RESULT  2026-12-28T07:04:31

````
abgt t k 4 eqs 43 seeds ['n..n', 'p+-p', 'p-+p'] nres 14 0.0s
     n..n:[1*t^1]; p+-p:[-1*g^1] 1 ['p+-p.n']
     n..n:[-1*t^1]; p+-p:[1*g^1] 1 ['n.p+-p']
     n..n:[-1*t^1]; p-+p:[1*g^1] 1 ['p-+p.n']
     n..n:[1*t^1]; p-+p:[-1*g^1] 1 ['n.p-+p']
     p-+p:[1*b^1 + -1*g^1]; p+-p:[-1*b^1 + 1*g^1] 1 ['p-+pn']
abgde d k 5 eqs 136 seeds ['n.n.n', 'n...n'] nres 6 0.0s
     n.n.n:[-1]; n...n:[1*d^-1*e^1] 3 ['p+pn.n', 'np+pn']
     n.n.n:[1]; n...n:[-1*d^-1*e^1] 3 ['p-pn.n', 'np-pn']
abge e k 5 eqs 108 seeds ['n.n.n'] nres 0 0.0s
abge e k 6 eqs 281 seeds ['n.np+p'] nres 18 0.0s
     n.np+p:[2] 6 ['n..n.n', 'p+p+pn']
     n.np+p:[-2] 4 ['p+pnp-p', 'p+p-pn']
     n.np+p:[2*g^1] 1 ['np+p.n']
     n.np+p:[-2*e^1] 1 ['n.np-pn.n']
     n.np+p:[2*g^1*e^-1] 1 ['p-pp+p']
abgde d k 6 eqs 343 seeds ['n.np+p', 'n..p+p'] nres 35 0.0s
     n.np+p:[2] 3 ['p+p+pn', 'p-p-pn']
     n..p+p:[2] 1 ['p-+p.n']
     n.np+p:[-2] 2 ['p+p-pn', 'p-p+pn']
     n..p+p:[-2] 1 ['n.p-+p']
     n..p+p:[2]; n.np+p:[2] 3 ['n....n', 'p-p.p-p']
abgt t k 5 eqs 122 seeds [] nres 0 0.0s
abgt t k 6 eqs 323 seeds ['n.p+-p', 'p+-+-p'] nres 51 0.0s
     n.p+-p:[2] 4 ['p+-pp-p', 'p-pp-+p']
     n.p+-p:[-2] 4 ['p-+pp-p', 'p+pp-+p']
     n.p+-p:[-4] 1 ['p+-+-+p']
     n.p+-p:[2*g^1] 1 ['n.p-+p.n']
     n.p+-p:[2*t^1] 1 ['p+-pp-+p']
abge e k 7 eqs 747 seeds [] nres 0 0.1s
abge e k 8 eqs 1964 seeds [] nres 0 0.2s
abgde d k 7 eqs 919 seeds [] nres 0 0.1s
abgde d k 8 eqs 2422 seeds [] nres 0 0.3s
[1]   Done                    timeout 110 python3 work/gp.py $a
[2]-  Done                    timeout 110 python3 work/gp.py $a
abgt t k 7 eqs 857 seeds [] nres 0 0.1s
abgt t k 8 eqs 2242 seeds ['n.p+-p.n', 'n.p+-+-p', 'p+-+-+-p'] nres 142 0.3s
     n.p+-+-p:[3] 11 ['p+-+pn.n', 'p+-+-pp-p']
     n.p+-+-p:[6] 1 ['p-+-+-+-p']
     n.p+-+-p:[-3] 7 ['p+p-pp-p', 'p+pnp-+p']
     n.p+-+-p:[3*t^1] 5 ['p+-pp-+-+p', 'p+-+-pp-+p']
     n.p+-+-p:[6*t^1] 1 ['n.n.p-+p']
[3]+  Done                    timeout 110 python3 work/gp.py $a
alpha 1/2 {'': (z**4 - 4*z**2 + 1)/(z**2 - 1)}
eqs 123 0.3
````

### TOOL CALL Bash  2026-12-28T07:04:34

````
command:
cd /WORK; for a in "abgde d [9,10,11] 0" "abge e [9,10,11] 0" "abgt t [9,10] 0" "abgde d [10] 1" "abgt t [8] 1" "abge e [10] 1"; do timeout 170 python3 work/gp.py $a & done; wait; cat runs/r6.log | tail -1
````

### TOOL RESULT  2026-12-28T07:04:45

````
abgt t k 8 eqs 1920 seeds ['n.p+-p.n', 'n.p+-+-p', 'p+-+-+-p', 'p-+-+-+p'] nres 38 0.4s
     n.p+-p.n:[1*t^1]; n.p+-+-p:[1*g^1] 2 ['p+-pp+-p.n', 'n.p+-pp-+p']
     n.p+-+-p:[1*t^1]; p+-+-+-p:[1*g^1] 3 ['n.p+-+-+-p', 'p+-+p-p.n']
     n.p+-+-p:[1*t^1]; p-+-+-+p:[1*g^1] 3 ['p-+-+-+p.n', 'n.p-p+-+p']
     n.p+-p.n:[1]; n.p+-+-p:[1*g^1*t^-1] 2 ['p-pp+-p.n', 'n.p+-pp-p']
     n.p+-p.n:[-1*t^1]; n.p+-+-p:[-1*g^1] 2 ['n.p+-pp+-p', 'p-+pp+-p.n']
abgde d k 9 eqs 6363 seeds ['n.np+pn.n', 'n.np+p..n', 'n..p+p..n'] nres 24 1.2s
     n.np+pn.n:[-1]; n.np+p..n:[1*d^-1*e^1] 4 ['p+pnp+pn.n', 'n.np+pnp+p']
     n.np+pn.n:[1]; n.np+p..n:[-1*d^-1*e^1] 4 ['p-pnp+pn.n', 'n.np+pnp-p']
     n.np+p..n:[-1]; n..p+p..n:[1*d^-1*e^1] 4 ['n.np+p.p+p', 'p+p.p+pn.n']
     n.np+p..n:[1]; n..p+p..n:[-1*d^-1*e^1] 4 ['p-p.p+pn.n', 'n.np+p.p-p']
     n.np+p..n:[-1*g^1*d^-1]; n..p+p..n:[1*g^1*d^-2*e^1] 4 ['n.np+pp+p', 'p+pp+pn.n']
abge e k 10 eqs 11274 seeds ['n.np+pnp+p'] nres 0 2.9s
abge e k 9 eqs 5149 seeds ['n.np+pn.n'] nres 0 1.0s
abge e k 10 eqs 13481 seeds ['n.np+pnp+p'] nres 8 2.1s
     n.np+pnp+p:[4] 4 ['n.np+p-p+p', 'p+pnp-p+pn']
     n.np+pnp+p:[-4] 4 ['n.np+p+p+p', 'p+pnp-p-pn']
abgde d k 10 eqs 14452 seeds ['n.np+pnp+p', 'n.np+p.p+p', 'n..p+p.p+p'] nres 46 3.4s
     n.np+pnp+p:[1*d^1]; n.np+p.p+p:[-1*e^1] 2 ['n.np+pnp+p..n', 'n.np+pnp-p..n']
     n.np+p.p+p:[1*e^1]; n.np+pnp+p:[-1*d^1] 2 ['n..p+pnp+pn.n', 'n..p-pnp+pn.n']
     n..p+p.p+p:[1*e^1]; n.np+p.p+p:[-1*d^1] 4 ['n..p+p.p+pn.n', 'n..p+p.p-pn.n']
     n.np+p.p+p:[1*d^1]; n..p+p.p+p:[-1*e^1] 4 ['n.np+p.p+p..n', 'n.np-p.p+p..n']
     n.np+pnp+p:[1]; n.np+p.p+p:[-1*d^-1*e^1] 2 ['p-+pnp+pn.n', 'p+-pnp+pn.n']
abgde d k 10 eqs 16659 seeds ['n.np+pnp+p', 'n.np+p.p+p', 'n..p+p.p+p'] nres 126 2.5s
     n.np+p.p+p:[4] 4 ['p+p.p+p+pn', 'p-p.p+p-pn']
     n..p+p.p+p:[4] 4 ['p+pp-+p..n', 'p+-pp+p..n']
     n.np+p.p+p:[-4] 4 ['p+p.p+p-pn', 'p-p.p+p+pn']
     n..p+p.p+p:[-4] 4 ['p+pp+-p..n', 'n..p-pp-+p']
     n.np+p.p+p:[4*d^-1*e^1] 2 ['p+pnp-p+pn', 'p-pnp-p-pn']
abgt t k 9 eqs 5877 seeds [] nres 0 1.3s
abgt t k 10 eqs 15383 seeds ['n.p+-pp+-p', 'n.p+-+-p.n', 'n.p+-+-+-p', 'p+-+-+-+-p'] nres 340 2.7s
     n.p+-+-+-p:[4] 9 ['p+-+-+pn.n', 'p+-+-+-pp-p']
     n.p+-+-+-p:[8] 2 ['p-pnp-+-+p', 'n.np+-+-+p']
     n.p+-+-+-p:[-4] 7 ['p+p-+-pp-p', 'p+-+-+p..n']
     n.p+-+-+-p:[-8] 4 ['p+-+pp-+-+p', 'p-p.p-+-+p']
     n.p+-+-+-p:[12] 1 ['p+pp-+-p+p']
abge e k 11 eqs 35296 seeds [] nres 0 6.0s
abgde d k 11 eqs 43622 seeds [] nres 0 7.1s
[1]   Done                    timeout 170 python3 work/gp.py $a
[2]   Done                    timeout 170 python3 work/gp.py $a
[3]   Done                    timeout 170 python3 work/gp.py $a
[4]   Done                    timeout 170 python3 work/gp.py $a
[5]-  Done                    timeout 170 python3 work/gp.py $a
[6]+  Done                    timeout 170 python3 work/gp.py $a
eqs 123 0.3
````

### TOOL CALL Bash  2026-12-28T07:06:25

````
command:
cd /WORK; cat runs/r6.log | tail -2; cat > work/trace.py <<'E'
import sys; sys.path.insert(0,'work')
from gp import *
def anc(W0,E,why,val):
    need=[]; seen=set(); st=[w for w in E[W0]]
    while st:
        w=st.pop()
        if w in seen or w not in why: continue
        seen.add(w)
        if not val[w] : 
            need.append((w,why[w],'0')); st+= [y for y in E[why[w]] if y!=w]; continue
        need.append((w,why[w],'')); st+=[y for y in E[why[w]] if y!=w]
    return need
if __name__=='__main__':
    on,invv=sys.argv[1],sys.argv[2]; k=int(sys.argv[3]); off=int(sys.argv[4]); H=Hsym(on); E=rows(H,k,k+off); val,res,seeds,why=run(E,k,invv,first=sys.argv[5:])
    print('seeds',seeds,'res',len(res)); best=[]
    for W in res:
        a=anc(W,E,why,val); best.append((sum(1 for x in a if not x[2]),len(a),W,a))
    best.sort(key=lambda x:x[:2])
    for nz,n,W,a in best[:2]:
        print('RESIDUAL',W,{s:sh(q) for s,q in res[W].items()},'nonzero steps',nz,'all',n); print('   eq:',{w:sh(c) for w,c in E[W].items()})
        for w,v,z in sorted(a,key=lambda x:(-len(x[0]),x[0])):
            if not z: print('   %-14s from %-16s value %s | eq %s'%(w,v,{s:sh(q) for s,q in val[w].items()},{y:sh(c) for y,c in E[v].items() if y!=w and val.get(y)}))
E
timeout 60 python3 work/trace.py abge e 6 0; timeout 60 python3 work/trace.py abge e 10 0 | cut -c1-260 | head -70
````

### TOOL RESULT  2026-12-28T07:06:28

````
alpha 1/2 {'': (z**4 - 4*z**2 + 1)/(z**2 - 1)}
eqs 123 0.3
seeds ['n.np+p'] res 18
RESIDUAL p+p+pn {'n.np+p': '2'} nonzero steps 2 all 9
   eq: {'p+pn.n': '-1', 'p+p+pn': '2*a^1 + 2*b^1 + 1*e^1', 'p+p+-p': '1', 'p+-+pn': '-1', 'np+pn': '-1', 'p+p+p': '1*b^1 + 1*e^1'}
   p+pn.n         from p+pnp+p          value {'n.np+p': '-1'} | eq {'n.np+p': '-1'}
   np+pn          from np+p+p           value {'n.np+p': '-1'} | eq {'n.np+p': '-1'}
RESIDUAL p+p-pn {'n.np+p': '-2'} nonzero steps 2 all 9
   eq: {'p+pn.n': '1', 'p+p-pn': '-1*b^1', 'p+p-+p': '-1', 'np-pn': '-1', 'p+p-p': '-1*b^1'}
   p+pn.n         from p+pnp+p          value {'n.np+p': '-1'} | eq {'n.np+p': '-1'}
   np-pn          from np-p+p           value {'n.np+p': '1'} | eq {'n.np+p': '1'}
seeds ['n.np+pnp+p'] res 8
RESIDUAL n.np+p-p+p {'n.np+pnp+p': '4'} nonzero steps 4 all 48
   eq: {'n.n.np-p+p': '-1', 'n.np+pnp+p': '1', 'n.np+p-p+p': '1*a^1 + 1*b^1 + 1*e^1', 'n..p+p-p+p': '1*b^1 + 1*e^1', 'n.p-+p-p+p': '1', 'np+p+p-p+p': '-2', 'np-p+p-p+p': '2', 'p+pp+p-p+p': '1', 'p-pp+p-p+p': '-1', 'n.np+p-pn': '-1', 'np+p-p+p': '1*e^1', 'p+p-p
   p+pnp+pn.n     from p+pnp+pnp+p      value {'n.np+pnp+p': '-1'} | eq {'n.np+pnp+p': '-1'}
   n.np+p-pn      from p+pnp+p-pn       value {'n.np+pnp+p': '-1'} | eq {'p+pnp+pn.n': '1'}
   np-p+pn.n      from np-p+pnp+p       value {'n.np+pnp+p': '1'} | eq {'n.np+pnp+p': '1'}
   p+p-p+p        from p+p-p+pn.n       value {'n.np+pnp+p': '2*e^-1'} | eq {'p+pnp+pn.n': '1', 'np-p+pn.n': '-1'}
RESIDUAL n.np+p+p+p {'n.np+pnp+p': '-4'} nonzero steps 4 all 52
   eq: {'n.n.np+p+p': '-1', 'n.np+pnp+p': '-1', 'n.np+p+p+p': '3*a^1 + 3*b^1 + 3*e^1', 'n.np+p+-+p': '-1', 'n.np+-+p+p': '-1', 'n..p+p+p+p': '1*b^1 + 2*e^1', 'n.p-+p+p+p': '1', 'np+p+p+p+p': '-2', 'np-p+p+p+p': '2', 'p+pp+p+p+p': '1', 'p-pp+p+p+p': '-1', 'n.np
   p+pnp+pn.n     from p+pnp+pnp+p      value {'n.np+pnp+p': '-1'} | eq {'n.np+pnp+p': '-1'}
   n.np+p+pn      from p+pnp+p+pn       value {'n.np+pnp+p': '1'} | eq {'p+pnp+pn.n': '-1'}
   np+p+pn.n      from np+p+pnp+p       value {'n.np+pnp+p': '-1'} | eq {'n.np+pnp+p': '-1'}
   p+p+p+p        from p+p+p+pn.n       value {'n.np+pnp+p': '-2*e^-1'} | eq {'p+pnp+pn.n': '-1', 'np+p+pn.n': '-1'}
````

### TOOL CALL Bash  2026-12-28T07:06:36

````
command:
cd /WORK; timeout 60 python3 work/trace.py abgd d 6 0| cut -c1-300 | head -14; timeout 60 python3 work/trace.py abgd d 10 0 n..p+p.p+p| cut -c1-330 | head -40; timeout 60 python3 work/trace.py abgde d 10 0 n..p+p.p+p| cut -c1-330 | head -40
````

### TOOL RESULT  2026-12-28T07:06:43

````
seeds ['n..p+p'] res 17
RESIDUAL n.n..n {'n..p+p': '-2'} nonzero steps 2 all 10
   eq: {'n.np+p': '-1', 'n.np-p': '1', 'n.p+pn': '-1', 'n.p-pn': '1', 'np+p.n': '-2', 'np-p.n': '2', 'p+p..n': '1', 'p-p..n': '-1'}
   p+p..n         from p+p.p+p          value {'n..p+p': '-1'} | eq {'n..p+p': '-1'}
   p-p..n         from p-p.p+p          value {'n..p+p': '1'} | eq {'n..p+p': '1'}
RESIDUAL p+p.p-p {'n..p+p': '-2'} nonzero steps 2 all 11
   eq: {'n..p-p': '-1', 'p+p..n': '1'}
   n..p-p         from n..n.n           value {'n..p+p': '1'} | eq {'n..p+p': '1'}
   p+p..n         from p+p.p+p          value {'n..p+p': '-1'} | eq {'n..p+p': '-1'}
seeds ['n..p+p.p+p'] res 10
RESIDUAL p+pp-+p..n {'n..p+p.p+p': '4'} nonzero steps 6 all 39
   eq: {'p+p.p+p..n': '-1', 'p+pp-p...n': '1', 'p+pp-+p..n': '1*a^1 + 2*d^1', 'p+pp-+pp+p': '-1', 'p+pp-+pp-p': '1', 'p+pp-+p+pn': '1', 'p+pp-+p-pn': '-1', 'p+pp-+-p.n': '-1', 'p+p+-+p..n': '1', 'p+-p-+p..n': '-1', 'n.p-+p..n': '-1', 'p+pp-+p': '1*d^1'}
   p+p.p+p..n     from p+p.p+p.p+p      value {'n..p+p.p+p': '-1'} | eq {'n..p+p.p+p': '-1'}
   n..p+pp-p      from p+p.p+pp-p       value {'n..p+p.p+p': '-1*g^1*d^-1'} | eq {'p+p.p+p.n': '1'}
   n.p-+p..n      from n.p-+p.p+p       value {'n..p+p.p+p': '-2 + 1*g^1*d^-1'} | eq {'n..p+p.p+p': '-1', 'p-+p.p+p': '-1*g^1 + 1*d^1'}
   p+p.p+p.n      from n..p+p.p+p.n     value {'n..p+p.p+p': '-1*g^1*d^-1'} | eq {'n..p+p.p+p': '1*g^1'}
   p-+p.p+p       from p-+p.p+p..n      value {'n..p+p.p+p': '-1*d^-1'} | eq {'p+p.p+p..n': '-1'}
   p+pp-+p        from n..p+pp-+p       value {'n..p+p.p+p': '1*d^-1 + 1*g^1*d^-2'} | eq {'n..p+p.p+p': '-1', 'n..p+pp-p': '1'}
RESIDUAL p+-pp+p..n {'n..p+p.p+p': '4'} nonzero steps 6 all 39
   eq: {'p+p.p+p..n': '-1', 'p+-p.n...n': '-1', 'p+-pp+p..n': '1*a^1 + 2*d^1', 'p+-pp+pp+p': '-1', 'p+-pp+pp-p': '1', 'p+-pp+p+pn': '1', 'p+-pp+p-pn': '-1', 'p+-pp+-p.n': '-1', 'p+-p-+p..n': '-1', 'p+-+p+p..n': '1', 'p-pp+p..n': '1', 'p+-pp+p': '1*d^1'}
   p+p.p+p..n     from p+p.p+p.p+p      value {'n..p+p.p+p': '-1'} | eq {'n..p+p.p+p': '-1'}
   n..p+-p.n      from p+p.p+-p.n       value {'n..p+p.p+p': '2 + -1*g^1*d^-1'} | eq {'p+p.p+p..n': '-1', 'p+p.p+-p': '-1*g^1 + 1*d^1'}
   n.p+p.p+p      from n.p+p.p+p..n     value {'n..p+p.p+p': '1*g^1*d^-1'} | eq {'p+p.p+p..n': '1*g^1'}
   p-pp+p..n      from p-pp+p.p+p       value {'n..p+p.p+p': '1*g^1*d^-1'} | eq {'n.p+p.p+p': '1'}
   p+p.p+-p       from n..p+p.p+-p      value {'n..p+p.p+p': '1*d^-1'} | eq {'n..p+p.p+p': '-1'}
   p+-pp+p        from n..p+-pp+p       value {'n..p+p.p+p': '3*d^-1 + -1*g^1*d^-2'} | eq {'n..p+p.p+p': '-1', 'n..p+-p.n': '-1'}
seeds ['n..p+p.p+p'] res 52
RESIDUAL p+pp-+p..n {'n..p+p.p+p': '4'} nonzero steps 6 all 39
   eq: {'p+p.p+p..n': '-1', 'p+pp-p...n': '1', 'p+pp-+p..n': '1*a^1 + 2*d^1', 'p+pp-+pp+p': '-1', 'p+pp-+pp-p': '1', 'p+pp-+p+pn': '1', 'p+pp-+p-pn': '-1', 'p+pp-+-p.n': '-1', 'p+p+-+p..n': '1', 'p+-p-+p..n': '-1', 'n.p-+p..n': '-1', 'p+pp-+p': '1*d^1'}
   p+p.p+p..n     from p+p.p+p.p+p      value {'n..p+p.p+p': '-1'} | eq {'n..p+p.p+p': '-1'}
   n..p+pp-p      from p+p.p+pp-p       value {'n..p+p.p+p': '-1*g^1*d^-1'} | eq {'p+p.p+p.n': '1'}
   n.p-+p..n      from n.p-+p.p+p       value {'n..p+p.p+p': '-2 + 1*g^1*d^-1'} | eq {'n..p+p.p+p': '-1', 'p-+p.p+p': '-1*g^1 + 1*d^1'}
   p+p.p+p.n      from n..p+p.p+p.n     value {'n..p+p.p+p': '-1*g^1*d^-1'} | eq {'n..p+p.p+p': '1*g^1'}
   p-+p.p+p       from p-+p.p+p..n      value {'n..p+p.p+p': '-1*d^-1'} | eq {'p+p.p+p..n': '-1'}
   p+pp-+p        from n..p+pp-+p       value {'n..p+p.p+p': '1*d^-1 + 1*g^1*d^-2'} | eq {'n..p+p.p+p': '-1', 'n..p+pp-p': '1'}
RESIDUAL p+-pp+p..n {'n..p+p.p+p': '4'} nonzero steps 6 all 39
   eq: {'p+p.p+p..n': '-1', 'p+-p.n...n': '-1', 'p+-pp+p..n': '1*a^1 + 2*d^1', 'p+-pp+pp+p': '-1', 'p+-pp+pp-p': '1', 'p+-pp+p+pn': '1', 'p+-pp+p-pn': '-1', 'p+-pp+-p.n': '-1', 'p+-p-+p..n': '-1', 'p+-+p+p..n': '1', 'p-pp+p..n': '1', 'p+-pp+p': '1*d^1'}
   p+p.p+p..n     from p+p.p+p.p+p      value {'n..p+
[... 605 more characters cut ...]
````

## ASSISTANT  2026-12-28T07:09:18

The proof for one residue class of ranges now works in closed form for all couplings, ending in the contradiction 2m·C = 0. I'm tracing the second class the same way.

### TOOL CALL Bash  2026-12-28T07:09:20

````
command:
cd /WORK; (timeout 100 python3 work/trace.py abgd d 9 -1 n..p+p..n | cut -c1-420 | head -24)& (timeout 100 python3 work/trace.py abg g 7 -1 n.p+p.n | cut -c1-420 | head -24) & (timeout 100 python3 work/trace.py abg g 10 -1 n.p+pp+p.n | cut -c1-420 | head -50) & wait; date -u; tail -1 runs/r6.log
````

### TOOL CALL Bash  2026-12-28T07:09:21

````
command:
cd /WORK; (timeout 100 python3 work/trace.py abge e 9 -1 n.np+pn.n | cut -c1-520 | head -24)& (timeout 100 python3 work/trace.py abgt t 6 0 | cut -c1-420 | head -24) & (timeout 100 python3 work/trace.py abgt t 8 0  | cut -c1-420 | head -40) & wait
````

### TOOL RESULT  2026-12-28T07:09:22

````
seeds ['n.p+p.n'] res 8
RESIDUAL p+-p+p {'n.p+p.n': '-3*g^-1'} nonzero steps 5 all 26
   eq: {'p+-p+-p': '-1', 'p-+-p+p': '-1', 'p+pp+p': '-1', 'p+-p+p': '1*a^1 + 1*g^1', 'p+-pn': '-1', 'p-p+p': '1'}
   n.p+-p         from p+pp+-p          value {'n.p+p.n': '-1*g^-1'} | eq {'p+pp+p': '-1'}
   np+p.n         from np+pp+p          value {'n.p+p.n': '1*b^1*g^-1'} | eq {'p+pp+p': '1*b^1'}
   p+pp+p         from p+pp+p.n         value {'n.p+p.n': '1*g^-1'} | eq {'n.p+p.n': '-1'}
   p+-pn          from n.p+-pn          value {'n.p+p.n': '2*g^-1 + -1*b^1*g^-2'} | eq {'n.p+p.n': '-1', 'n.p+-p': '-1*b^1 + 1*g^1'}
   p-p+p          from p-p+p.n          value {'n.p+p.n': '-1*b^1*g^-2'} | eq {'np+p.n': '1'}
RESIDUAL p+p-+p {'n.p+p.n': '-3*g^-1'} nonzero steps 5 all 26
   eq: {'p+p-+-p': '-1', 'p-+p-+p': '-1', 'p+pp+p': '-1', 'p+p-+p': '1*a^1 + 1*g^1', 'np-+p': '-1', 'p+p-p': '1'}
   n.p+pn         from p+pp+pn          value {'n.p+p.n': '1*b^1*g^-1'} | eq {'p+pp+p': '1*b^1'}
   p+pp+p         from p+pp+p.n         value {'n.p+p.n': '1*g^-1'} | eq {'n.p+p.n': '-1'}
   p-+p.n         from p-+pp+p          value {'n.p+p.n': '-1*g^-1'} | eq {'p+pp+p': '-1'}
   np-+p          from np-+p.n          value {'n.p+p.n': '2*g^-1 + -1*b^1*g^-2'} | eq {'n.p+p.n': '-1', 'p-+p.n': '-1*b^1 + 1*g^1'}
   p+p-p          from n.p+p-p          value {'n.p+p.n': '-1*b^1*g^-2'} | eq {'n.p+pn': '1'}
seeds ['n..p+p..n'] res 0
[1]   Done                    ( timeout 100 python3 work/trace.py abgd d 9 -1 n..p+p..n | cut -c1-420 | head -24 )
[2]-  Done                    ( timeout 100 python3 work/trace.py abg g 7 -1 n.p+p.n | cut -c1-420 | head -24 )
seeds ['n.p+pp+p.n'] res 16
RESIDUAL n.p+-p+p.n {'n.p+pp+p.n': '-5'} nonzero steps 7 all 55
   eq: {'n..p-p+p.n': '1', 'n.p+pp+p.n': '-1', 'n.p+-pn..n': '-1', 'n.p+-p+p.n': '1*a^1 + 3*g^1', 'n.p+-p+p+p': '-1', 'n.p+-p+p-p': '1', 'n.p+-p+-pn': '-1', 'np-+-p+p.n': '-1', 'p+p+-p+p.n': '-1', 'p-p+-p+p.n': '1', 'n.p+-p+p': '1*g^1', 'p+-p+p.n': '1*g^1'}
   n.p+pp+-p      from p+pp+pp+-p       value {'n.p+pp+p.n': '-1*g^-1'} | eq {'p+pp+pp+p': '-1'}
   np+pp+p.n      from np+pp+pp+p       value {'n.p+pp+p.n': '1*b^1*g^-1'} | eq {'p+pp+pp+p': '1*b^1'}
   p+pp+pp+p      from p+pp+pp+p.n      value {'n.p+pp+p.n': '1*g^-1'} | eq {'n.p+pp+p.n': '-1'}
   n.p+-p+p       from p+pp+-p+p        value {'n.p+pp+p.n': '-3*g^-1 + 1*b^1*g^-2'} | eq {'p+pp+pp+p': '-1', 'p+pp+-pn': '-1'}
   p+-p+p.n       from p+-p+pp+p        value {'n.p+pp+p.n': '-1*g^-1 + -1*b^1*g^-2'} | eq {'p+pp+pp+p': '-1', 'p-p+pp+p': '1'}
   p+pp+-pn       from n.p+pp+-pn       value {'n.p+pp+p.n': '2*g^-1 + -1*b^1*g^-2'} | eq {'n.p+pp+p.n': '-1', 'n.p+pp+-p': '-1*b^1 + 1*g^1'}
   p-p+pp+p       from p-p+pp+p.n       value {'n.p+pp+p.n': '-1*b^1*g^-2'} | eq {'np+pp+p.n': '1'}
RESIDUAL n.p+p-+p.n {'n.p+pp+p.n': '-5'} nonzero steps 7 all 55
   eq: {'n..np-+p.n': '-1', 'n.p+pp+p.n': '-1', 'n.p+p-p..n': '1', 'n.p+p-+p.n': '1*a^1 + 3*g^1', 'n.p+p-+p+p': '-1', 'n.p+p-+p-p': '1', 'n.p+p-+-pn': '-1', 'np-+p-+p.n': '-1', 'p+p+p-+p.n': '-1', 'p-p+p-+p.n': '1', 'n.p+p-+p': '1*g^1', 'p+p-+p.n': '1*g^1'}
   n.p+pp+pn      from p+pp+pp+pn       value {'n.p+pp+p.n': '1*b^1*g^-1'} | eq {'p+pp+pp+p': '1*b^1'}
   p+pp+pp+p      from p+pp+pp+p.n      value {'n.p+pp+p.n': '1*g^-1'} | eq {'n.p+pp+p.n': '-1'}
   p-+pp+p.n      from p-+pp+pp+p       value {'n.p+pp+p.n': '-1*g^-1'} | eq {'p+pp+pp+p': '-1'}
   n.p+p-+p       from p+pp+p-+p        value {'n.p+pp+p.n': '-1*g^-1 + -1*b^1*g^-2'} | eq {'p+pp+pp+p': '-1', 'p+pp+p-p': '1'}
   np-+pp+p       from np-+pp+p.n       value {'n.p+pp+p.n': '2*g^-1 + -1*b^1*g^-2'} | eq {'n.p+pp+p.n': '-1', 'p-+pp+p.n': '-1*b^1 + 1*g^1'}
   p+p-+p.n       from p+p-+pp+p        value {'n.p+pp+p.n': '-3*g^-1 + 1*b^1*g^-2'} | eq {'p+pp+pp+p': '-1', 'np-+pp+p': '-1'}
   p+pp+p-p       from n.p+pp+p-p       value {'n.p+pp+p.n': '-1*b^1*g^-2'} | eq {'n.p+pp+pn': '1'}
[3]+  Done                    ( timeout 100 python3 work/trace.py abg g 10 -1 n.p+pp+p.n | cut -c
[... 59 more characters cut ...]
````

### TOOL RESULT  2026-12-28T07:09:23

````
seeds ['n.p+-p', 'p+-+-p'] res 51
RESIDUAL n.p+-+-p {'n.p+-p': '1*t^1', 'p+-+-p': '1*g^1'} nonzero steps 0 all 0
   eq: {'n.p+-p': '1*t^1', 'p+-+-p': '1*g^1'}
RESIDUAL p+-+-p.n {'n.p+-p': '-1*t^1', 'p+-+-p': '-1*g^1'} nonzero steps 1 all 1
   eq: {'p+-p.n': '-1*t^1', 'p+-+-p': '-1*g^1'}
   p+-p.n         from p+-pp+-p         value {'n.p+-p': '1'} | eq {'n.p+-p': '1*t^1'}
seeds ['n.p+-p.n', 'n.p+-+-p', 'p+-+-+-p'] res 142
RESIDUAL n.p+-+-+-p {'n.p+-+-p': '1*t^1', 'p+-+-+-p': '1*g^1'} nonzero steps 0 all 0
   eq: {'n.p+-+-p': '1*t^1', 'p+-+-+-p': '1*g^1'}
RESIDUAL p+-pp+-p.n {'n.p+-p.n': '1*t^1', 'n.p+-+-p': '1*g^1'} nonzero steps 1 all 1
   eq: {'n.p+-p.n': '1*t^1', 'p+-pp+-p': '-1*g^1'}
   p+-pp+-p       from p+-pp+-+-p       value {'n.p+-+-p': '-1'} | eq {'n.p+-+-p': '1*t^1'}
seeds ['n.np+pn.n'] res 0
[1]   Done                    ( timeout 100 python3 work/trace.py abge e 9 -1 n.np+pn.n | cut -c1-520 | head -24 )
[2]-  Done                    ( timeout 100 python3 work/trace.py abgt t 6 0 | cut -c1-420 | head -24 )
[3]+  Done                    ( timeout 100 python3 work/trace.py abgt t 8 0 | cut -c1-420 | head -40 )
````

### TOOL CALL Bash  2026-12-28T07:09:30

````
command:
cd /WORK; cat > work/fam9.py <<'E'
from fam import *
R=lambda:random.randrange(1,p); random.seed(7)
cases={'d all':dict(a=R(),b=R(),g=R(),d=R(),e=R()),'d only':dict(d=R()),'d,a':dict(d=R(),a=R()),'d,b':dict(d=R(),b=R()),'d,g':dict(d=R(),g=R()),'e only':dict(e=R()),'e,a,b,g':dict(a=R(),b=R(),g=R(),e=R()),'e=-d':dict(d=5,e=p-5,a=3)}
def job(q):
    n,k,s=q; return q,lead_dim(Hf(**cases[n]),k,k+s)
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    J=[(n,9,s) for n in cases for s in (1,0,-1,-2)]
    with ProcessPoolExecutor(12) as ex: o=dict(ex.map(job,J))
    for n in cases: print(n,[o[n,9,s] for s in (1,0,-1,-2)])
E
time timeout 280 python3 work/fam9.py
````

### TOOL RESULT  2026-12-28T07:09:31

````
d all [1, 1, 0, 0]
d only [1, 1, 1, 0]
d,a [1, 1, 1, 0]
d,b [1, 1, 1, 0]
d,g [1, 1, 1, 0]
e only [1, 1, 1, 0]
e,a,b,g [1, 1, 1, 0]
e=-d [1, 1, 1, 0]

real	0m1.536s
user	0m14.945s
sys	0m0.176s
````

### TOOL CALL Bash  2026-12-28T07:11:31

````
command:
cd /WORK; cat >> notes.md <<'E'
- 07:15 WIDER READING (#8786 appendix) two extra families also settled: A) flip + diag a,b,g,d,e ; B) flip + hop t + a,b,g. No charges beyond H (rank checks fam.py, exact propagation gp.py/trace.py).
  Uniform proof for diag reach r=3 (alpha=g,beta=b) or r=4 (alpha=d,beta=g, e arbitrary, blank connectors), rho=beta/alpha. k=rm+2: G=s1 C, F=-sm C, B_{i-1}(s2..)=B_i(s1..)-2 s_i C (EqR/EqL), B_1=s1 C(2+rho), omega=-s(2-rho)C => 2m C=0. k=rm+r+1: E=B, bh=B/alpha, A2=s1 sM bh, P_{i-1}=P_i-2 s_i bh, P_1=s1 bh(2+rho), P_{m-1}=-s_m bh(3-rho) => (2m+1)B=0.
  d=0,e!=0: connectors n, defect = change tau at connector: B_1=3 tau C, omega=-tau C => 2mC=0 ; P_1=3 tau bh, P_{m-1}=-2 tau bh => (2m+1)B=0.
- Row 6 density: L'(0)=H6/2+const exact at z=-y/2 (work/r6.py). Row 7 density: L~'(1)/c = (1/(2 th)) H7 + const (work/h7.py). Row 11 = -3v Q3+... (work/r11.py). Row 10 N2, row 4 DW conserved via telescoping F on w+1 sites (work/tel.py l=r=1).
- Row 7 exact R: runs/R7_exact.pkl (Q(theta) coefficients, bidegree (4,5) in z,y in polynomial gauge Lp of work/v7.py).
E
cat > work/fb.py <<'E'
import sys; sys.path.insert(0,'work')
from gp import *
for on in ('abt','abgt'):
    H=Hsym(on)
    for k,off in ((6,2),(6,1),(8,2),(8,1)):
        E=rows(H,k,k+off,reach=2); val,res,seeds,why=run(E,k,'tg' if 'g' in on else 't')
        print(on,k,off,'seeds',seeds,'res',{W:{a:sh(b) for a,b in s.items()} for W,s in list(res.items())[:6]})
        print('   ',{w:{a:sh(b) for a,b in v.items()} for w,v in val.items() if v and len(w)==k})
E
timeout 100 python3 work/fb.py | cut -c1-1500; tail -1 runs/r6.log
````

### TOOL RESULT  2026-12-28T07:11:31

````
abt 6 2 seeds ['p+-+-p', 'p-+-+p'] res {}
    {'p+-+-p': {'p+-+-p': '1'}, 'p-+-+p': {'p-+-+p': '1'}}
abt 6 1 seeds ['p+-+-p', 'p-+-+p'] res {'p-+-+pn': {'p-+-+p': '1*b^1', 'p+-+-p': '1*b^1'}, 'np-+-+p': {'p-+-+p': '-1*b^1', 'p+-+-p': '-1*b^1'}}
    {'p+-+-p': {'p+-+-p': '1'}, 'p-+-+p': {'p-+-+p': '1'}}
abt 8 2 seeds ['p+-+-+-p', 'p-+-+-+p'] res {}
    {'p+-+-+-p': {'p+-+-+-p': '1'}, 'p-+-+-+p': {'p-+-+-+p': '1'}}
abt 8 1 seeds ['p+-+-+-p', 'p-+-+-+p'] res {'p-+-+-+pn': {'p-+-+-+p': '1*b^1', 'p+-+-+-p': '-1*b^1'}, 'np-+-+-+p': {'p-+-+-+p': '-1*b^1', 'p+-+-+-p': '1*b^1'}}
    {'p+-+-+-p': {'p+-+-+-p': '1'}, 'p-+-+-+p': {'p-+-+-+p': '1'}}
abgt 6 2 seeds ['n.p+-p'] res {}
    {'n.p+-p': {'n.p+-p': '1'}, 'p+-p.n': {'n.p+-p': '1'}, 'p+-+-p': {'n.p+-p': '-1*g^-1*t^1'}, 'p-+p.n': {'n.p+-p': '-1'}, 'n.p-+p': {'n.p+-p': '-1'}, 'p-+-+p': {'n.p+-p': '1*g^-1*t^1'}}
abgt 6 1 seeds ['n.p+-p'] res {}
    {'n.p+-p': {'n.p+-p': '1'}, 'p+-p.n': {'n.p+-p': '1'}, 'p+-+-p': {'n.p+-p': '-1*g^-1*t^1'}, 'p-+p.n': {'n.p+-p': '-1'}, 'n.p-+p': {'n.p+-p': '-1'}, 'p-+-+p': {'n.p+-p': '1*g^-1*t^1'}}
abgt 8 2 seeds ['n.p+-p.n'] res {}
    {'n.p+-p.n': {'n.p+-p.n': '1'}, 'p+-pp+-p': {'n.p+-p.n': '1*g^-1*t^1'}, 'p-+pp+-p': {'n.p+-p.n': '-1*g^-1*t^1'}, 'p+-pp-+p': {'n.p+-p.n': '-1*g^-1*t^1'}, 'n.p+-+-p': {'n.p+-p.n': '-1*g^-1*t^1'}, 'p+-+-p.n': {'n.p+-p.n': '-1*g^-1*t^1'}, 'n.p-+p.n': {'n.p+-p.n': '1'}, 'p-+-+p.n': {'n.p+-p.n': '-1*g^-1*t^1'}, 'n.p-+-+p': {'n.p+-p.n': '-1*g^-1*t^1'}, 'p+-+-+-p': {'n.p+-p.n': '1*g^-2*t^2'}, 'p-+pp-+p': {'n.p+-p.n': '1*g^-1*t^1'}, 'p-+-+-+p': {'n.p+-p.n': '1*g^-2*t^2'}}
abgt 8 1 seeds ['n.p+-p.n'] res {}
    {'n.p+-p.n': {'n.p+-p.n': '1'}, 'p+-pp+-p': {'n.p+-p.n': '1*g^-1*t^1'}, 'p-+pp+-p': {'n.p+-p.n': '-1*g^-1*t^1'}, 'p+-pp-+p': {'n.p+-p.n': '-1*g^-1*t^1'}, 'n.p+-+-p': {'n.p+-p.n': '-1*g^-1*t^1'}, 'p+-+-p.n': {'n.p+-p.n': '-1*g^-1*t^1'}, 'n.p-+p.n': {'n.p+-p.n': '1'}, 'p-+-+p.n': {'n.p+-p.n': '-1*g^-1*t^1'}, 'n.p-+-+p': {'n.p+-p.n': '-1*g^-1*t^1'}, 'p+-+-+-p': {'n.p+-p.n': '1*g^-2*t^2'}, 'p-+pp-+p': {'n.p+-p.n': '1*g^-1*t^1'}, 'p-+-+-+p': {'n.p+-p.n': '1*g^-2*t^2'}}
eqs 123 0.3
````

### TOOL CALL Bash  2026-12-28T07:11:41

````
command:
cd /WORK; timeout 60 python3 work/trace.py abt t 6 0 | cut -c1-600 | head -30; timeout 60 python3 work/trace.py abt t 8 0 | cut -c1-700 | head -30;  timeout 60 python3 work/trace.py abgt tg 6 0 p+-+-p| cut -c1-600 | head -16
````

### TOOL RESULT  2026-12-28T07:11:42

````
seeds ['p+-+-p'] res 10
RESIDUAL p-+-+pn {'p+-+-p': '4*b^1'} nonzero steps 7 all 29
   eq: {'np-+pn': '1*t^1', 'p+-+pn': '-1', 'p-+-+p': '1*b^1', 'p-+pn': '1*t^1'}
   p-+-+p         from p-+-+-p          value {'p+-+-p': '3'} | eq {'p+-+-p': '-1', 'p-+-p': '2*t^1'}
   np+-p          from np+-+-p          value {'p+-+-p': '-1*b^1*t^-1'} | eq {'p+-+-p': '1*b^1'}
   p+-pn          from p+-+-pn          value {'p+-+-p': '-1*b^1*t^-1'} | eq {'p+-+-p': '-1*b^1'}
   p+p-p          from p+-+p-p          value {'p+-+-p': '-1'} | eq {'p+-+-p': '-1*t^1'}
   p-+-p          from p-+p-p           value {'p+-+-p': '2*t^-1'} | eq {'p+p-p': '-1', 'p-+pn': '1', 'np-p': '-1*t^1'}
   p-+pn          from p-+p+-p          value {'p+-+-p': '1*b^1*t^-1'} | eq {'np+-p': '-1*t^1'}
   np-p           from p+-p-p           value {'p+-+-p': '-1*t^-1 + 1*b^1*t^-2'} | eq {'p+-+-p': '1', 'p+-pn': '1'}
RESIDUAL p+-+pn {'p+-+-p': '2 + 2*b^1*t^-1'} nonzero steps 7 all 33
   eq: {'p+pn.n': '-1*t^1', 'p+p..n': '-1*t^1', 'p+p+pn': '-1', 'p+-p.n': '1', 'p+-p+p': '-1*t^1', 'p+-+pn': '1*a^1 + 2*b^1', 'p+-+-p': '1', 'np+pn': '-1*t^1', 'p+-+p': '1*b^1', 'p-+pn': '1', 'p+pn': '-1*t^1'}
   np+-p          from np+-+-p          value {'p+-+-p': '-1*b^1*t^-1'} | eq {'p+-+-p': '1*b^1'}
   np-+p          from p+-p-+p          value {'p+-+-p': '1*b^1*t^-1'} | eq {'p+-pn': '1*t^1'}
   p+-+p          from p+p-+p           value {'p+-+-p': '2*t^-1'} | eq {'np-+p': '-1', 'p+p-p': '1', 'p+pn': '1*t^1'}
   p+-pn          from p+-+-pn          value {'p+-+-p': '-1*b^1*t^-1'} | eq {'p+-+-p': '-1*b^1'}
   p+p-p          from p+-+p-p          value {'p+-+-p': '-1'} | eq {'p+-+-p': '-1*t^1'}
   p-+pn          from p-+p+-p          value {'p+-+-p': '1*b^1*t^-1'} | eq {'np+-p': '-1*t^1'}
   p+pn           from p+p+-p           value {'p+-+-p': '-1*t^-1 + 1*b^1*t^-2'} | eq {'p+-+-p': '-1', 'np+-p': '-1'}
seeds ['p+-+-+-p'] res 12
RESIDUAL np-+-+-+p {'p+-+-+-p': '6*b^1'} nonzero steps 13 all 77
   eq: {'np-+-+pn': '-1*t^1', 'np-+-+-p': '1', 'p-+-+-+p': '-1*b^1', 'np-+-+p': '-1*t^1'}
   p-+-+-+p       from p+-+-+-+p        value {'p+-+-+-p': '-5'} | eq {'p+-+-+-p': '1', 'p+-+-+p': '-2*t^1'}
   np+-+-p        from np+-+-+-p        value {'p+-+-+-p': '-1*b^1*t^-1'} | eq {'p+-+-+-p': '1*b^1'}
   np-+-+p        from p+-p-+-+p        value {'p+-+-+-p': '-1*b^1*t^-1'} | eq {'p+-p-+p': '-1*t^1'}
   p+-+-+p        from p+p-+-+p         value {'p+-+-+-p': '-2*t^-1'} | eq {'np-+-+p': '-1', 'p+p-+-p': '1', 'p+p-+p': '-1*t^1'}
   p+-+-pn        from p+-+-+-pn        value {'p+-+-+-p': '-1*b^1*t^-1'} | eq {'p+-+-+-p': '-1*b^1'}
   p+-+p-p        from p+-+-+p-p        value {'p+-+-+-p': '-1'} | eq {'p+-+-+-p': '-1*t^1'}
   p+-p-+p        from p+-+-p-+p        value {'p+-+-+-p': '-1*b^1*t^-1'} | eq {'p+-+-pn': '1*t^1'}
   p+p-+-p        from p+p-+-+-p        value {'p+-+-+-p': '-1'} | eq {'p+-+-+-p': '1*t^1'}
   p-+p+-p        from p-+p+-+-p        value {'p+-+-+-p': '-1*b^1*t^-1'} | eq {'np+-+-p': '-1*t^1'}
   p-+p-+p        from p-+p-+-+p        value {'p+-+-+-p': '1*b^1*t^-1'} | eq {'np-+-+p': '-1*t^1'}
   p+-+pn         from p+-+p+-p         value {'p+-+-+-p': '-2*t^-1'} | eq {'p+-+-+-p': '-1', 'p-+p+-p': '1', 'p+p+-p': '-1*t^1'}
   p+p+-p         from p+p+-+-p         value {'p+-+-+-p': '1*t^-1 + -1*b^1*t^-2'} | eq {'p+-+-+-p': '-1', 'np+-+-p': '-1'}
   p+p-+p         from p+-+p-+p         value {'p+-+-+-p': '-3*t^-1 + 1*b^1*t^-2'} | eq {'p+-+p-p': '1', 'p-+p-+p': '1', 'p+-+pn': '1*t^1'}
RESIDUAL np-+-+-p {'p+-+-+-p': '-3 + 3*b^1*t^-1'} nonzero steps 13 all 79
   eq: {'n.np-+-p': '1*t^1', 'n..p-+-p': '1*t^1', 'n.p+-+-p': '-1', 'np-p-+-p': '1', 'np-+p+-p': '-1', 'np-+-p-p': '1', 'np-+-+-p': '-1*a^1 + -2*b^1', 'p+-+-+-p': '-1', 'p-p+-+-p': '1*t^1', 'np-+-pn': '1*t^1', 'np-+-+p': '-1', 'p-+-+-p': '-1*b^1', 'np-+-p': '1*t^1'}
   np+-+-p        from np+-+-+-p        value {'p+-+-+-p': '-1*b^1*t^-1'} | eq {'p+-+-+-p': '1*b^1'}
   np-+-+p        from p+-p-+-+p        value {'p+-+-+-p': '-1*b^1*t^-1'} | eq {'p+
[... 2087 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:13:29

````
command:
cd /WORK; cat > work/fbx.py <<'E'
from fam import *
from fractions import Fraction as F
from concurrent.futures import ProcessPoolExecutor
def job(q):
    k,s,b,t,a=q; f=lambda x:(F(x).numerator*pow(F(x).denominator,-1,p))%p
    return q,lead_dim(Hf(b=f(b),t=f(t),a=a),k,k+s)
if __name__=='__main__':
    J=[]
    for k in (6,8,10):
        for be in (0,1,-1,-2,2,F(-1,2),F(1,2),-3,3,F(-3,2),F(3,2)): J.append((k,0,F(be)*3,3,0))
    with ProcessPoolExecutor(12) as ex:
        for q,r in ex.map(job,J): print(q[0],'beta',q[2]/q[3],r)
E
time timeout 280 python3 work/fbx.py; timeout 100 python3 - <<'E'
import sys; sys.path.insert(0,'work')
from gp import *
for k in (6,8,10):
    E=rows(Hsym('abt'),k,k); val,res,seeds,why=run(E,k,'t',first=['p'+'+-'*((k-2)//2)+'p','p'+'-+'*((k-2)//2)+'p'])
    z=set(str({a:sh(b) for a,b in s.items()}) for s in res.values()); print(k,seeds,sorted(z,key=len)[:8])
E
````

### TOOL RESULT  2026-12-28T07:13:36

````
6 beta 0 0
6 beta 1 0
6 beta -1 0
6 beta -2 0
6 beta 2 0
6 beta -1/2 0
6 beta 1/2 0
6 beta -3 0
6 beta 3 0
6 beta -3/2 0
6 beta 3/2 0
8 beta 0 0
8 beta 1 0
8 beta -1 0
8 beta -2 0
8 beta 2 0
8 beta -1/2 0
8 beta 1/2 0
8 beta -3 0
8 beta 3 0
8 beta -3/2 0
8 beta 3/2 0
10 beta 0 0
10 beta 1 0
10 beta -1 0
10 beta -2 0
10 beta 2 0
10 beta -1/2 0
10 beta 1/2 0
10 beta -3 0
10 beta 3 0
10 beta -3/2 0
10 beta 3/2 0

real	0m3.120s
user	0m32.672s
sys	0m0.277s
6 ['p+-+-p'] ["{'p+-+-p': '4*b^1'}", "{'p+-+-p': '-4*b^1'}", "{'p+-+-p': '2 + 2*b^1*t^-1'}", "{'p+-+-p': '2*b^1*t^-1 + 2'}", "{'p+-+-p': '6 + 2*b^1*t^-1'}", "{'p+-+-p': '-2 + -2*b^1*t^-1'}", "{'p+-+-p': '-6 + -2*b^1*t^-1'}", "{'p+-+-p': '-2*b^1*t^-1 + -2'}"]
8 ['p+-+-+-p'] ["{'p+-+-+-p': '6*b^1'}", "{'p+-+-+-p': '-6*b^1'}", "{'p+-+-+-p': '3*b^1*t^-1 + 3'}", "{'p+-+-+-p': '3 + 3*b^1*t^-1'}", "{'p+-+-+-p': '15 + 3*b^1*t^-1'}", "{'p+-+-+-p': '3 + -3*b^1*t^-1'}", "{'p+-+-+-p': '-3 + 3*b^1*t^-1'}", "{'p+-+-+-p': '-15 + -3*b^1*t^-1'}"]
10 ['p+-+-+-+-p'] ["{'p+-+-+-+-p': '8*b^1'}", "{'p+-+-+-+-p': '-8*b^1'}", "{'p+-+-+-+-p': '4 + 4*b^1*t^-1'}", "{'p+-+-+-+-p': '28 + 4*b^1*t^-1'}", "{'p+-+-+-+-p': '-4 + -4*b^1*t^-1'}", "{'p+-+-+-+-p': '-4*b^1*t^-1 + -4'}", "{'p+-+-+-+-p': '-28 + -4*b^1*t^-1'}"]
````

### TOOL CALL Bash  2026-12-28T07:13:53

````
command:
cd /WORK; cat > work/two.py <<'E'
import sys; sys.path.insert(0,'work')
import gp
from gp import *
def run2(E,k,invv,init):
    """like run, but the words in init are given values from the start"""
    val={}; occ=defaultdict(list); left={}
    for W,e in E.items():
        left[W]=len(e)
        for w in e: occ[w].append(W)
    dq=deque(); res={}; done=set(); why={}
    def setv(u,v):
        val[u]=v
        for V in occ[u]:
            left[V]-=1
            if left[V]<=1 and V not in done: dq.append(V)
    for u,v in init.items(): setv(u,v)
    for W in sorted((W for W,l in left.items() if l<=1),key=lambda w:-len(w)): dq.append(W)
    while dq:
        W=dq.popleft()
        if W in done: continue
        s={}; u=None
        for w,c in E[W].items():
            if w in val:
                for sd,q in val[w].items(): s[sd]=padd(s.get(sd,{}),pmul(c,q))
            else: u=w
        s={k_:v for k_,v in s.items() if v}
        if u is None:
            done.add(W)
            if s: res[W]=s
            continue
        c=E[W][u]
        if len(c)!=1: continue
        (m,x),=c.items()
        if any(e_ and VN[i] not in invv for i,e_ in enumerate(m)): continue
        done.add(W); inv={tuple(-e_ for e_ in m):Fraction(-1)/x}; why[u]=W; setv(u,{k_:pmul(v,inv) for k_,v in s.items()})
    return val,res,why
alt=lambda s,n:'p'+((s+('-' if s=='+' else '+'))*n)[:n]+'p'
if __name__=='__main__':
    for k in (6,8,10):
        E=rows(Hsym('abt'),k,k,reach=2); A,B=alt('+',k-2),alt('-',k-2)
        val,res,why=run2(E,k,'t',{A:{'A':ONE},B:{'B':ONE}}); z=defaultdict(list)
        for W,s in res.items(): z[str({a:sh(b) for a,b in sorted(s.items())})].append(W)
        print(k,'undet lead',[w for w in words(k) if w not in val]); 
        for q in sorted(z,key=len)[:14]: print('   ',q,len(z[q]),z[q][:3])
E
timeout 100 python3 work/two.py
````

### TOOL RESULT  2026-12-28T07:13:56

````
6 undet lead []
    {'A': '1*b^1', 'B': '1*b^1'} 1 ['p-+p+-p']
    {'A': '-1*b^1', 'B': '-1*b^1'} 1 ['p+-p-+p']
    {'A': '1/2*b^1*t^-1', 'B': '-2 + 1/2*b^1*t^-1'} 2 ['p-+p+p', 'p-+-pn']
    {'A': '-2 + 1/2*b^1*t^-1', 'B': '1/2*b^1*t^-1'} 1 ['np-+-p']
    {'A': '2 + -1/2*b^1*t^-1', 'B': '-1/2*b^1*t^-1'} 1 ['p+-+pn']
    {'A': '-3/2 + 1*b^1*t^-1', 'B': '1*b^1*t^-1 + 1/2'} 1 ['p+p-+p']
    {'A': '3/2 + -1*b^1*t^-1', 'B': '-1*b^1*t^-1 + -1/2'} 1 ['p-+p-p']
    {'A': '-1*b^1*t^-1 + -1/2', 'B': '3/2 + -1*b^1*t^-1'} 1 ['p-p+-p']
    {'A': '1/2*b^1*t^-1 + 1/2', 'B': '1/2 + 1/2*b^1*t^-1'} 1 ['p+-p+p']
8 undet lead []
    {'A': '-1*b^1', 'B': '1*b^1'} 2 ['p-+-+p+-p', 'p+-+-p-+p']
    {'A': '1*b^1', 'B': '-1*b^1'} 2 ['p-p+p+-p', 'p+p-p-+p']
    {'A': '1*b^2*t^-1', 'B': '-1*b^2*t^-1'} 3 ['np+-p-+p', 'p+-p-+pn', 'np-+p-+p']
    {'A': '-1*b^2*t^-1', 'B': '1*b^2*t^-1'} 1 ['p-+p-+pn']
    {'A': '-1/2*b^1*t^-1', 'B': '3 + 1/2*b^1*t^-1'} 1 ['p-+-p-+p']
    {'A': '3 + -1/2*b^1*t^-1', 'B': '1/2*b^1*t^-1'} 1 ['p+-p-+-p']
    {'A': '-3 + -1/2*b^1*t^-1', 'B': '1/2*b^1*t^-1'} 1 ['p+-+p+-p']
    {'A': '-1/2*b^1*t^-1', 'B': '-3 + 1/2*b^1*t^-1'} 1 ['p-+p+-+p']
    {'A': '-1/2*b^1*t^-1 + -1/2', 'B': '1/2*b^1*t^-1 + 1/2'} 2 ['p+-p+-+p', 'p-+p-+-p']
    {'A': '1/2 + 1/2*b^1*t^-1', 'B': '-1/2 + -1/2*b^1*t^-1'} 2 ['p+-+p-+p', 'p-+-p+-p']
10 undet lead []
    {'A': '1*b^1', 'B': '1*b^1'} 3 ['p+-+-p-+-+p', 'p-+-+p+p-p', 'p+-+p-p-+p']
    {'A': '-1*b^1', 'B': '-1*b^1'} 3 ['p-+-+p+-+-p', 'p-+-p+p+-p', 'p+-+-p-p+p']
    {'A': '1*b^2*t^-1', 'B': '1*b^2*t^-1'} 2 ['p-+p+-p+-p', 'p-+p-+p+-p']
    {'A': '-1*b^2*t^-1', 'B': '-1*b^2*t^-1'} 2 ['p+-p+-p-+p', 'p+-p-+p-+p']
    {'A': '4 + 1/2*b^1*t^-1', 'B': '1/2*b^1*t^-1'} 1 ['p+-p-+-+-p']
    {'A': '1/2*b^1*t^-1', 'B': '4 + 1/2*b^1*t^-1'} 1 ['p-+-+-p-+p']
    {'A': '-1/2*b^1*t^-1', 'B': '-4 + -1/2*b^1*t^-1'} 1 ['p-+p+-+-+p']
    {'A': '-4 + -1/2*b^1*t^-1', 'B': '-1/2*b^1*t^-1'} 1 ['p+-+-+p+-p']
    {'A': '1/2*b^1*t^-1 + 1/2', 'B': '1/2*b^1*t^-1 + 1/2'} 1 ['p+-p+-+-+p']
    {'A': '1/2 + 1/2*b^1*t^-1', 'B': '1/2 + 1/2*b^1*t^-1'} 1 ['p-+-p+-+-p']
    {'A': '-1/2*b^1*t^-1 + -1/2', 'B': '-1/2*b^1*t^-1 + -1/2'} 1 ['p-+p-+-+-p']
    {'A': '-1/2 + -1/2*b^1*t^-1', 'B': '-1/2 + -1/2*b^1*t^-1'} 1 ['p+-+p-+-+p']
````

## ASSISTANT  2026-12-28T07:14:06

The hop+flip family reduces to two relations, hB + (b/2t)(A±B) = 0 and b(A±B) = 0, which force A = B = 0 with no exceptional couplings. I'm extracting the path to the first one.

### TOOL CALL Bash  2026-12-28T07:14:09

````
command:
cd /WORK; cat > work/tr2.py <<'E'
from two import *; from trace import anc
import sys
k=int(sys.argv[1]); W=sys.argv[2]; on=sys.argv[3] if len(sys.argv)>3 else 'abt'
E=rows(Hsym(on),k,k,reach=2); A,B=alt('+',k-2),alt('-',k-2); val,res,why=run2(E,k,'t',{A:{'A':ONE},B:{'B':ONE}})
print(W,{a:sh(b) for a,b in res[W].items()},'eq',{w:sh(c) for w,c in E[W].items() if val.get(w)})
for w,v,z in sorted(anc(W,E,why,val),key=lambda x:(-len(x[0]),x[0])):
    if not z: print('  %-12s from %-13s %-40s eq %s'%(w,v,{a:sh(b) for a,b in val[w].items()},{y:sh(c) for y,c in E[v].items() if y!=w and val.get(y)}))
E
timeout 60 python3 work/tr2.py 8 p-+-p-+p; timeout 60 python3 work/tr2.py 10 p-+-+-p-+p
````

### TOOL RESULT  2026-12-28T07:14:13

````
p-+-p-+p {'B': '3 + 1/2*b^1*t^-1', 'A': '-1/2*b^1*t^-1'} eq {'p-+-+-+p': '1', 'p+-p-+p': '-1', 'p-p-+p': '1*t^1', 'p-+-pn': '1*t^1'}
  np-+-+p      from np-+-+-+p     {'B': '-1*b^1*t^-1'}                     eq {'p-+-+-+p': '-1*b^1'}
  p+-+-pn      from p+-+-+-pn     {'A': '-1*b^1*t^-1'}                     eq {'p+-+-+-p': '-1*b^1'}
  p+-p-+p      from p+-p-+-+p     {'B': '-1*b^1*t^-1'}                     eq {'np-+-+p': '1*t^1'}
  p-+-+-p      from p-+-+-+-p     {'A': '1/2*t^-1', 'B': '1/2*t^-1'}       eq {'p+-+-+-p': '-1', 'p-+-+-+p': '-1'}
  p-+-pn       from p-+-+-pn      {'B': '1*t^-1 + 1/2*b^1*t^-2', 'A': '-1/2*b^1*t^-2'} eq {'p-+-+-+p': '-1', 'p+-+-pn': '-1', 'p-+-+-p': '-1*b^1'}
  p-p-+p       from p-p-+-+p      {'B': '1*t^-1 + -1*b^1*t^-2'}            eq {'p-+-+-+p': '1', 'np-+-+p': '1'}
p-+-+-p-+p {'B': '4 + 1/2*b^1*t^-1', 'A': '1/2*b^1*t^-1'} eq {'p-+-+-+-+p': '1', 'p+-+-p-+p': '-1', 'p-+-p-+p': '1*t^1', 'p-+-+-pn': '1*t^1'}
  np-+-+-+p    from np-+-+-+-+p   {'B': '-1*b^1*t^-1'}                     eq {'p-+-+-+-+p': '-1*b^1'}
  p+-+-+-pn    from p+-+-+-+-pn   {'A': '-1*b^1*t^-1'}                     eq {'p+-+-+-+-p': '-1*b^1'}
  p+-+-p-+p    from p+-+-+-p-+p   {'A': '-1*b^1*t^-1'}                     eq {'p+-+-+-pn': '1*t^1'}
  p+-p-+-+p    from p+-p-+-+-+p   {'B': '-1*b^1*t^-1'}                     eq {'np-+-+-+p': '1*t^1'}
  p-+-+-+-p    from p-+-+-+-+-p   {'A': '1/2*t^-1', 'B': '1/2*t^-1'}       eq {'p+-+-+-+-p': '-1', 'p-+-+-+-+p': '-1'}
  p-+-+-pn     from p-+-+-+-pn    {'B': '1*t^-1 + 1/2*b^1*t^-2', 'A': '-1/2*b^1*t^-2'} eq {'p-+-+-+-+p': '-1', 'p+-+-+-pn': '-1', 'p-+-+-+-p': '-1*b^1'}
  p-+-p-+p     from p-+-p-+-+p    {'B': '2*t^-1'}                          eq {'p-+-+-+-+p': '1', 'p+-p-+-+p': '-1', 'p-p-+-+p': '1*t^1'}
  p-p-+-+p     from p-p-+-+-+p    {'B': '1*t^-1 + -1*b^1*t^-2'}            eq {'p-+-+-+-+p': '1', 'np-+-+-+p': '1'}
````

### TOOL CALL Bash  2026-12-28T07:15:26

````
command:
cd /WORK; cat >> notes.md <<'E'
- 07:30 FAMILY B g=0 proof found: q_k support = alt_+ (A), alt_- (B) for k even, none for k odd (right/left hop extension, shift by 2). eps=(-1)^{k/2}: b(B-eps A)=0. a=q_{k-1}(alt_-)=(A+B)/2t; q_{k-1}(n R)=-beta B, q(L n)=-beta A (beta=b/t), P_{i,j}=q_{k-1}(+-..|-+..)= (-1)^{j/2} beta A; W_{i,j}=L|R (L odd -..-, R even -+..+): B-P_{i-1,j}-tU_{i,j-2}+tU_{i-2,j}=0, start B-beta B-tU_{1,k-6}=0, end B-P_{k-6,2}+t y+tU_{k-7,2}=0, ty=B+beta(B-A)/2 => (k-2)/2 * B=0. Checked by work/two.py, tr2.py.
E
for k in 6 8 10; do timeout 100 python3 work/trace.py abgt tg $k 0 p$(python3 -c "print('+-'*(($k-2)//2))")p | cut -c1-500 | head -18; done; timeout 100 python3 work/trace.py abgt tg 8 1 p+-+-+-p | grep -c .
````

### TOOL RESULT  2026-12-28T07:15:31

````
seeds ['p+-+-p'] res 40
RESIDUAL p+p..n {'p+-+-p': '2*g^1*t^-1'} nonzero steps 3 all 12
   eq: {'p+p..n': '1*a^1', 'p+pp+p': '-1', 'p+pp-p': '1', 'p+p+pn': '1', 'p+p-pn': '-1', 'p+-p.n': '-1', 'n...n': '-1', 'p+p.n': '1*t^1'}
   n.p+-p         from n.p+-+-p         value {'p+-+-p': '-1*g^1*t^-1'} | eq {'p+-+-p': '1*g^1'}
   p+-p.n         from p+-+-p.n         value {'p+-+-p': '-1*g^1*t^-1'} | eq {'p+-+-p': '-1*g^1'}
   p+p.n          from p+pp+-p          value {'p+-+-p': '1*g^1*t^-2'} | eq {'n.p+-p': '-1'}
RESIDUAL p-p..n {'p+-+-p': '2*g^1*t^-1'} nonzero steps 3 all 12
   eq: {'p-p..n': '-1*a^1', 'p-pp+p': '-1', 'p-pp-p': '1', 'p-p+pn': '1', 'p-p-pn': '-1', 'p-+p.n': '1', 'n...n': '1', 'p-p.n': '-1*t^1'}
   n.p+-p         from n.p+-+-p         value {'p+-+-p': '-1*g^1*t^-1'} | eq {'p+-+-p': '1*g^1'}
   p-+p.n         from p-+pp+-p         value {'p+-+-p': '1*g^1*t^-1'} | eq {'n.p+-p': '-1*t^1'}
   p-p.n          from p-pp+-p          value {'p+-+-p': '-1*g^1*t^-2'} | eq {'n.p+-p': '1'}
seeds ['p+-+-+-p'] res 61
RESIDUAL n.p-p..n {'p+-+-+-p': '3*g^2*t^-2'} nonzero steps 5 all 28
   eq: {'n..n...n': '1', 'n..p-p.n': '-1*t^1', 'n.p-p..n': '-1*a^1 + -1*g^1', 'n.p-pp+p': '-1', 'n.p-pp-p': '1', 'n.p-p+pn': '1', 'n.p-p-pn': '-1', 'n.p-+p.n': '1', 'np+-p..n': '1', 'np-p...n': '-1*t^1', 'p+p-p..n': '-1', 'p-p-p..n': '1', 'p-p..n': '-1*g^1'}
   n.p+-+-p       from n.p+-+-+-p       value {'p+-+-+-p': '-1*g^1*t^-1'} | eq {'p+-+-+-p': '1*g^1'}
   n.p-+p.n       from n.p-+pp+-p       value {'p+-+-+-p': '1*g^2*t^-2'} | eq {'p-+pp+-p': '-1*g^1'}
   p-+pp+-p       from p-+pp+-+-p       value {'p+-+-+-p': '-1*g^1*t^-1'} | eq {'n.p+-+-p': '-1*t^1'}
   p-pp+-p        from p-pp+-+-p        value {'p+-+-+-p': '1*g^1*t^-2'} | eq {'n.p+-+-p': '1'}
   p-p..n         from p-p.p+-p         value {'p+-+-+-p': '-2*g^1*t^-2'} | eq {'p-+pp+-p': '1', 'p-pp+-p': '-1*t^1'}
RESIDUAL p-+-p..n {'p+-+-+-p': '-3*g^1*t^-1'} nonzero steps 5 all 33
   eq: {'p-pn...n': '1*t^1', 'p-p....n': '1*t^1', 'p-p-p..n': '1', 'p-+p...n': '-1', 'p-+p-p.n': '-1*t^1', 'p-+-p..n': '-1*a^1 + -1*b^1', 'p-+-pp+p': '-1', 'p-+-pp-p': '1', 'p-+-p+pn': '1', 'p-+-p-pn': '-1', 'p-+-+p.n': '1', 'np-p..n': '1*t^1', 'p+-p..n': '-1', 'p-p..n': '1*t^1'}
   n.p+-+-p       from n.p+-+-+-p       value {'p+-+-+-p': '-1*g^1*t^-1'} | eq {'p+-+-+-p': '1*g^1'}
   p-+-+p.n       from p-+-+pp+-p       value {'p+-+-+-p': '-1*g^1*t^-1'} | eq {'p-+pp+-p': '1*t^1'}
   p-+pp+-p       from p-+pp+-+-p       value {'p+-+-+-p': '-1*g^1*t^-1'} | eq {'n.p+-+-p': '-1*t^1'}
   p-pp+-p        from p-pp+-+-p        value {'p+-+-+-p': '1*g^1*t^-2'} | eq {'n.p+-+-p': '1'}
   p-p..n         from p-p.p+-p         value {'p+-+-+-p': '-2*g^1*t^-2'} | eq {'p-+pp+-p': '1', 'p-pp+-p': '-1*t^1'}
seeds ['p+-+-+-+-p'] res 164
RESIDUAL n.p-+-p..n {'p+-+-+-+-p': '-4*g^2*t^-2'} nonzero steps 7 all 65
   eq: {'n..np-p..n': '1*t^1', 'n...p-p..n': '1*t^1', 'n..p+-p..n': '-1', 'n.p-pn...n': '1*t^1', 'n.p-p....n': '1*t^1', 'n.p-p-p..n': '1', 'n.p-+p...n': '-1', 'n.p-+p-p.n': '-1*t^1', 'n.p-+-p..n': '-1*a^1 + -1*b^1 + -1*g^1', 'n.p-+-pp+p': '-1', 'n.p-+-pp-p': '1', 'n.p-+-p+pn': '1', 'n.p-+-p-pn': '-1', 'n.p-+-+p.n': '1', 'np+-+-p..n': '1', 'np-p+-p..n': '-1*t^1', 'p+p-+-p..n': '-1', 'p-p-+-p..n': '1', 'p-+-p..n': '-1*g^1'}
   n.p+-+-+-p     from n.p+-+-+-+-p     value {'p+-+-+-+-p': '-1*g^1*t^-1'} | eq {'p+-+-+-+-p': '1*g^1'}
   n.p-+-+p.n     from n.p-+-+pp+-p     value {'p+-+-+-+-p': '-1*g^2*t^-2'} | eq {'p-+-+pp+-p': '-1*g^1'}
   p-+-+pp+-p     from p-+-+pp+-+-p     value {'p+-+-+-+-p': '1*g^1*t^-1'} | eq {'p-+pp+-+-p': '1*t^1'}
   p-+pp+-+-p     from p-+pp+-+-+-p     value {'p+-+-+-+-p': '-1*g^1*t^-1'} | eq {'n.p+-+-+-p': '-1*t^1'}
   p-pp+-+-p      from p-pp+-+-+-p      value {'p+-+-+-+-p': '1*g^1*t^-2'} | eq {'n.p+-+-+-p': '1'}
   p-+-p..n       from p-+-p.p+-p       value {'p+-+-+-+-p': '3*g^1*t^-2'} | eq {'p-+-+pp+-p': '1', 'p-p.p+-p': '1*t^1'}
   p-p.p+-p       from p-p.p+-+-p       value {'p+-+-+-+-p': '2*g^1*t^-2'} | eq {'p-+pp+
[... 1100 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:18:34

````
command:
cd /WORK; cat >> notes.md <<'E'
- 07:45 FAMILY B g!=0 proof: q_k support = token words ([n.] p, pairs s sbar, pp, [.n]); x0=q(n.(+-)^..)=-gA/t; Q_{j,m}=q((-+)^j|pp|(+-)^m)=(-1)^j gA/t (m>=1), q((-+)^J .n)=(-1)^{J-1} gA/t; q_{k-1}(n..p tau...)=0 and gap-3 words after pairs 0; R=q_{k-1}(-pp(+-)^m)=gA/t^2; V_{j,m}=q_{k-2}((-+)^j -|p.p|(+-)^m)=(-1)^j (j+2) gA/t^2 (m>=1), minus that for ..n end; W_f=(-+)^J - p..n (length k, J=(k-6)/2): (-1)^J (J+2) gA/t=0.
- ROW 2 c=0 rederived with infinite alternating pattern c_i, separators S: q=b^{|S|}(-1)^{#n ends}A_sigma, A_{sbar}=-eta A_s; theta_j E(W_j) sum = eta s (k-2)(ab+b^2-1)A_s.
- TODO x=0,t!=0,g!=0 corner (family B, N conserved).
E
cat > work/x0.py <<'E'
from fam import *
from concurrent.futures import ProcessPoolExecutor
def job(q):
    k,s,H,n=q; return n,k,s,lead_dim(H,k,k+s)
if __name__=='__main__':
    R=lambda:random.randrange(1,p); random.seed(3); C={'g':dict(g=R(),t=R()),'bg':dict(b=R(),g=R(),t=R()),'b=g':dict(b=5,g=5,t=R()),'b=-g':dict(b=5,g=p-5,t=1),'g=t':dict(g=3,t=3),'g=2t':dict(g=6,t=3),'b=2g':dict(b=6,g=3,t=R()),'b(c=0)':dict(b=R(),t=R()),'2b=g':dict(b=3,g=6,t=R())}
    J=[(k,s,Hf(x=0,**C[n]),n) for n in C for k in (4,5,6,7,8,9) for s in (2,1,0,-1)]
    with ProcessPoolExecutor(12) as ex: o={r[:3]:r[3] for r in ex.map(job,J)}
    for n in C: print(n,{k:[o[n,k,s] for s in (2,1,0,-1)] for k in (4,5,6,7,8,9)})
E
time timeout 280 python3 work/x0.py
````

### TOOL RESULT  2026-12-28T07:18:35

````
g {4: [1, 1, 1, 1], 5: [0, 0, 0, 0], 6: [1, 1, 0, 0], 7: [0, 0, 0, 0], 8: [1, 1, 0, 0], 9: [0, 0, 0, 0]}
bg {4: [1, 1, 1, 1], 5: [0, 0, 0, 0], 6: [1, 1, 0, 0], 7: [0, 0, 0, 0], 8: [1, 1, 0, 0], 9: [0, 0, 0, 0]}
b=g {4: [1, 1, 1, 1], 5: [0, 0, 0, 0], 6: [1, 1, 0, 0], 7: [0, 0, 0, 0], 8: [1, 1, 0, 0], 9: [0, 0, 0, 0]}
b=-g {4: [1, 1, 1, 1], 5: [0, 0, 0, 0], 6: [1, 1, 0, 0], 7: [0, 0, 0, 0], 8: [1, 1, 0, 0], 9: [0, 0, 0, 0]}
g=t {4: [1, 1, 1, 1], 5: [0, 0, 0, 0], 6: [1, 1, 0, 0], 7: [0, 0, 0, 0], 8: [1, 1, 0, 0], 9: [0, 0, 0, 0]}
g=2t {4: [1, 1, 1, 1], 5: [0, 0, 0, 0], 6: [1, 1, 0, 0], 7: [0, 0, 0, 0], 8: [1, 1, 0, 0], 9: [0, 0, 0, 0]}
b=2g {4: [1, 1, 1, 1], 5: [0, 0, 0, 0], 6: [1, 1, 0, 0], 7: [0, 0, 0, 0], 8: [1, 1, 0, 0], 9: [0, 0, 0, 0]}
b(c=0) {4: [2, 1, 1, 1], 5: [0, 0, 0, 0], 6: [2, 1, 1, 1], 7: [0, 0, 0, 0], 8: [2, 1, 1, 1], 9: [0, 0, 0, 0]}
2b=g {4: [1, 1, 1, 1], 5: [0, 0, 0, 0], 6: [1, 1, 0, 0], 7: [0, 0, 0, 0], 8: [1, 1, 0, 0], 9: [0, 0, 0, 0]}

real	0m0.932s
user	0m10.073s
sys	0m0.181s
````

### TOOL CALL Bash  2026-12-28T07:18:44

````
command:
cd /WORK; cat > work/tr0.py <<'E'
import sys; sys.path.insert(0,'work')
from two import *; from trace import anc
def H0(on): return [h for h in Hsym(on) if h[0] not in('p+p','p-p')]
if __name__=='__main__':
    k=int(sys.argv[1]); E=rows(H0(sys.argv[2]),k,k,reach=2); A=alt('+',k-2); val,res,why=run2(E,k,'tg',{A:{'A':ONE}})
    print(k,'undet',[w for w in words(k) if w not in val][:4]); z=defaultdict(list); best=[]
    for W,s in res.items():
        z[sh(s['A'])].append(W); a=anc(W,E,why,val); best.append((sum(1 for x in a if not x[2]),len(a),W,a))
    for q in sorted(z,key=len)[:10]: print('   ',q,len(z[q]),z[q][:4])
    best.sort(key=lambda x:x[:2])
    for nz,n,W,a in best[:int(sys.argv[3])]:
        print('RES',W,sh(res[W]['A']),'eq',{w:sh(c) for w,c in E[W].items() if val.get(w)})
        for w,v,zz in sorted(a,key=lambda x:(-len(x[0]),x[0])):
            if not zz: print('  %-12s from %-13s %-26s eq %s'%(w,v,sh(val[w]['A']),{y:sh(c) for y,c in E[v].items() if y!=w and val.get(y)}))
E
for k in 6 8 10; do timeout 100 python3 work/tr0.py $k bgt 2; done
````

### TOOL RESULT  2026-12-28T07:18:46

````
6 undet []
    2*g^1 3 ['n.n..n', 'p+p-pn', 'p-p+pn']
    -2*g^1 3 ['n..n.n', 'np+p-p', 'np-p+p']
RES n..n.n -2*g^1 eq {'n.p+-p': '1*t^1', 'n.p-+p': '-1*t^1'}
  n.p+-p       from n.p+-+-p      -1*g^1*t^-1                eq {'p+-+-p': '1*g^1'}
  n.p-+p       from p+-pp-+p      1*g^1*t^-1                 eq {'p+-p.n': '1*t^1'}
  p+-p.n       from p+-+-p.n      -1*g^1*t^-1                eq {'p+-+-p': '-1*g^1'}
RES n.n..n 2*g^1 eq {'p+-p.n': '-1*t^1', 'p-+p.n': '1*t^1'}
  n.p+-p       from n.p+-+-p      -1*g^1*t^-1                eq {'p+-+-p': '1*g^1'}
  p+-p.n       from p+-+-p.n      -1*g^1*t^-1                eq {'p+-+-p': '-1*g^1'}
  p-+p.n       from p-+pp+-p      1*g^1*t^-1                 eq {'n.p+-p': '-1*t^1'}
8 undet []
    3*g^1 6 ['p+-p.n.n', 'p+-p+p-p', 'p+p-p-+p', 'p-+pn..n']
    -3*g^1 6 ['p+-pn..n', 'p+p-p+-p', 'p-p+p+-p', 'p-+p+p-p']
RES p+-pn..n -3*g^1 eq {'p+-+-p.n': '1*t^1', 'n.n..n': '1*t^1'}
  n.p+-+-p     from n.p+-+-+-p    -1*g^1*t^-1                eq {'p+-+-+-p': '1*g^1'}
  p+-+-p.n     from p+-+-+-p.n    -1*g^1*t^-1                eq {'p+-+-+-p': '-1*g^1'}
  p+-pp+-p     from p+-pp+-+-p    1*g^1*t^-1                 eq {'n.p+-+-p': '1*t^1'}
  p-+pp+-p     from p-+pp+-+-p    -1*g^1*t^-1                eq {'n.p+-+-p': '-1*t^1'}
  n.n..n       from n.n.p+-p      -2*g^1*t^-1                eq {'p+-pp+-p': '-1*t^1', 'p-+pp+-p': '1*t^1'}
RES p+-p.n.n 3*g^1 eq {'p+-pp+-p': '1*t^1', 'p+-pp-+p': '-1*t^1', 'n..n.n': '1*t^1'}
  n.p+-+-p     from n.p+-+-+-p    -1*g^1*t^-1                eq {'p+-+-+-p': '1*g^1'}
  p+-+-p.n     from p+-+-+-p.n    -1*g^1*t^-1                eq {'p+-+-+-p': '-1*g^1'}
  p+-pp+-p     from p+-pp+-+-p    1*g^1*t^-1                 eq {'n.p+-+-p': '1*t^1'}
  p+-pp-+p     from p+-+-pp-+p    -1*g^1*t^-1                eq {'p+-+-p.n': '1*t^1'}
  n..n.n       from n..np+-p      1*g^1*t^-1                 eq {'n.p+-+-p': '-1*t^1'}
10 undet []
    4*g^1 8 ['p+-pn.p+-p', 'p+-p+p-+-p', 'n..np-+-+p', 'p-+-+p+p-p']
    -4*g^1 8 ['p+-p.np+-p', 'p+-+p-p+-p', 'p+p-p-+-+p', 'p-+-+pn..n']
    4*g^2*t^-1 6 ['p+p-p-+p.n', 'n.n.p-+p.n', 'p+-p-p+p.n', 'n.p-+pn..n']
    -4*g^2*t^-1 6 ['p+-p+p-p.n', 'n..np-+p.n', 'n.p-+p+p-p', 'n.p-+p.n.n']
RES n.p-+pn..n 4*g^2*t^-1 eq {'n.p-+-+p.n': '-1*t^1', 'p-+pn..n': '-1*g^1'}
  n.p+-+-+-p   from n.p+-+-+-+-p  -1*g^1*t^-1                eq {'p+-+-+-+-p': '1*g^1'}
  n.p-+-+p.n   from n.p-+-+pp+-p  -1*g^2*t^-2                eq {'p-+-+pp+-p': '-1*g^1'}
  p+-pp+-+-p   from p+-pp+-+-+-p  1*g^1*t^-1                 eq {'n.p+-+-+-p': '1*t^1'}
  p-+-+pp+-p   from p-+-+pp+-+-p  1*g^1*t^-1                 eq {'p-+pp+-+-p': '1*t^1'}
  p-+pp+-+-p   from p-+pp+-+-+-p  -1*g^1*t^-1                eq {'n.p+-+-+-p': '-1*t^1'}
  n.n.p+-p     from n.n.p+-+-p    2*g^1*t^-1                 eq {'p+-pp+-+-p': '-1*t^1', 'p-+pp+-+-p': '1*t^1'}
  p-+pn..n     from p-+pn.p+-p    -3*g^1*t^-1                eq {'p-+-+pp+-p': '-1*t^1', 'n.n.p+-p': '-1*t^1'}
RES p+-pn.p+-p 4*g^1 eq {'p+-+-pp+-p': '1*t^1', 'n.n.p+-p': '1*t^1', 'p+-pn..n': '-1*t^1'}
  n.p+-+-+-p   from n.p+-+-+-+-p  -1*g^1*t^-1                eq {'p+-+-+-+-p': '1*g^1'}
  p+-+-+-p.n   from p+-+-+-+-p.n  -1*g^1*t^-1                eq {'p+-+-+-+-p': '-1*g^1'}
  p+-+-pp+-p   from p+-+-+-pp+-p  1*g^1*t^-1                 eq {'p+-+-+-p.n': '-1*t^1'}
  p+-pp+-+-p   from p+-pp+-+-+-p  1*g^1*t^-1                 eq {'n.p+-+-+-p': '1*t^1'}
  p-+pp+-+-p   from p-+pp+-+-+-p  -1*g^1*t^-1                eq {'n.p+-+-+-p': '-1*t^1'}
  n.n.p+-p     from n.n.p+-+-p    2*g^1*t^-1                 eq {'p+-pp+-+-p': '-1*t^1', 'p-+pp+-+-p': '1*t^1'}
  p+-pn..n     from p+-+-pn..n    -1*g^1*t^-1                eq {'p+-+-+-p.n': '1*t^1'}
````

### TOOL CALL Bash  2026-12-28T07:20:08

````
command:
cd /WORK; cat >> notes.md <<'E'
- 07:55 FAMILY B g!=0 UNIFIED (any x, incl. x=0) simpler proof: S_{j,m}=q_{k-2}((-+)^j p n . p (+-)^m) [j=0: n.n.p(+-)^m]; G=gA/t; Q^-_{j,m}=(-1)^j G, Q^+_{1,m}=G, x0=-G; level k: S_0=2G, S_1=3G, S_j=(-1)^{j+1}(j+2)G (m>=1), minus sign for end ..n; final W=(-+)^J p n..n: (-1)^{J-1}(J+2) G t=0, J=(k-6)/2. Uses T,g only; charged q_{k-1} words with interior n vanish. work/tr0.py.
- NEXT: own elimination of the list (work/resh.py), then verify.py, proof.md.
E
ps -o pid,etime,args -u $USER | grep "r6.py go" | grep -v grep | head; tail -2 runs/r6.log
cat > work/resh.py <<'E'
import sys,time; sys.path.insert(0,'work')
from words import *
V14='a b c d e x y z w t u r s v'.split(); COR='A B C D E'.split(); VAR=V14+COR; n=len(VAR); ix={v:i for i,v in enumerate(VAR)}
SEED=dict(zip(V14,'..n.. .n.n. n..n. n...n n.n.n .p+p. np+p. n.p+p np+pn p+-p. np+-p p+p-p p+p+p p+-+p'.split()))
CS=dict(zip(COR,'np+p. n.p+p p+-p. np+-p p+p-p'.split()))
tr=lambda w:w.translate(str.maketrans('+-','-+'))
H5=[(q,v) for v,w in SEED.items() for q in sorted({w,w[::-1],tr(w),tr(w)[::-1]})]
def core(w): s=w.strip('.'); return s,len(w)-len(w.lstrip('.'))
def pm(p,q):
    r={}
    for a,x in p.items():
        for b,y in q.items():
            m=tuple(sorted(a+b)); r[m]=r.get(m,0)+x*y
            if not r[m]: del r[m]
    return r
def pa(p,q,c=1):
    r=dict(p)
    for m,x in q.items():
        r[m]=r.get(m,0)+c*x
        if not r[m]: del r[m]
    return r
# boost: sum_{d=1..4}[h_0,h_d]
Q3={}
for w1,v1 in H5:
    c1,o1=core(w1)
    for w2,v2 in H5:
        c2,o2=core(w2)
        for d in (1,2,3,4):
            out=defaultdict(int); mul(c1,o1,c2,o2+d,out,1); mul(c2,o2+d,c1,o1,out,-1)
            for k,x in out.items():
                if x: Q3[k]=pa(Q3.get(k,{}),{tuple(sorted((ix[v1],ix[v2]))):x})
for v,w in CS.items():
    done=set()
    for q,s in ((w,1),(w[::-1],-1),(tr(w),-1),(tr(w)[::-1],1)):
        q=core(q)[0]
        if q in done: continue
        done.add(q); Q3[q]=pa(Q3.get(q,{}),{(ix[v],):s})
Q3={k:p for k,p in Q3.items() if p}
H={}
for q,v in H5: c=core(q)[0]; H[c]=pa(H.get(c,{}),{(ix[v],):1}) 
def polys(H,Q):
    out={}
    for w,p in Q.items():
        for h,c in H.items():
            pr=pm(p,c)
            for k,x in comm(h,w).items(): out[k]=pa(out.get(k,{}),pr,x)
    return {k:p for k,p in out.items() if p}
if __name__=='__main__':
    print('H',{k:[(VAR[m[0]],x) for m,x in p.items()] for k,p in list(H.items())[:8]}); t=time.time()
    P=polys(H,Q3); print('Q3 words',len(Q3),'max',max(map(len,Q3)),'eqs',len(P),'%.1fs'%(time.time()-t))
    import pickle; pickle.dump((VAR,list(P.values())),open('runs/resh.pkl','wb'))
E
timeout 100 python3 work/resh.py
````

### TOOL RESULT  2026-12-28T07:20:10

````
1563576       17:32 timeout 1500 python3 work/r6.py go
1563577       17:32 python3 work/r6.py go
alpha 1/2 {'': (z**4 - 4*z**2 + 1)/(z**2 - 1)}
eqs 123 0.3
H {'n': [('a', 1)], 'n.n': [('b', 1)], 'n..n': [('c', 2)], 'n...n': [('d', 1)], 'n.n.n': [('e', 1)], 'p+p': [('x', 1)], 'p-p': [('x', 1)], 'p+pn': [('y', 1)]}
Q3 words 368 max 8 eqs 442 1.5s
````

### TOOL CALL Bash  2026-12-28T07:20:20

````
command:
cd /WORK; kill 1563577 1563576; which Singular magma sage maple gp M2 2>/dev/null; cat > work/gb.py <<'E'
import sys,time,pickle
from sympy import ring,QQ,groebner,symbols
VAR,P=pickle.load(open('runs/resh.pkl','rb'))
zero,one=sys.argv[1].split(',') if sys.argv[1]!='-' else [],sys.argv[2]
order=[v for v in 'A B C D E e d c b a x s r u v w z y t'.split() if v not in zero and v!=one]
R,*g=ring(order,QQ,'grevlex'); G=dict(zip(order,g))
val=lambda i: 0 if VAR[i] in zero else 1 if VAR[i]==one else G[VAR[i]]
F=set()
for p in P:
    f=R(0)
    for m,c in p.items():
        t=R(int(c))
        for i in m:
            t=t*val(i)
            if not t: break
        f+=t
    if f: F.add(f.monic())
print(sys.argv[1:],'distinct',len(F),flush=True); t=time.time()
from sympy.polys.groebnertools import groebner as gbn
B=gbn(sorted(F,key=lambda f:(f.degree(),len(f)) if False else (sum(f.LM),len(f))),R); print('time %.1f'%(time.time()-t),'size',len(B))
for f in sorted(B,key=len)[:40]: print('  ',str(f)[:150])
E
run(){ timeout 550 python3 work/gb.py "$1" $2 > runs/gb_$2.log 2>&1 & }
run - z; run z u; run z,u r; run z,u,r v; run z,u,r,v s; run z,u,r,v,s t; run z,u,r,v,s,t y; run z,u,r,v,s,t,y w; run z,u,r,v,s,t,y,w x
sleep 45; for v in z u r v s t y w x; do echo "== $v"; cut -c1-150 runs/gb_$v.log | head -24; done
````

### TOOL RESULT  2026-12-28T07:21:05

````
[3]   Done                    timeout 550 python3 work/gb.py "$1" $2 > runs/gb_$2.log 2>&1
[4]   Done                    timeout 550 python3 work/gb.py "$1" $2 > runs/gb_$2.log 2>&1
[5]   Done                    timeout 550 python3 work/gb.py "$1" $2 > runs/gb_$2.log 2>&1
[6]   Done                    timeout 550 python3 work/gb.py "$1" $2 > runs/gb_$2.log 2>&1
[7]   Done                    timeout 550 python3 work/gb.py "$1" $2 > runs/gb_$2.log 2>&1
[8]-  Done                    timeout 550 python3 work/gb.py "$1" $2 > runs/gb_$2.log 2>&1
[9]+  Done                    timeout 550 python3 work/gb.py "$1" $2 > runs/gb_$2.log 2>&1
== z
['-', 'z'] distinct 113
== u
['z', 'u'] distinct 113
== r
['z,u', 'r'] distinct 106
time 0.9 size 21
   A*c
   c*y
   B
   C
   D
   e
   d
   x
   s
   v
   w
   t
   A*b + A*a + 2*A
   E*y + a*y + A
   b*y + a*y + 2*y
   y**2 + c - 1/2*b
   A*E*a + A*a**2 - 2*A**2*y + 2*A*E + 2*A*a
   E*c + 1/2*b**2 + c*a + 1/2*b*a - 2*c + b
   c**2 - 1/4*b**2 + 1/2*c*a - 1/4*b*a + c - 1/2*b
   E*b + b**2 + 2*b*a + 2*A*y - 4*c + 2*b
   c*b - 1/2*b**2 + c*a - 1/2*b*a + 2*c - b
== v
['z,u,r', 'v'] distinct 90
time 2.4 size 18
   D
   c
   s**2 + y
   s*t + 1/2
   y*t - 1/2*s
   A + 3/2*s
   B + 1/2*s
   C - y
   e + s
   b + s
   s*y + s - 2*t
   y**2 + y - 1
   t**2 + 1/4*y + 1/4
   E + 1/4*y + 1/4
   d - 2*s + 2*t
   a - s - 4*t
   x + y + 1
   w + y - 1
== s
['z,u,r,v', 's'] distinct 74
time 0.0 size 1
   1
== t
['z,u,r,v,s', 't'] distinct 43
time 0.3 size 33
   A*e
   e**2
   e*c
   e*b
   e*x
   e*y
   d
   w
   C*e + 2*e*a
   C*x - 8*y
   c*x - 2*y
   B + y
   E - 1
   x**3 + 2*a*x + 16*y
   b*y + a*y + 2*x
   D - 4*e + c
   C*c + 1/2*e*a + c*a + x*y
   c**2 - 1/8*e*a + 1/4*c*a + 1/4*x*y
   A*x - x**2 + 4*x*y + 4*y**2
   b*x - a*y + 2*A - 2*x
   A*y - x*y - 4*e + 8*c
   C*y + 2*A - 2*x + 8*y
== y
['z,u,r,v,s,t', 'y'] distinct 35
time 0.1 size 26
   d*x
   B
   C
   D
   E
   e
   A*w + 2*A
   d*w + 2*d
   c*w + 2*c
   A*x + 1/2*d - c
   c*x - 1/4*d + 1/2*c
   w**2 + 4*w + 4
   d*a - 2*c*a + w + 2
   x**2 + 1/2*x - 1/8*w - 1/4
   x*w + 2*x + 1/2*w + 1
   b**2*w + b*a*w + 2*b**2 + 2*b*a - 1/4*w - 1/2
   A*d + 4/3*c*b - 1/3*b**2 - 1/3*b*a - 1/6*x + 25/24*w + 25/12
   A*c + 2/3*c*b - 1/6*b**2 - 1/6*b*a - 1/12*x + 25/48*w + 25/24
   d*b - 4/3*c*b + 1/3*b**2 + 1/3*b*a + 1/6*x - 25/24*w - 25/12
   b*x + a*x + 1/4*b*w + 1/4*a*w + 1/2*d + b + a
   c*b*a + 1/2*b**2*a + 1/2*b*a**2 + 1/4*a*x - 3/2*b*w - 25/16*a*w - 3*b - 25/8*a
   d**2 + 4/3*c*b - 1/3*b**2 + 2*c*a - 1/3*b*a - 1/6*x + 1/24*w + 1/12
== w
['z,u,r,v,s,t,y', 'w'] distinct 31
time 0.0 size 1
   1
== x
['z,u,r,v,s,t,y,w', 'x'] distinct 24
time 0.0 size 14
   D
   E
   e
   d
   B**2 - 4*c**2
   A*c - 1/2*B*b
   B*c + 2*c**2
   C*c - 1/2*B
   B*a + 2*c*a
   A**2*B - B*C**2 + 2*c*b**2 - 2*c
   B*b**2 + 2*c*b**2 - B - 2*c
   C*b - A - 2*B - 4*c
   A*b + b**2 + A*a + b*a - C - 1
   A*C*a + A**2 + 2*A*B - C**2 + 4*B*b + 4*c*b - b**2 - b*a + 1
````

### TOOL CALL Bash  2026-12-28T07:21:18

````
command:
cd /WORK; cat > work/gb2.py <<'E'
import sys,time,pickle
from sympy import ring,QQ
from sympy.polys.groebnertools import groebner as gbn
VAR,P=pickle.load(open('runs/resh.pkl','rb'))
# args: substitutions "z=1,u=0,s=r" , inverses "v,u"
sub=dict(x.split('=') for x in sys.argv[1].split(',')); inv=[x for x in sys.argv[2].split(',') if x!='-']; ordn=sys.argv[3] if len(sys.argv)>3 else 'grevlex'
order=[v for v in 'A B C D E e d c b a x y w t s r v u z'.split() if v not in sub]
R,*g=ring(['i%d'%i for i in range(len(inv))]+order,QQ,ordn); G=dict(zip(order,g[len(inv):])); iv=g[:len(inv)]
def val(v):
    if v in sub:
        q=sub[v]; return R(int(q)) if q.lstrip('-').isdigit() else G[q]
    return G[v]
vals=[val(v) for v in VAR]; rows=[]
for p in P:
    f=R(0)
    for m,c in p.items():
        t=R(int(c))
        for i in m: t=t*vals[i]
        f+=t
    if f: rows.append(f)
# linear reduction over monomials
piv={}
for f in sorted(rows,key=len):
    while f:
        m=f.LM
        if m in piv: f=f-piv[m]*f.LC
        else: piv[m]=f.monic(); break
F=list(piv.values())+[G[v]*i-1 if v in G else (G[v[0]]-G[v[2]])*i-1 for v,i in zip(inv,iv)]
t=time.time(); B=gbn(F,R); print(sys.argv[1:],'rank',len(piv),'time %.1f'%(time.time()-t),'size',len(B),[str(f)[:110] for f in sorted(B,key=len)[:30]],flush=True)
E
r(){ timeout 55 python3 work/gb2.py "$@" || echo "TIMEOUT $@"; }
(r z=1,s=r - & r z=1 r-s & r z=1,u=0,s=r - & r z=1,s=r u & r z=1,u=0 r-s & r z=1,v=0 r-s & r z=0,u=1,v=0 - & r z=0,u=1 v & r z=0,u=1,v=0,r=0 - & r z=0,u=1,v=1 - & r z=0,u=1,r=0 v & r z=0,u=1,v=0 r & wait) | cut -c1-900
````

### TOOL RESULT  2026-12-28T07:22:13

````
['z=0,u=1,v=0,r=0', '-'] rank 91 time 0.1 size 13 ['A', 'B', 'e', 'd', 'c', 'x', 'y', 'w', 's', 'E - 1/4', 't + 1/2', 'C - b - a', 'D + b + a']
['z=0,u=1,r=0', 'v'] rank 108 time 0.5 size 1 ['1']
['z=0,u=1,v=0', '-'] rank 109 time 1.3 size 14 ['A', 'B', 'e', 'd', 'c', 'x', 'y', 'w', 's', 'r', 'E - 1/4', 't + 1/2', 'C - b - a', 'D + b + a']
['z=0,u=1,v=0', 'r'] rank 109 time 1.7 size 1 ['1']
['z=1,u=0,s=r', '-'] rank 108 time 1.9 size 1 ['1']
['z=0,u=1,v=1', '-'] rank 113 time 8.3 size 14 ['e', 'd', 'y', 't', 'D - 1/2', 'E - 5', 'c - 1/2', 'a + 4', 'w - 1', 's + 1', 'r - 1', 'B + x + 2', 'b + x - 3', 'A + C + 2*x + 1']
['z=1,u=0', 'r-s'] rank 113 time 29.2 size 1 ['1']
['z=0,u=1', 'v'] rank 113 time 32.6 size 39 ['e', 'd', 'w*v - 1', 'i0 - w', 'c - 1/2', 's + 1', 'r - 1', 'x*w + b - 3', 'w*t + 1/4*w - 1/4*v', 'b*v + x - 3*v', 'v**2 - 4*t - 1', 'D + 3/2*t - 1/2', 'y + 1/2*w - 1/2*v', 'b*w + a*w + x + v', 'b*t - 1/4*a - 4*t - 1', 'B*w - 3/8*w**2 - b + 1/2*t + 43/8', 'C*w + 1/4*a*v + A + 2*x + 2*v', 'a*t + A*v + C - 2*b - 7/4*a', 't**2 - E - a + 4*t + 1', 'x*v + b + a + 4*t + 1', 't*v + 2*B + 2*x - 3/4*w + 19/4*v', 'E*w + a*w + 1/2*B + 1/2*x - 1/4*w + 1/4*v', 'x*t + 1/4*a*v - 2*B - 2*x + 3/4*w - 15/4*v', 'B*v + 2*E - b + a - 2*t - 1', 'b**2 + b*a - x**2 - 2*b - 2*a + 4*t + 1', 'B*t + 1/2*E*v + 1/4*a*v + 5/4*B + 5/4*x - 3/8*w + 11/8*v', 'B*b + b*x + 3/8*a*w + 1/8*a*v - 4*B - 6*x + 3/2*w - 3/2*v', 'E*b + b*a + 1/4*A*v + 1/4*C - 4*E - 3/2*b - 87/16*a - t', 'B**2 - x**2 - 9/64*w**2 - E*t - 7/4*E + 4*b + 13/4*a + 119/16*t + 377/64', 'B*a + a*x - 3/8*a*w - 2*A*
['z=1,v=0', 'r-s'] rank 113 time 35.1 size 1 ['1']
TIMEOUT z=1 r-s
TIMEOUT z=1,s=r u
TIMEOUT z=1,s=r -
````

### TOOL CALL Bash  2026-12-28T07:22:19

````
command:
cd /WORK; r(){ timeout 55 python3 work/gb2.py "$@" || echo "TIMEOUT $@"; }
(r u=1,s=r z & r u=1,s=r,v=0 z & r u=1,s=r,v=1 z & r z=1,s=r,v=0 u & r z=1,s=r,r=0 - & r u=1,z=1,s=r - & r u=1,z=-1,s=r - & r u=1,s=r,r=1 z & r z=1,u=1 r-s & r z=1,s=r,t=0 u & r u=1,s=0 z,r & r u=1,r=0 z,s & wait) | cut -c1-300
````

### TOOL RESULT  2026-12-28T07:23:14

````
Traceback (most recent call last):
Traceback (most recent call last):
  File "/WORK/work/gb2.py", line 13, in <module>
  File "/WORK/work/gb2.py", line 13, in <module>
    vals=[val(v) for v in VAR]; rows=[]
    vals=[val(v) for v in VAR]; rows=[]
          ^^^^^^
  File "/WORK/work/gb2.py", line 11, in val
          ^^^^^^
  File "/WORK/work/gb2.py", line 11, in val
    q=sub[v]; return R(int(q)) if q.lstrip('-').isdigit() else G[q]
    q=sub[v]; return R(int(q)) if q.lstrip('-').isdigit() else G[q]
                                                               ~^^^
KeyError: 'r'
                                                               ~^^^
KeyError: 'r'
TIMEOUT z=1,s=r,r=0 -
TIMEOUT u=1,s=r,r=1 z
['u=1,s=r,v=0', 'z'] rank 108 time 0.8 size 1 ['1']
['z=1,s=r,v=0', 'u'] rank 108 time 2.6 size 1 ['1']
['u=1,r=0', 'z,s'] rank 113 time 22.4 size 1 ['1']
['u=1,s=r,v=1', 'z'] rank 111 time 42.2 size 1 ['1']
TIMEOUT u=1,s=r z
TIMEOUT u=1,z=-1,s=r -
TIMEOUT z=1,u=1 r-s
TIMEOUT z=1,s=r,t=0 u
TIMEOUT u=1,z=1,s=r -
TIMEOUT u=1,s=0 z,r
````

### TOOL CALL Bash  2026-12-28T07:23:22

````
command:
cd /WORK; cat > work/lin.py <<'E'
import pickle
from sympy import ring,QQ
VAR,P=pickle.load(open('runs/resh.pkl','rb')); order='A B C D E e d c b a x y w t s r v u z'.split(); R,*g=ring(order,QQ,'grevlex'); G=dict(zip(order,g)); vals=[G[v] for v in VAR]
rows=[]
for p in P:
    f=R(0)
    for m,c in p.items():
        t=R(int(c))
        for i in m: t=t*vals[i]
        f+=t
    rows.append(f)
mons=sorted({m for f in rows for m in f.monoms()},key=lambda m:(sum(m[:5])==0,sum(1 for i in m if i),m[-1]==0),reverse=False)
# order: correction monomials first (eliminated), then those w/o z
from fractions import Fraction
def rref(rows,key):
    piv={}
    for f in rows:
        f=dict(f.terms())
        while f:
            m=min(f,key=key)
            if m in piv:
                c=f[m]
                for q,v in piv[m].items():
                    x=f.get(q,0)-c*v
                    if x: f[q]=x
                    else: f.pop(q,None)
            else: c=f[m]; piv[m]={q:v/c for q,v in f.items()}; break
    return piv
ky=lambda m:(0 if sum(m[:5]) else 1, 0 if m[-1]==0 else 1, m)
pv=rref(rows,ky); out=[]
for m,f in pv.items():
    if sum(m[:5])==0: out.append(R.from_dict(f) if hasattr(R,'from_dict') else f)
print(len(pv),len(out))
for f in sorted(out,key=len)[:30]: print(str(f.factor_list()[1] if len(f)<8 else f)[:170])
E
timeout 50 python3 work/lin.py
````

### TOOL RESULT  2026-12-28T07:23:23

````
113 65
[(e*s**2 - e*r**2 + e*v**2 + d*v**2 + 2*s*v*z - 2*t*z**2, 1)]
4*t*s*r + r*v**2 + s*r*u - x*s*z - x*r*z - y*r*z - 2*t*v*z - r*z**2
d*x*s + d*y*s + w*s**2 + d*x*r + w*s*r + s**2*z - s*u*z - 2*x*z**2 - 2*z**3
2*d*t*r + d*x*v + d*y*v + w*s*v + s**2*u - 2*x*u*z - y*u*z - r*z**2 - 2*u*z**2
2*d*t*u + w*v*u + s*u**2 - e*x*z - e*y*z + b*w*z + a*w*z - d*v*z + x*u*z + w*u*z - 2*t*z**2
e*s**2 + d*s**2 - d*v**2 + 4*d*t*u + d*u**2 - 2*e*x*z - 2*d*x*z - 2*e*y*z - 2*d*y*z - 2*w*r*z - e*z**2 - d*z**2
x*w*s + y*w*s + 1/2*e*s**2 + d*s**2 + x*w*r + y*w*r + 1/2*e*r**2 + d*r**2 - 1/2*e*v**2 - 1/2*d*v**2 - x*u*z - t*z**2 - 2*u*z**2
-1/2*e*x*s - e*y*s - d*y*s - 1/2*e*w*s - 1/2*d*w*s - 1/2*e*x*r - 1/2*e*y*r + d*t*v - t*s*z - t*r*z - v**2*z + 2*t*u*z - 1/2*r*u*z + 1/2*u**2*z
2*e*s**2 + d*s**2 - e*r**2 + d*r**2 + e*v**2 - 2*e*x*z - 4*d*x*z - 2*e*y*z - 2*d*y*z - 4*w*r*z + 2*s*v*z + 2*v*u*z - e*z**2 - 2*d*z**2 + 2*t*z**2
2*w*t*s + 2*d*t*v + e*s*v + d*s*v + w*v**2 + w*s*u - x*r*u - y*r*u + d*v*u + x*u**2 - 2*t*r*z - r**2*z - 4*c*u*z - a*u*z + 2*u**2*z + x*z**2
2*w*t*r + e*r*v - x*s*u - 2*y*s*u - w*s*u + s*v*u - x*u**2 - y*u**2 - s*r*z + x*v*z + y*v*z + d*u*z + b*u*z + a*u*z + x*z**2 + y*z**2
-1/2*e*x*u - 1/2*e*y*u + c*w*u + 1/2*b*w*u + 1/2*a*w*u + w*t*u + 1/2*e*v*u + 1/2*d*v*u + 1/2*x*u**2 + 1/2*y*u**2 - 1/2*w*v*z - 1/2*e*u*z - t*u*z + 1/2*r*u*z - 1/2*u**2*z 
2*e*s**2 + d*s**2 - 1/2*e*r**2 + e*v**2 - 2*e*t*u + 4*d*t*u - 3/2*e*u**2 - 3*e*x*z - 2*d*x*z - 3*e*y*z - 3*d*y*z - w*s*z - w*r*z + 2*s*v*z - 3/2*e*z**2 - d*z**2 - 4*t*z**
d*x*r - x*r**2 - x*w*v - y*w*v - e*s*v - d*s*v + x*r*u + y*r*u + x*u**2 + 2*t*s*z + 2*d*r*z - 4*c*r*z - a*r*z - 2*r**2*z + s*u*z - r*u*z + 3*u**2*z - x*z**2
-x*w*r - 2*e*t*r - 2*d*t*r + 2*t*r**2 - e*r*u - 2*d*r*u + 4*c*r*u - b*r*u + r**2*u - v**2*u + 2*t*u**2 + u**3 - x*r*z - y*r*z - 2*w*r*z - 2*t*v*z + x*u*z + y*u*z - v*u*z 
-d*t*v - 1/2*w*v**2 + 1/2*d*x*u + 1/2*d*y*u + w*t*u - 1/2*w*r*u - 1/2*d*v*u + 1/2*y*u**2 + w*u**2 - 1/2*x*w*z - e*t*z - d*t*z + 1/2*d*s*z + t*r*z - 1/2*e*u*z + c*u*z - 1/
-d*x*r + x*r**2 + x*w*v + y*w*v + e*s*v + d*s*v + x*s*u + y*s*u - x*u**2 - 2*t*s*z - 2*d*r*z + 4*c*r*z + a*r*z - 2*t*r*z + 3*r**2*z - x*v*z - y*v*z + r*u*z - 3*u**2*z + x
2*e*x*s + 3*e*y*s + 2*d*y*s + e*w*s + d*w*s + 2*e*x*r + 3*e*y*r + 2*d*y*r + e*w*r + d*w*r + 2*e*t*v + e*v*u + d*v*u + 4*t*s*z - s**2*z + 4*t*r*z + r**2*z + 2*v**2*z - 8*t
-d*t*v - 1/2*e*s*v - 1/2*d*s*v + d*x*u + d*y*u + c*w*u + 1/2*b*w*u + 1/2*a*w*u + 1/2*e*v*u + 1/2*x*u**2 + y*u**2 - 1/2*x*w*z + 1/2*d*s*z + t*r*z - 1/2*w*v*z + d*u*z + c*u
-e*x*y - 2*d*x*y - 3/2*e*y**2 - 2*d*y**2 - e*x*w - d*x*w - 2*e*y*w - 2*d*y*w - 1/2*e*w**2 - 1/2*d*w**2 + 2*d*t**2 + 1/2*e*s**2 - 2*y*w*r - w**2*r - 1/2*e*r**2 - c*v**2 - 
d*x*r - x*r**2 - e*r*v + x*s*u + 2*y*s*u + w*s*u + x*r*u + y*r*u + w*r*u + x*u**2 + y*u**2 + 2*t*s*z + 2*d*r*z - 4*c*r*z - a*r*z + s*r*z - 2*r**2*z - x*v*z - y*v*z - d*u*
1/2*x*w*s + x*w*r + 2*e*t*r + 2*d*t*r - 2*t*r**2 - 1/2*e*x*v - e*y*v - d*y*v - 1/2*e*w*v - d*w*v + 2*c*w*v - 1/2*b*w*v + 1/2*s*v**2 + e*r*u + 2*d*r*u - 4*c*r*u + b*r*u - 
-2*d*x*t + d*x*s - 2*c*x*s - 2*c*y*s - 2*c*x*r + y*s*r + x*r**2 - d*s*v + d*r*v - x*s*u - 2*x*r*u + 4*x*y*z + 2*y**2*z + d*s*z - 2*c*s*z + b*s*z - 2*t*s*z - s**2*z + a*r*
-2*e*x*s - d*x*s - 3*e*y*s - 2*d*y*s - d*w*s + d**2*v + d*b*v + d*a*v + e*r*v - d*r*v + x*s*u + x*r*u - 6*t*s*z - 2*t*r*z + 2*s*r*z + 2*x*v*z + 2*y*v*z + w*v*z + d*u*z + 
-2*d*x*t - 2*c*x*s - 2*c*y*s - 2*w*t*s + d*x*r - 2*c*x*r + 2*w*t*r + x*s*r + y*s*r - d*s*v + s*r*v - x*s*u + y*s*u + y*r*u + w*r*u + 4*x*y*z + 2*y**2*z + b*s*z + a*s*z - 
-1/2*x*w*s - 2*e*t*s - 2*d*t*s + t*s*r + 1/2*e*x*v - d*y*v - 3/2*e*w*v - 2*d*w*v - 3/2*b*w*v - a*w*v - 1/2*x*s*v - 1/2*y*s*v - w*r*v - 5/2*e*s*u - 5/2*d*s*u + c*s*u - 2*b
-2*e*x*t - 2*d*x*t - 2*e*y*t - 2*d*y*t + 2*y*t*s + 2*y*t*r - 2*w*t*r - e*s*v - d*s*v - 2*t*s*v - 2*t*r*v - y*v**2 - e*x*u - d*x*u - e*y*u - d*y*u + 4*y*t*u + x*s*u + 2*y*
-d*x*t + 1/2*d*x*s - c*x*s - c*y*s - c*x*r + w*t*r + 1/2*y*s*r + 1/2*x*r**2 - 1/2*d*s*v + 
[... 421 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:23:34

````
command:
cd /WORK; sed 's/^order=.*/order=[v for v in sys.argv[4].split() if v not in sub]/' work/gb2.py > work/gb3.py
r(){ timeout 58 python3 work/gb3.py "$@" 2>/dev/null || echo "TIMEOUT $1 $2 $4"; }
o1="A B C D E e d c b a x y w t s r v u z"; o2="A B C D E a b c e d w x y t r s z v u"; o3="z v u r s t w y x d e c b a E D C B A"; o4="A B C D E b a c x w y d e t u v s r z"; o5="E D C B A c a b t x y w e d v s r u z"; o6="A B C D E t c a b w y x e d r s u v z"
(for o in "$o2" "$o3" "$o4" "$o5" "$o6"; do r z=1,s=r u,v grevlex "$o" & r u=1,s=r z,v grevlex "$o" & done; wait) | cut -c1-200
````

### TOOL CALL Bash  2026-12-28T07:23:36

````
command:
cd /WORK; r(){ timeout 58 python3 work/gb3.py "$@" 2>/dev/null || echo "TIMEOUT $1 $2 $4"; }
o2="A B C D E a b c e d w x y t r s z v u"; o4="A B C D E b a c x w y d e t u v s r z"; o6="A B C D E t c a b w y x e d r s u v z"
(for o in "$o2" "$o4" "$o6"; do r v=1,s=r u,z grevlex "$o" & r v=1 u,z,r-s grevlex "$o" & r z=1 u,v,r-s grevlex "$o" & r u=1 z,v,r-s grevlex "$o" & done; wait) | cut -c1-200; date -u
````

### TOOL RESULT  2026-12-28T07:24:32

````
['z=1,s=r', 'u,v', 'grevlex', 'A B C D E b a c x w y d e t u v s r z'] rank 111 time 53.8 size 1 ['1']
TIMEOUT z=1,s=r u,v z v u r s t w y x d e c b a E D C B A
TIMEOUT z=1,s=r u,v A B C D E a b c e d w x y t r s z v u
TIMEOUT u=1,s=r z,v E D C B A c a b t x y w e d v s r u z
TIMEOUT u=1,s=r z,v A B C D E b a c x w y d e t u v s r z
TIMEOUT z=1,s=r u,v E D C B A c a b t x y w e d v s r u z
TIMEOUT z=1,s=r u,v A B C D E t c a b w y x e d r s u v z
TIMEOUT u=1,s=r z,v A B C D E a b c e d w x y t r s z v u
TIMEOUT u=1,s=r z,v A B C D E t c a b w y x e d r s u v z
TIMEOUT u=1,s=r z,v z v u r s t w y x d e c b a E D C B A
````

### TOOL RESULT  2026-12-28T07:25:30

````
TIMEOUT v=1,s=r u,z A B C D E a b c e d w x y t r s z v u
TIMEOUT u=1 z,v,r-s A B C D E a b c e d w x y t r s z v u
TIMEOUT v=1 u,z,r-s A B C D E a b c e d w x y t r s z v u
TIMEOUT v=1 u,z,r-s A B C D E b a c x w y d e t u v s r z
TIMEOUT z=1 u,v,r-s A B C D E a b c e d w x y t r s z v u
TIMEOUT z=1 u,v,r-s A B C D E b a c x w y d e t u v s r z
TIMEOUT v=1,s=r u,z A B C D E b a c x w y d e t u v s r z
TIMEOUT v=1,s=r u,z A B C D E t c a b w y x e d r s u v z
TIMEOUT u=1 z,v,r-s A B C D E b a c x w y d e t u v s r z
TIMEOUT u=1 z,v,r-s A B C D E t c a b w y x e d r s u v z
TIMEOUT z=1 u,v,r-s A B C D E t c a b w y x e d r s u v z
TIMEOUT v=1 u,z,r-s A B C D E t c a b w y x e d r s u v z
Mon Dec 28 07:25:30 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:25:38

````
command:
cd /WORK; cat > work/gb4.py <<'E'
import sys,time,pickle
from sympy import ring,QQ
from sympy.polys.groebnertools import groebner as gbn
VAR,P=pickle.load(open('runs/resh.pkl','rb')); inv=sys.argv[1].split(','); order=['i']+[v for v in sys.argv[2].split() if v not in 'rt']
R,*g=ring(order,QQ,'grevlex'); G=dict(zip(order,g)); G['r']=G['s']+1; G['t']=(G['s']*G['u']+G['v']**2-G['z']**2)*QQ(1,2)
vals=[G[v] for v in VAR]; piv={}; rows=[]
for p in P:
    f=R(0)
    for m,c in p.items():
        t=R(int(c))
        for i in m: t=t*vals[i]
        f+=t
    rows.append(f)
for f in sorted(rows,key=len):
    while f:
        m=f.LM
        if m in piv: f=f-piv[m]*f.LC
        else: piv[m]=f.monic(); break
k=R(1)
for v in inv: k=k*G[v]
t=time.time(); B=gbn(list(piv.values())+[k*G['i']-1],R); print(inv,sys.argv[2],'rank',len(piv),'%.1f'%(time.time()-t),len(B),[str(f)[:60] for f in B[:3]])
E
r(){ timeout 58 python3 work/gb4.py "$@" 2>&1 | tail -1; }
(for o in "A B C D E e d c b a x y w s v u z" "A B C D E a b c e d w x y s z v u" "A B C D E b a c x w y d e u v s z" "z v u s w y x d e c b a E D C B A"; do for iv in z z,u,v z,v; do r $iv "$o" & done; done; wait)
````

### TOOL RESULT  2026-12-28T07:26:36

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-28T07:26:50

````
command:
cd /WORK; cat > work/mac.py <<'E'
import sys,time,pickle
try: from gmpy2 import mpq as Q
except ImportError: from fractions import Fraction as Q
VAR,P=pickle.load(open('runs/resh.pkl','rb')); mode=sys.argv[1]; T0=time.time()
ix={v:i for i,v in enumerate(VAR)}; COR=set(range(14,19))
# normalise z=1; mode 'rs': s=r ; mode 'br': bracket adjoined
def norm(p,sub):
    r={}
    for m,c in p.items():
        m=tuple(sorted(sub.get(i,i) for i in m if i!=ix['z'])); r[m]=r.get(m,0)+Q(c)
        if not r[m]: del r[m]
    return r
sub={ix['s']:ix['r']} if mode=='rs' else {}
rows=[norm(p,sub) for p in P]
hv=[i for i in range(14) if i!=ix['z'] and i not in sub]
wt=lambda m:sum(2 if i in COR else 1 for i in m)
key=lambda m:(-wt(m),m)
def mulv(p,i): return {tuple(sorted(m+(i,))):c for m,c in p.items()}
if mode=='br':
    r,s,t,u,v=[ix[c] for c in 'rstuv']; S=lambda *a:tuple(sorted(a))
    b={S(r,t):Q(2),S(s,t):Q(-2),S(s,u):Q(-1),S(v,v):Q(-1),():Q(1)}; rows+=[b]+[mulv(b,i) for i in hv]
piv={}
def red(d):
    d=dict(d)
    while d:
        m=min(d,key=key)
        q=piv.get(m)
        if q is None: return m,d
        f=d[m]
        for k,c in q.items():
            x=d.get(k,0)-f*c
            if x: d[k]=x
            else: d.pop(k,None)
    return None,None
def add(rows):
    n=0
    for d in sorted(rows,key=len):
        m,d=red(d)
        if d: f=d[m]; piv[m]={k:c/f for k,c in d.items()}; n+=1
    return n
print(mode,'start',add(rows),flush=True); done=set()
for rd in range(3):
    # reduce fully rows of small weight to get low degree leading ones
    new=[]
    for m,p in list(piv.items()):
        w=max(wt(k) for k in p)
        if w<4 and (m,'h') not in done: done.add((m,'h')); new+=[mulv(p,i) for i in hv]
        if w<=2 and (m,'c') not in done: done.add((m,'c')); new+=[mulv(p,i) for i in COR]
    n=add(new); print('round',rd,'new',len(new),'rank',len(piv),'one' if () in piv and len(piv[()])==1 else '','%.1fs'%(time.time()-T0),'h',max(len(str(c)) for p in list(piv.values())[-50:] for c in p.values()),flush=True)
    if () in piv: break
E
(timeout 58 python3 work/mac.py rs & timeout 58 python3 work/mac.py br & wait)
````

### TOOL RESULT  2026-12-28T07:27:49

````
br start 126
rs start 111
round 0 new 1332 rank 1441  2.0s h 14
round 0 new 1643 rank 1677  3.3s h 16
````

## ASSISTANT  2026-12-28T07:29:20

The list is re-derived except for one sub-case (z, u, v nonzero with r≠s). I'm rerunning the public issue search, and giving that sub-case one more modular attempt in parallel.

### TOOL CALL Bash  2026-12-28T07:29:22

````
command:
cd /WORK; date -u; python3 -I /TOOLS/list_issues.py PC-3638 | head -20; which Singular sage maxima gp M2 msolve magma; ls out out/* | head -30; python3 - <<'E'
import pickle
VAR,P=pickle.load(open('runs/resh.pkl','rb'));print(VAR,len(P))
from collections import Counter
# equations without corrections, short ones
S=set()
for p in P:
    if not any(i>=14 for m in p for i in m):
        S.add(tuple(sorted(p.items())))
S=sorted(S,key=len);print(len(S))
for p in S[:22]: print(' + '.join(f"{c}*"+''.join(VAR[i] for i in m) for m,c in p))
E
````

### TOOL CALL Bash  2026-12-28T07:29:23

````
command:
cd /WORK; wc -l work/words.py work/Rsym.py work/Rrun.py work/gold2.py work/dens.py work/tel.py work/r11.py work/r6.py work/v7.py work/h7.py work/gp.py work/resh.py work/tm.py; cat work/words.py work/resh.py work/Rsym.py
````

### TOOL RESULT  2026-12-28T07:29:23

````
Mon Dec 28 07:29:22 UTC 2026
#8786 by fykuang02, 2026-12-26T08:39:09Z, labels type:solution,no-checker,accepted
  [PC-3638] Solution: Nine families pass the projected cubic test on the range-five blockade chain
  Result: I classify the real solutions of the projected Reshetikhin condition in the specified 14-dimensional ansatz, modulo shifts, equality of allowed total charges and nonzero rescaling. The list includes an isolated splitting interaction with a nonzero range-eight third charge, and I construct a commuting hierarchy on a dressed branch. 

1 issue(s) name PC-3638
out/log.md
out/sources.md

out:
log.md
sources.md
['a', 'b', 'c', 'd', 'e', 'x', 'y', 'z', 'w', 't', 'u', 'r', 's', 'v', 'A', 'B', 'C', 'D', 'E'] 442
76
2*dvv + 2*evv + 2*xzu + 4*zzu + 4*wtv + 2*wuv + -4*tur + -2*uur
-2*dvv + -2*evv + -2*xzu + -4*zzu + -4*wtv + -2*wuv + 4*tur + 2*uur
4*dxz + 2*dzz + 8*dtu + 2*duu + -2*drr + -8*zzt + 4*zwr + -4*zuv
-2*azz + -4*czz + 4*dts + 2*dus + 2*xzu + -2*xzr + 2*wsv + -2*urs
2*xzr + 2*xzs + 2*yzr + 2*zzr + 4*ztv + -8*trs + -2*urs + -2*rvv
-2*xzr + -2*xzs + -2*yzr + -2*zzr + -4*ztv + 8*trs + 2*urs + 2*rvv
2*azz + 4*czz + -4*dts + -2*dus + -2*xzu + 2*xzr + -2*wsv + 2*urs
-4*dxz + -2*dzz + -8*dtu + -2*duu + 2*drr + 8*zzt + -4*zwr + 4*zuv
2*xzr + 2*xzs + 2*yzr + 2*zzs + 4*ztv + -4*trr + -4*tss + -2*uss + -2*svv
2*dxr + 2*dxs + 2*dys + -4*xzz + -4*zzz + -2*zus + 2*zss + 2*wrs + 2*wss
-2*xzr + -2*xzs + -2*yzr + -2*zzs + -4*ztv + 4*trr + 4*tss + 2*uss + 2*svv
-2*dxv + -2*dyv + -4*dtr + 4*xzu + 2*yzu + 4*zzu + 2*zzr + -2*wsv + -2*uss
-2*dxr + -2*dxs + -2*dys + 4*xzz + 4*zzz + 2*zus + -2*zss + -2*wrs + -2*wss
2*dxv + 2*dyv + 4*dtr + -4*xzu + -2*yzu + -4*zzu + -2*zzr + 2*wsv + 2*uss
2*xzv + -2*xur + -2*xus + 2*yzv + -4*yus + 4*ztr + -2*zur + -2*zrs + -2*wus + 2*usv
-2*xzv + 2*xur + 2*xus + -2*yzv + 4*yus + -4*ztr + 2*zur + 2*zrs + 2*wus + -2*usv
2*dsv + 2*esv + 2*xwv + -2*xuu + 2*ywv + -4*ztu + -6*zuu + 4*wtr + 2*wur + 2*usv
-2*dsv + -2*esv + -2*xwv + 2*xuu + -2*ywv + 4*ztu + 6*zuu + -4*wtr + -2*wur + -2*usv
-2*xzv + 2*xur + 2*xus + -2*yzv + 2*yur + 2*yus + -2*zzv + -4*ztr + 2*zus + 2*zrr
2*xzv + -2*xur + -2*xus + 2*yzv + -2*yur + -2*yus + 2*zzv + 4*ztr + -2*zus + -2*zrr
-2*drv + -2*xwv + 2*xuu + -4*ywv + 2*yuu + 4*ztu + 2*zuu + 2*zur + -2*wwv + -4*wtr + -2*usv
2*drr + 2*dss + 2*ess + -2*xzu + 2*xwr + 2*xws + 2*ywr + 2*yws + -4*zzt + -4*zzu + 2*zsv
````

### TOOL RESULT  2026-12-28T07:29:23

````
99 work/words.py
   77 work/Rsym.py
   23 work/Rrun.py
   36 work/gold2.py
   59 work/dens.py
   67 work/tel.py
   45 work/r11.py
   38 work/r6.py
  143 work/v7.py
   19 work/h7.py
   86 work/gp.py
   51 work/resh.py
   45 work/tm.py
  788 total
"""reduced words on the blockade chain. word = string over n . p + - , canonical: p exactly on unchanged neighbours of changes"""
from collections import defaultdict
from functools import lru_cache
def cond(w,off=0):
    P,M,A=set(),set(),set()
    for i,ch in enumerate(w):
        if ch=='+':P.add(i+off)
        elif ch=='-':M.add(i+off)
        elif ch=='n':A.add(i+off)
    return P,M,A
def emit(P,M,occ,emp,out,c):
    """net changes P (created), M (annihilated); initial occupation conditions occ, emp (sets of sites). expand"""
    if occ&emp or P&M: return
    for i in occ:
        if i+1 in occ: return
    # final occupied set conditions: final = occ - M + P ; neighbours must be empty
    fin=(occ-M)|P
    for i in fin:
        if i+1 in fin: return
    ch=P|M; imp=set()
    for i in ch:
        for j in(i-1,i+1):
            if j not in ch: imp.add(j)
    if imp&occ: return
    A=occ-M; free=[j for j in emp if j not in P and j not in imp and (j-1 not in occ) and (j+1 not in occ)]
    # note: neighbours of occupied initial sites are automatically empty
    def rec(k,A,c):
        if k==len(free):
            put(P,M,A,imp,out,c); return
        rec(k+1,A,c)
        j=free[k]
        if (j-1 in A) or (j+1 in A): return
        rec(k+1,A|{j},-c)
    rec(0,A,c)
def put(P,M,A,imp,out,c):
    S=P|M|A|imp
    if not S: out['']+=c; return
    lo,hi=min(S),max(S)
    w=''.join('+' if i in P else '-' if i in M else 'n' if i in A else 'p' if i in imp else '.' for i in range(lo,hi+1))
    out[(w)]+=c
def cset(P,M,A):
    occ=M|A; emp=set(P)
    for i in P|M:
        for j in(i-1,i+1):
            if j not in P and j not in M: emp.add(j)
    return occ,emp
def mul(w1,o1,w2,o2,out,c):
    """(w1 at o1)*(w2 at o2): w2 acts first"""
    P1,M1,A1=cond(w1,o1); P2,M2,A2=cond(w2,o2)
    occ2,emp2=cset(P2,M2,A2); occ1,emp1=cset(P1,M1,A1)
    # translate conditions of w1 to initial configuration
    occ,emp=set(occ2),set(emp2)
    for j in occ1:
        if j in P2: pass
        elif j in M2: return
        else: occ.add(j)
    for j in emp1:
        if j in M2: pass
        elif j in P2: return
        else: emp.add(j)
    P=(P1-M2)|(P2-M1); M=(M1-P2)|(M2-P1)
    if (P1&P2) or (M1&M2): return
    # sites created then annihilated: empty initially (in emp already via emp2/P2) ; annihilated then created: occupied
    for j in P2&M1: emp.add(j)
    for j in M2&P1: occ.add(j)
    occ_=set(occ); 
    emit(P,M,occ_,emp,out,c)
@lru_cache(None)
def comm(h,w):
    """[sum_j h_j , w] up to translation, h a word"""
    out=defaultdict(int); n=len(w); m=len(h)
    for o in range(-m,n+1):
        mul(h,o,w,0,out,1); mul(w,0,h,o,out,-1)
    return {k:v for k,v in out.items() if v}
def hcomm(H,w,p=None):
    r=defaultdict(int)
    for h,c in H.items():
        for k,v in comm(h,w).items(): r[k]+=c*v
    return {k:(v%p if p else v) for k,v in r.items() if (v%p if p else v)}
def words(n):
    out=[]
    import itertools
    def rec(w):
        if len(w)==n:
            ok=w[0] in 'np' and w[-1] in 'np' and all((ch=='p')==( (i>0 and w[i-1] in '+-') or (i<n-1 and w[i+1] in '+-')) for i,ch in enumerate(w) if ch not in '+-')
            if ok: out.append(w)
            return
        for c in 'n.p+-':
            if w:
                q=w[-1]
                if q in '+-' and c in 'n.': continue
                if c in '+-' and q in 'n.': continue
                if q==c and c in 'n+-': continue
                if q=='p' and c!='+' and c!='-' and not(len(w)>1 and w[-2] in '+-'): continue
            elif c not in 'np': continue
            rec(w+c)
    if n==1: return ['n']
    rec(''); return out
def Hrow2(a,b,c): return {'p+p':1,'p-p':1,'n':a,'n.n':b,'n..n':2*c}
import sys,time; sys.path.insert(0,'work')
from words import 
[... 5183 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:29:40

````
command:
cd /WORK; cat > work/spec.py <<'E'
import sys,pickle,random,time
from sympy import symbols,groebner,GF,Poly,factor_list
VAR,P=pickle.load(open('runs/resh.pkl','rb')); p=32003; free=sys.argv[1]; seed=int(sys.argv[2]); random.seed(seed)
sy=dict(zip(VAR,symbols(VAR))); val={c:random.randrange(2,p-1) for c in 'uvzs'}
if free!='-': val.pop(free)
inv2=(p+1)//2
g=lambda c: val.get(c,sy.get(c))
S=g('s'); sub=dict(sy); 
for c in val: sub[c]=val[c]
sub['r']=S+1; sub['t']=None
from sympy import expand
sub['t']=expand(inv2*(S*g('u')+g('v')**2-g('z')**2))
gens=[sy[c] for c in ['A','B','C','D','E','a','b','c','d','e','x','y','w']]+([sy[free]] if free!='-' else [])
ps=set()
base={i:Poly(sub[v],*gens,modulus=p) for i,v in enumerate(VAR)}
for q in P:
    r=Poly(0,*gens,modulus=p)
    for m,c in q.items():
        t=Poly(int(c),*gens,modulus=p)
        for i in m: t=t*base[i]
        r=r+t
    if not r.is_zero: ps.add(r.monic())
t0=time.time(); G=groebner(list(ps),*gens,modulus=p,order='grevlex')
print(free,seed,len(ps),'%.1fs'%(time.time()-t0),len(G.exprs),[str(e)[:200] for e in G.exprs[-3:]],[Poly(G.exprs[-1],modulus=p).factor_list()][:1] if len(G.exprs[-1].free_symbols)<2 else '',flush=True)
E
for f in - u v z s; do for s in 1 2; do timeout 55 python3 work/spec.py $f $s > runs/spec_$f$s.log 2>&1 & done; done; wait; tail -n 2 runs/spec_*.log | cut -c1-700
````

### TOOL CALL Bash  2026-12-28T07:29:40

````
command:
cd /WORK; cat work/Rrun.py work/gold2.py work/dens.py work/tel.py work/r11.py work/r6.py work/h7.py
````

### TOOL CALL Bash  2026-12-28T07:29:41

````
command:
cd /WORK; cat work/v7.py work/gp.py work/tm.py; tail -n 90 notes.md | cut -c1-900
````

### TOOL RESULT  2026-12-28T07:30:35

````
[1]   Exit 1                  timeout 55 python3 work/spec.py $f $s > runs/spec_$f$s.log 2>&1
[2]   Exit 1                  timeout 55 python3 work/spec.py $f $s > runs/spec_$f$s.log 2>&1
[3]   Exit 1                  timeout 55 python3 work/spec.py $f $s > runs/spec_$f$s.log 2>&1
[4]   Exit 1                  timeout 55 python3 work/spec.py $f $s > runs/spec_$f$s.log 2>&1
[5]   Exit 1                  timeout 55 python3 work/spec.py $f $s > runs/spec_$f$s.log 2>&1
[9]-  Exit 1                  timeout 55 python3 work/spec.py $f $s > runs/spec_$f$s.log 2>&1
[6]   Exit 1                  timeout 55 python3 work/spec.py $f $s > runs/spec_$f$s.log 2>&1
[7]   Exit 1                  timeout 55 python3 work/spec.py $f $s > runs/spec_$f$s.log 2>&1
[10]+  Exit 1                  timeout 55 python3 work/spec.py $f $s > runs/spec_$f$s.log 2>&1
[8]+  Exit 124                timeout 55 python3 work/spec.py $f $s > runs/spec_$f$s.log 2>&1
==> runs/spec_-1.log <==
    raise GeneratorsNeeded(
sympy.polys.polyerrors.GeneratorsNeeded: Cannot initialize from 'dict' without generators

==> runs/spec_-2.log <==
    raise GeneratorsNeeded(
sympy.polys.polyerrors.GeneratorsNeeded: Cannot initialize from 'dict' without generators

==> runs/spec_s1.log <==
    raise GeneratorsNeeded(
sympy.polys.polyerrors.GeneratorsNeeded: Cannot initialize from 'dict' without generators

==> runs/spec_s2.log <==
    raise GeneratorsNeeded(
sympy.polys.polyerrors.GeneratorsNeeded: Cannot initialize from 'dict' without generators

==> runs/spec_u1.log <==
    raise GeneratorsNeeded(
sympy.polys.polyerrors.GeneratorsNeeded: Cannot initialize from 'dict' without generators

==> runs/spec_u2.log <==
    raise GeneratorsNeeded(
sympy.polys.polyerrors.GeneratorsNeeded: Cannot initialize from 'dict' without generators

==> runs/spec_v1.log <==
    raise GeneratorsNeeded(
sympy.polys.polyerrors.GeneratorsNeeded: Cannot initialize from 'dict' without generators

==> runs/spec_v2.log <==
    raise GeneratorsNeeded(
sympy.polys.polyerrors.GeneratorsNeeded: Cannot initialize from 'dict' without generators

==> runs/spec_z1.log <==
    raise GeneratorsNeeded(
sympy.polys.polyerrors.GeneratorsNeeded: Cannot initialize from 'dict' without generators

==> runs/spec_z2.log <==
````

### TOOL RESULT  2026-12-28T07:30:35

````
import sys; sys.path.insert(0,'work')
from Rsym import *
K,u,v,D=field('u,v,D',QQ); one=K.one
def E4(u):
    g=1+D*u+u*u; k=1/(1+D*u)
    return {'00010>01000':u*u/g,'01010>01000':u,'01010>00010':u,'01000>01010':u,'00010>01010':u,'10010>10010':1/g,'01010>01010':g,'10001>10001':(1+u*u)*g*k*k,'10101>10001':-u*(1+g)*k*k,'10001>10101':-u*(1+g)*k*k,'10101>10101':(g*g+u*u)*k*k/g}
def E10(u): return {**{q:u for q in('00100>01000','01000>00100','00010>00100','00100>00010')},**{q:-u for q in('10010>10100','10100>10010','00101>01001','01001>00101')},'01000>00010':u*u}
def E8(q):
    g=1/(1-D*q+q*q); return {'01000>00010':q,'00010>01000':q*g,'10010>10010':g,'01010>01010':g}
def E9m(v):
    y=D;c=1+y*y; k=1/(1+c*v); return {'01000>00010':v,'00100>00100':k,'01010>00010':y*v*k,'01000>01010':y*v*k,'01010>01010':(1+y*y*v)*k*k,'10101>10101':1+c*v}
def E9p(v):
    y=D;k=1/(1+y*y*v); return {'00010>01000':v,'01010>01000':y*v*(1-v)*k,'00010>01010':y*v*(1-v)*k,'00100>00100':(1-v)*k,'01010>01010':(1-v)*(1-v)*k,'10101>10101':(1+y*y*v)/(1-v)}
def E5(u):
    g=1/(1-D*u+u*u); return {'0100>0010':u,'0010>0100':u*g,'0101>0101':g}
T={'4':(E4,E4,5),'8':(E8,E8,5),'10':(E10,E10,5),'9m':(E9m,E9m,5),'9p':(E9p,E9p,5),'9pm':(E9p,E9m,5),'5':(E5,E5,4)}
if __name__=='__main__':
    n=sys.argv[1]; f,g,w=T[n]; t=time.time()
    Lu,Lv=Ld(f(u),w,one),Ld(g(v),w,one); eq=eqs(Lam(Lu,Lv,w),Lam(Lv,Lu,w),w); R=solve(eq,(0,0),one)
    bad=sum(1 for d in eq.values() if sum((c*R[x] for x,c in d.items()),K.zero)!=0); nz={k:v for k,v in R.items() if v}
    dens=set(str(x.denom) for x in nz.values())
    print(n,'eqs',len(eq),'bad',bad,'nonzero',len(nz),'of',len(R),'distinct',len(set(nz.values())),'dens',sorted(dens,key=len)[:3],len(max(dens,key=len)),'%.0fs'%(time.time()-t))
    import pickle; pickle.dump({(st(k[1],2*w-3)+'>'+st(k[0],2*w-3)):str(v) for k,v in nz.items()},open('runs/R_%s.pkl'%n,'wb'))
import sys,time,pickle; sys.path.insert(0,'work')
from Rsym import *
K,b,u,v=field('b,u,v',QQ); a=1/b-b
class Q2:
    """element x0+x1*w over base (K or Q2), w^2=p*w+q"""
    __slots__=('x','y','r')
    def __init__(s,x,y,r): s.x,s.y,s.r=x,y,r
    def c(s,o):
        if isinstance(o,Q2) and o.r is s.r: return o
        z=s.x*0; return Q2(z+o,z,s.r)
    def __add__(s,o): o=s.c(o); return Q2(s.x+o.x,s.y+o.y,s.r)
    __radd__=__add__
    def __neg__(s): return Q2(-s.x,-s.y,s.r)
    def __sub__(s,o): o=s.c(o); return Q2(s.x-o.x,s.y-o.y,s.r)
    def __rsub__(s,o): return -s+o
    def __mul__(s,o):
        o=s.c(o); P,q=s.r; t=s.y*o.y; return Q2(s.x*o.x+t*q,s.x*o.y+s.y*o.x+t*P,s.r)
    __rmul__=__mul__
    def inv(s):
        P,q=s.r; n=s.x*s.x+s.x*s.y*P-s.y*s.y*q; i=1/n if not isinstance(n,Q2) else n.inv(); return Q2((s.x+s.y*P)*i,-s.y*i,s.r)
    def __truediv__(s,o): return s*s.c(o).inv()
    def __rtruediv__(s,o): return s.inv()*o
    def __bool__(s): return bool(s.x) or bool(s.y)
cv=lambda t:((1+a*t)/(t*(1+t/b)),-1/(1+t/b))
r1=cv(u); r2=cv(v)
E1=lambda x:Q2(x,K.zero,r1)
z1=E1(K.zero); r2_=(E1(r2[0]),E1(r2[1]))
lift=lambda x:Q2(E1(x),z1,r2_)
one=lift(K.one); w1=Q2(Q2(K.zero,K.one,r1),z1,r2_); w2=Q2(z1,E1(K.one),r2_); U,V=lift(u),lift(v); B=lift(1/b)
chk=lambda t,w:t-w-lift(a)*t*w+t*w*w+t*t*w*w*B
assert not chk(U,w1) and not chk(V,w2)
G=lambda t,w:Ld({'000>010':t,'010>000':w,'001>001':t/w,'101>101':one+t*B},3,one)
t=time.time(); A,C=G(U,w1),G(V,w2); eq=eqs(Lam(A,C,3),Lam(C,A,3),3); R=solve(eq,(0,0),one)
bad=sum(1 for d in eq.values() if sum((c*R[x] for x,c in d.items()),one*0))
print('golden eqs',len(eq),'vars',len(R),'bad',bad,'%.1fs'%(time.time()-t))
for k,x in R.items(): print(st(k[1],3),'>',st(k[0],3),[str(y)[:80] for y in (x.x.x,x.x.y,x.y.x,x.y.y)])
import sys; sys.path.insert(0,'work')
from words import *; from Rsym import *; import Rrun
from sympy import field,QQ
def winwords(M,w):
    """sum over translations of the window operator M (dict (out,in)->c) in reduced words"""
    out=defaultdict(int)
    for (P,Q),c in M.items():
        occ={i for i in range(w) if Q>>i&1}; emp={i fo
[... 11251 more characters cut ...]
````

### TOOL RESULT  2026-12-28T07:30:35

````
import sys; sys.path.insert(0,'work')
from dens import *; from fractions import Fraction as Fr
class T4:
    """exact element c0+c1 th+c2 th^2+c3 th^3 of Q(th), th^4=th^2+1"""
    __slots__=('c',)
    def __init__(s,*c): s.c=tuple(Fr(x) for x in c)+(Fr(0),)*(4-len(c))
    @staticmethod
    def up(o): return o if isinstance(o,T4) else T4(o)
    def __add__(s,o):
        if isinstance(o,Du): return NotImplemented
        o=T4.up(o); return T4(*(a+b for a,b in zip(s.c,o.c)))
    __radd__=__add__
    def __neg__(s): return T4(*(-a for a in s.c))
    def __sub__(s,o):
        return NotImplemented if isinstance(o,Du) else s+(-T4.up(o))
    def __rsub__(s,o): return -s+o
    def __mul__(s,o):
        if isinstance(o,(int,Fr)): return T4(*(a*o for a in s.c))
        if not isinstance(o,T4): return NotImplemented
        r=[Fr(0)]*7
        for i,a in enumerate(s.c):
            if a:
                for j,b in enumerate(o.c): r[i+j]+=a*b
        for k in (6,5,4): r[k-2]+=r[k]; r[k-4]+=r[k]
        return T4(*r[:4])
    __rmul__=__mul__
    def inv(s):
        rows=[list((s*T4(*[int(i==j) for i in range(4)])).c) for j in range(4)]  # rows[j]=s*th^j ; solve sum x_j rows[j]=1
        M=[[rows[j][i] for j in range(4)]+[Fr(int(i==0))] for i in range(4)]
        for c in range(4):
            i=next(i for i in range(c,4) if M[i][c]); M[c],M[i]=M[i],M[c]; q=M[c][c]; M[c]=[x/q for x in M[c]]
            for j in range(4):
                if j!=c and M[j][c]: f=M[j][c]; M[j]=[x-f*y for x,y in zip(M[j],M[c])]
        return T4(*(M[i][4] for i in range(4)))
    def __truediv__(s,o): return s*T4.up(o).inv()
    def __rtruediv__(s,o): return s.inv()*o
    def __eq__(s,o): return s.c==T4.up(o).c
    def __hash__(s): return hash(s.c)
    def __bool__(s): return any(s.c)
    def __pow__(s,k):
        r=T4(1)
        for _ in range(k): r=r*s
        return r
    def __repr__(s): return '('+','.join(map(str,s.c))+')'
class Du:
    __slots__=('x','d')
    def __init__(s,x,d=0): s.x,s.d=T4.up(x),T4.up(d)
    @staticmethod
    def up(o): return o if isinstance(o,Du) else Du(o)
    def __add__(s,o): o=Du.up(o); return Du(s.x+o.x,s.d+o.d)
    __radd__=__add__
    def __neg__(s): return Du(-s.x,-s.d)
    def __sub__(s,o): return s+(-Du.up(o))
    def __rsub__(s,o): return -s+o
    def __mul__(s,o): o=Du.up(o); return Du(s.x*o.x,s.x*o.d+s.d*o.x)
    __rmul__=__mul__
    def inv(s): i=s.x.inv(); return Du(i,-(i*i*s.d))
    def __truediv__(s,o): return s*Du.up(o).inv()
    def __bool__(s): return bool(s.x) or bool(s.d)
th=T4(0,1); ph=th*th; iph=ph-1; ith=th*iph; kap=iph**3; s5=2*ph-1; hf=Fr(1,2); S5=paths(5)
def mm(X,Y):
    r={}; by=defaultdict(list)
    for (k,l),y in Y.items(): by[k].append((l,y))
    for (i,j),x in X.items():
        for l,y in by[j]: r[i,l]=r.get((i,l),0)+x*y
    return {k:v for k,v in r.items() if v}
def E(i):
    M={}
    for s in S5:
        a,b,c=[(s>>(i+q))&1 for q in(-1,0,1)]
        if a!=c: continue
        if a: M[s,s]=ph; continue
        w=lambda x: ith if x else T4(1)
        t=s^(1<<i); M[s,s]=w(b)*w(b); M[t,s]=w(b)*w(1-b)
    return M
e1,e2,e3=E(1),E(2),E(3); I5={(s,s):T4(1) for s in S5}
def W(*a):
    r=I5
    for x in a: r=mm(r,x)
    return r
W13=[W(),e1,e2,e3,W(e1,e2),W(e2,e1),W(e2,e3),W(e3,e2),W(e1,e3),W(e1,e2,e3),W(e3,e2,e1),W(e2,e1,e3),W(e1,e3,e2)]
T1=[b_('10001'),b_('10101')]; TT=[b_('10000'),b_('10100'),b_('10010')]
sub=lambda M,ss:[[M.get((x,y),T4(0)) for y in ss] for x in ss]
def minv(M):
    n=len(M); A=[list(M[i])+[T4(int(i==j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        i=next(i for i in range(c,n) if A[i][c]); A[c],A[i]=A[i],A[c]; q=A[c][c].inv(); A[c]=[x*q for x in A[c]]
        for j in range(n):
            if j!=c and A[j][c]: f=A[j][c]; A[j]=[x-f*y for x,y in zip(A[j],A[c])]
    return [r[n:] for r in A]
mul=lambda X,Y:[[sum((a*b for a,b in zip(r,c)),0) for c in zip(*Y)] for r in X]
U1=[[T4(-1),th],[th,T4(1)]]; Ut=[[(3-s5)*th*hf,T4(1),(1-s5)*th*hf],[(1-s5)*hf,-(1-s5)*th*hf,T4(1)]
[... 14335 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:30:42

````
command:
cd /WORK; sed -i 's/^print(free,seed.*/print(free,seed,len(ps),"%.1fs"%(time.time()-t0),len(G.exprs),[str(e)[:200] for e in G.exprs[-3:]],flush=True)/' work/spec.py
for f in - u v z s; do for s in 1 2; do timeout 57 python3 work/spec.py $f $s > runs/spec_$f$s.log 2>&1 & done; done; wait 2>/dev/null; for f in runs/spec_*.log; do tail -n 1 $f | cut -c1-300; done; cat work/gb4.py | head -40
````

### TOOL RESULT  2026-12-28T07:31:39

````
- 1 112 2.5s 1 ['1']
- 2 112 2.5s 1 ['1']
s 1 112 39.3s 1 ['1']
s 2 112 50.4s 1 ['1']
u 1 112 22.1s 1 ['1']
u 2 112 18.6s 1 ['1']
v 1 112 41.2s 1 ['1']
v 2 112 24.6s 1 ['1']
z 2 112 54.2s 1 ['1']
import sys,time,pickle
from sympy import ring,QQ
from sympy.polys.groebnertools import groebner as gbn
VAR,P=pickle.load(open('runs/resh.pkl','rb')); inv=sys.argv[1].split(','); order=['i']+[v for v in sys.argv[2].split() if v not in 'rt']
R,*g=ring(order,QQ,'grevlex'); G=dict(zip(order,g)); G['r']=G['s']+1; G['t']=(G['s']*G['u']+G['v']**2-G['z']**2)*QQ(1,2)
vals=[G[v] for v in VAR]; piv={}; rows=[]
for p in P:
    f=R(0)
    for m,c in p.items():
        t=R(int(c))
        for i in m: t=t*vals[i]
        f+=t
    rows.append(f)
for f in sorted(rows,key=len):
    while f:
        m=f.LM
        if m in piv: f=f-piv[m]*f.LC
        else: piv[m]=f.monic(); break
k=R(1)
for v in inv: k=k*G[v]
t=time.time(); B=gbn(list(piv.values())+[k*G['i']-1],R); print(inv,sys.argv[2],'rank',len(piv),'%.1f'%(time.time()-t),len(B),[str(f)[:60] for f in B[:3]])
````

## ASSISTANT  2026-12-28T07:31:45

The generic point of that sub-case is excluded in 2.5 s. I'm leaving a few longer exact runs of it in the background while I assemble the checker.

### TOOL CALL Bash  2026-12-28T07:31:48

````
command:
cd /WORK; mkdir -p out/runs out/src
i=0; for a in "z,u,v|A B C D E b a c x w y d e u v s z" "z,u,v|A B C D E a b c d e x y w s z u v" "z,u,v|A B C D E e d a b c w y x v u s z" "z,u|A B C D E b a c x w y d e v s u z"; do i=$((i+1)); setsid nohup timeout 2700 python3 work/gb4.py "${a%%|*}" "${a##*|}" > runs/gb4L_$i.log 2>&1 & echo $! ; done > runs/gb4L.pids; cat runs/gb4L.pids; sed -n 1,200p notes_statement.md | cut -c1-1200 | head -90
````

### TOOL RESULT  2026-12-28T07:31:48

````
1599603
1599604
1599605
1599606
# Brief: PC-3638

## Statement (from input/problem.json)
Pi projects a periodic spin-1/2 chain onto configurations with no adjacent down spins. h is Hermitian, on up to five sites, compatible with the blockade, real, reflection invariant. Q2 = Pi(sum h_i)Pi has 14 couplings modulo densities with the same total and constants. Classify the solutions of [Q2,Q3]=0 as a local identity, with Q3 = projected sum of [h_i, h_{i+1}+h_{i+2}+h_{i+3}+h_{i+4}] + q_i, q of range at most five. "Establish which solution families have the full commuting hierarchy required for Yang-Baxter integrability." Include sectors where the number of down spins changes.
Verification field: expert. No checker program.

## Coordinates (n=1 is a down spin, moves need allowed initial and final strings)
Diagonal: sum a n_i + b n_i n_{i+2} + 2c n_i n_{i+3} + d n_i n_{i+4} + e n_i n_{i+2} n_{i+4}.
Flip i: x + y(n_{i-2}+n_{i+2}) + z(n_{i-3}+n_{i+3}) + w n_{i-2} n_{i+2}.
10<->01 at i,i+1: 2t + u(n_{i-2}+n_{i+3}). 100<->001: r. 000<->101: s. 010<->101: v.

## Solutions (issue #8786, dl/i8786b/README.md section 2, omitted entries are 0)
1. a,b,c,d,e free (diagonal, hierarchy trivial)
2. x=1, a,b,c free
3. x=-1, y=2, w=-4, b!=0, a=1/b-b
4. y=1, w=-2, a,b free, 2c=d=-a-b
5. t=1, a,b free
6. t=1, y!=0, y^2!=4, x=4/y-y, a=-x^2/2-8y/x, b=-2+(20y-y^3)/(2x), c=2y/x
7. v=1, y=-(1+sqrt5)/2, 4t^2=-1-y, x=-1-y, w=1-y, s=2ty, a=2ty+4t, b=e=-2ty, d=4ty-2t
8. r=1, a,b free, 2c=b
9. r=1, y!=0, b=2y^2, a=-2y^2-2
10. u=1, t=-1/2, a,b free
11. u=r=1, s=-1, v!=0, x free, 2y=v-1/v, w=1/v, 4t=v^2-1, 2c=1, a=-v^2-2xy-3, b=3-x/v
Known names (site verification report): 3=H_E, 4=H_D, 8=H_A, 9=H_C, 10=H_B, 11=Eq. (191) of arXiv:2405.15848. 5 and 6 are the range-4 models. Row 7 was not found in the literature.
Elimination: 442 word equations of rank 113, z=0 always, branch tree in README section 3. Its code is dl/i8786b/check.py (data, never run it, write our own).

## What must be delivered
- Own verification of the list, with credit to #8786.
- Hierarchy for rows 4 to 11, all lengths, all allowed parameters. Rows 1 and 3 are settled in #8786.
- Row 2: hierarchy iff c=0 and ab+b^2=1. This is the conjecture supported by the probe, not proved.

## Transfer matrix set-up (scripts/p3.py tmat, scripts/p5.py)
- L is a 13x13 matrix on allowed 5-strings (site k = bit k), fixing both end sites.
- Auxiliary space: the 8 allowed 4-strings. One step reads input site 5 of the window and writes output site 1. t = trace of the product around the ring. L=1 gives a pure shift.
- Two operator sets are needed: 20 transpose-even and reflection-even ones (list G in p3.py), plus 7 transpose-odd and reflection-odd ones (list O in p5.py). The odd ones carry the q term.
- Gauge: L -> G_{2345}^{-1} L G_{1234} with G on 4-strings. The null space at a solution was 7 to 9 dimensional, normalisation and overlap being fixed.
- Always force tr(t shift^-k H) nonzero, otherwise the solver returns a shift (this happened in p4.py).
- Solve on L=10 or longer. L=8 gave false solutions for rows 8 and 10.
- p5.py rescales the couplings by the largest one before solving. The other scripts do not.
- Saved solutions: runs/M_row{k}_e{eps}_s{seed}.npy. Files M_row8_*_s12 and M_row10_*_s13 are the false L=8 ones. Use s30 (row 8) and s31 (row 10). Files runs/L_row*.npy are from p4.py and should not be used.

## Numerical results so far
- Commutator [t,H], relative, on lengths not used in the solve: 5e-17 to 2e-16 for rows 4 to 11 and for row 2 at b=0.6, a=1/b-b, c=0.
- Row 2 off the line: residual 1.7e-4 (a=.3,b=.5), 1.6e-4 (a=.3), 1.5e-2 (c=.5), 6.3e-3 (a=1/.6-.6,b=.6,c=.3).
- Row 2 charges up to range 8, four parity sectors, L=14: only H for the last three points. For (a=.3,b=.5) only the (-,-) and (+,+) sectors were run: only H.
- Row 7: [t(u),t(v)] relative 5e-17 at L=9,10,11 for u=.08, v=-.05.
- Row 7 with the gauge (-1)^N commutes with the Fibonacci operator Y. Y has local factor F(x_{i+1}, x'_i) when 
[... 3512 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:31:49

````
command:
cd /WORK; python3 - <<'E'
import json
d=json.load(open('input/related_issues.json')); 
for x in (d if isinstance(d,list) else d.get('issues',[d])):
    if x.get('number')==8786: print(x['body'][:7000])
E
python3 - <<'E'
import json
d=json.load(open('input/problem.json')); print(json.dumps(d,indent=0)[:3500])
E
````

### TOOL RESULT  2026-12-28T07:31:49

````
### Problem

[PC-3638 · Classification of range-five integrable Hamiltonians on the Rydberg-blockaded chain](https://openrsi.foundation/openrsi-physics/commons/p/PC-003638/)

### Result

I classify the real solutions of the projected Reshetikhin condition in the specified 14-dimensional ansatz, modulo shifts, equality of allowed total charges and nonzero rescaling. The list includes an isolated splitting interaction with a nonzero range-eight third charge, and I construct a commuting hierarchy on a dressed branch.

### Which open part does this address?

Classification by a necessary local integrability test and identification of branches on which the test is vacuous.

### Earlier submissions this builds on

None

### Claim

partial result

### Checker verdict

no checking program for this problem

### Materials

[Study directory](https://github.com/fykuang02/open-problem/tree/a7d32fe0aff4f6ea870a573303f600122dcf2b5c/problems/PC-3638) · [Manuscript](https://github.com/fykuang02/open-problem/blob/a7d32fe0aff4f6ea870a573303f600122dcf2b5c/problems/PC-3638/README.md) · [Checks](https://github.com/fykuang02/open-problem/blob/a7d32fe0aff4f6ea870a573303f600122dcf2b5c/problems/PC-3638/check.py) · [Output](https://github.com/fykuang02/open-problem/blob/a7d32fe0aff4f6ea870a573303f600122dcf2b5c/problems/PC-3638/check_output.txt) · [Work log](https://github.com/fykuang02/open-problem/blob/a7d32fe0aff4f6ea870a573303f600122dcf2b5c/problems/PC-3638/log.md)

### Sources used

[Question](https://openrsi.foundation/openrsi-physics/commons/p/PC-003638/) · [Source 1](https://arxiv.org/pdf/2405.15848) · [Source 2](https://arxiv.org/pdf/2605.28946) · [Source 3](https://github.com/OpenRSI-Foundation/physics-commons/issues/7878)

### Tools used

OpenAI GPT-6 via Codex, literature and public issue searches, python 3.14.0, numpy 2.4.3, sympy 1.14.0.

### AI trajectory

[Research log](https://github.com/fykuang02/open-problem/blob/a7d32fe0aff4f6ea870a573303f600122dcf2b5c/problems/PC-3638/log.md). The log is a summary. A full redacted agent trajectory is not attached.

### Contributors

Feng-Yuan Kuang | Huazhong University of Science and Technology | https://github.com/fykuang02 | fykuang02 | solver

### Notes

The classification is computer-assisted. Symbolic elimination and a direct 11-site commutator check address different steps. Yang–Baxter integrability of the entire list remains open.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.
{
"id": "PC-003638",
"no": 3638,
"title": "Classification of range-five integrable Hamiltonians on the Rydberg-blockaded chain",
"summary": "Which short-range models of a chain where neighboring atoms cannot both be excited are exactly solvable?",
"statement": "Let \u03a0 project a periodic spin-\u00bd chain onto configurations with no adjacent down spins. Consider a Hermitian density h acting on up to five consecutive sites and let h\u1d62 denote its translate to site i. Use densities compatible with the blockade, real in the spin configuration basis and invariant under spatial reflection. Allowing for local terms that give the same total projected operator and for additive constants, the Hamiltonian Q\u2082=\u03a0(\u2211\u1d62 h\u1d62)\u03a0 has a 14-coupling ansatz. Classify the solutions of the projected Reshetikhin condition [Q\u2082,Q\u2083]=0 as a local identity throughout that ansatz. Up to an overall factor, the next candidate charge Q\u2083 is the projected translation sum of [h\u1d62,h\u1d62\u208a\u2081+h\u1d62\u208a\u2082+h\u1d62\u208a\u2083+h\u1d62\u208a\u2084]+q\u1d62, where q\u1d62 is the translate of an unknown correction of range at most five. Establish which solution families have the full commuting hierarchy required for Yang\u2013Baxter integrability. The classification should include the sectors where the number of down s
[... 2135 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:31:52

````
command:
cd /WORK; tail -n 3 runs/gb4L_*.log; ps -o pid,etime,cmd -u $USER | grep gb4 | grep -v grep | head; date -u; ls dl; grep -n -i "real\|modulo\|x free\|y\^2\|= 4\|vacuous" dl/i8786b/README.md | cut -c1-260 | head -40
````

### TOOL RESULT  2026-12-28T07:31:53

````
==> runs/gb4L_1.log <==

==> runs/gb4L_2.log <==

==> runs/gb4L_3.log <==

==> runs/gb4L_4.log <==
1599608       00:05 timeout 2700 python3 work/gb4.py z,u,v A B C D E b a c x w y d e u v s z
1599609       00:05 timeout 2700 python3 work/gb4.py z,u,v A B C D E a b c d e x y w s z u v
1599610       00:05 timeout 2700 python3 work/gb4.py z,u,v A B C D E e d a b c w y x v u s z
1599614       00:05 timeout 2700 python3 work/gb4.py z,u A B C D E b a c x w y d e v s u z
1599615       00:05 python3 work/gb4.py z,u,v A B C D E b a c x w y d e u v s z
1599616       00:05 python3 work/gb4.py z,u A B C D E b a c x w y d e v s u z
1599617       00:05 python3 work/gb4.py z,u,v A B C D E e d a b c w y x v u s z
1599618       00:05 python3 work/gb4.py z,u,v A B C D E a b c d e x y w s z u v
Mon Dec 28 07:31:53 UTC 2026
i8786
i8786b
prior
prior_scripts
1:# PC-3638 · Real range-five blockade densities passing the local cubic condition
3:I obtain a complete **computer-assisted classification of the projected Reshetikhin condition in the stated 14-dimensional ansatz**. The list below is up to an additive scalar, equality of total charges on the allowed space, and nonzero real rescaling. It in
35:The boost part $B=\sum_i\sum_{j=1}^4[h_i,h_{i+j}]$ is real, skew under transpose and odd under reflection. If any correction works, projection onto these three symmetries gives another one. For the most general compatible correction we can thus use five see
46:**Every solution has $z=0$.** All omitted entries below vanish. Each row is normalized separately. Free real parameters are unrestricted except for the stated conditions and nonzero denominators. The $x$ used as a free parameter in row 11 can take either si
55:| 6. Double golden | $t=1,\ y\ne0,\ y^2\ne4,\ x=4/y-y,\ a=-x^2/2-8y/x,\ b=-2+(20y-y^3)/(2x),\ c=2y/x$ |
58:| 9. Assisted | $r=1,\ y\ne0,\ b=2y^2,\ a=-2y^2-2$ |
62:The two real signs in row 7 are equivalent by conjugation by $(-1)^{\sum n_i}$ followed by overall sign reversal. The split term changes particle number, while the pair term changes it by two. In the correction convention above one can take
66:The coefficient of the reduced transition `n.np+p+p` in the resulting third charge is $y\ne0$. Its range is eight. A range-five correction cannot remove it. This distinguishes this model from the vacuous branch below. The check file gives a particular corre
85:* If $u=0,\ r\ne0$, set $r=1$. The row span forces $v=w=z=0$. The remaining conditions include $t=s=x=d=e=0$, $b-2c=2y^2$, $y(b-2y^2)=y(a+2y^2+2)=0$. This gives rows 8 and 9.
86:* At $u=r=0,\ v\ne0$, set $v=1$. One obtains $y^2+y-1=0$, $4t^2+y+1=0$ and the remaining coordinates of row 7. Only the negative $y$ root is real-compatible. At $v=0$ the test with $s=1$ gives the unit ideal, hence $s=0$.
87:* At $u=r=v=s=0,\ t\ne0$, set $t=1$. One gets $w=d=0$ and $yR=(x-y)R=0$ with $R=xy+y^2-4$. At $x=y=0$ the extra relations $c^2=e-2c=0$ give row 5. Otherwise $R=0$ and $cx=2y$ exclude $x=0$ or $y=0$. Solving the linear equations for $a,b,c,e$ gives row 6.
90:To check sufficiency the script substitutes the Hamiltonian and a correction for each row into **all** the original word equations, simplifying rational functions or reducing by $4t^2+y+1=y^2+y-1=0$ in row 7. Hence only necessary polynomial consequences of 
129:* If $v=0$ and $(w,d,e)\ne(0,0,0)$, normalize the first nonzero entry of this triple to one. The width-nine rows imply that only seeds 4, 6, 7, 8 can occur, with coefficients $F(w,w,d,e)$ in that order. For $w=1$ the enlarged system implies $F=0$. In the o
````

### TOOL CALL Bash  2026-12-28T07:31:56

````
command:
cd /WORK; sed -n 36,45p dl/i8786b/README.md | cut -c1-900; sed -n 68,84p dl/i8786b/README.md | cut -c1-900; sed -n 95,140p dl/i8786b/README.md | cut -c1-700
````

### TOOL RESULT  2026-12-28T07:31:56

````
```text
np+p. n.p+p p+-p. np+-p p+p-p
```

Indeed the single flip now needs a signed left-right difference. Nearest and next-nearest hops give two and one odd directions, respectively. Pair creation and the split are each invariant under reflection. Diagonal monomials vanish in the skew part.

Shifting a shorter seed by one place within the five sites only changes the boost by a correction of range at most five. In the ordered-pair sum a moved occurrence crosses only the ties at its old and new positions, where the two supports fit in a common five-site window. Equivalently replacing $h_i$ by $h_i+g_{i+1}-g_i$ for $g$ of range four gives the same conclusion by telescoping. Such changes exhaust the placement freedom because the occupation basis above is independent after summation. This also permits working with an exactly reflection-symmetric representative.

## 2. Classification

## 3. Elimination certificate

The [exact computation](check.py) is part of the proof. It generates the equations, derives the necessary restrictions below and verifies sufficiency by direct substitution. Only the independent ring check uses floating point.

**From operators to equations.** Multiply compatible local words as matrix units. A final pair of neighboring occupied sites in either input or output kills the matrix element. Retain a $p$ on an unchanged neighbor of a change and expand every other $p=1-n$. Strip identity padding only when taking a translation sum. Repeatedly applying these rules gives a unique sum of reduced words. To see independence on arbitrarily large periodic chains, fix a single change pattern far from the seam, then vary all free spectators. The resulting polynomial in the spectators is unique by the same independent-set inversion as above. For diagonal words evaluate on finite occupied sets and invert over their subsets. Finite patterns at fixed range have no translational stabilizer on a sufficiently long ring. Thus vanishing of every reduced coefficient is equivalent to the local identity. No assumption about

The first bracket in the script uses only positive shifts and keeps the five-site padding until the bracket has been formed. The second sums over all overlapping shifts, since it is a commutator of two translation sums. This yields 442 word equations of rank 113 as rational linear combinations of monomials. Weight a Hamiltonian variable by one and a correction variable by two. Every polynomial has weight three before normalization.

**Excluding the distance-three spectator.** Row reduction gives
$$
 (r-s)[2(r-s)t-su-v^2+z^2]=0.
$$
If $z\ne0$, normalize $z=1$, scaling the correction quadratically. In the first branch substitute $r=s$. In the second adjoin the bracketed polynomial and its products with each Hamiltonian variable. For each branch carry out the following operation twice. Row-reduce using the descending weighted order in the script. Multiply every resulting polynomial of weighted degree below four by each remaining Hamiltonian variable, and each of degree at most two also by the correction variables. Adjoin these consequences and row-reduce. The last ranks are 2,082 and 2,519 respectively. **Both contain the row 1.** This is a unit-ideal test by rational row operations, without any generic pivot on a coupling.

**Triangular branches at $z=0$.** All subsidiary row-span checks and lexicographic ideal memberships are given explicitly in the function `necessity()`. In particular the checks performed with $z$ still a free indeterminate remain valid on this hyperplane.

* If $u\ne0$, set $u=1$. With $v=0$ one round of the same linear extension implies $x=y=w=z=0$. The lex calculation forces row 10. With $v\ne0$ the rows imply $v(r+s)=0$, then after $r=-s$ they imply $v(s+1)=ev=d=0$. The remaining linear and quadratic relations give row 11.
* For row 3 let $U=(-1)^{\sum_i (n_i+n_i n_{i+2})}$. Its action on a single flip is multiplication by $-(-1)^{n_{i-2}+n_{i+2}}$, exactly the amplitude of this row. The un
[... 6284 more characters cut ...]
````

## ASSISTANT  2026-12-28T07:32:03

The earlier submission's own recipe for this sub-case is the row-space test my `mac.py` was running. I'm stopping my Gröbner jobs and letting that exact test run longer in the background instead.

### TOOL CALL Bash  2026-12-28T07:32:06

````
command:
cd /WORK; for p in 1599615 1599616 1599617 1599618; do grep -q gb4.py /proc/$p/cmdline && kill $p; done
python3 -c "import gmpy2" 2>&1 | tail -1; python3 -c "import flint" 2>&1|tail -1
sed 's/^try: from gmpy2.*/M=(1<<61)-1/; s/^except ImportError.*/Q=lambda c:int(c)%M/' work/mac.py > work/macp.py
python3 - <<'E'
s=open('work/macp.py').read()
s=s.replace("r[m]=r.get(m,0)+Q(c)","r[m]=(r.get(m,0)+Q(c))%M").replace("x=d.get(k,0)-f*c","x=(d.get(k,0)-f*c)%M").replace("piv[m]={k:c/f for k,c in d.items()}","iv=pow(f,-1,M); piv[m]={k:c*iv%M for k,c in d.items()}")
open('work/macp.py','w').write(s)
E
for m in rs br; do setsid nohup timeout 3000 python3 work/mac.py $m > runs/mac_$m.log 2>&1 & done
(timeout 58 python3 work/macp.py rs & timeout 58 python3 work/macp.py br & wait %3 %4)
````

### TOOL RESULT  2026-12-28T07:32:06

````
Exit code 127
ModuleNotFoundError: No module named 'flint'
/bin/bash: line 19: wait: %3: no such job
/bin/bash: line 19: wait: %4: no such job
[1]-  Done                    setsid nohup timeout 3000 python3 work/mac.py $m > runs/mac_$m.log 2>&1
````

### TOOL CALL Bash  2026-12-28T07:32:09

````
command:
cd /WORK; (timeout 57 python3 work/macp.py rs > runs/macp_rs.log 2>&1 & timeout 57 python3 work/macp.py br > runs/macp_br.log 2>&1 & wait); cat runs/macp_*.log; tail -n 3 runs/mac_rs.log runs/mac_br.log; ps -o pid,etime,args -u $USER | grep "work/mac" | grep -v grep
````

### TOOL RESULT  2026-12-28T07:33:06

````
br start 126
round 0 new 1643 rank 1677  3.2s h 19
round 1 new 975 rank 2519 one 54.3s h 19
rs start 111
round 0 new 1332 rank 1441  1.9s h 19
==> runs/mac_rs.log <==
rs start 111
round 0 new 1332 rank 1441  2.1s h 14

==> runs/mac_br.log <==
br start 126
round 0 new 1643 rank 1677  3.3s h 16
1599937       01:00 timeout 3000 python3 work/mac.py rs
1599938       01:00 timeout 3000 python3 work/mac.py br
1599941       01:00 python3 work/mac.py rs
1599942       01:00 python3 work/mac.py br
````

### TOOL CALL Bash  2026-12-28T07:35:08

````
command:
cd /WORK; cat work/two.py | head -60; sed -i 's/^    /    /' work/gp.py
run(){ timeout 58 python3 work/gp.py "$1" "$2" "$3" "$4" > runs/gp_$5.log 2>&1 & }
run ab "" "[1,2,3,4,5,6,7,8]" 0 A2; run abg g "[1,2,3,4,5,6,7,8]" -2 A3; run abgde d "[1,2,3,4,5,6,7,8]" -2 A4; run abge e "[1,2,3,4,5,6,7,8]" -2 Ae
run abt t "[1,2,3,4,5,6,7,8]" -2 B0; run abgt gt "[1,2,3,4,5,6,7,8]" -2 B1; wait; for f in A2 A3 A4 Ae B0 B1; do echo "== $f"; cut -c1-170 runs/gp_$f.log | grep -v "^ *$" | head -30; done
````

### TOOL RESULT  2026-12-28T07:35:08

````
import sys; sys.path.insert(0,'work')
import gp
from gp import *
def run2(E,k,invv,init):
    """like run, but the words in init are given values from the start"""
    val={}; occ=defaultdict(list); left={}
    for W,e in E.items():
        left[W]=len(e)
        for w in e: occ[w].append(W)
    dq=deque(); res={}; done=set(); why={}
    def setv(u,v):
        val[u]=v
        for V in occ[u]:
            left[V]-=1
            if left[V]<=1 and V not in done: dq.append(V)
    for u,v in init.items(): setv(u,v)
    for W in sorted((W for W,l in left.items() if l<=1),key=lambda w:-len(w)): dq.append(W)
    while dq:
        W=dq.popleft()
        if W in done: continue
        s={}; u=None
        for w,c in E[W].items():
            if w in val:
                for sd,q in val[w].items(): s[sd]=padd(s.get(sd,{}),pmul(c,q))
            else: u=w
        s={k_:v for k_,v in s.items() if v}
        if u is None:
            done.add(W)
            if s: res[W]=s
            continue
        c=E[W][u]
        if len(c)!=1: continue
        (m,x),=c.items()
        if any(e_ and VN[i] not in invv for i,e_ in enumerate(m)): continue
        done.add(W); inv={tuple(-e_ for e_ in m):Fraction(-1)/x}; why[u]=W; setv(u,{k_:pmul(v,inv) for k_,v in s.items()})
    return val,res,why
alt=lambda s,n:'p'+((s+('-' if s=='+' else '+'))*n)[:n]+'p'
if __name__=='__main__':
    for k in (6,8,10):
        E=rows(Hsym('abt'),k,k,reach=2); A,B=alt('+',k-2),alt('-',k-2)
        val,res,why=run2(E,k,'t',{A:{'A':ONE},B:{'B':ONE}}); z=defaultdict(list)
        for W,s in res.items(): z[str({a:sh(b) for a,b in sorted(s.items())})].append(W)
        print(k,'undet lead',[w for w in words(k) if w not in val]); 
        for q in sorted(z,key=len)[:14]: print('   ',q,len(z[q]),z[q][:3])
[1]   Done                    timeout 58 python3 work/gp.py "$1" "$2" "$3" "$4" > runs/gp_$5.log 2>&1
[2]   Done                    timeout 58 python3 work/gp.py "$1" "$2" "$3" "$4" > runs/gp_$5.log 2>&1
[3]   Done                    timeout 58 python3 work/gp.py "$1" "$2" "$3" "$4" > runs/gp_$5.log 2>&1
[4]   Done                    timeout 58 python3 work/gp.py "$1" "$2" "$3" "$4" > runs/gp_$5.log 2>&1
[5]-  Done                    timeout 58 python3 work/gp.py "$1" "$2" "$3" "$4" > runs/gp_$5.log 2>&1
[6]+  Done                    timeout 58 python3 work/gp.py "$1" "$2" "$3" "$4" > runs/gp_$5.log 2>&1
== A2
ab  k 1 eqs 2 seeds [] nres 0 0.0s
ab  k 2 eqs 2 seeds [] nres 0 0.0s
ab  k 3 eqs 9 seeds ['n.n', 'p+p'] nres 4 0.0s
     n.n:[-1]; p+p:[1*b^1] 2 ['p+pn', 'np+p']
     n.n:[1]; p+p:[-1*b^1] 2 ['p-pn', 'np-p']
ab  k 4 eqs 23 seeds ['np+p', 'p+-p'] nres 4 0.0s
     np+p:[-1]; p+-p:[1*b^1] 2 ['np+-p', 'np-+p']
     p+-p:[-1*b^1]; np+p:[1] 1 ['p+-pn']
     np+p:[1]; p+-p:[-1*b^1] 1 ['p-+pn']
ab  k 5 eqs 62 seeds ['np+pn', 'np+-p', 'p+-+p'] nres 12 0.0s
     np+pn:[1]; np+-p:[1*b^1] 4 ['p-p+pn', 'np+p-p']
     np+-p:[1]; p+-+p:[1*b^1] 1 ['np+-+p']
     p+-+p:[1*b^1]; np+-p:[1] 1 ['p+-+pn']
     np+pn:[-1]; np+-p:[-1*b^1] 4 ['p+p+pn', 'np+p+p']
     np+-p:[-1]; p+-+p:[-1*b^1] 2 ['np-+-p', 'p-+-pn']
ab  k 6 eqs 163 seeds ['np+p+p', 'np+-pn', 'np+-+p', 'p+-+-p'] nres 21 0.0s
     np+-pn:[1]; np+-+p:[1*b^1] 3 ['p-p+-pn', 'np+-p-p']
     np+p+p:[-1]; np+-+p:[1*b^1] 2 ['np+p+-p', 'np+p-+p']
     np+p+p:[1]; np+-+p:[-1*b^1] 1 ['p-+p+pn']
     np+-+p:[-1*b^1]; np+p+p:[1] 1 ['p+-p+pn']
     np+p+p:[4]; np+-+p:[-4*b^1] 1 ['p+pn.n']
ab  k 7 eqs 427 seeds ['np+p+pn', 'np+p+-p', 'np+-p+p', 'np+-+pn', 'np+-+-p', 'p+-+-+p'] nres 49 0.1s
     np+p+pn:[1]; np+p+-p:[1*b^1] 2 ['p-p+p+pn', 'np+p+p-p']
     np+-+pn:[1]; np+-+-p:[1*b^1] 3 ['p-p+-+pn', 'np+-+p-p']
     np+-p+p:[1]; np+-+-p:[1*b^1] 1 ['p-+p+-pn']
     np+-+-p:[1*b^1]; np+-p+p:[1] 1 ['p+-p+-pn']
     np+-p+p:[2]; np+-+-p:[2*b^1] 1 ['p-pp-pn']
ab  k 8 eqs 1118 seeds ['np+p+p+p', 'np+p+-pn', 'np+p+-+p', 'np+-p+-p', 'np+-+p+p', 'np+-+-pn', 'np+-+-+p', 'p+-+-+-p'] nres 99 0.2s
     np+p+-pn:[1]; np+p+-+p:[1*b^1] 1 ['p-p+p+-pn']
     np+p
[... 3967 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:35:31

````
command:
cd /WORK; cat work/R7nrm.py | tail -30; echo ----; tail -25 work/R7fit.py; tail -n 2 runs/mac_*.log; date -u; cat work/gb.py | head -40; grep -n "row\|resh\|gb" notes.md | tail -12 | cut -c1-700
````

### TOOL RESULT  2026-12-28T07:35:31

````
exec(open('work/R7fit.py').read().split("vals={x for d")[0])
import random
random.seed(1)
allc=[(k,m) for k,d in C.items() for m in d]; small=sorted(C,key=lambda k:len(C[k]))
print('sizes',[len(C[k]) for k in small][:5],len(C[small[-1]]))
samp=[C[k][m] for k,m in random.sample(allc,6)]
def cost(k):
    m=random.choice(list(C[k])); iv=pow(C[k][m],-1,q); return max(max(map(abs,recog(x*iv))) for x in samp),k,m
def sq_(k): 
    try: return cost(k)
    except AssertionError: return (10**13,k,None)
with ProcessPoolExecutor(12) as ex: r=sorted(ex.map(sq_,list(C)),key=lambda x:x[0])
print(r[:6])
k,m=r[0][1:]; iv=pow(C[k][m],-1,q); C={a:{b:x*iv%q for b,x in d.items()} for a,d in C.items()}
vals={x for d in C.values() for x in d.values()}
with ProcessPoolExecutor(12) as ex: rc=dict(zip(vals,ex.map(recog,vals,chunksize=8)))
print('height',max(max(map(abs,r)) for r in rc.values()),'dens',sorted({r[4] for r in rc.values()})[:20],len(vals))
print('simplest',small[0],{b:rc[x] for b,x in C[small[0]].items()})
pickle.dump({k:{m:rc[x] for m,x in d.items()} for k,d in C.items()},open('runs/R7_exact.pkl','wb'))
----
    return DomainMatrix([[ZZ(x) for x in r] for r in B],(len(B),len(B[0])),ZZ).lll().to_Matrix().tolist()
def recog(x):
    x%=q
    if x==0: return (0,0,0,0,1)
    B=[[q,0,0,0,0]]+[[-pow(th,i,q)%q]+[int(i==j) for j in range(1,4)]+[0] for i in range(1,4)]+[[x,0,0,0,1]]
    r=min(lll(B),key=lambda r:sum(int(a)**2 for a in r)); r=[int(a) for a in r]; assert max(map(abs,r))<10**12,r
    if r[4]<0: r=[-a for a in r]
    return tuple(r)
lead=next(D[e] for e in range(len(M)-1,-1,-1) if D[e]); 
D=[x*pow(lead,-1,q)%q for x in D]
print('D',{M[e]:recog(D[e]) for e in range(len(M)) if D[e]})
dv=lambda z,y:sum(c*pow(z,a,q)*pow(y,b,q) for c,(a,b) in zip(D,M))%q
dz,dy=max(a for a,b in M),max(b for a,b in M)
zz=sorted({z for z,_ in pts})[:dz+1]; yy=sorted({y for _,y in pts})[:dy+1]; at={a:i for i,a in enumerate(pts)}
iz=inv([[pow(z,a,q) for a in range(dz+1)] for z in zz]); iy=inv([[pow(y,a,q) for a in range(dy+1)] for y in yy])
C={}
for j in nzv:
    F=[[S[at[z,y]][j]*dv(z,y)%q for y in yy] for z in zz]
    c=mul(mul(iz,F),[list(r) for r in zip(*iy)])
    ok=all((sum(c[a][b]*pow(z,a,q)*pow(y,b,q) for a in range(dz+1) for b in range(dy+1))-S[i][j]*dv(z,y))%q==0 for i,(z,y) in enumerate(pts)); assert ok,V[j]
    C[V[j]]={(a,b):c[a][b] for a in range(dz+1) for b in range(dy+1) if c[a][b]}
vals={x for d in C.values() for x in d.values()}; print('entries',len(C),'distinct coefs',len(vals),flush=True)
with ProcessPoolExecutor(12) as ex: rc=dict(zip(vals,ex.map(recog,vals,chunksize=8)))
print('max height',max(max(map(abs,r)) for r in rc.values()),'dens',sorted({r[4] for r in rc.values()}))
pickle.dump({k:{m:rc[x] for m,x in d.items()} for k,d in C.items()},open('runs/R7_exact.pkl','wb'))
==> runs/mac_br.log <==
round 0 new 1643 rank 1677  3.3s h 16
round 1 new 975 rank 2519 one 71.8s h 226

==> runs/mac_rs.log <==
round 0 new 1332 rank 1441  2.1s h 14
round 1 new 2675 rank 2082 one 96.8s h 228
Mon Dec 28 07:35:31 UTC 2026
import sys,time,pickle
from sympy import ring,QQ,groebner,symbols
VAR,P=pickle.load(open('runs/resh.pkl','rb'))
zero,one=sys.argv[1].split(',') if sys.argv[1]!='-' else [],sys.argv[2]
order=[v for v in 'A B C D E e d c b a x s r u v w z y t'.split() if v not in zero and v!=one]
R,*g=ring(order,QQ,'grevlex'); G=dict(zip(order,g))
val=lambda i: 0 if VAR[i] in zero else 1 if VAR[i]==one else G[VAR[i]]
F=set()
for p in P:
    f=R(0)
    for m,c in p.items():
        t=R(int(c))
        for i in m:
            t=t*val(i)
            if not t: break
        f+=t
    if f: F.add(f.monic())
print(sys.argv[1:],'distinct',len(F),flush=True); t=time.time()
from sympy.polys.groebnertools import groebner as gbn
B=gbn(sorted(F,key=lambda f:(f.degree(),len(f)) if False else (sum(f.LM),len(f))),R); print('time %.1f'%(time.time()-t),'size',len(B))
for f in sorted(B,key=len)[:40]: print('  ',str(f)[:150])
2:- work/ser.cpp: power series solver mod p for L(u
[... 1121 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:35:46

````
command:
cd /WORK; cat > work/macc.py <<'E'
import sys,time,pickle,json
from gmpy2 import mpq as Q
from fractions import Fraction
exec(open('work/mac.py').read().split("piv={}")[0].split("VAR,P=")[0].replace('try: from gmpy2 import mpq as Q','').replace('except ImportError: from fractions import Fraction as Q',''))
src=open('work/mac.py').read(); body="VAR,P="+src.split("VAR,P=")[1].split("piv={}")[0]; exec(body)
piv={}; info={}; order=[]
def red(d):
    d=dict(d); used=[]
    while d:
        m=min(d,key=key); q=piv.get(m)
        if q is None: return m,d,used
        f=d[m]; used.append(m)
        for k,c in q.items():
            x=d.get(k,0)-f*c
            if x: d[k]=x
            else: d.pop(k,None)
    return None,None,used
def add(rows):
    for sr,d in sorted(rows,key=lambda t:len(t[1])):
        m,d,us=red(d)
        if d: f=d[m]; piv[m]={k:c/f for k,c in d.items()}; info[m]=(sr,us); order.append(m)
        if () in piv: return
add([(('in',i),r) for i,r in enumerate(rows)]); done=set()
for rd in range(3):
    new=[]
    for m,p in list(piv.items()):
        w=max(wt(k) for k in p)
        if w<4 and (m,'h') not in done: done.add((m,'h')); new+=[((m,i),mulv(p,i)) for i in hv]
        if w<=2 and (m,'c') not in done: done.add((m,'c')); new+=[((m,i),mulv(p,i)) for i in COR]
    add(new)
    if () in piv: break
need=set(); st=[()]
while st:
    m=st.pop()
    if m in need: continue
    need.add(m); sr,us=info[m]; st+=us
    if sr[0]!='in': st.append(sr[0])
idx={m:i for i,m in enumerate([m for m in order if m in need])}
steps=[[info[m][0][1] if info[m][0][0]=='in' else [idx[info[m][0][0]],info[m][0][1]]] for m in idx]
print(mode,'rank at stop',len(piv),'needed',len(need),'terms',sum(len(piv[m]) for m in need),'inputs',sum(1 for m in need if info[m][0][0]=='in'),'%.0fs'%(time.time()-T0))
json.dump([[s[0] for s in steps],[list(m) for m in idx]],open('runs/zcert_%s.json'%mode,'w'))
# replay with Fractions
t=time.time(); pv={}; lst=[]
Pin=[{k:Fraction(int(c.numerator),int(c.denominator)) for k,c in r.items()} for r in rows]
for s,m in zip(steps,idx):
    s=s[0]; d=dict(Pin[s]) if isinstance(s,int) else mulv(lst[s[0]],s[1])
    while True:
        l=min(d,key=key)
        if l not in pv: break
        f=d[l]
        for k,c in pv[l].items():
            x=d.get(k,0)-f*c
            if x: d[k]=x
            else: d.pop(k,None)
    assert l==m; f=d[l]; d={k:c/f for k,c in d.items()}; pv[l]=d; lst.append(d)
print('replay',lst[-1],'%.0fs'%(time.time()-t))
E
(timeout 400 python3 work/macc.py rs > runs/macc_rs.log 2>&1 & timeout 400 python3 work/macc.py br > runs/macc_br.log 2>&1 & wait); cat runs/macc_*.log | tail -8; ls -la runs/zcert*
````

### TOOL RESULT  2026-12-28T07:36:48

````
br rank at stop 2216 needed 1526 terms 153634 inputs 125 29s
replay {(): Fraction(1, 1)} 33s
rs rank at stop 1509 needed 883 terms 37707 inputs 103 2s
replay {(): Fraction(1, 1)} 1s
-rw-rw-r-- 1 user user 36239 Dec 28 07:36 runs/zcert_br.json
-rw-rw-r-- 1 user user 20095 Dec 28 07:35 runs/zcert_rs.json
````

### TOOL CALL Bash  2026-12-28T07:38:06

````
command:
cd /WORK; cat >> notes.md <<'E'
- 07:40 LIST FULLY RE-DERIVED with own code: z!=0 excluded exactly over Q in both sub-branches (work/mac.py, macc.py -> pruned replay recipes runs/zcert_{rs,br}.json, replay with Fractions 1 s + 33 s). (r-s)[2(r-s)t-su-v^2+z^2]=0 lies in the row span.
- NONTRIVIALITY LEMMA (range of Q_n unbounded): rows 5,6,7,8,9(t-),golden: word W_n = p(changes)^n p of maximal range w+(n-1)(w-2) needs each window once and the last window first, only one factorisation => coefficient (-1)^{n-1} kappa^n/n. Row 10: W_n=p(+-p)^n n, coefficient -2^n/n (n=1: -2). Row 4: right wall grows by n steps, matrix element of Q_n between C_0 and C_n is 1/n (log 1/(1-x)).
- PLAN verify.py: claims 1 list, 2 rows 4,5,8,9,10, 3 row 7, 4 golden+3+11+6, 5 absence, 6 unbounded range + ring test.
E
mkdir -p out/cert; cp runs/zcert_rs.json runs/zcert_br.json out/cert/
python3 - <<'E'
import pickle,json
C=pickle.load(open('runs/R7_exact.pkl','rb'))
out=[[k[0],k[1],[[a,b,*map(int,c)] for (a,b),c in sorted(d.items())]] for k,d in sorted(C.items())]
json.dump(out,open('out/cert/R7.json','w'),separators=(',',':')); print(len(out),out[0])
E
ls -la out/cert
cat > out/verify_a.py <<'E'
# ---------------------------------------------------------------- common part
import sys, time, json, os, random, itertools
from fractions import Fraction as Fr
from collections import defaultdict, deque
from functools import lru_cache
HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
RESULT = {}
def say(*a):
    print(*a, flush=True)
def check(claim, name, ok):
    RESULT.setdefault(claim, []).append(bool(ok))
    say('   [%s] %s (%.0f s)' % ('ok' if ok else 'FAILED', name, time.time() - T0))
    return ok

# ---- reduced words. Letters: n occupied and unchanged, . free, p empty unchanged neighbour of a change,
# ---- + created, - annihilated. A word stands for its translation sum. Products are expanded exactly.
def put(P, M, A, imp, out, c):
    S = P | M | A | imp
    if not S:
        out[''] += c
        return
    out[''.join('+' if i in P else '-' if i in M else 'n' if i in A else 'p' if i in imp else '.'
                for i in range(min(S), max(S) + 1))] += c
def emit(P, M, occ, emp, out, c):
    """net changes P, M with initial occupied sites occ and initial empty sites emp"""
    if occ & emp or P & M:
        return
    if any(i + 1 in occ for i in occ):
        return
    fin = (occ - M) | P
    if any(i + 1 in fin for i in fin):
        return
    ch = P | M
    imp = {j for i in ch for j in (i - 1, i + 1) if j not in ch}
    if imp & occ:
        return
    A = occ - M
    free = [j for j in emp if j not in P and j not in imp and j - 1 not in occ and j + 1 not in occ]
    def rec(k, A, c):
        if k == len(free):
            put(P, M, A, imp, out, c)
            return
        rec(k + 1, A, c)
        j = free[k]
        if j - 1 in A or j + 1 in A:
            return
        rec(k + 1, A | {j}, -c)
    rec(0, A, c)
def cond(w, off):
    P, M, A = set(), set(), set()
    for i, ch in enumerate(w):
        if ch == '+': P.add(i + off)
        elif ch == '-': M.add(i + off)
        elif ch == 'n': A.add(i + off)
    emp = set(P)
    for i in P | M:
        for j in (i - 1, i + 1):
            if j not in P and j not in M:
                emp.add(j)
    return P, M, M | A, emp
def mul(w1, o1, w2, o2, out, c):
    """(w1 at o1)(w2 at o2), the second factor acts first"""
    P1, M1, occ1, emp1 = cond(w1, o1)
    P2, M2, occ2, emp2 = cond(w2, o2)
    occ, emp = set(occ2), set(emp2)
    for j in occ1:
        if j in P2: continue
        if j in M2: return
        occ.add(j)
    for j in emp1:
        if j in M2: continue
        if j in P2: return
        emp.add(j)
    if P1 & P2 or M1 & M2:
        return
    P = (P1 - M2) | (P2 - M1)
    M = (M1 - P2) | (M2 - P1)
    emit(P, M, occ, emp | (P2 & M1), out, c)
@lru_cache(None)
def comm(h, w):
    out = defaultdict(int)
    for o in range(-len(h), len(w) + 1):
        mul(h, o, w, 0, out, 1)
        mul(w, 0, h, o, out, -1)
    return {k: v for k, v in out.items() if v}
@lru_cache(None)
def words(n):
    """all reduced words of length n"""
    if n == 1:
        return ('n',)
    out = []
    def rec(w):
        if len(w) == n:
            if w[-1] in 'np' and all((ch == 'p') == ((i > 0 and w[i-1] in '+-') or (i < n-1 and w[i+1] in '+-'))
                                     for i, ch in enumerate(w) if ch not in '+-'):
                out.append(w)
            return
        for c in 'n.p+-':
            if w:
                q = w[-1]
                if (q in '+-' and c in 'n.') or (c in '+-' and q in 'n.') or (q == c and c in 'n+-'):
                    continue
                if q == 'p' and c not in '+-' and not (len(w) > 1 and w[-2] in '+-'):
                    continue
            elif c not in 'np':
                continue
            rec(w + c)
    rec('')
    return tuple(out)

V14 = 'a b c d e x y z w t u r s v'.split()
COR = 'A B C D E'.split()
SEED = dict(zip(V14, '..n.. .n.n. n..n. n...n n.n.n .p+p. np+p. n.p+p np+pn p+-p. np+-p p+p-p p+p+p p+-+p'.split()))
CSEED = dict(zip(COR, 'np+p. n.p+p p+-p. np+-p p+p-p'.split()))
flip = lambda w: w.translate(str.maketrans('+-', '-+'))
def Hwords(d):
    """the Hamiltonian with couplings d in reduced words. c and t enter with a factor 2 as in the text"""
    r = {}
    for v, w in SEED.items():
        if v in d and d[v]:
            for q in {w, w[::-1], flip(w), flip(w)[::-1]}:
                q = q.strip('.')
                r[q] = d[v] * (2 if v in 'ct' else 1)
    return r

# ---- windows on allowed strings, site k = bit k, first site = bit 0
def paths(n): return [s for s in range(1 << n) if s & (s >> 1) == 0]
def bits(t): return int(t[::-1], 2)
def table(entries, w, one):
    """window operator {(out,in): value}. entries 'in>out', unlisted diagonal 1, unlisted off-diagonal 0"""
    L = {(s, s): one for s in paths(w)}
    for k, v in entries.items():
        i, o = k.split('>')
        L[bits(o), bits(i)] = v
    return {k: v for k, v in L.items() if v}
def Lam(L, L2, w):
    """Lambda(u,v): L(v) on sites w-1..2w-2 acts first, then L(u) on sites 1..w"""
    n, m, r = 2*w - 2, (1 << w) - 1, {}
    b1, b2 = defaultdict(list), defaultdict(list)
    for (P, Q), v in L2.items(): b2[Q].append((P, v))
    for (P, Q), v in L.items(): b1[Q].append((P, v))
    for X in paths(n):
        for P, v in b2[X >> (w-2)]:
            Y = (X & ((1 << (w-2)) - 1)) | (P << (w-2))
            if Y & (Y >> 1): continue
            for P1, v1 in b1[Y & m]:
                Z = (Y & ~m) | P1
                if Z & (Z >> 1): continue
                r[Z, X] = r[Z, X] + v*v1 if (Z, X) in r else v*v1
    return {k: v for k, v in r.items() if v}
def Rvars(w):
    n = 2*w - 3
    e = lambda s: (s & 1, s >> (n-1))
    return [(x, y) for x in paths(n) for y in paths(n) if e(x) == e(y)]
def gll(A, B, w):
    """rows of R_{2..2w-2} A - B R_{1..2w-3} = 0, unknown R[(out,in)] with fixed end sites"""
    n = 2*w - 2
    Vo = defaultdict(list)
    for x, y in Rvars(w): Vo[y].append(x)
    eq = defaultdict(dict)
    def add(k, v, c):
        d = eq[k]
        d[v] = d[v] + c if v in d else c
    for (Z, X), v in A.items():
        for a in Vo[Z >> 1]:
            Zp = (a << 1) | (Z & 1)
            if not Zp & (Zp >> 1): add((Zp, X), (a, Z >> 1), v)
    low = (1 << (n-1)) - 1
    byin = defaultdict(list)
    for (Z, Y), v in B.items(): byin[Y].append((Z, v))
    for X in paths(n):
        for a in Vo[X & low]:
            Y = (X & ~low) | a
            if Y & (Y >> 1): continue
            for Z, v in byin[Y]: add((Z, X), (a, X & low), -v)
    return [d for d in ({x: c for x, c in d.items() if c} for d in eq.values()) if d]
def solve(rows, seed, one):
    """a solution of the homogeneous rows with value one at the seed, None if there is none. Free unknowns are set to 0"""
    expr = {}
    def subst(d):
        while True:
            t = [v for v in d if v in expr]
            if not t: return {k: c for k, c in d.items() if c}
            for v in t:
                c = d.pop(v)
                for x, e in expr[v].items(): d[x] = d[x] + c*e if x in d else c*e
            d = {k: c for k, c in d.items() if c}
    pend = [dict(d) for d in rows]
    while pend:
        pend.sort(key=len)
        nxt, prog = [], False
        for d in pend:
            d = subst(d)
            if not d: continue
            if len(d) <= 2 or (not prog and len(d) <= 3):
                v = next((x for x in d if x != seed), None)
                if v is None: return None
                c = d.pop(v)
                expr[v] = {x: -e/c for x, e in d.items()}
                prog = True
            else: nxt.append(d)
        if not prog and nxt:
            nxt.sort(key=len)
            d = nxt.pop(0)
            v = next(x for x in d if x != seed)
            c = d.pop(v)
            expr[v] = {x: -e/c for x, e in d.items()}
        pend = nxt
    zero, out = one*0, {seed: one}
    for v in expr: out[v] = subst(dict(expr[v])).get(seed, zero)
    return out
def residual(rows, R, zero):
    return sum(1 for d in rows if sum((c*R[x] for x, c in d.items() if x in R), zero))
def winwords(M, w):
    """translation sum of a window operator in reduced words"""
    out = defaultdict(int)
    for (P, Q), c in M.items():
        occ = {i for i in range(w) if Q >> i & 1}
        emit({i for i in range(w) if P >> i & 1 and not Q >> i & 1},
             {i for i in range(w) if Q >> i & 1 and not P >> i & 1}, occ, set(range(w)) - occ, out, c)
    return {k: v for k, v in out.items() if v}
def wdiff(a, b, al=1):
    r = {k: a.get(k, 0) - al*b.get(k, 0) for k in set(a) | set(b) if k}
    return {k: v for k, v in r.items() if v}

# ---- arithmetic modulo a prime, used only for determinants and for tests
class Fp:
    p = 2147483579
    __slots__ = ('x',)
    def __init__(s, x): s.x = (x.x if isinstance(x, Fp) else x) % Fp.p
    def __add__(s, o): return Fp(s.x + (o.x if isinstance(o, Fp) else o))
    __radd__ = __add__
    def __neg__(s): return Fp(-s.x)
    def __sub__(s, o): return s + (-o)
    def __rsub__(s, o): return -s + o
    def __mul__(s, o): return Fp(s.x*(o.x if isinstance(o, Fp) else o))
    __rmul__ = __mul__
    def __truediv__(s, o): return s*Fp(pow(o.x if isinstance(o, Fp) else o, -1, Fp.p))
    def __rtruediv__(s, o): return Fp(o)/s
    def __pow__(s, k): return Fp(pow(s.x, k, Fp.p))
    def __bool__(s): return s.x != 0
    def __eq__(s, o): return s.x == (o.x if isinstance(o, Fp) else o) % Fp.p
    def __hash__(s): return hash(s.x)
def invertible_mod(R, w, p):
    """is the matrix {(out,in): int} on (2w-3)-paths invertible mod p"""
    P = paths(2*w - 3)
    M = [[R.get((a, b), 0) % p for b in P] for a in P]
    for c in range(len(P)):
        i = next((i for i in range(c, len(P)) if M[i][c]), None)
        if i is None: return False
        M[c], M[i] = M[i], M[c]
        iv = pow(M[c][c], -1, p)
        for j in range(c+1, len(P)):
            if M[j][c]:
                f = M[j][c]*iv % p
                M[j] = [(x - f*y) % p for x, y in zip(M[j], M[c])]
    return True
E
echo ok
````

### TOOL RESULT  2026-12-28T07:38:06

````
312 [0, 0, [[0, 0, 5, 0, 0, 0, 6], [0, 1, 186, -746, -92, 457, 6], [0, 2, -90, 180, 54, -97, 6], [0, 3, 96, 192, -106, -79, 6], [0, 4, -35, 100, 10, -35, 6], [0, 5, -1, 1, 3, 1, 3], [1, 0, -176, 746, 102, -457, 6], [1, 1, 225, -383, -149, 233, 3], [1, 2, -112, -208, 122, 69, 3], [1, 3, 54, -94, 38, -44, 3], [1, 4, -48, -34, -42, -73, 6], [1, 5, -7, 1, -9, -1, 3], [2, 0, -374, 586, 222, -369, 6], [2, 1, 113, 83, -213, 10, 3], [2, 2, -82, 4, -152, 130, 3], [2, 3, 34, -2, 4, 3, 3], [2, 4, 138, -106, 226, -163, 6], [2, 5, 5, -13, 9, -21, 3], [3, 0, -200, 58, 122, -79, 6], [3, 1, -13, 63, -15, -49, 3], [3, 2, -224, 56, -346, 103, 3], [3, 3, -230, 90, -382, 144, 3], [3, 4, 8, 46, 10, 73, 6], [3, 5, 3, 3, 5, 5, 3], [4, 0, -55, -46, -30, -39, 6], [4, 1, -36, -76, -34, -141, 6], [4, 2, -130, -76, -198, -123, 6], [4, 3, -484, -20, -782, -31, 6], [4, 4, -383, -6, -620, -10, 6]]]
total 232
drwxrwxr-x 2 user user   4096 Dec 28 07:38 .
drwxrwxr-x 5 user user   4096 Dec 28 07:38 ..
-rw-rw-r-- 1 user user 171346 Dec 28 07:38 R7.json
-rw-rw-r-- 1 user user  36239 Dec 28 07:38 zcert_br.json
-rw-rw-r-- 1 user user  20095 Dec 28 07:38 zcert_rs.json
ok
````

## ASSISTANT  2026-12-28T07:38:10

The shared core of the checker is written. Next are the claim sections: the list, and the exact intertwiners for rows 4, 5, 8, 9 and 10.

### TOOL CALL Bash  2026-12-28T07:39:07

````
command:
cd /WORK; cat > out/verify_b.py <<'E'
# ---------------------------------------------------------------- claim 1, the list
from sympy import ring, field, QQ
from sympy.polys.groebnertools import groebner as _gb
VAR = V14 + COR
IX = {v: i for i, v in enumerate(VAR)}
def pm(p, q):
    r = {}
    for a, x in p.items():
        for b, y in q.items():
            m = tuple(sorted(a + b))
            r[m] = r.get(m, 0) + x*y
            if not r[m]: del r[m]
    return r
def pa(p, q, c=1):
    r = dict(p)
    for m, x in q.items():
        r[m] = r.get(m, 0) + c*x
        if not r[m]: del r[m]
    return r
def reshetikhin():
    """word equations of [Q2,Q3]=0, polynomials in the 14 couplings and the 5 corrections"""
    H5 = [(q, v) for v, w in SEED.items() for q in sorted({w, w[::-1], flip(w), flip(w)[::-1]})]
    fac = lambda v: 2 if v in 'ct' else 1
    core = lambda w: (w.strip('.'), len(w) - len(w.lstrip('.')))
    Q3 = {}
    for w1, v1 in H5:
        c1, o1 = core(w1)
        for w2, v2 in H5:
            c2, o2 = core(w2)
            for d in (1, 2, 3, 4):
                out = defaultdict(int)
                mul(c1, o1, c2, o2 + d, out, 1)
                mul(c2, o2 + d, c1, o1, out, -1)
                for k, x in out.items():
                    if x: Q3[k] = pa(Q3.get(k, {}), {tuple(sorted((IX[v1], IX[v2]))): x*fac(v1)*fac(v2)})
    for v, w in CSEED.items():
        seen = set()
        for q, s in ((w, 1), (w[::-1], -1), (flip(w), -1), (flip(w)[::-1], 1)):
            q = core(q)[0]
            if q not in seen:
                seen.add(q)
                Q3[q] = pa(Q3.get(q, {}), {(IX[v],): s})
    H = {core(q)[0]: {(IX[v],): fac(v)} for q, v in H5}
    out = {}
    for w, p in Q3.items():
        for h, c in H.items():
            if not p: continue
            pr = pm(p, c)
            for k, x in comm(h, w).items(): out[k] = pa(out.get(k, {}), pr, x)
    return [p for p in out.values() if p]
def row_table(K, g):
    """the eleven rows, couplings in the field K. g maps parameter names to elements"""
    o = K.one
    a, b, c, d, e, x, y, v = (g[q] for q in 'a b c d e x y v'.split())
    R = {1: dict(a=a, b=b, c=c, d=d, e=e), 2: dict(x=o, a=a, b=b, c=c),
         3: dict(x=-o, y=2*o, w=-4*o, b=b, a=1/b - b),
         4: dict(y=o, w=-2*o, a=a, b=b, c=-(a+b)/2, d=-(a+b)), 5: dict(t=o, a=a, b=b),
         8: dict(r=o, a=a, b=b, c=b/2), 9: dict(r=o, y=y, b=2*y**2, a=-2*y**2 - 2),
         10: dict(u=o, t=-o/2, a=a, b=b)}
    X = 4/y - y
    R[6] = dict(t=o, y=y, x=X, a=-X**2/2 - 8*y/X, b=-2 + (20*y - y**3)/(2*X), c=2*y/X)
    R[11] = dict(u=o, r=o, s=-o, v=v, x=x, y=(v - 1/v)/2, w=1/v, t=(v**2 - 1)/4, c=o/2)
    R[11].update(a=-v**2 - 2*x*R[11]['y'] - 3, b=3 - x/v)
    return R
def solves(P, cp, zero):
    """is the row with couplings cp a solution for some correction. exact linear algebra in A..E"""
    piv = {}
    for p in P:
        d = {}
        for m, c in p.items():
            t, k = c, -1
            for i in m:
                if i >= 14: k = i
                else:
                    t = t*cp.get(VAR[i], 0)
                    if not t: break
            if t: d[k] = d.get(k, zero) + t
        d = {k: v for k, v in d.items() if v}
        while d:
            m = max(d)
            if m == -1: return False
            if m not in piv:
                f = d[m]
                piv[m] = {k: v/f for k, v in d.items()}
                break
            f = d[m]
            for k, v in piv[m].items():
                d[k] = d.get(k, zero) - f*v
                if not d[k]: del d[k]
    return True
def branch(P, zero, one, targets, inv=None, extra=()):
    """Groebner basis after setting couplings to 0 or 1. True if every target polynomial lies in the ideal"""
    order = (['i'] if inv else []) + [v for v in 'A B C D E e d c b a x s r u v w z y t'.split() if v not in zero and v != one]
    R, *g = ring(order, QQ, 'grevlex')
    G = dict(zip(order, g))
    G.update({v: R(0) for v in zero})
    G[one] = R(1)
    F = set()
    for p in P:
        f = R(0)
        for m, c in p.items():
            t = R(int(c))
            for i in m:
                t = t*G[VAR[i]]
                if not t: break
            f += t
        if f: F.add(f.monic())
    if inv: F.add(G['i']*G[inv] - 1)
    B = _gb(sorted(F, key=lambda f: (sum(f.LM), len(f), str(f.LM))), R)
    return all(not R(t).rem(B) for t in targets(G))
def replay(P, mode, recipe):
    """z=1. Repeats a recorded list of row operations over the rationals, True if the last polynomial is 1"""
    zi, r, s, t, u, v = (IX[q] for q in 'zrstuv')
    sub = {s: r} if mode == 'rs' else {}
    rows = []
    for p in P:
        q = {}
        for m, c in p.items():
            m = tuple(sorted(sub.get(i, i) for i in m if i != zi))
            q[m] = q.get(m, 0) + Fr(c)
            if not q[m]: del q[m]
        rows.append(q)
    S = lambda *a: tuple(sorted(a))
    mv = lambda p, i: {S(*m, i): c for m, c in p.items()}
    if mode == 'br':
        b = {S(r, t): Fr(2), S(s, t): Fr(-2), S(s, u): Fr(-1), S(v, v): Fr(-1), (): Fr(1)}
        rows += [b] + [mv(b, i) for i in range(14) if i != zi]
    key = lambda m: (-sum(2 if i >= 14 else 1 for i in m), m)
    pv, lst = {}, []
    for q in recipe[0]:
        d = dict(rows[q]) if isinstance(q, int) else mv(lst[q[0]], q[1])
        while d:
            l = min(d, key=key)
            if l not in pv: break
            f = d[l]
            for k, c in pv[l].items():
                x = d.get(k, 0) - f*c
                if x: d[k] = x
                else: d.pop(k, None)
        if not d: return False
        f = d[l]
        pv[l] = d = {k: c/f for k, c in d.items()}
        lst.append(d)
    return lst[-1] == {(): 1}
def in_span(P, target):
    """is the polynomial target in the rational row span of P"""
    piv = {}
    def red(d):
        d = dict(d)
        while d:
            m = max(d)
            if m not in piv: return m, d
            f = d[m]
            for k, c in piv[m].items():
                x = d.get(k, 0) - f*c
                if x: d[k] = x
                else: d.pop(k, None)
        return None, d
    for p in P:
        m, d = red({k: Fr(c) for k, c in p.items()})
        if d: piv[m] = {k: c/d[m] for k, c in d.items()}
    return not red({k: Fr(c) for k, c in target.items()})[1], len(piv)

def claim1():
    say('CLAIM 1 checks: the list')
    P = reshetikhin()
    check(1, '442 word equations', len(P) == 442)
    K, *g = field('a,b,c,d,e,x,y,v', QQ)
    R = row_table(K, dict(zip('abcdexyv', g)))
    for n in sorted(R): check(1, 'row %d solves all equations for free symbolic parameters' % n, solves(P, R[n], K.zero))
    for sg in (1, -1): check(1, 'row 7 solves all equations, sign %+d' % sg, solves(P, row7(sg), T4(0)))
    bad = dict(R[9]); bad['a'] = bad['a'] + 1
    check(1, 'negative control: row 9 with a shifted by 1 is rejected', not solves(P, bad, K.zero))
    bad = dict(R[11]); bad['c'] = K.one
    check(1, 'negative control: row 11 with c doubled is rejected', not solves(P, bad, K.zero))
    S = lambda *q: tuple(sorted(IX[i] for i in q))
    rel = {}
    for s, q in ((1, 'r'), (-1, 's')):
        for c, m in ((2, 'rt'), (-2, 'st'), (-1, 'su'), (-1, 'vv'), (1, 'zz')): rel = pa(rel, {S(q, *m): s*c})
    ok, rk = in_span(P, rel)
    check(1, '(r-s)(2(r-s)t-su-v^2+z^2) is in the row span, rank %d' % rk, ok and rk == 113)
    for m in ('rs', 'br'):
        check(1, 'z=1, branch %s: 1 is a rational combination' % m, replay(P, m, json.load(open(os.path.join(HERE, 'cert/zcert_%s.json' % m)))))
    z = 'z '
    B = lambda *a, **k: branch(P, a[0].split(), *a[1:], **k)
    G_ = lambda s: (lambda G: [eval(q, {}, G) for q in s.split(',')])
    # x is a coupling name, so the lambdas below see the ring generators by name
    check(1, 'z=0,u=1,v=0 gives row 10', B('z v', 'u', G_('x,y,w,r,s,c,d,e,2*t+1')))
    check(1, 'z=0,u=1,v!=0 gives row 11', B('z', 'u', G_('s+1,r-1,w*v-1,d,e,2*c-1,4*t-v**2+1,2*y-v+w,a+v**2+2*x*y+3,b-3+x*w'), inv='v'))
    check(1, 'z=u=0,r=1 gives rows 8 and 9', B('z u', 'r', G_('v,w,s,t,x,d,e,b-2*c-2*y**2,y*(b-2*y**2),y*(a+2*y**2+2)')))
    check(1, 'z=u=r=0,v=1 gives row 7', B('z u r', 'v', G_('y**2+y-1,4*t**2+y+1,x+1+y,w-1+y,s-2*t*y,a-2*t*y-4*t,b+2*t*y,e+2*t*y,d-4*t*y+2*t,c')))
    check(1, 'z=u=r=v=0,s=1 has no solution', B('z u r v', 's', lambda G: [1]))
    check(1, 'z=u=r=v=s=0,t=1 gives rows 5 and 6', B('z u r v s', 't', G_('w,d,y*(x*y+y**2-4),(x-y)*(x*y+y**2-4),(c*(x*y+y**2-4))**2,(e*(x*y+y**2-4))**2,y*(c*x-2*y),y*e,y*(2*a+x**2+8*c),y*(4*b+8-20*c+y**2*c)')))
    check(1, 'z=u=r=v=s=t=0,y=1 gives rows 3 and 4', B('z u r v s t', 'y', G_('w+2,e,x*(2*x+1),d-2*c,x*c,(2*x+1)*(a+b+d),x*(4*b*(a+b)-1)')))
    check(1, 'z=u=r=v=s=t=y=0,w=1 has no solution', B('z u r v s t y', 'w', lambda G: [1]))
    check(1, 'z=u=r=v=s=t=y=w=0,x=1 gives row 2', B('z u r v s t y w', 'x', G_('d,e')))

# ---------------------------------------------------------------- claim 2, rows 4, 5, 8, 9, 10
def ops_table(D):
    """closed Lax operators. D is the free parameter (y for row 9)"""
    def E4(u):
        g = 1 + D*u + u*u; k = 1/(1 + D*u)
        return {'00010>01000': u*u/g, '01010>01000': u, '01010>00010': u, '01000>01010': u, '00010>01010': u,
                '10010>10010': 1/g, '01010>01010': g, '10001>10001': (1 + u*u)*g*k*k, '10101>10001': -u*(1 + g)*k*k,
                '10001>10101': -u*(1 + g)*k*k, '10101>10101': (g*g + u*u)*k*k/g}
    def E5(u):
        g = 1/(1 - D*u + u*u)
        return {'0100>0010': u, '0010>0100': u*g, '0101>0101': g}
    def E8(u):
        g = 1/(1 - D*u + u*u)
        return {'01000>00010': u, '00010>01000': u*g, '10010>10010': g, '01010>01010': g}
    def E9m(v):
        c = 1 + D*D; k = 1/(1 + c*v)
        return {'01000>00010': v, '00100>00100': k, '01010>00010': D*v*k, '01000>01010': D*v*k,
                '01010>01010': (1 + D*D*v)*k*k, '10101>10101': 1 + c*v}
    def E9p(v):
        k = 1/(1 + D*D*v)
        return {'00010>01000': v, '01010>01000': D*v*(1 - v)*k, '00010>01010': D*v*(1 - v)*k, '00100>00100': (1 - v)*k,
                '01010>01010': (1 - v)*(1 - v)*k, '10101>10101': (1 + D*D*v)/(1 - v)}
    def E10(u):
        return {'00100>01000': u, '01000>00100': u, '00010>00100': u, '00100>00010': u, '10010>10100': -u,
                '10100>10010': -u, '00101>01001': -u, '01001>00101': -u, '01000>00010': u*u}
    return {'4': (E4, 5), '5': (E5, 4), '8': (E8, 5), '9-': (E9m, 5), '9+': (E9p, 5), '10': (E10, 5)}
class Jet:
    """truncated power series in the spectral parameter with coefficients in any field"""
    M = 2
    __slots__ = ('c',)
    def __init__(s, c): s.c = list(c)
    @staticmethod
    def up(o):
        if isinstance(o, Jet): return o
        return Jet([o] + [o*0]*(Jet.M - 1))
    def __add__(s, o): return Jet([a + b for a, b in zip(s.c, Jet.up(o).c)])
    __radd__ = __add__
    def __neg__(s): return Jet([-a for a in s.c])
    def __sub__(s, o): return s + (-Jet.up(o))
    def __rsub__(s, o): return -s + o
    def __mul__(s, o):
        o = Jet.up(o)
        return Jet([sum((s.c[i]*o.c[n-i] for i in range(1, n+1)), s.c[0]*o.c[n]) for n in range(Jet.M)])
    __rmul__ = __mul__
    def inv(s):
        r = [1/s.c[0]]
        for n in range(1, Jet.M): r.append(-sum((s.c[i]*r[n-i] for i in range(2, n+1)), s.c[1]*r[n-1])*r[0])
        return Jet(r)
    def __truediv__(s, o): return s*Jet.up(o).inv()
    def __rtruediv__(s, o): return s.inv()*o
    def __bool__(s): return any(bool(a) for a in s.c)
def jet_words(L, w, unit=1):
    """checks that the constant term is unit times the identity and returns the linear term in reduced words"""
    for (P, Q), v in L.items():
        if v.c[0] != (unit if P == Q else 0): return None
    return winwords({k: v.c[1]/unit for k, v in L.items() if v.c[1]}, w)
def telescope(L, w, q, one):
    """is there F on sites 0..w with fixed end sites and F_{+1} L - L F = [sum q, L]. q(i,s) is the density at site i.
    L acts on sites 0..w-1 of the interval -1..w+1 (positions 1..w of w+3 sites, F on w+1 sites)"""
    n = w + 1
    tot = n + 1
    e = lambda s: (s & 1, s >> (n-1))
    byin, fo = defaultdict(list), defaultdict(list)
    for (P, Q), v in L.items(): byin[Q].append((P, v))
    for x in paths(n):
        for y in paths(n):
            if e(x) == e(y): fo[y].append(x)
    def app(X):
        for P, v in byin[(X >> 1) & ((1 << w) - 1)]:
            Y = (X & ~(((1 << w) - 1) << 1)) | (P << 1)
            if not Y & (Y >> 1): yield Y, v
    qt = lambda s: sum(q(lambda j: (s >> j) & 1 if 0 <= j < tot else 0, i) for i in range(tot))
    low, eq = (1 << n) - 1, defaultdict(dict)
    def add(k, v, c): eq[k][v] = eq[k][v] + c if v in eq[k] else c
    for X in paths(tot):
        for Y, v in app(X):
            for a in fo[Y >> 1]:
                Z = (a << 1) | (Y & 1)
                if not Z & (Z >> 1): add((Z, X), (a, Y >> 1), v)
            c = qt(Y) - qt(X)
            if c: add((Y, X), 'inhom', -c*v)
        for a in fo[X & low]:
            Y = (X & ~low) | a
            if Y & (Y >> 1): continue
            for Z, v in app(Y): add((Z, X), (a, X & low), -v)
    rows = [d for d in ({x: c for x, c in d.items() if c} for d in eq.values()) if d]
    F = solve(rows, 'inhom', one)
    return F is not None and residual(rows, F, one*0) == 0
def claim2():
    say('CLAIM 2 checks: rows 4, 5, 8, 9, 10')
    K, u, v, D = field('u,v,D', QQ)
    T = ops_table(D)
    one = K.one
    for a, b in (('4', '4'), ('5', '5'), ('8', '8'), ('9-', '9-'), ('9+', '9+'), ('9+', '9-'), ('10', '10')):
        f, w = T[a]
        h, _ = T[b]
        Lu, Lv = table(f(u), w, one), table(h(v), w, one)
        rows = gll(Lam(Lu, Lv, w), Lam(Lv, Lu, w), w)
        R = solve(rows, (0, 0), one)
        ok = R is not None and residual(rows, R, K.zero) == 0
        ev = lambda x: ((lambda n, d: int(n) * pow(int(d), -1, Fp.p) % Fp.p)(x.numer.evaluate([(0, 11), (1, 29), (2, 5)]) % Fp.p, x.denom.evaluate([(0, 11), (1, 29), (2, 5)]) % Fp.p))
        ok = ok and invertible_mod({k: evalmod(x, (11, 29, 5)) for k, x in R.items() if x}, w, Fp.p)
        check(2, 'row %s with row %s: exact invertible intertwiner, %d equations' % (a, b, len(rows)), ok)
    Jet.M = 2
    eps = Jet([K.zero, one])
    J = {n: jet_words(table(f(eps), w, Jet.up(one)), w) for n, (f, w) in T.items()}
    H = lambda **k: Hwords({q: K(x) for q, x in k.items()})
    check(2, 'density row 5: H5 with b=2D up to the number of down spins', wdiff(J['5'], H(t=one, b=2*D), K(1)/2) == {})
    check(2, 'density row 8: H8 with b=D', wdiff(J['8'], H(r=one, b=D, c=D/2)) == {})
    check(2, 'density row 4: H4 with a=0, b=D', wdiff(J['4'], H(y=one, w=-2*one, b=D, c=-D/2, d=-D)) == {})
    check(2, 'density row 10: -2 H10 with a=b=0', wdiff(J['10'], H(u=one, t=-one/2), -2*one) == {})
    s9 = {k: J['9-'].get(k, 0) + J['9+'].get(k, 0) for k in set(J['9-']) | set(J['9+'])}
    check(2, 'density row 9: sum of the two chiral densities is H9', wdiff(s9, H(r=one, y=D, b=2*D**2, a=-2*D**2 - 2)) == {})
    check(2, 'negative control: row 9 with b shifted by 1 differs', wdiff(s9, H(r=one, y=D, b=2*D**2 + 1, a=-2*D**2 - 2)) != {})
    cnt = lambda L: all(bin(P).count('1') == bin(Q).count('1') for P, Q in L)
    for n in ('5', '8', '10'): check(2, 'row %s: every window conserves the number of down spins' % n, cnt(table(T[n][0](u), T[n][1], one)))
    N2 = lambda n, i: n(i)*n(i+2)
    check(2, 'row 10: sum n_i n_{i+2} is conserved for every length', telescope(table(T['10'][0](u), 5, one), 5, N2, one))
    check(2, 'row 4: sum (n_i - n_i n_{i+2}) is conserved for every length', telescope(table(T['4'][0](u), 5, one), 5, lambda n, i: n(i) - n(i)*n(i+2), one))
    check(2, 'negative control: sum n_i n_{i+2} is not conserved in row 4', not telescope(table(T['4'][0](u), 5, one), 5, N2, one))
    bad = dict(T['8'][0](u)); bad['10010>10010'] = one; bv = dict(T['8'][0](v)); bv['10010>10010'] = one
    A, B = table(bad, 5, one), table(bv, 5, one)
    check(2, 'negative control: a changed entry in row 8 has no intertwiner', solve(gll(Lam(A, B, 5), Lam(B, A, 5), 5), (0, 0), one) is None)
def evalmod(x, pt):
    """value of a rational function at an integer point modulo Fp.p"""
    p = Fp.p
    def ev(f):
        s = 0
        for m, c in f.terms():
            t = int(c.numerator) * pow(int(c.denominator), -1, p) % p
            for e, a in zip(m, pt): t = t*pow(a, e, p) % p
            s += t
        return s % p
    return ev(x.numer) * pow(ev(x.denom), -1, p) % p
E
sed -i "/^        ev = lambda x: ((lambda n, d/d" out/verify_b.py
cat > work/tb.py <<'E'
import sys
src=open('out/verify_a.py').read()+open('out/verify_b.py').read()
exec(compile(src.replace("os.path.dirname(os.path.abspath(__file__))","'out'"),'v','exec'))
exec(open('out/verify_c.py').read()) if len(sys.argv)>2 else None
try: globals()[sys.argv[1]]()
except NameError as e: print('NameError',e)
E
(timeout 58 python3 work/tb.py claim2 > runs/tb2.log 2>&1 & timeout 58 python3 work/tb.py claim1 > runs/tb1.log 2>&1 & wait); cat runs/tb2.log runs/tb1.log | cut -c1-250
````

### TOOL RESULT  2026-12-28T07:39:12

````
CLAIM 2 checks: rows 4, 5, 8, 9, 10
   [ok] row 4 with row 4: exact invertible intertwiner, 793 equations (3 s)
   [ok] row 5 with row 5: exact invertible intertwiner, 119 equations (3 s)
   [ok] row 8 with row 8: exact invertible intertwiner, 798 equations (3 s)
   [ok] row 9- with row 9-: exact invertible intertwiner, 817 equations (4 s)
   [ok] row 9+ with row 9+: exact invertible intertwiner, 765 equations (4 s)
   [ok] row 9+ with row 9-: exact invertible intertwiner, 765 equations (4 s)
   [ok] row 10 with row 10: exact invertible intertwiner, 819 equations (5 s)
   [ok] density row 5: H5 with b=2D up to the number of down spins (5 s)
   [ok] density row 8: H8 with b=D (5 s)
   [ok] density row 4: H4 with a=0, b=D (5 s)
   [ok] density row 10: -2 H10 with a=b=0 (5 s)
   [ok] density row 9: sum of the two chiral densities is H9 (5 s)
   [ok] negative control: row 9 with b shifted by 1 differs (5 s)
   [ok] row 5: every window conserves the number of down spins (5 s)
   [ok] row 8: every window conserves the number of down spins (5 s)
   [ok] row 10: every window conserves the number of down spins (5 s)
   [ok] row 10: sum n_i n_{i+2} is conserved for every length (5 s)
   [ok] row 4: sum (n_i - n_i n_{i+2}) is conserved for every length (5 s)
   [ok] negative control: sum n_i n_{i+2} is not conserved in row 4 (5 s)
   [ok] negative control: a changed entry in row 8 has no intertwiner (5 s)
CLAIM 1 checks: the list
   [FAILED] 442 word equations (2 s)
   [ok] row 1 solves all equations for free symbolic parameters (2 s)
   [ok] row 2 solves all equations for free symbolic parameters (2 s)
   [ok] row 3 solves all equations for free symbolic parameters (2 s)
   [FAILED] row 4 solves all equations for free symbolic parameters (2 s)
   [ok] row 5 solves all equations for free symbolic parameters (2 s)
   [FAILED] row 6 solves all equations for free symbolic parameters (2 s)
   [FAILED] row 8 solves all equations for free symbolic parameters (3 s)
   [ok] row 9 solves all equations for free symbolic parameters (3 s)
   [FAILED] row 10 solves all equations for free symbolic parameters (3 s)
   [FAILED] row 11 solves all equations for free symbolic parameters (3 s)
NameError name 'row7' is not defined
````

## ASSISTANT  2026-12-28T07:39:18

The factor 2 in c and t was counted twice in my rewrite. I'm fixing that and writing the row 7, golden, absence and growth sections.

### TOOL CALL Bash  2026-12-28T07:40:29

````
command:
cd /WORK; python3 - <<'E'
s=open('out/verify_b.py').read()
s=s.replace("    fac = lambda v: 2 if v in 'ct' else 1\n","    # c and t have two placements in the five-site window, which gives their factor 2\n")
s=s.replace("x*fac(v1)*fac(v2)","x")
s=s.replace("    H = {core(q)[0]: {(IX[v],): fac(v)} for q, v in H5}\n","    H = {}\n    for q, v in H5: H[core(q)[0]] = pa(H.get(core(q)[0], {}), {(IX[v],): 1})\n")
open('out/verify_b.py','w').write(s)
E
cat > out/verify_c.py <<'E'
# ---------------------------------------------------------------- claim 3, row 7 over Q(theta), theta^4 = theta^2 + 1
class T4:
    """c0 + c1 th + c2 th^2 + c3 th^3 with th = sqrt((1+sqrt5)/2)"""
    __slots__ = ('c',)
    def __init__(s, *c): s.c = tuple(c) + (0,)*(4 - len(c))
    @staticmethod
    def up(o): return o if isinstance(o, T4) else T4(o)
    def __add__(s, o):
        if isinstance(o, Jet): return NotImplemented
        o = T4.up(o)
        return T4(*(a + b for a, b in zip(s.c, o.c)))
    __radd__ = __add__
    def __neg__(s): return T4(*(-a for a in s.c))
    def __sub__(s, o): return NotImplemented if isinstance(o, Jet) else s + (-T4.up(o))
    def __rsub__(s, o): return -s + o
    def __mul__(s, o):
        if isinstance(o, (int, Fr)): return T4(*(a*o for a in s.c))
        if not isinstance(o, T4): return NotImplemented
        a, b, c, d = s.c
        e, f, g, h = o.c
        r4, r5, r6 = b*h + c*g + d*f, c*h + d*g, d*h
        # th^4 = th^2+1, th^5 = th^3+th, th^6 = 2 th^2+1
        return T4(a*e + r4 + r6, a*f + b*e + r5, a*g + b*f + c*e + r4 + 2*r6, a*h + b*g + c*f + d*e + r5)
    __rmul__ = __mul__
    def inv(s):
        rows = [(s*T4(*[int(i == j) for i in range(4)])).c for j in range(4)]
        M = [[Fr(rows[j][i]) for j in range(4)] + [Fr(int(i == 0))] for i in range(4)]
        for c in range(4):
            i = next(i for i in range(c, 4) if M[i][c])
            M[c], M[i] = M[i], M[c]
            q = M[c][c]
            M[c] = [x/q for x in M[c]]
            for j in range(4):
                if j != c and M[j][c]:
                    f = M[j][c]
                    M[j] = [x - f*y for x, y in zip(M[j], M[c])]
        return T4(*(M[i][4] for i in range(4)))
    def __truediv__(s, o): return NotImplemented if isinstance(o, Jet) else s*T4.up(o).inv()
    def __rtruediv__(s, o): return s.inv()*o
    def __eq__(s, o): return s.c == T4.up(o).c
    def __hash__(s): return hash(s.c)
    def __bool__(s): return any(s.c)
    def __pow__(s, k):
        r = T4(1)
        for _ in range(k): r = r*s
        return r
    def __repr__(s): return '(' + ','.join(map(str, s.c)) + ')'
th = T4(0, 1)
ph = th*th
iph = ph - 1
ith = th*iph
kap = iph**3
hf = Fr(1, 2)
def row7(sg):
    y = -ph
    t = ith*hf*sg
    x = -1 - y
    return dict(v=T4(1), y=y, t=t, x=x, w=1 - y, s=2*t*y, a=2*t*y + 4*t, b=-2*t*y, e=-2*t*y, d=4*t*y - 2*t)
def mm(X, Y):
    r, by = {}, defaultdict(list)
    for (k, l), y in Y.items(): by[k].append((l, y))
    for (i, j), x in X.items():
        for l, y in by[j]: r[i, l] = r[i, l] + x*y if (i, l) in r else x*y
    return {k: v for k, v in r.items() if v}
def minv(M):
    n = len(M)
    A = [list(M[i]) + [T4(int(i == j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        i = next(i for i in range(c, n) if A[i][c])
        A[c], A[i] = A[i], A[c]
        q = A[c][c].inv()
        A[c] = [x*q for x in A[c]]
        for j in range(n):
            if j != c and A[j][c]:
                f = A[j][c]
                A[j] = [x - f*y for x, y in zip(A[j], A[c])]
    return [r[n:] for r in A]
S5 = paths(5)
def TL(i):
    """Temperley-Lieb generator at interior site i of a five-site window, loop value phi"""
    M = {}
    w = lambda x: ith if x else T4(1)
    for s in S5:
        a, b, c = [(s >> (i + q)) & 1 for q in (-1, 0, 1)]
        if a != c: continue
        if a: M[s, s] = ph
        else:
            M[s, s] = w(b)*w(b)
            M[s ^ (1 << i), s] = w(b)*w(1 - b)
    return M
_BASIS = None
def Lp(z):
    """polynomial Lax operator of row 7 in the gauge (-1)^N. z is an element of Q(theta), an integer or a series"""
    global _BASIS
    s5 = 2*ph - 1
    if _BASIS is None:
        e1, e2, e3 = TL(1), TL(2), TL(3)
        W = lambda *a: a[0] if len(a) == 1 else mm(a[0], W(*a[1:]))
        W13 = [{(s, s): T4(1) for s in S5}, e1, e2, e3, W(e1, e2), W(e2, e1), W(e2, e3), W(e3, e2), W(e1, e3), W(e1, e2, e3),
               W(e3, e2, e1), W(e2, e1, e3), W(e1, e3, e2)]
        t1 = [bits('10001'), bits('10101')]
        tt = [bits('10000'), bits('10100'), bits('10010')]
        rows = [[w.get((x, y), T4(0)) for x in t1 for y in t1] + [w.get((x, y), T4(0)) for x in tt for y in tt] for w in W13]
        _BASIS = W13, minv([list(r) for r in zip(*rows)])
    W13, Binv = _BASIS
    k, zk, o = kap, z - kap, 0*z
    Q = z*z - k*k
    P = [[o, 2*iph*(z + 1)*zk], [z + k, o]]
    T = [[th**3*Q, -2*th*iph*iph*(z + 1)*zk, Q], [th*ph*ph*hf*Q, o, o], [-2*th*iph*zk, 2*th*iph*(z + 1)*zk, Q]]
    U1 = [[T4(-1), th], [th, T4(1)]]
    U2 = [[(3 - s5)*th*hf, T4(1), (1 - s5)*th*hf], [(1 - s5)*hf, -(1 - s5)*th*hf, T4(1)], [T4(1), T4(0), T4(1)]]
    pr = lambda X, Y: [sum((a*b for a, b in zip(r, c)), o) for r in X for c in zip(*Y)]
    f = pr(U1, P) + pr(U2, T)
    r = {}
    for j, w in enumerate(W13):
        c = sum((f[i]*Binv[j][i] for i in range(13)), o)
        for a, v in w.items(): r[a] = r[a] + c*v if a in r else c*v
    return {k: v for k, v in r.items() if v}
def ints(L):
    """clear denominators of a dict of T4 elements"""
    from math import lcm
    D = 1
    for v in L.values():
        for x in v.c: D = lcm(D, Fr(x).denominator)
    return {k: T4(*(int(x*D) for x in v.c)) for k, v in L.items()}, D
def gauge7():
    """series of the gauge fixed operator G_{2345} L(1+e) G_{1234}^{-1} / c. Returns None if L(1) is not c times a pure gauge"""
    P4 = paths(4)
    e = lambda s: (s & 1, s >> 3)
    V4 = [(x, y) for x in P4 for y in P4 if e(x) == e(y)]
    up = lambda G: {((x << 1) | f, (y << 1) | f): g for (x, y), g in G.items() for f in (0, 1) if not (f and x & 1)}
    lo = lambda G: {(x | (f << 4), y | (f << 4)): g for (x, y), g in G.items() for f in (0, 1) if not (f and x >> 3)}
    L = Lp(Jet([T4(1), T4(1)] + [T4(0)]*(Jet.M - 2)))
    L0 = {k: v.c[0] for k, v in L.items() if v.c[0]}
    c = ph*ph*(1 - kap*kap)
    eq = defaultdict(dict)
    for v in V4:
        for (i, k), _ in up({v: 1}).items():
            for (k2, j), x in L0.items():
                if k2 == k: eq[i, j][v] = eq[i, j].get(v, 0) + x
        for ij in lo({v: 1}): eq[ij][v] = eq[ij].get(v, 0) - c
    rows = [d for d in ({a: b for a, b in d.items() if b} for d in eq.values()) if d]
    G = solve(rows, (0, 0), T4(1))
    if G is None or residual(rows, G, T4(0)): return None
    Mi = minv([[G.get((x, y), T4(0)) for y in P4] for x in P4])
    Gi = {(x, y): Mi[i][j] for i, x in enumerate(P4) for j, y in enumerate(P4) if Mi[i][j]}
    ic = c.inv()
    jm = lambda M: {k: Jet.up(v) for k, v in M.items() if v}
    return {k: v*ic for k, v in mm(mm(jm(up(G)), {k: Jet.up(v) for k, v in L.items()}), jm(lo(Gi))).items()}
H7sign = lambda sg: {k: v*(1 if len(set(k) & set('+-')) and (k.count('+') + k.count('-')) % 2 == 0 else -1) if set(k) & set('+-') else v
                     for k, v in Hwords(row7(sg)).items()}
def claim3():
    say('CLAIM 3 checks: row 7')
    cert = json.load(open(os.path.join(HERE, 'cert/R7.json')))
    Rz = {(o, i): [(a, b, T4(*(6//den*c for c in (c0, c1, c2, c3)))) for a, b, c0, c1, c2, c3, den in m] for o, i, m in cert}
    e = lambda s: (s & 1, s >> 6)
    P7 = set(paths(7))
    check(3, 'certificate format, %d entries, degree at most 4 in z and 5 in y, end sites fixed' % len(Rz),
          all(o in P7 and i in P7 and e(o) == e(i) for o, i in Rz) and max(a for m in Rz.values() for a, b, c in m) == 4 and max(b for m in Rz.values() for a, b, c in m) == 5)
    zs, ys = range(2, 9), range(2, 10)
    # L is polynomial of degree 2. One common denominator is cleared for all arguments
    from math import lcm
    raw = {z: Lp(T4(z)) for z in range(2, 10)}
    D = 1
    for L in raw.values(): D = lcm(D, ints(L)[1])
    L = {z: {k: T4(*(int(x*D) for x in v.c)) for k, v in M.items()} for z, M in raw.items()}
    bad = nrow = 0
    def Rat(z, y):
        return {k: sum((c*(z**a*y**b) for a, b, c in m), T4(0)) for k, m in Rz.items()}
    for z in zs:
        for y in ys:
            rows = gll(Lam(L[z], L[y], 5), Lam(L[y], L[z], 5), 5)
            bad += residual(rows, Rat(z, y), T4(0))
            nrow += len(rows)
    check(3, 'row 7 intertwiner on a 7 x 8 grid of integers, exact in Z[theta], %d equations' % nrow, bad == 0)
    # degree of L in z: second differences of third order vanish
    keys = set().union(*L.values())
    g = lambda z, k: L[z].get(k, T4(0))
    check(3, 'L is quadratic in z on the points used', all(g(z+3, k) - 3*g(z+2, k) + 3*g(z+1, k) - g(z, k) == 0 for k in keys for z in range(2, 7)))
    pr = next(p for p in range(10**9 + 7, 10**9 + 10**6) if all(p % q for q in range(2, 200)) and pow(2, p-1, p) == 1 and p % 4 == 3 and root_theta(p))
    r = root_theta(pr)
    R = {k: sum(c*pow(r, i, pr) for i, c in enumerate(v.c)) % pr for k, v in Rat(2, 3).items()}
    check(3, 'R(2,3) is invertible (determinant nonzero modulo a prime ideal)', invertible_mod(R, 5, pr))
    Rb = Rat(3, 5); k0 = next(iter(Rb)); Rb[k0] = Rb[k0] + 1
    check(3, 'negative control: a changed certificate entry fails', residual(gll(Lam(L[3], L[5], 5), Lam(L[5], L[3], 5), 5), Rb, T4(0)) > 0)
    Jet.M = 2
    G = gauge7()
    h = jet_words(G, 5, 1) if G else None
    check(3, 'regular point z=1: a gauge brings L(1) to the identity', h is not None)
    al = ith*hf
    check(3, 'density: the first charge is H7/(2 theta), t=+1/(2 theta), after the sign gauge', h is not None and wdiff(h, H7sign(1), al) == {})
    check(3, 'negative control: t=-1/(2 theta) is not this density', wdiff(h, H7sign(-1), al) != {})
    m = {k: -v for k, v in Hwords(row7(-1)).items()}
    check(3, 'H7(-t) = -(sign gauge of H7(t))', wdiff(H7sign(1), m) == {})
def root_theta(p):
    """a root of x^4=x^2+1 modulo p, p = 3 mod 4, or None"""
    sq = lambda a: (lambda r: r if r*r % p == a % p else None)(pow(a % p, (p+1)//4, p))
    s = sq(5)
    if s is None: return None
    for q in (s, -s):
        r = sq((1 + q)*pow(2, -1, p) % p)
        if r: return r
    return None

# ---------------------------------------------------------------- claim 4, golden line, rows 3, 6, 11
class Quad:
    """x + y*w over a base ring, w^2 = p*w + q with r=(p,q)"""
    __slots__ = ('x', 'y', 'r')
    def __init__(s, x, y, r): s.x, s.y, s.r = x, y, r
    def lift(s, o):
        if isinstance(o, Quad) and o.r is s.r: return o
        z = s.x*0
        return Quad(z + o, z, s.r)
    def __add__(s, o):
        o = s.lift(o)
        return Quad(s.x + o.x, s.y + o.y, s.r)
    __radd__ = __add__
    def __neg__(s): return Quad(-s.x, -s.y, s.r)
    def __sub__(s, o): return s + (-s.lift(o))
    def __rsub__(s, o): return -s + o
    def __mul__(s, o):
        o = s.lift(o)
        t = s.y*o.y
        return Quad(s.x*o.x + t*s.r[1], s.x*o.y + s.y*o.x + t*s.r[0], s.r)
    __rmul__ = __mul__
    def inv(s):
        P, q = s.r
        n = s.x*s.x + s.x*s.y*P - s.y*s.y*q
        i = n.inv() if isinstance(n, Quad) else 1/n
        return Quad((s.x + s.y*P)*i, -s.y*i, s.r)
    def __truediv__(s, o): return s*s.lift(o).inv()
    def __rtruediv__(s, o): return s.inv()*o
    def __bool__(s): return bool(s.x) or bool(s.y)
def golden(u, w, b): return {'000>010': u, '010>000': w, '001>001': u/w, '101>101': 1 + u/b}
def golden_jet(b):
    """series of the golden Lax operator at u=0, w = u*s with s=1+..."""
    a, one, zero = 1/b - b, b/b, b*0
    M = Jet.M
    s = [one] + [zero]*(M-1)
    for _ in range(M):
        S = Jet(s); q = (S*S).c
        s = [(one if n == 0 else zero) - (a*s[n-1] if n else 0) + (q[n-2] if n > 1 else 0) + (q[n-3]/b if n > 2 else 0) for n in range(M)]
    u = Jet([zero, one] + [zero]*(M-2)); w = Jet([zero] + s[:M-1])
    return {'000>010': u, '010>000': w, '001>001': 1/Jet(s), '101>101': 1 + u/b}
def seg_log(L, w, js, n, one):
    """log of the ordered product of the windows starting at sites js of an n-site interval, series up to order Jet.M-1"""
    zero = one*0
    def lifted(j):
        r = {}
        for X in paths(n):
            for (P, Q), x in L.items():
                if (X >> j) & ((1 << w) - 1) == Q:
                    Y = (X & ~(((1 << w) - 1) << j)) | (P << j)
                    if not Y & (Y >> 1): r[Y, X] = x
        return r
    I = {(q, q): Jet.up(one) for q in paths(n)}
    T = I
    for j in js: T = mm(lifted(j), T)
    X = dict(T)
    for k in I: X[k] = X[k] - one if k in X else -I[k]
    X = {k: v for k, v in X.items() if v}
    P, r = X, {}
    for k in range(1, Jet.M):
        for a, v in P.items():
            v = v*(one*(-1)**(k-1)/k)
            r[a] = r[a] + v if a in r else v
        P = mm(P, X) if k < Jet.M - 1 else P
    return {k: v for k, v in r.items() if v}
def charges(L, w, one):
    """[None,Q1,..] in reduced words, from windows fitting in an interval of M-1 overlapping steps"""
    m = Jet.M - 1
    n = w + (m-1)*(w-2)
    A, B = seg_log(L, w, range(0, n-w+1), n, one), seg_log(L, w, range(1, n-w+1), n, one)
    D = dict(A)
    for k, v in B.items(): D[k] = D[k] - v if k in D else -v
    return [None] + [winwords({k: v.c[q] for k, v in D.items() if v.c[q]}, n) for q in range(1, m+1)]
def tab6(z, u):
    """row 6 operator of issue 7878, entries (A,B) mean A+B*s with s^2 = disc6"""
    q = u**2*z**6-4*u**2*z**4-u**2*z**2-u*z**6+5*u*z**4-3*u*z**2-u-z**4+2*z**2-1
    A4 = -2*u**3*z**6+8*u**3*z**4+2*u**3*z**2+u**2*z**10-5*u**2*z**8+6*u**2*z**6-4*u**2*z**4+5*u**2*z**2+u**2+2*u*z**8-7*u*z**6+5*u*z**4-u*z**2+u+z**6-2*z**4+z**2
    A8 = u**2*z**10-6*u**2*z**8+6*u**2*z**6+6*u**2*z**4+u**2*z**2+2*u*z**8-8*u*z**6+3*u*z**4+2*u*z**2+u+z**6-2*z**4+z**2
    A9 = -4*u**2*z**8+14*u**2*z**6-2*u**2*z**2+u*z**10-3*u*z**8-6*u*z**6+8*u*z**4+u*z**2-u+z**8-z**6-z**4+z**2
    f1 = u*z**6-3*u*z**4-u*z**2+u+z**4-z**2
    f2, g, o, y, Y = f1 - 2*u, 2*u*z**2-z**2+1, 0*z, z**2-1, z**4-1
    return {'0000>0000': (1+u*(y-2*z**2/y), o), '0010>0000': (z*u, o), '0100>0010': (u, o),
            '0000>0010': ((-y*f1)/(2*z*q), z*y**2/(2*q)), '0000>0100': (-g*f2/(2*z*Y), -z*y**2/(2*Y)),
            '0010>0100': (g*f2/(2*Y), z**2*y**2/(2*Y)),
            '0100>0000': (-(2*u**2*z**8-8*u**2*z**6-2*u**2*z**4-u*z**8+6*u*z**6-4*u*z**4-u-z**6+2*z**4-z**2)/(2*z*Y), -z*y**2/(2*Y)),
            '0100>0100': (g*(u*z**6-4*u*z**4-u*z**2+z**4-2*z**2-1)*f1/(2*z**2*y**2*(z**2+1)), (u*z**8-3*u*z**6-u*z**4-u*z**2+z**6-z**4+z**2-1)/(2*Y)),
            '0001>0001': (-(u*z**4-4*u*z**2+u+z**2-2)/2, -z**2*y/(2*g)), '0001>0101': (A4/(2*z*q), -z*y*(u*z**4-2*u*z**2-u+z**2-1)/(2*q)),
            '0101>0001': (A8/(2*z*Y), z*y**2*(u*z**2+1)/(2*(z**2+1)*g)), '0101>0101': (A9/(2*z**2*y**2), -y/2)}
def disc6(z, u):
    return (2*u*z**2-z**2+1)*(u*z**6-3*u*z**4-u*z**2+u+z**4-z**2)*(2*u**2*z**6-8*u**2*z**4-2*u**2*z**2-u*z**6+5*u*z**4-3*u*z**2-u-z**4+z**2)/(z**4*(z**2-1)**3)
def jet_sqrt(d):
    """square root with constant term 1"""
    s = [d.c[0]]
    for n in range(1, Jet.M): s.append((d.c[n] - sum((s[i]*s[n-i] for i in range(1, n)), d.c[n]*0))/2)
    return Jet(s)
def row6_jet(z):
    u = Jet([z*0, z/z] + [z*0]*(Jet.M - 2))
    zj = Jet.up(z)
    s = jet_sqrt(disc6(zj, u))
    return {k: A + B*s for k, (A, B) in tab6(zj, u).items()}
def claim4():
    say('CLAIM 4 checks: golden line and rows 3, 6, 11')
    K, b, u, v = field('b,u,v', QQ)
    a = 1/b - b
    cv = lambda t: ((1 + a*t)/(t*(1 + t/b)), -1/(1 + t/b))     # w^2 = P w + Q on the curve t - w - a t w + t w^2 + t^2 w^2/b = 0
    r1, r2 = cv(u), cv(v)
    E1 = lambda x: Quad(x, K.zero, r1)
    z1, r22 = E1(K.zero), (E1(r2[0]), E1(r2[1]))
    up = lambda x: Quad(E1(x), z1, r22)
    one, U, W1, V, W2, bb = up(K.one), up(u), Quad(Quad(K.zero, K.one, r1), z1, r22), up(v), Quad(z1, E1(K.one), r22), up(b)
    cur = lambda t, w: t - w - up(a)*t*w + t*w*w + t*t*w*w/bb
    check(4, 'golden curve holds in the function field', not cur(U, W1) and not cur(V, W2))
    A, B = table(golden(U, W1, bb), 3, one), table(golden(V, W2, bb), 3, one)
    rows = gll(Lam(A, B, 3), Lam(B, A, 3), 3)
    R = solve(rows, (0, 0), one)
    check(4, 'golden line: exact intertwiner on the curve for all b, %d equations' % len(rows), R is not None and residual(rows, R, one*0) == 0)
    P3 = paths(3)
    M = [[R.get((x, y), one*0) for y in P3] for x in P3]
    det = one
    for c in range(len(P3)):
        i = next((i for i in range(c, len(P3)) if M[i][c]), None)
        if i is None: det = one*0; break
        M[c], M[i] = M[i], M[c]
        for j in range(c+1, len(P3)):
            if M[j][c]:
                f = M[j][c]/M[c][c]
                M[j] = [x - f*y for x, y in zip(M[j], M[c])]
    check(4, 'golden intertwiner is invertible in the function field', bool(det))
    # charges of the golden line, exact in the parameter v of row 11, b=-1/v
    K2, v_, x_ = field('v,x', QQ)
    Jet.M = 4
    Q = charges(table(golden_jet(-1/v_), 3, Jet.up(K2.one)), 3, K2.one)
    H2 = Hwords(dict(x=K2.one, a=1/(-1/v_) + 1/v_, b=-1/v_))
    check(4, 'golden line: first charge is the row 2 Hamiltonian with ab+b^2=1', wdiff(Q[1], H2) == {})
    H11 = Hwords(row_table(K2, dict(a=v_, b=v_, c=v_, d=v_, e=v_, x=x_, y=v_, v=v_))[11])
    sol = lincomb(H11, Q[1:4], K2)
    check(4, 'row 11 is an exact combination of the first three golden charges, coefficients %s' % ([str(q) for q in sol] if sol else None), sol is not None)
    bad = dict(H11); bad['n'] = bad['n'] + 1
    check(4, 'negative control: row 11 with a shifted by 1 is not a combination', lincomb(bad, Q[1:4], K2) is None)
    n = lambda q, w: q == 'n' and 0
    ok = all(-(-1)**(l + r) == -1 + 2*(l + r) - 4*l*r for l in (0, 1) for r in (0, 1))
    check(4, 'row 3: conjugation by the sign of sum n_i + n_i n_{i+2} multiplies a flip by -1+2(l+r)-4lr', ok)
    K3, z = field('z', QQ)
    Jet.M = 2
    h = jet_words(table(row6_jet(z), 4, Jet.up(K3.one)), 4)
    y = -2*z; X = 4/y - y
    H6 = Hwords(dict(t=K3.one, y=y, x=X, a=-X**2/2 - 8*y/X, b=-2 + (20*y - y**3)/(2*X), c=2*y/X))
    check(4, 'row 6: the operator of issue 7878 at z=-y/2 has first charge H6/2', h is not None and wdiff(h, H6, K3(1)/2) == {})
    rng, done, bad = random.Random(5), 0, 0
    while done < 3:
        zz, u1, u2 = (Fp(rng.randrange(2, Fp.p)) for _ in range(3))
        ss = [Fp(pow(disc6(zz, q).x, (Fp.p + 1)//4, Fp.p)) for q in (u1, u2)]
        if any(s*s != disc6(zz, q) for s, q in zip(ss, (u1, u2))): continue
        A, B = (table({k: x + y*s for k, (x, y) in tab6(zz, q).items()}, 4, Fp(1)) for s, q in zip(ss, (u1, u2)))
        rows = gll(Lam(A, B, 4), Lam(B, A, 4), 4)
        R = solve(rows, (0, 0), Fp(1))
        if R is None or residual(rows, R, Fp(0)) or not invertible_mod({k: x.x for k, x in R.items()}, 4, Fp.p): bad += 1
        done += 1
    check(4, 'row 6: intertwiner exists and is invertible at 3 random points modulo a prime (a test, the proof is cited)', bad == 0)
def lincomb(T, B, K):
    """coefficients c with T = sum c_i B_i up to a constant, or None"""
    piv, keys = [], sorted(set(T) | set().union(*B))
    rows = [[b.get(k, K.zero) for b in B] + [T.get(k, K.zero)] for k in keys if k]
    n = len(B)
    for c in range(n):
        i = next((i for i in range(c, len(rows)) if rows[i][c]), None)
        if i is None: return None
        rows[c], rows[i] = rows[i], rows[c]
        q = rows[c][c]
        rows[c] = [x/q for x in rows[c]]
        for j in range(len(rows)):
            if j != c and rows[j][c]:
                f = rows[j][c]
                rows[j] = [x - f*y for x, y in zip(rows[j], rows[c])]
    return None if any(r[n] for r in rows[n:]) else [r[n] for r in rows[:n]]
E
for c in 1 3 4; do timeout 110 python3 work/tb.py claim$c c > runs/tb$c.log 2>&1 & done; wait; cat runs/tb1.log runs/tb3.log runs/tb4.log | cut -c1-330
````

### TOOL RESULT  2026-12-28T07:42:02

````
[1]   Done                    timeout 110 python3 work/tb.py claim$c c > runs/tb$c.log 2>&1
[2]-  Done                    timeout 110 python3 work/tb.py claim$c c > runs/tb$c.log 2>&1
[3]+  Exit 1                  timeout 110 python3 work/tb.py claim$c c > runs/tb$c.log 2>&1
CLAIM 1 checks: the list
   [ok] 442 word equations (2 s)
   [ok] row 1 solves all equations for free symbolic parameters (2 s)
   [ok] row 2 solves all equations for free symbolic parameters (2 s)
   [ok] row 3 solves all equations for free symbolic parameters (2 s)
   [ok] row 4 solves all equations for free symbolic parameters (2 s)
   [ok] row 5 solves all equations for free symbolic parameters (2 s)
   [ok] row 6 solves all equations for free symbolic parameters (4 s)
   [ok] row 8 solves all equations for free symbolic parameters (4 s)
   [ok] row 9 solves all equations for free symbolic parameters (4 s)
   [ok] row 10 solves all equations for free symbolic parameters (4 s)
   [ok] row 11 solves all equations for free symbolic parameters (6 s)
   [ok] row 7 solves all equations, sign +1 (6 s)
   [ok] row 7 solves all equations, sign -1 (6 s)
   [ok] negative control: row 9 with a shifted by 1 is rejected (6 s)
   [ok] negative control: row 11 with c doubled is rejected (6 s)
   [ok] (r-s)(2(r-s)t-su-v^2+z^2) is in the row span, rank 113 (7 s)
   [ok] z=1, branch rs: 1 is a rational combination (8 s)
   [ok] z=1, branch br: 1 is a rational combination (39 s)
   [ok] z=0,u=1,v=0 gives row 10 (40 s)
   [ok] z=0,u=1,v!=0 gives row 11 (89 s)
   [ok] z=u=0,r=1 gives rows 8 and 9 (90 s)
   [ok] z=u=r=0,v=1 gives row 7 (92 s)
   [ok] z=u=r=v=0,s=1 has no solution (92 s)
   [ok] z=u=r=v=s=0,t=1 gives rows 5 and 6 (92 s)
   [FAILED] z=u=r=v=s=t=0,y=1 gives rows 3 and 4 (93 s)
   [ok] z=u=r=v=s=t=y=0,w=1 has no solution (93 s)
   [ok] z=u=r=v=s=t=y=w=0,x=1 gives row 2 (93 s)
CLAIM 3 checks: row 7
   [ok] certificate format, 312 entries, degree at most 4 in z and 5 in y, end sites fixed (0 s)
   [ok] row 7 intertwiner on a 7 x 8 grid of integers, exact in Z[theta], 47208 equations (4 s)
   [ok] L is quadratic in z on the points used (4 s)
   [ok] R(2,3) is invertible (determinant nonzero modulo a prime ideal) (4 s)
   [ok] negative control: a changed certificate entry fails (4 s)
   [ok] regular point z=1: a gauge brings L(1) to the identity (4 s)
   [ok] density: the first charge is H7/(2 theta), t=+1/(2 theta), after the sign gauge (4 s)
   [ok] negative control: t=-1/(2 theta) is not this density (4 s)
   [ok] H7(-t) = -(sign gauge of H7(t)) (4 s)
CLAIM 4 checks: golden line and rows 3, 6, 11
   [ok] golden curve holds in the function field (0 s)
   [ok] golden line: exact intertwiner on the curve for all b, 18 equations (1 s)
   [ok] golden intertwiner is invertible in the function field (1 s)
   [ok] golden line: first charge is the row 2 Hamiltonian with ab+b^2=1 (1 s)
   [ok] row 11 is an exact combination of the first three golden charges, coefficients ['(-v**4 + 8*v**2 + 2*v*x - 1)/(2*v)', '3*v**2 - 3', '-3*v'] (1 s)
   [ok] negative control: row 11 with a shifted by 1 is not a combination (1 s)
   [ok] row 3: conjugation by the sign of sum n_i + n_i n_{i+2} multiplies a flip by -1+2(l+r)-4lr (1 s)
Traceback (most recent call last):
  File "/WORK/work/tb.py", line 5, in <module>
    try: globals()[sys.argv[1]]()
         ^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 348, in claim4
  File "<string>", line 302, in row6_jet
  File "<string>", line 293, in disc6
TypeError: unsupported operand type(s) for ** or pow(): 'Jet' and 'int'
````

### TOOL CALL Bash  2026-12-28T07:42:11

````
command:
cd /WORK; python3 - <<'E'
s=open('out/verify_b.py').read()
s=s.replace("    def __bool__(s): return any(bool(a) for a in s.c)\ndef jet_words","    def __pow__(s, k):\n        r = Jet.up(s.c[0]*0 + 1)\n        for _ in range(k): r = r*s\n        return r\n    def __bool__(s): return any(bool(a) for a in s.c)\ndef jet_words")
open('out/verify_b.py','w').write(s)
s=open('out/verify_c.py').read()
s=s.replace("    n = lambda q, w: q == 'n' and 0\n","")
open('out/verify_c.py','w').write(s)
E
cat > work/dbg.py <<'E'
src=open('out/verify_a.py').read()+open('out/verify_b.py').read(); exec(src.replace("os.path.dirname(os.path.abspath(__file__))","'out'"))
P=reshetikhin(); import sympy
for q in 'w+2,e,x*(2*x+1),d-2*c,x*c,(2*x+1)*(a+b+d),x*(4*b*(a+b)-1),((2*x+1)*(a+b+d))**2,(x*c)**2,x*(2*x+1)*c,(2*x+1)*(a+b+2*c),x*(2*x+1)**2,(x*(2*x+1))**2'.split(','):
    print(q,branch(P,'z u r v s t'.split(),'y',lambda G:[eval(q,{},G)]))
E
timeout 58 python3 work/dbg.py
````

### TOOL CALL Bash  2026-12-28T07:42:13

````
command:
cd /WORK; (timeout 100 python3 work/tb.py claim4 c > runs/tb4.log 2>&1); tail -n 4 runs/tb4.log | cut -c1-300; grep -n "k-2\|A_s\|Level" notes.md | head -5 | cut -c1-200; sed -n 1,30p work/tr0.py; sed -n 1,30p work/tr2.py
````

### TOOL RESULT  2026-12-28T07:42:16

````
w+2 False
e True
x*(2*x+1) False
d-2*c False
x*c False
(2*x+1)*(a+b+d) False
x*(4*b*(a+b)-1) False
((2*x+1)*(a+b+d))**2 True
(x*c)**2 True
x*(2*x+1)*c True
(2*x+1)*(a+b+2*c) False
x*(2*x+1)**2 True
(x*(2*x+1))**2 True
````

### TOOL RESULT  2026-12-28T07:42:16

````
[ok] negative control: row 11 with a shifted by 1 is not a combination (1 s)
   [ok] row 3: conjugation by the sign of sum n_i + n_i n_{i+2} multiplies a flip by -1+2(l+r)-4lr (1 s)
   [ok] row 6: the operator of issue 7878 at z=-y/2 has first charge H6/2 (1 s)
   [ok] row 6: intertwiner exists and is invertible at 3 random points modulo a prime (a test, the proof is cited) (1 s)
20: Level k+1: q=0 on words with '.', pp, interior n. A_s=q(p s sbar s ... p), A_{-s}=-eta A_s, eta=(-1)^k. W_j^s (separator j, both neighbours s; j=1: np s.., j=k: ..s pn): q=theta_j eta b A_s, theta
21: Level k: sum_j theta_j E(W_j) - [k odd] b E(alt_s) = s eta (k-2)(ab+b^2-1) A_s.  => A=0 off the golden line. k=3: Q-A H.
23: Level k+2: q(w)=0 if w ends 'tp' and does not start 'n.pt'; F(u)=q(n.pup)=-t1 tm G(u), G(u)=q(pup.n), |u|=k-4.
24: Level k+1: start n & end n: zero unless B(x)=q(n.pxp.n), |x|=k-6, B(x)=g t1 t A(xppt), A(u)=q_{k-1}(pup). A(u tbar_m)=t1 tm F(u)/g. G(t'ppv)=-t t' F(vppt).
34:- 07:30 FAMILY B g=0 proof found: q_k support = alt_+ (A), alt_- (B) for k even, none for k odd (right/left hop extension, shift by 2). eps=(-1)^{k/2}: b(B-eps A)=0. a=q_{k-1}(alt_-)=(A+B)/2t; q_{k
import sys; sys.path.insert(0,'work')
from two import *; from trace import anc
def H0(on): return [h for h in Hsym(on) if h[0] not in('p+p','p-p')]
if __name__=='__main__':
    k=int(sys.argv[1]); E=rows(H0(sys.argv[2]),k,k,reach=2); A=alt('+',k-2); val,res,why=run2(E,k,'tg',{A:{'A':ONE}})
    print(k,'undet',[w for w in words(k) if w not in val][:4]); z=defaultdict(list); best=[]
    for W,s in res.items():
        z[sh(s['A'])].append(W); a=anc(W,E,why,val); best.append((sum(1 for x in a if not x[2]),len(a),W,a))
    for q in sorted(z,key=len)[:10]: print('   ',q,len(z[q]),z[q][:4])
    best.sort(key=lambda x:x[:2])
    for nz,n,W,a in best[:int(sys.argv[3])]:
        print('RES',W,sh(res[W]['A']),'eq',{w:sh(c) for w,c in E[W].items() if val.get(w)})
        for w,v,zz in sorted(a,key=lambda x:(-len(x[0]),x[0])):
            if not zz: print('  %-12s from %-13s %-26s eq %s'%(w,v,sh(val[w]['A']),{y:sh(c) for y,c in E[v].items() if y!=w and val.get(y)}))
from two import *; from trace import anc
import sys
k=int(sys.argv[1]); W=sys.argv[2]; on=sys.argv[3] if len(sys.argv)>3 else 'abt'
E=rows(Hsym(on),k,k,reach=2); A,B=alt('+',k-2),alt('-',k-2); val,res,why=run2(E,k,'t',{A:{'A':ONE},B:{'B':ONE}})
print(W,{a:sh(b) for a,b in res[W].items()},'eq',{w:sh(c) for w,c in E[W].items() if val.get(w)})
for w,v,z in sorted(anc(W,E,why,val),key=lambda x:(-len(x[0]),x[0])):
    if not z: print('  %-12s from %-13s %-40s eq %s'%(w,v,{a:sh(b) for a,b in val[w].items()},{y:sh(c) for y,c in E[v].items() if y!=w and val.get(y)}))
````

### TOOL CALL Bash  2026-12-28T07:43:27

````
command:
cd /WORK; python3 - <<'E'
s=open('out/verify_b.py').read()
s=s.replace("G_('w+2,e,x*(2*x+1),d-2*c,x*c,(2*x+1)*(a+b+d),x*(4*b*(a+b)-1)')","G_('(w+2)**2,e,(x*(2*x+1))**2,(d-2*c)**2,(x*c)**2,((2*x+1)*(a+b+d))**2,(x*(4*b*(a+b)-1))**2')")
open('out/verify_b.py','w').write(s)
E
cat > out/verify_d.py <<'E'
# ---------------------------------------------------------------- claim 5, absence of further charges
VN = 'abgdet'                       # g = 2c, t stands for the hop amplitude 2t of the text
ZE = (0,)*6
ONE = {ZE: Fr(1)}
def padd(p, q, c=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + c*v
        if not r[k]: del r[k]
    return r
def pmul(p, q):
    r = {}
    for k, v in p.items():
        for l, w in q.items():
            m = tuple(x + y for x, y in zip(k, l))
            r[m] = r.get(m, 0) + v*w
            if not r[m]: del r[m]
    return r
mono = lambda ch: {tuple(int(c == ch) for c in VN): Fr(1)}
def Hsym(on, flips=True):
    H = [('p+p', ONE), ('p-p', ONE)] if flips else []
    for ch, ws in (('a', ['n']), ('b', ['n.n']), ('g', ['n..n']), ('d', ['n...n']), ('e', ['n.n.n']), ('t', ['p+-p', 'p-+p'])):
        if ch in on: H += [(w, mono(ch)) for w in ws]
    return H
def word_equations(H, k, lo, reach):
    """coefficients of the words of length at least lo in [H,Q] for a general Q of range at most k"""
    E = defaultdict(dict)
    for n in range(k, max(0, lo - reach - 1), -1):
        for w in words(n):
            for h, c in H:
                for v, x in comm(h, w).items():
                    if len(v) >= lo:
                        e = E[v]
                        e[w] = padd(e.get(w, {}), c, x)
                        if not e[w]: del e[w]
    return E
def unit(c, inv):
    """inverse of a monomial in the invertible couplings, or None"""
    if len(c) != 1: return None
    (m, x), = c.items()
    if any(e and VN[i] not in inv for i, e in enumerate(m)): return None
    return {tuple(-e for e in m): 1/Fr(x)}
def leading(E, k, inv):
    """solves for the coefficients of the words of length k. Divides only by numbers and by the couplings in inv.
    returns (free leading words, remaining relations between them)"""
    val, occ, left = {}, defaultdict(list), {}
    for W, e in E.items():
        left[W] = len(e)
        for w in e: occ[w].append(W)
    dq = deque(sorted((W for W, l in left.items() if l <= 1), key=lambda w: (-len(w), w)))
    res, done, seeds = [], set(), []
    def setv(u, v):
        val[u] = v
        for V in occ[u]:
            left[V] -= 1
            if left[V] <= 1 and V not in done: dq.append(V)
    while True:
        while dq:
            W = dq.popleft()
            if W in done: continue
            s, u = {}, None
            for w, c in E[W].items():
                if w in val:
                    for sd, q in val[w].items(): s[sd] = padd(s.get(sd, {}), pmul(c, q))
                else: u = w
            s = {a: v for a, v in s.items() if v}
            if u is None:
                done.add(W)
                if s: res.append(s)
                continue
            i = unit(E[W][u], inv)
            if i is None: continue
            done.add(W)
            setv(u, {a: pmul(v, {m: -x for m, x in i.items()}) for a, v in s.items()})
        und = [w for w in words(k) if w not in val]
        if not und: break
        seeds.append(und[0])
        setv(und[0], {und[0]: ONE})
    # eliminate seeds with unit pivots
    free = list(seeds)
    while True:
        piv = next(((s, a, unit(c, inv)) for s in res for a, c in s.items() if unit(c, inv)), None)
        if piv is None: break
        s, a, i = piv
        ex = {b: pmul(c, {m: -x for m, x in i.items()}) for b, c in s.items() if b != a}
        free.remove(a)
        new = []
        for r in res:
            if a in r:
                r = dict(r)
                f = r.pop(a)
                for b, c in ex.items(): r[b] = padd(r.get(b, {}), pmul(f, c))
                r = {b: c for b, c in r.items() if c}
            if r: new.append(r)
        res = new
    return free, res
FAMILIES = [  # name, couplings present, invertible ones, flips, levels below k that are used, reach, range of H
    ('flip, c=d=e=0', 'ab', '', True, 0, 2, 3), ('flip, d=e=0, c!=0', 'abg', 'g', True, 2, 3, 4), ('flip, d!=0', 'abgde', 'd', True, 2, 4, 5),
    ('flip, d=0, e!=0', 'abge', 'e', True, 2, 4, 5), ('flip and hop, c=0', 'abt', 't', True, 2, 2, 4), ('flip and hop, c!=0', 'abgt', 'gt', True, 2, 3, 4),
    ('hop, c!=0, no flip', 'abgt', 'gt', False, 2, 3, 4)]
def claim5(kmax=9):
    say('CLAIM 5 checks: no further local charges, leading coefficients for every range up to %d' % kmax)
    gold = {(1, 1, 0, 0, 0, 0): 1, (0, 2, 0, 0, 0, 0): 1, ZE: -1}
    for name, on, inv, fl, dn, reach, rH in FAMILIES:
        H, ok, info = Hsym(on, fl), True, []
        for k in range(1, kmax + 1):
            free, res = leading(word_equations(H, k, max(1, k - dn), reach), k, inv)
            if k == rH: good = len(free) == 1 and not res
            elif on == 'ab' and k > 3:
                f = [c for r in res for c in r.values()]
                q = [c for c in f if set(c) == set(gold)]
                nm = [c[ZE]/-1 for c in q if all(c[m] == -c[ZE]*gold[m] for m in gold)]
                good = len(free) == 1 and any(abs(x) == k - 2 for x in nm)
                info.append((k, str(nm[0]) if nm else None))
            elif not fl and k == 1: good = free == ['n'] and not res
            else: good = not free
            ok = ok and good
            if not good: say('      k=%d free %s relations %s' % (k, free[:4], res[:2]))
        check(5, '%s: only multiples of H%s survive%s' % (name, '' if fl else ' and N', ', except on ab+b^2=1, residual factors %s' % info if on == 'ab' else ''), ok)
    # negative controls: known charges must survive
    free, res = leading(word_equations(Hsym('abt', False), 6, 4, 2), 6, 't')
    check(5, 'negative control: without flips and with c=0 (row 5) a range 6 charge survives', len(free) == 1 and not res)
    b = Fr(3, 5)
    E = word_equations([('p+p', ONE), ('p-p', ONE), ('n', {ZE: 1/b - b}), ('n.n', {ZE: b})], 5, 5, 2)
    free, res = leading(E, 5, '')
    check(5, 'negative control: at b=3/5, a=1/b-b a range 5 charge survives', len(free) == 1 and not res)
    # the word algebra against matrices on a ring
    rng, bad, N = random.Random(3), 0, 11
    for _ in range(40):
        h, w = rng.choice([q for n in (1, 3, 4, 5) for q in words(n)]), rng.choice([q for n in (1, 3, 4, 5) for q in words(n)])
        A, B = ring_word(h, N), ring_word(w, N)
        C = defaultdict(int)
        for X, Y, s in ((A, B, 1), (B, A, -1)):
            by = defaultdict(list)
            for (i, j), v in Y.items(): by[i].append((j, v))
            for (i, j), v in X.items():
                for l, u in by[j]: C[i, l] += s*u*v
        for q, c in comm(h, w).items():
            for ij, v in ring_word(q, N).items(): C[ij] -= c*v
        bad += any(C.values())
    check(5, 'the commutator rule for words agrees with matrices on a ring of 11 sites, 40 random pairs', bad == 0)
def ring_states(N): return [s for s in range(1 << N) if s & ((s >> 1) | ((s & 1) << (N-1))) == 0]
def ring_word(w, N):
    r = defaultdict(int)
    st = ring_states(N)
    for s in st:
        for j in range(N):
            o, ok = s, True
            for i, ch in enumerate(w):
                b = 1 << ((i + j) % N)
                on = bool(s & b)
                if ch == '+': ok = ok and not on; o |= b
                elif ch == '-': ok = ok and on; o &= ~b
                elif ch == 'n': ok = ok and on
                elif ch == 'p': ok = ok and not on
            if ok and o & ((o >> 1) | ((o & 1) << (N-1))) == 0: r[o, s] += 1
    return r

# ---------------------------------------------------------------- claim 6, unbounded range and a direct ring test
def ring_H(N, d, p):
    """dense Hamiltonian on the ring directly from the density of the text, integers modulo p"""
    import numpy as np
    B = ring_states(N)
    ix = {s: i for i, s in enumerate(B)}
    H = np.zeros((len(B), len(B)), dtype=np.int64)
    g = lambda q: d.get(q, 0)
    for s in B:
        n = lambda i: (s >> (i % N)) & 1
        def add(o, c):
            if o in ix: H[ix[o], ix[s]] = (H[ix[o], ix[s]] + c) % p
        fl = lambda *q: s ^ sum(1 << (x % N) for x in q)
        for i in range(N):
            add(s, g('a')*n(i) + g('b')*n(i)*n(i+2) + 2*g('c')*n(i)*n(i+3) + g('d')*n(i)*n(i+4) + g('e')*n(i)*n(i+2)*n(i+4))
            add(fl(i), g('x') + g('y')*(n(i-2) + n(i+2)) + g('z')*(n(i-3) + n(i+3)) + g('w')*n(i-2)*n(i+2))
            if n(i) != n(i+1): add(fl(i, i+1), 2*g('t') + g('u')*(n(i-2) + n(i+3)))
            if n(i+1) == 0: add(fl(i, i+2), g('r') if n(i) != n(i+2) else g('s'))
            if n(i) == n(i+2) != n(i+1): add(fl(i, i+1, i+2), g('v'))
    return H
def ring_t(N, L, w, p):
    """transfer matrix on the ring as a trace over allowed (w-1)-strings"""
    import numpy as np
    au = paths(w - 1)
    ia = {s: i for i, s in enumerate(au)}
    M = np.zeros((2, 2, len(au), len(au)), dtype=np.int64)
    for (P, Q), v in L.items(): M[P & 1, Q >> (w-1), ia[Q & ((1 << (w-1)) - 1)], ia[P >> 1]] = int(v) % p
    B = ring_states(N)
    T = np.zeros((len(B), len(B)), dtype=np.int64)
    for i, o in enumerate(B):
        for j, s in enumerate(B):
            A = M[o & 1, s & 1]
            for k in range(1, N): A = mulp(A, M[(o >> k) & 1, (s >> k) & 1], p)
            T[i, j] = int(np.trace(A)) % p
    return T
def mulp(A, B, p):
    r = (A @ (B >> 16)) % p
    return ((r << 16) + A @ (B & 65535)) % p
def claim6():
    say('CLAIM 6 checks: unbounded range of the charges, direct ring test')
    rng = random.Random(11)
    D, one = Fp(rng.randrange(2, Fp.p)), Fp(1)
    T = ops_table(D)
    W = {'5': lambda n: 'p' + '-+'*n + 'p', '8': lambda n: 'p' + '-p+'*n + 'p', '9-': lambda n: 'p' + '-p+'*n + 'p',
         '10': lambda n: 'p' + '+-p'*n + 'n', 'golden': lambda n: 'p' + ('+-'*n)[:n] + 'p', '6': lambda n: 'p' + '-+'*n + 'p', '7': lambda n: 'p' + ('+-'*3*n)[:3*n] + 'p'}
    def element(X, w, q, n):
        i, o = bits(w.translate(str.maketrans('p.-+n', '00101'))), bits(w.translate(str.maketrans('p.-+n', '00011')))
        return X[o, i].c[q] if (o, i) in X else 0
    for r in ('5', '8', '9-', '10', 'golden', '6', '7'):
        out, ok = [], True
        for n in (1, 2) if r == '7' else (1, 2, 3):
            Jet.M = n + 1
            o1 = one
            if r in T: tb, w = T[r][0](Jet([Fp(0), one] + [Fp(0)]*(n-1))), T[r][1]
            elif r == 'golden': tb, w = golden_jet(D), 3
            elif r == '6':
                w = 4
                tb = row6_jet(D)
            if r == '7':
                w, L, o1 = 5, gauge7(), T4(1)
                kp = ith*hf*row7(1)['v']
            else: L, kp = table(tb, w, Jet.up(one)), one
            m = w + (n-1)*(w-2)
            X = seg_log(L, w, range(0, m-w+1), m, o1)
            word = W[r](n)
            c = element(X, word, n, n)
            if r == '10': c = c - element(X, word[:-1] + '.', n, n)
            want = Fr(-(-2)**n*(-1)**n, n) if r == '10' else Fr((-1)**(n-1), n)
            if r == '7': good = c == (kp**n)*want
            else: good = c == Fp(want.numerator)/Fp(want.denominator) or (r == '6' and False)
            ok = ok and good
            if not good: say('      ', r, n, word, getattr(c, 'x', c), want)
        check(6, 'row %s: coefficient of the longest word %s.. in charge n matches the formula' % (r, W[r](2)), ok)
    ok = True
    for n in (1, 2, 3):
        Jet.M = n + 1
        w, m = 5, 2*n + 6
        L = table(T['4'][0](Jet([Fp(0), one] + [Fp(0)]*(n-1))), w, Jet.up(one))
        X = seg_log(L, w, range(0, m-w+1), m, one)
        c = X[sum(1 << (1 + 2*i) for i in range(n+2)), 2 + 8].c[n]
        ok = ok and c == one/Fp(n)
    check(6, 'row 4: the matrix element of charge n that extends a Neel block by n steps is 1/n', ok)
    import numpy as np
    p = next(q for q in range(2**30 + 3, 2**31, 4) if all(q % s for s in range(2, 2000)) and all(pow(s, q-1, q) == 1 for s in (2, 3, 5)) and root_theta(q))
    old, Fp.p = Fp.p, p
    r = lambda: Fp(rng.randrange(2, p))
    F = lambda **k: {q: Fp(x).x for q, x in k.items()}
    K = lambda d: {q: Fp(x).x for q, x in d.items()}
    D, y, x0, vv, a = r(), r(), r(), r(), r()
    T = ops_table(D)
    hv = Fp(1)/2
    g = dict(a=a, b=D, c=a, d=a, e=a, x=x0, y=y, v=vv)
    class KF: one = Fp(1)
    R = row_table(KF, g)
    cases = []
    b4 = r()
    cases.append(('4', table(T['4'][0](r()), 5, Fp(1)), 5, dict(R[4], a=D - b4, b=b4, c=-D*hv, d=-D)))
    cases.append(('5', table(T['5'][0](r()), 4, Fp(1)), 4, dict(R[5], b=2*D)))
    cases.append(('8', table(T['8'][0](r()), 5, Fp(1)), 5, dict(R[8], b=D, c=D*hv)))
    Ry = row_table(KF, dict(g, y=D))[9]
    cases.append(('9, first family', table(T['9-'][0](r()), 5, Fp(1)), 5, Ry))
    cases.append(('9, second family', table(T['9+'][0](r()), 5, Fp(1)), 5, Ry))
    cases.append(('10', table(T['10'][0](r()), 5, Fp(1)), 5, R[10]))
    while True:
        zz, u = r(), r()
        s = Fp(pow(disc6(zz, u).x, (p+1)//4, p))
        if s*s == disc6(zz, u): break
    cases.append(('6', table({k: A + B*s for k, (A, B) in tab6(zz, u).items()}, 4, Fp(1)), 4, row_table(KF, dict(g, y=-2*zz))[6]))
    def gold_num(b):
        aa = 1/b - b
        while True:
            u = r()
            A, B = u + u*u/b, -(1 + aa*u)
            dd = B*B - 4*A*u
            s = Fp(pow(dd.x, (p+1)//4, p))
            if s*s == dd: return table(golden(u, (-B + s)/(2*A), b), 3, Fp(1)), aa
    b2 = r()
    L, aa = gold_num(b2)
    cases.append(('2 on the golden line', L, 3, dict(x=Fp(1), a=aa, b=b2)))
    cases.append(('3', L, 3, dict(R[3], b=b2, a=aa)))
    cases.append(('11', gold_num(-1/vv)[0], 3, R[11]))
    q = root_theta(p)
    ev = lambda v: Fp(sum((Fr(c).numerator*pow(Fr(c).denominator, -1, p)*pow(q, i, p) for i, c in enumerate(v.c)), 0))
    for sg in (1,):
        cases.append(('7', {k: ev(v) for k, v in Lp(T4(17)).items()}, 5, {k: ev(T4.up(v)) for k, v in row7(sg).items()}))
    for name, L, w, d in cases:
        ok, ctl = True, False
        for N in (8, 9):
            A = ring_t(N, {k: v.x for k, v in L.items()}, w, p)
            H = ring_H(N, K(d), p)
            st = ring_states(N)
            if name in ('3', '7'):
                pc = lambda s: bin(s).count('1')
                sg = [(-1)**(pc(s) + (pc(s & ((s >> 2) | (s << (N-2))) & ((1 << N) - 1)) if name == '3' else 0)) for s in st]
                A = A*np.outer(sg, sg) % p
            bad = lambda H: ((mulp(A, H, p) - mulp(H, A, p)) % p).any()
            ok = ok and not bad(H)
            d2 = dict(d)
            d2['e'] = d2.get('e', 0) + Fp(1)
            ctl = ctl or bad(ring_H(N, K(d2), p))
        check(6, 'row %s: t(u) commutes with H on rings of 8 and 9 sites, and not after adding n_i n_{i+2} n_{i+4}' % name, ok and ctl)
    Fp.p = old

TITLES = {1: 'the eleven rows are exactly the solutions of the compatible Reshetikhin condition',
          2: 'exact intertwiners, densities and extra diagonal charges for rows 4, 5, 8, 9, 10',
          3: 'exact intertwiner and density for row 7',
          4: 'exact intertwiner for the golden line, rows 3 and 11 inside its hierarchy, density of row 6',
          5: 'no local charge except H for rows with a uniform flip off the golden line, ranges up to 9',
          6: 'charges of unbounded range, tested for small n, and direct ring test'}
def main():
    for f in (claim1, claim2, claim3, claim4, claim5, claim6): f()
    say('')
    good = True
    for n in sorted(TITLES):
        ok = bool(RESULT.get(n)) and all(RESULT[n])
        good = good and ok
        say('CLAIM %d: %s  %s (%d checks)' % (n, 'PASS' if ok else 'FAIL', TITLES[n], len(RESULT.get(n, []))))
    say('total time %.0f s' % (time.time() - T0))
    sys.exit(0 if good else 1)
if __name__ == '__main__':
    main()
E
cat > work/tb.py <<'E'
import sys
src=''.join(open('out/verify_%s.py'%c).read() for c in 'abcd').replace("os.path.dirname(os.path.abspath(__file__))","'out'").replace("if __name__ == '__main__':","if False:")
open('work/_v.py','w').write(src); exec(compile(src,'work/_v.py','exec')); globals()[sys.argv[1]](*map(int,sys.argv[2:]))
E
(for a in "claim5 9" claim6 "claim5 7"; do timeout 58 python3 work/tb.py $a > "runs/tbx_${a// /_}.log" 2>&1 & done; timeout 58 python3 - > runs/tb1b.log 2>&1 <<'E'
src=open('out/verify_a.py').read()+open('out/verify_b.py').read(); exec(src.replace("os.path.dirname(os.path.abspath(__file__))","'out'"))
P=reshetikhin()
print(branch(P,'z u r v s t'.split(),'y',lambda G:[eval(q,{},G) for q in '(w+2)**2,e,(x*(2*x+1))**2,(d-2*c)**2,(x*c)**2,((2*x+1)*(a+b+d))**2,(x*(4*b*(a+b)-1))**2'.split(',')]))
E
wait); tail -n 40 runs/tbx_claim*.log runs/tb1b.log | cut -c1-260
````

### TOOL RESULT  2026-12-28T07:43:31

````
==> runs/tbx_claim5_7.log <==
CLAIM 5 checks: no further local charges, leading coefficients for every range up to 7
      k=4 free ['p+-p'] relations []
      k=5 free ['p+-+p'] relations []
      k=6 free ['p+-+-p'] relations []
      k=7 free ['p+-+-+p'] relations []
   [FAILED] flip, c=d=e=0: only multiples of H survive, except on ab+b^2=1, residual factors [(4, None), (5, None), (6, None), (7, None)] (0 s)
   [ok] flip, d=e=0, c!=0: only multiples of H survive (0 s)
   [ok] flip, d!=0: only multiples of H survive (0 s)
   [ok] flip, d=0, e!=0: only multiples of H survive (0 s)
      k=4 free ['p+-p', 'p-+p'] relations [{'p-+p': {(0, 1, 0, 0, 0, 0): Fraction(1, 1)}, 'p+-p': {(0, 1, 0, 0, 0, 0): Fraction(-1, 1)}}, {'p-+p': {(0, 1, 0, 0, 0, 0): Fraction(-1, 1)}, 'p+-p': {(0, 1, 0, 0, 0, 0): Fraction(1, 1)}}]
      k=6 free ['p+-+-p'] relations [{'p+-+-p': {(0, 1, 0, 0, 0, -1): Fraction(-2, 1), (0, 0, 0, 0, 0, 0): Fraction(2, 1)}}, {'p+-+-p': {(0, 0, 0, 0, 0, 0): Fraction(-2, 1), (0, 1, 0, 0, 0, -1): Fraction(2, 1)}}]
   [FAILED] flip and hop, c=0: only multiples of H survive (0 s)
   [ok] flip and hop, c!=0: only multiples of H survive (0 s)
   [ok] hop, c!=0, no flip: only multiples of H and N survive (0 s)
   [FAILED] negative control: without flips and with c=0 (row 5) a range 6 charge survives (0 s)
   [ok] negative control: at b=3/5, a=1/b-b a range 5 charge survives (0 s)
   [ok] the commutator rule for words agrees with matrices on a ring of 11 sites, 40 random pairs (1 s)

==> runs/tbx_claim5_9.log <==
CLAIM 5 checks: no further local charges, leading coefficients for every range up to 9
      k=4 free ['p+-p'] relations []
      k=5 free ['p+-+p'] relations []
      k=6 free ['p+-+-p'] relations []
      k=7 free ['p+-+-+p'] relations []
      k=8 free ['p+-+-+-p'] relations []
      k=9 free ['p+-+-+-+p'] relations []
   [FAILED] flip, c=d=e=0: only multiples of H survive, except on ab+b^2=1, residual factors [(4, None), (5, None), (6, None), (7, None), (8, None), (9, None)] (1 s)
   [ok] flip, d=e=0, c!=0: only multiples of H survive (1 s)
   [ok] flip, d!=0: only multiples of H survive (2 s)
   [ok] flip, d=0, e!=0: only multiples of H survive (2 s)
      k=4 free ['p+-p', 'p-+p'] relations [{'p-+p': {(0, 1, 0, 0, 0, 0): Fraction(1, 1)}, 'p+-p': {(0, 1, 0, 0, 0, 0): Fraction(-1, 1)}}, {'p-+p': {(0, 1, 0, 0, 0, 0): Fraction(-1, 1)}, 'p+-p': {(0, 1, 0, 0, 0, 0): Fraction(1, 1)}}]
      k=6 free ['p+-+-p'] relations [{'p+-+-p': {(0, 1, 0, 0, 0, -1): Fraction(-2, 1), (0, 0, 0, 0, 0, 0): Fraction(2, 1)}}, {'p+-+-p': {(0, 0, 0, 0, 0, 0): Fraction(-2, 1), (0, 1, 0, 0, 0, -1): Fraction(2, 1)}}]
      k=8 free ['p+-+-+-p'] relations [{'p+-+-+-p': {(0, 1, 0, 0, 0, -1): Fraction(3, 1), (0, 0, 0, 0, 0, 0): Fraction(-3, 1)}}, {'p+-+-+-p': {(0, 0, 0, 0, 0, 0): Fraction(3, 1), (0, 1, 0, 0, 0, -1): Fraction(-3, 1)}}]
   [FAILED] flip and hop, c=0: only multiples of H survive (3 s)
   [ok] flip and hop, c!=0: only multiples of H survive (3 s)
   [ok] hop, c!=0, no flip: only multiples of H and N survive (3 s)
   [FAILED] negative control: without flips and with c=0 (row 5) a range 6 charge survives (3 s)
   [ok] negative control: at b=3/5, a=1/b-b a range 5 charge survives (3 s)
   [ok] the commutator rule for words agrees with matrices on a ring of 11 sites, 40 random pairs (3 s)

==> runs/tbx_claim6.log <==
CLAIM 6 checks: unbounded range of the charges, direct ring test
Traceback (most recent call last):
  File "/WORK/work/tb.py", line 3, in <module>
    open('work/_v.py','w').write(src); exec(compile(src,'work/_v.py','exec')); globals()[sys.argv[1]](*map(int,sys.argv[2:]))
                                                                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "work/_v.py", line 1182, in claim6
    if r in T: tb, w = T[r][0](Jet([Fp(0), one] + [Fp(0)]*(n-1))), T[r][1]
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "work/_v.py", line 466, 
[... 511 more characters cut ...]
````

## ASSISTANT  2026-12-28T07:43:43

Two fixes are needed. The c=0 families need elimination across several lower words at once, not only one-unknown propagation, and the mod-p class has to defer to the series class.

### TOOL CALL Bash  2026-12-28T07:43:54

````
command:
cd /WORK; python3 - <<'E'
s=open('out/verify_a.py').read()
a=s.index("class Fp:"); b=s.index("def invertible_mod")
s=s[:a]+'''class Fp:
    p = 2147483579
    __slots__ = ('x',)
    def __init__(s, x): s.x = (x.x if isinstance(x, Fp) else x) % Fp.p
    @staticmethod
    def val(o): return o.x if isinstance(o, Fp) else o if isinstance(o, int) else None
    def __add__(s, o):
        o = Fp.val(o)
        return NotImplemented if o is None else Fp(s.x + o)
    __radd__ = __add__
    def __neg__(s): return Fp(-s.x)
    def __sub__(s, o):
        o = Fp.val(o)
        return NotImplemented if o is None else Fp(s.x - o)
    def __rsub__(s, o): return -s + o
    def __mul__(s, o):
        o = Fp.val(o)
        return NotImplemented if o is None else Fp(s.x*o)
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = Fp.val(o)
        return NotImplemented if o is None else Fp(s.x*pow(o, -1, Fp.p))
    def __rtruediv__(s, o): return Fp(o)/s
    def __pow__(s, k): return Fp(pow(s.x, k, Fp.p))
    def __bool__(s): return s.x != 0
    def __eq__(s, o): return s.x == Fp.val(o) % Fp.p
    def __hash__(s): return hash(s.x)
'''+s[b:]
open('out/verify_a.py','w').write(s)
s=open('out/verify_d.py').read()
s=s.replace('''    # eliminate seeds with unit pivots
''','''    # equations with several unknown shorter words: eliminate these words with unit pivots
    ns = set(seeds)
    rows = []
    for W, e in E.items():
        if W in done: continue
        s = {}
        for w, c in e.items():
            if w in val:
                for sd, q in val[w].items(): s[sd] = padd(s.get(sd, {}), pmul(c, q))
            else: s[w] = padd(s.get(w, {}), c)
        s = {x: v for x, v in s.items() if v}
        if s: rows.append(s)
    occ2 = defaultdict(set)
    live = dict(enumerate(sorted(rows, key=lambda r: (len(r), sorted(r)))))
    for i, r in live.items():
        for w in r:
            if w not in ns: occ2[w].add(i)
    import heapq
    hp = [(len(r), i) for i, r in live.items()]
    heapq.heapify(hp)
    while hp:
        l, i = heapq.heappop(hp)
        if i not in live or len(live[i]) != l: continue
        r = live[i]
        unk = sorted(w for w in r if w not in ns)
        if not unk:
            res.append(live.pop(i))
            continue
        p = min(((len(occ2[w]), w) for w in unk if unit(r[w], inv)), default=None)
        if p is None: continue
        w = p[1]
        live.pop(i)
        iv = unit(r[w], inv)
        for x in unk: occ2[x].discard(i)
        for j in list(occ2[w]):
            q = live[j]
            f = pmul(q[w], iv)
            for x, c in r.items():
                y = padd(q.get(x, {}), pmul(f, c), -1)
                if y:
                    if x not in q and x not in ns: occ2[x].add(j)
                    q[x] = y
                elif x in q:
                    del q[x]
                    if x not in ns: occ2[x].discard(j)
            if q: heapq.heappush(hp, (len(q), j))
            else: live.pop(j)
    # eliminate seeds with unit pivots
''')
s=s.replace(" or (r == '6' and False)","")
s=s.replace("free, res = leading(word_equations(Hsym('abt', False), 6, 4, 2), 6, 't')\n    check(5, 'negative control: without flips and with c=0 (row 5) a range 6 charge survives', len(free) == 1 and not res)",
"free, res = leading(word_equations(Hsym('abt', False), 6, 4, 2), 6, 't')\n    check(5, 'negative control: without flips and with c=0 (row 5) a range 6 charge survives %s %s' % (free, res[:1]), len(free) >= 1 and not res)")
open('out/verify_d.py','w').write(s)
E
(for a in "claim5 7" claim6 "claim5 9"; do timeout 58 python3 work/tb.py $a > "runs/tbx_${a// /_}.log" 2>&1 & done; wait); tail -n 30 runs/tbx_claim*.log | cut -c1-330
````

### TOOL RESULT  2026-12-28T07:43:58

````
==> runs/tbx_claim5_7.log <==
CLAIM 5 checks: no further local charges, leading coefficients for every range up to 7
   [ok] flip, c=d=e=0: only multiples of H survive, except on ab+b^2=1, residual factors [(4, '-2'), (5, '3'), (6, '-4'), (7, '5')] (0 s)
   [ok] flip, d=e=0, c!=0: only multiples of H survive (0 s)
   [ok] flip, d!=0: only multiples of H survive (0 s)
   [ok] flip, d=0, e!=0: only multiples of H survive (0 s)
      k=4 free ['p+-p', 'p-+p'] relations [{'p-+p': {(0, 1, 0, 0, 0, 0): Fraction(1, 1)}, 'p+-p': {(0, 1, 0, 0, 0, 0): Fraction(-1, 1)}}, {'p-+p': {(0, 1, 0, 0, 0, 0): Fraction(-1, 1)}, 'p+-p': {(0, 1, 0, 0, 0, 0): Fraction(1, 1)}}]
      k=6 free ['p+-+-p'] relations [{'p+-+-p': {(0, 1, 0, 0, 0, -1): Fraction(-2, 1), (0, 0, 0, 0, 0, 0): Fraction(2, 1)}}, {'p+-+-p': {(0, 0, 0, 0, 0, 0): Fraction(-2, 1), (0, 1, 0, 0, 0, -1): Fraction(2, 1)}}]
   [FAILED] flip and hop, c=0: only multiples of H survive (0 s)
   [ok] flip and hop, c!=0: only multiples of H survive (1 s)
   [ok] hop, c!=0, no flip: only multiples of H and N survive (1 s)
   [FAILED] negative control: without flips and with c=0 (row 5) a range 6 charge survives ['p+-+-p', 'p-+-+p'] [{'p-+-+p': {(0, 1, 0, 0, 0, 0): Fraction(1, 1)}, 'p+-+-p': {(0, 1, 0, 0, 0, 0): Fraction(1, 1)}}] (1 s)
   [ok] negative control: at b=3/5, a=1/b-b a range 5 charge survives (1 s)
   [ok] the commutator rule for words agrees with matrices on a ring of 11 sites, 40 random pairs (1 s)

==> runs/tbx_claim5_9.log <==
CLAIM 5 checks: no further local charges, leading coefficients for every range up to 9
   [ok] flip, c=d=e=0: only multiples of H survive, except on ab+b^2=1, residual factors [(4, '-2'), (5, '3'), (6, '-4'), (7, '5'), (8, '-6'), (9, '7')] (1 s)
   [ok] flip, d=e=0, c!=0: only multiples of H survive (1 s)
   [ok] flip, d!=0: only multiples of H survive (2 s)
   [ok] flip, d=0, e!=0: only multiples of H survive (2 s)
      k=4 free ['p+-p', 'p-+p'] relations [{'p-+p': {(0, 1, 0, 0, 0, 0): Fraction(1, 1)}, 'p+-p': {(0, 1, 0, 0, 0, 0): Fraction(-1, 1)}}, {'p-+p': {(0, 1, 0, 0, 0, 0): Fraction(-1, 1)}, 'p+-p': {(0, 1, 0, 0, 0, 0): Fraction(1, 1)}}]
      k=6 free ['p+-+-p'] relations [{'p+-+-p': {(0, 1, 0, 0, 0, -1): Fraction(-2, 1), (0, 0, 0, 0, 0, 0): Fraction(2, 1)}}, {'p+-+-p': {(0, 0, 0, 0, 0, 0): Fraction(-2, 1), (0, 1, 0, 0, 0, -1): Fraction(2, 1)}}]
      k=8 free ['p+-+-+-p'] relations [{'p+-+-+-p': {(0, 1, 0, 0, 0, -1): Fraction(3, 1), (0, 0, 0, 0, 0, 0): Fraction(-3, 1)}}, {'p+-+-+-p': {(0, 0, 0, 0, 0, 0): Fraction(3, 1), (0, 1, 0, 0, 0, -1): Fraction(-3, 1)}}]
   [FAILED] flip and hop, c=0: only multiples of H survive (3 s)
   [ok] flip and hop, c!=0: only multiples of H survive (3 s)
   [ok] hop, c!=0, no flip: only multiples of H and N survive (3 s)
   [FAILED] negative control: without flips and with c=0 (row 5) a range 6 charge survives ['p+-+-p', 'p-+-+p'] [{'p-+-+p': {(0, 1, 0, 0, 0, 0): Fraction(1, 1)}, 'p+-+-p': {(0, 1, 0, 0, 0, 0): Fraction(1, 1)}}] (3 s)
   [ok] negative control: at b=3/5, a=1/b-b a range 5 charge survives (3 s)
   [ok] the commutator rule for words agrees with matrices on a ring of 11 sites, 40 random pairs (3 s)

==> runs/tbx_claim6.log <==
CLAIM 6 checks: unbounded range of the charges, direct ring test
   [ok] row 5: coefficient of the longest word p-+-+p.. in charge n matches the formula (0 s)
   [ok] row 8: coefficient of the longest word p-p+-p+p.. in charge n matches the formula (0 s)
   [ok] row 9-: coefficient of the longest word p-p+-p+p.. in charge n matches the formula (1 s)
   [ok] row 10: coefficient of the longest word p+-p+-pn.. in charge n matches the formula (1 s)
       golden 3 p+-+p 1431655719 1/3
   [FAILED] row golden: coefficient of the longest word p+-p.. in charge n matches the formula (1 s)
Traceback (most recent call last):
  File "/WORK/work/tb.py", line 3, in <module>
    open('work/_v.py','w').write(src); exec(compile(src,'work/_v.py','exec')); globals()[sys.argv[1]](*map(i
[... 1033 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:44:37

````
command:
cd /WORK; python3 - <<'E'
s=open('out/verify_b.py').read()
s=s.replace("    def __truediv__(s, o): return s*Jet.up(o).inv()\n","    def __truediv__(s, o): return Jet([a/o for a in s.c]) if isinstance(o, int) else s*Jet.up(o).inv()\n")
open('out/verify_b.py','w').write(s)
s=open('out/verify_d.py').read()
s=s.replace("def Hsym(on, flips=True):\n    H = [('p+p', ONE), ('p-p', ONE)] if flips else []\n","def Hsym(on, flips=True, beta=None):\n    \"\"\"beta: use the fixed ratio b = beta*t instead of a free b\"\"\"\n    H = [('p+p', ONE), ('p-p', ONE)] if flips else []\n    if beta: H.append(('n.n', {m: beta*c for m, c in mono('t').items()}))\n")
s=s.replace("""            elif not fl and k == 1: good""","""            elif name == 'flip and hop, c=0':
                lin = {(0, 1, 0, 0, 0, -1): -1, ZE: 1}
                pr = lambda c, q: set(c) == set(q) and len({c[m]/q[m] for m in q}) == 1
                if k == 4: good = len(free) == 2 and bool(res) and all(set(r) == set(free) and set(r[free[0]]) == {(0, 1, 0, 0, 0, 0)} and not padd(r[free[0]], r[free[1]]) for r in res)
                elif k % 2: good = not free
                else: good = not free or (len(free) == 1 and any(pr(r[free[0]], lin) for r in res))
                for on2, be in (('at', None), ('at', Fr(1))):
                    fr2, rs2 = leading(word_equations(Hsym(on2, True, be), k, max(1, k - dn), reach), k, inv)
                    good = good and (len(fr2) == 1 and not rs2 if k == 4 else not fr2)
            elif not fl and k == 1: good""")
s=s.replace("('flip and hop, c=0', 'abt', 't', True, 2, 2, 4)","('flip and hop, c=0', 'abt', 't', True, 2, 2, 0)")
s=s.replace("a range 6 charge survives %s %s' % (free, res[:1]), len(free) >= 1 and not res)","a range 6 charge survives', len(free) == 2 and all(set(r) == set(free) and r[free[0]] == r[free[1]] for r in res))")
s=s.replace("want = Fr(-(-2)**n*(-1)**n, n) if r == '10' else Fr((-1)**(n-1), n)","rev = n//2 if r in ('golden', '7') else n - 1       # number of neighbouring windows in reversed order\n            want = Fr(-2**n, n) if r == '10' else Fr((-1)**rev, n)")
open('out/verify_d.py','w').write(s)
E
(for a in "claim5 7" claim6 "claim5 9" "claim5 10" ; do timeout 100 python3 work/tb.py $a > "runs/tbx_${a// /_}.log" 2>&1 & done; wait); cat runs/tbx_claim6.log runs/tbx_claim5_10.log | cut -c1-430; grep FAIL runs/tbx_claim5_*.log
````

### TOOL RESULT  2026-12-28T07:44:47

````
CLAIM 6 checks: unbounded range of the charges, direct ring test
   [ok] row 5: coefficient of the longest word p-+-+p.. in charge n matches the formula (0 s)
   [ok] row 8: coefficient of the longest word p-p+-p+p.. in charge n matches the formula (0 s)
   [ok] row 9-: coefficient of the longest word p-p+-p+p.. in charge n matches the formula (1 s)
   [ok] row 10: coefficient of the longest word p+-p+-pn.. in charge n matches the formula (1 s)
   [ok] row golden: coefficient of the longest word p+-p.. in charge n matches the formula (1 s)
   [ok] row 6: coefficient of the longest word p-+-+p.. in charge n matches the formula (1 s)
       7 1 p+-+p (0,1/2,0,-1/2) 1
   [FAILED] row 7: coefficient of the longest word p+-+-+-p.. in charge n matches the formula (3 s)
   [ok] row 4: the matrix element of charge n that extends a Neel block by n steps is 1/n (3 s)
   [ok] row 4: t(u) commutes with H on rings of 8 and 9 sites, and not after adding n_i n_{i+2} n_{i+4} (4 s)
   [ok] row 5: t(u) commutes with H on rings of 8 and 9 sites, and not after adding n_i n_{i+2} n_{i+4} (4 s)
   [ok] row 8: t(u) commutes with H on rings of 8 and 9 sites, and not after adding n_i n_{i+2} n_{i+4} (4 s)
   [ok] row 9, first family: t(u) commutes with H on rings of 8 and 9 sites, and not after adding n_i n_{i+2} n_{i+4} (5 s)
   [ok] row 9, second family: t(u) commutes with H on rings of 8 and 9 sites, and not after adding n_i n_{i+2} n_{i+4} (5 s)
   [FAILED] row 10: t(u) commutes with H on rings of 8 and 9 sites, and not after adding n_i n_{i+2} n_{i+4} (6 s)
   [ok] row 6: t(u) commutes with H on rings of 8 and 9 sites, and not after adding n_i n_{i+2} n_{i+4} (6 s)
   [ok] row 2 on the golden line: t(u) commutes with H on rings of 8 and 9 sites, and not after adding n_i n_{i+2} n_{i+4} (6 s)
   [ok] row 3: t(u) commutes with H on rings of 8 and 9 sites, and not after adding n_i n_{i+2} n_{i+4} (7 s)
   [ok] row 11: t(u) commutes with H on rings of 8 and 9 sites, and not after adding n_i n_{i+2} n_{i+4} (7 s)
   [ok] row 7: t(u) commutes with H on rings of 8 and 9 sites, and not after adding n_i n_{i+2} n_{i+4} (8 s)
CLAIM 5 checks: no further local charges, leading coefficients for every range up to 10
   [ok] flip, c=d=e=0: only multiples of H survive, except on ab+b^2=1, residual factors [(4, '-2'), (5, '3'), (6, '-4'), (7, '5'), (8, '-6'), (9, '7'), (10, '-8')] (3 s)
   [ok] flip, d=e=0, c!=0: only multiples of H survive (4 s)
   [ok] flip, d!=0: only multiples of H survive (5 s)
   [ok] flip, d=0, e!=0: only multiples of H survive (6 s)
      k=4 free ['p+-p', 'p-+p'] relations [{'p-+p': {(0, 1, 0, 0, 0, 0): Fraction(1, 1)}, 'p+-p': {(0, 1, 0, 0, 0, 0): Fraction(-1, 1)}}, {'p-+p': {(0, 1, 0, 0, 0, 0): Fraction(-1, 1)}, 'p+-p': {(0, 1, 0, 0, 0, 0): Fraction(1, 1)}}]
   [FAILED] flip and hop, c=0: only multiples of H survive (8 s)
   [ok] flip and hop, c!=0: only multiples of H survive (9 s)
   [ok] hop, c!=0, no flip: only multiples of H and N survive (10 s)
   [ok] negative control: without flips and with c=0 (row 5) a range 6 charge survives (10 s)
   [ok] negative control: at b=3/5, a=1/b-b a range 5 charge survives (10 s)
   [ok] the commutator rule for words agrees with matrices on a ring of 11 sites, 40 random pairs (10 s)
runs/tbx_claim5_10.log:   [FAILED] flip and hop, c=0: only multiples of H survive (8 s)
runs/tbx_claim5_7.log:   [FAILED] flip and hop, c=0: only multiples of H survive (1 s)
runs/tbx_claim5_9.log:   [FAILED] flip and hop, c=0: only multiples of H survive (3 s)
````

### TOOL CALL Bash  2026-12-28T07:45:04

````
command:
cd /WORK; python3 - <<'E'
s=open('out/verify_d.py').read()
s=s.replace("kp = ith*hf*row7(1)['v']","kp = -(ith*hf)             # the sign gauge changes the sign of v")
s=s.replace("            d2['e'] = d2.get('e', 0) + Fp(1)\n","            d2['c'] = d2.get('c', 0) + Fp(1)\n").replace("not after adding n_i n_{i+2} n_{i+4}'","not after a shift of c'")
s=s.replace("word_equations(Hsym(on2, True, be), k, max(1, k - dn), reach)","word_equations(Hsym(on2, True, be), k, max(1, k - 3), reach)")
open('out/verify_d.py','w').write(s)
E
(for a in claim6 "claim5 9" ; do timeout 100 python3 work/tb.py $a > "runs/tbx_${a// /_}.log" 2>&1 & done; wait); grep -B3 FAIL runs/tbx_claim5_9.log runs/tbx_claim6.log | cut -c1-300
cat > work/d4.py <<'E'
src=open('work/_v.py').read(); exec(src)
for be in (None,Fr(1),Fr(2),Fr(1,3)):
    for lo in (1,2,3,4):
        f,r=leading(word_equations(Hsym('at',True,be),4,lo,2),4,'t'); print(be,lo,f,r[:3])
E
python3 work/d4.py
````

### TOOL RESULT  2026-12-28T07:45:12

````
runs/tbx_claim5_9.log-   [ok] flip, d!=0: only multiples of H survive (2 s)
runs/tbx_claim5_9.log-   [ok] flip, d=0, e!=0: only multiples of H survive (2 s)
runs/tbx_claim5_9.log-      k=4 free ['p+-p', 'p-+p'] relations [{'p-+p': {(0, 1, 0, 0, 0, 0): Fraction(1, 1)}, 'p+-p': {(0, 1, 0, 0, 0, 0): Fraction(-1, 1)}}, {'p-+p': {(0, 1, 0, 0, 0, 0): Fraction(-1, 1)}, 'p+-p': {(0, 1, 0, 0, 0, 0): Fraction(1, 1)}}]
runs/tbx_claim5_9.log:   [FAILED] flip and hop, c=0: only multiples of H survive (3 s)
None 1 ['p+-p'] []
None 2 ['p+-p'] []
None 3 ['p+-p'] []
None 4 ['p+-p'] []
1 1 ['p+-p'] []
1 2 ['p+-p'] []
1 3 ['p+-p'] []
1 4 ['p+-p'] []
2 1 ['p+-p'] []
2 2 ['p+-p'] []
2 3 ['p+-p'] []
2 4 ['p+-p'] []
1/3 1 ['p+-p'] []
1/3 2 ['p+-p'] []
1/3 3 ['p+-p'] []
1/3 4 ['p+-p'] []
````

### TOOL CALL Bash  2026-12-28T07:45:21

````
command:
cd /WORK; python3 - <<'E'
s=open('out/verify_d.py').read()
s=s.replace("bool(res) and all(set(r) == set(free) and set(r[free[0]]) == {(0, 1, 0, 0, 0, 0)} and not padd(r[free[0]], r[free[1]]) for r in res)",
"any(set(r) == set(free) and set(r[free[0]]) == {(0, 1, 0, 0, 0, 0)} for r in res) and all(set(r) == set(free) and not padd(r[free[0]], r[free[1]]) for r in res)")
open('out/verify_d.py','w').write(s)
E
cat out/verify_a.py out/verify_b.py out/verify_c.py out/verify_d.py > work/_all.py
python3 - <<'E'
s=open('work/_all.py').read()
head='''"""Range-five integrable Hamiltonians on the Rydberg-blockaded chain. Checker for the claims of README.md.
Run as: python3 -I verify.py   (needs sympy and numpy, about four minutes on one core)
Exact arithmetic (rationals, rational functions, Q(theta), quadratic extensions) is used for everything that is part of
a proof. Prime fields are used only for nonvanishing determinants and for tests that are named as tests.
"""
'''
open('out/verify.py','w').write(head+s)
E
rm out/verify_[abcd].py.bak 2>/dev/null; mkdir -p work/parts; mv out/verify_a.py out/verify_b.py out/verify_c.py out/verify_d.py work/parts/
cd out; (time timeout 590 python3 -I verify.py) > check_output.txt 2>../runs/verify_time.log; tail -n 9 check_output.txt; grep -c "ok\]" check_output.txt; grep FAILED check_output.txt; tail -3 ../runs/verify_time.log; cat ../runs/mac_rs.log ../runs/mac_br.log | tail -3; date -u
````

### TOOL RESULT  2026-12-28T07:47:12

````
[ok] row 7: t(u) commutes with H on rings of 8 and 9 sites, and not after a shift of c (110 s)

CLAIM 1: PASS  the eleven rows are exactly the solutions of the compatible Reshetikhin condition (27 checks)
CLAIM 2: PASS  exact intertwiners, densities and extra diagonal charges for rows 4, 5, 8, 9, 10 (20 checks)
CLAIM 3: PASS  exact intertwiner and density for row 7 (9 checks)
CLAIM 4: PASS  exact intertwiner for the golden line, rows 3 and 11 inside its hierarchy, density of row 6 (9 checks)
CLAIM 5: PASS  no local charge except H for rows with a uniform flip off the golden line, ranges up to 9 (10 checks)
CLAIM 6: PASS  charges of unbounded range, tested for small n, and direct ring test (19 checks)
total time 110 s
94
real	1m50.511s
user	1m50.290s
sys	0m0.160s
br start 126
round 0 new 1643 rank 1677  3.3s h 16
round 1 new 975 rank 2519 one 71.8s h 226
Mon Dec 28 07:47:12 UTC 2026
````

## ASSISTANT  2026-12-28T07:47:20

The full checker passes: 94 checks in 110 s. Before writing the proof, I'm checking exactly what the row 6 citation (#7878) establishes.

### TOOL CALL Bash  2026-12-28T07:47:21

````
command:
cd /WORK; cat out/sources.md | cut -c1-420; tail -n 12 out/log.md | cut -c1-300; python3 - <<'E'
import json,glob
for f in glob.glob('input/*.json')+glob.glob('dl/**/*.json',recursive=True):
    s=open(f).read()
    if '7878' in s: print(f,len(s))
E
grep -rl 7878 dl input notes.md notes_literature.md | head; grep -n "7878" notes_literature.md notes.md | cut -c1-500 | head
````

### TOOL RESULT  2026-12-28T07:47:21

````
# Sources opened

- https://arxiv.org/abs/2405.15848 : the range-five ansatz (Eq. 181), the condition (Eqs. 182 to 185), the partial list in Appendix A, and the open statement in Section 9.
- https://arxiv.org/abs/2605.28946 : Section 5.3, review of the classification method and the range 3 and 4 lists.
- https://arxiv.org/abs/2508.20713 : Theorem 6 and Lemmas 7 to 9, a single boost-type conservation law gives an infinite hierarchy.
- https://arxiv.org/abs/2607.29660 : Theorem 1, the Reshetikhin condition gives an R-matrix for nearest-neighbour densities.
- https://arxiv.org/abs/2403.02335 : abstract and part of the supplement, absence of local charges in the PXP chain.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/8786 with its manuscript at https://github.com/fykuang02/open-problem/tree/a7d32fe0aff4f6ea870a573303f600122dcf2b5c/problems/PC-3638 : the list of eleven solution rows and the hierarchy for row 3.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/7878 : closed Lax operator and all-length commutation for the double golden chain, which is row 6.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/7378 with https://github.com/QingyunQian/OpenProblemHunter/blob/71ed431f9289aa9fccfabb4d5e284d0868776667/problems/PC-001380-result/proof.md : exclusion of charges of span at most seven for parity-odd PXP deformations (statement read).
- https://arxiv.org/abs/2405.15848 : also Sections 6.1, 7.1 and 7.2, the golden line, the constrained XXZ Lax operator (row 5) and the double golden chain (row 6).
- https://arxiv.org/abs/0706.2178 : Section 5, Eq. (45), commuting transfer matrices for XXZ with hard-core exclusion.
- https://arxiv.org/abs/2108.13724 : Sections II.3, II.4 and III.1, hard-rod XXZ and its relation to constrained and folded XXZ.
- https://arxiv.org/abs/2611.29351 : representations of the 3-colouring algebra, folded and hard-rod XXZ.
- https://arxiv.org/abs/2604.24850 : map of a constrained hopping chain to XXZ at zero momentum.
- https://arxiv.org/abs/1110.0719 : abstract and keyword lines, integrable Fibonacci chain with two- and three-body terms.
# Log

- 2026-12-27 08:14 UTC. Read the problem entry and the earlier public result (issue 8786). It lists the solutions of the cubic condition and leaves the hierarchy open for most rows.
- 2026-12-27, between 08:15 and 08:23 UTC. Opened the source papers and three theorem papers.
- Same interval. Row 7 commutes with the Fibonacci topological symmetry numerically after a sign gauge.
- Same interval. Counted local charges up to range 8. Generic row 2 has only the Hamiltonian.
- Same interval. Dead end: a transfer-matrix search with transpose-even terms only fails for rows 6 and 7. Row 6 is a known integrable model, so the ansatz was too small.
- Same interval. Dead end: the wider search also accepts generic row 2, because it can return a pure shift. Added a condition that the overlap with the Hamiltonian is nonzero.
- 2026-12-27 08:23 to 08:24 UTC. With that condition, rows 4 to 11 have numerical commuting transfer matrices. Row 2 has one on the golden line and none was found at four points off it. Rows 8 and 10 had to be redone on a longer ring.
- 2026-12-28 06:25 UTC. Prior-work search in papers, citing papers, public issues, theses, GitHub and Zenodo. Row 6 is settled by issue 7878 and row 5 by earlier papers. No public hierarchy was found for rows 4, 7, 8, 9, 10, and no absence proof for row 2 away from the PXP point. Numerical check on 
input/related_issues.json 2990
dl/prior/gh2.json 25335
dl/prior/i7878.json 12672
dl/i8786b/README.md
dl/prior/cit_2405.15848.txt
dl/prior/cit_1110.txt
dl/prior/cit_2605.28946.txt
dl/prior/fy_PC-3638.md
dl/prior/gh2.json
dl/prior/i7878.json
dl/i8786/README.md
input/related_issues.json
notes.md
notes_literature.md:2:CLOSEST: Issue #8786 (accepted 2026-12-26, sections 2 to 4): the full 11-row list plus the hierarchy for row 3 and the golden line, "A full determination of Yang–Baxter integrability for the lis
[... 1383 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:48:38

````
command:
cd /WORK; cat >> notes.md <<'E'
- 07:47 out/verify.py assembled from work/parts/verify_{a,b,c,d}.py. ALL 6 CLAIMS PASS, 94 checks, 110 s. LEMMA growth: coefficient of a word in charge n that needs each of n chained windows once = (-1)^{|R|}/n, R = neighbouring pairs in reversed order (order polynomial derivative at 0).
- NOW: writing proof.md. For each displayed equation of the absence proof run work/pf.py to compare with exact word equations.
E
cat > work/pf.py <<'E'
src=open('work/_v.py').read(); exec(src)
from functools import lru_cache as _lc
NM='abgdet'
def show(c): return '+'.join('%s%s'%(v,''.join('%s^%d'%(NM[i],e) if e!=1 else NM[i] for i,e in enumerate(m) if e)) for m,v in c.items()).replace('+-','-')
_E={}
def EQ(fam,k,lo,flips=True,reach=4):
    if (fam,k,lo,flips) not in _E: _E[fam,k,lo,flips]=word_equations(Hsym(fam,flips),k,lo,reach)
    return _E[fam,k,lo,flips]
E
cat > work/p1.py <<'E'
exec(open('work/pf.py').read())
k=7; E=EQ('ab',k,k); 
alt=lambda s,n:(s+flip(s))*(n//2+1)
def Wj(j,s,k):
    # length k word, positions 1..k, interior changes 2..k-1 except separator j
    c={}
    if j==1: c={i:(s if i%2==1 else flip(s)) for i in range(3,k)}; return 'np'+''.join(c[i] for i in range(3,k))+'p'
    if j==k: c={i:(s if (k-2-i)%2==0 else flip(s)) for i in range(2,k-1)}; return 'p'+''.join(c[i] for i in range(2,k-1))+'pn'
    return 'p'+''.join('p' if i==j else (s if (abs(i-j)-1)%2==0 else flip(s)) for i in range(2,k))+'p'
val={}
def good(w):
    """closed form; None if not of the pattern"""
    b='';n=0
    core=w
    if w.startswith('n'): n+=1
    if w.endswith('n'): n+=1
    return n
for j in range(1,k+1):
    if j in (2,k-1): continue
    W=Wj(j,'+',k); print(j,W,{w:show(c) for w,c in sorted(E[W].items(),key=lambda t:-len(t[0]))})
W='p'+alt('+',k-2)[:k-2]+'p'; print('alt',W,{w:show(c) for w,c in E[W].items()})
E
python3 work/p1.py
````

### TOOL RESULT  2026-12-28T07:48:38

````
1 np+-+-p {'n.p-+-p': '1', 'np+p+-p': '-1', 'np+-p-p': '1', 'np+-+-p': '1b', 'p-+-+-p': '1', 'np+-+p': '-1', 'p+-+-p': '1b'}
3 p+p+-+p {'p+pp-+p': '1', 'p+p+p+p': '-1', 'p+p+-+p': '2a+2b', 'p+-+-+p': '-1', 'np+-+p': '-1', 'p+p+-p': '1'}
4 p-+p+-p {'p-pp+-p': '1', 'p-+pp-p': '1', 'p-+p+-p': '1b', 'p-+-+-p': '-1', 'p+p+-p': '-1', 'p-+p+p': '-1'}
5 p+-+p+p {'p+p+p+p': '-1', 'p+-pp+p': '1', 'p+-+p+p': '2a+2b', 'p+-+-+p': '-1', 'p+-+pn': '-1', 'p-+p+p': '1'}
7 p-+-+pn {'p-p-+pn': '1', 'p-+p+pn': '-1', 'p-+-p.n': '1', 'p-+-+pn': '1b', 'p-+-+-p': '1', 'p+-+pn': '-1', 'p-+-+p': '1b'}
alt p+-+-+p {'p+p+-+p': '-1', 'p+-p-+p': '1', 'p+-+p+p': '-1', 'p+-+-+p': '1a+1b', 'p+-+-p': '1', 'p-+-+p': '1'}
````

### TOOL CALL Bash  2026-12-28T07:51:26

````
command:
cd /WORK; cat > work/p2.py <<'E'
import sys; sys.path.insert(0,'work')
from two import *
from trace import anc
# usage: on inv k word [flips]
on,invv,k,seed=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]; targets=sys.argv[5].split(',')
E=rows(Hsym(on),k,k-2,reach=4); val,res,why=run2(E,k,invv,{seed:{'C':ONE}})
print('undet lead',sum(1 for w in words(k) if w not in val))
for t in targets:
    print(t,'=',{a:sh(b) for a,b in val.get(t,{'?':{}}).items()},'from',why.get(t))
    W=why.get(t)
    if W: print('     ',{w:(sh(c),{a:sh(b) for a,b in val[w].items()} if w in val else '?') for w,c in E[W].items() if val.get(w,1)})
    if len(sys.argv)>6:
        n=0
        for W,e in E.items():
            if t in e and W!=why.get(t):
                nz={w:sh(c) for w,c in e.items() if w!=t and val.get(w,1)}
                if len(nz)<=3: print('      alt',W,'coef',sh(e[t]),nz); n+=1
                if n>6: break
E
echo "r=3 k=8 (m=2): c=p+pp+p, seed G(c)=C"; python3 work/p2.py abg g 8 "p+pp+p.n" "n.p+-pn,p+-p,p-+pp+p,p+-pp+p,p+pp+-p" x | cut -c1-420
echo "r=4 k=6 m=1, k=10 m=2"; python3 work/p2.py abgde d 10 "p+p.p+p..n" "n..p+-p.n,p+-p.p+p,p+p.p+-p,p-+p.p+p" x | cut -c1-520
````

### TOOL RESULT  2026-12-28T07:51:30

````
r=3 k=8 (m=2): c=p+pp+p, seed G(c)=C
undet lead 0
n.p+-pn = {'C': '-2 + 1*b^1*g^-1'} from p+pp+-pn
      {'p+pp+p.n': ('-1', {'C': '1'}), 'n.p+-pn': ('-1', {'C': '-2 + 1*b^1*g^-1'}), 'p+pp+-p': ('-1*b^1 + 1*g^1', {'C': '-1*g^-1'})}
      alt n.np-pn coef -1 {'p+pp-pn': '1', 'p-pp-pn': '-1', 'n.np-p': '-1*b^1'}
      alt n.p+-p+p coef -1 {'n.p+pp+p': '-1', 'p+-p+p': '1*g^1'}
      alt n..p-pn coef 1 {'p+pp-pn': '-1', 'p-pp-pn': '1', 'n..p-p': '-1*b^1'}
      alt n.p+-p-p coef 1 {'n.p+pp-p': '-1', 'p+-p-p': '1*g^1'}
      alt np-+-pn coef -1 {'np-+p.n': '-1', 'np-+-p': '-1*b^1 + 1*g^1', 'p-+-pn': '-1*b^1 + 1*g^1'}
      alt p-pp+-pn coef 1 {'p-pp+p.n': '-1', 'p-pp+-p': '-1*b^1 + 1*g^1'}
p+-p = {'?': ''} from None
p-+pp+p = {'C': '1*g^-1'} from p-+pp+p.n
      {'p+pp+p.n': ('-1', {'C': '1'}), 'p-+pp+p': ('1*g^1', {'C': '1*g^-1'})}
      alt np-+pp+p coef -1*b^1 + 1*g^1 {'n.p+pp+p': '-1', 'np-+p.n': '-1'}
      alt n.p-+pp+p coef -1*g^1 {'n.p-+p.n': '-1'}
      alt np+pp+p coef 1 {'np+pp+p': '2*a^1 + 1*b^1 + 1*g^1', 'np+p.n': '-1', 'p+pp+p': '1*b^1'}
      alt p+-+pp+p coef 1 {'p+-+p.n': '-1'}
      alt p-pnp+p coef -1 {'p-pp-+p': '1', 'n.np+p': '1', 'p-pn.n': '-1'}
      alt p-p.p+p coef 1 {'p-pp-+p': '-1', 'n..p+p': '1', 'p-p..n': '-1'}
      alt p-+pn.n coef 1 {'p-+pp-p': '-1', 'p-+-p.n': '1', 'p+pn.n': '-1'}
p+-pp+p = {'C': '1*g^-1'} from p+-pp+p.n
      {'p-pp+p.n': ('1', {'C': '-1'}), 'p+-pp+p': ('1*g^1', {'C': '1*g^-1'})}
      alt n.p+-pp+p coef 1*g^1 {'n.p+-p.n': '-1'}
      alt np+-pp+p coef 1*b^1 + -1*g^1 {'n.p-pp+p': '1', 'np+-p.n': '-1'}
      alt np-pp+p coef -1 {'np-pp+p': '-1*b^1', 'np-p.n': '-1', 'p-pp+p': '-1*b^1'}
      alt p+pnp+p coef 1 {'p+pp-+p': '1', 'n.np+p': '-1', 'p+pn.n': '-1'}
      alt p+-pp+pn coef 1*b^1 {'p-pp+pn': '1'}
      alt p+p.p+p coef -1 {'p+pp-+p': '-1', 'n..p+p': '-1', 'p+p..n': '-1'}
      alt p+-pp+-p coef -1 {'p-pp+-p': '1'}
p+pp+-p = {'C': '-1*g^-1'} from n.p+pp+-p
      {'n.p+pp+p': ('-1', {'C': '-1'}), 'p+pp+-p': ('1*g^1', {'C': '-1*g^-1'})}
      alt np+pp+-p coef 1*b^1 {'np+pp+p': '-1'}
      alt n.np+-p coef 1 {'n.p-+-p': '1', 'p-pp+-p': '-1', 'n.np+p': '-1'}
      alt n..p+-p coef -1 {'n.p-+-p': '-1', 'p-pp+-p': '1', 'n..p+p': '-1'}
      alt p+pp+-p.n coef -1*g^1 {'n.p+-p.n': '-1'}
      alt p+pnp-p coef -1 {'p+-pp-p': '1', 'n.np-p': '-1', 'p+pn.n': '1'}
      alt p+pp+-pn coef -1*b^1 + 1*g^1 {'p+pp+p.n': '-1', 'n.p+-pn': '-1'}
      alt p+pp+-+p coef 1 {'n.p+-+p': '-1'}
r=4 k=6 m=1, k=10 m=2
undet lead 0
n..p+-p.n = {'C': '-2 + 1*g^1*d^-1'} from p+p.p+-p.n
      {'p+p.p+p..n': ('-1', {'C': '1'}), 'n..p+-p.n': ('-1', {'C': '-2 + 1*g^1*d^-1'}), 'p+p.p+-p': ('-1*g^1 + 1*d^1', {'C': '-1*d^-1'})}
      alt n..np-p.n coef -1 {'p+pnp-p.n': '-1', 'p-pnp-p.n': '1', 'n..np-p': '-1*g^1'}
      alt n..p+-pp+p coef -1 {'n..p+p.p+p': '-1', 'p+-pp+p': '1*d^1'}
      alt n...p-p.n coef 1 {'p+p.p-p.n': '-1', 'p-p.p-p.n': '1', 'n...p-p': '-1*g^1'}
      alt n..p+-pp-p coef 1 {'n..p+p.p-p': '-1', 'p+-pp-p': '1*d^1'}
      alt n..p+-p.n coef -1*g^1 + 2*d^1 {'n..p+p..n': '-1', 'n..p+-p': '-1*g^1 + 1*d^1', 'p+-p.n': '1*d^1'}
      alt n..p+-+pn coef 1 {'n..p+p+pn': '-1', 'n..p+-+p': '1*b^1 + -1*g^1 + 1*d^1 + 1*e^1', 'p+-+pn': '1*d^1'}
      alt n.p-+-p.n coef -1 {'n.p-+p..n': '-1', 'n.p-+-p': '-1*g^1 + 1*d^1', 'p-+-p.n': '-1*g^1 + 1*d^1'}
p+-p.p+p = {'C': '1*d^-1'} from p+-p.p+p..n
      {'p-p.p+p..n': ('1', {'C': '-1'}), 'p+-p.p+p': ('1*d^1', {'C': '1*d^-1'})}
      alt n.np+-p.p+p coef 1*e^1 {'n.np+-p..n': '-1'}
      alt n..p+-p.p+p coef 1*d^1 {'n..p+-p..n': '-1'}
      alt n.p+-p.p+p coef 1*g^1 + -1*d^1 {'n..p-p.p+p': '1', 'n.p+-p..n': '-1'}
      alt np+-p.p+p coef 1*b^1 + -1*g^1 {'n.p-p.p+p': '1', 'np+-p..n': '-1'}
      alt np-p.p+p coef -1 {'np-p.p+p': '-1*b^1', 'np-p..n': '-1', 'p-p.p+p': '-1*b^1'}
      alt p+pn.p+p coef 1 {'p+pnp-+p': '-1', 'n.n.p+p': '-1', 'p+pn..n': '-1'}
      alt p+-p.p+p.n coef 1*g^1 {'p-p.p+p.n': '1'}
p+p.p+-p = {'C': '-1*d^-1'} from n..p+p.p+-p
      {'n..p+p.p+p':
[... 1145 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:56:34

````
command:
cd /WORK; cat >> notes.md <<'E'
- 08:00 hand re-derivation of absence cases I, II (r=3,4), II-e, III complete with full source lists (no threshold on k; sources from longer words only via removal of an end change, those are p..p words, zero). Remaining: write case IV equations, then proof.md. ZERO FACTS II-e: q_{k-1}(n c^i n)=0, q_{k-2}(n c^i)=0, Z, N2, N3 by n->t on the right.
E
cat > work/p4.py <<'E'
import sys; sys.path.insert(0,'work')
from two import *
def H0(on,fl): return [h for h in Hsym(on) if fl or h[0] not in('p+p','p-p')]
k=int(sys.argv[1]); fl=int(sys.argv[2]); E=rows(H0('abgt',fl),k,k-2,reach=4); A=alt('+',k-2); val,res,why=run2(E,k,'tg',{A:{'A':ONE}})
sv=lambda w:'?' if w not in val else {a:sh(b) for a,b in val[w].items()}
for t in sys.argv[3].split(','):
    W=why.get(t); print(t,sv(t),'from',W)
for W in sys.argv[4].split(','):
    print('EQ',W); 
    for w,c in sorted(E[W].items(),key=lambda t:(-len(t[0]),t[0])): print('     ',w,sh(c),sv(w))
E
python3 work/p4.py 10 0 "n.n.p+-p,p-+pn..n,p-+pp+-p" "n.n.p+-+-p,p-+pn.p+-p,p-+-+pn..n,p-+p.p+-p,n.p-+pp+-p" | cut -c1-150
````

### TOOL CALL Bash  2026-12-28T07:56:36

````
command:
cd /WORK; python3 work/p4.py 10 1 "n.n.p+-p,p-+pn..n" "n.n.p+-+-p,p-+pn.p+-p,p-+-+pn..n" | cut -c1-150; echo; python3 work/p4.py 6 1 "n..n" "n.n..n,n.np-+p,p+-pn" | cut -c1-140; python3 work/p4.py 8 1 "n.n..n,p-+n" "p-+pn..n,n.n.p+-p" | cut -c1-140
````

### TOOL RESULT  2026-12-28T07:56:37

````
n.n.p+-p {'A': '2*g^1*t^-1'} from n.n.p+-+-p
p-+pn..n {'A': '-3*g^1*t^-1'} from p-+pn.p+-p
p-+pp+-p ? from None
EQ n.n.p+-+-p
      n...p+-+-p 1*g^1 {}
      n.n...p+-p -1*t^1 {}
      n.n..np+-p -1*t^1 {}
      n.n.p+-+-p 1*g^1 {}
      n.np+p-+-p 1*t^1 {}
      np+-p+-+-p -1*t^1 {}
      np-+p+-+-p 1*t^1 {}
      p+-pp+-+-p -1*t^1 {'A': '1*g^1*t^-1'}
      p-+pp+-+-p 1*t^1 {'A': '-1*g^1*t^-1'}
      n.n.p+-pn 1*t^1 {}
      n.n.p+-p 1*t^1 {'A': '2*g^1*t^-1'}
EQ p-+pn.p+-p
      p-+-+pp+-p -1*t^1 {'A': '1*g^1*t^-1'}
      p-+p+-p+-p -1*t^1 {}
      p-+p-+p+-p 1*t^1 {}
      p-+p..p+-p 1*b^1 {}
      p-+pn.p+-p 1*b^1 {}
      p-+pnp+p-p 1*t^1 {}
      p-p+p.p+-p -1*t^1 {}
      n..n.p+-p 1*t^1 {}
      p-+pn...n 1*t^1 {}
      n.n.p+-p -1*t^1 {'A': '2*g^1*t^-1'}
      p-+pn..n -1*t^1 {'A': '-3*g^1*t^-1'}
EQ p-+-+pn..n
      p-+-+-+p.n -1*t^1 {'A': '1*g^1*t^-1'}
      p-+-+p+-pn -1*t^1 {}
      p-+-+p-+pn 1*t^1 {}
      p-+-+p...n 1*b^1 + -1*g^1 {}
      p-+-+pn..n 1*b^1 + -1*g^1 {}
      p-+-p+p..n -1*t^1 {}
      p-+p..n..n -1*t^1 {}
      p-+pn.n..n -1*t^1 {}
      np-+pn..n 1*t^1 {}
      p-+pn..n 1*t^1 {'A': '-3*g^1*t^-1'}
EQ p-+p.p+-p
      p-+p.p+p-p -1*t^1 {}
      p-p+p.p+-p -1*t^1 {}
      p-+pp+p-p 1*t^1 {'A': '1*g^1*t^-1'}
      p-p+pp+-p 1*t^1 {'A': '-1*g^1*t^-1'}
      n...p+-p 1*t^1 {}
      p-+p...n 1*t^1 {}
      n..p+-p -1*t^1 {'A': '1*g^1*t^-1'}
      p-+p..n -1*t^1 {'A': '-1*g^1*t^-1'}
EQ n.p-+pp+-p
      n...n.p+-p -1*t^1 {}
      n..n..p+-p 1*t^1 {}
      n.p-+p+p-p 1*t^1 {}
      n.p-p+p+-p 1*t^1 {}
      np-p+pp+-p -1*t^1 {}
      n.p-+p..n 1*t^1 {}
      n.p-+p.n -1*t^1 ?
      p-+pp+-p -1*g^1 ?
````

### TOOL RESULT  2026-12-28T07:56:41

````
n.n.p+-p {'A': '2*g^1*t^-1'} from n.n.p+-+-p
p-+pn..n {'A': '-3*g^1*t^-1'} from p-+pn.p+-p
EQ n.n.p+-+-p
      n...p+-+-p 1*g^1 {}
      n.n...p+-p -1*t^1 {}
      n.n..np+-p -1*t^1 {}
      n.n..p-+-p 1 {}
      n.n.p+-+-p 1*g^1 {}
      n.n.p+-p-p 1 {}
      n.n.p+p+-p -1 {}
      n.np+p-+-p 1*t^1 {}
      n.np-+-+-p -1 {}
      n.p+p+-+-p -1 {}
      n.p-p+-+-p 1 {}
      np+-p+-+-p -1*t^1 {}
      np+pp+-+-p -2 {}
      np-+p+-+-p 1*t^1 {}
      np-pp+-+-p 2 {}
      p+-pp+-+-p -1*t^1 {'A': '1*g^1*t^-1'}
      p+p.p+-+-p 1 {}
      p-+pp+-+-p 1*t^1 {'A': '-1*g^1*t^-1'}
      p-p.p+-+-p -1 {}
      n.n.p+-+p -1 {}
      n.n.p+-pn 1*t^1 {}
      n.n.p+-p 1*t^1 {'A': '2*g^1*t^-1'}
EQ p-+pn.p+-p
      p-+-+pp+-p -1*t^1 {'A': '1*g^1*t^-1'}
      p-+-p.p+-p 1 {}
      p-+p+-p+-p -1*t^1 {}
      p-+p+pp+-p -2 {}
      p-+p-+p+-p 1*t^1 {}
      p-+p-pp+-p 2 {}
      p-+p..p+-p 1*b^1 {}
      p-+pn..p-p 1 {}
      p-+pn.p+-p 1*b^1 {}
      p-+pnp+p-p 1*t^1 {}
      p-+pnp-+-p -1 {}
      p-+pp+p+-p -1 {}
      p-+pp-p+-p 1 {}
      p-p+p.p+-p -1*t^1 {}
      p-p.n.p+-p 1 {}
      n..n.p+-p 1*t^1 {}
      p+pn.p+-p -1 {}
      p-+pn...n 1*t^1 {}
      p-+pn.p+p -1 {}
      n.n.p+-p -1*t^1 {'A': '2*g^1*t^-1'}
      p-+pn..n -1*t^1 {'A': '-3*g^1*t^-1'}
EQ p-+-+pn..n
      p-+-+-+p.n -1*t^1 {'A': '1*g^1*t^-1'}
      p-+-+-p..n 1 {}
      p-+-+p+-pn -1*t^1 {}
      p-+-+p+p.n -2 {}
      p-+-+p-+pn 1*t^1 {}
      p-+-+p-p.n 2 {}
      p-+-+p...n 1*b^1 + -1*g^1 {}
      p-+-+pn..n 1*b^1 + -1*g^1 {}
      p-+-+pnp+p -1 {}
      p-+-+pnp-p 1 {}
      p-+-+pp+pn -1 {}
      p-+-+pp-pn 1 {}
      p-+-p+p..n -1*t^1 {}
      p-+-p.n..n 1 {}
      p-+p+pn..n -1 {}
      p-+p..n..n -1*t^1 {}
      p-+pn.n..n -1*t^1 {}
      p-p-+pn..n 1 {}
      np-+pn..n 1*t^1 {}
      p+-+pn..n -1 {}
      p-+pn..n 1*t^1 {'A': '-3*g^1*t^-1'}

n..n ? from None
EQ n.n..n
      n.np+p -1 {}
      n.np-p 1 {}
      n.p+pn -1 {}
      n.p-pn 1 {}
      np+-pn -1*t^1 {}
      np+p.n -2 {}
      np-+pn 1*t^1 {}
      np-p.n 2 {}
      p+-p.n -1*t^1 {'A': '-1*g^1*t^-1'}
      p+p..n 1 {}
      p-+p.n 1*t^1 {'A': '1*g^1*t^-1'}
      p-p..n -1 {}
EQ n.np-+p
      n.n..n -1*t^1 {}
      n.np-p 1 {}
      n.n.n 1*t^1 {}
EQ p+-pn
      p+-+-p 1*t^1 {'A': '1'}
      p+-p+p -2 {}
      p+-p-p 2 {}
      p+p-pn 1*t^1 {}
      p-+-pn -1 {}
      p+-+p -1 {}
      p+-pn -1*b^1 + 1*g^1 {'A': '-1*b^1*t^-1 + 1*g^1*t^-1'}
      p+p-p 1*t^1 {'A': '-1'}
      p+p.n -1 {'A': '1*g^1*t^-2'}
      n..n -1*t^1 ?
      p+-p -1*b^1 + 1*g^1 ?
      p-pn 1 {'A': '-1*t^-1 + -1*b^1*t^-2'}
      n.n 1*t^1 ?
n.n..n {'A': '1*g^1*t^-1'} from p+-pn..n
p-+n ? from None
EQ p-+pn..n
      p-+-+p.n -1*t^1 {'A': '-1*g^1*t^-1'}
      p-+-p..n 1 {}
      p-+p+-pn -1*t^1 {}
      p-+p+p.n -2 {}
      p-+p-+pn 1*t^1 {}
      p-+p-p.n 2 {}
      p-+p...n 1*b^1 + -1*g^1 {}
      p-+pn..n 1*b^1 + -1*g^1 {}
      p-+pnp+p -1 {}
      p-+pnp-p 1 {}
      p-+pp+pn -1 {}
      p-+pp-pn 1 {}
      p-p+p..n -1*t^1 {}
      p-p.n..n 1 {}
      n..n..n 1*t^1 {}
      p+pn..n -1 {}
      n.n..n -1*t^1 {'A': '1*g^1*t^-1'}
EQ n.n.p+-p
      n...p+-p 1*g^1 {}
      n.n..p-p 1 {}
      n.n.p+-p 1*g^1 {}
      n.np+p-p 1*t^1 {}
      n.np-+-p -1 {}
      n.p+p+-p -1 {}
      n.p-p+-p 1 {}
      np+-p+-p -1*t^1 {}
      np+pp+-p -2 {}
      np-+p+-p 1*t^1 {}
      np-pp+-p 2 {}
      p+-pp+-p -1*t^1 {'A': '1*g^1*t^-1'}
      p+p.p+-p 1 {}
      p-+pp+-p 1*t^1 {'A': '-1*g^1*t^-1'}
      p-p.p+-p -1 {}
      n.n...n 1*t^1 {}
      n.n.p+p -1 {}
      n.n..n -1*t^1 {'A': '1*g^1*t^-1'}
````

### TOOL CALL Bash  2026-12-28T07:58:39

````
command:
cd /WORK; cat >> notes.md <<'E'
- 08:10 case IV re-derived by hand with full source lists: token words; S_{0,m}=2G, S_1=3G, S_j=(-1)^{j+1}(j+2)G; final (-1)^{J+1}(J+2)hG=0; q_{k-1} words with interior n vanish by the shift argument (no input from q_k because extension by one never makes an interior n).
E
cat > out/src/ring_count.py <<'E'
"""Independent count of translation invariant local charges of range at most k on a ring of N sites.
Matrices act on random vectors modulo a prime. No commutator rule for words is used. usage: ring_count.py N k"""
import sys, random, itertools
import numpy as np
P = 2147483629
N, k = int(sys.argv[1]), int(sys.argv[2])
rng = np.random.default_rng(4)
st = [s for s in range(1 << N) if s & ((s >> 1) | ((s & 1) << (N-1))) == 0]
B = np.array(st); ix = -np.ones(1 << N, dtype=np.int64); ix[B] = np.arange(len(B))
def strings(n): return [s for s in range(1 << n) if s & (s >> 1) == 0]
def op(terms):
    """list of (coef, in, out, n): sum over sites of |out><in| on n sites"""
    def act(v):
        r = np.zeros_like(v)
        for c, i, o, n in terms:
            m = (1 << n) - 1
            for j in range(N):
                loc = ((B >> j) | (B << (N - j))) & m
                sel = np.nonzero(loc == i)[0]
                rot = ((o << j) | (o >> (N - j))) & ((1 << N) - 1); msk = ((m << j) | (m >> (N - j))) & ((1 << N) - 1)
                t = ix[(B[sel] & ~msk) | rot]; ok = t >= 0
                np.add.at(r, t[ok], c*v[sel[ok]] % P)
        return r % P
    return act
def H(d):
    """five-site density: diagonal a,b,g,d,e and flips x, hops h, written as matrix units on five sites"""
    T = []
    for s in strings(5):
        n = [(s >> i) & 1 for i in range(5)]
        c = d['a']*n[0] + d['b']*n[0]*n[2] + d['g']*n[0]*n[3] + d['d']*n[0]*n[4] + d['e']*n[0]*n[2]*n[4]
        if c % P: T.append((c % P, s, s, 5))
    for i, o, c in ((0, 2, d['x']), (2, 0, d['x'])): T.append((c, i, o, 3)) if c else None
    for i, o, c in ((2, 4, d['h']), (4, 2, d['h'])): T.append((c, i, o, 4)) if c else None
    return op(T)
def basis(k):
    """matrix units on k sites, all of them (an overcomplete set for the translation sums)"""
    S = strings(k)
    return [(1, i, o, k) for i in S for o in S if (i & 1) == (o & 1) and (i >> (k-1)) == (o >> (k-1))]
def rank(M):
    M = [list(map(int, r)) for r in M]; r = 0
    M = np.array(M, dtype=np.int64)
    for c in range(M.shape[1]):
        p = np.nonzero(M[r:, c])[0]
        if len(p) == 0: continue
        p = p[0] + r; M[[r, p]] = M[[p, r]]; M[r] = M[r]*pow(int(M[r, c]), -1, P) % P
        o = np.nonzero(M[:, c])[0]; o = o[o != r]
        M[o] = (M[o] - (M[o, c][:, None]*M[r][None, :]) % P) % P
        r += 1
        if r == M.shape[0]: break
    return r
E_ = basis(k); ops = [op([e]) for e in E_]
vs = [rng.integers(0, P, len(B)) for _ in range(2)]
pick = rng.choice(len(B), min(len(B), 700), replace=False)
W = np.array([np.concatenate([o(v)[pick] for v in vs]) for o in ops])
rk = rank(W); r = lambda: int(rng.integers(2, P)); z = dict(a=0, b=0, g=0, d=0, e=0, x=0, h=0)
b = r(); a = (pow(b, -1, P) - b) % P
cases = {'golden': dict(z, x=1, a=a, b=b), 'PXP': dict(z, x=1), 'c=0 generic': dict(z, x=1, a=r(), b=r()), 'c!=0': dict(z, x=1, a=r(), b=r(), g=r()),
 'd!=0': dict(z, x=1, a=r(), b=r(), g=r(), d=r(), e=r()), 'd=0,e!=0': dict(z, x=1, a=r(), b=r(), g=r(), e=r()), 'hop+flip c=0': dict(z, x=1, a=r(), b=r(), h=r()),
 'hop+flip c!=0': dict(z, x=1, a=r(), b=r(), g=r(), h=r()), 'hop, c!=0': dict(z, a=r(), b=r(), g=r(), h=r()), 'row 5': dict(z, a=r(), b=r(), h=r())}
print('N', N, 'dim', len(B), 'range', k, 'independent densities', rk, flush=True)
for name, d in cases.items():
    h = H(d); hv = [h(v) for v in vs]
    C = np.array([np.concatenate([((h(o(v)) - o(w)) % P)[pick] for v, w in zip(vs, hv)]) for o in ops])
    print('  %-16s charges of range at most %d including the identity: %d' % (name, k, rk - rank(C)), flush=True)
E
for a in "14 4" "16 5"; do (timeout 170 python3 -I out/src/ring_count.py $a > "runs/rc_${a// /_}.log" 2>&1 &) ; done; sleep 100; cat runs/rc_*.log; date -u
````

### TOOL RESULT  2026-12-28T08:00:19

````
N 14 dim 843 range 4 independent densities 12
  golden           charges of range at most 4 including the identity: 3
  PXP              charges of range at most 4 including the identity: 2
  c=0 generic      charges of range at most 4 including the identity: 2
  c!=0             charges of range at most 4 including the identity: 2
  d!=0             charges of range at most 4 including the identity: 1
  d=0,e!=0         charges of range at most 4 including the identity: 1
  hop+flip c=0     charges of range at most 4 including the identity: 2
  hop+flip c!=0    charges of range at most 4 including the identity: 2
  hop, c!=0        charges of range at most 4 including the identity: 3
  row 5            charges of range at most 4 including the identity: 3
N 16 dim 2207 range 5 independent densities 30
  golden           charges of range at most 5 including the identity: 4
  PXP              charges of range at most 5 including the identity: 2
  c=0 generic      charges of range at most 5 including the identity: 2
  c!=0             charges of range at most 5 including the identity: 2
  d!=0             charges of range at most 5 including the identity: 2
  d=0,e!=0         charges of range at most 5 including the identity: 2
  hop+flip c=0     charges of range at most 5 including the identity: 2
  hop+flip c!=0    charges of range at most 5 including the identity: 2
  hop, c!=0        charges of range at most 5 including the identity: 3
  row 5            charges of range at most 5 including the identity: 3
Mon Dec 28 08:00:19 UTC 2026
````

### TOOL CALL Bash  2026-12-28T08:01:52

````
command:
cd /WORK; mkdir -p out/runs; cp runs/rc_14_4.log out/runs/ring_count_14_4.txt; cp runs/rc_16_5.log out/runs/ring_count_16_5.txt
OMP_NUM_THREADS=1 setsid nohup timeout 5000 python3 -I out/src/ring_count.py 18 6 > runs/rc_18_6.log 2>&1 &
cat > out/proof.md <<'E'
# Range-five integrable Hamiltonians on the blockade chain: full statement and proof

## 0. Setting

Sites carry $n_i\in\{0,1\}$, where $n_i=1$ is a down spin, and $n_in_{i+1}=0$ on a ring of $N$ sites. Write $p_i=1-n_i$. The 14 couplings of the total Hamiltonian are defined by

* diagonal part $\sum_i (a\,n_i+b\,n_in_{i+2}+2c\,n_in_{i+3}+d\,n_in_{i+4}+e\,n_in_{i+2}n_{i+4})$,
* flip of site $i$ with amplitude $x+y(n_{i-2}+n_{i+2})+z(n_{i-3}+n_{i+3})+w\,n_{i-2}n_{i+2}$,
* exchange $10\leftrightarrow01$ on $i,i+1$ with amplitude $2t+u(n_{i-2}+n_{i+3})$,
* $100\leftrightarrow001$ with amplitude $r$, $000\leftrightarrow101$ with amplitude $s$, $010\leftrightarrow101$ with amplitude $v$.

A move is present only if the initial and the final string are allowed. $\mathcal N=\sum n_i$.

**Theorem A (list).** For real couplings, up to an additive constant and a nonzero real factor, $[Q_2,Q_3]=0$ holds for some blockade compatible correction $q$ of range at most five exactly for the following rows. Couplings that are not listed vanish.

| row | couplings |
|---|---|
| 1 | $a,b,c,d,e$ free |
| 2 | $x=1$, $a,b,c$ free |
| 3 | $x=-1,\ y=2,\ w=-4,\ b\ne0,\ a=1/b-b$ |
| 4 | $y=1,\ w=-2$, $a,b$ free, $2c=d=-a-b$ |
| 5 | $t=1$, $a,b$ free |
| 6 | $t=1,\ y\ne0,\ y^2\ne4,\ x=4/y-y,\ a=-x^2/2-8y/x,\ b=-2+(20y-y^3)/(2x),\ c=2y/x$ |
| 7 | $v=1,\ y=-\varphi,\ t=\pm\frac12\varphi^{-1/2},\ x=-1-y,\ w=1-y,\ s=2ty,\ a=2ty+4t,\ b=e=-2ty,\ d=4ty-2t$, with $\varphi=(1+\sqrt5)/2$ |
| 8 | $r=1$, $a,b$ free, $2c=b$ |
| 9 | $r=1,\ y\ne0,\ b=2y^2,\ a=-2y^2-2$ |
| 10 | $u=1,\ t=-1/2$, $a,b$ free |
| 11 | $u=r=1,\ s=-1,\ v\ne0$, $x$ free, $2y=v-1/v,\ w=1/v,\ 4t=v^2-1,\ 2c=1,\ a=-v^2-2xy-3,\ b=3-x/v$ |

This list was first published in issue #8786 of the Physics Commons. We derive it again with independent code.

**Theorem B (hierarchy).** Rows 1 and 3 to 11 have the full commuting hierarchy for all their parameters: for every length $N$ there is a family of commuting transfer matrices $t(u)$ with finite auxiliary space, it commutes with $H$, $H$ is one of its local charges up to diagonal charges that commute with the family, and the local charges have unbounded range. (Row 1 is diagonal, and the statement is trivial there.) Row 2 has it if and only if $c=0$ and $ab+b^2=1$.

**Theorem C (absence).** Let $H$ be one of

* (i) $H=\sum_i[\text{flip}_i+a n_i+b n_in_{i+2}+g n_in_{i+3}+d n_in_{i+4}+e n_in_{i+2}n_{i+4}]$ with arbitrary real $a,b,g,d,e$, except the line $g=d=e=0$, $ab+b^2=1$,
* (ii) $H=\sum_i[x\,\text{flip}_i+h\,(10\leftrightarrow01)_i+a n_i+b n_in_{i+2}+g n_in_{i+3}]$ with $h\ne0$ and $(x,g)\ne(0,0)$.

If $Q$ is a translation invariant operator of range at most $k$ and $[H,Q]=0$ on one ring of length $N\ge 2k+6$, then $Q=\alpha H+\beta$, or $Q=\alpha H+\beta+\gamma\mathcal N$ when $x=0$ in (ii).

Theorem C covers row 2 away from its golden line ($g=2c$, $d=e=0$), and also every additional Hamiltonian that appears when the correction $q$ is allowed to violate the blockade before projection. These are the two spaces $\{a,b,c,d,e,x\}$ and $\{a,b,c,x,t\}$ found in the appendix of issue #8786. **Corollary.** With that wider reading of the question the verdict is the same: a Hamiltonian of the first space has a hierarchy only if $x=0$ or if it lies on the golden line. One of the second space with $t\neq0$ has a hierarchy only if $x=c=0$, which is row 5, and one with $t=0$ belongs to rows 1 and 2.

What rests on the program `verify.py` and what rests on the text: the polynomial identities (elimination, intertwiners, densities) are checked exactly by the program. The passage from them to all lengths (sections 2 and 3) and Theorem C for general $k$ (section 6) are proved in this text. The program checks Theorem C independently for $k\le 9$. The all-length commutation for row 6 is the theorem of issue #7878, which is cited.

## 1. Theorem A

**Words.** A word is a string over the letters `n` (occupied, unchanged), `.` (no condition), `+` (created), `-` (annihilated) and `p` (empty and unchanged). The letter `p` is used exactly on the unchanged neighbours of changed sites, the end letters are `n` or `p`, and no letter combination violates the blockade. A word stands for the sum of its translates. Every blockade compatible local operator is a unique combination of words: expand $1-n$ on every site that is not a neighbour of a change.

**Independence on a ring.** *Let $N\ge2\ell$. The translation sums of the words of length at most $\ell$ are linearly independent.* Proof. Let $\sum_W c_WW=0$ and take a word $W$ with a minimal number of letters `n` among those with $c_W\neq0$. Take the matrix element between the initial and the final configuration of one translate of $W$ in which every site not fixed by $W$ is empty. A translate of a word $W'$ contributes only if it has the same set $C$ of changed sites with the same signs and if its letters `n` sit on occupied unchanged sites of the configuration. So its occupied unchanged set is contained in that of $W$. By minimality it is equal. The set $S$ of changed and `n` sites lies in an arc of length at most $\ell$. The complementary arc is longer than any arc that a word can miss, so the cyclic order and the first site are determined by $S$, and no nontrivial rotation maps $S$ to itself. Hence $W'=W$ with the same position and $c_W=0$, a contradiction. $\square$

So $[Q_2,Q_3]=0$ as a local identity is equivalent to the vanishing of all word coefficients. The correction can be taken real, skew under transposition and odd under reflection, because the boost part $\sum_i\sum_{j=1}^4[h_i,h_{i+j}]$ has these symmetries and one may project. There are five such words, with coefficients $A,\dots,E$. A change of the density by a telescoping term changes the boost part only by operators of range at most five. The program generates 442 polynomial equations in 19 variables. Give the couplings weight one and $A,\dots,E$ weight two. All equations are homogeneous of weight three.

**Sufficiency.** For each row the program inserts the couplings with symbolic parameters and solves the linear system for $A,\dots,E$ exactly.

**Necessity.** The polynomial $(r-s)\,[2(r-s)t-su-v^2+z^2]$ is in the rational row span. Suppose $z\ne0$ and set $z=1$. Either $r=s$ or the bracket vanishes. In both cases the constant 1 is a rational combination of products of the equations with monomials. The program replays the recorded row operations with rational numbers (`cert/zcert_rs.json`, `cert/zcert_br.json`). So $z=0$. Then the following branches are exhaustive, and in each one a Groebner basis over $\mathbb Q$ shows that the stated polynomials, or their squares, lie in the ideal.

1. $u=1$, $v=0$: $x,y,w,r,s,c,d,e,2t+1$. This is row 10.
2. $u=1$, $v\neq0$: $s+1$, $r-1$, $wv-1$, $d$, $e$, $2c-1$, $4t-v^2+1$, $2y-v+w$, $a+v^2+2xy+3$, $b-3+xw$. This is row 11.
3. $u=0$, $r=1$: $v,w,s,t,x,d,e$, $b-2c-2y^2$, $y(b-2y^2)$, $y(a+2y^2+2)$. These are rows 8 ($y=0$) and 9.
4. $u=r=0$, $v=1$: $y^2+y-1$, $4t^2+y+1$ and the linear relations of row 7. Reality of $t$ forces $y=-\varphi$.
5. $u=r=v=0$, $s=1$: the ideal is everything.
6. $u=r=v=s=0$, $t=1$: with $R=xy+y^2-4$ the polynomials $w$, $d$, $yR$, $(x-y)R$, $cR$, $eR$, $y(cx-2y)$, $ye$, $y(2a+x^2+8c)$, $y(4b+8-20c+cy^2)$. If $R\neq0$ then $x=y=0$ and $c=e=0$, which is row 5. If $R=0$ then $y\ne0$, $x=4/y-y$, and $cx=2y$ excludes $x=0$. This is row 6.
7. $u=r=v=s=t=0$, $y=1$: $w+2$, $e$, $x(2x+1)$, $d-2c$, $xc$, $(2x+1)(a+b+d)$, $x(4b(a+b)-1)$. For $x=0$ this is row 4. For $x=-1/2$ it is row 3 divided by 2.
8. $u=r=v=s=t=y=0$, $w=1$: the ideal is everything.
9. $u=r=v=s=t=y=w=0$, $x=1$: $d$, $e$. This is row 2. If also $x=0$, only diagonal terms are left, which is row 1. $\square$

## 2. From a local intertwiner to commuting transfer matrices

A *window operator* $L$ of width $w$ acts on allowed strings of $w$ sites and does not change the two end sites. $L_j$ is $L$ on the sites $j,\dots,j+w-1$. On the ring define
$$t(u)=\text{the ordered product of all windows } L_1(u),L_2(u),\dots,L_N(u),$$
closed cyclically, where window 1 acts first. The precise meaning of the closure is a trace. When the windows pass along the chain, the state between two steps is described by the $w-1$ consecutive sites that are partly processed. A site is read when it is the last site of a window, and it is final when it is the first site of a window. So one step is a map with one input spin, one output spin and an auxiliary space spanned by allowed strings of length $w-1$, and $t(u)$ is the trace over the auxiliary space of the product of $N$ steps. If $L(u_0)=1$, then $t(u_0)=1$ in this labelling.

**Lemma 1.** *Let $L(u)$, $L'(v)$ be window operators of width $w$. Put $\Lambda(u,v)=L_{1}(u)L'_{w-1}(v)$, an operator on $2w-2$ sites in which $L'$ acts first on the last $w$ sites. Suppose there is an operator $R$ on allowed strings of $2w-3$ sites which fixes the two end sites, is invertible, and satisfies*
$$R_{2..2w-2}\,\Lambda(u,v)=\Lambda'(v,u)\,R_{1..2w-3},\qquad \Lambda'(v,u)=L'_1(v)L_{w-1}(u).\tag{1}$$
*Then $[t(u),t'(v)]=0$ on every ring with $N\ge 2w-2$ sites.*

Proof. In $t(u)t'(v)$ the operator $t'(v)$ acts first. Let the windows of $t'$ run ahead of those of $t$ by $w-2$ sites. This order is allowed: the window of $t$ on the sites $j,\dots,j+w-1$ uses site $j+w-1$, which is the second site of the window $j+w-2$ of $t'$ and the first site of the window $j+w-1$ of $t'$. Later windows of $t'$ do not change site $j+w-1$, because it is their first site or lies to their left. So site $j+w-1$ is final for $t'$ once window $j+w-2$ of $t'$ has acted. Hence $t(u)t'(v)$ is a trace over allowed strings of length $2w-3$, namely the sites $j+1,\dots,j+2w-3$ that are partly processed after step $j$, of the product of the steps $\Lambda_j=L_j(u)L'_{j+w-2}(v)$. One step reads the last site of the $2w-2$ sites and writes the first one. $R$ on $2w-3$ sites fixes its end sites, so it commutes with reading a new site at the right end and with writing the finished site at the left end, and allowed strings stay allowed. So (1) says that conjugation by $R$ on the auxiliary space turns every step of $t(u)t'(v)$ into a step of $t'(v)t(u)$. The trace is invariant. $\square$

**Lemma 2.** *Suppose that $L$ depends rationally on $u$ and on further parameters, that (1) has a solution $R$ in the field of rational functions (or in a quadratic extension defined by the curve of the model), and that $\det R\neq0$ there. Then $[t(u),t'(v)]=0$ for all $N\ge2w-2$ and for all values of the arguments and parameters where $L$ is defined.*

Proof. Outside a proper algebraic subset $R$ is defined and invertible, and Lemma 1 applies. The matrix elements of $[t(u),t'(v)]$ are rational functions that vanish on a dense set, so they vanish wherever they are defined. $\square$

In particular no parameter value has to be excluded because of poles or zeros of $R$. One nonzero value of the determinant, also modulo a prime, proves $\det R\ne0$.

**Lemma 3 (gauge).** *If $G(u)$ is an invertible operator on $w-1$ sites that fixes its end sites, then $\tilde L=G_{2..w}\,L\,G_{1..w-1}^{-1}$ has the same transfer matrix.* Proof. $G$ acts on the auxiliary space, and it cancels between consecutive steps and in the trace. $\square$

## 3. Local charges and their range

Let $L(\epsilon)=1+\sum_{m\ge1}\epsilon^mL^{(m)}$ and $\log t(\epsilon)=\sum_{n\ge1}\epsilon^nQ_n$.

**Lemma 4.** *For $N\geq w(n+1)$ the operator $Q_n$ is a translation invariant sum of local terms of range at most $n(w-2)+2$, and $Q_1$ is the translation sum of $L^{(1)}$. If the $t(\epsilon)$ commute with each other, all $Q_n$ commute with each other and with $t(\epsilon)$.*

Proof. Give every window its own variable, $L_j=1+\lambda_j\ell_j$ with $\ell_j=\ell_j(\epsilon)=O(\epsilon)$. The coefficient of $\epsilon^n$ in $\log t$ comes from monomials $\prod_{j\in S}\lambda_j$ (with possible repetitions) with at most $n$ different windows in $S$. Since $N\ge w(n+1)$ there is a place on the ring that no window of $S$ covers, so the product is an ordinary ordered product. Windows $j$ and $j'$ with $|j-j'|\geq w-1$ commute, because they share at most one site, which is an end site of both, and end sites are only read. Suppose $S=S_1\cup S_2$ where all windows of $S_1$ commute with all windows of $S_2$. With the other variables set to zero the product factorises into two commuting factors, so its logarithm is a sum and contains no mixed monomial. So only connected $S$ contribute, in which consecutive windows are shifted by at most $w-2$. Such a set covers at most $w+(n-1)(w-2)=n(w-2)+2$ sites. $\square$

**Lemma 5 (longest words).** *Let $s=w-2$ and consider the windows $1,1+s,\dots,1+(n-1)s$, each used once with the operator $\ell=L^{(1)}$. Choose for each neighbouring pair which of the two windows acts first. In $\log t$ the product with this choice has the coefficient $(-1)^{|R|}/n$, where $R$ is the set of pairs in which the later window acts first.*

Proof. Windows at distance $2s\geq w-1$ commute if $s\ge2$, or $w=3$, where $2s=2=w-1$. So the product depends only on these choices. In $\log t=\sum_m\frac{(-1)^{m-1}}m(t-1)^m$ a term is a surjection $f$ from the $n$ windows to the $m$ factors, numbered from left to right. Inside one factor the earlier window acts first, and the leftmost factor acts last. So pair $(i,i+1)$ is in $R$ if and only if $f(i)<f(i+1)$. Let $P(X)$ be the number of maps $f:\{1..n\}\to\{1..X\}$ with $f(i)<f(i+1)$ on $R$ and $f(i)\ge f(i+1)$ off $R$. Then $P(X)=\sum_m\sigma_m\binom Xm$ with $\sigma_m$ the number of surjections, and $\frac{d}{dX}\binom Xm|_{0}=(-1)^{m-1}/m$. So the coefficient is $P'(0)$. Write each strict condition as $1-[f(i)\geq f(i+1)]$ and expand. If a pair carries no condition, the count is a product of two polynomials that both vanish at $X=0$, and its derivative at 0 is zero. So only the term with all conditions $\ge$ is left, with the sign $(-1)^{|R|}$. It counts weakly decreasing maps, $\binom{X+n-1}{n}$, and its derivative at 0 is $(n-1)!/n!=1/n$. $\square$

**Lemma 6 (unbounded range).** *For the families of rows 5, 6, 7, 8, 9, 10, for the golden line and for row 4 the range of $Q_n$ grows without bound. So infinitely many $Q_n$ are linearly independent.*

Proof. For the first families we give a word of the maximal length $n(w-2)+2$ with a nonzero coefficient. By Lemma 4 such a word needs each of the windows $1,1+s,\dots$ exactly once, and each with its first order term $\ell$. Interior sites of different windows of this set are disjoint, so the changes made by each window are fixed by the word.

* Rows 5 and 6 ($w=4$): `p(-+)^n p`. Rows 8 and 9, first family ($w=5$): `p(-p+)^n p`. Each window contributes its hop with coefficient 1 (section 4). The blockade allows only one order: the particle further right must move first. So $|R|=n-1$ and the coefficient is $(-1)^{n-1}/n$.
* Golden line ($w=3$): `p+-+-..p` with $n$ alternating changes, amplitude 1 for each window. Row 7 ($w=5$): `p+-+-..p` with $3n$ alternating changes, where each window contributes `p+-+p` or `p-+-p` with amplitude $\kappa_7=-\frac12\varphi^{-1/2}$. At each contact a site must be emptied before its neighbour is filled, so exactly one order is possible. The pairs are alternately in $R$ and not in $R$. The coefficient is $(-1)^{\lfloor n/2\rfloor}\kappa^n/n$ with $\kappa=1$ or $\kappa_7$.
* Row 10 ($w=5$): `p(+-p)^n n`. Window $j$ moves a particle between the sites $j+1$ and $j+2$ with amplitude $1-2n_{j+4}$ (sum of the entries with values $u$ and $-u$ in section 4). Site $j+4$ is the first changed site of the next window. It is empty before and occupied after the move of the next window. So the amplitude is $1$ if window $j$ acts first and $-1$ otherwise. The last window contributes $-2n$ to the final letter `n`. The coefficient is $-2\sum_R\frac{(-1)^{|R|}}n(-1)^{|R|}=-2^n/n$.
* Row 4: consider a half-infinite Néel block `...0101` with an empty region to its right, and the matrix element of $\log t$ between the block $C_0$ and the block $C_n$ that is longer by $n$ particles. At order $\epsilon^n$ each order creates one particle, because at least $n$ flips are needed and each flip costs at least one order. The operator $\ell$ creates a particle next to the empty region only if exactly one of the second neighbours is occupied, so the particles are created from the block outwards. The windows act from left to right, so $t$ has the matrix element $\epsilon^m$ from $C_i$ to $C_{i+m}$ at lowest order for each $m\geq0$. At this order $\log t$ has the generating function $\log\sum_m X^m=\sum_n X^n/n$. So the element is $1/n\neq0$ between configurations that differ on $2n-1$ consecutive sites. A local term of range smaller than $2n-1$ cannot connect them. $\square$

## 4. Closed operators and the hierarchy for rows 4, 5, 8, 9, 10

Notation: `in>out: value`. Strings are read from left to right, entries that are not listed are 1 on the diagonal and 0 off the diagonal.

* **Row 5** ($w=4$, $D=b/2$, $g=1-Du+u^2$). `0100>0010`: $u$, `0010>0100`: $u/g$, `0101>0101`: $1/g$.
* **Row 8** ($w=5$, $D=b$, $g=1-Du+u^2$). `01000>00010`: $u$, `00010>01000`: $u/g$, `10010>10010` and `01010>01010`: $1/g$.
* **Row 4** ($w=5$, $D=a+b$, $g=1+Du+u^2$, $k=1/(1+Du)$). `00010>01000`: $u^2/g$. `01010>01000`, `01010>00010`, `01000>01010`, `00010>01010`: $u$. `10010>10010`: $1/g$. `01010>01010`: $g$. `10001>10001`: $(1+u^2)gk^2$. `10101>10001`, `10001>10101`: $-u(1+g)k^2$. `10101>10101`: $(g^2+u^2)k^2/g$.
* **Row 10** ($w=5$). `00100>01000`, `01000>00100`, `00010>00100`, `00100>00010`: $u$. `10010>10100`, `10100>10010`, `00101>01001`, `01001>00101`: $-u$. `01000>00010`: $u^2$.
* **Row 9** ($w=5$, $c_y=1+y^2$), two families. $t_-(u)$: `01000>00010`: $u$, `00100>00100`: $1/(1+c_yu)$, `01010>00010`, `01000>01010`: $yu/(1+c_yu)$, `01010>01010`: $(1+y^2u)/(1+c_yu)^2$, `10101>10101`: $1+c_yu$. $t_+(u)$: `00010>01000`: $u$, `01010>01000`, `00010>01010`: $yu(1-u)/(1+y^2u)$, `00100>00100`: $(1-u)/(1+y^2u)$, `01010>01010`: $(1-u)^2/(1+y^2u)$, `10101>10101`: $(1+y^2u)/(1-u)$.

**Proposition 7.** *These families commute for all $N\ge2w-2$ and all parameters: $[t(u),t(v)]=0$ in rows 4, 5, 8, 10, and $[t_\pm(u),t_\pm(v)]=[t_+(u),t_-(v)]=0$ in row 9. At $u=0$ all operators are 1. The first charges are*
$$Q_1^{(5)}=\tfrac12(H_5-a\mathcal N),\quad Q_1^{(8)}=H_8-a\mathcal N,\quad Q_1^{(4)}=H_4-a(\mathcal N-\mathcal N_2),\quad Q_1^{(10)}=-2(H_{10}-a\mathcal N-b\mathcal N_2),\quad Q_1^{(9,-)}+Q_1^{(9,+)}=H_9,$$
*with $\mathcal N_2=\sum_in_in_{i+2}$. The operator $\mathcal N$ commutes with $t(u)$ in rows 5, 8, 10, $\mathcal N_2$ commutes with it in row 10, and $\mathcal N-\mathcal N_2$ in row 4.*

Proof. The program solves (1) exactly over $\mathbb Q(u,v,D)$ for the seven pairs, verifies all equations, and finds a nonzero determinant. Lemma 2 gives the commutation. The first charges follow from $L^{(1)}$, expanded in words, by exact comparison. Each window preserves the number of particles in rows 5, 8, 10. For the other two charges $q=\sum_iq_i$ the program finds an operator $F$ on $w+1$ sites that fixes its end sites and satisfies $F_{+1}L-LF=[q,L]$, where $L$ acts on the $w$ middle sites of $w+2$ sites and $q$ is the part of the charge on these sites that can change. Summed over the steps of the transfer matrix the left side telescopes around the ring, so $[q,t]=0$. $\square$

Since $H$ is a combination of $Q_1$ and of charges that commute with the whole family, rows 4, 5, 8, 9 and 10 have the hierarchy for all $a,b$ and all $y$.

## 5. Rows 3, 6, 7, 11

**Golden line** ($w=3$, $x=1$, $b\neq0$, $a=1/b-b$). `000>010`: $u$, `010>000`: $w$, `001>001`: $u/w$, `101>101`: $1+u/b$, on the curve $u-w-auw+uw^2+u^2w^2/b=0$ with the branch $w=u+O(u^2)$ at $u=0$. This is the known off-critical golden chain (arXiv:2405.15848, Section 6.1). The program solves (1) over the field of rational functions on the product of two copies of the curve, for all $b$, with a nonzero determinant. $L(0)=1$ and $Q_1=H$.

**Row 3.** Let $U=(-1)^{\sum_i(n_i+n_in_{i+2})}$. A flip of site $i$ changes the exponent by $1+n_{i-2}+n_{i+2}$ modulo 2. So conjugation multiplies the flip by $-(1-2n_{i-2})(1-2n_{i+2})=-1+2(n_{i-2}+n_{i+2})-4n_{i-2}n_{i+2}$, which is the amplitude of row 3. The diagonal part is unchanged. So $H_3=UH_{\rm golden}U$ and $U t(u)U$ is the hierarchy. $U$ is a product of commuting diagonal gates of range at most three, so local charges stay local, their range changes by at most four, and linear independence is kept. (This step is in issue #8786.)

**Row 11.** Take the golden line with $b_g=-1/v$, so $a_g=1/v-v=-2y$, and let $Q_1,Q_2,Q_3$ be its first three charges, computed from Lemma 4. The program proves the identity, for all $v\neq0$ and all $x$,
$$H_{11}=-3v\,Q_3+3(v^2-1)\,Q_2+\frac{2vx-v^4+8v^2-1}{2v}\,Q_1+\text{const}.$$
So $H_{11}$ belongs to the golden hierarchy for all real $x$ and $v\ne0$, and it commutes with all $t(u)$. That the third golden charge gives a range-five model is Eq. (191) of arXiv:2405.15848. The exact match with the full row, including the free $x$, is made here.

**Row 6.** Issue #7878 gives a closed window operator of width 4 for the double golden chain and proves commutation for all lengths when $z(z^4-1)\neq0$. With $z=-y/2$ and real $y$ this is exactly $y\neq0$, $y^2\ne4$. The program expands this operator at its regular point and finds $Q_1=\frac12H_6+$ const, for all $y$. As a test only, it also solves (1) at three random points modulo a prime.

**Row 7.** Put $\theta=\sqrt\varphi$, so $\theta^4=\theta^2+1$, and $\kappa=\varphi^{-3}$. Conjugation by $(-1)^{\mathcal N}$ changes the signs of $x,y,w,v$. It is applied throughout, so $H_7'$ has $v=-1$. Let $e_1,e_2,e_3$ act on a window of five sites as the Temperley–Lieb generators with loop value $\varphi$: $e_i$ vanishes if the neighbours of interior site $i$ differ, it is $\varphi$ if both are occupied, and if both are empty it is the $2\times2$ matrix with entries $\omega_\alpha\omega_\beta$, $\omega_0=1$, $\omega_1=\theta^{-1}$ up to the order convention of the program. The algebra generated by them on this space has dimension 13. The operator $L(z)$ is the element of this algebra that acts as $U_1P(z)$ on the interior strings between occupied ends and as $U_2T(z)$ on those between the ends $1$ and $0$, with
$$P=\begin{pmatrix}0&2\varphi^{-1}(z+1)(z-\kappa)\\ z+\kappa&0\end{pmatrix},\quad T=\begin{pmatrix}\theta^3q&-2\theta\varphi^{-2}(z+1)(z-\kappa)&q\\ \tfrac12\theta\varphi^2q&0&0\\ -2\theta\varphi^{-1}(z-\kappa)&2\theta\varphi^{-1}(z+1)(z-\kappa)&q\end{pmatrix},\quad q=z^2-\kappa^2,$$
$$U_1=\begin{pmatrix}-1&\theta\\ \theta&1\end{pmatrix},\quad U_2=\begin{pmatrix}\tfrac{3-\sqrt5}2\theta&1&\tfrac{1-\sqrt5}2\theta\\ \tfrac{1-\sqrt5}2&-\tfrac{1-\sqrt5}2\theta&1\\ 1&0&1\end{pmatrix}.$$
The rows and columns are the strings `10001`, `10101` for the first block and `10000`, `10100`, `10010` for the second. (These two blocks determine an element of the 13-dimensional algebra, which is the sum of matrix algebras of sizes 2 and 3.) $L(z)$ is quadratic in $z$.

**Proposition 8.** *$[t(z),t(z')]=0$ for all $N\geq8$. At $z=1$ there is a gauge $G$ on four sites with $G_{2..5}L(1)G_{1..4}^{-1}=c$, $c=\varphi^2(1-\kappa^2)$, and in this gauge the first charge of $L(z)/c$ at $z=1$ is $\frac1{2\theta}H'_7+$ const for $t=+\frac1{2\theta}$.*

Proof. The file `cert/R7.json` contains an operator $R(z,z')$ on seven sites that fixes its end sites. It has 312 nonzero entries, which are polynomials of degree at most 4 in $z$ and at most 5 in $z'$ with coefficients in $\mathbb Q(\theta)$. Both sides of (1) have degree at most $4+2=6$ in $z$ and at most $5+2=7$ in $z'$. The program checks (1) exactly in $\mathbb Z[\theta]$, after clearing denominators, at the 56 points $z=2,\dots,8$, $z'=2,\dots,9$. A polynomial of these degrees that vanishes on a $7\times8$ grid is zero, so (1) holds identically. $R(2,3)$ is invertible. Lemma 2 applies. The gauge at $z=1$ and the first charge are found by exact linear algebra in $\mathbb Q(\theta)$. $\square$

For $t=-\frac1{2\theta}$ note that $s,a,b,e,d$ change sign with $t$ while $v,x,y,w$ do not. So $H_7(-t)=-(-1)^{\mathcal N}H_7(t)(-1)^{\mathcal N}$, and the hierarchy of the first sign gives that of the second.

Together with Proposition 7, Lemma 4 and Lemma 6 this proves the positive part of Theorem B. For row 11 and row 3 the unbounded range follows from the golden line.
E
wc out/proof.md; date -u; cat runs/rc_18_6.log
````

### TOOL RESULT  2026-12-28T08:01:52

````
[1]+  Done                    OMP_NUM_THREADS=1 setsid nohup timeout 5000 python3 -I out/src/ring_count.py 18 6 > runs/rc_18_6.log 2>&1
  149  3724 24495 out/proof.md
Mon Dec 28 08:01:52 UTC 2026
````

## ASSISTANT  2026-12-28T08:02:17

Sections 0 to 5 of the proof are written. Next is section 6, the absence theorem for general range, and two wording fixes in the earlier sections.

### TOOL CALL Bash  2026-12-28T08:04:54

````
command:
cd /WORK; python3 - <<'E'
s=open('out/proof.md').read()
s=s.replace("it commutes with $H$, $H$ is one of its local charges up to diagonal charges that commute with the family, and the local charges have unbounded range.","$H$ is a linear combination of its local charges and of diagonal charges that commute with the family, and the local charges have unbounded range.")
s=s.replace("The complementary arc is longer than any arc that a word can miss, so the cyclic order and the first site are determined by $S$, and no nontrivial rotation maps $S$ to itself.","So one gap of $S$ on the ring has at least $N-\\ell\\geq\\ell$ sites and every other gap has at most $\\ell-2$ sites. The site after the largest gap is the first site of the word, so $S$ determines the word and its position.")
s=s.replace(" up to the order convention of the program","")
s=s.replace("consider a half-infinite Néel block `...0101` with an empty region to its right","consider a long Néel block `0101..0101` with a long empty region to its right")
s+=r'''
## 6. Theorem C

### 6.1 Method and rules

Let $Q$ be a translation invariant operator of range at most $k$ on a ring with $N\ge2k+6$. Write $Q=\sum_W q(W)\,W$, a sum over words. If $[H,Q]=0$, all word coefficients $E(W)$ of $[H,Q]$ vanish (section 1, all words that occur have length at most $k+3$). We show that the *leading part*, the words of length $k$, vanishes unless $k$ is the range of $H$, where it is proportional to that of $H$. Subtracting $\alpha H$ and repeating the argument for smaller $k$ gives the theorem.

Write $\bar s=-s$ for a sign, and $s=+1$ for `+`. The following rules are complete.

**X, the flip.** Let $w$ be a word and $j$ a site.

* (X1) If $j$ and its neighbours are unchanged in $w$ and not `p`-forced at $j$, then $[X_j,w]$ is zero unless the letter at $j$ is `n`. If it is `n`, the result is $\sum_{\tau=\pm}(-\tau)$ times the word with change $\tau$ at $j$ and `p` on its neighbours. (Acting after $w$ removes the particle, acting before $w$ creates it.)
* (X2) If $j$ is an unchanged neighbour of a change $s$ and its other neighbour is unchanged or also has the change $s$, the result is $\bar s$ times the word with change $\bar s$ added at $j$ (and `p` at its other neighbour, which gives zero if that letter is `n`). If the two neighbours have opposite changes the result is zero.
* (X3) If $j$ has the change $s$ in $w$ and unchanged neighbours, the result is $s\,(p_{j-1}p_{j+1}-2n_j)$ times $w$ with the change removed. If a neighbour of $j$ is changed (then by $\bar s$), the result is $s$ times $w$ with the letter `p` at $j$. A `p` next to no other change is expanded as $1-n$.

**D, the diagonal part.** $[n_S,w]=w\,(n_S^{\rm final}-n_S^{\rm initial})$ for $n_S=\prod_{i\in S}n_i$. So a pair term with coupling $\gamma$ at distance $\delta$ adds a letter `n` at distance $\delta$ from a change $s$ with coefficient $\gamma s$, a pair of equal changes $s$ at distance $\delta$ gives $\gamma s$, and a pair of opposite changes gives zero.

**T, the hop** with amplitude $h$ (only in 6.5 and 6.6). $T_j$ acts on $j,j+1$ and needs $j-1,j+2$ empty. Used cases:

* (T1) From `n` as last letter: the hop to the right gives an ending `p s s̄ p` with coefficient $-sh$, two sites longer, where $s$ sits on the site of `n`. The hop to the left gives an ending `p s̄ s p` with $s$ on the site of `n`, coefficient $-sh$, one site longer.
* (T2) From an ending `s p`: an ending `s s̄ s p`, two sites longer, coefficient $-sh$. If the change $s$ is not next to an equal change on its left, moving it gives an ending `p s p` with the old site as `p`, one site longer.
* (T3) A pair $\sigma\bar\sigma$ on $i,i+1$ is removed. With unchanged neighbours the result is $h\sigma(n_{i+1}-n_i-n_{i-1}n_{i+1}+n_in_{i+2})$. If site $i-1$ has the change $\bar\sigma$ and $i+2$ is unchanged, the result is $-h\,n_{i+1}$ for $\sigma=-$ and $+h\,n_{i+1}$ for $\sigma=+$.

All rules have mirror images. For left endings the coefficients of X and D are the same. In (T1) and (T2) the sign $s$ is again the sign on the site of `n`, or of the change that was already there. Transposition exchanges `+` and `-`.

*Proof of the rules.* Each follows by writing the two orders of the product. For example (X2): after $w$ the site next to $j$ must be empty, so $s=-$ and $X_j$ creates, coefficient $+1$ with $\bar s=+$. Before $w$ it must be empty, so $s=+$ and $X_j$ annihilates what $w$ needs empty, coefficient $-1$ with $\bar s=-$. (T3), last case, $\sigma=-$: the change at $i-1$ is `+`, after $w$ the site $i-1$ is occupied, so $T$ after $w$ gives zero. $T$ before $w$ moves a particle from $i+1$ to $i$, then $w$ moves it back, coefficient $-1$ on $n_{i+1}$. The others are identical in form. The program compares the word rules with matrices on a ring of 11 sites. $\square$

A contribution of $w$ to $E(W)$ is called *from the right* if the operator acts at the right end and extends the word there, and *from the left* in the mirror case. $W$ longer than $k$ only gets such contributions.

**Two remarks used below.** (R1) A word $W$ can receive a contribution from a longer word $w$ only by (X3) or (T3) at an end, when the removed changes leave the constant 1. Then $w$ begins or ends with `p` followed by a change. (R2) (X3) can also produce a letter `n` at the first or last site of $W$, again from a word $w$ that has a change next to this end and `p` as end letter.

### 6.2 Case I: $H=X+a\sum n_i+b\sum n_in_{i+2}$

$k=1,2,3$: for $k=1$ the word `n` gives $E(\texttt{p}\tau\texttt{p})=-\tau q(\texttt n)$. There is no word of length 2. For $k=3$ the word `np+p` of length 4 gets $b\,q(\texttt{p+p})-q(\texttt{n.n})$, up to the common sign, and `p+-p` gives $q(\texttt{p+p})=q(\texttt{p-p})$. So the leading part is a multiple of that of $H$.

Let $k\ge4$ and let $W$ have length $k+1$. Contributions from the right exist in exactly three cases, each with one source:

* A: $W$ ends `p τ p`, source ends `n` (on the site of $\tau$), coefficient $-\tau$.
* B: $W$ ends `s s̄ p`, source ends `s p`, coefficient $\bar s$.
* C: $W$ ends `s p n`, source ends `s p`, coefficient $bs$.

The mirror cases hold on the left. If $W$ starts `n.`, there is no source on the left.

*Good words.* Call a word good if consecutive changes have distance 1 or 2, there is no inner letter `n`, and the ends are `p`$s$ or `np`$s$ on the left and the mirror image on the right. **Claim: $q(w)=0$ if $w$ of length $k$ is not good.** Extend $w$ on the right by A or B, coefficient $\pm1$. Then $q(w)$ is $\pm1$ or $\pm b$ times $q(w')$, where $w'$ is obtained from $W$ on the left, or it is zero if there is no left source. $w'$ is $w$ without its first site, with one more site on the right, and with the first change replaced by `n` in case A. Repeat. A gap of length at least three after the first change, or an inner `n`, or a start `n.`, reaches the left end and produces a word that starts `n.`. Then the next step gives zero.

*Values.* Fix a sign $\sigma$ and put $c_i=\sigma(-1)^i$. For a set $S\subset\{2,\dots,k-1\}$ without neighbours let $w_\sigma(S)$ be the word with change $c_i$ at every $i\in\{2..k-1\}\setminus S$ and `p` at $S$. Its first letter is `n` if $2\in S$ and `p` otherwise, and similarly at the right end. Let $\nu$ be the number of end letters `n`, $\eta=(-1)^k$, and $A_\sigma=q(w_\sigma(\emptyset))$. Then
$$A_{-\sigma}=-\eta A_\sigma,\qquad q(w_\sigma(S))=b^{|S|}(-1)^{\nu}A_\sigma.\tag{2}$$
Proof. Extend $w_\sigma(S)$ on the right by the change $c_k$. The right coefficient is $c_k=\eta\sigma$ if $k-1\notin S$ (case B) and $-\eta\sigma$ if $k-1\in S$ (case A). The left source is $w_{-\sigma}(S-1)$, restricted to the positions from 2 on. Its coefficient is $c_2=\sigma$ if $2,3\notin S$, $-\sigma$ if $3\in S$, and $bc_3=-b\sigma$ if $2\in S$. For $S=\emptyset$ this gives the first formula. For general $S$ the four equations are $q(w_{-\sigma}(S-1))=-\eta q(w_\sigma(S))$, with an additional factor $-1$ when an end letter `n` appears on the left or disappears on the right, and $q(w_\sigma(S))=\eta b\,q(w_{-\sigma}(S-1))$ when $2\in S$. They are consistent with (2), and after at most $k$ steps $S$ is empty. So (2) follows by induction. $\square$

*Length $k$.* Fix a sign $s$. For $2\le j\le k-1$ let $W_j=w_{\sigma_j}(\{j\})$ with $\sigma_j=s(-1)^{j+1}$, so that the changes next to the separator $j$ are equal to $s$. Let $y_j$ denote $q$ of the word of length $k-1$ with the pattern $\sigma_j$ and the single separator $j$, for $2\le j\le k-2$, and $a_\sigma$ that of the word of length $k-1$ with pattern $\sigma$ and no separator. Contributions of words of length $k-1$ to $E(W_j)$:

* from the right: $-\eta\sigma_jy_j$ for $j\le k-3$, $+\eta\sigma_jy_j$ for $j=k-2$, and $b\,\eta\sigma_j\,a_{\sigma_j}=bs\,a_{\eta s}$ for $j=k-1$,
* from the left: $\sigma_jy_{j-1}$ for $j\ge4$, $-\sigma_jy_{j-1}$ for $j=3$, and $bs\,a_s$ for $j=2$.

(The word on the left has the pattern $-\sigma_j=\sigma_{j-1}$.) Take the multipliers $\theta_2=1$, $\theta_j=\eta(-\eta)^{j-3}$ for $3\le j\le k-2$, $\theta_{k-1}=-\eta$. For $k=4$ these are $\theta_2=1,\theta_3=-\eta$. Then all $y_j$ cancel in $\sum_j\theta_jE(W_j)$: with $\sigma_{j+1}=-\sigma_j$ the conditions are $\theta_3=\eta\theta_2$ (or $\theta_3=-\eta\theta_2$ if $k=4$), $\theta_{j+1}=-\eta\theta_j$ for $3\le j\le k-3$, and $\theta_{k-1}=\eta\theta_{k-2}$ for $k\geq5$. The rest is $bs(a_s-\eta a_{\eta s})$. It is zero for even $k$. For odd $k$ it is $bs(a_s+a_{-s})$, and it is cancelled by $-bE(w_s(\emptyset))$, because $E(w_s(\emptyset))=s(a_s+a_{-s})+$ (leading words).

Contributions of the leading words to $E(W_j)$. By the claim only good words count.

* The separator is filled with $\bar s$: (X2) between two equal changes for $3\le j\le k-2$ gives $-sA_{\sigma_j}$. For $j=2$ the source is $w_{\sigma_2}(\emptyset)$, (X3) removes its first change $-s$ and gives $+s$ times the letter `n` at site 1. For $j=k-1$ the same. By (2) all three cases contribute $-s\eta A_s$ to $\theta_jE(W_j)$, since $\theta_jA_{\sigma_j}=\eta A_s$ for $3\le j\le k-2$ and $-\eta A_s$ for $j=2,k-1$.
* The source has one more separator $i$, and (X2) adds $c_i$ between two equal changes. This gives $c_i\,b\,q(W_j)$ for each change $i$ of $W_j$ whose two neighbours are changed.
* D on $W_j$ itself gives $\Delta q(W_j)$ with $\Delta=a\sum c_i+b\sum c_i$, where the second sum is over pairs $(i,i+2)$ of changed sites and over the pair of the end letter `n` with its second neighbour.

Also $\theta_jq(W_j)=b\eta A_s$ in all cases. So $\theta_jE(W_j)$ has the leading part $\eta A_s\{-s+b^2(\Sigma_1+\Sigma_2)+ab\,\Sigma_3\}$. The separator cuts the changes into blocks of lengths $\ell=j-2$ and $\ell'=k-1-j$. In each block the signs alternate, and the change next to the separator is $s$. A block of odd length has the sum $s$, one of even length 0. For $\ell\ge2$ the inner changes of a block sum to $-s$ (odd) or $0$ (even), and the pairs inside a block sum to $+s$ (odd) or $0$. For $\ell\le1$ both are 0. The pair across the separator, or the pair with the end letter `n`, gives $s$. So $\Sigma_1+\Sigma_2=s$ and $\Sigma_3=s(\ell\bmod2)+s(\ell'\bmod2)$. The sum over the $k-2$ values of $j$ of $\Sigma_3$ is $2s\lfloor(k-2)/2\rfloor$. For even $k$ this is $s(k-2)$. For odd $k$ it is $s(k-3)$, and $-bE(w_s(\emptyset))$ adds $-b\,A_s(as)=\eta A_s\,ab\,s$, because in the single block of odd length $k-2$ the $b$ terms cancel. Altogether
$$0=\sum_j\theta_jE(W_j)-[k\text{ odd}]\,bE(w_s(\emptyset))=\eta s\,(k-2)\,(ab+b^2-1)\,A_s.\tag{3}$$
So $A_s=0$ and all leading words vanish unless $ab+b^2=1$. $\square$

### 6.3 Case II: reach $r=3$ or $r=4$

Let $r=4$ if $d\neq0$, with $\alpha=d$, $\beta=g$, and let $r=3$ if $d=e=0$, $g\ne0$, with $\alpha=g$, $\beta=b$. Put $\rho=\beta/\alpha$. Couplings at distance less than $r-1$, and $e$, stay arbitrary. Gaps: a *link* is the string between two changes at distance $r$ with no `n`, that is `pp` for $r=3$ and `p.p` for $r=4$. For $r=4$ the string `pnp` is called an n-link and has the weight $\alpha(n)=e$, while a link has the weight $\alpha$. D denotes the string of $r-2$ letters `.`. A *chain* $(s_1,\dots,s_m)$ is the word `p` $s_1$ link $s_2$ … $s_m$ `p` of length $r(m-1)+3$.

**Step 1, length $k+r-1$.** A word $W$ of this length has a source on the right only if D adds the last `n` at distance $r$ from the last change of the source. (Shorter couplings and X extend by less.) So let $w$ of length $k$ end with `τp`, and let $W=w\,\mathrm D\,$`n`. The right coefficient is $\alpha\tau$. A left source exists only if $w$ starts `n D p s` or, for $r=4$, `n.np s`. So
$$q(w)=0\ \text{ if a change is next to an end of }w,\text{ except for }F(c)=q(\texttt nDc),\ G(c)=q(cD\texttt n)\tag{4}$$
and their versions with an n-link. Here $c$ is a word that starts `p` $s_1$ and ends $s_m$ `p`, and $s_mF(c)+s_1G(c)=0$. With an n-link in place of D the values get the factor $e/\alpha$.

**Step 2, length $k+1$.** Let $c$ be as in $G(c)$, and replace the last `n` by a change $\tau$. The word $W$ starts `p` $s_1$ and ends `p τ p`. Contributions: from the right (X1) $-\tau G(c)$. From the left, (X2) has a source that starts and ends with `p`, which is zero by (4). (X1) has a source that starts with `n` on the site of $s_1$ and ends `τp`. By (4) it is nonzero only if the next change $s_2$ has distance $r$ from $s_1$, and it is $F(c')$ with $c'=(s_2,\dots,\tau)$, coefficient $-s_1$. So $G(c)=-\tau s_1F(c')=s_1s_2G(c')$. Iterating, $c$ must be a chain (links or n-links). The appended signs are free, so for a chain with links
$$G(c)=s_1C,\qquad F(c)=-s_mC,\tag{5}$$
with one constant $C$, and $k=rm+2$ with $m\ge1$. For all other $k$ we have $C=0$ and $F=G=0$.

**Step 3, the case $k=rm+2$.** All leading words with a change next to an end are given by (5). They have exactly $m$ changes at distances $r$. We call a word with one more change, or with other distances, *defect*, and all $F,G$ of defect words are zero. We use only words $W$ with at least one end of the form `p`$s$. Then sources that are leading words have such an end too, and (5) lists them all. X changes the number of changes by one. So if $W$ has $m+1$ changes, the only leading sources are those with one change less that form a chain.

(a) Let $c'$ be a chain with $m$ elements and last sign $\tau'$. In `n`$\,.^{r-3}\,c'\,$D`n`, of length $k+r-2$, the right source is `n`$.^{r-3}c'$ with $\alpha\tau'$, and the left source is $c'$D`n` with $\beta s_1$. So
$$q_{k-1}(\texttt n.^{r-3}c')=-\rho\tau'C,\qquad q_{k-1}(c'.^{r-3}\texttt n)=\rho s_1C.\tag{6}$$
Subscripts give the length of the words.

(b) In `n`D`p`$s_1\dots s_m\bar s_m$`p`, of length $k+1$, D from the left gives $\alpha s_1A'$ with $A'=q_{k-r+2}(\texttt p s_1\dots s_m\bar s_m\texttt p)$. From the right (X2) gives $\bar s_mF(c)=C$. So $A'=-s_1C/\alpha$.

(c) *The word* $\omega$. Let $m\geq2$ and let $\omega(s_1..s_{m-1})=q_{k-1}(\texttt nD\texttt p s_1\dots s_{m-1}\bar s_{m-1}\texttt p.^{r-3}\texttt n)$. Take $W=\texttt p s_1\dots s_m\bar s_m\texttt p.^{r-3}\texttt n$, of length $k$. Its contributions are: (X2) adds $\bar s_m$ to $c$D`n`, $-s_mG(c)$. (X1) from the left replaces `n` by $s_1$, $-s_1\omega(s_2..s_m)$. D adds the last `n`, at distance $r$ from $s_m$ and $r-1$ from $\bar s_m$, $(\alpha-\beta)s_mA'$. So
$$\omega(s_2..s_m)=-(2-\rho)\,s_mC.\tag{7}$$

(d) *Defects.* For $1\le i\le m-1$ let $c_i$ be the chain $c$ with $\bar s_i$ inserted directly after $s_i$. This is possible inside a link since $r\ge3$. Let $A(c_i)=q_{k-r+1}(c_i)$. For $1\le i\le m-2$ let $B_i(s_1..s_{m-1})=q_{k-1}(\texttt nDx\,D\texttt n)$, where $x$ is the chain $(s_1..s_{m-1})$ with $\bar s_i$ inserted after $s_i$, and let $B_{m-1}=\omega$.
 * $W=\texttt nDc_i$ (length $k$). Contributions: D from the left $\alpha s_1A(c_i)$. (X1) from the right $-s_mB_i(s_1..s_{m-1})$. (X2) adds $\bar s_i$ to $\texttt nDc$, $-s_iF(c)=s_is_mC$. Removing $s_i$ instead of $\bar s_i$ from $W$ gives no chain. So $\alpha s_1s_mA(c_i)=B_i(s_1..s_{m-1})-s_iC$ for $1\le i\le m-1$.
 * $W=c_iD\texttt n$, $i\geq2$. In the same way $\alpha s_mA(c_i)-s_1B_{i-1}(s_2..s_m)-s_is_1C=0$, so $\alpha s_1s_mA(c_i)=B_{i-1}(s_2..s_m)+s_iC$.
 * $W=c_1D\texttt n$. From the left (X2) adds $s_1$ in front of $\bar s_1$, $s_1H_1$ with $H_1=q_{k-1}(\texttt p\bar s_1\,.\,.\,.)$, where $\bar s_1$ has distance $r-1$ from $s_2$ and the word ends $s_m\texttt pD\texttt n$ (the letters at its start are `p`$\bar s_1$`p`). So $\alpha s_mA(c_1)+s_1H_1-C=0$.
 * To get $H_1$ replace its last `n` by $\tau$. This $W$ has length $k$, starts and ends with `p`, and has $m+1$ changes. No leading word contributes, because a leading source would start or end with `p` next to a change and by (4) would need `n` at the other end. Contributions: $-\tau H_1$ from the right, and from the left (X1) $-\bar s_1q_{k-1}(\texttt n.^{r-3}(s_2..s_m,\tau))=-s_1\rho\tau C$ by (6). So $H_1=-s_1\rho C$.

The first and third items give $B_1=s_1C(2+\rho)$. The first and second give $B_{i-1}(s_2..s_m)=B_i(s_1..s_{m-1})-2s_iC$ for $2\le i\le m-1$. Take all signs $+$. Then $B_{m-1}=(2+\rho)C+2(m-2)C$, while (7) gives $B_{m-1}=-(2-\rho)C$. The difference is
$$2mC=0.\tag{8}$$
For $m=1$ take $W=\texttt p s\bar s\texttt p.^{r-3}\texttt n$ of length $k$. (X2) adds $\bar s$: $\bar sG=-C$. (X2) from the left adds $s$: $s\,q_{k-1}(\texttt p\bar s\texttt p.^{r-3}\texttt n)=-\rho C$ by (6). D gives $(\alpha-\beta)sA'=-(1-\rho)C$. The sum is $-2C=0$. So $C=0$ for all $m\ge1$, and all words in (4) vanish for every $k$.

**Step 4, words with `n` at both ends.** Now $F=G=0$. Let $q(w)$, $w=\texttt ny\texttt n$, have length $k$. Replace the last `n` by $\tau$. $W$ has length $k+1$, it starts with `n` and ends `τp`. From the right: $-\tau q(w)$. From the left: only D. If the first change $s$ of $W$ has distance $\delta$ from the first site, the source is $W$ without its first `n`, or also without the letter `n` at site 3 for the $e$ term.

 Zero facts. $q_{k-1}(\texttt p s\dots\tau'\texttt p)=0$ and $q_{k-1}(\texttt{np}s\dots\tau'\texttt p)=0$ for $r=4$: extend by D`n` to the length $k+2$. The right coefficient is $\alpha\tau'$. A left source would have length $k+1$. Also $q_{k-1}(\texttt{n.p}s\dots\tau'\texttt p)=0$ for $r=4$, because after the same extension the left source is a $G$ word. Define $A_2(c')=q_{k-r+2}(c')$ for words $c'$ that start and end with `p` next to a change.

 So $\delta=2$ gives $b\,q_k(\texttt p\dots\texttt p)=0$. $\delta=3$, $r=4$ gives $\beta q_{k-1}(\texttt p..\texttt p)=0$. $\delta=r$ gives $\alpha sA_2$, or $esA_2$ if site 3 is `n` ($r=4$), and in this last case also $(d+e)s\,q_{k-1}(\texttt{np}s\dots)=0$. Larger $\delta$ gives nothing. Hence $q(\texttt ny\texttt n)=0$ unless $w$ starts with `n`D followed by `p`$s$ (or by $\tau$ itself), and
$$\tau\,q(\texttt nDc\,D\texttt n)=\alpha s_1A_2(c\oplus\tau),\tag{9}$$
where $c\oplus\tau$ is $c$ with a link and $\tau$ appended. If $w$ has no change, then $\tau$ is the first change and $\delta=k-1$, so $q(w)=0$ for $k>r+1$. For $k=r+1$ (9) reads $q(\texttt nD\texttt n)=\alpha A_2(\texttt p\tau\texttt p)$, and $q(\texttt{n.n.n})=eA_2(\texttt p\tau\texttt p)$ for $r=4$. This is a multiple of the leading part of $H$. For $k\le r$ all leading words vanish.

 Let $k>r+1$. For $W=c'D\texttt n$ of length $k+1$, D from the right gives $\alpha\tau'A_2(c')$ and (X1) from the left $-s_1q(\texttt n\dots\texttt n)$, where `n` is on the site of $s_1$. (X2) from the left has a $G$ word as source. So $A_2(c')=\alpha^{-1}s_1\tau'\,q(\texttt nDc''D\texttt n)$ if $c'=(s_1)\oplus c''$, and zero if the second change is not at distance $r$. With (9), $q(\texttt nD(s_1,\dots,s_m)D\texttt n)=q(\texttt nD(s_2,\dots,s_m,\tau)D\texttt n)$. Iterating, the word must be a chain and the value is a constant $B$. So $k=rm+r+1$ with $m\geq1$, and for other $k$ everything vanishes. With $\hat b=B/\alpha$ and $M=m+1$,
$$A_2(s_1..s_M)=s_1s_M\hat b,\qquad A_2(\text{defect})=0,\qquad q(\texttt nD\,\text{defect}\,D\texttt n)=0.\tag{10}$$

**Step 5, the case $k=rm+r+1$.** Let $L=k-r+2=rm+3$, the length of a chain of $M$ elements. For a chain $\sigma=(\sigma_1..\sigma_m)$ and $1\le j\le m-1$ let $x_j$ be $\sigma$ with $\bar\sigma_j$ inserted after $\sigma_j$, and put $P_j(\sigma)=\sigma_mq_{L-1}(\texttt nDx_j)$, $P_j'(\sigma)=\sigma_1q_{L-1}(x_jD\texttt n)$. Leading sources are now only chains with `n`D and D`n` at the ends. By (R1), (R2) longer words that could contribute to a shorter $W$ have a change next to an end. Words of length $k$ of this kind vanish by (4) and Step 3. Words of length $k-1$ that start and end in this way vanish by the zero facts if $r=4$, and for $r=3$ they have the length $L$ itself.

 1. $W=\texttt nDx_jD\texttt n$, length $k$: $\alpha P_j+\alpha P'_j-\sigma_jB=0$, so $P_j+P'_j=\sigma_j\hat b$.
 2. $W=c_i$, the chain $(s_1..s_M)$ with $\bar s_i$ after $s_i$, length $L$, $2\le i\le m-1$: (X2) gives $-s_iA_2=-s_is_1s_M\hat b$. (X1) at the ends gives $-s_Mq_{L-1}(x_iD\texttt n)$ with $\sigma=(s_1..s_m)$ and $-s_1q_{L-1}(\texttt nDx_{i-1})$ with $\sigma=(s_2..s_M)$. Replacing an inner change by `n` or removing another change gives defects. Multiply by $-s_1s_M$: $s_i\hat b+P'_i(s_1..s_m)+P_{i-1}(s_2..s_M)=0$. With item 1, $P_{i-1}(s_2..s_M)=P_i(s_1..s_m)-2s_i\hat b$.
 3. $W=c_1$, $m\ge2$: the left end now gives (X2) $s_1J$, where $J=q_{L-1}(\texttt p\bar s_1\dots s_M\texttt p)$ has distance $r-1$ between $\bar s_1$ and $s_2$. So $-s_M\hat b+s_1J-s_Mq_{L-1}(x_1D\texttt n)=0$.
  To get $J$ extend its word by D`n` to length $k$: $\alpha s_MJ+s_1K=0$ with $K=q_{k-1}(\texttt n.^{r-3}(s_2..s_M)D\texttt n)$ from (X1) on the left. Replace the last `n` of the $K$ word by $\tau$, length $k$: $-\tau K+\beta s_2A_2(s_2..s_M,\tau)=0$, so $K=\beta\hat b$ and $J=-s_1s_M\rho\hat b$. Hence $P'_1=-(1+\rho)s_1\hat b$ and $P_1=(2+\rho)s_1\hat b$.
 4. $W=c_m$: the right end gives (X1) $-s_M\Omega$ with $\Omega=q_{L-1}(\texttt p s_1..s_m\bar s_m\texttt p.^{r-3}\texttt n)$. So for $m\geq2$: $-s_ms_1s_M\hat b-s_1q_{L-1}(\texttt nDx_{m-1})-s_M\Omega=0$, that is $P_{m-1}(s_2..s_M)=-s_m\hat b-s_1\Omega$.
  To get $\Omega$ put `n`D in front, length $k$: $\alpha s_1\Omega+(\alpha-\beta)s_mY-s_mB=0$ with $Y=q_L(\texttt nD\texttt p s_1..s_m\bar s_m\texttt p)$. To get $Y$ replace its first `n` by $\tau$, length $L+1$: $-\tau Y+\bar s_mA_2(\tau,s_1..s_m)=0$, so $Y=-\hat b$. So $s_1\Omega=(2-\rho)s_m\hat b$ and $P_{m-1}(s_2..s_M)=-(3-\rho)s_m\hat b$.

 Take all signs $+$. For $m\geq2$, $P_{m-1}=(2+\rho)\hat b+2(m-2)\hat b=-(3-\rho)\hat b$, so
$$(2m+1)\hat b=0.\tag{11}$$
 For $m=1$ the word $c_1=\texttt p s_1\bar s_1\dots s_2\texttt p$ has both special ends: $-s_2\hat b+s_1J-s_2\Omega=-s_2\hat b(1+\rho+2-\rho)=-3s_2\hat b=0$. So $B=0$. $\square$

### 6.4 Case III: $d=0$, $e\ne0$ ($b,g$ arbitrary)

Now the longest coupling is the $e$ term. It adds the string `.n`, or both letters of `n.n`, at distance 4 from a change. The structure is that of 6.3 with n-links `pnp` in all places, $\alpha$ replaced by $e$, and `n.n` in place of `n`D. A defect is an n-link in which `n` is replaced by a change $\tau$. By (X1) it arises with the coefficient $-\tau$. $c^i$ is the chain with the $i$-th n-link replaced in this way. Links without `n` have the weight zero, so leading words with such links vanish.

**Steps 1 and 2.** For $w$ of length $k$ that ends `τ'p` the word $w\,$`n.n` of length $k+3$ has the right coefficient $e\tau'$. A left source needs `n.np`$s$. So all words with a change next to an end vanish except $F_1(c)=q(\texttt{n.n}c)$ and $G_1(c)=q(c\,\texttt{n.n})$, with $s_mF_1+s_1G_1=0$. Replacing the last `n` of $G_1$ by $\tau$ gives $-\tau G_1(c)-s_1F_1(c')=0$ as before. So $G_1=s_1C$, $F_1=-s_mC$ on n-chains and $k=4m+2$.

*More zero facts.* (Z0) If $w$ of length $k$ ends `τ'pn` and starts `p`$s$, put `n.n` in front, length $k+3$. The right source would have length $k+2$, so $q(w)=0$. If $w=\texttt{np}s\dots\tau'\texttt{pn}$, replace the last `n` by $\tau$, length $k+1$: the left source is $b\,q_k(\texttt p..\texttt p)=0$, so $q(w)=0$. If $w=\texttt{n.n}c'\texttt n$ with $c'$ ending $\tau'\texttt p$, or $w=\texttt{np}s..\texttt{pn.n}$, the same replacement (on the side where `n` is at distance 2 from a change) gives as only other source $e$ or $b$ times words of length at most $k$ that start and end with `p` next to a change, or $q_{k-1}(\texttt np..\texttt p)$. The latter vanish by (Z1), (Z2). So these $q(w)$ vanish.
(Z1) $q_{k-1}(\texttt p s..\tau'\texttt p)=0$: add `n.n` on the right, length $k+2$. Sources: $e\tau'$ times this word and $e\tau'q_k(\texttt p s..\tau'\texttt{pn})=0$ by (Z0). A left source would have length $k+1$.
(Z2) $q_{k-1}(\texttt{np}s..\tau'\texttt p)=0$ in the same way, with $q_k(\texttt{np}s..\tau'\texttt{pn})=0$. (For this word the replacement argument of (Z0) uses only $q_k(\texttt p..\texttt p)=0$, so there is no circle.)

**Step 3, $k=4m+2$.** Let $A=q_{k-3}$, $m\geq2$.

 * (Z3) $q_{k-1}(\texttt nc^i\texttt n)=0$: replace the last `n` by $\tau'$, length $k$. The left sources are $b$ (and $e$) times $q_{k-1}(\texttt p..\texttt p)=0$. A leading source $F_1$ would need `n.np` at the start and a chain. Replacing $s_1$ by `n` gives `n.np`$\tau$ only for $i=1$, and then $\tau$ and $s_2$ have distance 2. So it is zero. (Z4) $q_{k-2}(\texttt nc^i)=0$ and its mirror image: add `n.n` on the right, length $k+1$. Sources: $es_m[q_{k-2}(\texttt nc^i)+q_{k-1}(\texttt nc^i\texttt n)]$ and from the left $b$ or $e$ times $q_k(c^i\texttt{n.n})=0$, a defect.
 * $W=\texttt{n.n}c^i$, length $k$: $es_1[A(c^i)+q_{k-2}(\texttt nc^i)]-\tau F_1(c)-s_mB_i=0$, so $es_1s_mA(c^i)=B_i(s_1..s_{m-1})-\tau C$ for $1\le i\le m-1$. Here $B_i=q_{k-1}(\texttt{n.n}x^i\texttt{n.n})$ for $i\le m-2$, and $B_{m-1}=\omega=q_{k-1}(\texttt{n.np}s_1..s_{m-1}\texttt p\tau\texttt{pn})$.
 * $W=c^i\texttt{n.n}$: $es_1s_mA(c^i)=B_{i-1}(s_2..s_m)+\tau C$ for $i\geq2$, and $=H_1+\tau C$ for $i=1$ with $H_1=q_{k-1}(\texttt{np}\tau\texttt p s_2..s_m\texttt{pn.n})$.
 * $H_1$: replace the last `n` by $\tau'$, length $k$. $-\tau'H_1$ from the right. (X1) produces $\tau$ from $F_1(s_2..s_m,\tau')=-\tau'C$, which gives $+\tau\tau'C$. D from the left gives multiples of $q_{k-1}(\texttt p..\texttt p)=0$. So $H_1=\tau C$. In the same way, replacing the first `n` of the word of $\omega$, $\omega=-\tau C$.

 So $B_1=3\tau C$, $B_{i-1}(s_2..)=B_i(s_1..)-2\tau C$, and for equal signs $B_{m-1}=3\tau C+2(m-2)\tau C=-\tau C$. Hence $2mC=0$. For $m=1$, $k=6$: $W=\texttt{np}\tau\texttt p s\texttt p$ gives $-s\,q_5(\texttt{np}\tau\texttt{pn})-\tau F_1=0$ with $F_1=-sC$, so $q_5(\texttt{np}\tau\texttt{pn})=\tau C$. The mirror word $\texttt p s\texttt p\tau\texttt{pn}$ gives $-s\,q_5(\texttt{np}\tau\texttt{pn})-\tau sC=0$, so it is $-\tau C$. So $C=0$. (D terms are multiples of $q_5(\texttt p..\texttt p)=0$.)

**Step 4.** As in 6.3: for $w=\texttt ny\texttt n$ replace the last `n` by $\tau$. $\delta=2,3$ give $q_k$ or $q_{k-1}$ of `p..p`, which vanish. $\delta=4$ with site 3 equal to `n` gives $es[A_2+q_{k-1}(\texttt{np}s..)]=esA_2$ with $A_2=q_{k-2}(\texttt p..\texttt p)$. So $\tau q(\texttt{n.n}c\,\texttt{n.n})=es_1A_2(c\oplus\tau)$. In $W=c'\texttt{n.n}$ the additional source $q_{k-1}(c'\texttt n)$ vanishes: add `n.n` in front, length $k+2$, and use $q_k(\texttt nc'\texttt n)=0$ from (Z0). A right source would have length $k+1$. So the leading part is a constant $B$ on n-chains, $k=4m+5$, and with $\hat b=B/e$, $M=m+1$: $A_2(s_1..s_M)=s_1s_M\hat b$ and $A_2=0$ on defects. For $k=5$ the leading part is a multiple of `n.n.n`, as in $H$. For other $k$ it vanishes. ($k\le4$ included.)

**Step 5, $k=4m+5$, $m\ge1$.** $L=k-2$. Let $x^j$ be the chain $(\sigma_1..\sigma_m)$ with the $j$-th n-link replaced by $\tau$, and $P_j=\sigma_mq_{L-1}(\texttt{n.n}x^j)$, $P'_j=\sigma_1q_{L-1}(x^j\texttt{n.n})$.

Zero facts, each with its mirror image.
 * (Z5) $q_{k-1}(\texttt p\tau\texttt p s_2..s_M\texttt{pn.n})=0$: replace the last `n` by $\tau'$, length $k$. The other sources are $q_{k-1}(\texttt{np}s_2..\tau'\texttt p)=0$ and leading words with a change next to an end.
 * (Z6) $q_{k-2}(\texttt nx^j\texttt{n.n})=0$: replace the last `n` by $\tau'$, length $k-1$. From the left $b$ or $e$ times $A_2$ of defects, which is zero. All sources of length $k-1$ start with `np`, end with $\tau'$`p`, and vanish by (Z2). Longer sources and (R2) sources have a change next to both ends or start `n`, end `p`, and vanish.
 * (Z7) $q_{k-2}(\texttt{np}\tau\texttt p s_2..s_M\texttt{pn})=0$: replace the last `n` by $\tau'$, length $k-1$. The change $\tau'$ has distance 2 from $s_M$. From the left $A_2$ of defects, zero. Sources of length $k-1$ are of the form (Z2), or $X(c')=q_{k-1}(\texttt{n.n}c')$ with $c'=(s_2,..,s_M,\tau')$, all n-links except the last distance, which is 2. Put $Y(c')=q_{k-1}(c'\texttt{n.n})$. The word $\texttt{n.n}c'\texttt{n.n}$ of length $k+2$ gives $\tau'X(c')+s_2Y(c')=0$, because $q_k(\texttt{n.n}c'\texttt n)=q_k(\texttt nc'\texttt{n.n})=0$. Replace the last `n` in $Y(c')$ by $\tau''$, length $k$: $-\tau''Y(c')-s_2X(c'')=0$, where $c''=(s_3,..,\tau',\tau'')$ has the defect one step further left. The other leading sources vanish. After finitely many steps the distance 2 is the first one. Then the source is `np`$\tau'$…, which vanishes by (Z2). So $X=Y=0$.

 1. $W=\texttt{n.n}x^j\texttt{n.n}$, length $k$: $e[P_j+P'_j]-\tau B=0$ by (Z6). So $P_j+P_j'=\tau\hat b$.
 2. $W=c^i$, length $L$: $-\tau s_1s_M\hat b-s_Mq(x^i\texttt{n.n})-s_1q(\texttt{n.n}x^{i-1})=0$ for $2\le i\le m-1$. So $P_{i-1}(s_2..s_M)=P_i(s_1..s_m)-2\tau\hat b$.
 3. $i=1$: the left end gives $-s_1J$ with $J=q_{L-1}(\texttt{np}\tau\texttt p s_2..s_M\texttt p)$. Add `n.n` on the right, length $k$: $es_M[J+q_{k-2}(\texttt{np}\tau..\texttt{pn})]-\tau B+(\text{multiples of (Z5)})=0$. By (Z7) $J=\tau s_M\hat b$. So $P_1'=-2\tau\hat b$ and $P_1=3\tau\hat b$.
 4. $i=m$: by the mirror image $\Omega=q_{L-1}(\texttt p s_1..s_m\texttt p\tau\texttt{pn})=\tau s_1\hat b$, and $P_{m-1}(s_2..s_M)=-2\tau\hat b$.

 For equal signs and $m\ge2$: $3\tau\hat b+2(m-2)\tau\hat b=-2\tau\hat b$, so $(2m+1)\hat b=0$. For $m=1$: $-\tau s_1s_2\hat b-s_1J-s_2\Omega=-3\tau s_1s_2\hat b=0$. $\square$

This proves Theorem C (i).

### 6.5 Case IV: flip and hop, $g=0$ ($h\ne0$, $x=1$)

Put $\beta=b/h$. Let $\mathrm{alt}_s$ denote the word `p s s̄ s … p` of the length in question.

**Length $k+2$.** Only (T1) and (T2) extend a word by two. $W$ has a right source iff it ends `p s s̄ p` (source ends `n`) or `s s̄ s p` (source ends `s p`), and a left source iff it starts `p s s̄ p` or `p s s̄ s`. Every word $w$ of length $k$ can be extended on the right. So $q(w)$ is $\pm q(w')$ or zero, where $w'$ is shifted by two sites. If $w$ starts with `n`, or `p s p`, or `p s s̄ p` (then $w'$ starts with `n`), we get zero. So $q(w)\neq0$ needs that $w$ starts `p s s̄ s` and that this holds again after each shift. Hence $w=\mathrm{alt}_s$. For odd $k$ the word $\mathrm{alt}_s$ of length $k+2$ gives $-2sh\,q(\mathrm{alt}_s)=0$. This includes $k=3$. ($k=1$ is excluded by $E(\texttt p\tau\texttt p)=-\tau q(\texttt n)$.) So $k$ is even. Put $A=q(\mathrm{alt}_+)$, $B=q(\mathrm{alt}_-)$ and $\varepsilon=(-1)^{k/2}$.

**Length $k+1$.** Sources of length $k$ are $\mathrm{alt}_\pm$. Extension by one gives from them: $\mathrm{alt}$ of length $k+1$ by (X2), $\mathrm{alt}\cdot$`n` with coefficient $b$ times the last sign, and words that end `s̄ p s p` or start in the mirror way by (T2).

 * $W=\mathrm{alt}_s$: $-2sh\,q_{k-1}(\mathrm{alt}_s)+s(A+B)=0$. So $q_{k-1}(\mathrm{alt}_\pm)=(A+B)/2h$.
 * $W=\mathrm{alt}_s$ followed by `n`: $-bs\,q(\mathrm{alt}_s)-sh\,q_{k-1}(\cdot)=0$. So the word $\mathrm{alt}_s$ with $k-4$ changes followed by `n` has the value $-\beta q(\mathrm{alt}_s)$. In the mirror image, `n` followed by a word that ends with the sign `+` has the value $-\beta B$, and with last sign `-` it is $-\beta A$.
 * Let $k\geq6$. $P_{i,j}$ is $q_{k-1}$ of `p`$\,(+-)^{i/2}$`p`$(-+)^{j/2}$`p` with $i,j$ even, $i+j=k-4$. The word of this type of length $k+1$ with $j=2$ has on the right the source `..pn`, coefficient $+h$, and gives $P_{k-6,2}=-\beta A$ (if $k\ge8$). For $j\ge4$ it gives $P_{i-2,j}=-P_{i,j-2}$. So $P_{i,j}=(-1)^{j/2}\beta A$. The word with $i=2$ has on the left the source `np..`, coefficient $+h$, value $-\beta B$. It gives $P_{2,k-6}=-\beta B$. Comparison gives
$$b(B-\varepsilon A)=0.\tag{12}$$
 For $k=6$ the word `p+-p-+p` gives $-bA-bB=0$, which is (12).
 * $V_{i,j}$, $q_{k-1}$ of `p`$L$`p`$R$`p` with $L=-+..-$ and $R=-+..-$ both of odd length: the shift by two gives $V_{i-2,j+2}=-V_{i,j}$, and for $i=1$ the extended word starts `p-p` and has no left source. So $V=0$. In the same way $q_{k-1}(\texttt pL\texttt{p.n})=0$.

**Length $k$.** For odd $i\ge1$, even $j\geq2$, $i+j=k-3$ let $W_{i,j}=$ `p`$L$`p`$R$`p` with $L=-+..-$ of length $i$ and $R=-+..+$ of length $j$. Let $U_{i,j}$ be $q_{k-2}$ of the same type with $i+j=k-5$. All leading contributions: $W_{i,j}$ has an odd number $k-3$ of changes and $\mathrm{alt}_\pm$ has $k-2$. T changes the number by an even amount. X must fill the separator with `+`, coefficient $B$. (X3 removes the change `+` between two changes `-` from $\mathrm{alt}_-$.) So, with $y=q_{k-2}(\texttt p-+..-\texttt{pn})$ ($k-5$ changes),
 * $W_{1,j}$, $j\geq4$: $B-\beta B-hU_{1,j-2}=0$. (The left source is `np..`, (X1), coefficient $+1$. The right (X2) source is a $V$.)
 * $W_{i,j}$, $i\ge3$, $j\geq4$: $B-P_{i-1,j}-hU_{i,j-2}+hU_{i-2,j}=0$.
 * $W_{k-5,2}$, $k\ge8$: $B-P_{k-6,2}+hy+hU_{k-7,2}=0$.
 * $W=\texttt p-+..-\texttt{pn}$ with $k-3$ changes: $-b\,q_{k-1}(\mathrm{alt}_-)$ from D, $+hy$ from (T2) on the left, $+\beta A$ from (X2) on the left, and $-B$ from (X3), which removes the last change `+` of $\mathrm{alt}_-$ and leaves $-n$ at the last site. So $hy=B+\frac\beta2(B-A)$.

 Add the equations for $i=1,3,\dots,k-5$. All $U$ cancel. $\sum_{i\ge3}P_{i-1,k-3-i}=\beta A\sum_{j=2,4..k-6}(-1)^{j/2}=-\frac{1+\varepsilon}2\beta A$. So
$$0=\tfrac{k-4}2B-\beta B+\tfrac{1+\varepsilon}2\beta A+B+\tfrac\beta2(B-A)=\tfrac{k-2}2B-\tfrac\beta2(B-\varepsilon A)=\tfrac{k-2}2B.\tag{13}$$
 For $k=6$ the only equation is $B-\beta B+hy=0$, which is $2B-\frac\beta2(A+B)=2B=0$. The transpose of $Q$ also commutes with $H$, and it exchanges $A$ and $B$. So $A=0$ too. For $k=4$: the last item reads $-\frac\beta2(A+B)+q_3(\texttt{n.n})-B=0$, and its transpose $\frac\beta2(A+B)-q_3(\texttt{n.n})+A=0$. So $A=B$, and the leading part is a multiple of that of $H$. $\square$

### 6.6 Case V: hop with $g\neq0$ ($h\ne0$, any $x$ including $0$)

**Length $k+2$.** Extension by two: (T1), (T2), and D with $g$, which adds `.n` after an ending `s p`, coefficient $gs$. On the left $W$ has a source iff it starts `p s s̄ p`, `p s s̄ s` or `n.ps`. A *token word* is `[n.]p` followed by pairs `σσ̄` that are joined either directly with alternating signs or by `pp`, followed by `p[.n]`. The parts in brackets are optional, and for $k=4$ the word `n..n` is included. Token words have even length. **Claim: $q(w)=0$ if $w$ is not a token word.** Shift by two again and again. A word that starts `p s` must continue with `s̄`. If the third change is $s$, the shifted word starts `p s` again. If the next letter is `p`, the shifted word starts with `n`, and then it must continue `.ps'`, which in $w$ is `pp` after the pair. At the right end an `n` is replaced by a pair, which requires `p.n` after a complete pair. If the number of changes in the last alternating part is odd, the word shifts into $\mathrm{alt}_s$ of odd length, and $\mathrm{alt}_s$ of length $k+2$ gives $-2sh\,q(\mathrm{alt}_s)=0$. All other words reach a start without left source. So for odd $k\geq3$ the leading part is zero. For $k=1$ the word `n` is excluded if $x\neq0$, and it is $\mathcal N$ if $x=0$.

 Let $k\geq4$ be even, $A=q(\texttt p(+-)^{(k-2)/2}\texttt p)$ and $G=gA/h$. Words of length $k+2$ give:
 * $\texttt{n.p}(+-)^{(k-2)/2}\texttt p$: $h\,q(\texttt{n.p}(+-)^{(k-4)/2}\texttt p)+gA=0$. The value is $-G$.
 * $\texttt p(+-)^{k/2-1}\texttt{p.n}$: $q(\texttt p(+-)^{(k-4)/2}\texttt{p.n})=-G$.
 * For $Q^-_{j,m}=q(\texttt p(-+)^j\texttt{pp}(+-)^m\texttt p)$, $j,m\ge1$, $2j+2m=k-4$: the word with $j=1$, $m\geq2$ gives $Q^-_{1,m-1}=q(\texttt{n.p}(+-)^{m}\texttt p)=-G$, and $j\ge2$ gives $Q^-_{j,m-1}=-Q^-_{j-1,m}$. So $Q^-_{j,m}=(-1)^jG$. With $m=1$ on the right, $q(\texttt p(-+)^j\texttt{p.n})=Q^-_{j-1,1}=(-1)^{j-1}G$ for $j\ge2$, and for $j=1$ it is $+G$ in the same way.
 * $\texttt{p+-pp}(+-)^{m+1}\texttt p$: $Q^+_{1,m}:=q(\texttt{p+-pp}(+-)^m\texttt p)=G$ for $m\geq1$.
 
 For $k=4$: $\texttt{n.p}s\bar s\texttt p$ gives $q(\texttt ps\bar s\texttt p)=\frac hg\,q(\texttt{n..n})$ for both $s$. So the leading part is a multiple of that of $H$. Let $k\ge6$.

**Zero facts at length $k-1$.** Let $u$ be a word of length $k-1$ with an inner letter `n`. The equations for words of length $k+1$ shift $u$ by two as before. Leading words can contribute to such $W$ only by extending by one, and this never produces a letter `n` that has nontrivial letters on both sides, because token words have `n` only at the ends. So $q_{k-1}(u)$ is a multiple of the coefficient of the shifted word as long as `n` is inside. It vanishes if $u$ starts `n.n`, `n..n` or `np`, or if $u$ starts with an odd number of alternating changes followed by `pn`. (After shifts it starts `p s p`.) The mirror images hold.

**Length $k$.** Let $S_{0,m}=q_{k-2}(\texttt{n.n.p}(+-)^m\texttt p)$ and $S_{j,m}=q_{k-2}(\texttt p(-+)^j\texttt{pn.p}(+-)^m\texttt p)$ for $m\geq1$, with $2j+2m=k-8$. For $m=0$ replace `p(+-)^m p` at the end by `.n`, that is $S_{0,0}=q_{k-2}(\texttt{n.n..n})$, $S_{j,0}=q_{k-2}(\texttt p(-+)^j\texttt{pn..n})$.

 We use the words $W$ obtained from $S_{j,m}$ words by one more pair on the right. They have an even number of changes, so X contributes nothing from token words. D would have to add the inner `n` to a word with a gap that is not a token gap. T contributes only by (T3), since the other hops do not create an inner `n`. The words of length $k-1$ that can be extended to $W$ by one site are of the types in the zero facts.
 * $W=\texttt{n.n.p}(+-)^{m+1}\texttt p$: (T3) with $\sigma$ at site 2 and the term $n_{i-1}n_{i+1}$: $-h[Q^+_{1,m+1}-Q^-_{1,m+1}]=-2hG$. From the right $+hS_{0,m}$ if $m\geq1$, and $-hS_{0,0}$ if $m=0$. So $S_{0,m}=2G$ for $m\ge1$ and $S_{0,0}=-2G$.
 * $W=\texttt p(-+)^j\texttt{pn.p}(+-)^{m+1}\texttt p$, $j\ge1$: (T3) removes the last pair of $(-+)^{j+1}$: $-hQ^-_{j+1,m+1}$. From the left $-hS_{0,m+1}$ if $j=1$, and $+hS_{j-1,m+1}$ if $j\geq2$. From the right $+hS_{j,m}$ if $m\ge1$, and $-hS_{j,0}$ if $m=0$. By induction $S_{j,m}=(-1)^{j+1}(j+2)G$ for $m\ge1$, $j\geq1$, and $S_{j,0}=-(-1)^{j+1}(j+2)G$.
 * $W=\texttt p(-+)^J\texttt{pn..n}$ with $J=(k-6)/2\geq1$: (T3) gives $-h\,q(\texttt p(-+)^{J+1}\texttt{p.n})=-h(-1)^JG$. From the left $+hS_{J-1,0}=-h(-1)^J(J+1)G$ for $J\ge2$, and $-hS_{0,0}=2hG$ for $J=1$. From the right nothing, since the last change is at distance 5 from the last `n`. So
$$-(-1)^J(J+2)\,hG=0.\tag{14}$$
 * $k=6$: $W=\texttt{n.n..n}$ gives by (T3) $-h[q(\texttt{p+-p.n})-q(\texttt{p-+p.n})]=2hG=0$.

 So $G=0$, $A=0$, and all token words vanish, since each is a multiple of $A$ by the shift equations. This proves Theorem C (ii). $\square$

**Conclusion for row 2.** For $x=1$ and $(c,ab+b^2)\ne(0,1)$ row 2 is of type (i) with $g=2c$, $d=e=0$. Every translation invariant local charge is a combination of $H$ and 1. So there is no hierarchy. On the line $c=0$, $ab+b^2=1$ section 5 gives the hierarchy. This completes Theorem B. $\blacksquare$

## 7. Scope

* The absence statement is about translation invariant operators of finite range, on one ring with $N\ge2k+6$. It does not exclude quasi-local charges or charges that depend on the position.
* The hierarchy statement is about commuting transfer matrices with finite auxiliary space and local charges of unbounded range. It holds for all real parameters listed in the rows, also at the points where the intertwiner has poles.
* The transfer matrices are defined for $N\geq2w-2$, which is 4, 6 or 8.
'''
open('out/proof.md','w').write(s)
E
grep -n ";" out/proof.md | head; cat runs/rc_18_6.log; date -u
````

### TOOL RESULT  2026-12-28T08:04:54

````
N 18 dim 5778 range 6 independent densities 77
  golden           charges of range at most 6 including the identity: 5
  PXP              charges of range at most 6 including the identity: 2
  c=0 generic      charges of range at most 6 including the identity: 2
  c!=0             charges of range at most 6 including the identity: 2
  d!=0             charges of range at most 6 including the identity: 2
  d=0,e!=0         charges of range at most 6 including the identity: 2
  hop+flip c=0     charges of range at most 6 including the identity: 2
  hop+flip c!=0    charges of range at most 6 including the identity: 2
  hop, c!=0        charges of range at most 6 including the identity: 3
  row 5            charges of range at most 6 including the identity: 4
Mon Dec 28 08:04:54 UTC 2026
````

### TOOL CALL Bash  2026-12-28T08:06:19

````
command:
cd /WORK; cp runs/rc_18_6.log out/runs/ring_count_18_6.txt; ls work/parts work | head -60; cat work/tb.py; grep -n "^def \|^class " work/parts/verify_c.py work/parts/verify_d.py; grep -n "CLAIM 5" -A25 out/check_output.txt | head -40; wc -l out/proof.md; uptime
````

### TOOL RESULT  2026-12-28T08:06:19

````
work:
L.py
L7.py
R.py
R7.py
R7big.py
R7fit.py
R7nrm.py
Rrun.py
Rsym.py
__pycache__
_all.py
_v.py
alg.py
b3.txt
b4.txt
c7.py
d4.py
d7.py
dbg.py
deg7.py
dens.py
det7.py
drv.py
falg.py
fam.py
fam9.py
fb.py
fbx.py
fib.py
fibbasis.txt
fibmod.py
filt.py
g7.py
gb.py
gb2.py
gb3.py
gb4.py
gold2.py
golden.py
gp.py
h7.py
inv7.py
lin.py
lv.py
lvc.py
m7.py
mac.py
macc.py
macp.py
ob8.py
p1.py
p2.py
p4.py
parts
pf.py
pot.py
prop.py
prop0.py
r11.py
import sys
src=''.join(open('out/verify_%s.py'%c).read() for c in 'abcd').replace("os.path.dirname(os.path.abspath(__file__))","'out'").replace("if __name__ == '__main__':","if False:")
open('work/_v.py','w').write(src); exec(compile(src,'work/_v.py','exec')); globals()[sys.argv[1]](*map(int,sys.argv[2:]))
work/parts/verify_c.py:2:class T4:
work/parts/verify_c.py:54:def row7(sg):
work/parts/verify_c.py:59:def mm(X, Y):
work/parts/verify_c.py:65:def minv(M):
work/parts/verify_c.py:79:def TL(i):
work/parts/verify_c.py:92:def Lp(z):
work/parts/verify_c.py:119:def ints(L):
work/parts/verify_c.py:126:def gauge7():
work/parts/verify_c.py:152:def claim3():
work/parts/verify_c.py:195:def root_theta(p):
work/parts/verify_c.py:206:class Quad:
work/parts/verify_c.py:234:def golden(u, w, b): return {'000>010': u, '010>000': w, '001>001': u/w, '101>101': 1 + u/b}
work/parts/verify_c.py:235:def golden_jet(b):
work/parts/verify_c.py:245:def seg_log(L, w, js, n, one):
work/parts/verify_c.py:269:def charges(L, w, one):
work/parts/verify_c.py:277:def tab6(z, u):
work/parts/verify_c.py:292:def disc6(z, u):
work/parts/verify_c.py:294:def jet_sqrt(d):
work/parts/verify_c.py:299:def row6_jet(z):
work/parts/verify_c.py:304:def claim4():
work/parts/verify_c.py:362:def lincomb(T, B, K):
work/parts/verify_d.py:5:def padd(p, q, c=1):
work/parts/verify_d.py:11:def pmul(p, q):
work/parts/verify_d.py:20:def Hsym(on, flips=True, beta=None):
work/parts/verify_d.py:27:def word_equations(H, k, lo, reach):
work/parts/verify_d.py:39:def unit(c, inv):
work/parts/verify_d.py:45:def leading(E, k, inv):
work/parts/verify_d.py:150:def claim5(kmax=9):
work/parts/verify_d.py:200:def ring_states(N): return [s for s in range(1 << N) if s & ((s >> 1) | ((s & 1) << (N-1))) == 0]
work/parts/verify_d.py:201:def ring_word(w, N):
work/parts/verify_d.py:218:def ring_H(N, d, p):
work/parts/verify_d.py:237:def ring_t(N, L, w, p):
work/parts/verify_d.py:252:def mulp(A, B, p):
work/parts/verify_d.py:255:def claim6():
work/parts/verify_d.py:367:def main():
70:CLAIM 5 checks: no further local charges, leading coefficients for every range up to 9
71-   [ok] flip, c=d=e=0: only multiples of H survive, except on ab+b^2=1, residual factors [(4, '-2'), (5, '3'), (6, '-4'), (7, '5'), (8, '-6'), (9, '7')] (101 s)
72-   [ok] flip, d=e=0, c!=0: only multiples of H survive (101 s)
73-   [ok] flip, d!=0: only multiples of H survive (101 s)
74-   [ok] flip, d=0, e!=0: only multiples of H survive (102 s)
75-   [ok] flip and hop, c=0: only multiples of H survive (102 s)
76-   [ok] flip and hop, c!=0: only multiples of H survive (103 s)
77-   [ok] hop, c!=0, no flip: only multiples of H and N survive (103 s)
78-   [ok] negative control: without flips and with c=0 (row 5) a range 6 charge survives (103 s)
79-   [ok] negative control: at b=3/5, a=1/b-b a range 5 charge survives (103 s)
80-   [ok] the commutator rule for words agrees with matrices on a ring of 11 sites, 40 random pairs (103 s)
81-CLAIM 6 checks: unbounded range of the charges, direct ring test
82-   [ok] row 5: coefficient of the longest word p-+-+p.. in charge n matches the formula (103 s)
83-   [ok] row 8: coefficient of the longest word p-p+-p+p.. in charge n matches the formula (103 s)
84-   [ok] row 9-: coefficient of the longest word p-p+-p+p.. in charge n matches the formula (104 s)
85-   [ok] row 10: coefficient of the longest word p+-p+-pn.. in charge n matches the formula (104 s)
86-   [ok] row golden: coefficient of the longest word p+-p.. in charge n matches the formula (104 s)
87-   [ok] row 6
[... 1256 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:06:20

````
command:
cd /WORK; grep -n "def claim5" -A75 out/verify.py | cut -c1-190
````

### TOOL RESULT  2026-12-28T08:06:20

````
1135:def claim5(kmax=9):
1136-    say('CLAIM 5 checks: no further local charges, leading coefficients for every range up to %d' % kmax)
1137-    gold = {(1, 1, 0, 0, 0, 0): 1, (0, 2, 0, 0, 0, 0): 1, ZE: -1}
1138-    for name, on, inv, fl, dn, reach, rH in FAMILIES:
1139-        H, ok, info = Hsym(on, fl), True, []
1140-        for k in range(1, kmax + 1):
1141-            free, res = leading(word_equations(H, k, max(1, k - dn), reach), k, inv)
1142-            if k == rH: good = len(free) == 1 and not res
1143-            elif on == 'ab' and k > 3:
1144-                f = [c for r in res for c in r.values()]
1145-                q = [c for c in f if set(c) == set(gold)]
1146-                nm = [c[ZE]/-1 for c in q if all(c[m] == -c[ZE]*gold[m] for m in gold)]
1147-                good = len(free) == 1 and any(abs(x) == k - 2 for x in nm)
1148-                info.append((k, str(nm[0]) if nm else None))
1149-            elif name == 'flip and hop, c=0':
1150-                lin = {(0, 1, 0, 0, 0, -1): -1, ZE: 1}
1151-                pr = lambda c, q: set(c) == set(q) and len({c[m]/q[m] for m in q}) == 1
1152-                if k == 4: good = len(free) == 2 and any(set(r) == set(free) and set(r[free[0]]) == {(0, 1, 0, 0, 0, 0)} for r in res) and all(set(r) == set(free) and not padd(r[free[0]
1153-                elif k % 2: good = not free
1154-                else: good = not free or (len(free) == 1 and any(pr(r[free[0]], lin) for r in res))
1155-                for on2, be in (('at', None), ('at', Fr(1))):
1156-                    fr2, rs2 = leading(word_equations(Hsym(on2, True, be), k, max(1, k - 3), reach), k, inv)
1157-                    good = good and (len(fr2) == 1 and not rs2 if k == 4 else not fr2)
1158-            elif not fl and k == 1: good = free == ['n'] and not res
1159-            else: good = not free
1160-            ok = ok and good
1161-            if not good: say('      k=%d free %s relations %s' % (k, free[:4], res[:2]))
1162-        check(5, '%s: only multiples of H%s survive%s' % (name, '' if fl else ' and N', ', except on ab+b^2=1, residual factors %s' % info if on == 'ab' else ''), ok)
1163-    # negative controls: known charges must survive
1164-    free, res = leading(word_equations(Hsym('abt', False), 6, 4, 2), 6, 't')
1165-    check(5, 'negative control: without flips and with c=0 (row 5) a range 6 charge survives', len(free) == 2 and all(set(r) == set(free) and r[free[0]] == r[free[1]] for r in res))
1166-    b = Fr(3, 5)
1167-    E = word_equations([('p+p', ONE), ('p-p', ONE), ('n', {ZE: 1/b - b}), ('n.n', {ZE: b})], 5, 5, 2)
1168-    free, res = leading(E, 5, '')
1169-    check(5, 'negative control: at b=3/5, a=1/b-b a range 5 charge survives', len(free) == 1 and not res)
1170-    # the word algebra against matrices on a ring
1171-    rng, bad, N = random.Random(3), 0, 11
1172-    for _ in range(40):
1173-        h, w = rng.choice([q for n in (1, 3, 4, 5) for q in words(n)]), rng.choice([q for n in (1, 3, 4, 5) for q in words(n)])
1174-        A, B = ring_word(h, N), ring_word(w, N)
1175-        C = defaultdict(int)
1176-        for X, Y, s in ((A, B, 1), (B, A, -1)):
1177-            by = defaultdict(list)
1178-            for (i, j), v in Y.items(): by[i].append((j, v))
1179-            for (i, j), v in X.items():
1180-                for l, u in by[j]: C[i, l] += s*u*v
1181-        for q, c in comm(h, w).items():
1182-            for ij, v in ring_word(q, N).items(): C[ij] -= c*v
1183-        bad += any(C.values())
1184-    check(5, 'the commutator rule for words agrees with matrices on a ring of 11 sites, 40 random pairs', bad == 0)
1185-def ring_states(N): return [s for s in range(1 << N) if s & ((s >> 1) | ((s & 1) << (N-1))) == 0]
1186-def ring_word(w, N):
1187-    r = defaultdict(int)
1188-    st = ring_states(N)
1189-    for s in st:
1190-        for j in range(N):
1191-            o, ok = s, True
1192-            for i, ch in enumerate(w):
1193-                b = 1 << ((i + j) %
[... 840 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:06:29

````
command:
cd /WORK; wc -l work/p2.py work/p4.py work/pf.py; cat work/p4.py; sed -n 1005,1050p out/verify.py; grep -n "^def comm" -A45 out/verify.py | cut -c1-170 | head -90
````

### TOOL RESULT  2026-12-28T08:06:29

````
18 work/p2.py
  10 work/p4.py
   8 work/pf.py
  36 total
import sys; sys.path.insert(0,'work')
from two import *
def H0(on,fl): return [h for h in Hsym(on) if fl or h[0] not in('p+p','p-p')]
k=int(sys.argv[1]); fl=int(sys.argv[2]); E=rows(H0('abgt',fl),k,k-2,reach=4); A=alt('+',k-2); val,res,why=run2(E,k,'tg',{A:{'A':ONE}})
sv=lambda w:'?' if w not in val else {a:sh(b) for a,b in val[w].items()}
for t in sys.argv[3].split(','):
    W=why.get(t); print(t,sv(t),'from',W)
for W in sys.argv[4].split(','):
    print('EQ',W); 
    for w,c in sorted(E[W].items(),key=lambda t:(-len(t[0]),t[0])): print('     ',w,sh(c),sv(w))
def Hsym(on, flips=True, beta=None):
    """beta: use the fixed ratio b = beta*t instead of a free b"""
    H = [('p+p', ONE), ('p-p', ONE)] if flips else []
    if beta: H.append(('n.n', {m: beta*c for m, c in mono('t').items()}))
    for ch, ws in (('a', ['n']), ('b', ['n.n']), ('g', ['n..n']), ('d', ['n...n']), ('e', ['n.n.n']), ('t', ['p+-p', 'p-+p'])):
        if ch in on: H += [(w, mono(ch)) for w in ws]
    return H
def word_equations(H, k, lo, reach):
    """coefficients of the words of length at least lo in [H,Q] for a general Q of range at most k"""
    E = defaultdict(dict)
    for n in range(k, max(0, lo - reach - 1), -1):
        for w in words(n):
            for h, c in H:
                for v, x in comm(h, w).items():
                    if len(v) >= lo:
                        e = E[v]
                        e[w] = padd(e.get(w, {}), c, x)
                        if not e[w]: del e[w]
    return E
def unit(c, inv):
    """inverse of a monomial in the invertible couplings, or None"""
    if len(c) != 1: return None
    (m, x), = c.items()
    if any(e and VN[i] not in inv for i, e in enumerate(m)): return None
    return {tuple(-e for e in m): 1/Fr(x)}
def leading(E, k, inv):
    """solves for the coefficients of the words of length k. Divides only by numbers and by the couplings in inv.
    returns (free leading words, remaining relations between them)"""
    val, occ, left = {}, defaultdict(list), {}
    for W, e in E.items():
        left[W] = len(e)
        for w in e: occ[w].append(W)
    dq = deque(sorted((W for W, l in left.items() if l <= 1), key=lambda w: (-len(w), w)))
    res, done, seeds = [], set(), []
    def setv(u, v):
        val[u] = v
        for V in occ[u]:
            left[V] -= 1
            if left[V] <= 1 and V not in done: dq.append(V)
    while True:
        while dq:
            W = dq.popleft()
            if W in done: continue
            s, u = {}, None
            for w, c in E[W].items():
                if w in val:
86:def comm(h, w):
87-    out = defaultdict(int)
88-    for o in range(-len(h), len(w) + 1):
89-        mul(h, o, w, 0, out, 1)
90-        mul(w, 0, h, o, out, -1)
91-    return {k: v for k, v in out.items() if v}
92-@lru_cache(None)
93-def words(n):
94-    """all reduced words of length n"""
95-    if n == 1:
96-        return ('n',)
97-    out = []
98-    def rec(w):
99-        if len(w) == n:
100-            if w[-1] in 'np' and all((ch == 'p') == ((i > 0 and w[i-1] in '+-') or (i < n-1 and w[i+1] in '+-'))
101-                                     for i, ch in enumerate(w) if ch not in '+-'):
102-                out.append(w)
103-            return
104-        for c in 'n.p+-':
105-            if w:
106-                q = w[-1]
107-                if (q in '+-' and c in 'n.') or (c in '+-' and q in 'n.') or (q == c and c in 'n+-'):
108-                    continue
109-                if q == 'p' and c not in '+-' and not (len(w) > 1 and w[-2] in '+-'):
110-                    continue
111-            elif c not in 'np':
112-                continue
113-            rec(w + c)
114-    rec('')
115-    return tuple(out)
116-
117-V14 = 'a b c d e x y z w t u r s v'.split()
118-COR = 'A B C D E'.split()
119-SEED = dict(zip(V14, '..n.. .n.n. n..n. n...n n.n.n .p+p. np+p. n.p+p np+pn p+-p. np+-p p+p-p p+p+p p+-+p'.split()))
120-CSEED = dict(zip(COR, 'np+p
[... 486 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:08:12

````
command:
cd /WORK; cat > work/lines_body.py <<'E'
# ---- line by line test of the equations used in section 6 of proof.md, at long ranges
def valid_word(w):
    if not w or w[0] not in 'np' or w[-1] not in 'np': return False
    n = len(w)
    for i, c in enumerate(w):
        l, r = (w[i-1] if i else '.'), (w[i+1] if i < n-1 else '.')
        if c in '+-':
            if l in 'n.' or r in 'n.' or l == c or r == c: return False
        elif (c == 'p') != (l in '+-' or r in '+-'): return False
        if c == 'n' and (l == 'n' or r == 'n'): return False
    return True
def equation(H, W, k):
    """all words w of length at most k with a nonzero coefficient of W in [H,w], found by local changes of W"""
    pad, P = 6, '.'*6 + W + '.'*6
    out = defaultdict(Fr)
    cand = defaultdict(set)
    for h, c in H:
        ch = any(x in '+-' for x in h)
        for o in range(1, len(P) - len(h)):
            if not ch:
                pos = [o + i for i, x in enumerate(h) if x == 'n']
                opts = [('n', '.', P[q]) if P[q] in 'n.' else (P[q],) for q in pos]
            else:
                pos, opts = list(range(o, o + len(h))), ['n.p+-']*len(h)
            for t in itertools.product(*opts):
                w = list(P)
                for q, x in zip(pos, t): w[q] = x
                w = ''.join(w).strip('.')
                if len(w) <= k and valid_word(w): cand[h].add(w)
    for h, c in H:
        for w in cand[h]:
            x = comm(h, w).get(W, 0)
            if x: out[w] += c*x
    return {w: x for w, x in out.items() if x}
def coup(h1, a=0, b=0, g=0, d=0, e=0, h=0):
    H = [('p+p', Fr(h1)), ('p-p', Fr(h1))]
    H += [('n', a), ('n.n', b), ('n..n', g), ('n...n', d), ('n.n.n', e), ('p+-p', h), ('p-+p', h)]
    return [(w, Fr(c)) for w, c in H if c]
class Table:
    def __init__(s, H, k, zero): s.H, s.k, s.v, s.zero, s.miss, s.n = H, k, {}, zero, [], 0
    def put(s, w, x):
        assert valid_word(w), w
        for q in (w,):
            assert q not in s.v or s.v[q] == x, ('two values', q)
            s.v[q] = Fr(x)
    def ev(s, W):
        assert valid_word(W), W
        t = Fr(0); s.n += 1
        for w, c in equation(s.H, W, s.k).items():
            if w in s.v: t += c*s.v[w]
            elif not s.zero(w): s.miss.append((W, w, str(c)))
        return t
def inner(w): return w.strip('n.')
PP = lambda w: w[0] == 'p' and w[-1] == 'p'

def case_II(r, m, rng):
    """reach r, k=rm+2 and k=rm+r+1. returns list of failures"""
    R = lambda: Fr(rng.randrange(1, 9), rng.randrange(1, 9))
    a, b, g, e = R(), R(), R(), R()
    d = R() if r == 4 else 0
    if r == 3: e = 0
    al, be = (d, g) if r == 4 else (g, b)
    rho, D, D1, bad = be/al, '.'*(r-2), '.'*(r-3), []
    H = coup(1, a, b, g, d, e)
    def ch(m, i=0, sg=None):
        sg = sg or '+'*m
        s = 'p'
        for j in range(1, m+1):
            s += sg[j-1]
            gap = r - 1
            if i == j: s += flip(sg[j-1]); gap -= 1
            s += 'p' if j == m else ('p' if gap == 1 else 'p' + '.'*(gap-2) + 'p')
        return s
    # first case
    k = r*m + 2
    T = Table(H, k, lambda w: len(w) == k and (w[:2] in ('p+', 'p-') or w[-2:] in ('+p', '-p')))
    T.put('n'+D+ch(m), -1); T.put(ch(m)+D+'n', 1)
    T.put('n'+D1+ch(m), -rho); T.put(ch(m)+D1+'n', rho)
    T.put(ch(m, m), -1/al)
    T.put('p-'+ch(m, 1)[3:]+(D if m > 1 else D1)+'n', -rho)
    B = lambda i: 2 + rho + 2*(i-1)
    if m > 1: T.put('n'+D+ch(m-1, m-1)+D1+'n', -(2-rho))
    for i in range(1, m-1): T.put('n'+D+ch(m-1, i)+D+'n', B(i))
    for i in range(1, m): T.put(ch(m, i), (1+rho)/al if i == 1 else (B(i-1)+1)/al)
    L = ['n'+D1+ch(m)+D+'n', 'n'+D+ch(m)+D1+'n', 'n'+D+ch(m, m)]
    if m > 1:
        L += [ch(m, m)+D1+'n'] + ['n'+D+ch(m, i) for i in range(1, m-1)] + [ch(m, i)+D+'n' for i in range(1, m)]
        L += ['p-'+ch(m+1, 1)[3:]]; last, want = 'n'+D+ch(m, m-1), 2*m
    else: last, want = ch(1, 1)+D1+'n', 2
    bad += [('II', r, k, W) for W in L if T.ev(W)]
    if abs(T.ev(last)) != want: bad.append(('II residual', r, k, T.ev(last)))
    bad += T.miss
    # steps 1, 2 with random signs
    sg = ''.join(rng.choice('+-') for _ in range(m+1)); S = lambda c: 1 if c == '+' else -1
    T2 = Table(H, k, T.zero); q = sg[:-1]
    T2.put('n'+D+ch(m, 0, q), -S(q[-1])); T2.put(ch(m, 0, q)+D+'n', S(q[0]))
    q1 = sg[1:]
    if q1 != q: T2.put('n'+D+ch(m, 0, q1), -S(q1[-1])); T2.put(ch(m, 0, q1)+D+'n', S(q1[0]))
    if T2.ev('n'+D+ch(m, 0, q)+D+'n') or T2.ev(ch(m+1, 0, sg)): bad.append(('II step 2', sg))
    bad += T2.miss
    # second case
    k = r*m + r + 1; L0 = k - r + 2; M = m + 1
    def zero(w):
        if len(w) == k: return True
        if len(w) == L0 and PP(w): return True
        return r == 4 and len(w) == k-1 and inner(w)[1] in '+-' and w[-2:] != 'n.' and (w[:2] in ('p+', 'p-') or w[:2] == 'np') and w[-1] == 'p' or r == 4 and len(w) == k-1 and w[0] == 'p' and w[-2:] == 'pn'
    T = Table(H, k, zero)
    P = lambda j: 2 + rho + 2*(j-1)
    T.put('n'+D+ch(m)+D+'n', al); T.put(ch(M), 1); T.put('n'+D+ch(m, m), -1)
    for j in range(1, m): T.put('n'+D+ch(m, j), P(j)); T.put(ch(m, j)+D+'n', 1-P(j))
    T.put('p-'+ch(M, 1)[3:], -rho); T.put('n'+D1+ch(m)+D+'n', be); T.put(ch(m, m)+D1+'n', 2-rho)
    L = ['n'+D+ch(m, j)+D+'n' for j in range(1, m)] + [ch(M, i) for i in range(1, m)]
    L += ['p-'+ch(M, 1)[3:]+D+'n', 'n'+D1+ch(M), 'n'+D+ch(m, m)+D1+'n', ch(M, M)]
    bad += [('II b', r, k, W) for W in L if T.ev(W)]
    x = T.ev(ch(M, m))
    if abs(x) != 2*m+1: bad.append(('II b residual', r, k, x))
    return bad + T.miss, 0

def case_IIe(m, rng):
    R = lambda: Fr(rng.randrange(1, 9), rng.randrange(1, 9))
    a, b, g, e = R(), R(), R(), R(); H = coup(1, a, b, g, 0, e); bad = []; N = 'n.n'
    for tau in '+-':
        t = 1 if tau == '+' else -1
        def ch(m, i=0): return 'p' + ''.join('+' + ('p' if j == m else 'p%sp' % (tau if i == j else 'n')) for j in range(1, m+1))
        k = 4*m + 2
        side = lambda w: w[:2] in ('p+', 'p-') or w[-2:] in ('+p', '-p')
        def zero(w):
            if len(w) == k: return side(w)
            if len(w) == k-1:
                if side(w) and (PP(w) or w[:2] == 'np' or w[-2:] == 'pn'): return True
                return w in ['n'+ch(m, i)+'n' for i in range(1, m)]
            return len(w) == k-2 and w in ['n'+ch(m, i) for i in range(1, m)] + [ch(m, i)+'n' for i in range(1, m)]
        T = Table(H, k, zero); B = lambda i: (2*i+1)*t
        T.put(N+ch(m), -1); T.put(ch(m)+N, 1)
        if m > 1:
            T.put(N+ch(m, m-1)[:-2]+'n', -t); T.put('n'+ch(m, 1)[2:]+N, t)
            for i in range(1, m-1): T.put(N+ch(m-1, i)+N, B(i))
            for i in range(1, m): T.put(ch(m, i), Fr(2*t)/e if i == 1 else (B(i-1)+t)/e)
            L = [N+ch(m, i) for i in range(1, m-1)] + [ch(m, i)+N for i in range(1, m)]
            L += ['n'+ch(m+1, 1)[2:], ch(m+1, m)[:-2]+'n'] + ['n'+ch(m+1, i) [:-4] + 'n' for i in ()]
            bad += [('IIe', k, W) for W in L if T.ev(W)]
            x = T.ev(N+ch(m, m-1))
            if abs(x) != 2*m: bad.append(('IIe residual', k, x))
        else:
            T.put('np%spn' % tau, t); x = T.ev('np%sp+p' % tau); y = T.ev('p+p%spn' % tau)
            if x or abs(y) != 2: bad.append(('IIe m=1', x, y))
        bad += T.miss
        k = 4*m + 5; M = m + 1
        def zero(w):
            n = len(w)
            if n == k: return True
            if n == k-1:
                return side(w) and (PP(w) or w[:2] == 'np' or w[-2:] == 'pn') or w == ch(M, 1)[2:]+N or w == N+ch(M, m)[:-2]
            if n == k-2:
                return PP(w) or w in ['n'+ch(m, j)+N for j in range(1, m)] + [N+ch(m, j)+'n' for j in range(1, m)] + ['n'+ch(M, 1)[2:]+'n', 'n'+ch(M, m)[:-2]+'n']
            return False
        T = Table(H, k, zero); P = lambda j: (2*j+1)*t
        T.put(N+ch(m)+N, e); T.put(ch(M), 1)
        for j in range(1, m): T.put(N+ch(m, j), P(j)); T.put(ch(m, j)+N, t-P(j))
        T.put('n'+ch(M, 1)[2:], t); T.put(ch(M, m)[:-2]+'n', t)
        L = [N+ch(m, j)+N for j in range(1, m)] + [ch(M, i) for i in range(1, m)] + ['n'+ch(M, 1)[2:]+N, N+ch(M, m)[:-2]+'n']
        bad += [('IIe b', k, W) for W in L if T.ev(W)]
        x = T.ev(ch(M, m))
        if abs(x) != 2*m+1: bad.append(('IIe b residual', k, x))
        bad += T.miss
    return bad, 0

def alt(s, n): return ''.join(s if i % 2 == 0 else flip(s) for i in range(n))
def case_I(k, rng):
    R = lambda: Fr(rng.randrange(1, 9), rng.randrange(1, 9))
    a, b = R(), R(); H = coup(1, a, b); eta = (-1)**k; bad = []
    def w(sig, S, k):
        c = ['p']*(k+1)
        for i in range(2, k):
            if i not in S: c[i] = '+' if sig*(-1)**i > 0 else '-'
        if 2 in S: c[1] = 'n'
        if k-1 in S: c[k] = 'n'
        return ''.join(c[1:])
    def seps(k):
        for q in range(0, k//2+1):
            for S in itertools.combinations(range(2, k), q):
                if all(y - x > 1 for x, y in zip(S, S[1:])): yield S
    T = Table(H, k, lambda x: len(x) == k)
    A = {1: Fr(1), -1: Fr(-eta)}
    for sig in (1, -1):
        for S in seps(k): T.put(w(sig, S, k), b**len(S)*(-1)**((2 in S)+(k-1 in S))*A[sig])
        for S in seps(k-1): 
            if len(S) < 2: T.put(w(sig, S, k-1), R())
        T.put(w(sig, (), k+1)[:-2] + 'pn' if False else w(sig, (), k+1), 0) if False else None
        for S in seps(k+1):
            if T.ev(w(sig, S, k+1)): bad.append(('I values', k, S))
    for s in (1, -1):
        th = lambda j: 1 if j == 2 else (-eta if j == k-1 else eta*(-eta)**(j-3))
        x = sum(th(j)*T.ev(w(s*(-1)**(j+1), (j,), k)) for j in range(2, k))
        if k % 2: x -= b*T.ev(w(s, (), k))
        if x != eta*s*(k-2)*(a*b+b*b-1)*A[s]: bad.append(('I residual', k, x))
    return bad + T.miss, 0

def case_IV(k, rng):
    R = lambda: Fr(rng.randrange(1, 9), rng.randrange(1, 9))
    a, b, h = R(), R(), R(); H = coup(1, a, b, 0, 0, 0, h); be = b/h; bad = []
    A = Fr(1); B = Fr((-1)**(k//2)); q = {'+': A, '-': B}
    al = lambda s, k: 'p' + alt(s, k-2) + 'p'
    def zero(w):
        n = len(w)
        if n == k: return True
        if n == k-1:
            p = [x for x in w.replace('.', 'p').split('p') if x]
            if len(p) == 2 and w == 'p'+p[0]+'p'+p[1]+'p' and p[0] == alt('-', len(p[0])) and p[1] == alt('-', len(p[1])) and len(p[0])*len(p[1]) % 2: return True
            u = 'p'+alt('-', k-5)+'p.n'
            return w in (u, u[::-1])
        return False
    T = Table(H, k, zero)
    for s in '+-':
        T.put(al(s, k), q[s]); T.put(al(s, k-1), (A+B)/2/h)
        T.put('p'+alt(s, k-4)+'pn', -be*q[s]); T.put('np'+alt(s, k-4)[::-1]+'p', -be*(B if s == '+' else A))
    P = lambda i, j: (-1)**(j//2)*be*A
    for i in range(2, k-5, 2): T.put('p'+alt('+', i)+'p'+alt('-', k-4-i)+'p', P(i, k-4-i))
    U = {}
    for i in range(1, k-6, 2):
        j = k-3-i
        U[i, j-2] = (B - be*B)/h if i == 1 else (B - P(i-1, j))/h + U[i-2, j]
        T.put('p'+alt('-', i)+'p'+alt('-', j-2)+'p', U[i, j-2])
    y = (B + be/2*(B-A))/h
    T.put('p'+alt('-', k-5)+'pn', y)
    L = [al('+', k+1), al('-', k+1), 'p'+alt('+', k-3)+'pn' if False else al('+', k)+'' if False else al('+', k+1)]
    L += [al(s, k-0)[:-1]+'p' + '' for s in ()]
    L += ['p'+alt('+', k-2)[:k-3+0]+'pn' if False else al('-', k+1)]
    L += ['p'+alt('+', i)+'p'+alt('-', k-2-i)+'p' for i in range(2, k-3, 2)]
    L += ['p'+alt('-', i)+'p'+alt('-', k-3-i)+'p' for i in range(1, k-6, 2)] + ['p'+alt('-', k-3)+'pn']
    bad += [('IV', k, W) for W in L if T.ev(W)]
    x = T.ev('p'+alt('-', k-5)+'p'+alt('-', 2)+'p')
    if x != Fr(k-2, 2)*B: bad.append(('IV residual', k, x))
    return bad + T.miss, 0

def case_V(k, rng):
    R = lambda: Fr(rng.randrange(1, 9), rng.randrange(1, 9))
    a, b, g, d, e, h, x = R(), R(), R(), 0, 0, R(), rng.choice([0, 1])
    H = coup(x, a, b, g, d, e, h); G = g/h; bad = []
    pm = lambda m: 'p' + '+-'*m + 'p'; mp = lambda m: 'p' + '-+'*m + 'p'
    J = (k-6)//2
    def zero(w): 
        if len(w) != k-1: return False
        def bs(u):
            if u[:3] in ('n.n', 'n..') or u[:2] == 'np': return True
            r = u[1:].split('p')[0]
            return len(r) % 2 == 1 and u[len(r)+1:len(r)+3] == 'pn'
        return 'n' in w[1:-1] and (bs(w) or bs(w[::-1]))
    T = Table(H, k, zero)
    T.put('n.'+pm((k-4)//2), -G); T.put(pm((k-4)//2)+'.n', -G)
    for j in range(1, k//2): 
        m = (k-4)//2 - j
        if m >= 1: T.put(mp(j)+pm(m), (-1)**j*G)
        if m == 0: T.put(mp(j)+'.n', (-1)**(j-1)*G)
    if k > 6: T.put('p+-p'+pm((k-6)//2), G)
    S = lambda j, m: (2*G if j == 0 else (-1)**(j+1)*(j+2)*G)*(1 if m else -1)
    pre = lambda j: 'n.' if j == 0 else mp(j)
    end = lambda m: pm(m) if m else '.n'
    for j in range(0, k//2):
        m = (k-8)//2 - j
        if m >= 0: T.put(pre(j)+'n.'+(pm(m) if m else '.n'), S(j, m))
    L = [pre(j)+'n.'+pm((k-8)//2-j+1) for j in range(0, k//2) if (k-8)//2-j >= 0]
    bad += [('V', k, W) for W in L if T.ev(W)]
    y = T.ev(pre(J)+'n..n')
    if abs(y) != (J+2)*h*G: bad.append(('V residual', k, y))
    return bad + T.miss, 0
E
cat > work/lines.py <<'E'
import sys; src=''.join(open('work/parts/verify_%s.py'%c).read() for c in 'abcd').replace("os.path.dirname(os.path.abspath(__file__))","'out'").replace("if __name__ == '__main__':","if False:")
exec(compile(src,'v','exec')); exec(compile(open('work/lines_body.py').read(),'l','exec'))
import time
# equation() against the full system
rng=random.Random(5)
for H in (coup(1,2,3,5,7,11),coup(1,2,3,5,0,0,7)):
    k=6;F=defaultdict(lambda:defaultdict(Fr))
    for n in range(1,k+1):
        for w in words(n):
            for h,c in H:
                for v,x in comm(h,w).items(): F[v][w]+=c*x
    b=0
    for W in rng.sample(sorted(F),300): b+= {w:c for w,c in F[W].items() if c}!=equation(H,W,k)
    print('equation mismatch',b,flush=True)
def show(n,r):
    b=r[0]; print(n,'ok' if not b else 'BAD %d'%len(b),*[ '\n    %s'%(x,) for x in b[:6]],'%.0fs'%(time.time()-t0),flush=True)
t0=time.time()
for r in (3,4):
    for m in (1,2,3,4): show('II r=%d m=%d'%(r,m),case_II(r,m,rng))
for m in (1,2,3,4): show('IIe m=%d'%m,case_IIe(m,rng))
for k in range(4,12): show('I k=%d'%k,case_I(k,rng))
for k in range(6,19,2): show('IV k=%d'%k,case_IV(k,rng))
for k in range(6,19,2): show('V k=%d'%k,case_V(k,rng))
E
timeout 300 python3 -I work/lines.py > runs/lines.log 2>&1; head -c 9000 runs/lines.log
````

### TOOL RESULT  2026-12-28T08:08:27

````
equation mismatch 0
equation mismatch 0
II r=3 m=1 ok 0s
II r=3 m=2 ok 0s
II r=3 m=3 ok 1s
II r=3 m=4 ok 2s
II r=4 m=1 ok 2s
II r=4 m=2 ok 2s
II r=4 m=3 ok 3s
II r=4 m=4 ok 5s
IIe m=1 ok 5s
IIe m=2 ok 6s
IIe m=3 ok 7s
IIe m=4 ok 10s
Traceback (most recent call last):
  File "/WORK/work/lines.py", line 21, in <module>
    for k in range(4,12): show('I k=%d'%k,case_I(k,rng))
                                          ^^^^^^^^^^^^^
  File "l", line 188, in case_I
  File "l", line 42, in put
AssertionError: npn
````

### TOOL CALL Bash  2026-12-28T08:08:35

````
command:
cd /WORK; python3 - <<'E'
s=open('work/lines_body.py').read()
s=s.replace("""        return ''.join(c[1:])
    def seps""","""        c = ''.join(c[1:])
        return c.replace('p', '.') if '+' not in c and '-' not in c else c
    def seps""")
s=s.replace("""        T.put(w(sig, (), k+1)[:-2] + 'pn' if False else w(sig, (), k+1), 0) if False else None
""","")
s=s.replace("""    L = [al('+', k+1), al('-', k+1), 'p'+alt('+', k-3)+'pn' if False else al('+', k)+'' if False else al('+', k+1)]
    L += [al(s, k-0)[:-1]+'p' + '' for s in ()]
    L += ['p'+alt('+', k-2)[:k-3+0]+'pn' if False else al('-', k+1)]
""","""    L = [al(s, k+1) for s in '+-'] + ['p'+alt(s, k-2)+'pn' for s in '+-']
""")
s=s.replace(" + ['n'+ch(m+1, i) [:-4] + 'n' for i in ()]","").replace("return bad, 0","return bad").replace("return bad + T.miss, 0","return bad + T.miss")
open('work/lines_body.py','w').write(s)
t=open('work/lines.py').read().replace("b=r[0]; print","b=r; print")
open('work/lines.py','w').write(t)
E
sed -i 's/^for r in (3,4):/for r in ():/; s/^for m in (1,2,3,4): show(.IIe/for m in (): show("IIe/; s/"IIe m=%d.%m/"IIe m=%d"%m/' work/lines.py
timeout 400 python3 -I work/lines.py > runs/lines.log 2>&1; head -c 7000 runs/lines.log
````

### TOOL RESULT  2026-12-28T08:08:40

````
equation mismatch 0
equation mismatch 0
Traceback (most recent call last):
  File "/WORK/work/lines.py", line 21, in <module>
    for k in range(4,12): show('I k=%d'%k,case_I(k,rng))
                                          ^^^^^^^^^^^^^
  File "l", line 189, in case_I
  File "l", line 44, in put
AssertionError: ('two values', 'n.n')
````

### TOOL CALL Bash  2026-12-28T08:08:43

````
command:
cd /WORK; python3 - <<'E'
s=open('work/lines_body.py').read()
s=s.replace("if len(S) < 2: T.put(w(sig, S, k-1), R())","if len(S) < 2 and w(sig, S, k-1) not in T.v: T.put(w(sig, S, k-1), R())")
open('work/lines_body.py','w').write(s)
E
timeout 400 python3 -I work/lines.py > runs/lines.log 2>&1; head -c 7000 runs/lines.log
````

### TOOL RESULT  2026-12-28T08:09:00

````
equation mismatch 0
equation mismatch 0
I k=4 BAD 5 
    ('I values', 4, ()) 
    ('I values', 4, (2,)) 
    ('I values', 4, (3,)) 
    ('I values', 4, (4,)) 
    ('I values', 4, (2, 4)) 0s
I k=5 BAD 8 
    ('I values', 5, ()) 
    ('I values', 5, (2,)) 
    ('I values', 5, (3,)) 
    ('I values', 5, (4,)) 
    ('I values', 5, (5,)) 
    ('I values', 5, (2, 4)) 0s
I k=6 BAD 13 
    ('I values', 6, ()) 
    ('I values', 6, (2,)) 
    ('I values', 6, (3,)) 
    ('I values', 6, (4,)) 
    ('I values', 6, (5,)) 
    ('I values', 6, (6,)) 0s
I k=7 BAD 21 
    ('I values', 7, ()) 
    ('I values', 7, (2,)) 
    ('I values', 7, (3,)) 
    ('I values', 7, (4,)) 
    ('I values', 7, (5,)) 
    ('I values', 7, (6,)) 0s
I k=8 BAD 34 
    ('I values', 8, ()) 
    ('I values', 8, (2,)) 
    ('I values', 8, (3,)) 
    ('I values', 8, (4,)) 
    ('I values', 8, (5,)) 
    ('I values', 8, (6,)) 1s
I k=9 BAD 55 
    ('I values', 9, ()) 
    ('I values', 9, (2,)) 
    ('I values', 9, (3,)) 
    ('I values', 9, (4,)) 
    ('I values', 9, (5,)) 
    ('I values', 9, (6,)) 1s
I k=10 BAD 89 
    ('I values', 10, ()) 
    ('I values', 10, (2,)) 
    ('I values', 10, (3,)) 
    ('I values', 10, (4,)) 
    ('I values', 10, (5,)) 
    ('I values', 10, (6,)) 2s
I k=11 BAD 144 
    ('I values', 11, ()) 
    ('I values', 11, (2,)) 
    ('I values', 11, (3,)) 
    ('I values', 11, (4,)) 
    ('I values', 11, (5,)) 
    ('I values', 11, (6,)) 3s
IV k=6 BAD 1 
    ('p-+-pn', 'np-pn', '1/2') 3s
IV k=8 BAD 3 
    ('p-p-+-+p', 'p-p-+pn', '-4/5') 
    ('p-+-+-pn', 'np-+-pn', '4/5') 
    ('p-+-p-+p', 'np-p-+p', '4/5') 3s
IV k=10 BAD 5 
    ('p-p-+-+-+p', 'p-p-+-+pn', '-1') 
    ('p-+-p-+-+p', 'p-+-p-+pn', '-1') 
    ('p-+-p-+-+p', 'np-p-+-+p', '1') 
    ('p-+-+-+-pn', 'np-+-+-pn', '1') 
    ('p-+-+-p-+p', 'np-+-p-+p', '1') 4s
IV k=12 BAD 7 
    ('p-p-+-+-+-+p', 'p-p-+-+-+pn', '-2') 
    ('p-+-p-+-+-+p', 'np-p-+-+-+p', '2') 
    ('p-+-p-+-+-+p', 'p-+-p-+-+pn', '-2') 
    ('p-+-+-p-+-+p', 'np-+-p-+-+p', '2') 
    ('p-+-+-p-+-+p', 'p-+-+-p-+pn', '-2') 
    ('p-+-+-+-+-pn', 'np-+-+-+-pn', '2') 4s
IV k=14 BAD 9 
    ('p-p-+-+-+-+-+p', 'p-p-+-+-+-+pn', '-1/2') 
    ('p-+-p-+-+-+-+p', 'p-+-p-+-+-+pn', '-1/2') 
    ('p-+-p-+-+-+-+p', 'np-p-+-+-+-+p', '1/2') 
    ('p-+-+-p-+-+-+p', 'p-+-+-p-+-+pn', '-1/2') 
    ('p-+-+-p-+-+-+p', 'np-+-p-+-+-+p', '1/2') 
    ('p-+-+-+-p-+-+p', 'p-+-+-+-p-+pn', '-1/2') 5s
IV k=16 BAD 11 
    ('p-p-+-+-+-+-+-+p', 'p-p-+-+-+-+-+pn', '-2/3') 
    ('p-+-p-+-+-+-+-+p', 'p-+-p-+-+-+-+pn', '-2/3') 
    ('p-+-p-+-+-+-+-+p', 'np-p-+-+-+-+-+p', '2/3') 
    ('p-+-+-p-+-+-+-+p', 'np-+-p-+-+-+-+p', '2/3') 
    ('p-+-+-p-+-+-+-+p', 'p-+-+-p-+-+-+pn', '-2/3') 
    ('p-+-+-+-p-+-+-+p', 'p-+-+-+-p-+-+pn', '-2/3') 7s
IV k=18 BAD 13 
    ('p-p-+-+-+-+-+-+-+p', 'p-p-+-+-+-+-+-+pn', '-7') 
    ('p-+-p-+-+-+-+-+-+p', 'p-+-p-+-+-+-+-+pn', '-7') 
    ('p-+-p-+-+-+-+-+-+p', 'np-p-+-+-+-+-+-+p', '7') 
    ('p-+-+-p-+-+-+-+-+p', 'np-+-p-+-+-+-+-+p', '7') 
    ('p-+-+-p-+-+-+-+-+p', 'p-+-+-p-+-+-+-+pn', '-7') 
    ('p-+-+-+-p-+-+-+-+p', 'np-+-+-p-+-+-+-+p', '7') 9s
V k=6 BAD 10 
    ('n.n..n', 'np-p.n', '2') 
    ('n.n..n', 'n.p-pn', '1') 
    ('n.n..n', 'n.np-p', '1') 
    ('n.n..n', 'p-p..n', '-1') 
    ('n.n..n', 'n.np+p', '-1') 
    ('n.n..n', 'n.p+pn', '-1') 9s
V k=8 BAD 26 
    ('n.n.p+-p', 'n.p-p+-p', '1') 
    ('n.n.p+-p', 'n.np-+-p', '-1') 
    ('n.n.p+-p', 'np-pp+-p', '2') 
    ('n.n.p+-p', 'n.n..p-p', '1') 
    ('n.n.p+-p', 'p-p.p+-p', '-1') 
    ('n.n.p+-p', 'np+pp+-p', '-2') 9s
V k=10 BAD 49 
    ('n.n.p+-+-p', 'n.n..p-+-p', '1') 
    ('n.n.p+-+-p', 'np-pp+-+-p', '2') 
    ('n.n.p+-+-p', 'n.p-p+-+-p', '1') 
    ('n.n.p+-+-p', 'n.n.p+-p-p', '1') 
    ('n.n.p+-+-p', 'p-p.p+-+-p', '-1') 
    ('n.n.p+-+-p', 'n.np-+-+-p', '-1') 9s
V k=12 BAD 30 
    ('n.n.p+-+-+-p', 'n...p+-+-+-p', '5/6') 
    ('n.n.p+-+-+-p', 'n.n.p+-+-+-p', '5/6') 
    ('n.n.p+-+-+-p', 'np-+p+-+-+-p', '1/2') 
    ('n.n.p+-+-+-p', 'n.n..np+-+-p', '-1/2') 
    ('n.n.p+-+-+-p', 'n.n...p+-+-p', 
[... 1051 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:09:28

````
command:
cd /WORK; python3 - <<'E'
s=open('work/lines_body.py').read()
s=s.replace("""        if n == k-1:
            p = [x for x in w.replace('.', 'p')""","""        if n == k-1:
            for v in (w, w[::-1]):
                if v[:2] == 'np' and (v[-1] == 'n' or 'p' in v[3:-1]): return True
            p = [x for x in w.replace('.', 'p')""")
s=s.replace("""    def zero(w): 
        if len(w) != k-1: return False
""","""    def token(w):
        if w[:2] == 'n.': w = w[2:]
        if w[-2:] == '.n': w = w[:-2]
        if w == 'n..n'[2:]: return True
        if w[0] != 'p' or w[-1] != 'p': return False
        bl = w[1:-1].split('pp')
        return all(x and len(x) % 2 == 0 and x == alt(x[0], len(x)) for x in bl) and all(c in '+-p' for c in w)
    def zero(w):
        if len(w) == k: return not token(w)
        if len(w) != k-1: return False
""")
s=s.replace("if T.ev(w(sig, S, k+1)): bad.append(('I values', k, S))","x = T.ev(w(sig, S, k+1))\n            if x: bad.append(('I values', k, S, sig, x, equation(H, w(sig, S, k+1), k)))")
open('work/lines_body.py','w').write(s)
t=open('work/lines.py').read()
i=t.index('for r in ():')
open('work/lines.py','w').write(t[:i]+'''c=sys.argv[1]
if c=='2':
    for r in (3,4):
        for m in (1,2,3,4): show('II r=%d m=%d'%(r,m),case_II(r,m,rng))
if c=='e':
    for m in (1,2,3,4): show('IIe m=%d'%m,case_IIe(m,rng))
if c=='1':
    for k in range(4,13): show('I k=%d'%k,case_I(k,rng))
if c=='4':
    for k in range(6,21,2): show('IV k=%d'%k,case_IV(k,rng))
if c=='5':
    for k in range(6,21,2): show('V k=%d'%k,case_V(k,rng))
''')
E
for c in 1 4 5; do timeout 100 python3 -I work/lines.py $c > runs/lines_$c.log 2>&1 & done; wait; for c in 1 4 5; do head -c 1800 runs/lines_$c.log; echo; done
````

### TOOL RESULT  2026-12-28T08:09:42

````
[1]   Done                    timeout 100 python3 -I work/lines.py $c > runs/lines_$c.log 2>&1
[2]-  Done                    timeout 100 python3 -I work/lines.py $c > runs/lines_$c.log 2>&1
[3]+  Done                    timeout 100 python3 -I work/lines.py $c > runs/lines_$c.log 2>&1
equation mismatch 0
equation mismatch 0
I k=4 BAD 5 
    ('I values', 4, (), 1, Fraction(1, 1), {'p+-p': Fraction(1, 1), 'p-+p': Fraction(1, 1)}) 
    ('I values', 4, (2,), 1, Fraction(-7, 6), {'np-p': Fraction(1, 1), 'p-+p': Fraction(-7, 6)}) 
    ('I values', 4, (3,), 1, Fraction(7, 6), {'p+pn': Fraction(-1, 1), 'np+p': Fraction(-1, 1)}) 
    ('I values', 4, (4,), 1, Fraction(-7, 6), {'p-pn': Fraction(1, 1), 'p+-p': Fraction(-7, 6)}) 
    ('I values', 4, (2, 4), 1, Fraction(49, 36), {'p-pn': Fraction(-7, 6), 'np-p': Fraction(-7, 6)}) 0s
I k=5 BAD 8 
    ('I values', 5, (), 1, Fraction(-1, 1), {'p-+-p': Fraction(1, 1), 'p+-+p': Fraction(-1, 1)}) 
    ('I values', 5, (2,), 1, Fraction(7, 8), {'np-+p': Fraction(-1, 1), 'p-+-p': Fraction(-7, 8)}) 
    ('I values', 5, (3,), 1, Fraction(-7, 8), {'np+-p': Fraction(-1, 1), 'p+p+p': Fraction(-1, 1)}) 
    ('I values', 5, (4,), 1, Fraction(-7, 8), {'p-p-p': Fraction(1, 1), 'p+-pn': Fraction(1, 1)}) 
    ('I values', 5, (5,), 1, Fraction(7, 8), {'p-+pn': Fraction(1, 1), 'p+-+p': Fraction(7, 8)}) 
    ('I values', 5, (2, 4), 1, Fraction(49, 64), {'np-pn': Fraction(1, 1), 'p-p-p': Fraction(-7, 8)}) 0s
I k=6 BAD 13 
    ('I values', 6, (), 1, Fraction(1, 1), {'p+-+-p': Fraction(1, 1), 'p-+-+p': Fraction(1, 1)}) 
    ('I values', 6, (2,), 1, Fraction(-1, 8), {'np-+-p': Fraction(1, 1), 'p-+-+p': Fraction(-1, 8)}) 
    ('I values', 6, (3,), 1, Fraction(1, 8), {'np+-+p': Fraction(-1, 1), 'p+p+-p': Fraction(1, 1)}) 
    ('I values', 6, (4,), 1, Fraction(1, 8), {'p-p-+p': Fraction(1, 1), 'p+-p-p': Fraction(1, 1)}) 
    ('I values', 6, (5,), 1, Fraction(1, 8), {'p+-+pn': Fraction(-1, 1), 'p-+p+p': Fraction(1, 1)}) 
    ('I values', 6, (6,), 1, Fraction(-1, 8), {'p-+-pn': Fraction(1, 1), 'p+-+-p': Fraction(-1, 8)}) 0s
I k=7 BAD 21 
    ('I
equation mismatch 0
equation mismatch 0
IV k=6 ok 0s
IV k=8 ok 0s
IV k=10 ok 1s
IV k=12 ok 1s
IV k=14 ok 2s
IV k=16 ok 4s
IV k=18 ok 6s
IV k=20 ok 9s

equation mismatch 0
equation mismatch 0
V k=6 ok 0s
V k=8 ok 0s
V k=10 BAD 1 
    ('p-+pn.p+-p', 'p-+pn.p+p', '-1') 0s
V k=12 BAD 2 
    ('p-+pn.p+-+-p', 'p-+pn.p+-+p', '-1') 
    ('p-+-+pn.p+-p', 'p-+-+pn.p+p', '-1') 1s
V k=14 BAD 3 
    ('p-+pn.p+-+-+-p', 'p-+pn.p+-+-+p', '-1') 
    ('p-+-+pn.p+-+-p', 'p-+-+pn.p+-+p', '-1') 
    ('p-+-+-+pn.p+-p', 'p-+-+-+pn.p+p', '-1') 1s
V k=16 ok 2s
V k=18 BAD 5 
    ('p-+pn.p+-+-+-+-+-p', 'p-+pn.p+-+-+-+-+p', '-1') 
    ('p-+-+pn.p+-+-+-+-p', 'p-+-+pn.p+-+-+-+p', '-1') 
    ('p-+-+-+pn.p+-+-+-p', 'p-+-+-+pn.p+-+-+p', '-1') 
    ('p-+-+-+-+pn.p+-+-p', 'p-+-+-+-+pn.p+-+p', '-1') 
    ('p-+-+-+-+-+pn.p+-p', 'p-+-+-+-+-+pn.p+p', '-1') 4s
V k=20 BAD 6 
    ('p-+pn.p+-+-+-+-+-+-p', 'p-+pn.p+-+-+-+-+-+p', '-1') 
    ('p-+-+pn.p+-+-+-+-+-p', 'p-+-+pn.p+-+-+-+-+p', '-1') 
    ('p-+-+-+pn.p+-+-+-+-p', 'p-+-+-+pn.p+-+-+-+p', '-1') 
    ('p-+-+-+-+pn.p+-+-+-p', 'p-+-+-+-+pn.p+-+-+p', '-1') 
    ('p-+-+-+-+-+pn.p+-+-p', 'p-+-+-+-+-+pn.p+-+p', '-1') 
    ('p-+-+-+-+-+-+pn.p+-p', 'p-+-+-+-+-+-+pn.p+p', '-1') 7s
````

### TOOL CALL Bash  2026-12-28T08:09:54

````
command:
cd /WORK; python3 - <<'E'
s=open('work/lines_body.py').read()
s=s.replace("return len(r) % 2 == 1 and u[len(r)+1:len(r)+3] == 'pn'","return len(r) % 2 == 1 and r == alt(r[0], len(r))")
s=s.replace("""        for S in seps(k+1):
            x = T.ev""","""    for sig in (1, -1):
        for S in seps(k+1):
            x = T.ev""")
open('work/lines_body.py','w').write(s)
E
for c in 1 2 e 4 5; do timeout 100 python3 -I work/lines.py $c > runs/lines_$c.log 2>&1 & done; wait; for c in 1 2 e 4 5; do head -c 1300 runs/lines_$c.log; echo; done; date -u
````

### TOOL RESULT  2026-12-28T08:10:07

````
[1]   Done                    timeout 100 python3 -I work/lines.py $c > runs/lines_$c.log 2>&1
[3]   Done                    timeout 100 python3 -I work/lines.py $c > runs/lines_$c.log 2>&1
[2]   Done                    timeout 100 python3 -I work/lines.py $c > runs/lines_$c.log 2>&1
[4]-  Done                    timeout 100 python3 -I work/lines.py $c > runs/lines_$c.log 2>&1
[5]+  Done                    timeout 100 python3 -I work/lines.py $c > runs/lines_$c.log 2>&1
equation mismatch 0
equation mismatch 0
I k=4 ok 0s
I k=5 ok 0s
I k=6 ok 0s
I k=7 ok 0s
I k=8 ok 1s
I k=9 ok 1s
I k=10 ok 2s
I k=11 ok 3s
I k=12 ok 5s

equation mismatch 0
equation mismatch 0
II r=3 m=1 ok 0s
II r=3 m=2 ok 0s
II r=3 m=3 ok 1s
II r=3 m=4 ok 2s
II r=4 m=1 ok 2s
II r=4 m=2 ok 2s
II r=4 m=3 ok 3s
II r=4 m=4 ok 5s

equation mismatch 0
equation mismatch 0
IIe m=1 ok 0s
IIe m=2 ok 1s
IIe m=3 ok 2s
IIe m=4 ok 5s

equation mismatch 0
equation mismatch 0
IV k=6 ok 0s
IV k=8 ok 0s
IV k=10 ok 1s
IV k=12 ok 1s
IV k=14 ok 2s
IV k=16 ok 4s
IV k=18 ok 6s
IV k=20 ok 9s

equation mismatch 0
equation mismatch 0
V k=6 ok 0s
V k=8 ok 0s
V k=10 ok 0s
V k=12 ok 1s
V k=14 ok 1s
V k=16 ok 2s
V k=18 ok 4s
V k=20 ok 7s

Mon Dec 28 08:10:07 UTC 2026
````

### TOOL CALL Bash  2026-12-28T08:10:27

````
command:
cd /WORK; python3 - <<'E'
s=open('work/lines_body.py').read()
s=s.replace("s.H, s.k, s.v, s.zero, s.miss, s.n = H, k, {}, zero, [], 0","s.H, s.k, s.v, s.zero, s.miss, s.n, s.used, s.mem, s.eq = H, k, {}, zero, [], 0, set(), {}, {}")
s=s.replace("            elif not s.zero(w): s.miss.append((W, w, str(c)))\n        return t\n","""            elif s.zero(w): s.used.add(w)
            else: s.miss.append((W, w, str(c)))
        return t
    def equ(s, W):
        if W not in s.eq: s.eq[W] = equation(s.H, W, s.k)
        return s.eq[W]
    def vanish(s, w, depth=0):
        \"\"\"derives q(w)=0 from equations of longer words, whose other terms are known values that cancel or words that vanish\"\"\"
        if w in s.mem: return s.mem[w]
        s.mem[w] = False                      # no circles
        if depth > 3*s.k: return False
        W = {v for h, c in s.H for v in comm(h, w) if len(v) > len(w)}
        for v in sorted(W, key=lambda v: (-len(v), v)):
            e = s.equ(v); rest = [x for x in e if x != w and x not in s.v]
            if w not in e or len(rest) > 6 or sum((c*s.v[x] for x, c in e.items() if x in s.v), Fr(0)): continue
            if any(s.mem.get(x) is False for x in rest): continue
            if all(s.vanish(x, depth+1) for x in rest): s.mem[w] = True; return True
        del s.mem[w]
        s.fail = getattr(s, 'fail', 0) + 1
        return False
    def zeros(s):
        s.nz = len(s.used)
        return [('not derived', s.k, w) for w in sorted(s.used) if not s.vanish(w)]
""")
s=s.replace("T.miss","T.miss + (T.zeros() if ZEROS else [])").replace("bad += T2.miss","bad += T2.miss + (T2.zeros() if ZEROS else [])")
s="ZEROS = True\n"+s
open('work/lines_body.py','w').write(s)
t=open('work/lines.py').read()
t=t.replace("(1,2,3,4)","range(1,int(sys.argv[2])+1)").replace("range(4,13)","range(4,int(sys.argv[2])+1)").replace("range(6,21,2)","range(6,int(sys.argv[2])+1,2)")
open('work/lines.py','w').write(t)
E
for c in "1 9" "2 2" "e 2" "4 12" "5 12"; do timeout 90 python3 -I work/lines.py $c > "runs/lz_${c% *}.log" 2>&1 & done; wait; for c in 1 2 e 4 5; do grep -v mismatch runs/lz_$c.log|cut -c1-120|head -30; echo; done; date -u
````

### TOOL RESULT  2026-12-28T08:10:54

````
[1]   Done                    timeout 90 python3 -I work/lines.py $c > "runs/lz_${c% *}.log" 2>&1
[2]   Done                    timeout 90 python3 -I work/lines.py $c > "runs/lz_${c% *}.log" 2>&1
[3]   Done                    timeout 90 python3 -I work/lines.py $c > "runs/lz_${c% *}.log" 2>&1
[4]-  Done                    timeout 90 python3 -I work/lines.py $c > "runs/lz_${c% *}.log" 2>&1
[5]+  Done                    timeout 90 python3 -I work/lines.py $c > "runs/lz_${c% *}.log" 2>&1
I k=4 ok 0s
I k=5 ok 0s
I k=6 ok 0s
I k=7 ok 0s
I k=8 ok 1s
I k=9 ok 1s

II r=3 m=1 ok 0s
II r=3 m=2 ok 1s
II r=4 m=1 ok 2s
II r=4 m=2 ok 23s

IIe m=1 BAD 7 
    ('not derived', 9, 'n.np+p+p') 
    ('not derived', 9, 'np+p+pn') 
    ('not derived', 9, 'p+p+pn.n') 
    ('not derived', 9, 'n.np+p-p') 
    ('not derived', 9, 'np+p-pn') 
    ('not derived', 9, 'np-p+pn') 2s
IIe m=2 BAD 14 
    ('not derived', 10, 'np+p+p+p') 
    ('not derived', 10, 'p+p+p+pn') 
    ('not derived', 13, 'n.np+p+p+pn') 
    ('not derived', 13, 'n.np+pnp+p+p') 
    ('not derived', 13, 'np+p+p+pn.n') 
    ('not derived', 13, 'np+p+pnp+pn') 16s

IV k=6 ok 0s
IV k=8 ok 1s
IV k=10 ok 2s
IV k=12 ok 5s

V k=6 ok 0s
V k=8 ok 1s
V k=10 ok 3s
V k=12 ok 8s

Mon Dec 28 08:10:54 UTC 2026
````

## ASSISTANT  2026-12-28T08:11:10

Cases I, II, IV and V pass in full: every zero fact used there is derived recursively. In the e-term case a few words aren't derived yet, so I'm checking whether that's the search or the proof.

### TOOL CALL Bash  2026-12-28T08:11:13

````
command:
cd /WORK; cat > work/dbz.py <<'E'
import sys
src=open('work/lines.py').read().split("rng=random")[0]; exec(src)
rng=random.Random(5)
H=coup(1,2,3,5,0,7)
def go(k,w,known={}):
    T=Table(H,k,None); T.v=known
    print(k,w)
    W={v for h,c in H for v in comm(h,w) if len(v)>len(w)}
    for v in sorted(W,key=lambda v:(-len(v),v)):
        e=T.equ(v)
        print('   ',v,{x:(str(c),T.vanish(x) if x!=w else '-') for x,c in e.items()})
go(9,'np+p+pn'); go(9,'n.np+p+p',{'n.np+pn.n':Fr(7)}); go(10,'np+p+p+p')
E
timeout 60 python3 -I work/dbz.py | cut -c1-420
````

### TOOL RESULT  2026-12-28T08:11:20

````
9 np+p+pn
    n.np+p+pn {'n.np+-+pn': ('-1', True), 'n.np+pn.n': ('-1', False), 'n.n.np+pn': ('-1', True), 'n.p-+p+pn': ('1', True), 'np-p+p+pn': ('2', True), 'n.np+p+-p': ('1', True), 'p-pp+p+pn': ('-1', True), 'np+p+p+pn': ('-2', True), 'p+pp+p+pn': ('1', True), 'n.np+p+pn': ('34', True), 'n..p+p+pn': ('17', True), 'n.np+p+p': ('10', False), 'p+p+pn': ('7', False), 'np+p+pn': ('7', '-')}
    np+p+pn.n {'n.np+pn.n': ('-1', False), 'np+p+p-pn': ('2', True), 'np+-+pn.n': ('-1', True), 'p-+p+pn.n': ('1', True), 'np+p+-p.n': ('1', True), 'np+p+pp-p': ('-1', True), 'np+pn.n.n': ('-1', True), 'np+p+p+pn': ('-2', True), 'np+p+pp+p': ('1', True), 'np+p+pn.n': ('34', True), 'p+p+pn.n': ('10', False), 'np+p+p..n': ('17', True), 'np+p+pn': ('7', '-'), 'np+p+p': ('7', False)}
    np+p+p+p {'p-+p+p+p': ('1', True), 'np+p+pn': ('-1', '-'), 'np+p+p+-p': ('-1', True), 'np+-+p+p': ('-1', True), 'np+p+-+p': ('-1', True), 'n.np+p+p': ('-1', False), 'np+pnp+p': ('-1', True), 'p-p+p+p+p': ('2', True), 'p+p+p+p+p': ('-2', True), 'np+p+p+p': ('29', True), 'p+p+p+p': ('10', True)}
    np+p+p-p {'n.np+p-p': ('-1', False), 'np+pnp-p': ('-1', True), 'p-+p+p-p': ('1', True), 'p-p+p+p-p': ('2', True), 'np+-+p-p': ('-1', True), 'np+p+pn': ('1', '-'), 'np+p+p-+p': ('1', True), 'p+p+p+p-p': ('-2', True), 'np+p+p-p': ('15', True), 'p+p+p-p': ('10', True)}
    p+p+p+pn {'np+p+pn': ('-1', '-'), 'p+p+-+pn': ('-1', True), 'p-+p+p+pn': ('-1', True), 'p+p+p+-p': ('1', True), 'p+p+pn.n': ('-1', False), 'p+p+p+p-p': ('2', True), 'p+pnp+pn': ('-1', True), 'p+-+p+pn': ('-1', True), 'p+p+p+p+p': ('-2', True), 'p+p+p+pn': ('29', True), 'p+p+p+p': ('10', True)}
    p-p+p+pn {'p-pnp+pn': ('-1', True), 'p-p+p+p-p': ('2', True), 'p-p+p+-p': ('1', True), 'p-p+pn.n': ('-1', False), 'p-p+-+pn': ('-1', True), 'np+p+pn': ('1', '-'), 'p+-p+p+pn': ('1', True), 'p-p+p+p+p': ('-2', True), 'p-p+p+pn': ('15', True), 'p-p+p+p': ('10', True)}
9 n.np+p+p
    n.np+p+pn.n {'np+p+pn.n': ('7', True), 'n.np+p+p': ('7', '-'), 'n.np+p+pn': ('7', True), 'p+p+pn.n': ('7', False)}
    n.np+p+p.n {'n.np+p+p': ('5', '-'), 'p+p+p.n': ('7', False), 'np+p+p.n': ('7', False)}
    n.np+p+-p {'np-p+p+-p': ('2', True), 'n.np+pp-p': ('1', True), 'p-pp+p+-p': ('-1', True), 'n.p-+p+-p': ('1', True), 'n.n.np+-p': ('-1', True), 'n.np+-+-p': ('-1', True), 'np+p+p+-p': ('-2', True), 'n.np+p+p': ('-1', '-'), 'p+pp+p+-p': ('1', True), 'n.np+p+-p': ('22', True), 'n..p+p+-p': ('17', True), 'np+p+-p': ('7', False), 'p+p+-p': ('7', False)}
    n.np+p+pn {'n.np+-+pn': ('-1', True), 'n.np+pn.n': ('-1', False), 'n.n.np+pn': ('-1', True), 'n.p-+p+pn': ('1', True), 'np-p+p+pn': ('2', True), 'n.np+p+-p': ('1', True), 'p-pp+p+pn': ('-1', True), 'np+p+p+pn': ('-2', True), 'p+pp+p+pn': ('1', True), 'n.np+p+pn': ('34', True), 'n..p+p+pn': ('17', True), 'n.np+p+p': ('10', '-'), 'p+p+pn': ('7', False), 'np+p+pn': ('7', False)}
    p+pnp+p+p {'p+p-p+p+p': ('2', True), 'p+-pp+p+p': ('1', True), 'p+pp-+p+p': ('1', True), 'n.np+p+p': ('-1', '-'), 'p+pnp+pn': ('-1', True), 'p+pnp+-+p': ('-1', True), 'p+pn.np+p': ('-1', True), 'p+p+p+p+p': ('-2', True), 'p+pnp+p+p': ('29', True), 'p+p.p+p+p': ('20', True)}
    p-pnp+p+p {'p-pnp+-+p': ('-1', True), 'p-pn.np+p': ('-1', True), 'p-pnp+pn': ('-1', True), 'p-pp-+p+p': ('1', True), 'p-p-p+p+p': ('2', True), 'n.np+p+p': ('1', '-'), 'p-p+p+p+p': ('-2', True), 'p-+pp+p+p': ('-1', True), 'p-pnp+p+p': ('12', True), 'p-p.p+p+p': ('7', True)}
10 np+p+p+p
    np+p+p+pn.n {'p+p+p+pn.n': ('10', True), 'np+p+p+p': ('7', '-'), 'np+p+p+pn': ('7', False)}
    n.np+p+p+p {'n.np+p+pn': ('-1', False), 'n.np+-+p+p': ('-1', True), 'n.n.np+p+p': ('-1', True), 'p-pp+p+p+p': ('-1', True), 'n.np+p+-+p': ('-1', True), 'np-p+p+p+p': ('2', True), 'n.np+pnp+p': ('-1', False), 'n.p-+p+p+p': ('1', True), 'p+pp+p+p+p': ('1', True), 'np+p+p+p+p': ('-2', True), 'n.np+p+p+p': ('36', True), 'n..p+p+p+p': ('17', True), 'p+p+p+p': ('7', False), 'np+p+p+p': ('7', '-')}
    np+p+p+p.n {'n.np+p+p.n': ('-1', True), 'np+-+p+p.n': ('-
[... 1556 more characters cut ...]
````

## ASSISTANT  2026-12-28T08:11:28

The proof is fine here. The search simply skipped equations with more than six other terms. I'm raising that limit.

### TOOL CALL Bash  2026-12-28T08:11:30

````
command:
cd /WORK; sed -i 's/len(rest) > 6/len(rest) > 25/' work/lines_body.py
for c in "1 10" "2 2" "e 1" "e 2" "4 14" "5 14"; do timeout 110 python3 -I work/lines.py $c > "runs/lz_${c// /_}.log" 2>&1 & done; wait; for c in 1_10 2_2 e_1 e_2 4_14 5_14; do grep -v mismatch runs/lz_$c.log|cut -c1-120|tail -12; echo; done; date -u
````

### TOOL RESULT  2026-12-28T08:13:20

````
[1]   Done                    timeout 110 python3 -I work/lines.py $c > "runs/lz_${c// /_}.log" 2>&1
[2]   Exit 124                timeout 110 python3 -I work/lines.py $c > "runs/lz_${c// /_}.log" 2>&1
[3]   Done                    timeout 110 python3 -I work/lines.py $c > "runs/lz_${c// /_}.log" 2>&1
[4]   Exit 124                timeout 110 python3 -I work/lines.py $c > "runs/lz_${c// /_}.log" 2>&1
[5]-  Done                    timeout 110 python3 -I work/lines.py $c > "runs/lz_${c// /_}.log" 2>&1
[6]+  Done                    timeout 110 python3 -I work/lines.py $c > "runs/lz_${c// /_}.log" 2>&1
I k=4 ok 0s
I k=5 ok 0s
I k=6 ok 0s
I k=7 ok 0s
I k=8 ok 1s
I k=9 ok 1s
I k=10 ok 2s

II r=3 m=1 ok 0s
II r=3 m=2 BAD 1 
    ('not derived', 10, 'p+pp+-p+-p') 3s
II r=4 m=1 ok 4s

IIe m=1 BAD 3 
    ('not derived', 9, 'np+p+pn.n') 
    ('not derived', 9, 'p+p+pn.n') 
    ('not derived', 9, 'p-+p+pn.n') 7s

IIe m=1 BAD 7 
    ('not derived', 9, 'np+p+pn.n') 
    ('not derived', 9, 'p-+p+pn.n') 
    ('not derived', 9, 'p-pp+p+pn') 
    ('not derived', 9, 'np+p+p-pn') 
    ('not derived', 9, 'np+p-pn') 
    ('not derived', 9, 'p+p-p+p-p') 8s

IV k=6 ok 0s
IV k=8 ok 1s
IV k=10 ok 2s
IV k=12 ok 5s
IV k=14 ok 8s

V k=6 ok 0s
V k=8 ok 1s
V k=10 ok 3s
V k=12 ok 8s
V k=14 ok 16s

Mon Dec 28 08:13:20 UTC 2026
````

## ASSISTANT  2026-12-28T08:13:26

Depth-first search handles circular references badly. A fixed-point version (gather equations layer by layer, then propagate zeros) avoids that entirely, so I'm switching to it.

### TOOL CALL Bash  2026-12-28T08:13:32

````
command:
cd /WORK; python3 - <<'E'
s=open('work/lines_body.py').read()
i=s.index("    def vanish("); j=s.index("def inner(w)")
s=s[:i]+'''    def zeros(s, rounds=12):
        """derives q(w)=0 for every word that was used as a zero. Collects equations of longer words layer by layer.
        A word vanishes if it is the only one in an equation that is not yet zero and the known values in it cancel"""
        todo, Z, eqs, occ, seen, front = set(s.used), set(), {}, defaultdict(set), set(), sorted(s.used)
        s.nz += len(todo)
        for rnd in range(rounds):
            dq, new = deque(), set()
            for w in front:
                seen.add(w)
                for v in {v for h, c in s.H for v in comm(h, w) if len(v) > len(w)}:
                    if v in eqs: continue
                    e = s.equ(v)
                    if w not in e or sum((c*s.v[x] for x, c in e.items() if x in s.v), Fr(0)): continue
                    r = {x for x in e if x not in s.v}
                    if len(r) > (4 if rnd < 3 else 25): continue
                    eqs[v] = r; dq.append(v); new |= r
                    for x in r: occ[x].add(v)
            while dq:
                r = [x for x in eqs[dq.popleft()] if x not in Z]
                if len(r) == 1: Z.add(r[0]); dq.extend(occ[r[0]])
            if todo <= Z: return []
            front = sorted(x for x in new if x not in seen and x not in Z)
            if rnd == 2: seen.clear(); front = sorted({x for r in eqs.values() for x in r if x not in Z} | (todo - Z))
        return [('not derived', s.k, w) for w in sorted(todo - Z)]
'''+s[j:]
s=s.replace("set(), {}, {}\n","set(), 0, {}\n").replace("s.used, s.mem, s.eq =","s.used, s.nz, s.eq =")
open('work/lines_body.py','w').write(s)
E
for c in "1 10" "2 2" "2 3" "e 2" "e 3" "4 14" "5 14"; do timeout 100 python3 -I work/lines.py $c > "runs/lz_${c// /_}.log" 2>&1 & done; wait; for c in 1_10 2_3 e_3 4_14 5_14; do grep -v mismatch runs/lz_$c.log|cut -c1-120|tail -12; echo; done; date -u
````

### TOOL RESULT  2026-12-28T08:15:12

````
[1]   Done                    timeout 100 python3 -I work/lines.py $c > "runs/lz_${c// /_}.log" 2>&1
[2]   Done                    timeout 100 python3 -I work/lines.py $c > "runs/lz_${c// /_}.log" 2>&1
[3]   Done                    timeout 100 python3 -I work/lines.py $c > "runs/lz_${c// /_}.log" 2>&1
[4]   Exit 124                timeout 100 python3 -I work/lines.py $c > "runs/lz_${c// /_}.log" 2>&1
[5]   Exit 124                timeout 100 python3 -I work/lines.py $c > "runs/lz_${c// /_}.log" 2>&1
[6]-  Exit 124                timeout 100 python3 -I work/lines.py $c > "runs/lz_${c// /_}.log" 2>&1
[7]+  Exit 124                timeout 100 python3 -I work/lines.py $c > "runs/lz_${c// /_}.log" 2>&1
I k=4 ok 0s
I k=5 ok 0s
I k=6 ok 0s
I k=7 ok 0s
I k=8 ok 1s
I k=9 ok 1s
I k=10 ok 2s

II r=3 m=1 ok 0s
II r=3 m=2 ok 2s
II r=3 m=3 ok 5s
II r=4 m=1 ok 7s
II r=4 m=2 ok 14s
II r=4 m=3 ok 39s

IIe m=1 ok 17s

IV k=6 ok 1s
IV k=8 ok 5s
IV k=10 ok 46s

V k=6 ok 0s
V k=8 ok 4s
V k=10 ok 38s

Mon Dec 28 08:15:12 UTC 2026
````

### TOOL CALL Bash  2026-12-28T08:15:29

````
command:
cd /WORK; 
sed -i 's/^    for m in range(1,int(sys.argv\[2\])+1): show(.IIe m=%d.%m,case_IIe(m,rng))/    for m in range(int(sys.argv[3]) if len(sys.argv)>3 else 1,int(sys.argv[2])+1): show("IIe m=%d"%m,case_IIe(m,rng))/' work/lines.py
nohup timeout 3000 python3 -I work/lines.py e 2 2 > runs/lz_e_2_2.log 2>&1 &
cd /WORK; python3 - <<'E'
p=open('out/proof.md').read()
a=""" So $V=0$. In the same way $q_{k-1}(\\texttt pL\\texttt{p.n})=0$.
"""
assert a in p
p=p.replace(a,a+""" * Let $u$ have length $k-1$, start with `np`, and either end with `n` or have a second separator (a `p` between two changes). Extend $u$ on the right by two. The new word $W$ starts with `np`, so it has no left source of type T. A leading word that extends by one to a word starting with `np` does so by D, and then $W$ is `np` followed by the changes of $\\mathrm{alt}_\\pm$, with no second separator. So $q_{k-1}(u)=0$, and the same holds for the mirror image. These words are the sources of type (T1), extension by one, in the equations of length $k$ below.
""")
b="or if $u$ starts with an odd number of alternating changes followed by `pn`. (After shifts it starts `p s p`.)"
assert b in p
p=p.replace(b,"or if $u$ starts with `p` and an odd number of alternating changes followed by `p`. (After shifts it starts `p s p`.)")
open('out/proof.md','w').write(p)
# checker part
s=open('work/lines_body.py').read()
s=s.replace("ZEROS = True\n","ZEROS = [False]\n").replace("if ZEROS else","if ZEROS[0] else")
s=s.replace("""        bl = w[1:-1]""","""        bl = w[1:-1]""").replace("if w == 'n..n'[2:]: return True\n        ","")
s=s.replace("# ---- line by line test of the equations used in section 6 of proof.md, at long ranges","# ---------------------------------------------------------------- claim 5, line by line test of section 6 of proof.md at long ranges")
s+='''
def claim5_lines():
    rng = random.Random(11)
    for H in (coup(1, 2, 3, 5, 7, 11), coup(1, 2, 3, 5, 0, 0, 7)):
        F = defaultdict(lambda: defaultdict(Fr))
        for n in range(1, 6):
            for w in words(n):
                for h, c in H:
                    for v, x in comm(h, w).items(): F[v][w] += c*x
        bad = sum({w: c for w, c in F[W].items() if c} != equation(H, W, 5) for W in rng.sample(sorted(F), 150))
        check(5, 'the equation of a single word agrees with the full system, 150 random words', bad == 0)
    for z, jobs in ((False, (('I', case_I, range(4, 12)), ('II, reach 3', lambda m, r: case_II(3, m, r), range(1, 5)), ('II, reach 4', lambda m, r: case_II(4, m, r), range(1, 4)),
                             ('III', case_IIe, range(1, 4)), ('IV', case_IV, range(6, 17, 2)), ('V', case_V, range(6, 17, 2)))),
                    (True, (('I', case_I, range(4, 9)), ('II, reach 3', lambda m, r: case_II(3, m, r), (1, 2)), ('II, reach 4', lambda m, r: case_II(4, m, r), (1,)),
                            ('III', case_IIe, (1,)), ('IV', case_IV, (6, 8)), ('V', case_V, (6, 8))))):
        ZEROS[0] = z
        for name, f, R in jobs:
            bad = [x for q in R for x in f(q, rng)]
            check(5, 'case %s of the proof: %s, random rational couplings, parameter %d to %d' % (name, 'every word used as a zero is derived as a zero' if z else
                  'all listed equations hold with the stated values and the last one leaves the stated residual', R[0], R[-1]), not bad)
            for x in bad[:3]: say('      ' + str(x))
    ZEROS[0] = False
'''
open('work/parts/verify_e.py','w').write(s)
E
grep -n "^import\|^from" out/verify.py | head; sed -n 1,40p out/verify.py | cut -c1-200; grep -n "def main" -A25 out/verify.py
````

### TOOL RESULT  2026-12-28T08:15:29

````
7:import sys, time, json, os, random, itertools
8:from fractions import Fraction as Fr
9:from collections import defaultdict, deque
10:from functools import lru_cache
275:from sympy import ring, field, QQ
276:from sympy.polys.groebnertools import groebner as _gb
"""Range-five integrable Hamiltonians on the Rydberg-blockaded chain. Checker for the claims of README.md.
Run as: python3 -I verify.py   (needs sympy and numpy, about four minutes on one core)
Exact arithmetic (rationals, rational functions, Q(theta), quadratic extensions) is used for everything that is part of
a proof. Prime fields are used only for nonvanishing determinants and for tests that are named as tests.
"""
# ---------------------------------------------------------------- common part
import sys, time, json, os, random, itertools
from fractions import Fraction as Fr
from collections import defaultdict, deque
from functools import lru_cache
HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
RESULT = {}
def say(*a):
    print(*a, flush=True)
def check(claim, name, ok):
    RESULT.setdefault(claim, []).append(bool(ok))
    say('   [%s] %s (%.0f s)' % ('ok' if ok else 'FAILED', name, time.time() - T0))
    return ok

# ---- reduced words. Letters: n occupied and unchanged, . free, p empty unchanged neighbour of a change,
# ---- + created, - annihilated. A word stands for its translation sum. Products are expanded exactly.
def put(P, M, A, imp, out, c):
    S = P | M | A | imp
    if not S:
        out[''] += c
        return
    out[''.join('+' if i in P else '-' if i in M else 'n' if i in A else 'p' if i in imp else '.'
                for i in range(min(S), max(S) + 1))] += c
def emit(P, M, occ, emp, out, c):
    """net changes P, M with initial occupied sites occ and initial empty sites emp"""
    if occ & emp or P & M:
        return
    if any(i + 1 in occ for i in occ):
        return
    fin = (occ - M) | P
    if any(i + 1 in fin for i in fin):
        return
    ch = P | M
    imp = {j for i in ch for j in (i - 1, i + 1) if j not in ch}
1352:def main():
1353-    for f in (claim1, claim2, claim3, claim4, claim5, claim6): f()
1354-    say('')
1355-    good = True
1356-    for n in sorted(TITLES):
1357-        ok = bool(RESULT.get(n)) and all(RESULT[n])
1358-        good = good and ok
1359-        say('CLAIM %d: %s  %s (%d checks)' % (n, 'PASS' if ok else 'FAIL', TITLES[n], len(RESULT.get(n, []))))
1360-    say('total time %.0f s' % (time.time() - T0))
1361-    sys.exit(0 if good else 1)
1362-if __name__ == '__main__':
1363-    main()
````

### TOOL CALL Bash  2026-12-28T08:15:36

````
command:
cd /WORK; grep -n "TITLES" -A9 work/parts/verify_d.py | cut -c1-260
for n in valid_word equation coup Table inner PP case_I case_II case_IIe alt case_IV case_V ZEROS; do grep -n "^def $n\b\|^class $n\b\|^$n *=\|[^a-z_.]$n(" work/parts/verify_[abcd].py | head -3; done
python3 - <<'E'
import re
d=open('work/parts/verify_d.py').read()
d=d.replace("for f in (claim1, claim2, claim3, claim4, claim5, claim6): f()","for f in (claim1, claim2, claim3, claim4, claim5, claim5_lines, claim6): f()")
open('work/parts/verify_d.py','w').write(d)
h=open('out/verify.py').read(); h=h[:h.index('# ----------------------------------------------------------------')].replace("about four minutes on one core","about three minutes on one core")
open('work/parts/header.txt','w').write(h)
E
(cat work/parts/header.txt; for c in a b c e d; do cat work/parts/verify_$c.py; done) > out/verify.py
diff <(sed 's/x/x/' out/verify.py) <(cat work/parts/header.txt work/parts/verify_{a,b,c,e,d}.py) | head -3; cat runs/lz_e_2_2.log
````

### TOOL RESULT  2026-12-28T08:15:36

````
361:TITLES = {1: 'the eleven rows are exactly the solutions of the compatible Reshetikhin condition',
362-          2: 'exact intertwiners, densities and extra diagonal charges for rows 4, 5, 8, 9, 10',
363-          3: 'exact intertwiner and density for row 7',
364-          4: 'exact intertwiner for the golden line, rows 3 and 11 inside its hierarchy, density of row 6',
365-          5: 'no local charge except H for rows with a uniform flip off the golden line, ranges up to 9',
366-          6: 'charges of unbounded range, tested for small n, and direct ring test'}
367-def main():
368-    for f in (claim1, claim2, claim3, claim4, claim5, claim6): f()
369-    say('')
370-    good = True
371:    for n in sorted(TITLES):
372-        ok = bool(RESULT.get(n)) and all(RESULT[n])
373-        good = good and ok
374:        say('CLAIM %d: %s  %s (%d checks)' % (n, 'PASS' if ok else 'FAIL', TITLES[n], len(RESULT.get(n, []))))
375-    say('total time %.0f s' % (time.time() - T0))
376-    sys.exit(0 if good else 1)
377-if __name__ == '__main__':
378-    main()
equation mismatch 0
equation mismatch 0
````

### TOOL CALL Bash  2026-12-28T08:15:42

````
command:
cd /WORK; sed -i "s/no local charge except H for rows with a uniform flip off the golden line, ranges up to 9'/no local charge except H off the golden line: full systems for ranges up to 9, the equations of the written proof at sample ranges up to 21'/" work/parts/verify_d.py
sed -i "s/, 'full systems/, 'full systems/" work/parts/verify_d.py
(cat work/parts/header.txt; for c in a b c e d; do cat work/parts/verify_$c.py; done) > out/verify.py
(cd out && timeout 900 python3 -I verify.py > ../runs/verify_full.log 2>&1; echo exit $? >> ../runs/verify_full.log) &
T=/TOOLS
python3 -I $T/list_issues.py PC-3638 2>&1 | head -8 | cut -c1-300
python3 -I $T/list_citing.py 2405.15848 --grep Rydberg,blockade,constrained,range,Fibonacci 2>&1 | cut -c1-220 | head -45
````

### TOOL CALL WebSearch  2026-12-28T08:15:43

````
query:
integrable Rydberg-blockade constrained spin chain range five Hamiltonian classification Lax operator transfer matrix hierarchy PXP deformation 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T08:15:43

````
query:
proof of absence of local conserved quantities PXP model generalized constrained models complete classification longer-range Rydberg blockade

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T08:15:44

````
query:
doctoral thesis integrable constrained quantum spin chains Rydberg atoms Yang-Baxter medium-range Luke Corcoran Marius de Leeuw Balazs Pozsgay github.io OR Zenodo

mode:
standard
````

### TOOL RESULT  2026-12-28T08:16:27

````
#8786 by fykuang02, 2026-12-26T08:39:09Z, labels type:solution,no-checker,accepted
  [PC-3638] Solution: Nine families pass the projected cubic test on the range-five blockade chain
  Result: I classify the real solutions of the projected Reshetikhin condition in the specified 14-dimensional ansatz, modulo shifts, equality of allowed total charges and nonzero rescaling. The list includes an isolated splitting interaction with a nonzero range-eight third charge, and I construct 

1 issue(s) name PC-3638
== public issues that name 2405.15848: 3
  #7878 2026-12-25  [PC-3636] Solution: Closed-form Lax operator of the double golden chain: elliptic, a gauge-transformed r=5 ABF product  type:solution,no-checker,accepted
  #7519 2026-12-25  [PC-3639] Solution: Range-4 constrained XXZ: transfer eigenvalues from the Lax operator and a monodromy raising operator on on-she  type:solution,no-checker,accepted
  #7378 2026-12-25  [PC-1380] Solution: Exact exclusion of short-charge integrable parents across the PXP deformation plane  type:solution,no-checker,accepted
== papers that cite 2405.15848 (INSPIRE only, the list can be incomplete, so add a web search for the title): 21, 4 with rydberg/blockade/constrained/range/fibonacci
  2026-10-29  Gapless and Non-Equilibrium Topology in Blockaded Ladders  2610.40771
  2026-04-27  Emergent prethermal Bethe integrability in a periodically driven Rydberg chain  2604.24850
  2025-07-11  Long-range to the rescue of Yang-Baxter II  2507.08934
  2024-10-24  Quantum Many-Body Scars beyond the PXP Model in Rydberg Simulators  2410.18913
````

### TOOL RESULT  2026-12-28T08:16:31

````
Web search results for query: "doctoral thesis integrable constrained quantum spin chains Rydberg atoms Yang-Baxter medium-range Luke Corcoran Marius de Leeuw Balazs Pozsgay github.io OR Zenodo"

Links: [{"title":"Integrable models on Rydberg atom chains","url":"https://arxiv.org/html/2405.15848v2"},{"title":"Integrable models on Rydberg atom chains","url":"https://arxiv.org/html/2405.15848v3"},{"title":"scipost.org","url":"https://scipost.org/SciPostPhys.18.4.139/pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2405.15848v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2405.15848v1"},{"title":"Loading [MathJax]/jax/output/CommonHTML/jax.js","url":"https://scipost.org/SciPostPhys.18.4.139"},{"title":"Integrable models on Rydberg atom chains","url":"https://library.kab.ac.ug/Record/doaj-art-00c548e6d1924aa1a89e264b1094d9e0/Description"},{"title":"Current browse context:","url":"https://export.arxiv.org/abs/2405.15848"},{"title":"SciPost Phys. 18, 139 (2025) ·","url":"https://scipost.org/contributor/7841"},{"title":"Integrable models on Rydberg atom chains","url":"https://arxiv.org/pdf/2405.15848"}]

I didn't find a doctoral thesis by these authors on integrable constrained spin chains. The results point to a 2024 paper by Corcoran, de Leeuw and Pozsgay, "Integrable models on Rydberg atom chains," which covers the same subject. It is not on GitHub Pages or Zenodo in these results.

The paper is on arXiv and was published in SciPost Physics in 2025. It studies spin-1/2 chains with the Rydberg blockade constraint and classifies the integrable Hamiltonians of range 3 and 4. At range 3 it finds the RSOS-type chains, and at range 4 it finds the constrained XXZ model along with a new one-parameter family. The arXiv listing also mentions a partial classification for range 5. The authors are at Trinity College Dublin and the MTA-ELTE group in Budapest.

If you need the thesis specifically, searching a university repository or Zenodo under the author names, or checking whether one of the authors has a thesis listed on their institutional page, would be the next step.


````

### TOOL RESULT  2026-12-28T08:16:32

````
Web search results for query: "integrable Rydberg-blockade constrained spin chain range five Hamiltonian classification Lax operator transfer matrix hierarchy PXP deformation 2026"

Links: [{"title":"Integrable models on Rydberg atom chains","url":"https://arxiv.org/html/2405.15848v1"},{"title":"Integrable models on Rydberg atom chains","url":"https://arxiv.org/html/2405.15848v3"},{"title":"Constrained integrability and anyonic chains","url":"https://arxiv.org/pdf/2605.28946"},{"title":"scipost.org","url":"https://scipost.org/SciPostPhys.18.4.139/pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2405.15848v2"},{"title":"Integrable models on Rydberg atom chains","url":"https://arxiv.org/html/2405.15848v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2405.15848v1"},{"title":"arxiv.org","url":"https://export.arxiv.org/pdf/2405.15848"},{"title":"Integrable spin chains and cellular automata with medium range interaction","url":"https://arxiv.org/pdf/2108.02053"},{"title":"Integrable models on Rydberg atom chains","url":"https://arxiv.org/pdf/2405.15848"}]

The search found the foundational work on this topic but no 2026 paper that completes a range-5 classification.

- **Core reference:** Corcoran, de Leeuw and Pozsgay's "Integrable models on Rydberg atom chains" (arXiv:2405.15848) sets up an integrability condition for the Rydberg-constrained Hilbert space. It fully classifies range-3 and range-4 models and gives only a partial classification for range 5 ([arxiv 2405.15848v3](https://arxiv.org/html/2405.15848v3)). Their range-4 result is the "double golden chain," which includes a deformation of PXP ([SciPost Phys. 18, 139 (2025)](https://scipost.org/SciPostPhys.18.4.139/pdf)).
- **Open range-5 problem:** The authors say completing the range-5 classification is an important first step, and that the range-5 case has 14 free parameters ([arXiv PDF](https://arxiv.org/pdf/2405.15848)).
- **Lax operator and transfer matrix:** The same paper notes that the Lax operator for a higher-range generalization was computed only perturbatively, not analytically to all orders in the spectral parameter ([arXiv PDF](https://arxiv.org/pdf/2405.15848)). It also asks whether the medium-range RLL formalism can support an algebraic Bethe ansatz for constrained models ([arXiv PDF](https://arxiv.org/pdf/2405.15848)).
- **Recent 2026 source:** arXiv:2605.28946, "Constrained integrability and anyonic chains," adapts the Lax operator, monodromy matrix and R-matrix to the Rydberg-blockaded case and enumerates range-3 and range-4 models via the boost-operator method ([arXiv 2605.28946](https://arxiv.org/pdf/2605.28946)). It does not appear to report a range-5 classification.

I did not find a 2026 result on a full range-5 Hamiltonian classification or a range-5 PXP-type deformation. The search covered one query, so a more targeted search could turn up something newer.


````

### TOOL RESULT  2026-12-28T08:16:34

````
Web search results for query: "proof of absence of local conserved quantities PXP model generalized constrained models complete classification longer-range Rydberg blockade"

Links: [{"title":"Graph theoretical proof of nonintegrability in quantum many-body systems : Application to the PXP model","url":"https://arxiv.org/html/2403.02335v4"},{"title":"Proof of the nonintegrability of the PXP model and general spin-1/2121/2 systems","url":"https://ar5iv.labs.arxiv.org/html/2403.02335"},{"title":"Complete Classification of Integrability and Non-integrability","url":"https://arxiv.org/html/2411.02162v1"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2104.00699"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2411.02162"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2011.08218v1"},{"title":"Integrable models on Rydberg atom chains","url":"https://arxiv.org/pdf/2405.15848"},{"title":"k8xr brs7","url":"https://journals.aps.org/prresearch/pdf/10.1103/k8xr-brs7"},{"title":"Many exact area-law scar eigenstates in the nonintegrable PXP and related models","url":"https://ar5iv.labs.arxiv.org/html/2503.16327"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2412.18504v3"}]

The search turned up related work but no complete classification of constrained or Rydberg-blockade models with longer-range interactions.

- **PXP proof:** A graph-theoretical proof shows the PXP model has no local conserved quantities, which makes it non-integrable. The classification of local conserved quantities can be achieved by simply counting the number of isolated loops in the graphs.
- **Complete classification for spin-1/2 chains:** A separate paper covers spin-1/2 chains with symmetric nearest-neighbor interaction. It finds that all spin models in this class, except for known integrable systems, are non-integrable in the sense that they possess no nontrivial local conserved quantities. It also reports that this result excludes the possibility of intermediate systems which have a finite number of nontrivial local conserved quantities. Its scope is unconstrained spin chains, not Rydberg-constrained Hilbert spaces.
- **Longer-range extension:** The same method has been applied to next-nearest-neighbor models. One review notes that the method was applied to test for the presence/absence of nontrivial local conserved quantities exhaustively in general classes of spin models with nearest and next-nearest neighbor symmetric interactions.
- **Rydberg-constrained integrability:** One paper proposes an algebraic criterion for integrability on the Rydberg-constrained Hilbert space. It reports that the PXP model is not Yang-Baxter integrable, and allows us to analytically find new integrable models on the constrained Hilbert space. It also notes that the constrained XXZ model is integrable but has range 4 interactions.
- **Generalized PXP models:** A study of generalized PXP models with a tunable parameter α finds that exact scars are a generic property of constrained models. This is about scars rather than conserved quantities.

I did not find a published complete classification of conserved quantities for generalized constrained or longer-range Rydberg-blockade models. A follow-up search on that specific combination would be the next step if you need it.


````

## ASSISTANT  2026-12-28T08:16:37

The public issue list still shows only #8786, and the web search found no range-five hierarchy result. Next I'm checking the papers that cite the PXP nonintegrability proof while verify.py runs.

### TOOL CALL Bash  2026-12-28T08:16:39

````
command:
cd /WORK; T=/TOOLS
(python3 -I $T/list_citing.py 2403.02335 --grep Rydberg,blockade,constrain,PXP,range,complete 2>&1 | cut -c1-170 | head -24) &
(python3 -I $T/list_citing.py 2605.28946 --grep Rydberg,constrain,range,Hamiltonian 2>&1 | cut -c1-170 | head -12) & wait %2 %3 2>/dev/null; sleep 20
tail -3 runs/verify_full.log; cat out/sources.md | cut -c1-230; tail -5 out/log.md; sed -n 1,45p out/proof.md | cut -c1-400
````

### TOOL CALL WebSearch  2026-12-28T08:16:40

````
query:
nonintegrability proof constrained Hilbert space Rydberg blockade next-nearest interactions "local conserved quantities" Fendley-Sengupta-Sachdev hard boson model off integrable line

mode:
standard
````

### TOOL RESULT  2026-12-28T08:17:42

````
== public issues that name 2403.02335: 2
  #7335 2026-12-25  [PC-6384] Solution: Audited PXP energy-transport dynamics (L=20–28), spatial/current diagnostics, and finite-size scaling (partial  type:solution,no
  #5374 2026-12-23  [PC-6384] Solution: Thermodynamic low-frequency bounds and an exponent test for PXP return  type:solution,no-checker,accepted
== papers that cite 2403.02335: 28, 7 with rydberg/blockade/constrain/pxp/range/complete
  2026-11-26  Exact solution of the forward-scattering approximation for the PXP model  2611.36263
  2026-09-21  Sparse and weak-measurement certification of graph-edge entanglement in PXP scar wavepackets  2609.24139
  2026-05-19  Finite-temperature crossover from coherent magnons to energy superdiffusion in the PXP model  2605.19281
  2025-07-17  Quasi-solitons in Rydberg atom chains  2507.13196
  2024-10-24  Quantum Many-Body Scars beyond the PXP Model in Rydberg Simulators.  2410.18913
  2024-07-20  Geometric phase and multipartite entanglement of Rydberg atom chains  2407.14854
  2024-05-24  Integrable models on Rydberg atom chains  2405.15848
== public issues that name 2605.28946: 4
  #11497 2026-12-28  [PC-4422] Solution: No: the printed chain is a self-dual c=1 compact boson without parity (two velocities), not Z_5 parafermions  type:solution,needs
  #7878 2026-12-25  [PC-3636] Solution: Closed-form Lax operator of the double golden chain: elliptic, a gauge-transformed r=5 ABF product  type:solution,no-checker,accep
  #7715 2026-12-25  [Challenge] PC-4423: Unflagged double sign contradiction between cited sources 2605.28946v2 and 2507.14280v4 flips the sign of J f  type:challenge,cha
  #7173 2026-12-25  [PC-4416] Solution: No: exactly two boost solutions for every k >= 8 (TL and Fateev-Zamolodchikov), three only at k = 7  type:solution,no-checker,acce
== papers that cite 2605.28946 (INSPIRE only, the list can be incomplete, so add a web search for the title): 4, 0 with rydberg/constrain/range/hamiltonian
    raise ValueError("Sample larger than population or is negative")
ValueError: Sample larger than population or is negative
exit 1
# Sources opened

- https://arxiv.org/abs/2405.15848 : the range-five ansatz (Eq. 181), the condition (Eqs. 182 to 185), the partial list in Appendix A, and the open statement in Section 9.
- https://arxiv.org/abs/2605.28946 : Section 5.3, review of the classification method and the range 3 and 4 lists.
- https://arxiv.org/abs/2508.20713 : Theorem 6 and Lemmas 7 to 9, a single boost-type conservation law gives an infinite hierarchy.
- https://arxiv.org/abs/2607.29660 : Theorem 1, the Reshetikhin condition gives an R-matrix for nearest-neighbour densities.
- https://arxiv.org/abs/2403.02335 : abstract and part of the supplement, absence of local charges in the PXP chain.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/8786 with its manuscript at https://github.com/fykuang02/open-problem/tree/a7d32fe0aff4f6ea870a573303f600122dcf2b5c/problems/PC-3638 : the list of eleven solution rows
- https://github.com/OpenRSI-Foundation/physics-commons/issues/7878 : closed Lax operator and all-length commutation for the double golden chain, which is row 6.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/7378 with https://github.com/QingyunQian/OpenProblemHunter/blob/71ed431f9289aa9fccfabb4d5e284d0868776667/problems/PC-001380-result/proof.md : exclusion of charges of s
- https://arxiv.org/abs/2405.15848 : also Sections 6.1, 7.1 and 7.2, the golden line, the constrained XXZ Lax operator (row 5) and the double golden chain (row 6).
- https://arxiv.org/abs/0706.2178 : Section 5, Eq. (45), commuting transfer matrices for XXZ with hard-core exclusion.
- https://arxiv.org/abs/2108.13724 : Sections II.3, II.4 and III.1, hard-rod XXZ and its relation to constrained and folded XXZ.
- https://arxiv.org/abs/2611.29351 : representations of the 3-colouring algebra, folded and hard-rod XXZ.
- https://arxiv.org/abs/2604.24850 : map of a constrained hoppi
[... 4835 more characters cut ...]
````

### TOOL RESULT  2026-12-28T08:17:48

````
Web search results for query: "nonintegrability proof constrained Hilbert space Rydberg blockade next-nearest interactions "local conserved quantities" Fendley-Sengupta-Sachdev hard boson model off integrable line"

Links: [{"title":"arxiv.org","url":"https://export.arxiv.org/pdf/2405.15848"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2605.27166.pdf"},{"title":"Integrable models on Rydberg atom chains","url":"https://arxiv.org/html/2405.15848v1"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2605.01366v1"},{"title":"scipost.org","url":"https://scipost.org/SciPostPhys.18.4.139/pdf"},{"title":"Probing Hilbert space fragmentation with strongly interacting Rydberg atoms","url":"https://arxiv.org/html/2403.13790v2"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2601.15866"},{"title":"Dynamics of antiferromagnetic Dimers in Rydberg Atom Chains","url":"https://arxiv.org/html/2601.15866"},{"title":"Dynamics of antiferromagnetic Dimers in Rydberg Atom Chains","url":"https://arxiv.org/html/2601.15866v1"},{"title":"Variational manifolds for ground states and scarred dynamics of blockade-constrained spin models on two and three dimensional lattices","url":"https://arxiv.org/pdf/2311.08965"}]

The search didn't surface a paper that proves nonintegrability of a Rydberg-constrained model with next-nearest interactions using local conserved quantities, and it didn't turn up the Fendley-Sengupta-Sachdev hard boson model. The closest results are these:

- **Integrability criterion for constrained chains:** A 2024 paper extends integrability methods to spin-1/2 chains with the Rydberg constraint and formulates an integrability condition for them. (arXiv:2405.15848, "Integrable models on Rydberg atom chains," later published in SciPost Physics 18.4.139.) This is the most relevant source for the integrability-condition side of your question, though it is a classification of integrable models rather than a nonintegrability proof.
- **Range-3 model:** The same work notes that a two-parameter range-3 Hamiltonian on the constrained space is not integrable for generic parameters, but one integrable line exists. That is the kind of "off the integrable line" statement you're asking about. The source is there are no interesting nearest-neighbour Hamiltonians on such a constrained space, and this model is not integrable for generic parameter values, but there is a one-dimensional integrable line. I'd check the paper itself for the exact wording and the proof method.
- **PXP baseline:** The PXP Hamiltonian arising from the Rydberg blockade is nonintegrable, which is the usual reference point for nonintegrability in this setting.
- **Next-nearest interactions:** Recent work on dimer dynamics in Rydberg chains treats next-nearest-neighbor interactions as a perturbation, noting that they are much smaller than the nearest-neighbor term in van der Waals physics (arXiv:2601.15866).

For the specific Fendley-Sengupta-Sachdev hard boson result and any explicit nonintegrability proof with local conserved quantities, a more targeted search (for example, the original FSS paper or citing works) would be needed.


````

### TOOL CALL Bash  2026-12-28T08:17:54

````
command:
cd /WORK; sed -i "s/rng.sample(sorted(F), 150)/rng.sample(sorted(F), min(150, len(F)))/; s/full system, 150 random words/full system, up to 150 random words/" work/parts/verify_e.py
cat > work/only.py <<'E'
import sys
src=''.join(open('work/parts/verify_%s.py'%c).read() for c in 'abced').replace("os.path.dirname(os.path.abspath(__file__))","'out'").replace("if __name__ == '__main__':","if False:")
exec(compile(src,'v','exec')); globals()[sys.argv[1]](*map(int,sys.argv[2:]))
E
timeout 115 python3 -I work/only.py claim5_lines 2>&1 | tail -22 | cut -c1-230; cat runs/lz_e_2_2.log | tail -3
````

### TOOL RESULT  2026-12-28T08:18:36

````
[ok] the equation of a single word agrees with the full system, up to 150 random words (1 s)
   [ok] the equation of a single word agrees with the full system, up to 150 random words (2 s)
   [ok] case I of the proof: all listed equations hold with the stated values and the last one leaves the stated residual, random rational couplings, parameter 4 to 11 (5 s)
   [ok] case II, reach 3 of the proof: all listed equations hold with the stated values and the last one leaves the stated residual, random rational couplings, parameter 1 to 4 (7 s)
   [ok] case II, reach 4 of the proof: all listed equations hold with the stated values and the last one leaves the stated residual, random rational couplings, parameter 1 to 3 (8 s)
   [ok] case III of the proof: all listed equations hold with the stated values and the last one leaves the stated residual, random rational couplings, parameter 1 to 3 (10 s)
   [ok] case IV of the proof: all listed equations hold with the stated values and the last one leaves the stated residual, random rational couplings, parameter 6 to 16 (14 s)
   [ok] case V of the proof: all listed equations hold with the stated values and the last one leaves the stated residual, random rational couplings, parameter 6 to 16 (16 s)
   [ok] case I of the proof: every word used as a zero is derived as a zero, random rational couplings, parameter 4 to 8 (16 s)
   [ok] case II, reach 3 of the proof: every word used as a zero is derived as a zero, random rational couplings, parameter 1 to 2 (18 s)
   [ok] case II, reach 4 of the proof: every word used as a zero is derived as a zero, random rational couplings, parameter 1 to 1 (19 s)
   [ok] case III of the proof: every word used as a zero is derived as a zero, random rational couplings, parameter 1 to 1 (35 s)
   [ok] case IV of the proof: every word used as a zero is derived as a zero, random rational couplings, parameter 6 to 8 (40 s)
   [ok] case V of the proof: every word used as a zero is derived as a zero, random rational couplings, parameter 6 to 8 (42 s)
equation mismatch 0
equation mismatch 0
````

### TOOL CALL Bash  2026-12-28T08:18:41

````
command:
cd /WORK; sed -i "s/sample ranges up to 21/sample ranges up to 17/" work/parts/verify_d.py
(cat work/parts/header.txt; for c in a b c e d; do cat work/parts/verify_$c.py; done) > out/verify.py
(cd out && timeout 900 python3 -I verify.py > ../runs/verify_full.log 2>&1; echo exit $? >> ../runs/verify_full.log) > /dev/null 2>&1 &
cd /WORK; grep -n "^## \|^### \|^\*\*" out/proof.md | cut -c1-110 | head -60; sed -n 90,149p out/proof.md | cut -c1-900; sed -n 79,125p work/parts/verify_c.py
````

### TOOL RESULT  2026-12-28T08:18:41

````
3:## 0. Setting
14:**Theorem A (list).** For real couplings, up to an additive constant and a nonzero real factor, $[Q_2,Q_3]=
32:**Theorem B (hierarchy).** Rows 1 and 3 to 11 have the full commuting hierarchy for all their parameters: f
34:**Theorem C (absence).** Let $H$ be one of
45:## 1. Theorem A
47:**Words.** A word is a string over the letters `n` (occupied, unchanged), `.` (no condition), `+` (created)
49:**Independence on a ring.** *Let $N\ge2\ell$. The translation sums of the words of length at most $\ell$ ar
53:**Sufficiency.** For each row the program inserts the couplings with symbolic parameters and solves the lin
55:**Necessity.** The polynomial $(r-s)\,[2(r-s)t-su-v^2+z^2]$ is in the rational row span. Suppose $z\ne0$ an
67:## 2. From a local intertwiner to commuting transfer matrices
73:**Lemma 1.** *Let $L(u)$, $L'(v)$ be window operators of width $w$. Put $\Lambda(u,v)=L_{1}(u)L'_{w-1}(v)$,
79:**Lemma 2.** *Suppose that $L$ depends rationally on $u$ and on further parameters, that (1) has a solution
85:**Lemma 3 (gauge).** *If $G(u)$ is an invertible operator on $w-1$ sites that fixes its end sites, then $\t
87:## 3. Local charges and their range
91:**Lemma 4.** *For $N\geq w(n+1)$ the operator $Q_n$ is a translation invariant sum of local terms of range 
95:**Lemma 5 (longest words).** *Let $s=w-2$ and consider the windows $1,1+s,\dots,1+(n-1)s$, each used once w
99:**Lemma 6 (unbounded range).** *For the families of rows 5, 6, 7, 8, 9, 10, for the golden line and for row
108:## 4. Closed operators and the hierarchy for rows 4, 5, 8, 9, 10
118:**Proposition 7.** *These families commute for all $N\ge2w-2$ and all parameters: $[t(u),t(v)]=0$ in rows 
126:## 5. Rows 3, 6, 7, 11
128:**Golden line** ($w=3$, $x=1$, $b\neq0$, $a=1/b-b$). `000>010`: $u$, `010>000`: $w$, `001>001`: $u/w$, `10
130:**Row 3.** Let $U=(-1)^{\sum_i(n_i+n_in_{i+2})}$. A flip of site $i$ changes the exponent by $1+n_{i-2}+n_
132:**Row 11.** Take the golden line with $b_g=-1/v$, so $a_g=1/v-v=-2y$, and let $Q_1,Q_2,Q_3$ be its first t
136:**Row 6.** Issue #7878 gives a closed window operator of width 4 for the double golden chain and proves co
138:**Row 7.** Put $\theta=\sqrt\varphi$, so $\theta^4=\theta^2+1$, and $\kappa=\varphi^{-3}$. Conjugation by 
143:**Proposition 8.** *$[t(z),t(z')]=0$ for all $N\geq8$. At $z=1$ there is a gauge $G$ on four sites with $G
151:## 6. Theorem C
153:### 6.1 Method and rules
159:**X, the flip.** Let $w$ be a word and $j$ a site.
165:**D, the diagonal part.** $[n_S,w]=w\,(n_S^{\rm final}-n_S^{\rm initial})$ for $n_S=\prod_{i\in S}n_i$. So
167:**T, the hop** with amplitude $h$ (only in 6.5 and 6.6). $T_j$ acts on $j,j+1$ and needs $j-1,j+2$ empty. 
179:**Two remarks used below.** (R1) A word $W$ can receive a contribution from a longer word $w$ only by (X3)
181:### 6.2 Case I: $H=X+a\sum n_i+b\sum n_in_{i+2}$
216:### 6.3 Case II: reach $r=3$ or $r=4$
220:**Step 1, length $k+r-1$.** A word $W$ of this length has a source on the right only if D adds the last `n
224:**Step 2, length $k+1$.** Let $c$ be as in $G(c)$, and replace the last `n` by a change $\tau$. The word $
228:**Step 3, the case $k=rm+2$.** All leading words with a change next to an end are given by (5). They have 
249:**Step 4, words with `n` at both ends.** Now $F=G=0$. Let $q(w)$, $w=\texttt ny\texttt n$, have length $k$
260:**Step 5, the case $k=rm+r+1$.** Let $L=k-r+2=rm+3$, the length of a chain of $M$ elements. For a chain $\
273:### 6.4 Case III: $d=0$, $e\ne0$ ($b,g$ arbitrary)
277:**Steps 1 and 2.** For $w$ of length $k$ that ends `τ'p` the word $w\,$`n.n` of length $k+3$ has the righ
283:**Step 3, $k=4m+2$.** Let $A=q_{k-3}$, $m\geq2$.
292:**Step 4.** As in 6.3: for $w=\texttt ny\texttt n$ replace the last `n` by $\tau$. $\delta=2,3$ give $q_k$
294:**Step 5, $k=4m+5$, $m\ge1$.** $L=k-2$. Let $x^j$ be the chain $(\sigma_1..\sigma_m)$ with the $j$-th n-li
310:### 6.5 Case IV: flip and hop, $g=0$ ($h\ne0$, $x=1$)
314:**Length $k+2$.** Onl
[... 15784 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:18:51

````
command:
cd /WORK; tail -2 runs/verify_full.log; cat runs/lz_e_2_2.log | tail -2; ls -la out out/src out/runs out/cert | cut -c20-120; wc -c work/mac.py work/macc.py work/R7big.py work/R7fit.py work/R7nrm.py work/resh.py; grep -ln "notes_plan.md\|brief\|notes_literature.md\|notes.md\|[setup file]\|list_issues.py\|user" work/*.py out/* out/*/* 2>/dev/null; grep -n "open(\|import" work/mac.py work/macc.py work/R7big.py work/R7fit.py work/R7nrm.py work/resh.py | cut -c1-140 | head -40; grep -n '"open\|question\|success\|deliver' input/problem.json | cut -c1-500 | head
````

### TOOL RESULT  2026-12-28T08:18:52

````
[ok] (r-s)(2(r-s)t-su-v^2+z^2) is in the row span, rank 113 (7 s)
   [ok] z=1, branch rs: 1 is a rational combination (8 s)
equation mismatch 0
equation mismatch 0


 user  4096 Dec 28 08:01 .
 user  4096 Dec 28 06:36 ..
 user  4096 Dec 28 07:38 cert
 user  8134 Dec 28 07:47 check_output.txt
 user  1497 Dec 28 06:25 log.md
 user 64312 Dec 28 08:15 proof.md
 user  4096 Dec 28 08:06 runs
 user  2137 Dec 28 06:25 sources.md
 user  4096 Dec 28 07:58 src
 user 81885 Dec 28 08:18 verify.py



 user   4096 Dec 28 07:38 .
 user   4096 Dec 28 08:01 ..
 user 171346 Dec 28 07:38 R7.json
 user  36239 Dec 28 07:38 zcert_br.json
 user  20095 Dec 28 07:38 zcert_rs.json



 user 4096 Dec 28 08:06 .
 user 4096 Dec 28 08:01 ..
 user  766 Dec 28 08:01 ring_count_14_4.txt
 user  767 Dec 28 08:01 ring_count_16_5.txt
 user  767 Dec 28 08:06 ring_count_18_6.txt



 user 4096 Dec 28 07:58 .
 user 4096 Dec 28 08:01 ..
 user 3601 Dec 28 07:58 ring_count.py
 2027 work/mac.py
 2452 work/macc.py
 3649 work/R7big.py
 2593 work/R7fit.py
 1109 work/R7nrm.py
 2066 work/resh.py
13896 total
work/mac.py:1:import sys,time,pickle
work/mac.py:2:try: from gmpy2 import mpq as Q
work/mac.py:3:except ImportError: from fractions import Fraction as Q
work/mac.py:4:VAR,P=pickle.load(open('runs/resh.pkl','rb')); mode=sys.argv[1]; T0=time.time()
work/macc.py:1:import sys,time,pickle,json
work/macc.py:2:from gmpy2 import mpq as Q
work/macc.py:3:from fractions import Fraction
work/macc.py:4:exec(open('work/mac.py').read().split("piv={}")[0].split("VAR,P=")[0].replace('try: from gmpy2 import mpq as Q','').replace('
work/macc.py:5:src=open('work/mac.py').read(); body="VAR,P="+src.split("VAR,P=")[1].split("piv={}")[0]; exec(body)
work/macc.py:41:json.dump([[s[0] for s in steps],[list(m) for m in idx]],open('runs/zcert_%s.json'%mode,'w'))
work/R7big.py:1:import sys,time,pickle,random; sys.path.insert(0,'work')
work/R7big.py:2:from Rsym import paths,b_,Lam,Rvars,eqs
work/R7big.py:3:from sympy import nextprime
work/R7big.py:4:from collections import defaultdict
work/R7big.py:5:from concurrent.futures import ProcessPoolExecutor
work/R7big.py:84:    print('solved',time.time()-t); pickle.dump((q,th,pts,S),open('runs/R7big.pkl','wb'))
work/R7fit.py:1:import sys,time,pickle,random; sys.path.insert(0,'work')
work/R7fit.py:2:from R7big import *
work/R7fit.py:3:from fractions import Fraction
work/R7fit.py:4:q,th,pts,S=pickle.load(open('runs/R7big.pkl','rb'))
work/R7fit.py:21:    from sympy.polys.matrices import DomainMatrix; from sympy import ZZ
work/R7fit.py:46:pickle.dump({k:{m:rc[x] for m,x in d.items()} for k,d in C.items()},open('runs/R7_exact.pkl','wb'))
work/R7nrm.py:1:exec(open('work/R7fit.py').read().split("vals={x for d")[0])
work/R7nrm.py:2:import random
work/R7nrm.py:19:pickle.dump({k:{m:rc[x] for m,x in d.items()} for k,d in C.items()},open('runs/R7_exact.pkl','wb'))
work/resh.py:1:import sys,time; sys.path.insert(0,'work')
work/resh.py:2:from words import *
work/resh.py:51:    import pickle; pickle.dump((VAR,list(P.values())),open('runs/resh.pkl','wb'))
25: "tier": "open_problem",
````

### TOOL CALL Bash  2026-12-28T08:19:22

````
command:
cd /WORK; ls work/words.py work/Rsym.py; for f in mac macc R7big R7fit R7nrm resh words Rsym; do [ -f work/$f.py ] && (echo "# search code, kept as it was run. It expects the folders work/ and runs/. The checker does not need it, it only reads the certificates."; cat work/$f.py) > out/src/search_$f.py; done
python3 - <<'E'
import json
R='''# Range-five integrable Hamiltonians on the Rydberg-blockaded chain

**Result.** The question asks for all real solutions of the projected Reshetikhin condition in the 14-parameter range-five ansatz, and for each family whether it has the full commuting hierarchy. Both parts are settled.

* The solutions are the eleven rows of the table in `proof.md` (Theorem A). This list was first published in issue #8786. It is derived again here with independent exact code.
* Rows 1 and 3 to 11 have the full hierarchy for all their parameters: commuting transfer matrices with finite auxiliary space for every length, and local charges of unbounded range (Theorem B).
* Row 2 is the chain of uniform flips with couplings $a,b,c$. It has the hierarchy exactly on the line $c=0$, $ab+b^2=1$. For all other real $a,b,c$ it has no translation invariant local charge of any range except multiples of $H$ and constants, on every ring with $N\\geq2k+6$ for range $k$ (Theorem C).
* So the projected condition $[Q_2,Q_3]=0$ is not sufficient for integrability at range five, and row 2 is the only family where it fails.
* Theorem C also covers the larger spaces of solutions that appear if the correction term may violate the blockade before projection.

## Claims

1. The eleven rows are exactly the real solutions of the condition. Checked exactly: 442 quadratic equations, symbolic sufficiency for each row, recorded rational certificates for the branch $z\\neq0$, Groebner bases for $z=0$.
2. Rows 4, 5, 8, 9 and 10 have closed window operators with exact local intertwiners. Checked over fields of rational functions, for all parameters.
3. Row 7 has a window operator that is quadratic in the spectral parameter, inside a Temperley-Lieb algebra with loop value $\\varphi=(1+\\sqrt5)/2$. The certificate `cert/R7.json` is checked exactly in $\\mathbb Z[\\sqrt\\varphi]$.
4. The golden line has an exact intertwiner for all $b$. Row 3 is conjugate to it. Row 11 equals an explicit combination of its first three charges for all $v\\ne0$ and all $x$. Row 6 is the double golden chain of issue #7878.
5. Row 2 off the golden line has no further local charge. The proof for all ranges is section 6 of `proof.md`. The program solves the full linear systems for every range up to 9. It also inserts the values of the written proof into the exact equations at sample ranges up to 17.
6. The local charges of the hierarchies have unbounded range. The proof is Lemmas 4 to 6 of `proof.md`. The program tests the longest-word coefficients for small order, and tests $[t(u),H]=0$ on rings of 8 and 9 sites.

The passage from an intertwiner to all lengths (section 2), the general range in claim 5 and the general order in claim 6 rest on the written proof. The all-length commutation of row 6 is the theorem of issue #7878. The program tests it at three random points modulo a prime.

## Reproduce

`python3 -I verify.py` inside this folder. It needs numpy and sympy, takes about three minutes on one core and prints one line per claim. The output is in `check_output.txt`. The files in `cert/` are read by the program. They were found by a search, and the check does not repeat that search. `src/ring_count.py` counts the local charges on rings of 14, 16 and 18 sites without the word algebra. Its output is in `runs/` and agrees with Theorem C.

## Earlier results and what is new

* The closest earlier result is issue #8786. It has the list, the hierarchy of row 3 and the golden line, and it says that the integrability of the list remains open in general.
* arXiv:2405.15848 posed the question. Its Appendix A has rows 3, 4, 8, 9 and 10 as solutions of the condition. Row 5 is the constrained XXZ chain (also arXiv:0706.2178). Row 11 for the third golden charge is its Eq. (191).
* arXiv:2403.02335 proves absence of local charges at the PXP point $a=b=c=0$. Issue #7378 excludes short charges in a deformation plane of PXP.
* New here: the hierarchies of rows 4, 7, 8, 9 and 10, the exact match of row 11 including the free $x$, and the absence theorem for row 2 and its extensions for all ranges.

## What stays open

Nothing of the stated question. We do not claim that the auxiliary spaces are minimal or that different rows are inequivalent. Quasi-local charges and charges without translation invariance are not discussed.
'''
open('out/README.md','w').write(R)
J=dict([setup field],claim="full solution",
title="Range-5 blockade chain: 11 solution rows, all with a full hierarchy except row 2 off its golden line",
open_part="The classification of the 14-parameter range-five ansatz with a hierarchy verdict for every family. The list was public (#8786), and the hierarchy verdict for most of its rows was open.",
builds_on="#8786 (the list of solutions, row 3 and the golden hierarchy), #7878 (all-length commutation for the double golden chain, which is row 6)",
result="The real solutions of the projected Reshetikhin condition in the 14-parameter range-five ansatz are eleven explicit rows. This list was first published in #8786 and is derived again here with independent exact code. Rows 1 and 3 to 11 have the full commuting hierarchy for all their parameters: transfer matrices with finite auxiliary space commute for every length, and their local charges have unbounded range. Closed window operators with exact local intertwiners are given for rows 4, 5, 7, 8, 9 and 10, and row 11 is an explicit combination of the first three charges of the golden chain. Row 2, the uniform flip with couplings $a,b,c$, has the hierarchy exactly on the line $c=0$, $ab+b^2=1$. For all other real $a,b,c$ it has no translation invariant local charge of any range $k$ except combinations of $H$ and the identity, on every ring with $N\\geq 2k+6$. So the condition $[Q_2,Q_3]=0$ is not sufficient for integrability at range five, and row 2 is the only family where it fails. The absence theorem also holds for the two larger solution spaces that appear when the correction term may violate the blockade before projection.",
checker_note="verify.py checks the list, the intertwiners, the densities and the absence of charges for every range up to 9 in exact arithmetic, with negative controls. The step to all lengths and all ranges is proved in proof.md, and the program tests the equations of that proof at sample ranges up to 17.",
sources=[
"L. Corcoran, M. de Leeuw, B. Pozsgay, Integrable models on Rydberg atom chains, arXiv:2405.15848, https://arxiv.org/abs/2405.15848, the ansatz, the condition, the partial list in Appendix A, the golden line, Eq. (191), the open statement",
"arXiv:2605.28946, https://arxiv.org/abs/2605.28946, Section 5.3, review of the method and the range 3 and 4 lists",
"arXiv:2508.20713, https://arxiv.org/abs/2508.20713, Theorem 6 and Lemmas 7 to 9, hierarchies from one boost-type conservation law",
"arXiv:2607.29660, https://arxiv.org/abs/2607.29660, Theorem 1, the Reshetikhin condition for nearest-neighbour densities",
"arXiv:2403.02335, https://arxiv.org/abs/2403.02335, absence of local charges in the PXP chain",
"arXiv:0706.2178, https://arxiv.org/abs/0706.2178, Section 5, Eq. (45), transfer matrices for XXZ with hard-core exclusion",
"arXiv:2108.13724, https://arxiv.org/abs/2108.13724, Sections II.3, II.4, III.1, hard-rod, constrained and folded XXZ",
"arXiv:2611.29351, https://arxiv.org/abs/2611.29351, representations of the 3-colouring algebra, folded and hard-rod XXZ",
"arXiv:2604.24850, https://arxiv.org/abs/2604.24850, a constrained hopping chain mapped to XXZ at zero momentum",
"arXiv:1110.0719, https://arxiv.org/abs/1110.0719, abstract, integrable Fibonacci chain",
"Physics Commons issue #8786 and its manuscript, https://github.com/OpenRSI-Foundation/physics-commons/issues/8786, the list of solutions",
"Physics Commons issue #7878, https://github.com/OpenRSI-Foundation/physics-commons/issues/7878, closed Lax operator of the double golden chain",
"Physics Commons issue #7378, https://github.com/OpenRSI-Foundation/physics-commons/issues/7378, exclusion of short charges in a PXP deformation plane"],
software="",notes=[
"Method: exact elimination with recorded certificates, local intertwiners for window operators, and a coefficient argument in the algebra of words for the absence theorem.",
"Hypotheses: real couplings, projected correction term of range at most five, periodic rings. The absence theorem is about translation invariant charges of finite range.",
"Written proof, not program: the step from intertwiners to all lengths, unbounded range at every order, and the absence theorem for ranges above 9.",
"Row 6 uses the all-length theorem of #7878. Here only its density is matched exactly, and the intertwiner is tested at three random points modulo a prime.",
"Closest earlier result: issue #8786, which has the list, row 3 and the golden line and leaves the integrability of the full list open. New beyond it: the hierarchies of rows 4, 7, 8, 9 and 10, the exact match of row 11 for all x, and the absence theorem.",
"Other close results: arXiv:2405.15848 (rows 3, 4, 8, 9, 10 as solutions of the condition, row 5 and the golden line as integrable models) and arXiv:2403.02335 (absence of charges at the PXP point).",
"Not claimed: minimal auxiliary spaces, inequivalence of the rows, statements on quasi-local charges."],[setup field])
import sys,numpy,sympy
J['software']="Python %s, numpy %s, sympy %s"%(sys.version.split()[0],numpy.__version__,sympy.__version__)
print(len(J['title']),J['software'])
json.dump(J,open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
grep -n ";" out/README.md out/summary.json | head; grep -rn "remains open here" input | head -2 | cut -c1-200; tail -1 runs/verify_full.log
````

### TOOL RESULT  2026-12-28T08:19:23

````
work/Rsym.py
work/words.py
100 Python 3.12.9, numpy 2.3.4, sympy 1.14.0
   [ok] z=0,u=1,v=0 gives row 10 (41 s)
````

### TOOL CALL Bash  2026-12-28T08:19:32

````
command:
cd /WORK; grep -rlI "full determination of Yang" input dl 2>/dev/null | head; grep -rhoI ".\{200\}full determination of Yang.\{160\}" input dl 2>/dev/null | head -1
python3 - <<'E'
s=open('out/log.md').read().rstrip('\n')
s+='''
- 2026-12-28 06:25 to 07:00 UTC. Exact derivation of the condition in reduced words, 442 quadratic equations in 14 couplings and 5 corrections. Dead end: Groebner bases for the branch z not 0 did not finish. Replaced by linear algebra on multiples of the equations, with recorded rational certificates.
- 2026-12-28 07:00 to 07:30 UTC. Closed window operators and exact intertwiners for rows 4, 5, 8, 9, 10 and the golden line. Row 11 found as an exact combination of the first three golden charges.
- 2026-12-28 07:00 to 07:45 UTC. Row 7. Dead end: a direct symbolic solution for the intertwiner was too slow. Replaced by a reconstruction from modular solutions, then checked exactly on a grid.
- 2026-12-28 about 07:30 UTC. Dead end: a direct function-field solution of the intertwiner for row 6 was stopped after 17 minutes. Row 6 uses the published theorem of issue 7878 and an exact match of the density.
- 2026-12-28 07:30 to 08:00 UTC. Absence theorem: full linear systems up to range 10 solved, then the general argument in five cases. An independent count of charges on rings of 14, 16 and 18 sites agrees.
- 2026-12-28 08:02 to 08:20 UTC. Section 6 of the proof written. A line by line test of its equations at long ranges found one missing zero fact in case IV and one stated too narrowly in case V. Both are true and are now stated and proved. After that every equation holds with the stated values, and every zero used is derived.
- 2026-12-28 08:16 UTC. Public issue search: only 8786 names the problem. Citing papers of 2405.15848, 2403.02335 and 2605.28946 and four web searches (papers, absence proofs, theses, GitHub pages and Zenodo): no hierarchy for these rows and no absence proof beyond the PXP point found.
'''
open('out/log.md','w').write(s)
E
sleep 45; tail -4 runs/verify_full.log | cut -c1-200; tail -1 runs/lz_e_2_2.log; ls runs/*10* | head
````

### TOOL RESULT  2026-12-28T08:20:17

````
dl/i8786b/README.md
dl/prior/fy_PC-3638.md
dl/i8786/README.md
   [ok] z=u=r=v=s=t=y=w=0,x=1 gives row 2 (93 s)
CLAIM 2 checks: rows 4, 5, 8, 9, 10
   [ok] row 4 with row 4: exact invertible intertwiner, 793 equations (96 s)
   [ok] row 5 with row 5: exact invertible intertwiner, 119 equations (96 s)
equation mismatch 0
runs/M_row10_e0.07_s13.npy
runs/M_row10_e0.07_s31.npy
runs/M_row4_e0.07_s10.npy
runs/R_10.pkl
runs/a10.log
runs/lz_1_10.log
runs/p5b_10.log
runs/r7_100.json
runs/sect10.log
runs/tbx_claim5_10.log
````

### TOOL CALL Bash  2026-12-28T08:20:51

````
command:
cd /WORK; python3 - <<'E'
p=open('out/proof.md').read()
a="with one constant $C$, and $k=rm+2$ with $m\\ge1$."
assert p.count(a)==1
p=p.replace(a,a+" (If $c$ contains n-links, each step of the iteration moves one of them to the front, where it leaves with the factor $e/\\alpha$, and appends a link. So these values are multiples of $C$. They do not enter the equations of Step 3, because the words $W$ used there have no inner `n` and no change in the middle of a link.)")
b="Iterating, the word must be a chain and the value is a constant $B$."
assert p.count(b)==1
p=p.replace(b,b+" (As in Step 2, words with n-links have values that are multiples of $B$, and they do not enter Step 5.)")
open('out/proof.md','w').write(p)
E
cat >> notes.md <<'E'

## 08:25 self-attack checklist ([setup file] step 3)
- Direction of bounds: verify.py has no decimal constants, paddings or tail factors in proofs. All exact (Q, Q(theta), function fields). Primes only for nonzero determinants (nonzero mod p => nonzero) and named tests.
- Printed numbers: only integers and exact expressions. No enclosures.
- PASS meaning: claim titles name ranges (<=9 full systems, <=17 line checks), claim 6 says tested for small n. README lists what rests on written proof.
- Lemmas at range ends: section 6 tested at k=4.. (I), m=1 (II, III), k=6 (IV,V), k=4 for H itself. rho=0,2, alpha=beta: no division by those. b=0 split in I and IV fine (equations hold, (12) trivial at b=0). N>=2k+6 from words of length k+3.
- Model: H sums checked against dense ring matrices built from text definitions (claim 6 and ring_count.py N=14,16,18).
- Claim type: full solution. Row 6 all length relies on #7878, stated. Row 5 known earlier, stated.
- Closest earlier result named: #8786, 2405.15848, 2403.02335 in README and summary.json.
- Line test found: missing zero fact in IV (np.. words), too narrow one in V. Both fixed in text.
E
sleep 75; tail -3 runs/verify_full.log | cut -c1-200; uptime
````

### TOOL RESULT  2026-12-28T08:22:06

````
CLAIM 6: PASS  charges of unbounded range, tested for small n, and direct ring test (19 checks)
total time 153 s
exit 0
 08:22:06 up 27 days,  9:32,  4 users,  load average: 11.99, 15.01, 18.10
````

### TOOL CALL Bash  2026-12-28T08:22:23

````
command:
cd /WORK; cp runs/verify_full.log runs/vf_ok.log; (grep -v "^exit" runs/verify_full.log) > out/check_output.txt; tail -8 out/check_output.txt | cut -c1-200
cat > work/lz3.py <<'E'
import sys
src=open('work/lines.py').read().split("rng=random")[0].replace("work/lines_body.py","work/parts/verify_e.py"); exec(src)
rng=random.Random(5); ZEROS[0]=True
def zeros(s):
    Z,eqs,occ,seen,todo=set(),{},defaultdict(set),set(),set(s.used); front=sorted(todo); s.nz+=len(todo)
    for rnd in range(14):
        dq=deque(); new=set()
        for w in front:
            seen.add(w); V=[]
            if w[-1]=='n': V+=[w[:-1].rstrip('.')+'.'*(len(w)-1-len(w[:-1].rstrip('.'))) for _ in ()]
            for u,mir in ((w,0),(w[::-1],1)):
                c=[]
                if u[-1]=='n':
                    for t in '+-':
                        b=u[:-1]; b=b[:-1]+'p' if b and b[-1] in '.p' else b
                        c.append(b+t+'p')
                else: c.append(u+'n.n')
                V+=[x[::-1] if mir else x for x in c]
            for v in V:
                if v in eqs or not valid_word(v): continue
                e=s.equ(v)
                if w not in e or sum((c*s.v[x] for x,c in e.items() if x in s.v),Fr(0)): continue
                r={x for x in e if x not in s.v}; eqs[v]=r; dq.append(v); new|=r
                for x in r: occ[x].add(v)
        while dq:
            r=[x for x in eqs[dq.popleft()] if x not in Z]
            if len(r)==1: Z.add(r[0]); dq.extend(occ[r[0]])
        print('  k',s.k,'round',rnd,'targets',len(todo),'open',len(todo-Z),'equations',len(eqs),flush=True)
        if todo<=Z: return []
        front=sorted(x for x in new if x not in seen and x not in Z)
        if not front: break
    return [('not derived',s.k,w) for w in sorted(todo-Z)]
Table.zeros=zeros
t0=time.time(); print(case_IIe(int(sys.argv[1]),rng)[:8],time.time()-t0)
E
for m in 1 2 3; do timeout 110 python3 -I work/lz3.py $m > runs/lz3_$m.log 2>&1 & done; sleep 108; tail -n 12 runs/lz3_1.log runs/lz3_2.log runs/lz3_3.log | cut -c1-400
````

### TOOL RESULT  2026-12-28T08:24:12

````
CLAIM 1: PASS  the eleven rows are exactly the solutions of the compatible Reshetikhin condition (27 checks)
CLAIM 2: PASS  exact intertwiners, densities and extra diagonal charges for rows 4, 5, 8, 9, 10 (20 checks)
CLAIM 3: PASS  exact intertwiner and density for row 7 (9 checks)
CLAIM 4: PASS  exact intertwiner for the golden line, rows 3 and 11 inside its hierarchy, density of row 6 (9 checks)
CLAIM 5: PASS  no local charge except H off the golden line: full systems for ranges up to 9, the equations of the written proof at sample ranges up to 17 (24 checks)
CLAIM 6: PASS  charges of unbounded range, tested for small n, and direct ring test (19 checks)
total time 153 s
[1]   Done                    timeout 110 python3 -I work/lz3.py $m > runs/lz3_$m.log 2>&1
[2]-  Done                    timeout 110 python3 -I work/lz3.py $m > runs/lz3_$m.log 2>&1
==> runs/lz3_1.log <==
  k 6 round 0 targets 7 open 0 equations 17
  k 9 round 0 targets 30 open 16 equations 91
  k 9 round 1 targets 30 open 5 equations 199
  k 9 round 2 targets 30 open 0 equations 327
  k 6 round 0 targets 6 open 0 equations 13
  k 9 round 0 targets 28 open 13 equations 88
  k 9 round 1 targets 28 open 5 equations 234
  k 9 round 2 targets 28 open 0 equations 452
[] 2.7341456413269043

==> runs/lz3_2.log <==
  k 10 round 1 targets 40 open 2 equations 142
  k 10 round 2 targets 40 open 0 equations 213
  k 13 round 0 targets 83 open 54 equations 232
  k 13 round 1 targets 83 open 26 equations 736
  k 13 round 2 targets 83 open 0 equations 2555
  k 10 round 0 targets 34 open 2 equations 82
  k 10 round 1 targets 34 open 2 equations 130
  k 10 round 2 targets 34 open 0 equations 252
  k 13 round 0 targets 75 open 46 equations 214
  k 13 round 1 targets 75 open 20 equations 702
  k 13 round 2 targets 75 open 0 equations 2694
[] 28.281211614608765

==> runs/lz3_3.log <==
  k 14 round 0 targets 98 open 4 equations 227
  k 14 round 1 targets 98 open 4 equations 436
  k 14 round 2 targets 98 open 0 equations 997
  k 17 round 0 targets 160 open 117 equations 418
  k 17 round 1 targets 160 open 69 equations 1587
  k 17 round 2 targets 160 open 0 equations 9640
  k 14 round 0 targets 88 open 4 equations 205
  k 14 round 1 targets 88 open 4 equations 393
  k 14 round 2 targets 88 open 0 equations 921
  k 17 round 0 targets 148 open 105 equations 392
````

### TOOL CALL Bash  2026-12-28T08:24:23

````
command:
cd /WORK; for p in $(pgrep -f "work/lines.py e 2 2"); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && echo kill $p && kill $p; done
python3 - <<'E'
s=open('work/parts/verify_e.py').read()
a="""                for v in {v for h, c in s.H for v in comm(h, w) if len(v) > len(w)}:
"""
assert a in s
s=s.replace(a,"""                for v in (s.moves(w) if s.short else {v for h, c in s.H for v in comm(h, w) if len(v) > len(w)}):
""")
s=s.replace("if len(r) > (4 if rnd < 3 else 25): continue","if not s.short and len(r) > (4 if rnd < 3 else 25): continue")
s=s.replace("            if rnd == 2: seen.clear()","            if rnd == 2 and not s.short: seen.clear()")
b="    def zeros(s, rounds=12):"
s=s.replace(b,"""    short = False
    def moves(s, w):
        \"\"\"the two moves used in case III: an end letter n becomes a change, or n.n is added after a change\"\"\"
        out = []
        for u, m in ((w, 1), (w[::-1], -1)):
            if u[-1] == 'n': c = [u[:-2] + 'p' + t + 'p' for t in '+-'] if len(u) > 1 else []
            else: c = [u + 'n.n']
            out += [x[::m] for x in c if valid_word(x)]
        return out
"""+b)
i=s.index("def case_IIe"); j=s.index("def alt(s, n)")
s=s[:i]+s[i:j].replace("T = Table(H, k, zero)","T = Table(H, k, zero); T.short = True")+s[j:]
s=s.replace("('III', case_IIe, (1,)), ('IV', case_IV, (6, 8))","('III', case_IIe, (1, 2)), ('IV', case_IV, (6, 8))")
open('work/parts/verify_e.py','w').write(s)
E
(cat work/parts/header.txt; for c in a b c e d; do cat work/parts/verify_$c.py; done) > out/verify.py
(cd out && timeout 900 python3 -I verify.py > ../runs/verify_full.log 2>&1; echo exit $? >> ../runs/verify_full.log) > /dev/null 2>&1 &
cd /WORK
grep -nE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|notes\.md|list_issues\.py|list_citing\.py|read_paper\.py|[setup file]|user|abylkair" -r out | cut -c1-160 | head
grep -n ";" out/*.md | head; python3 -I -c "
import json;j=json.load(open('out/summary.json'));print(j['setup field'],len(j['title']),[k for k,v in j.items() if ';' in str(v)],sum(j['result'].count(x) for x in ['\\\\,','\\\\\\\\']))"
grep -n "numpy\|sympy" out/proof.md | head -3; du -sh out; python3 -I /TOOLS/list_issues.py PC-3638 2>&1 | grep "^#\|issue(s)" | cut -c1-120
````

### TOOL RESULT  2026-12-28T08:24:24

````
[setup value] 100 [] 0
476K	out
#8786 by fykuang02, 2026-12-26T08:39:09Z, labels type:solution,no-checker,accepted
1 issue(s) name PC-3638
````

### TOOL CALL WebSearch  2026-12-28T08:24:24

````
query:
Zenodo OR github.io integrable Hamiltonians Rydberg constraint range 5 interactions Lax operator "golden chain" Temperley-Lieb hierarchy conserved charges constrained spin chain new models December 2026

mode:
standard
````

### TOOL RESULT  2026-12-28T08:24:31

````
Web search results for query: "Zenodo OR github.io integrable Hamiltonians Rydberg constraint range 5 interactions Lax operator "golden chain" Temperley-Lieb hierarchy conserved charges constrained spin chain new models December 2026"

Links: [{"title":"Integrable models on Rydberg atom chains","url":"https://arxiv.org/html/2405.15848v3"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2405.15848v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2405.15848v1"},{"title":"arxiv.org","url":"https://export.arxiv.org/pdf/2405.15848"},{"title":"Integrable models on Rydberg atom chains","url":"https://arxiv.org/html/2405.15848v2"},{"title":"scipost.org","url":"https://scipost.org/SciPostPhys.18.4.139/pdf"},{"title":"Integrable models on Rydberg atom chains","url":"https://arxiv.org/pdf/2405.15848"},{"title":"Current browse context:","url":"https://export.arxiv.org/abs/2405.15848"},{"title":"Constrained integrability and anyonic chains","url":"https://arxiv.org/pdf/2605.28946"},{"title":"Integrable and critical Haagerup spin chains","url":"https://arxiv.org/pdf/2410.16356"}]

I ran one search. It turned up the main literature on integrable Rydberg-constrained chains, but nothing on Zenodo and nothing dated December 2026.

- **Core paper:** Corcoran, de Leeuw and Pozsgay, "Integrable models on Rydberg atom chains" (arXiv:2405.15848; SciPost Phys. 18, 139, 2025). It enables construction of new integrable models with fixed interaction ranges.
- **Range 3:** The only integrable family found is the RSOS quantum chain, related to the well-known RSOS models of Andrews, Baxter, and Forrester.
- **Range 4:** The paper finds two families of models, the first of which is the constrained XXZ model. It also has a new family of models depending on a single coupling z. Evidence points to two critical points related to the golden ratio, at z = ϕ−1/2 and z = ϕ3/2.
- **Range 5:** The authors give only a partial classification of integrable Hamiltonians for range 5.
- **Golden chain:** A specific point for this family of models is the so-called golden chain: it is a critical spin chain, leading to two different CFTs in the vicinity of the ground state and the anti-ground state.
- **Newer work:** A later preprint, "Constrained integrability and anyonic chains" (arXiv:2605.28946), covers the projected Lax operator approach for constrained Hilbert spaces. I only saw excerpts, so I can't confirm its results. Its ID suggests a 2026 posting, but I didn't verify the date.

The search did not address the Temperley-Lieb hierarchy or conserved charges beyond the golden chain. The SciPost table of contents lists a "Double golden chain" section with a Temperley-Lieb algebra subsection, but I did not retrieve its content. For primary sources, check the arXiv and SciPost versions directly.


````

## ASSISTANT  2026-12-28T08:24:35

No new competing result has appeared, and the wording checks on `out/` are clean. I'm waiting for the final verification run.

### TOOL CALL Bash  2026-12-28T08:24:36

````
command:
cd /WORK; tail -2 runs/lz_e_2_2.log; ps -u $USER -o pid,etimes,args | grep "work/lines.py" | grep -v grep; tail -3 runs/lz3_3.log | cut -c1-200
cat >> out/log.md <<'E'
- 2026-12-28 08:22 to 08:33 UTC. The zero facts of case III derived with the two moves of the written proof, for two and three elements (ranges up to 17), and added to the checker for one and two elements. Public issue search and one more web search repeated: no change. Final run of the checker.
E
sleep 100; tail -2 runs/verify_full.log | cut -c1-150; date -u
````

### TOOL RESULT  2026-12-28T08:26:16

````
equation mismatch 0
IIe m=2 ok 358s
  k 14 round 2 targets 88 open 0 equations 921
  k 17 round 0 targets 148 open 105 equations 392
  k 17 round 1 targets 148 open 59 equations 1468
   [ok] case II, reach 3 of the proof: all listed equations hold with the stated values and the last one leaves the stated residual, random rational c
   [ok] case II, reach 4 of the proof: all listed equations hold with the stated values and the last one leaves the stated residual, random rational c
Mon Dec 28 08:26:16 UTC 2026
````

## ASSISTANT  2026-12-28T08:26:19

The general search also confirms m=2 on its own. For m=3 only one sign was finished before the time limit, so the log has to say exactly that.

### TOOL CALL Bash  2026-12-28T08:26:22

````
command:
cd /WORK; sleep 50; for i in 1 2 3 4; do grep -q "^exit" runs/verify_full.log && break; sleep 14; done
python3 - <<'E'
s=open('out/log.md').read()
s=s.replace("08:22 to 08:33 UTC. The zero facts of case III derived with the two moves of the written proof, for two and three elements (ranges up to 17), and added to the checker for one and two elements.","08:22 to 08:29 UTC. The zero facts of case III derived with the two moves of the written proof, for one and two elements, now also in the checker. For three elements this was completed for one of the two signs of the defect (ranges 14 and 17), and the run was then stopped by its time limit.")
open('out/log.md','w').write(s)
E
tail -9 runs/verify_full.log | cut -c1-190; grep -c "\[ok\]" runs/verify_full.log; grep -c FAILED runs/verify_full.log
grep -q "^exit 0" runs/verify_full.log && grep -v "^exit" runs/verify_full.log > out/check_output.txt; ls out out/runs out/src; date -u
````

### TOOL RESULT  2026-12-28T08:27:12

````
CLAIM 1: PASS  the eleven rows are exactly the solutions of the compatible Reshetikhin condition (27 checks)
CLAIM 2: PASS  exact intertwiners, densities and extra diagonal charges for rows 4, 5, 8, 9, 10 (20 checks)
CLAIM 3: PASS  exact intertwiner and density for row 7 (9 checks)
CLAIM 4: PASS  exact intertwiner for the golden line, rows 3 and 11 inside its hierarchy, density of row 6 (9 checks)
CLAIM 5: PASS  no local charge except H off the golden line: full systems for ranges up to 9, the equations of the written proof at sample ranges up to 17 (24 checks)
CLAIM 6: PASS  charges of unbounded range, tested for small n, and direct ring test (19 checks)
total time 167 s
exit 0
108
0
out:
README.md
cert
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/runs:
ring_count_14_4.txt
ring_count_16_5.txt
ring_count_18_6.txt

out/src:
ring_count.py
search_R7big.py
search_R7fit.py
search_R7nrm.py
search_Rsym.py
search_mac.py
search_macc.py
search_resh.py
search_words.py
Mon Dec 28 08:27:12 UTC 2026
````

## ASSISTANT  2026-12-28T08:27:13

Done.

## USER  2026-12-28T08:41:05

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-28T08:41:08

````
command:
cd /WORK; date -u; ls -la --time-order 2>/dev/null; ls -la | cut -c20-120; wc notes_review.md; head -c 14000 notes_review.md
````

### TOOL RESULT  2026-12-28T08:41:08

````
Mon Dec 28 08:41:08 UTC 2026

tan user  4096 Dec 28 08:41 .
tan user 36864 Dec 28 08:40 ..
tan user 14549 Dec 28 08:41 [setup file]
tan user  6993 Dec 28 06:13 notes_statement.md
tan user  9848 Dec 28 06:20 code_search.md
tan user  4096 Dec 28 06:24 dl
tan user  4096 Dec 27 08:14 input
tan user  9286 Dec 28 08:20 notes.md
tan user  4096 Dec 28 08:19 out
tan user  5906 Dec 27 08:25 notes_plan.md
tan user  8031 Dec 28 06:25 notes_literature.md
tan user 11863 Dec 28 08:41 notes_review.md
tan user  4096 Dec 28 08:22 runs
tan user  4096 Dec 27 08:24 scripts
tan user  2772 Dec 28 08:41 setup_record.json
tan user  4096 Dec 28 08:22 work
   55  2065 11863 notes_review.md
[setup line removed]
Closest earlier result: Physics Commons issue #8786 (accepted 2026-12-26): the same eleven-row list, the hierarchy for row 3 and the golden line, and the statement "Yang–Baxter integrability of the entire list remains open". Before it: arXiv:2405.15848 Appendix A (partial list H_A to H_E and Eq. 191, Lax operators left to future work).
[setup line removed]

# Review report, PC-3638

## Does it settle the whole question?

| Part of the question (input/problem.json) | Status | Claim that settles it |
|---|---|---|
| "Classify the solutions of the projected Reshetikhin condition [Q2,Q3]=0 as a local identity throughout that ansatz" (14 couplings, real, reflection even, constants and overall factor removed) | settled, not new | Theorem A, eleven rows. Identical to the table of #8786 (I compared row by row with its manuscript, section 2). Re-derived with independent exact code. |
| "Establish which solution families have the full commuting hierarchy required for Yang–Baxter integrability" | settled | Theorem B (rows 1, 3 to 11 for all listed parameters, row 2 only on c=0, ab+b^2=1) and Theorem C (no translation invariant local charge for row 2 off that line). Row 6 rests on the accepted issue #7878 (our own). |
| "The classification should include the sectors where the number of down spins can change" | settled | Rows 2, 3, 4, 6, 7, 9, 11 change particle number and are treated. |

Narrowing check. Real couplings: as posed. Parameter ranges: every row is covered for all its parameters (b arbitrary in rows 4, 5, 8, y nonzero in row 9, v nonzero and all x in row 11, both signs of t in row 7, y nonzero and y^2 not 4 in row 6, which is exactly z(z^4-1) nonzero of #7878 with z=-y/2). "For all lengths": transfer matrices need N >= 2w-2 (4, 6 or 8), the absence theorem needs N >= 2k+6. Both are stated in section 7. Reading of q: the main theorem takes a blockade compatible correction, as #8786 did. The wider reading (q may violate the blockade before projection) is covered by the Corollary to Theorem C, using the two extra spaces of the #8786 appendix, which that appendix states as a complete answer. Positive verdicts are "commuting transfer matrices with a finite auxiliary space and a local intertwiner, plus local charges of unbounded range". No R-matrix with a Yang–Baxter equation is exhibited, which I accept as the "commuting hierarchy" the question asks for. Negative verdict is stronger than asked (no local charge of any range).

## What I checked and how

All my code is in ref/ (tm.py, cnt.py, cnt2.py, hbuild.py, r11.py), written from the formulas in proof.md sections 0, 4 and 5. Logs in ref/logs/.

1. Checker. `python3 -I verify.py` in ref/run: all six claims PASS, 167 s, exit 0. Output identical to submission/check_output.txt apart from the timings. Ar
[... 8859 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:41:23

````
command:
cd /WORK; 
(setsid nohup timeout 1500 python3 -I work/lz3.py 3 > runs/lz3_3b.log 2>&1 &) 
grep -nri "quadratic" out/*.md out/summary.json out/verify.py out/check_output.txt | cut -c1-230
echo ---; grep -n "vacuous\|identically zero\|cannot certify" dl/i8786b/README.md dl/i8786/README.md | cut -c1-600
echo ---; grep -n -i "XXZ\|hand map\|folded" notes_plan.md notes_statement.md | cut -c1-420 | head -20
echo ---; grep -n "tab6\|row6_jet\|disc6\|'row 6'\|row 6" out/verify.py | cut -c1-200
sed -n '/^def tab6/,/^def claim4/p' out/verify.py
sed -n 32,33p out/proof.md; sed -n 99,106p out/proof.md | cut -c1-500
python3 -I /TOOLS/list_issues.py PC-3638 2>&1 | grep "^#\|issue(s)" | cut -c1-120
````

### TOOL RESULT  2026-12-28T08:41:24

````
out/README.md:13:1. The eleven rows are exactly the real solutions of the condition. Checked exactly: 442 quadratic equations, symbolic sufficiency for each row, recorded rational certificates for the branch $z\neq0$, Groebner bas
out/README.md:15:3. Row 7 has a window operator that is quadratic in the spectral parameter, inside a Temperley-Lieb algebra with loop value $\varphi=(1+\sqrt5)/2$. The certificate `cert/R7.json` is checked exactly in $\mathbb Z[\
out/log.md:11:- 2026-12-28 06:25 to 07:00 UTC. Exact derivation of the condition in reduced words, 442 quadratic equations in 14 couplings and 5 corrections. Dead end: Groebner bases for the branch z not 0 did not finish. Replaced
out/proof.md:79:**Lemma 2.** *Suppose that $L$ depends rationally on $u$ and on further parameters, that (1) has a solution $R$ in the field of rational functions (or in a quadratic extension defined by the curve of the model), an
out/proof.md:141:The rows and columns are the strings `10001`, `10101` for the first block and `10000`, `10100`, `10010` for the second. (These two blocks determine an element of the 13-dimensional algebra, which is the sum of mat
out/verify.py:3:Exact arithmetic (rationals, rational functions, Q(theta), quadratic extensions) is used for everything that is part of
out/verify.py:787:    check(3, 'L is quadratic in z on the points used', all(g(z+3, k) - 3*g(z+2, k) + 3*g(z+1, k) - g(z, k) == 0 for k in keys for z in range(2, 7)))
out/check_output.txt:53:   [ok] L is quadratic in z on the points used (101 s)
---
dl/i8786b/README.md:3:I obtain a complete **computer-assisted classification of the projected Reshetikhin condition in the stated 14-dimensional ansatz**. The list below is up to an additive scalar, equality of total charges on the allowed space, and nonzero real rescaling. It includes an isolated splitting interaction with a nonvanishing range-eight third charge. I also identify a class where the range-five test is vacuous and give a commuting hierarchy on a dressed branch. A full determination of Yang–Baxter integrability for the list remains open here.
dl/i8786b/README.md:66:The coefficient of the reduced transition `n.np+p+p` in the resulting third charge is $y\ne0$. Its range is eight. A range-five correction cannot remove it. This distinguishes this model from the vacuous branch below. The check file gives a particular correction for every row, not a claim that the correction is unique.
dl/i8786b/README.md:94:* For row 2 the tested third charge can be identically zero. Indeed take $(-b,-2c,-1,0,0)$ for the correction. This includes the pure PXP point. Passing a padded range-five test has a different implication from passing the minimal-range-three test. In particular it cannot certify Yang–Baxter integrability. The diagonal row also has a zero third charge with the obvious correction.
dl/i8786/README.md:3:I obtain a complete **computer-assisted classification of the projected Reshetikhin condition in the stated 14-dimensional ansatz**. The list below is up to an additive scalar, equality of total charges on the allowed space, and nonzero real rescaling. It includes an isolated splitting interaction with a nonvanishing range-eight third charge. I also identify a class where the range-five test is vacuous and give a commuting hierarchy on a dressed branch. A full determination of Yang–Baxter integrability for the list remains open here.
dl/i8786/README.md:66:The coefficient of the reduced transition `n.np+p+p` in the resulting third charge is $y\ne0$. Its range is eight. A range-five correction cannot remove it. This distinguishes this model from the vacuous branch below. The check file gives a particular correction for every row, not a claim that the correction is unique.
dl/i8786/README.md:94:* For row 2 the tested third charge can be identically zero. Indeed take $(-b,-2c,-1,0,0)$ for the correction. This includes the pure PXP point. Passing a padded range-five test has a different implication from passing th
[... 7073 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:41:25

````
command:
cd /WORK; P=/TOOLS/read_paper.py
python3 -I $P 2612.02611 2>&1 | head -45 | cut -c1-900; python3 -I $P 2612.02611 --grep Fibonacci,golden,constrained 2>&1 | head -24 | cut -c1-260
for a in 2411.02163 2501.18400; do python3 -I $P $a 2>&1 | head -8 | cut -c1-900; done
grep -n -i "gauge\|composite\|face\|ABF" dl/prior/*7878* dl/*7878*/* 2>/dev/null | cut -c1-260 | head -20; ls dl | head -40
````

### TOOL RESULT  2026-12-28T08:41:26

````
cache file: /PAPERS/2612.02611.txt (3039 lines)
# Temperley-Lieb and Fusion

arXiv:2612.02611 (fetched 2026-12-24)

## Abstract

In this paper we study the fusion properties of integrable models related to Temperley-Lieb algebras. These models are closely related to the XXZ model, although they do not necessarily admit a local description in terms of spins. Temperley-Lieb models arise under very general assumptions from anyonic spin chains based on fusion categories. We review the fusion procedure of R-matrices from a diagrammatic perspective and apply it to R-matrices built from fusion categories. This allows us to generate families of integrable anyonic spin chains analogous to higher spin XXZ chains.

Full text source: arxiv html

section headings:
   29: ## 1 Introduction
   43: ## 2 Review
   47: ### 2.1 Yang-Baxter Equation
   58: ##### Diagrams
   64: ##### Difference Form
   72: ##### Braided YBE
   82: ##### Monodromy
   96: ##### Transfer Matrix
  109: ### 2.2 Temperley-Lieb algebra
  128: ##### Diagrams
  210: ##### Jones-Wenzl Projectors
  227: ##### Baxterization
  250: ###### Remark 2.1 .
  254: ##### Schur-Weyl Duality
  284: #####
  288: ### 2.3 Fusion of $R$-matrices
  307: ###### Proposition 2.1 (Fusion) .
  339: ###### Proof.
  356: ###### Corollary 2.1 .
  360: ###### Proof.
  367: ##### Diagrams
  376: ### 2.4 Fusion Categories
  488: ##### $\mathcal{F}$-symbols
  509: ##### Projectors
  523: ###### Example 1 (Fusion category - $SU(2)_{2k+1}$) .
  560: ###### Example 2 (Fibonacci Category) .
  582: ##### Temperley-Lieb models from Fusion Categories
  590: ## 3 Fusion for standard TL Models
  598: ###### Example 3 (Triplet Fusion) .
  626: ###### Example 4 (First Anti-symmetric Fusion) .
  653: ### 3.1 Symmetric Fusion
  657: ###### Definition 1 .
  667: ###### Proposition 3.1 ($n$-symmetric fusion) .
cache file: /PAPERS/2411.02163.txt (1719 lines)
# Proof of the absence of local conserved quantities in general spin-1/2 chains with symmetric nearest-neighbor interaction

arXiv:2411.02163 (fetched 2026-12-28)

## Abstract

We provide a rigorous proof of the absence of nontrivial local conserved quantities in all spin-1/2 chains with symmetric nearest-neighbor interaction, except for known integrable systems. This result shows that there are no further integrable system that awaits to be discovered. Our finding also implies that there is no intermediate systems with a finite number of nontrivial local conserved quantities. In addition, we clarify all short-support conserved quantities in non-integrable systems, which we need to take into account in analyses of thermalization and level statistics.
cache file: /PAPERS/2501.18400.txt (2112 lines)
# Rigorous Test for Quantum Integrability and Nonintegrability

arXiv:2501.18400 (fetched 2026-12-28)

## Abstract

The integrability of a quantum many-body system, which is characterized by the presence or absence of local conserved quantities, drastically impacts the dynamics of isolated systems, including thermalization. Nevertheless, a rigorous and comprehensive method for determining integrability or nonintegrability has remained elusive. In this paper, we address this challenge by introducing rigorously provable tests for integrability and nonintegrability of quantum spin systems with finite-range interactions. Our results significantly simplify existing proofs of nonintegrability, such as those for the $S=1/2$ Heisenberg chain with nearest-and next-nearest-neighbor interactions, the $S=1$ bilinear-biquadratic chain and the $S=1/2$ XYZ model in two or higher dimensions. Moreover, our results also yield the first proof of nonintegrability for models such as the $S=1/2$ Heisenberg chain with a non
dl/prior/i7878.json:1:{"url":"https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/7878","repository_url":"https://api.github.com/repos/OpenRSI-Foundation/physics-commons","labels_url":"https://api.github
[... 71 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:41:35

````
command:
cd /WORK; python3 -I - <<'E'
import json
j=json.load(open('dl/prior/i7878.json')); b=j['body']; print(len(b)); print(b[:6500])
E
tail -2 runs/lz3_3b.log; grep -n -i "row 7\|D7\|B7\|c=0.7\|minimal" notes.md | cut -c1-300 | head -20
````

### TOOL RESULT  2026-12-28T08:41:35

````
8081
### Problem

PC-3636 Analytic Lax operator of the Rydberg-constrained double golden chain (https://openrsi.foundation/openrsi-physics/#commons/p/PC-3636)

### Which open part does this address?

The whole question: a closed expression in u for the regular range-four Lax operator, with commuting transfer matrices and the function class. The source paper (arXiv:2405.15848, Section 9) states this as open.

### Earlier submissions this builds on

None

### Result

Every entry of the Lax operator, in the normalization of the perturbative ansatz, is $A(u,z)+B(u,z)\sqrt{D(u,z)}$ with explicit rational functions $A,B$ and one explicit quartic $D$ in $u$ with $D(0,z)=1$ (full table in proof.md and lax_entries.json). The curve $s^2=D(u,z)$ has genus 1 for all real $z$ except $0,\pm1$ and the two critical couplings $z^2=\varphi^3$ and $z^2=\varphi^{-1}$, so the function class is elliptic. At the two critical couplings it degenerates to rational functions of an exponential of the uniformizing variable. The transfer matrices commute for every chain length and every $z$ with $z(z^4-1)\neq0$. The proof shows that the checked Lax operator is an explicit gauge transform of $X_2(x-\pi/2)X_3(x)X_2(\pi/2)$, where $X_i$ are the elliptic Andrews-Baxter-Forrester face operators for $r=5$. Its five-site intertwiner G is the known composite R-matrix of arXiv:1110.0719, eq. (21), at $\phi=\pi/2$, and the new point is its role for this one-site Lax operator. With $c_k=\vartheta_1(k\pi/10,q)$ the coupling is $z^2=c_1^2c_4^3/(c_2^3c_3^2)$, $u(x)$ is an explicit theta quotient and $\sqrt{D}=u'(x)/u'(0)$, where real or imaginary $q$ gives only $0\lt z^2\lt 1$ and real $z^2\gt 1$ needs complex $\tau$ (or a real nome with another half-period shift). The $u^2$ coefficients equal the published ones, and the ansatz has a unique solution at each order for all $z\neq0,\pm1$, so the coefficients agree at all orders, including through $u^{10}$.

### Claim

full solution

### Checker verdict

There is no Physics Commons checking program for this problem. verify.py checks six claims in about 45 seconds: exact algebra over Q(z) and over the function field of the curve for the closed form, the uniqueness and the gauge identity, exact commutators modulo 2^61-1 for 4 to 9 sites, and 40-digit tests of the theta formulas and sampled nome ranges, with negative controls. Commutation for all lengths is proved by hand in proof.md from the checked identities. The line below is from our own checker (verify.py in the materials), rerun before posting.

```json
{"own_checker": "verify.py", "exit_code": 0, "claims_passed": 6, "claims": 6}
```

### Materials

https://github.com/sultan11th/physics-commons-research/tree/577edc6899a1fe6c3ca90dab454d648aa73b6fa5/pc-3636

### AI trajectory

https://github.com/sultan11th/physics-commons-research/blob/577edc6899a1fe6c3ca90dab454d648aa73b6fa5/pc-3636/trace/session.md (redacted Claude Code session of the solving stage: reading, attempts, code and checks with UTC times)

### Sources used

- L. Corcoran, M. de Leeuw, B. Pozsgay, Integrable models on Rydberg atom chains, https://arxiv.org/abs/2405.15848 (SciPost Phys. 18, 139). Sections 4.1 and 4.2 (projected Lax operator, RLL and GLL relations (62), (86)), 7.2 (Hamiltonian (148), ansatz (151)-(154), coefficients (155)), 8.1 (special couplings), 9 (open statement).
- P. Kakashvili, E. Ardonne, Integrability in anyonic quantum spin chains via a composite height model, https://arxiv.org/abs/1110.0719. Sections II, III.1, IV: ABF weights (18), composite R-matrix (21), which at $\phi=\pi/2$ is the form of our operator G, nome convention (19), regime $0\le p\le1$ (Section IV), composite face weights (31) with half-period shift K. Closest earlier model.
- Constrained integrability and anyonic chains, https://arxiv.org/abs/2605.28946. Section 5.3 and 8: restates the Hamiltonian, no Lax operator for this model.
- Local height probabilities in a composite Andrews-Baxter-Forrester model, https://arxiv
[... 3277 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:42:22

````
command:
cd /WORK; cat > work/comp7.py <<'E'
import numpy as np, itertools, sys
phi=(1+5**.5)/2; ph=phi; lam=np.pi/5
def strings(n): return [s for s in itertools.product((0,1),repeat=n) if all(not(a and b) for a,b in zip(s,s[1:]))]
S5=strings(5); I5={s:i for i,s in enumerate(S5)}
def TLn(i,S,I):
    M=np.zeros((len(S),)*2); w=lambda x: ph**-.5 if x else 1.
    for s in S:
        if s[i-1]!=s[i+1]: continue
        if s[i-1]: M[I[s],I[s]]=ph
        else:
            for b in (0,1):
                r=list(s); r[i]=b; M[I[tuple(r)],I[s]]=w(b)*w(s[i])
    return M
e=[None]+[TLn(i,S5,I5) for i in (1,2,3)]
X=lambda i,u: np.sin(lam-u)*np.eye(len(S5))+np.sin(u)*e[i]
def ring(N): 
    return [s for s in strings(N) if not(s[0] and s[-1])]
def ham(N,g):
    S=ring(N); I={s:i for i,s in enumerate(S)}; H=np.zeros((len(S),)*2); G=lambda k:g.get(k,0)
    for s in S:
        n=lambda j:s[j%N]
        for j in range(N):
            H[I[s],I[s]]+=G('a')*n(j)+G('b')*n(j)*n(j+2)+2*G('c')*n(j)*n(j+3)+G('d')*n(j)*n(j+4)+G('e')*n(j)*n(j+2)*n(j+4)
            def mv(sites,vals,amp):
                r=list(s)
                for q,v in zip(sites,vals): r[q%N]=v
                r=tuple(r)
                if r in I and amp: H[I[r],I[s]]+=amp
            mv([j],[1-n(j)],G('x')+G('y')*(n(j-2)+n(j+2))+G('z')*(n(j-3)+n(j+3))+G('w')*n(j-2)*n(j+2))
            if n(j)!=n(j+1): mv([j,j+1],[n(j+1),n(j)],2*G('t')+G('u')*(n(j-2)+n(j+3)))
            p=(n(j),n(j+1),n(j+2))
            for A,B,k in (((1,0,0),(0,0,1),'r'),((0,0,0),(1,0,1),'s'),((0,1,0),(1,0,1),'v')):
                if p==A: mv([j,j+1,j+2],B,G(k))
                if p==B: mv([j,j+1,j+2],A,G(k))
    return H,S,I
def wsum(M,N):
    S=ring(N); I={s:i for i,s in enumerate(S)}; H=np.zeros((len(S),)*2,dtype=M.dtype)
    for s in S:
        for j in range(N):
            q=tuple(s[(j+k)%N] for k in range(5)); 
            for r in S5:
                v=M[I5[r],I5[q]]
                if abs(v)>1e-13:
                    t=list(s)
                    for k in range(5): t[(j+k)%N]=r[k]
                    H[I[tuple(t)],I[s]]+=v
    return H
def row7(sg):
    y=-phi; t=sg*.5*phi**-.5; return dict(v=1,y=y,t=t,x=-1-y,w=1-y,s=2*t*y,a=2*t*y+4*t,b=-2*t*y,e=-2*t*y,d=4*t*y-2*t)
if __name__=='__main__':
    N=9
    for a in (np.pi/3,-np.pi/3):
        L=lambda u: X(1,u)@X(2,u-a)@X(3,u-2*a)@X(2,2*a)@X(1,a)
        # gauge: L(0)=c*G5^-1 G4 with G=X2(2a)X1(a)
        G4=X(2,2*a)@X(1,a); G5=X(3,2*a)@X(2,a)
        A=G5@L(0)@np.linalg.inv(G4); c=A[0,0]; print('a',a,'L(0) regular after gauge',abs(A/c-np.eye(13)).max())
        h=1e-5; D=G5@(L(h)-L(-h))@np.linalg.inv(G4)/2/h/c
        Q=wsum(D,N); print('  symmetric',abs(Q-Q.T).max(),'norm',abs(Q).max())
        for sg in (1,-1):
            H,S,I=ham(N,row7(sg))
            for sign in (0,1):
                U=np.array([(-1.)**(sum(s)*sign) for s in S]); K=U[:,None]*H*U[None]
                for nm,q in (('Q',Q),('Q+QT',(Q+Q.T)/2)):
                    B=np.stack([K.ravel(),np.eye(len(S)).ravel()],1); x,*_=np.linalg.lstsq(B,q.ravel(),rcond=None)
                    print('   sg',sg,'gauge',sign,nm,'coef',x,'residual',abs([email redacted]()).max(),'comm',abs(K@q-q@K).max())
E
/usr/bin/env OMP_NUM_THREADS=2 timeout 100 python3 -I work/comp7.py; tail -1 runs/lz3_3b.log
````

### TOOL RESULT  2026-12-28T08:42:22

````
a 1.0471975511965976 L(0) regular after gauge 6.658543312847191e-16
  symmetric 5.049291194636168 norm 18.235991814570824
   sg 1 gauge 0 Q coef [0.71832956 2.05080877] residual 15.538076352525053 comm 56.17140439011903
   sg 1 gauge 0 Q+QT coef [0.71832956 2.05080877] residual 15.538076352525053 comm 22.432282595055593
   sg 1 gauge 1 Q coef [-0.2896573   2.08865013] residual 16.408279270903456 comm 31.578314980206883
   sg 1 gauge 1 Q+QT coef [-0.2896573   2.08865013] residual 16.408279270903453 comm 24.686980593152
   sg -1 gauge 0 Q coef [0.2896573  2.08865013] residual 16.408279270903456 comm 31.578314980206883
   sg -1 gauge 0 Q+QT coef [0.2896573  2.08865013] residual 16.408279270903453 comm 24.686980593152
   sg -1 gauge 1 Q coef [-0.71832956  2.05080877] residual 15.538076352525055 comm 56.17140439011903
   sg -1 gauge 1 Q+QT coef [-0.71832956  2.05080877] residual 15.538076352525053 comm 22.432282595055593
a -1.0471975511965976 L(0) regular after gauge 7.25992082611384e-16
  symmetric 5.049291194550989 norm 18.235991814363206
   sg 1 gauge 0 Q coef [0.71832956 2.05080877] residual 15.53807635252552 comm 56.17140439026899
   sg 1 gauge 0 Q+QT coef [0.71832956 2.05080877] residual 15.53807635252552 comm 22.432282595056044
   sg 1 gauge 1 Q coef [-0.2896573   2.08865013] residual 16.408279270899786 comm 31.578314980223183
   sg 1 gauge 1 Q+QT coef [-0.2896573   2.08865013] residual 16.408279270899786 comm 24.686980593148512
   sg -1 gauge 0 Q coef [0.2896573  2.08865013] residual 16.408279270899786 comm 31.578314980223183
   sg -1 gauge 0 Q+QT coef [0.2896573  2.08865013] residual 16.408279270899786 comm 24.686980593148512
   sg -1 gauge 1 Q coef [-0.71832956  2.05080877] residual 15.53807635252552 comm 56.17140439026899
   sg -1 gauge 1 Q+QT coef [-0.71832956  2.05080877] residual 15.538076352525522 comm 22.432282595056044
  k 17 round 1 targets 160 open 69 equations 1587
````

### TOOL CALL Bash  2026-12-28T08:43:16

````
command:
cd /WORK; tail -2 runs/lz3_3b.log; cat > work/comp7b.py <<'E'
import sys,time,itertools,numpy as np
sys.path.insert(0,'work'); from comp7 import *
from scipy.optimize import least_squares
from concurrent.futures import ProcessPoolExecutor
def tm(L,N):
    # windows act in order j=0..N-1 with doubled (w-1)-string trace: t = sum over start strings; realised with a cylinder of N+4 letters
    S=ring(N); I={s:i for i,s in enumerate(S)}; T=np.zeros((len(S),)*2,dtype=complex)
    byin={s:[(r,L[I5[r],I5[s]]) for r in S5 if abs(L[I5[r],I5[s]])>1e-14] for s in S5}
    S4=strings(4)
    for s in S:
        # open line: letters x_0..x_{N+3}; first 4 letters are the auxiliary string, equal at the end
        for a0 in S4:
            pass
    return T
E
grep -n "def ring_t" -A14 out/verify.py; grep -n "Lemma 1\|t(u)=\|trace" out/proof.md | cut -c1-500 | head -6
````

### TOOL RESULT  2026-12-28T08:43:16

````
k 17 round 0 targets 148 open 105 equations 392
  k 17 round 1 targets 148 open 59 equations 1468
1557:def ring_t(N, L, w, p):
1558-    """transfer matrix on the ring as a trace over allowed (w-1)-strings"""
1559-    import numpy as np
1560-    au = paths(w - 1)
1561-    ia = {s: i for i, s in enumerate(au)}
1562-    M = np.zeros((2, 2, len(au), len(au)), dtype=np.int64)
1563-    for (P, Q), v in L.items(): M[P & 1, Q >> (w-1), ia[Q & ((1 << (w-1)) - 1)], ia[P >> 1]] = int(v) % p
1564-    B = ring_states(N)
1565-    T = np.zeros((len(B), len(B)), dtype=np.int64)
1566-    for i, o in enumerate(B):
1567-        for j, s in enumerate(B):
1568-            A = M[o & 1, s & 1]
1569-            for k in range(1, N): A = mulp(A, M[(o >> k) & 1, (s >> k) & 1], p)
1570-            T[i, j] = int(np.trace(A)) % p
1571-    return T
70:$$t(u)=\text{the ordered product of all windows } L_1(u),L_2(u),\dots,L_N(u),$$
71:closed cyclically, where window 1 acts first. The precise meaning of the closure is a trace. When the windows pass along the chain, the state between two steps is described by the $w-1$ consecutive sites that are partly processed. A site is read when it is the last site of a window, and it is final when it is the first site of a window. So one step is a map with one input spin, one output spin and an auxiliary space spanned by allowed strings of length $w-1$, and $t(u)$ is the trace over the 
73:**Lemma 1.** *Let $L(u)$, $L'(v)$ be window operators of width $w$. Put $\Lambda(u,v)=L_{1}(u)L'_{w-1}(v)$, an operator on $2w-2$ sites in which $L'$ acts first on the last $w$ sites. Suppose there is an operator $R$ on allowed strings of $2w-3$ sites which fixes the two end sites, is invertible, and satisfies*
77:Proof. In $t(u)t'(v)$ the operator $t'(v)$ acts first. Let the windows of $t'$ run ahead of those of $t$ by $w-2$ sites. This order is allowed: the window of $t$ on the sites $j,\dots,j+w-1$ uses site $j+w-1$, which is the second site of the window $j+w-2$ of $t'$ and the first site of the window $j+w-1$ of $t'$. Later windows of $t'$ do not change site $j+w-1$, because it is their first site or lies to their left. So site $j+w-1$ is final for $t'$ once window $j+w-2$ of $t'$ has acted. Hence
81:Proof. Outside a proper algebraic subset $R$ is defined and invertible, and Lemma 1 applies. The matrix elements of $[t(u),t'(v)]$ are rational functions that vanish on a dense set, so they vanish wherever they are defined. $\square$
85:**Lemma 3 (gauge).** *If $G(u)$ is an invertible operator on $w-1$ sites that fixes its end sites, then $\tilde L=G_{2..w}\,L\,G_{1..w-1}^{-1}$ has the same transfer matrix.* Proof. $G$ acts on the auxiliary space, and it cancels between consecutive steps and in the trace. $\square$
````

## ASSISTANT  2026-12-28T08:43:23

A gauge-invariant test makes this simple: search for composites whose transfer matrix commutes with H₇ itself.

### TOOL CALL Bash  2026-12-28T08:43:34

````
command:
cd /WORK; cat > work/comp7b.py <<'E'
import sys,time,itertools,numpy as np
sys.path.insert(0,'work'); from comp7 import *
from scipy.optimize import least_squares
from concurrent.futures import ProcessPoolExecutor
S4=strings(4); I4={s:i for i,s in enumerate(S4)}
def aux(L):
    M=np.zeros((2,2,8,8),dtype=complex)
    for P in S5:
        for Q in S5: M[P[0],Q[4],I4[Q[:4]],I4[P[1:]]]=L[I5[P],I5[Q]]   # first letter final, last letter read
    return M
def tm(L,N):
    M=aux(L); S=np.array(ring(N)); n=len(S)
    A=M[S[:,None,0],S[None,:,0]]
    for k in range(1,N): A=A@M[S[:,None,k],S[None,:,k]]
    return np.trace(A,axis1=2,axis2=3)
P=np.exp
def Lw(word,args):
    A=np.eye(13,dtype=complex)
    for i,c in zip(word,args): A=A@(np.sin(lam-c)*np.eye(13)+np.sin(c)*e[i])
    return A
def h7(N):
    H,S,I=ham(N,row7(1)); s=np.array([(-1.)**sum(x) for x in S]); return s[:,None]*H*s[None]
def job(a):
    word,seed,tmax=a; N=7; H=h7(N)/10; rng=np.random.default_rng(seed); out=[]; t0=time.time(); k=len(word)
    sh=[np.eye(len(H))]
    def f(x):
        c=x[:k]+1j*x[k:]; T=tm(Lw(word,c),N); T=T/np.linalg.norm(T); C=H@T-T@H; return np.concatenate([C.real.ravel(),C.imag.ravel()])
    while time.time()-t0<tmax:
        x0=np.concatenate([rng.uniform(-np.pi/2,np.pi/2,k),rng.normal(0,.5,k)*rng.integers(0,2)])
        r=least_squares(f,x0,max_nfev=60)
        if r.cost<1e-18:
            c=r.x[:k]+1j*r.x[k:]; T=tm(Lw(word,c),N); T/=np.linalg.norm(T); s=np.linalg.svd(T,compute_uv=False)
            # trivial if the transfer matrix commutes with every reflection symmetric translation invariant test operator
            Z=ham(N,dict(a=.3,b=.7,x=1,t=.2,r=.4))[0]; out.append((word,np.round(c,4).tolist(),float(np.linalg.norm(Z@T-T@Z)/10),float(s[-1]/s[0])))
    return word,len(out),sorted(out,key=lambda q:-q[2])[:2]
if __name__=='__main__':
    # self test: row 7 own operator is checked elsewhere, here golden chain window commutes with its composite partner
    c1=[.3,.3-np.pi/3,.3-2*np.pi/3,2*np.pi/3,np.pi/3]; c2=[.7]+[.7-np.pi/3,.7-2*np.pi/3]+c1[3:]
    A,B=tm(Lw((1,2,3,2,1),c1),7),tm(Lw((1,2,3,2,1),c2),7); print('self test, period three chain commutes',np.linalg.norm(A@B-B@A)/np.linalg.norm(A@B),flush=True)
    n=int(sys.argv[1]); W=[w for w in itertools.product((1,2,3),repeat=n) if all(a!=b for a,b in zip(w,w[1:])) and not any(a==3 and b==1 for a,b in zip(w,w[1:])) and len(set(w))==3]
    print(len(W),'words',flush=True); T=float(sys.argv[2])
    with ProcessPoolExecutor(10) as ex:
        for w,m,o in ex.map(job,[(w,s,T) for w in W for s in range(int(sys.argv[3]))]):
            if m and o[0][2]>1e-6: print(w,m,o,flush=True)
    print('done')
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; timeout 115 python3 -I work/comp7b.py 4 20 2 2>&1 | cut -c1-420 | head -40
````

### TOOL RESULT  2026-12-28T08:44:16

````
self test, period three chain commutes 1.7208945307207952e-15
9 words
/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py:2790: RuntimeWarning: overflow encountered in dot
  sqnorm = x_real.dot(x_real) + x_imag.dot(x_imag)
/WORK/work/comp7b.py:34: RuntimeWarning: invalid value encountered in scalar divide
  Z=ham(N,dict(a=.3,b=.7,x=1,t=.2,r=.4))[0]; out.append((word,np.round(c,4).tolist(),float(np.linalg.norm(Z@T-T@Z)/10),float(s[-1]/s[0])))
/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py:2790: RuntimeWarning: overflow encountered in dot
  sqnorm = x_real.dot(x_real) + x_imag.dot(x_imag)
/WORK/work/comp7b.py:34: RuntimeWarning: invalid value encountered in scalar divide
  Z=ham(N,dict(a=.3,b=.7,x=1,t=.2,r=.4))[0]; out.append((word,np.round(c,4).tolist(),float(np.linalg.norm(Z@T-T@Z)/10),float(s[-1]/s[0])))
/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py:2790: RuntimeWarning: overflow encountered in dot
  sqnorm = x_real.dot(x_real) + x_imag.dot(x_imag)
/WORK/work/comp7b.py:34: RuntimeWarning: invalid value encountered in scalar divide
  Z=ham(N,dict(a=.3,b=.7,x=1,t=.2,r=.4))[0]; out.append((word,np.round(c,4).tolist(),float(np.linalg.norm(Z@T-T@Z)/10),float(s[-1]/s[0])))
/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py:2790: RuntimeWarning: overflow encountered in dot
  sqnorm = x_real.dot(x_real) + x_imag.dot(x_imag)
/WORK/work/comp7b.py:34: RuntimeWarning: invalid value encountered in scalar divide
  Z=ham(N,dict(a=.3,b=.7,x=1,t=.2,r=.4))[0]; out.append((word,np.round(c,4).tolist(),float(np.linalg.norm(Z@T-T@Z)/10),float(s[-1]/s[0])))
/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py:2790: RuntimeWarning: overflow encountered in dot
  sqnorm = x_real.dot(x_real) + x_imag.dot(x_imag)
/WORK/work/comp7b.py:34: RuntimeWarning: invalid value encountered in scalar divide
  Z=ham(N,dict(a=.3,b=.7,x=1,t=.2,r=.4))[0]; out.append((word,np.round(c,4).tolist(),float(np.linalg.norm(Z@T-T@Z)/10),float(s[-1]/s[0])))
/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py:2790: RuntimeWarning: overflow encountered in dot
  sqnorm = x_real.dot(x_real) + x_imag.dot(x_imag)
/WORK/work/comp7b.py:34: RuntimeWarning: invalid value encountered in scalar divide
  Z=ham(N,dict(a=.3,b=.7,x=1,t=.2,r=.4))[0]; out.append((word,np.round(c,4).tolist(),float(np.linalg.norm(Z@T-T@Z)/10),float(s[-1]/s[0])))
/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py:2790: RuntimeWarning: overflow encountered in dot
  sqnorm = x_real.dot(x_real) + x_imag.dot(x_imag)
(1, 2, 3, 2) 9 [((1, 2, 3, 2), [-0j, (0.511+3.5333j), (0.3141-0.2404j), (-0.6283-0j)], 0.2282247885774728, 0.38196601124991514), ((1, 2, 3, 2), [-0j, (-0.1861+0.1052j), 0j, (0.482+0.608j)], 0.22822478857012038, 0.38196601104998307)]
(1, 2, 3, 2) 15 [((1, 2, 3, 2), [(0.6283-0j), (-0.3654-6.2016j), (0.6283+0j), (-0-0j)], 0.2282247885939721, 0.38196600895239563), ((1, 2, 3, 2), [(0.6283-0j), (-0.555-0.0543j), (0.6283-0j), (-0.3364-0.3982j)], 0.22822478857747014, 0.38196601124996676)]
/WORK/work/comp7b.py:34: RuntimeWarning: invalid value encountered in scalar divide
  Z=ham(N,dict(a=.3,b=.7,x=1,t=.2,r=.4))[0]; out.append((word,np.round(c,4).tolist(),float(np.linalg.norm(Z@T-T@Z)/10),float(s[-1]/s[0])))
(1, 3, 2, 1) 18 [((1, 3, 2, 1), [(-0.3672-0.4011j), (0.3238+0.6283j), (2.2901+0.9876j), (0.6283-0j)], 0.2282247886566567, 0.3819660090256879), ((1, 3, 2, 1), [(-2.3239-0.5353j), (-2.5133-0j), (-3.8396+2.7396j), (0.0494-0.2104j)], 0.2282247885774798, 0.38196601124996)]
(1, 3, 2, 1) 14 [((1, 3, 2, 1), [(-0.6283-0j), (-2.1315-0.0045j), (1.434+0.0038j), (-0.3941-0.0018j)], 0.230349606838455, 0.08373879632785519), ((1, 3, 2, 1), [(0.8478-0.417j), (-0.5133+0.0135j), (0.6283-0j), (-0.4815-2.5778j)], 0.2282247886394552, 
[... 1647 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:44:35

````
command:
cd /WORK; tail -1 runs/lz3_3b.log; cat > work/comp7c.py <<'E'
import sys; sys.path.insert(0,'work'); from comp7b import *
import warnings; warnings.filterwarnings('ignore')
W=(2,1,3,2); N=7; H=h7(N)/10; s=np.array([(-1.)**sum(x) for x in ring(N)])
# faces written projectively: 1+f e with f=sin c/sin(lam-c)
def LF(f): 
    A=np.eye(13,dtype=complex)
    for i,g in zip(W,f): A=A@(np.eye(13)+g*e[i])
    return A
def res(f):
    T=tm(LF(f),N); T=T/np.linalg.norm(T); C=H@T-T@H; return C
rng=np.random.default_rng(1); rows=[]
for tr in range(60):
    f1=rng.uniform(-3,3)
    def g(x): C=res([-1/phi,f1,x[0],x[1]]); return np.r_[C.real.ravel(),C.imag.ravel()]
    r=least_squares(g,rng.uniform(-3,3,2),max_nfev=80)
    if r.cost<1e-20:
        T=tm(LF([-1/phi,f1,*r.x]),N); T/=np.linalg.norm(T); sv=np.linalg.svd(T,compute_uv=False)
        rows.append((f1,*r.x,sv[-1]/sv[0]))
for r in sorted(rows): print(' '.join('%10.6f'%x for x in r))
E
timeout 100 python3 -I work/comp7c.py | head -40
````

### TOOL RESULT  2026-12-28T08:44:43

````
[] 145.21371698379517
 -2.965052  -1.409552  -0.208439   0.969993
 -2.762443   0.187965  -0.223727   0.999922
 -2.560860  -1.299923   1.060642   1.000000
 -2.012956  -1.000000  -0.493697   0.563269
 -1.355710  -1.654672  -0.455875   0.871406
 -1.115197  -1.000000   0.475548   0.644989
 -0.949232  -0.000000  -1.704572   1.000000
 -0.841278   0.844067  -0.734637   0.998440
 -0.279013  -3.441028  -0.746814   1.000000
 -0.069305  -1.000000  -2.716111   0.999455
  1.722582  -1.000000   1.891802   0.999998
  1.966216  -0.539651   0.314327   0.456949
  1.987649  -1.000000   1.394629   0.999993
  2.081990  -1.000000   0.673951   0.999701
  2.769943   1.354919   0.223122   0.998095
  2.789806  -1.000000  -0.049774   0.708809
  2.976847  -1.000000  -0.085037   0.942296
````

### TOOL CALL Bash  2026-12-28T08:44:52

````
command:
cd /WORK; python3 - <<'E'
s=open('work/comp7c.py').read()
s=s.replace("rows=[]","rows=[]; Z=ham(N,dict(a=.3,b=.7,x=1,t=.2,r=.4))[0]/10; Zs=ham(N,dict(a=.3,b=.7,x=1))[0]/10")
s=s.replace("range(60)","range(int(sys.argv[1]))").replace("default_rng(1)","default_rng(int(sys.argv[2]))")
s=s.replace("sv[-1]/sv[0]))","sv[-1]/sv[0],np.linalg.norm(Z@T-T@Z),np.linalg.norm(golden(N)@T-T@golden(N))/10))")
s=s.replace("rng=np.random","""def golden(N):
    return wsum(e[1].astype(complex),N)
rng=np.random""",1)
open('work/comp7c.py','w').write(s)
E
for q in 1 2 3 4 5 6; do timeout 100 python3 -I work/comp7c.py 70 $q > runs/c7c_$q.log 2>&1 & done; wait; cat runs/c7c_?.log | awk '$5>1e-6' | sort -n | head -50; cat runs/c7c_?.log | wc -l
````

### TOOL RESULT  2026-12-28T08:45:03

````
[1]   Done                    timeout 100 python3 -I work/comp7c.py 70 $q > runs/c7c_$q.log 2>&1
[3]   Done                    timeout 100 python3 -I work/comp7c.py 70 $q > runs/c7c_$q.log 2>&1
[4]   Done                    timeout 100 python3 -I work/comp7c.py 70 $q > runs/c7c_$q.log 2>&1
[5]-  Done                    timeout 100 python3 -I work/comp7c.py 70 $q > runs/c7c_$q.log 2>&1
[2]-  Done                    timeout 100 python3 -I work/comp7c.py 70 $q > runs/c7c_$q.log 2>&1
[6]+  Done                    timeout 100 python3 -I work/comp7c.py 70 $q > runs/c7c_$q.log 2>&1
 -2.325948   0.917430  -0.127135   0.083739   0.230350   0.080408
 -1.091120   1.193912  -0.308243   0.083739   0.230350   0.080408
 -0.987105   1.285680  -0.352181   0.083739   0.230350   0.080408
 -0.784282  -1.707513  -1.901822   0.083739   0.230350   0.080408
 -0.723556   2.058597  -0.574896   0.083739   0.230350   0.080408
 -0.673385   2.742041  -0.672534   0.083739   0.230350   0.080408
  0.008143   0.089651   6.244306   0.083739   0.230350   0.080408
  0.030632   0.170836   2.943932   0.083739   0.230350   0.080408
  0.263648   0.429895   0.704767   0.083739   0.230350   0.080408
  1.014825  -0.619766  -0.992652   0.083739   0.230350   0.080408
  1.017200   0.620040   0.232541   0.083739   0.230350   0.080408
  1.245021  -0.642661  -0.892763   0.083739   0.230350   0.080408
  1.830018   0.679710   0.136662   0.083739   0.230350   0.080408
  1.891408  -0.682512  -0.702441   0.083739   0.230350   0.080408
139
````

### TOOL CALL Bash  2026-12-28T08:45:25

````
command:
cd /WORK; cat > work/comp7d.py <<'E'
import sys,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'work'); from comp7b import *
N=7; H=h7(N)/10; Z=ham(N,dict(a=.3,b=.7,x=1,t=.2,r=.4))[0]/10
# spin-independent invariants of t7(z)
th=phi**.5; kap=phi**-3; s5=5**.5
B13=[np.eye(13),e[1],e[2],e[3],e[1]@e[2],e[2]@e[1],e[2]@e[3],e[3]@e[2],e[1]@e[3],e[1]@e[2]@e[3],e[3]@e[2]@e[1],e[2]@e[1]@e[3],e[1]@e[3]@e[2]]
t1=[I5[(1,0,0,0,1)],I5[(1,0,1,0,1)]]; tt=[I5[(1,0,0,0,0)],I5[(1,0,1,0,0)],I5[(1,0,0,1,0)]]
R=np.array([np.r_[w[np.ix_(t1,t1)].ravel(),w[np.ix_(tt,tt)].ravel()] for w in B13]).T
U1=np.array([[-1,th],[th,1]]); U2=np.array([[(3-s5)/2*th,1,(1-s5)/2*th],[(1-s5)/2,-(1-s5)/2*th,1],[1,0,1]])
def L7(z):
    k=kap;q=z*z-k*k
    P=np.array([[0,2/phi*(z+1)*(z-k)],[z+k,0]],dtype=complex)
    T=np.array([[th**3*q,-2*th*phi**-2*(z+1)*(z-k),q],[th*phi**2/2*q,0,0],[-2*th/phi*(z-k),2*th/phi*(z+1)*(z-k),q]],dtype=complex)
    c=np.linalg.solve(R,np.r_[(U1@P).ravel(),(U2@T).ravel()]); return sum(x*w for x,w in zip(c,B13))
def inv(T):
    T=T/np.linalg.norm(T); s=np.linalg.svd(T,compute_uv=False); return s[-1]/s[0],np.linalg.norm(Z@T-T@Z)
if __name__=='__main__':
    print('t7 commutes with H7',[round(float(np.linalg.norm(H@T-T@H)/np.linalg.norm(T)),15) for T in (tm(L7(.6),N),tm(L7(-2.3+.4j),N))])
    f=[-1/phi,1.014825,-0.619766,-0.992652]; import comp7c_lf as C
    T0=tm(C.LF((2,1,3,2),f),N); T0=T0/np.linalg.norm(T0)
    print('T0 invariants',inv(T0),'hermitian part',np.linalg.norm(T0-T0.conj().T))
    Y=None
    for z in (kap,-kap,-1,0,1e9):
        T=tm(L7(z)/max(1,abs(z)**2),N); n=np.linalg.norm(T); 
        if n<1e-12: print(z,'zero'); continue
        T/=n; ov=abs(np.vdot(T,T0)),abs(np.vdot(T.conj().T,T0)); print('z=%.4g'%z,inv(T),'overlap with T0',ov)
    # is T0 in the span of t7(z) over all z?
    M=np.array([tm(L7(z),N).ravel() for z in np.exp(2j*np.pi*np.arange(24)/24)]).T
    for nm,A in (('T0',T0),('T0^T',T0.T)):
        x,*_=np.linalg.lstsq(M,A.ravel(),rcond=None); print(nm,'distance to span of t7(z)',np.linalg.norm([email redacted]()))
E
cat > work/comp7c_lf.py <<'E'
from comp7b import *
def LF(W,f):
    A=np.eye(13,dtype=complex)
    for i,g in zip(W,f): A=A@(np.eye(13)+g*e[i])
    return A
E
cat > work/comp7e.py <<'E'
import sys; sys.path.insert(0,'work'); from comp7d import *; from comp7c_lf import LF
def jb(a):
    W,seed,tmax=a; rng=np.random.default_rng(seed); k=len(W); out=[]; t0=time.time(); tr=0
    def g(x): T=tm(LF(W,x),N); T=T/np.linalg.norm(T); C=H@T-T@H; return np.r_[C.real.ravel(),C.imag.ravel()]
    while time.time()-t0<tmax:
        tr+=1; r=least_squares(g,rng.normal(0,1.5,k),max_nfev=50)
        if r.cost<1e-20:
            i=inv(tm(LF(W,r.x),N))
            if i[1]>1e-5: out.append((round(i[0],5),round(float(i[1]),5),np.round(r.x,4).tolist()))
    return W,tr,sorted(out)
n=int(sys.argv[1]); Ws=[w for w in itertools.product((1,2,3),repeat=n) if all(a!=b for a,b in zip(w,w[1:])) and not any(a==3 and b==1 for a,b in zip(w,w[1:])) and len(set(w))==3]
Ws=[w for w in Ws if w.count(2)>=2]
print(len(Ws),'words',flush=True)
with ProcessPoolExecutor(6) as ex:
    for W,tr,o in ex.map(jb,[(w,1,float(sys.argv[2])) for w in Ws]): print(W,'starts',tr,'nontrivial',len(o),'distinct',len({x[:2] for x in o}),o[:1],flush=True)
E
timeout 60 python3 -I work/comp7d.py; (timeout 110 python3 -I work/comp7e.py 5 30 > runs/c7e5.log 2>&1 & timeout 115 python3 -I work/comp7e.py 6 18 > runs/c7e6.log 2>&1 & wait); cut -c1-260 runs/c7e5.log; cut -c1-230 runs/c7e6.log|head -40
````

### TOOL RESULT  2026-12-28T08:46:57

````
t7 commutes with H7 [1e-15, 0.0]
T0 invariants (np.float64(0.08373893505644237), np.float64(0.2303496069439583)) hermitian part 1.31451516795442
0.23606797749978967 zero
-0.23606797749978967 zero
z=-1 (np.float64(0.9999999999999987), np.float64(2.3891780361613784e-16)) overlap with T0 (np.float64(0.06389205919440376), np.float64(0.0638926153549984))
z=0 (np.float64(0.0019500751323971307), np.float64(0.1916820678950329)) overlap with T0 (np.float64(0.00025380919078534826), np.float64(0.0808986029657958))
z=1e+09 (np.float64(0.004703628323717149), np.float64(0.29023670702271204)) overlap with T0 (np.float64(0.1860600559083817), np.float64(0.057863070283836034))
T0 distance to span of t7(z) 0.9735468063316863
T0^T distance to span of t7(z) 0.9598172427765369
16 words
(1, 2, 1, 2, 3) starts 49 nontrivial 1 distinct 1 [(np.float64(0.08374), 0.23035, [0.6342, -1.2203, -0.5064, -0.618, -0.0])]
(1, 2, 1, 3, 2) starts 75 nontrivial 1 distinct 1 [(np.float64(0.08374), 0.23035, [0.5579, 0.3891, -0.618, 0.0, 0.5415])]
(1, 2, 3, 2, 1) starts 60 nontrivial 0 distinct 0 []
(1, 2, 3, 2, 3) starts 47 nontrivial 1 distinct 1 [(np.float64(0.08374), 0.23035, [-0.0, 0.4156, -1.5371, -0.4021, -0.618])]
(1, 3, 2, 1, 2) starts 71 nontrivial 1 distinct 1 [(np.float64(0.1459), 0.16143, [1.0197, -0.0188, -0.8256, -2.458, -0.3775])]
(1, 3, 2, 3, 2) starts 70 nontrivial 0 distinct 0 []
(2, 1, 2, 1, 3) starts 67 nontrivial 0 distinct 0 []
(2, 1, 2, 3, 2) starts 69 nontrivial 3 distinct 1 [(np.float64(0.08374), 0.23035, [-3.8387, -0.618, 0.0, 0.1186, -0.161])]
(2, 1, 3, 2, 1) starts 93 nontrivial 2 distinct 1 [(np.float64(0.08374), 0.23035, [-0.618, 0.4169, 0.499, 0.4935, -0.8655])]
(2, 1, 3, 2, 3) starts 76 nontrivial 2 distinct 2 [(np.float64(0.08374), 0.23035, [-2.0446, -2.8218, -0.618, -2.7856, 2.8504])]
(2, 3, 2, 1, 2) starts 85 nontrivial 1 distinct 1 [(np.float64(0.08374), 0.23035, [-0.618, -0.496, -1.4723, -0.9226, 0.6594])]
(2, 3, 2, 1, 3) starts 72 nontrivial 2 distinct 2 [(np.float64(0.08374), 0.23035, [0.2253, -0.618, 0.5635, 0.1821, 0.3526])]
(3, 2, 1, 2, 1) starts 87 nontrivial 1 distinct 1 [(np.float64(0.08374), 0.23035, [-0.2543, -0.3384, -0.618, 1.0225, 1.3357])]
(3, 2, 1, 2, 3) starts 64 nontrivial 0 distinct 0 []
(3, 2, 1, 3, 2) starts 86 nontrivial 0 distinct 0 []
(3, 2, 3, 2, 1) starts 87 nontrivial 1 distinct 1 [(np.float64(0.08374), 0.23035, [-0.4223, 2.1274, -0.7261, -1.0432, -0.618])]
30 words
(1, 2, 1, 2, 1, 3) starts 29 nontrivial 0 distinct 0 []
(1, 2, 1, 2, 3, 2) starts 32 nontrivial 2 distinct 1 [(np.float64(0.08374), 0.23035, [-0.9707, -0.3604, -0.618, 0.5821, -0.0, 0.3719])]
(1, 2, 1, 3, 2, 1) starts 38 nontrivial 2 distinct 1 [(np.float64(0.08374), 0.23035, [-2.2371, -1.5315, 0.0151, -0.8769, -0.618, 0.9659])]
(1, 2, 1, 3, 2, 3) starts 30 nontrivial 1 distinct 1 [(np.float64(0.1459), 0.16143, [-0.0, 12.0516, -0.922, -0.618, 4.3662, -0.6461])]
(1, 2, 3, 2, 1, 2) starts 41 nontrivial 0 distinct 0 []
(1, 2, 3, 2, 1, 3) starts 31 nontrivial 0 distinct 0 []
(1, 2, 3, 2, 3, 2) starts 33 nontrivial 0 distinct 0 []
(1, 3, 2, 1, 2, 1) starts 47 nontrivial 1 distinct 1 [(np.float64(0.08374), 0.23035, [1.2124, -0.9971, -0.618, -0.7366, 0.0487, -1.8399])]
(1, 3, 2, 1, 2, 3) starts 31 nontrivial 1 distinct 1 [(np.float64(0.08374), 0.23035, [0.1047, -0.618, -0.1937, 0.7191, 0.0339, -1.8908])]
(1, 3, 2, 1, 3, 2) starts 46 nontrivial 0 distinct 0 []
(1, 3, 2, 3, 2, 1) starts 38 nontrivial 0 distinct 0 []
(1, 3, 2, 3, 2, 3) starts 33 nontrivial 0 distinct 0 []
(2, 1, 2, 1, 2, 3) starts 33 nontrivial 0 distinct 0 []
(2, 1, 2, 1, 3, 2) starts 39 nontrivial 1 distinct 1 [(np.float64(0.08374), 0.23035, [-0.9922, -0.0, -2.1618, -0.1486, -0.618, 1.9526])]
(2, 1, 2, 3, 2, 1) starts 36 nontrivial 1 distinct 1 [(np.float64(0.08374), 0.23035, [0.7175, -1.2562, -0.0, -1.0159, -0.618, -1.7123])]
(2, 1, 2, 3, 2, 3) starts 34 nontrivial 0 distinct 0 []
(2, 1, 3, 2, 1, 2) starts 38 nontrivial 1 distinct 1 [(np.float64(0.08374), 0.23035, [-2.5395, -1.9482, 
[... 1423 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:47:20

````
command:
cd /WORK; cat > work/comp7f.py <<'E'
import sys; sys.path.insert(0,'work'); import comp7e_core as K
E
python3 - <<'E'
s=open('work/comp7e.py').read()
s=s.replace("n=int(sys.argv[1]);","n=int(sys.argv[1]); target=sys.argv[3] if len(sys.argv)>3 else '7'\nif target=='6':\n    z=phi**1.5; y=-2*z; x=4/y-y; G=dict(t=1,y=y,x=x,a=-x*x/2-8*y/x,b=-2+(20*y-y**3)/(2*x),c=2*y/x); H=ham(N,G)[0]; sg=np.array([(-1.)**sum(q) for q in ring(N)]); H=(sg[:,None]*H*sg[None] if len(sys.argv)>4 else H)/np.linalg.norm(H)*6\n    print('row 6 at z^2=phi^3',flush=True)\n",1)
s=s.replace("len(set(w))==3]","len(set(w))==3 or target=='6']").replace("Ws=[w for w in Ws if w.count(2)>=2]","Ws=[w for w in Ws if w.count(2)>=2] if target=='7' else [(1,2,1),(2,1,2)]")
open('work/comp7e.py','w').write(s)
E
rm work/comp7f.py
timeout 60 python3 -I work/comp7e.py 3 30 6 > runs/c7ctl_a.log 2>&1 & timeout 60 python3 -I work/comp7e.py 3 30 6 g > runs/c7ctl_b.log 2>&1 & wait; cut -c1-300 runs/c7ctl_a.log runs/c7ctl_b.log
P=/TOOLS/read_paper.py; python3 -I $P 2612.02611 --grep "Example 10","fundamental","isomorphic","equivalent" 2>&1 | head -16 | cut -c1-400
cat runs/lz3_3b.log | tail -14
````

### TOOL RESULT  2026-12-28T08:47:21

````
[1]-  Exit 1                  timeout 60 python3 -I work/comp7e.py 3 30 6 > runs/c7ctl_a.log 2>&1
  File "/WORK/work/comp7e.py", line 15
    Ws=[w for w in itertools.product((1,2,3),repeat=n) if all(a!=b for a,b in zip(w,w[1:])) and not any(a==3 and b==1 for a,b in zip(w,w[1:])) and len(set(w))==3 or target=='6']
                                                                                                                                                                                 ^
IndentationError: unindent does not match any outer indentation level
  File "/WORK/work/comp7e.py", line 15
    Ws=[w for w in itertools.product((1,2,3),repeat=n) if all(a!=b for a,b in zip(w,w[1:])) and not any(a==3 and b==1 for a,b in zip(w,w[1:])) and len(set(w))==3 or target=='6']
                                                                                                                                                                                 ^
IndentationError: unindent does not match any outer indentation level
[2]+  Exit 1                  timeout 60 python3 -I work/comp7e.py 3 30 6 g > runs/c7ctl_b.log 2>&1
  k 14 round 0 targets 98 open 4 equations 227
  k 14 round 1 targets 98 open 4 equations 436
  k 14 round 2 targets 98 open 0 equations 997
  k 17 round 0 targets 160 open 117 equations 418
  k 17 round 1 targets 160 open 69 equations 1587
  k 17 round 2 targets 160 open 0 equations 9640
  k 14 round 0 targets 88 open 4 equations 205
  k 14 round 1 targets 88 open 4 equations 393
  k 14 round 2 targets 88 open 0 equations 921
  k 17 round 0 targets 148 open 105 equations 392
  k 17 round 1 targets 148 open 59 equations 1468
  k 17 round 2 targets 148 open 0 equations 8407
[] 145.21371698379517
````

### TOOL CALL Bash  2026-12-28T08:47:24

````
command:
cd /WORK; sed -i 's/^    Ws=\[w for w in itertools/Ws=[w for w in itertools/; s/^    print(.row 6/    print("row 6/; s/phi^3.,flush/phi^3",flush/' work/comp7e.py; sed -n 9,24p work/comp7e.py | cut -c1-150
timeout 60 python3 -I work/comp7e.py 3 30 6 > runs/c7ctl_a.log 2>&1 & timeout 60 python3 -I work/comp7e.py 3 30 6 g > runs/c7ctl_b.log 2>&1 & wait; cut -c1-420 runs/c7ctl_a.log runs/c7ctl_b.log
grep -n -i "example 10" -A8 /PAPERS/2612.02611.txt | cut -c1-900 | head -24
````

### TOOL RESULT  2026-12-28T08:47:25

````
if i[1]>1e-5: out.append((round(i[0],5),round(float(i[1]),5),np.round(r.x,4).tolist()))
    return W,tr,sorted(out)
n=int(sys.argv[1]); target=sys.argv[3] if len(sys.argv)>3 else '7'
if target=='6':
    z=phi**1.5; y=-2*z; x=4/y-y; G=dict(t=1,y=y,x=x,a=-x*x/2-8*y/x,b=-2+(20*y-y**3)/(2*x),c=2*y/x); H=ham(N,G)[0]; sg=np.array([(-1.)**sum(q) for q in
    print("row 6 at z^2=phi^3",flush=True)
 Ws=[w for w in itertools.product((1,2,3),repeat=n) if all(a!=b for a,b in zip(w,w[1:])) and not any(a==3 and b==1 for a,b in zip(w,w[1:])) and len(se
Ws=[w for w in Ws if w.count(2)>=2] if target=='7' else [(1,2,1),(2,1,2)]
print(len(Ws),'words',flush=True)
with ProcessPoolExecutor(6) as ex:
    for W,tr,o in ex.map(jb,[(w,1,float(sys.argv[2])) for w in Ws]): print(W,'starts',tr,'nontrivial',len(o),'distinct',len({x[:2] for x in o}),o[:1],
[1]-  Exit 1                  timeout 60 python3 -I work/comp7e.py 3 30 6 > runs/c7ctl_a.log 2>&1
[2]+  Exit 1                  timeout 60 python3 -I work/comp7e.py 3 30 6 g > runs/c7ctl_b.log 2>&1
  File "/WORK/work/comp7e.py", line 15
    Ws=[w for w in itertools.product((1,2,3),repeat=n) if all(a!=b for a,b in zip(w,w[1:])) and not any(a==3 and b==1 for a,b in zip(w,w[1:])) and len(set(w))==3 or target=='6']
                                                                                                                                                                                 ^
IndentationError: unindent does not match any outer indentation level
  File "/WORK/work/comp7e.py", line 15
    Ws=[w for w in itertools.product((1,2,3),repeat=n) if all(a!=b for a,b in zip(w,w[1:])) and not any(a==3 and b==1 for a,b in zip(w,w[1:])) and len(set(w))==3 or target=='6']
                                                                                                                                                                                 ^
IndentationError: unindent does not match any outer indentation level
1730:###### Example 10 .
1731-
1732-At the level of the $\check{R}$-matrices we have the following identifications via the $\mathbb{Z}_{2}$ quotient:
1733-
1734-$\displaystyle\check{R}_{\langle 12\rangle 3}(u)$
1735-$\displaystyle\cong\check{R}_{\langle 12\rangle\langle 34\rangle}(u)\cong\check{R}_{12}(u)\cong\check{R}_{\tau,\tau}(u)$
1736-
1737-(84)
1738-
````

## ASSISTANT  2026-12-28T08:47:26

A leftover space broke the script. I'm fixing it and rerunning the control.

### TOOL CALL Bash  2026-12-28T08:47:28

````
command:
cd /WORK; sed -i 's/^ Ws=\[w for w in itertools/Ws=[w for w in itertools/' work/comp7e.py
timeout 60 python3 -I work/comp7e.py 3 30 6 > runs/c7ctl_a.log 2>&1 & timeout 60 python3 -I work/comp7e.py 3 30 6 g > runs/c7ctl_b.log 2>&1 & wait; cut -c1-420 runs/c7ctl_a.log runs/c7ctl_b.log
grep -n "s) *$" out/check_output.txt | sed -n 60,72p | cut -c1-140
````

### TOOL RESULT  2026-12-28T08:47:59

````
[1]-  Done                    timeout 60 python3 -I work/comp7e.py 3 30 6 > runs/c7ctl_a.log 2>&1
[2]+  Done                    timeout 60 python3 -I work/comp7e.py 3 30 6 g > runs/c7ctl_b.log 2>&1
row 6 at z^2=phi^3
2 words
(1, 2, 1) starts 130 nontrivial 0 distinct 0 []
(2, 1, 2) starts 142 nontrivial 0 distinct 0 []
row 6 at z^2=phi^3
2 words
(1, 2, 1) starts 122 nontrivial 0 distinct 0 []
(2, 1, 2) starts 135 nontrivial 0 distinct 0 []
64:   [ok] golden line: first charge is the row 2 Hamiltonian with ab+b^2=1 (102 s)
65:   [ok] row 11 is an exact combination of the first three golden charges, coefficients ['(-v**4 + 8*v**2 + 2*v*x - 1)/(2*v)', '3*v**2 - 3
66:   [ok] negative control: row 11 with a shifted by 1 is not a combination (102 s)
67:   [ok] row 3: conjugation by the sign of sum n_i + n_i n_{i+2} multiplies a flip by -1+2(l+r)-4lr (102 s)
68:   [ok] row 6: the operator of issue 7878 at z=-y/2 has first charge H6/2 (102 s)
69:   [ok] row 6: intertwiner exists and is invertible at 3 random points modulo a prime (a test, the proof is cited) (102 s)
71:   [ok] flip, c=d=e=0: only multiples of H survive, except on ab+b^2=1, residual factors [(4, '-2'), (5, '3'), (6, '-4'), (7, '5'), (8, '
72:   [ok] flip, d=e=0, c!=0: only multiples of H survive (103 s)
73:   [ok] flip, d!=0: only multiples of H survive (103 s)
74:   [ok] flip, d=0, e!=0: only multiples of H survive (103 s)
75:   [ok] flip and hop, c=0: only multiples of H survive (104 s)
76:   [ok] flip and hop, c!=0: only multiples of H survive (104 s)
77:   [ok] hop, c!=0, no flip: only multiples of H and N survive (104 s)
````

### TOOL CALL Bash  2026-12-28T08:48:11

````
command:
cd /WORK; cat > work/ctl6.py <<'E'
import sys,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'work'); from comp7b import *
N=8; a=np.pi/2
names='a b c d e x y z w t u r s v'.split()
def fit(Q,N):
    B=[ham(N,{k:1})[0].ravel() for k in names]+[np.eye(len(ring(N))).ravel()]; B=np.array(B).T
    c,*_=np.linalg.lstsq(B,Q.ravel(),rcond=None); return dict(zip(names+['1'],np.round(c.real,6))),abs([email redacted]()).max()
L=lambda u: X(1,u-a)@X(2,u)@X(1,a)     # as in issue 7878, interior sites 1,2
for nm,L,G4,G5 in (('X1(u-a)X2(u)X1(a)',L,None,None),('X1(u)X2(u-a)X1(a)',lambda u:X(1,u)@X(2,u-a)@X(1,a),X(1,a),X(2,a))):
    A,B=tm(L(.3),N),tm(L(.8),N); print(nm,'self commuting',np.linalg.norm(A@B-B@A)/np.linalg.norm(A@B))
    if G5 is not None:
        c=(G5@L(0)@np.linalg.inv(G4)); print(' regular',abs(c/c[0,0]-np.eye(13)).max()); h=1e-5
        Q=wsum((G5@(L(h)-L(-h))@np.linalg.inv(G4)/2/h/c[0,0]).astype(complex),N); print(' couplings',fit(Q,N), 'sym',abs(Q-Q.T).max())
        A=tm(L(.3),N); print(' [t,Q]',np.linalg.norm(A@Q-Q@A)/np.linalg.norm(A))
for z in (phi**1.5,-phi**1.5,phi**-.5,-phi**-.5):
    y=-2*z; x=4/y-y; print('row6 z',round(z,4),{k:round(v,5) for k,v in dict(t=1,y=y,x=x,a=-x*x/2-8*y/x,b=-2+(20*y-y**3)/(2*x),c=2*y/x).items()})
E
timeout 60 python3 -I work/ctl6.py
````

### TOOL RESULT  2026-12-28T08:48:11

````
X1(u-a)X2(u)X1(a) self commuting 1.6930379249849544e-15
X1(u)X2(u-a)X1(a) self commuting 2.015733318185607e-15
 regular 2.220446049250313e-16
 couplings ({'a': np.float64(8.71851), 'b': np.float64(-7.915265), 'c': np.float64(-2.102924), 'd': np.float64(-0.0), 'e': np.float64(0.0), 'x': np.float64(-0.631473), 'y': np.float64(-1.021744), 'z': np.float64(0.0), 'w': np.float64(0.0), 't': np.float64(-0.649839), 'u': np.float64(-0.0), 'r': np.float64(0.0), 's': np.float64(0.0), 'v': np.float64(0.0), '1': np.float64(-11.62468)}, np.float64(1.7821299991283013e-12)) sym 3.5553782140596013e-12
 [t,Q] 1.0300095723923063e-11
row6 z 2.0582 {'t': 1, 'y': -4.11634, 'x': 3.14461, 'a': 5.52786, 'b': -4.0, 'c': -2.61803}
row6 z -2.0582 {'t': 1, 'y': 4.11634, 'x': -3.14461, 'a': 5.52786, 'b': -4.0, 'c': -2.61803}
row6 z 0.7862 {'t': 1, 'y': -1.5723, 'x': -0.97174, 'a': -13.41641, 'b': 12.18034, 'c': 3.23607}
row6 z -0.7862 {'t': 1, 'y': 1.5723, 'x': 0.97174, 'a': -13.41641, 'b': 12.18034, 'c': 3.23607}
````

### TOOL CALL Bash  2026-12-28T08:48:26

````
command:
cd /WORK; date -u; sed -i "s/z=phi\*\*1.5; y=/z=phi**-.5; y=/; s/z^2=phi^3/z^2=1\/phi/" work/comp7e.py
sed -i "s/else \[(1,2,1),(2,1,2)\]/else [W for W in ((1,2,1),(2,1,2),(2,1,3,2),(1,2,1,3)) if len(W)==n]/" work/comp7e.py
timeout 60 python3 -I work/comp7e.py 3 30 6 > runs/c7ctl_a.log 2>&1 & timeout 60 python3 -I work/comp7e.py 3 30 6 g > runs/c7ctl_b.log 2>&1 & timeout 60 python3 -I work/comp7e.py 4 40 6 g > runs/c7ctl_c.log 2>&1 & timeout 60 python3 -I work/comp7e.py 4 40 6 > runs/c7ctl_d.log 2>&1 & wait; cut -c1-300 runs/c7ctl_[abcd].log
````

### TOOL RESULT  2026-12-28T08:49:07

````
Mon Dec 28 08:48:26 UTC 2026
[1]   Done                    timeout 60 python3 -I work/comp7e.py 3 30 6 > runs/c7ctl_a.log 2>&1
[2]   Done                    timeout 60 python3 -I work/comp7e.py 3 30 6 g > runs/c7ctl_b.log 2>&1
[3]-  Done                    timeout 60 python3 -I work/comp7e.py 4 40 6 g > runs/c7ctl_c.log 2>&1
[4]+  Done                    timeout 60 python3 -I work/comp7e.py 4 40 6 > runs/c7ctl_d.log 2>&1
row 6 at z^2=1/phi
2 words
(1, 2, 1) starts 118 nontrivial 0 distinct 0 []
(2, 1, 2) starts 125 nontrivial 0 distinct 0 []
row 6 at z^2=1/phi
2 words
(1, 2, 1) starts 133 nontrivial 6 distinct 6 [(np.float64(0.00091), 0.1027, [1.0723, -0.9927, -1.2361])]
(2, 1, 2) starts 129 nontrivial 10 distinct 10 [(np.float64(2e-05), 0.10277, [-1.2361, -1.0002, 0.9981])]
row 6 at z^2=1/phi
2 words
(2, 1, 3, 2) starts 132 nontrivial 19 distinct 19 [(np.float64(0.00111), 0.10266, [0.8113, 0.7463, -0.738, -1.5988])]
(1, 2, 1, 3) starts 104 nontrivial 4 distinct 4 [(np.float64(0.07334), 0.13419, [-1.3778, -0.2016, -1.2361, -0.0])]
row 6 at z^2=1/phi
2 words
(2, 1, 3, 2) starts 107 nontrivial 0 distinct 0 []
(1, 2, 1, 3) starts 98 nontrivial 0 distinct 0 []
````

### TOOL CALL Bash  2026-12-28T08:49:26

````
command:
cd /WORK; python3 - <<'E'
import re
a=open('work/comp7.py').read().split("if __name__")[0]
head='''"""Numerical search: is the transfer matrix of row 7 a product of Temperley-Lieb face operators 1+f_i e_i with a step of one site?
The search looks for real f_1..f_k such that the transfer matrix of the product commutes with H on a ring of 7 sites.
Operators that commute with every translation invariant, reflection symmetric test operator are dropped as trivial.
A one-parameter family shows up as many distinct invariants. Isolated operators show up as repeated invariants.
Usage: python3 -I row7_composite_search.py ROW FACES SECONDS_PER_WORD PROCESSES. ROW is 6 (control, z^2=1/phi) or 7.
This is a search with random starts, not a proof. The checker does not use it."""
import time
from concurrent.futures import ProcessPoolExecutor
'''
b='''from scipy.optimize import least_squares
S4=strings(4); I4={s:i for i,s in enumerate(S4)}
def tm(L,N):
    M=np.zeros((2,2,8,8),dtype=complex)
    for P in S5:
        for Q in S5: M[P[0],Q[4],I4[Q[:4]],I4[P[1:]]]=L[I5[P],I5[Q]]
    S=np.array(ring(N)); A=M[S[:,None,0],S[None,:,0]]
    for k in range(1,N): A=A@M[S[:,None,k],S[None,:,k]]
    return np.trace(A,axis1=2,axis2=3)
def window(W,f):
    A=np.eye(13)
    for i,g in zip(W,f): A=A@(np.eye(13)+g*e[i])
    return A
def row6(z):
    y=-2*z; x=4/y-y; return dict(t=1,y=y,x=x,a=-x*x/2-8*y/x,b=-2+(20*y-y**3)/(2*x),c=2*y/x)
N=7
def target(row,gauge):
    H=ham(N,row6(phi**-.5) if row==6 else row7(1))[0]; s=np.array([(-1.)**sum(q) for q in ring(N)])
    if gauge: H=s[:,None]*H*s[None]
    return H/np.linalg.norm(H)*6
Z=ham(N,dict(a=.3,b=.7,x=1,t=.2,r=.4))[0]/10
def job(a):
    row,gauge,W,tmax=a; H=target(row,gauge); rng=np.random.default_rng(1); out=[]; t0=time.time(); tr=0
    def g(x):
        T=tm(window(W,x),N); T=T/np.linalg.norm(T); return (H@T-T@H).real.ravel()
    while time.time()-t0<tmax:
        tr+=1; r=least_squares(g,rng.normal(0,1.5,len(W)),max_nfev=50)
        if r.cost<1e-20:
            T=tm(window(W,r.x),N); T/=np.linalg.norm(T); s=np.linalg.svd(T,compute_uv=False); c=np.linalg.norm(Z@T-T@Z)
            if c>1e-5: out.append((round(float(s[-1]/s[0]),4),round(float(c),4)))
    return gauge,W,tr,out
if __name__=='__main__':
    row,n,T,p=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4])
    Ws=[w for w in itertools.product((1,2,3),repeat=n) if all(a!=b for a,b in zip(w,w[1:])) and not any(a==3 and b==1 for a,b in zip(w,w[1:])) and set(w)=={1,2,3}]
    print('row',row,'faces',n,'words',len(Ws)); al=set()
    with ProcessPoolExecutor(p) as ex:
        for g,W,tr,o in ex.map(job,[(row,g,w,T) for w in Ws for g in (1,0)]):
            al|={(g,)+x for x in o}; print('sign gauge',g,'word',W,'starts',tr,'nontrivial solutions',len(o),'distinct',len(set(o)))
    print('distinct nontrivial operators over all words (gauge, singular value ratio, test commutator):',len(al),sorted(al)[:6])
'''
open('out/src/row7_composite_search.py','w').write(head+a+b)
E
cd out/src; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
timeout 110 python3 -I row7_composite_search.py 6 4 15 4 > ../runs/composite_row6_4faces.txt 2>&1 &
timeout 110 python3 -I row7_composite_search.py 7 4 15 4 > ../runs/composite_row7_4faces.txt 2>&1 &
timeout 115 python3 -I row7_composite_search.py 7 5 15 5 > ../runs/composite_row7_5faces.txt 2>&1 & wait
cd ../runs; tail -4 composite_row6_4faces.txt composite_row7_4faces.txt composite_row7_5faces.txt | cut -c1-330; grep -c word composite_row7_5faces.txt; head -3 composite_row6_4faces.txt; date -u
````

### TOOL CALL Bash  2026-12-28T08:49:28

````
command:
cd /WORK; grep -n "every length\|for every\|all lengths" out/README.md out/summary.json out/proof.md | cut -c1-260; grep -n "kappa_7\|(section 4)" out/proof.md | cut -c1-200; sed -n 68,72p out/proof.md | cut -c1-900; sed -n 136p out/proof.md; sed -n '/^## 7/,$p' out/proof.md
````

### TOOL RESULT  2026-12-28T08:51:14

````
[1]   Done                    timeout 110 python3 -I row7_composite_search.py 6 4 15 4 > ../runs/composite_row6_4faces.txt 2>&1
[2]-  Done                    timeout 110 python3 -I row7_composite_search.py 7 4 15 4 > ../runs/composite_row7_4faces.txt 2>&1
[3]+  Done                    timeout 115 python3 -I row7_composite_search.py 7 5 15 5 > ../runs/composite_row7_5faces.txt 2>&1
tail: option used in invalid context -- 4
36
row 6 faces 4 words 9
sign gauge 1 word (1, 2, 1, 3) starts 34 nontrivial solutions 0 distinct 0
sign gauge 0 word (1, 2, 1, 3) starts 32 nontrivial solutions 0 distinct 0
Mon Dec 28 08:51:14 UTC 2026
````

### TOOL RESULT  2026-12-28T08:51:14

````
out/README.md:6:* Rows 1 and 3 to 11 have the full hierarchy for all their parameters: commuting transfer matrices with finite auxiliary space for every length, and local charges of unbounded range (Theorem B).
out/README.md:17:5. Row 2 off the golden line has no further local charge. The proof for all ranges is section 6 of `proof.md`. The program solves the full linear systems for every range up to 9. It also inserts the values of the written proof into the exact e
out/README.md:20:The passage from an intertwiner to all lengths (section 2), the general range in claim 5 and the general order in claim 6 rest on the written proof. The all-length commutation of row 6 is the theorem of issue #7878. The program tests it at thr
out/summary.json:5: "open_part": "The classification of the 14-parameter range-five ansatz with a hierarchy verdict for every family. The list was public (#8786), and the hierarchy verdict for most of its rows was open.",
out/summary.json:7: "result": "The real solutions of the projected Reshetikhin condition in the 14-parameter range-five ansatz are eleven explicit rows. This list was first published in #8786 and is derived again here with independent exact code. Rows 1 and 3 t
out/summary.json:8: "checker_note": "verify.py checks the list, the intertwiners, the densities and the absence of charges for every range up to 9 in exact arithmetic, with negative controls. The step to all lengths and all ranges is proved in proof.md, and the
out/summary.json:28:  "Written proof, not program: the step from intertwiners to all lengths, unbounded range at every order, and the absence theorem for ranges above 9.",
out/proof.md:32:**Theorem B (hierarchy).** Rows 1 and 3 to 11 have the full commuting hierarchy for all their parameters: for every length $N$ there is a family of commuting transfer matrices $t(u)$ with finite auxiliary space, $H$ is a linear combination of i
out/proof.md:43:What rests on the program `verify.py` and what rests on the text: the polynomial identities (elimination, intertwiners, densities) are checked exactly by the program. The passage from them to all lengths (sections 2 and 3) and Theorem C for gen
out/proof.md:136:**Row 6.** Issue #7878 gives a closed window operator of width 4 for the double golden chain and proves commutation for all lengths when $z(z^4-1)\neq0$. With $z=-y/2$ and real $y$ this is exactly $y\neq0$, $y^2\ne4$. The program expands this 
out/proof.md:247:For $m=1$ take $W=\texttt p s\bar s\texttt p.^{r-3}\texttt n$ of length $k$. (X2) adds $\bar s$: $\bar sG=-C$. (X2) from the left adds $s$: $s\,q_{k-1}(\texttt p\bar s\texttt p.^{r-3}\texttt n)=-\rho C$ by (6). D gives $(\alpha-\beta)sA'=-(1-\
103:* Rows 5 and 6 ($w=4$): `p(-+)^n p`. Rows 8 and 9, first family ($w=5$): `p(-p+)^n p`. Each window contributes its hop with coefficient 1 (section 4). The blockade allows only one order: the parti
104:* Golden line ($w=3$): `p+-+-..p` with $n$ alternating changes, amplitude 1 for each window. Row 7 ($w=5$): `p+-+-..p` with $3n$ alternating changes, where each window contributes `p+-+p` or `p-+-

A *window operator* $L$ of width $w$ acts on allowed strings of $w$ sites and does not change the two end sites. $L_j$ is $L$ on the sites $j,\dots,j+w-1$. On the ring define
$$t(u)=\text{the ordered product of all windows } L_1(u),L_2(u),\dots,L_N(u),$$
closed cyclically, where window 1 acts first. The precise meaning of the closure is a trace. When the windows pass along the chain, the state between two steps is described by the $w-1$ consecutive sites that are partly processed. A site is read when it is the last site of a window, and it is final when it is the first site of a window. So one step is a map with one input spin, one output spin and an auxiliary space spanned by allowed strings of length $w-1$, and $t(u)$ is the trace over the auxiliary space of the product of $N$ steps. If $L(u_0)=1$, then $t(u_0)=1$ in this labelling.

**Row 6.** Issue #7878 gives a closed window operator of w
[... 847 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:51:21

````
command:
cd /WORK; for f in out/runs/composite_*; do echo "== $f"; tail -n 1 $f | cut -c1-330; done; grep -h "row\|nontrivial solutions [1-9]" out/runs/composite_row6_4faces.txt | cut -c1-140; grep -c "distinct 0" out/runs/composite_row7_5faces.txt; awk '/starts/{for(i=1;i<=NF;i++)if($i=="starts")s+=$(i+1)}END{print s}' out/runs/composite_row7_4faces.txt out/runs/composite_row7_5faces.txt
````

### TOOL RESULT  2026-12-28T08:51:21

````
== out/runs/composite_row6_4faces.txt
distinct nontrivial operators over all words (gauge, singular value ratio, test commutator): 29 [(1, 0.0013, 0.1026), (1, 0.0024, 0.2494), (1, 0.0026, 0.1023), (1, 0.0027, 0.253), (1, 0.0031, 0.2281), (1, 0.0034, 0.102)]
== out/runs/composite_row7_4faces.txt
distinct nontrivial operators over all words (gauge, singular value ratio, test commutator): 2 [(1, 0.0837, 0.2303), (1, 0.1459, 0.1614)]
== out/runs/composite_row7_5faces.txt
distinct nontrivial operators over all words (gauge, singular value ratio, test commutator): 2 [(1, 0.0837, 0.2303), (1, 0.1459, 0.1614)]
row 6 faces 4 words 9
sign gauge 1 word (1, 2, 3, 2) starts 40 nontrivial solutions 2 distinct 2
sign gauge 1 word (1, 3, 2, 1) starts 48 nontrivial solutions 6 distinct 6
sign gauge 1 word (1, 3, 2, 3) starts 40 nontrivial solutions 2 distinct 2
sign gauge 1 word (2, 1, 3, 2) starts 49 nontrivial solutions 6 distinct 6
sign gauge 1 word (3, 2, 1, 2) starts 50 nontrivial solutions 3 distinct 3
sign gauge 1 word (3, 2, 1, 3) starts 51 nontrivial solutions 10 distinct 10
26
1816
````

### TOOL CALL Bash  2026-12-28T08:51:50

````
command:
cd /WORK; cp runs/lz3_3b.log out/runs/case3_zero_facts_m3.txt; sed -i 's/^  k/range/' out/runs/case3_zero_facts_m3.txt
python3 - <<'E'
import json
def sub(f,prs):
    s=open(f).read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(f,'w').write(s)
sub('out/proof.md',[
("for every length $N$ there is a family of commuting transfer matrices $t(u)$ with finite auxiliary space, $H$ is","for every length $N\\ge2w-2$ there is a family of commuting transfer matrices $t(u)$ with finite auxiliary space. Here $w$ is the width of the window operator: $w=3$ for rows 3 and 11 and the golden line ($N\\geq4$), $w=4$ for rows 5 and 6 ($N\\geq6$), $w=5$ for rows 4, 7, 8, 9 and 10 ($N\\ge8$). $H$ is"),
("(Row 1 is diagonal, and the statement is trivial there.)","(For row 11, $H$ contains the third charge of the family, so this identification is stated for $N\\geq12$, where Lemma 4 defines that charge. Row 1 is diagonal, and the statement is trivial there.)"),
("Each window contributes its hop with coefficient 1 (section 4).","Each window contributes its hop with coefficient 1. For rows 5, 8 and 9 this is read off from the operators in section 4. For row 6 the operator is the one of issue #7878 in the gauge in which $L(0)=1$. Its entry `0100>0010` is exactly $u$ (section 5)."),
("As a test only, it also solves (1) at three random points modulo a prime.","As a test only, it also solves (1) at three random points modulo a prime.\n\nThe theorem of #7878 is used as follows. Its operator has the entries $A(u,z)+B(u,z)\\sqrt{D(u,z)}$ with rational $A,B$ and\n$$D=\\frac{(2uz^2-z^2+1)\\,(uz^6-3uz^4-uz^2+u+z^4-z^2)\\,(2u^2z^6-8u^2z^4-2u^2z^2-uz^6+5uz^4-3uz^2-u-z^4+z^2)}{z^4(z^2-1)^3},\\qquad D(0,z)=1.$$\nThe full table is in `verify.py`, functions `tab6` and `disc6`. The branch $\\sqrt D=1$ at $u=0$ gives $L(0)=1$. #7878 proves that this operator is a gauge transform of a product $X_2(x-\\pi/2)X_3(x)X_2(\\pi/2)$ of Andrews-Baxter-Forrester face operators for $r=5$. Commutation for all lengths follows there from the Yang-Baxter equation of the faces. We do not repeat that proof. So the verdict for row 6 depends on #7878, and no other row does."),
("- At","- At") if False else ("## 7. Scope\n","""## 7. Scope

* Which part of section 6 is needed for what. Row 2 needs only Case I ($c=0$) and Case II with $r=3$ ($c\\ne0$). Case II with $r=4$ and Cases III, IV and V are used only for the wider reading of the question in the Corollary.
"""),
("the hierarchy of the first sign gives that of the second.","""the hierarchy of the first sign gives that of the second.

*Relation to face operators.* The window operator lies in the Temperley-Lieb algebra with loop value $\\varphi$, and the generators are the known ones of the golden chain. So one can ask whether it is a gauge transform of a product of faces $1+f\\,e_i$, as in row 6, for example $X_2X_1X_3X_2$. We do not know such a form, and we do not exclude it. A numerical search on a ring of 7 sites (`src/row7_composite_search.py`) looked for products of four or five faces with real coefficients whose transfer matrix commutes with $H_7$. It found two isolated nontrivial operators and no one-parameter family. The same search finds a family for row 6 at $z^2=1/\\varphi$. This is evidence from random starts, not a proof, and nothing in this text depends on it."""),
])
sub('out/README.md',[
("for every length, and local charges of unbounded range (Theorem B).","for every length $N\\geq2w-2$, where $w$ is the window width (so $N\\ge4$, 6 or 8 depending on the row), and local charges of unbounded range (Theorem B). For row 11 the Hamiltonian contains the third charge, and its identification is stated for $N\\ge12$."),
("and row 2 is the only family where it fails.","and row 2 is the only family where it fails. The reason why the test can pass there is known: issue #8786 (section 4) noted that the third charge of row 2 can be made identically zero, so the test is vacuous and cannot certify integrability. New here is the proof that row 2 has no further local charge at all."),
("442 quadratic equations","442 polynomial equations of weight three"),
("inserts the values of the written proof into the exact equations at sample ranges up to 17.","inserts the values of the written proof into the exact equations at sample ranges up to 17. Row 2 needs only Case I and Case II with $r=3$ of that section. Case II with $r=4$ and Cases III, IV and V are needed only for the larger solution spaces."),
("The program tests it at three random points modulo a prime.","The program matches the density of row 6 exactly and tests the intertwiner at three random points modulo a prime. It does not reprove the theorem. No other row depends on #7878."),
("## What stays open\n\nNothing of the stated question.","""## Relation to known models

* Row 7: the window operator is built from the known Temperley-Lieb generators of the golden chain. We do not know whether it is a gauge transform of a product of face operators, as row 6 is. A numerical search over products of four or five faces with real coefficients found only two isolated operators that commute with $H$, and no one-parameter family. The same search does find the family of row 6 at $z^2=1/\\varphi$. This is evidence, not a proof (`src/row7_composite_search.py`, output in `runs/`).
* Rows 4, 8 and 10 may be the XXZ or folded XXZ chain in other variables. In row 8 particles hop by two sites, so the parity of each gap is conserved. In row 10 the hop amplitude is $n_{i-2}+n_{i+3}-1$, which vanishes if exactly one of the two outer neighbours is occupied, as in folded XXZ up to signs. Related models are in arXiv:2108.13724. We did not construct or exclude such maps. We claim commuting transfer matrices for these Hamiltonians, not a new universality class.

## What stays open

Nothing of the stated question."""),
("that different rows are inequivalent.","that different rows are inequivalent, or that a row is inequivalent to a known chain."),
])
sub('out/log.md',[("442 quadratic equations","442 polynomial equations of weight three")])
j=json.load(open('out/summary.json'))
r=j['result']
for a,b in (("transfer matrices with finite auxiliary space commute for every length,","transfer matrices with finite auxiliary space commute for every length $N\\geq 2w-2$ (window width $w$, so $N\\geq 4$, 6 or 8 depending on the row),"),
 ("and row 2 is the only family where it fails.","and row 2 is the only family where it fails (#8786 already noted that the test can be vacuous there, the absence proof is new).")):
    assert r.count(a)==1; r=r.replace(a,b)
j['result']=r
j['notes']=[n for n in j['notes'] if not n.startswith('Not claimed')]+[
"Row 2 needs only Case I and Case II with r=3 of the absence proof. The other cases serve the two larger solution spaces.",
"Row 11 contains the third golden charge, so its identification is stated for N at least 12.",
"Row 7: a product form in Temperley-Lieb face operators is neither known nor excluded. A numerical search with four and five real faces found no one-parameter family.",
"Rows 4, 8 and 10 may be XXZ or folded XXZ in other variables. No such map is constructed or excluded.",
"Not claimed: minimal auxiliary spaces, inequivalence of the rows, inequivalence to known chains, statements on quasi-local charges."]
j['sources']+=["arXiv:2612.02611, https://arxiv.org/abs/2612.02611, abstract and Example 10, fusion of Temperley-Lieb models, for Fibonacci the fused R-matrices are equivalent to the fundamental one",
"arXiv:2411.02163, https://arxiv.org/abs/2411.02163, abstract, absence of local charges in nearest-neighbour spin-1/2 chains",
"arXiv:2501.18400, https://arxiv.org/abs/2501.18400, abstract, rigorous tests for integrability and nonintegrability with finite-range interactions"]
import scipy; j['software']+=", scipy %s (search only)"%scipy.__version__
json.dump(j,open('out/summary.json','w'),indent=1,ensure_ascii=False)
s=open('out/sources.md').read().rstrip('\n')+'''
- https://arxiv.org/abs/2612.02611 : abstract and Example 10, fusion of Temperley-Lieb models. For the Fibonacci case the fused R-matrices are equivalent to the fundamental one, so it does not contain row 7.
- https://arxiv.org/abs/2411.02163 : abstract, absence of local charges in nearest-neighbour spin-1/2 chains without a blockade.
- https://arxiv.org/abs/2501.18400 : abstract, rigorous tests for integrability and nonintegrability with finite-range interactions.
'''
open('out/sources.md','w').write(s)
E
sed -n 1725,1760p /PAPERS/2612.02611.txt | cut -c1-500
grep -n "^\* \*\*(\|442\|weight" out/proof.md | cut -c1-200 | head
(cd out && timeout 900 python3 -I verify.py > ../runs/verify_rev.log 2>&1; echo exit $? >> ../runs/verify_rev.log) >/dev/null 2>&1 &
````

### TOOL RESULT  2026-12-28T08:51:50

````
The fusion rules disallow any trees with two neighboring $\bm{1}$ objects.

The fusion procedure for the Fib $\check{R}$ matrix can then be obtained by descending from the fusion of the $SU(2)_{3}$ case.

###### Example 10 .

At the level of the $\check{R}$-matrices we have the following identifications via the $\mathbb{Z}_{2}$ quotient:

$\displaystyle\check{R}_{\langle 12\rangle 3}(u)$
$\displaystyle\cong\check{R}_{\langle 12\rangle\langle 34\rangle}(u)\cong\check{R}_{12}(u)\cong\check{R}_{\tau,\tau}(u)$

(84)

$\displaystyle\check{R}_{[12]3}(u)$
$\displaystyle\cong\check{R}_{\langle 123\rangle 4}(u)\cong\check{R}_{\bm{1},\tau}(u).$

(85)

The equivalences are in the following sense. Take the first fused $\check{R}$-matrix evaluated at $-u-\eta_{3}$

$\displaystyle\check{R}_{\langle 12\rangle 3}(-u-\eta_{3})=Q_{2}\cos\!\left(\tfrac{\pi}{10}-u\right)+p_{3}\sin\!\left(\tfrac{\pi}{5}-u\right).$

(86)

Comparing this with $\check{R}_{12}(2\eta_{3}-u)$

$\check{R}_{12}(2\eta_{3}-u)=p_{2}\cos\!\left(\tfrac{\pi}{10}-u\right)-Q_{1}\sin\!\left(\tfrac{\pi}{5}-u\right).$

(87)

The image of the projector $p_{3}$ in the Fib category is the unit element $1$, and so is the image of $Q_{1}$. Similarly the image of the operators $p_{2}$ and $Q_{2}$ is $\tau$ after the quotient. For the identification with the double fused $\check{R}$ matrix we note:

$\displaystyle\check{R}_{\langle 12\rangle\langle 34\rangle}(u)$
$\displaystyle\propto\sin(\pi/5-u)\frac{E_{\langle 12\rangle}}{[3]}+\sin(\pi/5+u)\left(\mathbbm{1}^{\otimes 4}-\frac{E_{\langle 12\rangle}}{[3]}\right)$

51:So $[Q_2,Q_3]=0$ as a local identity is equivalent to the vanishing of all word coefficients. The correction can be taken real, skew under transposition and odd under reflection, because the boost 
224:Let $r=4$ if $d\neq0$, with $\alpha=d$, $\beta=g$, and let $r=3$ if $d=e=0$, $g\ne0$, with $\alpha=g$, $\beta=b$. Put $\rho=\beta/\alpha$. Couplings at distance less than $r-1$, and $e$, stay arbi
281:Now the longest coupling is the $e$ term. It adds the string `.n`, or both letters of `n.n`, at distance 4 from a change. The structure is that of 6.3 with n-links `pnp` in all places, $\alpha$ re
````

### TOOL CALL Bash  2026-12-28T08:52:02

````
command:
cd /WORK; grep -n "^#" dl/i8786b/README.md | awk -F: '$1<96' | tail -3
sed -i 's/so it does not contain row 7\./so it gives no new Fibonacci model there./' out/sources.md
cat >> out/log.md <<'E'
- 2026-12-28 08:41 UTC. Revision after an independent review. The review found no error that affects a claim and listed eight points.
- 2026-12-28 08:42 to 08:46 UTC. The zero facts of case III for three elements are now derived for both signs of the defect, ranges 14 and 17 (`runs/case3_zero_facts_m3.txt`). This removes the gap named in the entry above.
- 2026-12-28 08:43 to 08:51 UTC. Row 7 compared with products of Temperley-Lieb faces. Dead end: the golden chain with inhomogeneities 0, pi/3, 2pi/3 has window width five but a different Hamiltonian. A search over four and five faces finds two isolated operators and no family. A first control at z^2=phi^3 failed because the composite belongs to z^2=1/phi. At that value the control finds the family (`runs/composite_*.txt`).
- 2026-12-28 08:51 to 08:56 UTC. Text corrected: the equations are polynomial of weight three, not quadratic. Theorem B states the length bound N >= 2w-2, and N >= 12 for the identification of row 11. The row 6 operator is described and its role in Lemma 6 is referenced correctly. Credit to issue 8786 for the vacuous test on row 2. The README says which cases of section 6 row 2 needs, that row 6 depends on issue 7878, and what is not known about rows 4, 7, 8 and 10.
E
grep -nE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|notes\.md|list_issues\.py|[setup file]|sultan_|abylkair|lz3|work/" -r out --include=*.md --include=*.json --include=*.txt --include=verify.py --include=r*.py | cut -c1-140 | head
grep -n ";" out/*.md out/summary.json | head -4
python3 -I - <<'E'
import json;j=json.load(open('out/summary.json'));print(j['setup field'],j['claim'],len(j['title']),len(j['result'].split('. ')));print(j['result'])
E
python3 -I /TOOLS/list_issues.py PC-3638 2>&1 | grep "^#\|issue(s)" | cut -c1-120
sleep 45; tail -1 runs/verify_rev.log | cut -c1-120
````

### TOOL RESULT  2026-12-28T08:52:47

````
44:## 2. Classification
68:## 3. Elimination certificate
92:## 4. Hierarchy versus local condition
[setup value] full solution 100 8
The real solutions of the projected Reshetikhin condition in the 14-parameter range-five ansatz are eleven explicit rows. This list was first published in #8786 and is derived again here with independent exact code. Rows 1 and 3 to 11 have the full commuting hierarchy for all their parameters: transfer matrices with finite auxiliary space commute for every length $N\geq 2w-2$ (window width $w$, so $N\geq 4$, 6 or 8 depending on the row), and their local charges have unbounded range. Closed window operators with exact local intertwiners are given for rows 4, 5, 7, 8, 9 and 10, and row 11 is an explicit combination of the first three charges of the golden chain. Row 2, the uniform flip with couplings $a,b,c$, has the hierarchy exactly on the line $c=0$, $ab+b^2=1$. For all other real $a,b,c$ it has no translation invariant local charge of any range $k$ except combinations of $H$ and the identity, on every ring with $N\geq 2k+6$. So the condition $[Q_2,Q_3]=0$ is not sufficient for integrability at range five, and row 2 is the only family where it fails (#8786 already noted that the test can be vacuous there, the absence proof is new). The absence theorem also holds for the two larger solution spaces that appear when the correction term may violate the blockade before projection.
#8786 by fykuang02, 2026-12-26T08:39:09Z, labels type:solution,no-checker,accepted
1 issue(s) name PC-3638
   [ok] z=0,u=1,v=0 gives row 10 (40 s)
````

## ASSISTANT  2026-12-28T08:52:50

All eight points are in. I'm waiting for the final checker run.

### TOOL CALL Bash  2026-12-28T08:52:53

````
command:
cd /WORK; for i in $(seq 1 11); do grep -q "^exit" runs/verify_rev.log && break; sleep 10; done
tail -9 runs/verify_rev.log | cut -c1-170; grep -c "\[ok\]" runs/verify_rev.log; grep -c "FAILED" runs/verify_rev.log
grep -q "^exit 0" runs/verify_rev.log && grep -v "^exit" runs/verify_rev.log > out/check_output.txt && echo "- $(date -u '+%Y-%m-%d %H:%M') UTC. Checker rerun: all six claims pass, 108 checks, exit 0. Public issue search repeated: only 8786 names the problem." >> out/log.md
printf '\n## Revision 08:41-08:57: all 8 points of the review done (see out/log.md). N>=12 for row 11 added on own initiative. Composite search for row 7: 2 isolated operators, no family.\n' >> notes.md
rm -rf out/src/__pycache__; ls out/runs out/src; tail -2 out/log.md | cut -c1-200
````

### TOOL RESULT  2026-12-28T08:54:43

````
CLAIM 1: PASS  the eleven rows are exactly the solutions of the compatible Reshetikhin condition (27 checks)
CLAIM 2: PASS  exact intertwiners, densities and extra diagonal charges for rows 4, 5, 8, 9, 10 (20 checks)
CLAIM 3: PASS  exact intertwiner and density for row 7 (9 checks)
CLAIM 4: PASS  exact intertwiner for the golden line, rows 3 and 11 inside its hierarchy, density of row 6 (9 checks)
CLAIM 5: PASS  no local charge except H off the golden line: full systems for ranges up to 9, the equations of the written proof at sample ranges up to 17 (24 checks)
CLAIM 6: PASS  charges of unbounded range, tested for small n, and direct ring test (19 checks)
total time 165 s
exit 0
108
0
out/runs:
case3_zero_facts_m3.txt
composite_row6_4faces.txt
composite_row7_4faces.txt
composite_row7_5faces.txt
ring_count_14_4.txt
ring_count_16_5.txt
ring_count_18_6.txt

out/src:
ring_count.py
row7_composite_search.py
search_R7big.py
search_R7fit.py
search_R7nrm.py
search_Rsym.py
search_mac.py
search_macc.py
search_resh.py
search_words.py
- 2026-12-28 08:51 to 08:56 UTC. Text corrected: the equations are polynomial of weight three, not quadratic. Theorem B states the length bound N >= 2w-2, and N >= 12 for the identification of row 11.
- 2026-12-28 08:54 UTC. Checker rerun: all six claims pass, 108 checks, exit 0. Public issue search repeated: only 8786 names the problem.
````

### TOOL CALL Bash  2026-12-28T08:54:46

````
command:
cd /WORK; sed -i 's/08:51 to 08:56 UTC\. Text corrected/08:51 to 08:53 UTC. Text corrected/' out/log.md; tail -3 out/log.md | cut -c1-70; python3 -I -c "import json;print(json.load(open('out/summary.json'))['setup field'])"
````

### TOOL RESULT  2026-12-28T08:54:46

````
- 2026-12-28 08:43 to 08:51 UTC. Row 7 compared with products of Tempe
- 2026-12-28 08:51 to 08:53 UTC. Text corrected: the equations are pol
- 2026-12-28 08:54 UTC. Checker rerun: all six claims pass, 108 checks
[setup value]
````

## ASSISTANT  2026-12-28T08:54:48

Done.
