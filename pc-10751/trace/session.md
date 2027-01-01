# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-10751. Model: claude-opus-5-6. All times are UTC. The record covers 2027-01-01T06:16:51 to 2027-01-01T06:57:12.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2027-01-01T06:16:51

[Instruction text removed. It starts the work on PC-10751 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2027-01-01T06:16:54

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md notes.md 2>/dev/null; python3 -I ../..//TOOLS/list_issues.py PC-10751 | head -40

description:
List the folder and check public issues
````

### TOOL RESULT  2027-01-01T06:16:55

````
Fri Jan  1 06:16:54 UTC 2027
.:
total 164
drwxrwxr-x    7 user user  4096 Jan  1 06:16 .
drwxrwxr-x 1977 user user 69632 Jan  1 06:15 ..
-rw-rw-r--    1 user user  6160 Dec 31 11:54 notes_statement.md
-rw-rw-r--    1 user user  8978 Jan  1 06:11 code_search.md
drwxrwxr-x   12 user user  4096 Jan  1 06:16 dl
drwxrwxr-x    2 user user  4096 Dec 31 11:45 input
drwxrwxr-x    2 user user  4096 Dec 31 11:54 out
-rw-rw-r--    1 user user  5766 Dec 31 11:54 notes_plan.md
-rw-rw-r--    1 user user  5729 Jan  1 06:16 notes_literature.md
drwxrwxr-x    3 user user  4096 Jan  1 06:13 runs
drwxrwxr-x    2 user user  4096 Jan  1 06:16 scripts
-rw-rw-r--    1 user user     0 Jan  1 06:16 setup_record.json.lock

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 31 11:45 .
drwxrwxr-x 7 user user 4096 Jan  1 06:16 ..
-rw-rw-r-- 1 user user    2 Dec 31 11:45 accepted_results.json
-rw-rw-r-- 1 user user 3778 Dec 31 11:45 problem.json
-rw-rw-r-- 1 user user  102 Dec 31 11:45 related_index.md
-rw-rw-r-- 1 user user    2 Dec 31 11:45 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 31 11:54 .
drwxrwxr-x 7 user user 4096 Jan  1 06:16 ..
-rw-rw-r-- 1 user user  839 Jan  1 06:16 log.md
-rw-rw-r-- 1 user user 2235 Jan  1 06:16 sources.md
   65  1070  5766 notes_plan.md
   57  1133  6160 notes_statement.md
   38   945  5729 notes_literature.md
  160  3148 17655 total
0 issue(s) name PC-10751
````

### TOOL CALL Bash  2027-01-01T06:16:55

````
command:
cd /WORK; head -c 9000 notes_plan.md; echo; echo =======; head -c 14000 notes_statement.md

description:
Read the plan and brief
````

### TOOL RESULT  2027-01-01T06:16:55

````
[setup line removed]

## Main target
Theorem. There is an explicit function B(n,C) such that for every even n >= 2 and every real F(x) = x^n + a_{n-1}x^{n-1} + ... + a_1 x with all |a_i| <= C,
the system x' = y - F(x), y' = -x has at most B(n,C) limit cycles in the whole plane. No condition on a_1, no unspecified radius R.
(The entry's system x' = -y + F, y' = x is the time reversal.)

## What counts as settled
A written formula for B(n,C) (a tower of exponentials is fine) and a complete proof with every constant explicit. It must cover the node |a_1| >= 2, a_1 near 0,
F even (centre) and cycles of all sizes. The bound may be huge. "Exists" or "computable" is not enough.

## Routes
Notation: l = n/2. H[F](Y) = h^2/2, where the right half-arc (x > 0) from (0,Y) ends at (0,-h). The left half-arc run backward is the right half-arc of F(-x).
So cycles = zeros in Y of Delta = h[F] - h[F(-x)]. Odd coefficients a_1, a_3, ..., a_{n-1} measure the distance to the centre. eps = max |a_odd|.

### Route 1 (best): direct explicit proof, no use of Caubergh-Dumortier
1. Reduction to a_1 >= 0 by (x,t) -> (-x,-t). Routine. n = 2 has no cycles (known).
2. Case A, a_1 >= 1 (contains the node). Take r1 with sum_{i>=2} C (2 r1)^{i-1} <= 1/2. Then xF(x) >= (a_1/2)x^2 for |x| <= 2 r1, so r r' = -xF <= 0 and each ball B_s, s <= 2 r1,
   is forward invariant. All cycles lie outside B_{r1}. This removes 2 - |a_1| completely. Routine (one line).
3. Case A, displacement. The right map with exit outside B_{r1} is defined for Y > Y*, with h_+(Y*) = r1. From d(r^2/2) = -xF dt and int x^2 dt = area under the arc,
   Y*^2 - r1^2 >= a_1 pi r1^2/2 or Y* >= 2 r1. The same on the left gives an explicit lower bound for h_-(Y*) - h_+(Y*). Routine.
4. Case B, |a_1| <= 1 (uniform focus). Delta vanishes when all a_odd = 0, so |Delta| <= K eps on an explicit complex neighbourhood (derivative in a_odd, Gronwall). Near 0,
   Delta = sum_j a_j r^{j+1}(beta_j + O(r)), beta_j a multiple of int cos^{j+1}. With b_j = a_j r0^{j+1} the sup on [0,r0] is >= m eps with explicit m (r0 small, polynomial coefficient bound). Routine.
5. Middle range Y <= Y0(n,C): growth-and-zeros theorem (Ilyashenko-Yakovenko, or Jensen on a chain of discs) for Delta or Delta/eps. Return time and complex width as in Kolutsky Lemmas 3 to 6. Known plus routine.
6. Large cycles, Y > Y0. dH/d(Y^2/2) = exp(-I), I = int F'(x) dt over the half-arc. By Rolle, number of zeros of Delta <= 1 + number of zeros of Psi = I[F] - I[F(-x)]. Routine.
7. Asymptotics, s = Y^{1/n}: Psi = sum_{j odd} a_j s^{n+j-2} (2 kappa_j + O(1/s)), kappa_j = n(j-n+2)/(n+j-2). kappa_j is never 0 (j odd, n-2 even). All exponents are positive and distinct.
   Error explicit in n, C, and holomorphic in a sector of s, so Cauchy gives its derivatives. HARDEST STEP. Plausible, probed, not proved here.
8. Division and derivation (Chebyshev) on the l functions: Psi has at most l - 1 zeros for s >= s0(n,C), so at most l large cycles. Routine given step 7. It agrees with the l of Caubergh-Dumortier.
9. Add the ranges and write B(n,C). Routine, long.

### Route 2: quote Caubergh-Dumortier for the large cycles and make R explicit
R comes from a compactness argument by their theorem's statement (compact K). Making it explicit is step 7 again. Open.

### Route 3: Abel or Riccati form dx/dy = (F(x)-y)/x and an algebraic zero count
No idea for a uniform count. Open. Not recommended.

## Probe
- probe1: Psi/(a_j s^{n+j-2}) tends to 2 kappa_j. n=4: -2.658 (pred -2.667), 1.596 (1.6). n=6: -7.317 (-7.2), -1.858 (-1.714), 1.259 (1.333), with 1/s type corrections. Identity of step 6: 0.0385629 on both sides.
- probe4: upper part at complex heights (arg s up to half the sector pi/(2(2n-2))), |s| = 4, 8, 16. Ratio to the prediction goes to 1 in all cases, at |s| = 16 within 0.6 percent.
- probe2: sup|Delta|/eps on (0,0.4] for 12 random odd directions, n=6: minimum 0.108 to 0.110 for eps = 1, 0.1, 0.01, 0.001. No col
[... 7932 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T06:16:58

````
command:
cd /WORK; cat notes_literature.md; head -c 4500 code_search.md; cat input/problem.json; cat out/log.md; ls scripts dl runs; cat input/related_index.md

description:
Read prior-work notes and problem entry
````

### TOOL RESULT  2027-01-01T06:16:58

````
[setup line removed]
Closest earlier result: Kolutsky, arXiv:0911.3516, Theorem 4 (explicit bound, but only for the focus 0 < |a_1| < 2, and it depends on a_1 and on an unspecified radius R). Also OpenAI, "Uniform bounds for planar polynomial limit cycles" (2026-09-24), Theorem 1.1 (finite degree-only bound B(d) for all polynomial fields, stated there to be not effective).

## By source type
- Papers: five web searches on the question and method, one arXiv listing on explicit or effective bounds, one on even degree. No explicit whole-plane bound for even n >= 6 found.
- Citing papers: Kolutsky (4 found), Caubergh-Dumortier 2008, Ilyashenko-Panov 2001, the OpenAI quintic paper, Pedregal (OpenAlex lists, titles read). No title gives the target. The lookup for papers citing arXiv:2612.11525 FAILED. No separate web search by that title was done.
- Public issues: none names PC-10751, arXiv:0911.3516 or arXiv:2103.07193. The problem entry was searched for title and statement only, and no proposal thread was opened.
- Theses: three wordings in the thesis search, one web search. No title on explicit bounds for even-degree Lienard. Titles only, no chapter opened. Yao (Illinois, 1995, sharp bound for certain Lienard equations) was seen as a search hit and not opened.
- GitHub: from code_search.md, opened the limit-cycle files of SauersML, Singh-AP, MColbrook and Toolbloxindex. The remaining matches look unrelated by name and were not opened. Three repository searches and one web search. Two Lean repositories (cadamcat, agerko1729) prove the existence of a degree-only bound. The search of their READMEs found no explicit value.
- Zenodo and personal pages: four Zenodo queries, two web searches aimed at preprints and github.io. Claims found are listed below. No personal page with the target found.

## Main target
Abstract statement: for even n there is a written function B(n,C) bounding the number of isolated closed orbits of x' = y - F(x), y' = -x, for all monic F of degree n with F(0) = 0 and |a_i| <= C, with no condition on a_1.

### What is public
1. Existence, stronger than the target in uniformity. OpenAI Theorem 1.1: every real planar polynomial field of degree <= d has at most B(d) limit cycles. The next lines say: "It does not furnish an effective formula for B(d)." (page 3 of the PDF, text extracted here). The cadamcat README reports a complete Lean proof. So "a bound exists, even without C" is KNOWN. Only the explicit formula is open.
2. arXiv:2612.11525, Section 9.1 (cache lines 6193-6203), which builds on that theorem, also says that none of its steps gives an explicit value.
3. Kolutsky Theorem 4 (cache line 571) and its Theorem 1 (line 112, quoting Caubergh-Dumortier: at most l cycles meet the outside of B_R for a compact set, R not given). The 2009 congress abstract confirms the dependence on n, C, a_1, R.
4. Caubergh survey 2012 (Cau2012.pdf, Section 4.4) sketches the large-cycle proof: derivative of the difference map, then division-derivation. This is the same scheme as plan steps 6 and 8, so that scheme is not new. The explicit R is. The survey heading says "at most l + 1", while Kolutsky quotes l. Settle this from the 2008 paper (not opened) or prove the count directly. The survey also says there is "no explicit expression known" for the finite connection, which is the obstacle in step 7.
5. OpenAI, "Two limit cycles for quintic Lienard systems": at most two for deg F <= 5. Relevant to n = 4 only, where Li-Llibre already give one.

### Claims of explicit bounds that must be named, and why they do not settle the target
- Pedregal, arXiv:2103.07193, abstract and Theorem 1.1: explicit bound of order (5/2) n^4 for H(n). If correct it would answer the target. It conflicts with the sextic lower bound liminf H(n)/n^6 >= 29^-6 (github.com/agerko1729/hilbert-16-sextic, README reports a Lean proof). Both cannot hold. The Lean files were not checked here and no specific gap was located.
- Hernandez Rosales, Zenodo 10.5281/zenodo.22049573 (record versio
[... 11155 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T06:16:58

````
command:
cd /WORK/; sed -n '95,620p' /PAPERS/0911.3516.txt | cut -c1-400

description:
Read the key parts of Kolutsky's paper
````

### TOOL RESULT  2027-01-01T06:16:58

````
magnitudes of its coefficients. Their result reclined on the
theorem of Ilyashenko and Yakovenko that binds the number of
zeros and the growth of a holomorphic function [ IYa ] .

In 2007 F. Dumortier, D. Panazzolo and R. Roussarie [ DPR ]
constructed a counterexample to the conjecture of A. Lins Neto,
W. de Melo and C. C. Pugh. Namely, they presented an example of
a Liénard equation of odd degree $n$ with at least
$\frac{n+1}{2}$ limit cycles.

In 2008 Yu. Ilyashenko [ I3 ] suggested to prove a result
analogous to the one of Ilyashenko and Panov for Liénard
equations of even degree.

In 2008 M. Caubergh and F. Dumortier in [ CD ] proved the
following theorem for Liénard equations of even degree.

###### Theorem 1 .

Let $K$ be a compact set of polynomials of degree exactly $n=2l$,
then there exists $R>0$ such that any system having an
expression $(\ref{eq:main})$ with $F\in K$ has at most $l$ limit
cycles having an intersection with ${\mathbb{R}}^{2}\backslash B_{R}$.

Here and bellow $B_{R}$ denotes the ball around the origin with
the radius $R$.

## 2. Notations and the Ilyashenko strategy

From now on we will consider a system $(\ref{eq:main})$, where $F$
is a monic polynomial of even degree $n=2l$ without a constant
term.

###### Remark 1 .

The assumption $F(0)=0$ does not reduce the generality; it may be
fulfilled by a shift $y\mapsto y+a$. The assumption that $F$ is
monic may be fulfilled by rescaling in $x$, $y$ and reversing the
time if necessary.

Let $v$ be an analytic vector field in the real plane, that may be
extended to ${\mathbb{C}}^{2}$. For any set $D$ in a metric space denote by
$U^{{\varepsilon}}(D)$ the ${\varepsilon}$-neighborhood of $D$. The metrics in ${\mathbb{C}}$
and ${\mathbb{C}}^{2}$ are given by:

$\displaystyle\rho(z,w)=|z-w|,$

$\displaystyle z,w\in{\mathbb{C}};$

$\displaystyle\rho(z,w)=\max(|z_{1}-w_{1}|,|z_{2}-w_{2}|),$

$\displaystyle z,w\in{\mathbb{C}}^{2}.$

Denote by $|D|$ the length of the segment $D$. For any larger
segment $D^{\prime}\supset D$, let $\rho(D,\partial D^{\prime})$ be the Hausdorff
distance between $D$ and $\partial D^{\prime}$.

We want to apply the next theorem proved by Ilyashenko and
Panov [ IP ] . In fact, it is the easy corollary from the
Growth-and-Zeros theorem for holomorphic functions proved by
Ilyashenko and Yakovenko [ IYa ] .

Consider the system

(2)

$\dot{x}=v(x),\qquad\qquad x\in{\mathbb{R}}^{2}.$

###### Theorem 2 .

Let $\Gamma$ be a cross-section of the vector field $v$,
$D\subset\Gamma$ a segment. Let $P$ be the Poincaré map
of $(\ref{eq:v.f.})$ defined on $D$, and ${D\subset D^{\prime}=P(D)}$.
Suppose that $P$ may be analytically extended to${U=U^{{\varepsilon}}(D)\subset{\mathbb{C}}}$, ${\varepsilon}<1$, and
${P(U)\subset U^{1}(D^{\prime})\subset{\mathbb{C}}}$. Then the number $\#LC(D)$ of
limit cycles that cross $D$ admits an upper estimate:

(3)

$\#LC(D)\leq e^{2|D|{\varepsilon}^{-1}}\log\frac{|D^{\prime}|+2}{\rho(D,\partial D^{\prime})}.$

The same is true for $P$ replaced by $P^{-1}$.

Actually, the Ilyashenko strategy is the application of the
previous theorem. It requires a purely qualitative investigation
of a vector field, i.e. a construction of such $D$ for every nest
of limit cycles. This strategy was applied before in
papers [ I2 ] and [ IP ] .

We take $K$ from the Theorem 1 to be the space of
monic polynomials of degree exactly $n$ with coefficients, which
absolute values are bounded by some positive constant $C\geq 4$,
i.e.

$F(x)=x^{n}+\sum\limits_{i=1}^{n-1}a_{i}x^{i},\qquad\forall i:|a_{i}|<C.$

If $0<|a_{1}|<2$ then the unique singular point $(0,0)$ of the
system $(\ref{eq:main})$ is a focus. In our work we will consider
only this case.

## 3. Bendixson trap from within

In this Section we construct an interval $D$, which lies inside
$B_{R}$ and intersects transversally all limit cycles in
$B_{R}$. Also we find an upper estimate for the Bernstein
index , $b=\log\frac{|D^{\prime}|+2}{\rho(D,\partial D^{\prime})}$. To do that we
ne
[... 13098 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T06:24:34

````
command:
cd /WORK; cat > notes.md <<'E'
# Notes PC-10751 (session started 2027-01-01 06:16 UTC)
## Scheme that closes (found at once, all constants by hand)
c=C+1, b=10n^2c, M=(4b)^n, l=n/2, n>=4. n=2: Dulac e^{-2y}.
Large cycles: dH/dV=exp(-I), I=int F'dt. I=I_top+I_bot split at y=M. Use w=x^2/2: dw/dy=F(x)-y on the straight COMPLEX path Y->M, with COMPLEX a, |a_i|<C+1.
 - sector |arg w|<=1/(2n) invariant for |arg Y|<=1/(16n), |Y|>=4M.
 - q=y-F: q'=-nu-nu k q, k=F'/x. I_top = A + R, A=int k(x_s)dy (slow branch), |R|<=6n(1+log|s|).
 - Key trick: Cauchy in a_j gives dR/da_j with the same bound. So Psi=sum_odd a_j int_{-1}^1 d_{a_j}I(E+tau O)dtau = sum a_j s^{n+j-2}(2kappa_j+small). No hand-made linear-in-eps estimates.
 - I_bot: Gronwall. Case A (a_1>=1): attach to a_1. Case B (|a_1|<=1): Cauchy in a with radius rho.
 - x_M depends on Y only by |Y|e^{-I_top}.
 - division-derivation in log s on a strip: <= l-1 zeros of Psi, <= l large cycles.
Case A threshold: h_+(Y*)=r1=1/(8c), h_-(Y*)>=1.6 r1.
Case B near 0: h=Y g(a_1,a_2Y,...), d_{b_j}g<0 explicit, coefficient bound (1+sqrt2)^d.
Middle: growth and zeros (Jensen + hyperbolic metric), proved in the text.
Final: B=exp exp exp((100n^2(C+1))^{3n}).
E
ls /TOOLS/python3; python3 -I -c "import numpy,scipy,mpmath,sys;print(numpy.__version__,scipy.__version__,mpmath.__version__,sys.version)"; cat out/sources.md; head -20 dl/cau/* 2>/dev/null | head -c 300; ls dl/cau dl/lu dl/oa dl/openai

description:
Write working notes and check software
````

### TOOL RESULT  2027-01-01T06:24:34

````
/TOOLS/python3
2.3.4 1.16.3 1.4.1 3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0]
# Sources opened
- https://arxiv.org/abs/0911.3516 (Kolutsky). Explicit bound in the focus case, Theorems 1 to 4, statement of the Caubergh-Dumortier theorem.
- https://doi.org/10.5281/zenodo.22049573 (Hernandez Rosales, 2026). Record metadata and abstract only. The files are restricted, so the proof was not seen.
- https://arxiv.org/abs/2610.30417 (Cao, Chen, Tang). Abstract and word search. Criteria for at most one or two cycles.
- https://arxiv.org/abs/2612.20601 (Feng). Abstract and word search. Odd septic case, at most three cycles.
- https://github.com/openai/math/tree/main/preprints/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026 (OpenAI). Theorem 1.1 and the introduction. A finite degree-only bound exists, and the paper says that it gives no effective formula.
- https://github.com/openai/math/tree/main/preprints/two-limit-cycles-for-quintic-lienard-systems-September-24-2026 (OpenAI). Introduction. At most two limit cycles for degree at most five.
- https://arxiv.org/abs/2612.11525. Abstract and Section 9.1. The bounds there are not explicit.
- https://ddd.uab.cat/pub/artpub/2012/228095/Cau2012.pdf (Caubergh, survey). Sections 4.1 to 4.4. Sketch of the large-cycle argument for even degree.
- https://www.imath.kiev.ua/~congress2009/Abstracts/Kolutsky.pdf. Abstract. The focus-case bound depends on n, C, a_1 and R.
- https://arxiv.org/abs/2103.07193 (Pedregal). Abstract and introduction. Claims an explicit quartic bound for all planar polynomial fields.
- https://github.com/agerko1729/hilbert-16-sextic. README. A sextic lower bound that conflicts with the quartic upper bound claim.
- https://arxiv.org/abs/2612.01169. Abstract. A quartic lower bound for the Hilbert number.
- https://github.com/h-lu/classical-lienard-degree-public (Lu). README. At least six limit cycles in degree six, and at least (7n-48)/2 for n >= 14.
- https://github.com/cadamcat/hilbert16-uniform-bound-lean4. README. Lean proof that a degree-only bound exists.
- https://doi.org/10.5281/zenodo.22049916. Abstract. An explicit double exponential bound stated as a conjecture.
- https://doi.org/10.5281/zenodo.18330779. Abstract. Claims an explicit quadratic bound, which conflicts with the lower bounds above.
%PDF-1.5
%����
240 0 obj
<</Linearized 1/L 474482/O 243/E 153721/N 16/T 473892/H [ 576 564]>>
endobj
            
262 0 obj
<</DecodeParms<</Columns 5/Predictor 12>>/Filter/FlateDecode/ID[<FE8C8D050C7FAD7A39FCBE297F1048C4><3EC9F953EA63674D93E41FB8849CFD63>]/Index[240 68]/Info 239 0 R/Length 112/Prdl/cau:
Cau2012.pdf

dl/lu:

dl/oa:
W2000286527.json
W2094133493.json
W2913687615.json
W7225010707.json
ax.xml
cau.json
cd_arx.xml
prob.json
sext.json
sext.xml
unif.json

dl/openai:
q.pdf
tree.json
u.pdf
````

### TOOL CALL Bash  2027-01-01T06:24:53

````
command:
cd /WORK; mkdir -p scratch; cat > scratch/top.py <<'E'
import numpy as np, sys
from scipy.integrate import solve_ivp
def run(n,C,sabs,args,a,M=None):
    # a[i], i=1..n complex, a[n]=1 ; Y=(sabs e^{i args})^n
    c=C+1; b=10*n*n*c; M=M or (4.0*b)**n
    al=[0]+list(a); 
    F=lambda x: sum(al[i]*x**i for i in range(1,n+1))
    dF=lambda x: sum(i*al[i]*x**(i-1) for i in range(1,n+1))
    k=lambda x: dF(x)/x
    def inv(v):
        x=abs(v)**(1/n)*np.exp(1j*np.angle(v)/n)
        for _ in range(40):
            d=(F(x)-v)/dF(x); x-=d
            if abs(d)<1e-15*abs(x): break
        return x
    def kdiff(x,xs): # (k(x)-k(xs))/(x-xs)
        r=0
        for i in range(3,n+1): r+=i*al[i]*sum(x**p*xs**(i-3-p) for p in range(i-2))
        return r-al[1]/(x*xs)
    def dd(x,xs): return sum(al[i]*sum(x**p*xs**(i-1-p) for p in range(i)) for i in range(1,n+1))
    Y=(sabs*np.exp(1j*args))**n; D=abs(Y-M); nu=(Y-M)/D
    S=sabs; mx=[0,0]  # max |arg w|, 
    # layer: W=w/S^2, t=tau*S^(n-2)
    def f(t,u):
        W=u[0]; x=S*np.sqrt(2*W); y=Y-nu*t*S**(2-n); xs=inv(y)
        return [nu*(y-F(x))/S**n, nu*(kdiff(x,xs)*(x-xs))*S**(2-n)]
    t0=1e-9; W0=nu*Y*t0/S**n
    x0=S*np.sqrt(2*W0)
    R0=al[1]*2*x0/(Y*2)*1.0   # int a1/x dtau ~ a1 * x0/Y
    ev=lambda t,u: abs(2*u[0])**(n/2)*S**n-abs(Y-nu*t*S**(2-n))/4
    ev.terminal=True
    s1=solve_ivp(f,[t0,50],np.array([W0,R0],complex),method='DOP853',rtol=1e-10,atol=1e-13,events=ev)
    mx=max(abs(np.angle(s1.y[0])))
    t1=s1.t[-1]; tau1=t1*S**(2-n); x=S*np.sqrt(2*s1.y[0,-1]); q=Y-nu*tau1-F(x); R1=s1.y[1,-1]
    # slow: unknown Q=q/S^n ; zeta=ln(tau)
    def g(z,u):
        tau=np.exp(z); y=Y-nu*tau; q=u[0]*S**n; xs=inv(y)
        # x with F(x)=y-q, as x=xs+e
        e=-q/dF(xs)
        if abs(e)<1e-7*abs(xs): 
            e=-q/dd(xs+e,xs); x=xs+e
        else: x=inv(y-q); e=x-xs
        return [tau*(-nu-nu*k(x)*q)/S**n, tau*nu*kdiff(x,xs)*e]
    s2=solve_ivp(g,[np.log(tau1),np.log(D)],np.array([q/S**n,R1],complex),method='Radau',rtol=1e-8,atol=[1e-22,1e-9])
    for i in range(0,len(s2.t),3):
        y=Y-nu*np.exp(s2.t[i]); x=inv(y-s2.y[0,i]*S**n); mx=max(mx,2*abs(np.angle(x)))
    qe=s2.y[0,-1]*S**n; xM=inv(M-qe)
    return dict(ok=s1.success and s2.success and len(s1.t_events[0])>0,R=s2.y[1,-1],Rb=6*n*(1+np.log(S)),maxarg=mx,argb=1/(2*n),xMb=abs(xM)/b,qe=abs(qe),t1=abs(tau1)/(0.73*abs(Y)**(2/n-1)))
if __name__=="__main__":
    rng=np.random.default_rng(1)
    for n in (4,6,8):
        for it in range(6):
            C=rng.choice([0,1,5]); c=C+1; b=10*n*n*c
            a=[c*np.exp(2j*np.pi*rng.random()) for _ in range(n-1)]+[1]
            s=4*b*4**(1/n)*10**(rng.random()*2+.001)
            r=run(n,C,s,rng.choice([-1,1])/(16*n*n),a)
            print(n,C,'%.3g'%s,{k:(v if isinstance(v,(bool,np.bool_)) else np.round(v,4)) for k,v in r.items()})
E
time python3 -I scratch/top.py 2>&1 | tail -30

description:
Test the top-region lemma numerically with complex data
````

### TOOL RESULT  2027-01-01T06:24:53

````
Traceback (most recent call last):
  File "/WORK/scratch/top.py", line 56, in <module>
    r=run(n,C,s,rng.choice([-1,1])/(16*n*n),a)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/scratch/top.py", line 44, in run
    s2=solve_ivp(g,[np.log(tau1),np.log(D)],np.array([q/S**n,R1],complex),method='Radau',rtol=1e-8,atol=[1e-22,1e-9])
       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/integrate/_ivp/ivp.py", line 621, in solve_ivp
    solver = method(fun, t0, y0, tf, vectorized=vectorized, **options)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/integrate/_ivp/radau.py", line 299, in __init__
    super().__init__(fun, t0, y0, t_bound, vectorized)
  File "/PYTHON/lib/python3.12/site-packages/scipy/integrate/_ivp/base.py", line 135, in __init__
    self._fun, self.y = check_arguments(fun, y0, support_complex)
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/integrate/_ivp/base.py", line 9, in check_arguments
    raise ValueError("`y0` is complex, but the chosen solver does "
ValueError: `y0` is complex, but the chosen solver does not support integration in a complex domain.

real	0m0.265s
user	0m0.212s
sys	0m0.056s
````

### TOOL CALL Bash  2027-01-01T06:24:56

````
command:
cd /WORK; sed -i "s/method='Radau',rtol=1e-8/method='BDF',rtol=1e-7/" scratch/top.py; time timeout 300 python3 -I scratch/top.py 2>&1 | tail -30

description:
Rerun the top-region test with a complex stiff solver
````

### TOOL RESULT  2027-01-01T06:25:00

````
4 1 7.63e+03 {'ok': True, 'R': np.complex128(2.1834+0.0079j), 'Rb': np.float64(238.5487), 'maxarg': np.float64(0.0313), 'argb': np.float64(0.125), 'xMb': np.float64(3.9985), 'qe': np.float64(0.0), 't1': np.float64(0.3762)}
4 5 6.18e+03 {'ok': True, 'R': np.complex128(-0.4351-0.0079j), 'Rb': np.float64(233.4964), 'maxarg': np.float64(0.034), 'argb': np.float64(0.125), 'xMb': np.float64(4.0015), 'qe': np.float64(0.0), 't1': np.float64(0.3761)}
4 5 2.2e+04 {'ok': True, 'R': np.complex128(2.104+0.008j), 'Rb': np.float64(263.9608), 'maxarg': np.float64(0.0313), 'argb': np.float64(0.125), 'xMb': np.float64(3.9996), 'qe': np.float64(0.0), 't1': np.float64(0.3762)}
4 0 3.04e+03 {'ok': True, 'R': np.complex128(1.7274-0.0079j), 'Rb': np.float64(216.4402), 'maxarg': np.float64(0.0313), 'argb': np.float64(0.125), 'xMb': np.float64(3.9996), 'qe': np.float64(0.0), 't1': np.float64(0.3762)}
4 0 7.6e+04 {'ok': True, 'R': np.complex128(8.1706+0.0027j), 'Rb': np.float64(293.7345), 'maxarg': np.float64(0.0313), 'argb': np.float64(0.125), 'xMb': np.float64(3.9985), 'qe': np.float64(0.0), 't1': np.float64(0.3762)}
4 0 7.9e+04 {'ok': True, 'R': np.complex128(8.2476+0.0007j), 'Rb': np.float64(294.6484), 'maxarg': np.float64(0.0313), 'argb': np.float64(0.125), 'xMb': np.float64(3.9992), 'qe': np.float64(0.0), 't1': np.float64(0.3762)}
6 1 4.36e+03 {'ok': True, 'R': np.complex128(-0.892+0.0069j), 'Rb': np.float64(337.7242), 'maxarg': np.float64(0.0218), 'argb': np.float64(0.0833), 'xMb': np.float64(3.9996), 'qe': np.float64(0.0), 't1': np.float64(0.4631)}
6 5 3.61e+04 {'ok': True, 'R': np.complex128(-5863.9303+7306.0952j), 'Rb': np.float64(413.8309), 'maxarg': np.float64(0.0208), 'argb': np.float64(0.0833), 'xMb': np.float64(4.0004), 'qe': np.float64(0.0), 't1': np.float64(0.4631)}
6 1 8.46e+04 {'ok': True, 'R': np.complex128(10.9653+0.007j), 'Rb': np.float64(444.4398), 'maxarg': np.float64(0.0208), 'argb': np.float64(0.0833), 'xMb': np.float64(3.9998), 'qe': np.float64(0.0), 't1': np.float64(0.4631)}
6 5 5.76e+05 {'ok': True, 'R': np.complex128(-1.6811460015083574e+18+2.1059517569375483e+18j), 'Rb': np.float64(513.4992), 'maxarg': np.float64(0.0208), 'argb': np.float64(0.0833), 'xMb': np.float64(3.9997), 'qe': np.float64(0.0), 't1': np.float64(0.4631)}
6 5 5.12e+05 {'ok': False, 'R': np.complex128(-3.947808430138907e+17+4.9550645363050515e+17j), 'Rb': np.float64(509.2361), 'maxarg': np.float64(0.0208), 'argb': np.float64(0.0833), 'xMb': np.float64(4.0001), 'qe': np.float64(0.0), 't1': np.float64(0.4631)}
6 5 1.01e+05 {'ok': False, 'R': np.complex128(-1118745778.4737-1400625825.4103j), 'Rb': np.float64(450.6545), 'maxarg': np.float64(0.0208), 'argb': np.float64(0.0833), 'xMb': np.float64(3.9997), 'qe': np.float64(0.0), 't1': np.float64(0.4631)}
8 1 1.28e+05 {'ok': True, 'R': np.complex128(-3.2911555554118276e+30+3.061197174763507e+30j), 'Rb': np.float64(612.3623), 'maxarg': np.float64(0.0156), 'argb': np.float64(0.0625), 'xMb': np.float64(3.9999), 'qe': np.float64(0.0), 't1': np.float64(0.5126)}
8 0 1.31e+04 {'ok': True, 'R': np.complex128(-1606245698042246-1491145909900264j), 'Rb': np.float64(503.1353), 'maxarg': np.float64(0.0156), 'argb': np.float64(0.0625), 'xMb': np.float64(4.0001), 'qe': np.float64(0.0), 't1': np.float64(0.5126)}
8 0 1.76e+04 {'ok': True, 'R': np.complex128(-1.757061614986845e+17+1.6337518323161853e+17j), 'Rb': np.float64(517.213), 'maxarg': np.float64(0.0156), 'argb': np.float64(0.0625), 'xMb': np.float64(4.0001), 'qe': np.float64(0.0), 't1': np.float64(0.5126)}
8 0 7.54e+03 {'ok': True, 'R': np.complex128(-199872830300.9782+186090253483.1218j), 'Rb': np.float64(476.512), 'maxarg': np.float64(0.0156), 'argb': np.float64(0.0625), 'xMb': np.float64(4.0002), 'qe': np.float64(0.0), 't1': np.float64(0.5126)}
8 5 1.04e+05 {'ok': True, 'R': np.complex128(-1.2975667993483993e+28+1.2103035669377289e+28j), 'Rb': np.float64(602.2922), 'maxarg': np.float64(0.0156), 'argb': np.float64(0.0625), 'xMb': np.float64(3.9999), 'qe': np.float64(0.0
[... 325 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T06:25:09

````
command:
cd /WORK; python3 -I - <<'E'
p='scratch/top.py'; t=open(p).read()
a=t.index("    def g(z,u):"); b=t.index("    qe=s2.y")
new='''    sc=lambda y: n*np.exp((n-2)/n*(np.log(abs(y))+1j*np.angle(y)))
    def g(z,u):
        # u0 = q*sc(y), quasi-steady value about -1
        tau=np.exp(z); y=Y-nu*tau; q=u[0]/sc(y); xs=inv(y)
        e=-q/dF(xs)
        if abs(e)<1e-7*abs(xs):
            e=-q/dd(xs+e,xs); x=xs+e
        else: x=inv(y-q); e=x-xs
        return [tau*((-nu-nu*k(x)*q)*sc(y)-nu*(n-2)/n/y*u[0]), tau*nu*kdiff(x,xs)*e]
    s2=solve_ivp(g,[np.log(tau1),np.log(D)],np.array([q*sc(Y-nu*tau1),R1],complex),method='BDF',rtol=1e-7,atol=[1e-7,1e-8])
    for i in range(0,len(s2.t),3):
        y=Y-nu*np.exp(s2.t[i]); x=inv(y-s2.y[0,i]/sc(y)); mx=max(mx,2*abs(np.angle(x)))
'''
t=t[:a]+new+t[b:]; t=t.replace("qe=s2.y[0,-1]*S**n;","qe=s2.y[0,-1]/sc(M);")
open(p,'w').write(t)
E
time timeout 300 python3 -I scratch/top.py 2>&1 | sed 's/np.[a-z]*[0-9]*(\([^)]*\))/\1/g' | tail -30

description:
Rescale the stiff variable and rerun the test
````

### TOOL RESULT  2027-01-01T06:25:16

````
4 1 7.63e+03 {'ok': True, 'R': 2.1834+0.0079j, 'Rb': 238.5487, 'maxarg': 0.0313, 'argb': 0.125, 'xMb': 3.9985, 'qe': 0.0, 't1': 0.3762}
4 5 6.18e+03 {'ok': True, 'R': -0.4351-0.0079j, 'Rb': 233.4964, 'maxarg': 0.034, 'argb': 0.125, 'xMb': 4.0015, 'qe': 0.0, 't1': 0.3761}
4 5 2.2e+04 {'ok': True, 'R': 2.104+0.008j, 'Rb': 263.9608, 'maxarg': 0.0313, 'argb': 0.125, 'xMb': 3.9996, 'qe': 0.0, 't1': 0.3762}
4 0 3.04e+03 {'ok': True, 'R': 1.7274-0.0079j, 'Rb': 216.4402, 'maxarg': 0.0313, 'argb': 0.125, 'xMb': 3.9996, 'qe': 0.0, 't1': 0.3762}
4 0 7.6e+04 {'ok': True, 'R': 8.1684+0.0079j, 'Rb': 293.7345, 'maxarg': 0.0313, 'argb': 0.125, 'xMb': 3.9985, 'qe': 0.0, 't1': 0.3762}
4 0 7.9e+04 {'ok': True, 'R': 8.2447+0.0075j, 'Rb': 294.6484, 'maxarg': 0.0313, 'argb': 0.125, 'xMb': 3.9992, 'qe': 0.0, 't1': 0.3762}
6 1 4.36e+03 {'ok': True, 'R': -0.8919+0.0068j, 'Rb': 337.7242, 'maxarg': 0.0218, 'argb': 0.0833, 'xMb': 3.9996, 'qe': 0.0, 't1': 0.4631}
6 5 3.61e+04 {'ok': True, 'R': 3.1698+0.0069j, 'Rb': 413.8309, 'maxarg': 0.0208, 'argb': 0.0833, 'xMb': 4.0004, 'qe': 0.0, 't1': 0.4631}
6 1 8.46e+04 {'ok': True, 'R': 10.9653+0.007j, 'Rb': 444.4398, 'maxarg': 0.0208, 'argb': 0.0833, 'xMb': 3.9998, 'qe': 0.0, 't1': 0.4631}
6 5 5.76e+05 {'ok': False, 'R': 13.0462+0.0012j, 'Rb': 513.4992, 'maxarg': 0.0208, 'argb': 0.0833, 'xMb': 3.9997, 'qe': 0.0, 't1': 0.4631}
6 5 5.12e+05 {'ok': False, 'R': 12.7316+0.0015j, 'Rb': 509.2361, 'maxarg': 0.0208, 'argb': 0.0833, 'xMb': 4.0001, 'qe': 0.0, 't1': 0.4631}
6 5 1.01e+05 {'ok': True, 'R': 7.2613-0.007j, 'Rb': 450.6545, 'maxarg': 0.0208, 'argb': 0.0833, 'xMb': 3.9997, 'qe': 0.0, 't1': 0.4631}
8 1 1.28e+05 {'ok': False, 'R': 13.7115+0.0005j, 'Rb': 612.3623, 'maxarg': 0.0156, 'argb': 0.0625, 'xMb': 3.9999, 'qe': 0.0, 't1': 0.5126}
8 0 1.31e+04 {'ok': True, 'R': 6.1552-0.0059j, 'Rb': 503.1353, 'maxarg': 0.0156, 'argb': 0.0625, 'xMb': 4.0001, 'qe': 0.0, 't1': 0.5126}
8 0 1.76e+04 {'ok': True, 'R': 7.9149+0.0059j, 'Rb': 517.213, 'maxarg': 0.0156, 'argb': 0.0625, 'xMb': 4.0001, 'qe': 0.0, 't1': 0.5126}
8 0 7.54e+03 {'ok': True, 'R': 2.8272+0.0058j, 'Rb': 476.512, 'maxarg': 0.0156, 'argb': 0.0625, 'xMb': 4.0002, 'qe': 0.0, 't1': 0.5126}
8 5 1.04e+05 {'ok': True, 'R': 7.7992+0.0059j, 'Rb': 602.2922, 'maxarg': 0.0156, 'argb': 0.0625, 'xMb': 3.9999, 'qe': 0.0, 't1': 0.5126}
8 0 1.66e+04 {'ok': True, 'R': 7.5633-0.0059j, 'Rb': 514.4002, 'maxarg': 0.0156, 'argb': 0.0625, 'xMb': 4.0002, 'qe': 0.0, 't1': 0.5126}

real	0m7.096s
user	0m7.052s
sys	0m0.047s
````

### TOOL CALL Bash  2027-01-01T06:27:44

````
command:
cd /WORK; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the explicit limit-cycle bound of even-degree Lienard systems.
Run: python3 -I verify.py     (numpy, scipy, mpmath, one core, a few minutes)

What is checked and how:
 CLAIM 1  the chain of explicit constants of proof.md, in outward rounded interval arithmetic, on a grid of (n, C)
 CLAIM 2  the large-cycle lemma: an exact rational identity for kappa_j, and numerical tests of Lemmas 4 to 6
 CLAIM 3  the node case |a_1| >= 1: numerical test of the threshold lemma and of dH/dV = exp(-I)
 CLAIM 4  the case |a_1| <= 1 near the centre: numerical test of the lower bound
 CLAIM 5  the two zero-counting lemmas: numerical tests
The theorem itself, for all n and C, rests on the written proof. The sampled tests are not proofs."""
import sys, math
from fractions import Fraction as Fr
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
import mpmath as mp
from mpmath import iv
iv.prec = 200; mp.mp.dps = 50
rng = np.random.default_rng(10751)
NEG = []      # negative controls: every entry must be True (the wrong input was rejected)

def hi(x): return mp.mpf(x.b)
def lo(x): return mp.mpf(x.a)

# ------------------------------------------------------------------ CLAIM 1
def chain(n, C):
    """Returns an upper bound of ln ln ln N and a list of (name, truth value). All quantities are intervals."""
    ok = []
    def le(name, x, y): ok.append((name, hi(x) <= lo(y)))
    I = iv.mpf; ln = iv.log; ex = iv.exp
    l = n//2; c = I(C) + 1; b = 10*n*n*c; M = (4*b)**n; e4 = ex(4*iv.pi)
    # small constants used in Lemmas 3 to 6, each at its worst case in the lemma
    al = I(1)/(8*n); th = I(1)/(16*n); psi = I(1)/(2*n)
    le('|y| decreases at rate >= 0.998', I('0.998'), iv.cos(al+th))
    le('small x: |F| <= 0.26|y|', (1+I(1)/(10*n))/4 + I(1)/(10*n)/I(4)**n, I('0.26'))
    le('small x: growth >= 0.72', I('0.72'), iv.cos(psi+al+th) - I('0.26'))
    le('tangent of the path', iv.tan(th)/(1-1/(4*iv.cos(th))), iv.tan(2*th))
    le('sector condition', I(1)/(10*n), iv.sin(psi/2))
    le('layer integral', I('1.26')*(I('0.99')**(-I(2)/n))*I('0.73'), I('0.94'))
    eps = I('1.01')*c/(I('2.8')*b)
    le('Re(nu k) >= 0.24 n |y|^(1-2/n)', I('0.24'), (iv.cos(al+(n-2)*psi/2)-eps)*I(4)**(-(1-I(2)/n)))
    le('R bound, constant part', 1 + I('1.32')*n*I('0.94') + I('1.32')*I('4.2')*I('1.26'), I(6*n))
    le('R bound, log part', I('1.32')*I('4.2')*I('1.01')*n, I(6*n))
    le('|x_M| <= 4.1 b', I('1.01')**(I(1)/n)*4, I('4.1'))
    le('rho top', I('1.64')*b + 8*n*b + 12*n, 10*n*b)
    le('E bound', I('0.275')*b + I('0.23')*b/n, I('0.4')*b)
    # bottom part
    r1 = 1/(8*c); sb = r1/e4; eb = sb/(8*c); Lb = 2*c*n*n*(5*b+1)**n; Tb = 1 + 16*c*M/sb; W = Lb*Tb
    ln_inv_db = ln(2/eb) + W                      # ln(1/delta_b)
    ln_inv_rho = ln(20*b*n) + ln_inv_db           # ln(1/rho)
    t = ln(2*Lb*(Tb+1)) + ln_inv_rho
    lnK1 = t + ln(1 + ex(ln(10*n*b) - t))
    lnsa = ln(2) + l*ln(I(32*n**3)) + lnK1; lnY0 = n*(ln(2)+lnsa)
    le('Y_a >= 4M', ln(4*M), n*lnsa)
    le('exp(-Y_a/2) <= delta_b/2', ln(2*(ln(2)+ln_inv_db)), n*lnsa)
    # middle part
    lnidg = I(8*n*n*5**n)                         # ln(1/delta_g)
    lnisp = ln(2*c*e4) + lnidg                    # ln(1/sigma')
    le('b^n + X_0 + 1 <= Y_0/2', ln(2*(b**n+1)+2) , lnY0 - 1)
    le('X_0 small against Y_0', ln(I(8)) + lnsa, lnY0 - 2)
    lnL0 = ln(2*c*n*n) + n*(ln(4+ex(-lnsa)) + lnsa)
    lnT0 = ln(16*c) + lnY0 + lnisp + ln(1+ex(-lnY0))
    U = lnL0 + lnT0                               # ln Z, Z = Lambda_0 T_0
    lnA = ln(ln(16*c)+lnisp + ln(2) + lnY0)       # ln of the part of ln X1 besides Z
    lnlnX1 = U + ln(1+ex(lnA-U))                  # X1 = 2 Y0/eps0
    lnir0 = 2*lnidg + ln(114*c*n) + n*(ln(3)+3)
    extra = ln(I(n)) + ln(2) + n*(ln(3)+3) + n*lnir0
    lnX2 = lnlnX1 + ln(1+ex(ln(extra)-lnlnX1))    # X2 = ln(K/m)
    le('case A has the smaller K/m', ln(27*c), ln(extra) + lnisp)
    # N <= l + (1/2) exp(X1) X2 <= exp(X1 + X2 + l),  ln N <= X1(1+...), so ln ln N <= lnX1 + ln(1+(X2+l)/X1)
    # ln X1 = exp(lnlnX1) is huge, and (X2+l)/X1 <= 1 because lnX2+l+1 <= ln X1
    le('X2 + l <= X1', lnX2 + l + 1, ex(iv.mpf([1,1])*min(lo(lnlnX1), mp.mpf(50))))
    lnlnlnN = lnlnX1 + ln(1 + ln(2)*ex(-lnlnX1))
    Q = (100*n*n*(I(C)+1))**(3*n)
    le('ln ln ln N <= (100 n^2 (C+1))^(3n)', lnlnlnN, Q)
    le('ln(2 Y_0) <= (100 n^2 (C+1))^(3n)', ln(2)+lnY0, Q)
    le('8 n W <= Q', 8*n*W, Q)
    return lnlnlnN, Q, lnY0, ok

def claim1():
    good = True; cnt = 0
    for n in range(4, 42, 2):
        for C in ('0', '0.5', '1', '3', '10', '1000', '1e9', '1e40'):
            v, Q, y, ok = chain(n, C)
            bad = [nm for nm, t in ok if not t]; cnt += len(ok)
            if bad: good = False; print('   fails', n, C, bad)
            if (n, C) in ((4, '0'), (6, '1')):
                print('   n=%d C=%s: ln ln ln N <= %s, allowed %s, ln Y_0 <= %s' % (n, C, mp.nstr(hi(v), 4), mp.nstr(lo(Q), 4), mp.nstr(hi(y), 4)))
    # negative controls: the exponent n in place of 3n, and a tower that is one level shorter
    v, Q, y, ok = chain(4, '1'); NEG.append(not hi(v) <= lo((iv.mpf(100*16*2))**4))
    NEG.append(not hi(iv.exp(v)) <= lo(Q))
    # n = 2: div(e^{-2y} (y-F, -x)) = -a_1 e^{-2y}:  -F'(x) + 2x + a_1 = 0 for F = x^2 + a_1 x
    for _ in range(50):
        a1, x = Fr(int(rng.integers(-99, 99)), 7), Fr(int(rng.integers(-99, 99)), 5)
        good &= (-(2*x+a1) + 2*x == -a1)
    print('   %d interval inequalities on 152 pairs (n, C)' % cnt)
    return good

# ------------------------------------------------------------------ CLAIM 2
def kappa(n, j): return Fr(n*(j+2-n), n+j-2)

def top(n, C, sabs, args, a):
    """Integrates q = y - F(x) from Y to M for complex data. Returns R = I_top - A, max|arg w|, |x_M|/b."""
    c = C+1; b = 10*n*n*c; M = (4.0*b)**n; al = [0]+list(a)
    F = lambda x: sum(al[i]*x**i for i in range(1, n+1))
    dF = lambda x: sum(i*al[i]*x**(i-1) for i in range(1, n+1))
    k = lambda x: dF(x)/x
    def inv(v):
        x = abs(v)**(1/n)*np.exp(1j*np.angle(v)/n)
        for _ in range(40):
            d = (F(x)-v)/dF(x); x -= d
            if abs(d) < 1e-15*abs(x): break
        return x
    def kd(x, xs):   # (k(x)-k(xs))/(x-xs)
        return sum(i*al[i]*sum(x**p*xs**(i-3-p) for p in range(i-2)) for i in range(3, n+1)) - al[1]/(x*xs)
    def dd(x, xs): return sum(al[i]*sum(x**p*xs**(i-1-p) for p in range(i)) for i in range(1, n+1))
    S = sabs; Y = (S*np.exp(1j*args))**n; D = abs(Y-M); nu = (Y-M)/D
    def f(t, u):
        x = S*np.sqrt(2*u[0]); y = Y-nu*t*S**(2-n); xs = inv(y)
        return [nu*(y-F(x))/S**n, nu*(kd(x, xs)*(x-xs))*S**(2-n)]
    t0 = 1e-9; W0 = nu*Y*t0/S**n
    ev = lambda t, u: abs(2*u[0])**(n/2)*S**n-abs(Y-nu*t*S**(2-n))/4
    ev.terminal = True
    s1 = solve_ivp(f, [t0, 50], np.array([W0, al[1]*S*np.sqrt(2*W0)/Y], complex), method='DOP853', rtol=1e-10, atol=1e-13, events=ev)
    assert s1.success and len(s1.t_events[0])
    mx = max(abs(np.angle(s1.y[0]))); tau1 = s1.t[-1]*S**(2-n); x = S*np.sqrt(2*s1.y[0, -1]); q = Y-nu*tau1-F(x)
    sc = lambda y: n*np.exp((n-2)/n*(np.log(abs(y))+1j*np.angle(y)))
    def g(z, u):
        tau = np.exp(z); y = Y-nu*tau; q = u[0]/sc(y); xs = inv(y); e = -q/dF(xs)
        if abs(e) < 1e-7*abs(xs): e = -q/dd(xs+e, xs); x = xs+e
        else: x = inv(y-q); e = x-xs
        return [tau*((-nu-nu*k(x)*q)*sc(y)-nu*(n-2)/n/y*u[0]), tau*nu*kd(x, xs)*e]
    s2 = solve_ivp(g, [np.log(tau1), np.log(D)], np.array([q*sc(Y-nu*tau1), s1.y[1, -1]], complex), method='BDF', rtol=1e-6, atol=[1e-6, 1e-7])
    assert s2.success
    for i in range(0, len(s2.t), 3):
        y = Y-nu*np.exp(s2.t[i]); mx = max(mx, 2*abs(np.angle(inv(y-s2.y[0, i]/sc(y)))))
    return s2.y[1, -1], mx, abs(inv(M-s2.y[0, -1]/sc(M)))/b

def A_slow(n, a, Y, M):
    """A = int (F')^2/x dx between the slow points, closed form, 50 digits."""
    al = [mp.mpf(0)]+[mp.mpmathify(v) for v in a]
    F = lambda x: mp.fsum(al[i]*x**i for i in range(1, n+1)); dF = lambda x: mp.fsum(i*al[i]*x**(i-1) for i in range(1, n+1))
    def inv(v):
        x = mp.root(v, n)
        for _ in range(80):
            d = (F(x)-v)/dF(x); x -= d
            if abs(d) < mp.mpf(10)**(-46)*abs(x): break
        return x
    def Phi(x):
        r = al[1]**2*mp.log(x)
        for i in range(1, n+1):
            for j in range(1, n+1):
                if i+j > 2: r += i*j*al[i]*al[j]*x**(i+j-2)/(i+j-2)
        return r
    return Phi(inv(Y))-Phi(inv(M))

def claim2():
    good = True
    # exact: d/da of int_0^X (F')^2/x dx, F = x^n + a x^j, F(X) = Y, at a = 0 equals kappa_j X^(n+j-2)
    for n in range(4, 62, 2):
        for j in range(1, n, 2):
            d = Fr(2*n*j, n+j-2) - Fr(n*n, n)
            good &= d == kappa(n, j) and abs(d) >= Fr(1, 2) and abs(d) <= n
    worst = 0
    for n in (4, 6, 8):
        for _ in range(4):
            C = int(rng.choice([0, 1, 4])); c = C+1; b = 10*n*n*c
            a = [c*np.exp(2j*np.pi*rng.random()) for _ in range(n-1)]+[1]
            s = 4*b*4**(1/n)*10**(0.01+1.2*rng.random())
            R, mx, xm = top(n, C, s, rng.choice([-1, 1])/(16*n*n), a)
            q = abs(R)/(6*n*(1+math.log(s))); worst = max(worst, q)
            good &= q <= 1 and mx <= 1/(2*n) and 3.9 <= xm <= 4.1
    print('   Lemma 5, 12 complex samples: max |R|/(6n(1+log|s|)) = %.3f' % worst)
    worst = wneg = 0
    for n in (4, 6, 8):
        for _ in range(3):
            C = int(rng.choice([0, 1, 4])); c = C+1; b = 10*n*n*c; M = mp.mpf(4*b)**n
            a = [C*mp.expjpi(2*rng.random()) for _ in range(n-1)]+[1]
            s = mp.mpf(4*b*4**(1/n)*(1.01+30*rng.random()))*mp.expj(mp.mpf(1)/(16*n*n)); Y = s**n
            for j in range(1, n, 2):
                h = mp.mpf(10)**(-15); ap = list(a); am = list(a); ap[j-1] += h; am[j-1] -= h
                d = (A_slow(n, ap, Y, M)-A_slow(n, am, Y, M))/(2*h)/s**(n+j-2); k = mp.mpf(kappa(n, j).numerator)/kappa(n, j).denominator
                bd = mp.mpf('0.82')*b/abs(s)+abs(k)*(4*b/abs(s))**(n+j-2)
                worst = max(worst, abs(d-k)/bd)
                wrong = mp.mpf(n*(j+1-n))/(n+j-2)
                if abs(s) > 60*b: wneg = max(wneg, abs(d-wrong)/bd)
    good &= worst <= 1; NEG.append(bool(wneg > 1))
    print('   Lemma 6: max |dA/da_j / s^(n+j-2) - kappa_j| / bound = %s, with a wrong kappa_j: %s' % (mp.nstr(worst, 4), mp.nstr(wneg, 4)))
    return bool(good)

# ------------------------------------------------------------------ arcs of the real system
def arc(a, Y, full=False):
    """Right half arc from (0,Y). Returns (h, I) or None when the arc tends to the origin. a = (a_1..a_n)."""
    a = np.asarray(a, float); n = len(a); pc = np.concatenate([a[::-1], [0.0]]); dc = np.polyder(pc)
    f = lambda t, z: [z[1]-np.polyval(pc, z[0]), -z[0], np.polyval(dc, z[0])]
    e1 = lambda t, z: z[0] if t > 0 else 1.0
    e1.terminal = True; e1.direction = -1
    e2 = lambda t, z: abs(z[0])+abs(z[1])-1e-5
    e2.terminal = True
    s = solve_ivp(f, [0, 1e4], [0.0, Y, 0.0], method='LSODA', rtol=1e-10, atol=1e-12, events=[e1, e2])
    if len(s.t_events[0]) == 0: return None
    z = s.y_events[0][0]
    return (-z[1], z[2]) if z[1] < 0 else None

def claim3():
    good = True; worst = 9; found = 0; tries = 0
    while found < 12 and tries < 200:
        tries += 1
        n = int(rng.choice([4, 6])); C = float(rng.choice([3, 5])); a = list(rng.uniform(-C, C, n-1))+[1.0]; a[0] = float(rng.uniform(1, C))
        r1 = 1/(8*(C+1)); am = [(-1)**(i+1)*v for i, v in enumerate(a)]
        ok = lambda Y: (lambda r: r is not None and r[0] > r1)(arc(a, Y))
        if not ok(6.0): continue
        L, H = r1/2, 6.0
        if ok(L): good = False; continue
        for _ in range(36):
            m = (L+H)/2
            if ok(m): H = m
            else: L = m
        hm = arc(am, H)
        found += 1
        good &= H >= 1.6*r1 and hm is not None and hm[0] >= 1.6*r1
        worst = min(worst, hm[0]/r1 if hm else 0)
    good &= found == 12
    print('   node samples with a_1 >= 1: %d, min h_-(Y*)/r_1 = %.3f (proof.md: at least 1.6)' % (found, worst))
    # dH/dV = exp(-I)
    w = 0
    for _ in range(8):
        n = int(rng.choice([4, 6])); a = list(rng.uniform(-1, 1, n-1))+[1.0]; Y = float(rng.uniform(0.3, 1.5)); d = 1e-3
        hp, h0, hm = arc(a, Y+d), arc(a, Y), arc(a, Y-d)
        lhs = (hp[0]**2-hm[0]**2)/((Y+d)**2-(Y-d)**2); w = max(w, abs(lhs*math.exp(h0[1])-1))
    good &= w < 1e-4
    print('   derivative identity dH/dV = exp(-I): largest relative error %.1e' % w)
    return good

# ------------------------------------------------------------------ CLAIM 4
def claim4():
    good = True; mn = 9e9
    for n in (4, 6, 8, 12):
        for j in range(1, n, 2):
            def gj(b1):
                w = math.sqrt(1-b1*b1/4); T = math.pi/w
                v = quad(lambda t: math.exp(-b1*(T-t))*(math.exp(-b1*t/2)*math.sin(w*t)/w)**(j+1), 0, T)[0]
                return v*math.exp(b1*T/2)
            for a1 in (-1.0, -0.5, 0.0, 0.3, 1.0):
                G = quad(lambda t: gj(t*a1), -1, 1, limit=50)[0]; good &= G >= math.exp(-3*n); mn = min(mn, G)
                # finite difference test of the formula for dg/db_j with the nonlinear system
            if n <= 6:
                e = 1e-5
                for b1 in (-0.7, 0.4):
                    v = [0.0]*n; v[0] = b1; vp = list(v); vm = list(v); vp[j-1] += e; vm[j-1] -= e
                    fd = (arc(vp, 1.0)[0]-arc(vm, 1.0)[0])/(2*e); good &= abs(fd+gj(b1)) < 1e-4*(1+gj(b1))
    print('   min of -G_j(0) over the samples = %.4f' % mn)
    # coefficient bound for polynomials, (1+sqrt 2)^d, tested at the extremal Chebyshev polynomials and at random ones
    for d in range(1, 16):
        co = np.polynomial.chebyshev.cheb2poly([0]*d+[1]); good &= max(abs(co)) <= (1+math.sqrt(2))**d
        for _ in range(20):
            p = rng.normal(size=d+1); s = max(abs(np.polynomial.polynomial.polyval(np.linspace(-1, 1, 4001), p)))
            good &= max(abs(p)) <= (1+math.sqrt(2))**d*s*1.0001
    # displacement near the centre, linear in the odd coefficients
    r = 9e9
    for _ in range(6):
        n = 6; a = np.append(rng.uniform(-1, 1, n-1), 1.0); od = np.array([1, 0, 1, 0, 1, 0]); mm = max(abs(a*od))
        for ep in (1e-1, 1e-2, 1e-3):
            b = a*(1-od)+a*od*ep/mm; bm = b*(1-2*od)
            r = min(r, max(abs(arc(b, Y)[0]-arc(bm, Y)[0]) for Y in (0.1, 0.2, 0.3, 0.4))/ep)
    good &= r > 0
    print('   sup |Delta|/eps on (0, 0.4] for 6 directions and eps = 0.1, 0.01, 0.001: min %.4f' % r)
    return bool(good)

# ------------------------------------------------------------------ CLAIM 5
def claim5():
    good = True
    # log coth(d/2) >= 2 exp(-d)
    for d in np.linspace(0.001, 60, 4000): good &= mp.log(mp.coth(mp.mpf(d)/2)) >= 2*mp.exp(-mp.mpf(d))*(1-mp.mpf(10)**-40)
    # growth and zeros: products of linear factors on a segment of length D, neighbourhood of width e
    for _ in range(200):
        D = rng.uniform(0.1, 5); e = rng.uniform(0.1, 1); N = int(rng.integers(1, 30)); z = rng.uniform(0, D, N)
        x = np.linspace(0, D, 801); f = lambda w: np.sum(np.log(np.abs(w[:, None]-z[None, :])+1e-300), axis=1)
        ph = np.linspace(-np.pi/2, np.pi/2, 200)
        bd = np.concatenate([x+1j*e, x-1j*e, D+e*np.exp(1j*ph), -e*np.exp(1j*ph)])
        good &= N <= 0.5*math.exp(2*D/e)*(max(f(bd))-max(f(x)))*(1+1e-9)
    # control: with the factor exp(2D/e) replaced by 0.01 the inequality must fail for z^N on a long segment
    D, e, N = 3.0, 0.2, 20; z = np.linspace(0, D, N); x = np.linspace(0, D, 3001)
    f = lambda w: np.sum(np.log(np.abs(w[:, None]-z[None, :])+1e-300), axis=1)
    NEG.append(bool(N > 0.5*0.01*(max(f(np.concatenate([x+1j*e, x-1j*e])))-max(f(x)))))
    # division-derivation: sum c_j s^(e_j)(1+rho_j(s)), rho_j = r_j/s, at most l-1 real zeros beyond 2 s_a
    most = 0
    for n in (4, 6, 8, 10):
        l = n//2; mu = 0.5*(32.0*n**3)**(-(l-1)); ex = [n+2*i-1 for i in range(l)]
        for _ in range(60):
            # zeros of the pure sum planted at u_i = log s_i, then perturbed
            roots = np.sort(rng.uniform(1, 4, l-1)); pol = np.poly(np.exp(2*roots)) if l > 1 else np.array([1.0])
            co = pol[::-1]; rr = rng.uniform(-mu, mu, l)
            u = np.linspace(math.log(2), 6, 6001); s = np.exp(u)
            v = sum(co[i]*np.exp(2*i*u-2*(l-1)*np.maximum(u, 0))*(1+rr[i]/s) for i in range(l))
            nz = int(np.sum(np.sign(v[1:]) != np.sign(v[:-1]))); most = max(most, nz-(l-1)); good &= nz <= l-1
    print('   division-derivation samples: largest (zeros - (l-1)) = %d' % most)
    return bool(good)

if __name__ == '__main__':
    res = []
    texts = ['explicit constants: ln ln ln of the count is at most (100 n^2 (C+1))^(3n) on the grid (interval arithmetic)',
             'large cycles: kappa_j identity (exact), Lemmas 4 to 6 on samples (numerical test)',
             'node case: threshold lemma and derivative identity on samples (numerical test)',
             'near the centre: lower bound for the displacement on samples (numerical test)',
             'zero-counting lemmas on samples (numerical test)']
    for i, fn in enumerate((claim1, claim2, claim3, claim4, claim5), 1):
        r = bool(fn()); res.append(r)
        print('CLAIM %d: %s  %s' % (i, 'PASS' if r else 'FAIL', texts[i-1]), flush=True)
    print('negative controls rejected: %d of %d' % (sum(NEG), len(NEG)))
    good = all(res) and all(NEG) and len(NEG) == 4
    print('ALL PASS' if good else 'FAILURE'); sys.exit(0 if good else 1)
E
cd out; time timeout 900 python3 -I verify.py 2>&1 | tail -50

description:
Write the checker and run it
````

### TOOL RESULT  2027-01-01T06:27:47

````
fails 32 3 ['X2 + l <= X1']
   fails 32 10 ['X2 + l <= X1']
   fails 32 1000 ['X2 + l <= X1']
   fails 32 1e9 ['X2 + l <= X1']
   fails 32 1e40 ['X2 + l <= X1']
   fails 34 0 ['X2 + l <= X1']
   fails 34 0.5 ['X2 + l <= X1']
   fails 34 1 ['X2 + l <= X1']
   fails 34 3 ['X2 + l <= X1']
   fails 34 10 ['X2 + l <= X1']
   fails 34 1000 ['X2 + l <= X1']
   fails 34 1e9 ['X2 + l <= X1']
   fails 34 1e40 ['X2 + l <= X1']
   fails 36 0 ['X2 + l <= X1']
   fails 36 0.5 ['X2 + l <= X1']
   fails 36 1 ['X2 + l <= X1']
   fails 36 3 ['X2 + l <= X1']
   fails 36 10 ['X2 + l <= X1']
   fails 36 1000 ['X2 + l <= X1']
   fails 36 1e9 ['X2 + l <= X1']
   fails 36 1e40 ['X2 + l <= X1']
   fails 38 0 ['X2 + l <= X1']
   fails 38 0.5 ['X2 + l <= X1']
   fails 38 1 ['X2 + l <= X1']
   fails 38 3 ['X2 + l <= X1']
   fails 38 10 ['X2 + l <= X1']
   fails 38 1000 ['X2 + l <= X1']
   fails 38 1e9 ['X2 + l <= X1']
   fails 38 1e40 ['X2 + l <= X1']
   fails 40 0 ['X2 + l <= X1']
   fails 40 0.5 ['X2 + l <= X1']
   fails 40 1 ['X2 + l <= X1']
   fails 40 3 ['X2 + l <= X1']
   fails 40 10 ['X2 + l <= X1']
   fails 40 1000 ['X2 + l <= X1']
   fails 40 1e9 ['X2 + l <= X1']
   fails 40 1e40 ['X2 + l <= X1']
   3192 interval inequalities on 152 pairs (n, C)
CLAIM 1: FAIL  explicit constants: ln ln ln of the count is at most (100 n^2 (C+1))^(3n) on the grid (interval arithmetic)
Traceback (most recent call last):
  File "/WORK/out/verify.py", line 309, in <module>
    r = bool(fn()); res.append(r)
             ^^^^
  File "/WORK/out/verify.py", line 171, in claim2
    R, mx, xm = top(n, C, s, rng.choice([-1, 1])/(16*n*n), a)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/verify.py", line 135, in top
    assert s2.success
           ^^^^^^^^^^
AssertionError

real	0m2.896s
user	0m2.826s
sys	0m0.071s
````

### TOOL CALL Bash  2027-01-01T06:27:57

````
command:
cd /WORK; python3 -I - <<'E'
p='out/verify.py'; t=open(p).read()
t=t.replace("""le('X2 + l <= X1', lnX2 + l + 1, ex(iv.mpf([1,1])*min(lo(lnlnX1), mp.mpf(50))))""","""le('X2 + l <= X1', lnX2 + l + 1, lnlnX1**2/2)   # exp(t) >= t^2/2 for t >= 0""")
t=t.replace("""    s2 = solve_ivp(g, [np.log(tau1), np.log(D)], np.array([q*sc(Y-nu*tau1), s1.y[1, -1]], complex), method='BDF', rtol=1e-6, atol=[1e-6, 1e-7])
    assert s2.success
""","""    gr = lambda z, v: (lambda d: [d[0].real, d[0].imag, d[1].real, d[1].imag])(g(z, [v[0]+1j*v[1], v[2]+1j*v[3]]))
    q0 = q*sc(Y-nu*tau1); R0 = s1.y[1, -1]
    s2 = solve_ivp(gr, [np.log(tau1), np.log(D)], [q0.real, q0.imag, R0.real, R0.imag], method='Radau', rtol=1e-6, atol=1e-6)
    assert s2.success
    s2.y = np.array([s2.y[0]+1j*s2.y[1], s2.y[2]+1j*s2.y[3]])
""")
open(p,'w').write(t)
E
cd out; time timeout 900 python3 -I verify.py 2>&1 | tail -40

description:
Fix the two checker issues and rerun
````

### TOOL RESULT  2027-01-01T06:28:02

````
n=4 C=0: ln ln ln N <= 6.489e+32, allowed 2.815e+38, ln Y_0 <= 3.245e+32
   n=6 C=1: ln ln ln N <= 3.157e+53, allowed 2.704e+69, ln Y_0 <= 1.578e+53
   3192 interval inequalities on 152 pairs (n, C)
CLAIM 1: PASS  explicit constants: ln ln ln of the count is at most (100 n^2 (C+1))^(3n) on the grid (interval arithmetic)
Traceback (most recent call last):
  File "/WORK/out/verify.py", line 312, in <module>
    r = bool(fn()); res.append(r)
             ^^^^
  File "/WORK/out/verify.py", line 174, in claim2
    R, mx, xm = top(n, C, s, rng.choice([-1, 1])/(16*n*n), a)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/verify.py", line 137, in top
    assert s2.success
           ^^^^^^^^^^
AssertionError

real	0m4.280s
user	0m4.204s
sys	0m0.075s
````

### TOOL CALL Bash  2027-01-01T06:28:15

````
command:
cd /WORK; python3 -I - <<'E'
p='out/verify.py'; t=open(p).read()
t=t.replace("s2 = solve_ivp(gr, [np.log(tau1), np.log(D)],","tau2 = 60*tau1; s2 = solve_ivp(gr, [np.log(tau1), np.log(tau2)],")
t=t.replace("""    return s2.y[1, -1], mx, abs(inv(M-s2.y[0, -1]/sc(M)))/b
""","""    # for tau >= tau2 the fast part is exp(-60) small, q = -1/k up to a relative error of order 1/(k|y|) < 1e-9
    mx = max(mx, *(2*abs(np.angle(inv(Y-nu*tau))) for tau in np.linspace(tau2, D, 50))); qf = lambda y: -1/k(inv(y))
    steady = abs(s2.y[0, -1]/sc(Y-nu*tau2)/qf(Y-nu*tau2)-1)
    assert steady < 1e-3
    def h(z):   # z = ln of the distance to M plus tau2, tau = D - (e^z - tau2)
        d = np.exp(z); y = M+nu*(d-tau2); xs = inv(y); q = qf(y)
        return d*nu*kd(xs, xs)*(-q/dd(xs, xs))
    za, zb = np.log(tau2), np.log(D)
    pr = [quad(lambda z: getattr(h(z), part), np.log(M)-12, zb, limit=400, epsabs=1e-7)[0] for part in ('real', 'imag')]
    R = s2.y[1, -1]+pr[0]+1j*pr[1]
    return R, mx, abs(inv(M-qf(M)))/b
""")
t=t.replace("""    def h(z):   # z = ln of the distance to M plus tau2, tau = D - (e^z - tau2)
        d = np.exp(z); y = M+nu*(d-tau2); xs = inv(y); q = qf(y)
        return d*nu*kd(xs, xs)*(-q/dd(xs, xs))
    za, zb = np.log(tau2), np.log(D)
    pr = [quad(lambda z: getattr(h(z), part), np.log(M)-12, zb, limit=400, epsabs=1e-7)[0] for part in ('real', 'imag')]
""","""    def h(z):   # the point at distance e^z from M on the path
        d = np.exp(z); y = M+nu*d; xs = inv(y)
        return d*nu*kd(xs, xs)*(-qf(y)/dd(xs, xs))
    pr = [quad(lambda z: getattr(h(z), part), np.log(M)-12, np.log(D-tau2), limit=400, epsabs=1e-7)[0] for part in ('real', 'imag')]
""")
open(p,'w').write(t)
E
cd out; time timeout 900 python3 -I verify.py 2>&1 | tail -40

description:
Use quadrature on the slow branch and rerun
````

### TOOL RESULT  2027-01-01T06:28:16

````
n=4 C=0: ln ln ln N <= 6.489e+32, allowed 2.815e+38, ln Y_0 <= 3.245e+32
   n=6 C=1: ln ln ln N <= 3.157e+53, allowed 2.704e+69, ln Y_0 <= 1.578e+53
   3192 interval inequalities on 152 pairs (n, C)
CLAIM 1: PASS  explicit constants: ln ln ln of the count is at most (100 n^2 (C+1))^(3n) on the grid (interval arithmetic)
Traceback (most recent call last):
  File "/WORK/out/verify.py", line 321, in <module>
    r = bool(fn()); res.append(r)
             ^^^^
  File "/WORK/out/verify.py", line 183, in claim2
    R, mx, xm = top(n, C, s, rng.choice([-1, 1])/(16*n*n), a)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/verify.py", line 144, in top
    assert steady < 1e-3
           ^^^^^^^^^^^^^
AssertionError

real	0m0.689s
user	0m0.626s
sys	0m0.064s
````

### TOOL CALL Bash  2027-01-01T06:28:22

````
command:
cd /WORK; sed -i 's/tau2 = 60\*tau1/tau2 = 300*tau1/; s/for tau >= tau2 the fast part is exp(-60) small/for tau >= tau2 the fast part has decayed/' out/verify.py
cd out; time timeout 900 python3 -I verify.py 2>&1 | tail -40

description:
Lengthen the fast phase and rerun
````

### TOOL RESULT  2027-01-01T06:28:31

````
n=4 C=0: ln ln ln N <= 6.489e+32, allowed 2.815e+38, ln Y_0 <= 3.245e+32
   n=6 C=1: ln ln ln N <= 3.157e+53, allowed 2.704e+69, ln Y_0 <= 1.578e+53
   3192 interval inequalities on 152 pairs (n, C)
CLAIM 1: PASS  explicit constants: ln ln ln of the count is at most (100 n^2 (C+1))^(3n) on the grid (interval arithmetic)
   Lemma 5, 12 complex samples: max |R|/(6n(1+log|s|)) = 0.024
   Lemma 6: max |dA/da_j / s^(n+j-2) - kappa_j| / bound = 790.7, with a wrong kappa_j: 948.9
CLAIM 2: FAIL  large cycles: kappa_j identity (exact), Lemmas 4 to 6 on samples (numerical test)
   node samples with a_1 >= 1: 12, min h_-(Y*)/r_1 = 9.000 (proof.md: at least 1.6)
   derivative identity dH/dV = exp(-I): largest relative error 2.0e-03
CLAIM 3: FAIL  node case: threshold lemma and derivative identity on samples (numerical test)
   min of -G_j(0) over the samples = 1.4174
   sup |Delta|/eps on (0, 0.4] for 6 directions and eps = 0.1, 0.01, 0.001: min 0.1221
CLAIM 4: PASS  near the centre: lower bound for the displacement on samples (numerical test)
   division-derivation samples: largest (zeros - (l-1)) = 0
CLAIM 5: FAIL  zero-counting lemmas on samples (numerical test)
negative controls rejected: 4 of 4
FAILURE

real	0m9.767s
user	0m9.693s
sys	0m0.068s
````

### TOOL CALL Bash  2027-01-01T06:28:44

````
command:
cd /WORK; cat > scratch/diag.py <<'E'
import sys; sys.argv=['x']
import importlib.util
sp=importlib.util.spec_from_file_location('v','out/verify.py'); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
mp=v.mp.mp; import numpy as np, math
# (5a)
for d in (50,100): 
    mp.dps=d; print(d, sum(not(mp.log(mp.coth(mp.mpf(x)/2))>=2*mp.exp(-mp.mpf(x))*(1-mp.mpf(10)**-40)) for x in np.linspace(.001,60,4000)))
# (2b)
for d in (50,140):
    mp.dps=d; rng=np.random.default_rng(3); w=0
    for n in (4,6,8):
        C=1;c=2;b=10*n*n*c;M=mp.mpf(4*b)**n
        a=[C*mp.expjpi(2*rng.random()) for _ in range(n-1)]+[1]
        s=mp.mpf(4*b*4**(1/n)*3)*mp.expj(mp.mpf(1)/(16*n*n)); Y=s**n
        for j in range(1,n,2):
            h=mp.mpf(10)**(-20 if d>100 else -15); ap=list(a);am=list(a);ap[j-1]+=h;am[j-1]-=h
            D=(v.A_slow(n,ap,Y,M)-v.A_slow(n,am,Y,M))/(2*h)/s**(n+j-2);k=mp.mpf(v.kappa(n,j).numerator)/v.kappa(n,j).denominator
            bd=mp.mpf('0.82')*b/abs(s)+abs(k)*(4*b/abs(s))**(n+j-2); print(d,n,j,mp.nstr(D,6),mp.nstr(k,6),mp.nstr(abs(D-k)/bd,4))
# (3)
rng=np.random.default_rng(5)
for _ in range(8):
    n=int(rng.choice([4,6])); a=list(rng.uniform(-1,1,n-1))+[1.0]; Y=float(rng.uniform(.3,1.5)); o=[]
    for d in (1e-2,1e-3,1e-4):
        hp,h0,hm=v.arc(a,Y+d),v.arc(a,Y),v.arc(a,Y-d)
        o.append('%.1e'%((hp[0]**2-hm[0]**2)/((Y+d)**2-(Y-d)**2)*math.exp(h0[1])-1))
    print(n,round(Y,3),o)
E
python3 -I scratch/diag.py

description:
Diagnose the three failing checks
````

### TOOL RESULT  2027-01-01T06:28:45

````
50 713
100 0
50 4 1 (-1.31582 - 0.000369665j) -1.33333 0.2663
50 4 3 (0.799447 - 7.57644e-5j) 0.8 0.01142
50 6 1 (-3.59531 - 1.99936e-6j) -3.6 0.07964
50 6 3 (-0.857016 + 7.64199e-5j) -0.857143 0.002732
50 6 5 (0.666675 + 1.94111e-5j) 0.666667 0.000388
50 8 1 (-5.71351 - 2.35003e-5j) -5.71429 0.01328
50 8 3 (-2.66664 - 6.8479e-5j) -2.66667 0.001258
50 8 5 (-0.727276 - 5.45914e-5j) -0.727273 0.0009521
50 8 7 (0.615384 - 9.09773e-6j) 0.615385 0.0001589
140 4 1 (-1.31582 - 0.000369665j) -1.33333 0.2663
140 4 3 (0.799447 - 7.57644e-5j) 0.8 0.01142
140 6 1 (-3.59531 - 1.99936e-6j) -3.6 0.07964
140 6 3 (-0.857016 + 7.64199e-5j) -0.857143 0.002732
140 6 5 (0.666675 + 1.94111e-5j) 0.666667 0.000388
140 8 1 (-5.71351 - 2.34977e-5j) -5.71429 0.01332
140 8 3 (-2.66664 - 6.8479e-5j) -2.66667 0.001258
140 8 5 (-0.727276 - 5.45914e-5j) -0.727273 0.0009521
140 8 7 (0.615384 - 9.09773e-6j) 0.615385 0.0001589
6 0.79 ['7.2e-04', '7.2e-06', '7.0e-08']
6 0.822 ['1.3e-03', '-2.6e-05', '-4.1e-04']
4 0.892 ['4.9e-06', '4.8e-08', '-6.0e-10']
6 0.377 ['3.3e-04', '3.3e-06', '6.5e-08']
4 1.347 ['2.6e-04', '3.0e-06', '-2.0e-07']
6 0.544 ['2.5e-03', '2.5e-05', '1.3e-05']
6 1.259 ['7.2e-04', '7.4e-06', '1.1e-05']
4 0.908 ['4.5e-04', '3.8e-06', '1.6e-08']
````

### TOOL CALL Bash  2027-01-01T06:28:56

````
command:
cd /WORK; python3 -I - <<'E'
p='out/verify.py'; t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)>=1,a
    t=t.replace(a,b)
r("if abs(d) < mp.mpf(10)**(-46)*abs(x): break","if abs(d) < mp.mpf(10)**(6-mp.mp.dps)*abs(x): break")
r('between the slow points, closed form, 50 digits."""','between the slow points, closed form, 140 digits."""')
r("    worst = wneg = 0\n","    worst = wneg = 0; mp.mp.dps = 140\n")
r("h = mp.mpf(10)**(-15); ap","h = mp.mpf(10)**(-20); ap")
r("    good &= worst <= 1; NEG","    mp.mp.dps = 50; good &= worst <= 1; NEG")
r("    # log coth(d/2) >= 2 exp(-d)\n","    # log coth(d/2) >= 2 exp(-d), 100 digits\n    mp.mp.dps = 100\n")
r("    # growth and zeros: products","    mp.mp.dps = 50\n    # growth and zeros: products")
r("def arc(a, Y, full=False):","def arc(a, Y, method='LSODA', rtol=1e-10):")
r("method='LSODA', rtol=1e-10, atol=1e-12","method=method, rtol=rtol, atol=rtol/100")
r("Y = float(rng.uniform(0.3, 1.5)); d = 1e-3","Y = float(rng.uniform(0.3, 1.5)); d = 1e-4")
r("hp, h0, hm = arc(a, Y+d), arc(a, Y), arc(a, Y-d)","hp, h0, hm = (arc(a, v, 'DOP853', 1e-12) for v in (Y+d, Y, Y-d))")
r("good &= w < 1e-4","good &= w < 1e-5")
r("good = True; worst = 9; found","good = True; worst = math.inf; found")
open(p,'w').write(t)
E
cd out; time timeout 900 python3 -I verify.py 2>&1 | tail -40

description:
Fix test precision and rerun the checker
````

### TOOL CALL WebSearch  2027-01-01T06:28:57

````
query:
explicit upper bound number of limit cycles Liénard equation even degree coefficients bound Ilyashenko Panov Kolutsky node case effective

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T06:28:58

````
query:
doctoral thesis limit cycles Liénard equations even degree large amplitude limit cycles explicit radius Caubergh Dumortier

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T06:28:58

````
query:
effective version uniform bound planar polynomial limit cycles explicit formula B(d) Liénard 2026 github.io OR zenodo

mode:
extended
````

### TOOL RESULT  2027-01-01T06:29:06

````
n=4 C=0: ln ln ln N <= 6.489e+32, allowed 2.815e+38, ln Y_0 <= 3.245e+32
   n=6 C=1: ln ln ln N <= 3.157e+53, allowed 2.704e+69, ln Y_0 <= 1.578e+53
   3192 interval inequalities on 152 pairs (n, C)
CLAIM 1: PASS  explicit constants: ln ln ln of the count is at most (100 n^2 (C+1))^(3n) on the grid (interval arithmetic)
   Lemma 5, 12 complex samples: max |R|/(6n(1+log|s|)) = 0.024
   Lemma 6: max |dA/da_j / s^(n+j-2) - kappa_j| / bound = 0.01047, with a wrong kappa_j: 261.0
CLAIM 2: PASS  large cycles: kappa_j identity (exact), Lemmas 4 to 6 on samples (numerical test)
   node samples with a_1 >= 1: 12, min h_-(Y*)/r_1 = 15.652 (proof.md: at least 1.6)
   derivative identity dH/dV = exp(-I): largest relative error 2.7e-07
CLAIM 3: PASS  node case: threshold lemma and derivative identity on samples (numerical test)
   min of -G_j(0) over the samples = 1.4174
   sup |Delta|/eps on (0, 0.4] for 6 directions and eps = 0.1, 0.01, 0.001: min 0.1221
CLAIM 4: PASS  near the centre: lower bound for the displacement on samples (numerical test)
   division-derivation samples: largest (zeros - (l-1)) = 0
CLAIM 5: PASS  zero-counting lemmas on samples (numerical test)
negative controls rejected: 4 of 4
ALL PASS

real	0m9.883s
user	0m9.821s
sys	0m0.055s
````

### TOOL RESULT  2027-01-01T06:29:11

````
Web search results for query: "explicit upper bound number of limit cycles Liénard equation even degree coefficients bound Ilyashenko Panov Kolutsky node case effective"

Links: [{"title":"Mathematics > Dynamical Systems","url":"https://arxiv.org/abs/0911.3516v1"},{"title":"One Upper Estimate on the Number of Limit Cycles of Even Degree Li\\'enard Equations in the Focus Case","url":"https://arxiv.org/pdf/0911.3516"},{"title":"imath.kiev.ua","url":"https://www.imath.kiev.ua/~congress2009/Abstracts/Kolutsky.pdf"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2101.03874"},{"title":"ddd.uab.cat","url":"https://ddd.uab.cat/pub/artpub/2021/257101/GasGia2021.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/chao-dyn/9705006"},{"title":"s40590 022 00433 8","url":"https://link.springer.com/10.1007/s40590-022-00433-8"},{"title":"pubmed.gov","url":"https://www.pubmed.gov/25679701/"},{"title":"eprints.lancs.ac.uk","url":"https://eprints.lancs.ac.uk/73360/1/PRE2015MaximumAmplitudeTurner.pdf"},{"title":"On the determination of exact number of limit cycles in Lienard Systems","url":"https://arxiv.org/pdf/1008.2372"}]

I ran one search. It turned up a direct match for the focus case but nothing on the node case.

- **Kolutsky's focus-case bound:** Kolutsky gives an explicit upper bound on limit cycles for even-degree Liénard equations when the origin is a focus. Its estimate, a triple exponential in n, depends on four parameters: n, C, a1, and R. Here R bounds the neighborhood of the origin, and C bounds the coefficients. The paper is on arXiv (0911.3516) and was published in J. Dyn. Control Syst. 17(2), 2011.
- **Node case:** The paper's parameter 2 - |a1| stands the distance from the equation linearization to the node case in the space of parameters. That suggests the node case is handled through this distance, but the search results don't state whether the bound is explicit or effective there. I couldn't confirm that from these results.
- **Related prior work:** Ilyashenko and Panov (2001) gave explicit bounds for odd degree. Caubergh and Dumortier (2008) gave explicit estimates for large-amplitude cycles in the even-degree case, with at most l cycles outside a ball of radius R. In 2008 M. Caubergh and F. Dumortier give explicit upper estimates for large amplitude limit cycles of even degree (n = 2l) Liénard equations.

For the node-case question, I'd check the full Kolutsky paper (arXiv 0911.3516) and the Caubergh–Dumortier paper directly.


````

### TOOL RESULT  2027-01-01T06:29:12

````
Web search results for query: "doctoral thesis limit cycles Liénard equations even degree large amplitude limit cycles explicit radius Caubergh Dumortier"

Links: [{"title":"Please use this identifier to cite or link to this item:","url":"https://documentserver.uhasselt.be/handle/1942/8263"},{"title":"Please use this identifier to cite or link to this item:","url":"https://documentserver.uhasselt.be/handle/1942/8263?mode=full"},{"title":"ddd.uab.cat","url":"https://ddd.uab.cat/pub/artpub/2012/228095/Cau2012.pdf"},{"title":"One Upper Estimate on the Number of Limit Cycles of Even Degree Li\\'enard Equations in the Focus Case","url":"https://arxiv.org/pdf/0911.3516"},{"title":"uhasselt.be","url":"https://documentserver.uhasselt.be/bitstream/1942/8790/1/Magdalena%20Caubergh.pdf"},{"title":"Hilbert's 16th problem for classical Liénard equations of even degree","url":"https://portal.mardi4nfdi.de/wiki/Publication:2480290"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0110132"},{"title":"Mathematics > Dynamical Systems","url":"https://arxiv.org/abs/0911.3516v1"},{"title":"On Periodic Solutions Of Lienard Equations","url":"https://arxiv.org/pdf/math/0409594"},{"title":"rp 2008 16","url":"https://ime.unicamp.br/sites/default/files/pesquisa/relatorios/rp-2008-16.pdf"}]

The search did not turn up a doctoral thesis on this topic. The closest match is a 2008 paper, and the thesis I found is on a different subject.

- **The even-degree result is a journal paper, not a thesis.** Caubergh and Dumortier's "Hilbert's 16th problem for classical Liénard equations of even degree" appeared in the *Journal of Differential Equations* in 2008 (vol. 244, pp. 1359–1394). The authors prove that the number of limit cycles is uniformly bounded when f is restricted to a compact set of polynomials of degree exactly 2l - 1. The large amplitude limit cycles are the main concern, and they show there are at most l of them.
- **On "explicit radius":** The theorem as quoted in a later arXiv paper says there is some R > 0 such that any system of this form with F in the compact set has at most l limit cycles meeting the region outside the ball of radius R. The radius is stated as existing, not given in closed form, so I could not confirm an explicit value from these results.
- **Thesis mismatch:** Magdalena Caubergh's doctoral thesis (Hasselt, 2004, supervised by Dumortier) is titled *Limit Cycles near Vector Fields of Center Type*. It covers cyclicity and bifurcations near center-type vector fields, not large-amplitude cycles of Liénard equations. The thesis was defended for the degree of Doctor in de Wetenschappen, in mathematics.
- **Related work:** A later arXiv paper gives an explicit upper bound for limit cycles of even-degree Liénard equations in the focus case, which is a separate result from the 2008 paper. It treats the Liénard equation when its unique singular point at the origin is a focus.

If you need the explicit radius, the 2008 JDE paper itself is the place to look. I could not access its full text here.


````

### TOOL RESULT  2027-01-01T06:29:12

````
Web search results for query: "effective version uniform bound planar polynomial limit cycles explicit formula B(d) Liénard 2026 github.io OR zenodo"

Links: [{"title":"Uniqueness and stability of limit cycles in planar piecewise linear differential systems without sliding region","url":"https://arxiv.org/html/2207.14634"},{"title":"Bounds on the maximum number of limit cyclesof piecewise linear Liénard systems II. The discontinuous case","url":"https://arxiv.org/html/2610.11916"},{"title":"Bounds on the maximum number of limit cycles of piecewise linear Lienard systems II. The discontinuous case","url":"https://arxiv.org/pdf/2610.11916"},{"title":"Effectiveness of the Bendixson-Dulac theorem","url":"https://arxiv.org/pdf/2101.03874"},{"title":"Upper bounds for the number of limit cycles of some planar polynomial differential systems","url":"https://arxiv.org/pdf/0803.2209"},{"title":"Uniform bounds for planar polynomial limit cycles","url":"https://raw.githubusercontent.com/openai/math/main/preprints/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026.pdf"},{"title":"Hilbert's sixteenth problem: uniform bounds for limit cycles","url":"https://thsis.org/ledger/openai-math-143"},{"title":"Hilbert's 16th problem: uniform limit-cycle bound claimed (OpenAI)","url":"https://postcutoff.com/e/2026-10-06-openai-hilbert-sixteenth-uniform-limit-cycle-bound-claim/"},{"title":"Uniform upper bound for the number of limit cycles of planar piecewise linear differential systems with two zones separated by a straight line","url":"https://arxiv.org/pdf/2210.12125"}]

The search found a recent preprint that matches your B(d) question, but none of the results give an effective formula, and I found no github.io or zenodo pages.

- **Uniform bound, non-effective:** An OpenAI-released preprint, "Uniform bounds for planar polynomial limit cycles" (dated 24 Sept 2026), claims that for each degree d there is a finite B(d) bounding the limit cycles of any planar polynomial field of degree at most d. For each integer d ≥1, there is a finite nonnegative integer B(d) such that every real planar polynomial vector field of degree at most d has at most B(d) limit cycles in the whole plane. The same preprint states that it does not furnish an effective formula for B(d).
- **Secondary report:** A postcutoff.com write-up of that preprint says of the bound: The bound is not effective. The preprint is hosted on GitHub (github.com/openai/math), not on github.io or Zenodo, and the source's own summary is the only confirmation of its status I found.
- **Liénard case:** A companion preprint on quintic Liénard systems is reported to show that every classical Liénard system with F an arbitrary real polynomial of degree at most five has at most two geometrically distinct isolated periodic orbits, and the bound is attained.
- **Piecewise-linear results (different setting):** Several arXiv papers on piecewise-linear Liénard systems give explicit or optimal bounds, but these are not polynomial-vector-field results. For example, one gives the uniform upper bound 2^(224(m+1)^2) for the total number of crossing, grazing, sliding, and composite limit cycles.

Bottom line: the only source I found claiming a uniform B(d) for general planar polynomial fields is the 2026 OpenAI preprint, and it explicitly gives no effective formula. If you need an effective B(d), that would need a separate source, and the search did not turn one up.


````

### TOOL CALL Bash  2027-01-01T06:30:20

````
command:
cd /WORK; python3 -I - <<'E'
p='out/verify.py'; t=open(p).read()
a="    return bool(good)\n\n# ------------------------------------------------------------------ arcs"
assert a in t
t=t.replace(a,"""    # the real flow at moderate height: (I[F]-I[F(-x)])/(a_j s^(n+j-2)) against 2 kappa_j, with Richardson in 1/s^2
    w = 0
    for n, j in ((4, 1), (4, 3), (6, 1), (6, 3), (6, 5)):
        v = []
        for s in (4.0, 8.0):
            a = [0.0]*n; a[-1] = 1.0; a[j-1] = 0.01; m = list(a); m[j-1] = -0.01
            v.append((arc(a, s**n)[1]-arc(m, s**n)[1])/(0.01*s**(n+j-2)))
        k2 = float(2*kappa(n, j)); w = max(w, abs(v[1]/k2-1)); good &= abs(v[1]/k2-1) < 0.05 and abs(v[1]-k2) <= abs(v[0]-k2)+1e-3
    print('   real flow at s = 8: largest relative distance of Psi/(a_j s^(n+j-2)) to 2 kappa_j = %.4f' % w)
"""+a)
open(p,'w').write(t.replace(", with Richardson in 1/s^2",", at s = 4 and s = 8"))
E
cd out; python3 -I verify.py > check_output.txt 2>&1; echo rc $?; grep -n "real flow\|CLAIM\|ALL\|control" check_output.txt
cd ..; for i in 0911.3516; do timeout 200 python3 -I ../..//TOOLS/list_citing.py $i --grep explicit,even,node,Liénard,Lienard 2>&1 | cut -c1-200 | tail -15; done; python3 -I ../..//TOOLS/list_issues.py PC-10751 | head -5; date -u

description:
Add real-flow test, rerun checker, search citing papers and issues
````

### TOOL RESULT  2027-01-01T06:30:27

````
rc 1
4:CLAIM 1: PASS  explicit constants: ln ln ln of the count is at most (100 n^2 (C+1))^(3n) on the grid (interval arithmetic)
== public issues that name 0911.3516: 0
== papers that cite 0911.3516: 4, 4 with explicit/even/node/liénard/lienard
  2022-05-12  Non-existence and uniqueness of limit cycles in a class of generalized Liénard equations  10.1007/s40590-022-00433-8
  2015-04-01  Limit Cycles of a Class of Generalized Liénard Polynomial Equations  10.1007/S10883-014-9253-4
  2014-12-02  Limit Cycles of a Class of Generalized Liénard Polynomial Equations  10.1007/s10883-014-9253-4
  2012-02-16  Hilbert’s Sixteenth Problem for Polynomial Liénard Equations  10.1007/s12346-012-0068-y
0 issue(s) name PC-10751
Fri Jan  1 06:30:27 UTC 2027
````

### TOOL CALL Bash  2027-01-01T06:30:31

````
command:
cd /WORK; tail -5 out/check_output.txt; cat > scratch/rf.py <<'E'
import importlib.util
sp=importlib.util.spec_from_file_location('v','out/verify.py'); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
for n,j in ((4,1),(4,3),(6,1),(6,3),(6,5)):
  for s in (3.,4.,5.,6.,8.):
    for meth in ('LSODA','Radau'):
      a=[0.]*n;a[-1]=1.;a[j-1]=.01;m=list(a);m[j-1]=-.01
      r1=v.arc(a,s**n,meth);r2=v.arc(m,s**n,meth)
      print(n,j,s,meth,None if None in(r1,r2) else round((r1[1]-r2[1])/(.01*s**(n+j-2)),4),float(2*v.kappa(n,j)))
E
timeout 300 python3 -I scratch/rf.py 2>&1 | tail -52

description:
Diagnose the real-flow test failure
````

### TOOL RESULT  2027-01-01T06:30:51

````
^^^^
  File "/WORK/out/verify.py", line 208, in claim2
    v.append((arc(a, s**n)[1]-arc(m, s**n)[1])/(0.01*s**(n+j-2)))
              ~~~~~~~~~~~~^^^
TypeError: 'NoneType' object is not subscriptable
/PYTHON/lib/python3.12/site-packages/scipy/integrate/_ivp/common.py:378: RuntimeWarning: overflow encountered in multiply
  factor[max_diff < NUM_JAC_DIFF_SMALL * scale] *= NUM_JAC_FACTOR_INCREASE
4 1 3.0 LSODA -2.6325 -2.6666666666666665
4 1 3.0 Radau -2.6325 -2.6666666666666665
4 1 4.0 LSODA -2.6529 -2.6666666666666665
4 1 4.0 Radau -2.6529 -2.6666666666666665
4 1 5.0 LSODA -2.6597 -2.6666666666666665
4 1 5.0 Radau -2.6597 -2.6666666666666665
4 1 6.0 LSODA -2.6627 -2.6666666666666665
4 1 6.0 Radau -2.6627 -2.6666666666666665
4 1 8.0 LSODA -2.665 -2.6666666666666665
4 1 8.0 Radau -2.665 -2.6666666666666665
4 3 3.0 LSODA 1.6005 1.6
4 3 3.0 Radau 1.6005 1.6
4 3 4.0 LSODA 1.6 1.6
4 3 4.0 Radau 1.6 1.6
4 3 5.0 LSODA 1.6 1.6
4 3 5.0 Radau 1.6 1.6
4 3 6.0 LSODA 1.6 1.6
4 3 6.0 Radau 1.6 1.6
4 3 8.0 LSODA 1.6 1.6
4 3 8.0 Radau 1.6 1.6
6 1 3.0 LSODA -7.1935 -7.2
6 1 3.0 Radau -7.1936 -7.2
6 1 4.0 LSODA -7.1985 -7.2
6 1 4.0 Radau -7.1985 -7.2
6 1 5.0 LSODA -7.1995 -7.2
6 1 5.0 Radau -7.1995 -7.2
6 1 6.0 LSODA -7.1995 -7.2
6 1 6.0 Radau -7.1998 -7.2
6 1 8.0 LSODA None -7.2
6 1 8.0 Radau None -7.2
6 3 3.0 LSODA -1.7141 -1.7142857142857142
6 3 3.0 Radau -1.7141 -1.7142857142857142
6 3 4.0 LSODA -1.7143 -1.7142857142857142
6 3 4.0 Radau -1.7143 -1.7142857142857142
6 3 5.0 LSODA -1.7143 -1.7142857142857142
6 3 5.0 Radau -1.7143 -1.7142857142857142
6 3 6.0 LSODA -1.7143 -1.7142857142857142
6 3 6.0 Radau -1.7143 -1.7142857142857142
6 3 8.0 LSODA None -1.7142857142857142
6 3 8.0 Radau None -1.7142857142857142
6 5 3.0 LSODA 1.3333 1.3333333333333333
6 5 3.0 Radau 1.3333 1.3333333333333333
6 5 4.0 LSODA 1.3333 1.3333333333333333
6 5 4.0 Radau 1.3333 1.3333333333333333
6 5 5.0 LSODA 1.3333 1.3333333333333333
6 5 5.0 Radau 1.3333 1.3333333333333333
6 5 6.0 LSODA 1.3333 1.3333333333333333
6 5 6.0 Radau 1.3333 1.3333333333333333
6 5 8.0 LSODA None 1.3333333333333333
6 5 8.0 Radau None 1.3333333333333333
````

### TOOL CALL Bash  2027-01-01T06:33:39

````
command:
cd /WORK; sed -i 's/for s in (4.0, 8.0):/for s in (3.0, 6.0):/; s/at s = 4 and s = 8/at s = 3 and s = 6/; s/real flow at s = 8:/real flow at s = 6:/' out/verify.py
cat > out/proof.md <<'E'
# An explicit limit-cycle bound for even-degree Liénard systems

## 1. Statement

Let $n\ge 2$ be even, $C\ge 0$ real, and
$F(x)=x^n+a_{n-1}x^{n-1}+\dots+a_1x$ with real $a_i$, $|a_i|\le C$. We study

(1) $\dot x=y-F(x),\quad \dot y=-x$.

The system $\dot x=-y+F(x),\ \dot y=x$ of the question is (1) with time reversed, so it has the same closed orbits. A limit cycle is a closed orbit that is isolated among closed orbits. Put $Q(n,C)=(100\,n^2(C+1))^{3n}$.

**Theorem 1.** System (1) has at most $B(n,C)=\exp(\exp(\exp(Q(n,C))))$ limit cycles in the whole plane.

**Theorem 2.** If $n\ge4$, at most $n/2$ limit cycles of (1) meet the outside of the disc of radius $R(n,C)=\exp(Q(n,C))$ around the origin.

There is no condition on $a_1$. Focus, centre and node are all covered.

**Notation used everywhere for $n\ge 4$.**
$l=n/2$, $c=C+1\ge1$, $b=10n^2c\ge160$, $M=(4b)^n$, $r_1=1/(8c)$, $\psi=\frac1{2n}$, $\alpha=\frac1{8n}$, $\theta_Y=\frac1{16n}$.
$P(x)=F(x)-x^n$, $k(x)=F'(x)/x$, $F^-(x)=F(-x)$, $B_r$ is the open disc of radius $r$ around the origin. $n$ is even, so $F^-$ has the same form as $F$, with $a_j$ replaced by $(-1)^ja_j$. $\log$ is the natural logarithm. Numerical constants are rounded in the safe direction, and `verify.py` rechecks the chain of constants in interval arithmetic on a grid.

**The case $n=2$.** Multiply (1) by $e^{-2y}$. The divergence of the product is $e^{-2y}(-2x-a_1+2x)=-a_1e^{-2y}$. If $a_1\ne0$, Green's formula excludes closed orbits. If $a_1=0$, then $F$ is even, the reflection $(x,y,t)\to(-x,y,-t)$ preserves (1), and the argument at the start of Section 8 shows that no closed orbit is isolated. So there are no limit cycles. From now on $n\ge4$.

**Reduction.** The map $(x,y,t)\to(-x,y,-t)$ turns (1) for $F$ into (1) for $F^-$. So we may assume $a_1\ge0$.

## 2. Arcs, return functions, and two general lemmas

For $Y>0$ the *right arc* of $F$ from $(0,Y)$ is the forward orbit from $(0,Y)$ as long as $x>0$.

**Lemma 1.** Let $F$ be as above.
(a) On a right arc $y$ decreases strictly. The arc either reaches the $y$-axis at a point $(0,-h)$ with $h>0$, or tends to the origin. Once $\dot x<0$ on the arc, $\dot x<0$ until the exit.
(b) On the arc $x\le X(Y):=\max(b,1.03\,Y^{1/n})$, and $h\le b^n+X(Y)$. For an orbit in $x>0$ that starts at a point where $0<y\le M$ and $0<x\le4.1b$ one has $x\le 4.1b$ and $h\le b^n+4.1b$.
(c) Let $0<\sigma\le1$, and suppose that an orbit in $x>0$ starts at height $y_0>0$, with $x=0$ or with $x\ge\sigma/(8c)$ at the start, exits at $(0,-h)$, and stays outside $B_\sigma$. Then its time length is at most $1+8c(y_0+h)/\sigma$.

*Proof.* First, for every complex polynomial with $|a_i|\le c$ $(i<n)$ and every complex $x$,

(2) $|P(x)|\le\frac1{10n}\max(|x|,b)^n$, and $|P(x)|\le \frac{b}{10n}|x|^{n-1}$ if $|x|\ge1$.

Indeed $|P(x)|\le c\sum_{i<n}|x|^i\le c(n-1)|x|^{n-1}$ for $|x|\ge1$, and $c(n-1)\le b/(10n)$. For $|x|\le b$ use $|P(x)|\le c(n-1)b^{n-1}$.

(a) $\dot y=-x<0$. By (2) $F(x)\to\infty$ as $x\to\infty$, and $y\le Y$, so $x$ is bounded. Let $-m=\min_{x\ge0}F\le 0$. If $y<-m-1$ then $\dot x<-1$, so the arc exits in finite time. If the arc does not exit, it is therefore bounded and $y$ converges. Its limit set is invariant with constant $y$, so $x=0$ on it, and the limit set is an equilibrium, the origin. At an exit $\dot x=y\le0$, and $y\ne0$ because the origin is an equilibrium. At a point of $x>0$ with $\dot x=0$ we have $\ddot x=\dot y=-x<0$. So $\dot x$ changes sign at most once, from $+$ to $-$.

(b) At the largest $x$ of an arc from $(0,Y)$ we have $F(x)=y\le Y$. If $x\ge b$, (2) gives $x^n(1-\frac1{40})\le Y$. For an orbit from height at most $M$: $\dot x=y-F(x)<0$ whenever $x\ge4.1b$, because then $F(x)\ge0.97(4.1b)^n>M$. Next, $m\le b^n/(10n)$ by (2). Put $p=-m-y$. While $p\ge0$ we have $\dot x\le-p$ and $\dot p=x$, so $x\dot x+p\dot p\le0$, and $p$ never exceeds the value of $x$ at the level $y=-m$. Hence $h\le m+\max x$.

(c) Put $\omega=\sigma/(8c)\le1/8$. For $0\le x\le\omega$ we have $|F(x)|\le cx/(1-x)\le\sigma/7$. Where $x<\omega$ and $r\ge\sigma$ we have $|y|\ge0.99\sigma$, hence $|\dot x|\ge\sigma/2$ and $\dot x$ has the sign of $y$. So an orbit that starts on the axis leaves the strip $x<\omega$ within time $2\omega/\sigma$. It can enter the strip again only with $\dot x\le0$, that is with $y<0$, and then it exits within time $2\omega/\sigma$. An orbit that starts with $x\ge\omega$ has only the second passage. Both passages take at most $4\omega/\sigma\le1/2$. Where $x\ge\omega$, $y$ decreases at rate at least $\omega$, which takes time at most $(y_0+h)/\omega$. $\square$

When the arc exits we write $h=h_F(Y)$, $H=h^2/2$, $V=Y^2/2$ and $I_F(Y)=\int F'(x)\,dt$ over the arc.

**Variation formula.** For a smooth family $F_\varepsilon$ and start points $(0,Y(\varepsilon))$, let $\delta$ denote the derivative in $\varepsilon$. For $f=(y-F,-x)$ and $z=(x,y)$ one has $\frac{d}{dt}(f\wedge\delta z)=-F'(x)\,f\wedge\delta z+f\wedge\delta f$ with $\delta f=(-\delta F,0)$ and $f\wedge\delta f=-x\,\delta F$. At the start $f\wedge\delta z=Y\delta Y$. At the exit $f=(-h,0)$ and $f\wedge\delta z=-h\,\delta y=h\,\delta h$, where a shift along $f$ does not matter. Hence, with $T$ the exit time,

(3) $\delta H=e^{-I_F}\,\delta V-\int_0^T e^{-\int_t^TF'(x)dt'}\,x\,\delta F(x)\,dt$.

In particular $dH/dV=e^{-I_F(Y)}>0$.

**Closed orbits.** A closed orbit surrounds the only equilibrium, the origin, so it meets the positive $y$-axis. On that half-axis $\dot x=y>0$. The orbit follows a right arc to $(0,-h)$ and then an arc in $x<0$. By the reflection, the arc in $x<0$ traversed backward is a right arc of $F^-$. As $h$ increases strictly with $Y$, the return map on the half-axis is increasing, and a closed orbit meets the half-axis exactly once. So closed orbits correspond to the zeros of

(4) $\Delta(Y)=h_F(Y)-h_{F^-}(Y)$,

on the set of $Y>0$ where both arcs exit. Limit cycles correspond to isolated zeros.

**Lemma 2 (complex extension).** Let $A\ge1$, $X\ge1$, $0<\sigma\le1$, $T>0$. Let $G(x)=\sum_{i=1}^na_ix^i$ with real $|a_i|\le A$. Let $z(t)=(x(t),y(t))$, $0\le t\le T$, be a real solution of $\dot x=y-G(x),\dot y=-x$ with $0<x\le X$ for $0<t<T$, with $x(0)\ge0$ and $y(0)>0$, and with $z(T)=(0,-h)$, $h\ge\sigma$. Suppose $|y|\ge\sigma/2$ wherever $0\le x\le\sigma/(8A)$ on it. Put
$\Lambda=2An^2(X+1)^n$, $\eta=\sigma/(8A)$, $\delta=\frac\eta2e^{-\Lambda T}$.
Then the exit height $h$ and the integral $J=\int G'(x)dt$ up to the exit extend to holomorphic functions $h',J'$ of the complex start point $z_0'$ and the complex coefficients $a'$ in the polydisc $|z_0'-z(0)|<\delta$ (maximum norm), $|a_i'-a_i|<\delta$. There $|h'-h|\le2\eta$ and $|J'|\le\Lambda(T+1)$. At real points with $x'(0)\ge 0$ (and $x'(0)=0$ if $x(0)=0$) they are the true values.

*Proof.* Let $z'$ be the solution with data $z_0',a'$, and $D=|z'-z|$ in the maximum norm. Note $|a_i'|\le2A$. As long as $D\le1$, the mean value theorem on the segment from $z$ to $z'$ gives $D'\le\Lambda D+\delta\Lambda$, because $1+\sup_{|x|\le X+1}|G_{a'}'|\le1+2A\frac{n(n+1)}2(X+1)^{n-1}\le\Lambda$ and $\sum_{i\le n}X^i\le nX^n\le\Lambda$. So $D(t)\le2\delta e^{\Lambda T}-\delta<\eta$, which is less than 1, and the solution exists on $[0,T]$. Put $(x',y')=z'(T)$. Then $|x'|<\eta$ and $|y'+h|<\eta$. On $|x|\le\eta\le1/8$ we have $|G_{a'}(x)|\le2A\eta\cdot\frac87\le0.3\sigma$. Solve $dy/dx=-x/(y-G_{a'}(x))$ along the segment from $x'$ to $0$. While $|y+h|\le2\eta\le\sigma/4$ we have $|y-G_{a'}|\ge0.45\sigma$, so $y$ changes by at most $\eta\cdot\eta/(0.45\sigma)\le0.28\eta$. So the solution reaches $x=0$ with $|y+h|\le1.28\eta$. Define $-h'$ as this end value, and $J'=\int_0^TG_{a'}'(x')dt+\int_{x'}^0\frac{G_{a'}'(x)dx}{y-G_{a'}(x)}$. Solutions of analytic differential equations depend holomorphically on start data and parameters, so $h'$ and $J'$ are holomorphic. Also $|J'|\le\Lambda T+\Lambda\eta/(0.45\sigma)\le\Lambda(T+1)$.

For real data, $z'$ cannot leave $x>0$ where $y'>0$, since $\dot x=y$ on the axis. Where $x'\le\eta$ and $y'<0$, $\dot x'<0$ by the bound $|y'|\ge\sigma/2-\eta>0.3\sigma$. So the crossing of the axis is unique, it lies on the orbit piece $|x|\le\eta$ just described, and $h'$, $J'$ are the true values. $\square$

If $r\ge\sigma$ along $z$, the condition $|y|\ge\sigma/2$ for $x\le\sigma/(8A)$ holds. When two polydiscs of Lemma 2 with real centres overlap, their intersection is convex and contains real points with a real neighbourhood, and there both extensions are the true values. So the extensions agree, and together they define one holomorphic function on the union.

## 3. The part of a large arc above the level M

Here the coefficients are complex: $|a_i|\le c$ for $i<n$ and $a_n=1$. Let
$D=\{Y\in\mathbb C:\ |\arg Y|\le\theta_Y,\ |Y|\ge4M\}$.
For $Y\in D$ put $L=|Y-M|$, $\nu=(Y-M)/L$ and $y(\tau)=Y-\nu\tau$, $0\le\tau\le L$. This is the segment from $Y$ to $M$. With $w=x^2/2$ the equation $dx/dy=(F(x)-y)/x$ becomes

(5) $\frac{dw}{d\tau}=\nu\,(y(\tau)-F(x)),\quad x=\sqrt{2w},\quad w(0)=0$,

with the principal root. For real data this is the real arc, parametrised by $y$.

**Facts about the path.** $|\arg y(\tau)|\le\theta_Y$ and $|y(\tau)|\ge\mathrm{Re}\,y(\tau)\ge M$, because $\mathrm{Re}\,Y>M$. Also $|\arg\nu|\le\alpha$, since $\tan|\arg(Y-M)|\le\tan\theta_Y/(1-\frac1{4\cos\theta_Y})\le\tan2\theta_Y$. Moreover $\frac{d|y|}{d\tau}=-\cos(\arg\nu-\arg y)\in[-1,-0.998]$, and $L\ge|Y|-M\ge\frac34|Y|$.

**Lemma 3 (slow branch).** For $|\arg y|\le\theta_Y$, $|y|\ge M$ there is exactly one root $x_s(y)$ of $F(x)=y$ with $|x_sy^{-1/n}-1|<\rho:=\frac b{4n^2|y|^{1/n}}\le\frac1{16n^2}$. It is holomorphic in $y$ and in the $a_i$.

*Proof.* On $|\zeta-1|=\rho$ we have $|\zeta^n-1-n(\zeta-1)|\le\frac{n^2\rho^2}2(1+\rho)^n\le0.04\,n\rho$, so $|\zeta^n-1|\ge0.8n\rho=\frac{b}{5n|y|^{1/n}}$. By (2), $|P(y^{1/n}\zeta)|/|y|\le\frac b{10n}|\zeta|^{n-1}|y|^{-1/n}\le\frac{0.102\,b}{n|y|^{1/n}}$. Rouché's theorem compares $F(y^{1/n}\zeta)/y-1$ with $\zeta^n-1$, which has one zero in the disc. Holomorphy follows from the implicit function theorem. $\square$

**Lemma 4.** Let $Y\in D$. Then (5) has a solution on $[0,L]$ with the following properties.
(a) $w\ne0$ and $|\arg w|\le\psi$ for $\tau>0$, and $|x|^n\le4|Y|$.
(b) There is $\tau_1\le0.73|Y|^{\frac2n-1}<1$ with $|x|^n\le|y|/4$ for $\tau\le\tau_1$ and $|x|^n\ge|y|/4$ for $\tau\ge\tau_1$. For $\tau\le\tau_1$: $|F(x)|\le0.26|y|$ and $d|w|/d\tau\ge0.7|y|\ge0.69|Y|$.
(c) For $\tau\ge\tau_1$: $\mathrm{Re}(\nu k(x))\ge0.24\,n|y|^{1-2/n}$.
(d) The end value $x_M:=x(L)$ satisfies $3.9b\le|x_M|\le4.1b$.
(e) $I_{top}(Y,a):=\int_0^L\nu k(x)\,d\tau$ converges and $\mathrm{Re}\,I_{top}\ge2|Y|$.
(f) $x_M$ and $I_{top}$ are holomorphic in $(Y,a)$, and $\partial x_M/\partial Y=\frac{Y}{x_M}e^{-I_{top}}$. Hence $|\partial x_M/\partial Y|\le e^{-|Y|}$.

For real data, $I_{top}=\int F'(x)dt$ over the part of the arc with $y\ge M$.

*Proof.* *Start.* Let $y=\eta(x,Y,a)$ solve $dy/dx=-x/(y-F(x))$, $\eta(0)=Y$. It is holomorphic near $x=0$ and $\eta=Y-\frac{x^2}{2Y}+O(x^3)$. So $2Y(Y-\eta)=x^2(1+O(x))$, and $v=(2Y(Y-\eta))^{1/2}=x(1+O(x))$ is a local coordinate. Its inverse $x=\mathcal X(v,Y,a)=v+O(v^2)$ is holomorphic. Put $v=(2Y\nu\tau)^{1/2}$ with the principal root. This gives a solution of (5) for small $\tau>0$ with $w=\nu Y\tau(1+o(1))$ and $\arg w\to\arg(\nu Y)$, where $|\arg(\nu Y)|\le\alpha+\theta_Y<\psi$.

*(a)* Suppose $\arg w=\psi$ at some $\tau>0$. Then
$|w|\frac{d\arg w}{d\tau}=\mathrm{Im}\big(e^{-i\psi}\nu(y-x^n-P(x))\big)$.
The angle of $e^{-i\psi}\nu y$ lies in $[-\psi-\alpha-\theta_Y,-\psi+\alpha+\theta_Y]$, so this term contributes at most $-|y|\sin\frac5{16n}$. The angle of $e^{-i\psi}\nu x^n$ is $(l-1)\psi+\arg\nu\in[\psi-\alpha,\frac14]$, as $l\psi=\frac14$ and $l\ge2$, so the second term contributes at most $-|x|^n\sin\frac3{8n}$. Both sines exceed $\sin\frac1{4n}>\frac1{5n}$. By (2) $|P(x)|\le\frac1{10n}(|x|^n+b^n)\le\frac1{10n}(|x|^n+|y|)$. So $\arg w$ decreases strictly there. The case $\arg w=-\psi$ is symmetric. Hence the sector $|\arg w|\le\psi$ is not left as long as $w\ne0$. If $|x|^n\ge4|y|$, then $|w|'=\mathrm{Re}(e^{-i\arg w}\nu(y-F))\le|y|+|P|-|x|^n\cos\frac14\le(0.25+0.04-0.96)|x|^n<0$. So $|x|^n$ never exceeds $4|Y|$. That $w\ne0$ for $\tau>0$ follows from (b), which shows that $|w|$ increases where it is small. Away from $w=0$ equation (5) is regular, so the solution exists up to $\tau=L$.

*(b)* If $|x|^n\le|y|/4$, (2) gives $|F(x)|\le\frac{|y|}4(1+\frac1{40})+\frac{b^n}{40}\le0.26|y|$, as $b^n\le|y|/256$. Hence $d|w|/d\tau\ge|y|(\cos(\psi+\alpha+\theta_Y)-0.26)\ge0.7|y|$. So $|x|^n-|y|/4$ increases strictly wherever it is $\le0$, and it changes sign at most once. While $\tau\le1$ we have $|y|\ge|Y|-1\ge0.99|Y|$ and $|w|\ge0.69|Y|\tau$. As long as the sign has not changed, $|w|\le\frac12(|Y|/4)^{2/n}\le\frac12|Y|^{2/n}$. This gives $\tau_1\le0.73|Y|^{2/n-1}<1<L$.

*(c)* For $\tau\ge\tau_1$ we have $|x|\ge(M/4)^{1/n}\ge4b/\sqrt2\ge2.8b$. Then $xP'(x)$ is at most $(n-1)c\sum_{i<n}|x|^i\le1.01\,nc|x|^{n-1}$. So $k=nx^{n-2}(1+\epsilon)$ with $|\epsilon|\le1.01c/|x|\le0.003$. The angle of $\nu x^{n-2}$ is at most $\alpha+\frac{n-2}2\psi<\frac14$. So $\mathrm{Re}(\nu k)\ge0.96\,n|x|^{n-2}\ge0.96\,n(|y|/4)^{1-2/n}\ge0.24\,n|y|^{1-2/n}$. In the same way, $\mathrm{Re}(\nu k)>0$ whenever $|x|\ge b$, since then $|\epsilon|\le0.01$.

*(d)* Put $q=y-F(x)$. From (5), $\frac{dw}{d\tau}=\nu q$ and

(6) $\frac{dq}{d\tau}=-\nu-\nu k(x)\,q$, so $\frac{d|q|}{d\tau}\le1-\mathrm{Re}(\nu k)|q|$ for almost every $\tau$.

By (b), $|q(\tau_1)|\le1.26|y(\tau_1)|$. By (c) and $|y|^{1-2/n}\ge M^{1/2}$, integration over $[\tau_1,L]$, whose length is at least $0.7|Y|$, gives $|q(L)|\le1.26|Y|e^{-0.67M^{1/2}|Y|}+(0.96M^{1/2})^{-1}\le0.01$. So $|F(x_M)-M|\le0.01$. With $F(x_M)=x_M^n(1+\epsilon')$ and $|\epsilon'|\le0.003$ from (2), $|x_M|^n\in[0.99M,1.01M]$.

*(e)* By (b), $|x|\,d|x|=d|w|\ge0.69|Y|d\tau$ while $|x|\le b$. So the time with $|x|\le b$ is at most $0.73b^2/|Y|$. There $|k(x)|\le\frac c{|x|}+\sum_{i=2}^{n-1}ic\,b^{i-2}+nb^{n-2}\le\frac c{|x|}+1.1\,nb^{n-2}$. Hence $\int|k|d\tau$ over this time is at most $\frac{cb}{0.69|Y|}+\frac{0.81\,nb^n}{|Y|}\le0.01$, as $|Y|\ge4(4b)^n$. This also shows convergence at $\tau=0$. For the other $\tau\le\tau_1$ the real part is positive. By (c) $\mathrm{Re}\,I_{top}\ge0.24n\cdot M^{1/2}\cdot0.7|Y|-0.01\ge2|Y|$.

*(f)* For small $\tau>0$, $x=\mathcal X(v,Y,a)$ is holomorphic in $(y,Y,a)$ near the path point. Along the rest of the path $x\ne0$, so the solution of $dw/dy=F(\sqrt{2w})-y$ extends holomorphically to a neighbourhood of (path piece) × (parameters). For $Y'$ near $Y$ the segment from $Y'$ to $M$ lies, after its start piece, in this neighbourhood, and the start pieces are given by the same $\mathcal X$. So $x_M$ is holomorphic in $(Y,a)$. The same holds for $I_{top}$, whose start piece is $\int_0^x\frac{F'(\xi)d\xi}{\eta(\xi)-F(\xi)}$. Let $z=\partial w/\partial Y$ at fixed $y$. It satisfies $dz/dy=k(x)z$. As $x^2=v^2+O(v^3)$ with $v^2=2Y(Y-y)$ and $\partial v/\partial Y=(2Y-y)/v$, we get $w=Y(Y-y)+O(v^3)$ and $z\to Y$ as $y\to Y$. So $z(M)=Ye^{-I_{top}}$, and $z(M)=x_M\,\partial x_M/\partial Y$. Finally $|Y|e^{-2|Y|}/|x_M|\le e^{-|Y|}$.

Holomorphy is used only in the interior of $D$ and of the coefficient polydisc. For real data $dt=-dy/x=\nu d\tau/x$, which gives the last statement. $\square$

Put $s=Y^{1/n}$ (principal root) and
$\mathcal A(Y,a)=\int_M^Yk(x_s(y))\,dy$, $\mathcal R=I_{top}-\mathcal A$.

**Lemma 5.** For $Y\in D$ and $|a_i|\le c$: $|\mathcal R|\le6n(1+\log|s|)$.

*Proof.* On the path, $\mathcal R=\int_0^L\nu(k(x)-k(x_s))d\tau$ with $x_s=x_s(y(\tau))$. Put $r=|x|$, $r_s=|x_s|\ge0.996|y|^{1/n}\ge3.98b$, $r_m=\max(r,r_s)$ and $S_i=\sum_{p=0}^{i-1}r^pr_s^{i-1-p}$. Then $|x^i-x_s^i|\le|x-x_s|S_i$ and $S_{i}\ge r_mS_{i-1}$. Both $|\arg x|$ and $|\arg x_s|$ are at most $\frac1{4n}$, by Lemma 4(a) and by $|\arg x_s|\le\frac{\theta_Y}n+\frac{1.01}{16n^2}$. So every term of $\sum_px^px_s^{n-1-p}$ has argument at most $\frac14$ in size, and $|x^n-x_s^n|\ge0.96|x-x_s|S_n$. The lower terms of $F$ contribute at most $|x-x_s|\,c\sum_{i<n}S_i\le|x-x_s|S_n\cdot1.01c/r_m\le0.01|x-x_s|S_n$. As $q=F(x_s)-F(x)$,

(7) $|q|\ge0.9\,|x-x_s|\,S_n$.

Next $k(x)-k(x_s)=\sum_{i=3}^{n}ia_i(x^{i-2}-x_s^{i-2})+a_1\big(\frac1x-\frac1{x_s}\big)$. The sum is at most $n|x-x_s|S_{n-2}(1+1.01c/r_m)\le1.01n|x-x_s|S_n/r_s^2\le1.2n|q|/r_s^2$. If $r\ge1$, the last term is at most $c|x-x_s|/r_s\le\frac{c|q|}{0.9S_nr_s}\le0.01|q|/r_s^2$, because $S_n\ge r_s^{n-1}\ge r_s^3$. So with $r_s^{-2}\le1.01|y|^{-2/n}$:
$|k(x)-k(x_s)|\le1.32\,n|q||y|^{-2/n}+c\big(\tfrac1r+1\big)1_{r<1}$.
The time with $r<1$ lies in $[0,\tau_1]$ and $r\,dr\ge0.69|Y|d\tau$ there. So the last part contributes at most $\frac{c}{0.69|Y|}\int_0^1(1+r)dr\le1$.

It remains to bound $\int_0^L|q||y|^{-2/n}d\tau$. On $[0,\tau_1]$ we have $|q|\le1.26|Y|$ and $|y|\ge0.99|Y|$, so this piece is at most $1.26|Y|\cdot1.01|Y|^{-2/n}\cdot0.73|Y|^{2/n-1}\le0.94$. Let $J_1$ be the integral over $[\tau_1,L]$. By Lemma 4(c) and (6), $|q||y|^{-2/n}\le\frac{1}{0.24n}|y|^{-1}(1-\frac{d|q|}{d\tau})$. Integrate by parts, with $\int|y|^{-1}d\tau\le1.003\log\frac{|Y|}M$, $|q(\tau_1)|/|y(\tau_1)|\le1.26$ and $\frac d{d\tau}|y|^{-1}\le|y|^{-2}\le M^{-3/2}|y|^{-2/n}$:
$J_1\le\frac{4.17}n\big(1.003\log\tfrac{|Y|}M+1.26+M^{-3/2}J_1\big)$, so $J_1\le\frac{4.2}n(1.01\log|Y|+1.26)$.
Altogether $|\mathcal R|\le1+1.32n\cdot0.94+1.32\cdot4.2(1.01\,n\log|s|+1.26)\le6n(1+\log|s|)$, as $n\ge4$. $\square$

**Lemma 6.** For $Y$ in the interior of $D$, $|a_i|<c$, $1\le j\le n-1$ and $\kappa_j=\frac{n(j+2-n)}{n+j-2}$:
$\frac{\partial\mathcal A}{\partial a_j}=s^{n+j-2}(\kappa_j+\rho)$ with $|\rho|\le\frac{0.82b}{|s|}+|\kappa_j|\big(\frac{4b}{|s|}\big)^{n+j-2}$.
If $j$ is odd, $\frac12\le|\kappa_j|\le n$.

*Proof.* From $F(x_s)=y$, $\partial x_s/\partial a_j=-x_s^j/F'(x_s)$. As $k'=F''/x-F'/x^2$,
$\frac{\partial}{\partial a_j}k(x_s)=jx_s^{j-2}+k'(x_s)\frac{\partial x_s}{\partial a_j}=x_s^{j-2}\Big(j+1-\frac{x_sF''(x_s)}{F'(x_s)}\Big)$.
Write $F'=x^{n-1}(n+\epsilon_1)$ and $xF''=x^{n-1}(n(n-1)+\epsilon_2)$ with $|\epsilon_1|\le1.01cn/|x|$ and $|\epsilon_2|\le1.01cn^2/|x|$. Then $|\frac{xF''}{F'}-(n-1)|\le\frac{|\epsilon_2|+(n-1)|\epsilon_1|}{n-|\epsilon_1|}\le\frac{2.05cn}{|x|}=\frac{0.205b}{n|x|}$. By Lemma 3, $x_s^{j-2}=y^{(j-2)/n}(1+\epsilon_3)$ with $|\epsilon_3|\le1.1n\cdot\frac{b}{4n^2|y|^{1/n}}$. As $|j+2-n|\le n-1$, the derivative equals $y^{(j-2)/n}(j+2-n+E)$ with $|E|\le(0.275+\frac{0.23}n)\frac b{|y|^{1/n}}\le\frac{0.4b}{|y|^{1/n}}$. Integrate along the segment. The main term gives $\kappa_j(s^{n+j-2}-(4b)^{n+j-2})$. On the segment $|dy|\le1.003\,d|y|$, so the error is at most $0.41b\int_0^{|Y|}u^{(j-3)/n}du=\frac{0.41\,bn}{n+j-3}|s|^{n+j-3}\le0.82b|s|^{n+j-3}$.

If $j$ is odd, $j+2-n$ is odd, so it is not zero, and $\frac n{n+j-2}\ge\frac n{2n-3}>\frac12$. The upper bound holds since $|j+2-n|\le n-3$ for $j=1$, $|j+2-n|\le n-2$ otherwise, and $n+j-2\ge n-1$. $\square$

**Corollary.** Let $a$ be real with $|a_i|\le C$. By Cauchy's estimate in a disc of radius 1 in the variable $a_j$, Lemma 5 gives $|\partial\mathcal R/\partial a_j|\le6n(1+\log|s|)$. So for odd $j$

(8) $\frac{\partial I_{top}}{\partial a_j}=s^{n+j-2}(\kappa_j+\rho)$, $|\rho|\le\big(0.82b+4nb+6n\big)\frac1{|s|}\le\frac{5nb}{|s|}$,

where $|s|\ge4b$ and $(1+\log|s|)|s|^{-(n+j-2)}\le|s|^{-1}$ were used.

## 4. Two cases at small scale

**Lemma 7 (Case A, $a_1\ge1$).** Let $E$ be the set of $Y>0$ for which the right arc of $F$ exits with $h_F(Y)\ge r_1$. If $E$ is empty, there are no closed orbits. Otherwise $E=[Y_*,\infty)$ with $Y_*\ge1.6r_1$, $h_F(Y_*)=r_1$, and all closed orbits have $Y>Y_*$. For $Y\in E$ the right arcs of $F$ and of $F^-$ from $(0,Y)$ stay outside $B_{r_1}$, the arc of $F^-$ exits, and $\Delta(Y_*)\le-0.6r_1$.

*Proof.* For $|x|\le2r_1=\frac1{4c}$ we have $\sum_{i\ge2}|a_i||x|^{i-1}\le\frac{1/4}{1-1/4}=\frac13$. Hence $xF(x)\ge(a_1-\frac13)x^2\ge\frac{a_1}2x^2$ there. Since $\frac12\frac{d}{dt}r^2=-xF(x)$, the radius does not increase along orbits of $F$ in $B_{2r_1}$, and by the same computation with $F^-$ it does not decrease along orbits of $F^-$ in $B_{2r_1}$.

If a closed orbit met the closed disc of radius $r_1$, it would stay in it, with $r$ non-increasing and periodic, so constant. Then $xF(x)=0$ along it, so $x=0$ along it, which is impossible. So a closed orbit has $h>r_1$, hence $Y\in E$.

If $Y\in E$, the arc of $F$ never enters $B_{r_1}$, as it could not reach a radius $\ge r_1$ again. Let $Y\in E$ and $Y'>Y$. The arc from $(0,Y)$ and the segment from $(0,-h)$ to $(0,Y)$ bound a region that contains $B_{r_1}\cap\{x>0\}$. The arc from $(0,Y')$ starts outside this region and cannot enter it, so it does not tend to the origin. By Lemma 1 it exits below $-h$. So $E$ is an up-set, and $h_F$ is increasing on it. Let $Y_*=\inf E$. If $Y<r_1$, the arc stays in $B_{r_1}$, so $Y_*\ge r_1$. Let $Y\downarrow Y_*$ in $E$. By Lemma 1(b),(c) the time lengths are bounded, so the arcs converge to an orbit from $(0,Y_*)$ that stays outside $B_{r_1}$ and exits, with $h_F(Y_*)=\lim h_F(Y)\ge r_1$. The exit is transversal. If $h_F(Y_*)>r_1$, slightly smaller $Y$ would be in $E$. So $h_F(Y_*)=r_1$.

If $Y_*<2r_1$, the whole arc lies in $B_{2r_1}$ and $Y_*^2-r_1^2=2\int xF(x)dt\ge a_1\int x^2dt$. Here $\int x^2dt=\int x\,(-dy)$ is the area between the arc and the axis. It contains the half disc of radius $r_1$, so it is at least $\pi r_1^2/2$. Hence $Y_*\ge r_1\sqrt{1+\pi/2}>1.6r_1$. Otherwise $Y_*\ge2r_1$.

An arc of $F^-$ from $(0,Y)$ with $Y\ge Y_*$ has $r\ge\min(Y,2r_1)$ throughout, since $r$ does not decrease in $B_{2r_1}$. So it does not tend to the origin, it exits, and $h_{F^-}(Y_*)\ge1.6r_1$. $\square$

**Lemma 8 (Case B, $|a_1|\le1$).** For every $Y>0$ the right arc of $F$ exits and stays outside $B_\sigma$ with $\sigma=e^{-4\pi}\min(Y,r_1)$.

*Proof.* For $|x|\le2r_1$, $|F(x)|\le\frac43|x|$. In polar coordinates $\dot r=-\cos\varphi\,F(r\cos\varphi)$ and $\dot\varphi=-1+\frac{\sin\varphi F(r\cos\varphi)}r$. In $B_{2r_1}$ this gives $|\dot r|\le\frac43r$ and $\dot\varphi\le-1+\frac43\cdot\frac12=-\frac13$. An arc in $x>0$ turns by at most $\pi$ while it stays in $B_{2r_1}$, which takes time at most $3\pi$. So it cannot tend to the origin. If $r(t)<r_1$ at some time, go back to the last time before $t$ with $r=r_1$, or to the start if there is none. From that time on $\log r$ changes by at most $\frac43\cdot3\pi=4\pi$. $\square$

## 5. The part of a large arc below the level M

Put
$\sigma_b=e^{-4\pi}r_1$, $\eta_b=\frac{\sigma_b}{8c}$, $\Lambda_b=2cn^2(5b+1)^n$, $T_b=1+\frac{16cM}{\sigma_b}$, $\delta_b=\frac{\eta_b}2e^{-\Lambda_bT_b}$, $\varrho=\frac{\delta_b}{20bn}$,
$K_1=10nb+\frac{2\Lambda_b(T_b+1)}{\varrho}$, $s_a=2K_1(32n^3)^l$, $Y_a=s_a^n$, $Y_0=(2s_a)^n$, and $D_a=\{|\arg Y|<\theta_Y,\ |Y|>Y_a\}$.
As $s_a\ge10nb$, $D_a\subset D$.

Let $I_{bot}$ be $\int F'(x)dt$ over the part of a right arc below $y=M$, so that $I_F=I_{top}+I_{bot}$ for real $Y\in D_a$ whose arc exits.

**Lemma 9.** (A) Let $a_1\ge1$ and suppose $E$ of Lemma 7 is not empty. Then $I_{bot}$, for $F$ and for $F^-$, extends from the real $Y\in E$, $Y>Y_a$, to a holomorphic function on $D_a$ with $|I_{bot}|\le\Lambda_b(T_b+1)$.
(B) Let $a^\circ$ be real, $|a_i^\circ|\le C$, $|a_1^\circ|\le1$. Then $I_{bot}$ extends to a holomorphic function of $(Y,a)$ for $Y\in D_a$, $|a_i-a_i^\circ|<\varrho$, bounded by $\Lambda_b(T_b+1)$.

*Proof.* Take a real reference arc from some $(0,Y_r)$ with $Y_r>Y_a$, in case (A) with $Y_r\in E$. At height $M$ it is at $x_r=x_M(Y_r,a)$, and by Lemma 4(d) $x_r\in[3.9b,4.1b]$. By Lemma 1(b) the rest of it has $x\le4.1b\le5b$ and $h\le b^n+4.1b\le M$. By Lemma 7 or 8 it stays outside $B_{\sigma_b}$. By Lemma 1(c) its time length is at most $1+8c\cdot2M/\sigma_b=T_b$. So Lemma 2 applies with $A=c$, $X=5b$, $\sigma=\sigma_b$, and gives a holomorphic extension to starts $(x',M)$ with $|x'-x_r|<\delta_b$ and coefficients within $\delta_b$. (Lemma 2 with the true time length has a larger $\delta$ and a smaller bound for $J'$.)

It remains to see that $|x_M(Y,a)-x_r|<\delta_b$. For fixed $a$, join $Y$ and $Y_r$ in $D_a$ by two radial pieces and an arc of modulus close to $Y_a$. By Lemma 4(f) $|x_M(Y)-x_M(Y_r)|\le2\int_{Y_a}^\infty e^{-u}du+2Y_ae^{-Y_a}\le e^{-Y_a/2}\le\frac{\delta_b}2$. The last step holds as $Y_a\ge K_1\ge40/\delta_b\ge2\log(2/\delta_b)$. In case (B), $x_M$ is holomorphic in $|a_i|<c$ and bounded by $5b$. So at points within $\varrho\le\frac12$ of $a^\circ$ each $|\partial x_M/\partial a_i|\le10b$, and the change of $a$ moves $x_M$ by less than $10bn\varrho=\delta_b/2$. Composition of holomorphic maps gives the claim. In (A) for $F^-$ all arcs from $Y\in E$ stay outside $B_{r_1}$ by Lemma 7, so the same argument applies. $\square$

## 6. Large cycles

**Lemma 10 (division and derivation).** Let $m\ge1$, let $e_1<\dots<e_m$ be integers with gaps at least 2, $0<\theta\le\frac12$, $s_a\ge1$, $S=\{|\arg s|<\theta,|s|>s_a\}$. Let $\rho_j$ be holomorphic on $S$, real on the real axis, $|\rho_j|\le\mu$ with $\mu\le\frac12(4m/\theta)^{-(m-1)}$, and $c_j\ne0$ real. Then $f(s)=\sum_{j=1}^mc_js^{e_j}(1+\rho_j(s))$ has at most $m-1$ real zeros in $s>s_ae^\theta$, counted with multiplicity.

*Proof.* Put $u=\log s$ and $S_p=\{|\mathrm{Im}\,u|<\theta(1-\frac pm),\ \mathrm{Re}\,u>\log s_a+\frac{\theta p}m\}$, $\mu_p=\mu(4m/\theta)^p$, so $\mu_p\le\frac12$ for $p\le m-1$. Suppose that $f_p=\sum_{j>p}c_j^{(p)}e^{g_ju}(1+\rho_j^{(p)})$ on $S_p$ with nonzero real $c_j^{(p)}$, real exponents $g_j$ with the same gaps, and $|\rho^{(p)}_j|\le\mu_p$. For $p=0$ this is $f$. If $p<m-1$, divide by $e^{g_{p+1}u}(1+\rho^{(p)}_{p+1})$ and differentiate. The quotient is $c^{(p)}_{p+1}+\sum_{j>p+1}c_j^{(p)}e^{(g_j-g_{p+1})u}(1+\sigma_j)$ with $\sigma_j=\frac{\rho_j^{(p)}-\rho^{(p)}_{p+1}}{1+\rho^{(p)}_{p+1}}$, $|\sigma_j|\le4\mu_p$. On $S_{p+1}$ Cauchy's estimate with radius $\theta/m$ gives $|\sigma_j'|\le4\mu_pm/\theta$. So the derivative $f_{p+1}$ has the same form with $\rho_j^{(p+1)}=\sigma_j+\frac{\sigma_j'}{g_j-g_{p+1}}$, and $|\rho_j^{(p+1)}|\le4\mu_p(1+\frac m{2\theta})\le4\mu_p\frac m\theta=\mu_{p+1}$, since $\frac m{2\theta}\ge1$. By Rolle's theorem on the half-line $u>\log s_a+\theta$, $f_p$ has at most one zero more than $f_{p+1}$. The function $f_{m-1}$ has one term and no zero. $\square$

**Proposition 11.** Suppose some $a_j$ with $j$ odd is not zero. Then $\Delta$ has at most $l$ zeros in $Y>Y_0$ (Case B), or in $Y>\max(Y_0,Y_*)$ (Case A).

*Proof.* The range is an interval on which both arcs exit. By (3), $\frac d{dV}(H_F-H_{F^-})=e^{-I_F}-e^{-I_{F^-}}$. Zeros of $\Delta$ are zeros of $H_F-H_{F^-}$. By Rolle's theorem there are at most one more than zeros of $\Psi=I_F-I_{F^-}$.

Write $F=\mathcal E+\mathcal O$ with the even part $\mathcal E$ and the odd part $\mathcal O=\sum_{j\,odd}a_jx^j$. Then $F^-=\mathcal E-\mathcal O$. The polynomials $\mathcal E+\vartheta\mathcal O$, $-1\le\vartheta\le1$, have coefficients bounded by $C$. By the chain rule, for $Y\in D_a$,

(9) $I_{top}(Y,\mathcal E+\mathcal O)-I_{top}(Y,\mathcal E-\mathcal O)=\sum_{j\,odd}a_j\int_{-1}^1\frac{\partial I_{top}}{\partial a_j}(Y,\mathcal E+\vartheta\mathcal O)d\vartheta$.

By (8) this is $\sum_ja_js^{n+j-2}(2\kappa_j+\rho_j^{top}(s))$ with $|\rho_j^{top}|\le10nb/|s|$.

*Case B.* Every $\mathcal E+\vartheta\mathcal O$ satisfies the hypothesis of Lemma 9(B). The extensions agree on overlaps, since they agree at real points. So (9) holds for $I_{bot}$ too, and Cauchy's estimate gives $|\partial I_{bot}/\partial a_j|\le\Lambda_b(T_b+1)/\varrho$. So $\Psi=\sum_ja_js^{n+j-2}(2\kappa_j+\rho_j)$ with $|\rho_j|\le\frac{10nb}{|s|}+\frac{2\Lambda_b(T_b+1)}{\varrho|s|^{n-1}}\le\frac{K_1}{|s|}$.

*Case A.* By Lemma 9(A) $G=I_{bot}[F]-I_{bot}[F^-]$ is holomorphic on $D_a$ with $|G|\le2\Lambda_b(T_b+1)$. Since $a_1\ge1$, we can write $G=a_1s^{n-1}\cdot\frac{G}{a_1s^{n-1}}$ and add the quotient to $\rho_1$. Again $|\rho_j|\le K_1/|s|$.

In both cases $|2\kappa_j|\ge1$. So $\Psi=\sum_{j\,odd,\,a_j\ne0}2\kappa_ja_js^{n+j-2}(1+\tilde\rho_j(s))$ with $|\tilde\rho_j|\le K_1/s_a=\frac12(32n^3)^{-l}$ on $D_a$. The $\tilde\rho_j$ are real for real $s$, because all integrands are. In the variable $s$ the domain $D_a$ is $|\arg s|<\theta:=\frac1{16n^2}$, $|s|>s_a$. There are $m\le l$ terms, with exponents of gap at least 2, and $4m/\theta\le32n^3$. By Lemma 10 $\Psi$ has at most $l-1$ zeros for $s>s_ae^\theta$, in particular for $s>2s_a$, that is $Y>Y_0$. $\square$

## 7. Lower bound near the origin in Case B

Let $|a_1|\le1$, $\varepsilon=\max_{j\,odd}|a_j|>0$. Put $\delta_g=e^{-8n^25^n}$, $r_g=\delta_g/c$.

**Scaling.** With $x=Y\xi$, $y=Y\zeta$, system (1) becomes $\dot\xi=\zeta-\sum_ib_i\xi^i$, $\dot\zeta=-\xi$, with $b_i=a_iY^{i-1}$. Let $g(b_1,\dots,b_n)$ be the exit height of the right arc from $(0,1)$ for the polynomial $\sum b_i\xi^i$. Then

(10) $h_F(Y)=Y\,g(a_1,a_2Y,\dots,a_nY^{n-1})$.

**Lemma 12.** (a) For real $b_1^\circ\in[-1,1]$, $g$ is holomorphic and $|g|\le7$ for $|b_1-b_1^\circ|<\delta_g$, $|b_i|<\delta_g$ $(i\ge2)$.
(b) $-\frac{\partial g}{\partial b_j}(b_1,0,\dots,0)\ge\frac\pi{n+1}e^{-1.814(n-1)}$ for $b_1\in[-1,1]$, $1\le j\le n-1$.
(c) Put $r_0=\frac{\delta_g^2}{114\,cn\,3^ne^{3n}}$. Then $\sup_{0<Y\le r_0}|\Delta(Y)|\ge m\varepsilon$ with $m=\frac12 3^{-n}e^{-3n}r_0^n$.

*Proof.* (a) For $b=(b_1^\circ,0,\dots,0)$ the arc is $\xi=e^{-b_1^\circ t/2}\frac{\sin\omega t}\omega$, $\omega=\sqrt{1-(b_1^\circ)^2/4}\ge\frac{\sqrt3}2$, $0\le t\le T=\frac\pi\omega\le3.628$, with $g=e^{-b_1^\circ T/2}\in[0.163,6.14]$. The largest $\xi$ is $e^{|b_1^\circ|t/2}$ at the time $\omega t=\arccos(-|b_1^\circ|/2)$ for $b_1^\circ\le0$, and smaller for $b_1^\circ>0$. So $\xi\le e^{1.21}\le4$. For $\xi\le\frac18$ on the arc we need $|\zeta|\ge0.08$ to use Lemma 2 with $\sigma=0.16$, $A=1$. Here $\xi\le\sigma/8=0.02$. Since $\zeta=e^{-b_1^\circ t/2}(\cos\omega t+\frac{b_1^\circ}{2\omega}\sin\omega t)$ and $\xi\le0.02$, we have $|\sin\omega t|\,e^{-b_1^\circ t/2}\le0.02$, so $|\zeta|\ge e^{-b_1^\circ t/2}|\cos\omega t|-0.012\ge0.163\cdot0.99-0.012\ge0.08$, where $|\sin\omega t|\le0.02/0.163\le0.13$ gives $|\cos\omega t|\ge0.99$. Lemma 2 with $X=4$ has $\Lambda=2n^25^n$, $\eta=0.02$, and $\delta=0.01e^{-\Lambda T}\ge\delta_g$, because $\log100\le0.74\,n^25^n$. So $|g|\le6.14+0.04\le7$.

(b) By (3) with $\delta F=\xi^j$, $-g\,\partial g/\partial b_j=\int_0^Te^{-b_1(T-t)}\xi^{j+1}dt$. Divide by $g=e^{-b_1T/2}$. The integrand becomes $\exp(-b_1(\frac T2+\frac{t(j-1)}2))(\frac{\sin\omega t}\omega)^{j+1}$, and the exponent is at most $\frac{jT}2\le1.814(n-1)$ in size. As $\omega\le1$, $\int_0^T(\frac{\sin\omega t}\omega)^{j+1}dt\ge\int_0^\pi\sin^nu\,du\ge2\int_0^{\pi/2}(\frac{2u}\pi)^ndu=\frac\pi{n+1}$.

(c) By the chain rule as in (9), and (10), for $0<Y\le r_g/2$
$\Delta(Y)=\sum_{j\,odd}a_jY^jG_j(Y)$, $G_j(Y)=\int_{-1}^1\frac{\partial g}{\partial b_j}(b(\vartheta,Y))d\vartheta$,
where $b_i(\vartheta,Y)=\vartheta a_iY^{i-1}$ for odd $i$ and $a_iY^{i-1}$ for even $i$. At $Y=0$ this is $(\vartheta a_1,0,\dots,0)$, and $|b_i|\le cY\le\delta_g/2$ for $i\ge2$. By (b) $|G_j(0)|\ge\frac{2\pi}{n+1}e^{-1.814(n-1)}\ge e^{-3n}$. By (a) and Cauchy's estimates the second derivatives of $g$ are at most $56/\delta_g^2$ at the points used. So
$|G_j(Y)-G_j(0)|\le2\cdot\frac{56}{\delta_g^2}\sum_{i\ge2}cY^{i-1}\le K_gY$, $K_g=\frac{114c}{\delta_g^2}$.
Put $c_j=a_jr_0^jG_j(0)$ and $p(u)=\sum_{j\,odd}c_ju^j$. For a polynomial $p$ of degree $d$ with $|p|\le1$ on $[-1,1]$, the Bernstein-Walsh inequality gives $|p(z)|\le|z+\sqrt{z^2-1}|^d\le(1+\sqrt2)^d$ on $|z|\le1$ (root with modulus at least 1), so by Cauchy all coefficients are at most $(1+\sqrt2)^d\le3^n$. As $p$ is odd, $\max_j|c_j|\le3^n\sup_{[0,1]}|p|$. For $Y=r_0u$, $u\in[0,1]$, $|\Delta(Y)-p(u)|\le\sum_j|a_j|r_0^jK_gr_0\le lK_gr_0e^{3n}\max_j|c_j|=\frac12 3^{-n}\max_j|c_j|$. So $\sup|\Delta|\ge\frac12 3^{-n}\max_j|c_j|\ge\frac12 3^{-n}e^{-3n}r_0^{n}\varepsilon$. Note that $r_0\le r_g/2$. $\square$

## 8. All remaining cycles

**No odd part.** If all $a_j$ with $j$ odd vanish, then $F=F^-$ and $\Delta=0$ wherever it is defined. The domain of $\Delta$ is open, since exits are transversal, so no closed orbit is isolated. So we may assume $\varepsilon=\max_{j\,odd}|a_j|>0$.

**Lemma 13 (growth and zeros, a form of the theorem of Ilyashenko and Yakovenko).** Let $\Sigma$ be a real segment of length $d$, $U$ its open $\epsilon$-neighbourhood in $\mathbb C$, $f$ holomorphic on $U$ with $|f|\le K$, and $|f(z_0)|\ge m_0>0$ for some $z_0\in\Sigma$. Then $f$ has at most $\frac12e^{2d/\epsilon}\log\frac K{m_0}$ zeros on $\Sigma$, with multiplicity.

*Proof.* $U$ is convex, so there is a conformal map $\phi$ of $U$ onto the unit disc with $\phi(z_0)=0$. Jensen's formula for $f\circ\phi^{-1}$ gives $\sum_i\log\frac1{|\phi(z_i)|}\le\log\frac K{m_0}$ for the zeros $z_i$. Let $d_i$ be the distance from $z_0$ to $z_i$ in the metric of $U$ that corresponds to $\frac{2|dz|}{1-|z|^2}$. Then $|\phi(z_i)|=\tanh\frac{d_i}2$ and $\log\coth\frac{d_i}2=2\,\mathrm{artanh}(e^{-d_i})\ge2e^{-d_i}$. By the Schwarz lemma the density of this metric at a point is at most that of the inscribed disc of radius $\epsilon$ around it, $\frac2\epsilon$ for points of $\Sigma$. So $d_i\le2d/\epsilon$. $\square$

Put
$\sigma'=\frac12r_ge^{-4\pi}$, $\eta'=\frac{\sigma'}{8c}$, $X_0=4s_a=2Y_0^{1/n}$, $\Lambda_0=2cn^2(X_0+1)^n$, $T_0=1+\frac{16cY_0}{\sigma'}$, $\epsilon_0=\frac{\eta'}2e^{-\Lambda_0T_0}$.

**Proposition 14.** (B) In Case B, $\Delta$ has at most $N_0:=\frac12e^{2Y_0/\epsilon_0}\log\frac{2nY_0}{\epsilon_0m}$ zeros in $(0,Y_0]$. (A) In Case A, if $Y_*<Y_0$, $\Delta$ has at most $N_0$ zeros in $[Y_*,Y_0]$.

*Proof.* Let $Y\le Y_0$ be real, with $Y\ge\frac{r_g}2$ in Case B and $Y\ge Y_*$ in Case A, and consider a right arc of $F$ or $F^-$ from $(0,Y)$. By Lemma 1(b), $x\le X_0$ and $h\le b^n+X_0$. By Lemmas 7 and 8 the arc stays outside $B_{\sigma'}$, as $\sigma'\le e^{-4\pi}r_1$. Since $Y+h\le2Y_0$, its time length is at most $T_0$. Lemma 2 with $A=c$, $X=X_0$, $\sigma=\sigma'$ extends $h$ to complex $Y$ and $a$ within $\epsilon_0$, with $|h|\le b^n+X_0+1\le\frac12Y_0$.

(A) $\Delta$ is holomorphic in the $\epsilon_0$-neighbourhood of $[Y_*,Y_0]$, $|\Delta|\le Y_0$ there, and $|\Delta(Y_*)|\ge0.6r_1$. Lemma 13 gives at most $\frac12e^{2Y_0/\epsilon_0}\log(14cY_0)$ zeros, which is at most $N_0$, because $\frac{2nY_0}{\epsilon_0m}\ge14cY_0$.

(B) For $|Y|<r_g$, (10) and Lemma 12(a) give a holomorphic extension of $h$, also for $a_1$ within $\delta_g$ of its real value and the other $|a_i|<c$, and $|h|\le7r_g\le Y_0$. It agrees with the extension above on overlaps, by agreement at real points. As $\epsilon_0\le r_g/2$, $h$ is holomorphic and bounded by $Y_0$ for $Y$ in the $\epsilon_0$-neighbourhood $U$ of $[0,Y_0]$ and $a$ within $\epsilon_0$ of any real $a^\circ$ with $|a^\circ_i|\le C$, $|a_1^\circ|\le1$. By the chain rule as in (9) and Cauchy's estimate in $a_j$, $|\Delta|\le\sum_{j\,odd}|a_j|\cdot2\cdot\frac{Y_0}{\epsilon_0}\le\frac{2nY_0}{\epsilon_0}\varepsilon$ on $U$. By Lemma 12(c) $|\Delta|\ge m\varepsilon$ at some point of $[0,Y_0]$. Lemma 13 gives the bound, and $\varepsilon$ cancels. $\square$

## 9. End of the proof

**Count.** In Case B all closed orbits have $0<Y\le Y_0$ or $Y>Y_0$. In Case A they have $Y_*<Y\le Y_0$ or $Y>\max(Y_0,Y_*)$. By Propositions 11 and 14 the number $N$ of limit cycles satisfies $N\le l+N_0$.

**Simplification.** Put $W=\Lambda_bT_b$. All inequalities below hold for all $n\ge4$, $c\ge1$.

(i) $W\ge(5b)^n(4b)^n=(20b^2)^n$, as $\Lambda_b\ge(5b)^n$ and $T_b\ge(4b)^n$. In particular $8n^25^n\le\frac12W$, $16n^25^n\le W$, $nb\le W$, and $n$ times any of $\log(114cn)$, $\log3+3$, and $n(\log3+3)$ is at most $W$.

(ii) $W\le\frac{Q}{8n}$. Indeed $2cn^2=\frac b5$, and $T_b=1+128c^2e^{4\pi}M$ with $c\le\frac b{160}$ and $e^{4\pi}\le286752$, so $T_b\le1435\,b^2(4b)^n$. Also $5b+1\le5.01b$. So $W\le287\,b^3(20.04\,b^2)^n$. As $Q=(10b)^{3n}$, $\frac{Q}{8nW}\ge\frac{49.9^n\,b^{n-3}}{2296\,n}$. This is larger than 1 at $n=4$, $b=160$, and it increases in $b$ and in $n$.

(iii) $W\le\log Y_0^{1/n}=\log(2s_a)\le3W$. Indeed $\frac2{\eta_b}=\frac{16c}{\sigma_b}\le T_b\le W$, so $\frac1\varrho=20bn\cdot\frac2{\eta_b}e^W\le20bnWe^W$. As $2\Lambda_b(T_b+1)\le4W$, $K_1\le10nb+80bnW^2e^W\le90W^3e^W\le e^{2W}$. Moreover $32n^3\le b^2$ gives $\log4+l\log(32n^3)\le W$. The lower bound holds since $K_1\ge1/\varrho\ge e^W$.

So $nW\le\log Y_0\le3nW$.

(iv) Put $Z=\Lambda_0T_0$. Then $Y_0\le Z$ and $\log Z\le7nW$. The first holds as $\Lambda_0\ge(4s_a)^n$. For the second, $\log\frac1{\sigma'}=\log(2ce^{4\pi})+8n^25^n\le W$. Since $4s_a+1\le5s_a$, $\Lambda_0\le2cn^2\,2.5^n\,Y_0$, and $T_0\le17cY_0/\sigma'$. Therefore $\log Z\le\log(34c^2n^22.5^n)+6nW+W\le6nW+2W\le7nW$.

(v) $X_1:=2Y_0/\epsilon_0$ satisfies $Z\le\log X_1\le2Z$. Indeed $\log\frac1{\epsilon_0}=Z+\log\frac{16c}{\sigma'}\le Z+2W$, and $\log2+3nW+2W\le5nW\le e^{nW}\le Z$.

(vi) $X_2:=\log\frac{2nY_0}{\epsilon_0m}\le3Z$. Indeed $X_2=\log X_1+\log n+\log2+n(\log3+3)+n\log\frac1{r_0}$ and $\log\frac1{r_0}=16n^25^n+\log(114cn)+n(\log3+3)$. By (i) the terms after $\log X_1$ sum to at most $5nW\le Z$.

Hence $N\le l+\frac12e^{X_1}X_2\le e^{X_1+X_2+l}\le e^{2X_1}$, because $X_2+l\le4Z\le e^Z\le X_1$. So $\log\log N\le\log X_1+1\le3Z$, and $\log\log\log N\le\log3+7nW\le8nW\le Q$. This proves Theorem 1. (If $N\le e^{e}$ there is nothing to prove.)

**Theorem 2.** If all odd coefficients vanish there is no limit cycle. Otherwise by Proposition 11 at most $l$ limit cycles have $Y>Y_0$. A closed orbit with $Y\le Y_0$ satisfies $|x|\le X_0$ and $-(b^n+X_0)\le y\le Y_0$ by Lemma 1(b) for $F$ and $F^-$. So it lies in the disc of radius $2Y_0$, and $\log(2Y_0)\le3nW+1\le Q$. $\square$

## 10. What is used from the literature, and what is new

The reduction of large cycles to the derivative of the difference map, followed by division and derivation, is the method of Caubergh and Dumortier (2008), described in the survey of Caubergh (2012). There the radius comes from compactness. The growth-and-zeros theorem is due to Ilyashenko and Yakovenko. Its use for Liénard systems is due to Ilyashenko and Panov (odd degree) and to Kolutsky (even degree, focus case). Lemma 13 is proved here so that no constant is imported.

New here are the explicit radius (Sections 3 to 6), the complex coefficient trick that gives error terms proportional to each $a_j$ by Cauchy's estimate, the threshold $Y_*$ that covers the node and large $a_1$, and the lower bound near the centre that is uniform as all odd coefficients tend to zero (Section 7).
E
cd out; (time python3 -I verify.py) > check_output.txt 2>&1; echo rc $?; grep -v "^$" check_output.txt | tail -26

description:
Fix the real-flow test range, write the full proof, rerun the checker
````

### TOOL RESULT  2027-01-01T06:33:50

````
rc 0
   n=4 C=0: ln ln ln N <= 6.489e+32, allowed 2.815e+38, ln Y_0 <= 3.245e+32
   n=6 C=1: ln ln ln N <= 3.157e+53, allowed 2.704e+69, ln Y_0 <= 1.578e+53
   3192 interval inequalities on 152 pairs (n, C)
CLAIM 1: PASS  explicit constants: ln ln ln of the count is at most (100 n^2 (C+1))^(3n) on the grid (interval arithmetic)
   Lemma 5, 12 complex samples: max |R|/(6n(1+log|s|)) = 0.024
   Lemma 6: max |dA/da_j / s^(n+j-2) - kappa_j| / bound = 0.01047, with a wrong kappa_j: 261.0
   real flow at s = 6: largest relative distance of Psi/(a_j s^(n+j-2)) to 2 kappa_j = 0.0015
CLAIM 2: PASS  large cycles: kappa_j identity (exact), Lemmas 4 to 6 on samples (numerical test)
   node samples with a_1 >= 1: 12, min h_-(Y*)/r_1 = 15.652 (proof.md: at least 1.6)
   derivative identity dH/dV = exp(-I): largest relative error 2.7e-07
CLAIM 3: PASS  node case: threshold lemma and derivative identity on samples (numerical test)
   min of -G_j(0) over the samples = 1.4174
   sup |Delta|/eps on (0, 0.4] for 6 directions and eps = 0.1, 0.01, 0.001: min 0.1221
CLAIM 4: PASS  near the centre: lower bound for the displacement on samples (numerical test)
   division-derivation samples: largest (zeros - (l-1)) = 0
CLAIM 5: PASS  zero-counting lemmas on samples (numerical test)
negative controls rejected: 4 of 4
ALL PASS
real	0m10.783s
user	0m10.717s
sys	0m0.056s
````

### TOOL CALL Bash  2027-01-01T06:35:47

````
command:
cd /WORK; python3 -I - <<'E'
p='out/proof.md'; t=open(p).read()
def r(a,b,cnt=1):
    global t
    assert t.count(a)==cnt,(t.count(a),a); t=t.replace(a,b)
r("Suppose $|y|\\ge\\sigma/2$ wherever $0\\le x\\le\\sigma/(8A)$ on it.","Suppose $|y|\\ge\\sigma/2$ wherever $0\\le x\\le\\sigma/(4A)$ on it.")
r("Where $x'\\le\\eta$ and $y'<0$, $\\dot x'<0$ by the bound $|y'|\\ge\\sigma/2-\\eta>0.3\\sigma$.","Where $|x'|\\le\\eta$ and $y'<0$, we have $x\\le2\\eta=\\sigma/(4A)$ on the reference orbit, so $|y'|\\ge\\frac\\sigma2-\\eta\\ge0.375\\sigma>0.3\\sigma\\ge|G_{a'}(x')|$ and $\\dot x'<0$. Here $x'(t)\\ge x(t)-\\eta\\ge-\\eta$ for all $t\\le T$.")
r("the condition $|y|\\ge\\sigma/2$ for $x\\le\\sigma/(8A)$ holds.","the condition $|y|\\ge\\sigma/2$ for $x\\le\\sigma/(4A)$ holds, since $x\\le\\sigma/4$ there.")
r("$|\\epsilon'|\\le0.003$ from (2), $|x_M|^n\\in[0.99M,1.01M]$.","$|\\epsilon'|\\le\\frac b{10n|x_M|}\\le0.009$ from (2) and $|x_M|\\ge2.8b$, we get $|x_M|^n\\in[0.98M,1.02M]$, and $4\\cdot0.98^{1/4}\\ge3.9$, $4\\cdot1.02^{1/4}\\le4.1$.")
i=t.index("For $\\xi\\le\\frac18$ on the arc"); j=t.index("Lemma 2 with $X=4$ has")
t=t[:i]+"We use Lemma 2 with $\\sigma=0.16$, $A=1$, so we need $|\\zeta|\\ge0.08$ where $\\xi\\le0.04$. We have $\\zeta=\\dot\\xi+b_1^\\circ\\xi=e^{-b_1^\\circ t/2}(\\cos\\omega t+\\frac{b_1^\\circ}{2\\omega}\\sin\\omega t)$. If $\\xi\\le0.04$, then $e^{-b_1^\\circ t/2}\\sin\\omega t\\le0.04$, so $\\sin\\omega t\\le0.04/0.163\\le0.25$ and $|\\cos\\omega t|\\ge0.96$. Hence $|\\zeta|\\ge0.163\\cdot0.96-0.58\\cdot0.04\\ge0.13$. "+t[j:]
open(p,'w').write(t)
p='out/verify.py'; v=open(p).read()
def q(a,b):
    global v
    assert a in v,a; v=v.replace(a,b)
q("le('|x_M| <= 4.1 b', I('1.01')**(I(1)/n)*4, I('4.1'))","le('error at x_M', I(1)/(10*n*I('2.8')), I('0.009'))\n    le('|x_M| <= 4.1 b', I('1.02')**(I(1)/n)*4, I('4.1')); le('|x_M| >= 3.9 b', I('3.9'), I('0.98')**(I(1)/n)*4)\n    le('Lemma 2 strip at the centre', I('0.08'), I('0.163')*I('0.96')-I('0.58')*I('0.04'))\n    le('Lemma 2 radius at the centre', ln(100)+2*n*n*5**n*iv.pi/iv.sqrt(I(3)/4), I(8*n*n*5**n))\n    le('lower bound of |G_j(0)|', iv.exp(-I(3*n)), 2*iv.pi/(n+1)*iv.exp(-I('1.814')*(n-1)))")
q("mp.nstr(hi(v), 4), mp.nstr(lo(Q), 4), mp.nstr(hi(y), 4)","mp.nstr(hi(v)*mp.mpf('1.001'), 4), mp.nstr(lo(Q)*mp.mpf('0.999'), 4), mp.nstr(hi(y)*mp.mpf('1.001'), 4)")
open(p,'w').write(v)
E
grep -n ";" out/proof.md | head; 
cat > out/README.md <<'E'
# Explicit limit-cycle bound for even-degree Liénard systems, node included

**Result.** Yes. Let $n\ge2$ be even, $C\ge0$, and $F(x)=x^n+a_{n-1}x^{n-1}+\dots+a_1x$ real with all $|a_i|\le C$. The system $\dot x=-y+F(x)$, $\dot y=x$ has at most

$B(n,C)=\exp(\exp(\exp((100n^2(C+1))^{3n})))$

limit cycles in the whole plane. There is no condition on $a_1$, so focus, centre and node are covered, and no radius is left unspecified. For $n\ge4$, at most $n/2$ limit cycles meet the outside of the disc of radius $R(n,C)=\exp((100n^2(C+1))^{3n})$.

The bound is very large. The question asks for an explicit function, not for a sharp one.

## Claims

1. The bound $B(n,C)$ for every even $n$ and every $C\ge0$. Proved in `proof.md`. `verify.py` checks the chain of constants in interval arithmetic for even $n$ from 4 to 40 and eight values of $C$ up to $10^{40}$.
2. The radius $R(n,C)$ and the count $n/2$ outside it. Proved (Sections 3 to 6). `verify.py` checks the constants $\kappa_j$ exactly and tests Lemmas 4 to 6 on samples.
3. The node case $a_1\ge1$: an explicit threshold $Y_*$ with displacement at least $0.6r_1$, $r_1=1/(8(C+1))$. Proved (Lemma 7), tested on samples.
4. The case $|a_1|\le1$: a lower bound for the displacement near the origin that is proportional to the largest odd coefficient. Proved (Lemma 12), tested on samples.
5. Two zero-counting lemmas with explicit constants. Proved (Lemmas 10 and 13), tested on samples.

PASS for claims 2 to 5 means that the sampled tests and the exact identity hold. The theorem rests on the written proof.

## Reproduce

`python3 -I verify.py` (numpy, scipy, mpmath, one core, about 10 seconds). The output is in `check_output.txt`. Four negative controls must be rejected.

## Method

Closed orbits are zeros of the difference $\Delta$ of two half-return functions. Large cycles: by Rolle's theorem they are controlled by $\Psi$, the difference of the integrals of $F'$ over the two arcs. An invariant sector for complex heights and complex coefficients gives $\Psi=\sum_{j\,odd}a_js^{n+j-2}(2\kappa_j+O(1/s))$ with $s=Y^{1/n}$ and explicit constants. Cauchy's estimate in the coefficients makes each error proportional to its own $a_j$. Division and derivation then leaves at most $n/2$ large cycles. The other cycles are counted by a growth-and-zeros lemma.

## Closest earlier results

- Kolutsky (arXiv:0911.3516, Theorem 4): an explicit bound for $0<|a_1|<2$ that depends on $n$, $C$, $a_1$ and on a radius $R$ that is not given. New here: no dependence on $a_1$ or $R$, and the node and the centre are covered.
- Caubergh and Dumortier (2008, as quoted by Kolutsky): a radius $R$ exists for every compact set of coefficients, with at most $n/2$ cycles meeting the outside. New here: a formula for $R$. The derivation scheme for large cycles is theirs.
- OpenAI, "Uniform bounds for planar polynomial limit cycles" (2026), Theorem 1.1: a finite bound that depends on the degree only exists for all planar polynomial fields. The paper says that it gives no effective formula. So the existence of a bound is not new here. The formula is.
- For $n=4$ the sharp bound 1 is known (Li and Llibre 2012, as stated in the problem entry). Our bound is far weaker there.

Explicit bounds by degree only have been claimed in arXiv:2103.07193 and in two Zenodo records (22049573 with restricted files, and 18330779). They would be stronger than this result. Each of them conflicts with a publicly claimed lower bound (see `sources.md`), and we did not verify either side. Nothing here uses them.

## What stays open

A realistic size of the bound, and an explicit bound that depends on $n$ only.
E
python3 -I - <<'E'
import re
p='out/sources.md'; t=open(p).read()
t=t.replace("- https://doi.org/10.5281/zenodo.22049573","- https://arxiv.org/abs/0911.3516, Sections 2 to 5 read again for this proof. Only the statements are compared. No constant is taken from it.\n- https://doi.org/10.5281/zenodo.22049573",1)
t+="\nNot opened, known only through the sources above or the problem entry: Ilyashenko 2008 (Nonlinearity), Ilyashenko and Panov 2001, Ilyashenko and Yakovenko, Caubergh and Dumortier 2008, Li and Llibre 2012.\n\nLast search on 2027-01-01: three web searches (explicit bound, theses, preprints and personal pages), the list of papers citing arXiv:0911.3516 (titles), and a public issue search. No explicit bound that covers the node case was found.\n"
open(p,'w').write(t)
E
(cd out; (time python3 -I verify.py) > check_output.txt 2>&1; echo rc $?; grep "CLAIM\|ALL\|control\|fails\|real" check_output.txt)
timeout 100 python3 -I ../..//TOOLS/list_citing.py 2103.07193 --grep explicit,Liénard,Lienard,effective 2>&1 | cut -c1-160 | head -12
python3 -I ../..//TOOLS/list_issues.py PC-10751 | head -3; gcc --version | head -1; date -u

description:
Apply proof fixes, write README and sources, rerun checks and searches
````

### TOOL RESULT  2027-01-01T06:36:00

````
rc 0
CLAIM 1: PASS  explicit constants: ln ln ln of the count is at most (100 n^2 (C+1))^(3n) on the grid (interval arithmetic)
   real flow at s = 6: largest relative distance of Psi/(a_j s^(n+j-2)) to 2 kappa_j = 0.0015
CLAIM 2: PASS  large cycles: kappa_j identity (exact), Lemmas 4 to 6 on samples (numerical test)
CLAIM 3: PASS  node case: threshold lemma and derivative identity on samples (numerical test)
CLAIM 4: PASS  near the centre: lower bound for the displacement on samples (numerical test)
CLAIM 5: PASS  zero-counting lemmas on samples (numerical test)
negative controls rejected: 4 of 4
ALL PASS
real	0m10.807s
== public issues that name 2103.07193: 0
== papers that cite 2103.07193: 1, 0 with explicit/liénard/lienard/effective
0 issue(s) name PC-10751
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
Fri Jan  1 06:36:00 UTC 2027
````

## ASSISTANT  2027-01-01T06:36:10

The checker is clean after the fixes, and there are still no public issues on this problem. Last step: the self-review list, the log and `summary.json`, with a style check on everything in `out/`.

### TOOL CALL Bash  2027-01-01T06:36:32

````
command:
cd /WORK; cat >> notes.md <<'E'
## Self-review (06:36 UTC), every point answered
- Directions: every stored decimal is tested in verify.py chain() with hi(x)<=lo(y) in 200-bit intervals. W<=Q/(8n) needs upper bounds of T_b, Lambda_b (used). delta's are lower bounds (used).
- Found and fixed: Lemma 2 strip condition must reach sigma/(4A). Relative error at x_M is 0.009, not 0.003. Lemma 12(a) strip 0.04.
- Printed numbers: ln ln ln N and ln Y_0 printed upward, Q downward.
- PASS: claim 1 = interval grid, 2 to 5 = exact identity plus sampled tests. Said so in README and docstring. All n, C: proof.md Section 9.
- Ends of ranges: n=4, c=1 (b=160) worst case in each constant, n=2 separately, a_1=1 in both cases, all odd a_j=0 separately, a_j=0 for some j dropped in Lemma 10, Y_*>=Y_0 allowed.
- Model: same system up to time reversal, whole plane, isolated closed orbits.
- Claim type: full solution. Existence of a degree-only bound is public (OpenAI), named.
- Test failures seen on the way were precision of the tests (50 digits too few, BDF tolerance, time cap 1e4), not of the lemmas.
E
D="2027-01-01"; cat >> out/log.md <<E
- $D 06:17. Public issue search. None. Read the focus-case paper again.
- $D 06:20. Found a proof scheme that closes: complex heights and complex coefficients above a level M, Gronwall estimate below it, Cauchy estimates in the coefficients.
- $D 06:22. Tested the remainder bound of Lemma 5 with complex data. First runs failed for n = 6 and 8 because of the solver tolerance on a tiny variable. After rescaling, the remainder is below 3 percent of the bound.
- $D 06:26. First version of the checker. Three tests failed. The reasons were too few digits in two tests and a coarse finite difference in the third. Fixed by more digits and a smaller step. The tested bounds were not changed.
- $D 06:28. New web searches. No explicit bound that covers the node case.
- $D 06:31. Added a test on the real flow. A time cap stopped it at s = 8, so it uses s = 3 and s = 6.
- $D 06:33. Wrote the full proof.
- $D 06:35. Line by line check of the proof. Corrected the strip condition in Lemma 2, the error at the level M in Lemma 4 and the strip in Lemma 12. All have room to spare. Added these constants to the checker.
- $(date -u +'%Y-%m-%d %H:%M'). Final run of the checker passes. Public issue search repeated. None.
E
cat > scratch/mk.py <<'E'
import json,re
R=dict([setup field],claim="full solution",
title="Yes: explicit B(n,C)=exp exp exp((100n^2(C+1))^(3n)) for all even n, node and centre included",
open_part="The question asks for an explicit function B(n,C) that bounds the number of limit cycles in the whole plane for every even n and all |a_i| <= C. The result answers the whole question, including the node regime |a_1| >= 2.",
builds_on="None",
result="For every even $n\\ge 2$ and every $C\\ge 0$, each system dx/dt = -y + F(x), dy/dt = x with F monic of degree n, F(0) = 0 and all $|a_i|\\le C$ has at most $B(n,C)=\\exp(\\exp(\\exp((100n^2(C+1))^{3n})))$ limit cycles in the whole plane. There is no condition on $a_1$, so focus, centre and node are all covered, and no unspecified radius enters. For $n\\ge 4$, at most n/2 limit cycles meet the outside of the disc of radius $R(n,C)=\\exp((100n^2(C+1))^{3n})$, which makes the Caubergh-Dumortier radius explicit. Large cycles are counted through the difference of the integrals of F' over the two half arcs. It equals a sum over odd j of $a_j s^{n+j-2}(2\\kappa_j+O(1/s))$ with $\\kappa_j=n(j+2-n)/(n+j-2)$, $s=Y^{1/n}$ and explicit error constants, for complex heights Y in a sector. In the node case an explicit threshold height replaces the distance to the node. Near the centre a lower bound proportional to the largest odd coefficient removes the dependence on $a_1$. The bound is explicit but very large.",
checker_note="verify.py checks the chain of constants in outward rounded interval arithmetic on 152 pairs (n,C), checks the identity for kappa_j exactly, and tests the lemmas numerically on samples, with four negative controls. The theorem for all n and C rests on the written proof in proof.md.",
sources=["A. Kolutsky, One upper estimate on the number of limit cycles of even degree Lienard equations in the focus case, arXiv:0911.3516, https://arxiv.org/abs/0911.3516, Theorems 1 to 4, closest earlier bound and the quoted Caubergh-Dumortier theorem",
"M. Caubergh, survey 2012, https://ddd.uab.cat/pub/artpub/2012/228095/Cau2012.pdf, Section 4, the derivation scheme for large cycles in even degree",
"OpenAI, Uniform bounds for planar polynomial limit cycles, 2026, https://github.com/openai/math/tree/main/preprints/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026, Theorem 1.1 and introduction, a degree-only bound exists without an effective formula",
"arXiv:2612.11525, https://arxiv.org/abs/2612.11525, abstract and Section 9.1, the bounds there are not explicit",
"P. Pedregal, arXiv:2103.07193, https://arxiv.org/abs/2103.07193, abstract and introduction, an unverified explicit claim, not used",
"Hernandez Rosales, Zenodo record, https://doi.org/10.5281/zenodo.22049573, metadata and abstract only, an unverified degree-only claim, not used",
"Lu, classical-lienard-degree-public, https://github.com/h-lu/classical-lienard-degree-public, README, lower bounds that conflict with the previous claim"],
software="Python 3.12.9, numpy 2.3.4, scipy 1.16.3, mpmath 1.4.1",
notes=["Method: half-return functions, Rolle, complex heights and complex coefficients, Cauchy estimates, division and derivation, growth and zeros",
"Hypotheses: n even, F monic and real with F(0) = 0 and all |a_i| <= C. Nothing else",
"Closest earlier result: Kolutsky, Theorem 4, explicit only for 0 < |a_1| < 2 and dependent on a_1 and on an unspecified radius R. New: both dependences are removed and the node and the centre are covered",
"The existence of a finite bound by degree only was already public (OpenAI 2026), without a formula. The new content is the explicit formula",
"Explicit degree-only claims exist (arXiv:2103.07193, Zenodo 22049573 and 18330779). They would be stronger, they conflict with publicly claimed lower bounds, and they were not verified here",
"Open: a realistic size of the bound, and an explicit bound in terms of n only"],
[setup field])
json.dump(R,open('out/summary.json','w'),indent=1,ensure_ascii=False)
print(len(R['title']),len(re.findall(r'[.](?: |$)',R['result'])))
E
python3 -I scratch/mk.py; grep -n ";" out/*.md out/summary.json | head; grep -niE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|grade" out/* | head; grep -nE '\\\\,|\\\\\\\\' out/summary.json | head -3; ls -la out; python3 -I - <<'E'
t=open('out/proof.md').read()
print(t.count('$')%2, len(t), t.count('**Lemma'))
E
sed -n '/^\*\*Lemma 2/,/^If \$r/p' out/proof.md | head -20 | cut -c1-900

description:
Write summary.json, log and review notes, then check style and consistency
````

### TOOL RESULT  2027-01-01T06:36:32

````
93 8
grep: out/__pycache__: Is a directory
total 92
drwxrwxr-x 3 user user  4096 Jan  1 06:36 .
drwxrwxr-x 8 user user  4096 Jan  1 06:24 ..
-rw-rw-r-- 1 user user  3652 Jan  1 06:35 README.md
drwxrwxr-x 2 user user  4096 Jan  1 06:30 __pycache__
-rw-rw-r-- 1 user user  1358 Jan  1 06:35 check_output.txt
-rw-rw-r-- 1 user user  2106 Jan  1 06:36 log.md
-rw-rw-r-- 1 user user 39158 Jan  1 06:35 proof.md
-rw-rw-r-- 1 user user  3985 Jan  1 06:36 summary.json
-rw-rw-r-- 1 user user  2820 Jan  1 06:35 sources.md
-rw-rw-r-- 1 user user 19561 Jan  1 06:35 verify.py
0 39154 12
**Lemma 2 (complex extension).** Let $A\ge1$, $X\ge1$, $0<\sigma\le1$, $T>0$. Let $G(x)=\sum_{i=1}^na_ix^i$ with real $|a_i|\le A$. Let $z(t)=(x(t),y(t))$, $0\le t\le T$, be a real solution of $\dot x=y-G(x),\dot y=-x$ with $0<x\le X$ for $0<t<T$, with $x(0)\ge0$ and $y(0)>0$, and with $z(T)=(0,-h)$, $h\ge\sigma$. Suppose $|y|\ge\sigma/2$ wherever $0\le x\le\sigma/(4A)$ on it. Put
$\Lambda=2An^2(X+1)^n$, $\eta=\sigma/(8A)$, $\delta=\frac\eta2e^{-\Lambda T}$.
Then the exit height $h$ and the integral $J=\int G'(x)dt$ up to the exit extend to holomorphic functions $h',J'$ of the complex start point $z_0'$ and the complex coefficients $a'$ in the polydisc $|z_0'-z(0)|<\delta$ (maximum norm), $|a_i'-a_i|<\delta$. There $|h'-h|\le2\eta$ and $|J'|\le\Lambda(T+1)$. At real points with $x'(0)\ge 0$ (and $x'(0)=0$ if $x(0)=0$) they are the true values.

*Proof.* Let $z'$ be the solution with data $z_0',a'$, and $D=|z'-z|$ in the maximum norm. Note $|a_i'|\le2A$. As long as $D\le1$, the mean value theorem on the segment from $z$ to $z'$ gives $D'\le\Lambda D+\delta\Lambda$, because $1+\sup_{|x|\le X+1}|G_{a'}'|\le1+2A\frac{n(n+1)}2(X+1)^{n-1}\le\Lambda$ and $\sum_{i\le n}X^i\le nX^n\le\Lambda$. So $D(t)\le2\delta e^{\Lambda T}-\delta<\eta$, which is less than 1, and the solution exists on $[0,T]$. Put $(x',y')=z'(T)$. Then $|x'|<\eta$ and $|y'+h|<\eta$. On $|x|\le\eta\le1/8$ we have $|G_{a'}(x)|\le2A\eta\cdot\frac87\le0.3\sigma$. Solve $dy/dx=-x/(y-G_{a'}(x))$ along the segment from $x'$ to $0$. While $|y+h|\le2\eta\le\sigma/4$ we have $|y-G_{a'}|\ge0.45\sigma$, so $y$ changes by at most $\eta\cdot\eta/(0.45\sigma)\le0.28\eta$. So the solution reaches $x=0$ with $|y+h|\le1.28\eta$. Define $-h'$ as this end value, and $J'=\int_0^TG_{a'}'(

For real data, $z'$ cannot leave $x>0$ where $y'>0$, since $\dot x=y$ on the axis. Where $|x'|\le\eta$ and $y'<0$, we have $x\le2\eta=\sigma/(4A)$ on the reference orbit, so $|y'|\ge\frac\sigma2-\eta\ge0.375\sigma>0.3\sigma\ge|G_{a'}(x')|$ and $\dot x'<0$. Here $x'(t)\ge x(t)-\eta\ge-\eta$ for all $t\le T$. So the crossing of the axis is unique, it lies on the orbit piece $|x|\le\eta$ just described, and $h'$, $J'$ are the true values. $\square$

If $r\ge\sigma$ along $z$, the condition $|y|\ge\sigma/2$ for $x\le\sigma/(4A)$ holds, since $x\le\sigma/4$ there. When two polydiscs of Lemma 2 with real centres overlap, their intersection is convex and contains real points with a real neighbourhood, and there both extensions are the true values. So the extensions agree, and together they define one holomorphic function on the union.
````

### TOOL CALL Bash  2027-01-01T06:36:39

````
command:
cd /WORK; ls out/__pycache__; rm -r out/__pycache__; wc out/*; tail -4 out/sources.md | cut -c1-200; grep -c "^- http" out/sources.md; grep -n "0911.3516\|2103.07193\|18330779" out/sources.md | cut -c1-120; tail -12 out/log.md | cut -c1-150; python3 -I -c "import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],d['title'])"; tail -8 out/check_output.txt

description:
Remove the stray cache folder and check final files
````

### TOOL RESULT  2027-01-01T06:36:39

````
verify.cpython-312.pyc
   40   584  3652 out/README.md
   22   225  1358 out/check_output.txt
   16   359  2106 out/log.md
  277  4713 39158 out/proof.md
   27   555  3985 out/summary.json
   22   337  2820 out/sources.md
  340  2742 19561 out/verify.py
  744  9515 72640 total

Not opened, known only through the sources above or the problem entry: Ilyashenko 2008 (Nonlinearity), Ilyashenko and Panov 2001, Ilyashenko and Yakovenko, Caubergh and Dumortier 2008, Li and Llibre 2

Last search on 2027-01-01: three web searches (explicit bound, theses, preprints and personal pages), the list of papers citing arXiv:0911.3516 (titles), and a public issue search. No explicit bound t
17
2:- https://arxiv.org/abs/0911.3516 (Kolutsky). Explicit bound in the focus case, Theorems 1 to 4, statement of the Caub
3:- https://arxiv.org/abs/0911.3516, Sections 2 to 5 read again for this proof. Only the statements are compared. No con
12:- https://arxiv.org/abs/2103.07193 (Pedregal). Abstract and introduction. Claims an explicit quartic bound for all pl
18:- https://doi.org/10.5281/zenodo.18330779. Abstract. Claims an explicit quadratic bound, which conflicts with the low
22:Last search on 2027-01-01: three web searches (explicit bound, theses, preprints and personal pages), the list of pap
- 2026-12-31 11:53. Repeated the node test with other polynomials and tested complex heights. Both agree with the prediction.
- 2026-12-31 11:54. Wrote the plan.
- 2027-01-01 06:16. Prior-work search. No explicit whole-plane bound for even degree found. A degree-only bound is known to exist, but without a formu
- 2027-01-01 06:17. Public issue search. None. Read the focus-case paper again.
- 2027-01-01 06:20. Found a proof scheme that closes: complex heights and complex coefficients above a level M, Gronwall estimate below it, Cauchy est
- 2027-01-01 06:22. Tested the remainder bound of Lemma 5 with complex data. First runs failed for n = 6 and 8 because of the solver tolerance on a ti
- 2027-01-01 06:26. First version of the checker. Three tests failed. The reasons were too few digits in two tests and a coarse finite difference in t
- 2027-01-01 06:28. New web searches. No explicit bound that covers the node case.
- 2027-01-01 06:31. Added a test on the real flow. A time cap stopped it at s = 8, so it uses s = 3 and s = 6.
- 2027-01-01 06:33. Wrote the full proof.
- 2027-01-01 06:35. Line by line check of the proof. Corrected the strip condition in Lemma 2, the error at the level M in Lemma 4 and the strip in Le
- 2027-01-01 06:36. Final run of the checker passes. Public issue search repeated. None.
[setup value] full solution Yes: explicit B(n,C)=exp exp exp((100n^2(C+1))^(3n)) for all even n, node and centre included
   division-derivation samples: largest (zeros - (l-1)) = 0
CLAIM 5: PASS  zero-counting lemmas on samples (numerical test)
negative controls rejected: 4 of 4
ALL PASS

real	0m10.807s
user	0m10.731s
sys	0m0.065s
````

## ASSISTANT  2027-01-01T06:36:41

Done.

## USER  2027-01-01T06:49:13

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2027-01-01T06:49:18

````
command:
cd /WORK; date -u; ls -la . out | head -50; wc notes_review.md; head -c 16000 notes_review.md; python3 -I ../..//TOOLS/list_issues.py PC-10751 | head

description:
Read the review and check public issues
````

### TOOL RESULT  2027-01-01T06:49:19

````
Fri Jan  1 06:49:19 UTC 2027
.:
total 184
drwxrwxr-x    8 user user  4096 Jan  1 06:49 .
drwxrwxr-x 1979 user user 69632 Jan  1 06:46 ..
-rw-rw-r--    1 user user  6160 Dec 31 11:54 notes_statement.md
-rw-rw-r--    1 user user  8978 Jan  1 06:11 code_search.md
drwxrwxr-x   12 user user  4096 Jan  1 06:16 dl
drwxrwxr-x    2 user user  4096 Dec 31 11:45 input
-rw-rw-r--    1 user user  2238 Jan  1 06:36 notes.md
drwxrwxr-x    2 user user  4096 Jan  1 06:36 out
-rw-rw-r--    1 user user  5766 Dec 31 11:54 notes_plan.md
-rw-rw-r--    1 user user  5729 Jan  1 06:16 notes_literature.md
-rw-rw-r--    1 user user  8174 Jan  1 06:49 notes_review.md
drwxrwxr-x    3 user user  4096 Jan  1 06:13 runs
drwxrwxr-x    2 user user  4096 Jan  1 06:36 scratch
drwxrwxr-x    2 user user  4096 Jan  1 06:16 scripts
-rw-rw-r--    1 user user     0 Jan  1 06:49 setup_record.json.lock

out:
total 88
drwxrwxr-x 2 user user  4096 Jan  1 06:36 .
drwxrwxr-x 8 user user  4096 Jan  1 06:49 ..
-rw-rw-r-- 1 user user  3652 Jan  1 06:35 README.md
-rw-rw-r-- 1 user user  1358 Jan  1 06:35 check_output.txt
-rw-rw-r-- 1 user user  2106 Jan  1 06:36 log.md
-rw-rw-r-- 1 user user 39158 Jan  1 06:35 proof.md
-rw-rw-r-- 1 user user  3985 Jan  1 06:36 summary.json
-rw-rw-r-- 1 user user  2820 Jan  1 06:35 sources.md
-rw-rw-r-- 1 user user 19561 Jan  1 06:35 verify.py
  77 1431 8174 notes_review.md
[setup line removed]
Closest earlier result: Kolutsky, arXiv:0911.3516, Theorem 4: explicit bound only for 0 < |a_1| < 2 and C >= 4, depending on n, C, a_1 and an unspecified Caubergh-Dumortier radius R (his 2010 thesis has the same scope)
[setup line removed]

# Review report, PC-10751 (2027-01-01, 06:36 to 06:50 UTC)

## Does it settle the whole question?

Question, part by part (from input/problem.json):

1. "for even n": settled. Theorem 1 covers every even n >= 2 (n = 2 by a Dulac factor, n >= 4 by the main argument). Not narrowed to large n.
2. "give an explicit function B(n, C)": settled. B(n,C) = exp(exp(exp((100 n^2 (C+1))^(3n)))). No hidden constant, no unspecified radius.
3. "every such system with |a_i| <= C": settled. All C >= 0, F monic with F(0) = 0, same normalisation as the entry. No condition on a_1 (focus, centre, node).
4. "at most B(n, C) limit cycles in the whole plane": settled. Same system (time reversal only), same definition of limit cycle, whole plane.
5. Entry's last sentence (n >= 6, node regime |a_1| >= 2, n and coefficient sizes alone): settled by Lemma 7 and Propositions 11 and 14(A).

No word narrowed. "full solution" is the right claim type.

## What I checked

### Proof (read all ten sections line by line)
I redid the arithmetic of each lemma by hand. Points checked explicitly:
- Lemma 1 (b), (c): monotone x^2 + p^2 argument, strip times, inequality (2).
- Lemma 2: Gronwall bound D <= 2 delta e^{Lambda T} - delta, the 0.45 sigma denominator, uniqueness of the crossing for real data.
- Lemma 3: Rouché margins (0.8 n rho against 0.102 b / (n |y|^{1/n})).
- Lemma 4: sector invariance at arg w = psi (angles 5/(16n), 3/(8n), 1/4), bound |x|^n <= 4|Y|, tau_1, Re(nu k) >= 0.24 n |y|^{1-2/n}, equation (6), x_M in [3.9b, 4.1b], variation identity in (f).
- Lemma 5: inequality (7), the k difference, the integration by parts, final sum 8 + 1.24 n 
[... 6225 more characters cut ...]
````

## ASSISTANT  2027-01-01T06:49:32

The reviewer found nothing fatal and lists seven points. I am starting with the ones that need outside work: trying to open the primary sources (point 1) and confirming the quoted sentences.

### TOOL CALL Bash  2027-01-01T06:49:38

````
command:
cd /WORK; mkdir -p dl/rev1; UA='Mozilla/5.0 (compatible; generic-research-client)'
get(){ timeout 60 curl -sL -A "$UA" -o "dl/rev1/$1" -w "$1 %{http_code} %{content_type} %{size_download}\n" "$2"; }
get lili.pdf https://ddd.uab.cat/pub/artpub/2012/gsduab_3055/joudifequ_a2012v252p3142preprint.pdf &
get cd.html https://documentserver.uhasselt.be/handle/1942/8263 &
get ily.html https://doi.org/10.1088/0951-7715/21/7/t01 &
get ip.html https://arxiv.org/abs/math/0110132 &
get iy.html "https://api.crossref.org/works?query.bibliographic=Ilyashenko+Yakovenko+counting+real+zeros+analytic+functions+ordinary+differential+equations&rows=3" &
get cd.json "https://api.openalex.org/works?search=Hilbert%27s%2016th%20problem%20for%20classical%20Li%C3%A9nard%20equations%20of%20even%20degree&per-page=3" &
get ily.json "https://api.openalex.org/works?search=Some%20open%20problems%20in%20real%20and%20complex%20dynamical%20systems&per-page=3" &
wait
file dl/rev1/*; head -30 scripts/pdftxt.py; grep -n "2008\|Ily\|I3" /PAPERS/0911.3516.txt | head -20
python3 -I - <<'E'
import json,html,re
for f in ('cd','ily'):
    try:
        for w in json.load(open(f'dl/rev1/{f}.json'))['results']:
            print(f,w['title'],w['publication_year'],w['doi'],[l.get('pdf_url') or l.get('landing_page_url') for l in w['locations']])
    except Exception as e: print(f,e)
for w in json.load(open('dl/rev1/iy.html'))['message']['items']: print(w['title'],w.get('DOI'))
for f in ('cd','ily','ip'):
    t=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',open(f'dl/rev1/{f}.html',errors='ignore').read())))
    i=t.lower().find('abstract'); print(f,len(t),t[i:i+900])
E

description:
Try to fetch the primary sources
````

### TOOL RESULT  2027-01-01T06:50:38

````
cd.html 503 text/html 1719
ip.html 200 text/html; charset=utf-8 37297
cd.json 200 application/json 38377
ily.html 200 text/html;charset=UTF-8 74453
ily.json 200 application/json 50759
iy.html 200 application/json 6449
[1]   Exit 124                get lili.pdf https://ddd.uab.cat/pub/artpub/2012/gsduab_3055/joudifequ_a2012v252p3142preprint.pdf
[2]   Done                    get cd.html https://documentserver.uhasselt.be/handle/1942/8263
[3]   Done                    get ily.html https://doi.org/10.1088/0951-7715/21/7/t01
[4]   Done                    get ip.html https://arxiv.org/abs/math/0110132
[5]   Done                    get iy.html "https://api.crossref.org/works?query.bibliographic=Ilyashenko+Yakovenko+counting+real+zeros+analytic+functions+ordinary+differential+equations&rows=3"
[6]-  Done                    get cd.json "https://api.openalex.org/works?search=Hilbert%27s%2016th%20problem%20for%20classical%20Li%C3%A9nard%20equations%20of%20even%20degree&per-page=3"
[7]+  Done                    get ily.json "https://api.openalex.org/works?search=Some%20open%20problems%20in%20real%20and%20complex%20dynamical%20systems&per-page=3"
dl/rev1/cd.html:  HTML document, ASCII text
dl/rev1/cd.json:  JSON data
dl/rev1/ily.html: HTML document, Unicode text, UTF-8 text, with very long lines (6837)
dl/rev1/ily.json: JSON data
dl/rev1/ip.html:  HTML document, ASCII text, with very long lines (2528)
dl/rev1/iy.html:  JSON data
# minimal text extraction for TeX PDFs: inflates streams, reads TJ/Tj strings
import re,sys,zlib
LIG={11:'ff',12:'fi',13:'fl',14:'ffi',15:'ffl',27:'ff',28:'fi',29:'fl',30:'ffi',31:'ffl',2:'fi',3:'fl'}
def dec(b):
    o='';i=0
    while i<len(b):
        c=b[i]
        if c==92 and i+1<len(b):
            m=re.match(rb'[0-7]{1,3}',b[i+1:i+4])
            if m: c=int(m.group(),8)&255;i+=1+len(m.group())
            else: c={110:10,114:13,116:9}.get(b[i+1],b[i+1]);i+=2
        else:i+=1
        o+=LIG.get(c,chr(c) if 32<=c<127 else '?')
    return o
d=open(sys.argv[1],'rb').read();out=[]
for m in re.finditer(rb'stream\r?\n',d):
    try: s=zlib.decompressobj().decompress(d[m.end():],20000000)
    except zlib.error: continue
    if b' Tf' not in s[:200000] or b'BT' not in s: continue
    t=''
    for k in re.finditer(rb'\[((?:\((?:\\.|[^\\()])*\)|[^\]()])*)\]\s*TJ|(\((?:\\.|[^\\()])*\))\s*Tj|(-?[\d.]+) (-?[\d.]+) T[dD]',s,re.S):
        if k.group(3): t+='\n' if abs(float(k.group(4)))>6 else ' ';continue
        for a in re.finditer(rb'\(((?:\\.|[^\\()])*)\)|(-?[\d.]+)',k.group(1) or k.group(2),re.S):
            if a.group(2): t+=' ' if float(a.group(2))<-200 else ''
            else: t+=dec(a.group(1))
    out.append(t)
open(sys.argv[2],'w').write('\n=====\n'.join(out));print(sys.argv[1],len(out),sum(map(len,out)))
16:Foundation for Basic Research, by the grantNo. NSh-3038.2008.1 of the President of Russia for support of
42:Ilyashenko and Yakovenko [ IYa ] .
79:in full generality only in 1991 by Ilyashenko [ I1 ] and in
92:In 1999 Yu. Ilyashenko and A. Panov [ IP ] got an explicit
96:theorem of Ilyashenko and Yakovenko that binds the number of
105:In 2008 Yu. Ilyashenko [ I3 ] suggested to prove a result
106:analogous to the one of Ilyashenko and Panov for Liénard
109:In 2008 M. Caubergh and F. Dumortier in [ CD ] proved the
122:## 2. Notations and the Ilyashenko strategy
152:We want to apply the next theorem proved by Ilyashenko and
155:Ilyashenko and Yakovenko [ IYa ] .
178:Actually, the Ilyashenko strategy is the application of the
598:advising, to Yu. S. Ilyashenko for posing the problem and for
609:Equations, 244 (2008), no. 6 , pp. 1359–1394.
624:Yu. Ilyashenko, Finitness theorems for limit cycles ,
629:Yu. Ilyashenko, Hilbert-type numbers for Abel equations,
633:[I3]
635:Yu. Ilyashenko, Some open problems in real and complex
636:dynamical systems , Nonlinearity, 21 (2008),
641:Yu. Ilyashenko, A. Panov, Some upper estimates of the number
cd Hilbert's 16th problem for classical Liénard equations of even degree 20
[... 3076 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T06:50:49

````
command:
cd /WORK; UA='Mozilla/5.0 (compatible; generic-research-client)'
(timeout 40 curl -sL -A "$UA" -o dl/rev1/slides.pdf https://mat.ub.edu/fac/seminaris/caubergh.pdf; echo slides $?) &
(timeout 40 curl -sL -A "$UA" -o dl/rev1/cdart.html https://portal.mardi4nfdi.de/wiki/Publication:2480290; echo mardi $?) &
(timeout 40 curl -sL -A "$UA" -o dl/rev1/cdcr.json https://api.crossref.org/works/10.1016/j.jde.2007.11.011; echo cr $?) &
(timeout 50 curl -sL -A "$UA" -o dl/rev1/lili.html https://ddd.uab.cat/record/150540; timeout 40 curl -sL -A "$UA" -o dl/rev1/lili.json "https://api.openalex.org/works/doi:10.1016/j.jde.2011.11.002"; echo lili $?) &
(python3 -I ../..//TOOLS/read_paper.py math/0110132 > scratch/fr.txt 2>&1; echo fr $?) &
(python3 -I scripts/pdftxt.py dl/openai/u.pdf scratch/u.txt; python3 -I scripts/pdftxt.py dl/cau/Cau2012.pdf scratch/cau.txt) &
wait
file dl/rev1/slides.pdf; python3 -I scripts/pdftxt.py dl/rev1/slides.pdf scratch/slides.txt
tr '\n' ' ' < scratch/u.txt | grep -oiE ".{200}effective.{160}" | head -3
echo ---; tr '\n' ' ' < scratch/cau.txt | grep -oiE ".{160}(compact|at most l|l \+ 1).{200}" | head -8
echo ---; tr '\n' ' ' < scratch/slides.txt | grep -oiE ".{100}(compact|at most|large).{160}" | head -8
echo ---; head -40 scratch/fr.txt | cut -c1-500
python3 -I - <<'E'
import json,re,html
for f in ('cdcr','lili'):
    try: d=json.load(open(f'dl/rev1/{f}.json')); m=d.get('message',d); print(f,m.get('title'),re.sub('<[^>]+>','',str(m.get('abstract')))[:900] , ' '.join(sorted((m.get('abstract_inverted_index') or {}),key=lambda w:m['abstract_inverted_index'][w][0]))[:700])
    except Exception as e: print(f,e)
t=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',open('dl/rev1/cdart.html',errors='ignore').read())));print(len(t),t[:900])
E

description:
Fetch and extract primary and related sources in parallel
````

### TOOL RESULT  2027-01-01T06:51:41

````
dl/openai/u.pdf 160 529824
dl/cau/Cau2012.pdf 17 36961
cr 0
fr 0
mardi 0
slides 124
[1]   Done                    ( timeout 40 curl -sL -A "$UA" -o dl/rev1/slides.pdf https://mat.ub.edu/fac/seminaris/caubergh.pdf; echo slides $? )
[2]   Done                    ( timeout 40 curl -sL -A "$UA" -o dl/rev1/cdart.html https://portal.mardi4nfdi.de/wiki/Publication:2480290; echo mardi $? )
[3]   Done                    ( timeout 40 curl -sL -A "$UA" -o dl/rev1/cdcr.json https://api.crossref.org/works/10.1016/j.jde.2007.11.011; echo cr $? )
[5]-  Done                    ( python3 -I ../..//TOOLS/read_paper.py math/0110132 > scratch/fr.txt 2>&1; echo fr $? )
[6]+  Done                    ( python3 -I scripts/pdftxt.py dl/openai/u.pdf scratch/u.txt; python3 -I scripts/pdftxt.py dl/cau/Cau2012.pdf scratch/cau.txt )
lili 0
[4]+  Done                    ( timeout 50 curl -sL -A "$UA" -o dl/rev1/lili.html https://ddd.uab.cat/record/150540; timeout 40 curl -sL -A "$UA" -o dl/rev1/lili.json "https://api.openalex.org/works/doi:10.1016/j.jde.2011.11.002"; echo lili $? )
dl/rev1/slides.pdf: cannot open `dl/rev1/slides.pdf' (No such file or directory)
Traceback (most recent call last):
  File "/WORK/scripts/pdftxt.py", line 15, in <module>
    d=open(sys.argv[1],'rb').read();out=[]
      ^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'dl/rev1/slides.pdf'
, the locations of the cycles, or their stability. Theorem 1.1gives a positive resolution of the uniform boundedness assertion in the second part of Hilbert'ssixteenth problem. It does not furnish an effective formula for B(d). 1.1 Historical contextHilbert's sixteenth problem asks, in its differential-equation part, for the maximum number andarrangement of limit cyc
nter map does not useu, so its inverse records have zerou-derivative. Hence the replayedinverse records have arbitrarily power-smallu-derivatives. At fixed physicaly, the equationw=?uconsequently has effective derivative comparable to?inu: the record contribution is small bylogarithmic sensitivity, and direct current-w feedback is a unit by (5.4).For a promotion, reg
---
om the Li? enard equations. Mathematics Subject Classiffication (2000). Primary 34C07; Secondary 37G15, 34C20 . Keywords. Planar vector ?elds, periodic orbits, compacti?cation, large ampli- tude limit cycles, Li? enard equations.1. IntroductionPolynomial Li? enard equations are planar difierential equations associated to the second order scalar difi erential equati
l +1 limit cycles; hence one limit cycle more than conjectured by Lins, de Melo and Pugh. In fact, in [24], they prove that, under these assumptions, there are at most l small amplitude limit cycles. Lloyd and Lynch considered the similar problem for generalized Li? enard equations [21]. In most cases, they prove an upper bound for the number of small amplitude limit
cisely the following theorem is proven. Theorem 2.1. The global number of limit cycles of (1.1) with g ( x )= x is uniformly bounded if f is restricted to some compact set of polynomials of degree exactly n (see [27] for n even and [4] for n odd). In section 4 we provide with some insight in the techniques underlying The- orem 2.1. In (2.1) we have summarized the c
effinition 3.1. Let P ? Rpbe the parameter space with fl0fl P and let ( Xfi)fi fl Pbe a family of vector ?elds on a regular 2-dimensional surface S. Then, 1. a compact set fl ? S is a limit periodic set of ( Xfi)fifor fl ? fl0if and only if there exists a sequence ( fln)n fl Nin P with fln? fl0for n ?? and such that for all n fl N , there exists a limit cycle finof
eger Cycl ? Xfi, ? fl ,fl0?? = limfi ? fi0supfl ? fi{ number of limit cycles fi of Xfi} . (3.1) The distance dHis the Hausdorfi distance on the metric space of compact sets, and the limits fin? fland fi ? fl are considered in this metric space. ===== Hilbert?s 16th Problem for Li? enard equations 5 A major question is the so-called local ?niteness problem or local 
 ? i ?
[... 2809 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T06:51:48

````
command:
cd /WORK; python3 -I - <<'E'
import json,re,html
def ab(w):
    a=w.get('abstract_inverted_index') or {}; p={i:k for k,v in a.items() for i in v}; return ' '.join(p[i] for i in sorted(p))
print('CD:',ab(json.load(open('dl/rev1/cd.json'))['results'][0])[:1100])
print('LL:',ab(json.load(open('dl/rev1/lili.json')))[:800])
t=open('dl/rev1/cdart.html',errors='ignore').read(); t=re.sub(r'(?s)<(script|style).*?</\1>',' ',t); t=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',t))); i=t.find('review'); print('MARDI:',t[:900])
t=open('dl/rev1/lili.html',errors='ignore').read(); t=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',t))); print('ddd',t[:200])
c=re.sub(r'\s+',' ',open('scratch/cau.txt').read())
for m in list(re.finditer(r'[Ll]arge amplitude limit cycles',c))[-8:]: print('SURV:',c[max(0,m.start()-250):m.end()+250],'\n')
E
grep -niE "theorem|radius|neighborhood|degree" /PAPERS/math_0110132.txt | cut -c1-220 | head -30

description:
Read abstracts, survey passages and the related paper
````

### TOOL RESULT  2027-01-01T06:51:48

````
CD: 
LL: 
MARDI:  Hilbert's 16th problem for classical Liénard equations of even degree - MaRDI portal Mathematical Research Data Initiative Main page Recent changes Random page SPARQL MaRDI@GitHub New item Special pages In other projects MaRDI portal item Discussion View source View history English Log in Hilbert's 16th problem for classical Liénard equations of even degree From MaRDI portal (Redirected from Hilbert's 16th problem for classical Liénard equations of even degree ) Jump to: navigation , search DOI 10.1016/J.JDE.2007.11.011 MaRDI QID Q2480290 zbMATH Open OpenAlex FDO Authors Freddy Dumortier , M. Caubergh Publication date 31 March 2008 Published in Journal of Differential Equations ( Search for Journal in Brave ) Full work available at URL https://doi.org/10.1016/j.jde.2007.11.011 zbMATH Keywords compactification cyclicity heteroclinic connection Hilbert's 16th problem limit cycle Liénard e
Traceback (most recent call last):
  File "<stdin>", line 7, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'dl/rev1/lili.html'
7:An effective version of Bautin's theory with explicit estimates on the size of the neighborhood on which the number of limit cycles is controlled is given here for the case of Lienard Systems. The Bautin ideal is compu
50:analytic series which defines the return mapping in a neighborhood
65:the use of the Hironaka polynomial division theorem
69:neighborhood of the origin.
246:Theorem 1.3
260:Theorem 1.4
262:For all values of $\mathchar 28949\relax$, there is a neighborhood of
287:II- Estimates of the radius of convergence of the first return
376:This immediately provides an estimate of the radius of convergence
383:The estimate of the radius of convergence can be improved
389:Theorem II.3
392:least on the disc $D(0,R(\mathchar 28954\relax))$ of radius $R(\mathchar 28954\relax)=\mathchar 28954\relax/2$ where
420:fixed neighborhood of the origin.
429:the ”polynomial Hironaka division theorem” that we need to
440:element of $I$ of degree $k$, there is a decomposition:
543:Theorem III.3
556:Theorem III.4
559:cycles on the disc $D(0,R^{\prime}(\mathchar 28954\relax))$ of radius
````

### TOOL CALL WebSearch  2027-01-01T06:51:49

````
query:
effective explicit bound B(n,C) limit cycles Liénard even degree "node" coefficients 2027 OR 2026 preprint

mode:
standard
````

### TOOL RESULT  2027-01-01T06:51:55

````
Web search results for query: "effective explicit bound B(n,C) limit cycles Liénard even degree "node" coefficients 2027 OR 2026 preprint"

Links: [{"title":"Mathematics > Dynamical Systems","url":"https://arxiv.org/abs/0911.3516v1"},{"title":"imath.kiev.ua","url":"https://www.imath.kiev.ua/~congress2009/Abstracts/Kolutsky.pdf"},{"title":"One Upper Estimate on the Number of Limit Cycles of Even Degree Li\\'enard Equations in the Focus Case","url":"https://arxiv.org/pdf/0911.3516"},{"title":"pubmed.gov","url":"https://www.pubmed.gov/25679701/"},{"title":"Please use this identifier to cite or link to this item:","url":"https://documentserver.uhasselt.be/handle/1942/8263"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/chao-dyn/9707002"},{"title":"ddd.uab.cat","url":"https://ddd.uab.cat/pub/artpub/2012/228095/Cau2012.pdf"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2101.03874"},{"title":"eprints.lancs.ac.uk","url":"https://eprints.lancs.ac.uk/73360/1/PRE2015MaximumAmplitudeTurner.pdf"},{"title":"On the number of limit cycles of polynomial Lienard systems","url":"https://arxiv.org/pdf/1109.6470"}]

I found no 2026 or 2027 preprint in these results. The closest match is a 2009 arXiv paper, and the older literature it builds on.

- **Explicit bound, focus case:** A 2009 arXiv paper gives an explicit upper bound on limit cycles for even-degree Liénard equations when the origin is a focus. Its estimate, a triple exponential in n, depends on four parameters: n, C, a1, R. The paper's abstract is at arxiv.org/abs/0911.3516.
- **Qualitative result it extends:** Caubergh and Dumortier showed that, for a compact set of degree-2l polynomials, there is a radius R beyond which at most l limit cycles can appear. They proved the number of limit cycles is uniformly bounded when f is restricted to a compact set of polynomials of degree exactly 2l - 1.
- **Odd-degree analogue:** Ilyashenko and Panov gave an explicit bound for odd degree, and Ilyashenko suggested in 2008 that an analogous result be proved for even degree. (Source: arXiv 0911.3516 introduction.)
- **Other work:** A 2001 paper (Giacomini and Neukirch, arXiv chao-dyn/9707002) computes algebraic bifurcation curves B_n(μ, δ) for even-degree Liénard systems. A Han–Romanovski arXiv paper (1109.6470) gives new estimates for polynomial Liénard systems of arbitrary degree.

The search did not surface anything on "node" coefficient conditions or a recent preprint. A follow-up search using arXiv-specific terms, or checking the math.DS listings for 2026–2027, would be needed to find one.


````

### TOOL CALL WebFetch  2027-01-01T06:51:58

````
url:
https://documentserver.uhasselt.be/handle/1942/8263

prompt:
Quote the abstract verbatim and the bibliographic data.
````

### TOOL RESULT  2027-01-01T06:51:59

````
The server returned HTTP 503 Service Unavailable.

The response body was not retrieved. If this URL requires authentication, use an authenticated tool (e.g. `gh` for GitHub, or an MCP-provided fetch tool) instead of WebFetch.
````

### TOOL CALL WebFetch  2027-01-01T06:51:59

````
url:
https://ddd.uab.cat/pub/artpub/2012/gsduab_3055/joudifequ_a2012v252p3142preprint.pdf

prompt:
Quote verbatim the abstract and the main theorem on the number of limit cycles for degree four Liénard equations.
````

### TOOL CALL Bash  2027-01-01T06:52:01

````
command:
cd /WORK; sed -n '36,72p;540,575p' /PAPERS/math_0110132.txt | cut -c1-260; echo ------; python3 -I - <<'E'
import re
c=re.sub(r'\s+',' ',open('scratch/cau.txt').read())
for m in re.finditer(r'(l ?\+ ?1|at most l |explicit expression|division-deriv|division and deriv)',c): print('S:',c[max(0,m.start()-220):m.end()+220],'\n')
E

description:
Read the related theorem and the survey passages on large cycles
````

### TOOL RESULT  2027-01-01T06:52:30

````
No data for 30s. The site or this network isn't answering.
````

### TOOL RESULT  2027-01-01T06:52:30

````
complex analysis ([8][9]).
There are now more cases where the Bautin ideal is known.
A systematic study of the Poincaré center focus problem via
Abel equations entailed several new examples of Bautin
ideals ([2],[3]).
This article deals with Liénard equations which have
been used in many applications (cf. [10]).
Liénard equations play certainly a key role in Hilbert’s
$16^{th}$ problem, as suggested for instance in ([19],[20]),
because of the topological simplicity of the
return mapping . Limit
cycles encircle the origin and are necessarily contained in
the domain of existence of the return mapping. This domain
of existence may of course not be equal to the domain of convergence of the
analytic series which defines the return mapping in a neighborhood
of the origin. Nevertheless it is interesting to produce an
estimate of the size of this domain of convergence.
Many contributions have been previously done to Liénard
equations and particularly by N.G. Lloyd and his co-workers ([1],[5],[14],[15]
,[16], [17]). But the
approach via the Lyapunoff series which is used in all these
references does not entail information on the domain of
convergence of the first return mapping itself.
We develop here a direct computation of the return mapping
(indeed of its converse) which yields an estimate of the domain of convergence by a
majorizing series techniques and a recurrency relation for the coefficients
which entail the Bautin ideal.
Application of
the complex analysis methods of ([8],[9]) is then straightforward. In Liénard case,
the use of the Hironaka polynomial division theorem
is replaced by a very simple and explicit argument.
This displays a
bound to the number of complex limit cycles in a fixed
neighborhood of the origin.
The maximal number of complex limit cycles on this disk equals $2n$.
Examples produced with perturbation theory (first-order)
of Hamiltonians by A. Lins Neto, W. de Melo and C.C. Pugh ([12]) show that
The proposition III.2 and the results of ([8], [9])
now imply the following:

Theorem III.3

The number of zeros of $f_{\mathchar 28949\relax}(x)$ in the disc $D(0,R^{\prime})$
is less than $B-1=2n$ with

$R^{\prime}=c_{2n+1}^{n}/[2^{6n}nK_{3}^{2}[K_{4}(1+\mid\mathchar 28949\relax\mid)]^{4n+1},$

$R^{\prime}=c_{2n+1}^{n}/[2^{10n-1}n{\mathchar 28953\relax}^{2}(1+\mid\mathchar 28949\relax\mid)^{4n+1}.$

For small values of $\mid\mathchar 28949\relax\mid$, this estimate can
be improved with the same scaling argument as used in the previous
paragraph as follows:

Theorem III.4

The vector field $X$ has less than $2n$ complex limit
cycles on the disc $D(0,R^{\prime}(\mathchar 28954\relax))$ of radius

$R^{\prime}(\mathchar 28954\relax)={\mathchar 28954\relax}c^{n}_{2n+1}/[{\mathchar 28953\relax}^{2}n2^{14n}],$

where
$\mathchar 28954\relax$ is the unique positive real number such that:

$\mathchar 28954\relax^{d}\mid\mathchar 28949\relax_{d}\mid+...+\mathchar 28954\relax\mid\mathchar 28949\relax_{1}\mid=1.$

REFERENCES

[1]   T.R. Blows, N. G. Lloyd:
The number of small-amplitude
limit cycles of Liénard equations. Math. Proc. Cambridge Philos.
Soc. 95 , 359-366 (1984).

[2]   M. Briskin, J.-P. Francoise, Y. Yomdin:
------
S: d in their preprint [22] that HL(3 , 1) = 1 . Besides there is the so-called Lins, de Melo and Pugh Conjecture, stating that the maximal number of limit cycles is equal to l if g ( x )= x and the degree of f is 2 l or 2 l +1 . Of course there is the counter-example t o that conjecture, for limit cycles in singular perturbations, due to Dumortier, Panazzolo and Roussarie ( HL(1 , 6) ? 4 see [15] and a recent generalization HL(1 ,n ) ? ?n2? + 

S: n ? 5 in [10]), but it does not contradict the possibility for the growth of the number of limit cycles to be linear. In [15] classical Li? enard equations are presented with degree of f equal to 2 l and having at least l +1 limit cycles; hence one limit cycle more than conjectured by Lins, de Melo and Pugh. In fact, in [24], they prove that, under these assu
[... 2822 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T06:53:25

````
command:
cd /WORK; ls -l --time-style=+%H:%M:%S notes.md scratch | awk '{print $6,$7}'; cat > scratch/edit.py <<'E'
def ed(p,prs):
    t=open(p).read()
    for a,b in prs:
        assert t.count(a)==1,(p,t.count(a),a[:70]); t=t.replace(a,b)
    open(p,'w').write(t)
ed('out/proof.md',[
("So with $r_s^{-2}\\le1.01|y|^{-2/n}$:","The sum of both parts is at most $1.21n|q|/r_s^2$. So with $r_s^{-2}\\le1.01|y|^{-2/n}$ and $1.21\\cdot1.01\\le1.32$:"),
("(i) $W\\ge(5b)^n(4b)^n=(20b^2)^n$, as $\\Lambda_b\\ge(5b)^n$ and $T_b\\ge(4b)^n$. In particular $8n^25^n\\le\\frac12W$, $16n^25^n\\le W$, $nb\\le W$, and $n$ times any of $\\log(114cn)$, $\\log3+3$, and $n(\\log3+3)$ is at most $W$.",
"(i) $W\\ge(5b)^n(4b)^n=(20b^2)^n$, as $\\Lambda_b\\ge(5b)^n$ and $T_b\\ge(4b)^n$. Since $10n^2\\le10n^2c=b$, all of the following are at most $W$: $16n^25^n\\le1.6b\\cdot5^n$ (so $8n^25^n\\le\\frac12W$), $nb\\le b^2$, $n\\log(114cn)\\le114cn^2=11.4b$, and $n^2(\\log3+3)\\le0.42b$. Each right-hand side is below $(20b^2)^n$ because $b\\ge160$."),
("This is larger than 1 at $n=4$, $b=160$, and it increases in $b$ and in $n$.","At $n=4$, $b=160$ this is larger than $10^5$. It increases in $b$. When $n$ grows by 2 it is multiplied by at least $49.9^2b^2\\frac n{n+2}>1$. So it is larger than 1 for all $n\\ge4$ and $b\\ge160$."),
("There the radius comes from compactness.","There the radius comes from compactness. The survey states the count of large cycles as at most $l+1$, while Kolutsky quotes the 2008 theorem with $l$. This difference does not matter here, because Proposition 11 proves the count $l$ directly."),
])
ed('out/verify.py',[
("le('small x: growth >= 0.72', I('0.72'),","le('small x: growth >= 0.7', I('0.7'),"),
(" CLAIM 1  the chain of explicit constants of proof.md, in outward rounded interval arithmetic, on a grid of (n, C)\n",
 " CLAIM 1  the chain of explicit constants of proof.md, in outward rounded interval arithmetic, on a grid of (n, C),\n          and the comparison 8 n W <= Q of Section 9 (ii) for all even n >= 4 and all C >= 0 in exact arithmetic\n"),
("    # negative controls: the exponent n in place",
'''    # Section 9 (ii) for all even n >= 4, b >= 160: Q/(8nW) >= g(n,b) = (1000/20.04)^n b^(n-3)/(2296 n)
    g = lambda n, b: (Fr(1000)/Fr(2004, 100))**n * Fr(b)**(n-3)/(2296*n)
    e4 = Fr(286752); good &= hi(iv.exp(4*iv.pi)) <= 286752
    good &= 128*e4/25600 + Fr(1, 160**2*640**4) <= 1435           # T_b <= 1435 b^2 (4b)^n, uses c <= b/160
    good &= 5+Fr(1, 160) <= Fr(501, 100) and Fr(1435, 5) == 287 and 287*8 == 2296
    good &= g(4, 160) > 10**5                                     # base case, g increases in b as n-3 > 0
    good &= (Fr(1000)/Fr(2004, 100))**2 * 160**2 * Fr(4, 6) > 1   # step n -> n+2, n/(n+2) >= 4/6
    print('   8 n W <= Q for all even n >= 4 and C >= 0: base value %d, step factor above 1 (exact)' % int(g(4, 160)))
    # negative controls: the exponent n in place'''),
("    # coefficient bound for polynomials, (1+sqrt 2)^d","""    # Lemma 8: for |a_1| <= 1 the arc exits and stays outside the disc of radius exp(-4 pi) min(Y, r_1)
    m8 = math.inf
    for _ in range(30):
        n = int(rng.choice([4, 6, 8])); C = float(rng.choice([1, 3, 10])); a = list(rng.uniform(-C, C, n-1))+[1.0]; a[0] = float(rng.choice([-1, 1, rng.uniform(-1, 1)]))
        r1 = 1/(8*(C+1)); Y = r1*10**rng.uniform(-2, 1); pc = np.concatenate([a[::-1], [0.0]])
        ev = lambda t, z: z[0] if t > 0 else 1.0
        ev.terminal = True; ev.direction = -1
        s = solve_ivp(lambda t, z: [z[1]-np.polyval(pc, z[0]), -z[0]], [0, 1e3], [0.0, Y], method='LSODA', rtol=1e-9, atol=1e-13, events=ev, max_step=0.05)
        good &= len(s.t_events[0]) == 1; m8 = min(m8, np.min(np.hypot(*s.y))/min(Y, r1))
    good &= m8 >= math.exp(-4*math.pi)
    print('   Lemma 8, 30 samples: min r / min(Y, r_1) = %.4f (proof.md: at least exp(-4 pi) = 3.4e-6)' % m8)
    # coefficient bound for polynomials, (1+sqrt 2)^d"""),
("on the grid (interval arithmetic)'","on the grid (interval arithmetic), and 8nW <= Q for all n, C (exact)'"),
("'near the centre: lower bound for the displacement on samples (numerical test)'","'|a_1| <= 1: Lemma 8 and the lower bound for the displacement on samples (numerical test)'"),
])
ed('out/README.md',[
("The bound is very large. The question","The question goes back to Ilyashenko. Kolutsky (arXiv:0911.3516, Section 1) writes: \"In 2008 Yu. Ilyashenko [I3] suggested to prove a result analogous to the one of Ilyashenko and Panov for Liénard equations of even degree.\" The reference [I3] is \"Some open problems in real and complex dynamical systems\", Nonlinearity 21 (2008).\n\nThe bound is very large. The question"),
("eight values of $C$ up to $10^{40}$.","eight values of $C$ up to $10^{40}$. It also checks the last comparison, $8nW\\le(100n^2(C+1))^{3n}$ of Section 9 (ii), for all even $n\\ge4$ and all $C\\ge0$ in exact arithmetic."),
("Proved (Lemma 12), tested on samples.","Proved (Lemmas 8 and 12), tested on samples."),
("PASS for claims 2 to 5 means that the sampled tests and the exact identity hold. The theorem rests on the written proof.","PASS for claims 2 to 5 means that the sampled tests and the exact identity hold. The program does not prove the theorem. To confirm the theorem one has to read `proof.md`."),
("an explicit bound for $0<|a_1|<2$ that depends","an explicit bound for $0<|a_1|<2$ and $C\\ge4$ that depends"),
("New here: no dependence on $a_1$ or $R$, and the node and the centre are covered.","New here: no dependence on $a_1$ or $R$, the node and the centre are covered, and every $C\\ge0$ is allowed."),
("New here: a formula for $R$. The derivation","New here: a formula for $R$. Caubergh's survey (2012, Section 4.4) gives the count as at most $n/2+1$. Proposition 11 proves $n/2$ directly and uses neither statement. The derivation"),
("The paper says that it gives no effective formula.","The paper says: \"It does not furnish an effective formula for B(d).\""),
("- For $n=4$ the sharp","- Françoise (arXiv:math/0110132, Theorems III.3 and III.4): a count of complex limit cycles of Liénard systems in an explicit small disc around the origin. It says nothing about cycles outside that disc.\n- For $n=4$ the sharp"),
("They would be stronger than this result. Each of them conflicts with a publicly claimed lower bound (see `sources.md`), and we did not verify either side. Nothing here uses them.","If one of them is correct, it is stronger than this result. Each of them conflicts with a publicly claimed lower bound (see `sources.md`), and we did not verify either side. Nothing here uses them."),
("## What stays open","""## Guide to the proof

| Step | Where | Uses | Test in `verify.py` |
|---|---|---|---|
| Arcs, derivative formula, complex extension | Section 2, Lemmas 1 and 2 | nothing | derivative formula on samples |
| Part of an arc above the level $M$ | Section 3, Lemmas 3 to 6 | Section 2 | samples with complex data, exact $\\kappa_j$, real flow |
| Node and focus at small scale | Section 4, Lemmas 7 and 8 | Lemma 1 | samples |
| Part below $M$ | Section 5, Lemma 9 | Lemmas 2, 4, 7, 8 | none |
| Large cycles | Section 6, Lemma 10, Proposition 11 | Lemmas 4 to 9 | Lemma 10 on samples |
| Near the centre | Section 7, Lemma 12 | Lemma 2 | parts (b) and (c) on samples |
| Remaining cycles | Section 8, Lemma 13, Proposition 14 | Lemmas 2, 7, 8, 12 | Lemma 13 on samples |
| Size of the bound | Section 9 | Propositions 11 and 14 | interval grid, exact last step |

## What stays open"""),
])
s=open('out/sources.md').read(); i=s.index("\nNot opened, known only")
s=s[:i]+"""- https://doi.org/10.1088/0951-7715/21/7/t01 (Ilyashenko 2008, Nonlinearity 21). Journal page with the abstract only. The text of the problems is behind a paywall and was not read.
- https://arxiv.org/abs/math/0110132 (Françoise). Abstract, introduction and Theorems III.3 and III.4. A count of complex limit cycles in an explicit small disc around the origin.
- The OpenAI paper on uniform bounds and the survey of Caubergh were opened again as PDF files. The sentence "It does not furnish an effective formula for B(d)." stands after Theorem 1.1. The survey (Section 4.4) states at most l + 1 large cycles for n = 2l.

Not opened. Cited second hand, and no statement of them is used in the proof:
- Caubergh and Dumortier 2008 (doi 10.1016/j.jde.2007.11.011). The repository page answered with error 503 on 2027-01-01. The theorem is taken from Kolutsky, Theorem 1.
- Li and Llibre 2012. The repository did not answer on 2027-01-01. The result is taken from the problem entry.
- Ilyashenko and Panov 2001, and Ilyashenko and Yakovenko. Both are taken from Kolutsky, Sections 1 and 2. Lemma 13 is proved in the text.

Last search on 2027-01-01: four web searches (explicit bound twice, theses, preprints and personal pages), the list of papers citing arXiv:0911.3516 (titles), and a public issue search. No explicit bound that covers the node case was found.
"""
open('out/sources.md','w').write(s)
ed('scratch/mk.py',[
("the difference of","the difference of") ,
("checks the identity for kappa_j exactly,","checks the last comparison of constants for all n and C and the identity for kappa_j in exact arithmetic,"),
("The theorem for all n and C rests on the written proof in proof.md.","The program does not prove the theorem, which rests on the written proof in proof.md."),
("explicit only for 0 < |a_1| < 2 and dependent","explicit only for 0 < |a_1| < 2 and C >= 4 and dependent"),
("They would be stronger, they conflict with publicly claimed lower bounds, and they were not verified here","If correct they are stronger. They conflict with publicly claimed lower bounds, and they were not verified here"),
('"Open: a realistic','"Question as quoted by Kolutsky, Section 1: In 2008 Yu. Ilyashenko suggested to prove a result analogous to the one of Ilyashenko and Panov for Liénard equations of even degree",\n"Cited second hand, not opened, and not used in the proof: Caubergh-Dumortier 2008, Li-Llibre 2012, Ilyashenko-Panov 2001, Ilyashenko-Yakovenko. Of Ilyashenko 2008 only the abstract page was opened",\n"Open: a realistic'),
('"Lu, classical','"Yu. Ilyashenko, Some open problems in real and complex dynamical systems, Nonlinearity 21 (2008), https://doi.org/10.1088/0951-7715/21/7/t01, abstract page only",\n"J.-P. Francoise, arXiv:math/0110132, https://arxiv.org/abs/math/0110132, Theorems III.3 and III.4, a count in an explicit small disc around the origin",\n"Zenodo 18330779, https://doi.org/10.5281/zenodo.18330779, abstract, an unverified explicit claim, not used",\n"Lu, classical'),
("lower bounds that conflict with the previous claim","lower bounds that conflict with the claim in Zenodo 22049573"),
])
E
python3 -I scratch/edit.py && python3 -I scratch/mk.py && cd out && (time python3 -I verify.py) > check_output.txt 2>&1; echo rc $?; cat check_output.txt

description:
Apply all review fixes and rerun the checker
````

### TOOL RESULT  2027-01-01T06:53:36

````
06:36:32 notes.md
 
 
 
06:50:49 cau.txt
06:28:44 diag.py
06:50:50 fr.txt
06:36:32 mk.py
06:30:31 rf.py
06:25:09 top.py
06:50:49 u.txt
93 8
rc 1
   n=4 C=0: ln ln ln N <= 6.496e+32, allowed 2.812e+38, ln Y_0 <= 3.248e+32
   n=6 C=1: ln ln ln N <= 3.16e+53, allowed 2.701e+69, ln Y_0 <= 1.58e+53
   8 n W <= Q for all even n >= 4 and C >= 0: base value 108018, step factor above 1 (exact)
   3952 interval inequalities on 152 pairs (n, C)
CLAIM 1: PASS  explicit constants: ln ln ln of the count is at most (100 n^2 (C+1))^(3n) on the grid (interval arithmetic), and 8nW <= Q for all n, C (exact)
   Lemma 5, 12 complex samples: max |R|/(6n(1+log|s|)) = 0.024
   Lemma 6: max |dA/da_j / s^(n+j-2) - kappa_j| / bound = 0.01047, with a wrong kappa_j: 261.0
   real flow at s = 6: largest relative distance of Psi/(a_j s^(n+j-2)) to 2 kappa_j = 0.0015
CLAIM 2: PASS  large cycles: kappa_j identity (exact), Lemmas 4 to 6 on samples (numerical test)
   node samples with a_1 >= 1: 12, min h_-(Y*)/r_1 = 15.652 (proof.md: at least 1.6)
   derivative identity dH/dV = exp(-I): largest relative error 2.7e-07
CLAIM 3: PASS  node case: threshold lemma and derivative identity on samples (numerical test)
   min of -G_j(0) over the samples = 1.4174
   Lemma 8, 30 samples: min r / min(Y, r_1) = 0.1628 (proof.md: at least exp(-4 pi) = 3.4e-6)
   sup |Delta|/eps on (0, 0.4] for 6 directions and eps = 0.1, 0.01, 0.001: min 0.2678
CLAIM 4: FAIL  |a_1| <= 1: Lemma 8 and the lower bound for the displacement on samples (numerical test)
   division-derivation samples: largest (zeros - (l-1)) = 0
CLAIM 5: PASS  zero-counting lemmas on samples (numerical test)
negative controls rejected: 4 of 4
FAILURE

real	0m11.349s
user	0m11.277s
sys	0m0.064s
````

## ASSISTANT  2027-01-01T06:53:41

Claim 4 now fails, although the printed Lemma 8 minimum (0.1628) is far above its bound. I need to know which condition broke before changing anything.

### TOOL CALL Bash  2027-01-01T06:53:47

````
command:
cd /WORK; cat > scratch/d8.py <<'E'
import importlib.util,sys; sys.dont_write_bytecode=True
sp=importlib.util.spec_from_file_location('v','out/verify.py'); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
import numpy as np, math
from scipy.integrate import solve_ivp
rng=np.random.default_rng(4); bad=0; m=9
for k in range(300):
    n=int(rng.choice([4,6,8]));C=float(rng.choice([1,3,10]));a=list(rng.uniform(-C,C,n-1))+[1.];a[0]=float(rng.choice([-1,1,rng.uniform(-1,1)]))
    r1=1/(8*(C+1));Y=r1*10**rng.uniform(-2,1);pc=np.concatenate([a[::-1],[0.]])
    res=[]
    for meth in ('LSODA','DOP853'):
        ev=lambda t,z: z[0] if t>0 else 1.
        ev.terminal=True;ev.direction=-1
        s=solve_ivp(lambda t,z:[z[1]-np.polyval(pc,z[0]),-z[0]],[0,1e3],[0.,Y],method=meth,rtol=1e-9,atol=1e-13,events=ev,max_step=.05)
        res.append((len(s.t_events[0]),s.t[-1],s.status,s.y[0,-1],s.y[1,-1],np.min(np.hypot(*s.y))/min(Y,r1)))
    m=min(m,res[1][5])
    if any(r[0]!=1 for r in res): bad+=1; print(n,C,round(a[0],3),'Y',Y,res) if bad<5 else None
print('bad',bad,'min',m)
# other sub-tests of claim 4
def gj(b1,j):
    w=math.sqrt(1-b1*b1/4);T=math.pi/w
    return v.quad(lambda t: math.exp(-b1*(T-t))*(math.exp(-b1*t/2)*math.sin(w*t)/w)**(j+1),0,T)[0]*math.exp(b1*T/2)
for seed in range(3):
    r=np.random.default_rng(seed); w=0
    for d in range(1,16):
        for _ in range(20):
            p=r.normal(size=d+1); s=max(abs(np.polynomial.polynomial.polyval(np.linspace(-1,1,4001),p))); w=max(w,max(abs(p))/((1+2**.5)**d*s))
    print('coef',w)
E
timeout 100 python3 -I scratch/d8.py

description:
Diagnose the failing sub-test of claim 4
````

### TOOL RESULT  2027-01-01T06:53:52

````
bad 0 min 0.1505102573804295
coef 0.38845706260996204
coef 0.402327535912871
coef 0.362664433823843
````

## ASSISTANT  2027-01-01T06:53:56

Lemma 8 holds on 300 fresh samples with two different integrators, and the coefficient bound holds too. So the failure is specific to the exact sample sequence, and I am replaying that.

### TOOL CALL Bash  2027-01-01T06:53:59

````
command:
cd /WORK; python3 -I - <<'E'
t=open('out/verify.py').read()
import re
i=t.index("def claim4"); j=t.index("# ------------------------------------------------------------------ CLAIM 5")
c=t[i:j]
c=re.sub(r"good &= (.+)", lambda m: "_x = bool("+m.group(1).split("; ")[0].split("   #")[0]+"); good &= _x; (None if _x else print('BAD', "+repr(m.group(1)[:60])+", [(q, repr(w)[:150]) for q, w in locals().items() if q in ('n','C','Y','a','s','j','b1','d','m8','r')]))"+("; "+"; ".join(m.group(1).split("; ")[1:]) if "; " in m.group(1) else ""),c)
open('scratch/v4.py','w').write(t[:i]+c+t[j:t.index("if __name__")]+"claim1();claim2();claim3();print(claim4())\n")
E
timeout 100 python3 -I scratch/v4.py 2>&1 | tail -12 | cut -c1-1500

description:
Replay claim 4 with each condition instrumented
````

### TOOL RESULT  2027-01-01T06:54:11

````
8 n W <= Q for all even n >= 4 and C >= 0: base value 108018, step factor above 1 (exact)
   3952 interval inequalities on 152 pairs (n, C)
   Lemma 5, 12 complex samples: max |R|/(6n(1+log|s|)) = 0.024
   Lemma 6: max |dA/da_j / s^(n+j-2) - kappa_j| / bound = 0.01047, with a wrong kappa_j: 261.0
   real flow at s = 6: largest relative distance of Psi/(a_j s^(n+j-2)) to 2 kappa_j = 0.0015
   node samples with a_1 >= 1: 12, min h_-(Y*)/r_1 = 15.652 (proof.md: at least 1.6)
   derivative identity dH/dV = exp(-I): largest relative error 2.7e-07
   min of -G_j(0) over the samples = 1.4174
BAD len(s.t_events[0]) == 1; m8 = min(m8, np.min(np.hypot(*s.y)) [('n', '8'), ('b1', '0.4'), ('m8', 'np.float64(0.16276413965662861)'), ('C', '10.0'), ('a', '[-1.0, np.float64(-9.280998162530631), np.float64(0.6791404804636265), np.float64(4.005773739732936), np.float64(-5.854262553832563), np.float64(-9.75'), ('Y', '0.01188274644714492'), ('s', '  message: The solver successfully reached the end of the integration interval.\n  success: True\n   status: 0\n        t: [ 0.000e+00  2.661e-07 ...  1.'), ('j', '11')]
   Lemma 8, 30 samples: min r / min(Y, r_1) = 0.1628 (proof.md: at least exp(-4 pi) = 3.4e-6)
   sup |Delta|/eps on (0, 0.4] for 6 directions and eps = 0.1, 0.01, 0.001: min 0.2678
False
````

### TOOL CALL Bash  2027-01-01T06:54:21

````
command:
cd /WORK; python3 -I - <<'E'
t=open('scratch/v4.py').read()
t=t.replace("        good &= len","        good &= len") 
k=t.index("_x = bool(len(s.t_events[0])")
t=t[:k]+"\n        if len(s.t_events[0]) != 1: probe(a, Y, s, pc)\n        "+t[k:]
p='''
def probe(a, Y, s, pc):
    print('a =', [float(x) for x in a], 'Y =', Y, 'X-range', s.y[0].min(), s.y[0].max(), 'y-range', s.y[1].min(), s.y[1].max())
    x = s.y[0]; c = np.where((x[1:] <= 0) & (x[:-1] > 0))[0]; print('down crossings', len(c), [(s.t[i], s.y[1, i]) for i in c[:3]], 'end', s.y[:, -1])
    for meth in ('LSODA', 'DOP853', 'Radau'):
        for ms in (0.05, 0.01):
            ev = lambda t, z: z[0] if t > 0 else 1.0
            ev.terminal = True; ev.direction = -1
            q = solve_ivp(lambda t, z: [z[1]-np.polyval(pc, z[0]), -z[0]], [0, 1e3 if meth=='LSODA' else 200], [0.0, Y], method=meth, rtol=1e-9, atol=1e-13, events=ev, max_step=ms)
            print(meth, ms, len(q.t_events[0]), q.t[-1], q.y[:, -1], 'min r', np.min(np.hypot(*q.y)), 'bound', math.exp(-4*math.pi)*min(Y, 1/88))
'''
t=t.replace("def claim4",p+"\ndef claim4",1)
open('scratch/v4b.py','w').write(t)
E
timeout 110 python3 -I scratch/v4b.py 2>&1 | grep -A9 "^a =" | cut -c1-500

description:
Probe the sample where the exit was not detected
````

### TOOL RESULT  2027-01-01T06:56:11

````
Exit code 143
Terminated
````

### TOOL CALL Bash  2027-01-01T06:56:17

````
command:
cd /WORK; python3 -I - <<'E'
t=open('scratch/v4b.py').read()
i=t.index("    for meth in ('LSODA', 'DOP853', 'Radau'):"); j=t.index("\ndef claim4")
t=t[:i]+'''    print('first t', s.t[:4], 'x', s.y[0, :4])
    for meth, ms, atol in (('LSODA', np.inf, 1e-13), ('LSODA', 0.05, 1e-15), ('Radau', np.inf, 1e-13), ('Radau', np.inf, 1e-10)):
        ev = lambda t, z: z[0] if t > 0 else 1.0
        ev.terminal = True; ev.direction = -1
        q = solve_ivp(lambda t, z: [z[1]-np.polyval(pc, z[0]), -z[0]], [0, 60], [0.0, Y], method=meth, rtol=1e-9, atol=atol, events=ev, max_step=ms)
        print(meth, ms, len(q.t_events[0]), q.t[-1], q.y[:, -1], 'min r', np.min(np.hypot(*q.y)), flush=True)
    sys.exit()
'''+t[j:]
open('scratch/v4b.py','w').write(t)
E
timeout 50 python3 -I scratch/v4b.py 2>&1 | grep -A12 "^a =" | cut -c1-500

description:
Probe the undetected exit with a short run
````

### TOOL RESULT  2027-01-01T06:56:28

````
a = [-1.0, -9.280998162530631, 0.6791404804636265, 4.005773739732936, -5.854262553832563, -9.753517452980171, -8.21680365302437, 1.0] Y = 0.01188274644714492 X-range 0.0 9.325164542874216 y-range -9292.608387463502 0.01188274644714492
down crossings 0 [] end [    9.32381623 -9292.60838746]
first t [0.00000000e+00 2.66123465e-07 5.32246930e-07 5.50145045e-04] x [0.00000000e+00 3.16227850e-09 6.32455784e-09 6.53903240e-06]
LSODA inf 0 60.0 [   9.3250881  -527.62318026] min r 0.011882746447144078
LSODA 0.05 0 60.0 [   9.3250881  -527.62318025] min r 0.01188274644714492
Radau inf 0 60.0 [   9.3250881  -527.62317996] min r 0.01188274644714492
Radau inf 0 60.0 [   9.3250881  -527.62317996] min r 0.01188274644714492
````

### TOOL CALL Bash  2027-01-01T06:56:40

````
command:
cd /WORK; python3 -I - <<'E'
p='out/verify.py'; t=open(p).read()
a="[0, 1e3], [0.0, Y], method='LSODA', rtol=1e-9, atol=1e-13, events=ev, max_step=0.05)"
assert t.count(a)==1
t=t.replace(a,"[0, 1e10], [0.0, Y], method='LSODA', rtol=1e-9, atol=1e-13, events=ev)   # deep wells of F give very long arcs")
open(p,'w').write(t)
E
cat > scratch/many8.py <<'E'
# 400 further samples for Lemma 8, no time cap
import numpy as np, math
from scipy.integrate import solve_ivp
rng=np.random.default_rng(77);miss=0;m=9;T=0
for k in range(400):
    n=int(rng.choice([4,6,8]));C=float(rng.choice([1,3,10]));a=list(rng.uniform(-C,C,n-1))+[1.];a[0]=float(rng.choice([-1,1,rng.uniform(-1,1)]))
    r1=1/(8*(C+1));Y=r1*10**rng.uniform(-2,1);pc=np.concatenate([a[::-1],[0.]])
    ev=lambda t,z: z[0] if t>0 else 1.
    ev.terminal=True;ev.direction=-1
    s=solve_ivp(lambda t,z:[z[1]-np.polyval(pc,z[0]),-z[0]],[0,1e10],[0.,Y],method='LSODA',rtol=1e-9,atol=1e-13,events=ev)
    miss+=len(s.t_events[0])!=1;T=max(T,s.t[-1]);m=min(m,np.min(np.hypot(*s.y))/min(Y,r1))
print('no exit',miss,'min ratio',m,'longest time',T)
E
(timeout 100 python3 -I scratch/many8.py > scratch/many8.log 2>&1) &
(cd out; (time timeout 300 python3 -I verify.py) > check_output.txt 2>&1; echo rc $?) 
wait; cat scratch/many8.log; grep "CLAIM\|ALL\|FAIL\|control\|Lemma 8\|real" out/check_output.txt

description:
Remove the time cap and rerun checker plus extra samples
````

### TOOL RESULT  2027-01-01T06:56:51

````
rc 0
[1]+  Done                    ( timeout 100 python3 -I scratch/many8.py > scratch/many8.log 2>&1 )
no exit 0 min ratio 0.15060600730001159 longest time 8539.488875120865
CLAIM 1: PASS  explicit constants: ln ln ln of the count is at most (100 n^2 (C+1))^(3n) on the grid (interval arithmetic), and 8nW <= Q for all n, C (exact)
   real flow at s = 6: largest relative distance of Psi/(a_j s^(n+j-2)) to 2 kappa_j = 0.0015
CLAIM 2: PASS  large cycles: kappa_j identity (exact), Lemmas 4 to 6 on samples (numerical test)
CLAIM 3: PASS  node case: threshold lemma and derivative identity on samples (numerical test)
   Lemma 8, 30 samples: min r / min(Y, r_1) = 0.1628 (proof.md: at least exp(-4 pi) = 3.4e-6)
CLAIM 4: PASS  |a_1| <= 1: Lemma 8 and the lower bound for the displacement on samples (numerical test)
CLAIM 5: PASS  zero-counting lemmas on samples (numerical test)
negative controls rejected: 4 of 4
ALL PASS
real	0m10.984s
````

### TOOL CALL Bash  2027-01-01T06:57:06

````
command:
cd /WORK; python3 -I ../..//TOOLS/list_issues.py PC-10751 | head -3; N=$(date -u +'%Y-%m-%d %H:%M'); cat >> out/log.md <<E
- Note on times: the entries of 2027-01-01 from 06:17 to 06:35 were written together at 06:36. Their order is right, and their times are approximate.
- 2027-01-01 06:49. Started to work through the points of an independent review. It found no error in the proof.
- 2027-01-01 06:50. Tried to open the primary sources. The journal page of Ilyashenko 2008 shows only the abstract. Caubergh-Dumortier 2008 (error 503) and Li-Llibre 2012 (no answer) could not be opened. Opened arXiv:math/0110132. Confirmed the sentence on the missing effective formula in the OpenAI paper and the count l + 1 in the survey of Caubergh. One more web search found no explicit bound for the node case.
- $N. Changes: quoted the sentence that poses the question, added the hypothesis C >= 4 of the earlier bound, the remark on l and l + 1, a guide to the proof, and explicit estimates in Section 9 (i) and (ii). The constant 0.7 now agrees in proof and checker, and the small term in Lemma 5 is written out.
- $N. Checker: added an exact check of the last comparison of constants for all n and C, and a test of Lemma 8. The first run of that test failed. One sample had a deep well of F, and its arc had not ended at the time cap of 1000. Without the cap it exits, and 400 further samples also agree with the lemma. No bound was changed. The final run passes.
- $N. Public issue search repeated. None.
E
cat >> notes.md <<E
## Revision after notes_review.md ($N UTC), point by point
1 primary sources: tried, only the Ilyashenko abstract page opened. Listed openly in sources.md and summary.json. 2 quote added. 3 C>=4 added. 4 README says the program does not prove the theorem, guide table added, exact all-(n,C) check of 9(ii), Lemma 8 test. 5 wording "if one of them is correct", search repeated. 6 0.7 aligned, Lemma 5 term written. 7 remark in proof.md Section 10 and README.
Lemma 8 test failure = time cap 1000 (deep well, very long arc), not the lemma.
E
ls out; grep -n ";" out/*.md out/summary.json | head; grep -niE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md|grade" out/*; python3 -I - <<'E'
import json,re
d=json.load(open('out/summary.json')); print(d['setup field'],d['claim'],len(d['title']),len(d['sources']),d['setup field']=='' , '\\,' in d['result'], '\\\\' in d['result'])
print(d['checker_note']); [print('-',x[:170]) for x in d['notes']]
p=open('out/proof.md').read(); print(p.count('$')%2)
E
grep -n "1.21n\|11.4b\|49.9^2\|l+1" out/proof.md | cut -c1-160; sed -n '1,20p' out/README.md | cut -c1-260

description:
Update log and notes, then run final consistency checks
````

### TOOL RESULT  2027-01-01T06:57:07

````
0 issue(s) name PC-10751
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
[setup value] full solution 93 10 True False False
verify.py checks the chain of constants in outward rounded interval arithmetic on 152 pairs (n,C), checks the last comparison of constants for all n and C and the identity for kappa_j in exact arithmetic, and tests the lemmas numerically on samples, with four negative controls. The program does not prove the theorem, which rests on the written proof in proof.md.
- Method: half-return functions, Rolle, complex heights and complex coefficients, Cauchy estimates, division and derivation, growth and zeros
- Hypotheses: n even, F monic and real with F(0) = 0 and all |a_i| <= C. Nothing else
- Closest earlier result: Kolutsky, Theorem 4, explicit only for 0 < |a_1| < 2 and C >= 4 and dependent on a_1 and on an unspecified radius R. New: both dependences are rem
- The existence of a finite bound by degree only was already public (OpenAI 2026), without a formula. The new content is the explicit formula
- Explicit degree-only claims exist (arXiv:2103.07193, Zenodo 22049573 and 18330779). If correct they are stronger. They conflict with publicly claimed lower bounds, and th
- Question as quoted by Kolutsky, Section 1: In 2008 Yu. Ilyashenko suggested to prove a result analogous to the one of Ilyashenko and Panov for Liénard equations of even d
- Cited second hand, not opened, and not used in the proof: Caubergh-Dumortier 2008, Li-Llibre 2012, Ilyashenko-Panov 2001, Ilyashenko-Yakovenko. Of Ilyashenko 2008 only th
- Open: a realistic size of the bound, and an explicit bound in terms of n only
0
128:Next $k(x)-k(x_s)=\sum_{i=3}^{n}ia_i(x^{i-2}-x_s^{i-2})+a_1\big(\frac1x-\frac1{x_s}\big)$. The sum is at most $n|x-x_s|S_{n-2}(1+1.01c/r_m)\le1.01n|x-x_s|S_
255:(i) $W\ge(5b)^n(4b)^n=(20b^2)^n$, as $\Lambda_b\ge(5b)^n$ and $T_b\ge(4b)^n$. Since $10n^2\le10n^2c=b$, all of the following are at most $W$: $16n^25^n\le1.
257:(ii) $W\le\frac{Q}{8n}$. Indeed $2cn^2=\frac b5$, and $T_b=1+128c^2e^{4\pi}M$ with $c\le\frac b{160}$ and $e^{4\pi}\le286752$, so $T_b\le1435\,b^2(4b)^n$. A
275:The reduction of large cycles to the derivative of the difference map, followed by division and derivation, is the method of Caubergh and Dumortier (2008), 
# Explicit limit-cycle bound for even-degree Liénard systems, node included

**Result.** Yes. Let $n\ge2$ be even, $C\ge0$, and $F(x)=x^n+a_{n-1}x^{n-1}+\dots+a_1x$ real with all $|a_i|\le C$. The system $\dot x=-y+F(x)$, $\dot y=x$ has at most

$B(n,C)=\exp(\exp(\exp((100n^2(C+1))^{3n})))$

limit cycles in the whole plane. There is no condition on $a_1$, so focus, centre and node are covered, and no radius is left unspecified. For $n\ge4$, at most $n/2$ limit cycles meet the outside of the disc of radius $R(n,C)=\exp((100n^2(C+1))^{3n})$.

The question goes back to Ilyashenko. Kolutsky (arXiv:0911.3516, Section 1) writes: "In 2008 Yu. Ilyashenko [I3] suggested to prove a result analogous to the one of Ilyashenko and Panov for Liénard equations of even degree." The reference [I3] is "Some open p

The bound is very large. The question asks for an explicit function, not for a sharp one.

## Claims

1. The bound $B(n,C)$ for every even $n$ and every $C\ge0$. Proved in `proof.md`. `verify.py` checks the chain of constants in interval arithmetic for even $n$ from 4 to 40 and eight values of $C$ up to $10^{40}$. It also checks the last comparison, $8nW\le(10
2. The radius $R(n,C)$ and the count $n/2$ outside it. Proved (Sections 3 to 6). `verify.py` checks the constants $\kappa_j$ exactly and tests Lemmas 4 to 6 on samples.
3. The node case $a_1\ge1$: an explicit threshold $Y_*$ with displacement at least $0.6r_1$, $r_1=1/(8(C+1))$. Proved (Lemma 7), tested on samples.
4. The case $|a_1|\le1$: a lower bound for the displacement near the origin that is proportional to the largest odd coefficient. Proved (Lemmas 8 and 12), tested on samples.
5. Two zero-counting lemmas with expl
[... 61 more characters cut ...]
````

## ASSISTANT  2027-01-01T06:57:10

Done.
