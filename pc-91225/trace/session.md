# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91225. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-27T20:04:58 to 2026-12-27T21:12:13.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-27T20:04:58

[Instruction text removed. It starts the work on PC-91225 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-27T20:05:01

````
command:
cd /WORK/PC-9010965; date -u; ls -la . input out 2>/dev/null; wc *.md input/*; python3 -I /TOOLS/list_issues.py PC-9010965 | head -40; head -c 6000 notes_plan.md
````

### TOOL CALL Bash  2026-12-27T20:05:01

````
command:
cd /WORK/PC-9010965; head -c 9000 notes_statement.md; echo; echo =======; head -c 7000 notes_literature.md
````

### TOOL RESULT  2026-12-27T20:05:01

````
Sun Dec 27 20:05:01 UTC 2026
.:
total 140
drwxrwxr-x   7 user user  4096 Dec 27 20:04 .
drwxrwxr-x 932 user user 36864 Dec 27 20:04 ..
drwxrwxr-x   2 user user  4096 Dec 27 19:54 __pycache__
-rw-rw-r--   1 user user  5342 Dec 27 19:55 notes_statement.md
-rw-rw-r--   1 user user  2653 Dec 27 19:54 cases.py
-rw-rw-r--   1 user user  9357 Dec 27 20:00 code_search.md
-rw-rw-r--   1 user user   759 Dec 27 19:54 crosscheck.py
drwxrwxr-x   6 user user  4096 Dec 27 20:03 dl
drwxrwxr-x   2 user user  4096 Dec 27 19:52 input
-rw-rw-r--   1 user user  1197 Dec 27 19:54 lin.py
drwxrwxr-x   2 user user  4096 Dec 27 19:55 out
-rw-rw-r--   1 user user  2825 Dec 27 19:55 notes_plan.md
-rw-rw-r--   1 user user  4007 Dec 27 20:04 notes_literature.md
-rw-rw-r--   1 user user  1405 Dec 27 19:52 probe1.py
drwxrwxr-x   2 user user  4096 Dec 27 19:52 runs

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 27 19:52 .
drwxrwxr-x 7 user user 4096 Dec 27 20:04 ..
-rw-rw-r-- 1 user user    2 Dec 27 19:52 accepted_results.json
-rw-rw-r-- 1 user user 6473 Dec 27 19:52 problem.json
-rw-rw-r-- 1 user user  856 Dec 27 19:52 proposal_comments.md
-rw-rw-r-- 1 user user 6659 Dec 27 19:52 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 27 19:52 related_index.md
-rw-rw-r-- 1 user user    2 Dec 27 19:52 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 19:55 .
drwxrwxr-x 7 user user 4096 Dec 27 20:04 ..
-rw-rw-r-- 1 user user  800 Dec 27 20:04 log.md
-rw-rw-r-- 1 user user 1845 Dec 27 20:04 sources.md
   64  1064  5342 notes_statement.md
   67   256  9357 code_search.md
   48   512  2825 notes_plan.md
   31   652  4007 notes_literature.md
    0     1     2 input/accepted_results.json
    8   636  6473 input/problem.json
   14   140   856 input/proposal_comments.md
   85   748  6659 input/proposal_issue.md
    1    12    70 input/related_index.md
    0     1     2 input/related_issues.json
  475  6421 50142 total
0 issue(s) name PC-9010965
[setup line removed]

## Main target
Theorem. No unit vector in C^9 (spin 4) has all 27 probabilities |_a<m|psi>|^2 equal to 1/9 for a = x, y, z.
So no single ancilla-free spin-4 probe identifies the angle with certainty for all three axes.

## What counts as settled
A proof that covers the whole 8-dimensional phase torus, with an exact check (algebraic numbers or interval arithmetic) of the last finite cases.

## Routes
Route 1 (best, the preparation already carried it through, see notes_statement.md for the formulas)
1. Set u_k = 3 a_k, |u_k| = 1, u_4 = 1, s_k = u_k + u_(8-k), d_k = u_k - u_(8-k). Known or routine.
2. p(m)+p(-m) = 2/9 on x and y is a linear system in 10 real invariants. Rank 7. Exact, done in sympy.
   It gives |s_0|^2+|s_2|^2 = 4 and |s_1|^2+|s_3|^2 = 4.
3. Since |s_k|^2+|d_k|^2 = 4, this forces Re d_0 d_2* = +-Re s_0 s_2* and Re d_1 d_3* = +-Re s_1 s_3*. Done by hand.
4. The sign cases leave four families: A1, A2, B1, B2. A1 and B1 die by one-line inequalities. Done by hand.
5. A2 and B2: p(m)-p(-m) = 0 is a homogeneous real 8x4 linear system for (s_1, s_3). It has full column rank, so
   s_1 = s_3 = 0, against |s_1|^2+|s_3|^2 = 4. Checked in floating point only. The exact version is routine.
Open steps: none.

Route 2: interval branch and bound on the phases, helped by steps 2 and 3. Routine, a backup.
Route 3: sum-of-squares or Groebner certificate. Routine in principle, not needed.

## Probe
[... 1356 more characters cut ...]
````

### TOOL RESULT  2026-12-27T20:05:01

````
# Brief: no perfect quantum protractor for spin 4

## Statement (from input/proposal_issue.md)
Basis |m>, m = -4..4. J_z|m> = m|m>, J_+|m> = sqrt((4-m)(5+m))|m+1>, J_x = (J_+ + J_-)/2, J_y = (J_+ - J_-)/(2i).
"Find a unit vector |psi> or prove none exists such that, for each a, the nine states exp(-2 pi i l J_a/9)|psi>, l = 0..8, form an orthonormal basis."
Equivalent: |_a<m|psi>|^2 = 1/9 for all 27 pairs (a,m). Success for nonexistence: an analytic proof covering the entire phase domain, or an
exact certificate. "A numerical search alone cannot exclude an exact solution."
Equivalent system in the issue: psi = sum_k w_k |4-k>/(3 sqrt(B_k)), B_k = C(8,k), K_r(k) = [t^r](1-t)^k(1+t)^(8-k), w_0 = 1,
|w_k|^2 = B_k, |sum_k K_r(k) q^k w_k|^2 = 256 B_r for r = 0..8, q in {1,-i}.

## The bar
arXiv:2310.13045 (Quantum 8, 1459, 2024). Section 3.3: existence j = 1, 3/2, 3, nonexistence j = 1/2, 2, 5/2. Section 3.3.6 (cache lines 593-619):
numerics at 7/2, search above "may be inconclusive". Section 7 (line 1081) leaves j >= 4 open. Nothing newer found in three quick searches.

## Proof found in the preparation
Notation: u_k = 3<4-k|psi>, |u_k| = 1. Gauge u_4 = 1 (not w_0 = 1). For k = 0..3: s_k = u_k + u_(8-k), d_k = u_k - u_(8-k).
Write c(r,k) = K_r(k) sqrt(B_k)/sqrt(256 B_r), so the x amplitude (times 3) is sum_k c(r,k) u_k. For y put a factor i^k (up to conjugation) on u_k.
Reflection: K_r(8-k) = (-1)^r K_r(k), K_(8-r)(k) = (-1)^k K_r(k). The amplitudes for r and 8-r are E+O and E-O, with E from even k and O from odd k:
- x, r even: E = c0 s0 + c2 s2 + c4, O = c1 s1 + c3 s3.    x, r odd: E = c0 d0 + c2 d2, O = c1 d1 + c3 d3.
- y, r even: E = c0 s0 - c2 s2 + c4, O = i(c1 d1 - c3 d3).  y, r odd: E = c0 d0 - c2 d2, O = i(c1 s1 - c3 s3).
Conditions: |E|^2+|O|^2 = 1 (r = 0..4) and Re(E O*) = 0 (r = 0..3).

Step 1, linear part. Invariants: X_k = |s_k|^2 (so |d_k|^2 = 4-X_k), S02 = Re s0 s2*, D02 = Re d0 d2*, S13, D13 alike, P0 = Re s0, P2 = Re s2.
Put x = X0, y = X1, p = P2. The 10 equations have rank 7 and are equivalent to (exact, lin.py):
  X2 = 4-x, X3 = 4-y, P0 = sqrt70 (2-x)/28, S02 = -(3 sqrt70/35) p,
  D02 = (12 sqrt70/35) p - (4 sqrt7/7)(y-2),
  S13 = -(8 sqrt70/35) p + (3 sqrt7/7)(y-2) + (2 sqrt7/7)(x-2),
  D13 = -(8 sqrt70/35) p + (3 sqrt7/7)(y-2) - (2 sqrt7/7)(x-2).

Step 2, sign lemma. u_k = exp(i(A+a)), u_(8-k) = exp(i(A-a)) gives s_k = 2 cos(a) e^(iA), d_k = 2i sin(a) e^(iA). So S02^2 = X0 X2 cos^2(A0-A2) and
D02^2 = (4-X0)(4-X2) cos^2(A0-A2). With X2 = 4-X0 these are equal. Hence D02 = +-S02, and likewise D13 = +-S13.

Step 3, cases.
- D13 = S13 gives x = 2, so P0 = 0, s0 = +-i sqrt2, |s2|^2 = 2, S02^2 = 2(2-p^2) = (18/35)p^2, so p^2 = 35/22.
  - A1, D02 = S02: y-2 = (3 sqrt10/4)p, (y-2)^2 = 8.95 > 4. Impossible.
  - A2, D02 = -S02: y-2 = (9 sqrt10/20)p, y = 2 +- 1.7949. Goes to step 4.
- D13 = -S13 gives p = (15/(8 sqrt10))(y-2). D02 = S02 needs p = (4/(3 sqrt10))(y-2), D02 = -S02 needs p = (20/(9 sqrt10))(y-2).
  Both force p = 0, y = 2, S02 = D02 = 0. Since s0 = 0 would need x = 0 and P0 = sqrt70/14, s0 is not 0.
  - B1, s2 = 0: x = 4, d0 = 0, |d2| = 2, |s1|^2 = |s3|^2 = 2. The y cross terms at r = 1, 3 make s1 and s3 real multiples of d2
    (coefficient minor c(1,1)c(3,3)-c(1,3)c(3,1) = -1/4), so |S13| = 2. Step 1 gives S13 = 4 sqrt7/7 = 1.512. Contradiction.
  - B2, s2 not 0: Re s2 = 0 and S02 = 0 force s0 real, so P0^2 = x, (70/784)(2-x)^2 = x, x^2 - 15.2x + 4 = 0, x = 7.6 - sqrt(53.76) = 0.2679
    (the other root exceeds 4). Goes to step 4.

Step 4, cross terms. d1 = i t1 s1, d3 = i t3 s3 with t1 = +-sqrt((4-y)/y), t3 = +-sqrt(y/(4-y)). S13 is not 0 in A2 and B2, so t1 t3 = +1 in A2 and
-1 in B2. E is fixed up to signs. The 8 equations Re(E O*) = 0 are real linear and homogeneous in (Re s1, Im s1, Re s3, Im s3). The 8x4 matrix has rank 4
in every sign case (smallest singular value 0.234 in A2, 0.309 in B2), so s1 = s3 = 0, against X1+X3 = 4. QED once the rank is exact.

## What is left to do
1. Make step 4 exact: one non
[... 5357 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T20:05:04

````
command:
cd /WORK/PC-9010965; cat input/proposal_issue.md input/proposal_comments.md; cat lin.py cases.py crosscheck.py probe1.py; cat out/log.md out/sources.md; ls runs dl; python3 -c "import numpy,sympy,mpmath,sys,scipy;print(sys.version,numpy.__version__,sympy.__version__,mpmath.__version__,scipy.__version__)"; python3 -I -c 1; grep -o '"[a-z_]*issue": [^,]*' input/problem.json
````

### TOOL RESULT  2026-12-27T20:05:05

````
# [New problem] Does a perfect quantum protractor exist for spin 4?

### Field

Quantum estimation and quantum metrology — single-shot rotation sensing

### Statement

Prepare one pure spin-4 probe in $\mathbb C^9$ without an ancilla. A device rotates it once about one of three fixed orthogonal axes $`a\in\lbrace x,y,z\rbrace`$ through an angle $2\pi\ell/9$, where $\ell=0,\ldots,8$. After the rotation, the device tells you the axis. You may choose the measurement according to that axis. **Can a single initial state identify the angle with certainty for all three axes?**

In units $\hbar=1$, let $|m\rangle$ for $m=-4,\ldots,4$ be an orthonormal basis. Define

```math
J_z|m\rangle=m|m\rangle,\qquad
J_+|m\rangle=\sqrt{(4-m)(5+m)}\,|m+1\rangle\quad(m<4),
\qquad J_+|4\rangle=0,
```

with $`J_-=J_+^\dagger`$, $`J_x=(J_++J_-)/2`$ and $`J_y=(J_+-J_-)/(2i)`$. Find a unit vector $|\psi\rangle$ or prove none exists such that, for **each** $a$, the nine states

```math
e^{-2\pi i\ell J_a/9}|\psi\rangle,\qquad \ell=0,\ldots,8,
```

form an orthonormal basis. There is no orthogonality requirement between different axes.

Equivalently, for normalized $J_a$ eigenvectors $|m\rangle_a$, require $|{}_a\langle m|\psi\rangle|^2=1/9$ for all 27 pairs $(a,m)$. Indeed, the overlaps with the eight nonidentity rotations are the nonconstant discrete Fourier coefficients of the nine probabilities. Their vanishing is equivalent to uniformity [1, Proposition 1].

### Best known result

Piotrak et al. [1, 3 September 2024, §§3 and 7] show that any two axes admit a common optimal probe. For three axes they prove existence at $j=1,3/2,3$ and nonexistence at $j=1/2,2,5/2$. They report numerical evidence at $7/2$ and an inconclusive search at higher spins. They explicitly leave $j\geq4$ open. This question isolates the first spin in that range.

The accompanying calculation gives one spin-4 probe with certified success greater than $0.99388$ for **every** axis and angle using an axis-dependent Fourier measurement. It also checks an exact two-axis probe that misses four outcomes on the third axis. Neither benchmark decides perfect discrimination.

### Why it matters

Nine is the maximum number of perfectly distinguishable outputs in this Hilbert space. The question asks whether learning the axis only at readout costs anything at that limit [1, §5.2]. A negative answer would force a strictly positive worst-case error even after optimizing the probe and all three measurements, by compactness.

### How an answer can be checked

Here is an equivalent system with integer coefficients. Set $B_k=\binom{8}{k}$ and $`K_r(k)=[t^r](1-t)^k(1+t)^{8-k}`$, where $[t^r]$ extracts a coefficient. Write $`|\psi\rangle=\sum_{k=0}^8 w_k|4-k\rangle/(3\sqrt{B_k})`$ and fix the global phase by $w_0=1$. Check

```math
|w_k|^2=B_k\quad(0\le k\le8),\qquad
\left|\sum_{k=0}^8 K_r(k) q^k w_k\right|^2=256 B_r
\quad(0\le r\le8,\ q\in\{1,-i\}).
```

The last two transforms give the $x$ and $y$ probabilities after division by $9\cdot256 B_r$. Their derivation is in the materials. Splitting the eight free complex numbers into real and imaginary parts leaves only quadratic equations in 16 real variables.

For existence, exact algebraic coordinates or a certified existence proof suffice. For nonexistence, one possible certificate for the real equations $f_s=0$ is a polynomial identity $`-1=\sum_j h_j^2+\sum_s g_s f_s`$ with real algebraic coefficients. A checker can substitute coordinates or expand the identity exactly. An analytic proof covering the entire phase domain is equally valid. A numerical search alone cannot exclude an exact solution.

### Sources

[1] Michał Piotrak, Marek Kopciuch, Arash Dezhang Fard, Magdalena Smolis, Szymon Pustelny and Kamil Korzekwa, [Perfect quantum protractors](https://doi.org/10.22331/q-2024-09-03-1459), *Quantum* **8**, 1459 (2024). [Journal PDF](https://quantum-journal.org/papers/q-2024-09-03-1459/pdf/) · [arXiv:2310.13045v2](https://arxiv.org/abs/2310.13045v2
[... 12309 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T20:05:05

````
command:
P="python3 -I /TOOLS/read_paper.py 2310.13045"; $P --lines 203-231; echo ----; $P --lines 389-460; echo ----; $P --lines 591-622; echo ---; $P --lines 1073-1090
````

### TOOL RESULT  2026-12-27T20:05:05

````
203: ### 3.2 Optimal quantum protractors of rank 2
  204: 
  205: We now proceed to proving the existence of optimal quantum protractors of rank 2 in Hilbert spaces ${\cal H}_{j}$ for all $j$. From Proposition 1 , we know that in order for $\ket{\psi}\in{\cal H}_{j}$ to be an optimal quantum protractor with respect to axes $\hat{\bm{n}}$ and $\hat{\bm{m}}$, it has to satisfy the following:
  206: 
  207: $\displaystyle\ket{\psi}$
  208: $\displaystyle=\frac{1}{\sqrt{2j+1}}\sum_{m=-j}^{j}e^{i\phi_{m}}\ket{j,m}_{\hat{\bm{n}}}$
  209: 
  210: $\displaystyle=\frac{1}{\sqrt{2j+1}}\sum_{m=-j}^{j}e^{i\varphi_{m}}\ket{j,m}_{\hat{\bm{m}}}.$
  211: 
  212: (17)
  213: 
  214: In other words, we are looking for a state that is a uniform superposition of all basis states for two different bases, the eigenbases of $\hat{\boldsymbol{n}}\cdot{\boldsymbol{J}}$ and $\hat{\boldsymbol{m}}\cdot{\boldsymbol{J}}$. Luckily for us, this problem was investigated in the past in a different context, and so we can employ the following result from Refs. [ 10 , 11 ] .
  215: 
  216: ###### Theorem 1 (Theorem 1 of Ref. [ 10 ] ) .
  217: 
  218: For any two bases $\{\ket{a_{n}}\}$ and $\{\ket{b_{n}}\}$ of a $d$-dimensional Hilbert space there exist at least $2^{d-1}$ states $\ket{\psi}$ that are unbiased in both bases, i.e.:
  219: 
  220: $\forall n:\quad|\braket{a_{n}|\psi}|^{2}=|\braket{b_{n}|\psi}|^{2}=\frac{1}{d}.$
  221: 
  222: (18)
  223: 
  224: The above then straightforwardly leads to the following corollary:
  225: 
  226: ###### Corollary 1 .
  227: 
  228: In every Hilbert space ${\cal H}_{j}$, there exist at least $4^{j}$ optimal quantum protractors with respect to any two axes and so, in particular, there exist optimal quantum protractors of rank 2.
  229: 
  230: We will provide examples of optimal quantum protractors of rank 2 in the next section while discussing the existence of perfect quantum protractors.
  231: 
----
  389: Using the above, we get
  390: 
  391: $\displaystyle|\!\braket{\psi|\!\uparrow}_{x}\!|^{2}+|\!\braket{\psi|\!\downarrow}_{x}\!|^{2}=$
  392: $\displaystyle\frac{2-a-b}{5},$
  393: 
  394: (36a)
  395: 
  396: $\displaystyle|\!\braket{\psi|\!\uparrow}_{y}\!|^{2}+|\!\braket{\psi|\!\downarrow}_{y}\!|^{2}=$
  397: $\displaystyle\frac{2-a+b}{5},$
  398: 
  399: (36b)
  400: 
  401: where
  402: 
  403: $a=\cos(\phi_{\Uparrow}-\phi_{\Downarrow}),\quad b=\cos(\phi_{\uparrow}-\phi_{\downarrow}).$
  404: 
  405: (37)
  406: 
  407: Since we want to enforce uniform distributions and as the only way for $a+b$ and $a-b$ to vanish simultaneously is $a=b=0$, we get four cases
  408: 
  409: $\phi_{\downarrow}=\phi_{\uparrow}\pm\pi/2,\quad\phi_{\Downarrow}=\phi_{\Uparrow}\pm\pi/2,$
  410: 
  411: (38)
  412: 
  413: which we will denote by $C_{\pm\pm}$ and analyse one by one.
  414: 
  415: For $C_{++}$ we have
  416: 
  417: $\displaystyle\!\!|\!\braket{\psi|\!\downarrow}_{x}\!|^{2}\!-\!|\!\braket{\psi|\!\uparrow}_{y}\!|^{2}=$
  418: $\displaystyle\frac{2}{5}\cos(\phi_{\Uparrow}-\phi_{\uparrow}),$
  419: 
  420: (39)
  421: 
  422: leading to $\phi_{\uparrow}=\phi_{\Uparrow}\pm\pi/2$. In either case, additionally enforcing
  423: 
  424: $|\!\braket{\psi|0}_{x}\!|=|\!\braket{\psi|0}_{y}\!|\quad\text{and}\quad|\!\braket{\psi|\!\Uparrow}_{x}\!|=|\!\braket{\psi|\!\Downarrow}_{x}\!|$
  425: 
  426: (40)
  427: 
  428: leads to a set of two contradictory equations
  429: 
  430: $\cos\phi_{\Uparrow}=\sin\phi_{\Uparrow}\quad\text{and}\quad\cos\phi_{\Uparrow}=-\sin\phi_{\Uparrow}.$
  431: 
  432: (41)
  433: 
  434: For $C_{+-}$ we have
  435: 
  436: $\displaystyle\!\!|\!\braket{\psi|\!\uparrow}_{x}\!|^{2}\!-\!|\!\braket{\psi|\!\downarrow}_{y}\!|^{2}=$
  437: $\displaystyle\frac{2}{5}\sin(\phi_{\Uparrow}-\phi_{\uparrow}),$
  438: 
  439: (42)
  440: 
  441: leading to $\phi_{\uparrow}=\phi_{\Uparrow}$ or $\phi_{\uparrow}=\phi_{\Uparrow}+\pi$. In either case, enforcing Eq. ( 40 ) leads again to a set of contradictory equations from Eq. 
[... 11162 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T20:06:54

````
command:
cd /WORK/PC-9010965; mkdir -p out/src out/runs
cat > notes.md <<'E'
# notes (2026-12-27 session)
Short proof found by hand (supersedes 4 cases of plan): polar form s_k=2cos(a_k)f_k, d_k=2i sin(a_k)f_k. X0+X2=4, X1+X3=4.
Odd-r cross terms (x,y, r=1,3) = 4x4 linear system in Re(g* f1), Re(g* f3), g=d0/i,d2/i. det ~ 9s^4+2z s^2c^2+9c^4 >0 always
=> d0/i,d2/i perp f1,f3 => f1=+-f3=f, d0,d2 in fR. d2=0: x=0 vs P0. d0=0: |S13|=2 vs 4/sqrt7. generic: s0,s2 in ifR,
even-r x cross terms => Re f=0 => s0,s2 real => P0=-3sqrt70/35 <0 vs P0=sqrt70(2-18/35)/28>0. QED
E
cat > out/src/derive.py <<'E'
import sympy as sp
from sympy import sqrt, Rational as Q, binomial as B
t=sp.symbols('t')
K=lambda r,k: sp.Poly(sp.expand((1-t)**k*(1+t)**(8-k)),t).coeff_monomial(t**r)
print([[K(r,k) for k in range(5)] for r in range(5)])
c,s,z=sp.symbols('c s zeta',real=True)
r7=sqrt(7)
# unknown a1,b1,a3,b3 ; E=(e0,e2) on g0,g2 ; O=(o1,o3) on f1,f3
def row(e0,e2,o1,o3): return [e0*o1,e2*o1,e0*o3,e2*o3]
M=sp.Matrix([row(1,r7,3*s,r7*z*c),row(r7,-1,r7*s,-3*z*c),row(1,-r7,3*c,-r7*s),row(r7,1,r7*c,3*s)])
D=sp.expand(M.det()); print('det',sp.factor(D)); print(sp.factor(D.subs(z,1)),'|',sp.factor(D.subs(z,-1)))
# general a1,a3
c1,s1,c3,s3=sp.symbols('c1 s1 c3 s3')
G=sp.Matrix([row(1,r7,3*s1,r7*s3),row(r7,-1,r7*s1,-3*s3),row(1,-r7,3*c1,-r7*c3),row(r7,1,r7*c1,3*c3)])
print('general det',sp.factor(sp.expand(G.det())))
print('M M^T eigen numeric check'); 
import numpy as np
f=sp.lambdify((c,s,z),M)
for zz in (1,-1): print(zz,min(np.linalg.svd(np.array(f(np.cos(a),np.sin(a),zz),float),compute_uv=0)[-1] for a in np.linspace(0,np.pi,2001)))
# LP: sparse combos of the 10 symmetric equations giving each relation
import sys; sys.path.insert(0,'.')
from lin import eqs,v,X0,X1,X2,X3,S02,D02,S13,D13,P0,P2
A,b=sp.linear_eq_to_matrix(eqs,v)
An=np.array(A,float); bn=np.array(b,float).ravel()
s70=sqrt(70)
T={'X0+X2-4':X0+X2-4,'X1+X3-4':X1+X3-4,'P0':P0-s70*(2-X0)/28,'S02':S02+3*s70/35*P2,
'D02':D02-12*s70/35*P2+4*r7/7*(X1-2),'S13':S13+8*s70/35*P2-3*r7/7*(X1-2)-2*r7/7*(X0-2),'D13':D13+8*s70/35*P2-3*r7/7*(X1-2)+2*r7/7*(X0-2)}
from scipy.optimize import linprog
for n,e in T.items():
    a,bb=sp.linear_eq_to_matrix([e],v); a=np.array(a,float).ravel(); bb=float(bb[0])
    Aeq=np.vstack([An.T,bn]); r=linprog(np.ones(20),A_eq=np.hstack([Aeq,-Aeq]),b_eq=np.r_[a,bb],bounds=(0,None))
    w=r.x[:10]-r.x[10:]; lam2=np.linalg.lstsq(Aeq,np.r_[a,bb],rcond=None)
    print(n,'l1 %.4f'%r.fun,'l2 %.4f'%np.linalg.norm(lam2[0]),'resid %.1e'%np.linalg.norm(Aeq@w-np.r_[a,bb]),'combo (x0,y0,x1,y1..)',[str(sp.nsimplify(q,[r7,sqrt(10),s70],tolerance=1e-9)) for q in w])
E
export PYTHONPATH=$PWD; python3 out/src/derive.py
````

### TOOL RESULT  2026-12-27T20:06:55

````
[[1, 1, 1, 1, 1], [8, 6, 4, 2, 0], [28, 14, 4, -2, -4], [56, 14, -4, -6, 0], [70, 0, -10, 0, 6]]
det 448*(9*c**4*zeta**2 + 2*c**2*s**2*zeta + 9*s**4)
448*(3*c**2 - 4*c*s + 3*s**2)*(3*c**2 + 4*c*s + 3*s**2) | 448*(9*c**4 - 2*c**2*s**2 + 9*s**4)
general det 448*(9*c1**2*s3**2 + 2*c1*c3*s1*s3 + 9*c3**2*s1**2)
M M^T eigen numeric check
1 4.0
-1 3.9999999999999987
X0+X2-4 l1 7.4667 l2 2.7417 resid 1.1e-15 combo (x0,y0,x1,y1..) ['0', '0', '-16/15', '-16/15', '8/5', '8/5', '0', '0', '16/15', '16/15']
X1+X3-4 l1 8.0000 l2 2.9104 resid 0.0e+00 combo (x0,y0,x1,y1..) ['0', '0', '-2', '2', '0', '0', '-2', '2', '0', '0']
P0 l1 3.8247 l2 1.6114 resid 2.0e-15 combo (x0,y0,x1,y1..) ['0', '0', '-13*sqrt(10)/11 - 41*sqrt(7)/55 - 14/55 + 42*sqrt(70)/55', '-13*sqrt(10)/11 - 41*sqrt(7)/55 - 14/55 + 42*sqrt(70)/55', '-8*sqrt(70)/105', '-8*sqrt(70)/105', '0', '0', '-sqrt(70)/5 + 7/65 + 41*sqrt(7)/130 + sqrt(10)/2', '-sqrt(70)/5 + 7/65 + 41*sqrt(7)/130 + sqrt(10)/2']
S02 l1 2.4190 l2 1.6594 resid 1.7e-16 combo (x0,y0,x1,y1..) ['0', '0', '0', '0', '0', '0', '0', '0', '-16*sqrt(7)/35', '16*sqrt(7)/35']
D02 l1 16.4793 l2 6.0327 resid 1.8e-15 combo (x0,y0,x1,y1..) ['-16*sqrt(7)/35', '-31*sqrt(10)/21 - 11*sqrt(7)/21 - 8/21 + 7*sqrt(70)/6', '0', '0', '4*sqrt(7)/7', '-8*sqrt(7)/7', '-8*sqrt(7)/5', '24*sqrt(7)/35', '0', '-18*sqrt(7)/35']
S13 l1 9.3987 l2 4.0316 resid 5.3e-16 combo (x0,y0,x1,y1..) ['-100*sqrt(10)/213 + 10*sqrt(70)/213 + 196/213 + 145*sqrt(7)/213', '0', '0', '-17*sqrt(70)/8 - 9*sqrt(10)/8 + 21/4 + 23*sqrt(7)/4', '-32*sqrt(70)/41 - 22*sqrt(7)/41 - 26/41 + 71*sqrt(10)/41', '-31*sqrt(10)/21 - 9*sqrt(7)/7 - 8/21 + 7*sqrt(70)/6', '-23*sqrt(7)/4 - 21/4 + 9*sqrt(10)/8 + 17*sqrt(70)/8', '0', '-61*sqrt(7)/105', '-25*sqrt(10)/51 + 19*sqrt(7)/204 + 5*sqrt(70)/102 + 49/51']
D13 l1 9.3987 l2 4.0316 resid 1.0e-15 combo (x0,y0,x1,y1..) ['0', '-145*sqrt(7)/213 - 196/213 - 10*sqrt(70)/213 + 100*sqrt(10)/213', '-23*sqrt(7)/4 - 21/4 + 9*sqrt(10)/8 + 17*sqrt(70)/8', '0', '-7*sqrt(70)/6 + 8/21 + 9*sqrt(7)/7 + 31*sqrt(10)/21', '-71*sqrt(10)/41 + 26/41 + 22*sqrt(7)/41 + 32*sqrt(70)/41', '0', '-17*sqrt(70)/8 - 9*sqrt(10)/8 + 21/4 + 23*sqrt(7)/4', '-49/51 - 5*sqrt(70)/102 - 19*sqrt(7)/204 + 25*sqrt(10)/51', '61*sqrt(7)/105']
````

### TOOL CALL Bash  2026-12-27T20:08:07

````
command:
cd /WORK/PC-9010965; date -u
cat >> notes.md <<'E'
Verified exactly (out/src/derive.py): det = 448(9c^4+2z c^2s^2+9s^4). d0=0 case alternative: even rows => rho1^2+sig1^2=28 vs 4.
Plan B/extra: SOS certificate on torus. basis u_k u_l^* (73). F=sum_{x,y}(9p-1)^2 >= gamma => second proof + gap. Same for j=9/2,5,...
Gap: S_a=(sum sqrt p)^2/9=cos^2(theta_a); angle triangle ineq => for phase vector u: ||w-1||^2<=36 eta; so (2+k)k>=sqrt(gamma/2), eta>=k^2/36.
E
for P in python3 /TOOLS/python3; do for m in cvxpy scs clarabel mosek cvxopt torch picos gmpy2 flint numba ecos osqp; do $P -c "import $m;print('$P'[-30:],'$m',$m.__version__ if hasattr($m,'__version__') else '')" 2>/dev/null; done; done; which csdp sdpa julia octave sage; nproc; uptime
````

### TOOL RESULT  2026-12-27T20:08:09

````
Sun Dec 27 20:08:07 UTC 2026
python3 torch 2.6.0
python3 gmpy2 2.3.1
python3 numba 0.67.0
1
 20:08:09 up 26 days, 21:18,  4 users,  load average: 8.18, 5.76, 4.86
````

### TOOL CALL Bash  2026-12-27T20:08:39

````
command:
cd /WORK/PC-9010965
cat > out/src/sos.py <<'E'
"""Level-2 sum-of-squares bound for F(u) = sum over x and y of (d p - 1)^2 on the torus |u_k| = 1, d = 2j+1.
Largest gamma with F - gamma = v^* G v modulo |u_k|=1, v = (1, u_k conj(u_l)), G PSD, block diagonal in (k-l) mod 4.
Solver: alternating directions for the semidefinite pair, the constraint matrix has orthogonal rows.
usage: sos.py d iterations [outfile]"""
import sys, numpy as np, time
from math import comb
def kraw(d):
    n=d-1
    C=np.zeros((d,d))
    for r in range(d):
        for k in range(d):
            K=sum((-1)**i*comb(k,i)*comb(n-k,r-i) for i in range(0,r+1))
            C[r,k]=K*(comb(n,k)/(2.0**n*comb(n,r)))**.5
    return C
def build(d,merge=True):
    C=kraw(d); basis=[[] for _ in range(4)]
    basis[0].append((0,0))
    for k in range(d):
        for l in range(d):
            if k!=l: basis[(k-l)%4].append((k,l))
    cls={}; blocks=[]; Fm={}
    def key(a,b):
        # monomial conj(v_a) v_b, v_(k,l) = u_k conj(u_l)
        e=[0]*d
        if a!=(0,0): e[a[0]]-=1; e[a[1]]+=1
        if b!=(0,0): e[b[0]]+=1; e[b[1]]-=1
        c=[tuple(e)]
        if merge:
            r=e[::-1]; c+= [tuple(-x for x in e),tuple(r),tuple(-x for x in r)]
        return min(c)
    idx=[];G0=[]
    for q in range(4):
        B=basis[q]; n=len(B); I=np.zeros((n,n),int)
        Q=np.array([[C[r,k]*C[r,l] if (k,l)!=(0,0) else 0. for (k,l) in B] for r in range(d)])
        G0.append(2*Q.T@Q)
        for i in range(n):
            for j in range(n): I[i,j]=cls.setdefault(key(B[i],B[j]),len(cls))
        idx.append(I)
    return basis,idx,G0,len(cls),cls
def solve(d,iters,merge=True,verbose=True,tol=1e-9):
    basis,idx,G0,nc,cls=build(d,merge)
    zero=cls[tuple([0]*d)]
    flat=[I.ravel() for I in idx]
    cnt=sum(np.bincount(f,minlength=nc) for f in flat).astype(float)
    A=lambda X: sum(np.bincount(f,weights=x.ravel(),minlength=nc) for f,x in zip(flat,X))
    b=A(G0)            # class 0 free: total diagonal = b0 - gamma
    mask=np.ones(nc,bool); mask[zero]=False
    n=[len(B) for B in basis]
    X=[g.copy() for g in G0]; S=[np.eye(k) for k in n]; I=[np.eye(k) for k in n]; mu=1.0
    t=time.time()
    for it in range(1,iters+1):
        # dual slack S = I - A^T y >= 0
        rhs=A([i-s for i,s in zip(I,S)])+mu*(b-A(X))
        y=np.where(mask,rhs/cnt,0)
        pd=0;nx=0;dd=0
        for q in range(4):
            Aty=y[idx[q]]; V=I[q]-Aty-mu*X[q]
            w,U=np.linalg.eigh((V+V.T)/2)
            pos=w>0
            Sn=(U[:,pos]*w[pos])@U[:,pos].T
            Xn=(Sn-V)/mu
            X[q]=X[q]+1.6*(Xn-X[q]); S[q]=Sn
            dd+=np.linalg.norm(I[q]-Aty-Sn)**2
        res=(b-A(X))*mask; pr=np.linalg.norm(res/np.sqrt(cnt)); dr=dd**.5
        if it%50==0:
            if pr<dr/5: mu*=1.3 if False else 1/1.0
        if it%100==0:
            # balance
            nX=np.sqrt(sum(np.linalg.norm(x)**2 for x in X)); nS=np.sqrt(sum(np.linalg.norm(x)**2 for x in S))
            if pr/nX>3*dr/nS: mu*=1.5
            elif dr/nS>3*pr/nX: mu/=1.5
        gp=b[zero]-sum(np.trace(x) for x in X); gd=b[zero]-(b*mask)@y
        if verbose and it%(max(1,iters//6))==0: print('  it',it,'gamma primal %.8f dual %.8f pr %.1e dr %.1e mu %.2g t %.0f'%(gp,gd,pr,dr,mu,time.time()-t),flush=True)
        if max(pr,dr)<tol: break
    return gp,gd,pr,dr,X,basis,idx,b,zero,cnt,S,cls
if __name__=="__main__":
    d=int(sys.argv[1]); r=solve(d,int(sys.argv[2]))
    print('d',d,'j',(d-1)/2,'blocks',[len(B) for B in r[5]],'classes',len(r[7]),'GAMMA %.8f %.8f pr %.1e dr %.1e'%r[:4],flush=True)
    if len(sys.argv)>3: np.savez_compressed(sys.argv[3],*r[4])
E
export OMP_NUM_THREADS=1
for d in 3 4 5 6 7 8 9 10 11 12 13; do timeout 500 python3 -I out/src/sos.py $d 6000 > runs/sos$d.log 2>&1 & done; wait; tail -qn1 runs/sos*.log; tail -3 runs/probe1.log; grep -o "^j [0-9.]* min [^ ]*" runs/probe1.log
````

### TOOL RESULT  2026-12-27T20:08:40

````
[1]   Done                    timeout 500 python3 -I out/src/sos.py $d 6000 > runs/sos$d.log 2>&1
[2]   Done                    timeout 500 python3 -I out/src/sos.py $d 6000 > runs/sos$d.log 2>&1
[3]   Done                    timeout 500 python3 -I out/src/sos.py $d 6000 > runs/sos$d.log 2>&1
[4]   Done                    timeout 500 python3 -I out/src/sos.py $d 6000 > runs/sos$d.log 2>&1
[5]   Done                    timeout 500 python3 -I out/src/sos.py $d 6000 > runs/sos$d.log 2>&1
[7]   Done                    timeout 500 python3 -I out/src/sos.py $d 6000 > runs/sos$d.log 2>&1
[6]   Done                    timeout 500 python3 -I out/src/sos.py $d 6000 > runs/sos$d.log 2>&1
[8]   Done                    timeout 500 python3 -I out/src/sos.py $d 6000 > runs/sos$d.log 2>&1
[9]   Done                    timeout 500 python3 -I out/src/sos.py $d 6000 > runs/sos$d.log 2>&1
[10]-  Done                    timeout 500 python3 -I out/src/sos.py $d 6000 > runs/sos$d.log 2>&1
[11]+  Done                    timeout 500 python3 -I out/src/sos.py $d 6000 > runs/sos$d.log 2>&1
d 10 j 4.5 blocks [17, 25, 24, 25] classes 152 GAMMA 0.00000000 -0.00000000 pr 9.9e-10 dr 9.0e-10
d 11 j 5.0 blocks [21, 30, 30, 30] classes 224 GAMMA 0.00000000 -0.00000000 pr 9.3e-10 dr 4.0e-10
d 12 j 5.5 blocks [25, 36, 36, 36] classes 313 GAMMA 0.00000000 -0.00000000 pr 9.7e-10 dr 9.4e-10
d 13 j 6.0 blocks [31, 42, 42, 42] classes 430 GAMMA 0.00000000 -0.00000000 pr 9.1e-10 dr 8.6e-10
d 3 j 1.0 blocks [1, 2, 2, 2] classes 3 GAMMA 0.00000000 -0.00000000 pr 7.5e-10 dr 6.2e-10
d 4 j 1.5 blocks [1, 4, 4, 4] classes 6 GAMMA 0.00000000 -0.00000000 pr 9.5e-10 dr 2.8e-10
d 5 j 2.0 blocks [3, 6, 6, 6] classes 13 GAMMA -0.00000000 0.00000000 pr 9.1e-10 dr 3.9e-10
d 6 j 2.5 blocks [5, 9, 8, 9] classes 22 GAMMA 0.00000000 -0.00000000 pr 8.7e-10 dr 9.4e-10
d 7 j 3.0 blocks [7, 12, 12, 12] classes 41 GAMMA 0.00000000 -0.00000000 pr 9.8e-10 dr 5.7e-10
d 8 j 3.5 blocks [9, 16, 16, 16] classes 66 GAMMA 0.00000000 -0.00000000 pr 5.4e-10 dr 9.6e-10
d 9 j 4.0 blocks [13, 20, 20, 20] classes 104 GAMMA 0.00000000 -0.00000000 pr 1.0e-09 dr 4.8e-10
 -0.1583  0.1134 -0.0892  0.1466 -0.2572  0.0665  0.2901 -0.3265  0.2146]
[1.025646 1.252795 1.448398 0.715601 0.948398 0.252795 1.525646 0.      ] [ 0.2146 -0.3265  0.2901  0.0665 -0.2572  0.1466 -0.0892  0.1134 -0.1583
 -0.1583  0.1134 -0.0892  0.1466 -0.2572  0.0665  0.2901 -0.3265  0.2146]
j 1 min 6.015064402310215e-30
j 1.5 min 5.817849176004962e-30
j 2 min 1.4732142857142858
j 2.5 min 0.6457368394913162
j 3 min 5.115269932292498e-29
j 3.5 min 4.788632213724423e-29
j 4 min 0.749480846554688
````

### TOOL CALL Bash  2026-12-27T20:09:26

````
command:
cd /WORK/PC-9010965
cat > out/src/sos2.py <<'E'
"""Sum-of-squares bound on the torus with symmetry reduction. F(u) = sum over x,y of (d p-1)^2, |u_k|=1.
basis: monomials u^e, sum e = 0. mode 'full': |e|_1 <= 4. mode 'gauge': degree <= 2 after setting the central phase to 1.
symmetries: charge sum k e_k mod 4, reversal e->rev e, conjugation e->-e.
usage: sos2.py d mode iterations [outfile]"""
import sys, itertools, time, numpy as np, scipy.sparse as sp
from math import comb
def kraw(d):
    n=d-1; C=np.zeros((d,d))
    for r in range(d):
        for k in range(d):
            C[r,k]=sum((-1)**i*comb(k,i)*comb(n-k,r-i) for i in range(r+1))*(comb(n,k)/(2.0**n*comb(n,r)))**.5
    return C
def monos(d,mode):
    E=set(); z=[0]*d
    def add(*pm):
        e=z[:]
        for k,s in pm: e[k]+=s
        E.add(tuple(e))
    R=range(d)
    add()
    for a in R:
        for b in R: add((a,1),(b,-1))
    if mode=='full':
        for a in R:
            for b in range(a,d):
                for c in R:
                    for f in range(c,d): add((a,1),(b,1),(c,-1),(f,-1))
    if mode=='gauge':
        m=(d-1)//2
        for a in R:
            for b in R: add((a,1),(b,1),(m,-1),(m,-1)); add((a,-1),(b,-1),(m,1),(m,1))
    return sorted(E)
def setup(d,mode):
    E=np.array(monos(d,mode),dtype=np.int64); k=np.arange(d); ch=(E@k)%4
    base=1<<4
    W=np.array([base**i for i in range(d)],dtype=object) if d>15 else np.array([base**i for i in range(d)],dtype=np.int64)
    enc=lambda e: e@W      # injective for |e_i|<8
    def canon(e): 
        r=e[...,::-1]; return np.minimum(np.minimum(enc(e),enc(-e)),np.minimum(enc(r),enc(-r)))
    ops={'i':lambda e:e,'r':lambda e:e[...,::-1],'n':lambda e:-e,'rn':lambda e:-e[...,::-1]}
    spaces=[(0,['i','r','n','rn'],1),(2,['i','r','n','rn'],1),(1,['i','rn'],2)]
    blocks=[]; ents=[]
    for q,H,mult in spaces:
        Eq=E[ch==q]
        can=np.stack([enc(ops[h](Eq)) for h in H]).min(0)
        rep=Eq[enc(Eq)==can]
        chars=[(1,1,1,1),(1,1,-1,-1),(1,-1,1,-1),(1,-1,-1,1)] if len(H)==4 else [(1,1),(1,-1)]
        fixed=np.stack([(ops[h](rep)==rep).all(1) for h in H])  # |H| x n
        for chi in chars:
            ok=np.ones(len(rep),bool)
            for a,h in enumerate(H):
                if chi[a]==-1: ok&=~fixed[a]
            R=rep[ok]; st=fixed[:,ok].sum(0)
            if len(R)==0: continue
            blocks.append(dict(q=q,H=H,chi=chi,mult=mult,R=R,st=st))
    keys=[]
    for B in blocks:
        R=B['R']; n=len(R); B['keys']=[]
        for h in B['H']:
            hf=ops[h](R)
            B['keys'].append(canon(hf[None,:,:]-R[:,None,:]).ravel())
        keys+=[np.unique(x) for x in B['keys']]
    U=np.unique(np.concatenate(keys)); nc=len(U)
    for B in blocks:
        n=len(B['R']); nrm=1/np.sqrt(np.outer(B['st'],B['st'])).ravel()
        rows=np.concatenate([np.searchsorted(U,x) for x in B['keys']])
        cols=np.tile(np.arange(n*n),len(B['H'])); val=np.concatenate([c*nrm for c in B['chi']])
        T=sp.csr_matrix((val,(rows,cols)),shape=(nc,n*n)); T.sum_duplicates(); T.eliminate_zeros()
        B['T']=T; B['Tt']=T.T.tocsr(); B['n']=n; del B['keys']
    # objective coefficients by class
    C=kraw(d); b=np.zeros(nc)
    prs=[(a,c) for a in range(d) for c in range(d) if a!=c]
    Z=np.zeros((len(prs),d),int)
    for i,(a,c) in enumerate(prs): Z[i,a]+=1; Z[i,c]-=1
    Q=np.array([[C[r,a]*C[r,c] for a,c in prs] for r in range(d)]); G=Q.T@Q
    cq=(Z@k)%4; dif=(cq[None,:]-cq[:,None])%4
    G=G*np.where(dif==0,2.,0.)
    ky=canon(Z[None,:,:]-Z[:,None,:]).ravel(); ii=np.searchsorted(U,ky)
    keep=G.ravel()!=0; b=np.bincount(ii[keep],weights=G.ravel()[keep],minlength=nc)
    zero=int(np.searchsorted(U,0)) if 0 in U else None
    return blocks,b,zero,U,E
def solve(d,mode,iters,tol=1e-8,verbose=True):
    t=time.time(); blocks,b,zero,U,E=setup(d,mode); nc=len(b)
    A=lambda X: sum(B['mult']*(B['T']@x.ravel()) for B,x in zip(blocks,X))
    cnt=sum(B['mult']*np.asarray(B['T'].multiply(B['T']).sum(1)).ravel() for B in blocks)
    mask=np.ones(nc,bool); mask[zero]=False
    I=[np.eye(B['n']) for B in blocks]
    if verbose: print('d',d,mode,'monomials',len(E),'blocks',[B['n'] for B in blocks],'classes',nc,'setup %.0fs'%(time.time()-t),'F mean',b[zero],flush=True)
    X=[0*i for i in I]; S=[i.copy() for i in I]; mu=1.0
    for it in range(1,iters+1):
        y=np.where(mask,(A([i-s for i,s in zip(I,S)])+mu*(b-A(X)))/cnt,0)
        dd=0
        for q,B in enumerate(blocks):
            Aty=(B['Tt']@y).reshape(B['n'],B['n']); V=I[q]-Aty-mu*X[q]
            w,Q=np.linalg.eigh((V+V.T)/2); pos=w>0
            Sn=(Q[:,pos]*w[pos])@Q[:,pos].T
            X[q]=X[q]+1.6*((Sn-V)/mu-X[q]); S[q]=Sn; dd+=B['mult']*np.linalg.norm(I[q]-Aty-Sn)**2
        if it%25==0:
            pr=np.linalg.norm(((b-A(X))*mask)/np.sqrt(cnt)); dr=dd**.5
            nX=1e-9+np.sqrt(sum(np.linalg.norm(x)**2 for x in X)); nS=np.sqrt(sum(np.linalg.norm(x)**2 for x in S))
            if it%100==0:
                if pr/nX>3*dr/nS: mu/=1.4
                elif dr/nS>3*pr/nX: mu*=1.4
            gp=b[zero]-sum(B['mult']*np.trace(x) for B,x in zip(blocks,X)); gd=b[zero]-(b*mask)@y
            if verbose and it%(max(25,iters//200*25))==0: print('  it',it,'gamma %.7f %.7f pr %.1e dr %.1e mu %.2g t %.0f'%(gp,gd,pr,dr,mu,time.time()-t),flush=True)
            if max(pr,dr)<tol: break
    return gp,gd,pr,dr,X,S,y,blocks,b,zero,U
if __name__=="__main__":
    d=int(sys.argv[1]); r=solve(d,sys.argv[2],int(sys.argv[3]))
    print('RESULT d',d,'j',(d-1)/2,sys.argv[2],'gamma %.8f dual %.8f pr %.1e dr %.1e'%r[:4],flush=True)
    if len(sys.argv)>4: np.savez_compressed(sys.argv[4],y=r[6],**{'X%d'%i:x for i,x in enumerate(r[4])})
E
for d in 5 6 7 8 9; do for m in gauge full; do timeout 560 python3 -I out/src/sos2.py $d $m 4000 > runs/sos2_${d}_$m.log 2>&1 & done; done; wait 2>/dev/null; for f in runs/sos2_*; do head -1 $f; tail -n1 $f; done

timeout:
600000
````

### TOOL RESULT  2026-12-27T20:10:09

````
d 5 full monomials 131 blocks [13, 9, 6, 9, 10, 7, 7, 10, 15, 15] classes 92 setup 0s F mean 7.21875
RESULT d 5 j 2.0 full gamma 2.44497804 dual 1.89975128 pr 3.9e-02 dr 5.5e-14
d 5 gauge monomials 41 blocks [5, 3, 1, 2, 3, 2, 2, 3, 5, 5] classes 25 setup 0s F mean 7.21875
RESULT d 5 j 2.0 gauge gamma 1.40905095 dual 1.40657791 pr 1.7e-03 dr 1.7e-14
d 6 full monomials 271 blocks [22, 18, 15, 18, 21, 15, 15, 21, 33, 30] classes 291 setup 0s F mean 9.218750000000002
RESULT d 6 j 2.5 full gamma 2.13467480 dual 1.53959939 pr 4.0e-02 dr 5.2e-12
d 6 gauge monomials 61 blocks [4, 3, 3, 3, 5, 4, 4, 5, 8, 5] classes 57 setup 0s F mean 9.218750000000002
RESULT d 6 j 2.5 gauge gamma 0.22712026 dual 0.21443407 pr 5.7e-03 dr 9.5e-13
d 7 full monomials 505 blocks [41, 34, 28, 34, 35, 29, 29, 35, 60, 60] classes 830 setup 0s F mean 11.0234375
RESULT d 7 j 3.0 full gamma 3.36036031 dual 2.39033044 pr 5.1e-02 dr 4.3e-09
d 7 gauge monomials 85 blocks [8, 6, 3, 4, 7, 5, 5, 7, 10, 10] classes 91 setup 0s F mean 11.0234375
RESULT d 7 j 3.0 gauge gamma 0.21020584 dual 0.15846902 pr 1.2e-02 dr 2.6e-14
d 8 full monomials 869 blocks [66, 59, 53, 59, 59, 49, 49, 59, 106, 102] classes 2149 setup 0s F mean 13.0234375
RESULT d 8 j 3.5 full gamma 4.16718722 dual 2.84819871 pr 5.9e-02 dr 2.5e-09
d 8 gauge monomials 113 blocks [6, 5, 5, 5, 9, 8, 8, 9, 16, 12] classes 196 setup 0s F mean 13.0234375
RESULT d 8 j 3.5 gauge gamma 0.00459368 dual 0.00029390 pr 1.8e-03 dr 3.6e-14
d 9 full monomials 1405 blocks [104, 93, 83, 93, 93, 83, 83, 93, 170, 170] classes 5091 setup 0s F mean 14.8739013671875
RESULT d 9 j 4.0 full gamma 5.47624615 dual 3.85368832 pr 6.5e-02 dr 3.4e-09
d 9 gauge monomials 145 blocks [12, 9, 5, 7, 11, 9, 9, 11, 18, 18] classes 247 setup 0s F mean 14.8739013671875
RESULT d 9 j 4.0 gauge gamma 0.10319273 dual 0.05306540 pr 1.1e-02 dr 5.2e-14
````

## ASSISTANT  2026-12-27T20:10:14

The relaxation already looks positive for j = 4, but the solver stalled because my penalty update moves in the wrong direction. I'll fix that and cap each run at about a minute.

### TOOL CALL Bash  2026-12-27T20:10:18

````
command:
cd /WORK/PC-9010965
python3 - <<'E'
p='out/src/sos2.py'; s=open(p).read()
s=s.replace("if pr/nX>3*dr/nS: mu/=1.4","if pr/nX>2*dr/nS: mu*=1.4").replace("elif dr/nS>3*pr/nX: mu*=1.4","elif dr/nS>2*pr/nX: mu/=1.4")
s=s.replace("def solve(d,mode,iters,tol=1e-8,verbose=True):","def solve(d,mode,iters,tol=1e-8,verbose=True,wall=1e9):")
s=s.replace("if max(pr,dr)<tol: break","if max(pr,dr)<tol or time.time()-t>wall: break")
s=s.replace("r=solve(d,sys.argv[2],int(sys.argv[3]))","r=solve(d,sys.argv[2],int(sys.argv[3]),wall=float(sys.argv[5]) if len(sys.argv)>5 else 1e9)")
s=s.replace("usage: sos2.py d mode iterations [outfile]","usage: sos2.py d mode iterations [outfile [wall_seconds]]")
open(p,'w').write(s)
E
S=$SECONDS
for a in "5 gauge" "7 gauge" "8 gauge" "9 gauge" "11 gauge" "13 gauge" "5 full" "6 full" "8 full" "9 full" "10 full" "11 full"; do set -- $a; python3 -I out/src/sos2.py $1 $2 100000 runs/sos2_$1_$2.npz 55 > runs/sos2_$1_$2.log 2>&1 & done; wait 2>/dev/null; echo took $((SECONDS-S)); for f in runs/sos2_*.log; do tail -n1 $f; done
````

### TOOL RESULT  2026-12-27T20:11:14

````
took 56
RESULT d 10 j 4.5 full gamma 1.07906306 dual 0.98907932 pr 4.1e-04 dr 1.1e-01
RESULT d 11 j 5.0 full gamma 2.64658940 dual 2.04019494 pr 1.0e-02 dr 1.7e-02
RESULT d 11 j 5.0 gauge gamma 0.00000000 dual -0.00000000 pr 2.2e-09 dr 4.1e-09
RESULT d 13 j 6.0 gauge gamma 0.00000001 dual -0.00000000 pr 6.3e-09 dr 5.4e-09
RESULT d 5 j 2.0 full gamma 1.47321429 dual 1.47321429 pr 3.6e-09 dr 6.1e-09
RESULT d 5 j 2.0 gauge gamma 1.40611014 dual 1.40611014 pr 2.2e-09 dr 6.5e-09
RESULT d 6 j 2.5 full gamma 0.64573685 dual 0.64573684 pr 2.9e-10 dr 4.9e-09
RESULT d 6 j 2.5 gauge gamma 0.22712026 dual 0.21443407 pr 5.7e-03 dr 9.5e-13
RESULT d 7 j 3.0 full gamma 3.36036031 dual 2.39033044 pr 5.1e-02 dr 4.3e-09
RESULT d 7 j 3.0 gauge gamma 0.00000005 dual 0.00000000 pr 2.2e-09 dr 3.3e-09
RESULT d 8 j 3.5 full gamma -0.00000003 dual 0.00000000 pr 1.7e-10 dr 5.3e-09
RESULT d 8 j 3.5 gauge gamma 0.00000001 dual -0.00000000 pr 3.6e-09 dr 7.6e-09
RESULT d 9 j 4.0 full gamma 0.74948034 dual 0.74948085 pr 1.4e-09 dr 3.7e-09
RESULT d 9 j 4.0 gauge gamma 0.02737096 dual 0.02737096 pr 1.2e-09 dr 9.3e-09
````

### TOOL CALL Bash  2026-12-27T20:11:48

````
command:
cd /WORK/PC-9010965; date -u
cat >> notes.md <<'E'
20:2x UTC SOS (out/src/sos2.py) basis 'full' (exponents |e|_1<=4, sum 0): gamma = 1.47321 (j2), .645737 (j5/2), 0 (j3, 7/2), .749480 (j4, = multistart min, TIGHT), >0 looks for 9/2, 5.
Certificate plan: integer factor L of Gram, F - gamma - sum|q|^2 = residual with small l1 norm => F>= gamma - l1. exact int check.
Background runs d=10..13: runs/big*.log, npz runs/big*.npz
E
cat > runs/launch.sh <<'E'
OMP_NUM_THREADS=2 python3 -I out/src/sos2.py 10 full 1000000 runs/big10.npz 900 > runs/big10.log 2>&1 &
OMP_NUM_THREADS=2 python3 -I out/src/sos2.py 11 full 1000000 runs/big11.npz 1200 > runs/big11.log 2>&1 &
OMP_NUM_THREADS=3 python3 -I out/src/sos2.py 12 full 1000000 runs/big12.npz 2700 > runs/big12.log 2>&1 &
OMP_NUM_THREADS=3 python3 -I out/src/sos2.py 13 full 1000000 runs/big13.npz 2700 > runs/big13.log 2>&1 &
wait
E
echo ok
````

### TOOL RESULT  2026-12-27T20:11:48

````
Sun Dec 27 20:11:48 UTC 2026
ok
````

### TOOL CALL Bash  2026-12-27T20:11:49

````
command:
sh runs/launch.sh

description:
Run the larger-spin relaxations in the background

timeout:
3000000

run_in_background:
True
````

### TOOL RESULT  2026-12-27T20:11:49

````
Command running in background with ID: biyel8spp. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
````

### TOOL CALL Bash  2026-12-27T20:12:06

````
command:
cd /WORK/PC-9010965
cat > out/src/make_cert.py <<'E'
"""Turn a solver result (npz) into an integer certificate. usage: make_cert.py d in.npz out.json.gz bits rank_tol
Output blocks: exponents of orbit representatives, group elements, signs, integer factor L (rows = squares). Gram = L^T L / 4^bits."""
import sys, os, json, gzip, numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sos2 import setup
d=int(sys.argv[1]); z=np.load(sys.argv[2]); bits=int(sys.argv[4]); rt=float(sys.argv[5])
blocks,b,zero,U,E=setup(d,'full'); out=[]
for i,B in enumerate(blocks):
    X=z['X%d'%i]; X=(X+X.T)/2; w,Q=np.linalg.eigh(X); keep=w>rt
    # v_i normalised = orbit sum / sqrt(|H| |St|)  -> absorb the norm in L
    L=(Q[:,keep]*np.sqrt(w[keep])).T/np.sqrt(len(B['H'])*B['st'])[None,:]
    Li=np.rint(L*2.0**bits).astype(np.int64)
    out.append(dict(charge=int(B['q']),group=B['H'],signs=list(B['chi']),reps=B['R'].tolist(),L=Li.tolist()))
    print(i,B['q'],B['chi'],X.shape,'rank',int(keep.sum()),'max',int(abs(Li).max()) if Li.size else 0)
s=json.dumps(dict(d=d,bits=bits,blocks=out),separators=(',',':'))
with open(sys.argv[3],'wb') as f:
    with gzip.GzipFile(fileobj=f,mode='wb',mtime=0,compresslevel=9) as g: g.write(s.encode())
print('bytes',os.path.getsize(sys.argv[3]))
E
python3 -I out/src/make_cert.py 9 runs/sos2_9_full.npz out/cert_spin4.json.gz 24 1e-7
cat > runs/chk.py <<'E'
# prototype of the independent exact checker
import sys,json,gzip,time,numpy as np
from math import comb,isqrt
from fractions import Fraction as Fr
def check(path,d,Den=10**40):
    t=time.time(); c=json.load(gzip.open(path)); assert c['d']==d; n=d-1; bits=c['bits']
    ops={'i':lambda e:e,'r':lambda e:e[...,::-1],'n':lambda e:-e,'rn':lambda e:-e[...,::-1]}
    W=np.array([16**i for i in range(d)],dtype=np.int64)
    acc={}
    allk=[];allv=[]
    for B in c['blocks']:
        R=np.array(B['reps'],dtype=np.int64); L=np.array(B['L'],dtype=np.int64).reshape(-1,len(R))
        assert (R.sum(1)==0).all() and abs(R).sum(1).max()<=4 and set(B['signs'])<={1,-1}
        assert L.size==0 or int(abs(L).max())**2*max(1,L.shape[0])<2**60
        G=L.T@L
        fl=[('i',),('n',)] if B['charge']==1 else [('i',)]
        for (f,) in fl:
            for h,s in zip(B['group'],B['signs']):
                for g,sg in zip(B['group'],B['signs']):
                    e=ops[f](ops[h](R))@W; q=ops[f](ops[g](R))@W
                    k=(q[None,:]-e[:,None]).ravel(); v=(s*sg*G).ravel()
                    # exact accumulation, split to avoid overflow
                    allk.append(k); allv.append(v)
    K=np.concatenate(allk); V=np.concatenate(allv); U,inv=np.unique(K,return_inverse=True)
    lo=V&((1<<30)-1); hi=V>>30
    SL=np.zeros(len(U),np.int64); SH=SL.copy(); np.add.at(SL,inv,lo); np.add.at(SH,inv,hi)
    sos={int(k):(int(h)<<30)+int(l) for k,h,l in zip(U,SH,SL)}
    # F: sum_r (P_r-1)^2 for x,y; P_r-1=sum_{a!=b} c_ra c_rb phase u_a conj u_b
    kr=[[sum((-1)**i*comb(k,i)*comb(n-k,r-i) for i in range(r+1)) for k in range(d)] for r in range(d)]
    Bn=[comb(n,k) for k in range(d)]; w=[16**i for i in range(d)]
    F={}
    lc=1
    from math import lcm
    for r in range(d): lc=lcm(lc,Bn[r])
    den=(lc*2**n)**2
    T={}
    for a in range(d):
     for b in range(d):
      if a==b: continue
      for m in range(d):
       for q in range(d):
        if m==q or (a-b+m-q)%4: continue   # x part + y part = 1 + i^(a-b+m-q), checked: 0 at 2 mod 4, odd cancel by reversal r->n-r
        s=sum(kr[r][a]*kr[r][b]*kr[r][m]*kr[r][q]*(lc//Bn[r])**2 for r in range(d))
        if s: 
            key=(w[a]-w[b]+w[m]-w[q], Bn[a]*Bn[b]*Bn[m]*Bn[q]); T[key]=T.get(key,0)+2*s
    for (k,P),s in T.items():
        root=isqrt(P*Den*Den)    # floor, error < 1/Den
        F[k]=F.get(k,Fr(0))+Fr(s*root,den*Den)
    slack=Fr(sum(abs(s) for s in T.values()),den*Den)
    S4=4**bits
    g=F.get(0,Fr(0))-Fr(sos.get(0,0),S4); l1=Fr(0)
    for k in set(F)|set(sos):
        if k: l1+=abs(F.get(k,Fr(0))-Fr(sos.get(k,0),S4))
    return float(g),float(l1),float(slack),g-l1-slack,time.time()-t
if __name__=="__main__":
    r=check(sys.argv[1],int(sys.argv[2])); print('gamma0 %.9f l1 %.3e slack %.1e LOWER BOUND %.9f time %.1f'%(r[0],r[1],r[2],float(r[3]),r[4]))
E
python3 -I runs/chk.py out/cert_spin4.json.gz 9
````

### TOOL RESULT  2026-12-27T20:12:06

````
0 0 (1, 1, 1, 1) (104, 104) rank 102 max 3275450
1 0 (1, 1, -1, -1) (93, 93) rank 91 max 1311983
2 0 (1, -1, 1, -1) (83, 83) rank 83 max 1347068
3 0 (1, -1, -1, 1) (93, 93) rank 93 max 1530862
4 2 (1, 1, 1, 1) (93, 93) rank 93 max 2052732
5 2 (1, 1, -1, -1) (83, 83) rank 83 max 1260147
6 2 (1, -1, 1, -1) (83, 83) rank 81 max 915250
7 2 (1, -1, -1, 1) (93, 93) rank 91 max 1506282
8 1 (1, 1) (170, 170) rank 168 max 1234214
9 1 (1, -1) (170, 170) rank 168 max 955499
bytes 303776
gamma0 0.749480297 l1 2.390e-04 slack 3.4e-40 LOWER BOUND 0.749241266 time 0.3
````

### TOOL CALL Bash  2026-12-27T20:12:22

````
command:
cd /WORK/PC-9010965
cat > runs/tight9.py <<'E'
import sys; sys.path.insert(0,'out/src')
import numpy as np; from sos2 import solve
r=solve(9,'full',10**6,tol=3e-11,wall=100,verbose=False)
print('gamma %.10f %.10f pr %.1e dr %.1e'%r[:4]); np.savez_compressed('runs/tight9.npz',**{'X%d'%i:x for i,x in enumerate(r[4])})
E
cat > out/src/best_probe.py <<'E'
"""Search for good spin-4 probes: maximise the smallest of S_a = (sum_m sqrt p_a(m))^2/9 over a = x,y,z. A search, not a proof."""
import sys, os, numpy as np
from scipy.optimize import minimize
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sos2 import kraw
C=kraw(9); ph=(-1j)**np.arange(9); A=[np.eye(9),C,C*ph]
rng=np.random.default_rng(int(sys.argv[1])); best=None
def S(v):
    v=v/np.linalg.norm(v); return np.array([np.abs(M@v).sum()**2/9 for M in A])
def f(x,b):
    v=x[:9]+1j*x[9:]; n=np.linalg.norm(v); v=v/n; s=[];g=[]
    for M in A:
        a=M@v; m=np.abs(a)+1e-300; t=m.sum(); s.append(1-t*t/9); h=-(2*t/9)*(M.conj().T@(a/m)); h=h-v*np.real(np.vdot(v,h)); g.append(h/n)
    s=np.array(s); w=np.exp(b*(s-s.max())); F=s.max()+np.log(w.sum()/3)/b; w/=w.sum(); G=sum(wi*gi for wi,gi in zip(w,g))
    return F,np.r_[G.real,G.imag]
import time; T=time.time(); n=0
while time.time()-T<45:
    x=rng.normal(size=18); n+=1
    for b in (30,1e3,3e4,1e6): x=minimize(f,x,args=(b,),jac=True,method='L-BFGS-B',options=dict(maxiter=600,ftol=1e-15,gtol=1e-11)).x
    v=x[:9]+1j*x[9:]; m=S(v).min()
    if best is None or m>best[0]: best=(m,v/np.linalg.norm(v),S(v))
print('starts',n,'best min success %.8f error %.8f'%(best[0],1-best[0]),best[2]); print(np.round(np.abs(best[1])*3,5).tolist(),np.round(np.angle(best[1]*np.conj(best[1][4])),6).tolist())
E
python3 -I - < runs/tight9.py > runs/tight9.log 2>&1 & 
for s in 1 2 3; do python3 -I out/src/best_probe.py $s & done
wait; cat runs/tight9.log
for b in 24 27; do python3 -I out/src/make_cert.py 9 runs/tight9.npz runs/c9_$b.json.gz $b 1e-8 | tail -1; python3 -I runs/chk.py runs/c9_$b.json.gz 9; done
for d in 10 11 12 13; do sed -n '1p;$p' runs/big$d.log; done; date -u
````

### TOOL RESULT  2026-12-27T20:13:29

````
starts 2211 best min success 0.99388664 error 0.00611336 [0.99388664 0.99388711 0.99388664]
[1.06023, 1.06593, 1.13209, 1.01478, 0.90218, 1.03013, 0.94466, 0.90228, 0.92016] [0.806999, -2.689991, -0.297796, 1.640423, -0.0, -0.757043, -0.896184, -2.753572, 3.094779]
starts 2234 best min success 0.99388664 error 0.00611336 [0.99388664 0.99388664 0.99388711]
[0.92016, 1.06593, 0.94466, 1.01478, 0.90218, 1.03013, 1.13209, 0.90228, 1.06023] [3.094789, 2.022406, 2.245411, -3.071958, 0.0, -2.327831, 2.843801, -1.182765, 0.807004]
starts 2257 best min success 0.99388664 error 0.00611336 [0.99388664 0.99388664 0.99388711]
[0.92016, 0.90228, 0.94466, 1.03013, 0.90218, 1.01478, 1.13209, 1.06593, 1.06023] [-3.094792, -1.95883, -2.245413, -0.813764, -0.0, -0.069636, -2.843804, 1.119184, -0.807006]
[1]   Done                    python3 -I - < runs/tight9.py > runs/tight9.log 2>&1
[2]   Done                    python3 -I out/src/best_probe.py $s
[3]-  Done                    python3 -I out/src/best_probe.py $s
[4]+  Done                    python3 -I out/src/best_probe.py $s
gamma 0.7494808470 0.7494808466 pr 1.3e-12 dr 3.0e-12
bytes 303719
gamma0 0.749480778 l1 2.392e-04 slack 3.4e-40 LOWER BOUND 0.749241579 time 0.3
bytes 343578
gamma0 0.749480913 l1 2.965e-05 slack 3.4e-40 LOWER BOUND 0.749451263 time 0.3
d 10 full monomials 2161 blocks [152, 141, 131, 141, 144, 129, 129, 144, 265, 260] classes 11195 setup 0s F mean 16.8739013671875
d 10 full monomials 2161 blocks [152, 141, 131, 141, 144, 129, 129, 144, 265, 260] classes 11195 setup 0s F mean 16.8739013671875
d 11 full monomials 3191 blocks [224, 208, 193, 208, 207, 192, 192, 207, 390, 390] classes 23137 setup 0s F mean 18.752777099609375
d 11 full monomials 3191 blocks [224, 208, 193, 208, 207, 192, 192, 207, 390, 390] classes 23137 setup 0s F mean 18.752777099609375
d 12 full monomials 4555 blocks [313, 297, 282, 297, 294, 273, 273, 294, 561, 555] classes 45223 setup 1s F mean 20.752777099609375
d 12 full monomials 4555 blocks [313, 297, 282, 297, 294, 273, 273, 294, 561, 555] classes 45223 setup 1s F mean 20.752777099609375
d 13 full monomials 6319 blocks [430, 408, 387, 408, 405, 384, 384, 405, 777, 777] classes 84185 setup 2s F mean 22.650999069213867
d 13 full monomials 6319 blocks [430, 408, 387, 408, 405, 384, 384, 405, 777, 777] classes 84185 setup 2s F mean 22.650999069213867
Sun Dec 27 20:13:29 UTC 2026
````

### TOOL CALL Bash  2026-12-27T20:15:22

````
command:
cd /WORK/PC-9010965
cat >> notes.md <<'E'
20:20 tight9: cert bits 27 => F>=0.74945 exact, min F <= .7494809. Best probe error .00611336 (search, equals proposer's).
Operational bound: S_a=|<phi_a|psi>|^2, sum S_a<=lambda_max(Gram)=1+mu, mu<=2sqrt(mean g^2); t=1-g; F<=(2+k)^2k^2, k^2=2d(t1+t2) => tau; q=1-g^2>=..; avg error >= (2-2sqrt(1-tau(2-tau)/2))/3 ~ .00247
FINAL PROOF: R1 rows 1,3: X0+X2=X1+X3=4. R3 row4 x-y: S02=-(3sqrt70/35)P2. R4 row4 x+y: P0=sqrt70(2-X0)/28. det => d0,d2 in fR, f1=+-f3.
 even rows: (E0.f)(rho1+sqrt7 rho3)=0 etc => 4=28 unless Re f=0, s0 real. then R3/R4 contradiction. cases d0=0,d2=0 ok.
E
cp runs/c9_27.json.gz out/cert_spin4.json.gz
cat > out/verify.py <<'E'
"""Checker for: no perfect quantum protractor for spin 4 (and the further spins with a certificate).
Run inside out/:  python3 -I verify.py      needs numpy, sympy, mpmath. Exit code 0 only if all claims pass.
Certificates are checked in integer and rational arithmetic. No search or optimisation is repeated here."""
import sys, os, json, gzip, copy
from math import comb, isqrt, lcm
from fractions import Fraction as Fr
import numpy as np, sympy as sp, mpmath as mp
HERE=os.path.dirname(os.path.abspath(__file__)); mp.mp.dps=50
ok_all=True
def claim(n,ok,text):
    global ok_all; ok_all&=bool(ok); print('CLAIM %s: %s  %s'%(n,'PASS' if ok else 'FAIL',text),flush=True)
def note(ok,text): print('   %-4s %s'%('ok' if ok else 'BAD',text),flush=True); return bool(ok)

def K(n,r,k): return sum((-1)**i*comb(k,i)*comb(n-k,r-i) for i in range(r+1))
def eigenbasis_ok(n):
    """integer identities: v_r(k)=K_r(k) sqrt(B_k) is an eigenvector of J_x with eigenvalue n/2-r and squared norm 2^n B_r,
    and J_y = D J_x D^-1 with D=diag(i^k), so the y amplitudes carry the factor (-i)^k."""
    for r in range(n+1):
        for k in range(n+1):
            a=(n-k)*K(n,r,k+1) if k<n else 0
            b=k*K(n,r,k-1) if k>0 else 0
            if a+b!=(n-2*r)*K(n,r,k): return False
        if sum(comb(n,k)*K(n,r,k)**2 for k in range(n+1))!=2**n*comb(n,r): return False
    I=(1,1j,-1,-1j)
    return all(I[k%4]*I[-(k+1)%4]==-1j for k in range(n))

# ---------------------------------------------------------------- claim 1: algebra of the written proof
def claim1():
    r=[]; q=sp.sqrt; n=8
    r.append(note(eigenbasis_ok(8),'Lemma 1: eigenvectors of J_x and J_y (integers)'))
    c=lambda a,k: K(8,a,k)*q(comb(8,k))/(16*q(comb(8,a)))
    u=sp.symbols('u0:9'); s=[u[k]+u[8-k] for k in range(4)]; d=[u[k]-u[8-k] for k in range(4)]; I=sp.I
    r7,r2,r70=q(7),q(2),q(70)
    Ex={0:(s[0]+2*r7*s[2]+r70*u[4])/16,1:(d[0]+r7*d[2])/(4*r2),2:(7*s[0]+2*r7*s[2]-r70*u[4])/(8*r7),3:(r7*d[0]-d[2])/(4*r2),4:(70*s[0]-20*r7*s[2]+6*r70*u[4])/(16*r70)}
    Ox={0:r2*(s[1]+r7*s[3])/8,1:(3*d[1]+r7*d[3])/8,2:r2*(r7*s[1]-s[3])/8,3:(r7*d[1]-3*d[3])/8,4:0}
    Ey={0:(s[0]-2*r7*s[2]+r70*u[4])/16,1:(d[0]-r7*d[2])/(4*r2),2:(7*s[0]-2*r7*s[2]-r70*u[4])/(8*r7),3:(r7*d[0]+d[2])/(4*r2),4:(70*s[0]+20*r7*s[2]+6*r70*u[4])/(16*r70)}
    Oy={0:-I*r2*(d[1]-r7*d[3])/8,1:-I*(3*s[1]-r7*s[3])/8,2:-I*r2*(r7*d[1]+d[3])/8,3:-I*(r7*s[1]+3*s[3])/8,4:0}
    good=True
    for E,O,w in ((Ex,Ox,1),(Ey,Oy,-I)):
        for a in range(5):
            for row,sg in ((a,1),(8-a,-1)):
                diff=sp.expand(sum(c(row,k)*w**k*u[k] for k in range(9))-(E[a]+sg*O[a]))
                good&=all(sp.nsimplify(sp.simplify(diff.coeff(z)))==0 for z in u)
    r.append(note(good,'Lemma 1: amplitudes r and 8-r equal E+O and E-O for x and y'))
    # Lemma 2, squares written with X_k=|s_k|^2, |d_k|^2=4-X_k, S=Re s0 s2*, D=Re d0 d2*, S'=Re s1 s3*, D'=Re d1 d3*, P_k=Re s_k
    X0,X1,X2,X3,S,D,S1,D1,P0,P2=sp.symbols('X0 X1 X2 X3 S D S1 D1 P0 P2')
    def sq(a,b,x,y,z): return a*a*x+b*b*y+2*a*b*z
    x1=sq(1,r7,4-X0,4-X2,D)/32+sq(3,r7,4-X1,4-X3,D1)/64-1; x3=sq(r7,-1,4-X0,4-X2,D)/32+sq(r7,-3,4-X1,4-X3,D1)/64-1
    y1=sq(1,-r7,4-X0,4-X2,D)/32+sq(3,-r7,X1,X3,S1)/64-1; y3=sq(r7,1,4-X0,4-X2,D)/32+sq(r7,3,X1,X3,S1)/64-1
    e4=lambda sg:(4900*X0+2800*X2+2520-sg*2800*r7*S+840*r70*P0-sg*240*q(490)*P2)/17920-1
    z=lambda e: sp.simplify(sp.expand(e))==0
    r.append(note(z(x1+x3-(8-X0-X1-X2-X3)/4) and z(y1+y3-(X1+X3-X0-X2)/4),'Lemma 2: rows 1 and 3 give X0+X2 = X1+X3 = 4'))
    r.append(note(z((e4(1)-e4(-1))+sp.Rational(5,16)*r7*(S+3*r70/35*P2)),'Lemma 2: row 4, x minus y, gives S = -(3 sqrt70/35) P2'))
    r.append(note(z((e4(1)+e4(-1)).subs(X2,4-X0)-sp.Rational(840,8960)*r70*(P0-r70*(2-X0)/28)),'Lemma 2: row 4, x plus y, gives P0 = sqrt70 (2-X0)/28'))
    a1,b1,a3,b3=sp.symbols('c1 s1 c3 s3')
    row=lambda e0,e2,o1,o3:[e0*o1,e2*o1,e0*o3,e2*o3]
    M=sp.Matrix([row(1,r7,3*b1,r7*b3),row(r7,-1,r7*b1,-3*b3),row(1,-r7,3*a1,-r7*a3),row(r7,1,r7*a1,3*a3)])
    r.append(note(z(M.det()-448*(9*a1**2*b3**2+2*a1*a3*b1*b3+9*a3**2*b1**2)),'Lemma 3: determinant 448(9 c1^2 s3^2 + 2 c1 c3 s1 s3 + 9 c3^2 s1^2)'))
    A,B=sp.symbols('A B')
    r.append(note(all(z(9*A**2+e*2*A*B+9*B**2-8*(A**2+B**2)-(A+e*B)**2) for e in (1,-1)),'Lemma 3: 9A^2 +- 2AB + 9B^2 = 8(A^2+B^2) + (A +- B)^2 > 0'))
    s0=-3*r70/35
    r.append(note(sp.simplify(s0**2-sp.Rational(18,35))==0 and s0<0 and r70*(2-sp.Rational(18,35))/28>0,'Final case: s0 = -3 sqrt70/35 < 0 but row 4 needs s0 > 0'))
    r.append(note(sp.Rational(70,196)<4 and r70*(2-4)/28==-r70/14,'Case d0 = 0: |s0| = 2 but P0^2 = 5/14 < 4. Case d2 = 0: s0 = 0 but P0 = sqrt70/14'))
    return all(r)

# ---------------------------------------------------------------- certificates
OPS={'i':lambda e:e,'r':lambda e:e[...,::-1],'n':lambda e:-e,'rn':lambda e:-e[...,::-1]}
def target(d,Den=10**40):
    """F = sum over x,y and r of (d p(r)-1)^2 as exact rational multiples of square roots of integers, by monomial.
    Returns lower approximations and the total rounding slack."""
    n=d-1; B=[comb(n,k) for k in range(d)]; w=[16**i for i in range(d)]; l=lcm(*B); T={}
    kr=[[K(n,r,k) for k in range(d)] for r in range(d)]
    for a in range(d):
        for b in range(d):
            if a==b: continue
            for m in range(d):
                for q in range(d):
                    if m==q: continue
                    s=sum(kr[r][a]*kr[r][b]*kr[r][m]*kr[r][q]*(l//B[r])**2 for r in range(d))
                    e=(b-a+q-m)%4            # y part = x part times i^e
                    if e%2: 
                        if s: raise ValueError('odd term')
                        continue
                    if s and e==0:
                        key=(w[a]-w[b]+w[m]-w[q],B[a]*B[b]*B[m]*B[q]); T[key]=T.get(key,0)+2*s
    den=(l*2**n)**2; F={}
    for (k,P),s in T.items(): F[k]=F.get(k,0)+s*isqrt(P*Den*Den)
    return {k:Fr(v,den*Den) for k,v in F.items()}, Fr(sum(abs(s) for s in T.values()),den*Den)
def lower_bound(cert,tgt):
    """F = g0 - S + (sum of squares) with |S| <= l1 + slack on the torus. Returns the exact lower bound g0-l1-slack."""
    F,slack=tgt; d=cert['d']; W=np.array([16**i for i in range(d)],dtype=np.int64); allk=[];allv=[]
    for B in cert['blocks']:
        R=np.array(B['reps'],dtype=np.int64); L=np.array(B['L'],dtype=np.int64).reshape(-1,len(R))
        if not ((R.sum(1)==0).all() and np.abs(R).sum(1).max()<=4 and all(x in (1,-1) for x in B['signs'])): raise ValueError('bad block')
        if L.size and int(np.abs(L).max())**2*L.shape[0]>=2**62: raise ValueError('overflow')
        G=L.T@L                                  # exact in int64 by the test above
        for f in (('i','n') if B['charge']==1 else ('i',)):
            for h,s in zip(B['group'],B['signs']):
                e=OPS[f](OPS[h](R))@W
                for g,t in zip(B['group'],B['signs']):
                    allk.append(((OPS[f](OPS[g](R))@W)[None,:]-e[:,None]).ravel()); allv.append((s*t*G).ravel())
    U,inv=np.unique(np.concatenate(allk),return_inverse=True); V=np.concatenate(allv); inv=inv.ravel()
    lo=np.zeros(len(U),np.int64); hi=lo.copy(); np.add.at(lo,inv,V&((1<<30)-1)); np.add.at(hi,inv,V>>30)   # < 2^30 * 2^33
    if len(V)>=2**31: raise ValueError('too many terms')
    S4=4**cert['bits']; sos={int(k):Fr((int(h)<<30)+int(l),S4) for k,h,l in zip(U,hi,lo)}
    g0=F.get(0,Fr(0))-sos.get(0,Fr(0)); l1=sum((abs(F.get(k,Fr(0))-sos.get(k,Fr(0))) for k in set(F)|set(sos) if k),Fr(0))
    return g0-l1-slack
def Fval(d,u,iv=False):
    n=d-1; tot=mp.mpf(0)
    for w in (mp.mpc(1),mp.mpc(0,-1)):
        for r in range(d):
            A=mp.fsum([K(n,r,k)*mp.sqrt(mp.mpf(comb(n,k))/(2**n*comb(n,r)))*w**k*u[k] for k in range(d)]); tot+=(abs(A)**2-1)**2
    return tot
def error_bound(d,g):
    """average error over the three axes, from F >= g (Theorem 3). 50 digits, result lowered by 1e-30."""
    g=mp.mpf(g.numerator)/g.denominator; k=mp.sqrt(1+mp.sqrt(g))-1; tau=k*k/(2*d)
    return (2-2*mp.sqrt(1-tau*(2-tau)/2))/3-mp.mpf(10)**-30
def load(name): return json.load(gzip.open(os.path.join(HERE,name)))

if __name__=="__main__":
    claim(1,claim1(),'algebra of the written proof that no spin-4 vector is uniform on x, y, z (logic of the cases: proof.md)')
    T9=target(9); C9=load('cert_spin4.json.gz'); g9=lower_bound(C9,T9)
    claim(2,g9>=Fr(7494,10000) and eigenbasis_ok(8),'exact sum-of-squares certificate: F >= 0.7494 on the whole spin-4 phase torus (F = 0 is needed)')
    pt=json.load(open(os.path.join(HERE,'points.json')))
    v=Fval(9,[mp.expjpi(mp.mpf(x)) for x in pt['spin4_minimum_angles_over_pi']])
    claim(3,v<mp.mpf('0.749481') and g9>=Fr(7494,10000),'the minimum of F lies in [0.7494, 0.749481] (explicit point, 50 digits: %s)'%mp.nstr(v,10))
    e9=error_bound(9,g9); w=[mp.mpc(*map(mp.mpf,z)) for z in pt['spin4_probe']]; nn=mp.sqrt(mp.fsum(abs(z)**2 for z in w)); w=[z/nn for z in w]
    S=[mp.fsum(abs(z) for z in w)**2/9]
    for ph in (mp.mpc(1),mp.mpc(0,-1)):
        S.append(mp.fsum(abs(mp.fsum(K(8,r,k)*mp.sqrt(mp.mpf(comb(8,k))/(256*comb(8,r)))*ph**k*w[k] for k in range(9))) for r in range(9))**2/9)
    claim(4,e9>=mp.mpf('0.0024') and 1-min(S)<=mp.mpf('0.006114'),'error constant from claim 2 is >= 0.0024, and a listed probe has worst error <= 0.006114 (inequality chain: proof.md)')
    res=[]
    for name,d,b in json.load(open(os.path.join(HERE,'points.json')))['further_certificates']:
        g=lower_bound(load(name),target(d)); res.append(note(g>=Fr(b) and eigenbasis_ok(d-1),'spin %s: F >= %s'%(Fr(d-1,2),b)))
    claim(5,len(res)>0 and all(res),'exact certificates exclude perfect protractors for the further spins listed above')
    # controls
    r=[]
    bad=copy.deepcopy(C9); bad['blocks'][0]['L'][0][0]+=2**bad['bits']; r.append(note(lower_bound(bad,T9)<=0,'control: a changed certificate proves nothing'))
    th=mp.atan(mp.sqrt(15))/2; p=mp.pi/4                      # published spin-3 example, order m = 3..-3
    good=[-th-p,p,th+3*p,0,-th+p,-p,th-3*p]; r.append(note(Fval(7,[mp.expj(a) for a in good])<mp.mpf(10)**-40,'control: the published spin-3 protractor has F = 0'))
    r.append(note(Fval(7,[mp.expj(a+(mp.mpf('0.1') if i==0 else 0)) for i,a in enumerate(good)])>mp.mpf('1e-3'),'control: the same vector with one phase moved has F > 0'))
    c7=copy.deepcopy(C9); c7['bits']+=1; r.append(note(lower_bound(c7,T9)<=0,'control: a certificate with the wrong scale proves nothing'))
    claim(6,all(r),'negative controls behave as they must')
    sys.exit(0 if ok_all else 1)
E
sed -n '/^j 4 /,$p' runs/probe1.log | head -3; date -u; ls -la runs/big*.npz 2>/dev/null; tail -qn1 runs/big10.log
````

### TOOL RESULT  2026-12-27T20:15:22

````
j 4 min 0.749480846554688 levels [(np.float64(0.7494808), np.int64(1262)), (np.float64(0.8843325), np.int64(872)), (np.float64(1.1407215), np.int64(1619)), (np.float64(1.627683), np.int64(204)), (np.float64(2.0088735), np.int64(206)), (np.float64(2.2870925), np.int64(389)), (np.float64(2.3595924), np.int64(484)), (np.float64(2.4479716), np.int64(531))] sv [2.748 2.64  2.47  1.781 1.557 1.189 0.79  0.433]
[1.474354 1.747205 0.051602 1.284399 1.551602 0.747205 1.974354 2.      ] [-0.1583  0.1134 -0.0892  0.1466 -0.2572  0.0665  0.2901 -0.3265  0.2146
  0.2146 -0.3265  0.2901  0.0665 -0.2572  0.1466 -0.0892  0.1134 -0.1583]
Sun Dec 27 20:15:22 UTC 2026
d 10 full monomials 2161 blocks [152, 141, 131, 141, 144, 129, 129, 144, 265, 260] classes 11195 setup 0s F mean 16.8739013671875
````

### TOOL CALL Bash  2026-12-27T20:15:28

````
command:
cd /WORK/PC-9010965
python3 - <<'E'
import json
m=[1.06023,1.06593,1.13209,1.01478,0.90218,1.03013,0.94466,0.90228,0.92016];a=[0.806999,-2.689991,-0.297796,1.640423,0,-0.757043,-0.896184,-2.753572,3.094779]
import math
json.dump({"about":"component order m = 4,3,...,-4 in the J_z basis. spin4_probe is a list of (real, imaginary) parts, normalised by the checker",
"spin4_minimum_angles_over_pi":["1.474354","1.747205","0.051602","1.284399","1.551602","0.747205","1.974354","2","0"],
"spin4_probe":[["%.6f"%(x*math.cos(t)),"%.6f"%(x*math.sin(t))] for x,t in zip(m,a)],"further_certificates":[]},open('out/points.json','w'),indent=1)
E
cd out; time python3 -I verify.py
````

### TOOL RESULT  2026-12-27T20:15:29

````
Exit code 1
   ok   Lemma 1: eigenvectors of J_x and J_y (integers)
   ok   Lemma 1: amplitudes r and 8-r equal E+O and E-O for x and y
   ok   Lemma 2: rows 1 and 3 give X0+X2 = X1+X3 = 4
   ok   Lemma 2: row 4, x minus y, gives S = -(3 sqrt70/35) P2
   ok   Lemma 2: row 4, x plus y, gives P0 = sqrt70 (2-X0)/28
   ok   Lemma 3: determinant 448(9 c1^2 s3^2 + 2 c1 c3 s1 s3 + 9 c3^2 s1^2)
   ok   Lemma 3: 9A^2 +- 2AB + 9B^2 = 8(A^2+B^2) + (A +- B)^2 > 0
   ok   Final case: s0 = -3 sqrt70/35 < 0 but row 4 needs s0 > 0
   ok   Case d0 = 0: |s0| = 2 but P0^2 = 5/14 < 4. Case d2 = 0: s0 = 0 but P0 = sqrt70/14
CLAIM 1: PASS  algebra of the written proof that no spin-4 vector is uniform on x, y, z (logic of the cases: proof.md)
CLAIM 2: PASS  exact sum-of-squares certificate: F >= 0.7494 on the whole spin-4 phase torus (F = 0 is needed)
CLAIM 3: FAIL  the minimum of F lies in [0.7494, 0.749481] (explicit point, 50 digits: 12.18061793)
CLAIM 4: PASS  error constant from claim 2 is >= 0.0024, and a listed probe has worst error <= 0.006114 (inequality chain: proof.md)
CLAIM 5: FAIL  exact certificates exclude perfect protractors for the further spins listed above
   ok   control: a changed certificate proves nothing
   ok   control: the published spin-3 protractor has F = 0
   ok   control: the same vector with one phase moved has F > 0
   ok   control: a certificate with the wrong scale proves nothing
CLAIM 6: PASS  negative controls behave as they must

real	0m1.256s
user	0m1.138s
sys	0m0.116s
````

### TOOL CALL Bash  2026-12-27T20:15:43

````
command:
cd /WORK/PC-9010965
sed -i 's/"1.474354",/"0","1.474354",/; ' out/points.json; python3 - <<'E'
import json
p='out/points.json'; o=json.load(open(p)); a=o["spin4_minimum_angles_over_pi"]; a=[x for x in a if x!="0"]; o["spin4_minimum_angles_over_pi"]=["0"]+a; assert len(a)==8; json.dump(o,open(p,'w'),indent=1)
E
cat > out/src/random_test.py <<'E'
"""Independent floating-point tests (eigenvectors from scipy, no Krawtchouk formula). Not part of any proof."""
import numpy as np
from scipy.linalg import eigh
rng=np.random.default_rng(7)
def bases(j):
    d=int(2*j+1); m=j-np.arange(d); Jp=np.zeros((d,d))
    for k in range(1,d): Jp[k-1,k]=np.sqrt(j*(j+1)-m[k]*(m[k]+1))
    Jx=(Jp+Jp.T)/2; Jy=(Jp-Jp.T)/2j
    return d,[eigh(M)[1].conj().T for M in (Jx,Jy,np.diag(m))]
d,V=bases(4); worst=[9]*5
from scipy.optimize import minimize
def Smin(x):
    p=x[:9]+1j*x[9:]; p=p/np.linalg.norm(p); return -min((np.abs(M@p).sum())**2/9 for M in V)
for trial in range(3000):
    p=rng.normal(size=9)+1j*rng.normal(size=9)
    if trial%3==0: p=np.exp(1j*rng.uniform(0,2*np.pi,9))
    if trial%100==1: x=minimize(Smin,np.r_[p.real,p.imag],method='Powell',options=dict(maxiter=6)).x; p=x[:9]+1j*x[9:]
    p/=np.linalg.norm(p); S=[];ph=[]
    for M in V:
        a=M@p; S.append(np.abs(a).sum()**2/9); ph.append(M.conj().T@(a/np.abs(a))/3)
    G=np.array([[np.vdot(a,b) for b in ph] for a in ph]); g=np.abs(G); q=1-g**2; t=1-g
    lam=np.linalg.eigvalsh(G)[-1]; meanq=(q[0,1]+q[0,2]+q[1,2])/3
    worst[0]=min(worst[0],lam-sum(S)); worst[1]=min(worst[1],1+2*np.sqrt(1-meanq)-lam)
    for a in range(3):
        o=[b for b in range(3) if b!=a]; F=0;k2=0
        for b in o:
            w=3*np.abs(V[b]@ph[a]); F+=((w**2-1)**2).sum(); worst[2]=min(worst[2],18*t[a,b]-((w-1)**2).sum())
        k=np.sqrt(18*(t[a,o[0]]+t[a,o[1]])); worst[3]=min(worst[3],((2+k)*k)**2-F); worst[4]=min(worst[4],F)
print('slacks, all must be >= 0 up to 1e-12:',worst[:4]); print('smallest F met (bound 0.7494):',worst[4])
E
python3 -I out/src/random_test.py; cd out; python3 -I verify.py | grep CLAIM; date -u; ls -la ../runs/big*.npz
````

### TOOL RESULT  2026-12-27T20:15:46

````
Exit code 2
slacks, all must be >= 0 up to 1e-12: [np.float64(0.002169601474204086), np.float64(3.882660045917419e-06), np.float64(-7.771561172376096e-15), np.float64(1.5763872265886698)]
smallest F met (bound 0.7494): 0.9673590886286536
CLAIM 1: PASS  algebra of the written proof that no spin-4 vector is uniform on x, y, z (logic of the cases: proof.md)
CLAIM 2: PASS  exact sum-of-squares certificate: F >= 0.7494 on the whole spin-4 phase torus (F = 0 is needed)
CLAIM 3: PASS  the minimum of F lies in [0.7494, 0.749481] (explicit point, 50 digits: 0.7494808466)
CLAIM 4: PASS  error constant from claim 2 is >= 0.0024, and a listed probe has worst error <= 0.006114 (inequality chain: proof.md)
CLAIM 5: FAIL  exact certificates exclude perfect protractors for the further spins listed above
CLAIM 6: PASS  negative controls behave as they must
Sun Dec 27 20:15:46 UTC 2026
ls: cannot access '../runs/big*.npz': No such file or directory
````

### TOOL CALL Write  2026-12-27T20:16:59

````
file_path:
/WORK/PC-9010965/out/proof.md

content:
# No perfect quantum protractor for spin 4

## 0. Setting and results

Let d = 2j+1. A unit vector psi in the spin-j space is a *perfect quantum protractor* if all 3d probabilities |<m|_a psi>|^2 (a = x, y, z, m = -j..j) equal 1/d.
By Proposition 1 of Piotrak et al. (arXiv:2310.13045) this is equivalent to the requirement that for each axis a the d vectors exp(-2 pi i l J_a/d) psi, l = 0..d-1, form an orthonormal basis.
(The overlaps with the nonidentity rotations are the nonconstant discrete Fourier coefficients of the d probabilities.)

**Theorem 1.** For j = 4 there is no perfect quantum protractor. (Section 2, by hand, exact.)

For a phase vector u = (u_0,...,u_{d-1}), |u_k| = 1, let psi_u = d^{-1/2} sum_k u_k |j-k>, let p_a(r) be its probabilities on the axis a, and put

    F(u) = sum over a in {x, y} and over all r of (d p_a(r) - 1)^2.

A perfect protractor exists for spin j if and only if F has a zero on the torus.

**Theorem 2.** For j = 4, F(u) >= 0.7494 for every u, and the minimum of F lies in [0.7494, 0.749481]. (Section 3, exact certificate.)
This is a second proof of Theorem 1. It shares only Lemma 1 with the first.

**Theorem 3.** Take any spin-4 probe without an ancilla, pure or mixed, and any three measurements, one for each axis. The error probability in the
identification of l, averaged over the nine angles and the three axes, is at least 0.0024. So the largest error over axes and angles is at least 0.0024. (Section 4.)

**Theorem 4.** There is no perfect quantum protractor for the further spins listed in Section 5. (Exact certificates of the same kind.)

## 1. The amplitudes

Let n = 2j, B_k = C(n,k), and let K_r(k) be the coefficient of t^r in (1-t)^k (1+t)^(n-k). Order the J_z basis as |j-k>, k = 0..n.

**Lemma 1.** The probabilities of psi_u on the x axis (outcome j-r) and on the y axis (outcome j-r) satisfy

    d p_x(r) = |sum_k c(r,k) u_k|^2,   d p_y(r) = |sum_k c(r,k) (-i)^k u_k|^2,   c(r,k) = K_r(k) sqrt(B_k) / sqrt(2^n B_r).

*Proof.* The matrix of J_x has the entries (1/2) sqrt((k+1)(n-k)) between k and k+1. Let v_r(k) = K_r(k) sqrt(B_k). Since sqrt(B_{k+1}/B_k) = sqrt((n-k)/(k+1)),
the equation J_x v_r = (n/2 - r) v_r is equivalent to (n-k) K_r(k+1) + k K_r(k-1) = (n-2r) K_r(k) for all k.
This is the coefficient of t^r in an identity for g_k = (1-t)^k (1+t)^(n-k). With g = g_k one has g_{k+1} = g (1-t)/(1+t), g_{k-1} = g (1+t)/(1-t) and
2t g' = 2t g [(n-k)/(1+t) - k/(1-t)]. Now (n-k)(1-t)/(1+t) + 2t(n-k)/(1+t) = n-k and k(1+t)/(1-t) - 2tk/(1-t) = k,
so (n-k) g_{k+1} + k g_{k-1} + 2t g' = n g, and the coefficient of t^r gives the claim. The eigenvalues n/2 - r are distinct, so the v_r are orthogonal and complete.
The norm: sum_k B_k g_k(t) g_k(s) = ((1+t)(1+s) + (1-t)(1-s))^n = 2^n (1+ts)^n, whose coefficient of t^r s^r is 2^n B_r.
For y: with D = diag(i^k) the entry (k,k+1) of D J_x D^(-1) is i^k (-i)^(k+1) = -i times that of J_x, which is the entry of J_y = (J_+ - J_-)/(2i).
So D v_r is the eigenvector of J_y, and its overlap with u has the factor (-i)^k. (`verify.py` also checks these identities in integers for each spin used.) QED

From here to the end of Section 2, j = 4. The global phase is fixed by u_4 = 1. For k = 0..3 put

    s_k = u_k + u_{8-k},  d_k = u_k - u_{8-k},  X_k = |s_k|^2,  so  |s_k|^2 + |d_k|^2 = 4.     (1)

The symmetries K_r(8-k) = (-1)^r K_r(k) and K_{8-r}(k) = (-1)^k K_r(k) (put t -> -t, or reverse the polynomial) show that the amplitudes of the outcomes r and 8-r are
E + O and E - O, where E collects the even k and O the odd k. Explicitly:

| r | E on x | O on x |
|---|---|---|
| 0 | (s_0 + 2 sqrt7 s_2 + sqrt70)/16 | sqrt2 (s_1 + sqrt7 s_3)/8 |
| 1 | (d_0 + sqrt7 d_2)/(4 sqrt2) | (3 d_1 + sqrt7 d_3)/8 |
| 2 | (7 s_0 + 2 sqrt7 s_2 - sqrt70)/(8 sqrt7) | sqrt2 (sqrt7 s_1 - s_3)/8 |
| 3 | (sqrt7 d_0 - d_2)/(4 sqrt2) | (sqrt7 d_1 - 3 d_3)/8 |
| 4 | (70 s_0 - 20 sqrt7 s_2 + 6 sqrt70)/(16 sqrt70) | 0 |

| r | E on y | O on y |
|---|---|---|
| 0 | (s_0 - 2 sqrt7 s_2 + sqrt70)/16 | -i sqrt2 (d_1 - sqrt7 d_3)/8 |
| 1 | (d_0 - sqrt7 d_2)/(4 sqrt2) | -i (3 s_1 - sqrt7 s_3)/8 |
| 2 | (7 s_0 - 2 sqrt7 s_2 - sqrt70)/(8 sqrt7) | -i sqrt2 (sqrt7 d_1 + d_3)/8 |
| 3 | (sqrt7 d_0 + d_2)/(4 sqrt2) | -i (sqrt7 s_1 + 3 s_3)/8 |
| 4 | (70 s_0 + 20 sqrt7 s_2 + 6 sqrt70)/(16 sqrt70) | 0 |

The vector is a perfect protractor exactly when |E + O| = |E - O| = 1 in all rows, that is

    |E|^2 + |O|^2 = 1  for r = 0..4,      Re(E conj(O)) = 0  for r = 0..3,      on x and on y.     (2)

## 2. Proof of Theorem 1

Suppose that (2) holds.

**Lemma 2.** (a) X_0 + X_2 = 4 and X_1 + X_3 = 4. (b) Re(s_0 conj s_2) = -(3 sqrt70/35) Re s_2. (c) Re s_0 = sqrt70 (2 - X_0)/28.

*Proof.* (a) In rows 1 and 3 on x the pair of E values is an orthogonal matrix [[1, sqrt7],[sqrt7, -1]]/sqrt8 times (d_0, d_2)/2, and the pair of O values is the
orthogonal matrix [[3, sqrt7],[sqrt7, -3]]/4 times (d_1, d_3)/2. So the sum of the two equations |E|^2+|O|^2 = 1 is
2 = (|d_0|^2+|d_2|^2+|d_1|^2+|d_3|^2)/4 = (16 - X_0-X_1-X_2-X_3)/4, and X_0+X_1+X_2+X_3 = 8.
On y the same computation has s_1, s_3 in place of d_1, d_3, so 2 = (8 - X_0 - X_2 + X_1 + X_3)/4 and X_1+X_3 = X_0+X_2. Both sums are 4.

(b) Row 4 says |70 s_0 + 6 sqrt70 -+ 20 sqrt7 s_2|^2 = 256*70 on x (upper sign) and y (lower sign). Subtract: Re[(70 s_0 + 6 sqrt70) conj s_2] = 0.

(c) Add the two equations of row 4: (4900 X_0 + 840 sqrt70 Re s_0 + 2520) + 2800 X_2 = 17920. Insert X_2 = 4 - X_0:
2100 X_0 + 840 sqrt70 Re s_0 = 4200, which is (c). QED

**Polar form.** Write u_k = exp(i(A+a)) and u_{8-k} = exp(i(A-a)). Then with the unit number f_k = exp(iA)

    s_k = 2 cos(a_k) f_k,    d_k = 2 sin(a_k) i f_k.     (3)

Put rho_k = 2 cos a_k and sigma_k = 2 sin a_k, so rho_k^2 + sigma_k^2 = 4. For k = 1, 3 Lemma 2(a) gives rho_1^2 + rho_3^2 = 4, hence

    rho_3^2 = sigma_1^2,   sigma_3^2 = rho_1^2.     (4)

For complex e, h write e.h = Re(e conj h), the real inner product of the plane.

**Lemma 3.** f_3 = +f_1 or f_3 = -f_1, and d_0, d_2 are real multiples of f_1.

*Proof.* Let A_k = d_0.(i f_k) and C_k = d_2.(i f_k) for k = 1, 3. By (3), d_k = sigma_k i f_k, and -i s_k = -rho_k i f_k.
The equations Re(E conj O) = 0 in the rows r = 1, 3 on x and r = 1, 3 on y are, up to nonzero constant factors,

    3 sigma_1 (A_1 + sqrt7 C_1) + sqrt7 sigma_3 (A_3 + sqrt7 C_3) = 0
    sqrt7 sigma_1 (sqrt7 A_1 - C_1) - 3 sigma_3 (sqrt7 A_3 - C_3) = 0
    3 rho_1 (A_1 - sqrt7 C_1) - sqrt7 rho_3 (A_3 - sqrt7 C_3) = 0
    sqrt7 rho_1 (sqrt7 A_1 + C_1) + 3 rho_3 (sqrt7 A_3 + C_3) = 0.

This is a homogeneous linear 4x4 system for (A_1, C_1, A_3, C_3). Its determinant is
448 (9 rho_1^2 sigma_3^2 + 2 rho_1 rho_3 sigma_1 sigma_3 + 9 rho_3^2 sigma_1^2) (expanded exactly in `verify.py`).
By (4) this is 448 (9 P^2 + 2 e P Q + 9 Q^2) with P = rho_1^2 >= 0, Q = sigma_1^2 >= 0 and a sign e = +1 or -1.
And 9P^2 + 2ePQ + 9Q^2 = 8(P^2+Q^2) + (P + eQ)^2 > 0, since P + Q = 4. So A_1 = C_1 = A_3 = C_3 = 0.
Therefore d_0 and d_2 are orthogonal to i f_1 and to i f_3, that is, they are real multiples of f_1 and also of f_3.
By Lemma 2(a), |d_0|^2 + |d_2|^2 = 8 - 4 = 4, so d_0 and d_2 are not both zero. Hence f_1 and f_3 are parallel. QED

If f_3 = -f_1, replace a_3 by a_3 + pi and f_3 by -f_3. This changes neither s_3 nor d_3 in (3), nor (4). So let f_1 = f_3 = f.

**Lemma 4.** f = i or f = -i, and s_0 is real.

*Proof.* The equations Re(E conj O) = 0 in the rows r = 0 and r = 2 on x and y are, up to nonzero constants, with d_k = sigma_k i f and s_k = rho_k f,

    (s_0 + 2 sqrt7 s_2 + sqrt70).f   (rho_1 + sqrt7 rho_3) = 0,        (7 s_0 + 2 sqrt7 s_2 - sqrt70).f   (sqrt7 rho_1 - rho_3) = 0,
    (s_0 - 2 sqrt7 s_2 + sqrt70).f   (sigma_1 - sqrt7 sigma_3) = 0,    (7 s_0 - 2 sqrt7 s_2 - sqrt70).f   (sqrt7 sigma_1 + sigma_3) = 0.

*Claim: s_2.f = 0.* If d_2 is not 0, then by (3) s_2 is a real multiple of i d_2, and d_2 is a real multiple of f by Lemma 3, so s_2.f = 0.
If d_2 = 0, then |s_2|^2 = 4, X_0 = 0 by Lemma 2(a), so s_0 = 0. But Lemma 2(c) gives Re s_0 = sqrt70/14, a contradiction. So d_2 is not 0.

Hence the first bracket is the same number b = s_0.f + sqrt70 Re f on x and on y, and the second is b' = 7 s_0.f - sqrt70 Re f on x and on y.
If b were not 0, then rho_1 = -sqrt7 rho_3 and sigma_1 = sqrt7 sigma_3, so 4 = rho_1^2+sigma_1^2 = 7(rho_3^2+sigma_3^2) = 28, a contradiction.
If b' were not 0, then rho_3 = sqrt7 rho_1 and sigma_3 = -sqrt7 sigma_1, so 4 = 28 again. So b = b' = 0.
Then 7b - b' = 8 sqrt70 Re f = 0 and b + b' = 8 s_0.f = 0. The first gives f = i or f = -i, and then the second gives Im s_0 = 0. QED

**End of the proof.** By Lemma 4, s_0 is real, so s_0^2 = X_0 and Lemma 2(c) reads s_0 = sqrt70 (2 - s_0^2)/28.

*Case s_2 = 0.* Then X_0 = 4 by Lemma 2(a), so s_0 = 2 or -2. Lemma 2(c) gives s_0 = -sqrt70/14, whose square is 5/14. Contradiction.

*Case s_2 not 0.* By the claim in Lemma 4 and f = +-i, Im s_2 = 0, so s_2 is real and not zero. Lemma 2(b) reads s_0 s_2 = -(3 sqrt70/35) s_2, so s_0 = -3 sqrt70/35 < 0 and X_0 = 18/35.
Lemma 2(c) gives s_0 = sqrt70 (2 - 18/35)/28 > 0. Contradiction.

So (2) has no solution. **Theorem 1 is proved.** QED

*Which equations are used.* Rows 1, 3, 4 of the symmetric part and rows 0 to 3 of the antisymmetric part of (2).

## 3. Proof of Theorem 2: a sum of squares

For an integer vector e with sum 0 write u^e = prod u_k^{e_k}, where a negative power means a power of conj(u_k). On the torus |u^e| = 1.
By Lemma 1 and sum_k c(r,k)^2 = 1, d p_x(r) - 1 = sum_{k != l} c(r,k) c(r,l) u_k conj(u_l), and on y each term has the additional factor (-i)^(k-l).
So F is an explicit finite sum of terms u^e. Its coefficients are rational multiples of square roots of integers.

The file `cert_spin4.json.gz` contains ten blocks. A block has exponent vectors e_1, ..., e_N (sum 0, sum of |entries| at most 4), a list of
maps h (identity, reversal of the entries, change of sign, both) with signs eps_h, and an integer matrix L. It stands for

    Q_B(u) = 4^(-bits) sum_rows | sum_i L(row,i) sum_h eps_h u^{h e_i} |^2,

and for a block marked charge 1 for Q_B(u) + Q_B(conj u). Every Q_B is >= 0. Expand and subtract:

    F(u) - sum_B Q_B(u) = g_0 + sum_{e != 0} R_e u^e.

Since |u^e| = 1 this gives F(u) >= g_0 - sum_{e != 0} |R_e| for every u.
`verify.py` computes the matrices L^T L exactly in integers, and g_0 and the R_e in rational arithmetic. A square root sqrt(P) is replaced by a rational number that is below it by less than 10^-40.
The sum of the absolute values of all coefficients of such roots, times 10^-40, is subtracted at the end. The exact result for j = 4 is above 0.7494.
The monomials are coded as integers sum_k e_k 16^k. This code is injective here, because all entries of the exponent differences have absolute value at most 4.
(An entry of an exponent vector with sum 0 and absolute sum at most 4 has absolute value at most 2.)
How the matrices L were found (a semidefinite program, `src/sos2.py`) plays no role in the proof.

For the upper end, `points.json` lists an explicit phase vector with F = 0.74948085 (50 digits). QED

## 4. Proof of Theorem 3: the unavoidable error

Let g > 0 be a number with F >= g on the torus. The argument works for every d and is used with d = 9.

*Step 1, the best measurement.* Fix the axis a, let U = exp(-2 pi i J_a/d), and let (M_l) be a measurement. The success probability averaged over l is <psi|R|psi> with
R = (1/d) sum_l U^{-l} M_l U^l >= 0. In the J_a basis each diagonal entry of R is (1/d) sum_l <m|M_l|m> = 1/d. So all entries of R have modulus at most 1/d, and the average success is at most

    S_a = (1/d) (sum_m |<m|_a psi>|)^2.

*Step 2, three nearby phase vectors.* Let phi_a = d^{-1/2} sum_m w_m |m>_a, where w_m is the phase of <m|_a psi> (and 1 if this is zero). Then S_a = |<phi_a|psi>|^2.
So S_x+S_y+S_z <= largest eigenvalue of sum_a |phi_a><phi_a|, which is the largest eigenvalue 1 + mu of the 3x3 Gram matrix of the phi_a.
Let g_ab = |<phi_a|phi_b>|. The Gram matrix minus the identity has trace 0 and the eigenvalues mu, nu, nu', with mu^2+nu^2+nu'^2 = 2(g_xy^2+g_yz^2+g_zx^2).
Since nu^2+nu'^2 >= (nu+nu')^2/2 = mu^2/2, we get mu <= 2 sqrt(G), where G is the mean of the three g_ab^2.

*Step 3, the gap enters.* Fix a and let b, c be the other axes. The rotation by 120 degrees about (1,1,1) permutes the axes cyclically and maps eigenbases to eigenbases up to phases.
So F >= g holds with a in the role of z and b, c in the role of x, y. Let w_b(r) = sqrt(d) |<r|_b phi_a>|. Then sum_r w_b(r)^2 = d.
All components of phi_b in the basis b have modulus d^{-1/2}, so g_ab <= (1/d) sum_r w_b(r). Put t_ab = 1 - g_ab. Then

    sum_r (w_b(r) - 1)^2 = 2d - 2 sum_r w_b(r) <= 2d t_ab.

Let kappa^2 = 2d (t_ab + t_ac). Every |w - 1| is at most kappa, so w + 1 <= 2 + kappa and

    g <= sum over b, c and r of (w^2-1)^2 = sum (w-1)^2 (w+1)^2 <= kappa^2 (2+kappa)^2.

So (1+kappa)^2 >= 1 + sqrt(g), and t_ab + t_ac >= tau with tau = (sqrt(1+sqrt(g)) - 1)^2/(2d). Here tau < 1.

*Step 4.* Let q_ab = 1 - g_ab^2 = t_ab (2 - t_ab), which increases with t_ab in [0,1]. Then q_ab + q_ac >= tau(2-tau).
Indeed, if one of the two t is at least tau, its q alone is at least tau(2-tau). Otherwise t(2-t) >= t(2-tau) for both, and the sum of the t is at least tau.
Add this over the three choices of a. Each pair is counted twice, so the mean of the three q is at least tau(2-tau)/2, and G <= 1 - tau(2-tau)/2.

*Step 5.* The error averaged over axes and angles is at least 1 - (S_x+S_y+S_z)/3 >= (2 - mu)/3 >= (2 - 2 sqrt(1 - tau(2-tau)/2))/3.
This increases with g. With d = 9 and the g of Theorem 2 it is above 0.0024 (evaluated with 50 digits in `verify.py`).
For a mixed probe the average success is linear in the state, so the bound for pure probes carries over. QED

*Remark.* `points.json` lists a probe with S_a >= 0.993886 for all three axes. The Fourier measurement reaches S_a for every angle, so the error 0.006114 is achievable.
The best worst-case error lies between 0.0024 and 0.006114. The upper number was found in a search and was not proved optimal. It agrees with the value (success above 0.99388) stated in the problem.

````

### TOOL RESULT  2026-12-27T20:16:59

````
File created successfully at: /WORK/PC-9010965/out/proof.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-27T20:17:04

````
command:
cd /WORK/PC-9010965; date -u; python3 -I - <<'E'
# independent check of proof steps at random (Lemma 3 system vs direct Re(E conj O)), and theorem via tight interval-free scan of reduced families
import numpy as np
r=np.random.default_rng(1); s7=7**.5; w=0
for _ in range(200):
    u=np.exp(1j*r.uniform(0,2*np.pi,9)); s=u[:4]+u[:4:-1]; d=u[:4]-u[:4:-1]
    f={};rho={};sig={}
    for k in (1,3):
        A=np.angle(u[k]*u[8-k])/2; f[k]=np.exp(1j*A); a=np.angle(u[k]/f[k]); rho[k]=2*np.cos(a); sig[k]=2*np.sin(a)
        w=max(w,abs(s[k]-rho[k]*f[k]),abs(d[k]-sig[k]*1j*f[k]))
    dot=lambda a,b:(a*np.conj(b)).real
    A={k:dot(d[0],1j*f[k]) for k in (1,3)}; C={k:dot(d[2],1j*f[k]) for k in (1,3)}
    L=[3*sig[1]*(A[1]+s7*C[1])+s7*sig[3]*(A[3]+s7*C[3]), s7*sig[1]*(s7*A[1]-C[1])-3*sig[3]*(s7*A[3]-C[3]),
       3*rho[1]*(A[1]-s7*C[1])-s7*rho[3]*(A[3]-s7*C[3]), s7*rho[1]*(s7*A[1]+C[1])+3*rho[3]*(s7*A[3]+C[3])]
    R=[dot(d[0]+s7*d[2],3*d[1]+s7*d[3]),dot(s7*d[0]-d[2],s7*d[1]-3*d[3]),-dot(d[0]-s7*d[2],-1j*(3*s[1]-s7*s[3])),-dot(s7*d[0]+d[2],-1j*(s7*s[1]+3*s[3]))]
    w=max(w,np.abs(np.array(L)-R).max())
print('max diff',w)
E
````

### TOOL RESULT  2026-12-27T20:17:05

````
Sun Dec 27 20:17:04 UTC 2026
max diff 1.4210854715202004e-14
````

## ASSISTANT  2026-12-27T20:17:10

The proof's steps match an independent numerical test. While the higher spins run, I'll repeat the prior-work search, now including spins 9/2, 5 and above and the sum-of-squares approach.

### TOOL CALL Bash  2026-12-27T20:17:11

````
command:
cd /TOOLS; (timeout 60 python3 -I list_citing.py 2310.13045 --grep protractor,spin,unbiased | head -30) ; echo ---; (timeout 60 python3 -I list_citing.py 1311.5506 --grep three,spin,angular | head -30); echo ---; python3 -I list_issues.py PC-9010965 | head; python3 -I list_issues.py PC-9010965 --comments 10965 | tail -15
````

### TOOL CALL WebSearch  2026-12-27T20:17:12

````
query:
"perfect quantum protractor" OR "perfect quantum protractors" spin nonexistence j=4 j=9/2 uniform superposition J_x J_y J_z eigenbases

mode:
extended
````

### TOOL CALL WebSearch  2026-12-27T20:17:13

````
query:
doctoral thesis quantum protractors angular momentum state unbiased to eigenbases of three spin components higher spin nonexistence

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T20:17:14

````
query:
quantum protractor spin state github.io OR zenodo "protractor" rotation three axes spin-4 no state exists sum of squares certificate

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T20:17:15

````
query:
vector unbiased to three orthonormal bases existence semidefinite programming sum-of-squares certificate no vector unbiased to three bases unimodular torus

mode:
standard
````

### TOOL RESULT  2026-12-27T20:17:15

````
== public issues that name 2310.13045: 0
== papers that cite 2310.13045: 3, 0 with protractor/spin/unbiased
---
== public issues that name 1311.5506: 0
== papers that cite 1311.5506: 46, 3 with three/spin/angular
  2024-04-01  Error tradeoff uncertainty relations for three observables  10.1007/s11128-024-04353-6
  2019-02-01  Physics of quantum coherence in spin systems  10.1088/1674-1056/28/2/024204
  2015-03-09  Experimental Investigations of Uncertainty Relations Inherent in Successive \(1/2-\)Spin Measurements  10.1007/978-981-13-2487-1_12
---
0 issue(s) name PC-9010965
0 issue(s) name PC-9010965
Shell cwd was reset to /WORK/PC-9010965
````

### TOOL RESULT  2026-12-27T20:17:21

````
Web search results for query: "quantum protractor spin state github.io OR zenodo "protractor" rotation three axes spin-4 no state exists sum of squares certificate"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2310.13045v2"},{"title":"quantum-journal.org","url":"https://quantum-journal.org/papers/q-2024-09-03-1459/pdf/"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2604.01555"},{"title":"Perfect quantum protractors","url":"https://ar5iv.labs.arxiv.org/html/2310.13045"},{"title":"arxiv.org","url":"https://arxiv.org/html/2412.12342v1"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2412.12342"},{"title":"All Bell inequalities with a quantum advantage in the minimal scenario are self-testing","url":"https://arxiv.org/pdf/2611.06997"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1908.05155v1.pdf"},{"title":"Sum-of-squares decompositions for a family of CHSH-like inequalities","url":"https://ar5iv.arxiv.org/html/1504.06960"},{"title":"Device-Independent Self-Testing of the Three-Qubit CCZ Hypergraph State","url":"https://arxiv.org/pdf/2607.21288"}]

The search turned up the paper that defines the concept you're asking about, but nothing that confirms a spin-4 non-existence result or a sum-of-squares certificate for it.

- **The concept:** The "perfect quantum protractor" paper (arXiv 2310.13045, also published in Quantum in 2024) introduces pure states that produce three distinct orthogonal bases under rotations about each perpendicular axis. Such states can be understood as pure states of maximal uncertainty with regards to the three components of angular momentum.
- **Existence results:** The paper's existence and non-existence results for spin-j systems are in its Section 3. The snippets don't show what it says about spin-4 specifically, so I can't confirm your premise.
- **Sum-of-squares work:** The results I found on sum-of-squares certificates cover other quantum problems, such as Bell inequalities and spin-system ground states (for example, arXiv 2604.01555 and 2611.06997). None of them is about protractor states.
- **Not found:** No github.io or Zenodo page appeared in the results, and I didn't run a search for the spin-4 claim or a certificate for the protractor problem. A follow-up search on the paper's Section 3 or its supplementary code would be the next step.


````

### TOOL RESULT  2026-12-27T20:17:21

````
Web search results for query: "doctoral thesis quantum protractors angular momentum state unbiased to eigenbases of three spin components higher spin nonexistence"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2310.13045v2"},{"title":"Perfect quantum protractors","url":"https://ar5iv.labs.arxiv.org/html/2310.13045"},{"title":"quantum-journal.org","url":"https://quantum-journal.org/papers/q-2024-09-03-1459/pdf/"},{"title":"Perfect quantum protractors","url":"https://quantum-journal.org/papers/q-2024-09-03-1459/"},{"title":"Perfect quantum protractors","url":"https://quantum-journal.org/?p=13776"},{"title":"10.22331%2FQ 2024 09 03 1459","url":"https://api.crossref.org/works/10.22331%2FQ-2024-09-03-1459"},{"title":"Perfect quantum protractors","url":"https://arxiv.org/pdf/2310.13045"},{"title":"Perfect quantum protractors","url":"https://bohrium.dp.tech/paper/arxiv/2310.13045"},{"title":"Perfect quantum protractors","url":"https://www.aminer.cn/pub/6535d747939a5f408295c3db/perfect-quantum-protractors"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/84457254.pdf"}]

The search turned up the paper "Perfect quantum protractors" by Piotrak, Kopciuch, Fard, Smolis, Pustelny and Korzekwa, published in Quantum 8, 1459 (2024). I didn't find a doctoral thesis on this topic, so this is the closest match.

- **Concept:** A perfect quantum protractor is a pure state that generates three different orthogonal bases of H under rotations around each of the three perpendicular axes.
- **Existence result:** The authors argue that such states can only exist for systems with a well-defined total angular momentum $j$, and we prove that they do not exist for $j\in\{1/2,2,5/2\}$, but they do exist for $j\in\{1,3/2,3\}$. The paper gives numerical evidence for their existence when $j=7/2$.
- **Spin-1/2 case:** Geometrically, since the three great circles do not all intersect in one point, there is no perfect quantum protractor for spin-1/2 systems.
- **Experiment:** The authors prepared a spin-1 perfect quantum protractor in rubidium-87 vapour and used it to estimate rotation angles, per the atomic vapours of rubidium-87 playing the role of spin-1 perfect quantum protractors description.

The paper is on arXiv (2310.13045) and in Quantum. Its "higher spin nonexistence" point is the j = 2 and j = 5/2 non-existence result, so it is not a blanket statement that all higher spins fail. The j = 7/2 case rests on numerical evidence only.


````

### TOOL RESULT  2026-12-27T20:17:21

````
Web search results for query: ""perfect quantum protractor" OR "perfect quantum protractors" spin nonexistence j=4 j=9/2 uniform superposition J_x J_y J_z eigenbases"

Links: [{"title":"Perfect quantum protractors","url":"https://arxiv.org/pdf/2310.13045"},{"title":"Perfect quantum protractors","url":"https://arxiv.org/html/2310.13045"},{"title":"Magdalena Smolis's research works","url":"https://www.researchgate.net/scientific-contributions/Magdalena-Smolis-2255304995"},{"title":"(PDF) Perfect quantum protractors - Biochemistry","url":"https://www.academia.edu/122935568/Perfect_quantum_protractors"},{"title":"Kamil Korzekwa's research works","url":"https://www.researchgate.net/scientific-contributions/Kamil-Korzekwa-2037241973"},{"title":"Schr¨odinger’s paradox and proofs of nonlocality using only perfect","url":"https://arxiv.org/pdf/1808.01648"},{"title":"No invariant perfect qubit codes","url":"https://arxiv.org/pdf/2210.02483"},{"title":"A Local Deterministic Model of Quantum Spin Measurement","url":"https://arxiv.org/pdf/quant-ph/9505025"},{"title":"Polarimetry with Spins in the Solid State","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12164523/"}]

The search didn't turn up anything on j=4 or j=9/2, so those cases are unresolved in these results.

- **Definition:** The paper (arXiv 2310.13045) describes a perfect quantum protractor as a pure state that generates three different orthogonal bases under rotations about the three perpendicular axes, which makes it a state of maximal uncertainty for the angular momentum components. In this paper we introduce and investigate the concept of a perfect quantum protractor, a pure quantum state |ψ⟩ ∈ H that generates three different orthogonal bases of H under rotations around each of the three perpendicular axes.
- **Existence by spin:** The abstract reports that these states can exist only for systems with a well-defined total angular momentum j. It says they do not exist for j ∈ {1/2, 2, 5/2}, do exist for j ∈ {1, 3/2, 3}, and that numerical evidence supports j = 7/2 (we prove that they do not exist for j ∈ {1/2, 2, 5/2}, but they do exist for j ∈ {1, 3/2, 3} (with numerical evidence for their existence when j = 7/2).). This is the main result relevant to your question.
- **Spin-1/2:** The non-existence for spin-1/2 comes from a geometric argument: the three great circles of optimal protractor states on the Bloch sphere do not share a common intersection point.
- **Gaps:** Nothing in these results addresses j=4 or j=9/2, and I found no mention of the "uniform superposition" or J_x, J_y, J_z eigenbasis formulation beyond the general definition. The paper itself would be needed to check those cases.
- **Source note:** The search engine did not support the OR and exact-phrase operators in your query, so I searched with a simplified phrase.


````

### TOOL RESULT  2026-12-27T20:17:22

````
Web search results for query: "vector unbiased to three orthonormal bases existence semidefinite programming sum-of-squares certificate no vector unbiased to three bases unimodular torus"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/1006.0093"},{"title":"Mutually Unbiased Bases and Semi-definite Programming","url":"https://www.arxiv-vanity.com/papers/1006.0093/"},{"title":"quantum-journal.org","url":"https://quantum-journal.org/papers/q-2022-08-17-778/pdf"},{"title":"Mutually Unbiased Bases and Semi-definite Programming","url":"https://arxiv.org/pdf/1006.0093"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1012.3147"},{"title":"Mutually unbiased bases in dimension six: The four most distant bases","url":"https://ar5iv.labs.arxiv.org/html/1103.1025"},{"title":"Some attempts at proving the non-existence of a full set of mutually unbiased bases in dimension 6","url":"https://arxiv.org/pdf/1012.3147"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2410.23997"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2111.05698v1"},{"title":"Some attempts at proving the non-existence of a full set of mutually unbiased bases in dimension 6","url":"https://ar5iv.labs.arxiv.org/html/1012.3147"}]

The search turned up related work on mutually unbiased bases (MUBs) and semidefinite programming (SDP), but nothing that directly addresses a sum-of-squares certificate for a vector unbiased to three bases, or the unimodular torus setting.

- **SDP approach to MUBs:** Brierley and Weigert proposed casting the MUB existence question as a semidefinite program, so that global optimization can settle (non-)existence algorithmically. They write the problem in a form suitable for semidefinite programming, which allows algorithmic identification of (non-)existence through global optimization techniques. Their own abstract covers the case of more than three MUBs in composite dimensions. Non-existence of more than three mutually unbiased bases in composite dimensions can be decided by semidefinite programming. In dimension six, they noted that the computing resources needed were beyond those available at the time. All three techniques had yet to be applied successfully to dimension six.
- **Sum-of-squares and polynomial optimization:** Gribling and Polak reformulate the existence question through a noncommutative polynomial optimization problem with a hierarchy of semidefinite programs. They obtain numerical sum-of-squares proofs that there do not exist d+2 MUBs in dimensions d=2 through 5. That is the closest match to the sum-of-squares part of your query, though it concerns the count of bases rather than a single vector.
- **Recent numerical work on dimension six:** Prat Colomer et al. treat Zauner's conjecture as an optimization problem, using see-saw, non-linear SDP and Monte Carlo methods. All three methods suggest there do not exist four mutually unbiased bases in dimension six. Their abstract also notes that the methods did not find a single vector unbiased to all vectors in any of the triplets of bases they examined.
- **Earlier analytic attempts:** Thiang's work on dimension six covers Grassmannian distance, quadratic matrix programming and semidefinite relaxations of polynomial programs. These are the tools discussed in that paper.

I did not find a source on the unimodular torus, meaning the restriction of vector entries to unit-modulus complex numbers, as used in this context. The results above are from arXiv and journal abstracts or excerpts. I did not read the full papers, so I can't confirm the exact certificate constructions they use.


````

## ASSISTANT  2026-12-27T20:17:24

Nothing public settles spin 4 or higher. For method credit I'll open the two closest semidefinite-programming papers, then check the background runs.

### TOOL CALL Bash  2026-12-27T20:17:26

````
command:
T=/TOOLS; cd /WORK/PC-9010965; for a in 1006.0093 2111.05698; do python3 -I $T/read_paper.py $a | head -14 | cut -c1-1300; echo ----; done; python3 -I $T/read_paper.py 1006.0093 --grep "sum of squares" | head -8 | cut -c1-500; date -u; ls runs/*.npz; sleep 45; ls runs/big*.npz 2>/dev/null; ps aux | grep "sos2.py 1[0-3]" | grep -v grep | awk '{print $10,$14,$15}'
````

### TOOL RESULT  2026-12-27T20:18:13

````
cache file: /PAPERS/1006.0093.txt (552 lines)
# Mutually Unbiased Bases and Semi-definite Programming

arXiv:1006.0093 (fetched 2026-12-27)

## Abstract

A complex Hilbert space of dimension six supports at least three but not more than seven mutually unbiased bases. Two computer-aided analytical methods to tighten these bounds are reviewed, based on a discretization of parameter space and on Grobner bases. A third algorithmic approach is presented: the non-existence of more than three mutually unbiased bases in composite dimensions can be decided by a global optimization method known as semidefinite programming. The method is used to confirm that the spectral matrix cannot be part of a complete set of seven mutually unbiased bases in dimension six.

Full text source: arxiv html

section headings:
   11: # Mutually Unbiased Bases and Semi-definite Programming
   21: ###### Abstract
----
cache file: /PAPERS/2111.05698.txt (2315 lines)
# Mutually unbiased bases: polynomial optimization and symmetry

arXiv:2111.05698 (fetched 2026-12-27)

## Abstract

A set of $k$ orthonormal bases of $\mathbb C^d$ is called mutually unbiased if $|\langle e,f\rangle |^2 = 1/d$ whenever $e$ and $f$ are basis vectors in distinct bases. A natural question is for which pairs $(d,k)$ there exist~$k$ mutually unbiased bases in dimension $d$. The (well-known) upper bound $k \leq d+1$ is attained when~$d$ is a power of a prime. For all other dimensions it is an open problem whether the bound can be attained. Navascués, Pironio, and Acín showed how to reformulate the existence question in terms of the existence of a certain $C^*$-algebra. This naturally leads to a noncommutative polynomial optimization problem and an associated hierarchy of semidefinite programs. The problem has a symmetry coming from the wreath product of $S_d$ and $S_k$.

We exploit this symmetry (analytically) to reduce the size of the semidefinite programs making them (numerically) tractable. A key step is a novel explicit decomposition of the $S_d \wr S_k$-module $\mathbb C^{([d]\times [k])^t}$ into irreducible modules. We present numerical results for small $d,k$ and low levels of the hierarchy. In particular, we obtain sum-of-squares proofs for the (well-known) fact that there do not exist $d+2$ mutually unbiased bases in dimensions~$d=2,3,4,5,6,7,8$. Moreover, our numerical results indicate that a sum-of-squares refutation, in the above-mentioned framework, of the existence of more than $3$ MUBs in dimension $6$ requires polynomials of total degree at least~$12$.

Full text source: arxiv html

section headings:
----
Sun Dec 27 20:17:28 UTC 2026
runs/big10.npz
runs/sos2_10_full.npz
runs/sos2_11_full.npz
runs/sos2_11_gauge.npz
runs/sos2_13_gauge.npz
runs/sos2_5_full.npz
runs/sos2_5_gauge.npz
runs/sos2_6_full.npz
runs/sos2_7_gauge.npz
runs/sos2_8_full.npz
runs/sos2_8_gauge.npz
runs/sos2_9_full.npz
runs/sos2_9_gauge.npz
runs/tight9.npz
runs/big10.npz
12:47 11 full
19:10 12 full
19:08 13 full
````

## ASSISTANT  2026-12-27T20:18:15

The spin-9/2 run finished early, so I'll turn it into a certificate and check it exactly.

### TOOL CALL Bash  2026-12-27T20:18:16

````
command:
cd /WORK/PC-9010965; tail -n1 runs/big10.log
for b in 14 18 22; do (python3 -I out/src/make_cert.py 10 runs/big10.npz runs/c10_$b.json.gz $b 1e-6 | tail -1; python3 -I runs/chk.py runs/c10_$b.json.gz 10) > runs/c10_$b.txt 2>&1 & done; wait; tail -n3 runs/c10_*.txt; date -u; ls runs/big*
````

### TOOL RESULT  2026-12-27T20:18:18

````
RESULT d 10 j 4.5 full gamma 0.93690533 dual 0.93690533 pr 8.9e-12 dr 3.3e-09
[1]   Done                    ( python3 -I out/src/make_cert.py 10 runs/big10.npz runs/c10_$b.json.gz $b 1e-6 | tail -1; python3 -I runs/chk.py runs/c10_$b.json.gz 10 ) > runs/c10_$b.txt 2>&1
[2]-  Done                    ( python3 -I out/src/make_cert.py 10 runs/big10.npz runs/c10_$b.json.gz $b 1e-6 | tail -1; python3 -I runs/chk.py runs/c10_$b.json.gz 10 ) > runs/c10_$b.txt 2>&1
[3]+  Done                    ( python3 -I out/src/make_cert.py 10 runs/big10.npz runs/c10_$b.json.gz $b 1e-6 | tail -1; python3 -I runs/chk.py runs/c10_$b.json.gz 10 ) > runs/c10_$b.txt 2>&1
==> runs/c10_14.txt <==
bytes 321776
gamma0 0.936636075 l1 4.634e-01 slack 2.5e-40 LOWER BOUND 0.473215589 time 0.7

==> runs/c10_18.txt <==
bytes 508562
gamma0 0.936885217 l1 2.891e-02 slack 2.5e-40 LOWER BOUND 0.907973745 time 0.7

==> runs/c10_22.txt <==
bytes 696698
gamma0 0.936911128 l1 2.330e-03 slack 2.5e-40 LOWER BOUND 0.934581382 time 0.7
Sun Dec 27 20:18:18 UTC 2026
runs/big10.log
runs/big10.npz
runs/big11.log
runs/big12.log
runs/big13.log
````

## ASSISTANT  2026-12-27T20:18:21

Spin 9/2 is now excluded exactly too, with F ≥ 0.9345. While spins 5, 11/2 and 6 finish, a short direct search will show whether these bounds are also sharp.

### TOOL CALL Bash  2026-12-27T20:18:26

````
command:
cd /WORK/PC-9010965; cp runs/c10_22.json.gz out/cert_spin9_2.json.gz
python3 - <<'E'
import json; p='out/points.json'; o=json.load(open(p)); o["further_certificates"]=[["cert_spin9_2.json.gz",10,"0.9345"]]; json.dump(o,open(p,'w'),indent=1)
E
cp probe1.py out/src/multistart.py
cat > out/src/multistart_high.py <<'E'
"""Direct search for the minimum of F at spin j. usage: multistart_high.py j seed seconds. A search, not a proof."""
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from multistart import run
j=float(sys.argv[1]); s=int(sys.argv[2]); T=time.time(); b=9e9; n=0; c=0
while time.time()-T<float(sys.argv[3]):
    o,_,_=run(j,40,s+1000*n); n+=1
    for v,_ in o:
        if v<b-1e-6: b=v;c=1
        elif v<b+1e-6: c+=1
print('j',j,'starts',40*n,'smallest F found %.8f'%b,'hits',c)
E
for a in "4.5 1" "4.5 2" "5 1" "5 2" "5.5 1" "6 1"; do set -- $a; python3 -I out/src/multistart_high.py $1 $2 40 > runs/ms_$1_$2.log 2>&1 & done; wait; cat runs/ms_*.log; date -u; ls runs/big*.npz; (cd out; python3 -I verify.py | grep -E "CLAIM|spin")
````

### TOOL RESULT  2026-12-27T20:19:08

````
[1]   Done                    python3 -I out/src/multistart_high.py $1 $2 40 > runs/ms_$1_$2.log 2>&1
[2]   Done                    python3 -I out/src/multistart_high.py $1 $2 40 > runs/ms_$1_$2.log 2>&1
[3]   Done                    python3 -I out/src/multistart_high.py $1 $2 40 > runs/ms_$1_$2.log 2>&1
[5]-  Done                    python3 -I out/src/multistart_high.py $1 $2 40 > runs/ms_$1_$2.log 2>&1
[4]-  Done                    python3 -I out/src/multistart_high.py $1 $2 40 > runs/ms_$1_$2.log 2>&1
[6]+  Done                    python3 -I out/src/multistart_high.py $1 $2 40 > runs/ms_$1_$2.log 2>&1
j 4.5 starts 19840 smallest F found 0.93690533 hits 2440
j 4.5 starts 19800 smallest F found 0.93690533 hits 2424
j 5.5 starts 14960 smallest F found 0.58157690 hits 298
j 5.0 starts 23000 smallest F found 0.53353768 hits 1065
j 5.0 starts 22800 smallest F found 0.53353768 hits 966
j 6.0 starts 14320 smallest F found 0.82343521 hits 828
Sun Dec 27 20:19:06 UTC 2026
runs/big10.npz
CLAIM 1: PASS  algebra of the written proof that no spin-4 vector is uniform on x, y, z (logic of the cases: proof.md)
CLAIM 2: PASS  exact sum-of-squares certificate: F >= 0.7494 on the whole spin-4 phase torus (F = 0 is needed)
CLAIM 3: PASS  the minimum of F lies in [0.7494, 0.749481] (explicit point, 50 digits: 0.7494808466)
CLAIM 4: PASS  error constant from claim 2 is >= 0.0024, and a listed probe has worst error <= 0.006114 (inequality chain: proof.md)
   ok   spin 9/2: F >= 0.9345
CLAIM 5: PASS  exact certificates exclude perfect protractors for the further spins listed above
   ok   control: the published spin-3 protractor has F = 0
CLAIM 6: PASS  negative controls behave as they must
````

## ASSISTANT  2026-12-27T20:19:12

Spin 9/2's bound is sharp as well (0.936905 from both the search and the relaxation). Writing the log and sources while spin 5 finishes.

### TOOL CALL Bash  2026-12-27T20:19:21

````
command:
cd /WORK/PC-9010965
cat >> out/log.md <<'E'
- 2026-12-27 20:05 UTC. Second session. Read the plan and the source paper sections again. Public issue search: no issue names this problem.
- 2026-12-27 20:07 UTC. Replaced the case list of the plan by one argument. The four antisymmetric equations of rows 1 and 3 form a 4x4 system with determinant 448(9c^4 +- 2c^2 s^2 + 9s^4), never zero. Exact.
- 2026-12-27 20:09 UTC. Dead end: a sum-of-squares relaxation with the monomials u_k conj(u_l) only gives the bound 0 for every spin, also for spin 2.
- 2026-12-27 20:10 UTC. Dead end: the first version of the larger relaxation stalled, because the penalty update had the wrong direction. Fixed.
- 2026-12-27 20:11 UTC. With all monomials of absolute degree at most 4 the relaxation gives 0.749481 for spin 4, equal to the smallest value of the direct search. It reproduces spins 2, 5/2 (positive) and 7/2 (zero).
- 2026-12-27 20:13 UTC. Integer certificate for spin 4, checked exactly, F >= 0.7494. Best imperfect probe of a search: error 0.0061134.
- 2026-12-27 20:15 UTC. First run of the checker: claim 3 failed because the fixed phase was at the wrong end of the listed point. Corrected the list.
- 2026-12-27 20:17 UTC. Wrote the proof. Tested the 4x4 system and the inequalities of Theorem 3 on random vectors. Repeated the search for prior work: nothing on spin 4 or higher.
- 2026-12-27 20:18 UTC. Certificate for spin 9/2, F >= 0.9345.
E
cat >> out/sources.md <<'E'

# Sources opened in the second session
- https://arxiv.org/abs/2310.13045 (Piotrak et al.). Read again: Sections 3.2, 3.3.4, 3.3.6 and 7. Taken: Corollary 1, the method for spin 2, the spin-3 example of Eqs. (58) and (59) as a control, the open question.
- https://arxiv.org/abs/1006.0093 (Brierley, Weigert, Mutually Unbiased Bases and Semi-definite Programming). Read: abstract. Taken: earlier use of semidefinite programming for nonexistence questions about unbiased bases.
- https://arxiv.org/abs/2111.05698 (Gribling, Polak, Mutually unbiased bases: polynomial optimization and symmetry). Read: abstract. Taken: earlier use of symmetry-reduced sum-of-squares proofs for unbiased bases.
- Web searches (27 December 2026): protractor with spin 4 and 9/2, doctoral theses, github.io and Zenodo pages, vectors unbiased to three bases with sum-of-squares certificates. No result on spin 4 or higher. Papers that cite 2310.13045 (three listed) and 1311.5506 (46 listed): no title on this question.
E
python3 -c "
import platform,numpy,scipy,sympy,mpmath;print(platform.python_version(),numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"
echo '20:19 cert 9/2 done (bits 22). waiting big11 (<=20:32), big12/13 (<=20:57). then: make_cert, points.json further_certificates, README, summary.json' >> notes.md
sleep 50; ls runs/big*.npz; date -u
````

### TOOL RESULT  2026-12-27T20:20:12

````
3.12.9 2.3.4 1.16.3 1.14.0 1.4.1
runs/big10.npz
Sun Dec 27 20:20:12 UTC 2026
````

### TOOL CALL Bash  2026-12-27T20:20:17

````
command:
cd /WORK/PC-9010965; until [ -s runs/big11.npz ] || [ $(date -u +%H%M) -ge 2034 ]; do sleep 5; done; sleep 2; tail -n1 runs/big11.log
for b in 14 17 20; do (python3 -I out/src/make_cert.py 11 runs/big11.npz runs/c11_$b.json.gz $b 1e-6 | tail -1; python3 -I runs/chk.py runs/c11_$b.json.gz 11) > runs/c11_$b.txt 2>&1 & done; wait; tail -n2 runs/c11_*.txt

description:
Wait for the spin-5 run, then build and check its certificate

timeout:
1500000

run_in_background:
True
````

### TOOL RESULT  2026-12-27T20:20:17

````
Command running in background with ID: blz985g6l. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-9010965; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Write  2026-12-27T20:20:28

````
file_path:
/WORK/PC-9010965/out/README.md

content:
# No perfect quantum protractor exists for spin 4

**Question.** Can one spin-4 state, without an ancilla, identify each of the angles 2 pi l/9 with certainty for all three rotation axes x, y, z, when the axis is told only at the readout?

**Answer.** No. No unit vector in C^9 has all 27 probabilities |<m|_a psi>|^2 (a = x, y, z) equal to 1/9.
There are two independent proofs. One is a short proof by hand. The other is an exact sum-of-squares certificate, which also bounds the unavoidable error.

## Claims

1. **Nonexistence, by hand.** No spin-4 vector is uniform in the eigenbases of J_x, J_y and J_z. (`proof.md`, Section 2. The checker tests the algebra exactly. The logic of the cases rests on the written proof.)
2. **Nonexistence, by certificate.** Let F(u) be the sum of (9p-1)^2 over the 18 probabilities on x and y, for a vector that is uniform on z with phases u. Then F(u) >= 0.7494 for all phases. A solution needs F = 0. (Section 3, integer and rational arithmetic.)
3. **The gap is sharp.** The minimum of F lies in [0.7494, 0.749481]. An explicit point gives the upper end.
4. **Unavoidable error.** For every spin-4 probe, pure or mixed, without an ancilla, and all measurements chosen after the axis is known, the error averaged over axes and angles is at least 0.0024.
   A listed probe has error at most 0.006114 for every axis and angle. (Section 4. The checker evaluates the constants. The chain of inequalities rests on the written proof.)
5. **Further spins.** Certificates of the same kind exclude perfect protractors for the spins listed in Section 5 of `proof.md`.
6. **Controls.** The checker finds F = 0 for the published spin-3 protractor, F > 0 when one phase is moved, and gets no bound from a damaged certificate.

## Reproduce

    python3 -I verify.py

Run it inside this folder. It needs numpy, sympy and mpmath, one core and well under a minute. The saved output is `check_output.txt`.

## Files

- `proof.md`: statements and full proofs.
- `verify.py`: the checker. `cert_*.json.gz`: integer certificates. `points.json`: explicit vectors and the list of further certificates.
- `src/`: the programs that found the certificates and the listed vectors. No proof depends on them. `sos2.py` is the semidefinite solver, `make_cert.py` rounds its result, `best_probe.py` and `multistart*.py` are direct searches,
  `random_test.py` tests the inequalities of Theorem 3 on random vectors, `derive.py` and `lin.py` are exploratory algebra, `sos.py` is the smaller relaxation that failed.
- `log.md`, `sources.md`, `summary.json`.

## Closest earlier result

Piotrak, Kopciuch, Dezhang Fard, Smolis, Pustelny and Korzekwa, "Perfect quantum protractors", Quantum 8, 1459 (2024), arXiv:2310.13045.
They prove existence for spins 1, 3/2, 3 and nonexistence for 1/2, 2, 5/2, and give numerical evidence for 7/2. Their search above 7/2 was inconclusive.
They write that "the main open problem is the existence of perfect quantum protractors for all values of j >= 4".
Their proof for spin 2 already uses sums and then differences of the probabilities of opposite outcomes, and the first proof here follows that idea.
New here: the spin-4 decision, the determinant argument, the exact certificates, the sharp gap, the error bound and the further spins.
Semidefinite programming was used before for nonexistence questions about mutually unbiased bases (arXiv:1006.0093, arXiv:2111.05698). Those results do not cover this question.

## What stays open

- Spins above those listed in Section 5, and an exact construction for spin 7/2.
- The exact best worst-case error for spin 4. It lies between 0.0024 and 0.006114.

````

### TOOL RESULT  2026-12-27T20:20:28

````
File created successfully at: /WORK/PC-9010965/out/README.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-27T20:20:39

````
command:
cd /WORK/PC-9010965; cp lin.py out/src/lin.py
sed -i "s/import sys; sys.path.insert(0,'.')/import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))/" out/src/derive.py
sed -i "s/def Fval(d,u,iv=False):/def Fval(d,u):/" out/verify.py
cp runs/chk.py out/src/check_one.py; rm -rf out/src/__pycache__; python3 -I out/src/derive.py | sed -n 2,3p
cat >> notes.md <<'E'
Self-attack checklist (20:22):
- bound directions: g0 - l1 - slack lower bound; sqrt(P) floor, slack=sum|coef|*1e-40 covers both signs. error_bound increasing in g, g exact rational -> 50 digits, minus 1e-30. Upper points: printed 0.749481 > 0.74948085, 0.006114 > 0.00611336.
- printed numbers = tested numbers (0.7494, 0.749481, 0.0024, 0.006114): yes, PASS conditions use exactly these.
- PASS meaning: claim 1 and 4 lines say what rests on proof.md.
- edge cases: d0=0, d2=0, s2=0, f3=-f1, P or Q=0 treated in proof. tau<1 ok.
- model: success = avg over l and axes, Fourier attains S_a for each l. mixed by linearity. ancilla excluded.
- claim type: full solution for j=4 (the stated question). Further spins are extra.
- closest earlier: 2310.13045.
E
python3 - <<'E'
# edge cases of Theorem 3 step 4 and mu<=2sqrt(G), dense numeric
import numpy as np
r=np.random.default_rng(3); tau=.0074; t=r.uniform(0,1,(10**6,2))**4; t=t[t.sum(1)>=tau]; q=t*(2-t); print(q.sum(1).min()-tau*(2-tau))
E
date -u
````

### TOOL RESULT  2026-12-27T20:20:40

````
det 448*(9*c**4*zeta**2 + 2*c**2*s**2*zeta + 9*s**4)
448*(3*c**2 - 4*c*s + 3*s**2)*(3*c**2 + 4*c*s + 3*s**2) | 448*(9*c**4 - 2*c**2*s**2 + 9*s**4)
8.653999139639906e-07
Sun Dec 27 20:20:40 UTC 2026
````

## ASSISTANT  2026-12-27T20:20:42

The spin-4 answer is complete and checked. The spin 5, 11/2 and 6 runs are still going in the background, and spin 5 comes back first. Then I'll add its certificate if it passes, finalize the files and rerun the public issue search.

### TOOL CALL Bash  2026-12-27T20:23:50

````
command:
cd /WORK/PC-9010965; tail -n1 runs/big11.log; tail -qn2 runs/c11_*.txt; date -u; ls -la runs/big*.npz; ls -la out/*.gz
````

### TOOL RESULT  2026-12-27T20:23:50

````
RESULT d 11 j 5.0 full gamma 0.53353615 dual 0.53353767 pr 1.9e-09 dr 9.9e-09
bytes 636137
gamma0 0.532353908 l1 8.658e-01 slack 2.5e-40 LOWER BOUND -0.333494464 time 1.6
bytes 908697
gamma0 0.533537419 l1 1.071e-01 slack 2.5e-40 LOWER BOUND 0.426414495 time 1.7
bytes 1171319
gamma0 0.533533415 l1 1.335e-02 slack 2.5e-40 LOWER BOUND 0.520183660 time 1.7
Sun Dec 27 20:23:50 UTC 2026
-rw-rw-r-- 1 user user 2236152 Dec 27 20:15 runs/big10.npz
-rw-rw-r-- 1 user user 4640936 Dec 27 20:23 runs/big11.npz
-rw-rw-r-- 1 user user 343578 Dec 27 20:15 out/cert_spin4.json.gz
-rw-rw-r-- 1 user user 696698 Dec 27 20:18 out/cert_spin9_2.json.gz
````

## ASSISTANT  2026-12-27T20:23:54

Spin 5 is excluded as well (F ≥ 0.52 exactly, and the search minimum is 0.533538). I'll add it and finish the deliverables, so spins 11/2 and 6 only need slotting in if they pass.

### TOOL CALL Bash  2026-12-27T20:24:13

````
command:
cd /WORK/PC-9010965; cp runs/c11_20.json.gz out/cert_spin5.json.gz
cat > runs/finalize.py <<'E'
import json,sys,re
# rows: file,d,bound,search min
rows=[["cert_spin9_2.json.gz",10,"0.9345","0.936906","9/2"],["cert_spin5.json.gz",11,"0.52","0.533538","5"]]
for a in sys.argv[1:]:
    rows.append(a.split(','))
    rows[-1][1]=int(rows[-1][1])
p='out/points.json'; o=json.load(open(p)); o["further_certificates"]=[r[:3] for r in rows]; json.dump(o,open(p,'w'),indent=1)
names=[r[4] for r in rows]; lst=', '.join(names[:-1])+' and '+names[-1]; top=names[-1]
s=open('out/proof.md').read().split('\n## 5.')[0].rstrip()+'\n'
s+='''
## 5. Theorem 4: further spins

**Theorem 4.** There is no perfect quantum protractor for the spins %s.

*Proof.* Lemma 1 and the argument of Section 3 hold for every d. The certificates below have the same format, and `verify.py` checks them with the same exact program. QED

| spin | d | certificate | proved lower bound for F | smallest F found in a direct search (not a proof) |
|---|---|---|---|---|
'''%lst+''.join('| %s | %d | `%s` | %s | %s |\n'%(r[4],r[1],r[0],r[2],r[3]) for r in rows)
s+='''
For these spins only the certificate is given, not a proof by hand. Spins above %s stay open.
'''%top
s=re.sub(r'\*\*Theorem 4\.\*\* There is no perfect quantum protractor for the further spins listed in Section 5\.|\*\*Theorem 4\.\*\* There is no perfect quantum protractor for the spins [^.]*\. \(Exact','**Theorem 4.** There is no perfect quantum protractor for the spins %s. (Exact'%lst if False else '**Theorem 4.** There is no perfect quantum protractor for the further spins listed in Section 5.',s)
open('out/proof.md','w').write(s)
r=open('out/README.md').read()
r=re.sub(r'exclude perfect protractors for the spins .*\n','exclude perfect protractors for the spins %s. (Section 5.)\n'%lst,r)
r=re.sub(r'- Spins above .*\n','- Spins above %s, and an exact construction for spin 7/2.\n'%top,r)
open('out/README.md','w').write(r)
res={
[setup field],"claim":"full solution",
"title":"No perfect quantum protractor exists for spin 4: short exact proof and sum-of-squares certificate",
"open_part":"The whole question: whether one ancilla-free spin-4 state can identify the angle with certainty for all three axes. The answer is no.",
"builds_on":"None",
"result":"No unit vector in the spin-4 space has all 27 probabilities on the x, y and z axes equal to 1/9, so no single ancilla-free spin-4 probe identifies the angle with certainty for all three axes. The first proof is by hand: the equations force a homogeneous 4x4 linear system whose determinant is $448(9P^2 \\pm 2PQ + 9Q^2)$ with $P+Q=4$, which is never zero, and the remaining real case has contradicting signs. The second proof is an exact sum-of-squares certificate: with $F$ the sum of $(9p-1)^2$ over the 18 probabilities on x and y, $F \\geq 0.7494$ for every vector that is uniform on z, while a solution needs $F=0$. This gap is sharp, since the minimum of $F$ lies in [0.7494, 0.749481]. It follows that every spin-4 probe, pure or mixed, has an error of at least 0.0024 averaged over the axes and angles, for all measurements chosen after the axis is known. A listed probe has error at most 0.006114 for every axis and angle. Certificates of the same kind also exclude spins %s."%lst,
"checker_note":"verify.py tests the algebra of the written proof exactly and checks the integer certificates in integer and rational arithmetic, without repeating any search. It also confirms that the published spin-3 protractor gives F = 0 and that damaged certificates give no bound.",
"sources":[
"Piotrak, Kopciuch, Dezhang Fard, Smolis, Pustelny, Korzekwa, Perfect quantum protractors, Quantum 8, 1459 (2024), https://arxiv.org/abs/2310.13045, Sections 3.2, 3.3.4, 3.3.6, 7: definition, known spins, method for spin 2, spin-3 example, open question",
"Korzekwa, Jennings, Rudolph, https://arxiv.org/abs/1311.5506, theorem on states unbiased to two bases",
"Idel, Wolf, Sinkhorn normal form for unitary matrices, https://arxiv.org/abs/1408.5728, abstract, two-basis problem",
"On biunimodular vectors for unitary matrices, https://arxiv.org/abs/1506.06738, abstract, two-basis problem",
"No complete set of mutually unbiased bases in dimension ten, https://arxiv.org/abs/2611.21188, abstract and Theorem A, a neighbouring nonexistence statement for other bases",
"Brierley, Weigert, Mutually Unbiased Bases and Semi-definite Programming, https://arxiv.org/abs/1006.0093, abstract, earlier use of semidefinite programming",
"Gribling, Polak, Mutually unbiased bases: polynomial optimization and symmetry, https://arxiv.org/abs/2111.05698, abstract, earlier use of symmetric sum-of-squares proofs"],
"software":"Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0, mpmath 1.4.1",
"notes":["Method: sums and differences of opposite outcomes, a nonvanishing 4x4 determinant, and separately an exact sum-of-squares certificate on the phase torus",
"Hypotheses: one spin-4 system, no ancilla, axes x, y, z, angles 2 pi l/9, measurement chosen after the axis is known",
"What rests on the written proof: the case logic of claim 1 and the inequality chain of claim 4",
"Open: spins above %s, an exact construction for spin 7/2, and the exact best worst-case error for spin 4 (between 0.0024 and 0.006114)"%top,
"Closest earlier result: arXiv:2310.13045 decides spins 1/2 to 3 only, has numerical evidence at 7/2 and an inconclusive search above. New here: the spin-4 decision, the determinant argument, the exact certificates, the sharp gap, the error bound and spins %s"%lst],
[setup field]}
assert len(res["title"])<=110
json.dump(res,open('out/summary.json','w'),indent=1)
print(lst)
E
python3 -I runs/finalize.py; cd out; (time python3 -I verify.py) > check_output.txt.tmp 2>&1; echo; grep -E "CLAIM|spin|real" check_output.txt.tmp; rm check_output.txt.tmp; python3 -I verify.py > check_output.txt; echo exit $?; grep -n "Theorem 4" proof.md; date -u; ls ../runs/big*.npz; grep -nE ";" README.md proof.md log.md sources.md summary.json | cut -c1-120; grep -niE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]" *.md *.json src/*.py | head
````

### TOOL RESULT  2026-12-27T20:24:20

````
9/2 and 5

CLAIM 1: PASS  algebra of the written proof that no spin-4 vector is uniform on x, y, z (logic of the cases: proof.md)
CLAIM 2: PASS  exact sum-of-squares certificate: F >= 0.7494 on the whole spin-4 phase torus (F = 0 is needed)
CLAIM 3: PASS  the minimum of F lies in [0.7494, 0.749481] (explicit point, 50 digits: 0.7494808466)
CLAIM 4: PASS  error constant from claim 2 is >= 0.0024, and a listed probe has worst error <= 0.006114 (inequality chain: proof.md)
   ok   spin 9/2: F >= 0.9345
   ok   spin 5: F >= 0.52
CLAIM 5: PASS  exact certificates exclude perfect protractors for the further spins listed above
   ok   control: the published spin-3 protractor has F = 0
CLAIM 6: PASS  negative controls behave as they must
real	0m3.711s
exit 0
23:**Theorem 4.** There is no perfect quantum protractor for the further spins listed in Section 5. (Exact certificates of the same kind.)
201:## 5. Theorem 4: further spins
203:**Theorem 4.** There is no perfect quantum protractor for the spins 9/2 and 5.
Sun Dec 27 20:24:20 UTC 2026
../runs/big10.npz
../runs/big11.npz
````

## ASSISTANT  2026-12-27T20:24:24

The deliverables are complete and passing for spins 4, 9/2 and 5. I'll save the small search logs while the last two spins run.

### TOOL CALL Bash  2026-12-27T20:24:28

````
command:
cd /WORK/PC-9010965; cat runs/ms_*.log > out/runs/direct_search_spins_9_2_to_6.log; cp runs/probe1.log out/runs/direct_search_spins_1_to_4.log
for f in 5_full 6_full 8_full 9_full 9_gauge 5_gauge 7_gauge 8_gauge; do tail -n1 runs/sos2_$f.log; done > out/runs/relaxation_values.log; tail -qn1 runs/tight9.log runs/big10.log runs/big11.log >> out/runs/relaxation_values.log
echo "- $(date -u '+%F %H:%M') UTC. Certificate for spin 5, F >= 0.52. All claims pass for spins 4, 9/2 and 5. The runs for spins 11/2 and 6 continue." >> out/log.md
echo "20:25 spins 9/2,5 done, deliverables written (runs/finalize.py takes extra rows: file,d,bound,searchmin,name). waiting big12, big13 (<=20:57)" >> notes.md
python3 -I out/src/random_test.py > out/runs/random_test.log; cat out/runs/random_test.log; rm -rf out/src/__pycache__; ls out out/src out/runs; ps aux | grep "sos2.py 1[0-3]" | grep -v grep | awk '{print $2,$10,$14}'
````

### TOOL RESULT  2026-12-27T20:24:30

````
slacks, all must be >= 0 up to 1e-12: [np.float64(0.002169601474204086), np.float64(3.882660045917419e-06), np.float64(-7.771561172376096e-15), np.float64(1.5763872265886698)]
smallest F met (bound 0.7494): 0.9673590886286536
out:
README.md
cert_spin4.json.gz
cert_spin5.json.gz
cert_spin9_2.json.gz
check_output.txt
log.md
points.json
proof.md
summary.json
runs
sources.md
src
verify.py

out/runs:
direct_search_spins_1_to_4.log
direct_search_spins_9_2_to_6.log
random_test.log
relaxation_values.log

out/src:
best_probe.py
check_one.py
derive.py
lin.py
make_cert.py
multistart.py
multistart_high.py
random_test.py
sos.py
sos2.py
890652 37:59 12
890653 37:57 13
````

## ASSISTANT  2026-12-27T20:24:32

The spin 11/2 and 6 runs stop by themselves by 20:57 UTC, and I'll be notified when they do. If their certificates pass the exact check I'll add them to claim 5. Then I'll do the last public issue search and close out. The spin-4 result doesn't depend on them.

### TOOL CALL Bash  2026-12-27T20:56:57

````
command:
cd /WORK/PC-9010965; date -u; tail -qn1 runs/big12.log runs/big13.log
for a in "12 14" "12 18" "12 22" "13 14" "13 18" "13 22"; do set -- $a; (python3 -I out/src/make_cert.py $1 runs/big$1.npz runs/c$1_$2.json.gz $2 1e-6 | tail -1; python3 -I runs/chk.py runs/c$1_$2.json.gz $1) > runs/c$1_$2.txt 2>&1 & done; wait 2>/dev/null; tail -n2 runs/c12_*.txt runs/c13_*.txt
````

### TOOL RESULT  2026-12-27T20:57:12

````
Sun Dec 27 20:56:57 UTC 2026
RESULT d 12 j 5.5 full gamma 0.58157939 dual 0.58157690 pr 2.2e-09 dr 5.3e-09
RESULT d 13 j 6.0 full gamma 0.82342449 dual 0.82343454 pr 9.6e-09 dr 2.4e-06
==> runs/c12_14.txt <==
bytes 1191032
gamma0 0.579538792 l1 1.501e+00 slack 1.8e-40 LOWER BOUND -0.921263643 time 3.7

==> runs/c12_18.txt <==
bytes 2021796
gamma0 0.581531505 l1 9.469e-02 slack 1.8e-40 LOWER BOUND 0.486842416 time 3.8

==> runs/c12_22.txt <==
bytes 2876919
gamma0 0.581579892 l1 5.857e-03 slack 1.8e-40 LOWER BOUND 0.575722393 time 3.9

==> runs/c13_14.txt <==
bytes 1949866
gamma0 0.820386380 l1 2.519e+00 slack 2.0e-40 LOWER BOUND -1.699081829 time 8.0

==> runs/c13_18.txt <==
bytes 3400525
gamma0 0.823428374 l1 1.581e-01 slack 2.0e-40 LOWER BOUND 0.665332667 time 8.1

==> runs/c13_22.txt <==
bytes 4819472
gamma0 0.823424647 l1 9.782e-03 slack 2.0e-40 LOWER BOUND 0.813642248 time 8.2
````

## ASSISTANT  2026-12-27T20:57:16

Both remaining spins are excluded too: F ≥ 0.48 for spin 11/2 and F ≥ 0.66 for spin 6. I'll add them, rerun everything from a clean copy and do the final public issue search.

### TOOL CALL Bash  2026-12-27T20:57:22

````
command:
cd /WORK/PC-9010965
cp runs/c12_18.json.gz out/cert_spin11_2.json.gz; cp runs/c13_18.json.gz out/cert_spin6.json.gz
sed -i 's/"title":"[^"]*"/"title":"No perfect quantum protractor exists for spin 4, nor for spins 9\/2, 5, 11\/2 and 6 (exact proofs)"/' runs/finalize.py
python3 -I runs/finalize.py cert_spin11_2.json.gz,12,0.48,0.581577,11/2 cert_spin6.json.gz,13,0.66,0.823436,6
tail -qn1 runs/big12.log runs/big13.log >> out/runs/relaxation_values.log
cat >> out/log.md <<'E'
- 2026-12-27 20:57 UTC. The runs for spins 11/2 and 6 finished. Exact certificates: F >= 0.48 for spin 11/2 and F >= 0.66 for spin 6. Added to claim 5.
E
T=$(mktemp -d); cp -r out/. $T/; S=$SECONDS; (cd $T && python3 -I verify.py > check_output.txt; echo exit $?; echo secs $((SECONDS-S))); cp $T/check_output.txt out/; grep -E "CLAIM|spin [0-9/]+:|BAD" out/check_output.txt
R=/TOOLS/list_issues.py; python3 -I $R PC-9010965 | head -5; python3 -I $R PC-9010965 --comments 10965 | tail -5
echo "- $(date -u '+%F %H:%M') UTC. Checker rerun from a clean copy, all claims pass. Final public issue search: no solution posted." >> out/log.md
sed -n '/^## 5/,$p' out/proof.md; grep -n "9/2" out/README.md; grep -n ";" out/*.md out/summary.json; rm -rf out/src/__pycache__; du -sh out out/runs; python3 -c "
import json;r=json.load(open('out/summary.json'));print(r['title'],len(r['title']));print(r['result'][-120:]);print(r['notes'][3])"
````

### TOOL CALL Bash  2026-12-27T20:57:23

````
command:
cd /TOOLS; python3 -I list_issues.py --help 2>&1 | head -12; timeout 60 python3 -I list_citing.py 2310.13045 --grep protractor,spin | head -5
````

### TOOL RESULT  2026-12-27T20:57:40

````
9/2, 5, 11/2 and 6
exit 0
secs 16
CLAIM 1: PASS  algebra of the written proof that no spin-4 vector is uniform on x, y, z (logic of the cases: proof.md)
CLAIM 2: PASS  exact sum-of-squares certificate: F >= 0.7494 on the whole spin-4 phase torus (F = 0 is needed)
CLAIM 3: PASS  the minimum of F lies in [0.7494, 0.749481] (explicit point, 50 digits: 0.7494808466)
CLAIM 4: PASS  error constant from claim 2 is >= 0.0024, and a listed probe has worst error <= 0.006114 (inequality chain: proof.md)
   ok   spin 9/2: F >= 0.9345
   ok   spin 5: F >= 0.52
   ok   spin 11/2: F >= 0.48
   ok   spin 6: F >= 0.66
CLAIM 5: PASS  exact certificates exclude perfect protractors for the further spins listed above
CLAIM 6: PASS  negative controls behave as they must
0 issue(s) name PC-9010965
0 issue(s) name PC-9010965
## 5. Theorem 4: further spins

**Theorem 4.** There is no perfect quantum protractor for the spins 9/2, 5, 11/2 and 6.

*Proof.* Lemma 1 and the argument of Section 3 hold for every d. The certificates below have the same format, and `verify.py` checks them with the same exact program. QED

| spin | d | certificate | proved lower bound for F | smallest F found in a direct search (not a proof) |
|---|---|---|---|---|
| 9/2 | 10 | `cert_spin9_2.json.gz` | 0.9345 | 0.936906 |
| 5 | 11 | `cert_spin5.json.gz` | 0.52 | 0.533538 |
| 11/2 | 12 | `cert_spin11_2.json.gz` | 0.48 | 0.581577 |
| 6 | 13 | `cert_spin6.json.gz` | 0.66 | 0.823436 |

For these spins only the certificate is given, not a proof by hand. Spins above 6 stay open.
15:5. **Further spins.** Certificates of the same kind exclude perfect protractors for the spins 9/2, 5, 11/2 and 6. (Section 5.)
7.5M	out
No perfect quantum protractor exists for spin 4, nor for spins 9/2, 5, 11/2 and 6 (exact proofs) 96
as error at most 0.006114 for every axis and angle. Certificates of the same kind also exclude spins 9/2, 5, 11/2 and 6.
Open: spins above 6, an exact construction for spin 7/2, and the exact best worst-case error for spin 4 (between 0.0024 and 0.006114)
[This command modified 2 files you've previously read: out/README.md, out/proof.md. Call Read before editing.]
````

### TOOL RESULT  2026-12-27T20:57:41

````
Traceback (most recent call last):
  File "/TOOLS/list_issues.py", line 52, in <module>
    main(sys.argv[1:])
  File "/TOOLS/list_issues.py", line 31, in main
    pid = "PC-%d" % int(re.search(r"(\d+)", a[0]).group(1))
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'group'
== public issues that name 2310.13045: 0
== papers that cite 2310.13045: 3, 0 with protractor/spin
Shell cwd was reset to /WORK/PC-9010965
````

## ASSISTANT  2026-12-27T20:57:44

The proposal-thread check printed no comments even though one is known to exist, so I'll confirm that check really ran.

### TOOL CALL Bash  2026-12-27T20:57:45

````
command:
sed -n 20,52p /TOOLS/list_issues.py; cd /TOOLS; python3 -I list_issues.py PC-9010965 --comments 10965 | cut -c1-600; echo; python3 -I list_issues.py --comments 10965 2>&1 | tail -12 | cut -c1-600; python3 -I list_issues.py 10965 | head -5
````

### TOOL RESULT  2026-12-27T20:57:47

````
sys.exit("request failed: %s" % r.stdout[:200])
    for c in items:
        print("%s, %s\n  %s\n" % (c["user"]["login"], c["created_at"], re.sub(r"\s+", " ", re.sub(r"<!--.*?-->", "", c["body"], flags=re.S))[:2000]))
    print("%d comment(s) on #%d" % (len(items), n))


def main(a):
    if not a:
        sys.exit(__doc__)
    if a[0] == "--comments":
        return comments(int(a[1].lstrip("#")))
    pid = "PC-%d" % int(re.search(r"(\d+)", a[0]).group(1))
    since = a[a.index("--since") + 1] if "--since" in a else ""
    q = urllib.parse.quote('repo:%s "%s"' % (REPO, pid))
    r = subprocess.run(["curl", "-sL", "--max-time", "40", "-A", UA, "-H", "Accept: application/vnd.github+json",
                        "https://api.github.com/search/issues?q=%s&per_page=50&sort=created&order=desc" % q], capture_output=True, text=True)
    try:
        items = json.loads(r.stdout)["items"]
    except (ValueError, KeyError):
        sys.exit("search failed: %s" % r.stdout[:200])
    n = 0
    for i in items:
        if i["created_at"] < since or not re.search(r"\b%s\b" % pid, i["title"] + " " + (i["body"] or "")[:3000]):
            continue
        n += 1
        m = re.search(r"### Result\s*\n+(.*?)(?=\n### |\Z)", i["body"] or "", re.S)
        print("#%d by %s, %s, labels %s\n  %s\n  Result: %s\n" % (i["number"], i["user"]["login"], i["created_at"],
              ",".join(l["name"] for l in i["labels"]) or "none", i["title"][:160], re.sub(r"\s+", " ", m.group(1))[:600] if m else "(no Result field)"))
    print("%d issue(s) name %s%s" % (n, pid, " since " + since if since else ""))


if __name__ == "__main__":
    main(sys.argv[1:])
0 issue(s) name PC-9010965

Schuture, 2026-12-27T19:39:22Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you. 3. We post the outcome and any questions in this thread. Please answer questions here. This first reply is automatic. The literature check and review are done by people, so th

1 comment(s) on #10965
#8823 by fykuang02, 2026-12-26T09:05:05Z, labels type:solution,no-checker,accepted
  [PC-10965] Solution: Two-frequency comparisons for field-dependent spin exchange exclude fixed-weight detuning fits
  Result: For a reversible bath with a common metric I prove a two-sided comparison between spectra at rescaled frequencies from form bounds on the two decay generators. The Rower et al. low-frequency fits give a ratio of 125.56 for 80 G at 0.4 Hz versus 20 G at 1.6 Hz, exceeding the pure detuning bound of 16. A second frequency excludes even one compensating scalar weight within the stated fit-error boxes. 

1 issue(s) name PC-10965
Shell cwd was reset to /WORK/PC-9010965
````

## ASSISTANT  2026-12-27T20:57:50

The thread has no new comments. The earlier call had simply ignored its second argument. Since this problem has no permanent number yet, I'll also search the public issues by keyword.

### TOOL CALL Bash  2026-12-27T20:57:52

````
command:
cd /WORK/PC-9010965; R=$(grep -oP '^REPO\s*=\s*"\K[^"]+' /TOOLS/list_issues.py); curl -sL --max-time 40 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/search/issues?q=repo:$R+protractor&per_page=20" | python3 -I -c "
import json,sys
for i in json.load(sys.stdin)['items']: print(i['number'],i['created_at'],i['title'][:120])"
echo "- $(date -u '+%F %H:%M') UTC. Keyword search of the public issues and of the proposal thread: only the proposal itself, one automatic comment." >> out/log.md; echo "FINISHED: [setup value]" >> notes.md; tail -2 out/log.md; python3 -m json.tool out/summary.json >/dev/null && echo json ok
````

### TOOL RESULT  2026-12-27T20:57:53

````
10965 2026-12-27T19:30:04Z [New problem] Does a perfect quantum protractor exist for spin 4?
- 2026-12-27 20:57 UTC. Checker rerun from a clean copy, all claims pass. Final public issue search: no solution posted.
- 2026-12-27 20:57 UTC. Keyword search of the public issues and of the proposal thread: only the proposal itself, one automatic comment.
json ok
````

## ASSISTANT  2026-12-27T20:57:54

Done.

## USER  2026-12-27T21:09:51

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T21:09:54

````
command:
cd /WORK/PC-9010965; date -u; ls -la . out | head -60; wc notes_review.md; head -c 12000 notes_review.md
````

### TOOL RESULT  2026-12-27T21:09:54

````
Sun Dec 27 21:09:54 UTC 2026
.:
total 160
drwxrwxr-x   7 user user  4096 Dec 27 21:09 .
drwxrwxr-x 949 user user 36864 Dec 27 21:09 ..
drwxrwxr-x   2 user user  4096 Dec 27 19:54 __pycache__
-rw-rw-r--   1 user user  5342 Dec 27 19:55 notes_statement.md
-rw-rw-r--   1 user user  2653 Dec 27 19:54 cases.py
-rw-rw-r--   1 user user  9357 Dec 27 20:00 code_search.md
-rw-rw-r--   1 user user   759 Dec 27 19:54 crosscheck.py
drwxrwxr-x   6 user user  4096 Dec 27 20:03 dl
drwxrwxr-x   2 user user  4096 Dec 27 19:52 input
-rw-rw-r--   1 user user  1197 Dec 27 19:54 lin.py
-rw-rw-r--   1 user user  2919 Dec 27 20:57 notes.md
drwxrwxr-x   4 user user  4096 Dec 27 20:57 out
-rw-rw-r--   1 user user  2825 Dec 27 19:55 notes_plan.md
-rw-rw-r--   1 user user  4007 Dec 27 20:04 notes_literature.md
-rw-rw-r--   1 user user  1405 Dec 27 19:52 probe1.py
-rw-rw-r--   1 user user  9624 Dec 27 21:09 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 27 20:57 runs

out:
total 7532
drwxrwxr-x 4 user user    4096 Dec 27 20:57 .
drwxrwxr-x 7 user user    4096 Dec 27 21:09 ..
-rw-rw-r-- 1 user user    3616 Dec 27 20:57 README.md
-rw-rw-r-- 1 user user 2021796 Dec 27 20:57 cert_spin11_2.json.gz
-rw-rw-r-- 1 user user  343578 Dec 27 20:15 cert_spin4.json.gz
-rw-rw-r-- 1 user user 1171319 Dec 27 20:24 cert_spin5.json.gz
-rw-rw-r-- 1 user user 3400525 Dec 27 20:57 cert_spin6.json.gz
-rw-rw-r-- 1 user user  696698 Dec 27 20:18 cert_spin9_2.json.gz
-rw-rw-r-- 1 user user    1568 Dec 27 20:57 check_output.txt
-rw-rw-r-- 1 user user    2745 Dec 27 20:57 log.md
-rw-rw-r-- 1 user user     903 Dec 27 20:57 points.json
-rw-rw-r-- 1 user user   14887 Dec 27 20:57 proof.md
-rw-rw-r-- 1 user user    3700 Dec 27 20:57 summary.json
drwxrwxr-x 2 user user    4096 Dec 27 20:24 runs
-rw-rw-r-- 1 user user    2843 Dec 27 20:19 sources.md
drwxrwxr-x 2 user user    4096 Dec 27 20:57 src
-rw-rw-r-- 1 user user   10552 Dec 27 20:20 verify.py
  89 1678 9624 notes_review.md
[setup line removed]
Closest earlier result: Piotrak et al., Perfect quantum protractors, Quantum 8, 1459 (2024), arXiv:2310.13045, Sections 3.3 and 7: existence at j = 1, 3/2, 3, nonexistence at j = 1/2, 2, 5/2, numerics at 7/2, and "the main open problem is the existence of perfect quantum protractors for all values of j >= 4"
[setup line removed]

Review session 2026-12-27, 20:58 to 21:09 UTC. Seven web searches used.

## Does it settle the whole question?

| Part of the question (input/problem.json) | Status | Claim that settles it |
|---|---|---|
| "Can a single initial state identify the angle with certainty for all three axes?" (pure spin-4 probe in C^9, no ancilla, angles 2 pi l/9, axis told at readout) | settled, answer no | Theorem 1 (hand proof), Theorem 2 (certificate) |
| "Find a unit vector or prove none exists such that, for each a, the nine states exp(-2 pi i l J_a/9) psi form an orthonormal basis" | settled, none exists | same |
| Equivalent form: all 27 values of the probabilities equal 1/9, or the integer system in w_k with q in {1, -i} | settled | Lemma 1 uses the same Krawtchouk form with the factor (-i)^k. The gauge is u_4 = 1 instead of w_0 = 1, which changes nothin
[... 8299 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T21:10:13

````
command:
cd /WORK/PC-9010965; cp -r out runs/out_before_review
for a in 2611.21188 1506.06738 1408.5728 1311.5506; do python3 -I /TOOLS/read_paper.py $a | sed -n 2p; done
cat > out/src/best_average_probe.py <<'E'
"""Search for a spin-4 probe with the largest mean of S_x, S_y, S_z. A search, not a proof. usage: best_average_probe.py seed seconds"""
import sys, os, time, numpy as np
from scipy.optimize import minimize
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sos2 import kraw
C=kraw(9); A=[np.eye(9),C,C*(-1j)**np.arange(9)]
def f(x):
    v=x[:9]+1j*x[9:]; n=np.linalg.norm(v); v=v/n; F=1.; G=0
    for M in A:
        a=M@v; m=np.abs(a)+1e-300; t=m.sum(); F-=t*t/27; h=-(2*t/27)*(M.conj().T@(a/m)); G=G+h-v*np.real(np.vdot(v,h))
    return F,np.r_[G.real,G.imag]/n
rng=np.random.default_rng(int(sys.argv[1])); T=time.time(); b=9; n=hits=0
while time.time()-T<float(sys.argv[2]):
    r=minimize(f,rng.normal(size=18),jac=True,method='L-BFGS-B',options=dict(maxiter=2000,ftol=1e-15,gtol=1e-11)); n+=1
    if r.fun<b-1e-8: b=r.fun; x=r.x; hits=1
    elif r.fun<b+1e-8: hits+=1
v=x[:9]+1j*x[9:]; v=v/np.linalg.norm(v)*3; v*=np.exp(-1j*np.angle(v[4]))
print('starts',n,'hits',hits,'smallest average error found %.9f'%b); print([["%.6f"%z.real,"%.6f"%z.imag] for z in v])
E
for s in 1 2 3; do python3 -I out/src/best_average_probe.py $s 30 > runs/avg$s.log & done; wait; cat runs/avg*.log
grep -n "ten\b" out/sources.md out/summary.json | cut -c1-200; sed -n '/^def Fval/,$p' out/verify.py | grep -n "" | head -30 | cut -c1-150
````

### TOOL RESULT  2026-12-27T21:10:43

````
# No complete set of mutually unbiased bases in dimension ten contains the Fourier pair or three product bases
# On biunimodular vectors for unitary matrices
# Sinkhorn normal form for unitary matrices
# Operational constraints on state-dependent formulations of quantum error-disturbance trade-off relations
[1]   Done                    python3 -I out/src/best_average_probe.py $s 30 > runs/avg$s.log
[2]-  Done                    python3 -I out/src/best_average_probe.py $s 30 > runs/avg$s.log
[3]+  Done                    python3 -I out/src/best_average_probe.py $s 30 > runs/avg$s.log
starts 10931 hits 6444 smallest average error found 0.005864919
[['0.744495', '-0.769663'], ['0.385203', '0.801055'], ['-1.090394', '-0.336087'], ['-0.713957', '0.738448'], ['0.889962', '0.000000'], ['-1.028658', '0.070243'], ['-0.532485', '-0.777087'], ['-0.447418', '-0.966848'], ['-0.907568', '-0.071818']]
starts 11149 hits 6454 smallest average error found 0.005864919
[['-0.692611', '0.776997'], ['-0.714801', '-0.563865'], ['0.021014', '1.044331'], ['0.764810', '-0.668732'], ['0.963821', '0.000000'], ['-0.668732', '-0.764810'], ['-0.021014', '-1.044331'], ['0.563865', '-0.714801'], ['-0.692611', '0.776997']]
starts 11022 hits 6427 smallest average error found 0.005864919
[['-0.907568', '-0.071818'], ['-0.966848', '0.447418'], ['0.532485', '0.777087'], ['-0.070243', '-1.028658'], ['0.889962', '-0.000000'], ['0.738448', '0.713957'], ['1.090394', '0.336087'], ['-0.801055', '0.385202'], ['0.744495', '-0.769663']]
out/sources.md:10:- https://arxiv.org/abs/2611.21188 (No complete set of mutually unbiased bases in dimension ten). Read: abstract and introduction in part. Taken: Theorem A, no vector is unbiased to 
out/summary.json:8: "checker_note": "verify.py tests the algebra of the written proof exactly and checks the integer certificates in integer and rational arithmetic, without repeating any search. It al
out/summary.json:14:  "No complete set of mutually unbiased bases in dimension ten, https://arxiv.org/abs/2611.21188, abstract and Theorem A, a neighbouring nonexistence statement for other bases",
out/summary.json:22:  "What rests on the written proof: the case logic of claim 1 and the inequality chain of claim 4",
1:def Fval(d,u):
2:    n=d-1; tot=mp.mpf(0)
3:    for w in (mp.mpc(1),mp.mpc(0,-1)):
4:        for r in range(d):
5:            A=mp.fsum([K(n,r,k)*mp.sqrt(mp.mpf(comb(n,k))/(2**n*comb(n,r)))*w**k*u[k] for k in range(d)]); tot+=(abs(A)**2-1)**2
6:    return tot
7:def error_bound(d,g):
8:    """average error over the three axes, from F >= g (Theorem 3). 50 digits, result lowered by 1e-30."""
9:    g=mp.mpf(g.numerator)/g.denominator; k=mp.sqrt(1+mp.sqrt(g))-1; tau=k*k/(2*d)
10:    return (2-2*mp.sqrt(1-tau*(2-tau)/2))/3-mp.mpf(10)**-30
11:def load(name): return json.load(gzip.open(os.path.join(HERE,name)))
12:
13:if __name__=="__main__":
14:    claim(1,claim1(),'algebra of the written proof that no spin-4 vector is uniform on x, y, z (logic of the cases: proof.md)')
15:    T9=target(9); C9=load('cert_spin4.json.gz'); g9=lower_bound(C9,T9)
16:    claim(2,g9>=Fr(7494,10000) and eigenbasis_ok(8),'exact sum-of-squares certificate: F >= 0.7494 on the whole spin-4 phase torus (F = 0 is needed
17:    pt=json.load(open(os.path.join(HERE,'points.json')))
18:    v=Fval(9,[mp.expjpi(mp.mpf(x)) for x in pt['spin4_minimum_angles_over_pi']])
19:    claim(3,v<mp.mpf('0.749481') and g9>=Fr(7494,10000),'the minimum of F lies in [0.7494, 0.749481] (explicit point, 50 digits: %s)'%mp.nstr(v,10)
20:    e9=error_bound(9,g9); w=[mp.mpc(*map(mp.mpf,z)) for z in pt['spin4_probe']]; nn=mp.sqrt(mp.fsum(abs(z)**2 for z in w)); w=[z/nn for z in w]
21:    S=[mp.fsum(abs(z) for z in w)**2/9]
22:    for ph in (mp.mpc(1),mp.mpc(0,-1)):
23:        S.append(mp.fsum(abs(mp.fsum(K(8,r,k)*mp.sqrt(mp.mpf(comb(8,k))/(256*comb(8,r)))*ph**k*w[k] for k in range(9))) for r in range(9))**2/9)
24:    claim(4,e9>=mp.mpf('0.0024') and 1-min(S)<=mp.mpf('0.006114'),'error constant fro
[... 459 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T21:11:10

````
command:
cd /WORK/PC-9010965
cat > runs/rev.py <<'E'
import json
def sub(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
s=open('out/verify.py').read()
i=s.index('def Fval(d,u):'); j=s.index('def load(name)')
s=s[:i]+'''iv=mp.iv; iv.dps=50
def amplitudes(d,u,y):
    """intervals for |sum_k c(r,k) q^k u_k|, r = 0..d-1, with q = 1 (x axis) or q = -i (y axis). u is a list of (real, imaginary) intervals."""
    n=d-1; v=[]
    for k,(a,b) in enumerate(u): v.append([(a,b),(b,-a),(-a,-b),(-b,a)][k%4] if y else (a,b))      # times (-i)^k
    out=[]
    for r in range(d):
        c=[K(n,r,k)*iv.sqrt(iv.mpf(comb(n,k))/iv.mpf(2**n*comb(n,r))) for k in range(d)]
        re=sum((c[k]*v[k][0] for k in range(d)),iv.mpf(0)); im=sum((c[k]*v[k][1] for k in range(d)),iv.mpf(0))
        out.append(iv.sqrt(re**2+im**2))
    return out
def Fval(d,u):
    """interval that contains F at the phase vector u"""
    return sum(((a**2-1)**2 for y in (0,1) for a in amplitudes(d,u,y)),iv.mpf(0))
def success(z):
    """intervals for S_x, S_y, S_z of a spin-4 probe given by decimal strings (real, imaginary), normalised here"""
    w=[(iv.mpf(a),iv.mpf(b)) for a,b in z]; N=sum((a**2+b**2 for a,b in w),iv.mpf(0))
    mod=[amplitudes(9,w,0),amplitudes(9,w,1),[iv.sqrt(a**2+b**2) for a,b in w]]
    return [sum(m,iv.mpf(0))**2/(9*N) for m in mod]
def error_bound(d,g):
    """interval for the constant of Theorem 3 (average error over the three axes) from F >= g"""
    g=iv.mpf(g.numerator)/iv.mpf(g.denominator); k=iv.sqrt(1+iv.sqrt(g))-1; tau=k**2/(2*d)
    return (2-2*iv.sqrt(1-tau*(2-tau)/2))/3
def enclosures_ok():
    """the interval functions against plain 50-digit arithmetic (up to 1e-45) at fixed pseudo-random phases and at the phases 0"""
    rng=np.random.default_rng(1); tiny=mp.mpf(10)**-45; good=True
    for case in range(4):
        x=[int(t) for t in rng.integers(0,10**6,9)] if case else [0]*9
        u=[mp.expjpi(mp.mpf(t)/10**6) for t in x]; tot=mp.mpf(0)
        for q in (mp.mpc(1),mp.mpc(0,-1)):
            for r in range(9): tot+=(abs(mp.fsum(K(8,r,k)*mp.sqrt(mp.mpf(comb(8,k))/(256*comb(8,r)))*q**k*u[k] for k in range(9)))**2-1)**2
        I=Fval(9,phases(['%d/1000000'%t for t in x])); good&=bool(mp.mpf(I.a)-tiny<=tot<=mp.mpf(I.b)+tiny and mp.mpf(I.delta)<tiny)
    return good
def phases(x):
    """(cos pi t, sin pi t) as intervals, t = decimal strings or fractions"""
    out=[]
    for t in x:
        t=Fr(t); t=iv.pi*iv.mpf(t.numerator)/iv.mpf(t.denominator); out.append((iv.cos(t),iv.sin(t)))
    return out
'''+s[j:]
i=s.index("    v=Fval(9,[mp.expjpi"); j=s.index("    res=[]\n")
s=s[:i]+'''    r=[note(enclosures_ok(),'interval functions agree with plain 50-digit arithmetic')]
    v=Fval(9,phases(pt['spin4_minimum_angles_over_pi']))
    claim(3,all(r) and v.b<iv.mpf('0.749481').a and g9>=Fr(7494,10000),'the minimum of F lies in [0.7494, 0.749481] (upper end: interval evaluation at an explicit point)')
    e9=error_bound(9,g9); worst=[1-t for t in success(pt['spin4_probe'])]; avg=1-sum(success(pt['spin4_average_probe']),iv.mpf(0))/3
    r=[note(all(t.b<=iv.mpf('0.006114').a for t in worst),'first listed probe: error <= 0.006114 for each axis (interval)'),
       note(avg.b<=iv.mpf('0.005865').a,'second listed probe: error averaged over the axes <= 0.005865 (interval)')]
    claim(4,all(r) and e9.a>=iv.mpf('0.0024').b,'error constant from claim 2 is >= 0.0024, listed probes reach 0.006114 (worst) and 0.005865 (average) (inequality chain: proof.md)')
'''+s[j:]
i=s.index("    th=mp.atan"); j=s.index("    c7=copy")
s=s[:i]+'''    # published spin-3 example, order m = 3..-3, theta = atan(sqrt15)/2, so cos theta = sqrt(5/8), sin theta = sqrt(3/8)
    ct,st,h=iv.sqrt(iv.mpf(5)/8),iv.sqrt(iv.mpf(3)/8),iv.sqrt(iv.mpf(1)/2); one=(iv.mpf(1),iv.mpf(0))
    def ph(sg,m): 
        a,b={1:(h,h),3:(-h,h),-1:(h,-h),-3:(-h,-h)}[m]; return (a*ct-b*sg*st,a*sg*st+b*ct)      # exp(i(sg theta + m pi/4))
    good=[ph(-1,-1),(h,h),ph(1,3),one,ph(-1,1),(h,-h),ph(1,-3)]
    r.append(note(Fval(7,good).b<mp.mpf(10)**-40,'control: the published spin-3 protractor has F = 0 (below 1e-40)'))
    c,q=iv.cos(iv.mpf(1)/10),iv.sin(iv.mpf(1)/10); a,b=good[0]
    r.append(note(Fval(7,[(a*c-b*q,a*q+b*c)]+good[1:]).a>mp.mpf('1e-3'),'control: the same vector with one phase moved has F > 0'))
'''+s[j:]
a='''np.add.at(lo,inv,V&((1<<30)-1)); np.add.at(hi,inv,V>>30)   # < 2^30 * 2^33
    if len(V)>=2**31: raise ValueError('too many terms')
'''
assert s.count(a)==1
s=s.replace(a,'''np.add.at(lo,inv,V&((1<<30)-1)); np.add.at(hi,inv,V>>30)
''').replace('''    U,inv=np.unique(np.concatenate(allk)''','''    if sum(len(x) for x in allv)>=2**30: raise ValueError('too many terms')   # then both sums below stay under 2^30 * 2^32
    U,inv=np.unique(np.concatenate(allk)''')
a="'Case d0 = 0: |s0| = 2 but P0^2 = 5/14 < 4. Case d2 = 0: s0 = 0 but P0 = sqrt70/14'"
assert s.count(a)==1
s=s.replace(a,"'Case s_2 = 0 (then X0 = 4): |s0| = 2 but P0^2 = 5/14 < 4. Lemma 4, d_2 = 0 (then X0 = 0): s0 = 0 but P0 = sqrt70/14'")
s=s.replace("'Final case: s0 =","'Case s_2 not 0: s0 =")
s=s.replace('Certificates are checked in integer and rational arithmetic. No','Certificates are checked in integer and rational arithmetic, explicit points in interval arithmetic (50 digits). No')
open('out/verify.py','w').write(s)
o=json.load(open('out/points.json'))
o['spin4_average_probe']=[['0.744495','-0.769663'],['0.385203','0.801055'],['-1.090394','-0.336087'],['-0.713957','0.738448'],['0.889962','0.000000'],['-1.028658','0.070243'],['-0.532485','-0.777087'],['-0.447418','-0.966848'],['-0.907568','-0.071818']]
o['about']=o['about'].replace('spin4_probe is a list','spin4_probe (small worst error) and spin4_average_probe (small average error) are lists')
json.dump(o,open('out/points.json','w'),indent=1)
E
python3 -I runs/rev.py; cd out; time python3 -I verify.py; echo exit $?
````

### TOOL RESULT  2026-12-27T21:11:26

````
ok   Lemma 1: eigenvectors of J_x and J_y (integers)
   ok   Lemma 1: amplitudes r and 8-r equal E+O and E-O for x and y
   ok   Lemma 2: rows 1 and 3 give X0+X2 = X1+X3 = 4
   ok   Lemma 2: row 4, x minus y, gives S = -(3 sqrt70/35) P2
   ok   Lemma 2: row 4, x plus y, gives P0 = sqrt70 (2-X0)/28
   ok   Lemma 3: determinant 448(9 c1^2 s3^2 + 2 c1 c3 s1 s3 + 9 c3^2 s1^2)
   ok   Lemma 3: 9A^2 +- 2AB + 9B^2 = 8(A^2+B^2) + (A +- B)^2 > 0
   ok   Case s_2 not 0: s0 = -3 sqrt70/35 < 0 but row 4 needs s0 > 0
   ok   Case s_2 = 0 (then X0 = 4): |s0| = 2 but P0^2 = 5/14 < 4. Lemma 4, d_2 = 0 (then X0 = 0): s0 = 0 but P0 = sqrt70/14
CLAIM 1: PASS  algebra of the written proof that no spin-4 vector is uniform on x, y, z (logic of the cases: proof.md)
CLAIM 2: PASS  exact sum-of-squares certificate: F >= 0.7494 on the whole spin-4 phase torus (F = 0 is needed)
   ok   interval functions agree with plain 50-digit arithmetic
CLAIM 3: PASS  the minimum of F lies in [0.7494, 0.749481] (upper end: interval evaluation at an explicit point)
   ok   first listed probe: error <= 0.006114 for each axis (interval)
   ok   second listed probe: error averaged over the axes <= 0.005865 (interval)
CLAIM 4: PASS  error constant from claim 2 is >= 0.0024, listed probes reach 0.006114 (worst) and 0.005865 (average) (inequality chain: proof.md)
   ok   spin 9/2: F >= 0.9345
   ok   spin 5: F >= 0.52
   ok   spin 11/2: F >= 0.48
   ok   spin 6: F >= 0.66
CLAIM 5: PASS  exact certificates exclude perfect protractors for the further spins listed above
   ok   control: a changed certificate proves nothing
   ok   control: the published spin-3 protractor has F = 0 (below 1e-40)
   ok   control: the same vector with one phase moved has F > 0
   ok   control: a certificate with the wrong scale proves nothing
CLAIM 6: PASS  negative controls behave as they must

real	0m15.973s
user	0m15.061s
sys	0m0.900s
exit 0
````

## ASSISTANT  2026-12-27T21:11:30

The checker passes with interval evaluation throughout. Now the text: README, proof, sources, `summary.json` and log.

### TOOL CALL Bash  2026-12-27T21:11:47

````
command:
cd /WORK/PC-9010965
grep -n "50 digits\|0.006114\|Case\*\|\*Case\|searches\|search (not" out/proof.md out/README.md | cut -c1-230
cat > runs/rev2.py <<'E'
import json,re
def sub(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,s.count(a),a[:80]); s=s.replace(a,b)
    open(p,'w').write(s)
sub('out/proof.md',[
("*Case s_2 = 0.* Then X_0 = 4 by Lemma 2(a), so","*Case s_2 = 0.* Then X_0 = 4 by Lemma 2(a) (equivalently d_0 = 0), so"),
("with F = 0.74948085 (50 digits). QED","with F = 0.74948085 (rounded). `verify.py` evaluates F there in interval arithmetic with 50 digits, and the upper end of the interval is below 0.749481. QED"),
("it is above 0.0024 (evaluated with 50 digits in `verify.py`).","it is above 0.0024 (interval arithmetic with 50 digits in `verify.py`)."),
("The best worst-case error lies between 0.0024 and 0.006114. The upper number was found in a search and was not proved optimal.",
 "A second listed probe has an error of at most 0.005865 averaged over the axes and angles. Both upper values are checked in interval arithmetic.\nThe bound 0.0024 is for the average error. So the best average error lies between 0.0024 and 0.005865, and the best worst-case error lies between 0.0024 and 0.006114.\nThe lower bound is therefore at most a factor of about 2.5 below the best average error. The two probes were found in searches and were not proved optimal."),
("It agrees with the value (success above 0.99388) stated in the problem.","The value 0.006114 agrees with the one stated in the problem (success above 0.99388)."),
("smallest F found in a direct search (not a proof) |","upper value for min F: a direct search found F at most (not a proof) |"),
])
sub('out/README.md',[
("An explicit point gives the upper end.","An explicit point gives the upper end (interval arithmetic)."),
("   A listed probe has error at most 0.006114 for every axis and angle. (","   One listed probe has error at most 0.006114 for every axis and angle, and another has average error at most 0.005865. (Both in interval arithmetic. They come from searches and are not proved optimal. "),
("- The exact best worst-case error for spin 4. It lies between 0.0024 and 0.006114.","- The exact best errors for spin 4. The average error lies between 0.0024 and 0.005865, the worst-case error between 0.0024 and 0.006114. The lower bound is probably not sharp."),
("`best_probe.py` and `multistart*.py` are direct searches,","`best_probe.py`, `best_average_probe.py` and `multistart*.py` are direct searches,"),
])
F="No complete set of mutually unbiased bases in dimension ten contains the Fourier pair or three product bases"
sub('out/sources.md',[("(No complete set of mutually unbiased bases in dimension ten)","(%s)"%F)])
r=json.load(open('out/summary.json'))
r['sources']=[x.replace("No complete set of mutually unbiased bases in dimension ten,",F+",") for x in r['sources']]
a="A listed probe has error at most 0.006114 for every axis and angle."; assert a in r['result']
r['result']=r['result'].replace(a,"One listed probe has error at most 0.006114 for every axis and angle, and another has average error at most 0.005865.")
r['checker_note']="verify.py tests the algebra of the written proof exactly, checks the integer certificates in integer and rational arithmetic, and evaluates the listed points in interval arithmetic, without repeating any search. It also confirms that the published spin-3 protractor gives F = 0 and that damaged certificates give no bound."
i=[k for k,x in enumerate(r['notes']) if x.startswith('Open:')][0]
r['notes'][i]="Open: spins above 6, an exact construction for spin 7/2, and the exact best errors for spin 4 (average between 0.0024 and 0.005865, worst case between 0.0024 and 0.006114)"
json.dump(r,open('out/summary.json','w'),indent=1)
E
python3 -I runs/rev2.py && cat runs/avg*.log | grep starts > out/runs/average_error_search.log
T=$(mktemp -d); cp -r out/. $T/; (cd $T && python3 -I verify.py > check_output.txt; echo exit $?); cp $T/check_output.txt out/; grep -c PASS out/check_output.txt; grep -E "BAD|FAIL" out/check_output.txt
D=$(date -u '+%F %H:%M'); cat >> out/log.md <<E
- $D UTC. Corrections after an internal review, which found no fatal problem.
  - Gave the full title of arXiv:2611.21188 in the source list and in the result file.
  - The checker and the proof now use the same case names (s_2 = 0 and s_2 not 0).
  - The listed points, the constant 0.0024 and the spin-3 controls are now evaluated in interval arithmetic instead of plain 50-digit arithmetic. No printed bound changed.
  - The test for too many terms in the certificate check now comes before the accumulation.
  - Search values in the table of Section 5 are called upper values.
  - Separated the average error from the worst-case error. Three searches for the average error gave the same best value. The new listed probe has average error at most 0.005865.
  - Checker rerun from a clean copy, exit code 0, all six claims pass.
E
R=/TOOLS/list_issues.py; python3 -I $R PC-9010965; python3 -I $R --comments 10965 | tail -1
curl -sL --max-time 40 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/search/issues?q=repo:$(grep -oP '^REPO\s*=\s*"\K[^"]+' $R)+protractor" | python3 -I -c "
import json,sys
for i in json.load(sys.stdin)['items']: print(i['number'],i['title'][:90])"
grep -n ";" out/*.md out/summary.json; grep -rniE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]" out --include=*.md --include=*.json --include=*.py --include=*.txt --include=*.log | head
rm -rf out/src/__pycache__; sed -n 9,17p out/README.md; grep -n "Remark" -A6 out/proof.md; python3 -I -c "import json;json.load(open('out/summary.json'));print('json ok')"; echo "Revision $D: all 7 review points handled" >> notes.md
````

### TOOL RESULT  2026-12-27T21:12:04

````
out/proof.md:131:*Case s_2 = 0.* Then X_0 = 4 by Lemma 2(a), so s_0 = 2 or -2. Lemma 2(c) gives s_0 = -sqrt70/14, whose square is 5/14. Contradiction.
out/proof.md:133:*Case s_2 not 0.* By the claim in Lemma 4 and f = +-i, Im s_2 = 0, so s_2 is real and not zero. Lemma 2(b) reads s_0 s_2 = -(3 sqrt70/35) s_2, so s_0 = -3 sqrt70/35 < 0 and X_0 = 18/35.
out/proof.md:162:For the upper end, `points.json` lists an explicit phase vector with F = 0.74948085 (50 digits). QED
out/proof.md:195:This increases with g. With d = 9 and the g of Theorem 2 it is above 0.0024 (evaluated with 50 digits in `verify.py`).
out/proof.md:198:*Remark.* `points.json` lists a probe with S_a >= 0.993886 for all three axes. The Fourier measurement reaches S_a for every angle, so the error 0.006114 is achievable.
out/proof.md:199:The best worst-case error lies between 0.0024 and 0.006114. The upper number was found in a search and was not proved optimal. It agrees with the value (success above 0.99388) stated in the problem.
out/proof.md:207:| spin | d | certificate | proved lower bound for F | smallest F found in a direct search (not a proof) |
out/README.md:14:   A listed probe has error at most 0.006114 for every axis and angle. (Section 4. The checker evaluates the constants. The chain of inequalities rests on the written proof.)
out/README.md:28:- `src/`: the programs that found the certificates and the listed vectors. No proof depends on them. `sos2.py` is the semidefinite solver, `make_cert.py` rounds its result, `best_probe.py` and `multistart*.py` are
out/README.md:44:- The exact best worst-case error for spin 4. It lies between 0.0024 and 0.006114.
exit 0
6
0 issue(s) name PC-9010965
1 comment(s) on #10965
10965 [New problem] Does a perfect quantum protractor exist for spin 4?

1. **Nonexistence, by hand.** No spin-4 vector is uniform in the eigenbases of J_x, J_y and J_z. (`proof.md`, Section 2. The checker tests the algebra exactly. The logic of the cases rests on the written proof.)
2. **Nonexistence, by certificate.** Let F(u) be the sum of (9p-1)^2 over the 18 probabilities on x and y, for a vector that is uniform on z with phases u. Then F(u) >= 0.7494 for all phases. A solution needs F = 0. (Section 3, integer and rational arithmetic.)
3. **The gap is sharp.** The minimum of F lies in [0.7494, 0.749481]. An explicit point gives the upper end (interval arithmetic).
4. **Unavoidable error.** For every spin-4 probe, pure or mixed, without an ancilla, and all measurements chosen after the axis is known, the error averaged over axes and angles is at least 0.0024.
   One listed probe has error at most 0.006114 for every axis and angle, and another has average error at most 0.005865. (Both in interval arithmetic. They come from searches and are not proved optimal. Section 4. The checker evaluates the constants. The chain of inequalities rests on the written proof.)
5. **Further spins.** Certificates of the same kind exclude perfect protractors for the spins 9/2, 5, 11/2 and 6. (Section 5.)
6. **Controls.** The checker finds F = 0 for the published spin-3 protractor, F > 0 when one phase is moved, and gets no bound from a damaged certificate.

198:*Remark.* `points.json` lists a probe with S_a >= 0.993886 for all three axes. The Fourier measurement reaches S_a for every angle, so the error 0.006114 is achievable.
199-A second listed probe has an error of at most 0.005865 averaged over the axes and angles. Both upper values are checked in interval arithmetic.
200-The bound 0.0024 is for the average error. So the best average error lies between 0.0024 and 0.005865, and the best worst-case error lies between 0.0024 and 0.006114.
201-The lower bound is therefore at most a factor of about 2.5 below the best average error. The two probes were found in searches and were not proved optimal. The value 0.006114 agrees with the one stated in the problem (success above 0.99388).
202-
203-## 5. Theorem 4: further spins
204-
json ok
````

## ASSISTANT  2026-12-27T21:12:10

All the fixable problems in `notes_review.md` are fixed. The checker, rerun from a clean copy, exits 0 with all six claims passing. No previously stated bound changed.

1. **Title:** `sources.md` and `summary.json` now give the full title of arXiv:2611.21188.
2. **Case names:** the checker and the proof now both say "s_2 = 0" and "s_2 not 0".
3. **Rounding:** the upper ends 0.749481 and 0.006114, the constant 0.0024 and the spin-3 controls are now evaluated in interval arithmetic. The "too many terms" test now runs before the accumulation.
4. **Section 5 table:** the direct-search values are now labelled as upper values ("at most").
5. **Average and worst-case error:** these are now kept apart everywhere. I added a second probe with average error at most 0.005865, so the best average error lies between 0.0024 and 0.005865. The best worst-case error lies between 0.0024 and 0.006114.
6. **Pending proposal:** nothing to fix in `out/`. The problem still has no permanent number, which is for the release stage. Its thread still has only the automatic comment, and no solution has been posted.
7. **Narrow-case risk:** this is a grading judgement, not an error. The README already quotes the paper's "main open problem" sentence, covers spins 9/2, 5, 11/2 and 6, and says that spins above 6 stay open.

`README.md`, `proof.md`, `points.json`, `check_output.txt`, `summary.json` and `log.md` are updated to match.

Done.
