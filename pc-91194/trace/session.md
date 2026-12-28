# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91194. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-27T20:10:58 to 2026-12-27T20:45:54.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-27T20:10:59

[Instruction text removed. It starts the work on PC-91194 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-27T20:11:01

````
command:
cd /WORK/PC-9010695; date -u; ls -la . input out 2>/dev/null; wc *.md input/*; head -c 6000 notes_plan.md

description:
List folder and show the plan
````

### TOOL RESULT  2026-12-27T20:11:01

````
Sun Dec 27 20:11:01 UTC 2026
.:
total 132
drwxrwxr-x   7 user user  4096 Dec 27 20:10 .
drwxrwxr-x 933 user user 36864 Dec 27 20:10 ..
-rw-rw-r--   1 user user  5500 Dec 27 15:20 notes_statement.md
-rw-rw-r--   1 user user  9886 Dec 27 20:07 code_search.md
drwxrwxr-x   4 user user  4096 Dec 27 20:09 dl
drwxrwxr-x   2 user user  4096 Dec 27 15:14 input
drwxrwxr-x   2 user user  4096 Dec 27 20:10 out
-rw-rw-r--   1 user user  4537 Dec 27 15:20 notes_plan.md
-rw-rw-r--   1 user user  4965 Dec 27 20:10 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 27 15:19 runs
drwxrwxr-x   3 user user  4096 Dec 27 20:10 scripts

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 27 15:14 .
drwxrwxr-x 7 user user 4096 Dec 27 20:10 ..
-rw-rw-r-- 1 user user    2 Dec 27 15:14 accepted_results.json
-rw-rw-r-- 1 user user 6402 Dec 27 15:14 problem.json
-rw-rw-r-- 1 user user  856 Dec 27 15:14 proposal_comments.md
-rw-rw-r-- 1 user user 5982 Dec 27 15:14 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 27 15:14 related_index.md
-rw-rw-r-- 1 user user    2 Dec 27 15:14 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 20:10 .
drwxrwxr-x 7 user user 4096 Dec 27 20:10 ..
-rw-rw-r-- 1 user user  688 Dec 27 20:10 log.md
-rw-rw-r-- 1 user user  961 Dec 27 20:10 sources.md
   64  1125  5500 notes_statement.md
   70   266  9886 code_search.md
   55   828  4537 notes_plan.md
   30   782  4965 notes_literature.md
    0     1     2 input/accepted_results.json
    8   668  6402 input/problem.json
   14   140   856 input/proposal_comments.md
   85   683  5982 input/proposal_issue.md
    1    12    70 input/related_index.md
    0     1     2 input/related_issues.json
  484  6905 52751 total
[setup line removed]

## Main target
Theorem: there is exactly one marginal kappa > 2 (answer YES), and it lies in a certified short interval around 5.456636677.
Corollary: the reaction vanishes for every kappa below it, and rapid rise occurs for every kappa above it.

## What counts as settled
A proof that the exceptional set of the shooting problem is a singleton, or two certified distinct marginal parameters.
The proof must cover all kappa in (2, infinity) and all q (no finite cutoff), and must include or re-derive the reduction from the vector equations.

## Routes
Route A (best): interval arithmetic outside a tiny window, cone argument inside it.
1. Physical limit is equivalent to the reduced system (proposal note, Sections 4 to 13). Known from the attached note, re-derive in our own words. I read these sections and tested the limit numerically, I did not reviewer every estimate.
2. kappa <= 2.01 gives a zero (Z), kappa >= 64 gives growth (G). Known (note, Sections 12, 14, 15). Re-prove or absorb in step 3.
3. Interval integration: [2.01, K-w] is in Z, [K+w, 64] is in G, with w about 1e-7. Routine, not done yet.
4. Interval integration with the kappa-variation on [K-w, K+w] up to Q about 8.5: variation (al, xi) satisfies al < 0, xi > -al, and a(Q) is bounded below. Routine, not done yet.
5. Tail lemma for q >= Q: every marginal orbit has x > 0 and p <= 1/2. Paper sketch in notes_statement.md. Routine to finish.
6. Two marginal orbits in the window: their difference stays in the cone and grows exponentially, while 0 < x < (1+q)/2. Contradiction. Paper sketch in notes_statement.md.
7. Existence: Z and G are open, disjoint, nonempty. Known (note, Section 16).
Open steps: none 
[... 2805 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T20:11:02

````
command:
cd /WORK/PC-9010695; python3 -I /TOOLS/list_issues.py PC-9010695 | head -60; cat [agent-state path redacted] 2>/dev/null | head -30

description:
List public issues on this problem
````

### TOOL RESULT  2026-12-27T20:11:03

````
0 issue(s) name PC-9010695
````

### TOOL CALL Bash  2026-12-27T20:11:06

````
command:
cd /WORK/PC-9010695; cat notes_statement.md; echo =====; cat notes_literature.md
````

### TOOL CALL Bash  2026-12-27T20:11:06

````
command:
cd /WORK/PC-9010695; cat input/proposal_issue.md input/proposal_comments.md input/related_index.md; ls -R dl scripts runs | head -60; cat out/log.md out/sources.md; head -c 2500 input/problem.json
````

### TOOL RESULT  2026-12-27T20:11:06

````
# Brief: exactly one marginal launch parameter (pending proposal 10695)

## Exact statement
Full text: input/proposal_issue.md. Unit mass, radius, gravity, friction coefficient. l = 1/5, inertia (4/25) Id.
b = l u - z, h = 1 - l u_z, v_A = v + P(omega x b), u' = omega x u, v' = -N v_A, omega' = N G, G = (25/4) b x (z - v_A).
D N = 1 - l [omega x (omega x u)]_z, D = 1 + l (G x u)_z. Follow only while D, N > 0.
Fix kappa > 2, spin Omega > 5 kappa, omega = Omega z, v = 0, u = (sqrt(5 kappa/Omega), 0, sqrt(1 - 5 kappa/Omega)). r = (kappa + sqrt(kappa^2-4))/2.
kappa is marginal if for every fixed real s the regular positive branch persists through t(s) = ((log Omega)/r + s)/Omega for all large Omega,
U(s) = lim h'(t(s)) exists finitely, and U(s)/log s -> 1/2 as s -> infinity.
Task: prove or disprove that there is exactly one marginal kappa. Success = singleton proved, or two marginal values certified.

## Reduced problem (dl/repo/proof.md, Sections 4 to 13, lines 78 to 339)
a' = 0.4 q, x' = p(a-x) - q, q' = p, p = B/(1+q), B = x + C, C = 0.2 (x^2+q^2)/a.
Start (s -> -inf): (a-kappa, x, q) = L e^{rs}(0.4/r, r, 1) + O(e^{2rs}), L = 5 kappa/(r(2r-kappa)).
Z = first zero of p at finite s. G = entry into q>1, x>a/2, a>64, a>2.5(1+q). Z, G open and disjoint. Marginal = neither.
Proved in the note:
- Sec 11: |x| <= a, C <= a/5, p <= 1.2 a/(1+q). No zero implies q -> inf. d(a^2)/dq >= (2/3) q (1+q).
- Sec 12: G region is invariant, p stays positive. kappa >= 64 is in G.
- Sec 13: marginal orbits have b = x/a -> 0, b < 1/2 eventually, (log a)/q -> 0.4.
- Sec 14, 15: kappa <= 2.01 is in Z (rational certificate dl/repo/barrier.py, not run here).
- Sec 16: existence by connectedness.
Reduction from the vector equations: Sec 5 to 10, lines 111 to 259. Read, not refereed line by line.

## q-form
a_q = 0.4 q/p, x_q = a - x - q/p. Independent of the time shift L. Start: a = kappa + 0.4 q/r + ..., x = r q + ...
kappa-variation (al, xi), started at (1, 0) with xi ~ r'(kappa) q, r' = r^2/(r^2-1):
 al' = 0.4 (m al - n xi), xi' = (1-m) al + (n-1) xi
 n = q (1 + 0.4 x/a) / (p^2 (1+q)) > 0, m = 0.2 q (x^2+q^2) / (a^2 p^2 (1+q)) > 0.

## Proof plan (Q about 8.5, window W = [K-w, K+w], K about 5.4566366772539, floating only)
T1. x > 0 on marginal orbits for q >= Q. If x <= 0 then p <= C/(1+q), so q/p >= 5a(1+q)q/(x^2+q^2), which beats a - x
    because |x| is small against q (use p > 0 and a^2 >= (2/9) q^3 + ...). So x_q <= -c a and B reaches 0 at finite q. Write the constants.
T2. p <= 1/2 on marginal orbits for q >= Q. From (1+q) p_q = a + 1.4x - q/p - (2q+3)p:
    on p = 1/2 the sign is that of g = a + 1.4x - 3q - 1.5. With a^2 >= a(Q)^2 + (2/9)(q^3-Q^3) + (q^2-Q^2)/3 one needs g > 0 for all q >= Q.
    Then p > 1/2 once implies p >= 1/2 forever, so a_q <= 0.8 q and a is at most quadratic, against (log a)/q -> 0.4.
    Grid margins of g: -0.43 at Q=8, +2.9 at Q=8.5 (scripts/m85.py, a(Q)=31.7), +7.3 at Q=9. Needs a proof, not only a grid.
T3. Two marginal orbits in W, difference (al, xi). q/p is a function of (a,x), so the difference solves the same linear system with m, n averaged on the segment.
    The segment stays in {x > 0, 0 < p <= 1/2}: x > 0 gives p > 0, and (x^2+q^2)/a is convex in (a,x), so {p <= 1/2} is convex.
    There n >= 4q/(1+q) >= 3.57 for q >= 8.5.
T4. Cone D = xi + al > 0, al < 0. D' = D(0.6n - 1) + al(2 - 0.6(m+n)). Need m+n >= 10/3, true by T3. Then D' >= 1.1 D.
    al' < 0 stays true because xi > 0. So xi >= D grows exponentially, against 0 < x < (1+q)/2 on both orbits. Hence at most one marginal kappa in W.
T5. At q = Q the difference is the integral of the variation over kappa, and the cone is convex.
    So certify al < 0 and xi + al > 0 at Q for all kappa in W, with p > 0 up to Q. Floating: xi/|al| = 2.16 at 8.5, 2.25 at 9.
T6. Certify [2.01, K-w] in Z and [K+w, 64] in G by interval integration.

Data near K (floating, scripts/margins.py part 1): a(8.5) = 31.72, x(8.5) = 2.21, xi(8.5) = 3.1e5. a(9) = 38.36, x(9) = 2.01, xi(9) 
[... 6470 more characters cut ...]
````

### TOOL RESULT  2026-12-27T20:11:06

````
# [Newly posed problem] Is there only one marginal launch between loss of contact and rapid rise of a high-spin tippe top?

### Origin

Newly posed from my own research

### Field

Classical mechanics — sliding rigid bodies, unilateral contact and fast rotation.

### Statement

Use unit mass, radius, gravity and load-dependent viscous coefficient. Let $z$ be the upward unit vector, $P$ the horizontal projection, $\ell=1/5$, and take a spherical top with mass-center inertia $(4/25)\mathrm{Id}$. The unit body axis $u$ points from mass center to geometric center, a distance $\ell$. Set
$$
 b=\ell u-z,\quad h=1-\ell u_z,\quad v_A=v+P(\omega\times b)
$$
for mass-center height $h$, horizontal mass-center velocity $v$, angular velocity $\omega$ and slip $v_A$. Use
$$
 \dot u=\omega\times u,\qquad \dot v=-Nv_A,\qquad
 \dot\omega=NG,\qquad G=(25/4)b\times(z-v_A).
$$
The normal force $N=1+\ddot h$ solves
$$
 DN=1-\ell[\omega\times(\omega\times u)]_z,\qquad D=1+\ell(G\times u)_z .
$$
Follow the branch only while $D,N>0$.

Fix $\kappa>2$. Launch at spin $\Omega>5\kappa$ with $\omega=\Omega z$, $v=0$, $u=(\sqrt{5\kappa/\Omega},0,\sqrt{1-5\kappa/\Omega})$. Put $r=(\kappa+\sqrt{\kappa^2-4})/2$. Call $\kappa$ marginal if for every fixed real $s$ the regular positive branch persists through $t_\Omega(s)=((\log\Omega)/r+s)/\Omega$ for all sufficiently large spins, and
$$
 U(s)=\lim_{\Omega\to\infty}\dot h(t_\Omega(s))\text{ exists finitely},\qquad
 \lim_{s\to\infty}U(s)/\log s=1/2 .
$$
Use natural logarithms. Prove or disprove that there is exactly one marginal $\kappa$.

### Best known result

**Attached results for review.** The marginal set is nonempty and compact inside $(2.01,64)$. For $2<\kappa\le2.01$ the reaction crosses zero at finite shifted time in the limit, with a nearby first zero at high finite spin. For $\kappa\ge64$ the limiting velocity grows as $(2/125)s^2$. This is a launch problem; we do not assume later inversion or model flight.

### What has been tried

The equivalent shooting problem in Sections 4–10 is
$$
 a'=2q/5,\quad x'=p(a-x)-q,\quad q'=p,\qquad
 p=\frac{x+(x^2+q^2)/(5a)}{1+q},
$$
with $(a-\kappa,x,q)=5\kappa e^{rs}(2/(5r),r,1)/(r(2r-\kappa))+O(e^{2rs})$ as $s\to-\infty$. Marginality means avoiding both $p=0$ and the region $q>1,\ x>a/2,\ a>64,\ a>5(1+q)/2$. These give disjoint open outcomes. Ordering the incoming tilts need not order each derivative: increasing $x$ increases $p$ but reduces $da/dq$. Finite integrations cannot certify avoidance forever.

### Why it matters

Analyses of inversion can require sustained positive load [1]. The question tests whether a single threshold separates prompt release from a rapid rise in the high-spin launch limit, with the friction feedback retained.

### How an answer can be checked

A proof could establish that the exceptional shooting set is a singleton, or certify two distinct marginal parameters. A certified entry into the growth region at a smaller $\kappa$ than a certified first zero would already disprove uniqueness by Section 16. The supplied rational program verifies the exclusion integral in Section 15 and rejects an inadequate subdivision. Two other scripts compare vector formulas and numerical trajectories, not uniqueness.

### Sources

[1] Rauch-Wojciechowski and Rutstam, [Eqs. (1)–(7), Remark 2 after Theorem 1.1](https://arxiv.org/abs/1306.5641v1). [2] Rutstam, [contact equations](https://arxiv.org/abs/1204.1123). [3] Ebenfeld and Scheck, [asymptotic states and stability](https://arxiv.org/abs/chao-dyn/9501008v1). We found no decision of this shifted high-spin threshold.

### Materials

[Fixed version](https://github.com/DelicateNorman/tippe-top-contact/tree/890cd75c477669ffbc40d7823798a3859bcb3e0b) · [18-page proof](https://github.com/DelicateNorman/tippe-top-contact/blob/890cd75c477669ffbc40d7823798a3859bcb3e0b/proof.pdf) · [Text](https://github.com/DelicateNorman/tippe-top-contact/blob/890cd75c477669ffbc40d7823798a3859bcb3e0b/proof.md) · [Guide](https://gith
[... 7621 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T20:11:08

````
command:
cd /WORK/PC-9010695; wc dl/repo/proof.md; sed -n 60,260p dl/repo/proof.md
````

### TOOL RESULT  2026-12-27T20:11:08

````
459  3666 25360 dl/repo/proof.md
 \lim_{s\to\infty}\frac{U_\kappa(s)}{\log s}=\frac12.
$$
The spin limit is pointwise in shifted time; it is not taken uniformly out to the end of inversion. Use natural logarithms.

**Question.** Prove or disprove that there is exactly one marginal $\kappa$ in $(2,\infty)$.

**Our results.** For every fixed $\kappa>2$, one and only one of the following holds:

1. Strict contact ends by a transverse zero of the reaction at $t_\Omega(s_*+o(1))$, with finite $s_*$.
2. Contact persists for all fixed shifted horizons as above, and $U_\kappa(s)\sim(2/125)s^2$ at large $s$.
3. The parameter is marginal.

The sets in cases 1 and 2 are open. The first contains $(2,2.01]$, and the second contains $[64,\infty)$. Their complement is therefore nonempty and compact in $(2.01,64)$. This proves existence but not uniqueness. A positive answer also orders the two open regimes, by connectedness on each side of a singleton.

The initial tilt tends to zero for every parameter here. One cannot infer sustained contact in this limit from exact upright spinning at zero tilt.

\newpage

## 4. Equivalent shooting problem

Here and below $\ell=1/5$. For each $\kappa>2$, consider
$$
 \begin{aligned}
 a'&=2\ell q,& x'&=p(a-x)-q,& q'&=p,\\
 B&=x+\ell(x^2+q^2)/a,& p&=B/(1+q).
 \end{aligned}
 \tag{2}
$$
Primes denote derivatives with respect to $s$. Select the solution at minus infinity by
$$
 (a-\kappa,x,q)=L e^{rs}(2\ell/r,r,1)+O(e^{2rs}),
 \qquad L=\frac{5\kappa}{r(2r-\kappa)} .
 \tag{3}
$$
Continue until the first $p=0$, if any. The incoming amplitude $L$ fixes time translation. It is the one selected by (1) without any adjustment of the launch.

The problem is equivalently to decide whether exactly one $\kappa>2$ has both properties:

- $p(s)>0$ for all finite $s$;
- the orbit never enters
$$
 q>1,\qquad x>a/2,\qquad a>64,\qquad a>\tfrac52(1+q).
 \tag{4}
$$

For fixed shifted horizons before a zero, the physical limits of $\dot h$ and $N/\Omega$ are $\ell q$ and $\ell p$. Sections 5–10 prove these statements and the first-zero correspondence. We then prove that (4) forces the quadratic regime and that an orbit with neither test triggered is logarithmic.

Neither small initial amplitude in a numerical solver nor a long but finite interval of positive load is the definition of this exceptional orbit. Establishing (3) and ruling out both finite tests for all future times are essential for a direct proof of marginality.

\newpage

## 5. Scaling the vector equations

Put $\delta=1/\Omega$, $\tau=\Omega t$, and write
$$
 u=(\sqrt\delta X,U),\quad U=\sqrt{1-\delta |X|^2},\quad
 \omega=(W/\sqrt\delta,w/\delta),\quad v=V/\sqrt\delta .
$$
Here $X,W,V$ are planar vectors, $J$ denotes positive rotation by $\pi/2$, and $[X,W]=(JX)\cdot W$. The notation $U$ here denotes the vertical component of $u$, not the limiting velocity $U_\kappa$. We use primes also in $\tau$ since $s$ differs by a constant. Define
$$
 d=1-\ell U,\qquad S=V+J(dW+\ell wX),\qquad
 R=\frac{\ell}{I}\big[dJS-\delta\ell JX\big],\qquad
 p=\delta N/\ell.
$$
The exact equations in this chart are
$$
 \begin{aligned}
 X'&=J(wX-UW),& W'&=pR,\\
 V'&=-\ell p S,&
 w'&=-\delta(\ell^2/I)p[X,S].
 \end{aligned}
 \tag{5}
$$
Indeed $S=\sqrt\delta\,v_A$; the horizontal part of $b\times(z-v_A)$ is $dJS/\sqrt\delta-\ell\sqrt\delta JX$. The vertical part is $-\ell[X,S]$. These give (5) with the common factor from $N$.

Set
$$
 a=\ell|X|^2,\quad x=-X\cdot W,\quad q=[X,W],
 \quad C=|W|^2=\ell(x^2+q^2)/a.
$$
At launch $a=\kappa$, $W=V=0$ and $w=U+O(\delta)=1$. The exact vertical kinematics is $U'=-\delta q$ and $\dot h=\ell q$.

\newpage

## 6. The feedback denominator

Differentiating these scalars gives
$$
 a'=2\ell Uq,\quad x'=-wq-pX\cdot R,\quad
 q'=UC+wx+p[X,R].
$$
But $N=1+\ell\Omega q'$ implies $p=5\delta+q'$. Thus
$$
 D=1-[X,R],\qquad
 p=\frac{5\delta+UC+wx}{D}.
 \tag{6}
$$
These are the same coefficient and load as in Section 2. In particular the factor $D$ cannot be dropped even 
[... 6797 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T20:11:09

````
command:
cd /WORK/PC-9010695; sed -n 260,620p dl/repo/proof.md
````

### TOOL RESULT  2026-12-27T20:11:09

````
## 11. Bounds before a zero

We now work entirely with (2). Throughout $p>0$, $q$ increases from zero and $a\ge\kappa$. We have
$$
 |x|\le a,\qquad C=\ell(x^2+q^2)/a\le\ell a,\qquad
 p\le (1+\ell)a/(1+q).
 \tag{10}
$$
For example, differentiation gives
$$
 C'=2p(\ell x-C).
$$
At $C=\ell a$ the formula for $C$ gives $|x|\le a$, so $C'\le0$ while $a'>0$. Since (3) starts strictly inside the region, the bound follows. In particular the path cannot escape to infinity at a finite time while $p>0$, by a linear growth estimate on $a+q$.

When convenient use $q$ as independent variable. Put $K=a+2\ell x$. From (2),
$$
 K_q=2\ell(a-x)=2\ell K-2\ell(1+2\ell)x .
 \tag{11}
$$
Thus $K\ge(1-2\ell)a$ and $K_q\le4\ell a\le 4\ell K/(1-2\ell)$. If no zero occurs then $q\to\infty$: otherwise (11) would keep $a$ bounded, contrary to $a'=2\ell q$ with $q$ increasing and positive.

We also obtain for all such increasing portions
$$
 \frac{d(a^2)}{dq}=\frac{4\ell aq}{p}
       \ge\frac{4\ell}{1+\ell}q(1+q)=\frac23 q(1+q).
 \tag{12}
$$
In particular $a/(1+q)\to\infty$ on any path with no zero. This estimate alone does not distinguish the two infinite-time behaviors.

\newpage

## 12. The region of sustained growth

In the closed region obtained from (4) by weakening all inequalities we have $p\ge a/[2(1+q)]>0$. It points strictly inward on every face:

- The $q$ and $a$ coordinates strictly increase.
- On $x=a/2$,
$$
 (x-a/2)'=pa/2-(1+\ell)q
       \ge \frac{a^2}{4(1+q)}-\frac65 q>0
$$
by $a\ge(5/2)(1+q)$.
- On $a=(5/2)(1+q)$, $q\ge64/(5/2)-1>24$ and $p\le3$ by (10). Hence $a'-(5/2)p>0$.

Thus a trajectory hitting this closed region enters the strict region and never loses positivity. We next show this occurs if $\kappa\ge64$.

Near $q=0$, $x/(aq)\to r/\kappa>0.9$ for these parameters. For $0<q\le1$ set $f(q)=0.9(1-e^{-q})$. We claim $x>af$. It starts true; at equality,
$$
 (x-af)'=pa(1-f-f_q)-(1+2\ell f)q
       \ge \frac{0.1a^2 f}{1+q}-1.4q>0.
$$
Here $f\ge 0.9(1-e^{-1})q>q/2$. Positivity of $x$ prevents a first zero in this range; Section 11 ensures passage to $q=1$ (bounded $q$ forever is impossible). Then $x>a/2$, $a>64$ and the other size condition holds. This proves the sufficient large-parameter bound analytically, without extrapolating a trajectory computed to a finite time.

\newpage

## 13. Quadratic or logarithmic

Suppose no zero occurs. Set $b=x/a$ in this section. By (10), $|b|\le1$ and
$$
 b_q=1-b-(1+2\ell b)\frac{q}{ap}.
 \tag{13}
$$
If the orbit enters (4), then $b\ge1/2$ thereafter. Since $p\ge a/[2(1+q)]$ and $a^2\ge(2/9)q^3$ by (12), the final term in (13) is $O(1/q)$. Variation of constants gives $b\to1$. Thus $p\sim(1+\ell)a/q$ and (12) with the exact derivative now gives
$$
 a^2\sim(2/9)q^3,\qquad
 (\sqrt q)'\longrightarrow\sqrt2/5 .
$$
Hence $\ell q\sim(2/125)s^2$.

If the orbit never enters (4), $b<1/2$ eventually by (12) and Section 12. Also $B>0$ gives $b+\ell b^2>-\ell q^2/a^2$, so any negative part of $b$ tends to zero. For each fixed $0<\eta<1/2$, if $b\ge\eta$ at a sufficiently large $q$, then $p\ge\eta a/(1+q)$ and (13) gives $b_q\ge1/4$ while $\eta\le b\le1/2$. This would force entry. Therefore $b\to0$.

By (11),
$$
 (\log K)_q=2\ell(1-b)/(1+2\ell b)\to2\ell,
 \quad\text{so}\quad (\log a)/q\to2\ell.
$$
Since $a'=2\ell q$ and $q$ increases, at large $s$ we have $c s\le a(s)\le C s q(s)$. Taking logarithms and dividing by $q$ proves $\ell q(s)/\log s\to1/2$.

\newpage

## 14. A scalar comparison for small parameters

Let $2<\kappa\le2.01$. We will show that $p$ must vanish before $q$ can reach two. While $p>0$ and $0<q\le2$ we have
$$
 x>-q^2/9 .
$$
Indeed $x$ starts positive, and at equality $B/q^2$ would be at most $-1/9+(1+4/81)/10<0$ since $a\ge2$. Therefore (11) gives
$$
 K_q\le0.4 K+0.56q^2/9 .
$$
Integrating from $K(0)=\kappa$ in the limiting sense yields
$$
 \begin{aligned}
 a&\le2.01e^{0.4q}+\frac{0.4}{9}q^2+
                \frac{0.56}{27}e^{0.8}q^3\\
 &\le A(q):=2.01e^{0.4q}+0.045q^2+0.047q^3.
 \end{aligned}
[... 6984 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T20:13:53

````
command:
cd /WORK/PC-9010695; python3 -c "import numpy,scipy,mpmath,sys;print(sys.version,numpy.__version__,scipy.__version__,mpmath.__version__)"; nproc; uptime
cat > notes.md <<'E'
# Notes PC-9010695
Start 2026-12-27 20:11 UTC. Issue search at start: 0 issues.
Route A chosen, all in q-form, state (a,x), parameter r>1 (kappa=r+1/r).
Lemmas (derived by hand, to be written in out/proof.md):
- (1+q)p_q = a+1.4x-q/p-(2q+3)p <= K - q/p -(q+2)p with K=a+0.4x (x<=(1+q)p).
- x<0,p>0 => |x| <= q^2/(4a).
- Z-trap: M=(K0+0.35 q1^2/a0)exp(0.4D), M p0<q0, p0^2 <= 2D(q0-M p0)/(1+q1) => zero in (q0,q1], q1=q0+D.
- G-trap: x0>=a0/2 and a0^2+(2/9)(q^3-q0^3)+(q^2-q0^2)/3 > 4.8 q(1+q) for all q>=q0 => x>=a/2 forever, no zero.
- Tail q>=Q=8.5: x>0 (else x_q<=-3a), p<=1/2 (crossing up is irreversible, then a at most quadratic).
- Cone: al<0, xi+al>0 at Q for two orbits in window => xi grows exp. Contradiction. Use ratio sigma=al/xi (scalar Riccati), difference quotients, no kappa-derivative.
- Start: series a=A(q), x=qY(q), barrier |err|<=eps (q/q0)^N. qb'=-(1+q-nu)b+(1-m)al-d.
Numerics: vectorised numpy Lohner (QR) with outward rounding. boxes in r. verify.py checks a stored box list.
E

description:
Check software versions and start notes
````

### TOOL RESULT  2026-12-27T20:13:53

````
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.16.3 1.4.1
1
 20:13:53 up 26 days, 21:24,  4 users,  load average: 16.45, 10.39, 6.97
````

### TOOL CALL Bash  2026-12-27T20:15:22

````
command:
cd /WORK/PC-9010695; mkdir -p out/src out/runs
cat > out/src/ivp.py <<'E'
import numpy as np
INF=np.inf
def dn(x): return np.nextafter(x,-INF)
def up(x): return np.nextafter(x,INF)
class I:
    """interval array [lo,hi], every operation rounded outward by one ulp"""
    __slots__=("lo","hi")
    __array_priority__=1000
    def __init__(s,lo,hi=None):
        s.lo=np.asarray(lo,dtype=float); s.hi=s.lo if hi is None else np.asarray(hi,dtype=float)
    def __neg__(s): return I(-s.hi,-s.lo)
    def __add__(s,o):
        o=toI(o); return I(dn(s.lo+o.lo),up(s.hi+o.hi))
    __radd__=__add__
    def __sub__(s,o):
        o=toI(o); return I(dn(s.lo-o.hi),up(s.hi-o.lo))
    def __rsub__(s,o): return toI(o)-s
    def __mul__(s,o):
        o=toI(o)
        a=s.lo*o.lo; b=s.lo*o.hi; c=s.hi*o.lo; d=s.hi*o.hi
        return I(dn(np.minimum(np.minimum(a,b),np.minimum(c,d))),up(np.maximum(np.maximum(a,b),np.maximum(c,d))))
    __rmul__=__mul__
    def inv(s):
        ok=(s.lo>0)|(s.hi<0)
        with np.errstate(all="ignore"):
            return I(np.where(ok,dn(1/s.hi),-INF),np.where(ok,up(1/s.lo),INF))
    def __truediv__(s,o):
        o=toI(o)
        ok=(o.lo>0)|(o.hi<0)
        with np.errstate(all="ignore"):
            a=s.lo/o.lo; b=s.lo/o.hi; c=s.hi/o.lo; d=s.hi/o.hi
            lo=dn(np.minimum(np.minimum(a,b),np.minimum(c,d))); hi=up(np.maximum(np.maximum(a,b),np.maximum(c,d)))
        return I(np.where(ok,lo,-INF),np.where(ok,hi,INF))
    def __rtruediv__(s,o): return toI(o)/s
    def sqr(s):
        a=s.lo*s.lo; b=s.hi*s.hi
        lo=np.where((s.lo<=0)&(s.hi>=0),0.0,dn(np.minimum(a,b)))
        return I(np.maximum(lo,0.0),up(np.maximum(a,b)))
    def mag(s): return np.maximum(np.abs(s.lo),np.abs(s.hi))
    def mid(s): return 0.5*(s.lo+s.hi)
    def __getitem__(s,k): return I(s.lo[k],s.hi[k])
def toI(o): return o if isinstance(o,I) else I(o)
def hull(a,b): return I(np.minimum(a.lo,b.lo),np.maximum(a.hi,b.hi))
def sym(r): return I(-r,r)
def rat(p,q): return I(float(p))/I(float(q))
C02=rat(1,5); C04=rat(2,5)
U=2.0**-52
def conv(F,G,k,j0,j1):
    """enclosure of sum_{j=j0}^{j1} F_j G_{k-j}. F, G are pairs of arrays (order, box)"""
    if j1<j0:
        z=np.zeros(F[0].shape[1:]); return I(z,z)
    fl=F[0][j0:j1+1]; fh=F[1][j0:j1+1]
    e=k-j1-1; sl=slice(k-j0,None if e<0 else e,-1)
    gl=G[0][sl]; gh=G[1][sl]
    a=fl*gl; b=fl*gh; c=fh*gl; d=fh*gh
    lo=np.minimum(np.minimum(a,b),np.minimum(c,d)); hi=np.maximum(np.maximum(a,b),np.maximum(c,d))
    n=j1-j0+1
    err=(2*n+4)*U*np.maximum(np.abs(lo),np.abs(hi)).sum(axis=0)+1e-300
    return I(dn(lo.sum(axis=0)-err),up(hi.sum(axis=0)+err))
def put(F,k,v): F[0][k]=v.lo; F[1][k]=v.hi
def new(N,n): return (np.zeros((N,n)),np.zeros((N,n)))
def series(a0,x0,q,N,var):
    """Taylor coefficients 0..N of a,x (and of the fundamental matrix) at base point q"""
    n=a0.lo.shape[0]
    A,X,S,C,P,G=[new(N+1,n) for _ in range(6)]
    put(A,0,a0); put(X,0,x0); q1=1.0+q; one=I(np.ones(n))
    for k in range(N):
        s=conv(X,X,k,0,k) if k else x0.sqr()
        if k==0: s=s+q.sqr()
        elif k==1: s=s+2.0*q
        elif k==2: s=s+1.0
        put(S,k,s)
        c=(C02*s-conv(C,A,k,0,k-1))/a0; put(C,k,c)
        p=I(X[0][k],X[1][k])+c
        if k: p=p-I(P[0][k-1],P[1][k-1])
        p=p/q1; put(P,k,p)
        if k==0: p0=p
        num=q if k==0 else (one if k==1 else I(np.zeros(n)))
        g=(num-conv(G,P,k,0,k-1))/p0; put(G,k,g)
        put(A,k+1,C04*g/(k+1.0))
        put(X,k+1,(I(A[0][k],A[1][k])-I(X[0][k],X[1][k])-g)/(k+1.0))
    if not var: return A,X,None
    cols=[]
    for col in range(2):
        dA,dX,dC,dP,dG=[new(N+1,n) for _ in range(5)]
        dA[0][0]=dA[1][0]=1.0-col; dX[0][0]=dX[1][0]=col
        for k in range(N):
            s=2.0*conv(X,dX,k,0,k)
            c=(C02*s-conv(C,dA,k,0,k)-conv(dC,A,k,0,k-1))/a0; put(dC,k,c)
            p=I(dX[0][k],dX[1][k])+c
            if k: p=p-I(dP[0][k-1],dP[1][k-1])
            p=p/q1; put(dP,k,p)
            g=-(conv(G,dP,k,0,k)+conv(dG,P,k,0,k-1))/p0; put(dG,k,g)
            put(dA,k+1,C04*g/(k+1.0))
            put(dX,k+1,(I(dA[0][k],dA[1][k])-I(dX[0][k],dX[1][k])-g)/(k+1.0))
        cols.append((dA,dX))
    return A,X,cols
def horner(F,h,N):
    r=I(F[0][N],F[1][N])
    for k in range(N-1,-1,-1): r=r*h+I(F[0][k],F[1][k])
    return r
def pfun(a,x,q): return (x+C02*(x.sqr()+q.sqr())/a)/(1.0+q)
def field(a,x,q):
    g=q/pfun(a,x,q); return C04*g,a-x-g
def mn(a,x,q):
    p=pfun(a,x,q); d=(p.sqr()*(1.0+q))
    n=q*(1.0+C04*x/a)/d; m=C02*q*(x.sqr()+q.sqr())/(a.sqr()*d)
    return m,n
def where(c,a,b): return I(np.where(c,a.lo,b.lo),np.where(c,a.hi,b.hi))
def rough(a,x,q,h):
    """box containing all solutions over [q,q+h] that start in (a,x). returns (W, ok)"""
    H=I(np.zeros_like(h),h); Q=I(q,up(q+h))
    fa,fx=field(a,x,I(q)); wa=a+H*fa; wx=x+H*fx
    ok=np.zeros(h.shape,bool); Ra,Rx=wa,wx
    for it in range(4):
        ra=0.1*(wa.hi-wa.lo)+1e-13*wa.mag(); rx=0.1*(wx.hi-wx.lo)+1e-13*wa.mag()
        ta=where(ok,Ra,I(wa.lo-ra,wa.hi+ra)); tx=where(ok,Rx,I(wx.lo-rx,wx.hi+rx))
        fa,fx=field(ta,tx,Q); na=a+H*fa; nx=x+H*fx
        good=(pfun(ta,tx,Q).lo>0)&(ta.lo>0)&(na.lo>ta.lo)&(na.hi<ta.hi)&(nx.lo>tx.lo)&(nx.hi<tx.hi)
        good&=np.isfinite(na.lo+na.hi+nx.lo+nx.hi)
        # keep the image, it is a tighter enclosure
        Ra=where(good&~ok,na,Ra); Rx=where(good&~ok,nx,Rx)
        ok=ok|good; wa=where(ok,Ra,na); wx=where(ok,Rx,nx)
        if ok.all(): break
    return Ra,Rx,Q,ok
class Tube:
    """sets c + J rho + Q e, |rho|<=rad"""
    def __init__(s,q,c,J,rad,Qm,e): s.q,s.c,s.J,s.rad,s.Qm,s.e=q,c,J,rad,Qm,e
    def take(s,k):
        return Tube(s.q[k],s.c[:,k],s.J[:,k],s.rad[k],s.Qm[:,:,k],[s.e[0][k],s.e[1][k]])
    def box(s):
        R=sym(s.rad); out=[]
        for i in range(2):
            out.append(I(s.c[i])+I(s.J[i])*R+I(s.Qm[i,0])*s.e[0]+I(s.Qm[i,1])*s.e[1])
        return out
def step(T,h,N):
    """one validated step. returns (new tube, box, rough box, ok)"""
    a,x=T.box(); q=T.q
    Wa,Wx,WQ,ok=rough(a,x,q,h)
    if not ok.all(): return None,(a,x),(Wa,Wx),ok
    HI=I(np.zeros_like(h),h); hh=I(h); qq=I(q)
    m,n=mn(Wa,Wx,WQ)
    L=np.maximum(up(up(0.41*m.mag())+up(0.41*n.mag())),up((1.0-m).mag()+(n-1.0).mag()))
    t=up(h*L); ok=ok&(t<0.9)
    if not ok.all(): return None,(a,x),(Wa,Wx),ok
    dl=up(t/dn(1-t))
    RA,RX,Rv=series(Wa,Wx,WQ,N+1,True)
    hp=hh
    for _ in range(N): hp=hp*hh
    # point flow of the centre
    A,X,_=series(I(T.c[0]),I(T.c[1]),qq,N,False)
    ph=[horner(A,hh,N)+hp*I(RA[0][N+1],RA[1][N+1]),horner(X,hh,N)+hp*I(RX[0][N+1],RX[1][N+1])]
    # derivative of the flow on the whole box
    _,_,v=series(a,x,qq,N,True)
    V=[[1.0+sym(dl),sym(dl)],[sym(dl),1.0+sym(dl)]]
    M=[[None,None],[None,None]]
    for i in range(2):
        for j in range(2):
            rem=I(Rv[0][i][0][N+1],Rv[0][i][1][N+1])*V[0][j]+I(Rv[1][i][0][N+1],Rv[1][i][1][N+1])*V[1][j]
            M[i][j]=horner(v[j][i],hh,N)+hp*rem
    Mm=np.array([[M[i][j].mid() for j in range(2)] for i in range(2)])
    c=np.array([ph[0].mid(),ph[1].mid()])
    J=np.array([Mm[i,0]*T.J[0]+Mm[i,1]*T.J[1] for i in range(2)])
    MQ=[[M[i][0]*I(T.Qm[0,j])+M[i][1]*I(T.Qm[1,j]) for j in range(2)] for i in range(2)]
    B=np.array([[MQ[i][j].mid() for j in range(2)] for i in range(2)])
    w0=T.e[0].mag()*np.hypot(B[0,0],B[1,0]); w1=T.e[1].mag()*np.hypot(B[0,1],B[1,1])
    d=np.where(w0>=w1,B[:,0],B[:,1]); nr=np.hypot(d[0],d[1]); cs=d[0]/nr; sn=d[1]/nr
    Qm=np.array([[cs,-sn],[sn,cs]]); det=I(cs).sqr()+I(sn).sqr()
    R=sym(T.rad)
    dd=[(ph[i]-I(c[i]))+(M[i][0]*I(T.J[0])+M[i][1]*I(T.J[1])-I(J[i]))*R for i in range(2)]
    csI,snI=I(cs),I(sn)
    e0=((csI*MQ[0][0]+snI*MQ[1][0])*T.e[0]+(csI*MQ[0][1]+snI*MQ[1][1])*T.e[1]+csI*dd[0]+snI*dd[1])/det
    e1=((csI*MQ[1][0]-snI*MQ[0][0])*T.e[0]+(csI*MQ[1][1]-snI*MQ[0][1])*T.e[1]+csI*dd[1]-snI*dd[0])/det
    return Tube(q+h,c,J,T.rad,Qm,[e0,e1]),(a,x),(Wa,Wx,WQ,m,n),ok
class D:
    """first-order jet in r with interval entries"""
    def __init__(s,v,d): s.v,s.d=v,d
    def __add__(s,o): o=toD(o); return D(s.v+o.v,s.d+o.d)
    __radd__=__add__
    def __sub__(s,o): o=toD(o); return D(s.v-o.v,s.d-o.d)
    def __mul__(s,o): o=toD(o); return D(s.v*o.v,s.v*o.d+s.d*o.v)
    __rmul__=__mul__
    def __truediv__(s,o): o=toD(o); w=s.v/o.v; return D(w,(s.d-w*o.d)/o.v)
def toD(o):
    if isinstance(o,D): return o
    o=toI(o); return D(o,I(np.zeros_like(o.lo)))
def dsum(l):
    r=l[0]
    for t in l[1:]: r=r+t
    return r
def start_coeffs(r,N):
    """a=sum a_k q^k (k<=N), x=q sum y_k q^k (k<N), coefficients as jets in r"""
    ir=toD(1.0)/r; ir2=ir*ir
    a=[r+ir]; y=[r]; v=[r]; g=[ir]; E=[(y[0]*y[0]+1.0)*toD(C02)/a[0]]
    for k in range(1,N):
        a.append(g[k-1]*toD(C04/float(k)))
        w=E[k-1]-v[k-1]
        num=a[k]-y[k-1]+w*ir2
        if k>1: num=num+dsum([v[j]*g[k-j] for j in range(1,k)])*ir
        y.append(num/(toD(k+1.0)-ir2)); v.append(y[k]+w)
        g.append((dsum([v[j]*g[k-j] for j in range(1,k+1)])*ir)*toD(-1.0))
        T=dsum([y[j]*y[k-j] for j in range(k+1)])
        E.append((T*toD(C02)-dsum([E[j]*a[k-j] for j in range(k)]))/a[0])
    a.append(g[N-1]*toD(C04/float(N)))
    return a,y
def pmul(f,g):
    r=[None]*(len(f)+len(g)-1)
    for i,s in enumerate(f):
        for j,t in enumerate(g):
            u=s*t; r[i+j]=u if r[i+j] is None else r[i+j]+u
    return r
def padd(f,g,sg=1.0):
    n=max(len(f),len(g)); r=[]
    for i in range(n):
        if i<len(f) and i<len(g): r.append(f[i]+sg*g[i])
        elif i<len(f): r.append(f[i])
        else: r.append(sg*g[i])
    return r
def peval(f,q):
    r=f[-1]
    for c in f[-2::-1]: r=r*q+c
    return r
def start(rlo,rhi,q0,N):
    """validated tube at q0 for all r in [rlo,rhi]. returns (Tube, ok, eps)"""
    n=len(rlo); rc=0.5*(rlo+rhi); rad=np.maximum(up(rhi-rc),up(rc-rlo)); one=I(np.ones(n))
    a,y=start_coeffs(D(I(rlo,rhi),one),N); ac,yc=start_coeffs(D(I(rc),one),N)
    A=[t.v for t in a]; Y=[t.v for t in y]; z=I(np.zeros(n))
    q=I(np.full(n,q0)); QQ=I(np.zeros(n),np.full(n,q0))
    Den=padd(pmul(Y,A),[z]+[C02*t for t in padd(pmul(Y,Y),[one])])
    A1=pmul(A,[one,one])
    Aq=[float(k)*A[k] for k in range(1,N+1)]
    lin=padd(padd([float(k+1)*Y[k] for k in range(N)],A,-1.0),[z]+Y)
    ra=padd(pmul(Aq,Den),[C04*t for t in A1],-1.0); ry=padd(pmul(lin,Den),A1)
    qpow=[I(np.ones(n))]
    for _ in range(4*N): qpow.append(qpow[-1]*q)
    dmin=peval(Den,QQ).lo; ok=dmin>0
    ba=np.zeros(n); by=np.zeros(n)
    for k in range(N,len(ra)): ba=up(ba+(I(ra[k].mag())*qpow[k]).hi)
    for k in range(N,len(ry)): by=up(by+(I(ry[k].mag())*qpow[k]).hi)
    with np.errstate(all="ignore"): ba=up(ba/dmin); by=up(by/dmin)
    eps=2.0*by+4.0*ba*q0/N+1e-18; ea=q0*eps
    AA=peval(A,QQ)+sym(ea); YY=peval(Y,QQ)+sym(eps)
    V=(YY+C02*QQ*(YY.sqr()+1.0)/AA)/(1.0+QQ); d=(1.0+QQ)*V.sqr()
    nu=(1.0+C04*QQ*YY/AA)/d; m=C02*QQ*(YY.sqr()+1.0)/(AA.sqr()*d)
    # strict inward conditions of the start lemma
    ok&=(V.lo>0)&(AA.lo>0)
    ok&=((I(float(N))+1.0+QQ-nu)*eps-(1.0-m).mag()*I(ea)-by).lo>0
    ok&=((I(N+1.0)/q)*ea-C04*(m*ea+nu*eps)-ba).lo>0
    ok&=np.isfinite(eps)
    fa=peval([t.v for t in ac],q); fx=q*peval([t.v for t in yc],q)
    Ja=peval([t.d for t in a],q); Jx=q*peval([t.d for t in y],q)
    c=np.array([fa.mid(),fx.mid()]); J=np.array([Ja.mid(),Jx.mid()]); R=sym(rad)
    e=[fa-I(c[0])+(Ja-I(J[0]))*R+sym(ea),fx-I(c[1])+(Jx-I(J[1]))*R+q*sym(eps)]
    Qm=np.array([[np.ones(n),np.zeros(n)],[np.zeros(n),np.ones(n)]])
    return Tube(np.full(n,q0),c,J,rad,Qm,e),ok,eps
def expup(t):
    """upper bound of exp(t) for 0<=t<=1"""
    t=I(t); s=I(np.ones_like(t.lo)); 
    for k in range(14,0,-1): s=1.0+s*t/float(k)
    # remainder t^15/15! e^t <= 3/15! < 3e-12
    return up(s.hi+3e-12)
def trapZ(a,x,q):
    K=(a+C04*x).hi; p=pfun(a,x,I(q)).hi; res=np.zeros(q.shape,bool)
    for dq in (0.0625,0.125,0.25,0.5,1.0):
        q1=I(q)+dq
        M=(I(K)+rat(7,20)*q1.sqr()/I(a.lo))*I(expup(np.full(q.shape,up(0.4*dq))))
        gap=I(q)-M*I(p)
        res|=(gap.lo>0)&((2.0*dq*gap/(1.0+q1)-I(p).sqr()).lo>=0)&(p>0)
    return res
def trapG(a,x,q):
    qq=I(q); lim=333.0+rat(2,9)*qq.sqr()*qq+qq.sqr()/3.0
    return ((x-0.5*a).lo>=0)&((a.sqr()-lim).lo>0)
GRID=2.0**20
def choose_h(a,x,q,th,hmax):
    p=np.maximum(pfun(a,x,I(q)).lo,1e-9); n=q/(p*p*(1+q))
    h=np.minimum(np.minimum(th/np.maximum(n,1e-3),0.25*q),hmax)
    return np.maximum(np.floor(h*GRID),1.0)/GRID
def run(rlo,rhi,q0=0.125,N=12,th=0.15,hmax=0.0625,qend=13.0,wmax=3.0,trace=None,maxstep=3000):
    """classify boxes. returns array of 'Z','G','?' and final q"""
    n=len(rlo); res=np.array(["?"]*n); qf=np.zeros(n)
    T,ok,eps=start(rlo,rhi,q0,N); idx=np.arange(n)[ok]; T=T.take(ok); cut=np.ones(len(idx))
    for it in range(maxstep):
        if len(idx)==0: break
        a,x=T.box(); z=trapZ(a,x,T.q); g=trapG(a,x,T.q)
        res[idx[z]]="Z"; res[idx[g]]="G"; qf[idx]=T.q
        with np.errstate(all="ignore"):
            bad=~((x.hi-x.lo<wmax)&(a.hi-a.lo<2*wmax)&(pfun(a,x,I(T.q)).lo>0)&(T.q<qend)&(cut>1e-4))
        keep=~(z|g|bad); T=T.take(keep); idx=idx[keep]; cut=cut[keep]
        if len(idx)==0: break
        a,x=a[keep],x[keep]
        h=choose_h(a,x,T.q,th,hmax)*1.0; h=np.maximum(np.floor(h*cut*GRID),1.0)/GRID
        while True:
            T2,b,w,ok=step(T,h,N)
            if T2 is not None: break
            cut=np.where(ok,cut,cut*0.5); alive=cut>1e-4
            h=np.maximum(np.floor(np.where(ok,h,0.5*h)*GRID),1.0)/GRID
            if not alive.all():
                T=T.take(alive); idx=idx[alive]; h=h[alive]; cut=cut[alive]
                if len(idx)==0: break
        if len(idx)==0: break
        cut=np.minimum(1.0,cut*1.5); T=T2
        if trace is not None: trace.append((T,b,w))
    return res,qf,eps
E
cat > scripts/t1.py <<'E'
import sys,time; sys.path.insert(0,sys.argv[1]); import numpy as np; from ivp import *
kap=np.array([2.01,2.2,3,4,5,5.4,5.45,5.456,5.46,5.5,6,10,30,64.]); r=(kap+np.sqrt(kap**2-4))/2
for w in (1e-12,1e-6,1e-4,1e-3,1e-2):
    t=time.time(); res,qf,eps=run(r-w*0.5,r+w*0.5); print(w,"".join(res),np.round(qf,2),"%.1e"%eps.max(),round(time.time()-t,1))
E
python3 -I scripts/t1.py out/src

description:
Write the interval integrator and test it

timeout:
600000
````

### TOOL RESULT  2026-12-27T20:15:38

````
/WORK/PC-9010695/out/src/ivp.py:20: RuntimeWarning: invalid value encountered in multiply
  a=s.lo*o.lo; b=s.lo*o.hi; c=s.hi*o.lo; d=s.hi*o.hi
1e-12 ZZZZZZZZGGGGGG [ 0.43  1.05  2.43  3.86  5.48  6.74  7.35  7.78  9.    8.74  9.81 11.68
  0.74  0.74] 3.5e-08 3.1
1e-06 ZZZZZZZZGGGGGG [ 0.43  1.05  2.43  3.86  5.48  6.74  7.35  7.78  9.    8.74  9.81 11.68
  0.74  0.74] 3.5e-08 3.1
0.0001 ZZZZZZZZGGGGGG [ 0.43  1.05  2.43  3.86  5.48  6.74  7.35  7.8   8.99  8.74  9.81 11.68
  0.74  0.74] 6.3e-08 3.1
0.001 ZZZZZZ??GGGGGG [ 0.42  1.05  2.43  3.86  5.48  6.74  7.38  7.68  9.    8.74  9.81 11.68
  0.74  0.74] 3.3e-07 3.2
0.01 ZZZZZ????GGGGG [ 0.44  1.05  2.44  3.87  5.5   6.74  7.16  7.26  7.33  8.77  9.87 11.68
  0.74  0.74] 4.5e-06 3.2
````

### TOOL CALL Bash  2026-12-27T20:15:54

````
command:
cd /WORK/PC-9010695; cat > out/src/window.py <<'E'
import numpy as np
from ivp import *
def ends(F,u,h,side):
    """bound at q+h for y'=F(y), y(q)=u, side +1 upper, -1 lower. F is an interval function"""
    u=float(u); r=1e-9+abs(h)*2*float(F(I(u)).mag())
    for _ in range(30):
        R=I(u-r,u+r); f=F(R); inc=I(0.0,h)*f
        if -r<inc.lo and inc.hi<r: break
        r*=1.5
    else: raise ValueError("no enclosure")
    z=I(u)+I(h)*f
    return float(z.hi) if side>0 else float(z.lo)
def ratio_start(rlo,rhi,q0,trace_box,c1,c2):
    pass
def window(rlo,rhi,Q,q0=0.0625,N=20,th=0.06,hmax=0.0078125,verbose=False):
    T,ok,eps=start(np.array([rlo]),np.array([rhi]),q0,N); assert ok.all()
    # ratio at q0: eta=(x2-x1)/(q(a2-a1)) in [e1,e2] by the barrier on (0,q0]
    a0=I(rlo,rhi)+1.0/I(rlo,rhi); r=I(rlo,rhi); lim=r.sqr()/(r.sqr()-1.0)
    AA=I(float(a0.lo),float(a0.hi)+0.5*q0); YY=I(rlo-6*q0,rhi+q0)
    return T,eps,lim
if __name__=="__main__":
    pass
E
cat > scripts/t2.py <<'E'
import sys,time; sys.path.insert(0,sys.argv[1]); import numpy as np; from ivp import *
K=5.4566366772539; k=float(sys.argv[2])
kap=np.array([K-1e-6,K-1e-7,K-1e-8,K+1e-8,K+1e-7,K+1e-6]); r=(kap+np.sqrt(kap**2-4))/2
for N,q0,th in ((14,.0625,.15),(20,.0625,.1)):
  for w in (1e-15,1e-10,1e-9,1e-8,1e-7):
    t=time.time(); res,qf,eps=run(r-w*0.5,r+w*0.5,q0=q0,N=N,th=th); print(N,w,"".join(res),np.round(qf,2),"%.1e"%eps.max(),round(time.time()-t,1))
r=np.array([(K+np.sqrt(K**2-4))/2])
for w in (1e-7,2e-8):
    T,ok,eps=start(r-w,r+w,.0625,20); q=[]
    while T.q[0]<8.5:
        a,x=T.box(); h=choose_h(a,x,T.q,.06,2.**-7); h=np.minimum(h,8.5-T.q); T,b,W,ok=step(T,h,14); q.append(1)
    a,x=T.box(); print(w,len(q),a.lo,a.hi,x.lo,x.hi,T.J.ravel(),T.e[0].lo,T.e[1].lo)
E
timeout 300 python3 -I scripts/t2.py out/src 1 2>&1 | grep -v Warn

description:
Test integrator accuracy near the marginal value

timeout:
310000
````

### TOOL RESULT  2026-12-27T20:17:36

````
14 1e-15 ZZZGGG [8.56 8.76 8.93 9.98 9.85 9.7 ] 1.0e-18 4.9
14 1e-10 ZZZGGG [ 8.56  8.76  8.93 10.04  9.85  9.7 ] 1.0e-18 4.8
14 1e-09 ZZZGGG [ 8.56  8.76  8.94 10.02  9.84  9.7 ] 1.0e-18 4.9
14 1e-08 ZZ??GG [8.56 8.76 8.93 9.13 9.89 9.7 ] 1.0e-18 4.7
14 1e-07 Z????G [8.56 8.75 8.8  8.81 8.95 9.69] 1.0e-18 4.4
20 1e-15 ZZZGGG [ 8.55  8.75  8.93 10.03  9.84  9.72] 1.0e-18 8.5
20 1e-10 ZZZGGG [ 8.55  8.75  8.93 10.02  9.84  9.72] 1.0e-18 8.6
20 1e-09 ZZZGGG [ 8.55  8.75  8.93 10.    9.84  9.72] 1.0e-18 8.5
20 1e-08 ZZ??GG [8.55 8.76 8.93 9.12 9.88 9.72] 1.0e-18 8.3
20 1e-07 Z????G [8.56 8.75 8.8  8.81 8.95 9.69] 1.0e-18 7.7
1e-07 1097 [31.7047609] [31.73399621] [2.18040771] [2.24242281] [-138449.43721414  298781.06326793] [-0.00108264] [-0.00034996]
2e-08 1097 [31.71657981] [31.7221773] [2.20539629] [2.21743423] [-138418.63735438  298707.54714008] [-4.31564335e-05] [-1.34780128e-05]
````

## ASSISTANT  2026-12-27T20:17:48

The validated integrator works and classifies test parameters correctly to about 1e-9 around the marginal value. Next I'm building the full covering of r from 1 (kappa = 2) to kappa = 64.

### TOOL CALL Bash  2026-12-27T20:17:55

````
command:
cd /WORK/PC-9010695; cat > out/src/search.py <<'E'
"""Search for the box list. usage: python3 -I search.py SRC_DIR OUT_FILE SIDE   (SIDE = L or R)"""
import sys,time; sys.path.insert(0,sys.argv[1]); import numpy as np; from ivp import *
np.seterr(all="ignore")
K=5.4566366772539; rK=(K+np.sqrt(K*K-4))/2; w=1.0e-7
side=sys.argv[3]; t0=time.time()
if side=="L":
    d=[w*0.9]
    while rK-d[-1]>1.0: d.append(d[-1]*1.35 if d[-1]<0.3 else d[-1]+0.1)
    pts=[max(1.0,rK-t) for t in d][::-1]
else:
    d=[w*0.9]
    while rK+d[-1]<63.99: d.append(d[-1]*1.35 if d[-1]<0.6 else d[-1]*1.1)
    pts=[min(63.99,rK+t) for t in d]
todo=list(zip(pts[:-1],pts[1:])); done=[]; rnd=0
while todo and time.time()-t0<float(sys.argv[4]):
    lo=np.array([t[0] for t in todo]); hi=np.array([t[1] for t in todo])
    res,qf,eps=run(lo,hi,q0=0.0625,N=12,th=0.2)
    new_=[]
    for l,h,s in zip(lo,hi,res):
        if s=="?": m=0.5*(l+h); new_+=[(l,m),(m,h)]
        else: done.append((float(l),float(h),str(s)))
    rnd+=1; print(rnd,len(todo),len(new_),len(done),round(time.time()-t0,1),"max unresolved width",max([b-a for a,b in new_],default=0), new_[0] if new_ else "",new_[-1] if new_ else "",flush=True)
    todo=new_
done.sort()
with open(sys.argv[2],"w") as f:
    for l,h,s in done: f.write("%s %s %s\n"%(l.hex(),h.hex(),s))
print("unresolved",len(todo),"labels",{s:sum(1 for t in done if t[2]==s) for s in "ZG"})
E
for s in L R; do OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/search.py out/src runs/boxes_$s.txt $s 90 > runs/search_$s.log 2>&1 & done; wait; tail -n 14 runs/search_L.log | cut -c1-200; tail -n 14 runs/search_R.log| cut -c1-200

description:
Run the box search on both sides in parallel
````

### TOOL RESULT  2026-12-27T20:18:11

````
[1]-  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/search.py out/src runs/boxes_$s.txt $s 90 > runs/search_$s.log 2>&1
[2]+  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/search.py out/src runs/boxes_$s.txt $s 90 > runs/search_$s.log 2>&1
1 90 180 0 4.0 max unresolved width 0.05175698660145489 (np.float64(1.0), np.float64(1.0337493448529322)) (np.float64(5.266766766309944), np.float64(5.266766782059944))
2 180 232 64 8.5 max unresolved width 0.02587849330072789 (np.float64(1.0), np.float64(1.0168746724264661)) (np.float64(5.265971290277497), np.float64(5.266035302604821))
3 232 222 185 12.2 max unresolved width 0.012939246650364389 (np.float64(1.0), np.float64(1.008437336213233)) (np.float64(5.2289930401674765), np.float64(5.230576374438418))
4 222 10 402 14.8 max unresolved width 0.0064696233251826385 (np.float64(4.9063164296569575), np.float64(4.912786052982139)) (np.float64(4.964543039583594), np.float64(4.971012662908776))
5 10 0 412 16.5 max unresolved width 0  
unresolved 0 labels {'Z': 412, 'G': 0}
1 100 0 100 4.0 max unresolved width 0  
unresolved 0 labels {'Z': 0, 'G': 100}
````

### TOOL CALL Bash  2026-12-27T20:20:12

````
command:
cd /WORK/PC-9010695; cat >> notes.md <<'E'
20:30 UTC: out/src/ivp.py (integrator) works. out/src/search.py covered r in [1, rK-0.9e-7] by 412 Z boxes and [rK+0.9e-7, 63.99] by 100 G boxes (runs/boxes_L.txt, boxes_R.txt, 17 s). Window tube to Q=8.5 ok (a>=31.704).
Note end bounds (2.01) not needed: boxes start at r=1. kappa>=64 by analytic lemma f=0.9(1-e^-q).
Growth class: no zero and x>=a/2 at some q>=22 (or trap a^2>333+(2/9)q^3+q^2/3). Tail details: q<=0.4a, x_q<=-3a, L(q)=2.46q+0.9.
Next: verify.py = ivp + window ratio + tails + identities + controls. Then proof.md, second program.
E
cat runs/boxes_L.txt runs/boxes_R.txt > out/certificate_boxes.txt; wc out/certificate_boxes.txt
python3 - <<'E'
s=open('out/src/ivp.py').read()
s=s.replace("""    return Tube(q+h,c,J,T.rad,Qm,[e0,e1]),(a,x)""","""    z0=I(np.zeros_like(h)); e0=hull(e0,z0); e1=hull(e1,z0)   # keep the centre inside the box
    return Tube(q+h,c,J,T.rad,Qm,[e0,e1]),(a,x)""")
s=s.replace("""    return Tube(np.full(n,q0),c,J,rad,Qm,e),ok,eps
""","""    e=[hull(t,z) for t in e]
    for k in range(N): ok&=(ra[k].lo<=0)&(ra[k].hi>=0)&(ry[k].lo<=0)&(ry[k].hi>=0)   # sanity, zero by construction
    return Tube(np.full(n,q0),c,J,rad,Qm,e),ok,eps,(AA,YY,nu,m)
""")
s=s.replace("T,ok,eps=start(","T,ok,eps,_=start(").replace("returns (Tube, ok, eps)","returns (Tube, ok, eps, (A,Y,nu,m) on (0,q0])")
open('out/src/ivp.py','w').write(s)
E
cat > scripts/tail_part.py <<'E'
# ---------------------------------------------------------------- window
def end_bound(F,u,h,side):
    """bound at q+h for y'=F(y), y(q)=u, F an interval function. side=+1 upper, -1 lower"""
    r=1e-9+2*h*float(F(I(u)).mag())
    for _ in range(40):
        f=F(I(dn(u-r),up(u+r))); inc=I(0.0,h)*f
        if inc.lo>-r and inc.hi<r:
            z=I(u)+I(h)*f; return float(z.hi) if side>0 else float(z.lo)
        r*=1.5
    raise ValueError("no enclosure")
def window(rlo,rhi,Q,q0=0.0625,N=20,NT=12,th=0.08,hmax=2.0**-7):
    """two orbits r1<r2 in [rlo,rhi]. encloses a,x at Q and the ratio (a2-a1)/(x2-x1) at Q"""
    T,ok,_,(AA,YY,nu,m)=start(np.array([rlo]),np.array([rhi]),q0,N)
    if not ok.all(): return None
    QQ=I(0.0,q0); r=I(rlo,rhi); eta0=1.0/(1.0-1.0/r.sqr()); e1,e2=0.9,1.1
    rhs=lambda e:(1.0-m)-e*(1.0+QQ+C04*m*QQ-nu)+C04*nu*QQ*e*e
    if not (eta0.lo>e1 and eta0.hi<e2 and rhs(I(e1)).lo.min()>0 and rhs(I(e2)).hi.max()<0): return None
    lo=float((I(q0)*e1).lo); hi=float((I(q0)*e2).hi); chart="tau"; steps=0; xmin=np.inf
    while T.q[0]<Q:
        a,x=T.box(); h=np.minimum(choose_h(a,x,T.q,th,hmax),Q-T.q)
        T2,_,w,ok=step(T,h,NT)
        if T2 is None: return None
        mm,nn=w[3][0],w[4][0]; hf=float(h[0])
        if chart=="tau" and lo>1.0:                 # tau>0, so both differences are positive here
            lo,hi=float((1.0/I(hi)).lo),float((1.0/I(lo)).hi); chart="sigma"
        if chart=="tau": F=lambda t:(1.0-mm)+(nn-1.0-C04*mm)*t+C04*nn*t.sqr()
        else: F=lambda t:-(C04*nn)-(1.0-mm)*t.sqr()+(1.0+C04*mm-nn)*t
        lo,hi=end_bound(F,lo,hf,-1),end_bound(F,hi,hf,1)
        if chart=="tau" and lo<=0: return None
        T=T2; steps+=1
    a,x=T.box()
    return dict(a=a[0],x=x[0],p=pfun(a,x,I(T.q))[0],lo=lo,hi=hi,chart=chart,steps=steps)
E
cat out/src/ivp.py scripts/tail_part.py > runs/combo.py
cat > scripts/t3.py <<'E'
import sys,time; sys.path.insert(0,sys.argv[1]); from combo import *
np.seterr(all="ignore")
from fractions import Fraction as Fr
K=5.4566366772539; rK=(K+np.sqrt(K*K-4))/2
for w in (1e-7,):
  for hm in (2.**-7,2.**-8):
    t=time.time(); d=window(rK-w,rK+w,8.5,hmax=hm,th=0.08*hm*128); print(w,hm,{k:(v if not isinstance(v,I) else (float(v.lo),float(v.hi))) for k,v in d.items()},round(time.time()-t,1),flush=True)
E
cat > scripts/t4.py <<'E'
import sys,time; sys.path.insert(0,sys.argv[1]); from combo import *
np.seterr(all="ignore"); import mpmath as mp; mp.mp.dps=40
lo,hi=mp.mpf('5.45663667'),mp.mpf('5.45663668'); t=time.time()
for it in range(4):
    ks=[lo+(hi-lo)*j/20 for j in range(21)]; r=np.array([float((k+mp.sqrt(k*k-4))/2) for k in ks]); 
    res,qf,_=run(np.nextafter(r,0),np.nextafter(r,9),q0=.0625,N=20,th=.1,hmax=2.**-6); s="".join(res); print(s,qf.max(),round(time.time()-t,1))
    i=s.rfind("Z"); j=s.find("G"); 
    if i<0 or j<0: break
    lo,hi=ks[i],ks[j]; print(mp.nstr(lo,18),mp.nstr(hi,18),flush=True)
E
(timeout 100 python3 -I scripts/t3.py runs > runs/t3.log 2>&1 &  timeout 100 python3 -I scripts/t4.py runs > runs/t4.log 2>&1 & wait); cat runs/t3.log runs/t4.log

description:
Test window ratio enclosure and sharpen the marginal value
````

### TOOL RESULT  2026-12-27T20:21:31

````
512  1536 22528 out/certificate_boxes.txt
1e-07 0.0078125 {'a': (31.70475452777952, 31.734002581619215), 'x': (2.180401449663679, 2.2424290708763785), 'p': (0.28060120955137113, 0.28735972571007107), 'lo': -0.4863972065338335, 'hi': -0.44271557787794613, 'chart': 'sigma', 'steps': 1081} 16.3
1e-07 0.00390625 {'a': (31.70476687108827, 31.733990229016207), 'x': (2.1804136208158127, 2.242416919781794), 'p': (0.280602545821677, 0.2873583904833356), 'lo': -0.4802536625394689, 'hi': -0.4475261130137747, 'chart': 'sigma', 'steps': 2162} 32.6
ZZZZZZZZZZZZZZZGGGGGG 10.17655086517334 18.9
5.456636677 5.4566366775
ZZZZZZZZGGGGGGGGGGGGG 10.38756275177002 39.0
5.456636677175 5.4566366772
ZZZZZZ????????????GGG 10.417505264282227 59.2
5.45663667718125 5.4566366771975
ZZ?????????????????GG 10.460095405578613 79.5
5.4566366771820625 5.4566366771966875
````

### TOOL CALL Bash  2026-12-27T20:22:44

````
command:
cd /WORK/PC-9010695; cat > scripts/main_part.py <<'E'
# ---------------------------------------------------------------- exact algebra (Fractions)
def rnd(R,a=-9,b=9): return Fr(R.randint(a*7,b*7),R.randint(3,11))
def algebra(R,bad=False):
    """identities of Section 1 of proof.md at one random rational state, with zero tolerance"""
    l,In=Fr(1,5),Fr(4,25)
    cr=lambda a,b:(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
    dot=lambda a,b:sum(s*t for s,t in zip(a,b))
    J=lambda a:(-a[1],a[0]); br=lambda a,b:a[0]*b[1]-a[1]*b[0]
    e=Fr(1,R.randint(20,90)); de=e*e                       # e = sqrt(delta)
    s,t=Fr(R.randint(1,9),60),Fr(R.randint(1,9),60); k=1+s*s+t*t
    u=(2*s/k,2*t/k,(2-k)/k); X=(u[0]/e,u[1]/e); Uz=u[2]
    W=(rnd(R),rnd(R)); V=(rnd(R),rnd(R)); w=rnd(R)
    om=(W[0]/e,W[1]/e,w/de); v=(V[0]/e,V[1]/e,Fr(0))
    b=(l*u[0],l*u[1],l*u[2]-1); wb=cr(om,b); vA=(v[0]+wb[0],v[1]+wb[1],Fr(0))
    G=tuple(Fr(25,4)*g for g in cr(b,(-vA[0],-vA[1],Fr(1))))
    D_=1+l*cr(G,u)[2]; N=(1-l*cr(om,cr(om,u))[2])/D_
    ud=cr(om,u); vd=(-N*vA[0],-N*vA[1]); omd=tuple(N*g for g in G)
    d=1-l*Uz; S=tuple(V[i]+J((d*W[0]+l*w*X[0],d*W[1]+l*w*X[1]))[i] for i in range(2))
    Rv=tuple(l/In*(d*J(S)[i]-de*l*J(X)[i]) for i in range(2)); p=de*N/l
    if bad: Rv=tuple(l/In*(d*J(S)[i]) for i in range(2))   # negative control: torque of the normal force dropped
    Xd=J((w*X[0]-Uz*W[0],w*X[1]-Uz*W[1])); Wd=tuple(p*c for c in Rv)
    ok=all(de*ud[i]/e==Xd[i] and de*omd[i]*e==Wd[i] and de*vd[i]*e==-l*p*S[i] for i in range(2))
    ok&=de*omd[2]*de==-de*l*l/In*p*br(X,S)
    a=l*dot(X,X); x=-dot(X,W); q=br(X,W); C=dot(W,W)
    ok&=C==l*(x*x+q*q)/a and de*ud[2]==-de*q
    ok&=2*l*dot(X,Xd)==2*l*Uz*q and -dot(Xd,W)-dot(X,Wd)==-w*q-p*dot(X,Rv)
    qd=br(Xd,W)+br(X,Wd); ok&=qd==Uz*C+w*x+p*br(X,Rv) and p==5*de+qd
    ok&=D_==1-br(X,Rv) and p*D_==5*de+Uz*C+w*x
    E=tuple(V[i]-l*J(W)[i] for i in range(2)); Ed=tuple(-l*p*S[i]-l*J(Wd)[i] for i in range(2))
    ok&=all(Ed[i]==l*p*(Fr(1,4)*(1-Uz)*S[i]-Fr(1,4)*de*X[i]) for i in range(2))
    ok&=all(Rv[i]==Fr(5,4)*(d*(J(E)[i]-(d+l)*W[i]-l*w*X[i])-de*l*J(X)[i]) for i in range(2))
    return ok
class Ju:
    """exact first-order jets in several variables"""
    def __init__(s,v,d): s.v,s.d=Fr(v),d
    def _c(s,o): return o if isinstance(o,Ju) else Ju(o,[Fr(0)]*len(s.d))
    def __add__(s,o): o=s._c(o); return Ju(s.v+o.v,[a+b for a,b in zip(s.d,o.d)])
    __radd__=__add__
    def __mul__(s,o): o=s._c(o); return Ju(s.v*o.v,[s.v*b+a*o.v for a,b in zip(s.d,o.d)])
    __rmul__=__mul__
    def __sub__(s,o): return s+s._c(o)*Fr(-1)
    def __truediv__(s,o): o=s._c(o); w=s.v/o.v; return Ju(w,[(a-w*b)/o.v for a,b in zip(s.d,o.d)])
def reduced_algebra(R):
    """identities (R1) to (R4) of proof.md at one random rational point (a,x,q)"""
    a,q=abs(rnd(R))+1,abs(rnd(R))+Fr(1,3); x=rnd(R)
    A,X,Q=[Ju(z,[Fr(int(i==j)) for j in range(3)]) for i,z in enumerate((a,x,q))]
    C=(X*X+Q*Q)*Fr(1,5)/A; P=(X+C)/(Q+1)
    if P.v==0: return True
    G=Q/P; p,g=P.v,G.v; f=(Fr(2,5)*q,p*(a-x)-q,p)          # the reduced field in time s
    Ds=lambda Y:sum(s*t for s,t in zip(Y.d,f))
    ok=Ds(C)==2*p*(x/5-C.v)
    ok&=(1+q)*Ds(P)/p==a+Fr(7,5)*x-g-(2*q+3)*p
    n=q*(1+Fr(2,5)*x/a)/(p*p*(1+q)); m=Fr(1,5)*q*(x*x+q*q)/(a*a*p*p*(1+q))
    ok&=G.d[0]==m and G.d[1]==-n
    al,xi=rnd(R),rnd(R); ald=Fr(2,5)*(m*al-n*xi); xid=al-xi-m*al+n*xi; DD=al+xi
    ok&=ald+xid==(Fr(3,5)*n-1)*DD+al*(2-Fr(3,5)*(m+n))
    return ok
def poly_pos(c,q0,L,den=16):
    """proves c0+c1 q+c2 q^2+c3 q^3 > 0 for all q >= q0 > 0 (c3>0). exact"""
    c=[Fr(z) for z in c]; q=Fr(q0); st=Fr(1,den)
    while q<L:
        lo=sum(z*(q if z>0 else q+st)**k for k,z in enumerate(c))
        if lo<=0: return False
        q+=st
    return c[3]>0 and c[3]*Fr(L)**3>sum(-z*Fr(L)**k for k,z in enumerate(c[:3]) if z<0)
# ---------------------------------------------------------------- box list
def load(fn):
    out=[]
    for line in open(fn):
        l,h,s=line.split(); out.append((float.fromhex(l),float.fromhex(h),s))
    return out
def kap(r): return Fr(r)+1/Fr(r)
def chain(bx,first,last):
    return bx[0][0]<=first and bx[-1][1]>=last and all(b[0]<b[1] for b in bx) and all(bx[i][1]==bx[i+1][0] for i in range(len(bx)-1))
def labels(bx,**kw):
    r,_,_=run(np.array([b[0] for b in bx]),np.array([b[1] for b in bx]),q0=0.0625,**kw); return "".join(r)
def rbox(k):
    """float interval containing r(k), k an exact fraction"""
    r=(float(k)+math.sqrt(float(k*k-4)))/2; lo,hi=r*(1-4e-16),r*(1+4e-16)
    assert kap(lo)<k<kap(hi); return lo,hi
def say(n,ok,txt):
    print("CLAIM %s: %s  %s"%(n,"PASS" if ok else "FAIL",txt),flush=True); return ok
def main():
    np.seterr(all="ignore"); t0=time.time(); R=random.Random(20261227); good=True
    here=os.path.dirname(os.path.abspath(__file__)); bx=load(os.path.join(here,"certificate_boxes.txt"))
    Q=Fr(17,2); aQ=Fr(317,10)
    # claim 1
    c1=all(algebra(R) for _ in range(60)) and all(reduced_algebra(R) for _ in range(200))
    good&=say(1,c1,"the exact identities behind the reduction to the planar system hold at 260 random rational states (the limit argument itself is proved in proof.md, Sections 1 to 3)")
    # claims 2 and 3
    Z=[b for b in bx if b[2]=="Z"]; G=[b for b in bx if b[2]=="G"]
    lab=labels(bx,N=12,th=0.2); want="".join(b[2] for b in bx); t1=time.time()
    r1,r2=Z[-1][1],G[0][0]
    z=chain(Z,1.0,r1) and all(s=="Z" for s,b in zip(lab,bx) if b[2]=="Z") and kap(r1)>Fr("5.45663658")
    good&=say(2,z,"%d parameter boxes cover 2 < kappa <= 5.45663658 and each one is certified to reach p = 0"%len(Z))
    g=chain(G,r2,G[-1][1]) and kap(G[-1][1])>64 and kap(r2)<Fr("5.45663678") and all(s=="G" for s,b in zip(lab,bx) if b[2]=="G")
    # analytic part, kappa >= 64: numbers used in Lemma 8
    g&=Fr(9,10)*(1-Fr(3,8))>Fr(1,2) and Fr(1,10)*64**2*Fr(1,2)*Fr(1,2)>Fr(7,5) and 64**2>334
    good&=say(3,g,"%d parameter boxes cover 5.45663678 <= kappa <= 64 and each one is certified to enter the growth region (kappa >= 64 is Lemma 8 of proof.md)"%len(G))
    # claim 4: window
    rK=0.5*(r1+r2); w1,w2=rK-1e-7,rK+1e-7; d=window(w1,w2,8.5)
    c4=d is not None and w1<r1<r2<w2 and d["chart"]=="sigma" and d["lo"]>-0.49 and d["hi"]<-0.44 and d["a"].lo>float(aQ)
    if d: print("   window q=8.5: a in [%.4f, %.4f], x in [%.4f, %.4f], ratio in [%.4f, %.4f] (printed to nearest), %d steps"%(d["a"].lo,d["a"].hi,d["x"].lo,d["x"].hi,d["lo"],d["hi"],d["steps"]))
    good&=say(4,c4,"for any two parameters in the window the ratio (a2-a1)/(x2-x1) at q = 17/2 lies in (-0.49, -0.44), x2 > x1, and a > 31.7")
    # claim 5: tail inequalities for q >= 17/2
    s0=aQ**2-Fr(2,9)*Q**3-Q**2/3; S=[s0,0,Fr(1,3),Fr(2,9)]; L=(Fr(9,10),Fr(123,50))
    c5=poly_pos([S[0],0,S[2]-Fr(25,4),S[3]],Q,60)
    c5&=poly_pos([S[0]-L[0]**2,-2*L[0]*L[1],S[2]-L[1]**2,S[3]],Q,60)
    # L^2-(2.3q+0.8)L-(0.35q^2+0.14q+0.07) has positive coefficients
    c5&=min(L[0]**2-Fr(4,5)*L[0]-Fr(7,100),2*L[0]*L[1]-Fr(23,10)*L[0]-Fr(4,5)*L[1]-Fr(7,50),L[1]**2-Fr(23,10)*L[1]-Fr(7,20))>0 and 2*L[1]>Fr(23,10) and 2*L[0]>Fr(4,5)
    c5&=4*Q/(1+Q)>Fr(10,3) and Fr(3,5)*4*Q/(1+Q)-1>Fr(11,10)
    # growth region: 4.8q(1+q) < (2/9)q^3+q^2/3+333, and without 333 for q>=22
    c5&=poly_pos([333,-Fr(24,5),Fr(1,3)-Fr(24,5),Fr(2,9)],Fr(1,1000),60,64) and poly_pos([4,-Fr(24,5),Fr(1,3)-Fr(24,5),Fr(2,9)],22,60)
    good&=say(5,c5,"the polynomial inequalities of the tail and growth lemmas hold for every q in their ranges (exact arithmetic)")
    # claim 6: value
    ka,kb=Fr("5.45663667718"),Fr("5.45663667720"); A,B=rbox(ka),rbox(kb)
    l6="".join(run(np.array([A[0],B[0]]),np.array([A[1],B[1]]),q0=0.0625,N=20,th=0.1,hmax=2.0**-6)[0])
    c6=l6=="ZG" and kap(w1)<ka<kb<kap(w2)
    good&=say(6,c6,"kappa = 5.45663667718 is certified to lose contact and kappa = 5.45663667720 to grow, both inside the window of claim 4")
    # negative controls
    n1=not all(algebra(R,True) for _ in range(5))
    rr=lambda k:(k+math.sqrt(k*k-4))/2
    ctl=labels([(rr(5.0),rr(5.0)+1e-6,"G"),(rr(6.0),rr(6.0)+1e-6,"Z"),(rK-1e-3,rK+1e-3,"Z")],N=12,th=0.2)
    n2=ctl[0]!="G" and ctl[1]!="Z" and ctl[2]=="?"
    n3=not chain(Z[:50]+Z[51:],1.0,r1)
    e=window(w1,w2,4.0); n4=e is not None and not (e["chart"]=="sigma" and e["hi"]<0)
    n5=not poly_pos([4,-Fr(24,5),Fr(1,3)-Fr(24,5),Fr(2,9)],15,60)
    ctlok=n1 and n2 and n3 and n4 and n5
    print("NEGATIVE CONTROLS: %s  dropped torque term %s, wrong labels and a box across the threshold %s (%s), list with a gap %s, window stopped at q = 4 %s, growth inequality from q = 15 %s (True = rejected)"%("PASS" if ctlok else "FAIL",n1,n2,ctl,n3,n4,n5))
    good&=ctlok
    print("ALL CHECKS PASS" if good else "SOME CHECK FAILED"); print("time %.0f s"%(time.time()-t0),file=sys.stderr)
    return 0 if good else 1
if __name__=="__main__": sys.exit(main())
E
(cat <<'E'
"""Checker for: exactly one marginal launch parameter of the high-spin tippe top.
Run: python3 -I verify.py   (numpy only, one core, about one minute)
Intervals are pairs of doubles, every operation is rounded outward (nextafter). Exact parts use Fractions.
The validated integrator works on the planar system
   da/dq = 0.4 q/p,  dx/dq = a - x - q/p,  p = (x + 0.2 (x^2+q^2)/a)/(1+q),
with Taylor steps, a mean value form and a rotating frame for the error (Lohner method)."""
import math,os,random,sys,time
from fractions import Fraction as Fr
E
cat out/src/ivp.py scripts/tail_part.py scripts/main_part.py) > out/verify.py
cat > out/src/crosscheck.py <<'E'
"""Independent floating-point tests. Shares no code with verify.py. usage: python3 -I crosscheck.py MODE
MODE scan: random kappa, time variable s, SciPy DOP853. MODE spin: exact vector equations at finite spin."""
import sys,numpy as np
from scipy.integrate import solve_ivp
KS=5.45663667719
rng=np.random.default_rng(7)
def red(k):
    r=(k+np.sqrt(k*k-4))/2; e=1e-7
    P=lambda y:(y[1]+(y[1]**2+y[2]**2)/(5*y[0]))/(1+y[2])
    f=lambda s,y:[.4*y[2],P(y)*(y[0]-y[1])-y[2],P(y)]
    z=lambda s,y:P(y); z.terminal=True; z.direction=-1
    g=lambda s,y:min(y[2]-1,y[1]-y[0]/2,y[0]-64,y[0]-2.5*(1+y[2])); g.terminal=True
    s0=np.log(e*r*(2*r-k)/(5*k))/r
    S=solve_ivp(f,(s0,400),[k+.4*e/r,r*e,e],method="DOP853",rtol=1e-12,atol=1e-14,events=[z,g])
    return ("Z" if len(S.t_events[0]) else "G" if len(S.t_events[1]) else "?"),S.t[-1]
def full(k,Om):
    l=.2; z=np.array([0,0,1.]); r=(k+np.sqrt(k*k-4))/2
    def rhs(t,y):
        u,v,w=y[:3],np.array([y[3],y[4],0.]),y[5:8]
        b=l*u-z; vA=v+np.cross(w,b); vA[2]=0; G=6.25*np.cross(b,z-vA)
        D=1+l*np.cross(G,u)[2]; N=(1-l*np.cross(w,np.cross(w,u))[2])/D
        return np.concatenate([np.cross(w,u),-N*vA[:2],N*G]),N,-l*np.cross(w,u)[2]
    sc=1/Om; f=lambda T,y:rhs(0,y)[0]*sc
    ev=lambda T,y:rhs(0,y)[1]; ev.terminal=True; ev.direction=-1
    gr=lambda T,y:rhs(0,y)[2]*5-15; gr.terminal=True      # q reaches 15
    y0=np.array([np.sqrt(5*k/Om),0,np.sqrt(1-5*k/Om),0,0,0,0,Om])
    S=solve_ivp(f,(0,np.log(Om)/r+60),y0,method="DOP853",rtol=1e-11,atol=1e-13,events=[ev,gr])
    return ("Z" if len(S.t_events[0]) else "G" if len(S.t_events[1]) else "?"),S.t[-1]-np.log(Om)/r
if sys.argv[1]=="scan":
    ks=np.concatenate([2+10**rng.uniform(-3,1.8,250),KS+rng.choice([-1,1],150)*10**rng.uniform(-7,0,150)]); bad=0
    for k in ks:
        s,_=red(k); bad+=s!=("Z" if k<KS else "G")
    print("scan: %d random parameters, %d disagree with the threshold %.11f"%(len(ks),bad,KS))
else:
    for Om in (1e6,1e8):
        for k in (3.,5.,5.4,5.52,7.):
            a=full(k,Om); b=red(k); print("spin %.0e kappa %.2f vector %s at s=%.4f   reduced %s at s=%.4f%s"%(Om,k,a[0],a[1],b[0],b[1],"" if a[0]=="Z" else "  (G events differ: q=15 against region entry)"),flush=True)
E
cat > out/src/enclosure_test.py <<'E'
"""Tests verify.py enclosures against 50-digit mpmath. usage: python3 -I enclosure_test.py DIR_OF_VERIFY SEED"""
import sys; sys.path.insert(0,sys.argv[1]); import numpy as np, mpmath as mp, verify as V
mp.mp.dps=50; np.seterr(all="ignore"); R=np.random.default_rng(int(sys.argv[2])); bad=0; cnt=0
def inside(iv,k,v):
    global bad,cnt; cnt+=1; bad+=not (mp.mpf(float(iv.lo[k]))<=v<=mp.mpf(float(iv.hi[k])))
# elementary operations, also at extreme sizes
n=300
for rep in range(4):
    ex=(3,100,150,8)[rep]
    mk=lambda:(lambda c,w:V.I(c-w,c+w))(R.choice([-1,1],n)*10**R.uniform(-ex,ex,n),10**R.uniform(-ex-3,0,n))
    a,b=mk(),mk(); pt=lambda t:[mp.mpf(float(l))+(mp.mpf(float(h))-mp.mpf(float(l)))*mp.mpf(float(z)) for l,h,z in zip(t.lo,t.hi,R.random(n))]
    pa,pb=pt(a),pt(b); s,d,m,q,sq=a+b,a-b,a*b,a/b,a.sqr()
    for k in range(n):
        inside(s,k,pa[k]+pb[k]); inside(d,k,pa[k]-pb[k]); inside(m,k,pa[k]*pb[k]); inside(sq,k,pa[k]**2)
        inside(q,k,pa[k]/pb[k])
F=[mk() for _ in range(9)]; G=[mk() for _ in range(9)]; pF=[pt(t) for t in F]; pG=[pt(t) for t in G]
c=V.conv((np.array([t.lo for t in F]),np.array([t.hi for t in F])),(np.array([t.lo for t in G]),np.array([t.hi for t in G])),8,1,7)
for k in range(n): inside(c,k,sum(pF[j][k]*pG[8-j][k] for j in range(1,8)))
for t in np.linspace(0,1,101): cnt+=1; bad+=not (V.expup(np.array([t]))[0]>=mp.exp(mp.mpf(float(t))))
print("operations: %d tests, %d failures"%(cnt,bad)); b0=bad; cnt=0
# trajectories: 50-digit Taylor solution from the series at q=0 with order 40
def traj(r,qs):
    k=r+1/r; N=40; a=[k]; y=[r]; v=[r]; g=[1/r]; E=[(r*r+1)/k/5]
    for j in range(1,N):
        a.append(g[j-1]*2/5/j); w=E[j-1]-v[j-1]
        y.append((a[j]-y[j-1]+w/r**2+sum(v[i]*g[j-i] for i in range(1,j))/r)/(j+1-1/r**2)); v.append(y[j]+w)
        g.append(-sum(v[i]*g[j-i] for i in range(1,j+1))/r)
        E.append((sum(y[i]*y[j-i] for i in range(j+1))/5-sum(E[i]*a[j-i] for i in range(j)))/a[0])
    q=mp.mpf(1)/32; A=sum(c*q**i for i,c in enumerate(a)); X=q*sum(c*q**i for i,c in enumerate(y)); out=[]
    def f(q,A,X):
        G=q/((X+(X*X+q*q)/(5*A))/(1+q)); return 2*G/5,A-X-G
    def ts(q,A,X,h,M=24):
        a=[A];x=[X];C=[];p=[];g=[]
        for k in range(M):
            s=sum(x[i]*x[k-i] for i in range(k+1))+(q*q if k==0 else 2*q if k==1 else 1 if k==2 else 0)
            C.append((s/5-sum(C[i]*a[k-i] for i in range(k)))/A); p.append((x[k]+C[k]-(p[k-1] if k else 0))/(1+q))
            g.append(((q if k==0 else 1 if k==1 else 0)-sum(g[i]*p[k-i] for i in range(k)))/p[0])
            a.append(2*g[k]/5/(k+1)); x.append((a[k]-x[k]-g[k])/(k+1))
        return sum(c*h**i for i,c in enumerate(a)),sum(c*h**i for i,c in enumerate(x))
    for qe in qs:
        qe=mp.mpf(float(qe))
        while q<qe:
            p=(X+(X*X+q*q)/(5*A))/(1+q); h=min(qe-q,q/6,p*p*(1+q)/q/12,mp.mpf(1)/16); A,X=ts(q,A,X,h); q+=h
        out.append((A,X))
    return out
for r,w in ((1.0005,4e-4),(1.3,1e-3),(3.1,1e-3),(5.0,1e-3),(5.26676,1e-7),(5.5,1e-3),(20.,1e-2)):
    rr=r+w*R.uniform(-1,1); T,ok,_,_=V.start(np.array([r-w]),np.array([r+w]),0.0625,12); rec=[(T.q[0],T.box())]; tr=[]
    V.run(np.array([r-w]),np.array([r+w]),q0=0.0625,N=12,th=0.2,trace=tr); rec+=[(t[0].q[0],t[0].box()) for t in tr[4::12]]
    for (q,(a,x)),(A,X) in zip(rec,traj(mp.mpf(float(rr)),[t[0] for t in rec])): inside(a,0,A); inside(x,0,X)
print("trajectory enclosures: %d tests, %d failures"%(cnt,bad-b0)); sys.exit(bad>0)
E
cd out; (timeout 280 python3 -I verify.py > check_output.txt 2> ../runs/verify.err & timeout 115 python3 -I src/crosscheck.py scan > runs/crosscheck_scan.txt 2>&1 & timeout 115 python3 -I src/crosscheck.py spin > runs/crosscheck_spin.txt 2>&1 & timeout 115 python3 -I src/enclosure_test.py . 1 > runs/enclosure_test.txt 2>&1 & wait); cat check_output.txt; tail -n 5 ../runs/verify.err runs/crosscheck_*.txt runs/enclosure_test.txt

description:
Assemble the checker and run it with three independent tests in parallel

timeout:
300000
````

### TOOL RESULT  2026-12-27T20:23:34

````
CLAIM 1: PASS  the exact identities behind the reduction to the planar system hold at 260 random rational states (the limit argument itself is proved in proof.md, Sections 1 to 3)
CLAIM 2: PASS  412 parameter boxes cover 2 < kappa <= 5.45663658 and each one is certified to reach p = 0
CLAIM 3: PASS  100 parameter boxes cover 5.45663678 <= kappa <= 64 and each one is certified to enter the growth region (kappa >= 64 is Lemma 8 of proof.md)
   window q=8.5: a in [31.7048, 31.7340], x in [2.1804, 2.2424], ratio in [-0.4864, -0.4427] (printed to nearest), 1081 steps
CLAIM 4: PASS  for any two parameters in the window the ratio (a2-a1)/(x2-x1) at q = 17/2 lies in (-0.49, -0.44), x2 > x1, and a > 31.7
CLAIM 5: FAIL  the polynomial inequalities of the tail and growth lemmas hold for every q in their ranges (exact arithmetic)
CLAIM 6: PASS  kappa = 5.45663667718 is certified to lose contact and kappa = 5.45663667720 to grow, both inside the window of claim 4
NEGATIVE CONTROLS: PASS  dropped torque term True, wrong labels and a box across the threshold True (ZG?), list with a gap True, window stopped at q = 4 True, growth inequality from q = 15 True (True = rejected)
SOME CHECK FAILED
==> ../runs/verify.err <==
time 50 s

==> runs/crosscheck_scan.txt <==
scan: 400 random parameters, 0 disagree with the threshold 5.45663667719

==> runs/crosscheck_spin.txt <==
spin 1e+08 kappa 3.00 vector Z at s=3.1618   reduced Z at s=3.1618
spin 1e+08 kappa 5.00 vector Z at s=5.6861   reduced Z at s=5.6861
spin 1e+08 kappa 5.40 vector Z at s=7.3109   reduced Z at s=7.3110
spin 1e+08 kappa 5.52 vector G at s=11.7424   reduced G at s=15.1394  (G events differ: q=15 against region entry)
spin 1e+08 kappa 7.00 vector G at s=9.8809   reduced G at s=13.4071  (G events differ: q=15 against region entry)

==> runs/enclosure_test.txt <==
operations: 6401 tests, 0 failures
trajectory enclosures: 104 tests, 0 failures
````

### TOOL CALL Bash  2026-12-27T20:23:53

````
command:
cd /WORK/PC-9010695/out; python3 - <<'E'
s=open('verify.py').read()
s=s.replace("lim=333.0+","lim=340.0+").replace("poly_pos([333,","poly_pos([340,").replace("+q^2/3+333, and without 333 for","+q^2/3+340, and with 4 in place of 340 for").replace("64**2>334","64**2>341")
s=s.replace('''    if d: print("   window q=8.5: a in [%.4f, %.4f], x in [%.4f, %.4f], ratio in [%.4f, %.4f] (printed to nearest), %d steps"%(d["a"].lo,d["a"].hi,d["x"].lo,d["x"].hi,d["lo"],d["hi"],d["steps"]))
''','''    if d:
        fl=lambda t:math.floor(t*1e3-1e-6)/1e3; ce=lambda t:math.ceil(t*1e3+1e-6)/1e3
        print("   window at q = 17/2, rounded outward: a in [%.3f, %.3f], x in [%.3f, %.3f], ratio in [%.3f, %.3f], %d steps"%(fl(d["a"].lo),ce(d["a"].hi),fl(d["x"].lo),ce(d["x"].hi),fl(d["lo"]),ce(d["hi"]),d["steps"]))
''')
assert s.count("340")>=4 and "333" not in s
open('verify.py','w').write(s)
t=open('src/search.py').read()
t=t.replace("from ivp import *","from verify import *").replace("SRC_DIR","DIR_OF_VERIFY"); open('src/search.py','w').write(t)
E
rm -f src/ivp.py src/window.py; rm -rf src/__pycache__ __pycache__
for s in L R; do timeout 110 python3 -B -I src/search.py . ../runs/boxes_$s.txt $s 90 > runs/search_$s.log 2>&1 & done; wait
cat ../runs/boxes_L.txt ../runs/boxes_R.txt > ../runs/newcert.txt; cmp ../runs/newcert.txt certificate_boxes.txt && echo same; cp ../runs/newcert.txt certificate_boxes.txt; tail -qn 1 runs/search_*.log
(timeout 280 python3 -B -I verify.py > check_output.txt 2> ../runs/verify.err; echo "exit $?" >> ../runs/verify.err) & (timeout 115 python3 -B -I src/enclosure_test.py . 2 > runs/enclosure_test.txt 2>&1) & (timeout 115 python3 -B -I src/crosscheck.py spin > runs/crosscheck_spin.txt 2>&1) & wait; cat check_output.txt ../runs/verify.err runs/enclosure_test.txt runs/crosscheck_spin.txt; ls -la . src runs

description:
Fix the constant, regenerate the certificate and rerun all checks in parallel

timeout:
420000
````

### TOOL CALL Bash  2026-12-27T20:23:57

````
command:
cd /WORK/PC-9010695; cat >> notes.md <<'E'
20:55 UTC: out/verify.py written (integrator+window+exact algebra+controls), 50 s. Window ratio sigma in (-0.487,-0.442) at q=8.5. kappa* in (5.45663667718, 5.45663667720). Constant 333 -> 340 in the growth trap (333 only 0.1 above the true min). crosscheck.py: 400 random kappa agree. enclosure_test.py: 0 failures.
Next: proof.md, README, summary.json, self-review list, final prior-work search.
E
(python3 -I /TOOLS/list_issues.py PC-9010695 | head -5
python3 -I /TOOLS/list_issues.py PC-9010695 --comments 10695 | tail -n 15 | cut -c1-300)
for i in 1306.5641 1204.1123; do python3 -I /TOOLS/list_citing.py $i --grep contact,threshold,normal,jump,marginal 2>&1 | head -12 | cut -c1-200; done

description:
Update notes and recheck public issues and citing papers
````

### TOOL CALL WebSearch  2026-12-27T20:23:57

````
query:
tippe top high-spin launch loss of contact threshold unique marginal parameter normal force zero viscous friction proof

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T20:23:58

````
query:
doctoral thesis tippe top normal force vanishes contact loss jumping spinning top rapid rise threshold spin

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T20:23:59

````
query:
github.io OR Zenodo tippe top contact loss marginal launch shooting problem unique computer-assisted proof interval arithmetic

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T20:23:59

````
query:
computer-assisted proof uniqueness of shooting parameter validated numerics cone condition nonautonomous planar ODE unbounded domain unique separating solution

mode:
standard
````

### TOOL RESULT  2026-12-27T20:25:00

````
[1]-  Done                    timeout 110 python3 -B -I src/search.py . ../runs/boxes_$s.txt $s 90 > runs/search_$s.log 2>&1
[2]+  Done                    timeout 110 python3 -B -I src/search.py . ../runs/boxes_$s.txt $s 90 > runs/search_$s.log 2>&1
../runs/newcert.txt certificate_boxes.txt differ: byte 20443, line 465
unresolved 0 labels {'Z': 412, 'G': 0}
unresolved 0 labels {'Z': 0, 'G': 101}
[1]   Done                    ( timeout 280 python3 -B -I verify.py > check_output.txt 2> ../runs/verify.err; echo "exit $?" >> ../runs/verify.err )
[2]-  Done                    ( timeout 115 python3 -B -I src/enclosure_test.py . 2 > runs/enclosure_test.txt 2>&1 )
[3]+  Done                    ( timeout 115 python3 -B -I src/crosscheck.py spin > runs/crosscheck_spin.txt 2>&1 )
CLAIM 1: PASS  the exact identities behind the reduction to the planar system hold at 260 random rational states (the limit argument itself is proved in proof.md, Sections 1 to 3)
CLAIM 2: PASS  412 parameter boxes cover 2 < kappa <= 5.45663658 and each one is certified to reach p = 0
CLAIM 3: PASS  101 parameter boxes cover 5.45663678 <= kappa <= 64 and each one is certified to enter the growth region (kappa >= 64 is Lemma 8 of proof.md)
   window at q = 17/2, rounded outward: a in [31.704, 31.735], x in [2.180, 2.243], ratio in [-0.487, -0.442], 1081 steps
CLAIM 4: PASS  for any two parameters in the window the ratio (a2-a1)/(x2-x1) at q = 17/2 lies in (-0.49, -0.44), x2 > x1, and a > 31.7
CLAIM 5: PASS  the polynomial inequalities of the tail and growth lemmas hold for every q in their ranges (exact arithmetic)
CLAIM 6: PASS  kappa = 5.45663667718 is certified to lose contact and kappa = 5.45663667720 to grow, both inside the window of claim 4
NEGATIVE CONTROLS: PASS  dropped torque term True, wrong labels and a box across the threshold True (ZG?), list with a gap True, window stopped at q = 4 True, growth inequality from q = 15 True (True = rejected)
ALL CHECKS PASS
time 50 s
exit 0
operations: 6401 tests, 0 failures
trajectory enclosures: 106 tests, 0 failures
spin 1e+06 kappa 3.00 vector Z at s=3.1616   reduced Z at s=3.1618
spin 1e+06 kappa 5.00 vector Z at s=5.6858   reduced Z at s=5.6861
spin 1e+06 kappa 5.40 vector Z at s=7.3089   reduced Z at s=7.3110
spin 1e+06 kappa 5.52 vector G at s=11.7439   reduced G at s=15.1394  (G events differ: q=15 against region entry)
spin 1e+06 kappa 7.00 vector G at s=9.8815   reduced G at s=13.4071  (G events differ: q=15 against region entry)
spin 1e+08 kappa 3.00 vector Z at s=3.1618   reduced Z at s=3.1618
spin 1e+08 kappa 5.00 vector Z at s=5.6861   reduced Z at s=5.6861
spin 1e+08 kappa 5.40 vector Z at s=7.3109   reduced Z at s=7.3110
spin 1e+08 kappa 5.52 vector G at s=11.7424   reduced G at s=15.1394  (G events differ: q=15 against region entry)
spin 1e+08 kappa 7.00 vector G at s=9.8809   reduced G at s=13.4071  (G events differ: q=15 against region entry)
.:
total 80
drwxrwxr-x 4 user user  4096 Dec 27 20:23 .
drwxrwxr-x 7 user user  4096 Dec 27 20:13 ..
-rw-rw-r-- 1 user user 22572 Dec 27 20:24 certificate_boxes.txt
-rw-rw-r-- 1 user user  1189 Dec 27 20:25 check_output.txt
-rw-rw-r-- 1 user user   688 Dec 27 20:10 log.md
drwxrwxr-x 2 user user  4096 Dec 27 20:23 runs
-rw-rw-r-- 1 user user   961 Dec 27 20:10 sources.md
drwxrwxr-x 2 user user  4096 Dec 27 20:23 src
-rw-rw-r-- 1 user user 25277 Dec 27 20:23 verify.py

runs:
total 28
drwxrwxr-x 2 user user 4096 Dec 27 20:23 .
drwxrwxr-x 4 user user 4096 Dec 27 20:23 ..
-rw-rw-r-- 1 user user   73 Dec 27 20:22 crosscheck_scan.txt
-rw-rw-r-- 1 user user  860 Dec 27 20:24 crosscheck_spin.txt
-rw-rw-r-- 1 user user   80 Dec 27 20:24 enclosure_test.txt
-rw-rw-r-- 1 user user  782 Dec 27 20:24 search_L.log
-rw-rw-r-- 1 user user  263 Dec 27 20:24 search_R.log

src:
total 20
drwxrwxr-x 2 user user 4096 Dec 27 20:23 .
drwxrwxr-x 4 user user 4096 Dec 27 20:23 ..
-rw-rw-r-- 1 user user 2231 Dec 
[... 140 more characters cut ...]
````

### TOOL RESULT  2026-12-27T20:26:02

````
0 issue(s) name PC-9010695
0 issue(s) name PC-9010695
== public issues that name 1306.5641: 0
== papers that cite 1306.5641: 8, 0 with contact/threshold/normal/jump/marginal
== public issues that name 1204.1123: 0
== papers that cite 1204.1123: FAILED, use a web search for the title instead
````

### TOOL RESULT  2026-12-27T20:26:07

````
Web search results for query: "github.io OR Zenodo tippe top contact loss marginal launch shooting problem unique computer-assisted proof interval arithmetic"

Links: [{"title":"Computer-Assisted Verification of Four Interval Arithmetic Operators","url":"https://ar5iv.arxiv.org/html/2003.10623"},{"title":"Computer-Assisted Verification of Four Interval Arithmetic Operators","url":"https://arxiv.org/pdf/2003.10623"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.15073"},{"title":"Computer-assisted proofs in PDE: a survey","url":"https://arxiv.org/pdf/1810.00745"},{"title":"Machine-Assisted Proofs (ICM 2018 Panel)","url":"https://arxiv.org/pdf/1809.08062"},{"title":"www2.math.uu.se","url":"https://www2.math.uu.se/~watuc425/main/papers/ECM04Tucker.pdf"},{"title":"Real-number Computability from the Perspective of Computer Assisted Proofs in Analysis","url":"https://arxiv.org/pdf/1711.04184"},{"title":"Back to Search","url":"https://searchworks.jioinstitute.edu.in/articles/asx__142978436"},{"title":"the basics.jl","url":"https://www.math.brown.edu/bpausade/Minicourses/the-basics.jl.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2605.07500"}]

The search did not turn up the tippe top paper you're looking for. None of the results mention tippe tops, contact loss, marginal launch, or a shooting problem, and I didn't find any github.io or Zenodo pages.

I shortened the query to keep it focused, so the "OR" operator and the site terms weren't used. The results were general computer-assisted proof and interval arithmetic material:

- **Rigorous numerics background:** Interval arithmetic provides a way to keep track of rounding errors automatically, while providing data types for work in R and C. (ICM 2018 panel, arXiv 1809.08062)
- **Dynamical systems example:** A recent arXiv paper (2605.07500) uses the radii polynomial approach to give a computer-assisted proof of a transverse heteroclinic orbit in the Shimizu–Morioka system. It is a plausible methods reference, but it is not about tippe tops.
- **Survey:** arXiv 1810.00745 is a general survey of computer-assisted proofs in PDEs and ODEs.

To find the tippe top work, I'd suggest searching for "tippe top" with "Zenodo" or "rigorous numerics" alone, or using the author's name if you have it.


````

### TOOL RESULT  2026-12-27T20:26:09

````
Web search results for query: "tippe top high-spin launch loss of contact threshold unique marginal parameter normal force zero viscous friction proof"

Links: [{"title":"# TOWARDS A PROTOTYPE OF A SPHERICAL TIPPE TOP","url":"https://core.ac.uk/download/55755579.pdf"},{"title":"Dynamics of the Tippe Top -- properties of numerical solutions versus the dynamical equations","url":"https://arxiv.org/pdf/1306.5641"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/physics/0507198"},{"title":"Tippe top","url":"https://www.Wikipedia.org/wiki/Tippe_top"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.14520"},{"title":"A NEW ANALYSIS OF THE TIPPE TOP:","url":"https://ar5iv.labs.arxiv.org/html/chao-dyn/9501008"},{"title":"18th Putnam 1958","url":"https://mks.mff.cuni.cz/kalva/putnam/psoln/psol582.html"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/chao-dyn/9501008"},{"title":"emis.univie.ac.at","url":"https://emis.univie.ac.at/journals/HOA/JAM/Volume2012/268537.pdf"},{"title":"A new analysis of the tippe top: Asymptotic states and Liapunov stability","url":"https://arxiv.org/pdf/chao-dyn/9501008"}]

The search didn't turn up a source that proves a loss-of-contact threshold for the tippe top, or one that identifies a unique marginal parameter where the normal force vanishes under viscous friction. The results cover the surrounding theory, though.

- **Threshold for inversion:** Several papers describe a critical initial spin. One review says the top's inversion occurs only above a certain spin level Experimentally, it is known that such a transition occurs only if the initial spin exceeds a certain critical threshold.
- **Three regimes:** The same paper lists the possible outcomes: no inversion at any spin, inversion when the Jellett invariant (proportional to initial spin) is large enough, or partial inversion where the top rises but settles at an intermediate state Three main different regimes are distinguished.
- **Viscous versus Coulomb friction:** One numerical study finds the Coulomb term contributes to inversion, but less than the viscous term It is shown there by numerical simulations that the Coulomb term contributes to the tippe top inversion. The usual model uses viscous friction opposing the contact point's motion a normal reaction force and a frictional force of viscous type opposing the motion of the contact point in the supporting plane.
- **Uniqueness of the asymptotic state:** The same source notes that Either the asymptotic state is unique or the system is bistable.
- **Normal force in the equations:** One arXiv paper derives the normal force from the second time derivative of the contact constraint, which is the kind of condition that would bear on a zero-normal-force threshold The value of the normal force $g_n$ in the dynamical equations is determined by the second derivative.
- **Rigorous analysis:** Ebenfeld and Scheck present a rigorous analysis of the symmetric tippe top's asymptotic states and Lyapunov stability, which is the closest match to a formal proof in these results In this work we present a rigorous and complete analysis of the (symmetric) tippe top.

For a specific proof of the loss-of-contact threshold, the Ebenfeld–Scheck paper (arXiv chao-dyn/9501008) and the Ebenfeld–Scheck–related Lyapunov analysis are the most promising starting points. A search on Euler's disk or "rolling top contact loss" may also help, since the related literature on loss of contact is sparse here.


````

### TOOL RESULT  2026-12-27T20:26:09

````
Web search results for query: "doctoral thesis tippe top normal force vanishes contact loss jumping spinning top rapid rise threshold spin"

Links: [{"title":"# TOWARDS A PROTOTYPE OF A SPHERICAL TIPPE TOP","url":"https://core.ac.uk/download/55755579.pdf"},{"title":"Dynamics of the Tippe Top -- properties of numerical solutions versus the dynamical equations","url":"https://arxiv.org/pdf/1306.5641"},{"title":"A new analysis of the tippe top: Asymptotic states and Liapunov stability","url":"https://arxiv.org/pdf/chao-dyn/9501008"},{"title":"yorku.ca","url":"https://www.yorku.ca/marko/ComPhys/TippyTop/TippyTop.html"},{"title":"ar5iv.arxiv.org","url":"https://ar5iv.arxiv.org/html/1204.1123"},{"title":"Tippe top","url":"https://www.Wikipedia.org/wiki/Tippe_top"},{"title":"emis.univie.ac.at","url":"https://emis.univie.ac.at/journals/HOA/JAM/Volume2012/268537.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2002.06335"},{"title":"The Tippe Top Dynamics: The Comparison of Friction Models","url":"https://arxiv.org/pdf/1210.7538"},{"title":"Dynamics of the Tippe Top via Routhian Reduction","url":"https://arxiv.org/pdf/0704.1221"}]

I didn't find a doctoral thesis that matches this query. The results are journal articles, preprints, and an encyclopedia entry, and they cover the normal-force question only partly.

- **Normal force and inversion:** One arXiv paper states that inversion follows from the LaSalle theorem applied to solutions where the normal force stays positive. Inversion of TT for $\lambda > \max\{\lambda_{\text{thres}}, \lambda_{\text{up}}\}$ is a consequence of the LaSalle theorem applied to each solution having positive value $g_n(t) > 0$ of the normal force. This is the closest match to the "normal force vanishes" idea in your query, though it is a stability argument rather than a contact-loss analysis.
- **Contact constraint:** Another paper derives the normal force from the second time derivative of the contact constraint, which is the second derivative $\frac{d^2}{dt^2}(\mathbf{s} + \mathbf{a}) \cdot \hat{z} = 0$ of the contact constraint. A separate paper describes the ball's motion as uniquely defined from the condition that the ball move without loss of contact with the plane.
- **Jumps and spin thresholds:** A Routhian-reduction paper notes that their model allows for jumps of the tippe top on the horizontal surface, and it refers to an elasticity-based analysis. On spin thresholds, a spherical tippe top paper reports three regimes: no tippe top phenomenon occurs no matter what the initial spin is, tippe top dynamics may occur if the Jellett invariant (which is proportional to the initial spin) is sufficiently large, or incomplete tippe top behaviour occurs.
- **Background:** Wikipedia describes the basic behavior: its stem slowly tilts downwards more and more until it suddenly lifts the body of the spinning top off the ground.

To find the thesis itself, a search on university repositories or on the names of the main researchers in this area (such as Ebenfeld and Scheck, or Sidorenko and Skorokhod) may help.


````

### TOOL RESULT  2026-12-27T20:26:09

````
Web search results for query: "computer-assisted proof uniqueness of shooting parameter validated numerics cone condition nonautonomous planar ODE unbounded domain unique separating solution"

Links: [{"title":"yale.edu","url":"https://gauss.math.yale.edu/~ws442/2101.08356.pdf"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10593107"},{"title":"Formalizing Leray-Hopf Nonuniqueness for the Unforced Navier-Stokes Equations","url":"https://arxiv.org/pdf/2612.04720"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2503.04701"},{"title":"Non-uniqueness for the Complex Ginzburg-Landau Equation","url":"https://arxiv.org/pdf/2609.08985"},{"title":"arxiv.org","url":"https://export.arxiv.org/pdf/2503.04701"},{"title":"Connecting orbits for a singular nonautonomous real Ginzburg-Landau type equation","url":"https://ar5iv.labs.arxiv.org/html/1504.01253"},{"title":"Uniqueness of excited states to Δu+uu3=0Δ𝑢𝑢superscript𝑢30-\\Delta u+u-u^{3}=0 in three dimensions","url":"https://ar5iv.labs.arxiv.org/html/2101.08356"},{"title":"A Computer-Assisted Uniqueness Proof for a Semilinear Elliptic Boundary Value Problem","url":"https://arxiv.org/pdf/1210.5893"},{"title":"Connecting orbits for a singular nonautonomous real Ginzburg-Landau type equation","url":"https://ar5iv.arxiv.org/html/1504.01253"}]

The search didn't turn up a paper matching the full combination of terms (planar, unbounded domain, unique separating solution). The closest matches are below.

- **Cohen, Li, Schlag (arXiv 2101.08356)** is the nearest match. It gives a computer-assisted proof of uniqueness for excited states of a radial ODE with a cubic nonlinearity, using rigorous numerics on the solution and its variation, with code publicly available. The result is proved via rigorous numerical analysis of the energy and variation of the solutions. The ODE is posed on an unbounded interval, which is the closest analogue to your setting, though it is not planar in the sense you describe.

- **Wilczak and Zgliczyński (arXiv 1504.01253)** apply cone conditions to nonautonomous ODEs. Their keywords include computer-assisted proof and rigorous numerics. They adopt the method of cone conditions based on quadratic forms to the case of nonautonomous systems. This addresses the cone-condition part of your query and the nonautonomous setting, but the paper is about connecting orbits and existence, not uniqueness.

- **Complex Ginzburg-Landau non-uniqueness (arXiv 2609.08985)** uses a shooting method with a computer-assisted matching condition. It is based on rigorous numerics, in which every source of error, including rounding and discretization, is accounted for, in our case by means of interval arithmetic. This is relevant to the shooting and validated-numerics part of your query, though the setting is a PDE-derived problem rather than a planar ODE.

- **Computer-assisted uniqueness for a semilinear elliptic problem (arXiv 1210.5893)** is a related uniqueness result that uses fixed-point techniques on a branch of approximate solutions. It is PDE-based, so it is less directly relevant.

For a closer match, I'd suggest searching for the Cohen–Li–Schlag follow-up work or for papers that cite it, and for "rigorous shooting" or "cone condition uniqueness" in the phase-plane literature.


````

## ASSISTANT  2026-12-27T20:26:12

Nothing public decides the question. Two results are close on method, and one 2026 preprint keeps appearing in the searches, so I'm opening those before writing up.

### TOOL CALL Bash  2026-12-27T20:26:15

````
command:
cd /WORK/PC-9010695; P=/TOOLS/read_paper.py
for i in 2603.14520 2101.08356 1504.01253; do (timeout 60 python3 -I $P $i > runs/p_$i.txt 2>&1) & done; wait
for i in 2603.14520 2101.08356 1504.01253; do echo "== $i"; head -c 1700 runs/p_$i.txt; echo; done
timeout 50 python3 -I $P 2603.14520 --grep contact 2>&1 | cut -c1-220 | head -14
timeout 50 python3 -I $P 0911.4643 --lines 419-452 2>&1 | cut -c1-400
timeout 50 python3 -I $P 1306.5641 --grep "negative" 2>&1 | cut -c1-400 | head

description:
Open closest method papers through the local cache
````

### TOOL RESULT  2026-12-27T20:26:17

````
[1]   Done                    ( timeout 60 python3 -I $P $i > runs/p_$i.txt 2>&1 )
[2]-  Done                    ( timeout 60 python3 -I $P $i > runs/p_$i.txt 2>&1 )
[3]+  Done                    ( timeout 60 python3 -I $P $i > runs/p_$i.txt 2>&1 )
== 2603.14520
cache file: /PAPERS/2603.14520.txt (580 lines)
# Air Drag Controls the Finite-Time Singularity of Euler's Disk

arXiv:2603.14520 (fetched 2026-12-27)

## Abstract

The motion of a disk spinning to rest after being tipped on its side is a classic example of a finite-time singularity, yet the dominant dissipation mechanism governing this process remains debated. Using stereoscopic high-speed imaging, we study the dynamics of disks with varying mass and radius on different surfaces. We show that the late-time motion near the singularity is governed by viscous air-drag arising from shear in the boundary layer beneath the disk, as evidenced by the mass dependence of the dynamics, measurements in a partial vacuum, and a geometric control using a steel ring. At earlier times, dissipation is dominated by rolling friction, which on glass exhibits an unexpected sublinear scaling with disk mass, suggesting an adhesion-based rolling resistance. These results clarify the dissipation mechanisms underlying the singularity of Euler's disk and have broader implications for rolling-contact systems operating under low loads on smooth surfaces.

Full text source: arxiv html

section headings:
   11: # Air Drag Controls the Finite-Time Singularity of Euler’s Disk
   39: ###### Abstract
  124: ## References
  382: ## I Supplementary Material
  384: ### I.1 Physical Parameters
  519: ### I.2 The Final Moments of Motion and $t_{f}$
  541: ### I.3 Additional $\theta(t_{f}-t)$ and $\Omega(\theta)$ Plots
  549: ### I.4 Mass Dependence of Rolling Friction

== 2101.08356
cache file: /PAPERS/2101.08356.txt (935 lines)
# Uniqueness of excited states to $-\Delta u+u-u^3=0$ in three dimensions

arXiv:2101.08356 (fetched 2026-12-27)

## Abstract

We prove the uniqueness of several excited states to the ODE $\ddot y(t) + \frac{2}{t} \dot y(t) + f(y(t)) = 0$, $y(0) = b$, and $\dot y(0) = 0$ for the model nonlinearity $f(y) = y^3 - y$. The $n$-th excited state is a solution with exactly $n$ zeros and which tends to $0$ as $t \to \infty$. These represent all smooth radial nonzero solutions to the PDE $\Delta u + f(u)= 0$ in $H^1$. We interpret the ODE as a damped oscillator governed by a double-well potential, and the result is proved via rigorous numerical analysis of the energy and variation of the solutions. More specifically, the problem of uniqueness can be formulated entirely in terms of inequalities on the solutions and their variation, and these inequalities can be verified numerically.

Full text source: arxiv html

section headings:
   11: # Uniqueness of excited states to $-\Delta u+u-u^{3}=0$ in three dimensions Thanks:
   34: ###### Abstract.
   38: ## 1. Introduction
   80: ###### Theorem 1 .
   94: ## 2. Overview of approach
   96: ### 2.1. Toy example: finding zeros of a function
  105: ### 2.2. Finding and isolating excited states
  111: ### 2.3. Approximating solutions via interval arithmetic
  129: ## 3. Analytical description of the damped oscillator dynamics
  131: ### 3.1. Basic properties of the ODE
  165: ### 3.2. The equation of variation
  229: ### 3.3. Picard approximation
  246: ###### Lemma 1 .
  268: ###### Proof.
  356: ### 3.4. The equation at infinity
  360: ###### Lemma 
== 1504.01253
cache file: /PAPERS/1504.01253.txt (1819 lines)
# Connecting orbits for a singular nonautonomous real Ginzburg-Landau type equation

arXiv:1504.01253 (fetched 2026-12-27)

## Abstract

We propose a method for computation of stable and unstable sets associated to hyperbolic equilibria of nonautonomous ODEs and for computation of specific type of connecting orbits in nonautonomous singular ODEs. We apply the method to a certain a singular nonau
[... 7845 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T20:29:19

````
command:
cd /WORK/PC-9010695/out; python3 - <<'E'
s=open('src/enclosure_test.py').read()
s=s.replace('''print("trajectory enclosures''','''# ratio of differences at q=17/2 for two pairs inside the window, against the certified interval of verify.py
rK=5.2662; import math; K=5.45663667719; rK=(K+math.sqrt(K*K-4))/2
for d1,d2 in ((-9e-8,8e-8),(1e-8,1.1e-8)):
    (A1,X1),=traj(mp.mpf(rK)+mp.mpf(d1),[8.5]); (A2,X2),=traj(mp.mpf(rK)+mp.mpf(d2),[8.5]); t=(A2-A1)/(X2-X1); cnt+=1
    bad+=not (mp.mpf("-0.487")<t<mp.mpf("-0.442") and X2>X1 and min(A1,A2)>mp.mpf("31.704")); print("ratio at 17/2:",mp.nstr(t,12),"a:",mp.nstr(A1,8),"x:",mp.nstr(X1,8))
print("trajectory enclosures''')
open('src/enclosure_test.py','w').write(s)
E
timeout 115 python3 -B -I src/enclosure_test.py . 3 > runs/enclosure_test.txt 2>&1 &
cat > proof.md <<'E'
# Exactly one marginal launch parameter: full proof

Conventions. $\ell=1/5$, $I=4/25$, $J$ is the rotation of the plane by $+\pi/2$, $[X,W]=(JX)\cdot W$. For $\kappa>2$ put $r=(\kappa+\sqrt{\kappa^2-4})/2>1$, so $\kappa=r+1/r$, and $\kappa$ is an increasing function of $r$. The letters $c,K,K_1,\dots$ denote positive constants that may depend on $\kappa$ but not on the spin.

**Theorem.** There is exactly one marginal $\kappa>2$. It satisfies
$$5.45663667718<\kappa_*<5.45663667720 .$$
For $2<\kappa<\kappa_*$ the normal force reaches zero at a finite shifted time for all large spins. For $\kappa>\kappa_*$ contact persists on every fixed shifted horizon and $U(s)\ge c s^2$ for all large $s$.

What is proved by hand: Sections 1 to 4, Lemmas 9 to 11, Lemmas 14 to 17 and Section 7. What is proved by computer with outward rounded interval arithmetic: Propositions 12 and 13. The program is `verify.py`.

Credit. The reduction to the planar system, the two outcomes, existence of a marginal parameter, and the bounds 2.01 and 64 are in the note attached to the problem (github.com/DelicateNorman/tippe-top-contact, commit 890cd75). Sections 1 to 4 prove again, in our own order, what we use from it. Uniqueness is new here. The bound 2.01 is not used.

## 1. Exact scaled equations

Put $\delta=1/\Omega$, $\tau=\Omega t$ and
$$u=(\sqrt\delta X,\mathsf U),\quad \omega=(W/\sqrt\delta, w/\delta),\quad v=V/\sqrt\delta,\quad \mathsf U=\sqrt{1-\delta|X|^2},\quad d=1-\ell \mathsf U,$$
$$S=V+J(dW+\ell wX),\quad R=\frac{\ell}{I}(dJS-\delta\ell JX),\quad p=\delta N/\ell,\quad E=V-\ell JW .$$

**Lemma 1.** With a prime for $d/d\tau$ the equations of motion are
$$X'=J(wX-\mathsf UW),\quad W'=pR,\quad V'=-\ell pS,\quad w'=-\delta\frac{\ell^2}{I}p[X,S].$$
Put $a=\ell|X|^2$, $x=-X\cdot W$, $q=[X,W]$ and $C=|W|^2$. Then $C=\ell(x^2+q^2)/a$, $\dot h=\ell q$, and
$$a'=2\ell \mathsf Uq,\quad x'=-wq-pX\cdot R,\quad q'=p-5\delta,\quad p=\frac{5\delta+\mathsf UC+wx}{D},\quad D=1-[X,R],\tag{1.1}$$
$$E'=\ell p\left(\tfrac14(1-\mathsf U)S-\tfrac14\delta X\right),\quad R=\tfrac54\left(d(JE-(d+\ell)W-\ell wX)-\delta\ell JX\right).\tag{1.2}$$

*Proof.* For vectors $\alpha=(\alpha_h,\alpha_3)$ and $\beta=(\beta_h,\beta_3)$ the cross product has horizontal part $\alpha_3J\beta_h-\beta_3J\alpha_h$ and vertical part $[\alpha_h,\beta_h]$. Hence $\omega\times u$ has horizontal part $(wJX-\mathsf UJW)/\sqrt\delta$ and vertical part $[W,X]=-q$. Since $d/d\tau=\delta d/dt$, this gives $X'$, and $\mathsf U'=-\delta q$, so $\dot h=-\ell\dot u_z=\ell q$. Next $b=(\ell\sqrt\delta X,-d)$, so $P(\omega\times b)=(\ell wJX+dJW)/\sqrt\delta$ and $v_A=S/\sqrt\delta$. The torque vector $G=\frac1I b\times(z-v_A)$ has horizontal part $\frac1I(dJS/\sqrt\delta-\ell\sqrt\delta JX)$ and vertical part $-\frac{\ell}{I}[X,S]$. Multiply by $N=\ell p/\delta$ to get $W'$, $V'$, $w'$. The identity $|X|^2|W|^2=(X\cdot W)^2+[X,W]^2$ gives $C$. Differentiation gives $a'$ and $x'$. It also gives $q'=[X',W]+[X,W']=\mathsf UC+wx+p[X,R]$. The formula for $N$ becomes $Dp=5\delta+\mathsf UC+wx$, where $\ell(G\times u)_z=[R,X]=-[X,R]$ and $[\omega\times(\omega\times u)]_z=(wW\cdot X-\mathsf U|W|^2)/\delta$. Subtracting gives $q'=p-5\delta$. For $E'$ use $\ell/I=5/4$ and $\ell^2/I=1/4$: $E'=-\ell p(S+JR)$, $JR=\frac54(-dS+\delta\ell X)$ and $1-\frac54d=-\frac14(1-\mathsf U)$. Finally $S=E+J((d+\ell)W+\ell wX)$ and $J^2=-1$ give $R$. $\square$

Claim 1 of the program tests all these identities, starting from the vector definitions in the problem, with exact rational arithmetic and no tolerance.

**Launch data.** At $t=0$ we have $|X|^2=5\kappa$, $W=V=0$, $w=1$. So $a=\kappa$, $x=q=0$, $E=0$.

**Limit system.** For $\delta=0$, $w=1$, $E=0$ we have $\mathsf U=1$, $d=4/5$, $R=-W-\ell X$, $D=1+q$, $-X\cdot R=a-x$. So (1.1) becomes
$$a'=\tfrac25q,\quad x'=p(a-x)-q,\quad q'=p,\quad p=\frac{x+C}{1+q},\quad C=\frac{x^2+q^2}{5a}.\tag{1.3}$$

## 2. The delay near launch

Fix $\kappa>2$. Put $y=(a-\kappa,x,q)$, $Z=|E|+|w-1|$ and $b(\tau)=\delta e^{r\tau}\ge\delta$.

**Local estimates.** There are $\eta_0,\delta_0,K>0$ so that $|y|+Z\le\eta_0$ and $\delta\le\delta_0$ imply $D\ge1/2$ and
$$|p-5\delta-x|\le K(|y|+\delta+Z)^2,\quad |y'-My-\delta f|\le K(|y|+\delta+Z)^2,\quad |E'|+|w'|\le K\delta|p|,\tag{2.1}$$
$$M=\begin{pmatrix}0&0&2/5\\0&\kappa&-1\\0&1&0\end{pmatrix},\qquad f=(0,5\kappa,0)^T .$$
Indeed $|X|^2=5a$ and $|W|^2=C\le K|y|^2$, so $X$, $W$ and $V=E+\ell JW$ are bounded. By (1.2) and $0\le1-\mathsf U\le\delta|X|^2$ we get $R=-W-\ell X+O(\delta+Z)$. So $D=1+q+O(\delta+Z)$ and $-X\cdot R=a-x+O(\delta+Z)$. Then $p=(5\delta+x+(w-1)x+\mathsf UC)/D$ gives the first bound. In particular $p=O(|y|+\delta+Z)$. Insert this in (1.1): $x'=-q+\kappa(5\delta+x)$ up to products of two small quantities, $q'=p-5\delta=x$ up to such products, and $a'=\frac25q+O(\delta|q|)$. The last bound in (2.1) is (1.2) and Lemma 1.

**Linear solution.** The eigenvalues of $M$ are $0,1/r,r$, and they are distinct because $r>1$. So $|e^{Mt}|\le Ke^{rt}$ for $t\ge0$. Let $y_0$ solve $y_0'=My_0+\delta f$, $y_0(0)=0$. Then $|y_0|\le K_1b$ and
$$x_0=5\kappa\delta\frac{e^{r\tau}-e^{\tau/r}}{r-1/r}\ge0 .$$
The function $(5\delta+x_0)/b=5e^{-r\tau}+5\kappa(1-e^{-(r-1/r)\tau})/(r-1/r)$ is continuous and positive on $[0,\infty)$ and has a positive limit. So $5\delta+x_0\ge c b$ for all $\tau\ge0$.

**Lemma 2.** There are $\eta>0$, $K$ and $\delta_1>0$ so that for $\delta<\delta_1$ and as long as $b\le\eta$ the solution exists, $D\ge1/2$, $p>0$, $|y-y_0|\le Kb^2$ and $Z\le K\delta b$.

*Proof.* Let $K_0=2K_1+2$ and choose $\eta$ with $K_0\eta\le\eta_0$. Consider the longest interval from $\tau=0$ on which $b\le\eta$ and $|y|+Z\le K_0b$. It is nontrivial, since the left side is zero at $\tau=0$. On it (2.1) holds and $|p|\le Kb$. Since $\int_0^\tau b\le b(\tau)/r$, we get $Z\le K\delta b$. Variation of constants gives
$$|y-y_0|\le K\int_0^\tau e^{r(\tau-t)}b(t)^2dt=Kb(\tau)^2\int_0^\tau e^{-r(\tau-t)}dt\le\frac Krb(\tau)^2 .$$
So $|y|+Z\le K_1b+K'b^2+K'\delta b$, which is less than $K_0b$ when $\eta$ and $\delta_1$ are small. Hence the interval ends only at $b=\eta$. Also $p\ge5\delta+x_0-K''b^2\ge cb-K''b^2>0$ for small $\eta$. $\square$

**Shifted time.** Let $s=\tau-(\log\Omega)/r$. This is the $s$ of the problem, and $b=e^{rs}$. For fixed $s$ and $\delta\to0$ the linear solution tends to
$$Le^{rs}\left(\tfrac{2}{5r},r,1\right),\qquad L=\frac{5\kappa}{r(2r-\kappa)},$$
because $2r-\kappa=r-1/r$ and because $\delta e^{\tau/r}\to0$. (Integrate $x_0$ once for $q$ and once more for $a$.)

## 3. The limit and its transfer to contact

**Lemma 3.** (a) As $\delta\to0$, the functions $(a,x,q)$ converge, uniformly on compact subsets of $s\le s_0=(\log\eta)/r$, to the unique solution of (1.3) with
$$(a-\kappa,x,q)=Le^{rs}\left(\tfrac{2}{5r},r,1\right)+O(e^{2rs}),\qquad s\to-\infty .\tag{3.1}$$
(b) Let $s_1$ be such that this solution exists on $(-\infty,s_1]$ with $a>0$ and $1+q>0$. Then $(a,x,q,p)_\delta\to(a,x,q,p)$ uniformly on $[s_0,s_1]$, where the exact equations are continued without regard to the sign of $p$.
(c) If $p>0$ on $(-\infty,s_1]$, the regular positive branch persists up to $s_1$ for all large $\Omega$, and $U(s_1)=q(s_1)/5$.
(d) If $p$ has a first zero $s_*$, then for every $s>s_*$ the positive branch does not persist to $s$ for large $\Omega$. So $\kappa$ is not marginal.

*Proof.* (a) By Lemma 2 the functions are bounded with bounded derivatives on compact sets, and $Z\to0$. By the theorem of Arzela and Ascoli every sequence $\delta\to0$ has a subsequence that converges on compact sets. The limit solves (1.3) by (1.1) and (1.2). It satisfies (3.1) by Lemma 2 and the limit of $y_0$. Such a solution has $a\to\kappa$, $q>0$, $x/q\to r$ and $p>0$ near $-\infty$. By Lemma 4 below its orbit is unique as a curve over $q$. The time along the curve is fixed by $ds=dq/p$ and $q e^{-rs}\to L$. So the limit does not depend on the subsequence.

(b) Take a compact tube around the limit curve on $[s_0,s_1]$ in which $a$ and $1+q$ are bounded below. While the exact solution is in the tube and $Z\le Z_0$ with $Z_0$ small, $X,W,V$ are bounded and $D=1+q+O(\delta+Z)$ is bounded below. So $p$ is bounded and $|E'|+|w'|\le K\delta$. Hence $Z\to0$ uniformly, and $(a,x,q)_\delta$ solves (1.3) up to an error $o(1)$. Gronwall's inequality and convergence at $s_0$ keep the solution in the tube up to $s_1$ and give uniform convergence. The formula for $p$ in (1.1) then gives convergence of $p$.

(c) Up to $s_0$ use Lemma 2. On $[s_0,s_1]$ the limit $p$ has a positive minimum, so $p_\delta>0$ and $D>0$ for small $\delta$. Also $\dot h=\ell q_\delta$.

(d) At $s_*$ we have $q>0$ and $x+C=0$. By (4.2) below $C'=2p(x/5-C)=0$ there, so $(1+q)p'=x'+C'=-q<0$. So the continued limit has $p<0$ at times $s_1>s_*$ arbitrarily close to $s_*$. By (b), $p_\delta(s_1)<0$ for small $\delta$, while $D>0$. Hence $N$ vanishes before $s_1$. $\square$

So $\kappa$ is marginal if and only if the solution of (1.3) and (3.1) has $p>0$ for all $s$ and $q(s)/(5\log s)\to1/2$.

## 4. The planar system

As long as $p>0$, $q$ increases and can be used as the independent variable. Then
$$a_q=\frac{2q}{5p},\qquad x_q=a-x-\frac qp,\qquad p=\frac{x+C}{1+q}.\tag{4.1}$$
Direct differentiation of $C$ along (1.3), and of $(1+q)p=x+C$, gives
$$C'=2p\left(\tfrac x5-C\right),\qquad (1+q)p_q=a+\tfrac75x-\frac qp-(2q+3)p .\tag{4.2}$$
With $\Phi(a,x)=q/p$ at fixed $q$ we have
$$\Phi_a=m=\frac{q(x^2+q^2)}{5a^2p^2(1+q)}>0,\qquad \Phi_x=-n,\quad n=\frac{q(1+2x/(5a))}{p^2(1+q)} .\tag{4.3}$$
Claim 1 of the program tests (4.2), (4.3) and (6.3) below exactly at random rational points.

We call *orbit of $r$* the solution of (4.1) with $p>0$ on some $(0,q_1)$ and $a\to\kappa$, $x/q\to r$ as $q\to0$.

**Lemma 4.** For each $r>1$ there is at most one orbit of $r$ near $q=0$.

*Proof.* Write $x=q\mathsf y$ and $p=q\mathsf v$. Then $\mathsf v\to r$, and (4.1) reads $a_q=\frac2{5\mathsf v}$, $q\mathsf y_q=a-q\mathsf y-1/\mathsf v-\mathsf y$. Here $\mathsf v=(\mathsf y+q(\mathsf y^2+1)/(5a))/(1+q)$ is a smooth function of $(a,\mathsf y,q)$ near $(\kappa,r,0)$. Let $\alpha,\beta$ be the differences of $a$ and $\mathsf y$ for two orbits, and let $\lambda=1-1/r^2>0$. Then $|\alpha_q|\le K(|\alpha|+|\beta|)$ and $q\beta_q=-(\lambda+o(1))\beta+O(|\alpha|)$. Let $B(q)=\sup_{(0,q]}|\beta|$, which is finite. Since $\alpha\to0$ at $q=0$, Gronwall's inequality gives $|\alpha|\le KqB(q)$ for small $q$. Since $(q^\lambda\beta)_q=q^{\lambda-1}(o(1)\beta+O(|\alpha|))$ and $q^\lambda\beta\to0$, integration gives $|\beta(q)|\le\frac1\lambda(o(1)+Kq)B(q)$. The right side increases with $q$ if $o(1)$ is replaced by its supremum. So $B(q)\le\frac12B(q)$ for small $q$. Hence $B=0$ and $\alpha=0$. $\square$

**Lemma 5.** On an orbit, as long as $p>0$:
(i) $a>\kappa$, $C\le a/5$, $|x|\le a$ and $p\le\frac{6a}{5(1+q)}$.
(ii) If $x\le0$ then $|x|\le q^2/(4a)$.
(iii) $\frac{d}{dq}a^2\ge\frac23q(1+q)$. So $a(q)^2\ge a(q_1)^2+\frac29(q^3-q_1^3)+\frac13(q^2-q_1^2)$ for $q\ge q_1$, and $a(q)^2\ge4+\frac29q^3+\frac13q^2$.
(iv) If $p$ has no zero, the orbit exists for all $s$ and $q\to\infty$. So if $q$ stays bounded, $p$ has a zero at a finite $s$.

*Proof.* (i) $a$ increases. Near $q=0$ we have $C<a/5$. At a first point with $C=a/5$ we have $x^2+q^2=a^2$, so $x\le a$ and $C'=2p(x-a)/5\le0<\frac{2}{25}q=(a/5)'$. This is impossible at a first contact from below. Then $x^2\le5aC\le a^2$ and $p\le(a+a/5)/(1+q)$. (ii) $p>0$ gives $|x|<C\le\frac15|x|+\frac{q^2}{5a}$, using $x^2\le a|x|$. (iii) $(a^2)_q=\frac{4aq}{5p}$ and (i). Also $\kappa^2>4$. (iv) $a'=\frac25q$, $q'\le\frac65a$ and $|x|\le a$ exclude blow-up in finite $s$, and $a\geq\kappa$. Let $\mathsf K=a+\frac25x\ge\frac35a$. By (4.1) $\mathsf K_q=\frac25(a-x)\le\frac45a\le\frac43\mathsf K$. If $q$ stayed below a finite bound for all $s$, then $a$ would be bounded. But $a'=\frac25q$ is bounded below by a positive constant for large $s$, a contradiction. $\square$

**Lemma 6 (growth).** Suppose that at some $q_0$ an orbit has $p>0$, $x\ge a/2$, and either $a^2>340+\frac29q_0^3+\frac13q_0^2$ or $q_0\ge22$. Then $p>0$ and $x>a/2$ for all $q>q_0$, and $q(s)\ge cs^2$ for large $s$.

*Proof.* We have $a^2>\frac{24}5q(1+q)$ for all $q\ge q_0$ that are reached with $p>0$. In the first case Lemma 5 (iii) gives $a^2>340+\frac29q^3+\frac13q^2$, and this exceeds $\frac{24}5q(1+q)$ for all $q>0$ (claim 5). In the second case $4+\frac29q^3+\frac13q^2>\frac{24}5q(1+q)$ for $q\ge22$ (claim 5). On $x=a/2$ we have $p\ge x/(1+q)=\frac a{2(1+q)}$, so in time $s$
$$(x-a/2)'=\frac{pa}2-\frac65q\ge\frac{a^2}{4(1+q)}-\frac65q>0 .$$
So $x>a/2$ after $q_0$, and $x>0$ keeps $p>0$. Then $a^2\ge\frac29q^3$ gives $q'=p\ge\frac{a}{2(1+q)}\ge c\sqrt q$ for $q\ge1$. So $(\sqrt q)'\ge c/2$. $\square$

**Lemma 7 (three classes).** For each $r>1$ exactly one of these holds.
(Z) $p$ has a zero at finite $s$.
(G) $p$ has no zero and $x\ge a/2$ at some $q\ge22$. Then $U(s)\ge cs^2$ for large $s$.
(M) $p$ has no zero and $x<a/2$ for all $q\ge22$. Then $(\log a)/q\to2/5$ and $U(s)/\log s\to1/2$.
So $\kappa$ is marginal exactly in case (M).

*Proof.* The cases exclude each other and exhaust all possibilities. Case (Z) is not marginal by Lemma 3 (d). In case (G) use Lemma 6, and $U/\log s\to\infty$. Consider case (M) and put $\rho=x/a$, so $\rho<1/2$ for $q\ge22$. By (4.1)
$$\rho_q=1-\rho-\left(1+\tfrac25\rho\right)\frac{q}{ap}.$$
If $\rho\le0$ then $|\rho|\le q^2/(4a^2)\to0$ by Lemma 5. Suppose $\limsup\rho>0$. Then there is $\eta\in(0,1/2)$ with $\rho\ge\eta$ at arbitrarily large $q_1$. Where $\eta\le\rho\le1/2$ we have $p\ge\eta a/(1+q)$, so $\frac q{ap}\le\frac{q(1+q)}{\eta a^2}\le\frac{9(1+q)}{2\eta q^2}\to0$. So for large $q_1$ we have $\rho_q\ge1/4$ as long as $\eta\le\rho\le1/2$. Then $\rho$ increases from $q_1$ on and reaches $1/2$, a contradiction. Hence $\rho\to0$. Now $\mathsf K=a(1+\frac25\rho)$ satisfies $(\log\mathsf K)_q=\frac25\frac{1-\rho}{1+2\rho/5}\to\frac25$, so $(\log a)/q\to2/5$. Since $a'=\frac25q$ and $q$ increases to infinity, there are $c,K>0$ with $cs\le a(s)\le Ksq(s)$ for large $s$. Take logarithms and divide by $q$. Since $(\log q)/q\to0$, we get $(\log s)/q\to2/5$, so $U/\log s=q/(5\log s)\to1/2$. $\square$

**Lemma 8.** Every $\kappa\ge64$ is in class (G).

*Proof.* Let $f(q)=\frac9{10}(1-e^{-q})$ on $0<q\le1$. Then $f+f_q=\frac9{10}$. Since $e^{-1}<3/8$, $f(1)>\frac9{10}\cdot\frac58>\frac12$, and by concavity $f(q)\ge qf(1)>q/2$. As $q\to0$, $x/(aq)\to r/\kappa=1/(1+r^{-2})>\frac9{10}$, so $x>af$ for small $q$. At a first point with $x=af$ we have $p\ge\frac{af}{1+q}\ge\frac{af}2$ and in time $s$
$$(x-af)'=pa(1-f-f_q)-\left(1+\tfrac25f\right)q\ge\tfrac1{10}\cdot\frac{a^2f}2-\tfrac75q\ge\left(\frac{64^2}{40}-\frac75\right)q>0 .$$
This is impossible at a first contact from above. So $x>af>0$ on $(0,1]$, $p>0$ there, and $q=1$ is reached by Lemma 5 (iv). At $q=1$ we have $x>a/2$ and $a^2>64^2>341>340+\frac29+\frac13$. Lemma 6 applies. $\square$

**Lemma 9 (zero trap).** Let $p_0>0,a_0,\mathsf K_0$ be the values of $p$, $a$, $\mathsf K=a+\frac25x$ at $q_0>0$. Let $\Delta>0$, $q_1=q_0+\Delta$ and
$$\mathsf M=\left(\mathsf K_0+\frac{7q_1^2}{20a_0}\right)e^{2\Delta/5},\qquad \gamma=q_0-\mathsf Mp_0 .$$
If $\gamma>0$ and $p_0^2\le2\Delta\gamma/(1+q_1)$, then $p$ has a zero at some $q\le q_1$.

*Proof.* Suppose $p>0$ on $[q_0,q_1]$. By (4.1), $\mathsf K_q=\frac25\mathsf K-\frac{14}{25}x$. By Lemma 5 (ii) this is at most $\frac25\mathsf K+\frac{14}{25}\frac{q_1^2}{4a_0}=\frac25(\mathsf K+\frac{7q_1^2}{20a_0})$. So $\mathsf K\le\mathsf M$ on $[q_0,q_1]$. Since $C\ge0$, $x\le(1+q)p$. So (4.2) gives
$$(1+q)pp_q=(\mathsf K+x)p-q-(2q+3)p^2\le\mathsf Kp-q-(q+2)p^2\le\mathsf Mp-q_0 .$$
While $p\le p_0$ the right side is at most $-\gamma<0$, so $p$ decreases and stays below $p_0$. Hence $(p^2)_q\le-2\gamma/(1+q_1)$ and $p(q_1)^2\le p_0^2-2\Delta\gamma/(1+q_1)\le0$, a contradiction. $\square$

## 5. Validated integration

**Lemma 10 (start at $q=0$).** Let $N\ge2$. The recursion obtained by inserting $a=\sum a_kq^k$, $\mathsf y=\sum y_kq^k$ with $a_0=\kappa$, $y_0=r$ in $a_q=\frac2{5\mathsf v}$, $(q\mathsf y)_q=a-q\mathsf y-1/\mathsf v$ determines all $a_k,y_k$. In it $y_k$ has the factor $k+1-r^{-2}>0$. Let $A=\sum_{k\le N}a_kq^k$, $Y=\sum_{k<N}y_kq^k$, $\mathsf V=\mathsf v(A,Y,q)$,
$$d_a=A_q-\frac2{5\mathsf V},\qquad d_y=(qY)_q-A+qY+\frac1{\mathsf V}.$$
Let $q_0>0$ and let $\beta_a,\beta_y$ be numbers with $|d_a|\le\beta_a(q/q_0)^N$ and $|d_y|\le\beta_y(q/q_0)^N$ on $(0,q_0]$. Let $\varepsilon>0$, $\varepsilon_a=q_0\varepsilon$, and let $\nu=q n$ and $m$ be as in (4.3). Suppose that for all $q\in(0,q_0]$ and all $|a-A|\le\varepsilon_a$, $|\mathsf y-Y|\le\varepsilon$ we have $a>0$, $\mathsf v>0$ and
$$(N+1+q-\nu)\varepsilon>|1-m|\varepsilon_a+\beta_y,\qquad \frac{N+1}{q_0}\varepsilon_a>\tfrac25(m\varepsilon_a+\nu\varepsilon)+\beta_a .\tag{5.1}$$
Then the orbit of $r$ exists on $(0,q_0]$ and satisfies $|a-A|\le\varepsilon_a(q/q_0)^{N+1}$ and $|\mathsf y-Y|\le\varepsilon(q/q_0)^N$ there.

*Proof.* The coefficient of $y_k$ in order $k$ is $k+1$ from $(q\mathsf y)_q$, minus $r^{-2}$ from $1/\mathsf v$. So the recursion is solvable. Let $\alpha=a-A$, $\beta=\mathsf y-Y$. By the mean value theorem on the convex set of admitted $(a,\mathsf y)$, with averaged values of $m,\nu$,
$$\alpha_q=\tfrac25(m\alpha-\nu\beta)-d_a,\qquad q\beta_q=-(1+q-\nu)\beta+(1-m)\alpha-d_y .$$
Start at $q=\theta\in(0,q_0)$ with $\alpha=\beta=0$. Let $\sigma=q/q_0\leq1$. At a first point where $\beta=\pm\varepsilon\sigma^N$ while $|\alpha|\le\varepsilon_a\sigma^{N+1}$, the first inequality in (5.1) gives $\pm q\beta_q<N\varepsilon\sigma^N=q(\varepsilon\sigma^N)_q$. At a first point where $\alpha=\pm\varepsilon_a\sigma^{N+1}$ while $|\beta|\le\varepsilon\sigma^N$, the second gives $\pm\alpha_q<\frac{N+1}{q_0}\varepsilon_a\sigma^N=(\varepsilon_a\sigma^{N+1})_q$. So the solution cannot leave the region on $[\theta,q_0]$. Let $\theta\to0$. By compactness a subsequence converges on compact subsets of $(0,q_0]$ to a solution in the region. It has $a\to\kappa$ and $\mathsf y\to r$, so it is the orbit of $r$ by Lemma 4. $\square$

The bounds $\beta_a,\beta_y$ come from polynomials. With $\mathrm{Den}=YA+\frac q5(Y^2+1)$ we have $1/\mathsf V=A(1+q)/\mathrm{Den}$. So $d_a\mathrm{Den}$ and $d_y\mathrm{Den}$ are polynomials in $q$. Their coefficients of order below $N$ vanish by the recursion. The program bounds $\sum_{k\ge N}|c_k|q_0^k$ above and $\mathrm{Den}$ below on $[0,q_0]$, for all $r$ in the box at once. The recursion and (5.1) make sense at $r=1$ too, so the first box may be closed at $r=1$. We use the result only for $r>1$.

*Continuity.* Let (5.1) hold on a closed interval of $r$ with one $q_0$ and with a common bound for $\varepsilon$. Let $r_j\to r>1$ in it. The orbits of $r_j$ lie in uniformly bounded regions on $(0,q_0]$, so a subsequence converges to an orbit of $r$ (the bounds keep $a\to\kappa$ and $\mathsf y\to r$). By Lemma 4 the full sequence converges. So $(a,x)$ at $q_0$ depends continuously on $r$, and so does $(a,x)$ at any later $q$ that is reached with $p>0$.

**Lemma 11 (one step).** Let a set of states at $q$ be contained in $\{c+J\varrho+Qe\}$ with a point $c$, $|\varrho|\le\mathrm{rad}$, $e$ in a box that contains $0$, and let $H$ be its interval hull. Suppose a box $W\supset H$ satisfies $p>0$ on $W\times[q,q+h]$ and $H+[0,h]F(W,[q,q+h])\subset\operatorname{int}W$, where $F$ is the right side of (4.1). Then all solutions from $H$ exist on $[q,q+h]$ and stay in $W$ with $p>0$. Let $\varphi$ be the flow map of the step. If $\varphi(c)\in[\varphi]$ and $D\varphi(z)\in[M]$ for all $z\in H$, then
$$\varphi(z)\in c^++J^+\varrho+Q^+e^+,\qquad e^+\supset(Q^+)^{-1}\left([\varphi]-c^++([M]J-J^+)\varrho+[M]Qe\right)$$
for every choice of $c^+$, $J^+$ and invertible $Q^+$.

*Proof.* The first part is the usual first exit argument. For the second use $\varphi(z)=\varphi(c)+\bar M(z-c)$ with $\bar M\in[M]$ by the mean value theorem, applied to each component on the convex box $H$, which contains $c$. $\square$

The program encloses $\varphi(c)$ and $D\varphi$ by Taylor polynomials of order $N$ in the step, with the coefficient of order $N+1$ evaluated on $W\times[q,q+h]$. For $D\varphi$ this coefficient is a matrix that multiplies the fundamental matrix at an intermediate point. With $L$ an upper bound of the row sum norm of $DF$ on $W$ and $t=hL<1$, that matrix differs from the identity by at most $e^t-1\le t/(1-t)$ in each entry. The derivative $DF$ has the rows $\frac25(m,-n)$ and $(1-m,n-1)$. $Q^+$ is a rotation, and its inverse is divided by an enclosure of its determinant.

**Rounding.** Every operation is rounded outward with one step of `nextafter`. IEEE operations are correctly rounded, so this is safe. A sum of $k$ products is computed in floating point and widened by $(2k+4)2^{-52}$ times the sum of absolute values plus $10^{-300}$. The true error is at most $(k+1)2^{-53}$ times that sum, up to terms of second order and underflow. The constants $1/5$, $2/5$, $2/9$, $7/20$ are intervals. The values of $q$ are multiples of $2^{-20}$, so $q+h$ is exact. The bound for $e^t$, $0\le t\le1$, is the Taylor polynomial of degree 14 plus $3\cdot10^{-12}$, and the remainder is at most $e/15!<2.1\cdot10^{-12}$.

**Proposition 12 (computer assisted, claims 2 and 3).** There are floating-point numbers $\hat r_1<\hat r_2$ with $\hat r_1+1/\hat r_1>5.45663658$ and $\hat r_2+1/\hat r_2<5.45663678$ so that every $r\in(1,\hat r_1]$ is in class (Z) and every $r\in[\hat r_2,63.99]$ is in class (G). Together with Lemma 8, all $\kappa\geq\hat r_2+1/\hat r_2$ are in class (G).

*Proof.* The file `certificate_boxes.txt` lists 412 closed intervals of $r$ that cover $[1,\hat r_1]$ and 101 that cover $[\hat r_2,63.99]$. The program checks in exact arithmetic that neighbours share their end points and that $63.99+1/63.99>64$. For each interval it checks (5.1) at $q_0=1/16$ and then applies Lemma 11 step by step. It stops when the whole enclosure satisfies the hypotheses of Lemma 9 (label Z) or of the first case of Lemma 6 (label G). In the second case $x>a/2$ for all larger $q$, so the orbit is in class (G). $\square$

## 6. The window

Let $I_w=[w_1,w_2]$ be the interval of $r$ used in claim 4. It contains $\hat r_1$ and $\hat r_2$, and $w_2-w_1<2.1\cdot10^{-7}$. Let $Q=17/2$.

**Proposition 13 (computer assisted, claim 4).** For every $r\in I_w$ the orbit has $p>0$ on $(0,Q]$ and $a(Q)>31.7$. For $r_1<r_2$ in $I_w$ let $\xi=x_2-x_1$ and $\zeta=a_2-a_1$ at equal $q$. Then at $q=Q$
$$\xi>0,\qquad -0.49<\zeta/\xi<-0.44 .$$

*Proof.* The enclosure of $(a,x)$ for all $r\in I_w$ comes from Lemmas 10 and 11. At each $q$ the segment between the two states lies in the convex enclosure, where $p>0$. By the mean value theorem $\Phi(a_2,x_2)-\Phi(a_1,x_1)=\bar m\zeta-\bar n\xi$, where $\bar m,\bar n$ are averages of (4.3) over the segment. They lie in the interval enclosures of $m$ and $n$. So
$$\zeta_q=\tfrac25(\bar m\zeta-\bar n\xi),\qquad \xi_q=(1-\bar m)\zeta+(\bar n-1)\xi .\tag{6.1}$$
This is a linear system with continuous coefficients, and $\zeta\to\kappa_2-\kappa_1>0$ as $q\to0$. So $(\zeta,\xi)\ne(0,0)$ for $0<q\le Q$. While $\zeta\ne0$ the ratio $\tau=\xi/\zeta$ satisfies
$$\tau_q=(1-\bar m)+(\bar n-1-\tfrac25\bar m)\tau+\tfrac25\bar n\tau^2 .$$
On $(0,q_0]$ with $q_0=1/16$ write $\tau=q\eta$ and $\bar\nu=q\bar n$. Then
$$q\eta_q=(1-\bar m)-\eta\left(1+q+\tfrac25\bar mq-\bar\nu\right)+\tfrac25\bar\nu q\eta^2 .$$
As $q\to0$, $\eta\to\frac{r_2-r_1}{\kappa_2-\kappa_1}=\frac1{1-1/(r_1r_2)}$, and this lies in $(0.9,1.1)$. The right side is positive for $\eta=0.9$ and negative for $\eta=1.1$, for all $q\in(0,q_0]$ and all coefficients in their enclosures. So $0.9<\eta<1.1$ on $(0,q_0]$. In particular $\zeta>0$ and $\xi>0$ there. From $q_0$ on the program encloses $\tau$ step by step. When $\tau>1$ is certified it passes to $\sigma=\zeta/\xi=1/\tau$, which satisfies
$$\sigma_q=-\tfrac25\bar n-(1-\bar m)\sigma^2+(1+\tfrac25\bar m-\bar n)\sigma .$$
As long as $\sigma$ stays bounded, $\xi$ does not vanish, because $(\zeta,\xi)\ne(0,0)$. So $\xi>0$ up to $Q$. In both charts one step is done as follows. For an upper bound start at the upper end $u$ and let $g$ be the supremum of the right side over the enclosures of the coefficients. If $[0,h]g(R)$ lies inside $(-\rho,\rho)$ for $R=[u-\rho,u+\rho]$, then the solution of $z_q=g(z)$, $z=u$ stays in $R$ and ends below $u+h\sup g(R)$. By the comparison theorem for scalar equations it bounds the ratio. The lower bound is symmetric. $\square$

The program finds, rounded outward, $a(Q)\in[31.704,31.735]$, $x(Q)\in[2.180,2.243]$ and $\zeta/\xi\in[-0.487,-0.442]$.

In the next three lemmas $r\in I_w$ is in class (M). So $p>0$ for all $q$, and $a(q)^2\ge\mathcal S(q)$ for $q\ge Q$, where
$$\mathcal S(q)=31.7^2+\tfrac29(q^3-Q^3)+\tfrac13(q^2-Q^2).$$

**Lemma 14.** $x>0$ for all $q\ge Q$.

*Proof.* Claim 5 checks $\mathcal S(q)>\frac{25}4q^2$ for $q\ge Q$, so $q<\frac25a$. Suppose $x\le0$ at some $q\ge Q$. By Lemma 5 (ii), $|x|\le\frac{q^2}{4a}<\frac q{10}$. So $(1+q)p\le C\le\frac{1.01q^2}{5a}$ and $\frac qp\ge\frac{5a(1+q)}{1.01q}>4.95a$. Hence $x_q=a+|x|-\frac qp<a+0.04a-4.95a<-3a$. So once $x\le0$, $x$ stays negative and $x_q<-3a\le-95$. Then $|x|\ge95(q-q_1)$, where $q_1$ is the first such point, against $|x|<q/10$ for large $q$. $\square$

**Lemma 15.** $p\le1/2$ for all $q\ge Q$.

*Proof.* Let $q\ge Q$ be a point with $p=1/2$. By (4.2), $(1+q)p_q=g$ with $g=a+\frac75x-3q-\frac32$. Here $x=\frac{1+q}2-C$ and $0<x\le\frac{1+q}2$ by Lemma 14, so $C\le\frac{(1+q)^2/4+q^2}{5a}$ and
$$ag\ge a^2-(2.3q+0.8)a-(0.35q^2+0.14q+0.07).$$
Let $\Lambda=2.46q+0.9$. Claim 5 checks $\mathcal S(q)>\Lambda^2$ for $q\ge Q$, so $a>\Lambda$. The right side increases in $a$ for $a\ge\Lambda$, because $2\Lambda>2.3q+0.8$. At $a=\Lambda$ it is a polynomial in $q$ with positive coefficients (claim 5). So $g>0$. Hence $p$ can pass the value $1/2$ only upwards. If $p>1/2$ at some $q_2\ge Q$, then $p>1/2$ for all $q\ge q_2$. Then $a_q=\frac{2q}{5p}<\frac45q$ and $a$ grows at most quadratically. This contradicts $(\log a)/q\to2/5$ from Lemma 7. $\square$

**Lemma 16.** At fixed $q$ the set $\{a>0,x>0,p\le1/2\}$ is convex. On it, for $q\ge Q$, $n\ge\frac{4q}{1+q}\ge\frac{68}{19}>\frac{10}3$ and $m>0$.

*Proof.* $(1+q)p=x+\frac{x^2}{5a}+\frac{q^2}{5a}$ is a convex function of $(a,x)$ for $a>0$. The bound on $n$ is (4.3) with $x>0$, $p\le1/2$. $\square$

**Lemma 17.** At most one $r\in I_w$ is in class (M).

*Proof.* Let $r_1<r_2$ in $I_w$ both be in class (M), and let $\zeta,\xi$ be as in Proposition 13. By Lemmas 14 to 16 the segment between the two states lies in the convex set of Lemma 16 for all $q\ge Q$. So (6.1) holds with $\bar n\ge\frac{68}{19}$ and $\bar m>0$. Put $\mathcal D=\xi+\zeta$. At $q=Q$ we have $\zeta<0$ and $\mathcal D=\xi(1+\zeta/\xi)>0$. By (6.1)
$$\zeta_q=\tfrac25(\bar m\zeta-\bar n\xi),\qquad \mathcal D_q=\left(\tfrac35\bar n-1\right)\mathcal D+\zeta\left(2-\tfrac35(\bar m+\bar n)\right).\tag{6.3}$$
As long as $\zeta<0$ and $\mathcal D>0$ we have $\xi=\mathcal D-\zeta>0$, so $\zeta_q<0$. Also $\bar m+\bar n>\frac{10}3$ makes the last term in (6.3) positive, so $\mathcal D_q\ge(\frac35\cdot\frac{68}{19}-1)\mathcal D\ge1.1\mathcal D$. So both signs persist for all $q\ge Q$, and $\xi>\mathcal D\ge\mathcal D(Q)e^{1.1(q-Q)}$. But $0<x_i\le(1+q)p\le\frac{1+q}2$ for both orbits, so $\xi<\frac{1+q}2$. This is a contradiction for large $q$. $\square$

The idea of excluding two bounded solutions by a function of their difference that must grow is known in general form (arXiv 0911.4643, Theorem 2). The estimates for this system are new.

## 7. Proof of the theorem

*At most one.* By Proposition 12 and Lemma 8, class (M) can occur only for $r\in(\hat r_1,\hat r_2)\subset I_w$. By Lemma 17 it occurs there at most once.

*Openness.* Let $r_0\in(1,63.99)$. The hypotheses of Lemma 10 are verified on every interval of the list and on $I_w$, so the continuity statement of Section 5 applies near $r_0$ (use it on each side if $r_0$ is a common end point). Let $r_0$ be in class (Z), with the zero at $q_*$. As $q\uparrow q_*$ we have $p\to0$ while $a$, $x$ and $q$ stay bounded and $q_*>0$. So the hypotheses of Lemma 9 with $\Delta=1$ hold with strict inequalities at some $q<q_*$. By continuity they hold for nearby $r$. So (Z) is open. Let $r_0$ be in class (G). By Lemma 6 there is $q>22$ with $x>a/2$, and $p>0$ on $(0,q]$. By continuity the same holds for nearby $r$, and Lemma 6 applies to them. So (G) is open.

*At least one.* $\hat r_1$ is in (Z) and $\hat r_2$ is in (G). The interval $[\hat r_1,\hat r_2]$ is connected, and (Z) and (G) are disjoint and relatively open in it. So they do not cover it. This gives a point of class (M). By Lemma 7 it is a marginal parameter, and by the first part it is the only one. Call it $\kappa_*$, with $r_*$.

*Order.* $(1,r_*)$ is connected and is covered by the disjoint open sets (Z) and (G). It contains $\hat r_1\in$ (Z). So all of it is in (Z). In the same way $(r_*,63.99)$ is in (G), and Lemma 8 covers the rest.

*Value.* Claim 6 certifies, by the method of Proposition 12, that $\kappa=5.45663667718$ is in (Z) and $\kappa=5.45663667720$ is in (G). By the order, $\kappa_*$ lies strictly between them. The physical statements follow from Lemma 3 and Lemma 7. $\square$

## 8. Scope

The result is for the constants of the problem: offset $1/5$, inertia $4/25$, unit friction coefficient, viscous law, the given launch, and the limit of large spin at fixed shifted time. Nothing is claimed for other constants, for finite spin with explicit error bounds, for shifted times that grow with the spin, or for the motion after loss of contact. The sharp law $U\sim(2/125)s^2$ above the threshold is proved in the note attached to the problem and is not used here.
E
wait; cat runs/enclosure_test.txt; grep -n ";" proof.md | head

description:
Write the proof and test the window ratio at 50 digits
````

### TOOL RESULT  2026-12-27T20:29:32

````
[1]+  Done                    timeout 115 python3 -B -I src/enclosure_test.py . 3 > runs/enclosure_test.txt 2>&1
operations: 6401 tests, 0 failures
ratio at 17/2: -0.463340539717 a: 31.731981 x: 2.1841956
ratio at 17/2: -0.463483056884 a: 31.718005 x: 2.2143787
trajectory enclosures: 108 tests, 0 failures
````

### TOOL CALL Bash  2026-12-27T20:30:18

````
command:
cd /WORK/PC-9010695/out; python3 - <<'E'
s=open('proof.md').read()
s=s.replace("(6.3)","(6.2)").replace(r"\tag{6.3}",r"\tag{6.2}")
s=s.replace("for all $q>0$ (claim 5). In the second","for all $q\\ge1/1000$ (claim 5), and clearly also for smaller $q$, where $\\frac{24}5q(1+q)<1$. In the second")
assert "1/1000" in s and "6.3" not in s.replace("63.99","")
open('proof.md','w').write(s)
import json
open('README.md','w').write('''# Exactly one marginal launch parameter for the high-spin tippe top

**Answer: yes.** For the launch problem as stated there is exactly one marginal kappa > 2. It satisfies

5.45663667718 < kappa* < 5.45663667720.

For 2 < kappa < kappa* the normal force reaches zero at a finite shifted time for all large spins. For kappa > kappa* contact persists on every fixed shifted horizon and the limiting velocity U(s) grows at least like a constant times s^2.

The proof is computer assisted. The full argument is in `proof.md`. The interval computation is in `verify.py`.

## Claims

1. The vector equations reduce, in the high-spin limit at fixed shifted time, to a planar system for (a, x) over q, and kappa is marginal exactly when that orbit has p > 0 forever and x < a/2 for all q >= 22. (Proved in `proof.md`, Sections 1 to 4. The program tests the algebraic identities exactly at random rational states, not the limit.)
2. Every kappa in (2, 5.45663658] loses contact. (412 parameter boxes, interval arithmetic, with Lemmas 9 to 11.)
3. Every kappa >= 5.45663678 gives sustained growth. (101 parameter boxes up to 64, then Lemma 8.)
4. For any two parameters r1 < r2 in a window that covers the gap, the differences at q = 17/2 satisfy x2 > x1 and -0.49 < (a2-a1)/(x2-x1) < -0.44, and a > 31.7. (Interval arithmetic, Proposition 13.)
5. From q = 17/2 on, two marginal orbits in the window would separate exponentially, although both have 0 < x <= (1+q)/2. So the window contains at most one marginal parameter. (Lemmas 14 to 17. The program checks the polynomial inequalities used there and in Lemma 6 exactly.)
6. kappa = 5.45663667718 loses contact and kappa = 5.45663667720 grows. With claims 2 to 5 and connectedness this gives the theorem. (Interval arithmetic and Section 7.)

## Reproduce

`python3 -I verify.py` from this folder. It needs numpy, runs about one minute on one core, prints one line per claim and the negative controls, and exits 0 only if all pass. The output is stored in `check_output.txt`.

Other files:
- `certificate_boxes.txt`: the parameter boxes (hexadecimal end points of r, label). The checker integrates each box again with outward rounding. It does not search.
- `src/search.py`: the bisection that produced the boxes.
- `src/crosscheck.py`: independent floating-point tests. 400 random kappa agree with the threshold, and the full vector equations at spins 1e6 and 1e8 agree with the planar system at five kappa.
- `src/enclosure_test.py`: tests of the interval routines and enclosures against 50-digit arithmetic, with no failure.
- `runs/`: outputs of these programs.

## Closest earlier result

The note attached to the problem (github.com/DelicateNorman/tippe-top-contact, commit 890cd75) proves the reduction, the three possible outcomes, and that the marginal set is nonempty and compact inside (2.01, 64). It says that this proves existence but not uniqueness. New here: uniqueness, the value to about 2e-11, and the resulting sharp order of the two outcomes for all kappa.

For the method, arXiv 0911.4643 (Theorem 2) has a general uniqueness principle based on a growing function of two solutions, and arXiv 2101.08356 proves uniqueness of excited states of another equation by rigorous numerics on solutions and their variation. Neither treats this system.

## What stays open

Nothing in the stated question. Not covered: other offsets, inertias or friction laws, explicit error bounds at finite spin, and the motion after loss of contact. The uniqueness proof uses a computer. A proof without one is not given.
''')
S=open('sources.md').read().rstrip()+'''
- W. Cohen, Z. Li and W. Schlag, Uniqueness of excited states, https://arxiv.org/abs/2101.08356 . Abstract and headings. Closest method: uniqueness from rigorous numerics on solutions and their variation, for another equation.
- arXiv 1504.01253, https://arxiv.org/abs/1504.01253 . Abstract and headings. Cone conditions for nonautonomous equations, not used in the proof.
- arXiv 2603.14520, https://arxiv.org/abs/2603.14520 . Abstract and the lines on loss of contact. Experiments on Euler's disk, not this question.
'''
open('sources.md','w').write(S)
open('log.md','a').write('''- 2026-12-27 20:11 UTC. Work session started. Public issue search: no issue on this problem. The interval route was chosen, with q as the independent variable and r as the parameter (kappa = r + 1/r).
- 2026-12-27 20:20 UTC. Validated integrator written and tested. The box search closed on both sides of a window of half width about 1e-7 in r. No box had to be left open.
- 2026-12-27 20:22 UTC. First run of the checker: claim 5 failed. The constant 333 in the growth lemma was only 0.1 above the true minimum, too close for the subdivision test. It was replaced by 340 in the lemma and in the program, and the boxes were computed again (412 and 101).
- 2026-12-27 20:25 UTC. All claims and negative controls pass in 50 s. Independent tests: 400 random parameters agree, the 50-digit tests show no failure.
- %s UTC. Prior-work search repeated (public issues, citing papers, four web searches). Nothing decides the question. The citation list for arXiv 1204.1123 could not be fetched. The proof and the summary were written and checked against the review list.
'''%__import__('datetime').datetime.now(__import__('datetime').timezone.utc).strftime("%Y-%m-%d %H:%M"))
src=[l[2:] for l in S.splitlines() if l.startswith("- ")]
R=dict([setup field],claim="full solution",
title="Yes, exactly one marginal launch: kappa* in (5.45663667718, 5.45663667720), computer-assisted proof",
open_part="The whole question: prove or disprove that there is exactly one marginal kappa > 2. The attached note proves existence and says that uniqueness is not proved.",
builds_on="None",
result="There is exactly one marginal $\\kappa>2$, and $5.45663667718<\\kappa_*<5.45663667720$. For $2<\\kappa<\\kappa_*$ the normal force reaches zero at a finite shifted time for all large spins. For $\\kappa>\\kappa_*$ contact persists on every fixed shifted horizon and $U(s)$ grows at least like a constant times $s^2$. The proof reduces the launch to a planar system in $(a,x)$ over $q$. Interval integration of 412 parameter boxes proves loss of contact for $2<\\kappa\\le5.45663658$, and 101 boxes and a lemma for $\\kappa\\ge64$ prove growth for $\\kappa\\ge5.45663678$. In the remaining window any two parameters have $x_2>x_1$ and $-0.49<(a_2-a_1)/(x_2-x_1)<-0.44$ at $q=17/2$. From there a cone argument shows that two marginal orbits would separate exponentially, although both have $0<x\\le(1+q)/2$. So the window contains at most one marginal parameter, and connectedness gives one.",
checker_note="verify.py integrates every stored parameter box again with outward rounded interval arithmetic, checks the tail inequalities in exact fractions, and rejects five wrong inputs, in about one minute. The limit argument and the lemmas are proved in proof.md, and separate programs compare with 50-digit solutions, 400 random parameters and the full vector equations.",
sources=src,software="Python 3.12.9, numpy 2.3.4, scipy 1.16.3 and mpmath 1.4.1 (the last two only for the independent tests)",
notes=["Method: interval integration outside a small window, a ratio enclosure and a cone argument for differences of two orbits inside it.",
"Hypotheses: exactly the constants and the launch of the problem, large spin at fixed shifted time.",
"Closest earlier result: the note attached to the problem (github.com/DelicateNorman/tippe-top-contact, commit 890cd75) proves the reduction, the three outcomes and existence in (2.01, 64), not uniqueness. New here: uniqueness, the value to about 2e-11, and the sharp order of the outcomes.",
"Closest methods: arXiv 0911.4643 Theorem 2 (general uniqueness principle) and arXiv 2101.08356 (rigorous numerics on the variation for another equation).",
"Open: nothing in the stated question. Other constants, explicit finite-spin error bounds and a proof without a computer are not given.",
"The full texts of two Linkoping theses and of the 2005 self-induced jumping paper could not be opened in the prior-work search."],[setup field])
json.dump(R,open('summary.json','w'),indent=1); print(len(R["title"]))
E
cat >> ../notes.md <<'E'
Self-review list (21:0x UTC):
- Direction of bounds: 0.41>0.4 in row norm (upper ok), expup remainder 3e-12 > e/15!=2.08e-12, 340>332.9, conv allowance (2k+4)u' > true (k+1)u, S lower bound uses a(Q)>31.7 (certified 31.704). e^-1=0.36788<3/8. OK.
- Printed numbers: README -0.49/-0.44/31.7, kappa digits are the tested ones. Window line rounded outward by floor/ceil.
- PASS wording: claim 1 only algebra, stated. Claim 5 only polynomials, stated in README.
- Edge cases: r=1 closed box ok (k+1-1/r^2>0), lemma 4 needs r>1 only. kappa=64 lemma 8 ok: 102.4>1.4.
- Model: vector equations at spin 1e6, 1e8 agree. Claim type: whole question.
- Closest result named: proposal note, 0911.4643, 2101.08356.
E
grep -nE "notes_plan\.md|brief|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]" -r . | head; grep -n ";" README.md proof.md sources.md log.md summary.json check_output.txt | head; grep -c "" proof.md
(timeout 250 python3 -B -I verify.py > check_output.txt; echo exit $?) & (python3 -I /TOOLS/list_issues.py PC-9010695 | head -3) & (timeout 100 python3 -I /TOOLS/list_citing.py 1306.5641 | tail -n 9 | cut -c1-150) & wait; cut -c1-90 check_output.txt; rm -rf __pycache__ src/__pycache__; du -sh .

description:
Write deliverables, rerun the final checker and recheck public issues

timeout:
280000
````

### TOOL RESULT  2026-12-27T20:31:07

````
99
217
0 issue(s) name PC-9010695
== papers that cite 1306.5641: 8
  2020-06-03  Dissipative motion of a spinning heavy symmetric top  10.1088/1361-6404/ab9930
  2020-01-01  On Dynamics of Jellet’s Egg. Asymptotic Solutions Revisited  10.1134/s1560354720010062
  2020-01-01  On Dynamics of Jellet’s Egg. Asymptotic Solutions Revisited  10.1134/S1560354720010062
  2016-04-13  Dynamics of a rolling and sliding disk in a plane. Asymptotic solutions, stability and numerical simulations  10.1134/S1560354716020052
  2016-03-01  Stehaufkreisel – a never ending story  10.1002/PIUZ.201601435
  2016-03-01  Dynamics of a rolling and sliding disk in a plane. Asymptotic solutions, stability and numerical simulations  10.1134/S1560354716020052
  2015-12-05  Hamiltonization of elementary nonholonomic systems  1601.00884
  2015-10-01  Hamiltonization of elementary nonholonomic systems  10.1134/S1061920815040032
time 49 s
exit 0
[1]   Done                    ( timeout 250 python3 -B -I verify.py > check_output.txt; echo exit $? )
[2]-  Done                    ( python3 -I /TOOLS/list_issues.py PC-9010695 | head -3 )
[3]+  Done                    ( timeout 100 python3 -I /TOOLS/list_citing.py 1306.5641 | tail -n 9 | cut -c1-150 )
CLAIM 1: PASS  the exact identities behind the reduction to the planar system hold at 260 
CLAIM 2: PASS  412 parameter boxes cover 2 < kappa <= 5.45663658 and each one is certified
CLAIM 3: PASS  101 parameter boxes cover 5.45663678 <= kappa <= 64 and each one is certifi
   window at q = 17/2, rounded outward: a in [31.704, 31.735], x in [2.180, 2.243], ratio 
CLAIM 4: PASS  for any two parameters in the window the ratio (a2-a1)/(x2-x1) at q = 17/2 
CLAIM 5: PASS  the polynomial inequalities of the tail and growth lemmas hold for every q 
CLAIM 6: PASS  kappa = 5.45663667718 is certified to lose contact and kappa = 5.4566366772
NEGATIVE CONTROLS: PASS  dropped torque term True, wrong labels and a box across the thres
ALL CHECKS PASS
152K	.
````

### TOOL CALL Bash  2026-12-27T20:31:17

````
command:
cd /WORK/PC-9010695/out; sed -n 11,33p ..//PAPERS/2101.08356.txt | cut -c1-200; sed -i 's/W\. Cohen, Z\. Li and W\. Schlag, Uniqueness/A. Cohen, Z. Li and W. Schlag, Uniqueness/' sources.md summary.json; grep -c "A. Cohen" sources.md summary.json; python3 -c "import json;r=json.load(open('summary.json'));print(r['setup field'],r['claim'],len(r['sources']))"; date -u; tail -n 1 log.md | cut -c1-60; ls

description:
Correct an author initial and validate the result file
````

### TOOL RESULT  2026-12-27T20:31:17

````
# Uniqueness of excited states to $-\Delta u+u-u^{3}=0$ in three dimensions Thanks:
W. Schlag was partially supported by NSF grant DMS-1902691.

Alex Cohen, Zhenhao Li, Wilhelm Schlag

Address: Department of Mathematics
Massachusetts Institute of Technology
Cambridge, MA 02138, USA

Email address: [email redacted]

Address: Department of Mathematics
Massachusetts Institute of Technology
Cambridge, MA 02138, USA

Email address: [email redacted]

Address: Department of Mathematics
Yale University
New Haven, CT 06511, USA

Email address: [email redacted]

sources.md:1
summary.json:1
[setup value] full solution 9
Sun Dec 27 20:31:17 UTC 2026
- 2026-12-27 20:30 UTC. Prior-work search repeated (public i
README.md
certificate_boxes.txt
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-27T20:31:18

Done.

## USER  2026-12-27T20:44:01

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T20:44:04

````
command:
cd /WORK/PC-9010695; date -u; ls -la . out | head -50; wc notes_review.md; head -c 14000 notes_review.md

description:
Read the review
````

### TOOL RESULT  2026-12-27T20:44:04

````
Sun Dec 27 20:44:04 UTC 2026
.:
total 152
drwxrwxr-x   7 user user  4096 Dec 27 20:44 .
drwxrwxr-x 944 user user 36864 Dec 27 20:43 ..
-rw-rw-r--   1 user user  5500 Dec 27 15:20 notes_statement.md
-rw-rw-r--   1 user user  9886 Dec 27 20:07 code_search.md
drwxrwxr-x   4 user user  4096 Dec 27 20:09 dl
drwxrwxr-x   2 user user  4096 Dec 27 15:14 input
-rw-rw-r--   1 user user  2650 Dec 27 20:30 notes.md
drwxrwxr-x   4 user user  4096 Dec 27 20:31 out
-rw-rw-r--   1 user user  4537 Dec 27 15:20 notes_plan.md
-rw-rw-r--   1 user user  4965 Dec 27 20:10 notes_literature.md
-rw-rw-r--   1 user user 11014 Dec 27 20:44 notes_review.md
drwxrwxr-x   3 user user  4096 Dec 27 20:26 runs
drwxrwxr-x   3 user user  4096 Dec 27 20:22 scripts

out:
total 124
drwxrwxr-x 4 user user  4096 Dec 27 20:31 .
drwxrwxr-x 7 user user  4096 Dec 27 20:44 ..
-rw-rw-r-- 1 user user  3561 Dec 27 20:30 README.md
-rw-rw-r-- 1 user user 22572 Dec 27 20:24 certificate_boxes.txt
-rw-rw-r-- 1 user user  1189 Dec 27 20:31 check_output.txt
-rw-rw-r-- 1 user user  1765 Dec 27 20:30 log.md
-rw-rw-r-- 1 user user 30086 Dec 27 20:30 proof.md
-rw-rw-r-- 1 user user  4289 Dec 27 20:31 summary.json
drwxrwxr-x 2 user user  4096 Dec 27 20:23 runs
-rw-rw-r-- 1 user user  1480 Dec 27 20:31 sources.md
drwxrwxr-x 2 user user  4096 Dec 27 20:23 src
-rw-rw-r-- 1 user user 25277 Dec 27 20:23 verify.py
   82  1904 11014 notes_review.md
[setup line removed]
Closest earlier result: Proposal note, github.com/DelicateNorman/tippe-top-contact commit 890cd75, proof.md line 72: marginal set nonempty and compact in (2.01, 64), "This proves existence but not uniqueness."
[setup line removed]

# Review report, PC-9010695 (pending proposal 10695), 2026-12-27 20:31 to 20:45 UTC

## Does it settle the whole question?

The question has one part.

- "Prove or disprove that there is exactly one marginal kappa", for kappa > 2, with the launch, the constants and the definition of marginal of the statement (persistence of the positive branch through t(s) for every fixed s and all large spins, finite limit U(s), U(s)/log s -> 1/2, natural logarithm).
  SETTLED. Theorem of proof.md: exactly one marginal kappa, 5.45663667718 < kappa* < 5.45663667720.

Narrowing check. Range of kappa: all of (2, infinity) is covered (boxes from r = 1, that is kappa = 2, up to r = 63.99, then Lemma 8 for kappa >= 64). The limit is the one of the statement (fixed s, spin to infinity), not replaced by a finite-spin statement. No hypothesis is added. Model, constants (l = 1/5, inertia 4/25), launch data and the quantity U = lim hdot are those of the problem. Lemma 7 proves that "marginal" in the sense of the statement is the same as class (M) of the planar system. The claim "full solution" is right.

## What I checked and how

### 1. Statement
Same model and same quantity. hdot = l q, so U = q/5, and U/log s -> 1/2 is q/log s -> 5/2. I rederived the scalings by hand (a = l|X|^2 = kappa at launch, tau = Omega t, s = tau - log(Omega)/r). They match the statement.

### 2. Proof, line by line
I rederived by hand every formula I list here and found no error.
- (4.2) both identities, (4.3), (6.1), (6.2), the rho equation in Lemma 7, the K equation in Lemmas 5 and 9, the
[... 9101 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T20:44:05

````
command:
cd /WORK/PC-9010695; python3 -I /TOOLS/list_issues.py PC-9010695 | head -5; python3 -I /TOOLS/list_issues.py PC-9010695 --comments 10695 | tail -n 8 | cut -c1-400

description:
Recheck public issues and the proposal thread
````

### TOOL RESULT  2026-12-27T20:44:06

````
0 issue(s) name PC-9010695
0 issue(s) name PC-9010695
````

### TOOL CALL Bash  2026-12-27T20:44:16

````
command:
cd /WORK/PC-9010695; ls -l --time-sort=yes --time-style=+%H:%M scripts runs 2>/dev/null | awk '{print $6,$7}' | head -40; file dl/prior/*.pdf dl/prior/*.html | cut -c1-120; head -c 300 dl/prior/phd13.pdf | strings | head -5; which pdftotext
mkdir -p dl/th; cd dl/th; UA='Mozilla/5.0 (compatible; generic-research-client)'
for u in "https://liu.diva-portal.org/smash/get/diva2:617513/FULLTEXT01.pdf" "https://www.diva-portal.org/smash/get/diva2:352606/FULLTEXT01.pdf"; do curl -s -m 25 -L -A "$UA" -o t.tmp -w '%{http_code} %{content_type} %{size_download}\n' "$u"; done; grep -o 'diva2:[0-9]*' ../prior/thesis.html ../prior/lic.html | sort | uniq -c | head

description:
Check file times and whether the theses can be opened
````

### TOOL RESULT  2026-12-27T20:44:17

````
dl/prior/lic.pdf:       HTML document, ASCII text, with CRLF line terminators
dl/prior/phd13.pdf:     HTML document, ASCII text, with CRLF line terminators
dl/prior/phd13b.pdf:    HTML document, ASCII text, with CRLF line terminators
dl/prior/zfl.pdf:       PDF document, version 1.4
dl/prior/branicki.html: XML 1.0 document, Unicode text, UTF-8 text, with very long lines (5887)
dl/prior/lic.html:      HTML document, ASCII text, with CRLF line terminators
dl/prior/thesis.html:   HTML document, ASCII text, with very long lines (5169), with no line terminators
<html>
<head><title>403 Forbidden</title></head>
<body>
<center><h1>403 Forbidden</h1></center>
<hr><center>nginx</center>
403 text/html 146
403 text/html 146
````

### TOOL CALL Bash  2026-12-27T20:44:18

````
command:
cd /WORK/PC-9010695; cat out/log.md; grep -n "def trapZ" -A8 out/verify.py; grep -n "n5=\|ctlok=\|NEGATIVE" out/verify.py; grep -n "^(iv)\|^\*Proof.\* (i) \$a\|Proposition 12 (computer" -A4 out/proof.md | cut -c1-900; python3 -c "
import json;print(json.load(open('out/summary.json'))['notes'])"

description:
Show the passages to be edited
````

### TOOL RESULT  2026-12-27T20:44:18

````
# Log
- 2026-12-27 15:20 UTC. First study of the question. A floating-point scan of 2,396 parameters in [2.0001, 70] shows one change of outcome, near 5.4566366773. The vector equations at spins 1e6 and 1e8 agree with the reduced system at five parameters. A cone argument for the tail was sketched. A first box count in the q variable timed out and was replaced by a sampled estimate. No step is certified yet.
- 2026-12-27 20:10 UTC. Prior-work search finished. No public source decides uniqueness of the marginal parameter. Existence, the reduction and the end bounds are in the proposal note. The full texts of two Linköping theses and of the 2005 jumping paper could not be opened.
- 2026-12-27 20:11 UTC. Work session started. Public issue search: no issue on this problem. The interval route was chosen, with q as the independent variable and r as the parameter (kappa = r + 1/r).
- 2026-12-27 20:20 UTC. Validated integrator written and tested. The box search closed on both sides of a window of half width about 1e-7 in r. No box had to be left open.
- 2026-12-27 20:22 UTC. First run of the checker: claim 5 failed. The constant 333 in the growth lemma was only 0.1 above the true minimum, too close for the subdivision test. It was replaced by 340 in the lemma and in the program, and the boxes were computed again (412 and 101).
- 2026-12-27 20:25 UTC. All claims and negative controls pass in 50 s. Independent tests: 400 random parameters agree, the 50-digit tests show no failure.
- 2026-12-27 20:30 UTC. Prior-work search repeated (public issues, citing papers, four web searches). Nothing decides the question. The citation list for arXiv 1204.1123 could not be fetched. The proof and the summary were written and checked against the review list.
273:def trapZ(a,x,q):
274-    K=(a+C04*x).hi; p=pfun(a,x,I(q)).hi; res=np.zeros(q.shape,bool)
275-    for dq in (0.0625,0.125,0.25,0.5,1.0):
276-        q1=I(q)+dq
277-        M=(I(K)+rat(7,20)*q1.sqr()/I(a.lo))*I(expup(np.full(q.shape,up(0.4*dq))))
278-        gap=I(q)-M*I(p)
279-        res|=(gap.lo>0)&((2.0*dq*gap/(1.0+q1)-I(p).sqr()).lo>=0)&(p>0)
280-    return res
281-def trapG(a,x,q):
475:    n5=not poly_pos([4,-Fr(24,5),Fr(1,3)-Fr(24,5),Fr(2,9)],15,60)
476:    ctlok=n1 and n2 and n3 and n4 and n5
477:    print("NEGATIVE CONTROLS: %s  dropped torque term %s, wrong labels and a box across the threshold %s (%s), list with a gap %s, window stopped at q = 4 %s, growth inequality from q = 15 %s (True = rejected)"%("PASS" if ctlok else "FAIL",n1,n2,ctl,n3,n4,n5))
95:(iv) If $p$ has no zero, the orbit exists for all $s$ and $q\to\infty$. So if $q$ stays bounded, $p$ has a zero at a finite $s$.
96-
97:*Proof.* (i) $a$ increases. Near $q=0$ we have $C<a/5$. At a first point with $C=a/5$ we have $x^2+q^2=a^2$, so $x\le a$ and $C'=2p(x-a)/5\le0<\frac{2}{25}q=(a/5)'$. This is impossible at a first contact from below. Then $x^2\le5aC\le a^2$ and $p\le(a+a/5)/(1+q)$. (ii) $p>0$ gives $|x|<C\le\frac15|x|+\frac{q^2}{5a}$, using $x^2\le a|x|$. (iii) $(a^2)_q=\frac{4aq}{5p}$ and (i). Also $\kappa^2>4$. (iv) $a'=\frac25q$, $q'\le\frac65a$ and $|x|\le a$ exclude blow-up in finite $s$, and $a\geq\kappa$. Let $\mathsf K=a+\frac25x\ge\frac35a$. By (4.1) $\mathsf K_q=\frac25(a-x)\le\frac45a\le\frac43\mathsf K$. If $q$ stayed below a finite bound for all $s$, then $a$ would be bounded. But $a'=\frac25q$ is bounded below by a positive constant for large $s$, a contradiction. $\square$
98-
99-**Lemma 6 (growth).** Suppose that at some $q_0$ an orbit has $p>0$, $x\ge a/2$, and either $a^2>340+\frac29q_0^3+\frac13q_0^2$ or $q_0\ge22$. Then $p>0$ and $x>a/2$ for all $q>q_0$, and $q(s)\ge cs^2$ for large $s$.
100-
101-*Proof.* We have $a^2>\frac{24}5q(1+q)$ for all $q\ge q_0$ that are reached with $p>0$. In the first case Lemma 5 (iii) gives $a^2>340+\frac29q^3+\frac13q^2$, and this exceeds $\frac{24}5q(1+q)$ for all $q\ge1/1000$ (claim 5), and clearly also for smaller $q$, where $\frac{24}5q(1+q)<1$. In the second case $
[... 2036 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T20:44:40

````
command:
cd /WORK/PC-9010695; stat -c '%.16y %n' scripts/t*.py scripts/*_part.py runs/t3.log runs/t4.log runs/verify.err out/runs/* | cut -c12-90
cp out/verify.py runs/verify_before.py
python3 - <<'E'
import re
f='out/verify.py'; s=open(f).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:50]); s=s.replace(a,b)
rep("def trapZ(a,x,q):\n","def trapZ(a,x,q):\n    \"\"\"hypotheses of Lemma 9 on the whole box. p>0 at q on the true orbits was certified by the step before\"\"\"\n")
rep("(gap.lo>0)&((2.0*dq*gap","(a.lo>0)&(gap.lo>0)&((2.0*dq*gap")
rep("    ctlok=n1 and n2 and n3 and n4 and n5\n","    one=np.ones(1); n6=not trapZ(I(-2*one,-one),I(one),one)[0]   # a<0 is outside Lemma 9\n    ctlok=n1 and n2 and n3 and n4 and n5 and n6\n")
rep("growth inequality from q = 15 %s (True = rejected)\"","growth inequality from q = 15 %s, zero trap with negative a %s (True = rejected)\"")
rep("n1,n2,ctl,n3,n4,n5))","n1,n2,ctl,n3,n4,n5,n6))")
open(f,'w').write(s)
f='out/proof.md'; s=open(f).read()
rep(r"Let $\mathsf K=a+\frac25x\ge\frac35a$. By (4.1) $\mathsf K_q=\frac25(a-x)\le\frac45a\le\frac43\mathsf K$. If $q$ stayed below a finite bound for all $s$, then $a$ would be bounded. But $a'=\frac25q$ is bounded below by a positive constant for large $s$, a contradiction.",
r"So if $p$ has no zero, the orbit exists for all $s$. Suppose that $q$ then stays below a finite bound $q_b$. First, $a$ is bounded: put $\mathsf K=a+\frac25x$, so $\mathsf K\ge\frac35a$ by (i), and (4.1) gives $\mathsf K_q=\frac25(a-x)\le\frac45a\le\frac43\mathsf K$. Since $\mathsf K\to\kappa$ as $q\to0$, we get $\frac35a\le\mathsf K\le\kappa e^{4q_b/3}$. Second, $a$ is unbounded: $q$ is positive and increasing in $s$, so $a'=\frac25q$ is bounded below by a positive constant for large $s$. This is a contradiction, so $q\to\infty$.")
rep("(label Z) or of the first case of Lemma 6 (label G). In the second case",
"(label Z) or of the first case of Lemma 6 (label G). Both lemmas also need $p>0$ at the point $q_0$ where they are applied. This holds on every orbit of the box, because Lemma 10 gives $p>0$ on $(0,1/16]$ and Lemma 11 gives $p>0$ on every completed step, up to and including its end point. Lemma 9 is used with an upper bound of $\\mathsf K_0$ and $p_0$ and a positive lower bound of $a_0$ over the box, and its two conditions then hold for every orbit of the box, since both become weaker when $\\mathsf K_0$ or $p_0$ decreases or $a_0$ increases. For label G,")
rep("$x>a/2$ for all larger $q$, so the orbit is in class (G). $\\square$","$x>a/2$ for all larger $q$ by Lemma 6, so the orbit is in class (G). $\\square$")
rep("## 2. The delay near launch\n","## 2. The delay near launch\n\nThis section and the next are qualitative. The definition of a marginal parameter fixes $\\kappa$ and $s$ and then lets the spin tend to infinity. So it is enough that constants exist, independent of the spin. They are not computed, and no error bound at finite spin is claimed.\n")
open(f,'w').write(s)
E
cat > scripts/t5.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); import importlib,numpy as np
np.seterr(all="ignore"); V=importlib.import_module(sys.argv[2]); o=np.ones(1); print(sys.argv[2],"accepts a<0:",V.trapZ(V.I(-2*o,-o),V.I(o),o)[0])
E
python3 -B -I scripts/t5.py runs verify_before; python3 -B -I scripts/t5.py out verify
cd out; (timeout 250 python3 -B -I verify.py > check_output.txt 2>../runs/verify.err; echo "exit $?") & (timeout 110 python3 -B -I src/enclosure_test.py . 4 > runs/enclosure_test.txt 2>&1) & 
for s in L R; do timeout 110 python3 -B -I src/search.py . ../runs/boxes_$s.txt $s 90 > runs/search_$s.log 2>&1 & done; wait
cat ../runs/boxes_L.txt ../runs/boxes_R.txt | cmp - certificate_boxes.txt && echo "boxes identical"; cat check_output.txt ../runs/verify.err runs/enclosure_test.txt; date -u

description:
Apply the fixes and rerun the checker, box search and enclosure tests in parallel

timeout:
280000
````

### TOOL RESULT  2026-12-27T20:45:30

````
20:15 scripts/t1.py
20:15 scripts/t2.py
20:20 scripts/t3.py
20:20 scripts/t4.py
15:16 scripts/tail.py
20:20 scripts/tail_part.py
20:22 scripts/main_part.py
20:20 scripts/tail_part.py
20:21 runs/t3.log
20:21 runs/t4.log
20:25 runs/verify.err
20:22 out/runs/crosscheck_scan.txt
20:24 out/runs/crosscheck_spin.txt
20:29 out/runs/enclosure_test.txt
20:24 out/runs/search_L.log
20:24 out/runs/search_R.log
verify_before accepts a<0: True
verify accepts a<0: False
exit 0
[1]   Done                    ( timeout 250 python3 -B -I verify.py > check_output.txt 2> ../runs/verify.err; echo "exit $?" )
[2]   Done                    ( timeout 110 python3 -B -I src/enclosure_test.py . 4 > runs/enclosure_test.txt 2>&1 )
[3]-  Done                    timeout 110 python3 -B -I src/search.py . ../runs/boxes_$s.txt $s 90 > runs/search_$s.log 2>&1
[4]+  Done                    timeout 110 python3 -B -I src/search.py . ../runs/boxes_$s.txt $s 90 > runs/search_$s.log 2>&1
boxes identical
CLAIM 1: PASS  the exact identities behind the reduction to the planar system hold at 260 random rational states (the limit argument itself is proved in proof.md, Sections 1 to 3)
CLAIM 2: PASS  412 parameter boxes cover 2 < kappa <= 5.45663658 and each one is certified to reach p = 0
CLAIM 3: PASS  101 parameter boxes cover 5.45663678 <= kappa <= 64 and each one is certified to enter the growth region (kappa >= 64 is Lemma 8 of proof.md)
   window at q = 17/2, rounded outward: a in [31.704, 31.735], x in [2.180, 2.243], ratio in [-0.487, -0.442], 1081 steps
CLAIM 4: PASS  for any two parameters in the window the ratio (a2-a1)/(x2-x1) at q = 17/2 lies in (-0.49, -0.44), x2 > x1, and a > 31.7
CLAIM 5: PASS  the polynomial inequalities of the tail and growth lemmas hold for every q in their ranges (exact arithmetic)
CLAIM 6: PASS  kappa = 5.45663667718 is certified to lose contact and kappa = 5.45663667720 to grow, both inside the window of claim 4
NEGATIVE CONTROLS: PASS  dropped torque term True, wrong labels and a box across the threshold True (ZG?), list with a gap True, window stopped at q = 4 True, growth inequality from q = 15 True, zero trap with negative a True (True = rejected)
ALL CHECKS PASS
time 50 s
operations: 6401 tests, 0 failures
ratio at 17/2: -0.463340539717 a: 31.731981 x: 2.1841956
ratio at 17/2: -0.463483056884 a: 31.718005 x: 2.2143787
trajectory enclosures: 108 tests, 0 failures
Sun Dec 27 20:45:30 UTC 2026
````

## ASSISTANT  2026-12-27T20:45:34

Everything passes with the guard in place and the box list is unchanged. Now I'm updating the README, summary.json and log, including the intermediate runs the log had left out.

### TOOL CALL Bash  2026-12-27T20:45:48

````
command:
cd /WORK/PC-9010695/out; python3 - <<'E'
import json
def ed(f,prs):
    s=open(f).read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a[:50]); s=s.replace(a,b)
    open(f,'w').write(s)
ed('README.md',[("It needs numpy, runs about one minute on one core, prints one line per claim and the negative controls, and exits 0 only if all pass.","It needs numpy, runs about one minute on one core, prints one line per claim and one line for six negative controls (wrong inputs that must be rejected), and exits 0 only if all pass."),
("The uniqueness proof uses a computer. A proof without one is not given.\n","""The uniqueness proof uses a computer. A proof without one is not given.

The limit of large spin in `proof.md`, Sections 2 and 3, is proved with constants that exist but are not computed. The definition of a marginal parameter asks for nothing more.

## Limits of the literature search

Two Linkoping theses on the tippe top (2010 and 2013) could not be opened, and the 2005 paper on self-induced jumping by Shimomura, Branicki and Moffatt was read as an abstract only. The launch family studied here is defined in the problem itself, and no search result treats it.

## Status of the problem

At the time of writing the problem is a pending proposal (issue 10695) without a permanent number.
""")])
ed('log.md',[("- 2026-12-27 20:22 UTC. First run of the checker","""- 2026-12-27 20:15 UTC. First tests of the integrator at 14 values of kappa from 2.01 to 64. Boxes of width 1e-6 in r were all decided. Boxes of width 1e-2 near the threshold were not, so the list needs bisection.
- 2026-12-27 20:16 UTC. Tests at distance 1e-8 to 1e-6 from the threshold. Boxes of width 1e-9 were decided, boxes of width 1e-7 closer than 1e-6 were not. The enclosure up to q = 8.5 worked for a window of half width 1e-7, so this window was kept.
- 2026-12-27 20:21 UTC. Ratio of differences in the window enclosed at q = 8.5, with two step sizes: [-0.487, -0.442] and [-0.481, -0.447]. The larger step is used. Four rounds of subdivision for the threshold value stopped improving at a width of about 1.5e-11. The published interval of width 2e-11 is slightly wider than that.
- 2026-12-27 20:22 UTC. First run of the checker""")])
s=open('log.md').read().rstrip()+'''
- 2026-12-27 20:44 UTC. Revision after the report. No error in a claim was found. Changes: (1) the zero trap in the checker now tests that the lower bound of a is positive, with a new negative control. The earlier version accepted that artificial input. No box of the list was affected. (2) The proof of Proposition 12 now says why p > 0 holds at the point where the traps are applied, and why bounds over a box are enough. (3) Section 2 now says that the limit argument is qualitative and why this is enough. (4) The proof of Lemma 5 (iv) was put in logical order. (5) This log was extended with the intermediate runs. (6) The limits of the literature search and the pending status of the problem are stated in the README. Another attempt to open the two theses failed (HTTP 403).
- 2026-12-27 20:45 UTC. Checker run again: all six claims and six negative controls pass in 50 s. The box search was run again and gave the identical list. The 50-digit tests with a new seed show no failure. Public issue search: still no issue on this problem.
'''
open('log.md','w').write(s)
R=json.load(open('summary.json'))
R["checker_note"]=R["checker_note"].replace("rejects five wrong inputs","rejects six wrong inputs"); assert "six" in R["checker_note"]
R["notes"][-1]="Limits of the literature search: two Linkoping theses (2010, 2013) could not be opened, and the 2005 self-induced jumping paper was read as an abstract only."
R["notes"]+=["The limit of large spin is proved with constants that are not computed, which is all the definition of a marginal parameter needs.","The problem is a pending proposal (issue 10695) without a permanent number at the time of writing."]
json.dump(R,open('summary.json','w'),indent=1)
E
cat >> ../notes.md <<'E'
REVISION 20:44 UTC: all 7 minor points of the review handled (guard a.lo>0 + control n6, Prop 12 sentence, Sec 2 remark, Lemma 5 iv, log, literature limits, pending status). verify passes, box list identical. For release: problem has no permanent number yet.
E
rm -rf __pycache__ src/__pycache__; grep -n ";" README.md proof.md sources.md log.md summary.json check_output.txt; grep -rnE "notes_plan\.md|brief|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]" . ; python3 -c "import json;r=json.load(open('summary.json'));print(r['setup field'],r['claim'],len(r['title']),r['checker_note'])"; grep -c PASS check_output.txt; cut -c1-60 ../runs/t2.log 2>/dev/null; grep -n "ratio\|lo'" ../runs/t3.log | cut -c1-60; ls; date -u

description:
Update README, log and result file, then run consistency checks
````

### TOOL RESULT  2026-12-27T20:45:48

````
[setup value] full solution 99 verify.py integrates every stored parameter box again with outward rounded interval arithmetic, checks the tail inequalities in exact fractions, and rejects six wrong inputs, in about one minute. The limit argument and the lemmas are proved in proof.md, and separate programs compare with 50-digit solutions, 400 random parameters and the full vector equations.
8
1:1e-07 0.0078125 {'a': (31.70475452777952, 31.7340025816192
2:1e-07 0.00390625 {'a': (31.70476687108827, 31.733990229016
README.md
certificate_boxes.txt
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
Sun Dec 27 20:45:48 UTC 2026
````

## ASSISTANT  2026-12-27T20:45:52

Done.
