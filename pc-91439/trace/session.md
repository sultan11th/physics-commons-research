# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91439. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-29T21:58:44 to 2026-12-29T22:18:03.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-29T21:58:44

[Instruction text removed. It starts the work on PC-91439 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-29T21:58:47

````
command:
cd /WORK/PC-9014192; date -u; ls -la . input out 2>/dev/null | head -50; wc *.md; cat notes_plan.md | head -150; ls [agent-state path redacted] 2>/dev/null
````

### TOOL RESULT  2026-12-29T21:58:47

````
Tue Dec 29 21:58:47 UTC 2026
.:
total 180
drwxrwxr-x    7 user user  4096 Dec 29 21:58 .
drwxrwxr-x 1418 user user 65536 Dec 29 21:56 ..
drwxrwxr-x    2 user user  4096 Dec 29 21:39 __pycache__
-rw-rw-r--    1 user user  5264 Dec 29 21:41 notes_statement.md
-rw-rw-r--    1 user user  6642 Dec 29 21:55 code_search.md
drwxrwxr-x    4 user user  4096 Dec 29 21:56 dl
-rw-rw-r--    1 user user   917 Dec 29 21:39 gfun.py
drwxrwxr-x    2 user user  4096 Dec 29 21:31 input
-rw-rw-r--    1 user user  1792 Dec 29 21:37 links.py
-rw-rw-r--    1 user user  1709 Dec 29 21:38 moments.py
drwxrwxr-x    2 user user  4096 Dec 29 21:41 out
-rw-rw-r--    1 user user  3200 Dec 29 21:41 notes_plan.md
-rw-rw-r--    1 user user  5624 Dec 29 21:58 notes_literature.md
-rw-rw-r--    1 user user  2192 Dec 29 21:34 prod.py
-rw-rw-r--    1 user user  1594 Dec 29 21:37 ritz.py
drwxrwxr-x    3 user user  4096 Dec 29 21:55 runs
-rw-rw-r--    1 user user  1437 Dec 29 21:33 scan.py
-rw-rw-r--    1 user user  2077 Dec 29 21:39 tprime.py

input:
total 44
drwxrwxr-x 2 user user 4096 Dec 29 21:31 .
drwxrwxr-x 7 user user 4096 Dec 29 21:58 ..
-rw-rw-r-- 1 user user    2 Dec 29 21:31 accepted_results.json
-rw-rw-r-- 1 user user 6489 Dec 29 21:31 problem.json
-rw-rw-r-- 1 user user  856 Dec 29 21:31 proposal_comments.md
-rw-rw-r-- 1 user user 8380 Dec 29 21:31 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 29 21:31 related_index.md
-rw-rw-r-- 1 user user    2 Dec 29 21:31 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 29 21:41 .
drwxrwxr-x 7 user user 4096 Dec 29 21:58 ..
-rw-rw-r-- 1 user user 1009 Dec 29 21:58 log.md
-rw-rw-r-- 1 user user 2358 Dec 29 21:58 sources.md
   61   786  5264 notes_statement.md
   47   193  6642 code_search.md
   47   565  3200 notes_plan.md
   39   865  5624 notes_literature.md
  351  4808 35279 total
[setup line removed]

## Main target
Theorem. For b=1+a, K=1 (r=1), every a>0 and every M>1: |tr P| < 1+e^{-2T}. So the answer to the question is YES (universal stabilization at K=1).

## What counts as settled
A complete written proof for all a>0, M>1, including joint limits. No uniform gap needed. Equality would be a counterexample.
Every numerical input to the proof must be a proved one-variable inequality or an interval certificate.

## Routes
Route A (preferred, details in notes_statement.md):
1. Reduce to a periodic string: |D(a+1)| < 2cosh T, D(lam) = discriminant of u'=lam q/Y, q'=-XYu. Routine.
2. lam=a: two explicit solutions, one is the E-variation of the orbit. D(a)=2, D'(a)=T'(E) int (X-1)^2/Y ds / a. Derived in the probe, algebraic.
3. T'(E)>0. Known (Waldvogel 1986, Rothe 1985, not opened), or directly from step 6. Hence a = lam_1, all other positive periodic eigenvalues >= a.
4. Hadamard: D-2 = -c lam prod(1-lam/lam_k), c = int Y * int 1/Y. Standard (order 1/2, positive string).
5. c < 4 sinh^2(T/2). Derived in the probe (convexity, extreme case is one delta pulse).
6. If lam_2 <= a+1: |D-2| <= c(a+1)/a^2 < h for a>=1.62. If lam_2 > a+1: 0 < D-2 <= (1+1/a) T'(E)(int 1/Y - T).
   Need (1+1/a) T' (1/T)(1-T^2/h) < 1. Numerically at most 0.356. OPEN only in the sense that the elementary bound must be written.
7. a<=2: energy argument of the proposal (two lines, re-derive). Known.
Route B for step 6: show lam_2 < (a+1)^2 by the Ritz trial X^2. Reduces to one moment inequality (worst rati
[... 1641 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T21:58:48

````
command:
cd /WORK/PC-9014192; python3 -I /TOOLS/list_issues.py PC-9014192 | head -40
````

### TOOL RESULT  2026-12-29T21:58:48

````
0 issue(s) name PC-9014192
````

### TOOL CALL Bash  2026-12-29T21:58:50

````
command:
cd /WORK/PC-9014192; cat notes_statement.md notes_literature.md; cat out/log.md out/sources.md
````

### TOOL RESULT  2026-12-29T21:58:50

````
# Brief: PC-9014192 (pending proposal #14192), K=1 universal stability

## Exact statement
a>0, b=1+a, M>1. Orbit: X'=aX(Y-1), Y'=Y(1-X), (X,Y)(0)=(M,1), period T. First integral F(X)+aF(Y)=aE, F(u)=u-1-log u, so F(M)=aE.
Transverse: d'=-rXd+bv, v'=-Xd-v, r=2K-1. P = map 0->T. At K=1 (r=1): prove or disprove |tr P| < 1+e^{-2T} for all a>0, M>1.
Equality counts as a counterexample. No uniform gap required. det P=e^{-2T}. Expected answer: TRUE.
Original: log V_i, log theta_i half differences of two identical aging-law sliders at critical stiffness (input/problem.json).

## Bar
dl/repo/proof.md (proposal note): a<=2 all M (section 3), fixed a small and large M (sections 3, 4), M=aE with E fixed and a->infinity (section 10).
Open: "The universal assertion at K = 1 remains open here." (dl/repo/README.md). proof.pdf and verify.py were not downloaded.

## Proof plan (h := 4 sinh^2(T/2) = 2cosh T - 2)
S1. (d,v)=e^{-s}(p,q): p'=(1-X)p+bq, q'=-Xp. p=Yu: u'=lam q/Y, q'=-XYu with lam=b. Y is periodic, so tr P=e^{-T}D(b), D=trace of the (u,q) monodromy.
    Target: |D(a+1)|<2cosh T, i.e. -(h+4) < D-2 < h.
S2. lam=a. Let (xi,eta)=d/dE(log X,log Y) at fixed s. xi'=aY eta, eta'=-X xi, and (X-1)xi+a(Y-1)eta=a.
    phi: (p,q)=(a(1-Y),X-1), periodic. psi: (p,q)=(xi,1+eta). Check: (1-X)xi+a(1+eta)=aY eta by the first integral variation.
    psi(T)=psi(0)+T'(E)phi(0) (sign convention to recheck). Wronskian phi_u psi_q-phi_q psi_u=-a.
    So D(a)=2 and D'(a)=(T'(E)/a) int (X-1)^2/Y ds. Also int (X-1)^2/Y = a(P1-T), P1=int ds/Y (from int (e^k/Y)'=0). So D'(a)=T'(P1-T).
S3. T'>0 gives D'(a)>0. Periodic string (q'/(XY))'+lam q/Y=0. phi has 2 zeros per period, so a is lam_1 or lam_2. D'(a)>0 means the lower edge: a=lam_1.
S4. D entire of order 1/2, D-2 has only real zeros 0<lam_1<=lam_2<=... D(lam)-2=-c lam prod_{k>=1}(1-lam/lam_k).
    c=int XY * int 1/Y = T P1, using int XY=int Y=T (from int Y'=0 and int X'/X=0).
S5. c<h. Let y=log Y, y'=1-X. log int e^y + log int e^{-y} is convex in the measure mu=X ds (total mass T, circle), blind to constants.
    mu is a mixture of T*delta. For T*delta, Y=Ce^s and int Y int 1/Y=(e^T-1)(1-e^{-T})=h. Jensen plus rotation invariance gives c<=h. Strict: argue strict convexity.
S6. Take a>=1.62 (golden ratio is enough for (a+1)/a^2<=1).
    Case lam_2<=a+1: each lam_k in [a,a+1] has |1-(a+1)/lam_k|<=1/a, larger ones give factors in (0,1). So |D-2|<=c(a+1)/a^2<h.
    Then -h < D-2 < h, which is stronger than needed on both sides.
    Case lam_2>a+1: D-2>0, and (D-2)/(lam(lam/a-1)) decreases on (a,lam_2). Value at a is D'(a). So D(a+1)-2<=(1+1/a)T'(P1-T).
    By S5 P1<h/T. Enough: (1+1/a)(T'/T)(1-T^2/h)<1.   (*)
S7. Proof of (*). T(E)=int_0^E g(h')g(a(E-h'))dh', g(h')=1/(u+ -1)+1/(1-u-), F(u+-)=h'. G=sqrt(h')g.
    T=(1/sqrt a) int_0^1 G(E t)G(aE(1-t)) dt/sqrt(t(1-t)). kap=h'G'/G.
    E T'/T = weighted average of kap(Et)+kap(aE(1-t)).
    To prove: 0<kap<1/2 and kap<=h'/6. This gives T'>0 (no citation needed), T'<=T/E, and
    T'/T <= min(1/(2E),1/6)+min(1/(2E),a/6). Averaging over t should improve the 1/6 terms by about 2 (not proved).
    1-T^2/h <= min(1,T^2/12), increasing in T. Need an upper bound for T.
    Candidate: G^2<=2+h' (holds numerically on 1e-6..600, not proved), then Cauchy-Schwarz gives T<=(pi/sqrt a)sqrt((2+E/2)(2+aE/2)).
    With that T and no averaging the bound comes close to 1 near aE=3 at large a, so use the averaging.
S8. a<=2: (d^2+(b/X)v^2)'=-2Xd^2-(b/X)(2-a+aY)v^2<0 (r=1). Strict contraction (proof.md section 3).

## Fallback for S6 case 2: lam_2<(a+1)^2 is enough, since then (1+1/a)(1-(a+1)/lam_2)<1
Trial X^2 made orthogonal to 1 and X-1 in L^2(ds/Y). e_k=int (X-1)^k/Y ds. Energy of (X-1)^2 is (4a/3)e_4.
Ritz=a((4/3)e4-e3^2/e2)/(e4-e2^2/e0-e3^2/e2). Need < (a+1)^2 for a>2.
e_{k+1}=ka[e_k+e_{k-1}-f_k-f_{k-1}], f_k=int (X-1)^k ds, f_0=T, f_1=0.

## Files and what they showed (all run with python3, seconds each, logs in runs/)
- scan.py: D(a), D(a+1), T by ODE. No failure. Overflow rows for a<1
[... 10254 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T21:58:51

````
command:
cd /WORK/PC-9014192; cat input/problem.json; cat input/proposal_comments.md; tail -c 5500 input/proposal_issue.md; cat code_search.md | head -20; find dl | head -40; ls runs
````

### TOOL RESULT  2026-12-29T21:58:51

````
{
 "no": 9014192,
 "id": "PC-9014192",
 "title": "[Newly posed problem] Does unit coupling stabilize every synchronous critical cycle of two aging-law sliders?",
 "type": "pending proposal",
 "proposal_issue": 14192,
 "note": "Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.",
 "statement": "### Origin\n\nNewly posed from my own research\n\n### Field\n\nEarthquake mechanics — rate-and-state friction and synchronization.\n\n### Statement\n\nConsider two identical quasistatic sliders driven at constant plate speed. Each loading spring is at the critical stiffness of an isolated slider, and a spring of stiffness $K>0$ connects the pair. Omit inertia and radiation damping. Use the plate speed, state evolution distance and their associated time unit. The stiffness unit is normal stress times the direct friction coefficient divided by that distance.\n\nLet $b=1+a$ be the ratio of the state to direct friction coefficient, $a>0$. Velocities $V_i$ and states $\\theta_i$ are positive. With the aging law the equations are, for $i,j\\in\\{1,2\\}$ and $j\\ne i$,\n\n$$\n\\dot\\theta_i=1-V_i\\theta_i,\\qquad\n\\frac{d}{dt}(\\log V_i+b\\log\\theta_i)=a(1-V_i)+K(V_j-V_i).\n$$\n\nOn the synchronous plane take $X=V\\theta$, $Y=\\theta$, $ds=dt/Y$. Write primes for $s$ derivatives. For each $M>1$ let $T$ be the period of\n\n$$\nX'=aX(Y-1),\\qquad Y'=Y(1-X),\\qquad (X(0),Y(0))=(M,1).\n$$\n\nThese exhaust the nonconstant synchronous cycles up to phase, by the first integral $F(X)+aF(Y)$ with $F(u)=u-1-\\log u$. The parameter $M$ is the peak of $X$. For the half differences $d,v$ of the variations of $\\log V_i,\\log\\theta_i$, use the same clock along the reference orbit. Set $r=2K-1$ and let $P$ be the map from $0$ to $T$ for\n\n$$\nd'=-rXd+bv,\\qquad v'=-Xd-v.\n$$\n\n**At $K=1$, prove or disprove that for every $a>0$ and every $M>1$ both eigenvalues of $P$ have modulus strictly below one.** Equivalently, since $\\det P=e^{-2T}$ at this coupling, is\n\n$$\n|\\operatorname{tr}P|<1+e^{-2T}\n$$\n\nalways true? Equality counts as a counterexample. No uniform gap is required. Only linear stability transverse to synchrony is at issue.\n\n### Best known result\n\nOur note gives the following results for review.\n\n- **Every other fixed positive coupling fails.** For each fixed $K>0$ other than one, take $M=a$ and let $a$ grow. The trace divided by $a$ has a nonzero limit.\n- At $K=1$ stability holds for $a\\le2$ at every amplitude, and for each fixed $a$ both near $M=1$ and at sufficiently large $M$. For each fixed $E>0$ it also holds eventually as $a\\to\\infty$ with $M=aE$. These results leave intermediate amplitudes and other joint limits.\n- Greater coupling need not preserve stability. With $a=20$, $M=35$, the trace is in $(0.22418,0.22419)$ at $K=1$ and in $(-1.12288,-1.12287)$ at $K=2$: stable then unstable. Yet $r\\ge b$ guarantees stability for every amplitude at fixed $a$.\n\n### What has been tried\n\nThe periodic energy $d^2+bv^2/X$ loses its sign argument above $a=2$. The fixed-parameter contraction on the high-$X$ arc is not uniform in $a$. In the strong-pulse limit $M=aE$, the leading transfer term cancels at $K=1$. Replacing $b$ by $a$ in the transverse equation gives the exact solution $e^{-s}(a(1-Y),X-1)$. Comparing determinants of pairs of solutions then gives the first surviving term for the true equation and a strict limiting gap at each fixed $E$.\n\nAt $a=4$, $K=0.525$, increasing $M$ through $5,12,25,45$ gives stable, unstable, stable, unstable, with opposite signs of the two escaping multipliers. These and the two cases above are interval certificates. A floating point scan including 315 cases at $K=1$ found no failure there, but does not control the continuum.\n\n### Why it matters\n\nA positive answer would identify one spring scale that suppresses linear mismatch across an entire family of slip cycles. A negative answer would exclude every fixed positi
[... 12072 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T22:00:59

````
command:
cd /WORK/PC-9014192; mkdir -p work; cat > work/t1.py <<'E'
import numpy as np
from mpmath import mp, mpf, coth, sinh, log, sqrt, diff
mp.dps=40
def h(t): return t*coth(t)-1+log(sinh(t)/t)
def h1(t): return 2*coth(t)-1/t-t/sinh(t)**2
def h2(t): return -2/sinh(t)**2+1/t**2-1/sinh(t)**2+2*t*coth(t)/sinh(t)**2
# G=2 sqrt(h)/h1 ; dG/dh = (1/h1) d/dt
def G(t): return 2*sqrt(h(t))/h1(t)
def Gp(t): return (1/sqrt(h(t)) - 2*sqrt(h(t))*h2(t)/h1(t)**2)/h1(t)
m=(0,0)
for i in range(-20,60):
    t=mpf(10)**(mpf(i)/20)
    H=h(t);g=G(t);gp=Gp(t)
    k=H*gp/g
    if i%5==0: print(mp.nstr(t,4),mp.nstr(H,5),"G2-2-h",mp.nstr(g*g-2-H,5),"G'/rt2",mp.nstr(gp/sqrt(2),6),"kap/h*6",mp.nstr(6*k/H,5),"kap",mp.nstr(k,5))
    m=max(m,(gp/sqrt(2),t))
print(m)
E
python3 -I work/t1.py || /TOOLS/python3 -I work/t1.py
cat > work/t2.py <<'E'
import numpy as np
def Q(a,E,gam,s):  # G^2<=2+s h
    S=np.pi**2/a*(2+s*E/2)*(2+s*a*E/2)
    th=np.minimum(1,5*S/(60+3*S))
    return (1+1/a)*(np.minimum(gam/2,1/(2*E))+np.minimum(a*gam/2,1/(2*E)))*th
A,E=np.meshgrid(2*10**np.linspace(0,7,1401),10**np.linspace(-9,4,2601),indexing='ij')
for gam in (1/6,.18,.2,.22,.25,.3):
  for s in (1,1.2):
    q=Q(A,E,gam,s);i=np.unravel_index(q.argmax(),q.shape);print(gam,s,q.max(),A[i],E[i],A[i]*E[i])
E
P=/TOOLS/python3; $P -I work/t2.py
````

### TOOL RESULT  2026-12-29T22:01:00

````
0.1 0.0049972 G2-2-h -0.0016639 G'/rt2 0.166713 kap/h*6 0.99944 kap 0.00083241
0.1778 0.015784 G2-2-h -0.0052428 G'/rt2 0.166812 kap/h*6 0.99824 kap 0.002626
0.3162 0.049725 G2-2-h -0.016392 G'/rt2 0.167116 kap/h*6 0.99445 kap 0.0082414
0.5623 0.15541 G2-2-h -0.050025 G'/rt2 0.168002 kap/h*6 0.98246 kap 0.025448
1.0 0.47447 G2-2-h -0.14182 G'/rt2 0.170086 kap/h*6 0.94495 kap 0.074726
1.778 1.3633 G2-2-h -0.32666 G'/rt2 0.171408 kap/h*6 0.83465 kap 0.18964
3.162 3.4897 G2-2-h -0.47382 G'/rt2 0.156298 kap/h*6 0.59217 kap 0.34441
5.623 7.8269 G2-2-h -0.39529 G'/rt2 0.117757 kap/h*6 0.32536 kap 0.42442
10.0 16.004 G2-2-h -0.27101 G'/rt2 0.0847794 kap/h*6 0.17083 kap 0.45567
17.78 30.994 G2-2-h -0.1807 G'/rt2 0.0619531 kap/h*6 0.09177 kap 0.47406
31.62 58.099 G2-2-h -0.11825 G'/rt2 0.0457162 kap/h*6 0.050088 kap 0.485
56.23 106.75 G2-2-h -0.076145 G'/rt2 0.0339337 kap/h*6 0.027621 kap 0.49141
100.0 193.7 G2-2-h -0.048358 G'/rt2 0.0252811 kap/h*6 0.015336 kap 0.49511
177.8 348.78 G2-2-h -0.030352 G'/rt2 0.0188793 kap/h*6 0.0085537 kap 0.49723
316.2 625.01 G2-2-h -0.01886 G'/rt2 0.0141201 kap/h*6 0.0047849 kap 0.49843
562.3 1116.7 G2-2-h -0.01162 G'/rt2 0.0105709 kap/h*6 0.0026818 kap 0.49912
(mpf('0.1716657715647031861239501067937219954876466'), mpf('1.584893192461113485202101373391507013269436'))
0.16666666666666666 1 0.6835778987275293 20000000.0 3.019951720402019e-07 6.039903440804038
0.16666666666666666 1.2 0.7658245848947552 20000000.0 3.019951720402019e-07 6.039903440804038
0.18 1 0.7064349286355324 20000000.0 2.786121168629772e-07 5.572242337259544
0.18 1.2 0.7886816158179245 20000000.0 2.786121168629772e-07 5.572242337259544
0.2 1 0.738663496224583 20000000.0 2.5118864315095823e-07 5.023772863019165
0.2 1.2 0.8209101846223434 20000000.0 2.5118864315095823e-07 5.023772863019165
0.22 1 0.7716564159578974 20000000.0 2.2646443075930618e-07 4.529288615186124
0.22 1.2 0.853610594691072 20000000.0 2.2646443075930618e-07 4.529288615186124
0.25 1 0.8214928471484072 20000000.0 1.995262314968883e-07 3.9905246299377657
0.25 1.2 0.9035447083450677 20000000.0 1.995262314968883e-07 3.9905246299377657
0.3 1 0.9029668408860266 20000000.0 1.659586907437563e-07 3.319173814875126
0.3 1.2 0.9848641609525076 20000000.0 1.659586907437563e-07 3.319173814875126
````

### TOOL CALL Bash  2026-12-29T22:03:07

````
command:
cd /WORK/PC-9014192; cat > notes.md <<'E'
# Notes (session start 2026-12-29 21:58 UTC). Issue search at start: 0 issues.
Route A works completely. Chain (h_T:=4sinh^2(T/2), z=1/a):
- Well: F(u+-)=h, u+-=1+m+-th, m=th coth th-1, h=m-log(th/sinh th). g=2/h'(th)=2th/(th^2-m^2), delta=2m/(th^2-m^2)=1/(1-u-)-1/(u+-1). G^2=W=h g^2, W(0)=2.
- g'=-(al^3+be^3+al^2-be^2) => hW'=W(1-W/2+h kap), kap=2delta-1.5delta^2.  2/3<delta<1 => 1/2<kap<2/3.
- 3delta^2-4delta+2>=1/g^2 (be>1; g>=4/3 trivial; else g^2(3g^2-8g+6)>=1, deriv 12g(g-1)^2) => kap<=1-h/(2W).
- Z=2+h-W: (hZ)'>=Z^2/2 => W<=2+h. Then W'>0. Bernoulli: W>=h/(1-e^{-h/2})>=2+h/2.
- G'<= (5/24)sqrt(2+h/2) and G'<=(1+1/2h)/(2sqrt(2+h/2)); switch at h=2 => G'<=0.2552 sqrt2 < (4/15)sqrt2. h G'/G<1/2 as g'<0.
- T'/T <= rho(E)+a rho(aE), rho(x)=1/(2max(x,15/4)) (Chebyshev). T^2<=S=(pi^2/a)(2+E/2)(2+aE/2). 1-T^2/h_T<=5T^2/(60+3T^2).
- Final: x=(1+1/a)T'/T bound; S(5x-3theta)<60theta, theta=0.9, cases aE<=15/4; E<=15/8; E<=15/4; E>=15/4.
- a=lam_1 by continuation in E (zeros of D-2, Hurwitz), no oscillation theory.
- c<h_T: Jensen, y(s)=const+int X(th)/T z(s-th), one line.
- a<=2 energy (proposal note).
Result: a>=2: |trP-2e^{-T}|<0.9(1-e^{-T})^2. All a: |trP|<1+e^{-2T}. FULL SOLUTION.
E
cat > work/t3.py <<'E'
import numpy as np, sys
from scipy.integrate import solve_ivp
from mpmath import mp, mpf, coth, sinh, log, sqrt, pi
mp.dps=50
bad=0; import random; random.seed(1); mx=[0]*3
for i in range(4000):
    t=mpf(10)**random.uniform(-6,3)
    p=t*coth(t);m=p-1;h=m-log(t/sinh(t)); de=2*m/(t*t-m*m); g=2*t/(t*t-m*m); W=h*g*g
    k=2*de-1.5*de*de; Wp=W*(1-W/2+h*k)/h; Gp=Wp/(2*sqrt(W)); G=sqrt(W)
    e=mpf(10)**-25
    ok=[mpf(2)/3<de<1, k<=1-h/(2*W), W<=2+h, Wp>0, W>=2+h/2-e, Gp<=mpf(5)/24*sqrt(2+h/2)+e, Gp<=(1+1/(2*h))/(2*sqrt(2+h/2)), Gp<mpf(4)/15*sqrt(2), h*Gp/G<.5]
    if not all(ok): bad+=1; print(t,ok) if bad<5 else 0
print("lemma failures",bad)
def run(a,E,K=1.,M=None):
    if M is None:
        x=E*a
        # solve e^x-1-x=aE, x>0
        lo,hi=0.,np.log(1+x+2+np.sqrt(2*x)*2+x)+1
        for _ in range(200):
            c=(lo+hi)/2
            if np.expm1(c)-c<x: lo=c
            else: hi=c
        X0=lo
    else: X0=np.log(M)
    b=1+a;r=2*K-1
    def f(s,z):
        X=np.exp(z[0]);Y=np.exp(z[1])
        return [a*(Y-1),1-X,-r*X*z[2]+b*z[3],-X*z[2]-z[3],-r*X*z[4]+b*z[5],-X*z[4]-z[5],1/Y]
    ev=lambda s,z:z[1] if s>1e-9 else -1.
    ev.direction=1;ev.terminal=True   # y crosses 0 upward: needs X<1.. next return with X>1 is downward
    ev.direction=-1
    ev2=lambda s,z:z[1]
    ev2.direction=-1; ev2.terminal=False
    # y'=1-X<0 at start; return to y=0,X>1 is downward crossing
    z0=[X0,0,1,0,0,1,0]
    s1=solve_ivp(f,(0,1e6),z0,method='DOP853',rtol=1e-12,atol=1e-14,events=[lambda s,z:z[1]+0*s] and [ev_up()])
    z1=s1.y[:,-1]
    s2=solve_ivp(f,(s1.t[-1],1e6),z1,method='DOP853',rtol=1e-12,atol=1e-14,events=[ev_dn()])
    zz=s2.y[:,-1]; return s2.t[-1],zz[2]+zz[5],zz[6],abs(zz[0]-X0)
def ev_up():
    e=lambda s,z:z[1]; e.direction=1; e.terminal=True; return e
def ev_dn():
    e=lambda s,z:z[1]; e.direction=-1; e.terminal=True; return e
print("ref K=1 a20 M35",run(20,0,1,35)); print("ref K=2",run(20,0,2,35))
for M in (5,12,25,45):
    q=run(4,0,.525,M); print("K=.525",M,q[1],1+np.exp(-2*q[0]*1) , 'note det differs')
mxr=-9;mnr=9
for a in (2,2.5,3,5,8,12,20,50,100,300,1000):
    row=[]
    for A in (1e-3,.1,1,3,6,10,30,100,1000):
        E=A/a
        if E>20: continue
        T,tr,P1,err=run(a,E); h=(1-np.exp(-T))**2
        rat=(tr-2*np.exp(-T))/h; row.append("%.3f"%rat); mxr=max(mxr,rat);mnr=min(mnr,rat)
        if err>1e-6: row[-1]+='?'
        assert T*P1<4*np.sinh(T/2)**2
        S=np.pi**2/a*(2+E/2)*(2+a*E/2); assert T*T<=S*(1+1e-9),(T,S)
    print(a,*row)
print(mxr,mnr)
E
P=/TOOLS/python3; time timeout 900 $P -I work/t3.py 2>&1 | tail -40
````

### TOOL RESULT  2026-12-29T22:03:07

````
Traceback (most recent call last):
  File "/WORK/PC-9014192/work/t3.py", line 3, in <module>
    from mpmath import mp, mpf, coth, sinh, log, sqrt, pi
ModuleNotFoundError: No module named 'mpmath'

real	0m0.302s
user	0m0.259s
sys	0m0.046s
````

### TOOL CALL Bash  2026-12-29T22:03:10

````
command:
cd /WORK/PC-9014192; python3 -I -c "import sys,scipy,mpmath,sympy,numpy;print(sys.version,scipy.__version__,mpmath.__version__,sympy.__version__,numpy.__version__)"; time timeout 900 python3 -I work/t3.py 2>&1 | tail -40
````

### TOOL RESULT  2026-12-29T22:03:12

````
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 1.16.3 1.4.1 1.14.0 2.3.4
/WORK/PC-9014192/work/t3.py:27: RuntimeWarning: overflow encountered in exp
  X=np.exp(z[0]);Y=np.exp(z[1])
/WORK/PC-9014192/work/t3.py:28: RuntimeWarning: divide by zero encountered in scalar divide
  return [a*(Y-1),1-X,-r*X*z[2]+b*z[3],-X*z[2]-z[3],-r*X*z[4]+b*z[5],-X*z[4]-z[5],1/Y]
/WORK/PC-9014192/work/t3.py:28: RuntimeWarning: invalid value encountered in scalar add
  return [a*(Y-1),1-X,-r*X*z[2]+b*z[3],-X*z[2]-z[3],-r*X*z[4]+b*z[5],-X*z[4]-z[5],1/Y]
/PYTHON/lib/python3.12/site-packages/scipy/integrate/_ivp/rk.py:521: RuntimeWarning: invalid value encountered in dot
  err5 = np.dot(K.T, self.E5) / scale
/PYTHON/lib/python3.12/site-packages/scipy/integrate/_ivp/rk.py:522: RuntimeWarning: invalid value encountered in dot
  err3 = np.dot(K.T, self.E3) / scale
/PYTHON/lib/python3.12/site-packages/scipy/integrate/_ivp/rk.py:521: RuntimeWarning: invalid value encountered in divide
  err5 = np.dot(K.T, self.E5) / scale
/PYTHON/lib/python3.12/site-packages/scipy/integrate/_ivp/rk.py:522: RuntimeWarning: invalid value encountered in divide
  err3 = np.dot(K.T, self.E3) / scale
/PYTHON/lib/python3.12/site-packages/scipy/integrate/_ivp/rk.py:63: RuntimeWarning: invalid value encountered in dot
  dy = np.dot(K[:s].T, a[:s]) * h
/PYTHON/lib/python3.12/site-packages/scipy/integrate/_ivp/rk.py:66: RuntimeWarning: invalid value encountered in dot
  y_new = y + h * np.dot(K[:-1].T, B)
lemma failures 0
ref K=1 a20 M35 (np.float64(4.17880055909544), np.float64(0.22418313647763505), np.float64(13.524785799440826), np.float64(1.4210854715202004e-14))
ref K=2 (np.float64(4.1788005590955395), np.float64(-1.1228731196890482), np.float64(13.524785799442203), np.float64(4.973799150320701e-14))
K=.525 5 0.620222464793571 1.0003677552781836 note det differs
K=.525 12 1.4024323177233387 1.0000063576587213 note det differs
K=.525 25 0.5778815977584943 1.0000000042922013 note det differs
K=.525 45 -1.689820802310274 1.000000000000087 note det differs
2 -0.020 -0.018 0.000 0.017 0.016 0.010 0.002
2.5 -0.023 -0.020 0.004 0.029 0.031 0.022 0.005
3 -0.024 -0.021 0.008 0.041 0.047 0.037 0.011
5 -0.024 -0.019 0.022 0.077 0.099 0.092 0.043 0.011
8 -0.020 -0.013 0.036 0.107 0.143 0.146 0.094 0.031
12 -0.015 -0.008 0.047 0.128 0.173 0.184 0.144 0.058
20 -0.010 -0.003 0.057 0.146 0.200 0.219 0.200 0.108
50 -0.005 0.003 0.068 0.165 0.227 0.254 0.264 0.210 0.038
100 -0.002 0.006 0.072 0.171 0.237 0.266 0.288 0.263 0.075
300 -0.001 0.007 0.074 0.176 0.243 0.274 0.305 0.305 0.178
1000 -0.000 0.008 0.075 0.178 0.245 0.277 0.311 0.320 0.276
0.32021146248055543 -0.024443325424967906

real	0m1.685s
user	0m1.618s
sys	0m0.068s
````

### TOOL CALL WebSearch  2026-12-29T22:03:18

````
query:
transverse stability synchronous periodic orbits two coupled Lotka-Volterra patches proof all amplitudes Floquet multipliers discriminant period function monotone

mode:
extended
````

### TOOL CALL WebSearch  2026-12-29T22:03:19

````
query:
thesis coupled rate-and-state friction sliders aging law critical stiffness synchronous cycle linear stability Lotka-Volterra Floquet

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T22:03:20

````
query:
github.io OR zenodo "aging law" two sliders synchrony "unit coupling" universal stability critical stiffness proof

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T22:03:21

````
query:
Lotka-Volterra period function monotone explicit bounds derivative T'(E)/T Waldvogel Rothe convolution formula hyperbolic parametrization theta coth theta

mode:
standard
````

### TOOL CALL Bash  2026-12-29T22:03:23

````
command:
cd /WORK/PC-9014192; T=/TOOLS; python3 -I $T/list_issues.py PC-9014192 | head -8; python3 -I $T/list_issues.py PC-9014192 --comments 14192 | tail -c 900; for p in 2104.05398 2310.10926; do timeout 200 python3 -I $T/list_citing.py $p --grep synchron,Lotka,transverse,slider 2>&1 | head -12; done; curl -s -m 30 -A 'Mozilla/5.0 (compatible; generic-research-client)' https://api.github.com/repos/DelicateNorman/aging-slider-resonances/commits | grep -E '"date"|"message"' | head -8; date -u; sed -n '/^## 3/,/^## 4/p' dl/repo/proof.md | head -60; grep -n '^#' dl/repo/proof.md
````

### TOOL RESULT  2026-12-29T22:03:25

````
Web search results for query: "thesis coupled rate-and-state friction sliders aging law critical stiffness synchronous cycle linear stability Lotka-Volterra Floquet"

Links: [{"title":"Non-peer reviewed preprint submitted for consideration","url":"https://arxiv.org/html/2407.16846v1"},{"title":"Non-peer reviewed preprint submitted for consideration","url":"https://ar5iv.labs.arxiv.org/html/2407.16846"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10536166"},{"title":"skip to main content","url":"https://par.nsf.gov/biblio/10640953"},{"title":"Free-surface effects on the slip stability of rate-and-state faults","url":"https://arxiv.org/pdf/2612.14371"},{"title":"Synchronization of coupled stick-slip oscillators","url":"https://arxiv.org/pdf/1511.04791"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10583365"},{"title":"Im JMPS 2022","url":"https://gmg.caltech.edu/documents/29759/Im_JMPS_2022.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2512.18729"},{"title":"bath.ac.uk","url":"https://people.bath.ac.uk/jhpd20/publications/jmps2007.pdf"}]

The search turned up solid background on the single-slider problem, but nothing that directly covers a Floquet analysis of coupled sliders or a Lotka-Volterra link.

- **Critical stiffness and the aging law:** Ranjith and Rice's nonlinear analysis of the Dieterich-Ruina aging law places a sharp boundary at the critical stiffness under constant loading velocity. Steady sliding is stable above it, unstable below it, and periodic at the critical value.
- **Coupled slip law:** Gu et al. (1984) studied the nonlinear quasi-static dynamics of the coupled slip state-evolution law, which is the closest match to the "coupled" version of your query. Their work followed Ruina's 1983 single-slider linear analysis, which defined a quasi-static critical stiffness.
- **Law dependence:** One 2025/2026 preprint finds that deviations from the aging law lead to only conditional stability for spring stiffnesses above a critical value, so finite perturbations can trigger instability. For a stationary loading point, a maximum critical stiffness exists above which instability cannot develop for any perturbation size, and this critical stiffness vanishes as the slip law is approached.
- **Linear stability is shared:** A 2026 arXiv paper notes that the nonlinear stability of rate-and-state systems depends on the state-evolution law, even though the two laws share the same linear stability threshold.
- **Coupled sliders:** A synchronization study of spring-coupled stick-slip oscillators uses the aging law with a characteristic length for each slider, but the snippet I retrieved gives no Floquet or synchronous-cycle results. The model exhibits a limit cycle oscillation.
- **Recent linear/nonlinear work:** Viesca and Garagash (arXiv 2512.18729) examine linear and nonlinear stability of finite rate-and-state faults and identify a critical fault dimension at which linear stability is lost.

Gaps: I found no source on Lotka-Volterra framing of slider coupling or on Floquet multipliers for the synchronous periodic orbit. Those would need a targeted follow-up search, ideally on the Floquet analysis of coupled spring-slider limit cycles.


````

### TOOL RESULT  2026-12-29T22:03:26

````
Web search results for query: "transverse stability synchronous periodic orbits two coupled Lotka-Volterra patches proof all amplitudes Floquet multipliers discriminant period function monotone"

Links: [{"title":"Nine hyperbolic limit cycles in a three-dimensional competitive Lotka-Volterra system","url":"https://arxiv.org/pdf/2611.29524"},{"title":"Stable Synchronous Propagation of Periodic Signals by Feedforward Networks","url":"https://arxiv.org/html/2302.04198.pdf"},{"title":"Nine hyperbolic limit cycles in a three-dimensionalcompetitive Lotka–Volterra system","url":"https://arxiv.org/html/2611.29524"},{"title":"Cam","url":"https://www.damtp.cam.ac.uk/user/examples/D26e.pdf"},{"title":"Synchronous Propagation of Periodic Signals in Feedforward Networks of Standard Model Neurons","url":"https://arxiv.org/pdf/2506.11776"},{"title":"Destabilization of synchronous periodic solutions for patch models: a criterion by period functions","url":"https://arxiv.org/pdf/2310.10926"},{"title":"IFAC PapersOnLine 56-2 (2023) 7509–7515 ScienceDirect ScienceDirect Available","url":"https://elib.dlr.de/194900/2/1-s2.0-S2405896323010224-main.pdf"},{"title":"Hybrid Bifurcations: Periodicity from Eliminating a Line of Equilibria","url":"https://arxiv.org/pdf/2310.19604"},{"title":"Angular velocity variations and stability of spatially explicit prey-predator systems","url":"https://arxiv.org/pdf/q-bio/0612021"}]

The search turned up related work but no source that proves the exact claim you asked about (transverse stability of synchronous orbits in two coupled Lotka-Volterra patches for all amplitudes).

- **Period-function criterion for patch models:** The closest match is arXiv 2310.10926, which studies destabilization of synchronous periodic solutions in patch models through a period-function criterion. Its Theorem 2.3 treats a minimal-period periodic solution of the kinetic system under an assumption labeled (H), and it links the sign of the derivative of the bifurcating period function to Floquet multipliers that move outside the unit circle. The paper's result points toward instability when that derivative is negative, but the search excerpts don't show a monotonicity-based stability proof for all amplitudes. ([arxiv.org/pdf/2310.10926](https://arxiv.org/pdf/2310.10926))
- **Two-patch Lotka-Volterra orbits:** Abta and Shnerb (q-bio/0612021) analyze the linear instability of Lotka-Volterra orbits in the synchronous manifold of a two-patch system, using Floquet analysis. The excerpt addresses instability of the orbits rather than a general stability proof. ([arxiv.org/pdf/q-bio/0612021](https://arxiv.org/pdf/q-bio/0612021))
- **Floquet structure in 3D competitive Lotka-Volterra:** A 2026 preprint (arXiv 2611.29524) shows that, for a positive periodic orbit with nonsingular interaction matrix, Volterra's time-average identity makes the two transverse Floquet multipliers have product exp(−T·tr A) in (0,1). It uses this for certified hyperbolicity in a computer-assisted setting, not for a two-patch proof. ([arxiv.org/pdf/2611.29524](https://arxiv.org/pdf/2611.29524))
- **General transverse-stability framework:** Work on feedforward networks of periodic oscillators (arXiv 2302.04198) notes that transverse Floquet multipliers of a lifted synchronous orbit are generically multiple, and that the trace of the transverse Floquet matrix is negative under transverse stability. This is background, not a Lotka-Volterra result. ([arxiv.org/html/2302.04198.pdf](https://arxiv.org/html/2302.04198.pdf))

Gap: I did not find a source that establishes transverse stability for all amplitudes via a monotone period function. A follow-up search on "period function monotone patch model synchronous stability" may be worth running, or the 2310.10926 paper should be read in full to check whether its hypothesis (H) and any amplitude-wide statements cover your case.


````

### TOOL RESULT  2026-12-29T22:03:26

````
Web search results for query: "github.io OR zenodo "aging law" two sliders synchrony "unit coupling" universal stability critical stiffness proof"

Links: [{"title":"npg 21 251 2014","url":"https://npg.copernicus.org/articles/21/251/2014/npg-21-251-2014.pdf"},{"title":"A universal order parameter for synchrony in networks of limit cycle oscillators","url":"https://arxiv.org/pdf/1704.04130"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2402.04478v3"},{"title":"Synchronization of coupled Stuart-Landau oscillators: How heterogeneity can facilitate synchronization","url":"https://arxiv.org/html/2510.05243v1"},{"title":"why aging accelerates","url":"https://www.lesswrong.com/posts/fcDFCH23NeYjirwpW/why-aging-accelerates"},{"title":"Repository logo","url":"https://infoscience.epfl.ch/entities/publication/[id]"},{"title":"Coupling conditions for globally stable and robust synchrony of chaotic systems","url":"https://arxiv.org/pdf/1705.05912"},{"title":"Collective stability of networks of winner-take-all circuits","url":"https://arxiv.org/pdf/1105.3106"},{"title":"Aging transition under discrete time-dependent coupling: Restoring rhythmicity from aging","url":"https://arxiv.org/pdf/2202.13334"},{"title":"Synchronization of chaos","url":"https://Www.wikipedia.org/wiki/Synchronization_of_chaos"}]

The search didn't surface the specific document you're looking for. None of the results were from github.io or Zenodo, and nothing matched the combination of an aging-law two-slider model with a universal stability proof and critical stiffness. The closest hits were:

- **Coupled sliders with rate-and-state friction:** A 2014 Nonlinear Processes in Geophysics paper studies three identical oscillators coupled in a line and, in a separate passage, identifies when and how coupled sliders driven by a plate synchronize as a collective substance using a phase reduction method. Its friction model uses the aging law proposed by Ruina, so it is the closest match to your setup.
- **Aging vs. slip laws:** A 2024 arXiv paper on rate-and-state friction notes that the aging law explains the SHS canon but contradicts the VS canon, and vice versa for the slip law.
- **Universal stability proof:** A 2017 arXiv paper on a universal order parameter for synchrony in limit-cycle networks says it quantifies the dynamical stability of a phase-locked steady state and includes a rigorous proof for the transition to full phase locking. This is the most relevant match for the "universal stability" part of your query.
- **Coupling strength and stability:** A 2022 paper on aging transitions under coupling finds that the observed aging state is further confirmed analytically through a linear stability analysis. This concerns oscillator aging rather than friction aging, so it is less likely to be what you want.

The search engine ignored the boolean operators and site terms, so a search targeting github.io or Zenodo directly, or one using the paper's exact title if you have it, may do better.


````

### TOOL RESULT  2026-12-29T22:03:27

````
Web search results for query: "Lotka-Volterra period function monotone explicit bounds derivative T'(E)/T Waldvogel Rothe convolution formula hyperbolic parametrization theta coth theta"

Links: [{"title":"uab.cat","url":"https://ddd.uab.cat/pub/prepub/2005/hdl_2072_1735/pr632.pdf"},{"title":"ddd.uab.cat","url":"https://ddd.uab.cat/pub/artpub/2010/232167/Vil2010.pdf"},{"title":"springer.com","url":"https://link.springer.com/article/10.1007/BF00944632"},{"title":"The period in the Lotka-Volterra system is monotonic","url":"https://portal.mardi4nfdi.de/wiki/Publication:1073734"},{"title":"The period function of quadratic generalized Lotka-Volterra Systems with complex invariant lines","url":"https://arxiv.org/pdf/2612.11835"},{"title":"arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2212.07561"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/2411.12408"},{"title":"arxiv.org","url":"https://www.arxiv.org/pdf/2303.09317"},{"title":"Analytical approximations of Lotka-Volterra integrals","url":"https://ar5iv.labs.arxiv.org/html/2311.03069"},{"title":"Monotonous period function for equivariant differential equations with homogeneous nonlinearities","url":"https://arxiv.org/html/2411.12408v1"}]

The search did not turn up the specific formulas you asked about: the explicit bounds on T'(E)/T, the Rothe-style convolution formula, or the hyperbolic parametrization with θ coth θ. What it did establish is the background on monotonicity.

- **Monotonicity is classical.** The result that the period of the Lotka-Volterra center is monotone was established independently by Rothe, Schaaf, and Waldvogel in the mid-1980s. its center has a monotonous increasing period function was proved independently by Rothe [18], Schaaf [20] and Waldvogel [24] in mid-eighties. Waldvogel's paper is titled "The period in the Lotka-Volterra system is monotonic" (J. Math. Anal. Appl., 1986). The period in the Lotka-Volterra system is monotonic From MaRDI portal Publication:1073734 DOI10.1016/0022-247X(86)90076-4
- **Rothe's and Waldvogel's approach.** Rothe's paper, "The periods of the Volterra-Lotka system" (Crelle, 1985), is listed in a Springer reference list. Waldvogel's 1983 SIAM paper, "The period in the Volterra-Lotka predator-prey model," is also listed there. J. Waldvogel,The period in the Volterra-Lotka predator-prey model. SIAM J. Num. Anal.20, 1264–1272 (1983). I could not verify from these results what their explicit formulas or bounds look like.
- **Analytic continuation.** One Springer abstract notes that the analytic continuation of the functionT=T (E, λ, μ) to the left- as well as right halfplane ReE<0 and ReE>0 can be expressed by Laplace transforms. That is a different route from the convolution and hyperbolic formulas in your query, but it is related.
- **Recent work.** Villadelprat's papers on generalized Lotka-Volterra centers study monotonicity and critical periods. One states that except for the isochronous at µ = (−1/2, 0), the period function is monotonous increasing near the outer boundary of the period annulus.

To find the explicit bounds and the θ coth θ parametrization, the next search should target the Rothe (1985) or Waldvogel (1986) papers directly, or later papers that cite them and state the formulas.


````

### TOOL RESULT  2026-12-29T22:03:31

````
0 issue(s) name PC-9014192
0 issue(s) name PC-9014192
== public issues that name 2104.05398: 0
== papers that cite 2104.05398: 2, 0 with synchron/lotka/transverse/slider
== public issues that name 2310.10926: 0
== papers that cite 2310.10926: 4, 0 with synchron/lotka/transverse/slider
[{"sha":"b131c5f72e42da001962ef7cc56687e02070e5b3","node_id":"C_kwDOWm6QF9oAKGIxMzFjNWY3MmU0MmRhMDAxOTYyZWY3Y2M1NjY4N2UwMjA3MGU1YjM","commit":{"author":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-29T20:49:17Z"},"committer":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-29T20:49:17Z"},"message":"Reduce universal transverse stability to unit coupling and certify six Floquet windows","tree":{"sha":"0b954e52582e7fb2bcfd1161f6cb2fe149388772","url":"https://api.github.com/repos/DelicateNorman/aging-slider-resonances/git/trees/0b954e52582e7fb2bcfd1161f6cb2fe149388772"},"url":"https://api.github.com/repos/DelicateNorman/aging-slider-resonances/git/commits/b131c5f72e42da001962ef7cc56687e02070e5b3","comment_count":0,"verification":{"verified":false,"reason":"unsigned","signature":null,"payload":null,"verified_at":null}},"url":"https://api.github.com/repos/DelicateNorman/aging-slider-resonances/commits/b131c5f72e42da001962ef7cc56687e02070e5b3","html_url":"https://github.com/DelicateNorman/aging-slider-resonances/commit/b131c5f72e42da001962ef7cc56687e02070e5b3","comments_url":"https://api.github.com/repos/DelicateNorman/aging-slider-resonances/commits/b131c5f72e42da001962ef7cc56687e02070e5b3/comments","author":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/other_user}","gists_url":"https://api.github.com/users/DelicateNorman/gists{/gist_id}","starred_url":"https://api.github.com/users/DelicateNorman/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/DelicateNorman/subscriptions","organizations_url":"https://api.github.com/users/DelicateNorman/orgs","repos_url":"https://api.github.com/users/DelicateNorman/repos","events_url":"https://api.github.com/users/DelicateNorman/events{/privacy}","received_events_url":"https://api.github.com/users/DelicateNorman/received_events","type":"User","user_view_type":"public","site_admin":false},"committer":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/other_user}","gists_url":"https://api.github.com/users/DelicateNorman/gists{/gist_id}","starred_url":"https://api.github.com/users/DelicateNorman/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/DelicateNorman/subscriptions","organizations_url":"https://api.github.com/users/DelicateNorman/orgs","repos_url":"https://api.github.com/users/DelicateNorman/repos","events_url":"https://api.github.com/users/DelicateNorman/events{/privacy}","received_events_url":"https://api.github.com/users/DelicateNorman/received_events","type":"User","user_view_type":"public","site_admin":false},"parents":[]}]
Tue Dec 29 22:03:31 UTC 2026
1:# 1. A coupling for all critical slip cycles?
19:## What we can prove
27:# 2. Reduction and stability criterion
40:## Transverse block
64:# 3. Stable regions
66:## Energy
75:## Very strong coupling
83:## Small cycles
87:## Why finite amplitudes still matter
93:# 4. Large amplitude at fixed parameters
119:# 5. A family of strong pulses
136:## Localization estimates
154:# 6. Transfer along th
[... 469 more characters cut ...]
````

## ASSISTANT  2026-12-29T22:04:22

Nothing public overlaps, and the proposal repository still has a single commit. I'll check what the proposal note says in sections 9 and 10 so I credit it correctly, then write the proof.

### TOOL CALL Bash  2026-12-29T22:04:23

````
command:
cd /WORK/PC-9014192; sed -n '40,82p;237,280p' dl/repo/proof.md | cut -c1-900; for p in 2611.29524; do python3 -I /TOOLS/read_paper.py $p | head -8 | cut -c1-1500; done
````

### TOOL RESULT  2026-12-29T22:04:24

````
## Transverse block

Use the half differences of first variations of $\log V_i$ and $\log\theta_i$, denoted by $d,v$. First linearize (1) in physical time. Then multiply the transverse block by the common $Y$ along the reference orbit to change time. In particular $v'=-Xd-v$, and $d'+bv'=-(a+2K)Xd$. With $r=2K-1$ we have
$$
 \binom{d}{v}'=
 \begin{pmatrix}-r X& b\\-X&-1\end{pmatrix}
 \binom{d}{v}.
 \tag{3}
$$
Using separate perturbed clocks for the two sliders would not give the desired block.

Let $P=P(a,M,r)$ be the fundamental matrix over one period starting from the identity. Its trace and determinant are independent of starting phase. By Liouville's formula,
$$
 \det P=e^{-(r+1)T}\in(0,1)\qquad(K>0).
$$
Consequently strict stability is equivalent to
$$
 |\operatorname{tr}P|<1+e^{-(r+1)T}.
 \tag{4}
$$
Indeed a complex conjugate pair is automatically inside the disk. For real roots use positivity of the characteristic polynomial at both $+1$ and $-1$ together with the determinant bound.

\newpage

# 3. Stable regions

## Energy

For real variations one has
$$
 \left(d^2+\frac bX v^2\right)'=
 -2rX d^2-\frac bX(2-a+aY)v^2 .
$$
If $a\le2$ and $r\ge0$ this gives strict decay over a period for every nonzero initial vector since $v$ cannot vanish identically. The metric is periodic and positive definite, so (4) follows.

## Very strong coupling

At fixed $a$, every $r\ge b$ works. Put $w=d+bv$, $z=d-rv$. Then
$$
 w'=-X(rw+bz),\qquad z'=w-z .
$$
The square $|w|,|z|\le1$ is forward invariant by the signs on its faces. In fact $|z(s)|<1$ at all positive times: equality in its exponential average of the initial value and $w$ requires constant common sign and unit modulus throughout, contrary to the first equation. The first equation then gives $|w(s)|<1$ for $s>0$ by its integrating factor and $b/r\le1$. This is strict contraction over a period in the maximum norm. The required coupling in this estimate grows with $a$.

# 9. The single candidate and its limit

Putting $Z=e^{-W/2}z$ gives
$$
 -Z''+\left(\tfrac14(W')^2+\tfrac12 W''\right) Z=\lambda Z .
$$
The endpoint bounds on page 8 justify integration by parts with zero boundary terms. The Dirichlet inequality gives $\lambda\ge\pi^2/L^2$. But for $E=1$ the two roots are in $(-2,0)$ and $(0,2)$, so $L<4<2\pi$ and $\lambda>1/4$ is impossible. Thus $r^2=1$, and only $r=1$ is allowed since $K>0$. This proves the exclusion by (8).

## Resolving the cancellation at $r=1$

Return to arbitrary fixed $E>0$. In the auxiliary equation ($\gamma=0$) the vector
$$
 e^{-s}\big(a(1-Y),X-1\big)
$$
is an exact solution by (2). Thus its return trace is $2e^{-T}$ by the determinant. On the fast arc normalize this solution $(d_0,v_0)$ to $(1,0)$ at entry. It has $v_0=0$ at exit and $d_0\to(1-Y_-)/(1-Y_+)$ there. For the true solution $(d_1,v_1)$ with the same initial vector the determinant $W_1=d_0v_1-v_0d_1$ satisfies
$$
 dW_1/d\zeta=-(x+\epsilon)W_1-\epsilon v_0v_1.
$$

On compact intervals both second components tend to $x_0/(1-Y_+)$, by the explicit solution and the transfer comparison of Section 7, valid also up to intermediate endpoints. They are bounded on the whole fast arc; in addition $|v_0|\le C x$ by its formula. The exponential weight in the integrated determinant tends to $\exp(-\int_\zeta^\infty x_0)=Y_-e^{-l}$. Dominated convergence therefore gives
$$
 \frac{A_{21}}\epsilon\longrightarrow
 \frac{Y_-\int_{l_-}^{l_+}u(l)e^{-l}\,dl}{(Y_+-1)(1-Y_-)}
 =\frac{1-q-Y_-L}{(Y_+-1)(1-Y_-)}=:B_L .
$$
Here $A$ is the true transfer. In the integral use $d\zeta=-dl/u$ and integrate $u=E+1+l-e^l$ explicitly.

\newpage

# 10. Stability of the limiting return

Compare $\operatorname{tr}(SA)$ for $\gamma=1$ and $\gamma=0$. In the auxiliary case $(A_0)_{21}=0$ exactly. By (7) and the estimates at the end of Section 7 all differences of products other than $S_{12} A_{21}$ are $o(1)$. Thus
$$
 \operatorname{tr} P\longrightarrow
     2q+(1-q)B_L,\qquad \det P\longrightarrow q^2 .
 \tag{10}
$$
Here $P$ denotes
[... 2075 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T22:05:56

````
command:
cd /WORK/PC-9014192; cat > out/proof.md <<'E'
# Unit coupling stabilizes every synchronous critical cycle

## 0. Statement

Let $a>0$, $b=1+a$, $M>1$. Let $(X,Y)$ be the periodic orbit of

$$X'=aX(Y-1),\qquad Y'=Y(1-X),\qquad (X(0),Y(0))=(M,1),$$

and let $T$ be its (minimal) period. Let $P$ be the map from $0$ to $T$ of

$$d'=-Xd+bv,\qquad v'=-Xd-v .$$

This is the transverse system of the question at $K=1$ (that is, $r=2K-1=1$).

**Theorem.**

1. For every $a>0$ and every $M>1$ one has $|\operatorname{tr}P|<1+e^{-2T}$. Hence both eigenvalues of $P$ have modulus strictly below one.
2. For every $a\ge 2$ and every $M>1$ one has the stronger uniform bound
$$\bigl|\operatorname{tr}P-2e^{-T}\bigr|<\tfrac{9}{10}\,(1-e^{-T})^2 .$$

Part 2 gives $1+e^{-2T}-|\operatorname{tr}P|>\frac1{10}(1-e^{-T})^2$ for $a\ge2$, because $2e^{-T}+(1-e^{-T})^2=1+e^{-2T}$.

**Notation.** $F(u)=u-1-\log u$. The function $F(X)+aF(Y)$ is constant on the orbit. Write its value as $aE$, so $F(M)=aE$ and $E>0$. For fixed $a$ the map $M\mapsto E$ is a smooth increasing bijection from $(1,\infty)$ to $(0,\infty)$. Put
$$P_1=\int_0^T\frac{ds}{Y},\qquad \mathcal H=4\sinh^2(T/2)=e^{T}+e^{-T}-2,\qquad c=T\,P_1 .$$
Note $e^{-T}\mathcal H=(1-e^{-T})^2$.

**Known parts.** The case $a\le2$ (Section 1) and the exact solution $\varphi$ in Section 3 are in the proposal note that posed the question. They are proved again here so that the text is complete. The increase of the period with the energy is a known theorem (Waldvogel 1986, Rothe 1985). It is not used as a citation. Lemma 7 proves it again with the explicit bounds that are needed.

## 1. The determinant and the case $a\le2$

The coefficient matrix has trace $-X-1$. From $X'/X=a(Y-1)$ and $Y'/Y=1-X$ and periodicity,
$$\int_0^T Y\,ds=T,\qquad \int_0^T X\,ds=T. \tag{1}$$
So $\det P=e^{-2T}\in(0,1)$. For a real $2\times2$ matrix with determinant $\Delta\in(0,1)$, both eigenvalues lie in the open unit disk if and only if $|\operatorname{tr}|<1+\Delta$. (A non-real pair has modulus $\sqrt\Delta<1$ and $|\operatorname{tr}|<2\sqrt\Delta<1+\Delta$. For real roots of the same sign, with product $\Delta<1$, the condition says that the characteristic polynomial is positive at $\pm1$, which excludes exactly the case that one root has modulus at least one.)

**Lemma 1 (known).** If $0<a\le2$ then both eigenvalues of $P$ have modulus below one.

*Proof.* Along solutions
$$\Bigl(d^2+\frac bX v^2\Bigr)'=-2Xd^2+2bdv-2bdv-\frac{2b}{X}v^2-\frac bXa(Y-1)v^2=-2Xd^2-\frac bX(2-a+aY)v^2 .$$
For $a\le2$ the right side is negative unless $d=v=0$, since $aY>0$. The quadratic form $d^2+(b/X)v^2$ is positive definite and takes the same coefficients at $s=0$ and $s=T$. So $P$ is a strict contraction in this norm (the unit sphere is compact). $\square$

From now on $a\ge2$, except where another range is stated.

## 2. A periodic string

Put $d=e^{-s}p$, $v=e^{-s}q$, $p=Yu$. Then $p'=(1-X)p+bq$ and $q'=-Xp$. Since $Y'/Y=1-X$,
$$u'=\lambda\,\frac{q}{Y},\qquad q'=-XY\,u \tag{2}$$
with $\lambda=b=a+1$. Let $D(\lambda)$ be the trace of the monodromy matrix of (2) over $[0,T]$, for any complex $\lambda$. The factor $Y$ is $T$-periodic, so
$$\operatorname{tr}P=e^{-T}D(a+1).\tag{3}$$
Both claims follow from bounds of $D(a+1)-2$ against $\mathcal H$. Indeed
$$|D(a+1)-2|<\tfrac9{10}\mathcal H \iff |\operatorname{tr}P-2e^{-T}|<\tfrac9{10}(1-e^{-T})^2 ,$$
and then $|\operatorname{tr}P|<2e^{-T}+(1-e^{-T})^2=1+e^{-2T}$.

**Lemma 2 (all $a>0$).** $D$ is entire. All zeros of $D-2$ are real and nonnegative. Zero is a simple zero, with $D'(0)=-c$. If $\lambda_1\le\lambda_2\le\dots$ are the positive zeros, listed with multiplicity, then
$$D(\lambda)-2=-c\,\lambda\prod_{k\ge1}\Bigl(1-\frac{\lambda}{\lambda_k}\Bigr),\qquad \sum_k\lambda_k^{-1}<\infty. \tag{4}$$

*Proof.* $D$ is entire because (2) is linear in $\lambda$. The matrix in (2) has trace zero, so the monodromy matrix has determinant one, and $D(\lambda)=2$ holds exactly when $1$ is an eigenvalue. Then (2) has a nonzero $T$-periodic solution $(u,q)$. Multiply $q'=-XYu$ by $\bar u$, integrate, and integrate by parts:
$$-\int XY|u|^2=\int q'\bar u=-\int q\,\bar u'=-\bar\lambda\int\frac{|q|^2}{Y}.$$
So $\bar\lambda\int|q|^2/Y=\int XY|u|^2\ge0$. If $q\equiv0$ then $u\equiv0$, which is excluded. So $\lambda$ is real and $\lambda\ge0$.

At $\lambda=0$ the monodromy matrix is lower triangular with unit diagonal, so $D(0)=2$. The part of the trace that is linear in $\lambda$ comes from one factor $\lambda/Y$ and one factor $-XY$ in the Dyson series, in either order. The two orders together fill the square $[0,T]^2$, so $D'(0)=-\int XY\int 1/Y$. From $Y'=Y-XY$ and (1), $\int XY=\int Y=T$. So $D'(0)=-TP_1=-c\neq0$.

For $\lambda\neq0$ put $q=\lambda^{-1/2}w$. Then $u'=\lambda^{1/2}w/Y$ and $w'=-\lambda^{1/2}XYu$, so $|D(\lambda)|\le2\exp\bigl(|\lambda|^{1/2}\int_0^T\max(1/Y,XY)\,ds\bigr)$. So $D-2$ has order at most $1/2$. Hadamard's factorization theorem for order below one gives (4). $\square$

## 3. The exact eigenvalue $\lambda=a$

**Lemma 3 (all $a>0$).** At $\lambda=a$ the system for $(p,q)$ has the periodic solution $\varphi=(a(1-Y),\,X-1)$. Moreover $D(a)=2$ and
$$D'(a)=T'(E)\,(P_1-T),\qquad P_1-T=\frac1a\int_0^T\frac{(X-1)^2}{Y}ds>0,\tag{5}$$
where $T'(E)$ is the derivative of the period at fixed $a$.

*Proof.* At $\lambda=a$ the system is $p'=(1-X)p+aq$, $q'=-Xp$. For $\varphi$: $p'=-aY(1-X)$, and $(1-X)a(1-Y)+a(X-1)=-aY(1-X)$. Also $q'=aX(Y-1)=-Xp$. So $\varphi$ is a solution.

Let $\xi=\partial_E\log X$ and $\eta=\partial_E\log Y$ at fixed $s$, where the initial point is $(M(E),1)$. These derivatives exist because the flow and $M(E)$ are smooth. From $(\log X)'=a(Y-1)$, $(\log Y)'=1-X$ we get $\xi'=aY\eta$, $\eta'=-X\xi$. Differentiating $F(X)+aF(Y)=aE$ gives
$$(X-1)\xi+a(Y-1)\eta=a. \tag{6}$$
Put $\psi=(\xi,1+\eta)$. By (6), $(1-X)\xi+a(1+\eta)=a(Y-1)\eta-a+a+a\eta=aY\eta=\xi'$, and $(1+\eta)'=-X\xi$. So $\psi$ is a solution too.

The period $T(E)$ is smooth by the implicit function theorem. Differentiating $\log X(s+T(E);E)=\log X(s;E)$ in $E$ gives $\xi(s+T)=\xi(s)-T'a(Y-1)$, and in the same way $\eta(s+T)=\eta(s)-T'(1-X)$. So
$$\psi(s+T)=\psi(s)+T'(E)\,\varphi(s),\qquad \varphi(s+T)=\varphi(s). \tag{7}$$
In the variables $(u,q)$ the Wronskian is
$$W_0=\frac{a(1-Y)(1+\eta)-(X-1)\xi}{Y}=\frac{a(1-Y)-a}{Y}=-a ,$$
by (6). So $\varphi,\psi$ are a basis. By (7) the monodromy matrix in this basis is $N=\begin{pmatrix}1&T'\\0&1\end{pmatrix}$, and $D(a)=2$.

Let $\Phi$ be the matrix with columns $\varphi,\psi$ in the variables $(u,q)$. Variation of parameters gives $D'(a)=\operatorname{tr}\bigl(N\int_0^T\Phi^{-1}\begin{pmatrix}0&1/Y\\0&0\end{pmatrix}\Phi\,ds\bigr)$. The integrand is
$$\frac1{W_0Y}\begin{pmatrix}\psi_q\varphi_q&\psi_q^2\\-\varphi_q^2&-\varphi_q\psi_q\end{pmatrix}.$$
The diagonal terms cancel in the trace, and $D'(a)=T'\int-\varphi_q^2/(W_0Y)=\frac{T'}{a}\int(X-1)^2/Y$.

Last, $(1/Y)'=(X-1)/Y$ and $(X/Y)'=aX-aX/Y+X(X-1)/Y$. The first gives $\int X/Y=P_1$. The second, with (1), gives $\int X(X-1)/Y=aP_1-aT$. Subtract $\int(X-1)/Y=0$ to get $\int(X-1)^2/Y=a(P_1-T)$. It is positive since $X$ is not constant. $\square$

## 4. The bound $c<\mathcal H$

**Lemma 4 (all $a>0$).** $T\,P_1<4\sinh^2(T/2)$.

*Proof.* Let $z$ be the $T$-periodic function with $z(s)=s$ on $[0,T)$. Put $y=\log Y$. Then for some constant $k$
$$y(s)=k+\frac1T\int_0^TX(\vartheta)\,z(s-\vartheta)\,d\vartheta .$$
Indeed the right side is periodic and, since $z$ has slope one and one jump of size $-T$ per period, its derivative is $\frac1T\int X-X(s)=1-X(s)=y'(s)$. The weight $X/T$ is a probability density. By convexity of the exponential function,
$$e^{y(s)-y(t)}\le\frac1T\int_0^TX(\vartheta)\,e^{z(s-\vartheta)-z(t-\vartheta)}d\vartheta .$$
For $s\ne t$ in $[0,T)$ the exponent takes two different values, each on a set of positive measure (it changes by $\pm T$ when $\vartheta$ passes $s$ or $t$), and $X>0$. So the inequality is strict. Integrate over $(s,t)\in[0,T]^2$. The inner double integral does not depend on $\vartheta$ by periodicity. So
$$\int Y\int\frac1Y<\int_0^Te^{s}ds\int_0^Te^{-t}dt=(e^T-1)(1-e^{-T})=\mathcal H .$$
The left side is $TP_1$ by (1). $\square$

## 5. The logarithmic well

For $h>0$ let $u_-<1<u_+$ be the two solutions of $F(u)=h$. Put
$$g(h)=\frac{d}{dh}\log\frac{u_+}{u_-},\qquad W(h)=h\,g(h)^2,\qquad G=\sqrt W .$$

**Lemma 5.** Let $2\theta=\log(u_+/u_-)>0$ and $m=\theta\coth\theta-1$. Then $u_\pm=1+m\pm\theta$. With $\alpha=1/(u_+-1)$, $\beta=1/(1-u_-)$, $\delta=\beta-\alpha$ we have $g=\alpha+\beta$, $\alpha>0$, $\beta>1$ and
$$\tfrac23<\delta<1. \tag{8}$$
The function $W$ extends to a real analytic function near $h=0$ with $W(0)=2$, and for $h>0$
$$h\,W'=W\Bigl(1-\frac W2+h\kappa\Bigr),\qquad \kappa=2\delta-\tfrac32\delta^2,\qquad \tfrac12<\kappa<\tfrac23,\qquad \kappa\le1-\frac{h}{2W}. \tag{9}$$

*Proof.* From $F(u_+)=F(u_-)$ we get $u_+-u_-=2\theta$, and $u_+=e^{2\theta}u_-$. So $u_\pm=\theta e^{\pm\theta}/\sinh\theta=\theta\coth\theta\pm\theta$. From $u_\pm'=u_\pm/(u_\pm-1)$ we get $(\log u_\pm)'=1/(u_\pm-1)$, so $g=\alpha+\beta$. Clearly $\alpha>0$, and $0<u_-<1$ gives $\beta>1$. Also $\alpha=1/(\theta+m)$, $\beta=1/(\theta-m)$, so
$$g=\frac{2\theta}{\theta^2-m^2},\qquad\delta=\frac{2m}{\theta^2-m^2},\qquad (m+1)^2-\theta^2=\frac{\theta^2}{\sinh^2\theta}. \tag{10}$$
*Upper bound in (8).* $\delta<1$ means $(m+1)^2<1+\theta^2$, that is $\theta^2/\sinh^2\theta<1$. This holds.
*Lower bound in (8).* $\delta>2/3$ means $m^2+3m-\theta^2>0$. With (10) this is $\theta^2/\sinh^2\theta+\theta\coth\theta-2>0$. Multiply by $\sinh^2\theta$ and put $x=2\theta$. We need
$$\frac{x^2}4+\frac x4\sinh x-\cosh x+1=\sum_{k\ge1}\frac{k/2-1}{(2k)!}x^{2k}+\frac{x^2}4=\sum_{k\ge3}\frac{k/2-1}{(2k)!}x^{2k}>0 .$$
This holds. (The $k=1$ term is $-x^2/4$ and cancels. The $k=2$ term is zero.)

*Analyticity.* $h=u_+-1-\log u_+=m-\log(\theta/\sinh\theta)$ is an even analytic function of $\theta$ near $0$, with $h=\theta^2/2+O(\theta^4)$. So $h$ is an analytic function of $\theta^2$ with nonzero derivative at $0$, and $\theta^2$ is analytic in $h$. Also $dh/d\theta=2/g=(\theta^2-m^2)/\theta$ is $\theta$ times an even analytic function with value $1$ at $0$. So $W=4h/(dh/d\theta)^2$ is analytic in $h$, with $W(0)=4\cdot\frac12=2$.

*Equation.* $\alpha'=-u_+/(u_+-1)^3=-(\alpha^3+\alpha^2)$ and $\beta'=-u_-/(1-u_-)^3=-(\beta^3-\beta^2)$. With $\alpha^3+\beta^3=\frac g4(g^2+3\delta^2)$ and $\beta^2-\alpha^2=g\delta$,
$$2gg'=-\frac{g^2}2\bigl(g^2+3\delta^2-4\delta\bigr). \tag{11}$$
So $W'=g^2+2hgg'=g^2\bigl(1-\frac{hg^2}2+h\frac{4\delta-3\delta^2}2\bigr)$, which is the equation in (9). On $(\frac23,1)$ the function $\kappa$ decreases from $\frac23$ to $\frac12$. So $\frac12<\kappa<\frac23$.

*Last bound in (9).* Since $h/W=1/g^2$, it says $g^2(3\delta^2-4\delta+2)\ge1$. We have $g>\beta>1$. If $g\ge\frac43$, use $3\delta^2-4\delta+2\ge\frac23$ and $\frac{16}9\cdot\frac23=\frac{32}{27}>1$. If $1<g<\frac43$, then $\delta=2\beta-g>2-g>\frac23$. The quadratic increases on $[\frac23,\infty)$, so it is at least $3(2-g)^2-4(2-g)+2=3g^2-8g+6$. The function $g^2(3g^2-8g+6)$ equals $1$ at $g=1$ and has derivative $12g(g-1)^2\ge0$. $\square$

**Lemma 6.** For every $h>0$:

- (i) $2+\frac h2\le W\le2+h$.
- (ii) $G'>0$, so $G>\sqrt2$, and $hG'/G<\frac12$.
- (iii) $G'\le\frac5{24}\sqrt{2+h/2}$ and $G'\le\dfrac{1+1/(2h)}{2\sqrt{2+h/2}}$.
- (iv) $G'<\frac4{15}\sqrt2$.

*Proof.* (i), upper bound. Put $Z=2+h-W$. By (9) with $\kappa\le1-h/(2W)$,
$$hW'\le W\Bigl(1+h-\frac W2\Bigr)-\frac{h^2}2. \tag{12}$$
Insert $W=2+h-Z$, so $1+h-\frac W2=\frac{h+Z}2$ and $\frac12(2+h-Z)(h+Z)=h+Z+\frac{h^2}2-\frac{Z^2}2$. So $hZ'=h-hW'\ge-Z+\frac{Z^2}2$, that is $(hZ)'\ge\frac{Z^2}2\ge0$. Since $hZ\to0$ as $h\to0$, $Z\ge0$.

(i), lower bound. By (9) with $\kappa>\frac12$, $hW'\ge W(1-\frac W2+\frac h2)$. So
$$\frac{d}{dh}\frac{he^{h/2}}{W}=e^{h/2}\Bigl(\frac{1+h/2}{W}-\frac{hW'}{W^2}\Bigr)\le\frac{e^{h/2}}2 .$$
Integrate from $0$: $he^{h/2}/W\le e^{h/2}-1$, so $W\ge h/(1-e^{-h/2})$. For $x>0$ we have $x/(1-e^{-x})=\frac x2+\frac x2\coth\frac x2\ge1+\frac x2$. With $x=h/2$ this gives $W\ge2+\frac h2$.

(ii) By (i) and $\kappa>\frac12$, $1-\frac W2+h\kappa>1-\frac{2+h}2+\frac h2=0$, so $W'>0$. Next $hG'/G=\frac12+hg'/g$, and $g'=\alpha'+\beta'<0$, because $\alpha'<0$ and $\beta'=-\beta^2(\beta-1)<0$.

(iii) First bound. $\kappa<\frac23$ gives
$$G'=\frac{W'}{2\sqrt W}\le\frac{\sqrt W}{2h}\Bigl(1+\frac{2h}3-\frac W2\Bigr).$$
The right side is a decreasing function of $W$ for $W\ge\frac23(1+\frac{2h}3)$. The value $2+\frac h2$ is in this range, and $W\ge2+\frac h2$. So we may replace $W$ by $2+\frac h2$, and the bracket becomes $\frac{2h}3-\frac h4=\frac{5h}{12}$. Second bound. In (12) the maximum of $W(1+h)-\frac{W^2}2$ over $W$ is $\frac{(1+h)^2}2$, so $W'\le\frac{(1+h)^2-h^2}{2h}=1+\frac1{2h}$. Divide by $2\sqrt W\ge2\sqrt{2+h/2}$.

(iv) The first bound in (iii) increases in $h$ and the second decreases. At $h=2$ both equal $\frac{5\sqrt3}{24}$. So $G'\le\frac{5\sqrt3}{24}$ for all $h$, and $\bigl(\frac{5\sqrt3}{24}\bigr)^2=\frac{25}{192}<\frac{32}{225}=\bigl(\frac{4\sqrt2}{15}\bigr)^2$. $\square$

## 6. The period

**Lemma 7 (all $a>0$, $E>0$).** With $d\omega=dt/\sqrt{t(1-t)}$ on $(0,1)$,
$$T(E)=\frac1{\sqrt a}\int_0^1G(Et)\,G(aE(1-t))\,d\omega(t). \tag{13}$$
Moreover, with $\rho(x)=\dfrac{1}{2\max(x,15/4)}$,
$$0<\frac{T'(E)}{T(E)}\le\rho(E)+a\,\rho(aE),\qquad T^2\le S:=\frac{\pi^2}a\Bigl(2+\frac E2\Bigr)\Bigl(2+\frac{aE}2\Bigr). \tag{14}$$

*Proof.* In $(x,y)=(\log X,\log Y)$ the orbit system is Hamiltonian, $x'=\partial_yH$, $y'=-\partial_xH$, $H=F(e^x)+aF(e^y)$. So $dx\,dy=ds\,dH$ in the coordinates (time, energy), and $T$ is the derivative of the area of $\{H\le\eta\}$ with respect to $\eta$, at $\eta=aE$. The image of $dx$ under $F(e^x)$ is $g(h)dh$, since $\log(u_+/u_-)$ is the length of $\{F(e^x)\le h\}$. The image of $dy$ under $aF(e^y)$ is $\frac1ag(h/a)dh$. So the area is $\int_0^\eta\bigl(\int_0^{\eta'}g(\eta'-h)\frac1ag(h/a)dh\bigr)d\eta'$. By $g=G/\sqrt h$ the inner integral is continuous in $\eta'$, so it is the derivative. At $\eta=aE$ with $h=aEt$ it becomes $\int_0^1g(aE(1-t))\,g(Et)\,E\,dt$, which is (13).

$G$ is $C^1$ on $[0,\infty)$ by Lemma 5, so we may differentiate under the integral:
$$\sqrt a\,T'=\int tG'(Et)G(aE(1-t))\,d\omega+a\int(1-t)G(Et)G'(aE(1-t))\,d\omega=:I_1+aI_2 .$$
Both are positive by Lemma 6 (ii). Since $xG'(x)<\frac12G(x)$, $I_1\le\frac1{2E}\sqrt aT$ and $aI_2\le a\frac1{2aE}\sqrt aT$.

Second bound for $I_1$: by Lemma 6 (iv), $I_1\le\frac{4\sqrt2}{15}\int tG(aE(1-t))d\omega$. Here $t$ increases and $G(aE(1-t))$ decreases. By Chebyshev's integral inequality for the probability measure $\omega/\pi$, whose mean of $t$ is $\frac12$, this is at most $\frac{4\sqrt2}{15}\cdot\frac12\int G(aE(1-t))d\omega$. Since $G(Et)\ge\sqrt2$, this is at most $\frac2{15}\sqrt aT$. In the same way (exchange $t$ and $1-t$) $I_2\le\frac2{15}\sqrt aT$. Together, $I_1\le\rho(E)\sqrt aT$ and $aI_2\le a\rho(aE)\sqrt aT$, because $\rho(x)=\min(\frac2{15},\frac1{2x})$.

For $T^2$ use the Cauchy-Schwarz inequality in (13), $W\le2+h$ and the mean $\frac12$ of $t$ and of $1-t$:
$$aT^2\le\int W(Et)d\omega\int W(aE(1-t))d\omega\le\pi\Bigl(2+\frac E2\Bigr)\pi\Bigl(2+\frac{aE}2\Bigr).\ \square$$

**Lemma 8.** For every $T>0$, $\Theta:=1-\dfrac{T^2}{\mathcal H}$ satisfies $0<\Theta<1$ and $\Theta\le\dfrac{5T^2}{60+3T^2}$.

*Proof.* Let $\tau=T^2$. Then $\mathcal H=\tau+\frac{\tau^2}{12}k$ with $k=\sum_{j\ge0}c_j\tau^j$, $c_j=\frac{24}{(2j+4)!}$, $c_0=1$. Since $c_{j+1}/c_j=\frac1{(2j+5)(2j+6)}\le\frac1{30}$, we have $k-1\le\frac{\tau k}{30}$. So $\Theta=\frac{\tau k/12}{1+\tau k/12}$ and
$$\frac1\Theta=1+\frac{12}{\tau k}=1+\frac{12}\tau-\frac{12(k-1)}{\tau k}\ge1+\frac{12}\tau-\frac{12}{30}=\frac{60+3\tau}{5\tau}.\ \square$$

**Lemma 9.** Let $a\ge2$, $E>0$. Then
$$\Bigl(1+\frac1a\Bigr)\frac{T'(E)}{T}\,\Theta<\frac9{10} .$$

*Proof.* Put $z=1/a\in(0,\frac12]$ and let $x=(1+z)B$, where $B$ is any upper bound of $\rho(E)+a\rho(aE)$. By (14) and Lemma 8 the left side is at most $x\Theta$, and $\Theta<1$, $\Theta\le\frac{5S}{60+3S}$ (the right side increases with $S$). So it is enough to show one of
$$\text{(A)}\ \ x<\tfrac9{10},\qquad\text{(B)}\ \ S\bigl(5x-\tfrac{27}{10}\bigr)<54 .$$
We use $\pi^2<9.87$, so $\frac{31}6\pi^2<51$.

*Case 1: $aE\le\frac{15}4$.* Then $E\le\frac{15}8$ and $B=\frac2{15}(1+a)$, $x=\frac2{15}\frac{(1+z)^2}z$. If $5x\le\frac{27}{10}$, (B) is clear. Otherwise the left side of (B) increases with $E$ at fixed $a$, so we may insert $aE=\frac{15}4$, which gives $S\le\frac{31}8\pi^2z(2+\frac{15}8z)$. Then
$$S\Bigl(5x-\frac{27}{10}\Bigr)\le\frac{31}8\pi^2\Bigl(2+\frac{15}8z\Bigr)\Bigl(\frac23(1+z)^2-\frac{27}{10}z\Bigr).$$
As $z^2\le\frac z2$, the last bracket is at most $\frac23-\frac{31}{30}z$. The product of the two brackets is then at most $\frac43+\bigl(\frac54-\frac{31}{15}\bigr)z-\frac{31}{16}z^2\le\frac43$. So the bound is $\frac{31}6\pi^2<51<54$.

*Case 2: $aE\ge\frac{15}4$ and $E\le\frac{15}8$.* Then $B=\frac2{15}+\frac1{2E}$ and $z\le\frac{4E}{15}\le\frac12$. Again only $5x>\frac{27}{10}$ matters. Both $S=\pi^2(2+\frac E2)(2z+\frac E2)$ and $x$ increase with $z$ at fixed $E$, so we may insert $z=\frac{4E}{15}$. Then $S=\frac{31}{30}\pi^2E(2+\frac E2)$ and
$$E\Bigl(5x-\frac{27}{10}\Bigr)=E\Bigl(\Bigl(1+\frac{4E}{15}\Bigr)\Bigl(\frac23+\frac5{2E}\Bigr)-\frac{27}{10}\Bigr)=\frac52-\frac{41}{30}E+\frac8{45}E^2\le\frac52-\frac{31}{30}E ,$$
since $E\le\frac{15}8$. The product with $2+\frac E2$ is at most $5+\bigl(\frac54-\frac{31}{15}\bigr)E-\frac{31}{60}E^2\le5$. So the left side of (B) is at most $\frac{31}6\pi^2<51<54$.

*Case 3: $\frac{15}8\le E\le\frac{15}4$.* Then $aE\ge\frac{15}4$, $B=\frac2{15}+\frac1{2E}\le\frac25$ and $x\le\frac32\cdot\frac25=\frac35$. So (A) holds.

*Case 4: $E\ge\frac{15}4$.* Then $B=\frac1E\le\frac4{15}$ and $x\le\frac25$. So (A) holds. $\square$

## 7. $\lambda=a$ is the first positive zero

**Lemma 10 (all $a>0$, $E>0$).** $\lambda_1=a$, and $\lambda_k>a$ for $k\ge2$.

*Proof.* Fix $a$ and write $D(\lambda;E)$. By Lemmas 3 and 7, $D'(a;E)=T'(P_1-T)>0$. So $a$ is a simple zero of $D-2$ for every $E>0$. The point $0$ is a simple zero by Lemma 2. It remains to show that $D-2$ has no zero in $(0,a)$. Let $\mathcal E$ be the set of $E>0$ with this property.

*Small $E$ belong to $\mathcal E$.* As $E\to0$, $X\to1$ and $Y\to1$ uniformly, and $T\to2\pi/\sqrt a$ by (13). So $D(\lambda;E)-2\to-4\sin^2(\pi\sqrt{\lambda/a})$ uniformly on compact sets of complex $\lambda$. The limit has in $|\lambda|\le\frac35a$ only the simple zero $0$, and in $|\lambda-a|\le\frac35a$ only the double zero $a$. By Hurwitz's theorem, for small $E$ the first disk contains one zero of $D-2$, which is $0$, and the second contains two zeros, one of which is $a$. Call the other one $\mu$. It is real by Lemma 2, and $\mu\neq a$ since $a$ is simple. The two disks cover $[0,a]$. If $\mu<a$, then $\mu$ is the only zero in $(0,a)$, and it is simple. Since $D'(0)<0$, $D-2$ is negative on $(0,\mu)$ and positive on $(\mu,a)$, so $D'(a)\le0$. This contradicts $D'(a)>0$. So $\mu>a$ and $E\in\mathcal E$.

*$\mathcal E$ is open and closed in $(0,\infty)$.* $D(\lambda;E)$ is continuous in $E$, uniformly for $\lambda$ in compact sets. Let $E_0>0$ and choose $\varepsilon>0$ such that the closed disks of radius $\varepsilon$ around $0$ and $a$ contain no other zero of $D(\cdot;E_0)-2$. For $E$ near $E_0$ each disk contains exactly one zero, by Hurwitz's theorem, and it is $0$ or $a$. If $E_0\in\mathcal E$, then $|D(\cdot;E_0)-2|$ has a positive minimum on $[\varepsilon,a-\varepsilon]$, so there is no zero there for $E$ near $E_0$, and $E\in\mathcal E$. If $E_0\notin\mathcal E$, there is a zero $\mu_0\in(0,a)$. For $E$ near $E_0$ there is a zero in a small disk around $\mu_0$ (Hurwitz). It is real, so it lies in $(0,a)$, and $E\notin\mathcal E$.

As $(0,\infty)$ is connected, $\mathcal E=(0,\infty)$. $\square$

## 8. End of the proof

Let $a\ge2$. Put $\Lambda=a+1$. By (4), Lemma 10 and $\lambda_1=a$,
$$D(\Lambda)-2=c\,\frac{a+1}a\prod_{k\ge2}\Bigl(1-\frac{a+1}{\lambda_k}\Bigr). \tag{15}$$

*Case I: $\lambda_2\le a+1$.* Each $\lambda_k\in(a,a+1]$ gives a factor with $|1-\frac{a+1}{\lambda_k}|\le\frac1a\le1$. Each $\lambda_k>a+1$ gives a factor in $(0,1)$. The factor with $k=2$ is of the first kind. By Lemma 4,
$$|D(\Lambda)-2|\le c\,\frac{a+1}{a^2}\le\frac34\,c<\frac34\,\mathcal H .$$

*Case II: $\lambda_2>a+1$ (or there is no $\lambda_2$).* On $[a,a+1]$ every factor $1-\lambda/\lambda_k$ with $k\ge2$ is positive and decreasing in $\lambda$. From (4), $D'(a)=c\prod_{k\ge2}(1-a/\lambda_k)$. So by (15), (5) and Lemma 4 (which gives $P_1<\mathcal H/T$), and $T'>0$,
$$0<D(\Lambda)-2\le\Bigl(1+\frac1a\Bigr)D'(a)=\Bigl(1+\frac1a\Bigr)T'(P_1-T)<\Bigl(1+\frac1a\Bigr)\frac{T'}{T}\Bigl(1-\frac{T^2}{\mathcal H}\Bigr)\mathcal H<\frac9{10}\mathcal H ,$$
where the last step is Lemma 9.

In both cases $|D(a+1)-2|<\frac9{10}\mathcal H$. By Section 2 this is part 2 of the Theorem, and it implies $|\operatorname{tr}P|<1+e^{-2T}$ for $a\ge2$. For $a\le2$ use Lemma 1. This proves part 1 for all $a>0$, $M>1$. $\blacksquare$

## 9. Remarks

- No limit or region of parameters is excluded. Joint limits are covered because every estimate holds for all $E>0$ and all $a\ge2$ with fixed constants.
- The constant $\frac9{10}$ is not optimal. In the numerical tests the ratio $(\operatorname{tr}P-2e^{-T})/(1-e^{-T})^2$ stays far below it.
- Part 2 is proved only for $a\ge2$. For $a<2$ only part 1 is claimed.
- The result is about linear stability transverse to synchrony at $K=1$, as in the question. Nothing is claimed about nonlinear basins, other couplings or more than two sliders.
- Standard facts used without proof: Hadamard's factorization theorem, Hurwitz's theorem, smooth dependence of solutions on parameters, Chebyshev's integral inequality.
E
````

### TOOL RESULT  2026-12-29T22:05:56

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-29T22:07:21

````
command:
cd /WORK/PC-9014192; sed -i 's/D(\\lambda;E)/D_E(\\lambda)/g; s/D(\\cdot;E_0)/D_{E_0}(\\cdot)/g; s/D'"'"'(a;E)/D_E'"'"'(a)/g; s/X(s+T(E);E)=\\log X(s;E)/X(s+T(E),E)=\\log X(s,E)/' out/proof.md; grep -n ';' out/proof.md
cat > out/verify.py <<'E'
"""Checker for: unit coupling stabilizes every synchronous critical cycle of two aging-law sliders.

Run from this folder:  python3 -I verify.py
Three kinds of checks are kept apart in the output.
  EXACT    symbolic identities (sympy) or rational arithmetic (fractions). These are steps of the proof.
  SAMPLED  numerical tests of a proved statement at finitely many points. They support the proof, they do not replace it.
  CONTROL  a wrong input that has to be rejected.
The theorem for all parameters rests on proof.md.
"""
import sys
import math
import random
from fractions import Fraction as Fr

import numpy as np
import sympy as sp
import mpmath as mp
from scipy.integrate import solve_ivp

mp.mp.dps = 50
results = {}


def item(claim, kind, text, ok):
    ok = bool(ok)
    results.setdefault(claim, []).append(ok)
    print("  [%s] %-8s %s" % ("ok" if ok else "FAILED", kind, text), flush=True)


def close(claim, text):
    ok = all(results[claim])
    print("CLAIM %d: %s  %s" % (claim, "PASS" if ok else "FAIL", text), flush=True)
    print()


def zero(expr):
    return sp.simplify(sp.expand(expr)) == 0


# ---------------------------------------------------------------- direct integration (no use of the proof)
def peak_log(a, E):
    """log M with F(M) = a E, M > 1, by bisection."""
    t = a * E
    lo, hi = 0.0, math.log(2 * t + 10) + math.sqrt(2 * t) + 1
    for _ in range(200):
        c = 0.5 * (lo + hi)
        # e^c - 1 - c without cancellation for small c
        val = c * c / 2 + c ** 3 / 6 + c ** 4 / 24 + c ** 5 / 120 + c ** 6 / 720 if c < 1e-2 else math.expm1(c) - c
        if val < t:
            lo = c
        else:
            hi = c
    return 0.5 * (lo + hi)


def direct(a, logM, K=1.0, b=None):
    """Return T, tr P, int 1/Y for d'=-rXd+bv, v'=-Xd-v along the orbit from (M,1)."""
    r = 2 * K - 1
    b = 1 + a if b is None else b

    def f(s, z):
        X, Y = math.exp(z[0]), math.exp(z[1])
        return [a * math.expm1(z[1]), -math.expm1(z[0]),
                -r * X * z[2] + b * z[3], -X * z[2] - z[3],
                -r * X * z[4] + b * z[5], -X * z[4] - z[5], 1 / Y]

    def up(s, z):
        return z[1]
    up.direction, up.terminal = 1, True

    def down(s, z):
        return z[1]
    down.direction, down.terminal = -1, True
    amp = max(1e-300, min(1.0, logM))
    atol = [1e-13 * amp, 1e-13 * amp / math.sqrt(max(a, 1)), 1e-14, 1e-14, 1e-14, 1e-14, 1e-14]
    opt = dict(method="DOP853", rtol=1e-12, atol=atol)
    s1 = solve_ivp(f, (0, 1e5), [logM, 0, 1, 0, 0, 1, 0], events=[up], **opt)
    s2 = solve_ivp(f, (s1.t[-1], 1e5), s1.y[:, -1], events=[down], **opt)
    z = s2.y[:, -1]
    if s1.status != 1 or s2.status != 1 or abs(z[0] - logM) > 1e-7 * amp:
        raise RuntimeError("orbit not closed")
    return s2.t[-1], z[2] + z[5], z[6]


# ---------------------------------------------------------------- the well of Section 5
def well(th):
    """h, W, G, G', kappa, delta, g from the closed formulas at 50 digits (more for small th)."""
    with mp.workdps(50 + (0 if th > 1 else int(-8 * mp.log10(th)) + 10)):
        m = th * mp.coth(th) - 1
        h = m - mp.log(th / mp.sinh(th))
        g = 2 * th / (th ** 2 - m ** 2)
        de = 2 * m / (th ** 2 - m ** 2)
        ka = 2 * de - mp.mpf(3) / 2 * de ** 2
        W = h * g * g
        W1 = W * (1 - W / 2 + h * ka) / h
        G = mp.sqrt(W)
        return h, W, G, W1 / (2 * G), ka, de, g, m


def G_of(h):
    """G and G' at h, double precision, by Newton iteration for theta."""
    if h < 1e-4:
        # power series of G: sqrt(2)(1 + h/6 + h^2/216 + O(h^3))
        return math.sqrt(2) * (1 + h / 6 + h * h / 216), math.sqrt(2) * (1 / 6 + h / 108)
    th = math.sqrt(2 * h) if h < 2 else (h + 1) / 2 + 0.5 * math.log(h + 1)
    for _ in range(80):
        m = th / math.tanh(th) - 1
        ls = th + math.log1p(-math.exp(-2 * th)) - math.log(2)
        st = (m - math.log(th) + ls - h) * th / (th * th - m * m)
        th = max(th - st, th / 3)
        if abs(st) < 1e-15 * th:
            break
    m = th / math.tanh(th) - 1
    q = th * th - m * m
    g, de = 2 * th / q, 2 * m / q
    W = h * g * g
    ka = 2 * de - 1.5 * de * de
    return math.sqrt(W), W * (1 - W / 2 + h * ka) / h / (2 * math.sqrt(W))


def period(a, E, n=400):
    """T and T'(E) from formula (13) by the Gauss-Chebyshev rule."""
    T = dT = 0.0
    for k in range(n):
        t = 0.5 * (1 + math.cos((2 * k + 1) * math.pi / (2 * n)))
        g1, d1 = G_of(E * t)
        g2, d2 = G_of(a * E * (1 - t))
        T += g1 * g2
        dT += t * d1 * g2 + a * (1 - t) * g1 * d2
    f = math.pi / n / math.sqrt(a)
    return T * f, dT * f


def rho(x):
    return 1 / (2 * max(x, 3.75))


# ================================================================ claim 1
print("Claim 1. Periodic string, exact eigenvalue a, slope identity, energy identity for a <= 2.")
a, X, Y, xi, eta, p, q, d, v, lam, u, r = sp.symbols("a X Y xi eta p q d v lam u r")
dX, dY = a * X * (Y - 1), Y * (1 - X)


def ddt(e, extra=()):
    s = sp.diff(e, X) * dX + sp.diff(e, Y) * dY
    for var, val in extra:
        s += sp.diff(e, var) * val
    return s


b = 1 + a
# d = e^{-s}p, v = e^{-s}q  gives p' = d-part + p, q' = v-part + q
pp, qp = -X * p + b * q + p, -X * p - q + q
item(1, "EXACT", "with p = Y u the system is u' = b q/Y, q' = -XY u",
     zero(ddt(p / Y, [(p, pp)]) - b * q / Y) and zero(qp.subs(p, Y * u) + X * Y * u))
ph = (a * (1 - Y), X - 1)
item(1, "EXACT", "phi = (a(1-Y), X-1) solves the system at lambda = a",
     zero(ddt(ph[0]) - (1 - X) * ph[0] - a * ph[1]) and zero(ddt(ph[1]) + X * ph[0]))
first = sp.solve((X - 1) * xi + a * (Y - 1) * eta - a, xi)[0]   # first integral, relation (6)
item(1, "EXACT", "psi = (xi, 1+eta) solves the system at lambda = a, using (6)",
     zero(a * Y * eta - ((1 - X) * first + a * (1 + eta))))
item(1, "EXACT", "Wronskian of phi and psi is -a",
     zero((ph[0] * (1 + eta) - ph[1] * first) / Y + a))
item(1, "EXACT", "(X-1)^2/Y + a X - a/Y is an exact derivative",
     zero((X - 1) ** 2 / Y + a * X - a / Y - ddt(X / Y - 1 / Y + a / Y)))
item(1, "EXACT", "energy identity for a <= 2",
     zero(ddt(d ** 2 + b / X * v ** 2, [(d, -X * d + b * v), (v, -X * d - v)])
          + 2 * X * d ** 2 + b / X * (2 - a + a * Y) * v ** 2))
w1 = w2 = 0.0
sign_ok = True
for (aa, EE) in [(0.5, 1.0), (2.0, 0.3), (3.0, 2.0), (6.0, 1.0), (20.0, 0.5), (60.0, 1.5)]:
    lm = peak_log(aa, EE)
    T, tr, P1 = direct(aa, lm, b=aa)
    w1 = max(w1, abs(tr * math.exp(T) - 2) / math.exp(T))
    e = 1e-4 * aa
    slope = (direct(aa, lm, b=aa + e)[1] - direct(aa, lm, b=aa - e)[1]) * math.exp(T) / (2 * e)
    w2 = max(w2, abs(slope / (period(aa, EE)[1] * (P1 - T)) - 1))
    for j in range(1, 20):
        sign_ok &= direct(aa, lm, b=aa * j / 20)[1] * math.exp(T) < 2
item(1, "SAMPLED", "D(a) = 2 at 6 orbits, error/e^T %.1e" % w1, w1 < 1e-9)
item(1, "SAMPLED", "D'(a) = T'(E)(int 1/Y - T) at 6 orbits, relative error %.1e" % w2, w2 < 1e-4)
item(1, "SAMPLED", "D < 2 at 19 points of (0,a) for each of the 6 orbits (a is the first positive zero)", sign_ok)
close(1, "identities exact, slope and position of the eigenvalue sampled (proved in Lemmas 1, 2, 3, 10)")

# ================================================================ direct table used by claims 2, 4, 5, 6
table = []
for aa in [0.05, 0.3, 1.0, 1.7, 2.0, 2.2, 2.7, 3.5, 5.0, 8.0, 13.0, 25.0, 60.0, 200.0, 1000.0, 1e4, 1e5]:
    for ae in [1e-4, 1e-2, 0.3, 1.0, 2.5, 3.75, 6.0, 12.0, 30.0, 100.0, 400.0]:
        EE = ae / aa
        if EE > 40:
            continue
        table.append((aa, EE) + direct(aa, peak_log(aa, EE)))
    if aa >= 200:
        for EE in [1.0, 1.875, 3.75, 8.0]:
            if aa * EE < 3e5:
                table.append((aa, EE) + direct(aa, peak_log(aa, EE)))
random.seed(20261229)
for _ in range(150):
    aa = 10 ** random.uniform(-1, 4)
    EE = min(30.0, 10 ** random.uniform(-3, 3) / aa)
    table.append((aa, EE) + direct(aa, peak_log(aa, EE)))
print("Direct integration of %d orbits done, %d of them with a >= 2." % (len(table), sum(t[0] >= 2 for t in table)))
print()

# ================================================================ claim 2
print("Claim 2. T int 1/Y < 4 sinh^2(T/2) on every orbit.")
worst = max(T * P1 / (4 * math.sinh(T / 2) ** 2) for (_, _, T, _, P1) in table)
item(2, "SAMPLED", "largest ratio on the table %.8f (tends to 1 for short periods)" % worst, worst < 1)
for eps in [1e-2, 0.5, 2.0]:
    # the extreme case of the proof, y with one jump: int e^y int e^-y = 4 sinh^2(T/2) exactly
    T = mp.mpf(eps)
    val = mp.quad(mp.exp, [0, T]) * mp.quad(lambda s: mp.exp(-s), [0, T])
    item(2, "SAMPLED", "extreme one-jump profile gives equality at T = %g" % eps, abs(val / (4 * mp.sinh(T / 2) ** 2) - 1) < mp.mpf(10) ** -30)
item(2, "CONTROL", "the same bound with factor 0.9 is rejected", worst > 0.9)
close(2, "sampled on %d orbits (proved in Lemma 4)" % len(table))

# ================================================================ claim 3
print("Claim 3. Bounds of the well function W = h g^2 and of G = sqrt(W).")
al, be, h, Z, g, W = sp.symbols("alpha beta h Z g W")
de = be - al
gg = al + be
item(3, "EXACT", "2 g g' = -(g^2/2)(g^2 + 3 delta^2 - 4 delta)",
     zero(2 * gg * (-(al ** 3 + al ** 2) - (be ** 3 - be ** 2)) + gg ** 2 / 2 * (gg ** 2 + 3 * de ** 2 - 4 * de)))
item(3, "EXACT", "d/dg [g^2(3g^2-8g+6)] = 12 g (g-1)^2 and value 1 at g = 1",
     zero(sp.diff(g ** 2 * (3 * g ** 2 - 8 * g + 6), g) - 12 * g * (g - 1) ** 2) and Fr(16, 9) * Fr(2, 3) > 1)
item(3, "EXACT", "h - [W(1+h-W/2) - h^2/2] = -Z + Z^2/2 for W = 2+h-Z",
     zero(h - ((2 + h - Z) * (1 + h - (2 + h - Z) / 2) - h ** 2 / 2) + Z - Z ** 2 / 2))
item(3, "EXACT", "series coefficients (k/2-1)/(2k)! + [k=1]/4 are 0, 0 and positive for k = 3..60",
     [Fr(k - 2, 2) / math.factorial(2 * k) + (Fr(1, 4) if k == 1 else 0) for k in (1, 2)] == [0, 0]
     and all(Fr(k - 2, 2) / math.factorial(2 * k) > 0 for k in range(3, 61)))
item(3, "EXACT", "bracket 1+2h/3-W/2 at W = 2+h/2 is 5h/12, and 25/192 < 32/225",
     zero(1 + 2 * h / 3 - (2 + h / 2) / 2 - 5 * h / 12) and Fr(25, 192) < Fr(32, 225))
bad = 0
top = mp.mpf(0)
pts = [mp.mpf(10) ** (mp.mpf(i) / 40) for i in range(-240, 161)]
for th in pts:
    hh, WW, GG, G1, ka, dl, gv, mm = well(th)
    lowb, two = 2 + hh / 2, mp.mpf(2)
    tests = [two / 3 < dl < 1, mp.mpf(1) / 2 < ka < two / 3, ka <= 1 - hh / (2 * WW), lowb < WW < 2 + hh,
             G1 > 0, G1 * hh / GG < mp.mpf(1) / 2, G1 < mp.mpf(5) / 24 * mp.sqrt(lowb),
             G1 < (1 + 1 / (2 * hh)) / (2 * mp.sqrt(lowb)), G1 < mp.mpf(4) / 15 * mp.sqrt(2)]
    bad += not all(tests)
    top = max(top, G1 / mp.sqrt(2))
item(3, "SAMPLED", "all bounds of Lemmas 5 and 6 at %d points, theta from 1e-6 to 1e4 (failures %d)" % (len(pts), bad), bad == 0)
item(3, "SAMPLED", "largest sampled G'/sqrt(2) is %s, below 4/15" % mp.nstr(top, 6), top < mp.mpf(4) / 15)
dev = 0
for th in [mp.mpf("0.01"), mp.mpf("0.7"), mp.mpf(3), mp.mpf(40)]:
    # independent value of G' from numerical differentiation in theta
    f = lambda t: mp.sqrt(4 * (t * mp.coth(t) - 1 - mp.log(t / mp.sinh(t)))) / mp.diff(lambda s: s * mp.coth(s) - 1 - mp.log(s / mp.sinh(s)), t)
    num = mp.diff(f, th) / mp.diff(lambda s: s * mp.coth(s) - 1 - mp.log(s / mp.sinh(s)), th)
    dev = max(dev, abs(num / well(th)[3] - 1))
item(3, "SAMPLED", "equation (9) against numerical differentiation, relative error %s" % mp.nstr(dev, 2), dev < mp.mpf(10) ** -12)
hh, WW = well(mp.mpf(50))[:2]
item(3, "CONTROL", "the false bound W <= 2 + 0.9 h is rejected at theta = 50", not WW <= 2 + mp.mpf("0.9") * hh)
close(3, "algebra exact, inequalities sampled (proved in Lemmas 5 and 6)")

# ================================================================ claim 4
print("Claim 4. Period bounds and (1+1/a)(T'/T)(1-T^2/(4 sinh^2(T/2))) < 9/10 for a >= 2.")
PI2 = Fr(987, 100)
item(4, "EXACT", "pi^2 < 9.87 (from pi < 3.1416) and (31/6)*9.87 < 51 < 54",
     Fr(31416, 10000) ** 2 < PI2 and mp.pi < mp.mpf("3.1416") and Fr(31, 6) * PI2 < 51)


def bernstein_positive(coeffs, lo, hi):
    """Exact positivity of sum c_i t^i on [lo,hi] from Bernstein coefficients, with subdivision."""
    n = len(coeffs) - 1
    c = [Fr(0)] * (n + 1)
    for i, ci in enumerate(coeffs):                       # substitute t = lo + (hi-lo) s
        for j in range(i + 1):
            c[j] += Fr(ci) * math.comb(i, j) * Fr(lo) ** (i - j) * (Fr(hi) - Fr(lo)) ** j
    bern = [sum(Fr(math.comb(k, j), math.comb(n, j)) * c[j] for j in range(k + 1)) for k in range(n + 1)]

    def rec(B, depth):
        if min(B) > 0:
            return True
        if B[0] <= 0 or B[-1] <= 0 or depth == 0:
            return False
        L, R, C = [B[0]], [B[-1]], B
        while len(C) > 1:
            C = [(x + y) / 2 for x, y in zip(C, C[1:])]
            L.append(C[0])
            R.append(C[-1])
        return rec(L, depth - 1) and rec(R[::-1], depth - 1)
    return rec(bern, 30)


def final_polys(theta, x0=Fr(15, 4)):
    """60 theta - S(5x - 3 theta) in cases 1 and 2 of Lemma 9, as polynomials with pi^2 replaced by 9.87."""
    z, e = sp.symbols("z e")
    R = lambda f: sp.Rational(f.numerator, f.denominator)
    t, y0, P = R(theta), R(x0), R(PI2)
    B0 = 1 / (2 * y0)
    c1 = 60 * t - sp.expand(P * z * (2 + y0 * z / 2) * (2 + y0 / 2) * (5 * B0 * (1 + z) ** 2 / z - 3 * t))
    c2 = 60 * t - sp.expand(P * (2 + e / 2) * (2 * e / y0 + e / 2) * (5 * (1 + e / y0) * (B0 + 1 / (2 * e)) - 3 * t))
    out = []
    for c, var in ((c1, z), (c2, e)):
        cf = [Fr(int(k.p), int(k.q)) for k in sp.Poly(sp.expand(c), var).all_coeffs()[::-1]]
        out.append(cf)
    return out


c1, c2 = final_polys(Fr(9, 10))
item(4, "EXACT", "case 1 polynomial positive on 0 <= 1/a <= 1/2 (Bernstein, fractions)", bernstein_positive(c1, 0, Fr(1, 2)))
item(4, "EXACT", "case 2 polynomial positive on 0 <= E <= 15/8 (Bernstein, fractions)", bernstein_positive(c2, 0, Fr(15, 8)))
item(4, "EXACT", "cases 3 and 4: (3/2)(2/15+4/15) = 3/5 and (3/2)(4/15) = 2/5 are below 9/10",
     Fr(3, 2) * (Fr(2, 15) + Fr(4, 15)) == Fr(3, 5) < Fr(9, 10) and Fr(3, 2) * Fr(4, 15) == Fr(2, 5))
item(4, "EXACT", "ratios 1/((2j+5)(2j+6)) of Lemma 8 are at most 1/30 for j = 0..200",
     all(Fr(1, (2 * j + 5) * (2 * j + 6)) <= Fr(1, 30) for j in range(201)))
item(4, "CONTROL", "the same certificate for the false target 1/2 is rejected",
     not all(bernstein_positive(cc, 0, hi) for cc, hi in zip(final_polys(Fr(1, 2)), (Fr(1, 2), Fr(15, 8)))))
ok8 = all(1 - T ** 2 / (4 * mp.sinh(T / 2) ** 2) < 5 * T ** 2 / (60 + 3 * T ** 2)
          for T in [mp.mpf(10) ** (mp.mpf(i) / 20) for i in range(-80, 61)])
item(4, "SAMPLED", "Lemma 8 at 141 values of T from 1e-4 to 1e3", ok8)
eT = eB = eS = 0.0
big = -1.0
for (aa, EE, T, tr, P1) in table:
    if EE > 40 or aa * EE > 3e4:
        continue
    T2, dT = period(aa, EE)
    eT = max(eT, abs(T2 / T - 1))
    eB = max(eB, dT / T2 / (rho(EE) + aa * rho(aa * EE)))
    eS = max(eS, T * T / (math.pi ** 2 / aa * (2 + EE / 2) * (2 + aa * EE / 2)))
    if aa >= 2:
        big = max(big, (1 + 1 / aa) * dT / T2 * (1 - T * T / (4 * math.sinh(T / 2) ** 2)))
item(4, "SAMPLED", "period formula (13) against direct integration, relative error %.1e" % eT, eT < 1e-7)
item(4, "SAMPLED", "largest (T'/T)/bound %.4f, largest T^2/S %.6f" % (eB, eS), eB < 1 and eS < 1)
item(4, "SAMPLED", "largest value of the product for a >= 2 is %.4f" % big, big < 0.9)
close(4, "final inequality exact, period bounds sampled (proved in Lemmas 7, 8, 9)")

# ================================================================ claim 5
print("Claim 5. |tr P - 2 e^{-T}| < (9/10)(1-e^{-T})^2 for every a >= 2, M > 1.")
rat = [((tr - 2 * math.exp(-T)) / math.expm1(-T) ** 2, aa, EE) for (aa, EE, T, tr, P1) in table if aa >= 2]
lo, hi = min(rat), max(rat)
item(5, "SAMPLED", "%d orbits, ratio from %.4f (a=%.4g, E=%.4g) to %.4f (a=%.4g, E=%.4g)" % ((len(rat),) + lo + hi),
     -0.9 < lo[0] and hi[0] < 0.9)
T, tr, _ = direct(20.0, math.log(35.0), K=2.0)
item(5, "CONTROL", "K = 2, a = 20, M = 35 breaks the bound (trace %.6f)" % tr, abs(tr - 2 * math.exp(-T)) > 0.9 * math.expm1(-T) ** 2)
close(5, "sampled by direct integration (proved in Sections 2 to 8)")

# ================================================================ claim 6
print("Claim 6. |tr P| < 1 + e^{-2T} at K = 1 for every a > 0, M > 1.")
gap = min((1 + math.exp(-2 * T) - abs(tr)) / math.expm1(-T) ** 2 for (_, _, T, tr, _) in table)
item(6, "SAMPLED", "%d orbits, a from 0.05 to 1e5, smallest gap/(1-e^{-T})^2 is %.4f" % (len(table), gap), gap > 0)
T, tr, _ = direct(20.0, math.log(35.0))
item(6, "SAMPLED", "published enclosure (0.22418, 0.22419) at a = 20, M = 35 reproduced: %.7f" % tr, 0.22418 < tr < 0.22419)
T, tr, _ = direct(20.0, math.log(35.0), K=2.0)
item(6, "CONTROL", "K = 2, a = 20, M = 35 is unstable: trace %.6f in (-1.12288, -1.12287)" % tr,
     -1.12288 < tr < -1.12287 and abs(tr) > 1 + math.exp(-4 * T))
T, tr, _ = direct(4.0, math.log(12.0), K=0.525)
item(6, "CONTROL", "K = 0.525, a = 4, M = 12 is unstable: trace %.6f" % tr, tr > 1 + math.exp(-1.05 * T))
close(6, "sampled by direct integration (proved in proof.md from Lemma 1 and claim 5)")

allok = all(all(x) for x in results.values()) and sorted(results) == [1, 2, 3, 4, 5, 6]
print("ALL CLAIMS PASS" if allok else "SOME CLAIM FAILED")
sys.exit(0 if allok else 1)
E
cd out; time timeout 600 python3 -I verify.py > ../runs/v.log 2>&1; echo exit $?; tail -75 ../runs/v.log | cut -c1-190
````

### TOOL RESULT  2026-12-29T22:07:23

````
real	0m1.655s
user	0m1.563s
sys	0m0.091s
exit 1
Claim 1. Periodic string, exact eigenvalue a, slope identity, energy identity for a <= 2.
  [ok] EXACT    with p = Y u the system is u' = b q/Y, q' = -XY u
  [ok] EXACT    phi = (a(1-Y), X-1) solves the system at lambda = a
  [ok] EXACT    psi = (xi, 1+eta) solves the system at lambda = a, using (6)
  [ok] EXACT    Wronskian of phi and psi is -a
  [ok] EXACT    (X-1)^2/Y + a X - a/Y is an exact derivative
  [ok] EXACT    energy identity for a <= 2
Traceback (most recent call last):
  File "/WORK/PC-9014192/out/verify.py", line 179, in <module>
    sign_ok &= direct(aa, lm, b=aa * j / 20)[1] * math.exp(T) < 2
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9014192/out/verify.py", line 78, in direct
    s2 = solve_ivp(f, (s1.t[-1], 1e5), s1.y[:, -1], events=[down], **opt)
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/integrate/_ivp/ivp.py", line 655, in solve_ivp
    message = solver.step()
              ^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/integrate/_ivp/base.py", line 197, in step
    success, message = self._step_impl()
                       ^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/integrate/_ivp/rk.py", line 144, in _step_impl
    y_new, f_new = rk_step(self.fun, t, y, self.f, h, self.A,
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/integrate/_ivp/rk.py", line 67, in rk_step
    f_new = fun(t + h, y_new)
            ^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/integrate/_ivp/base.py", line 154, in fun
    return self.fun_single(t, y)
           ^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/integrate/_ivp/base.py", line 23, in fun_wrapped
    return np.asarray(fun(t, y), dtype=dtype)
                      ^^^^^^^^^
  File "/WORK/PC-9014192/out/verify.py", line 62, in f
    X, Y = math.exp(z[0]), math.exp(z[1])
           ^^^^^^^^^^^^^^
OverflowError: math range error
````

## ASSISTANT  2026-12-29T22:07:27

The overflow comes only from trial Runge-Kutta stages that overshoot. I'll clamp the exponent there, since the step gets rejected anyway, and assert that accepted states never reach the clamp.

### TOOL CALL Bash  2026-12-29T22:07:30

````
command:
cd /WORK/PC-9014192/out; python3 -I - <<'E'
s=open('verify.py').read()
s=s.replace("""        X, Y = math.exp(z[0]), math.exp(z[1])
        return [a * math.expm1(z[1]), -math.expm1(z[0]),""","""        # trial stages of rejected steps can overshoot, accepted states are checked below to stay under the cap
        x, y = min(z[0], CAP), min(max(z[1], -CAP), CAP)
        X, Y = math.exp(x), math.exp(y)
        return [a * math.expm1(y), -math.expm1(x),""")
s=s.replace("def direct(a, logM","CAP = 60.0\n\n\ndef direct(a, logM")
s=s.replace("""        raise RuntimeError("orbit not closed")""","""        raise RuntimeError("orbit not closed")
    if max(s1.y[0].max(), s2.y[0].max(), abs(s1.y[1]).max(), abs(s2.y[1]).max()) > CAP - 5:
        raise RuntimeError("cap reached")""")
open('verify.py','w').write(s)
E
time timeout 600 python3 -I verify.py > ../runs/v.log 2>&1; echo exit $?; tail -70 ../runs/v.log | cut -c1-190
````

### TOOL RESULT  2026-12-29T22:07:38

````
real	0m7.829s
user	0m7.734s
sys	0m0.087s
exit 0
Claim 1. Periodic string, exact eigenvalue a, slope identity, energy identity for a <= 2.
  [ok] EXACT    with p = Y u the system is u' = b q/Y, q' = -XY u
  [ok] EXACT    phi = (a(1-Y), X-1) solves the system at lambda = a
  [ok] EXACT    psi = (xi, 1+eta) solves the system at lambda = a, using (6)
  [ok] EXACT    Wronskian of phi and psi is -a
  [ok] EXACT    (X-1)^2/Y + a X - a/Y is an exact derivative
  [ok] EXACT    energy identity for a <= 2
  [ok] SAMPLED  D(a) = 2 at 6 orbits, error/e^T 7.6e-14
  [ok] SAMPLED  D'(a) = T'(E)(int 1/Y - T) at 6 orbits, relative error 1.0e-08
  [ok] SAMPLED  D < 2 at 19 points of (0,a) for each of the 6 orbits (a is the first positive zero)
CLAIM 1: PASS  identities exact, slope and position of the eigenvalue sampled (proved in Lemmas 1, 2, 3, 10)

Direct integration of 329 orbits done, 250 of them with a >= 2.

Claim 2. T int 1/Y < 4 sinh^2(T/2) on every orbit.
  [ok] SAMPLED  largest ratio on the table 0.99997995 (tends to 1 for short periods)
  [ok] SAMPLED  extreme one-jump profile gives equality at T = 0.01
  [ok] SAMPLED  extreme one-jump profile gives equality at T = 0.5
  [ok] SAMPLED  extreme one-jump profile gives equality at T = 2
  [ok] CONTROL  the same bound with factor 0.9 is rejected
CLAIM 2: PASS  sampled on 329 orbits (proved in Lemma 4)

Claim 3. Bounds of the well function W = h g^2 and of G = sqrt(W).
  [ok] EXACT    2 g g' = -(g^2/2)(g^2 + 3 delta^2 - 4 delta)
  [ok] EXACT    d/dg [g^2(3g^2-8g+6)] = 12 g (g-1)^2 and value 1 at g = 1
  [ok] EXACT    h - [W(1+h-W/2) - h^2/2] = -Z + Z^2/2 for W = 2+h-Z
  [ok] EXACT    series coefficients (k/2-1)/(2k)! + [k=1]/4 are 0, 0 and positive for k = 3..60
  [ok] EXACT    bracket 1+2h/3-W/2 at W = 2+h/2 is 5h/12, and 25/192 < 32/225
  [ok] SAMPLED  all bounds of Lemmas 5 and 6 at 401 points, theta from 1e-6 to 1e4 (failures 0)
  [ok] SAMPLED  largest sampled G'/sqrt(2) is 0.171666, below 4/15
  [ok] SAMPLED  equation (9) against numerical differentiation, relative error 3.0e-48
  [ok] CONTROL  the false bound W <= 2 + 0.9 h is rejected at theta = 50
CLAIM 3: PASS  algebra exact, inequalities sampled (proved in Lemmas 5 and 6)

Claim 4. Period bounds and (1+1/a)(T'/T)(1-T^2/(4 sinh^2(T/2))) < 9/10 for a >= 2.
  [ok] EXACT    pi^2 < 9.87 (from pi < 3.1416) and (31/6)*9.87 < 51 < 54
  [ok] EXACT    case 1 polynomial positive on 0 <= 1/a <= 1/2 (Bernstein, fractions)
  [ok] EXACT    case 2 polynomial positive on 0 <= E <= 15/8 (Bernstein, fractions)
  [ok] EXACT    cases 3 and 4: (3/2)(2/15+4/15) = 3/5 and (3/2)(4/15) = 2/5 are below 9/10
  [ok] EXACT    ratios 1/((2j+5)(2j+6)) of Lemma 8 are at most 1/30 for j = 0..200
  [ok] CONTROL  the same certificate for the false target 1/2 is rejected
  [ok] SAMPLED  Lemma 8 at 141 values of T from 1e-4 to 1e3
  [ok] SAMPLED  period formula (13) against direct integration, relative error 2.2e-12
  [ok] SAMPLED  largest (T'/T)/bound 0.9812, largest T^2/S 0.999992
  [ok] SAMPLED  largest value of the product for a >= 2 is 0.3559
CLAIM 4: PASS  final inequality exact, period bounds sampled (proved in Lemmas 7, 8, 9)

Claim 5. |tr P - 2 e^{-T}| < (9/10)(1-e^{-T})^2 for every a >= 2, M > 1.
  [ok] SAMPLED  250 orbits, ratio from -0.0249 (a=3.5, E=2.857e-05) to 0.3314 (a=1e+05, E=0.004)
  [ok] CONTROL  K = 2, a = 20, M = 35 breaks the bound (trace -1.122873)
CLAIM 5: PASS  sampled by direct integration (proved in Sections 2 to 8)

Claim 6. |tr P| < 1 + e^{-2T} at K = 1 for every a > 0, M > 1.
  [ok] SAMPLED  329 orbits, a from 0.05 to 1e5, smallest gap/(1-e^{-T})^2 is 0.6686
  [ok] SAMPLED  published enclosure (0.22418, 0.22419) at a = 20, M = 35 reproduced: 0.2241831
  [ok] CONTROL  K = 2, a = 20, M = 35 is unstable: trace -1.122873 in (-1.12288, -1.12287)
  [ok] CONTROL  K = 0.525, a = 4, M = 12 is unstable: trace 1.402432
CLAIM 6: PASS  sampled by direct integration (proved in proof.md from Lemma 1 and claim 5)

ALL CLAIMS PASS
````

### TOOL CALL Bash  2026-12-29T22:08:24

````
command:
cd /WORK/PC-9014192/out; python3 -I - <<'E'
s=open('verify.py').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rep("     -0.9 < lo[0] and hi[0] < 0.9)","     -0.9 < lo[0] and hi[0] < 0.9)\nitem(5, \"SAMPLED\", \"all sampled ratios lie in (-0.025, 0.332)\", -0.025 < lo[0] and hi[0] < 0.332)")
rep('is %.4f" % (len(table), gap), gap > 0)','is %.4f, above 0.668" % (len(table), gap), gap > 0.668)')
rep('for a >= 2 is %.4f" % big, big < 0.9)','for a >= 2 is %.4f, below 0.356" % big, big < 0.356)')
rep("""ph = (a * (1 - Y), X - 1)
""","""Kc, dd, vv = sp.symbols("K dd vv")
# half differences: theta-equation gives v_t = -v/Y - (X/Y) d, stress equation gives (d+bv)_t = -(a+2K)(X/Y) d
vt = -v / Y - X / Y * d
dt = -(a + 2 * Kc) * X / Y * d - b * vt
item(1, "EXACT", "original pair in the clock ds = dt/Y gives d' = -(2K-1)X d + b v, v' = -X d - v",
     zero(Y * dt + (2 * Kc - 1) * X * d - b * v) and zero(Y * vt + X * d + v))
ph = (a * (1 - Y), X - 1)
""")
s=s.replace('Kc, dd, vv = sp.symbols("K dd vv")','Kc = sp.Symbol("K")')
open('verify.py','w').write(s)
p=open('proof.md').read()
a="**Theorem.**"
assert p.count(a)==1
p=p.replace(a,"""Where this system comes from. The pair of sliders obeys $\\dot\\theta_i=1-V_i\\theta_i$ and $\\frac d{dt}(\\log V_i+b\\log\\theta_i)=a(1-V_i)+K(V_j-V_i)$. Linearize at the synchronous orbit with $V=X/Y$, $\\theta=Y$, and let $d,v$ be the half differences of the variations of $\\log V_i,\\log\\theta_i$. Then $\\frac{dv}{dt}=-\\frac vY-\\frac XYd$ and $\\frac{d}{dt}(d+bv)=-(a+2K)\\frac XYd$. With $ds=dt/Y$ this is $v'=-Xd-v$ and $d'=-(2K-1)Xd+bv$, which is the system above at $K=1$.

**Theorem.**""")
open('proof.md','w').write(p)
E
python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -E 'CLAIM|FAILED|ALL|0.332|0.668|0.356|original' check_output.txt
cat > README.md <<'E'
# Unit coupling stabilizes every synchronous critical cycle of two aging-law sliders

**Result.** The answer to the question is yes. At $K=1$, for every $a>0$ and every $M>1$, $|\operatorname{tr}P|<1+e^{-2T}$. Both transverse multipliers lie strictly inside the unit disk. For $a\ge2$ there is a uniform bound:
$|\operatorname{tr}P-2e^{-T}|<\frac9{10}(1-e^{-T})^2$.

The full proof is in `proof.md`. It covers all amplitudes and all joint limits of the two parameters.

## Idea of the proof

1. The transverse system is a periodic string $u'=\lambda q/Y$, $q'=-XYu$ at $\lambda=a+1$, and $\operatorname{tr}P=e^{-T}D(a+1)$ with $D$ the discriminant.
2. At $\lambda=a$ the string has two explicit solutions, and one is the energy variation of the orbit. This gives $D(a)=2$ and $D'(a)=T'(E)(\int 1/Y-T)$.
3. The period increases with the energy $E$, with an explicit upper bound for $T'/T$. So $a$ is the first positive zero of $D-2$.
4. A convexity argument gives $T\int 1/Y<4\sinh^2(T/2)$.
5. The product formula for $D-2$ then bounds $D(a+1)-2$ on both sides when $a\ge2$. For $a\le2$ the known energy argument is enough.

## Claims

1. Reduction to the periodic string. $D(a)=2$, $D'(a)=T'(E)(\int_0^T ds/Y-T)>0$, and $a$ is the first positive zero of $D-2$. The energy identity settles $a\le2$ (this last part is known).
2. $T\int_0^Tds/Y<4\sinh^2(T/2)$ on every orbit.
3. For $F(u)=u-1-\log u$ and $W(h)=h\,(d\log(u_+/u_-)/dh)^2$: $2+h/2\le W\le2+h$, $W$ increases, and $(\sqrt W)'<\frac{4\sqrt2}{15}$.
4. For $a\ge2$: $(1+\frac1a)\frac{T'(E)}{T}\bigl(1-\frac{T^2}{4\sinh^2(T/2)}\bigr)<\frac9{10}$.
5. For $a\ge2$, $M>1$: $|\operatorname{tr}P-2e^{-T}|<\frac9{10}(1-e^{-T})^2$.
6. For $a>0$, $M>1$: $|\operatorname{tr}P|<1+e^{-2T}$. This is the full question.

All six are proved in `proof.md`.

## How to reproduce

`python3 -I verify.py` (numpy, scipy, sympy, mpmath, about 10 seconds). The output is stored in `check_output.txt`.

What the program shows. Lines marked EXACT check algebraic steps of the proof symbolically or in fractions, including the final polynomial inequality of claim 4. Lines marked SAMPLED test the proved statements in floating point at finitely many orbits. They are not a proof for the continuum. Lines marked CONTROL feed wrong inputs that must be rejected. The direct integration uses nothing from the proof. On 329 orbits with $a$ from 0.05 to 100000, the ratio $(\operatorname{tr}P-2e^{-T})/(1-e^{-T})^2$ for $a\ge2$ stayed between $-0.025$ and $0.332$.

## Closest earlier result

The proposal note that posed the question (https://github.com/DelicateNorman/aging-slider-resonances, version b131c5f7) proves stability at $K=1$ for $a\le2$, for fixed $a$ at small and at large amplitude, and for $M=aE$ with fixed $E$ as $a$ grows. It says: "The universal assertion at K = 1 remains open here." It also has the exact solution $e^{-s}(a(1-Y),X-1)$ of the equation with $b$ replaced by $a$. New here are the second solution and the slope identity, the position of $a$ in the spectrum, the bounds of claims 2 to 4, and the uniform statement for all $a$ and $M$. That the period increases with the energy is a known theorem (Waldvogel 1986, Rothe 1985, both seen only as references). It is proved again here in the explicit form that is needed.

## What stays open

Nothing of the stated question. The constant $9/10$ is not optimal. The uniform bound is proved only for $a\ge2$. Nonlinear basins, inertia, other couplings and more than two sliders are not treated.
E
python3 -I - <<'E'
import json,re
s=open('sources.md').read().replace("\n- arXiv 2104","\n- arXiv 2611.29524 (https://arxiv.org/abs/2611.29524), abstract only.\n  Taken: nothing. It treats a single three-dimensional competitive system, not two coupled patches.\n- arXiv 2104")
open('sources.md','w').write(s)
src=[
"Proposal note and README, Does unit coupling stabilize every synchronous critical cycle of two aging-law sliders, https://github.com/DelicateNorman/aging-slider-resonances (version b131c5f7), the exact question, the energy argument for a at most 2, the exact solution at b replaced by a, the regions already covered",
"R. Ortega, Variations on Lyapunov's stability criterion and periodic prey-predator systems, Electronic Research Archive 29 (2021) 3995, https://www.aimspress.com/aimspress-data/era/2021/6/PDF/1935-9179_2021_6_3995.pdf, Proposition 2, a sufficient criterion for the same class of linear systems whose hypothesis fails here",
"arXiv 2310.10926, https://arxiv.org/abs/2310.10926, Theorem 2.3, a decreasing period function gives instability of synchronous solutions for weak coupling",
"Jansen and de Roos, The role of space in reducing predator-prey cycles (2000), https://staff.fnwi.uva.nl/a.m.deroos/downloads/pdf_pubs/world/JansenDeRoos2000.pdf, numerical multipliers of two coupled Lotka-Volterra patches",
"arXiv q-bio/0612021, https://arxiv.org/abs/q-bio/0612021, background on synchronous orbits of two Lotka-Volterra patches",
"arXiv 2501.07560, https://arxiv.org/abs/2501.07560, introduction, overview of stability criteria for periodic Lotka-Volterra systems",
"arXiv 0911.1019, https://arxiv.org/abs/0911.1019, Theorems 4.5 and 4.8, Lyapunov inequalities at higher eigenvalues, background",
"arXiv 2612.11835, https://arxiv.org/abs/2612.11835, introduction and references, background on monotone period functions and the reference to Waldvogel (1986)"]
r=dict([setup field],claim="full solution",
title="Yes: at K=1 every synchronous critical cycle is transversally stable, for all a>0 and M>1",
open_part="The whole question at K=1: whether |tr P| < 1+e^{-2T} for every a>0 and every M>1, including intermediate amplitudes and joint limits.",
builds_on="None",
result=r"The answer is yes. For every $a>0$ and every $M>1$, $|\mathrm{tr} P| < 1+e^{-2T}$ at $K=1$, so both transverse multipliers have modulus strictly below one. For $a \ge 2$ a stronger uniform bound holds: $|\mathrm{tr} P - 2e^{-T}| < (9/10)(1-e^{-T})^2$. The proof writes $\mathrm{tr} P = e^{-T}D(a+1)$, where $D(\lambda)$ is the discriminant of the periodic string $u'=\lambda q/Y$, $q'=-XYu$. At $\lambda=a$ two explicit solutions give $D(a)=2$ and $D'(a)=T'(E)(\int_0^T ds/Y - T)>0$, where $aE$ is the value of the first integral, and $a$ is the first positive zero of $D-2$. A convexity argument gives $T\int_0^T ds/Y < 4\sinh^2(T/2)$. Together with explicit bounds for the period and its derivative, the product formula for $D-2$ then controls $D(a+1)$ for all $a \ge 2$ and all amplitudes. For $a \le 2$ the energy argument of the proposal note is used.",
checker_note="The algebra and the final polynomial inequality are checked exactly (sympy and fractions). The analytic inequalities and the trace bound itself are proved in proof.md and only sampled by the program, on 329 directly integrated orbits with a from 0.05 to 100000, with wrong inputs rejected as controls.",
sources=src,
software="Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0, mpmath 1.4.1",
notes=["Method: periodic string, exact first eigenvalue a, slope of the discriminant through the period function, convexity bound, product formula.",
"Hypotheses: K=1, two identical quasistatic sliders with the aging law at critical stiffness, a>0, M>1. Linear stability transverse to synchrony only.",
"Nothing of the stated question stays open. The constant 9/10 is not optimal and the uniform bound is proved only for a at least 2.",
"Closest earlier result: the proposal note (version b131c5f7), stable at K=1 for a at most 2, for fixed a at small and large amplitude, and for M=aE with E fixed as a grows. It leaves the universal statement open.",
"New beyond it: the slope identity, the position of a as first positive zero, the bound on the product of the integrals of Y and 1/Y, explicit period bounds, and the uniform theorem in both parameters.",
"Known ingredients: the energy argument for a at most 2 and the exact solution at b replaced by a (proposal note), and that the period increases with energy (Waldvogel 1986, Rothe 1985, seen only as references, proved again here)."],
[setup field])
assert len(r["title"])<=110
json.dump(r,open('summary.json','w'),indent=1)
E
cat >> log.md <<E
- $(date -u '+%Y-%m-%d %H:%M') UTC. Complete proof found on the first route. The well function of the period formula obeys an exact first order equation, which gives all needed bounds by hand. High-precision tests at 4000 random points and direct integration agree.
- $(date -u '+%Y-%m-%d %H:%M') UTC. Prior-work search repeated (public issues, citing papers, theses, personal pages and Zenodo, the general theorem). No public proof of the statement found. The proposal repository has no new commit.
- $(date -u '+%Y-%m-%d %H:%M') UTC. Proof, checker and result files written. The checker passes all six claims.
E
sed -i 's/ - 2026-12-29 21:40.*//' log.md
grep -n ';' README.md log.md sources.md proof.md summary.json; grep -nE 'notes_plan\.md|brief|notes_literature\.md|list_issues\.py|[setup file]' *.md summary.json verify.py; ls -la; date -u; python3 -I /TOOLS/list_issues.py PC-9014192; python3 -I /TOOLS/list_issues.py PC-9014192 --comments 14192 | head -5
````

### TOOL RESULT  2026-12-29T22:08:33

````
exit 0
  [ok] EXACT    original pair in the clock ds = dt/Y gives d' = -(2K-1)X d + b v, v' = -X d - v
CLAIM 1: PASS  identities exact, slope and position of the eigenvalue sampled (proved in Lemmas 1, 2, 3, 10)
CLAIM 2: PASS  sampled on 329 orbits (proved in Lemma 4)
CLAIM 3: PASS  algebra exact, inequalities sampled (proved in Lemmas 5 and 6)
  [ok] SAMPLED  largest value of the product for a >= 2 is 0.3559, below 0.356
CLAIM 4: PASS  final inequality exact, period bounds sampled (proved in Lemmas 7, 8, 9)
  [ok] SAMPLED  all sampled ratios lie in (-0.025, 0.332)
CLAIM 5: PASS  sampled by direct integration (proved in Sections 2 to 8)
  [ok] SAMPLED  329 orbits, a from 0.05 to 1e5, smallest gap/(1-e^{-T})^2 is 0.6686, above 0.668
CLAIM 6: PASS  sampled by direct integration (proved in proof.md from Lemma 1 and claim 5)
ALL CLAIMS PASS
total 80
drwxrwxr-x 2 user user  4096 Dec 29 22:08 .
drwxrwxr-x 8 user user  4096 Dec 29 22:03 ..
-rw-rw-r-- 1 user user  3499 Dec 29 22:08 README.md
-rw-rw-r-- 1 user user  4111 Dec 29 22:08 check_output.txt
-rw-rw-r-- 1 user user  1585 Dec 29 22:08 log.md
-rw-rw-r-- 1 user user 22435 Dec 29 22:08 proof.md
-rw-rw-r-- 1 user user  4372 Dec 29 22:08 summary.json
-rw-rw-r-- 1 user user  2528 Dec 29 22:08 sources.md
-rw-rw-r-- 1 user user 18184 Dec 29 22:08 verify.py
Tue Dec 29 22:08:32 UTC 2026
0 issue(s) name PC-9014192
0 issue(s) name PC-9014192
````

### TOOL CALL Bash  2026-12-29T22:08:46

````
command:
cd /WORK/PC-9014192/out; sed -i 's/On 329 orbits with \$a\$ from 0.05 to 100000, the ratio \(.*\) for \$a\\ge2\$ stayed/On 250 orbits with $a$ from 2 to 100000, the ratio \1 stayed/' README.md; grep -n '250 orbits' README.md | cut -c1-900 | tail -c 330; python3 -I -c "import json;d=json.load(open('summary.json'));print(list(d),len(d['title']))"; sed -n '/^\*Case 1/,/^\*Case 3/p' proof.md | head -20; cat >> ../notes.md <<'E'
## Self-review (22:10 UTC)
- Direction of bounds: pi^2<9.87 is an upper bound and only multiplies S (upper bound needed). 4/15 upper for G'/sqrt2, sup is 0.1717. S upper for T^2, Theta bound increasing in T^2. No float constant enters the proof.
- Printed numbers: 0.332, -0.025, 0.668, 0.356 are outward and are the PASS conditions.
- PASS: each claim line says what is exact, what is sampled, and which lemma proves it.
- Ends of ranges: th 1e-6..1e4, T 1e-4..1e3, a=2 exactly (Case I gives 3/4), a=1e5, aE 1e-4..3e5, z->0 and E->0 in Lemma 9 give 50.995<54.
- Model: derived again from the original pair, trace enclosures of the proposal reproduced at K=1 and K=2.
- Claim type: full question, all a>0, M>1. Uniform bound only a>=2, said so.
- Closest earlier result named: proposal note.
- Final issue check 22:08 UTC: nobody has posted a solution.
E
````

### TOOL RESULT  2026-12-29T22:08:46

````
in floating point at finitely many orbits. They are not a proof for the continuum. Lines marked CONTROL feed wrong inputs that must be rejected. The direct integration uses nothing from the proof. On 250 orbits with $a$ from 2 to 100000, the ratio $(\operatorname{tr}P-2e^{-T})/(1-e^{-T})^2$ stayed between $-0.025$ and $0.332$.
['claim', 'title', 'open_part', 'builds_on', 'result', 'checker_note', 'sources', 'software', 'notes'] 89
*Case 1: $aE\le\frac{15}4$.* Then $E\le\frac{15}8$ and $B=\frac2{15}(1+a)$, $x=\frac2{15}\frac{(1+z)^2}z$. If $5x\le\frac{27}{10}$, (B) is clear. Otherwise the left side of (B) increases with $E$ at fixed $a$, so we may insert $aE=\frac{15}4$, which gives $S\le\frac{31}8\pi^2z(2+\frac{15}8z)$. Then
$$S\Bigl(5x-\frac{27}{10}\Bigr)\le\frac{31}8\pi^2\Bigl(2+\frac{15}8z\Bigr)\Bigl(\frac23(1+z)^2-\frac{27}{10}z\Bigr).$$
As $z^2\le\frac z2$, the last bracket is at most $\frac23-\frac{31}{30}z$. The product of the two brackets is then at most $\frac43+\bigl(\frac54-\frac{31}{15}\bigr)z-\frac{31}{16}z^2\le\frac43$. So the bound is $\frac{31}6\pi^2<51<54$.

*Case 2: $aE\ge\frac{15}4$ and $E\le\frac{15}8$.* Then $B=\frac2{15}+\frac1{2E}$ and $z\le\frac{4E}{15}\le\frac12$. Again only $5x>\frac{27}{10}$ matters. Both $S=\pi^2(2+\frac E2)(2z+\frac E2)$ and $x$ increase with $z$ at fixed $E$, so we may insert $z=\frac{4E}{15}$. Then $S=\frac{31}{30}\pi^2E(2+\frac E2)$ and
$$E\Bigl(5x-\frac{27}{10}\Bigr)=E\Bigl(\Bigl(1+\frac{4E}{15}\Bigr)\Bigl(\frac23+\frac5{2E}\Bigr)-\frac{27}{10}\Bigr)=\frac52-\frac{41}{30}E+\frac8{45}E^2\le\frac52-\frac{31}{30}E ,$$
since $E\le\frac{15}8$. The product with $2+\frac E2$ is at most $5+\bigl(\frac54-\frac{31}{15}\bigr)E-\frac{31}{60}E^2\le5$. So the left side of (B) is at most $\frac{31}6\pi^2<51<54$.

*Case 3: $\frac{15}8\le E\le\frac{15}4$.* Then $aE\ge\frac{15}4$, $B=\frac2{15}+\frac1{2E}\le\frac25$ and $x\le\frac32\cdot\frac25=\frac35$. So (A) holds.
````

## ASSISTANT  2026-12-29T22:08:48

Done.

## USER  2026-12-29T22:16:58

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-29T22:17:01

````
command:
cd /WORK/PC-9014192; date -u; wc notes_review.md; cat notes_review.md; ls -la out; python3 -I /TOOLS/list_issues.py PC-9014192 | head; python3 -I /TOOLS/list_issues.py PC-9014192 --comments 14192 | tail -c 1500
````

### TOOL RESULT  2026-12-29T22:17:02

````
Tue Dec 29 22:17:01 UTC 2026
  76 1523 9407 notes_review.md
[setup line removed]
Closest earlier result: Proposal note of the question itself, github.com/DelicateNorman/aging-slider-resonances at b131c5f7 (proof.md "What we can prove" and "Energy", README line 7): K=1 stable for a<=2, for fixed a at small and large M, and for M=aE with E fixed as a grows. README: "The universal assertion at K = 1 remains open here."
[setup line removed]

# Review report, PC-9014192 (pending proposal #14192)

Review done 2026-12-29, 22:08 to 22:17 UTC.

## Does it settle the whole question?

| Part of the question (input/problem.json) | Status | Claim that settles it |
|---|---|---|
| At K=1 (r=1), for every a>0 and every M>1, both eigenvalues of P have modulus strictly below one. Prove or disprove. | settled (proved) | Theorem part 1. Lemma 1 for 0<a<=2, Section 8 for a>=2. |
| Equivalent form: is abs(tr P) < 1+e^{-2T} always true, with det P = e^{-2T}? | settled | Section 1 (the 2x2 criterion) and Theorem part 1. |
| Equality counts as a counterexample. | settled | The inequality is strict. For a>=2 there is a margin (1/10)(1-e^{-T})^2. For a<=2 the contraction is strict. |
| No uniform gap required. Linear transverse stability only. | respected | Nothing more is claimed. |

No narrowing found. Same system (d'=-Xd+bv, v'=-Xd-v, b=1+a), same clock s, same orbit family (X(0),Y(0))=(M,1), all a>0, all M>1, no "for large", no extra hypothesis. Part 2 of the theorem (uniform 9/10 bound) is stated only for a>=2 and the text says so. "Full solution" is the right type.

## What I checked and how

### 1. Statement
The transverse system in proof.md Section 0 is the one in the question at r=1. I rederived the reduction d=e^{-s}p, v=e^{-s}q, p=Yu by hand: u'=b q/Y, q'=-XY u, tr P = e^{-T} D(a+1). Correct.

### 2. Proof, line by line (all by hand, then numerically with my own code in ref/)
- Lemma 1 (a<=2 energy identity). Rederived. Correct. Agrees with the proposal note ("Energy" section, read in dl/note/proof.md lines 66-73).
- Lemma 2 (D entire of order <=1/2, zeros of D-2 real and >=0, D'(0)=-T P1, Hadamard product). Rederived the integration by parts and the second Dyson term. Correct.
- Lemma 3 (phi, psi at lambda=a, Wronskian -a, monodromy [[1,T'],[0,1]], D'(a)=T'(P1-T), int (X-1)^2/Y = a(P1-T)). Rederived each line including the sign in (7). Correct. My numbers (ref/mine.py, DOP853, finite differences in lambda and E): D(a)-2 between 1e-14 and 7e-10. D'(a) vs T'(P1-T): 58.2539 vs 58.2539 (a=0.5,M=3), 13.1002 vs 13.1002 (a=20,M=35), 0.0158866 vs 0.0158866 (a=200,M=3), 912.662 vs 912.662 (a=4,M=25).
- Lemma 4 (T P1 < 4 sinh^2(T/2)). The sawtooth representation and Jensen step are correct, strictness is argued correctly. My c/H values: 0.011 to 0.985 on nine orbits, all below 1.
- Lemma 5 (u+- = theta coth theta +- theta, 2/3<delta<1, the equation hW'=W(1-W/2+h kappa), kappa<=1-h/(2W)). Rederived all algebra, including the series with vanishing k=1,2 terms and g^2(3g^2-8g+6) with derivative 12g(g-1)^2. Correct. My test (ref/well.py, mpmath 50 digits, Lambert W branches, independent of the theta parametrization used by the checker): 105 points h from 1e-8 to 1e5, zero failures. delta in (0.66666667, 0.99999). Smallest slack of the last bound in (9) is 2e-15 at h=1e5. This is expected (the slack is of third order in g-1) and the bound is proved, not numerical.
- Lemma 6 (2+h/2 <= W <= 2+h, G'>0, hG'/G<1/2, G'<=5 sqrt3/24 < 4 sqrt2/15). Rederived. Correct. My largest sampled G' is 0.2427, bound 0.3608.
- Lemma 7 (period formula (13), T'/T <= rho(E)+a rho(aE), T^2 <= S). The Hamiltonian area argument, the Chebyshev step and Cauchy-Schwarz are correct. My numbers: formula (13) by tanh-sinh gives T=5.71596037, 4.17880056, 0.478314726 against direct integration 5.715960, 4.178801, 0.478315. T'/T vs bound: 0.2219 vs 0.4382, 0.3354 vs 0.4618, 15.94 vs 26.8. T^2/S: 0.790, 0.744, 0.945.
- Lemma 8. Series argument correct.
-
[... 6018 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T22:17:16

````
command:
cd /WORK/PC-9014192; T=/TOOLS; python3 -I $T/read_paper.py 2612.11835 --grep Waldvogel | cut -c1-500 | head -20; python3 -I $T/read_paper.py 2612.11835 --grep Rothe | cut -c1-500 | head -20
mkdir -p dl/recheck; UA='Mozilla/5.0 (compatible; generic-research-client)'
curl -s -m 30 -A "$UA" https://api.github.com/repos/DelicateNorman/aging-slider-resonances/commits > dl/recheck/commits.json
curl -s -m 30 -A "$UA" 'https://api.github.com/users/DelicateNorman/repos?sort=pushed&per_page=100' > dl/recheck/repos.json
curl -s -m 30 -A "$UA" 'https://api.github.com/search/issues?q=%22aging-law%22+slider+coupling' > dl/recheck/issues.json
curl -s -m 30 -A "$UA" 'https://api.github.com/search/repositories?q=aging+slider+in:name,description,readme&sort=updated' > dl/recheck/rs.json
python3 -I - <<'E'
import json
def L(n): return json.load(open('dl/recheck/'+n))
c=L('commits.json'); print([(x['sha'][:8],x['commit']['author']['date']) for x in c] if isinstance(c,list) else c)
r=L('repos.json'); print(len(r)); [print(x['name'],x['pushed_at'],(x['description'] or '')[:90]) for x in (r[:25] if isinstance(r,list) else [])]
i=L('issues.json'); print(i.get('total_count'),[(x['number'],x['title'][:90],x['repository_url'][-40:]) for x in i.get('items',[])[:10]])
s=L('rs.json'); print(s.get('total_count'),[(x['full_name'],x['pushed_at']) for x in s.get('items',[])[:8]])
E
grep -n 'Waldvogel' out/*; grep -n 'pi^2<9.87\|\\pi^2<9' out/proof.md; grep -n 'Small \$E\$' out/proof.md; grep -n '3.1416' out/verify.py; date -u
````

### TOOL RESULT  2026-12-29T22:17:20

````
1337: J. Waldvogel, The period in the Lotka-Volterra system is monotonic, J. Math. Anal. Appl. (1986), 114 : 178-184.
 1317: F. Rothe, The periods of the Volterra-Lotka system, J. Reine Angew. Math. (1985), 355 : 129-138.
[('b131c5f7', '2026-12-29T20:49:17Z')]
100
spring-pulse-transfer 2026-12-29T22:10:21Z 
lens-rings-uniform-splits 2026-12-29T22:09:02Z 
random-chain-conductance 2026-12-29T22:05:45Z 
condensate-wall-endpoints 2026-12-29T21:56:06Z Strong segregation in a binary condensate: two energy terms and the hard-wall endpoint que
magnetic-wall-stripes 2026-12-29T21:53:18Z 
tunable-point-trap 2026-12-29T21:51:56Z 
vacancy-overlap-prefactor 2026-12-29T21:50:04Z 
embedded-string-grid-waves 2026-12-29T21:36:51Z 
single-file-current-persistence 2026-12-29T21:36:10Z 
thermal-extrema-spacing 2026-12-29T21:33:11Z Thermal phase curves of a circular exoplanet: global extrema, wavelength and rapid transpo
dicke-schmidt-gap 2026-12-29T21:30:21Z 
dielectric-force-sign 2026-12-29T21:28:09Z 
cyclic-telescope-optimum 2026-12-29T21:18:09Z 
vacancy-overlap 2026-12-29T21:13:09Z 
monotone-beam-loading 2026-12-29T21:08:53Z 
two-band-franck-condon 2026-12-29T21:08:14Z Two-band Franck-Condon spectra: real dimension bounds and an exact ambiguity for eight mod
random-ising-orthogonality 2026-12-29T21:03:42Z 
sampled-active-irreversibility 2026-12-29T21:01:11Z 
michelson-frequency-repair 2026-12-29T20:58:27Z 
aging-slider-resonances 2026-12-29T20:50:21Z Transverse stability of synchronous critical slip cycles: pulse limit and interval certifi
thomas-round-trip 2026-12-29T20:49:44Z 
tensor-interaction-spectrum 2026-12-29T20:44:53Z 
bipolar-coronae-above-half 2026-12-29T20:38:09Z 
dirac-wire-transmission 2026-12-29T20:29:57Z 
heave-escaping-frequency 2026-12-29T20:25:01Z 
3 [(14192, '[Newly posed problem] Does unit coupling stabilize every synchronous critical cycle of two', 'repos/OpenRSI-Foundation/physics-commons'), (1454, 'MS-SOROK-G4-HQ ↔ LS-SOROK-G4-HQ — continuing coordination channel', 's://api.github.com/repos/maidiu/rawlsing'), (334, '[FILED, NOT FIRED — owner-ordered 2026-08-06, pre-fire audit owed] Store early-season comp', '.com/repos/lukemcalister10/afl-rl-engine')]
112701 [('gcalacdayuniv/teaching', '2026-12-29T22:17:10Z'), ('clement-greg/puppet', '2026-12-29T22:17:07Z'), ('Abarrach/La-maison-des-Havres-Gris', '2026-12-29T22:17:03Z'), ('MarioL-Tech/fuel', '2026-12-29T22:16:57Z'), ('taylormaguire/connectwise-mcp', '2026-12-29T22:16:44Z'), ('opencodepers/grove', '2026-12-29T22:16:27Z'), ('lukeslp/awesome-accessibility', '2026-12-29T22:16:40Z'), ('Oluwacutyp/devon-canary', '2026-12-29T22:16:02Z')]
out/README.md:35:The proposal note that posed the question (https://github.com/DelicateNorman/aging-slider-resonances, version b131c5f7) proves stability at $K=1$ for $a\le2$, for fixed $a$ at small and at large amplitude, and for $M=aE$ with fixed $E$ as $a$ grows. It says: "The universal assertion at K = 1 remains open here." It also has the exact solution $e^{-s}(a(1-Y),X-1)$ of the equation with $b$ replaced by $a$. New here are the second solution and the slope identity, the position of $a$ in the spectrum, the bounds of claims 2 to 4, and the uniform statement for all $a$ and $M$. That the period increases with the energy is a known theorem (Waldvogel 1986, Rothe 1985, both seen only as references). It is proved again here in the explicit form that is needed.
out/proof.md:29:**Known parts.** The case $a\le2$ (Section 1) and the exact solution $\varphi$ in Section 3 are in the proposal note that posed the question. They are proved again here so that the text is complete. The increase of the period with the energy is a known theorem (Waldvogel 1986, Rothe 1985). It is not used as a citation. Lemma 7 proves it again with the explicit bounds that are needed.
out/summary.json:17:  "arXiv 2612.11835, https://arxiv.org/abs/2612.11835, introduction and references, background on monotone period functions and the reference to Waldvogel (1986)"
out/
[... 1464 more characters cut ...]
````

## ASSISTANT  2026-12-29T22:17:24

The citation is confirmed: the reference list of 2612.11835 has both entries. The proposers' repository still has one commit, and no other issue matches this problem. Applying all five fixes now.

### TOOL CALL Bash  2026-12-29T22:17:51

````
command:
cd /WORK/PC-9014192/out; cat > ../work/fix.py <<'E'
import json
def edit(fn, pairs):
    s=open(fn).read()
    for a,b in pairs:
        assert s.count(a)==1,(fn,s.count(a),a[:60]); s=s.replace(a,b)
    open(fn,'w').write(s)
edit('proof.md',[
 ("(Waldvogel 1986, Rothe 1985). It is not used as a citation. Lemma 7 proves it again with the explicit bounds that are needed.",
  "(Waldvogel 1986 and Rothe 1985, as cited in the reference list of arXiv 2612.11835). The two papers were not opened and nothing here depends on them. Lemma 7 proves the fact again with the explicit bounds that are needed."),
 ("We use $\\pi^2<9.87$, so $\\frac{31}6\\pi^2<51$.",
  "We use $\\pi<3.1416$, so $\\pi^2<9.87$ and $\\frac{31}6\\pi^2<51$. (The bound for $\\pi$ follows from Machin's formula $\\pi=16\\arctan\\frac15-4\\arctan\\frac1{239}$ and partial sums of the alternating series. The program checks this in fractions.)"),
 ("As $E\\to0$, $X\\to1$ and $Y\\to1$ uniformly, and $T\\to2\\pi/\\sqrt a$ by (13). So $D_E(\\lambda)-2\\to-4\\sin^2(\\pi\\sqrt{\\lambda/a})$ uniformly on compact sets of complex $\\lambda$.",
  "On the orbit $F(X)\\le aE$ and $F(Y)\\le E$, because both terms of $F(X)+aF(Y)=aE$ are nonnegative. Since $F$ vanishes only at $1$, $X\\to1$ and $Y\\to1$ uniformly in $s$ as $E\\to0$. By (13), the continuity of $G$ and $G(0)=\\sqrt2$, $T\\to\\frac1{\\sqrt a}\\cdot2\\cdot\\pi=2\\pi/\\sqrt a$. Rescale time to $s=T\\sigma$ with $0\\le\\sigma\\le1$. The coefficient matrix of (2) becomes $T\\begin{pmatrix}0&\\lambda/Y\\\\-XY&0\\end{pmatrix}$. As $E\\to0$ it converges to $\\frac{2\\pi}{\\sqrt a}\\begin{pmatrix}0&\\lambda\\\\-1&0\\end{pmatrix}$, uniformly in $\\sigma\\in[0,1]$ and in $\\lambda$ in any compact set. By Gronwall's inequality the monodromy matrices converge uniformly for $\\lambda$ in that set. The limit system $u'=\\lambda q$, $q'=-u$ over the length $2\\pi/\\sqrt a$ has the trace $2\\cos(2\\pi\\sqrt{\\lambda/a})$. So $D_E(\\lambda)-2\\to2\\cos(2\\pi\\sqrt{\\lambda/a})-2=-4\\sin^2(\\pi\\sqrt{\\lambda/a})$ uniformly on compact sets of complex $\\lambda$."),
 ("$D_E(\\lambda)$ is continuous in $E$, uniformly for $\\lambda$ in compact sets.",
  "$D_E(\\lambda)$ is continuous in $E$, uniformly for $\\lambda$ in compact sets. (The orbit and $T$ depend continuously on $E$, so the rescaled coefficient matrix does so uniformly in $\\sigma$, and Gronwall's inequality applies as before.)"),
 ("Chebyshev's integral inequality.\n","Chebyshev's integral inequality, Gronwall's inequality, Machin's formula.\n"),
])
edit('verify.py',[
 ("PI2 = Fr(987, 100)\n","""PI2 = Fr(987, 100)


def arctan_partial(x, n):
    \"\"\"Partial sum of the alternating arctan series with n terms (above the value for odd n, below for even n).\"\"\"
    return sum(Fr((-1) ** j, 2 * j + 1) * x ** (2 * j + 1) for j in range(n))


def gauss_mul(s, t):
    return s[0] * t[0] - s[1] * t[1], s[0] * t[1] + s[1] * t[0]


# Machin: (5+i)^4 (239-i) is a positive multiple of 1+i, and 4 arctan(1/5) - arctan(1/239) lies in (0, 1)
mach = (1, 0)
for fac in [(5, 1)] * 4 + [(239, -1)]:
    mach = gauss_mul(mach, fac)
pi_up = 16 * arctan_partial(Fr(1, 5), 7) - 4 * arctan_partial(Fr(1, 239), 2)
item(4, "EXACT", "pi < 3.1416 from Machin's formula and alternating partial sums, in fractions",
     mach[0] == mach[1] > 0 and 0 < Fr(4, 5) - Fr(1, 239) < 1 and pi_up < Fr(31416, 10000))
"""),
 ("Fr(31416, 10000) ** 2 < PI2 and mp.pi < mp.mpf(\"3.1416\") and Fr(31, 6)","Fr(31416, 10000) ** 2 < PI2 and Fr(31, 6)"),
 ('"sampled on %d orbits (proved in Lemma 4)" % len(table)','"SAMPLED TEST ONLY, on %d orbits. The program does not prove the claim for all orbits. Proof: Lemma 4" % len(table)'),
 ('"sampled by direct integration (proved in Sections 2 to 8)"','"SAMPLED TEST ONLY, on %d orbits. The program does not prove the claim for all a, M. Proof: Sections 2 to 8" % len(rat)'),
 ('"sampled by direct integration (proved in proof.md from Lemma 1 and claim 5)"','"SAMPLED TEST ONLY, on %d orbits. The program does not prove the claim for all a, M. Proof: Lemma 1 and claim 5" % len(table)'),
 ('"identities exact, slope and position of the eigenvalue sampled (proved in Lemmas 1, 2, 3, 10)"','"identities EXACT. Slope and position of the eigenvalue SAMPLED only. Proof: Lemmas 1, 2, 3, 7, 10"'),
 ('"algebra exact, inequalities sampled (proved in Lemmas 5 and 6)"','"algebra EXACT. Inequalities SAMPLED only. Proof: Lemmas 5 and 6"'),
 ('"final inequality exact, period bounds sampled (proved in Lemmas 7, 8, 9)"','"final inequality EXACT. Period bounds SAMPLED only. Proof: Lemmas 7, 8, 9"'),
 ('The theorem for all parameters rests on proof.md.\n','PASS on a claim line means that the listed checks passed. For claims 2, 5 and 6 these are sampled tests and controls only.\nThe theorem for all parameters rests on proof.md, which has to be read.\n'),
])
edit('README.md',[
 ("(Waldvogel 1986, Rothe 1985, both seen only as references). It is proved again here in the explicit form that is needed.",
  "(Waldvogel 1986 and Rothe 1985, as cited in arXiv 2612.11835). The two papers were not opened and nothing here depends on them. Lemma 7 proves the fact again in the explicit form that is needed."),
 ("All six are proved in `proof.md`.\n","""All six are proved in `proof.md`. The program supports them in different ways:

| Claim | Proof | What `verify.py` tests |
|---|---|---|
| 1 | Lemmas 1, 2, 3, 7, 10 | identities exactly, slope and position of the eigenvalue sampled |
| 2 | Lemma 4 | sampled only |
| 3 | Lemmas 5, 6 | algebra exactly, inequalities sampled |
| 4 | Lemmas 7, 8, 9 | final polynomial inequality exactly, period bounds sampled |
| 5 | Sections 2 to 8 | sampled only |
| 6 | Lemma 1 and claim 5 | sampled only |

So the program alone proves claims 2, 5 and 6 for no continuous range of parameters. For these `CLAIM n: PASS` means that all sampled tests and controls passed. To check the theorem, read `proof.md`.
"""),
])
edit('sources.md',[("and the reference to Waldvogel (1986).","and the reference list entries for Waldvogel (1986) and Rothe (1985). These two papers were not opened. Nothing in the proof depends on them.")])
r=json.load(open('summary.json'))
r['sources'][-1]="arXiv 2612.11835, https://arxiv.org/abs/2612.11835, introduction and reference list, background on monotone period functions and the entries for Waldvogel (1986) and Rothe (1985)"
r['notes'][-1]="Known ingredients: the energy argument for a at most 2 and the exact solution at b replaced by a (proposal note), and that the period increases with energy (Waldvogel 1986 and Rothe 1985, as cited in arXiv 2612.11835, not opened, not needed, proved again in Lemma 7)."
r['checker_note']="The algebra and the final polynomial inequality are checked exactly (sympy and fractions). Claims 2, 5 and 6 are only sampled by the program, on up to 329 directly integrated orbits with a from 0.05 to 100000 and with wrong inputs rejected as controls, so their validity for all parameters rests on the written proof in proof.md."
json.dump(r,open('summary.json','w'),indent=1)
E
python3 -I ../work/fix.py && python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -E 'CLAIM|FAILED|ALL|pi ' check_output.txt; grep -n 'mp.pi' verify.py
cat >> log.md <<E
- $(date -u '+%Y-%m-%d %H:%M') UTC. Independent review: no error in the proof, five minor points. All five handled. The two classical period papers are now named only as cited in arXiv 2612.11835. The claim lines and the README say which claims are only sampled by the program. The bound for pi is checked in fractions instead of floating point. Lemma 10 has the full argument for the convergence at small amplitude. The checker was rerun and all claims pass.
- $(date -u '+%Y-%m-%d %H:%M') UTC. Public issue search and the proposal repository checked again. No solution posted, no new commit. This check has to be repeated directly before release.
E
grep -n ';' README.md log.md sources.md proof.md summary.json check_output.txt; grep -nE 'notes_plan\.md|brief\.|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]' *; sed -n '/^\*Small/p' proof.md | cut -c1-1500
echo "- 22:20 UTC: all 5 minor review points fixed (citation wording, PASS wording + table, exact pi, Lemma 10 convergence, recheck of issue+repo). Recheck again just before release." >> ../notes.md
````

### TOOL RESULT  2026-12-29T22:17:59

````
exit 0
CLAIM 1: PASS  identities EXACT. Slope and position of the eigenvalue SAMPLED only. Proof: Lemmas 1, 2, 3, 7, 10
CLAIM 2: PASS  SAMPLED TEST ONLY, on 329 orbits. The program does not prove the claim for all orbits. Proof: Lemma 4
CLAIM 3: PASS  algebra EXACT. Inequalities SAMPLED only. Proof: Lemmas 5 and 6
  [ok] EXACT    pi < 3.1416 from Machin's formula and alternating partial sums, in fractions
  [ok] EXACT    pi^2 < 9.87 (from pi < 3.1416) and (31/6)*9.87 < 51 < 54
CLAIM 4: PASS  final inequality EXACT. Period bounds SAMPLED only. Proof: Lemmas 7, 8, 9
CLAIM 5: PASS  SAMPLED TEST ONLY, on 250 orbits. The program does not prove the claim for all a, M. Proof: Sections 2 to 8
CLAIM 6: PASS  SAMPLED TEST ONLY, on 329 orbits. The program does not prove the claim for all a, M. Proof: Lemma 1 and claim 5
ALL CLAIMS PASS
*Small $E$ belong to $\mathcal E$.* On the orbit $F(X)\le aE$ and $F(Y)\le E$, because both terms of $F(X)+aF(Y)=aE$ are nonnegative. Since $F$ vanishes only at $1$, $X\to1$ and $Y\to1$ uniformly in $s$ as $E\to0$. By (13), the continuity of $G$ and $G(0)=\sqrt2$, $T\to\frac1{\sqrt a}\cdot2\cdot\pi=2\pi/\sqrt a$. Rescale time to $s=T\sigma$ with $0\le\sigma\le1$. The coefficient matrix of (2) becomes $T\begin{pmatrix}0&\lambda/Y\\-XY&0\end{pmatrix}$. As $E\to0$ it converges to $\frac{2\pi}{\sqrt a}\begin{pmatrix}0&\lambda\\-1&0\end{pmatrix}$, uniformly in $\sigma\in[0,1]$ and in $\lambda$ in any compact set. By Gronwall's inequality the monodromy matrices converge uniformly for $\lambda$ in that set. The limit system $u'=\lambda q$, $q'=-u$ over the length $2\pi/\sqrt a$ has the trace $2\cos(2\pi\sqrt{\lambda/a})$. So $D_E(\lambda)-2\to2\cos(2\pi\sqrt{\lambda/a})-2=-4\sin^2(\pi\sqrt{\lambda/a})$ uniformly on compact sets of complex $\lambda$. The limit has in $|\lambda|\le\frac35a$ only the simple zero $0$, and in $|\lambda-a|\le\frac35a$ only the double zero $a$. By Hurwitz's theorem, for small $E$ the first disk contains one zero of $D-2$, which is $0$, and the second contains two zeros, one of which is $a$. Call the other one $\mu$. It is real by Lemma 2, and $\mu\neq a$ since $a$ is simple. The two disks cover $[0,a]$. If $\mu<a$, then $\mu$ is the only zero in $(0,a)$, and it is simple. Since $D'(0)<0$, $D-2$ is negative on $(0,\mu)$ and positive on $(\mu,a)$, so $D'(a)\
````

## ASSISTANT  2026-12-29T22:18:01

Done.
