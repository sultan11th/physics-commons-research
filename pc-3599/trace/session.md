# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-3599. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-26T06:21:37 to 2026-12-26T06:55:12.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-26T06:21:38

[Instruction text removed. It starts the work on PC-3599 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-26T06:21:40

````
command:
cd /WORK; date -u; ls -la . input out 2>&1 | head -40; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-3599 | head -40

description:
List folder and public issues
````

### TOOL RESULT  2026-12-26T06:21:41

````
Sat Dec 26 06:21:40 UTC 2026
.:
total 112
drwxrwxr-x   7 user user  4096 Dec 26 06:21 .
drwxrwxr-x 608 user user 32768 Dec 26 06:21 ..
-rw-rw-r--   1 user user  6848 Dec 25 22:53 notes_statement.md
drwxrwxr-x   2 user user  4096 Dec 25 22:51 dl
drwxrwxr-x   2 user user  4096 Dec 25 19:31 input
drwxrwxr-x   2 user user  4096 Dec 26 02:25 out
-rw-rw-r--   1 user user  6738 Dec 25 22:53 notes_plan.md
-rw-rw-r--   1 user user  7315 Dec 26 02:25 notes_literature.md
drwxrwxr-x   3 user user  4096 Dec 25 22:51 probe
drwxrwxr-x   2 user user  4096 Dec 25 22:51 runs

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 25 19:31 .
drwxrwxr-x 7 user user 4096 Dec 26 06:21 ..
-rw-rw-r-- 1 user user    2 Dec 26 06:21 accepted_results.json
-rw-rw-r-- 1 user user 2371 Dec 26 06:21 problem.json
-rw-rw-r-- 1 user user  101 Dec 26 06:21 related_index.md
-rw-rw-r-- 1 user user    2 Dec 26 06:21 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 26 02:25 .
drwxrwxr-x 7 user user 4096 Dec 26 06:21 ..
-rw-rw-r-- 1 user user 1645 Dec 26 02:25 log.md
-rw-rw-r-- 1 user user 2305 Dec 26 02:25 sources.md
   90  1235  6738 notes_plan.md
   88  1236  6848 notes_statement.md
   82  1225  7315 notes_literature.md
  260  3696 20901 total
0 issue(s) name PC-3599
````

### TOOL CALL Bash  2026-12-26T06:21:41

````
command:
cd /WORK; cut -c1-1500 notes_plan.md | head -150

description:
Read the plan
````

### TOOL RESULT  2026-12-26T06:21:41

````
[setup line removed]

## Main target

Theorem to prove. Let K be the level-n chiral hierarchy matrix with parent m odd, m >= 3, and even p_1..p_{n-1} >= 2 (formula in
notes_statement.md). Then there are l^1..l^n in Z^n with nonnegative entries, all in one class modulo K Z^n, all with the same positive charge
e t^T K^{-1} l, with spins that differ by integers, such that for infinitely many electron numbers the n antisymmetrized one-hole
functions Psi_i(z, eta) satisfy no nontrivial relation sum_{i,k} c_{ik} d_eta^k Psi_i = 0 (k restricted to nonzero derivatives).
This covers independence modulo derivative descendants and modulo displacements, because Psi_i is a polynomial in eta.

Scope part. For m = 1 and n >= 2 the filling is above 1, so every lowest-Landau-level correlator vanishes at large N. The original
chiral construction starts at t_1 = 3, 5, ... and excludes this case. The answer should state both cases.

Second target, for strength: the smallest charge at which n such vectors exist. At the minimal charge e/q the count fails already for
K = [[3,2],[2,5]] (nu = 4/11). There the first charge that works is 3e/11.

## What counts as settled

- A complete proof of the theorem for all n, all odd m >= 3 and all even p_j >= 2.
- Or one such K for which every candidate family is dependent or vanishes. The probe gives no hint of this.
- A proof only for n = 2, or only for the Jain series, is partial and does not count.

## Routes

Route 1 (preferred): leading powers of eta plus a leading monomial in z.
1. Lattice part. If t.mu = 0 then l + K mu has the same class and charge, and the spin changes by the integer l.mu + mu^T K mu / 2 (the
   diagonal of K is odd, so mu^T K mu is even). Take l^i = l + i K (e_1 - e_2) with l large. ROUTINE.
2. Particle numbers. The state with l^i has group sizes N - i(e_1 - e_2), with the same total and the same flux. ROUTINE.
3. The top power of eta in Psi_i is the hole-free state Psi0 of those sizes. A relation is homogeneous in total degree, so if the
   hole-free degrees differ, one term alone carries the highest eta power. Then its coefficient must vanish. ROUTINE once 4 holds.
   The degrees differ when l_1 - l_2 is large: the shift is mu^T K mu / 2 + mu.l - sum mu_a K_aa / 2 - mu.off, quadratic in i.
4. Nonvanishing after antisymmetrization. Remove the electron with the largest exponent, repeatedly. The coefficient of the
   lexicographically largest monomial is a signed sum over orders of removal. OPEN, this is the hard step.
   4a. The sum splits into blocks. Most blocks are determinants det[(lam_i + 1)_{a_j}] with distinct lam_i and distinct a_j. These are
       nonzero because Gamma(x + y) is a strictly totally positive kernel. The theorem is known, but it must be cited from an opened source or
       proved (Cauchy-Binet from the moment integral). The block structure itself needs a proof. Some blocks are nested.
   4b. The tail. The last few electrons in a hole-free state can have exponent below the derivative order. With a hole at the origin
       and l_a >= a - 1 the tail problem disappears. Either choose N so that the tail is harmless, or use the highest nonzero eta power
       and show that its deficit is bounded in terms of K, then space the l^i further apart. OPEN but with two plausible ideas.

Route 2: replace 4 by a pairing in the Bargmann space (d/dz is the adjoint of z). Nonvanishing means that the Jastrow product is not
orthogonal to prod z_i^{a_i - 1} Phi for some antisymmetric Phi. Finding Phi for general K is OPEN.

Route 3: induction on the level through clustering of the last group. The comparison of vanishing orders has ties because the fluid is
homogeneous. OPEN in two places. Use it only for special families.

## Probe

Scripts are in `probe/`, logs in `runs/`. These are computations, not proofs.
- Exact expansion modulo a prime at N = 2 to 5: hole-free states are nonzero in all 12 cases with m = 3. They vanish in the 3 cases with m
[... 2737 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T06:21:41

````
command:
cd /WORK; cut -c1-1500 notes_statement.md | head -150; echo ======; cut -c1-1200 notes_literature.md | head -80

description:
Read the brief and prior work
````

### TOOL RESULT  2026-12-26T06:21:42

````
# Brief for PC-3599

## Exact question (from `input/problem.json`)

"Does every such hierarchy state admit n distinct CFT hole insertions in one sector at the same positive quasihole charge, with conformal
spins differing by integers? At a fixed bulk hole position, require distinct quasihole generators with linearly independent, nonsingular
electronic lowest-Landau-level correlators for arbitrarily large allowed particle numbers. Count independent generators modulo
displacements or derivative descendants of an already counted generator. Determine whether such generators exist or give a hierarchy
counterexample."

Setting in the entry: planar chiral Haldane-Halperin hierarchy at level n, K positive definite, t = (1,...,1), symmetric basis. Charge e t^T K^{-1} l,
primary spin l^T K^{-1} l / 2, sectors l ~ l + K mu with mu integer. Verification is by an expert, so a full written proof is needed.

## Model and formulas

- K (1601.01697, eq. 22, with all sigma_j = +1): S_a = sum_{j<a} (p_j - 2), K_aa = m + S_a, K_ab = m + S_a - 1 for a < b. m odd, p_j even, p_j >= 2.
- In the hierarchical basis the diagonal is (m, sigma_1 p_1, sigma_2 p_2, ...). So positive definite forces all sigma_j = +1. (My derivation.)
- Electron operators V_a = d^{a-1} exp(i Q_a.phi), K = Q Q^T. All derivatives stand to the left (eqs. 64, 65).
- One-hole function, Gaussian dropped: Psi_{l,N}(z, eta) = A prod_a d_a^{a-1} [ prod_{i<j} (z_i - z_j)^{K_{g_i g_j}} prod_i (z_i - eta)^{l_{g_i}} ],
  where g_i is the group of electron i, N_a the group sizes, A the antisymmetrizer. Nonsingular when all l_a >= 0.
- Homogeneity used here: (K N)_a + l_a = N_phi + K_aa + (a - 1) + off_a with bounded off_a.
- Going from l to l + K mu with t.mu = 0 replaces N by N - mu and keeps N_phi and the total number.
- Hole-free degree D0(N) = N^T K N / 2 - sum_a N_a (K_aa / 2 + a - 1).
- D0(N - mu) - D0(N) = mu^T K mu / 2 + mu.l - sum mu_a K_aa / 2 - mu.off. Checked against `runs/core.log`.

## Reduction (proved on paper, rewrite with care)

Suppose sum c_{jk} d_eta^k Psi_j = 0, homogeneous in total degree. If the hole-free state Psi0_j is nonzero, Psi_j has eta-degree d_j = l^j.N^j
with coefficient +-Psi0_j. The total degree is D0_j + d_j, so for each j only one k appears, and d_j - k_j + D0_j is constant. Different D0_j give
different eta powers d_j - k_j. The largest one has the coefficient c_j (nonzero factor) Psi0_j, so c_j = 0. Repeat.
Displacements exp(a d_eta) are finite sums of derivatives here. So only two things are needed: Psi0_j nonzero and D0_j distinct.

## The hard lemma: Psi0_N is nonzero for m >= 3

Exponent of an outermost electron in group a: E_a(N) = (K N)_a - K_aa - (a - 1) (+ l_a with the hole at the origin). For E = max_a E_a:

    [z^E] Psi_N = sum over a with E_a = E of (-1)^{N_1+...+N_{a-1}} (E+1)(E+2)...(E+a-1) Psi_{N - e_a}(other electrons)

Iterate. Cross factors have even powers, so they give no signs.
- n = 2 by hand. x = E_1 - E_2 drops by 1 when group 1 loses an electron and rises by p - 1 when group 2 does. At x = 0 both orders give the same
  monomial and the same remaining state. The sum is +-[(E+1) - (E - K_12 + 1)] = +-K_12 = +-(m - 1). Nonzero exactly when m > 1.
- General n. Blocks between states of width 1 are mostly all r! orders of r distinct labels, so they give det[(lam_i+1)_{a_j}].
  (x+1)_{a-1} = Gamma(x+a)/Gamma(x+1), so total positivity of Gamma(x+y) gives a nonzero value.
- Nested blocks exist. Example: K(3 | 6,4), labels 1,1,1,1,1,2,3, exponents 84,82,79,76,73,70,68, 8 paths. All were nonzero.
- Tail. A single electron left in group a > 1 is killed by its derivative, so the hole-free walk fails at the last step. Use an exact core,
  a good family of N, or a hole at the origin with l_a >= a - 1 (no failure in 549 cases).
- Idea to finish the tail: Psi_j is nonzero by the hole-at-origin walk. Take its highest nonzero eta power. Show that the deficit from d_j
  is bounded by a constant C(K). Then space the l^j so that all degrees differ
[... 10038 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T06:28:45

````
command:
cd /WORK; cat input/problem.json | cut -c1-2600; cat out/log.md; cat out/sources.md; P="python3 -I /TOOLS/read_paper.py"; $P 1601.01697 --lines 600-626; $P 1601.01697 --lines 1545-1600;  $P 1601.01697 --lines 1630-1656

description:
Read problem statement and source passages
````

### TOOL RESULT  2026-12-26T06:28:45

````
{
 "id": "PC-003599",
 "no": 3599,
 "title": "Existence of n equal-charge quasihole operators differing by integer conformal spin at hierarchy level n",
 "summary": "Do hierarchical quantum Hall states always allow as many distinct equal-charge hole excitations as levels, with spins differing by whole numbers?",
 "statement": "Consider the planar chiral Haldane–Halperin hierarchy construction at level n, with positive-definite hierarchy matrix K and charge vector t=(1,…,1) in the symmetric basis. The n fundamental quasihole vertices correspond to the unit vectors in the integer charge lattice. For a vertex labeled by ℓ, the electric charge is e tᵀK⁻¹ℓ and the primary's conformal spin is ℓᵀK⁻¹ℓ/2. The topological sector identifies ℓ and ℓ+K m for integer m. Does every such hierarchy state admit n distinct CFT hole insertions in one sector at the same positive quasihole charge, with conformal spins differing by integers? At a fixed bulk hole position, require distinct quasihole generators with linearly independent, nonsingular electronic lowest-Landau-level correlators for arbitrarily large allowed particle numbers. Count independent generators modulo displacements or derivative descendants of an already counted generator. Determine whether such generators exist or give a hierarchy counterexample.",
 "field": "mathematical_physics",
 "sub": "quantum-many-body-systems",
 "also": [
  "condensed_matter"
 ],
 "tags": [
  "quantum Hall hierarchy",
  "K-matrix",
  "quasihole operators",
  "conformal spin",
  "entanglement spectrum"
 ],
 "type": "conjecture",
 "status": "open",
 "recently_solved": false,
 "year": 2016,
 "evidence": "E1",
 "tier": "open_problem",
 "checked": "2026-12-01",
 "sources": [
  {
   "title": "Quantum Hall Physics - hierarchies and CFT techniques",
   "venue": "Rev. Mod. Phys. 89, 025005 (2017)",
   "year": 2017,
   "url": "https://arxiv.org/abs/1601.01697",
   "role": "posed"
  }
 ],
 "verification": "expert",
 "difficulty": 2,
 "importance": 1,
 "entry_point": "Check level-two hierarchy states outside the Jain series, listing equal-charge lattice vectors in one sector and testing their electron wavefunctions for singularities.",
 "importance_why": "It would clarify how many independent quasihole excitations conformal field theory provides for general hierarchical quantum Hall states."
}
- Fri Dec 25 22:49:37 UTC 2026 read the entry and the source review (1601.01697, section V.1.2). Reduced independence over derivatives in the hole position to nonvanishing of hole-free antisymmetrized states. Started numerical probe.
- Fri Dec 25 22:52:54 UTC 2026 first run failed because one Python lacked sympy. Switched to the system Python.
- Fri Dec 25 22:52:54 UTC 2026 exact small cases: hole-free states nonzero for m = 3, zero for m = 1. Derivative rank full in 5 of 5 cases.
- Fri Dec 25 22:52:54 UTC 2026 dead end: the plain leading-monomial walk fails on the last electron of hole-free states. Fixed with an exact core of 3 to 6 electrons.
- Fri Dec 25 22:52:54 UTC 2026 hole at the origin: 549 random cases up to n = 6, no vanishing and no cancelled weight.
- Fri Dec 25 22:52:54 UTC 2026 block test: 1782 of 1784 blocks with distinct labels equal a determinant. 83 blocks repeat a label and need a separate argument.
- Fri Dec 25 22:52:54 UTC 2026 four web searches found no proof and no counterexample. Preparation finished with a decision to attempt.
- Sat Dec 26 02:25:03 UTC 2026 prior-work search. Fourteen web searches (physics, mathematics, unpublished pages) and parts of sixteen papers. No proof and no counterexample found. No public issue on this problem.
- Sat Dec 26 02:25:03 UTC 2026 closest method found: arXiv:0712.3848, section III, uses the same largest-exponent walk, breaks ties by convention and does not check for cancellation.
- Sat Dec 26 02:25:03 UTC 2026 caution noted: arXiv:1708.00763 says hole operators are generically not independent for nonabelian hierarchy states. This is a different class of states.
# Sources
[... 11603 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T06:28:46

````
command:
python3 -c "
import sys;print(sys.version)
for m in ('numpy','sympy','mpmath','scipy'):
  try: print(m,__import__(m).__version__)
  except Exception as e: print(m,e)"; P="python3 -I /TOOLS/read_paper.py"; $P 0712.3848 --lines 66-90;  $P 0712.3848 --lines 436-445; $P 1708.00763 --lines 506-516

description:
Check Python versions and read cited passages
````

### TOOL RESULT  2026-12-26T06:28:47

````
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0]
numpy 2.3.4
sympy 1.14.0
mpmath 1.4.1
scipy 1.16.3
   66: is now believed to describe the observed gapped state at $\nu=5/2$ [ 8 ] .
   67: Recently it was shown that the composite fermion wave functions in the Jain sequence $\nu=n/(2kn+1)$ [ 9 , 10 ] ,
   68: $k,n=1,2,\ldots$ can be constructed from correlators in a CFT with $n$ bosonic fields [ 11 ] .
   69: 
   70: The Laughlin state at $\nu_{1}=1/t_{1}$, $t_{1}=3,5,\ldots$ has quasihole and quasielectron excitations with fractional
   71: charge $e^{*}=\pm e/t_{1}$. According to the original hierarchy scheme [ 12 , 13 , 14 ] , these
   72: quasiparticles may condense and form new fractional QH states at filling factors $\nu_{2}=1/(t_{1}\pm 1/t_{2})$, $t_{2}=2,4,6,\ldots$
   73: in much the same way as the electrons condense
   74: to form the Laughlin states.
   75: In the case of quasihole condensation we must also include the $t_{1}=1$ parent state corresponding to a filled Landau level. The quasiparticles in these
   76: new QH states may then condense forming new states—a procedure that can be repeated ad infinitum, producing a unique
   77: QH state at each rational filling factor $\nu=p/q\leq 1$, where $q$ is odd. Such a hierarchy state is characterized by the set
   78: $\{t_{1},\alpha_{2}t_{2},\alpha_{3}t_{3},\dots\alpha_{n}t_{n}\}$,
   79: where the level of the hierarchy $n=1,2,\ldots$ is the number of condensates, $\alpha_{i}=\pm 1$ depending on whether condensate $i$
   80: consists of quasiholes or quasielectrons.
   81: Note that $t_{1}$ is odd, whereas $t_{i}=2,4,\ldots$, $i\geq 2$, are even.
   82: 
   83: In section II , we present candidate wave functions for all hierarchy states that are obtained by successive condensation of quasielectrons, as
   84: opposed to quasiholes, i.e. for the states with $\alpha_{i}=-1$: $\{t_{1},-t_{2},\ldots,-t_{n}\}$.
   85: The wave functions are obtained using conformal field theory: a state at level $n$ is a correlation function in a theory with $n$ bosonic fields.
   86: If $\alpha_{i}t_{i}=-2$ for $i=2,\ldots,n$, we get the Jain sequence $\nu_{n}=n/((t_{1}-1)n+1)=n/(2kn+1),k=1,2,\ldots$, and the construction here reduces to the one presented in Ref. 11
   87: where it was shown that these wave functions are identical to Jain’s composite fermion wave functions. The $t_{i}$’s determine the
   88: densities of the $n$ condensates that build up the state—the composite fermion state at level $n$ is the one where all but the first of these condensates
   89: have maximal density; when $t_{i}$ increases the density decreases. The wave functions presented here are thus obtained by a very natural generalization of the construction
   90: that gives the well-established ground state wave functions for the Jain fractions. Indeed, for general $\{t_{i}\}$, the wave functions may alternatively be interpreted in terms of fractional quantum Hall states of composite fermions.
  436: ( 22 ), the initial values $\Delta_{\alpha}^{(0)}$, and ( 26 ), we determine the sequence of $\{\kappa_{1},\Delta_{\alpha}\}$’s at higher levels of the hierarchy. These give
  437: the largest $\kappa_{\alpha}$’s, i.e. the $k_{i}$’s giving the state. It turns out that independent of the initial value, the sequence of $\{\Delta_{\alpha}\}$’s is periodic, except for possible edge effects that we ignore,
  438: and that it contains the configuration $\{\Delta_{\alpha}\}=\{0,0,\dots 0,-1\}$ 2 2
  439: 2
  440: 
  441: Working out a few examples, this is fairly evident, and we have not bothered to construct a formal proof. ;
  442: we will take this, rather than ( 24 ), as the initial configuration when determining the sequence. In addition we set the initial largest $\kappa_{\alpha}$, which is $\kappa_{1}$, to zero.
  443: 
  444: At the second level, $n=2$, we find the results in Table 1 . For clarity we have included $\kappa_{2}=\kappa_{1}-\Delta_{2}$ explicitly.
  445: The last 
[... 889 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T06:30:37

````
command:
cd /WORK; mkdir -p out/src out/runs
cat > notes.md <<'E'
# Notes PC-3599 (session start 06:21 UTC Dec 26)
Route found (full proof on paper). Key points:
- K=(m-1)J+M, E_a=(m-1)|N|+F_a, F_a=N_a+sum_{2<=b<=a} q_b T_b+const, T_b=sum_{c>=b}N_c, q_b=p_{b-1}-2.
- Uniform state: all E_a equal. Period R (K R = c t): R_n=1, R_a=R_{a+1}+q_{a+1}T_{a+1}, c=R_1+(m-1)|R|.
- Walk lemma: from uniform to uniform, all lexmax words have content R, signed sum = +- product of nested
  determinants, each = integral of Vandermonde * B-splines, nonzero. Only uses deg f_a = a-1 and m>=2.
- Family: N^j=(M-j)e1+j e2+sR, j=0..J-1, M=J p_1, V0_a=Y+K_aa+a-1, Y=(m+J)M, l^j=V0-K((M-j)e1+j e2).
- Extraction of the outer s|R| electrons reduces relation to s=0, there prefix for j* beats all smaller j, coefficient (m-1)^j*.
- sl2: P=sum d_i is injective^k on weight w if k<=2w -> all orders k<=kappa_j=sum N_a(l_a-a+1) independent.
- Primary-level relations excluded for all orders. m=1: vanish (nu>1).
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for the equal-charge quasihole theorem (chiral hierarchy, m odd >= 3, p_j even >= 2).
Exact integer and modular arithmetic only. Run: python3 -I verify.py"""
import sys, itertools, random, time
from fractions import Fraction as Fr
import numpy as np

P = 2**31 - 1            # prime, products of residues fit in int64
T0 = time.time()

# ---------- model ----------
def kmat(m, p):
    n = len(p) + 1
    S = [sum(x - 2 for x in p[:a]) for a in range(n)]
    return [[m + S[a] if a == b else m - 1 + S[min(a, b)] for b in range(n)] for a in range(n)]

def mv(K, v): return [sum(x * y for x, y in zip(r, v)) for r in K]
def dot(u, v): return sum(x * y for x, y in zip(u, v))

def solve(K, b):
    n = len(K); A = [[Fr(x) for x in K[i]] + [Fr(b[i])] for i in range(n)]
    for i in range(n):
        q = next(r for r in range(i, n) if A[r][i] != 0); A[i], A[q] = A[q], A[i]
        A[i] = [x / A[i][i] for x in A[i]]
        for r in range(n):
            if r != i and A[r][i] != 0: A[r] = [x - A[r][i] * y for x, y in zip(A[r], A[i])]
    return [A[i][n] for i in range(n)]

def det(M):
    A = [[Fr(x) for x in r] for r in M]; n = len(A); d = Fr(1)
    for i in range(n):
        q = next((r for r in range(i, n) if A[r][i] != 0), None)
        if q is None: return Fr(0)
        if q != i: A[i], A[q] = A[q], A[i]; d = -d
        d *= A[i][i]
        for r in range(i + 1, n):
            f = A[r][i] / A[i][i]
            A[r] = [x - f * y for x, y in zip(A[r], A[i])]
    return d

def period(m, p):
    n = len(p) + 1; R = [0] * n; R[-1] = 1
    for a in range(n - 2, -1, -1): R[a] = R[a + 1] + (p[a] - 2) * sum(R[a + 1:])
    return R, R[0] + (m - 1) * sum(R)

def family(m, p, J, Y=None):
    """vectors l^j and base sizes N^j, j = 0..J-1"""
    K = kmat(m, p); n = len(K); M = J * p[0]
    if Y is None: Y = (m + J) * M
    V0 = [Y + K[a][a] + a for a in range(n)]
    N = [[M - j, j] + [0] * (n - 2) for j in range(J)]
    return K, M, Y, V0, N, [[v - x for v, x in zip(V0, mv(K, Nj))] for Nj in N]

def rising(x, k):
    r = 1
    for i in range(1, k + 1): r *= x + i
    return r

# ---------- leading-monomial walk, by brute force over states ----------
def walk(K, N, l, steps, weight=rising, supply=True):
    """Largest exponent sequence of length `steps` and its signed coefficients.
    Returns (exponents, {remaining sizes: coefficient})."""
    n = len(K); cur = {tuple(N): 1}; seq = []
    for _ in range(steps):
        best = None; new = {}
        for S, c in cur.items():
            KS = mv(K, S)
            for a in range(n):
                if supply and S[a] == 0: continue
                E = KS[a] + l[a] - K[a][a] - a
                if best is None or E > best: best, new = E, {}
                if E == best:
                    S2 = S[:a] + (S[a] - 1,) + S[a + 1:]
                    new[S2] = new.get(S2, 0) + (-1) ** (sum(S[:a]) % 2) * c * weight(E, a)
        seq.append(best); cur = new
    return seq, cur

# ---------- the same coefficient from the nested determinant formula ----------
def nested(m, p, Etop):
    n = len(p) + 1; R, c = period(m, p); q = [0] + [x - 2 for x in p]
    layers = []; a = 0
    while a < n:
        b = a + 1
        while b < n and q[b] == 0: b += 1
        layers.append(list(range(a, b))); a = b
    # value sequence (largest exponent word) of the groups >= start of a layer, in the frame of that layer
    def values(k):
        L = layers[k]; own = [R[L[0]] - i for i in range(R[L[0]])]      # integers R..1, final value 0
        if k + 1 == len(layers): return own, []
        o2, r2 = values(k + 1)
        inner = sorted([v for v in o2 for _ in layers[k + 1]] + r2, reverse=True)
        cnt = len(inner); Q = q[layers[k + 1][0]]
        return own, [v + Q * (cnt - i - 0) for i, v in enumerate(inner)]
    own, rest = values(0)
    seq = sorted([v for v in own for _ in layers[0]] + rest, reverse=True)
    tot = len(seq); shift = Etop - (m - 1) * tot - seq[0]
    pts = [(m - 1) * (tot - i) + v + shift for i, v in enumerate(seq)]
    f = {b: [Fr(rising(x, b)) for x in pts] for b in range(n)}
    prod = Fr(1); dets = []
    for k, L in enumerate(layers):
        own, rest = values(k); pos = 0; g = {b: [] for g_ in [0] for b in f if b > L[-1]}
        for v in own:
            r = rest.count(v); assert r <= 1
            I = range(pos, pos + len(L) + r); pos += len(L) + r
            if r:
                for b in g: g[b].append(det([[f[a][i] for i in I] for a in L + [b]]))
            else:
                dets.append(det([[f[a][i] for i in I] for a in L])); prod *= dets[-1]
        assert k + 1 == len(layers) or set(rest) <= set(own)
        f = g
    return pts, prod, dets

# ---------- exact evaluation of the correlators modulo P (independent of the walk) ----------
def psi_series(K, N, l, Z, order, deriv=True):
    """Z: array (samples, electrons). Returns array (samples, order+1): Taylor coefficients in eta at 0
    of the antisymmetrized one-hole function. Sum over all assignments of electrons to groups."""
    n = len(K); ns, ne = Z.shape; out = np.zeros((ns, order + 1), dtype=np.int64)
    lab0 = [a for a in range(n) for _ in range(N[a])]
    for lab in sorted(set(itertools.permutations(lab0))) if ne <= 6 else distinct(lab0):
        inv = sum(1 for i in range(ne) for j in range(i + 1, ne) if lab[i] > lab[j])
        dv = [i for i in range(ne) if lab[i] > 0 and deriv]
        shape = [lab[i] + 1 for i in dv]
        T = np.zeros([ns, order + 1] + shape, dtype=np.int64); T[(slice(None), 0) + (0,) * len(dv)] = 1
        ax = {i: 2 + t for t, i in enumerate(dv)}
        def times(T, base, terms, e):
            """multiply by (base + sum sign * nilpotent(axis))^e"""
            for _ in range(e):
                U = T * base.reshape([ns] + [1] * (T.ndim - 1)) % P
                for axis, sg in terms:
                    s1 = [slice(None)] * T.ndim; s2 = [slice(None)] * T.ndim
                    s1[axis] = slice(1, None); s2[axis] = slice(None, -1)
                    U[tuple(s1)] = (U[tuple(s1)] + sg * T[tuple(s2)]) % P
                T = U
            return T
        for i in range(ne):
            T = times(T, Z[:, i], ([(ax[i], 1)] if i in ax else []) + ([(1, -1)] if order else []), l[lab[i]])
            for j in range(i + 1, ne):
                d = (Z[:, i] - Z[:, j]) % P
                te = ([(ax[i], 1)] if i in ax else []) + ([(ax[j], -1)] if j in ax else [])
                T = times(T, d, te, K[lab[i]][lab[j]])
        fac = 1
        for i in dv: fac *= rising(0, lab[i])
        V = T[(slice(None), slice(None)) + tuple(s - 1 for s in shape)]
        out = (out + (-1) ** inv * fac * V) % P
    return out

def distinct(lab):
    """distinct arrangements of a multiset"""
    if not lab: yield (); return
    for a in sorted(set(lab)):
        r = list(lab); r.remove(a)
        for t in distinct(r): yield (a,) + t

def rank_mod(A):
    A = np.array(A, dtype=np.int64) % P; r = 0
    for c in range(A.shape[1]):
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0: continue
        i = r + nz[0]; A[[r, i]] = A[[i, r]]
        A[r] = A[r] * pow(int(A[r, c]), P - 2, P) % P
        for k in range(r + 1, A.shape[0]):
            if A[k, c]: A[k] = (A[k] - A[k, c] * A[r]) % P
        r += 1
        if r == A.shape[0]: break
    return r

def points(ns, ne, seed):
    rng = random.Random(seed)
    return np.array([[rng.randrange(1, P) for _ in range(ne)] for _ in range(ns)], dtype=np.int64)

def total_degree(K, N, l):
    n = len(K); q = dot(N, mv(K, N)) - sum(N[a] * (K[a][a] + 2 * a) for a in range(n))
    assert q % 2 == 0; return q // 2 + dot(l, N)

def kappa(N, l): return sum(N[a] * (l[a] - a) for a in range(len(N)))

FAILS = []
def report(k, ok, msg):
    print(f"CLAIM {k}: {'PASS' if ok else 'FAIL'}  {msg}  [{time.time()-T0:.0f}s]", flush=True)
    if not ok: FAILS.append(k)

PLIST = [(m,) + p for m in (3, 5, 7) for r in (1, 2, 3, 4) for p in itertools.product((2, 4, 6), repeat=r)]

# ---------- CLAIM 1: lattice data ----------
def claim1():
    ok = True; cnt = 0
    for m, *p in PLIST:
        n = len(p) + 1
        for J in (n, n + 2):
            K, M, Y, V0, N, l = family(m, p, J); R, c = period(m, p)
            ok &= all(det([r[:k] for r in K[:k]]) > 0 for k in range(1, n + 1))
            ok &= mv(K, R) == [c] * n and min(R) >= 1
            ch = [Fr(dot(R, x), c) for x in l]
            sp = [dot(x, solve(K, x)) / 2 for x in l]
            ok &= len(set(ch)) == 1 and ch[0] > 0 and ch[0] == sum(solve(K, l[0]))
            ok &= all((s - sp[0]).denominator == 1 for s in sp)
            ok &= len({tuple(x) for x in l}) == J and all(l[j][a] >= J * M + a or a == 0 and l[j][0] >= J * M for j in range(J) for a in range(n))
            ok &= all(x.denominator == 1 for j in range(J) for x in solve(K, [u - v for u, v in zip(l[j], l[0])]))
            qq = p[0] - 2; T = [total_degree(K, N[j], l[j]) for j in range(J)]
            for s in (0, 1, 3):
                Ns = [[x + s * y for x, y in zip(N[j], R)] for j in range(J)]
                Ts = [total_degree(K, Ns[j], l[j]) for j in range(J)]
                ok &= all(Ts[j] - Ts[0] == j * M - j * j - qq * j * (j - 1) // 2 for j in range(J))
                ok &= all(0 <= t - Ts[0] <= (J - 1) * M for t in Ts)
                ok &= all(2 * Ts[j] - sum(Ns[j]) * (Y + s * c) == kappa(Ns[j], l[j]) for j in range(J))
                ok &= all(mv(K, Ns[j])[a] + l[j][a] - K[a][a] - a == Y + s * c for j in range(J) for a in range(n))
            cnt += 1
    report(1, ok, f"lattice data, equal charge, one class, integer spin differences, equal flux: {cnt} families, n = 2..5")

# ---------- CLAIM 2: the walk lemma ----------
def claim2():
    ok = True; cnt = 0; big = 0; bl = 0
    cases = [x for x in PLIST if sum(period(x[0], x[1:])[0]) <= 400] + [(3, 2, 2, 2, 2, 2), (3, 4, 2, 2, 4, 2), (3, 2, 2, 4, 2, 2, 4)]
    for m, *p in cases:
        K = kmat(m, p); n = len(K); R, c = period(m, p)
        Y = random.Random(cnt).randrange(0, 50)
        l = [Y + K[a][a] + a for a in range(n)]                  # start at sizes R, end at sizes 0 with all E_a = Y
        seq, cur = walk(K, R, l, sum(R), supply=False)
        ok &= list(cur) == [(0,) * n]                            # unique content R
        pts, prod, dets = nested(m, p, Y + c)
        ok &= pts == seq and prod != 0 and abs(cur.get((0,) * n, 0)) == abs(prod)
        cnt += 1; big = max(big, sum(R)); bl += len(dets)
    # negative controls: m = 1 and missing derivatives must give zero
    z1 = z2 = True
    for p in ([2], [4], [2, 2], [4, 2]):
        K = kmat(1, p); R, c = period(1, p); l = [5 + K[a][a] + a for a in range(len(K))]
        z1 &= all(v == 0 for v in walk(K, R, l, sum(R), supply=False)[1].values())
        K = kmat(3, p); R, c = period(3, p); l = [5 + K[a][a] + a for a in range(len(K))]
        z2 &= all(v == 0 for v in walk(K, R, l, sum(R), weight=lambda E, a: 1, supply=False)[1].values())
    print(f"  negative controls: m = 1 gives zero: {z1}, derivatives removed gives zero: {z2}")
    report(2, ok and z1 and z2, f"walk coefficient = +-product of {bl} nonzero nested determinants in {cnt} cases, longest word {big}")

# ---------- CLAIM 3: triangularity at the base sizes ----------
def claim3():
    ok = True; cnt = 0
    for m, *p in PLIST:
        n = len(p) + 1; J = n + 1; K, M, Y, V0, N, l = family(m, p, J); d = p[0] - 1
        for js in range(1, J):
            L = js + (js - 1) * d + 1; Mr = M - L
            seq, cur = walk(K, N[js], l[js], L)
            ok &= list(cur) == [(Mr,) + (0,) * (n - 1)] and abs(cur[(Mr,) + (0,) * (n - 1)]) == (m - 1) ** js
            ok &= Mr >= 1 and l[js][0] * Mr >= (J - 1) * M
            ok &= all(walk(K, N[j], l[j], L)[0] < seq for j in range(js))
            cnt += 1
    report(3, ok, f"leading prefix of generator j beats all smaller j, coefficient +-(m-1)^j: {cnt} cases")

# ---------- CLAIM 4: independence of the full correlators, exact ranks ----------
def claim4():
    ok = True; txt = []
    # (m, p, J, s, M, Y, order). M and Y may be smaller than in the theorem: this tests the statement, not the proof.
    for m, p, J, s, order in [(3, [2], 2, 0, 6), (3, [2], 2, 1, 5), (3, [4], 2, 0, 2), (5, [2], 2, 0, 4), (3, [2], 3, 0, 1)]:
        K, M, Y, V0, N, l = family(m, p, J); R, c = period(m, p)
        Ns = [[x + s * y for x, y in zip(N[j], R)] for j in range(J)]
        ne = sum(Ns[0]); ns = J * (order + 1) + 4
        Z = points(ns, ne, 7)
        rows = np.concatenate([psi_series(K, Ns[j], l[j], Z, order).T for j in range(J)])
        r = rank_mod(rows); ok &= r == J * (order + 1) and order <= min(kappa(Ns[j], l[j]) for j in range(J))
        txt.append(f"m={m} p={p} J={J} N={ne}: rank {r}/{J*(order+1)}")
        # negative control: a repeated generator must lower the rank
        ok &= rank_mod(np.concatenate([rows, rows[:1]])) == r
    # negative control: one electron only. The generators are then derivatives of one another.
    K = kmat(3, [2]); V = [12, 13]; l1 = [v - k for v, k in zip(V, [3, 2])]; l2 = [v - k for v, k in zip(V, [2, 3])]
    Z = points(12, 1, 3)
    A = np.concatenate([psi_series(K, [1, 0], l1, Z, 3).T, psi_series(K, [0, 1], l2, Z, 3).T])
    r1 = rank_mod(A); ok &= r1 < 8
    print("  " + "\n  ".join(txt)); print(f"  negative control, one electron: rank {r1} of 8")
    report(4, ok, "exact ranks of the full correlators and their hole derivatives")

# ---------- CLAIM 5: all derivative orders up to kappa ----------
def claim5():
    ok = True; txt = []
    for m, p, sizes, Y in [(3, [2], [[3, 0], [2, 1]], 11), (3, [4], [[3, 0], [2, 1]], 11), (3, [2, 2], [[2, 1, 0], [2, 0, 1]], 12)]:
        K = kmat(m, p); n = len(K); V0 = [Y + K[a][a] + a for a in range(n)]
        l = [[v - x for v, x in zip(V0, mv(K, S))] for S in sizes]
        order = max(dot(l[j], sizes[j]) for j in range(2)); Z = points(2 * order + 12, 3, 5)
        F = [psi_series(K, sizes[j], l[j], Z, order).T for j in range(2)]
        T = [total_degree(K, sizes[j], l[j]) for j in range(2)]; kp = [kappa(sizes[j], l[j]) for j in range(2)]
        nz = [max(k for k in range(order + 1) if F[j][k].any()) for j in range(2)]
        ok &= all(nz[j] >= kp[j] and all(F[j][k].any() for k in range(kp[j] + 1)) for j in range(2))
        A = np.concatenate([F[j][:kp[j] + 1] for j in range(2)]); r = rank_mod(A); ok &= r == len(A)
        txt.append(f"m={m} p={p} sizes={sizes}: orders up to {kp}, rank {r}/{len(A)}, highest nonzero order {nz}")
    print("  " + "\n  ".join(txt))
    report(5, ok, "every order up to kappa_j is nonzero and independent (three electrons)")

# ---------- CLAIM 6: m = 1 ----------
def claim6():
    ok = True
    for r in (1, 2, 3, 4):
        for p in itertools.product((2, 4, 6), repeat=r):
            R, c = period(1, p); ok &= sum(R) > c                 # filling |R|/c > 1
            R, c = period(3, p); ok &= sum(R) < c
    K = kmat(1, [2]); Z = points(5, 5, 9); l = [1, 1]
    # sizes (2,3) and (3,2): largest exponent below N_e - 1 = 4, so the correlator is zero
    for N in ([2, 3], [3, 2]):
        E = [mv(K, N)[a] + l[a] - K[a][a] - a for a in range(2)]
        ok &= max(E) < 4 and not psi_series(K, N, l, Z, 1).any()
    ok &= psi_series(kmat(3, [2]), [3, 2], l, Z, 1).any()          # control: m = 3 is not zero
    # smallest charge e/11 of K = [[3,2],[2,5]]: only one nonnegative vector
    R, c = period(3, [4]); ok &= (R, c) == ([3, 1], 11) and [x for x in itertools.product(range(3), repeat=2) if dot(R, x) == 1] == [(0, 1)]
    report(6, ok, "m = 1 has filling above 1 and its correlators vanish, and charge e/11 at nu = 4/11 carries one generator only")

if __name__ == "__main__":
    for f in (claim1, claim2, claim3, claim4, claim5, claim6): f()
    print("ALL CLAIMS PASS" if not FAILS else f"FAILED: {FAILS}")
    sys.exit(1 if FAILS else 0)
E
cd out; time OMP_NUM_THREADS=1 timeout 1500 python3 -I verify.py 2>&1 | tail -40

description:
Write notes and checker, run it

timeout:
600000
````

### TOOL RESULT  2026-12-26T06:30:40

````
CLAIM 1: PASS  lattice data, equal charge, one class, integer spin differences, equal flux: 720 families, n = 2..5  [1s]
  negative controls: m = 1 gives zero: True, derivatives removed gives zero: True
CLAIM 2: PASS  walk coefficient = +-product of 20908 nonzero nested determinants in 330 cases, longest word 373  [2s]
CLAIM 3: PASS  leading prefix of generator j beats all smaller j, coefficient +-(m-1)^j: 1638 cases  [2s]
  m=3 p=[2] J=2 N=4: rank 14/14
  m=3 p=[2] J=2 N=6: rank 12/12
  m=3 p=[4] J=2 N=8: rank 6/6
  m=5 p=[2] J=2 N=4: rank 10/10
  m=3 p=[2] J=3 N=6: rank 6/6
  negative control, one electron: rank 4 of 8
CLAIM 4: PASS  exact ranks of the full correlators and their hole derivatives  [3s]
  m=3 p=[2] sizes=[[3, 0], [2, 1]]: orders up to [15, 19], rank 36/36, highest nonzero order [15, 20]
  m=3 p=[4] sizes=[[3, 0], [2, 1]]: orders up to [15, 19], rank 36/36, highest nonzero order [15, 20]
  m=3 p=[2, 2] sizes=[[2, 1, 0], [2, 0, 1]]: orders up to [22, 22], rank 46/46, highest nonzero order [23, 24]
CLAIM 5: PASS  every order up to kappa_j is nonzero and independent (three electrons)  [3s]
CLAIM 6: PASS  m = 1 has filling above 1 and its correlators vanish, and charge e/11 at nu = 4/11 carries one generator only  [3s]
ALL CLAIMS PASS

real	0m2.662s
user	0m2.637s
sys	0m0.026s
````

### TOOL CALL Bash  2026-12-26T06:30:53

````
command:
cd /WORK/out; date -u; python3 -I /TOOLS/list_issues.py PC-3599 | head; 
python3 - <<'E'
s=open('verify.py').read()
s=s.replace("(3, [2], 3, 0, 1)]:","(3, [2], 3, 0, 1), (3, [2, 2], 3, 1, 0)]:")
open('verify.py','w').write(s)
E
time OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt; tail -22 check_output.txt
P="python3 -I /TOOLS/read_paper.py"; $P 0712.3848 --lines 325-372 | cut -c1-600; $P 0712.3848 --grep homogene | head -20 | cut -c1-400

description:
Add level-3 test, rerun checker, check issues and source

timeout:
600000
````

### TOOL CALL WebSearch  2026-12-26T06:30:54

````
query:
proof hierarchy quantum Hall level n "n distinct hole operators" same charge conformal spin integer, linearly independent quasihole wave functions K-matrix nonvanishing antisymmetrization

mode:
extended
````

### TOOL CALL WebSearch  2026-12-26T06:30:55

````
query:
Zenodo OR github.io 2026 chiral Haldane-Halperin hierarchy wave functions nonvanishing proof quasihole generators independent integer conformal spin equal charge

mode:
standard
````

### TOOL CALL WebSearch  2026-12-26T06:30:56

````
query:
proof that lowest Landau level projected Jain composite fermion wave function is nonzero, leading monomial coefficient determinant divided differences, antisymmetrized Jastrow product with derivatives nonvanishing

mode:
standard
````

### TOOL RESULT  2026-12-26T06:30:58

````
Sat Dec 26 06:30:53 UTC 2026
0 issue(s) name PC-3599

real	0m4.034s
user	0m4.017s
sys	0m0.016s
CLAIM 1: PASS  lattice data, equal charge, one class, integer spin differences, equal flux: 720 families, n = 2..5  [1s]
  negative controls: m = 1 gives zero: True, derivatives removed gives zero: True
CLAIM 2: PASS  walk coefficient = +-product of 20908 nonzero nested determinants in 330 cases, longest word 373  [2s]
CLAIM 3: PASS  leading prefix of generator j beats all smaller j, coefficient +-(m-1)^j: 1638 cases  [2s]
  m=3 p=[2] J=2 N=4: rank 14/14
  m=3 p=[2] J=2 N=6: rank 12/12
  m=3 p=[4] J=2 N=8: rank 6/6
  m=5 p=[2] J=2 N=4: rank 10/10
  m=3 p=[2] J=3 N=6: rank 6/6
  m=3 p=[2, 2] J=3 N=9: rank 3/3
  negative control, one electron: rank 4 of 8
CLAIM 4: PASS  exact ranks of the full correlators and their hole derivatives  [4s]
  m=3 p=[2] sizes=[[3, 0], [2, 1]]: orders up to [15, 19], rank 36/36, highest nonzero order [15, 20]
  m=3 p=[4] sizes=[[3, 0], [2, 1]]: orders up to [15, 19], rank 36/36, highest nonzero order [15, 20]
  m=3 p=[2, 2] sizes=[[2, 1, 0], [2, 0, 1]]: orders up to [22, 22], rank 46/46, highest nonzero order [23, 24]
CLAIM 5: PASS  every order up to kappa_j is nonzero and independent (three electrons)  [4s]
CLAIM 6: PASS  m = 1 has filling above 1 and its correlators vanish, and charge e/11 at nu = 4/11 carries one generator only  [4s]
ALL CLAIMS PASS
  325: Thus the task is to find the term in the polynomial ( 12 ) that has largest possible $\sum_{i}k_{i}^{2}$
  326: for given $K=\sum_{i}k_{i}$. Since the state is fermionic, all $k_{i}$ will be different. In fact, all we have to do is to find
  327: one term that maximizes $\sum_{i}k_{i}^{2}$ among the terms where all $k_{i}$ are different; the partners giving the antisymmetrization will be there automatically, and the terms with equal $k_{i}$’s cancel by antisymmetrization.
  328: The term with the obtained set $\{k_{i}\}$ gives the state in the TT-limit: the electrons occupy the sites $\{k_{i}\}$ on the
  329: one-dimensional lattice, and the wave function is the single Slater determinant ${\rm Det}[\psi_{k_{i}}(z_{j})]$.
  330: 
  331: The term that maximizes $\sum_{i}k_{i}^{2}$ for given $K=\sum_{i}k_{i}$ is obtained by first finding a coordinate with the largest $k_{i}$,
  332: then among the terms with this coordinate and this $k_{i}$ find a new coordinate with the next largest $k_{j}$ and so on.
  333: (Note that the coordinates in the different sets have different maximal $k$, and that we may assume that $k_{i}>0$, for all $i$, since shifting all $k_{i}$’s by the same constant just amounts to a rigid translation of the state along the cylinder.)
  334: 
  335: Subtracting the common constant in ( 15 ) from ( 14 ), we find that the
  336: highest power of a coordinate in subset $\alpha$ is
  337: 
  338: $\displaystyle\kappa_{\alpha}\equiv-s_{\alpha}-(\alpha-1)=-\sum_{\beta=1}^{\alpha}t_{\beta}+\alpha-1\ \ \ .$
  339: 
  340: (21)
  341: 
  342: We now pick a coordinate with the highest $\kappa_{\alpha}$ and restrict to the terms that contain this coordinate to this power
  343: $k_{1}\equiv{\rm max}\,\kappa_{\alpha}$. We then determine the highest powers in the subsets $\alpha$ of the remaining coordinates
  344: in these terms by inspecting the wave function in ( 12 ).
  345: These powers are obtained from the ones defined in ( 21 ) by $\kappa_{\alpha}\rightarrow\kappa_{\alpha}+\delta\kappa_{\alpha}$, where
  346: 
  347: $\displaystyle\delta\kappa_{\gamma}$
  348: $\displaystyle=$
  349: $\displaystyle-s_{\gamma}$
  350: 
  351: $\displaystyle\delta\kappa_{\beta}$
  352: $\displaystyle=$
  353: $\displaystyle-s_{\beta\gamma}\ ,\ \ \ \beta\neq\gamma\ \ ,$
  354: 
  355: (22)
  356: 
  357: where $\gamma$ is the subset that had the highest power. We again pick a coordinate with the highest $\kappa_{\alpha}$ and
  358: restrict to the terms that contain this coordinate to this power
  359: $k_{2}\equiv{\rm max}\,\kappa_{\alpha}$. Repeating this pro
[... 536 more characters cut ...]
````

### TOOL RESULT  2026-12-26T06:31:03

````
Web search results for query: "Zenodo OR github.io 2026 chiral Haldane-Halperin hierarchy wave functions nonvanishing proof quasihole generators independent integer conformal spin equal charge"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2510.23720v2"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2602.23600"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2602.23600v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2405.03780v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2510.23720v1"},{"title":"A general approach to quantum Hall hierarchies","url":"https://arxiv.org/pdf/1011.5365"},{"title":"The quantum Hall hierarchy in spherical geometry","url":"https://arxiv.org/pdf/1302.3808"},{"title":"Success and failure of the plasma analogy for Laughlin states on a torus","url":"https://arxiv.org/pdf/1503.08144"},{"title":"Quantum Hall Physics - hierarchies and CFT techniques","url":"https://arxiv.org/pdf/1601.01697"},{"title":"Conformal field theory construction for nonabelian hierarchy wave functions","url":"https://arxiv.org/pdf/1708.00763"}]

I ran one search and did not find a 2026 Zenodo or github.io paper that matches your query on nonvanishing proofs for chiral Haldane-Halperin hierarchy states. The closest 2026 hit is an arXiv preprint on second-quantized Halperin states, which proves a recursively defined state is a zero mode of its parent Hamiltonian and has the correct filling factor. That is a related result, not a nonvanishing proof for chiral hierarchy states. The chiral hierarchy literature is also relevant: a torus-geometry paper reports that the chiral hierarchy states are built from CFT correlators, and a review covers the chiral hierarchy and its wave functions. The search did not surface any source that addresses the quasihole generators, independent-integer, conformal-spin, or equal-charge conditions in your query. Those terms may need a more specific search, or a direct check of Zenodo or github.io.


````

### TOOL RESULT  2026-12-26T06:31:05

````
Web search results for query: "proof that lowest Landau level projected Jain composite fermion wave function is nonzero, leading monomial coefficient determinant divided differences, antisymmetrized Jastrow product with derivatives nonvanishing"

Links: [{"title":"link.aps.org","url":"https://link.aps.org/accepted/10.1103/PhysRevB.96.195302"},{"title":"Construction of a series of new ν=2/5𝜈25\\nu=2/5 fractional quantum Hall wave functions by conformal field theory","url":"https://ar5iv.arxiv.org/html/2006.15814"},{"title":"Berry phase of the composite-fermion Fermi sea: Effect of Landau-level mixing","url":"https://ar5iv.labs.arxiv.org/html/1805.09237"},{"title":"Composite Fermions in the Hilbert Space of the Lowest Electronic Landau Level","url":"https://ar5iv.labs.arxiv.org/html/cond-mat/9704031"},{"title":"dspace.library.uu.nl","url":"https://dspace.library.uu.nl/bitstream/1874/375550/1/pu.pdf"},{"title":"Composite Fermions in the Hilbert Space of the Lowest Electronic Landau Level","url":"https://arxiv.org/pdf/cond-mat/9704031"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/cond-mat/9406110"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2006.15814"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/cond-mat/9406110v2"},{"title":"oar.princeton.edu","url":"https://oar.princeton.edu/bitstream/88435/pr1d50fx8r/1/1711.07864.pdf"}]

I didn't find a source that gives the specific proof you described (leading monomial coefficient, determinant and divided differences, nonvanishing of the antisymmetrized Jastrow product with derivatives). The results do touch on the surrounding topic.

- **Nonvanishing after projection is not automatic.** A 2020 conformal field theory paper notes that some Jain states would not survive exact lowest-Landau-level projection unless constraints on the Landau level indices are satisfied. That is the closest hit to your question, and its appendices may contain the relevant conditions. (https://ar5iv.arxiv.org/html/2006.15814)
- **Projected Jain states are defined as** the projection of the Laughlin-type Jastrow factor times the filled-Landau-level wave function at ν* = 2 for the 2/5 state. The same paper frames this as a conformal correlator. (https://pdf.arxiv.org/pdf/2006.15814)
- **Jain and Kamilla (1997)** build single-particle bases for composite fermions inside the lowest electronic Landau level and construct Slater determinants from them. This is the standard reference for the projection approach, though the snippet doesn't show a nonvanishing proof. (https://arxiv.org/pdf/cond-mat/9704031)
- **Pu, Wu and Jain (2015/2016)** give an explicit torus-geometry construction of LLL-projected composite fermion wave functions. It includes an appendix on properties of the filled lowest Landau level, which may be the closest match for the determinant-based argument. (https://link.aps.org/accepted/10.1103/PhysRevB.96.195302)

A better follow-up search would be the Pu–Wu–Jain appendix directly, or the Hansson et al. (2007) review of conformal-field-theory and composite-fermion wave functions.


````

### TOOL RESULT  2026-12-26T06:31:05

````
Web search results for query: "proof hierarchy quantum Hall level n "n distinct hole operators" same charge conformal spin integer, linearly independent quasihole wave functions K-matrix nonvanishing antisymmetrization"

Links: [{"title":"Quasiholes and fermionic zero modes of paired fractional quantum Hall states: the mechanism for nonabelian statistics","url":"https://arxiv.org/html/cond-mat/9609079"},{"title":"Wavefunctions and counting formulas for quasiholesof clustered quantum Hall states on a sphere","url":"https://arxiv.org/html/cond-mat/0601678"},{"title":"Quasiholes and fermionic zero modes of paired fractional quantum Hall states: the mechanism for nonabelian statistics","url":"https://arxiv.org/pdf/cond-mat/9609079"},{"title":"Quantum Hall quasielectron operators in conformal field theory","url":"https://arxiv.org/pdf/0903.0937"},{"title":"[cond-mat/0601678v1] Wavefunctions and counting formulas for quasiholes of clustered quantum Hall states on a sphere","url":"https://arxiv.org/abs/cond-mat/0601678v1"},{"title":"Wavefunctions and counting formulas for quasiholes of clustered quantum Hall states on a sphere","url":"https://arxiv.org/pdf/cond-mat/0601678"},{"title":"Wavefunctions and counting formulas for quasiholes of clustered quantum Hall states on a sphere","url":"https://journals.aps.org/prb/abstract/10.1103/PhysRevB.73.245334"},{"title":"Quasihole condensates in quantum Hall liquids","url":"https://arxiv.org/pdf/1004.3657"},{"title":"Wavefunctions and counting formulas for quasiholes of clustered quantum Hall states on a sphere","url":"https://www.researchgate.net/publication/386930174_Wavefunctions_and_counting_formulas_for_quasiholes_of_clustered_quantum_Hall_states_on_a_sphere"},{"title":"Parafermion Hall states from coset projections of abelian conformal theories","url":"https://arxiv.org/pdf/hep-th/0009229"}]

The search didn't turn up a source that matches your exact framing (a level-n proof built on n distinct hole operators with the same charge, conformal spin, and integer spin, plus a nonvanishing antisymmetrization condition). The closest material covers linear independence of quasihole states more generally.

- **Zero-mode counting for paired states:** One paper proves linear independence by comparing states with different unpaired-particle numbers and by checking that distinct Slater determinants are independent. It also notes that the total count is bounded by the number of independent symmetric polynomials in the quasihole coordinates, and it treats the Laughlin case as the base where all quasihole states are independent. ([arxiv.org/pdf/cond-mat/9609079](https://arxiv.org/pdf/cond-mat/9609079))
- **Read-Rezayi quasiholes on a sphere:** A later paper constructs zero-energy trial states for a k+1-body interaction and claims they are complete and linearly independent. Its authors say that combining the expansion residues can fail to preserve independence over the algebra of symmetric polynomials. They could only confirm the counting in special small cases. ([arxiv.org/pdf/cond-mat/0601678](https://arxiv.org/pdf/cond-mat/0601678))
- **Parafermion states:** A paper on parafermion Hall states from coset projections reports that symmetrizing Laughlin-type quasihole wavefunctions produces linear dependences, so the number of independent functions is much lower than the number of naive expressions. Exchanges then act as non-diagonalizable matrices on the independent basis, which gives the non-Abelian statistics. ([arxiv.org/pdf/hep-th/0009229](https://arxiv.org/pdf/hep-th/0009229))
- **Quasielectrons in the Moore-Read state:** A CFT paper finds that 2n quasielectrons at fixed positions have 2^(n-1) independent states, matching the quasihole count, and it treats the linear-independence step as the remaining problem. ([arxiv.org/pdf/0903.0937](https://arxiv.org/pdf/0903.0937))

For your specific proof, the most useful lead is the K-matrix and conformal-spin framework in the quasihole-condensate paper (arx
[... 387 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T06:31:09

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; for i in 2510.23720 2602.23600 2405.03780; do echo "== $i"; $P $i | cut -c1-1800 | head -22; done; $P 2510.23720 --grep independen | cut -c1-350 | head -12; $P 2602.23600 --grep independen | cut -c1-350 | head -12;  $P 0712.3848 --grep homogen | cut -c1-400 | head; $P 0712.3848 --grep hole | cut -c1-260 | tail -25

description:
Inspect nearby recent papers and homogeneity statement
````

### TOOL CALL WebSearch  2026-12-26T06:31:10

````
query:
linear independence quasihole states hierarchy K-matrix composite fermion Jain states projected "linearly independent" proof dominance root pattern multi-component derivative antisymmetrized 2026

mode:
extended
````

### TOOL RESULT  2026-12-26T06:31:16

````
== 2510.23720
cache file: /PAPERS/2510.23720.txt (3003 lines)
# Chiral gapped states are universally non-topological

arXiv:2510.23720 (fetched 2026-12-26)

## Abstract

We propose an operator generalization of the Li-Haldane conjecture regarding the entanglement Hamiltonian of a disk in a 2+1D chiral gapped groundstate. The logic applies to regions with sharp corners, from which we derive several universal properties regarding corner entanglement. These universal properties follow from a set of locally-checkable conditions on the wavefunction. We also define a quantity $(\mathfrak{c}_{\text{tot}})_{\text{min}}$ that reflects the robustness of corner entanglement contributions, and show that it provides an obstruction to a gapped boundary. One reward from our analysis is that we can construct a local gapped Hamiltonian within the same chiral gapped phase from a given wavefunction; we conjecture that it is closer to the low-energy renormalization group fixed point than the original parent Hamiltonian. Our analysis of corner entanglement reveals the emergence of a universal conformal geometry encoded in the entanglement structure of bulk regions of chiral gapped states that is not visible in topological field theory. Our formalism also gives an explanation of the modular commutator formula for the chiral central charge.

Full text source: arxiv html

section headings:
   11: # Chiral gapped states are universally non-topological
   18: ###### Abstract
   30: ## 1 Introduction
  179: ## 2 Operator bulk/edge correspondence hypothesis
  183: ### 2.1 Preliminaries: bulk entropic conditions and locality of entanglement Hamiltonians
  196: ###### Assumption 1 ( A0 ) .
  204: ###### Assumption 2 ( A1 ) .
  333: ### 2.2 Operator bulk/edge correspondence
  339: ###### Hypothesis 1 (operator bulk/edge correspondence for smooth entanglement boundary) .
  507: ### 2.3 Reconstructed Hamiltonian
== 2602.23600
cache file: /PAPERS/2602.23600.txt (1047 lines)
# Second-quantized approach to the study of Halperin state in fractional quantum Hall effect

arXiv:2602.23600 (fetched 2026-12-26)

## Abstract

We give a recursion relation for the second-quantized fermionic (bosonic) Halperin state, which avoids exact diagonalization of its two-component first-quantized parent Hamiltonian. We validate this formula by proving that the second-quantized Halperin state, as recursively defined in this formula, is indeed a zero mode of the corresponding second-quantized parent Hamiltonian and that it has the correct filling factor.

Full text source: arxiv html

section headings:
   11: # Second-quantized approach to the study of Halperin state in fractional quantum Hall effect
   25: ###### Abstract
   29: ## I Introduction
   46: ## II Second-quantized fermionic (bosonic) Halperin state
   48: ### II.1 Halperin state and its parent Hamiltonian
  126: ### II.2 Recursive formula for fermionic (bosonic) Halperin state
  175: ### II.3 Proof that recursively defined Halperin state satisfies zero mode conditions ( 7 ), ( 8 ) and ( 9 )
  316: ### II.4 Root state and filling factor of fermionic (bosonic) Halperin state
  426: ## III Conclusion and Discussion
  435: ###### Acknowledgements.
== 2405.03780
cache file: /PAPERS/2405.03780.txt (911 lines)
# Identifying the topological order of quantized half-filled Landau levels through their daughter states

arXiv:2405.03780 (fetched 2026-12-26)

## Abstract

Fractional quantum Hall states at a half-filled Landau level are believed to carry an integer number $\mathcal{C}$ of chiral Majorana edge modes, reflected in their thermal Hall conductivity. We show that this number determines the primary series of Abelian fractional quantum Hall states that emerge above and below the half-filling point. On a particular side of half-filling, each series may originate from two consecutive values of $\mathcal{C}$, but the combination of the series above and below half-filling uniquel
[... 7345 more characters cut ...]
````

### TOOL RESULT  2026-12-26T06:31:21

````
Web search results for query: "linear independence quasihole states hierarchy K-matrix composite fermion Jain states projected "linearly independent" proof dominance root pattern multi-component derivative antisymmetrized 2026"

Links: [{"title":"arXiv:1011.5365v1 [cond-mat.str-el] 24 Nov 2010 A general approach to quantum","url":"https://arxiv.org/pdf/1011.5365"},{"title":"arXiv:1302.3808v2 [cond-mat.str-el] 5 Apr 2013","url":"https://arxiv.org/pdf/1302.3808"},{"title":"Hierarchy construction for non-abelian fractional quantum Hall states via anyon condensation","url":"https://arxiv.org/pdf/2406.12068"},{"title":"Abstract","url":"https://arxiv.org/html/2002.08711"},{"title":"Hierarchy construction for non-Abelian fractional quantum Hall states via anyon condensation","url":"https://par.nsf.gov/servlets/purl/10664674"},{"title":"arXiv:2002.08711v2 [cond-mat.str-el] 23 Apr 2020 SciPost Physics","url":"https://arxiv.org/pdf/2002.08711"},{"title":"Quantum Hall Physics","url":"https://ora.ox.ac.uk/objects/uuid:[id]/files/m53100a18789b49db43ad385e2f99e1cd"},{"title":"arXiv:cond-mat/0310128v4 [cond-mat.mes-hall] 29 Apr 2004 Fermion Chern Simons","url":"https://arxiv.org/pdf/cond-mat/0310128"},{"title":"Quantum Hall hierarchy from coupled wires Yohei Fuji1 and Akira Furusaki1, 2","url":"https://arxiv.org/pdf/1808.07648"}]

I ran one search, and it didn't turn up a source on linear independence of quasihole states, so the proof question remains open. The results do cover the K-matrix side of hierarchy states.

- **Non-positive K-matrices:** The hierarchy states that involve quasihole condensation have K-matrices that are not positive-definite, so they have no direct chiral-model meaning. A 2010 paper proposes building them by consecutive condensations of quasielectrons and quasiholes ([arXiv:1011.5365](https://arxiv.org/pdf/1011.5365)).
- **Two-component split:** A 2013 paper handles this by splitting K into chiral and anti-chiral parts, K = κ − κ̄ ([arXiv:1302.3808](https://arxiv.org/pdf/1302.3808)).
- **Negative Jain series:** A 2020 GLCS paper on the negative Jain series (ν = 2/3, 3/5, …) says a quasihole condensate corresponds to a negative K-matrix eigenvalue, which becomes an anti-holomorphic Jastrow factor ([arXiv:2002.08711](https://arxiv.org/html/2002.08711)).
- **Jain versus hierarchy:** A 2004 paper argues that daughter states of the Jain series are better organized as Jain hierarchical states than as the standard Haldane-Halperin hierarchy ([cond-mat/0310128](https://arxiv.org/pdf/cond-mat/0310128)).

I found nothing on the linear-independence proof itself, the dominance or root-pattern argument, or the multi-component derivative construction. Those would need a more targeted search, for example on Jack polynomials or the Haldane-Halperin hierarchy wavefunction counting.


````

### TOOL CALL Bash  2026-12-26T06:31:25

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 0712.3848 --lines 196-324 | cut -c1-420 | grep -v '^ *[0-9]*: *$' | head -90; $P 0712.3848 --lines 636-665 | cut -c1-400 | grep -v '^ *[0-9]*: *$'

description:
Read homogeneity condition and hole wave function in the source
````

### TOOL RESULT  2026-12-26T06:31:25

````
196: $\displaystyle=$
  197: $\displaystyle s_{\alpha}+\gamma_{\alpha}^{-2}+\gamma_{\alpha+1}^{2}-2$
  199: $\displaystyle s_{\alpha\beta}$
  200: $\displaystyle=$
  201: $\displaystyle s_{\beta\alpha}=s_{\alpha}-1\ ,\ \ \ \ {\rm for}\ \beta>\alpha\ \ .$
  203: (8)
  205: From ( 5 ) we see that $s_{1}=t_{1}=3,5,\ldots$ is an odd positive integer. We require this to be true for all $s_{\alpha}$, for the operators
  206: $V_{\alpha}$ to anticommute; from ( 8 ) we see that this implies that $\gamma_{\alpha}^{-2}+\gamma_{\alpha+1}^{2}$ is an even positive integer $t_{\alpha+1}$, thus
  208: $\displaystyle\gamma_{\alpha+1}=\sqrt{t_{\alpha+1}-\gamma_{\alpha}^{-2}}\ ,\ \ t_{\alpha+1}=2,4,6,\ldots\ .$
  210: (9)
  212: The exponents $s_{\alpha},s_{\alpha\beta}$ in the operator product expansion ( 7 ) then become
  214: $\displaystyle s_{\alpha}=s_{\alpha\beta}+1=\sum_{\gamma=1}^{\alpha}t_{\gamma}-2(\alpha-1)\ ,\ \ \beta>\alpha\ \ .$
  216: (10)
  218: The wave function is obtained as the conformal correlator
  220: $\displaystyle\Psi={\cal A}\langle\prod_{\alpha=1}^{n}\prod_{i_{\alpha}=1}^{M_{\alpha}}V_{\alpha}(z_{i_{\alpha}})\rangle\ ,$
  222: (11)
  224: where $\cal A$ denotes antisymmetrization, and $M_{\alpha}$ is the number of particles in subset $\alpha$.
  226: It is straightforward to evaluate the correlators in ( 11 ), and the explicit wave functions are in fact fully determined by the short distance behavior coded in the operator product expansion ( 7 ). 1 1
  227: 1
  229: This is not true on a topologically nontrivial manifold like the torus, where a careful evaluation of the correlators yields extra factors in addition to the periodized version of the wave functions presented here.
  230: The coordinates are divided into $n$ sets with $M_{\alpha}$ particles in each, and the exponents in the polynomials are
  231: $s_{\alpha}$ if both coordinates belong to set $\alpha$ and $s_{\alpha\beta}$ if the two coordinates belong to the different sets $\alpha$ and $\beta$;
  232: Equation ( 10 ) gives $s_{\alpha}$ and $s_{\alpha\beta}$ in terms of $t_{\alpha}$.
  233: At level $n$ of the hierarchy, the wave function is
  235: $$ $\displaystyle\mbox{$ $}\Psi$
  236: $\displaystyle=$
  237: $\displaystyle{\cal A}\{(1-1)^{s_{1}}\partial_{2}(2-2)^{s_{2}}\cdots\partial_{n}^{n-1}(n-n)^{s_{n}}$
  239: (12)
  241: $\displaystyle\times$
  242: $\displaystyle(1-2)^{s_{12}}(1-3)^{s_{13}}\cdots((n-1)-n)^{s_{n-1,n}}\}\ ,$
  244: where
  246: $\displaystyle\partial_{\alpha}^{\alpha-1}(\alpha-\alpha)^{s_{\alpha}}$
  247: $\displaystyle\equiv$
  248: $\displaystyle\prod_{i_{\alpha}=1}^{M_{\alpha}}\partial_{z_{i_{\alpha}}}^{\alpha-1}\prod_{i<j\in M_{\alpha}}(z_{i}-z_{j})^{s_{\alpha}}$
  250: $\displaystyle(\alpha-\beta)^{s_{\alpha\beta}}$
  251: $\displaystyle\equiv$
  252: $\displaystyle\prod_{i_{\alpha}=1}^{M_{\alpha}}\prod_{i_{\beta}=1}^{M_{\beta}}(z_{i_{\alpha}}-z_{i_{\beta}})^{s_{\alpha\beta}}\ ,$
  254: (13)
  256: and $z_{i_{\alpha}}$ numbers the $M_{\alpha}$ coordinates in set $\alpha$. (The derivatives in ( 13 ) act on all of $\Psi$ in ( 12 ).)
  258: From ( 12 ) and ( 13 ) we find that the highest power of a coordinate in subset $\alpha$ is
  260: $\displaystyle s_{\alpha}(M_{\alpha}-1)+\sum_{\beta\neq\alpha}^{n}s_{\alpha\beta}M_{\beta}-(\alpha-1)\ \ .$
  262: (14)
  264: The numbers of particles, $M_{\alpha}$, in the subsets are determined by requiring the highest power in each subset to be equal (up to terms
  265: of order one)
  267: $\displaystyle s_{\alpha}M_{\alpha}+\sum_{\beta\neq\alpha}^{n}s_{\alpha\beta}M_{\beta}=const.\ \ ,$
  269: (15)
  271: where the constant is independent of $\alpha$. This corresponds to the different sets of particles having the same size.
  272: Using ( 10 ), ( 15 ) implies
  274: $\displaystyle M_{\alpha}=M_{\alpha+1}+(t_{\alpha+1}-2)\sum_{\beta=\alpha+1}^{n}M_{\beta}\ \ ,$
  276: (16)
  278: for $\alpha=1,2,\dots n-1$, from which one easily obtains $M_{\alpha}$ in terms of $M_{n}$ for given $n$.
  279: 
[... 3733 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T06:34:38

````
command:
cd /WORK/out; cat > proof.md <<'E'
# n equal-charge quasihole generators at every level of the chiral hierarchy

## 0. Setting

**Matrix.** Level $n\ge 2$, $m$ odd, $p_1,\dots,p_{n-1}\ge 2$ even. Put $q_b=p_{b-1}-2\ge 0$ for $2\le b\le n$ and $S_a=\sum_{b=2}^{a}q_b$ (so $S_1=0$).
By eq. (22) of arXiv:1601.01697 with all $\sigma_j=+1$,

$$K_{aa}=m+S_a,\qquad K_{ab}=m-1+S_{\min(a,b)}\quad(a\ne b).$$

With $t=(1,\dots,1)$ and $u_b$ the indicator vector of $\{b,\dots,n\}$ this reads

$$K=I+(m-1)\,tt^T+\sum_{b=2}^{n}q_b\,u_bu_b^T. \tag{1}$$

So $K$ is positive definite for $m\ge 1$. Off-diagonal entries are even and diagonal entries are odd.
The signs $\sigma_j=+1$ are forced by positive definiteness. If $\sigma_j=-1$, the rows $j,j+1$ give the principal minor
$A(A-p_j+2)-(A+1)^2=-Ap_j-1$ with $A=K_{jj}$, which is negative when $A>0$.
The case $m\ge 3$ is the chiral construction of arXiv:0712.3848, where the parent has $t_1=3,5,\dots$. The case $m=1$ is treated in section 8.

**Correlators.** Let $l\in\mathbb Z_{\ge0}^n$ and let $N\in\mathbb Z_{\ge0}^n$ be group sizes with $N_e=\sum_aN_a$ electrons. The correlator of the electron operators
$V_a=\partial^{a-1}e^{iQ_a\cdot\phi}$ with one hole vertex $l$ at $\eta$, without its Gaussian factor and with all derivatives on the left as in eqs. (64)-(66) of arXiv:1601.01697, is

$$\Psi_{l,N}(z,\eta)=\sum_{g}(-1)^{\mathrm{inv}(g)}\prod_i\partial_{z_i}^{g_i-1}\Big[\prod_{i<j}(z_i-z_j)^{K_{g_ig_j}}\prod_i(z_i-\eta)^{l_{g_i}}\Big]. \tag{2}$$

The sum runs over all maps $g:\{1,\dots,N_e\}\to\{1,\dots,n\}$ that take the value $a$ exactly $N_a$ times, and $\mathrm{inv}(g)$ counts pairs $i<j$ with $g_i>g_j$.
This is the full antisymmetrization divided by $\prod_aN_a!$. Indeed permutations inside a group give equal terms because $K_{aa}$ is odd,
and factors between different groups have even powers, so their order does not matter.
$\Psi_{l,N}$ is a polynomial, so it is nonsingular. It is antisymmetric in $z$.

**Highest powers.** Put $E_a(N)=(KN)_a-K_{aa}-(a-1)+l_a$. This is the highest power of a coordinate of group $a$ in the presence of the hole
(eq. (14) of arXiv:0712.3848 plus $l_a$). The sizes are fixed there by requiring that the highest powers of all groups are equal "up to terms of order one". We use sizes for which they are exactly equal.

**Period.** Define $R\in\mathbb Z^n$ by $R_n=1$ and $R_{a}=R_{a+1}+q_{a+1}\sum_{b>a}R_b$, which is eq. (16) of arXiv:0712.3848. All $R_a\ge1$. Put $|R|=\sum_aR_a$ and $c=R_1+(m-1)|R|$.

**Lemma 1.** $KR=c\,t$. Hence $K^{-1}t=R/c$ and the filling is $t^TK^{-1}t=|R|/c$.

*Proof.* By (1), $(KR)_a=(m-1)|R|+R_a+\sum_{b=2}^aq_bT_b$ with $T_b=\sum_{d\ge b}R_d$. The recursion says $R_{a+1}+q_{a+1}T_{a+1}=R_a$, so $R_a+\sum_{b\le a}q_bT_b$ does not depend on $a$ and equals $R_1$. ∎

## 1. Theorem

Let $m\ge3$ be odd, $n\ge2$, and let $J\ge2$ be any integer. The question is the case $J=n$. Put

$$M=Jp_1,\quad Y=(m+J)M,\quad V_a=Y+K_{aa}+a-1,\quad N^j=(M-j)e_1+je_2,\quad l^j=V-KN^j\qquad(0\le j\le J-1),$$

and for $s=0,1,2,\dots$ let $N^j(s)=N^j+sR$, $\Phi_s=Y+sc$, $\Psi_{j,s}=\Psi_{l^j,N^j(s)}$.

**Theorem.**

1. The $l^j$ are distinct, have nonnegative entries and lie in one class modulo $K\mathbb Z^n$. They have the same charge $e\,R\cdot l^0/c>0$. The spins satisfy
   $\frac12l^{jT}K^{-1}l^j-\frac12l^{0T}K^{-1}l^0=\frac{p_1}2j^2-j(M+p_1-1)$. These are integers and strictly decrease in $j$.
2. For each $s$ all $J$ correlators have the same number of electrons $M+s|R|$, and $E_a=\Phi_s$ for all groups $a$ and all $j$. So they live in the same space of polynomials with powers $0,\dots,\Phi_s$ in each coordinate.
3. For every $s\ge0$ and every fixed $\eta_0$: if a finite relation $\sum_{j}\sum_{k\ge0}c_{jk}\,\partial_\eta^k\Psi_{j,s}(\cdot,\eta_0)=0$ holds, then $c_{j0}=0$ for all $j$.
4. If in addition only orders $k\le\kappa_j(s)=\sum_aN^j_a(s)\,(l^j_a-a+1)$ occur, then all $c_{jk}=0$. Moreover $\kappa_j(s)\ge JM(M+s|R|)$.

**Meaning.** The generators $l^j$ do not depend on $s$. By part 3 the $J$ correlators at a fixed hole position are nonzero and linearly independent for every $s$. No one of them is a combination of the others, of derivatives of any of them of any order, or of displaced copies
$\Psi_{i,s}(\cdot,\eta')$, $i\ne j$. For displacements note that $\Psi_{i,s}$ is a polynomial in $\eta$, so a displaced copy is a finite Taylor sum of $\partial_\eta^k\Psi_{i,s}(\cdot,\eta_0)$.
With $J=n$ this answers the question with yes for every positive definite chiral hierarchy matrix with $m\ge3$.

## 2. Parts 1 and 2

Let $\mu=e_2-e_1$. Then $N^j=N^0+j\mu$ and $l^j=l^0-jK\mu$, so all $l^j$ are in one class. They are distinct since $K$ is invertible. Since $t\cdot\mu=0$, the charge $t^TK^{-1}l^j$ is constant, and by Lemma 1 it equals $R\cdot l^0/c$.

*Nonnegativity.* We show the stronger bound
$$l^j_a-(a-1)\ge JM\quad\text{for all }a,j. \tag{3}$$
We have $l^j_a-(a-1)=Y+K_{aa}-(M-j)K_{a1}-jK_{a2}$. For $a=1$ the subtracted part is $(M-j)m+j(m-1)\le mM$. For $a=2$ it is $(M-j)(m-1)+j(m+q_2)=(m-1)M+j(p_1-1)\le mM$ because $j(p_1-1)<Jp_1=M$. For $a\ge3$ it is
$(M-j)(m-1)+j(m-1+q_2)$, which is smaller than for $a=2$. Since $Y=(m+J)M$, (3) follows. In particular the charge is positive.

*Spins.* $\frac12l^{jT}K^{-1}l^j=\frac12l^{0T}K^{-1}l^0-j\,\mu\cdot l^0+\frac{j^2}2\mu^TK\mu$. Here $\mu^TK\mu=K_{11}+K_{22}-2K_{12}=q_2+2=p_1$ and
$\mu\cdot l^0=l^0_2-l^0_1=(K_{22}+1-(m-1)M)-(K_{11}-mM)=M+p_1-1$. The step from $j$ to $j+1$ is $-(M+p_1-1)+(2j+1)p_1/2$. It is negative because $(2j+1)p_1/2<Jp_1=M$. It is an integer because $p_1$ is even.

*Part 2.* $\sum_aN^j_a(s)=M+s|R|$. Since $KN^j(s)+l^j=V+sc\,t$, we get $E_a=V_a+sc-K_{aa}-(a-1)=Y+sc$. That the powers stay between $0$ and $\Phi_s$ is Lemma 2. ∎

*Total degrees.* $\Psi_{j,s}$ is homogeneous in $(z,\eta)$ of degree $T_j(s)=l\cdot N-\sum_aN_a(a-1)+B(N)$ with $B(N)=\frac12N^TKN-\frac12\sum_aN_aK_{aa}$, at $N=N^j(s)$, $l=l^j$. From $\sum_aN_aE_a=N_e\Phi_s$ we get $l\cdot N-\sum_aN_a(a-1)=N_e\Phi_s-2B(N)$. Hence
$$T_j(s)=N_e\Phi_s-B(N^j(s)),\qquad 2T_j(s)-N_e\Phi_s=\kappa_j(s). \tag{4}$$
Next, $B(N^j(s))-B(N^0(s))=j\mu^TKN^0(s)+\frac{j^2}2p_1-\frac j2(K_{22}-K_{11})$. Here $\mu^TKR=0$ and $\mu^TKMe_1=-M$. So
$$T_j(s)-T_0(s)=j(M-1)-\tfrac{p_1}2j(j-1). \tag{5}$$
This does not depend on $s$. The step from $j$ to $j+1$ is $M-1-p_1j=p_1(J-j)-1>0$. So $T_j$ increases strictly with $j$ and $0\le T_j-T_i\le(J-1)M$ for $j\ge i$.
By (3), $\kappa_j(s)\ge JM\,N_e$.

## 3. Extraction of highest powers

Put $f_a(x)=(x+1)(x+2)\cdots(x+a-1)$, a polynomial of exact degree $a-1$, with $f_1=1$.

**Lemma 2.** Let $E=\max\{E_a(N):N_a\ge1\}$ and suppose $E\ge0$. As a polynomial in $z_1$, $\Psi_{l,N}$ has degree at most $E$, and the coefficient of $z_1^E$ is
$$\sum_{a:\,N_a\ge1,\,E_a(N)=E}(-1)^{N_1+\dots+N_{a-1}}f_a(E)\,\Psi_{l,N-e_a}(z_2,\dots,z_{N_e},\eta).$$

*Proof.* Take a term of (2) with $g_1=a$. The bracket has degree $D=\sum_{j>1}K_{ag_j}+l_a=E_a(N)+a-1$ in $z_1$. The coefficient of $z_1^D$ is the bracket for the remaining electrons with sizes $N-e_a$, with sign $+$ since $z_1$ is always the first entry of a difference. The operator $\partial_{z_1}^{a-1}$ lowers the degree to $E_a(N)$ with factor $f_a(E_a(N))$, and gives zero if $E_a(N)<0$. The other derivatives commute with this. Finally $\mathrm{inv}(g)$ equals the number of $j>1$ with $g_j<a$, which is $N_1+\dots+N_{a-1}$, plus the inversions of the remaining labels. ∎

**Words.** A word $w=(w_1,\dots,w_k)$ from a state $N$ means that one electron of group $w_1$ is removed, then one of group $w_2$, and so on. Its exponent sequence is $\lambda_r(w)=E_{w_r}(N-e_{w_1}-\dots-e_{w_{r-1}})$. A word is *feasible* if no group size becomes negative. For *free* words this condition is dropped. The content of $w$ is the vector of letter counts. Sequences are compared lexicographically.

**Lemma 3.** Let $\lambda=(\lambda_1,\dots,\lambda_k)$ be the largest exponent sequence of feasible words of length $k$ from $N$, let $W$ be the set of feasible words that attain it, and suppose all $\lambda_r\ge0$. Then the coefficient of $z_1^{\lambda_1}\cdots z_k^{\lambda_k}$ in $\Psi_{l,N}$ is
$$\sum_{w\in W}\epsilon(w)\prod_{r=1}^kf_{w_r}(\lambda_r)\;\Psi_{l,N-\mathrm{content}(w)}(z_{k+1},\dots,\eta),$$
and the coefficient of $z_1^{\nu_1}\cdots z_k^{\nu_k}$ is zero for every $\nu>\lambda$. Here $\epsilon(w)=(-1)^{\mathrm{inv}(w)}\epsilon'$, where $\epsilon'=\pm1$ depends only on $N$ and the content of $w$.

*Proof.* Induction on $k$ with Lemma 2. The largest first exponent is $\lambda_1=E$. If $\nu_1>E$ the coefficient is zero. If $\nu_1=E$, then Lemma 2 leaves a sum over the letters $a$ with $E_a=E$, and the largest sequence of length $k-1$ from $N-e_a$ is at most $(\lambda_2,\dots,\lambda_k)$. The induction hypothesis gives the claim, and the letters $a$ whose largest sequence is smaller contribute zero. (If a state in this recursion has all available exponents below the required nonnegative power, its coefficient of that power is zero by the proof of Lemma 2.) The sign of step $r$ is $(-1)$ to the number of electrons with smaller label that are still present. These are the later letters of $w$ with smaller label, which add up to $\mathrm{inv}(w)$, and the electrons with smaller label in the final state, whose total depends only on the content and on $N$. ∎

## 4. The walk between two uniform states

Consider free words from a state with $E_a=e_0$ for all $a$. After letters with counts $x$ have been removed, (1) gives
$$E_a=e_0-(m-1)|x|-x_a-\sum_{b=2}^aq_bX_b,\qquad X_b=\sum_{d\ge b}x_d .$$
So $\lambda_r(w)=v_r(w)-(m-1)(r-1)$, where the *value* of letter $a$ is $v=e_0-x_a-\sum_{b=2}^aq_bX_b$. Comparing exponent sequences of equal length is the same as comparing value sequences.
Values and $R$ depend only on $n$ and $q=(q_2,\dots,q_n)$. We call this the system $\mathcal S(n,q)$ with start $e_0$. By Lemma 1, after removal of content $R$ all values equal $e_0-R_1$.

**Layers.** Let $r\ge1$ be maximal with $q_2=\dots=q_r=0$, and $L=\{1,\dots,r\}$. If $r<n$ put $h=q_{r+1}>0$. The labels $r+1,\dots,n$ are called the rest. Note:

- The value of a letter $a\in L$ is $e_0-x_a$. So the letters $a$ in a word take the values $e_0,e_0-1,e_0-2,\dots$ in this order, whatever the other letters do.
- The value of a rest letter is $v'-hk$. Here $k$ is the number of earlier rest letters and $v'$ is its value in the system $\mathcal S(n-r,(q_{r+2},\dots,q_n))$ with start $e_0$, applied to the subword of rest letters. It does not depend on the letters of $L$.
- The vector $R'$ of the smaller system is $(R_{r+1},\dots,R_n)$, and $R_1=\dots=R_r=\rho$ with $\rho=R_{r+1}+hK'$, $K'=|R'|$.

**Proposition 4.** Let $v^*$ be the largest value sequence of free words of length $|R|$ in $\mathcal S(n,q)$, and $W$ the set of words that attain it.

(a) $v^*$ is weakly decreasing with $v^*_1=e_0$ and all entries at least $\theta=e_0-R_1+1$. Every word in $W$ has content $R$.

(b) If $r=n$, then $W$ consists of the words in which, for each value $z=e_0,\dots,\theta$ in turn, the labels $1,\dots,n$ appear once each in arbitrary order. If $r<n$, let $v'^*$ and $W'$ belong to the smaller system and put $M_k=v'^*_k-h(k-1)$ for $1\le k\le K'$. Then $e_0=M_1>M_2>\dots>M_{K'}\ge\theta$. A word is in $W$ exactly if it is a sequence of blocks, one for each value $z=e_0,\dots,\theta$ in this order, where the block of $z$ contains the labels $1,\dots,r$ once each, and also the letter $b_k$ if $z=M_k$, in arbitrary order inside the block, with $(b_1,\dots,b_{K'})\in W'$.

*Proof.* Induction on the number of layers.

*One layer.* The word is a shuffle of $n$ sequences $e_0,e_0-1,\dots$, one per label. At each step the largest available value is taken in a largest sequence, and the choice among equal values does not change what follows. So the largest sequence is the sorted one, in which each value appears $n$ times, and it is attained exactly by the stated words. Here $|R|=n\rho$ with $\rho=R_1=1$, since all $q_b=0$.

*Several layers.* By induction $v'^*$ is weakly decreasing, so $M_k$ is strictly decreasing, with $M_1=e_0$. By (a) for the smaller system $v'^*_{K'}\ge e_0-R_{r+1}+1$, so $M_{K'}\ge e_0-R_{r+1}+1-h(K'-1)=\theta+h>\theta$. We use two facts on the rest letters of any word, with values $G_1,G_2,\dots$ in order of appearance.

- (F1) $(G_1,\dots,G_k)\le(M_1,\dots,M_k)$ lexicographically for $k\le K'$. Otherwise the rest subword, extended to length $K'$, would beat $v'^*$.
- (F2) If $(G_1,\dots,G_{K'})=(M_1,\dots,M_{K'})$, then the subword is in $W'$, has content $R'$, and the next rest letter has value $e_0-R_{r+1}-hK'=e_0-\rho=\theta-1$.

Let $V^*$ be the weakly decreasing arrangement of the multiset that contains each integer in $[\theta,e_0]$ exactly $r$ times and in addition $M_1,\dots,M_{K'}$. Its length is $r\rho+K'=|R|$.
Let $w$ be a word of length $|R|$ with value sequence different from $V^*$. Let $i$ be the first position where they differ, $v=V^*_i\ge\theta$, and suppose the value $u$ of $w$ at position $i$ satisfies $u>v$. The first $i-1$ values of $w$ are those of $V^*$. They contain all entries of $V^*$ larger than $v$ with their multiplicities, and otherwise only entries equal to $v$. Let $\kappa$ be the number of $k$ with $M_k>v$.

*Step 1. Among the first $i-1$ letters, the rest letters with value larger than $v$ have exactly the values $M_1,\dots,M_\kappa$, and they are the first $\kappa$ rest letters.* The first $i-1$ values are weakly decreasing, so the rest letters with value larger than $v$ come first among the rest letters. Call their values $g_1\ge g_2\ge\dots$. Each label in $L$ takes a given value at most once. So for each $z>v$ in $[\theta,e_0]$ the number of $g$'s equal to $z$ is at least the number of $M$'s equal to $z$. Suppose the lists $(g_k)$ and $(M_1,\dots,M_\kappa)$ differ and let $k$ be the first index where they do. If $k\le\kappa$, then by (F1) $g_k<M_k$ or $g_k$ does not exist. Then no $g$ equals $M_k$, because $g_1,\dots,g_{k-1}$ are larger and the later ones are smaller. This contradicts the count. If $k=\kappa+1$, then $g_k>v$. When $\kappa<K'$ we have $M_{\kappa+1}\le v$, which contradicts (F1). When $\kappa=K'$, (F2) gives $g_k=\theta-1<v$, a contradiction.

*Step 2.* By Step 1 and the multiplicities, each label in $L$ has already taken every value in $[\theta,e_0]$ that is larger than $v$. So its next value is at most $v$, and the letter at position $i$ is a rest letter. Let $k_0$ be the number of rest letters among the first $i-1$. The values of rest letters number $\kappa+1,\dots,k_0$ equal $v$, and rest letter number $k_0+1$ has value $u>v$. So rest letter number $\kappa+1$ has value at least $v$. By (F2) this excludes $\kappa=K'$. By (F1), $G_{\kappa+1}\le M_{\kappa+1}\le v$. So $G_{\kappa+1}=v=M_{\kappa+1}$ and $k_0\ge\kappa+1$. Then rest letter number $\kappa+2$ exists among the first $i$ letters and has value at least $v$. If $\kappa+1=K'$ this contradicts (F2). If $\kappa+1<K'$ then $M_{\kappa+2}<v$ and this contradicts (F1).

So $u<v$, and $V^*$ is an upper bound for all value sequences. The words described in (b) have value sequence $V^*$, because values of $L$-letters and of rest letters do not depend on how the two kinds are shuffled. So $v^*=V^*$.

*All words of $W$.* Let $w$ have value sequence $V^*$. The argument of Step 1 with $v$ replaced by $\theta-1$ and with all $|R|$ letters shows that the rest letters have exactly the values $M_1,\dots,M_{K'}$. (In the case $k=K'+1$ use that no value of $w$ is below $\theta$.) So by (F2) the rest subword is in $W'$. By the multiplicities each label in $L$ takes every value in $[\theta,e_0]$ once. Since the sequence is weakly decreasing, $w$ has the block form of (b). The content is $\rho$ for each label in $L$ and $R'$ for the rest, which is $R$. ∎

**Proposition 5.** Let $k_0\ge0$ and let $f_1,\dots,f_n$ be real polynomials with $\deg f_a=k_0+a-1$. For $1\le i\le|R|$ let $D_i$ be the functional $D_if=\int f^{(k_0)}d\mu_i$, where the $\mu_i$ are nonzero finite positive measures with compact supports, and every point of $\mathrm{supp}\,\mu_i$ is larger than every point of $\mathrm{supp}\,\mu_{i+1}$. Then
$$\Sigma=\sum_{w\in W}(-1)^{\mathrm{inv}(w)}\prod_{i=1}^{|R|}D_if_{w_i}\ne0 .$$

*Proof.* Induction on the number of layers. Use the block form of $W$. Let $I_z$ be the set of positions of the block of value $z$. These are consecutive intervals of positions.

*Signs.* Consider pairs of positions in two different blocks. Two labels in $L$: each block contains all of $L$ once, so the number of inversions between two blocks is fixed. One label in $L$ and one rest label: the rest label is larger, so the pair is an inversion exactly if the rest letter is in the earlier block. This count is fixed. Two rest labels: these pairs give $\mathrm{inv}(b_1,\dots,b_{K'})$. Inside a block the sign is that of the arrangement relative to increasing order. So the sum over the orders inside each block gives determinants:
$$\Sigma=\pm\prod_{z\notin\{M_k\}}\det\big[D_if_a\big]_{a\in L,\,i\in I_z}\cdot\sum_{b\in W'}(-1)^{\mathrm{inv}(b)}\prod_{k=1}^{K'}D'_kf_{b_k},$$
where $D'_kf$ is the determinant of size $r+1$ with rows $f_1,\dots,f_r,f$ and columns $D_i$, $i\in I_{M_k}$. If $r=n$, the last sum is absent.

*Blocks without rest letter.* By multilinearity the determinant is $\int\det[f_a^{(k_0)}(x_i)]\prod_id\mu_i(x_i)$. The polynomials $f_1^{(k_0)},\dots,f_r^{(k_0)}$ have exact degrees $0,\dots,r-1$, so the integrand is a nonzero constant times the Vandermonde product of the $x_i$. On the product of the ordered supports this product has constant sign and no zero. So the determinant is not zero.

*Blocks with rest letter.* In the same way $D'_kf=C\int\mathrm{Vdm}(x)\,f^{(k_0)}[x_0,\dots,x_r]\prod_id\mu_i(x_i)$, where $C\ne0$ and $f^{(k_0)}[x_0,\dots,x_r]$ is the divided difference of order $r$. This is the standard expression of a divided difference as a quotient of determinants. By the Hermite-Genocchi formula
$$f^{(k_0)}[x_0,\dots,x_r]=\int_{\tau_i\ge0,\ \sum\tau_i=1}f^{(k_0+r)}\big(\textstyle\sum_i\tau_ix_i\big)\,d\tau .$$
So $D'_kf=C'\int f^{(k_0+r)}d\mu'_k$ with $C'\ne0$, where $\mu'_k$ is the image of the positive measure $|\mathrm{Vdm}(x)|\prod_id\mu_i(x_i)\,d\tau$ under $(x,\tau)\mapsto\sum_i\tau_ix_i$. It is nonzero, finite and positive. Its support lies in the convex hull of the supports of $\mu_i$, $i\in I_{M_k}$. For $k<k'$ all positions in $I_{M_k}$ come before all positions in $I_{M_{k'}}$. So these hulls are strictly ordered as required.

The polynomials $f_{r+1},\dots,f_n$ have degrees $(k_0+r)+a-1$ for $a=1,\dots,n-r$. So the last sum is, up to a nonzero factor, the sum $\Sigma$ of the smaller system with $k_0$ replaced by $k_0+r$. It is nonzero by induction. ∎

**Corollary 6.** Let $m\ge2$. Let $l,N$ be nonnegative with $E_a(N)=Y'\ge0$ for all $a$. Then there is an exponent sequence $\lambda$ of length $|R|$ and a number $C\ne0$, both depending only on $K$ and $Y'$, such that the coefficient of $z_1^{\lambda_1}\cdots z_{|R|}^{\lambda_{|R|}}$ in $\Psi_{l,N+R}$ is $\pm C\,\Psi_{l,N}$. The sign depends only on $N$ and $K$.

*Proof.* By Lemma 1, $E_a(N+R)=Y'+c$ for all $a$. By Proposition 4 the largest free words of length $|R|$ have content $R$. They are feasible since $N+R\ge R$, so they are also the largest feasible words. The exponents $\lambda_i=v^*_i-(m-1)(i-1)$ are strictly decreasing because $m\ge2$. The last letter $b$ leads to a state with $E_b=Y'$, so $\lambda_{|R|}=Y'+K_{bb}>0$. Lemma 3 applies, and all words of $W$ lead to $\Psi_{l,N}$. Its factor is $\pm\sum_{w\in W}(-1)^{\mathrm{inv}(w)}\prod_if_{w_i}(\lambda_i)$, which is nonzero by Proposition 5 with $k_0=0$ and $\mu_i$ the unit mass at $\lambda_i$. ∎

For $m=1$ the $\lambda_i$ inside a block coincide and the determinants vanish. This is where $m\ge3$ enters.

## 5. The base sizes

**Lemma 7.** Let $\mathcal J\subset\{0,\dots,J-1\}$ be nonempty, and for $j\in\mathcal J$ let $c_j\ne0$ and $0\le k_j\le(J-1)M$. Then $\sum_{j\in\mathcal J}c_j\partial_\eta^{k_j}\Psi_{j,0}\ne0$.

*Proof.* Put $\delta=p_1-1$, so $M=J(\delta+1)$. In the state $N^j=(M-j)e_1+je_2$ all $E_a=Y$. Feasible words use only the letters 1 and 2. By section 4 the values of the letters 1 are $Y,Y-1,Y-2,\dots$ (there are $M-j$ of them) and those of the letters 2 are $Y,Y-\delta,\dots,Y-(j-1)\delta$. The two lists do not influence each other. So the largest value sequence is the decreasing arrangement of both lists.

Let $j^*=\max\mathcal J$.

*Case $j^*=0$.* The sum is $c_0\partial_\eta^{k_0}\Psi_{0,0}$ with $\Psi_{0,0}=\prod_{i<j}(z_i-z_j)^m\prod_i(z_i-\eta)^{l^0_1}$. Its highest power of $\eta$ is $l^0_1M$ with coefficient $\pm\prod(z_i-z_j)^m\neq0$. Since $k_0\le(J-1)M<l^0_1M$ by (3), the derivative is not zero.

*Case $j^*\ge1$.* Put $\theta=Y-(j^*-1)\delta$ and $\ell=(j^*-1)\delta+1+j^*$. Let $M'=M-j^*-(j^*-1)\delta-1$. Since $j^*\le J-1$, $M'\ge J(\delta+1)-(J-1)-(J-2)\delta-1=2\delta\ge2$. So in the state $N^{j^*}$ there are exactly $\ell$ letters with value at least $\theta$, namely all $j^*$ letters 2 and $(j^*-1)\delta+1$ letters 1. The largest words of length $\ell$ consist of these letters in decreasing order of value. The only freedom is the order of the two letters 1, 2 at each of the $j^*$ values $Y-i\delta$, $0\le i<j^*$. All of them lead to the state $M'e_1$. The exponents satisfy $\lambda_i\ge\theta-(m-1)(\ell-1)\ge Y-M-(m-1)M=JM>0$.
The two orders at positions $i,i+1$ give, with $f_1=1$ and $f_2(x)=x+1$, the signed sum $f_2(\lambda_{i+1})-f_2(\lambda_i)=-(m-1)$. The other inversions are the same for all these words. So by Lemma 3 the coefficient of $z_1^{\lambda_1}\cdots z_\ell^{\lambda_\ell}$ in $\Psi_{j^*,0}$ is
$$\pm(m-1)^{j^*}\prod_{i<j}(z'_i-z'_j)^m\prod_i(z'_i-\eta)^{l_1^{j^*}}$$
with $M'$ remaining electrons $z'$.

For $j\in\mathcal J$ with $j<j^*$ the largest value sequence of length $\ell$ from $N^j$ is strictly smaller. Indeed $N^j$ also has all letters 1 with value at least $\theta$, because $M-j\geq M-j^*$. The two decreasing arrangements agree on values above $Y-j\delta$. The value $Y-j\delta\ge\theta$ occurs twice for $j^*$ and once for $j$. So at the first difference the entry for $j$ is smaller. By Lemma 3 the coefficient of $z_1^{\lambda_1}\cdots z_\ell^{\lambda_\ell}$ in $\Psi_{j,0}$ is zero as a polynomial in the other variables and $\eta$. (All exponents of the largest sequence for $j$ are nonnegative by the same estimate, since its values are at least $\theta-\ell\ge Y-2M$ and $Y-2M-(m-1)M=(J-1)M\geq 0$.)

Taking this coefficient commutes with $\partial_\eta$. So the coefficient in $\sum_jc_j\partial_\eta^{k_j}\Psi_{j,0}$ is $\pm c_{j^*}(m-1)^{j^*}\partial_\eta^{k_{j^*}}$ of a function whose highest power of $\eta$ is $l_1^{j^*}M'$ with nonzero coefficient. Since $k_{j^*}\le(J-1)M<l_1^{j^*}M'$ by (3), it is not zero. ∎

## 6. Lowering is injective

**Lemma 8.** Let $g$ be a homogeneous polynomial of degree $D$ in $N_e$ variables, of degree at most $\Phi$ in each variable, and $P=\sum_i\partial_{z_i}$. If $0\le k\le2D-N_e\Phi$ and $P^kg=0$, then $g=0$.

*Proof.* On the space of polynomials of degree at most $\Phi$ in each variable the operators $S^-=P$, $S^+=\sum_i(\Phi z_i-z_i^2\partial_i)$, $S^z=\sum_i(z_i\partial_i-\Phi/2)$ satisfy $[S^z,S^\pm]=\pm S^\pm$ and $[S^+,S^-]=2S^z$. So this finite-dimensional space is a direct sum of irreducible spin representations. $g$ has weight $\omega=D-N_e\Phi/2$ and $k\le2\omega$. A nonzero component of $g$ in a representation of spin $S\ge\omega$ is mapped by $(S^-)^k$ to weight $\omega-k\ge-\omega\ge-S$, so its image is not zero. ∎

## 7. Parts 3 and 4

By (2), $\Psi_{j,s}(z,\eta)=\varphi_j(z_1-\eta,\dots)$ with $\varphi_j(z)=\Psi_{j,s}(z,0)$. So $\partial_\eta^k\Psi_{j,s}(z,\eta_0)=((-P)^k\varphi_j)(z-\eta_0)$. A relation at the fixed position $\eta_0$ is therefore the same as $\sum c_{jk}(-P)^k\varphi_j=0$. This is the same as the relation at all $\eta$. Since $\varphi_j$ is homogeneous of degree $T_j=T_j(s)$, the relation splits into its homogeneous parts
$$\sum_{j:\,T_j\ge T}c_{j,T_j-T}\,(-P)^{T_j-T}\varphi_j=0\qquad\text{for each }T. \tag{6}$$

*Part 3.* Suppose $c_{i0}\ne0$. Take $T=T_i$ in (6), and let $\mathcal J$ be the set of $j$ with $T_j\ge T_i$ and $c_{j,T_j-T_i}\ne0$. It contains $i$. By (5) the orders $k_j=T_j-T_i$ satisfy $0\le k_j\le(J-1)M$. So
$\sum_{j\in\mathcal J}c_{j,k_j}\partial_\eta^{k_j}\Psi_{j,s}=0$ for all $z,\eta$. If $s\ge1$, take the coefficient of the monomial of Corollary 6 with $N=N^j(s-1)$ and $Y'=\Phi_{s-1}$. This monomial and $C$ are the same for all $j$. The result is $\sum_{j\in\mathcal J}\pm c_{j,k_j}\partial_\eta^{k_j}\Psi_{j,s-1}=0$. After $s$ steps we get a relation of the form excluded by Lemma 7. So all $c_{i0}=0$.

*Part 4.* Suppose some coefficient is not zero. Choose $T$ such that (6) has a nonzero coefficient, let $\mathcal J$ be the set of $j$ with $c_{j,T_j-T}\ne0$, and let $i\in\mathcal J$ have the smallest order $k_i=T_i-T$. Put $\psi=\sum_{j\in\mathcal J}c_{j,T_j-T}(-P)^{T_j-T_i}\varphi_j$. Then $P^{k_i}\psi=0$. By Lemma 2 and antisymmetry each $\varphi_j$ has degree at most $\Phi_s$ in each variable, and $P$ keeps this. $\psi$ is homogeneous of degree $T_i$, and $k_i\le\kappa_i(s)=2T_i-N_e\Phi_s$ by (4). By Lemma 8, $\psi=0$. This is a relation in which $\varphi_i$ has order $0$ and coefficient $c_{i,k_i}\ne0$. It contradicts part 3. The bound on $\kappa_j(s)$ was shown after (5). ∎

## 8. Scope: m = 1, and small charges

**Proposition 9.** Let $m=1$, $n\ge2$, fix $l\ge0$ and a constant $C_0$. For all sizes $N$ with $|E_a(N)-\Phi|\le C_0$ for all $a$ (some $\Phi$) and $N_e$ large enough, $\Psi_{l,N}=0$.

*Proof.* $KN=\Phi t+O(1)$, so $N_e=t^TK^{-1}KN=\Phi|R|/c+O(1)$. For $m=1$, $c=R_1$, and $|R|\ge R_1+1$ because $n\ge2$. So $\Phi+C_0<N_e-1$ for large $N_e$. By Lemma 2 (and its proof when $E<0$) $\Psi_{l,N}$ has degree less than $N_e-1$ in each variable. An antisymmetric polynomial is divisible by $\prod_{i<j}(z_i-z_j)$, which has degree $N_e-1$ in each variable. So $\Psi_{l,N}=0$. ∎

For $m=1$, $n\ge2$ the filling $|R|/c$ is larger than 1. No lowest-Landau-level state with homogeneous density exists, with or without holes. These matrices are not chiral hierarchy states in the sense of arXiv:0712.3848, whose parents are $t_1=3,5,\dots$ and whose fillings are at most 1. For $n=1$ there is nothing to prove, because one vertex is needed.

**Remark (charge).** The question fixes no charge. The charge $e\,R\cdot l^0/c$ found here is large, and it must be allowed to exceed the smallest charge. For $m=3$, $p_1=4$, so $K=\begin{pmatrix}3&2\\2&5\end{pmatrix}$ and $\nu=4/11$, we have $R=(3,1)$, $c=11$. A nonnegative vector of charge $e/11$ satisfies $3l_1+l_2=1$, so it is $(0,1)$ and there is only one. The theorem holds for any $J$, so at large charge there are more than $n$ independent generators. The smallest charge at which $n$ generators exist is not determined here.

**Remark (what part 4 leaves out).** The highest possible order of a nonzero $\eta$-derivative is at most $l^j\cdot N^j(s)$, and $\kappa_j(s)=l^j\cdot N^j(s)-\sum_aN^j_a(s)(a-1)$. Relations that involve only orders in this last interval are not excluded by part 4. They do not matter for the question, because part 3 has no restriction on the orders.

## 9. Relation to earlier work

- arXiv:1601.01697, section V.1.2, states the claim as a belief. Its footnote 51 says "We have not tried to prove this in general, but we have tested several nontrivial cases of $K$-matrices of rank two and three."
- arXiv:0712.3848, section III, contains the rule "take the coordinate with the highest power, then the next" for the thin-torus limit, and the sizes $R$ in eq. (16). It breaks ties by a convention and does not discuss whether tied orders cancel. Propositions 4 and 5 determine the complete set of tied orders and prove that their signed sum is not zero. That, the family $l^j$, the triangularity in Lemma 7 and the use of Lemma 8 are the new parts.
- arXiv:1708.00763, end of section IV, says that for nonabelian hierarchy states the quasihole operators are generically not linearly independent. That concerns states with several symmetrized layers. The present theorem is about the abelian chiral hierarchy only.
E
grep -n ';' proof.md | head; date -u

description:
Write the full proof document
````

### TOOL RESULT  2026-12-26T06:34:38

````
91:$$\sum_{w\in W}\epsilon(w)\prod_{r=1}^kf_{w_r}(\lambda_r)\;\Psi_{l,N-\mathrm{content}(w)}(z_{k+1},\dots,\eta),$$
Sat Dec 26 06:34:38 UTC 2026
````

### TOOL CALL Bash  2026-12-26T06:35:12

````
command:
cd /WORK/out; cat > ../runs/edit.py <<'E'
import sys
f=sys.argv[1]+'/proof.md'; s=open(f).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep("(\\lambda_r)\\;\\Psi","(\\lambda_r)\\ \\Psi")
i=s.index("**Lemma 3.** Let"); j=s.index("$$\\sum_{w\\in W}\\epsilon(w)")
s=s[:i]+"""**Lemma 3.** Let $k\\le N_e$, let $\\lambda=(\\lambda_1,\\dots,\\lambda_k)$ be the largest exponent sequence of feasible words of length $k$ from $N$, and let $W$ be the set of feasible words that attain it.

(a) For every $\\nu\\in\\mathbb Z_{\\ge0}^k$ with $\\nu>\\lambda$, the coefficient of $z_1^{\\nu_1}\\cdots z_k^{\\nu_k}$ in $\\Psi_{l,N}$ is zero as a polynomial in the other variables and $\\eta$.

(b) If all $\\lambda_r\\ge0$, the coefficient of $z_1^{\\lambda_1}\\cdots z_k^{\\lambda_k}$ in $\\Psi_{l,N}$ is
"""+s[j:]
i=s.index("and the coefficient of $z_1^{\\nu_1}"); j=s.index("## 4. The walk")
s=s[:i]+"""where $\\epsilon(w)=(-1)^{\\mathrm{inv}(w)}\\epsilon'$ and $\\epsilon'=\\pm1$ depends only on $N$ and the content of $w$.

*Proof.* Let $E$ be the maximum in Lemma 2. Then $\\lambda_1=E$.

(a) Induction on $k$. If $\\nu_1>E$, the coefficient of $z_1^{\\nu_1}$ is zero. For $E\\ge0$ this is Lemma 2. For $E<0$ every term of (2) is killed by its derivative in $z_1$, so $\\Psi_{l,N}=0$. If $\\nu_1=E$, then $k\\ge2$ and by Lemma 2 the coefficient of $z_1^E$ is a combination of the $\\Psi_{l,N-e_a}$ with $E_a(N)=E$. The largest sequence of length $k-1$ from $N-e_a$ is at most $(\\lambda_2,\\dots,\\lambda_k)$, which is smaller than $(\\nu_2,\\dots,\\nu_k)$. So the induction hypothesis applies to each of them.

(b) Induction on $k$. By Lemma 2 the coefficient of $z_1^{E}$ is a sum over the letters $a$ with $E_a(N)=E$. If the largest sequence from $N-e_a$ equals $(\\lambda_2,\\dots,\\lambda_k)$, the induction hypothesis gives the contribution of the words in $W$ that start with $a$. If it is smaller, the contribution is zero by (a). The sign of step $r$ is $(-1)$ to the number of electrons with label smaller than $w_r$ that are still present. These are the later letters of $w$ with smaller label, which add up to $\\mathrm{inv}(w)$ over all steps, and the electrons with smaller label in the final state. The total of the second kind depends only on the content and on $N$. ∎

"""+s[j:]
i=s.index(" (All exponents of the largest sequence for $j$"); j=s.index("\n\nTaking this coefficient commutes")
s=s[:i]+s[j:]
rep("By Lemma 3 the coefficient of $z_1^{\\lambda_1}\\cdots z_\\ell^{\\lambda_\\ell}$ in $\\Psi_{j,0}$","By Lemma 3(a) the coefficient of $z_1^{\\lambda_1}\\cdots z_\\ell^{\\lambda_\\ell}$ in $\\Psi_{j,0}$")
open(f,'w').write(s)
f=sys.argv[1]+'/verify.py'; s=open(f).read()
rep("            ok &= all((s - sp[0]).denominator == 1 for s in sp)\n","            ok &= all((s - sp[0]).denominator == 1 for s in sp)\n            ok &= all(sp[j] - sp[0] == p[0] * j * j // 2 - j * (M + p[0] - 1) for j in range(J)) and all(x > y for x, y in zip(sp, sp[1:]))\n")
rep("(3, [2, 2], 3, 1, 0)]:","(3, [2, 2], 3, 1, 1)]:")
rep("        # (m, p, J, s, M, Y, order)","        # (m, p, J, s, order)") if "        # (m, p, J, s, M, Y, order)" in s else None
s=s.replace("""    # (m, p, J, s, M, Y, order). M and Y may be smaller than in the theorem: this tests the statement, not the proof.
""","""    # (m, p, J, s, highest order). These are the families of the theorem, evaluated from formula (2) without the walk.
""")
open(f,'w').write(s)
E
python3 -I ../runs/edit.py "$PWD"; sed -n 88,112p proof.md
( time OMP_NUM_THREADS=1 python3 -I verify.py ) > check_output.txt 2> ../runs/time.txt; echo exit $?; grep -c PASS check_output.txt; tail -14 check_output.txt; head -3 ../runs/time.txt; grep -n ';' proof.md; grep -n '#.*;' verify.py

description:
Tighten Lemma 3, extend checker, rerun

timeout:
600000
````

### TOOL RESULT  2026-12-26T06:35:17

````
**Words.** A word $w=(w_1,\dots,w_k)$ from a state $N$ means that one electron of group $w_1$ is removed, then one of group $w_2$, and so on. Its exponent sequence is $\lambda_r(w)=E_{w_r}(N-e_{w_1}-\dots-e_{w_{r-1}})$. A word is *feasible* if no group size becomes negative. For *free* words this condition is dropped. The content of $w$ is the vector of letter counts. Sequences are compared lexicographically.

**Lemma 3.** Let $k\le N_e$, let $\lambda=(\lambda_1,\dots,\lambda_k)$ be the largest exponent sequence of feasible words of length $k$ from $N$, and let $W$ be the set of feasible words that attain it.

(a) For every $\nu\in\mathbb Z_{\ge0}^k$ with $\nu>\lambda$, the coefficient of $z_1^{\nu_1}\cdots z_k^{\nu_k}$ in $\Psi_{l,N}$ is zero as a polynomial in the other variables and $\eta$.

(b) If all $\lambda_r\ge0$, the coefficient of $z_1^{\lambda_1}\cdots z_k^{\lambda_k}$ in $\Psi_{l,N}$ is
$$\sum_{w\in W}\epsilon(w)\prod_{r=1}^kf_{w_r}(\lambda_r)\ \Psi_{l,N-\mathrm{content}(w)}(z_{k+1},\dots,\eta),$$
where $\epsilon(w)=(-1)^{\mathrm{inv}(w)}\epsilon'$ and $\epsilon'=\pm1$ depends only on $N$ and the content of $w$.

*Proof.* Let $E$ be the maximum in Lemma 2. Then $\lambda_1=E$.

(a) Induction on $k$. If $\nu_1>E$, the coefficient of $z_1^{\nu_1}$ is zero. For $E\ge0$ this is Lemma 2. For $E<0$ every term of (2) is killed by its derivative in $z_1$, so $\Psi_{l,N}=0$. If $\nu_1=E$, then $k\ge2$ and by Lemma 2 the coefficient of $z_1^E$ is a combination of the $\Psi_{l,N-e_a}$ with $E_a(N)=E$. The largest sequence of length $k-1$ from $N-e_a$ is at most $(\lambda_2,\dots,\lambda_k)$, which is smaller than $(\nu_2,\dots,\nu_k)$. So the induction hypothesis applies to each of them.

(b) Induction on $k$. By Lemma 2 the coefficient of $z_1^{E}$ is a sum over the letters $a$ with $E_a(N)=E$. If the largest sequence from $N-e_a$ equals $(\lambda_2,\dots,\lambda_k)$, the induction hypothesis gives the contribution of the words in $W$ that start with $a$. If it is smaller, the contribution is zero by (a). The sign of step $r$ is $(-1)$ to the number of electrons with label smaller than $w_r$ that are still present. These are the later letters of $w$ with smaller label, which add up to $\mathrm{inv}(w)$ over all steps, and the electrons with smaller label in the final state. The total of the second kind depends only on the content and on $N$. ∎

## 4. The walk between two uniform states

Consider free words from a state with $E_a=e_0$ for all $a$. After letters with counts $x$ have been removed, (1) gives
$$E_a=e_0-(m-1)|x|-x_a-\sum_{b=2}^aq_bX_b,\qquad X_b=\sum_{d\ge b}x_d .$$
So $\lambda_r(w)=v_r(w)-(m-1)(r-1)$, where the *value* of letter $a$ is $v=e_0-x_a-\sum_{b=2}^aq_bX_b$. Comparing exponent sequences of equal length is the same as comparing value sequences.
Values and $R$ depend only on $n$ and $q=(q_2,\dots,q_n)$. We call this the system $\mathcal S(n,q)$ with start $e_0$. By Lemma 1, after removal of content $R$ all values equal $e_0-R_1$.

**Layers.** Let $r\ge1$ be maximal with $q_2=\dots=q_r=0$, and $L=\{1,\dots,r\}$. If $r<n$ put $h=q_{r+1}>0$. The labels $r+1,\dots,n$ are called the rest. Note:

exit 0
7
  m=3 p=[2] J=2 N=4: rank 14/14
  m=3 p=[2] J=2 N=6: rank 12/12
  m=3 p=[4] J=2 N=8: rank 6/6
  m=5 p=[2] J=2 N=4: rank 10/10
  m=3 p=[2] J=3 N=6: rank 6/6
  m=3 p=[2, 2] J=3 N=9: rank 6/6
  negative control, one electron: rank 4 of 8
CLAIM 4: PASS  exact ranks of the full correlators and their hole derivatives  [5s]
  m=3 p=[2] sizes=[[3, 0], [2, 1]]: orders up to [15, 19], rank 36/36, highest nonzero order [15, 20]
  m=3 p=[4] sizes=[[3, 0], [2, 1]]: orders up to [15, 19], rank 36/36, highest nonzero order [15, 20]
  m=3 p=[2, 2] sizes=[[2, 1, 0], [2, 0, 1]]: orders up to [22, 22], rank 46/46, highest nonzero order [23, 24]
CLAIM 5: PASS  every order up to kappa_j is nonzero and independent (three electrons)  [5s]
CLAIM 6: PASS  m = 1 has filling above 1 and its correlators vanish, and charge e/11 at nu = 4/11
[... 78 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T06:35:53

````
command:
cd /WORK/out; rmdir src runs 2>/dev/null
python3 -I /TOOLS/list_issues.py PC-3599 | head -5
cat > README.md <<'E'
# PC-3599: n equal-charge quasihole generators at every hierarchy level

**Result.** Yes. For every positive definite chiral Haldane-Halperin hierarchy matrix with parent $m\ge3$ odd and even $p_j\ge2$, at every level $n\ge2$, there are $n$ explicit
hole vertices in one topological sector with the same positive charge and spins that differ by nonzero integers. For a sequence of particle numbers that grows without bound their lowest-Landau-level
correlators are polynomials and are linearly independent at a fixed hole position, also modulo all derivatives and displacements of each other.

**Construction.** Let $M=np_1$, $Y=(m+n)M$ and $V_a=Y+K_{aa}+a-1$. Take $l^j=V-K((M-j)e_1+je_2)$ for $j=0,\dots,n-1$, with group sizes $(M-j)e_1+je_2+sR$, $s=0,1,2,\dots$.
Here $R$ is the vector of relative group sizes of the hierarchy state ($R_n=1$, $R_a=R_{a+1}+(p_a-2)\sum_{b>a}R_b$). For these sizes the highest powers of all groups are exactly equal.

## Claims

1. The $l^j$ are nonnegative, distinct, in one class modulo $K\mathbb Z^n$, with equal positive charge and integer, strictly decreasing spins. All correlators have equal electron number and equal highest power (proof.md, section 2).
2. Walk lemma. Between two states with equal highest powers, the signed sum over all orders of removing the electron with the highest power is $\pm$ a product of nested determinants, and none of them vanishes (Propositions 4 and 5).
3. At the base sizes generator $j$ has a leading prefix that beats all smaller $j$, with coefficient $\pm(m-1)^j$ (Lemma 7).
4. The correlators are linearly independent at every $s$ and every fixed hole position, modulo all hole derivatives of any order and all displacements (Theorem, part 3).
5. All derivatives up to order $\kappa_j=\sum_aN_a(l^j_a-a+1)$ are independent as well. This bound grows linearly with the electron number (Theorem, part 4).
6. Scope. For $m=1$, $n\ge2$ the filling is above 1 and all homogeneous correlators vanish at large size, so this case is not a hierarchy state. The common charge cannot always be the smallest one: at $\nu=4/11$ charge $e/11$ carries one generator only.

Claims 1 to 6 are proved in `proof.md` for all parameters. `verify.py` checks them in finite ranges with exact arithmetic. It evaluates the full antisymmetrized correlators from their definition, without using the walk.

## Reproduce

`python3 -I verify.py` (Python 3 with numpy, about 10 seconds). The output is in `check_output.txt`. Negative controls: $m=1$, removed derivatives, a repeated generator, and a single electron.

## What stays open

- The smallest charge at which $n$ generators exist. The charge used here is large, and the same proof gives any number $J$ of generators at a charge that grows with $J$.
- Relations among the very highest hole derivatives (orders above $\kappa_j$). The question does not need them.
- Other particle numbers than the stated sequence, and hierarchy states with quasihole condensation, whose $K$ is not positive definite.

## Closest earlier result

arXiv:1601.01697, section V.1.2, states the claim as a belief that was tested on several matrices of rank two and three. arXiv:0712.3848, section III, uses the same highest-power rule for the thin-torus limit, breaks ties by convention and does not
examine cancellation. New here: the complete set of tied orders, the proof that their signed sum is not zero, the explicit generators, and the independence proof.
E
D=$(date -u); cat >> log.md <<E
- $D worked from 06:21 UTC. Public issue search at the start, at 06:30 and now: no issue on this problem.
- $D found the block structure of the tied removal orders for general n and p. The signed sum is a product of nested determinants. Each one is an integral of a Vandermonde product against positive measures (Hermite-Genocchi), so it is not zero.
- $D dead end avoided: hole-free states fail at the last electrons of the walk. Choosing hole vectors for which all highest powers are equal reduces every large size to a fixed small size, where only groups 1 and 2 occur.
- $D derivative orders: the lowering operator of the spin algebra is injective on positive weights. This gives independence up to an order that grows linearly with the particle number.
- $D wrote the checker. All six claims pass, including direct evaluation of the full correlators for 3 to 9 electrons.
- $D reread the proof step by step. Restated the lemma on coefficients of larger exponent sequences so that it also covers negative exponents.
- $D repeated the web search (four searches, two in the thorough mode, one for Zenodo and personal pages). No proof and no counterexample found.
E
cat >> sources.md <<'E'

Opened again or newly in the final session:

- https://arxiv.org/abs/1601.01697: eq. (22) (K-matrix), eqs. (64)-(66) (electron operators and wave functions), section V.1.2 with footnote 51 (the claim).
- https://arxiv.org/abs/0712.3848: introduction (allowed parents), eqs. (10)-(17) (wave functions, highest powers, group sizes, filling), eqs. (18)-(24) (highest-power rule), eqs. (34)-(37) (hole operators).
- https://arxiv.org/abs/1708.00763: end of section IV, remark on dependent hole operators for nonabelian hierarchy states.
- https://arxiv.org/abs/2602.23600 (Second-quantized approach to the study of Halperin state). Abstract and headings only. It treats unsymmetrized two-component states. Not used.
- https://arxiv.org/abs/2510.23720 and https://arxiv.org/abs/2405.03780. Abstracts only, seen in the search. Not related to the claim. Not used.
E
cat > ../runs/res.py <<'E'
import json,sys
r=dict([setup field],claim="full solution",
title="Every chiral hierarchy level n has n independent equal-charge holes with integer spin differences",
open_part="The whole question: whether every chiral hierarchy state at level n admits n distinct hole insertions of equal positive charge in one sector, with integer spin differences and correlators that are independent modulo derivatives and displacements. The source states this as a belief that its authors did not try to prove in general.",
builds_on="None",
result="Yes, for every positive definite chiral hierarchy matrix K with odd parent $m \\ge 3$ and even $p_j \\ge 2$, at every level $n \\ge 2$. Put $M = n p_1$, $Y = (m+n)M$ and $V_a = Y + K_{aa} + a - 1$. The hole vectors $l^j = V - K((M-j)e_1 + j e_2)$, $j = 0,...,n-1$, are nonnegative, lie in one class modulo $K Z^n$, have the same positive charge, and their spins differ by nonzero integers. For group sizes $(M-j)e_1 + j e_2 + sR$, $s = 0,1,2,...$, where R is the vector of relative group sizes of the hierarchy state, all n correlators are polynomials with the same electron number and the same highest power. At every s and every fixed hole position they are linearly independent, and none is a combination of the others together with derivatives of any order or displaced copies. All derivatives up to an order that grows linearly with the electron number are independent too. The key step is a proof that the signed sum over all tied orders of removing the electron with the highest power is a product of nonzero nested determinants. The case $m = 1$, $n \\ge 2$ has filling above 1, its homogeneous correlators vanish at large size, and it is not a hierarchy state.",
checker_note="The proof is written for all parameters. An exact integer and modular program checks the lattice data for 720 families, the nonvanishing sum in 330 cases up to level 8 against an independent determinant formula, and full ranks of the correlators evaluated from their definition for 3 to 9 electrons, with negative controls.",
sources=["T. H. Hansson, M. Hermanns, S. H. Simon, S. F. Viefers, Quantum Hall Physics - hierarchies and CFT techniques, https://arxiv.org/abs/1601.01697, K-matrix eq. (22), wave functions eqs. (64)-(66), the claim in section V.1.2 and footnote 51",
"arXiv:0712.3848, Hierarchy wave functions, from conformal correlators to Tao-Thouless states, https://arxiv.org/abs/0712.3848, allowed parents, group sizes eqs. (14)-(16), highest-power rule in section III, hole operators in section IV",
"arXiv:1708.00763, Conformal field theory construction for nonabelian hierarchy wave functions, https://arxiv.org/abs/1708.00763, remark at the end of section IV on dependent hole operators for nonabelian states"],
software="Python 3.12.9, numpy 2.3.4",
notes=["Method: leading-monomial extraction with all ties, nested determinants with Hermite-Genocchi, reduction to a fixed small size, injectivity of the spin lowering operator.",
"Hypotheses: K positive definite (all condensates of quasielectrons), m odd and at least 3, p_j even and at least 2, derivatives to the left as in the source.",
"The particle numbers are an unbounded arithmetic progression for which the highest powers of all groups are exactly equal.",
"The common charge is large. The proof gives any number J of generators at a charge that grows with J. The smallest charge with n generators stays open.",
"At filling 4/11 the smallest charge e/11 carries only one generator, so the common charge must be allowed to be larger.",
"Relations among only the very highest hole derivatives are not treated. The question does not need them.",
"Closest earlier result: arXiv:1601.01697 states the claim as a belief tested for some matrices of rank two and three. arXiv:0712.3848 uses the highest-power rule without examining cancellation among ties. New: the proof of non-cancellation, the explicit generators and the independence."],
[setup field])
assert len(r["title"])<=110
json.dump(r,open(sys.argv[1]+"/summary.json","w"),indent=1)
E
python3 -I ../runs/res.py "$PWD"; python3 -I -c "
import json;r=json.load(open('summary.json'));print(len(r['title']))"
grep -n ';' README.md log.md sources.md summary.json proof.md | cut -c1-150; grep -lE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]' * ; ls; python3 -I /TOOLS/read_paper.py 1601.01697 --lines 11-30 | cut -c1-200; tail -c 200 check_output.txt
echo "DONE: proof.md, verify.py, README, summary.json written, verdict [setup value]" >> ../notes.md

description:
Write README, log, sources and result file, then check them
````

### TOOL RESULT  2026-12-26T06:35:54

````
0 issue(s) name PC-3599
97
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
   11: # Quantum Hall Physics –
   12: hierarchies and CFT techniques
   13: 
   14: T. H. Hansson 1,2
   15: 
   16: Affiliation: 1 Department of Physics Stockholm University,
   17: AlbaNova University Center, 106 91 Stockholm, Sweden
   18: 
   19: M. Hermanns 3
   20: 
   21: Affiliation: 1 Department of Physics Stockholm University,
   22: AlbaNova University Center, 106 91 Stockholm, Sweden
   23: 
   24: S. H. Simon 4
   25: 
   26: Affiliation: 1 Department of Physics Stockholm University,
   27: AlbaNova University Center, 106 91 Stockholm, Sweden
   28: 
   29: S. F. Viefers 5
   30: 
j is nonzero and independent (three electrons)  [5s]
CLAIM 6: PASS  m = 1 has filling above 1 and its correlators vanish, and charge e/11 at nu = 4/11 carries one generator only  [5s]
ALL CLAIMS PASS
````

### TOOL CALL Bash  2026-12-26T06:35:59

````
command:
cd /WORK/out; sed -i 's/up to level 8/up to level 7/' summary.json; grep -c 'level 7' summary.json; grep 'CLAIM 2' check_output.txt; python3 -I -c "import json;print(json.load(open('summary.json'))['setup field'])"; mkdir -p /tmp/t3599 && cp verify.py /tmp/t3599 && cd /tmp/t3599 && python3 -I verify.py | tail -1; rm -r /tmp/t3599

description:
Correct a level count and rerun checker in a clean folder
````

### TOOL RESULT  2026-12-26T06:36:04

````
Exit code 1
1
CLAIM 2: PASS  walk coefficient = +-product of 20908 nonzero nested determinants in 330 cases, longest word 373  [2s]
[setup value]
ALL CLAIMS PASS
pwd: error retrieving current directory: getcwd: cannot access parent directories: No such file or directory
````

## ASSISTANT  2026-12-26T06:36:06

Done.

## USER  2026-12-26T06:52:17

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-26T06:52:21

````
command:
cd /WORK; date -u; ls -la . out; wc notes_review.md; cut -c1-3000 notes_review.md | head -150; python3 -I /TOOLS/list_issues.py PC-3599 | head -5

description:
Read the review and check public issues
````

### TOOL RESULT  2026-12-26T06:52:22

````
Sat Dec 26 06:52:21 UTC 2026
.:
total 132
drwxrwxr-x   7 user user  4096 Dec 26 06:52 .
drwxrwxr-x 612 user user 32768 Dec 26 06:52 ..
-rw-rw-r--   1 user user  6848 Dec 25 22:53 notes_statement.md
drwxrwxr-x   2 user user  4096 Dec 25 22:51 dl
drwxrwxr-x   2 user user  4096 Dec 25 19:31 input
-rw-rw-r--   1 user user   996 Dec 26 06:35 notes.md
drwxrwxr-x   2 user user  4096 Dec 26 06:35 out
-rw-rw-r--   1 user user  6738 Dec 25 22:53 notes_plan.md
-rw-rw-r--   1 user user  7315 Dec 26 02:25 notes_literature.md
drwxrwxr-x   3 user user  4096 Dec 25 22:51 probe
-rw-rw-r--   1 user user  9532 Dec 26 06:52 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 26 06:35 runs

out:
total 72
drwxrwxr-x 2 user user  4096 Dec 26 06:35 .
drwxrwxr-x 7 user user  4096 Dec 26 06:52 ..
-rw-rw-r-- 1 user user  3446 Dec 26 06:35 README.md
-rw-rw-r-- 1 user user  1300 Dec 26 06:35 check_output.txt
-rw-rw-r-- 1 user user  2992 Dec 26 06:35 log.md
-rw-rw-r-- 1 user user 28637 Dec 26 06:35 proof.md
-rw-rw-r-- 1 user user  4016 Dec 26 06:35 summary.json
-rw-rw-r-- 1 user user  3163 Dec 26 06:35 sources.md
-rw-rw-r-- 1 user user 16030 Dec 26 06:35 verify.py
  47 1756 9532 notes_review.md
[setup line removed]
Closest earlier result: arXiv:1601.01697, section V.1.2 and footnote 51, states the claim as a belief tested only for some K of rank two and three. Method ancestor: arXiv:0712.3848, section III (highest-power rule, ties broken "by convention", no cancellation check).
[setup line removed]

# Review report, PC-3599

## Does it settle the whole question?

| Part of the question | Status | Claim that settles it |
|---|---|---|
| "Does every such hierarchy state admit n distinct CFT hole insertions in one sector at the same positive quasihole charge, with conformal spins differing by integers?" | settled | Theorem part 1. The vectors l^j = V - K((M-j)e_1 + j e_2) are distinct, nonnegative, congruent modulo K Z^n, of equal positive charge, with spin differences (p_1/2) j^2 - j(M+p_1-1), nonzero integers. Valid for all odd m >= 3, all even p_j >= 2, all n >= 2. |
| "At a fixed bulk hole position, require distinct quasihole generators with linearly independent, nonsingular electronic lowest-Landau-level correlators for arbitrarily large allowed particle numbers." | settled | Theorem parts 2 and 3. The correlators are polynomials. Independence holds at every fixed hole position for the unbounded sequence of electron numbers M + s|R|, s = 0, 1, 2, ... |
| "Count independent generators modulo displacements or derivative descendants of an already counted generator." | settled | Theorem part 3 allows hole derivatives of every order and, through Taylor sums, displaced copies. |
| "Determine whether such generators exist or give a hierarchy counterexample." | settled | They exist for m >= 3. For m = 1, n >= 2 (filling above 1) Proposition 9 shows that all homogeneous correlators vanish. |

Narrowing check. Model, K-matrix, charge and spin formulas are those of the entry. No "for all" became "for large". The particle numbers are an arithmetic progression, which the words "arbitrarily large al
[... 7405 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T06:53:11

````
command:
cd /WORK/out; cp verify.py ../runs/verify_before_review.py; cat > ../runs/edit2.py <<'E'
import sys
f=sys.argv[1]+'/verify.py'; s=open(f).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
# problem 4: extraction tested on the full polynomial
rep("# ---------- CLAIM 1: lattice data ----------",'''# ---------- monomial coefficients of the full correlator by exact interpolation ----------
def inv_vandermonde(d):
    """matrix W with coefficient_k = sum_i W[k][i] f(x_i) for deg f <= d and nodes x_i = i+1, modulo P"""
    W = np.zeros((d + 1, d + 1), dtype=np.int64)
    for i in range(d + 1):
        c = [1]; den = 1
        for k in range(d + 1):
            if k != i:
                c = [((c[t - 1] if t else 0) - (k + 1) * (c[t] if t < len(c) else 0)) % P for t in range(len(c) + 1)]
                den = den * (i - k) % P
        iv = pow(den, P - 2, P)
        for k in range(d + 1): W[k, i] = c[k] * iv % P
    return W

def prefix_coefficients(K, N, l, d, k, rest, order, deriv=True):
    """all coefficients of z_1^{e_1}...z_k^{e_k}, 0 <= e_i <= d, at fixed values of the other electrons.
    Array of shape (d+1,)*k + (order+1,). Uses only the definition of the correlator."""
    grid = np.array(list(itertools.product(range(1, d + 2), repeat=k)), dtype=np.int64)
    Z = np.concatenate([grid, np.tile(np.array(rest, dtype=np.int64).reshape(1, -1), (len(grid), 1))], axis=1)
    A = psi_series(K, N, l, Z, order, deriv).reshape((d + 1,) * k + (order + 1,)); W = inv_vandermonde(d)
    for ax in range(k):
        B = np.moveaxis(A, ax, 0); C = np.zeros_like(B)
        for e in range(d + 1):
            for i in range(d + 1): C[e] = (C[e] + W[e, i] * B[i]) % P
        A = np.moveaxis(C, 0, ax)
    return A

def extraction_test(m, p, N, Yp, order=2, deriv=True):
    """compare the walk with the full polynomial of sizes N + R. Returns (agreement, walk coefficient)."""
    K = kmat(m, p); n = len(K); R, c = period(m, p)
    l = [Yp + K[a][a] + a - x for a, x in enumerate(mv(K, N))]; assert min(l) >= 0
    N2 = [x + y for x, y in zip(N, R)]; k = sum(R)
    seq, cur = walk(K, N2, l, k, weight=rising if deriv else (lambda E, a: 1))
    C = cur[tuple(N)]; rest = [101 + 17 * i for i in range(sum(N))]
    d = Yp + c + (0 if deriv else n - 1)
    A = prefix_coefficients(K, N2, l, d, k, rest, order, deriv) if deriv else None
    if not deriv: return None, C
    want = psi_series(K, N, l, np.array([rest], dtype=np.int64), order)[0]
    ok = list(cur) == [tuple(N)] and want.any() and np.array_equal(A[tuple(seq)], C * want % P)
    ok &= all(not A[e].any() for e in itertools.product(range(d + 1), repeat=k) if e > tuple(seq))
    return bool(ok), C

# ---------- CLAIM 1: lattice data ----------''')
# clean the helper: the deriv switch is not needed
s=s.replace("def extraction_test(m, p, N, Yp, order=2, deriv=True):","def extraction_test(m, p, N, Yp, order=2):")
s=s.replace("    seq, cur = walk(K, N2, l, k, weight=rising if deriv else (lambda E, a: 1))\n","    seq, cur = walk(K, N2, l, k)\n")
s=s.replace("    d = Yp + c + (0 if deriv else n - 1)\n    A = prefix_coefficients(K, N2, l, d, k, rest, order, deriv) if deriv else None\n    if not deriv: return None, C\n","    d = Yp + c\n    A = prefix_coefficients(K, N2, l, d, k, rest, order)\n")
s=s.replace("def prefix_coefficients(K, N, l, d, k, rest, order, deriv=True):","def prefix_coefficients(K, N, l, d, k, rest, order):").replace("psi_series(K, N, l, Z, order, deriv).reshape","psi_series(K, N, l, Z, order).reshape")
rep('''    report(2, ok and z1 and z2,''','''    # Lemma 3 and Corollary 6 on the full polynomial, expanded from the definition
    ext = []
    for m, p, N, Yp in [(3, [2], [1, 0], 0), (3, [2], [1, 1], 2), (3, [2], [2, 1], 5), (5, [2], [1, 1], 4), (3, [4], [1, 0], 0), (3, [2, 2], [1, 0, 0], 0), (3, [2, 2], [1, 1, 0], 2)]:
        good, C = extraction_test(m, p, N, Yp); ok &= good and C != 0; ext.append(C)
        if not good: print("  extraction failed", m, p, N)
    good, C = extraction_test(1, [2], [1, 1], 2); ok &= good and C == 0     # control: m = 1, coefficient zero
    print(f"  leading coefficient of the full polynomial equals the walk value C = {ext}, larger prefixes vanish, m = 1 gives {C}")
    report(2, ok and z1 and z2,''')
# problem 3
i=s.index("    # (m, p, J, s, highest order)."); j=s.index("        K, M, Y, V0, N, l = family(m, p, J); R, c = period(m, p)\n        Ns =")
s=s[:i]+'''    # (m, p, J, s, highest order). These are the families of the theorem, evaluated from formula (2) without the walk.
    # The highest order exceeds the largest difference of total degrees, so rows of equal degree from all generators are compared.
    for m, p, J, s, order in [(3, [2], 2, 0, 6), (3, [2], 2, 1, 6), (3, [4], 2, 0, 9), (5, [2], 2, 0, 6), (3, [2], 3, 0, 10), (3, [2, 2], 3, 0, 10), (3, [2, 2], 3, 1, 10)]:
'''+s[j:]
rep("        txt.append(f\"m={m} p={p} J={J} N={ne}: rank {r}/{J*(order+1)}\")",'''        T = [total_degree(K, Ns[j], l[j]) for j in range(J)]; gap = max(T) - min(T); ok &= order >= gap + 1
        full = sum(1 for d in range(max(T) + 1) if all(0 <= t - d <= order for t in T)); ok &= full >= 2
        txt.append(f"m={m} p={p} J={J} N={ne}: rank {r}/{J*(order+1)}, orders 0..{order}, largest degree gap {gap}, degrees with all generators {full}")''')
# problem 5
i=s.index("    for m, p, sizes, Y in [(3, [2], [[3, 0]"); j=s.index("        order = max(dot(l[j], sizes[j])")
s=s[:i]+'''    # The first case is the family of the theorem (J = 2, s = 0). The other three use smaller Y and other sizes with equal highest powers.
    cases = [(3, [2], None, None), (3, [2], [[3, 0], [2, 1]], 11), (3, [4], [[3, 0], [2, 1]], 11), (3, [2, 2], [[2, 1, 0], [2, 0, 1]], 12)]
    for m, p, sizes, Y in cases:
        thm = sizes is None
        if thm:
            K, M, Y, V0, sizes, l = family(m, p, 2); n = len(K)
        else:
            K = kmat(m, p); n = len(K); V0 = [Y + K[a][a] + a for a in range(n)]
            l = [[v - x for v, x in zip(V0, mv(K, S))] for S in sizes]
'''+s[j:]
rep("Z = points(2 * order + 12, 3, 5)","Z = points(2 * order + 12, sum(sizes[0]), 5)")
rep('txt.append(f"m={m} p={p} sizes={sizes}: orders','txt.append(f"{\'theorem family\' if thm else \'smaller Y\'}, m={m} p={p} sizes={sizes} Y={Y}: orders')
rep('"every order up to kappa_j is nonzero and independent (three electrons)"','"every order up to kappa_j is nonzero and independent (theorem family with 4 electrons, and 3 cases with smaller Y and 3 electrons)"')
# problems 1, 2: charge number and wording of claim 6
rep("    report(6, ok, \"m = 1 has filling above 1 and its correlators vanish, and charge e/11 at nu = 4/11 carries one generator only\")",'''    # size of the common charge at nu = 2/5
    l0 = family(3, [2], 2)[5][0]; R, c = period(3, [2]); ch = Fr(dot(R, l0), c); ok &= ch == Fr(27, 5) and l0 == [11, 16]
    report(6, ok, f"m = 1 has filling above 1 and its correlators vanish, one nonnegative hole vector of charge e/11 at nu = 4/11, common charge {ch} e at nu = 2/5")''')
open(f,'w').write(s)
E
python3 -I ../runs/edit2.py "$PWD"
( time OMP_NUM_THREADS=1 timeout 1200 python3 -I verify.py ) > ../runs/v2.txt 2> ../runs/time.txt; echo exit $?; cat ../runs/v2.txt; tail -12 ../runs/time.txt

description:
Extend the checker per the review and run it

timeout:
600000
````

### TOOL RESULT  2026-12-26T06:53:32

````
exit 1
CLAIM 1: PASS  lattice data, equal charge, one class, integer spin differences, equal flux: 720 families, n = 2..5  [1s]
  negative controls: m = 1 gives zero: True, derivatives removed gives zero: True
  leading coefficient of the full polynomial equals the walk value C = [2, 2, -2, 4, 2, -16, 16], larger prefixes vanish, m = 1 gives 0
CLAIM 2: FAIL  walk coefficient = +-product of 20908 nonzero nested determinants in 330 cases, longest word 373  [3s]
CLAIM 3: PASS  leading prefix of generator j beats all smaller j, coefficient +-(m-1)^j: 1638 cases  [3s]
  m=3 p=[2] J=2 N=4: rank 14/14, orders 0..6, largest degree gap 3, degrees with all generators 4
  m=3 p=[2] J=2 N=6: rank 14/14, orders 0..6, largest degree gap 3, degrees with all generators 4
  m=3 p=[4] J=2 N=8: rank 20/20, orders 0..9, largest degree gap 7, degrees with all generators 3
  m=5 p=[2] J=2 N=4: rank 14/14, orders 0..6, largest degree gap 3, degrees with all generators 4
  m=3 p=[2] J=3 N=6: rank 33/33, orders 0..10, largest degree gap 8, degrees with all generators 3
  m=3 p=[2, 2] J=3 N=6: rank 33/33, orders 0..10, largest degree gap 8, degrees with all generators 3
  m=3 p=[2, 2] J=3 N=9: rank 33/33, orders 0..10, largest degree gap 8, degrees with all generators 3
  negative control, one electron: rank 4 of 8
CLAIM 4: PASS  exact ranks of the full correlators and their hole derivatives  [21s]
  theorem family, m=3 p=[2] sizes=[[4, 0], [3, 1]] Y=20: orders up to [44, 50], rank 96/96, highest nonzero order [44, 51]
  smaller Y, m=3 p=[2] sizes=[[3, 0], [2, 1]] Y=11: orders up to [15, 19], rank 36/36, highest nonzero order [15, 20]
  smaller Y, m=3 p=[4] sizes=[[3, 0], [2, 1]] Y=11: orders up to [15, 19], rank 36/36, highest nonzero order [15, 20]
  smaller Y, m=3 p=[2, 2] sizes=[[2, 1, 0], [2, 0, 1]] Y=12: orders up to [22, 22], rank 46/46, highest nonzero order [23, 24]
CLAIM 5: PASS  every order up to kappa_j is nonzero and independent (theorem family with 4 electrons, and 3 cases with smaller Y and 3 electrons)  [21s]
CLAIM 6: PASS  m = 1 has filling above 1 and its correlators vanish, one nonnegative hole vector of charge e/11 at nu = 4/11, common charge 27/5 e at nu = 2/5  [21s]
FAILED: [2]

real	0m21.193s
user	0m21.121s
sys	0m0.061s
````

## ASSISTANT  2026-12-26T06:53:37

Only claim 2 fails, and no extraction case was reported, so the new m = 1 control is the likely cause. I'll confirm that before changing anything.

### TOOL CALL Bash  2026-12-26T06:53:41

````
command:
cd /WORK; cat > runs/diag.py <<'E'
import sys, itertools, numpy as np
src=open(sys.argv[1]).read().split('if __name__ ==')[0]; exec(src)
for m,p,N,Yp in [(3,[2],[1,1],2),(1,[2],[1,1],2),(1,[2],[1,0],1),(1,[2],[2,0],3),(1,[4],[1,0],1)]:
    K=kmat(m,p); n=len(K); R,c=period(m,p)
    l=[Yp+K[a][a]+a-x for a,x in enumerate(mv(K,N))]; N2=[x+y for x,y in zip(N,R)]
    if min(l)<0: print(m,p,N,Yp,'l<0',l); continue
    k=sum(R); seq,cur=walk(K,N2,l,k); rest=[101+17*i for i in range(sum(N))]; d=Yp+c
    A=prefix_coefficients(K,N2,l,d,k,rest,2); w=psi_series(K,N,l,np.array([rest],dtype=np.int64),2)[0]
    big=[e for e in itertools.product(range(d+1),repeat=k) if e>tuple(seq) and A[e].any()]
    print(m,p,N,Yp,'l',l,'seq',seq,'walk',cur,'coef',A[tuple(seq)],'inner',w,'larger nonzero',big[:3],'full nonzero',bool(A.any()))
E
python3 -I runs/diag.py "$PWD/out/verify.py"

description:
Diagnose the failing control case
````

### TOOL RESULT  2026-12-26T06:53:41

````
3 [2] [1, 1] 2 l [0, 1] seq [7, 5] walk {(1, 1): 2} coef [     14892 2147483511          0] inner [      7446 2147483579          0] larger nonzero [] full nonzero True
1 [2] [1, 1] 2 l [2, 3] seq [3, 3] walk {(1, 1): 0} coef [0 0 0] inner [0 0 0] larger nonzero [] full nonzero False
1 [2] [1, 0] 1 l [1, 3] seq [2, 2] walk {(1, 0): 0} coef [0 0 0] inner [       101 2147483646          0] larger nonzero [] full nonzero False
1 [2] [2, 0] 3 l [2, 5] seq [4, 4] walk {(2, 0): 0} coef [0 0 0] inner [1880308986   88741428 2146263098] larger nonzero [] full nonzero False
1 [4] [1, 0] 1 l [1, 5] seq [4, 4, 3, 2] walk {(1, 0): 0} coef [0 0 0] inner [       101 2147483646          0] larger nonzero [] full nonzero False
````

### TOOL CALL Bash  2026-12-26T06:53:51

````
command:
cd /WORK/out; python3 - <<'E'
s=open('verify.py').read()
a="good, C = extraction_test(1, [2], [1, 1], 2); ok &= good and C == 0     # control: m = 1, coefficient zero"
assert s.count(a)==1
s=s.replace(a,"good, C = extraction_test(1, [2], [1, 0], 1); ok &= good and C == 0     # control: m = 1, coefficient zero although the inner correlator is not zero")
open('verify.py','w').write(s)
E
( time OMP_NUM_THREADS=1 python3 -I verify.py ) > check_output.txt 2> ../runs/time.txt; echo exit $?; grep -E 'CLAIM|ALL|FAIL|leading' check_output.txt | cut -c1-230; grep real ../runs/time.txt

description:
Fix the control and rerun the checker

timeout:
300000
````

### TOOL CALL Bash  2026-12-26T06:53:52

````
command:
cd /WORK/out; date -u; grep -n '' log.md | cut -c1-210; grep -n 'With \$J=n\$ this answers\|Remark (charge)\|Remark (what\|^For \$m=1\$, \$n' proof.md; grep -n '' README.md | sed -n 1,30p | cut -c1-260

description:
Show the text passages that need edits
````

### TOOL RESULT  2026-12-26T06:54:12

````
exit 0
CLAIM 1: PASS  lattice data, equal charge, one class, integer spin differences, equal flux: 720 families, n = 2..5  [1s]
  leading coefficient of the full polynomial equals the walk value C = [2, 2, -2, 4, 2, -16, 16], larger prefixes vanish, m = 1 gives 0
CLAIM 2: PASS  walk coefficient = +-product of 20908 nonzero nested determinants in 330 cases, longest word 373  [3s]
CLAIM 3: PASS  leading prefix of generator j beats all smaller j, coefficient +-(m-1)^j: 1638 cases  [3s]
CLAIM 4: PASS  exact ranks of the full correlators and their hole derivatives  [21s]
CLAIM 5: PASS  every order up to kappa_j is nonzero and independent (theorem family with 4 electrons, and 3 cases with smaller Y and 3 electrons)  [21s]
CLAIM 6: PASS  m = 1 has filling above 1 and its correlators vanish, one nonnegative hole vector of charge e/11 at nu = 4/11, common charge 27/5 e at nu = 2/5  [21s]
ALL CLAIMS PASS
real	0m21.197s
````

### TOOL RESULT  2026-12-26T06:54:12

````
Sat Dec 26 06:54:12 UTC 2026
1:- Fri Dec 25 22:49:37 UTC 2026 read the entry and the source review (1601.01697, section V.1.2). Reduced independence over derivatives in the hole position to nonvanishing of hole-free antisymmetrized states.
2:- Fri Dec 25 22:52:54 UTC 2026 first run failed because one Python lacked sympy. Switched to the system Python.
3:- Fri Dec 25 22:52:54 UTC 2026 exact small cases: hole-free states nonzero for m = 3, zero for m = 1. Derivative rank full in 5 of 5 cases.
4:- Fri Dec 25 22:52:54 UTC 2026 dead end: the plain leading-monomial walk fails on the last electron of hole-free states. Fixed with an exact core of 3 to 6 electrons.
5:- Fri Dec 25 22:52:54 UTC 2026 hole at the origin: 549 random cases up to n = 6, no vanishing and no cancelled weight.
6:- Fri Dec 25 22:52:54 UTC 2026 block test: 1782 of 1784 blocks with distinct labels equal a determinant. 83 blocks repeat a label and need a separate argument.
7:- Fri Dec 25 22:52:54 UTC 2026 four web searches found no proof and no counterexample. Preparation finished with a decision to attempt.
8:- Sat Dec 26 02:25:03 UTC 2026 prior-work search. Fourteen web searches (physics, mathematics, unpublished pages) and parts of sixteen papers. No proof and no counterexample found. No public issue on this pro
9:- Sat Dec 26 02:25:03 UTC 2026 closest method found: arXiv:0712.3848, section III, uses the same largest-exponent walk, breaks ties by convention and does not check for cancellation.
10:- Sat Dec 26 02:25:03 UTC 2026 caution noted: arXiv:1708.00763 says hole operators are generically not independent for nonabelian hierarchy states. This is a different class of states.
11:- Sat Dec 26 06:35:54 UTC 2026 worked from 06:21 UTC. Public issue search at the start, at 06:30 and now: no issue on this problem.
12:- Sat Dec 26 06:35:54 UTC 2026 found the block structure of the tied removal orders for general n and p. The signed sum is a product of nested determinants. Each one is an integral of a Vandermonde product a
13:- Sat Dec 26 06:35:54 UTC 2026 dead end avoided: hole-free states fail at the last electrons of the walk. Choosing hole vectors for which all highest powers are equal reduces every large size to a fixed smal
14:- Sat Dec 26 06:35:54 UTC 2026 derivative orders: the lowering operator of the spin algebra is injective on positive weights. This gives independence up to an order that grows linearly with the particle numb
15:- Sat Dec 26 06:35:54 UTC 2026 wrote the checker. All six claims pass, including direct evaluation of the full correlators for 3 to 9 electrons.
16:- Sat Dec 26 06:35:54 UTC 2026 reread the proof step by step. Restated the lemma on coefficients of larger exponent sequences so that it also covers negative exponents.
17:- Sat Dec 26 06:35:54 UTC 2026 repeated the web search (four searches, two in the thorough mode, one for Zenodo and personal pages). No proof and no counterexample found.
56:With $J=n$ this answers the question with yes for every positive definite chiral hierarchy matrix with $m\ge3$.
207:For $m=1$, $n\ge2$ the filling $|R|/c$ is larger than 1. No lowest-Landau-level state with homogeneous density exists, with or without holes. These matrices are not chiral hierarchy states in the sense of arXiv:0712.3848, whose parents are $t_1=3,5,\dots$ and whose fillings are at most 1. For $n=1$ there is nothing to prove, because one vertex is needed.
209:**Remark (charge).** The question fixes no charge. The charge $e\,R\cdot l^0/c$ found here is large, and it must be allowed to exceed the smallest charge. For $m=3$, $p_1=4$, so $K=\begin{pmatrix}3&2\\2&5\end{pmatrix}$ and $\nu=4/11$, we have $R=(3,1)$, $c=11$. A nonnegative vector of charge $e/11$ satisfies $3l_1+l_2=1$, so it is $(0,1)$ and there is only one. The theorem holds for any $J$, so at large charge there are more than $n$ independent generators. The smallest charge at which $n$ generators exist is not determined here.
211:**Remark (what part 4 leaves out).** The highest poss
[... 3385 more characters cut ...]
````

## ASSISTANT  2026-12-26T06:54:15

The checker passes in full. Now the text fixes: charge and m = 1 in the headline, claim 6 wording, the smaller Y in claim 5, and the log timestamps.

### TOOL CALL Bash  2026-12-26T06:54:45

````
command:
cd /WORK/out; cat > ../runs/edit3.py <<'E'
import sys,json,subprocess
d=sys.argv[1]
def edit(name,reps):
    s=open(d+'/'+name).read()
    for a,b in reps:
        assert s.count(a)==1,(name,s.count(a),a[:70]); s=s.replace(a,b)
    open(d+'/'+name,'w').write(s)
edit('proof.md',[
("With $J=n$ this answers the question with yes for every positive definite chiral hierarchy matrix with $m\\ge3$.",
"""With $J=n$ this answers the question with yes for every positive definite chiral hierarchy matrix with $m\\ge3$. For $m=1$, $n\\ge2$ the family of states is empty, because all homogeneous correlators vanish at large size (section 8).

**Size of the charge.** The question sets no bound on the common charge, and the theorem uses this. For $\\nu=2/5$ ($m=3$, $p_1=2$, $n=2$) we have $M=4$, $Y=20$, $l^0=(11,16)$, $l^1=(12,15)$, and the common charge is $27e/5$, while the smallest charge is $e/5$. See the remark on charge in section 8.

**Where the content lies.** At a large charge the lattice part is easy. By (5) below the correlators have different total degrees, so plain linear independence follows as soon as they are not zero. The substance is that they are not zero for arbitrarily large sizes, and that they are independent modulo derivatives."""),
("The charge $e\\,R\\cdot l^0/c$ found here is large, and it must be allowed to exceed the smallest charge.",
 "The charge $e\\,R\\cdot l^0/c$ found here is large, for example $27e/5$ at $\\nu=2/5$. With nonnegative hole vectors, for which every term of (2) is a polynomial, the common charge must be allowed to exceed the smallest charge $e/q$."),
("so it is $(0,1)$ and there is only one. The theorem holds","so it is $(0,1)$ and there is only one. Vectors with a negative entry give terms with poles at the hole, and we do not study whether such poles could cancel in the antisymmetrized sum. The theorem holds"),
])
edit('README.md',[
("**Result.** Yes. For every","**Result.** Yes for $m\\ge3$, and for $m=1$, $n\\ge2$ the class is empty because all homogeneous correlators vanish at large size. In detail, for every"),
("also modulo all derivatives and displacements of each other.\n","""also modulo all derivatives and displacements of each other.

**Size of the charge.** The question sets no bound on the charge, and the result uses this. The common charge is large: it is $27e/5$ at $\\nu=2/5$, where the smallest charge is $e/5$.
At the smallest charge the count can fail: at $\\nu=4/11$ there is only one nonnegative hole vector of charge $e/11$. The smallest charge that carries $n$ generators is open.
At a large charge the lattice part is easy, and plain linear independence follows from nonvanishing because the total degrees differ. The substance is the proof that the correlators do not vanish at arbitrarily large size, and their independence modulo derivatives.
"""),
("so this case is not a hierarchy state. The common charge cannot always be the smallest one: at $\\nu=4/11$ charge $e/11$ carries one generator only.",
 "so this case contains no state to which the question applies. With nonnegative hole vectors the common charge cannot always be the smallest one: at $\\nu=4/11$ only one such vector has charge $e/11$. At $\\nu=2/5$ the common charge of the construction is $27e/5$."),
("It evaluates the full antisymmetrized correlators from their definition, without using the walk.",
 """For claims 4 and 5 it evaluates the full antisymmetrized correlators from their definition, without using the walk.

- Claim 2 also compares the walk with the full polynomial. In 7 cases the leading coefficient, found by exact interpolation, equals the walk value times the smaller correlator, and all larger prefixes vanish.
- Claim 4 uses the families of the theorem, with derivative orders above the largest difference of total degrees. So rows of equal degree from all generators are compared.
- Claim 5 uses the theorem family once (4 electrons, $Y=20$) and three cases with smaller $Y$ (11 or 12) and 3 electrons. The smaller cases test the bound $\\kappa_j$, which does not depend on the choice of $Y$, and not the family of the theorem."""),
("about 10 seconds","about 25 seconds"),
])
# log: replace the shared stamp of the final block by times supported by the session record
s=open(d+'/log.md').read().rstrip('\n').split('\n')
head=[x for x in s if '06:35:54' not in x]; new=[x.split('UTC 2026 ',1)[1] for x in s if '06:35:54' in x]; assert len(new)==7
g=lambda k:next(x for x in new if x.startswith(k))
now=subprocess.check_output(['date','-u','+%a %b %d %H:%M:%S UTC %Y'],text=True).strip()
out=head+[
"- Note on times: entries with one shared time stamp were written together at the end of a work step. The entries of the final session below were first written with one stamp at 06:35:54. They now carry the time or the interval in which the step was done.",
"- Sat Dec 26 06:21:40 UTC 2026 final session started. Public issue search: no issue on this problem.",
"- Sat Dec 26 2026, between 06:21 and 06:30 UTC. "+g('found the block'),
"- Sat Dec 26 2026, between 06:21 and 06:30 UTC. "+g('dead end avoided'),
"- Sat Dec 26 2026, between 06:21 and 06:30 UTC. "+g('derivative orders'),
"- Sat Dec 26 2026, between 06:21 and 06:30 UTC. "+g('wrote the checker').replace(" for 3 to 9 electrons","")+" The case with 9 electrons was added at 06:30.",
"- Sat Dec 26 06:30:53 UTC 2026 second public issue search: no issue. After it, "+g('repeated the web search'),
"- Sat Dec 26 06:34:38 UTC 2026 full proof written.",
"- Sat Dec 26 2026, between 06:34 and 06:35 UTC. "+g('reread the proof'),
"- Sat Dec 26 06:35:54 UTC 2026 third public issue search: no issue. First version of all files finished.",
"- Sat Dec 26 06:52:21 UTC 2026 a review report on the first version found no fatal problem and listed points to fix. Public issue search: no issue.",
"- Sat Dec 26 2026, between 06:52 and 06:54 UTC. Checker extended. Claim 2 now tests the extraction lemma on full polynomials (7 cases). Claim 4 uses derivative orders above the largest degree gap (up to order 10, 6 to 9 electrons for three generators). Claim 5 includes the theorem family.",
"- Sat Dec 26 2026, between 06:52 and 06:54 UTC. The first run of the extended checker failed in claim 2. The cause was a badly chosen control with m = 1, where the smaller correlator is itself zero. Replaced by a control where it is not zero. All claims pass at 06:54.",
f"- {now} text changed. The size of the charge (27e/5 at filling 2/5), the failure of the count at the smallest charge at 4/11 for nonnegative hole vectors, the open smallest charge, and the empty case m = 1 are now in the result lines.",
]
open(d+'/log.md','w').write('\n'.join(out)+'\n')
r=json.load(open(d+'/summary.json'))
r['title']="For m>=3 every chiral hierarchy level n has n independent equal-charge holes, at a large common charge"
a="Yes, for every positive definite"; assert r['result'].startswith(a)
r['result']=("Yes for $m \\ge 3$, while for $m = 1$, $n \\ge 2$ the class is empty because the filling is above 1 and all homogeneous correlators vanish at large size. "
"The common charge is large, for example $27e/5$ at $\\nu = 2/5$. At the smallest charge the count can fail (at $\\nu = 4/11$ only one nonnegative hole vector has charge $e/11$), and the smallest charge that works is open. "
"In detail, let K be a positive definite chiral hierarchy matrix with odd parent $m \\ge 3$ and even $p_j \\ge 2$ at level $n \\ge 2$, and put $M = n p_1$, $Y = (m+n)M$, $V_a = Y + K_{aa} + a - 1$. "
"The hole vectors $l^j = V - K((M-j)e_1 + j e_2)$, $j = 0,...,n-1$, are nonnegative, lie in one class modulo $K Z^n$, have the same positive charge, and their spins differ by nonzero integers. "
"For group sizes $(M-j)e_1 + j e_2 + sR$, $s = 0,1,2,...$, where R is the vector of relative group sizes of the hierarchy state, the n correlators are polynomials with equal electron number and equal highest power. "
"At every s and every fixed hole position they are linearly independent, and none is a combination of the others together with derivatives of any order or displaced copies. "
"The key step is a proof that the signed sum over all tied orders of removing the electron with the highest power is a product of nonzero nested determinants.")
r['checker_note']="The proof is written for all parameters. An exact integer and modular program checks the lattice data for 720 families, the nonvanishing sum in 330 cases up to level 7, its agreement with the leading coefficient of the full polynomial in 7 cases, and full ranks of the correlators evaluated from their definition for 3 to 9 electrons with derivative orders above the degree gaps, with negative controls."
n=r['notes']
i=next(k for k,x in enumerate(n) if x.startswith("The common charge is large")); n[i]="The question sets no bound on the charge and the result uses this. The common charge is 27e/5 at filling 2/5, where the smallest charge is e/5. The proof gives any number J of generators at a charge that grows with J. The smallest charge with n generators stays open."
i=next(k for k,x in enumerate(n) if x.startswith("At filling 4/11")); n[i]="At filling 4/11 only one nonnegative hole vector has the smallest charge e/11, so with nonnegative vectors the common charge must be allowed to be larger."
i=next(k for k,x in enumerate(n) if x.startswith("Relations among")); n[i]="Relations among only the very highest hole derivatives are not treated. All derivatives up to an order that grows linearly with the electron number are independent. The question needs only independence modulo derivatives."
n.append("At a large charge the lattice part is easy, and plain independence follows from nonvanishing because the total degrees differ. The substance is nonvanishing at arbitrarily large size and independence modulo derivatives.")
assert len(r['title'])<=110
json.dump(r,open(d+'/summary.json','w'),indent=1)
E
python3 -I ../runs/edit3.py "$PWD" && python3 -I -c "
import json,re;r=json.load(open('summary.json'));print(len(r['title']),r['setup field'],r['claim'],len(re.findall(r'\. (?=[A-Z])',r['result']))+1)"
grep -n ';' README.md log.md sources.md summary.json proof.md | cut -c1-140; grep -lE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]' *; sed -n 11,30p log.md | cut -c1-170; tail -1 check_output.txt; ls
echo "Review fixes done 06:5x UTC Dec 26: checker claims 2,4,5,6 extended, charge and m=1 in headlines, log times corrected." >> ../notes.md

description:
Update proof, README, log and result file
````

### TOOL RESULT  2026-12-26T06:54:45

````
102 [setup value] full solution 8
- Note on times: entries with one shared time stamp were written together at the end of a work step. The entries of the final session below were first written with one st
- Sat Dec 26 06:21:40 UTC 2026 final session started. Public issue search: no issue on this problem.
- Sat Dec 26 2026, between 06:21 and 06:30 UTC. found the block structure of the tied removal orders for general n and p. The signed sum is a product of nested determinan
- Sat Dec 26 2026, between 06:21 and 06:30 UTC. dead end avoided: hole-free states fail at the last electrons of the walk. Choosing hole vectors for which all highest pow
- Sat Dec 26 2026, between 06:21 and 06:30 UTC. derivative orders: the lowering operator of the spin algebra is injective on positive weights. This gives independence up 
- Sat Dec 26 2026, between 06:21 and 06:30 UTC. wrote the checker. All six claims pass, including direct evaluation of the full correlators. The case with 9 electrons was
- Sat Dec 26 06:30:53 UTC 2026 second public issue search: no issue. After it, repeated the web search (four searches, two in the thorough mode, one for Zenodo and person
- Sat Dec 26 06:34:38 UTC 2026 full proof written.
- Sat Dec 26 2026, between 06:34 and 06:35 UTC. reread the proof step by step. Restated the lemma on coefficients of larger exponent sequences so that it also covers nega
- Sat Dec 26 06:35:54 UTC 2026 third public issue search: no issue. First version of all files finished.
- Sat Dec 26 06:52:21 UTC 2026 a review report on the first version found no fatal problem and listed points to fix. Public issue search: no issue.
- Sat Dec 26 2026, between 06:52 and 06:54 UTC. Checker extended. Claim 2 now tests the extraction lemma on full polynomials (7 cases). Claim 4 uses derivative orders abo
- Sat Dec 26 2026, between 06:52 and 06:54 UTC. The first run of the extended checker failed in claim 2. The cause was a badly chosen control with m = 1, where the smalle
- Sat Dec 26 06:54:45 UTC 2026 text changed. The size of the charge (27e/5 at filling 2/5), the failure of the count at the smallest charge at 4/11 for nonnegative hole v
ALL CLAIMS PASS
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
````

### TOOL CALL Bash  2026-12-26T06:54:46

````
command:
cd /WORK; D=$(mktemp -d); cp out/verify.py $D/; ( cd $D && python3 -I verify.py > o.txt; echo exit $? ); diff <(sed 's/\[[0-9]*s\]//' $D/o.txt) <(sed 's/\[[0-9]*s\]//' out/check_output.txt) && echo same; rm -r "$D"

description:
Rerun final checker in a clean folder and compare output

timeout:
200000
````

### TOOL RESULT  2026-12-26T06:55:07

````
exit 0
same
````

## ASSISTANT  2026-12-26T06:55:10

Done.
