# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-90605. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-23T14:16:46 to 2026-12-23T15:45:24.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-23T14:16:47

[Instruction text removed. It starts the work on PC-90605 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-23T14:16:49

````
command:
cd /WORK; date -u; ls -la . input out; wc notes_plan.md notes_statement.md notes_literature.md; cat notes_plan.md | head -120; python3 -I /TOOLS/list_issues.py PC-90605 | head -40
````

### TOOL CALL Bash  2026-12-23T14:16:50

````
command:
cd /WORK; cat notes_statement.md | head -150; echo ------; head -150 notes_literature.md
````

### TOOL RESULT  2026-12-23T14:16:50

````
Wed Dec 23 14:16:49 UTC 2026
.:
total 88
drwxrwxr-x   7 user user  4096 Dec 23 14:16 .
drwxrwxr-x 259 user user 12288 Dec 23 13:56 ..
-rw-rw-r--   1 user user  7914 Dec 23 14:02 notes_statement.md
drwxrwxr-x   4 user user  4096 Dec 23 14:15 dl
drwxrwxr-x   2 user user  4096 Dec 23 13:56 input
drwxrwxr-x   2 user user  4096 Dec 23 14:02 out
-rw-rw-r--   1 user user  5877 Dec 23 14:02 notes_plan.md
-rw-rw-r--   1 user user  6200 Dec 23 14:16 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 23 14:01 runs
drwxrwxr-x   2 user user  4096 Dec 23 14:01 scripts

input:
total 36
drwxrwxr-x 2 user user 4096 Dec 23 13:56 .
drwxrwxr-x 7 user user 4096 Dec 23 14:16 ..
-rw-rw-r-- 1 user user    2 Dec 23 13:56 accepted_results.json
-rw-rw-r-- 1 user user 3561 Dec 23 13:56 problem.json
-rw-rw-r-- 1 user user 1547 Dec 23 13:56 proposal_comments.md
-rw-rw-r-- 1 user user 5702 Dec 23 13:56 proposal_issue.md
-rw-rw-r-- 1 user user  102 Dec 23 13:56 related_index.md
-rw-rw-r-- 1 user user    2 Dec 23 13:56 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 23 14:02 .
drwxrwxr-x 7 user user 4096 Dec 23 14:16 ..
-rw-rw-r-- 1 user user  989 Dec 23 14:16 log.md
-rw-rw-r-- 1 user user 1940 Dec 23 14:16 sources.md
   69  1015  5877 notes_plan.md
   80  1343  7914 notes_statement.md
   71  1012  6200 notes_literature.md
  220  3370 19991 total
[setup line removed]

## Main target
Theorem (Conjecture 8.2 of arXiv:2612.27602). For the modified two-neighbour model there is a finite constant c > lambda_3 with
log tau = lambda_1/p - lambda_2 log(1/p)/sqrt(p) - (c+o(1))/sqrt(p) with high probability as p -> 0.
Here lambda_3 = a(2 log 2 + 1 - log a) = 3.27482..., a = sqrt(2+sqrt 2). The aim is to prove it, with c given by a variational formula.

## What counts as settled
A complete proof of both parts: (i) sqrt(p)[B(p) - log tau] converges in probability to one deterministic c, and (ii) c > lambda_3.
The error on log tau must be o(p^{-1/2}). A closed form for c is not needed. Part (ii) alone is a partial result and is not the target.

## Routes
Notation: N = p^{-1/2}, I(a,b) = P_p(R(a,b) is internally filled), C(S,R) = crossing from full S to R.

**Route A (preferred): exact scaling limit at side xN, then the paper's locality above side MN.**
1. log tau = -(1/2) log I(Lambda,Lambda) + O(log 1/p). Known in form (Cor. 4.2 of the paper, stated there for the double-local model). Routine to adapt.
2. Strict gap. Below side xN use separable permutations, above it use the paper's Prop. 6.1. Almost done, see Probe. Known plus routine.
3. Small-scale limit. For fixed x,y > 0, (1/N) log[N^{(x+y)N} I(xN,yN)] converges to some Psi(x,y), uniformly on compacts. OPEN, with a plan:
   a. Lower bound: chains of rectangles with steps of semi-perimeter about K, frozen side lengths, Riemann sum. Routine.
   b. For fixed K the step probability times N^{k+l} converges to an explicit polynomial in x,y. Routine.
   c. Upper bound: I(R) <= exp(eta_K phi(R)) max over chains of the product of C(T_i,T_{i+1}), with eta_K = O(log K / K). Induct along the larger
      branch of Lemma 2.6. A merged piece T with phi(T) > K is replaced by its own chain, moved to the corner of S. This is the hardest step.
      It rests on the gap insertion lemma (enlarging S does not make a step harder, up to a factor O(K) per step) and on the
      inclusion for chains that touch S. Both are easy to prove and passed all tests
[... 3790 more characters cut ...]
````

### TOOL RESULT  2026-12-23T14:16:50

````
# Brief: third coefficient for modified bootstrap percolation (PC-90605)

## Exact statement
Z^2, A_0 Bernoulli(p). A site joins A_{t+1} when it has at least one infected horizontal and at least one infected vertical nearest neighbour in
A_t. tau = inf{t >= 0 : 0 in A_t}, inf of the empty set is +infinity. Natural logs.
a = sqrt(2+sqrt 2), lambda_1 = pi^2/6, lambda_2 = a/2, lambda_3 = a(2 log 2 + 1 - log a) = 3.274821773...
B(p) = lambda_1/p - lambda_2 log(1/p)/sqrt(p), D_p = sqrt(p) [B(p) - log max(1,tau)].
**Prove or disprove:** there is a finite c > lambda_3 with P_p(|D_p - c| > eps) -> 0 for every eps > 0.
Success: a complete proof of convergence to one deterministic c and of c > lambda_3, with error o(p^{-1/2}) on log tau. A variational formula for c is enough.
A negative answer would be convergence to lambda_3, or two different subsequential limits. Larger c means earlier infection.

## The bar
arXiv:2612.27602 (Hartarsky, Maura, Teixeira, 16 Dec 2026), Theorem 1.1, Eq. (6): lambda_3 - p^{1/20} <= D_p <= C whp.
Conjecture 8.2 is the question. Conjecture 8.1 says lambda_3 is sharp for the local model (also open, not needed here).

## Where the paper is
Text cache: `/PAPERS/2612.27602.txt` (3401 lines). `dl/p.txt` is a filtered copy that lacks some formulas.
Line ranges in the cache: Section 2 158-436, a priori bounds 437-1151, locality 1152-1968, frames 1969-2285, upper bound 2286-2552,
lower bound 2553-3069, open problems 3070-3103, proof of Lemma 3.13 3112-3150.

## Formulas from the paper
- q = -log(1-p), f(z) = -log(1-e^{-z}), Lambda = C_1 log(1/p)/p. phi = semi-perimeter. I(S) = S is filled by A in S.
- W_p(gamma) = int f(qx)dy + f(qy)dx. The optimal path stays as close to the diagonal as possible (Lemma 2.7).
- (21): crossing R(a,b) -> R(a+x,b) has probability e^{-x f(bq)}, and P(I(R(x,b))) <= e^{-x f(bq)}.
- Lemma 2.6: if I(R) and |R| > 1, there are S,T strictly inside R with I(S) o I(T) (disjoint occurrence) and [S u T] = R.
- Lemma 3.13 and (35): a decomposition where [S u T] exceeds both S and T in both directions, followed by side crossings with cost f.
- Prop 3.8, for C_2 b^{2/3} <= a <= b <= C_1/q: P(I(R(a,b))) <= e^{-(a+b)f(aq)} (C_2^2 b^2/(a^4 p))^a e^{O(a)} if C_2 b >= p^{1/2} a^2,
  and otherwise exp(O(C_2^2 a^2 b^2/p)^{1/6} - W_p(gamma_{a,b})).
- h(z) = a/(2 sinh(z/2)), h_p(z) = log(1 + sqrt(p) a/(2 sinh(z/2))) (Eqs. 108, 114).
- Prop 6.1, for s >= q^{-4/9} and b = s + ceil(s^{2/3}) <= Lambda: I_loc(b,b)/I_loc(s,s) >= exp(-(2/q) int_{sq}^{bq} f + (2-q^{5/54})(b-s)h_p(sq) - C_1^2 log(1/q)).
  Its proof bounds the crossing probability, so it also applies after a non-locally filled square.
- Prop 7.1, for coarse steps S -> T with aspect ratio <= 2C_2 and a = sh(T) >= C_2/sqrt(q):
  P(C_2loc(S,T)) <= exp(-W_p(gamma_{S,T}) + h(qa)(phi(T)-phi(S))sqrt(q) + C_2^6(log(1/q) + 1/(q a^{4/3}))).
  Summed over steps from side MN the last term is O(C_2^6/M) N. So fix C_2 first, then let M grow.
- Prop 4.1: Phi(R) = P(I(R))/P(Ibar_2loc(R)) <= e^{C_2^5/sqrt p}. In the proof, Omega(S,T) = P(I(T))/P(C_2loc(S,S+T')) has sum over small T at most
  C_1/(p|S|)^3 once p|S| >= C_1 C_2^4 (Lemma 4.17), and at most e^{-log^4(1/p)} over large T (Lemma 4.16). Lemma 4.18 and Cor 4.19 sum the
  recursion. The large loss comes from the base case (Lemma 4.3) and from counting small S.
- Cor 4.2: tau * sqrt(P(I_2loc(R(Lambda,Lambda)))) lies in [e^{-C/sqrt p}, p^{-7}] whp. Its proof is in arXiv:2404.07903, Cor 3.6 (not opened yet).
- Remark 8.3: X-class permutations grow like (2+sqrt 2)^n (local minimal sets), separable ones like (3+sqrt 8)^n (non-local minimal sets).

## Proof plan (N = p^{-1/2})
1. **tau to filling:** log tau = -(1/2) log P(I(R(Lambda,Lambda))) + O(log 1/p). Redo Cor 4.2 with I in place of I_2loc.
2. **Strict gap (nearly done):** P(I(xN,xN)) >= S_{xN} p^{xN}(1-p)^{(xN)^2}, S_n = number of separable permutations. Then Prop 6.1 from side xN on.
   The local route up to side xN has log-probability N[-2x log
[... 10093 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T14:25:13

````
command:
cd /WORK; cat > notes.md <<'E'
# Notes PC-90605 (session start 2026-12-23 14:16 UTC)
KEY IDEA (closed form for c!). N=p^{-1/2}. Crossing sets of S=(xN,yN) with minimal weight form a TRACE MONOID: letters N,S (weight x*beta),
E,W (weight y*alpha), corners NE,NW,SE,SW (weight c=I(alpha*beta), gf of indecomposable separable perms), letters commute iff they use disjoint sides.
Growth gf = 1/(m^2-4cm+2c^2), m=(1-x beta)(1-y alpha). Singularity: (1-x beta)(1-y alpha)=(2+sqrt2) I(alpha beta).
I=i param: t=alpha*beta= i(1-2i)/(1-i). Local model = c replaced by t, gives log(x+a).
Diagonal: c - lambda_3 = int_0^inf log(1/(alpha(x)(x+a))) dx, (1-x alpha)^2=(2+sqrt2)I(alpha^2).
UPPER BOUND idea: I(R)<= sum over inclusion-minimal filling sets A of p^{|A|}, encode A by trees; union bound over sets is valid up to
side N^{1.4} (losses s^2 p << N). From N^{1+delta} on use the paper (Prop 6.1 lower, Sec 4.3+7.1 upper, threshold M=N^delta).
E
cat > scripts/cval.py <<'E'
from mpmath import *
mp.dps=20
a=sqrt(2+sqrt(2)); ic=1/(2+sqrt(2))
al=lambda i: sqrt(i*(1-2*i)/(1-i)); X=lambda i:(1-a*sqrt(i))/al(i)
g=lambda i: log(1/(al(i)*(X(i)+a)))
f=lambda i: g(i)*diff(X,i)
val=-quad(f,[0.0001,0.001,0.01,0.1,0.2,0.28,ic-mpf(10)**-15])
print("c-l3",val, "tail x>=",X(mpf('0.0001')), a/4/X(mpf('0.0001'))**2, "x=0:",g(ic-mpf(10)**-12), log(sqrt(3+sqrt(8))/a))
print("l3",a*(2*log(2)+1-log(a)))
E
PY=/TOOLS/python3; $PY -I scripts/cval.py
P=/PAPERS/2612.27602.txt
grep -nE "^(Theorem|Lemma|Proposition|Corollary|Definition|Remark|Observation|Conjecture|#)" $P | head -120
````

### TOOL RESULT  2026-12-23T14:25:13

````
Traceback (most recent call last):
  File "/WORK/scripts/cval.py", line 1, in <module>
    from mpmath import *
ModuleNotFoundError: No module named 'mpmath'
1:# Locality for modified two-neighbour bootstrap percolation
5:## Abstract
18:# Locality for modified two-neighbour bootstrap percolation
34:###### Abstract
58:## 1 Introduction
114:###### Theorem 1.1 .
125:Theorem 1.1 proves [ 6 ] *Conjecture 2 and positively answers the finer [ 10 ] *Question 1 and the associated conjecture in [ 12 ] . The result also confirms the most precise numerics-based prediction [ 11 ] *Eq. (2) for the asymptotics of $\log\tau$ and the prediction of [ 11 ] for the locality level of the modified model (cf. Eq. 4 )
158:## 2 Notation and preliminaries
162:### 2.1 Model
199:### 2.2 Correlation inequalities
203:###### Lemma 2.1 (Harris inequality) .
211:###### Lemma 2.2 (BK inequality) .
217:### 2.3 The events $\mathcal{O}$, $\mathcal{I}$ and $\mathcal{C}_{\mathrm{loc}}$
247:###### Observation 2.3 (Stacking crossings) .
272:###### Observation 2.4 (One-dimensional crossings) .
278:###### Lemma 2.5 (Aizenman–Lebowitz lemma) .
294:###### Proof.
305:###### Lemma 2.6 (Disjoint occurrence decomposition) .
309:### 2.4 The cost function $f$
355:### 2.5 The differential form $W$
390:###### Lemma 2.7 (Optimal path) .
400:###### Lemma 2.8 (A priori lower bound) .
406:###### Proof.
421:### 2.6 Constants
437:## 3 A priori bounds
441:### 3.1 Local
445:###### Proposition 3.1 (Local a priori bound) .
451:###### Proof.
501:### 3.2 Analysis preliminaries
530:###### Lemma 3.2 (Optimal path) .
534:###### Proof.
546:###### Lemma 3.3 (Truncated optimal path cost) .
550:###### Proof.
566:###### Lemma 3.4 (Shift) .
570:###### Proof.
602:###### Lemma 3.5 (Truncation) .
606:###### Proof.
644:###### Lemma 3.6 (Concatenation) .
648:###### Proof.
670:###### Lemma 3.7 (Decomposition cost) .
680:###### Proof.
699:### 3.3 Non-local
703:###### Proposition 3.8 (Non-local a priori bound) .
712:###### Remark 3.9 .
718:#### 3.3.1 Decompositions
720:###### Definition 3.10 (Decomposition) .
736:###### Definition 3.11 (Decomposition) .
748:###### Remark 3.12 .
755:###### Lemma 3.13 (Occurrence of decompositions) .
777:#### 3.3.2 Hierarchies
781:###### Definition 3.14 (Hierarchy) .
807:###### Definition 3.15 (Type) .
840:###### Definition 3.16 (Cost) .
859:###### Remark 3.17 .
863:###### Lemma 3.18 (Energy bound) .
871:###### Proof.
905:###### Lemma 3.19 (Entropy bound) .
911:###### Proof.
923:#### 3.3.3 Optimisation
930:###### Lemma 3.20 (Union bound) .
941:###### Proof.
1079:###### Proof of Proposition 3.8 .
1086:###### Corollary 3.21 .
1095:###### Proof.
1152:## 4 Reduction
1168:###### Proposition 4.1 (Locality) .
1178:###### Corollary 4.2 ($\tau$ is local) .
1186:### 4.1 Base case
1190:###### Lemma 4.3 (Base case) .
1196:###### Proof.
1255:### 4.2 Non-local splits
1257:#### 4.2.1 Preparation
1261:###### Definition 4.4 (Local split) .
1283:###### Lemma 4.5 .
1289:###### Proof.
1302:###### Lemma 4.6 (Crude traversability bound) .
1318:###### Proof.
1335:#### 4.2.2 Macroscopic $T$
1339:###### Lemma 4.7 (Critical $S$ and $T$) .
1345:###### Proof.
1408:###### Lemma 4.8 (Supercritical dimension) .
1414:###### Proof.
1465:###### Lemma 4.9 (Large aspect ratio) .
1471:###### Proof.
1489:###### Lemma 4.10 (Moderate aspect ratio) .
1498:###### Proof.
1564:###### Lemma 4.11 (Small aspect ratio) .
1570:###### Proof.
1613:#### 4.2.3 Microscopic $T$
1617:###### Lemma 4.12 .
1623:###### Proof.
1629:###### Lemma 4.13 .
1636:###### Proof.
1659:###### Lemma 4.14 .
1665:###### Proof.
1679:### 4.3 Proof of Proposition 4.1
1738:###### Observation 4.15 .
1744:###### Proof.
1765:###### Lemma 4.16 (Macroscopic $T$) .
1771:###### Proof.
1781:###### Lemma 4.17 (Microscopic $T$) .
1787:###### Proof.
1910:###### Lemma 4.18 .
1918:###### Proof.
1928:###### Corollary 4.19 .
1940:###### Proof.
1969:## 5 Framed rectangles
1974:### 5.1 Buffers and frames
2004:###### Definition 5.1 (Frame) .
2019:### 
[... 411 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T14:25:14

````
command:
cd /WORK; head -60 scripts/exact.c; P=/PAPERS/2612.27602.txt; sed -n '158,436p' $P | cut -c1-900
````

### TOOL RESULT  2026-12-23T14:25:14

````
/* exact counts for the modified model.
 mode I a b : number of n-subsets of an a x b box that internally fill it
 mode C u v x y k l : U=u x v full at offset (x,y) in a (u+k)x(v+l) box, count crossing sets by size */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
static int W,H; static u64 L,Rr,FULL;
static inline u64 clo(u64 a){ for(;;){ u64 h=((a&~Rr)<<1)|((a&~L)>>1); u64 v=(a<<W)|(a>>W); u64 b=(a|(h&v))&FULL; if(b==a) return a; a=b; } }
int main(int c,char**v){
 int u=0,vv=0,x=0,y=0; u64 U=0;
 if(v[1][0]=='I'){W=atoi(v[2]);H=atoi(v[3]);}
 else {u=atoi(v[2]);vv=atoi(v[3]);x=atoi(v[4]);y=atoi(v[5]);W=u+atoi(v[6]);H=vv+atoi(v[7]);}
 FULL=(W*H==64)?~0ULL:((1ULL<<(W*H))-1);
 for(int j=0;j<H;j++){L|=1ULL<<(j*W);Rr|=1ULL<<(j*W+W-1);}
 for(int j=0;j<vv;j++)for(int i=0;i<u;i++)U|=1ULL<<((y+j)*W+x+i);
 int f[64],n=0; for(int s=0;s<W*H;s++) if(!(U>>s&1)) f[n++]=s;
 u64 cnt[65]; memset(cnt,0,sizeof cnt); u64 a=U,g=0;
 for(u64 i=0;;){ if(clo(a)==FULL) cnt[__builtin_popcountll(g)]++; i++; if(i>>n) break; int b=__builtin_ctzll(i); g^=1ULL<<b; a^=1ULL<<f[b]; }
 for(int i=0;i<=n;i++) printf("%llu ",cnt[i]); printf("\n"); return 0; }
## 2 Notation and preliminaries

In this section, we recall a few basic tools from previous works on modified bootstrap percolation (up to minor adaptations).

### 2.1 Model

Recall that the modified model was defined in ( 1 ) and its infection time $\tau$ in ( 2 ). Given $A_{0}\subset{\mathbb{Z}}^{2}$, we denote by $[A]=\bigcup_{t\geqslant 0}A_{t}$ the closure , that is, the set of eventually infected sites with initial condition $A=A_{0}$. The law of $A$ is i.i.d. Bernoulli with a fixed parameter $p\in(0,1)$ and is denoted by ${\mathbb{P}}_{p}$.

For $x\in{\mathbb{Z}}^{2}$, let $N(x)=\{y\in{\mathbb{Z}}^{2}:\|x-y\|_{2}=1\}$. The local modified model with initial set of infections $A\subset{\mathbb{Z}}^{2}$ and germ $x\in A$ is given by $X_{0}^{x}=\{x\}$, $A_{0}^{x}=A$ and

$\displaystyle X_{t+1}^{x}$
$\displaystyle{}=X_{t}^{x}\cup\{y\in A_{t}^{x}:N(y)\cap X_{t}^{x}\neq\varnothing\},$

(8)

$\displaystyle A_{t+1}^{x}$
$\displaystyle{}=A_{t}^{x}\cup\{N(u)\cap N(v):u\in A^{x}_{t},v\in X^{x}_{t},\|u-v\|_{2}=\sqrt{2}\}.$

(9)

We refer to $X_{t}^{x}$ as the set of germed sites and $A_{t}^{x}$ as the set of infected sites at time $t$. In words, the above dynamics is the following. All infected neighbors of a germ also become germs. Meanwhile, infections appear in 4-cycles with a pair of non-adjacent germ and infection.

We define the local infection time

$\tau_{\mathrm{loc}}=\inf_{x\in A}\inf\{t\geqslant 0:0\in X_{t}^{x}\}\geqslant\tau.$

(10)

The local closure is denoted by $[A]^{x}=\bigcup_{t\geqslant 0}X_{t}^{x}$.

The double-local model is defined by keeping Eq. 8 and replacing Eq. 9 with:

$A_{t+1}^{x}=A_{t}^{x}\cup\{N(u)\cap N(v):u,v\in A_{t}^{x},u\neq v,\exists w\in X_{t}^{x}\text{ with }\|u-w\|_{2}\leqslant\sqrt{5},\|v-w\|_{2}\leqslant\sqrt{5}\}.$

(11)

In words, the important addition with respect to the (single) local model is that whenever two opposite corners of a $4$-cycle are infected and a germ sits diagonally from this cycle, the cycle becomes infected (and then germed in at most five more steps), as illustrated in Figure 1 . We correspondingly define $\tau_{2\mathrm{loc}}$ as in Eq. 10 and similarly for the closure $[A]_{2}^{x}$. It is not hard to check that $\tau\leqslant\tau_{2\mathrm{loc}}\leqslant\tau_{\mathrm{loc}}$.

$\to$ $\to$ $\to$ $\to$ $\to$ $\to$
Figure 1 : Illustration of the evolution of the double-local model in the only type of configuration where it differs from the local model (which does not do anything with this initial condition). The full circles represent the set $X^{x}_{t}$ of germs and empty circles represent the set $A_{t}^{x}$ of infections.

### 2.2 Correlation inequalities

We next recall two standard correlation inequalities for the product measure ${\mathbb{P}}_{p}$. We say that an event $\mathcal{E}$ (i.e. a family of sub
[... 12043 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T14:27:44

````
command:
cd /WORK; cat >> notes.md <<'E'
SUPERSOLUTION (diag optimal, 2-line proof): D_s={(al,be): (1-x be)(1-y al)>=(2+sqrt2)I(al be), al*be<=3-sqrt8, x be<1,y al<1}, down-closed.
g(s;k,l)=inf_{D_s} -(k log al + l log be). Phi(x,y)=2L(m)+2m log m - x log x - y log y, m=(x+y)/2, L'=l(m)=log u(m), u=1/alpha(m).
grad gives al=x/(m u), be=y/(m u): (1-xy/(mu))^2>=(1-m/u)^2 since xy<=m^2. Full scale analog: Phi=2K(m)+F(x)+F(y), needs rho(x)rho(y)<=rho(m)^2.
Plan of small-scale upper bound (R sides<=N^{1.4} or <=MN): follow larger branch; S thin (min side<eps N) -> gf thin lemma;
small steps k+l<=2K -> exact polys P_kl; merges with small T (phi(T)<=delta N) -> gf Lemma S: F(t1,t2)<=C x0^{-min}(C delta)^{|t1-t2|}, x0->3-sqrt8;
big T: induct on scale, Psi(s)+Psi(t)<=Psi(s+t), overlap o costs N^{-o}. gf: G=Sch(x+D(G)), D small overlap weights.
E
P=/PAPERS/2612.27602.txt; sed -n '1152,1185p;1255,1282p;1679,1968p' $P | cut -c1-1200
````

### TOOL RESULT  2026-12-23T14:27:44

````
## 4 Reduction

Recall $\Lambda$ from Eq. 27 . For a rectangle $R=R(a,b)$ we denote by

$\overline{R}=R(3a,3b)-(a,b),$

(56)

its three-fold expansion. Recall that $\mathcal{I}_{2\mathrm{loc}}(R)\supset\mathcal{I}_{\mathrm{loc}}(R)$ denotes the double-local internal filling event of the rectangle $R$. We set

$\overline{\mathcal{I}}_{2\mathrm{loc}}(R)=\bigcup_{R\subset R^{\prime}\subset\overline{R}}\mathcal{I}_{2\mathrm{loc}}(R^{\prime}),\quad\quad\quad\Phi(R)=\Phi(a,b)=\frac{{\mathbb{P}}_{p}(\mathcal{I}(R))}{{\mathbb{P}}_{p}(\overline{\mathcal{I}}_{2\mathrm{loc}}(R))}$

(57)

The following is the main technical result of this section.

###### Proposition 4.1 (Locality) .

For any rectangle $R=R(a,b)$ with $a,b\leqslant\Lambda$, we have

$\Phi(R)\leqslant e^{C_{2}^{5}/\sqrt{p}}.$

(58)

Before turning to the proof, let us state a corollary of Proposition 4.1 whose proof is the same as for [ 10 ] *Corollary 3.6 and therefore omitted.

###### Corollary 4.2 ($\tau$ is local) .

Let $R=R(\Lambda,\Lambda)$. Then

$\lim_{p\to 0}{\mathbb{P}}_{p}\left(e^{-C_{2}^{5}/\sqrt{p}}\leqslant\tau\sqrt{{\mathbb{P}}_{p}(\mathcal{I}_{2\mathrm{loc}}(R))}\leqslant p^{-7}\right)=1.$

The structure of the proof of Proposition 4.1 is quite complex. It is illustrated in Figure 8 which will progressively become clear. Section 4.1 establishes the base of a recursive procedure, Lemma 4.3 . Section 4.2 defines double-local splits together with a crude bound Eq. 84 based on the traversability Eq. 21 estimate and then uses it and the a priori bounds Propositions 3.8 and 3.21 to prove bounds in for various types of splits. Section 4.3 combines these bounds according to the flow chart of Fig. 8 .

### 4.2 Non-local splits

#### 4.2.1 Preparation

Fix $R=R(a,b)$ such that $ab>C_{2}^{5}/p$ and $a,b\leqslant\Lambda$.

###### Definition 4.4 (Local split) .

For rectangles $S,T$ with $S\not\subset T$ and $T\not\subset S$, we call $(S,T)$ a split , if $[S\cup T]$ is a rectangle (equivalently, $S$ and $T$ are at Eucliedean distance at most $\sqrt{2}$). A split is double-local , if any of the following holds: $\sh(S)=1$, $\sh(T)=1$, $\sh([S\cup T])=\max(\sh(S),\sh(T))$, $\lng([S\cup T])=\max(\lng(S),\lng(T))$, $\lng(T)=2$ or $\lng(S)=2$.

Note that the notion of a double-local split is of a very different nature from the definition of $\mathcal{I}_{2\mathrm{loc}}$, however, they are closely related as shown in the following claim.
Let $\mathcal{D}_{R}$ be the set of non double-local splits $(S,T)$ with $S\cup T\subset R$. Let $\mathcal{N}(R)=\mathcal{I}(R)\setminus\overline{\mathcal{I}}_{2{\mathrm{loc}}}(R)$, so that our main goal is to upper bound ${\mathbb{P}}_{p}(\mathcal{N}(R))$. Recalling ( 15 ), we have

$\mathcal{N}(R)\subset\mathcal{I}(R)\setminus\mathcal{I}_{2\mathrm{loc}}(R)\subset\bigcup_{(S,T)\in\mathcal{D}_{R}}\mathcal{I}(S)\,\circ\,\mathcal{I}(T)\,\circ\,\mathcal{C}_{2\mathrm{loc}}([S\cup T],R).$

(61)

A proof of ( 61 ) appears in [ 10 ] *(32) and follows easily from Lemma 2.6 .

If $(S,T)$ is a split, we can always find a translate $T^{\prime}$ of $T+R(2,2)$ such that $[S\cup T]\subset S+T^{\prime}=\{x+y:x\in S,y\in T^{\prime}\}$. Let

$\displaystyle\Omega(S,T)$
$\displaystyle{}=\frac{{\mathbb{P}}_{p}(\mathcal{I}(T))}{{\mathbb{P}}_{p}(\mathcal{C}_{2\mathrm{loc}}(S,S+T^{\prime}))}.$

(62)

The relevance of this quantity comes from the following observation.

### 4.3 Proof of Proposition 4.1

We are now ready to assemble the proof of Proposition 4.1 . Fix $R=R(a,b)$ with $\lng(R)\leqslant\Lambda$. Recalling $\mathcal{D}_{R}$ and $T^{\prime}$ from Section 4.2.1 , let

$\mathcal{D}_{0}=\Big\{(S,T)\in\mathcal{D}_{R}:\max\Big(p|S|\,,\,\frac{C_{1}p|S+T^{\prime}|}{C_{2}}\Big)\geqslant C_{2}^{4}C_{1},\sh(S)\geqslant\sh(T)\Big\}.$

(87)

Observe that

$\bigcup_{\begin{subarray}{c}(S,T)\in\mathcal{D}_{R}\setminus\mathcal{D}_{0}\\
\sh(S)\geqslant\sh(T)\end{subarray}}\mathcal{I}(S)\,\circ\,\mathcal{I}(T)\,\circ\,\mathcal{C}_{2\mathrm{loc}}([S\cup T],R)\subset\bigcu
[... 16097 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T14:27:45

````
command:
P=/PAPERS/2612.27602.txt; grep -nE "^#" $P | sed -n '95,200p'; sed -n '2262,2425p;2553,2720p' $P | cut -c1-1200
````

### TOOL RESULT  2026-12-23T14:27:45

````
1679:### 4.3 Proof of Proposition 4.1
1738:###### Observation 4.15 .
1744:###### Proof.
1765:###### Lemma 4.16 (Macroscopic $T$) .
1771:###### Proof.
1781:###### Lemma 4.17 (Microscopic $T$) .
1787:###### Proof.
1910:###### Lemma 4.18 .
1918:###### Proof.
1928:###### Corollary 4.19 .
1940:###### Proof.
1969:## 5 Framed rectangles
1974:### 5.1 Buffers and frames
2004:###### Definition 5.1 (Frame) .
2019:### 5.2 The framed rectangle Markov chain
2238:###### Observation 5.2 .
2244:###### Corollary 5.3 .
2250:###### Proof.
2262:### 5.3 The entropy function
2286:## 6 Upper bound
2290:### 6.1 Proof of the upper bound in Theorem 1.1
2325:###### Proposition 6.1 (Coarse step lower bound) .
2394:### 6.2 Proof of Proposition 6.1
2427:###### Lemma 6.2 (Probability of a single transition) .
2437:###### Proof of Lemma 6.2 .
2457:###### Lemma 6.3 (Diagonal deviation cost) .
2553:## 7 Lower bound
2557:### 7.1 Deducing the lower bound of Theorem 1.1 from Proposition 7.1
2567:###### Proposition 7.1 (Coarse step upper bound) .
2683:###### Lemma 7.2 (Optimal path) .
2696:###### Proof.
2795:### 7.2 Double-local model
2822:###### Observation 7.3 (double-local mechanism) .
2829:###### Definition 7.4 (Special transition) .
2849:###### Definition 7.5 (Occurrence of a special transition) .
2873:###### Lemma 7.6 (Special sequence decomposition) .
2881:###### Proof.
2894:### 7.3 One coarse step: proof of Proposition 7.1
2907:###### Lemma 7.7 (Single transition upper bound) .
2920:###### Proof of Lemma 7.7 .
2946:###### Lemma 7.8 (Special transition upper bound) .
2959:###### Proof of Proposition 7.1 .
3042:###### Lemma 7.9 ( [ 10 ] *Lemma 6.5, [ 14 ] ) .
3070:## 8 Open problems
3074:###### Conjecture 8.1 (Local third term) .
3084:###### Conjecture 8.2 (Non-local third term) .
3094:###### Remark 8.3 (Locality limit) .
3104:## Acknowledgements
3108:##### Declaration on the use of AI.
3112:## Appendix A Proof of Lemma 3.13
3116:###### Claim A.1 .
3120:###### Proof.
3129:###### Claim A.2 .
3135:###### Proof.
3151:## References
### 5.3 The entropy function

We next introduce the function $h:(0,\infty)\to(0,\infty)$ which governs the second term in Eq. 6

$h(z)=\sqrt{(2+\sqrt{2})e^{-z}e^{2f(z)}}=\frac{\sqrt{2+\sqrt{2}}}{2\sinh(z/2)},$

(108)

which is not integrable at 0. We need the following properties of $h$, whose elementary proofs are left to the reader. The function $h$ is analytic, decreasing and satisfies 5 5
5

Again, we will also use analogous asymptotics for $h^{\prime}$.

$h(z)=\begin{cases}\frac{\sqrt{2+\sqrt{2}}}{z}\left(1-O(z)\right)&z\to 0,\\
\frac{\sqrt{2+\sqrt{2}}}{e^{z/2}}(1+O(e^{-z}))&z\to\infty.\end{cases}$

(109)

In particular, Eq. 109 implies that $h$ is not integrable at zero. We compute, for $\varepsilon>0$,

$\int_{\varepsilon}^{\infty}h=-\sqrt{2+\sqrt{2}}\cdot\log\left(\tanh\big(\tfrac{\varepsilon}{4})\right).$

(110)

## 6 Upper bound

In this section we prove the upper bound in Theorem 1.1 , following [ 10 ] *Section 5 with numerous modifications, most notably after Eq. 129 .

### 6.1 Proof of the upper bound in Theorem 1.1

The upper bound for the local modified model will follow immediately by Corollary 4.2 once we prove

${\mathbb{P}}_{p}\left(\mathcal{I}_{\mathrm{loc}}\left(R(\Lambda,\Lambda)\right)\right)\geqslant\exp\left(-\frac{2\lambda_{1}}{q}+\frac{2\lambda_{2}\log(1/q)}{\sqrt{q}}+\frac{2\lambda_{3}}{\sqrt{q}}-q^{-9/20}\right)$

(111)

(recall Eqs. 14 and 27 and $\lambda_{1},\lambda_{2},\lambda_{3}$ from Theorem 1.1 ), since $\mathcal{I}_{2\mathrm{loc}}(R(\Lambda,\Lambda))\supset\mathcal{I}_{\mathrm{loc}}(R(\Lambda,\Lambda))$. Note that the first and second term inside the exponential correspond to $\int_{0}^{\infty}f$ and $\int_{\sqrt{q}}^{\infty}h$ (up to third order contribution) respectively, recalling Eqs. 18 and 110 . In order to obtain the correct third order term we will go down to size $q^{-4/9}$ instead of just $1/\sqrt{q}$. Below this scale, we will employ a straightforward growth strategy not using any entropy
[... 18152 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T14:27:49

````
command:
cd /WORK; cat > scripts/cval.py <<'E'
import math
a=math.sqrt(2+math.sqrt(2)); ic=1/(2+math.sqrt(2))
al=lambda i: math.sqrt(i*(1-2*i)/(1-i)); X=lambda i:(1-a*math.sqrt(i))/al(i)
# solve alpha(x) by bisection in i, integrate in x with substitution
def isol(x):
    lo,hi=1e-300,ic
    for _ in range(200):
        m=(lo+hi)/2
        if X(m)>x: lo=m
        else: hi=m
    return (lo+hi)/2
def g(x):
    A=al(isol(x)); return -math.log(A*(x+a))
def simpson(f,p,q,n):
    h=(q-p)/n; return h/3*(f(p)+f(q)+4*sum(f(p+(2*k+1)*h) for k in range(n//2))+2*sum(f(p+2*k*h) for k in range(1,n//2)))
tot=simpson(lambda s: g(s*s)*2*s,0,3,3000)+simpson(lambda s: g(1/s-1+0)*1/s**2 if s>0 else 0,1e-3,1/10.,4000)
print("c-l3 ~",tot,"+ tail", a/4/1e6, "g(0)",g(0),[ (x,g(x),a/2/x**3) for x in (0.1,0.5,1,3,10,30)])
E
python3 -I scripts/cval.py
````

### TOOL RESULT  2026-12-23T14:27:50

````
c-l3 ~ 0.19077649091113438 + tail 4.6193976625564335e-07 g(0) 0.2673999983697853 [(0.1, 0.2191779813189956, 923.8795325112865), (0.5, 0.10795204438505912, 7.391036260090294), (1, 0.05342700153492802, 0.9238795325112867), (3, 0.009000661943000846, 0.03421776046338099), (10, 0.000565877657410686, 0.0009238795325112868), (30, 2.867658794424e-05, 3.421776046338099e-05)]
````

### TOOL CALL Bash  2026-12-23T14:30:42

````
command:
cd /WORK; cat >> notes.md <<'E'
c - lambda_3 ~ 0.190776 (scripts/cval.py), c ~ 3.4656. Same method gives lambda_3 sharp for LOCAL model (Conj 8.1) as by-product.
LARGE SCALE (s0=N^{1+d} -> Lambda), upper: rerun paper's recursion (61),(89) with event Ibar_B(R)=exists base B (area<b0/p, b0=p^-small) in R'' with I(B)&C_2loc(B,R''),
 R in R'' in 3-fold; Phi_B<=1 on base; get I(Lambda)<=e^{o(N)} max_S I(S)C_2loc(S,R''), phi(S)~s0. Then Prop 7.1 steps + potential
 P(x,y)=4F(m)-F(x)-F(y)-2G(m), F'=f(q.), G'=h_p(q.): f(y)dx+f(x)dy-dP_F=(f(x)+f(y)-2f(m))(dx+dy)>=0 by convexity. h at min side: deficit <=Cq(1+1/z^2), integrates to N^2/s0+log=o(N).
 aspect>C2: gain log(C2/4) per unit beats crude entropy.
Lower: proof of Prop 6.1 (bounds P(C_loc) itself). tau<->I: own proof (corridor width p^-3; AL).
E
P=/PAPERS/2612.27602.txt; sed -n '441,452p;699,716p;1186,1200p;1283,1346p;1405,1418p;1465,1475p;1489,1500p;1564,1572p;1613,1640p;1659,1666p' $P | cut -c1-1100; echo ==========; sed -n '2500,2552p;2238,2262p' $P | cut -c1-900
````

### TOOL RESULT  2026-12-23T14:30:42

````
### 3.1 Local

We start with a simple a priori bound on the local modified model. It is all we will need in Section 7 , but we note that a stronger bound will be proved in Proposition 3.8 . Proposition 3.1 will also serve as a warm-up for Section 3.3 .

###### Proposition 3.1 (Local a priori bound) .

Let $2/\sqrt{q}\leqslant a\leqslant b$. Then, for $p$ small enough,

${\mathbb{P}}_{p}(\mathcal{I}_{2\mathrm{loc}}(R(a,b)))\leqslant(5ap)^{a+b}.$

###### Proof.

### 3.3 Non-local

The goal of this section is to prove the following a priori bound.

###### Proposition 3.8 (Non-local a priori bound) .

Let $R=R(a,b)$ with $C_{2}b^{2/3}\leqslant a\leqslant b\leqslant C_{1}/q$. Then

${\mathbb{P}}_{p}(\mathcal{I}(R))\leqslant\begin{cases}e^{-(a+b)f(aq)}\Big(\frac{C_{2}^{2}b^{2}}{a^{4}p}\Big)^{a}e^{O(a)}&C_{2}b\geqslant p^{1/2}a^{2},\\
\exp\Big(O(C_{2}^{2}a^{2}b^{2}/p)^{1/6}-W_{p}(\gamma_{(a,b)})\Big)&\text{otherwise}.\end{cases}$

Note that, Proposition 3.8 in the case $a=b=C_{1}/q$ gives a more precise version of [ 13 ] *Theorem 2(ii) for the modified model (Theorem 4 there).

###### Remark 3.9 .

The above proposition covers the most sensitive range of values for $a,b$. Whenever the restrictions $C_{2}b^{2/3}\leqslant a\leqslant b\leqslant C_{1}/q$ are not met, Eq. 21 or Corollary 3.21 , stated by the end of this section, will suffice.

We start with some preparation.
### 4.1 Base case

The proof of Proposition 4.1 requires some preparation. We divide the argument into two cases: $R$ with area larger or smaller than $C_{2}^{5}/p$. If $|R|>C_{2}^{5}/p$, the proof decomposes $R$ recursively until we reach sub-rectangles for which this condition is no longer met. The following lemma provides an upper bound for the function $\Phi$ evaluated at the base rectangle where the recursion stops.

###### Lemma 4.3 (Base case) .

For any rectangle $R=R(a,b)$ with $ab\leqslant C_{2}^{5}/p$, we have

$\Phi(R)\leqslant e^{C_{2}^{3}/\sqrt{p}}.$

###### Proof.

Assume without loss of generality that $a\leqslant b$. We divide the proof in the three cases according to the aspect ratio of $R$ and the a priori bounds provided by Proposition 3.8 .
Note that $b\leqslant C_{2}^{5}/p\leqslant 1/(C_{2}^{3}p^{6/4})$, so that $C_{2}b^{2/3}\leqslant\sqrt{C_{2}b}/p^{1/4}$.
The three cases below will correspond to where $a$ lies with respect to $C_{2}b^{2/3}$ and $\sqrt{C_{2}b}/p^{1/4}$.
###### Lemma 4.5 .

If $(S,T)\in\mathcal{D}_{R}$ for some rectangle $R$, then

$\frac{{\mathbb{P}}_{p}(\mathcal{I}(S)\circ\mathcal{I}(T)\circ\mathcal{C}_{2\mathrm{loc}}([S\cup T],R))}{{\mathbb{P}}_{p}(\overline{\mathcal{I}}_{2\mathrm{loc}}(R))}\leqslant\Omega(S,T)\Phi(S).$

###### Proof.

Note that, by Observation 2.3 , for every $S\subset R$ we have

$\overline{\mathcal{I}}_{2\mathrm{loc}}(S)\cap\mathcal{C}_{2\mathrm{loc}}(S,S+T^{\prime})\cap\mathcal{C}_{2\mathrm{loc}}([S\cup T],R)\subset\overline{\mathcal{I}}_{2\mathrm{loc}}(R).$

(63)

Then, Eqs. 62 and 57 , the Harris and BK inequalities Lemmas 2.1 and 2.2 conclude the proof.
∎

For the rest of Section 4.2 , we fix a non-double-local split $(S,T)$ and assume that $S$ is a translate of $R(c,d)$, $T$ is a translate of $R(s,t)$. Before moving on to the various cases, let us state a crude bound that will be sufficient in many of them.

###### Lemma 4.6 (Crude traversability bound) .

We have

$\displaystyle{\mathbb{P}}_{p}(\mathcal{C}_{2\mathrm{loc}}(S,S+T^{\prime}))\geqslant\exp(-tf(qc)-sf(q(d+t))),$

(64)

$\displaystyle\Omega(S,T)\leqslant\exp(-tf(qs)+tf(qc)+sf(q(d+t))),$

(65)

$\displaystyle\Omega(S,T)\leqslant\exp(-tf(qs)+sf(qd)+tf(q(c+s))).$

(66)

###### Proof.

The first inequality follows from Eqs. 21 and 2.3 . The second one combines the first one, Eqs. 62 and 21 , while the third is analogous.
∎

For the rest of Section 4.2 , without loss of generality, we assume that

$s=\min(s,t,c,d).$

The remainder of this section is devoted to a series of bounds which cover different cases, depending on the parameters $s,t,c$ and
[... 10948 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T14:38:29

````
command:
cd /WORK; cat >> notes.md <<'E'
CLOSED FORM: a=sqrt(2+sqrt2). c = a[1+3log2 -(1/sqrt2)log(1+sqrt2)+(1/2)log((a-sqrt2)/(a+sqrt2)) -(1/(2sqrt2))log((a-1)/(a+1))] ~3.4656 (verify)
FULL PROOF DESIGN (Z(R)=I(R)N^{phi}):
 Lemma G (gf): Jhat: X=J(1-2J)/(1-J), G=J/(1-J), X=x+D G^2, D=(1/2)[(2/(1-y1)+a*y1)(2/(1-y2)+b*y2)-4], y_i=B_i/N, x0=3-sqrt8-D: Z(a,b)<=x0^{-a}(x0B1)^{-(b-a)} if x0B1B2>=2, a<=b.
 Thm A: Z(R)<=exp(N Phi(r)+eta phi+C logN(4phi/(delta N)-1)+), induct on phi via larger branch: (i) jump K<=D<=K^2: trace-monoid gf at (1-eta')(al,be);
  (ii) small T: k or l=0 -> strips; else Lemma G, use dPhi>=log(u/2)>0, sum>=log(3+sqrt8), overlaps cost N^{-o}; (iii) big T: Phi SUPERADDITIVE (entropy concave homog + L convex), o log N gain.
  base: lng<=delta N Lemma G direct (Phi N>=2a l(0)+(b-a)(l(0)-log2)); thin min<eps N, eps<=delta/11.
 Lower: divergence of Q at critical point gives (k,l) with P_kl>=al^{-(k+l)}/(k+l)^3, then (l,k). Injectivity trace->set proved.
 U1: Phi_B recursion, kernel sum with V=e^{E}Lambda^{10 dyadic}, lam*mu=16 sqrt(L)p^{-3/2}; loss N b0^{-1/4}. s0=b0^2 N.
 U2: elementary steps when aspect>=C2 & lng<1/(2C1 q): factor C/C2 each; coarse: Prop 7.1, deficit sqrt q(h(X)-h(M))-D<=Cq/X^2+Cq log(1/q).
 stop: phi>=Lambda/2 or (aspect>=C2, sh>C1/q); strange excluded.
 tau: corridor of width p^-3 / AL lemma. Bonus: Conj 8.1 (local, letters c=t).
E
P=/PAPERS/2612.27602.txt; sed -n '100,135p;3070,3103p;2795,2895p' $P | cut -c1-1300
cat > scripts/types.py <<'E'
# count zero-excess generic crossing types and compare with trace-monoid gf
import sys, itertools
from collections import defaultdict
def closes(S,sites,box):
    # rectangles process: grow from rectangle list
    rects=[S]+[(x,y,x,y) for x,y in sites]
    ch=True
    while ch:
        ch=False
        for i in range(len(rects)):
            for j in range(i):
                a,b=rects[i],rects[j]
                dx=max(a[0]-b[2],b[0]-a[2],0); dy=max(a[1]-b[3],b[1]-a[3],0)
                if dx*dx+dy*dy<=2 :
                    r=(min(a[0],b[0]),min(a[1],b[1]),max(a[2],b[2]),max(a[3],b[3]))
                    rects=[rects[t] for t in range(len(rects)) if t!=i and t!=j]+[r]; ch=True;break
            if ch:break
    return rects==[box]
def types(kl,kr,ld,lu):
    # columns left kl,right kr; rows down ld, up lu
    k=kl+kr;l=ld+lu;L=8*(k+l+2)
    cols=[-1-i for i in range(kl)]+[L+i for i in range(kr)]
    rows=[-1-i for i in range(ld)]+[L+i for i in range(lu)]
    S=(0,0,L-1,L-1); box=(-kl,-ld,L-1+kr,L-1+lu); cnt=defaultdict(int)
    for m in range(min(k,l)+1):
        for cs in itertools.combinations(range(k),m):
            for rs in itertools.permutations(range(l),m):
                s=[(cols[c],rows[r]) for c,r in zip(cs,rs)]
                fr=[r for r in range(l) if r not in rs]; fc=[c for c in range(k) if c not in cs]
                # generic strip positions: spacing 6
                s+=[(6*(i+1),rows[r]) for i,r in enumerate(fr)]+[(cols[c],6*(i+1)) for i,c in enumerate(fc)]
                if closes(S,s,box): cnt[(len(fr),len(fc))]+=1
    return cnt
def gf(K,Lm,cser):
    # coefficients of 1/(m^2-4cm+2c^2) in a^k b^l x^i y^j ; dict (k,l,i,j). m=(1-x b)(1-y a)
    def mul(p,q):
        r=defaultdict(int)
        for a,u in p.items():
            for b,v in q.items():
                t=tuple(i+j for i,j in zip(a,b))
                if t[0]<=K and t[1]<=Lm: r[t]+=u*v
        return r
    m=mul({(0,0,0,0):1,(0,1,1,0):-1},{(0,0,0,0):1,(1,0,0,1):-1})
    c={(n,n,0,0):cser[n] for n in range(1,min(K,Lm)+1)}
    den=defaultdict(int)
    for t,v in mul(m,m).items(): den[t]+=v
    for t,v in mul(c,m).items(): den[t]-=4*v
    for t,v in mul(c,c).items(): den[t]+=2*v
    assert den[(0,0,0,0)]==1
    neg={t:-v for t,v in den.items() if t!=(0,0,0,0) and v}
    tot=defaultdict(int); cur={(0,0,0,0):1}
    while cur:
        for t,v in cur.items(): tot[t]+=v
        cur={t:v for t,v in mul(cur,neg).items() if v}
    return tot
def cser(n):
    # sigma=t(1+sigma)/(1-sigma) -> large Schroeder; I=sigma/(1+sigma)
    s=[0,1]
    S=[1,2]  # large Schroeder
    for k in range(2,n+1): S.append(((6*k-3)*S[k-1]-(k-2)*S[k-2])//(k+1))
    sig=[0]+[S[k-1] for k in range(1,n+1)]
    I=[0]*(n+1)
    for k in range(1,n+1): I[k]=sig[k]-sum(I[j]*sig[k-j] for j in range(1,k))
    return sig,I
if __name__=="__main__":
    sig,I=cser(8); print("sep",sig,"indec",I)
    T=int(sys.argv[1]); K=T
    g=gf(4,4,I); gl=gf(4,4,[0,1,0,0,0,0])
    for k in range(0,5):
        for l in range(0,k+1):
            if k+l>T or k+l==0: continue
            tot=defaultdict(int)
            for kl in range(k+1):
                for ld in range(l+1):
                    for t,v in types(kl,k-kl,ld,l-ld).items(): tot[t]+=v
            want={(i,j):g[(k,l,i,j)] for i in range(l+1) for j in range(k+1) if g.get((k,l,i,j))}
            loc={(i,j):gl[(k,l,i,j)] for i in range(l+1) for j in range(k+1) if gl.get((k,l,i,j))}
            print(k,l,dict(tot)==want,"local gf equal:",dict(tot)==loc, sorted(want.items())[:5],flush=True)
E
time python3 -I scripts/types.py 7
python3 -c "
from math import *
a=sqrt(2+sqrt(2));r=sqrt(2)
print(a*(1+3*log(2)-log(1+r)/r+.5*log((a-r)/(a+r))-log((a-1)/(a+1))/2/r), a*(2*log(2)+1-log(a)))"; ls /TOOLS/python3; python3 -c "import numpy,scipy" ; /TOOLS/python3 -c "import mpmath,sympy,numpy,sys;print(sys.version,mpmath.__version__)"
````

### TOOL RESULT  2026-12-23T14:38:29

````
Exit code 1
One can however, consider local models of different range, for example, by allowing for a slightly larger range, corresponding e.g. to merging either single sites or $2\times 2$ squares to a large infected rectangle, rather than only single sites. For both the two-neighbour and Froböse models, a stronger form of locality can be established by increasing the range and leading to a $e^{\log^{O(1)}(1/p)}$ bound on Eq. 4 .

As a general strategy, the locality approach appears quite promissing for obtaining results of previously unavailable precision for more general models, by decoupling two substantial difficulties (proving locality from rough bounds and analysing the local model precisely). However, as noted already in [ 10 ] *Section 8.2, strong locality fails for the modified model, in the sense that the l.h.s. of Eq. 4 is at least of order $1/\sqrt{p}$, no matter the (fixed) range of the local model . In addition to several other difficulties of more technical nature, this makes the modified model a natural setting to develop a more robust version of the method, as provided in the present work. Indeed, since the seminal work of Holroyd [ 13 ] , showing that $\log\tau=\lambda_{1}/p+o(1/p)$ for all three models (with $\lambda_{1}=\pi^{2}/6$ for modified and Froböse, but $\lambda_{1}=\pi^{2}/18$ for two-neighbour), it was expected for the modified model to behave analogously to the others. For instance, in [ 6 ] , it was considered ‘surprising’ that their proof only applied to two-neighbour and Froböse, but not modified. A gap between the models was first proved to exist in [ 12 ] , giving the best bounds to date for the modified model:

$\frac{\pi^{2}}{6p}-\frac{o(1)}{p}\leqslant\log\tau\leqslant\frac{\pi^{2}}{6p}-\frac{\Omega(\log(1/p))}{\sqrt{p}},$

(5)

with high probability as $p\to 0$, at variance with Eq. 3 , but leaving it open to quantify the extent of the discrepancy. We also note that further discrepancies between modified and two-neighbour models have been found in the setting of polluted bootstrap percolation [ 5 , 4 ] which we will not discuss here.

Discrepancy between the modified and the other two models was also important for the bootstrap percolation paradox (the systematic and recurrent disagreement between numerical predictions of asymptotics and rigorous results). We refer the reader to [ 11 ] for a detailed account of this phenomenon and the reasons behind it, but only point out that the $\log(1/p)$ factor in Eq. 5 is a notable culprit in this affair.

Our main result is the following.

###### Theorem 1.1 .

For some $C>0$, the infection time $\tau$ of the modified model satisfies

$\lim_{p\to 0}{\mathbb{P}}_{p}\Bigg(\exp\left(\frac{\lambda_{1}}{p}-\frac{\lambda_{2}\log(1/p)}{\sqrt{p}}-\frac{C}{\sqrt{p}}\right)\leqslant\tau\\
\leqslant\exp\left(\frac{\lambda_{1}}{p}-\frac{\lambda_{2}\log(1/p)}{\sqrt{p}}-\frac{\lambda_{3}}{\sqrt{p}}+p^{-9/20}\right)\Bigg)=1,$

(6)

where $\lambda_{1}=\pi^{2}/6\approx 1.6449$, $\lambda_{2}=\sqrt{2+\sqrt{2}}/2\approx 0.92388$ and $\lambda_{3}=\sqrt{2+\sqrt{2}}(2\log 2+1-\log\sqrt{2+\sqrt{2}})\approx 3.2748$.

Theorem 1.1 proves [ 6 ] *Conjecture 2 and positively answers the finer [ 10 ] *Question 1 and the associated conjecture in [ 12 ] . The result also confirms the most precise numerics-based prediction [ 11 ] *Eq. (2) for the asymptotics of $\log\tau$ and the prediction of [ 11 ] for the locality level of the modified model (cf. Eq. 4 )

$|\log\tau-\log\tau^{\prime}|=O(1)/\sqrt{p}.$

(7)

Moreover, to our knowledge, Theorem 1.1 is the first instance in the history of bootstrap percolation of rigorous results confirming quantitative numerical predictions. Indeed, the constant $\lambda_{3}$ was estimated numerically in [ 11 ] to be approximately $3.270$ for the local modified model, only $0.2\%$ away from the exact value. We did not have an heuristic for the exact value when [ 11 ] was written. On the other hand, since we expect Eq. 7 to be sharp, the value of $
[... 6012 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T14:39:03

````
command:
cd /WORK; mkdir -p out/src out/runs; date -u >> notes.md; cp scripts/types.py out/src/types_enum.py
cat > out/src/ti.c <<'E'
/* Thermodynamic integration of log I_p(n x n), modified two-neighbour model.
   d log I / d theta = E[|A| | filled] - p n^2, theta=log(p/(1-p)). MCMC conditioned on filling.
   usage: ti n N sweeps seed ; prints log I at p=1/N^2 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
static uint64_t s[2]; static inline uint64_t rnd(){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline double U(){return (rnd()>>11)*(1.0/9007199254740992.0);}
static int n; static unsigned char A[66*66],B[66*66]; static int st[66*66];
static int filled(){ /* closure by queue */
  int w=n+2,top=0,c=0; memset(B,0,sizeof B);
  for(int y=1;y<=n;y++)for(int x=1;x<=n;x++)if(A[y*w+x]){B[y*w+x]=1;st[top++]=y*w+x;c++;}
  while(top){int u=st[--top]; int d[4]={1,-1,w,-w};
    for(int k=0;k<4;k++){int v=u+d[k],x=v%w,y=v/w; if(x<1||y<1||x>n||y>n||B[v])continue;
      if((B[v+1]|B[v-1])&&(B[v+w]|B[v-w])){B[v]=1;c++;st[top++]=v;}}}
  return c==n*n;}
int main(int c,char**v){ n=atoi(v[1]);double N=atof(v[2]);long sw=atol(v[3]);s[0]=atol(v[4])*7919+13;s[1]=88172645463325252ULL; for(int i=0;i<50;i++)rnd();
  int w=n+2; double p1=0.6,th1=log(p1/(1-p1)),p0=1/(N*N),th0=log(p0/(1-p0)); int G=(int)ceil((th1-th0)/0.15); double h=(th1-th0)/G,acc=0,var=0;
  /* start value: log I at p1 by direct sampling */
  long ok=0,T=20000; for(long t=0;t<T;t++){for(int y=1;y<=n;y++)for(int x=1;x<=n;x++)A[y*w+x]=U()<p1; ok+=filled();}
  double base=log((double)ok/T); int m=0;
  do{m=0;for(int y=1;y<=n;y++)for(int x=1;x<=n;x++)m+=A[y*w+x]=U()<p1;}while(!filled());
  int *pos=malloc(sizeof(int)*w*w); 
  for(int g=0;g<=G;g++){ double th=th1-g*h,p=1/(1+exp(-th)),r=p/(1-p),sum=0,s2=0; long cnt=0; double blk=0;long nb=0;
    m=0;for(int y=1;y<=n;y++)for(int x=1;x<=n;x++)if(A[y*w+x])pos[m++]=y*w+x;
    long steps=sw*(long)(n*4+20), burn=steps/5;
    for(long t=0;t<steps+burn;t++){ double q=U();
      if(q<0.5){ /* move an occupied site: same row, same column, or near */
        int i=rnd()%m,u=pos[i],x=u%w,y=u/w,X=x,Y=y; int k=rnd()%3; if(k==0)X=1+rnd()%n; else if(k==1)Y=1+rnd()%n; else {X=x-1+rnd()%3;Y=y-1+rnd()%3;}
        if(X>=1&&Y>=1&&X<=n&&Y<=n&&!A[Y*w+X]){A[u]=0;A[Y*w+X]=1; if(filled())pos[i]=Y*w+X; else {A[u]=1;A[Y*w+X]=0;}} }
      else if(q<0.75){ /* add: choose uniform site */
        int X=1+rnd()%n,Y=1+rnd()%n,z=Y*w+X; if(!A[z]&&U()<r*n*n/(m+1.0)){A[z]=1;pos[m++]=z;} }
      else { int i=rnd()%m,z=pos[i]; if(U()<m/(r*n*n)){A[z]=0; if(filled()){pos[i]=pos[--m];} else A[z]=1;} }
      if(t>=burn){sum+=m;cnt++;blk+=m; if(cnt%(steps/20)==0){double b=blk/(steps/20);s2+=b*b;nb++;blk=0;}} }
    double e=sum/cnt,d=e-p*n*n,wgt=(g==0||g==G)?0.5:1; acc+=wgt*h*d; double vb=(s2/nb-e*e)/(nb-1); if(vb>0)var+=wgt*wgt*h*h*vb; }
  double lI=base-acc; printf("n %d N %g logI %.4f se %.4f  (logI+2n logN)/N %.5f\n",n,N,lI,sqrt(var),(lI+2*n*log(N))/N); return 0;}
E
gcc -O3 -o runs/ti out/src/ti.c -lm; time ./runs/ti 4 4 200 1; ./scripts/exact I 4 4 | tee /tmp/e44; python3 -c "
from math import *
c=list(map(int,open('/tmp/e44').read().split()));p=1/16
print(log(sum(k*p**i*(1-p)**(16-i) for i,k in enumerate(c))))"
time ./runs/ti 32 16 20 1
````

### TOOL RESULT  2026-12-23T14:39:04

````
n 4 N 4 logI -7.5788 se 0.0623  (logI+2n logN)/N 0.87789

real	0m0.036s
user	0m0.031s
sys	0m0.004s
0 0 0 0 22 424 2236 5768 9064 9696 7480 4272 1812 560 120 16 1 
-7.73597495448069
n 32 N 16 logI -132.7951 se 1.6533  (logI+2n logN)/N 2.79066

real	0m1.092s
user	0m1.087s
sys	0m0.004s
````

### TOOL CALL Bash  2026-12-23T14:39:12

````
command:
cd /WORK; time ./runs/ti 4 4 40000 1; ./runs/ti 5 10 20000 2; ./scripts/exact I 5 5 > /tmp/e55; python3 -c "
from math import *
c=list(map(int,open('/tmp/e55').read().split()));p=1/100
print(log(sum(k*p**i*(1-p)**(25-i) for i,k in enumerate(c))))"
(for a in "8 8 20000" "16 16 20000" "16 8 20000" "32 16 6000"; do ./runs/ti $a 11; done > out/runs/ti_a.txt 2>&1 &)
(./runs/ti 32 32 8000 12 > out/runs/ti_b.txt 2>&1 &)
(./runs/ti 64 32 1500 13 > out/runs/ti_c.txt 2>&1 &)
(./runs/ti 64 64 1500 14 > out/runs/ti_d.txt 2>&1 &)
P=/PAPERS/2612.27602.txt; sed -n '2004,2100p' $P | cut -c1-600 | head -70; sed -n '755,776p' $P | cut -c1-700
````

### TOOL RESULT  2026-12-23T14:39:25

````
n 4 N 4 logI -7.7321 se 0.0044  (logI+2n logN)/N 0.83957

real	0m5.556s
user	0m5.538s
sys	0m0.000s
n 5 N 10 logI -18.3214 se 0.0106  (logI+2n logN)/N 0.47044
-18.345373822953892
###### Definition 5.1 (Frame) .

A framed rectangle is a rectangle $R(a,b;c,d)$ equipped with a label $s\in\{0,1,1^{\prime},1^{\prime\prime},2,2^{\prime},3,4\}$. We denote it by $F(a,b;c,d;s)$ and refer to $s$ as its frame state . For a framed rectangle $F=F(a,b;c,d;s)$ we set $F_{\circ}=R(a,b;c,d)$ and define the frame of $F$ by

$F_{\square}=\begin{cases}\varnothing&s=0,\\
B^{\rightarrow}(F_{\circ})&s=1,\\
B^{\rightarrow}(F_{\circ})\cup B^{\uparrow}(F_{\circ})\phantom{{}\cup B^{\leftarrow}(F_{\circ})\cup B^{\downarrow}(F_{\circ})}{}\cup B^{\nearrow}(F_{\circ})&s=2,\\
B^{\rightarrow}(F_{\circ})\cup B^{\uparrow}(F_{\circ})\cup B^{\leftarrow}(F_{\circ})\phantom{{}\cup B^{\downarrow}(F_{\circ})}\cup B^{\nearrow}(F_{\circ})\cup B^{\nwarrow}(F_{\circ})&s=3,\\
\phantom{B^{\rightarrow}(F_{\circ})\cup{}}B^{\uparrow}(F_{\circ})\cup B^{\leftarrow}(F_{\circ})\phantom{{}\cup B^{\downarrow}(F_{\circ})\cup B^{\nearrow}(F_{\circ})}\cup B^{\nwarrow}(F_{\circ})&s=2^{\prime},\\
\phantom{B^{\rightarrow}(F_{\circ})\cup B^{\uparrow}(F_{\circ})\cup{}}B^{\leftarrow}(F_{\circ})&s=1^{\prime},\\
B^{\rightarrow}(F_{\circ})\cup B^{\uparrow}(F_{\circ})\cup B^{\leftarrow}(F_{\circ})\cup B^{\downarrow}(F_{\circ})\cup\bigcup_{w\in\{\nearrow,\nwarrow,\searrow,\swarrow\}}B^{w}(F_{\circ})&s=4,\\
\phantom{B^{\rightarrow}(F_{\circ})\cup{}}B^{\uparrow}(F_{\circ})&s=1^{\prime\prime},\end{cases}$

see Fig. 10 . We denote $F_{\blacksquare}=F_{\circ}\cup F_{\square}$.

### 5.2 The framed rectangle Markov chain

Figure 9 : Here we represent all the frame states as framed rectangles.
Their respective buffers are featured in gray, while the transitions are shown as arrows under the following color code: green for buffer creations, blue for loops, orange for single buffer deletions, red for the transition with a double buffer deletion. Each rectangle (except for the one corresponding to the absorbing frame state 4) is decorated with a gray arrow that indicates the direction that will be explored next.
$0$ $1^{\prime\prime}$ $3$ $4$ $1$ $2$ $1^{\prime}$ $2^{\prime}$

Figure 10 : Transition probabilities $\pi={\mathbb{P}}_{p}(\mathcal{T}(F(0,0;a,b;s),F(-\alpha,-\beta;a+\gamma,b+\delta;s^{\prime})))$ of the framed rectangle Markov chain for the local modified model.

$s$
$s^{\prime}$
$\alpha$
$\beta$
$\gamma$
$\delta$
$-\log\pi$

0
1
0
0
0
0
$qb$

1
2
0
0
0
0
$q(a+1)$

2
3
0
0
0
0
$q(b+1)$

3
4
0
0
0
0
$q(a+2)$

2’
3
0
0
0
0
$q(b+1)$
###### Lemma 3.13 (Occurrence of decompositions) .

Let $Q$ be a rectangle with $Q=R(a,b)$ and $a\wedge b\geqslant 2$. If $\mathcal{I}(Q)$ occurs, then there exists a decomposition $(S,T)$ of $Q$ with $R=[S\cup T]=(x,y)+R(a^{\prime},b^{\prime})$ such that the following event occurs (see Fig. 5 ):

$(\mathcal{I}(S)\circ\mathcal{I}(T))\cap\mathcal{C}_{\mathrm{loc}}(R,R(0,y;a,y+b^{\prime}))\cap\mathcal{C}_{\mathrm{loc}}(R,R(x,0;x+a^{\prime},b)),$

(34)

recalling the notation in Eq. 15 .

Since the most convenient way to prove the (deterministic) Lemma 3.13 uses some of the notions introduced in Section 5 , we postpone the proof to Appendix A .

For positive integers $a,b$, set $I(a,b)={\mathbb{P}}_{p}(\mathcal{I}(R(a,b)))$. Applying Lemmas 3.13 , 2.2 and 21 , for $a,b\geqslant 2$, we obtain

$\displaystyle{(a_{1},b_{1},a_{2},b_{2},\alpha,\beta,\alpha^{\prime},\beta^{\prime})}$ $\textstyle{(a_{1},b_{1},a_{2},b_{2},\alpha,\beta,\alpha^{\prime},\beta^{\prime})}$ $\scriptstyle{(a_{1},b_{1},a_{2},b_{2},\alpha,\beta,\alpha^{\prime},\beta^{\prime})}$ $\scriptscriptstyle{(a_{1},b_{1},a_{2},b_{2},\alpha,\beta,\alpha^{\prime},\beta^{\prime})}$ $\begin{split}I(a,b)&\leqslant\sum_{(S,T)}{\mathbb{P}}_{p}(\mathcal{I}(S)){\mathbb{P}}_{p}(\mathcal{I}(T))\exp(-(a-a^{\prime})f(qb^{\prime})-(b-b^{\prime})f(a^{\prime}q))\\
&\begin{split}\leqslant 2\qquad\sum_{\mathchoice{\hbox to0.0pt{\hss$ 
[... 639 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T14:40:52

````
command:
cd /WORK; date -u; cat out/runs/ti_*.txt; cat > scripts/pred.py <<'E'
import math
a=math.sqrt(2+math.sqrt(2)); ic=1/(2+math.sqrt(2))
al=lambda i: math.sqrt(i*(1-2*i)/(1-i)); X=lambda i:(1-a*math.sqrt(i))/al(i)
def u(x):
    lo,hi=0.0,ic
    for _ in range(100):
        m=(lo+hi)/2
        if m==0 or X(m)>x: lo=m
        else: hi=m
    return 1/al((lo+hi)/2)
def simp(f,q,n=400):
    h=q/n; return h/3*(f(0)+f(q)+4*sum(f((2*k+1)*h) for k in range(n//2))+2*sum(f(2*k*h) for k in range(1,n//2)))
for x in (0.5,1,2):
    r=math.sqrt(x)
    print(x,"2L nonlocal",2*simp(lambda s: math.log(u(s*s))*2*s,r),"local",2*((x+a)*math.log(x+a)-a*math.log(a)-x))
E
python3 -I scripts/pred.py
````

### TOOL RESULT  2026-12-23T14:40:53

````
Wed Dec 23 14:40:52 UTC 2026
n 8 N 8 logI -22.9389 se 0.0251  (logI+2n logN)/N 1.29152
0.5 2L nonlocal 0.9111081525707938 local 0.7384924033776841
1 2L nonlocal 1.9406256942077786 local 1.691593684180095
2 2L nonlocal 4.414379360492999 local 4.100690259802487
````

### TOOL CALL Bash  2026-12-23T14:44:26

````
command:
cd /WORK; date -u; cat out/runs/ti_*.txt; cat out/log.md | tail -8; tail -12 out/sources.md; cat > out/proof.md <<'E'
# The third coefficient of the modified two-neighbour model

## 0. Statement, inputs, notation

**Model.** $A \subset Z^2$ is Bernoulli($p$). A site is added when it has at least one infected horizontal and at least one infected vertical nearest
neighbour. $\tau$ is the infection time of the origin. $\log$ is the natural logarithm. Throughout $a = \sqrt{2+\sqrt 2}$, $N = p^{-1/2}$ (a real number),
$q = -\log(1-p)$, $\lambda_1 = \pi^2/6$, $\lambda_2 = a/2$, $\lambda_3 = a(2\log 2 + 1 - \log a) = 3.27482...$

**Theorem 1.** Let
$$c = a\Big[1 + 3\log 2 - \tfrac{1}{\sqrt2}\log(1+\sqrt2) + \tfrac12 \log\frac{a-\sqrt2}{a+\sqrt2} - \tfrac{1}{2\sqrt2}\log\frac{a-1}{a+1}\Big] = 3.4655987...$$
Then $c > \lambda_3$ and, in probability as $p \to 0$,
$$\sqrt p\,\Big[\frac{\lambda_1}{p} - \frac{\lambda_2 \log(1/p)}{\sqrt p} - \log\tau\Big] \to c .$$

This is Conjecture 8.2 of [HMT] (arXiv:2612.27602) with the constant identified. The same argument gives Conjecture 8.1 there.

**Theorem 2.** For the local modified model, $\sqrt p\,[\lambda_1/p - \lambda_2\log(1/p)/\sqrt p - \log\tau_{loc}] \to \lambda_3$ in probability.

**Where the constant comes from.** $c - \lambda_3 = \int_0^\infty \log\frac{u(x)}{x+a}\,dx$, where $u(x)$ is the growth rate per line of a filled square of
side $xN$. It solves $(u-x)^2 = (2+\sqrt2)\,u^2 J(u^{-2})$, with $J$ the generating function of the $\oplus$-indecomposable separable permutations. In the
local model only one-point blocks are allowed, $J(t)$ is replaced by $t$, and $u = x + a$.

**Inputs taken from the literature.** Everything at side lengths up to a large constant times $N$ is proved here from scratch. From side $MN$ to side
$\Lambda = C_1\log(1/p)/p$ the proof uses these results of [HMT] as stated or proved there (a preprint of December 2026):

- (I1) Lemma 2.6 (quoted there from Holroyd 2003, Proposition 30): if $R$ is internally filled and $|R|>1$, there are rectangles $S,T \subsetneq R$ filled by
  disjoint subsets of $A$ with $[S\cup T] = R$. Also the BK and Harris inequalities, and Lemma 2.5 (Aizenman-Lebowitz).
- (I2) The one-dimensional bound (21), the inclusion (61), and the bounds on $\Omega(S,T)$ summed over $T$ in Section 4.3 (Lemmas 4.7, 4.12, 4.16, 4.17).
- (I3) Proposition 7.1, the upper bound for one coarse step of the double-local model.
- (I4) The lower bound for $\max_{x,y} P(C_{loc}(R(x,y;x+a,y+a),R(b,b)))$ which is what the proof of Proposition 6.1 there establishes, from their (123) on.
- (I5) Proposition 3.8, an a priori bound, used once for very elongated rectangles.

$C_1 \ll C_2$ are the constants of [HMT]. They are fixed large numbers and may be increased.

**Notation.** Rectangles are discrete, $w,h$ are width and height, $\phi = w+h$, sh and lng are the shorter and the longer side.
Two rectangles *touch* if their Euclidean distance is at most $\sqrt2$. Then $[S\cup T]$ is their hull, and in each coordinate the two intervals leave no gap.
The closure $[A]$ of a finite set is a union of pairwise non-touching rectangles, each filled by the points of $A$ in it, and any union of pairwise non-touching
rectangles is closed. $I(R) = P_p([A\cap R]=R)$. For $S\subset R$, $C(S,R) = P_p([S\cup(A\cap R)]=R)$. The second event depends only on $A\cap(R\setminus S)$, and
filling of $S$ followed by crossing from $S$ to $R$ fills $R$. We use the same letters for the events. Normalised quantities are
$$Z(R) = N^{\phi(R)} I(R), \qquad r = (w(R),h(R))/N .$$
If $R$ is filled then every row and every column of $R$ contains a point of $A$. If $R$ is crossed from $S$, then every row and column of $R$ that does not meet $S$
contains a point of $A\cap R$. We call these rows and columns the *new lines*, and write $(k,l)$ for the number of new columns and new rows.
Finally $\rho(s) = 1-e^{-qs}$ is the probability that $s$ given sites contain a point of $A$, and $\rho(s)\le ps$.

## 1. Separable blocks

A *perfect set* is a filling set of an $n\times n$ box with exactly one point in each row and each column.

**Lemma 1.1.** Let $R$ be a box, $S$ a sub-box at its lower left corner, $M$ the complementary box at the upper right corner (rows and columns not met by $S$). If
$A\subset S\cup M$ fills $R$, then $A\cap S$ fills $S$ and $A\cap M$ fills $M$.

*Proof.* By symmetry it is enough to treat $M$. Suppose $[A\cap M]\ne M$. Let $K_1$ be the component of $[A\cap M]$ that contains the lower left cell of $M$, if there is
one, and let $H$ be the hull of $S\cup K_1$ ($H=S$ if there is none). Let $X\subset M$ be another component. $X$ does not touch $H$. Indeed take $x\in X$, $y\in H$ at distance
at most $\sqrt2$. If $K_1$ does not exist, the only cell of $M$ within $\sqrt2$ of $S$ is the lower left cell, which is not in $X$. If $K_1$ exists, replace each coordinate of $y$ by its
maximum with the smallest coordinate of $M$. The new point lies in $K_1$ and is at least as close to $x$, so $X$ touches $K_1$, a contradiction. So $A$ is contained in a
union of pairwise non-touching rectangles, one of which is $H$, and $[A]=R$ forces $H=R$. Then $K_1=M$, a contradiction. $\square$

If $A\subset S\cup M$ as in the lemma with $S,M\neq\varnothing$, we call $A$ *$\oplus$-decomposable*. The mirror image (upper left and lower right corners) defines *$\ominus$-decomposable*.

**Lemma 1.2.** Let $\sigma(t)=\sum s_nt^n$ count perfect sets of the $n\times n$ box and let $J(t)=\sum i_nt^n$ count those that are not $\oplus$-decomposable. Then
$\sigma = J/(1-J)$ and
$$t = \frac{J(1-2J)}{1-J}. \tag{1.1}$$
Both series have non-negative coefficients, $J(t)=t+t^2+3t^3+11t^4+\dots$, radius of convergence $t_*=3-\sqrt8$, and converge at $t_*$ with
$J(t_*) = 1/(2+\sqrt2) = 1-1/\sqrt2$, $\sigma(t_*)=\sqrt2-1$.

*Proof.* Let $A$ be perfect, $n\ge2$, and take $S,T$ from (I1), filled by disjoint $A_1,A_2\subset A$. Every column of $S$ meets $A_1$, so $w(S)\le|A_1|$, and likewise for $T$. As $S,T$
leave no gap, $n\le w(S)+w(T)\le|A_1|+|A_2|\le n$. So the column ranges are disjoint, and in the same way the row ranges are disjoint. Hence $A$ is $\oplus$- or $\ominus$-decomposable. It is not both.
If it were, with a $\oplus$ cut after column $j$ and a $\ominus$ cut after column $j'$, the point in the first column has row at most $j$ and larger than $n-j'$, and the
point in the last column has row larger than $j$ and at most $n-j'$, which is impossible. By Lemma 1.1 a $\oplus$-decomposable perfect set splits at all its cuts into perfect
sets that are not $\oplus$-decomposable, and conversely any sequence of at least two such sets, put corner to corner, is perfect. So the $\oplus$-decomposable ones have generating function $J^2/(1-J)$,
and by reflection so do the $\ominus$-decomposable ones. Hence $\sigma=J/(1-J)$ and $J=t+J^2/(1-J)$, which is (1.1). The derivative of $J(1-2J)/(1-J)$ is
$(1-4J+2J^2)/(1-J)^2$, positive for $0\le J<1-1/\sqrt2$ and zero at the end point, where the value is $3-\sqrt8$. So $J$ is analytic on $[0,t_*)$ and singular at $t_*$, and by Pringsheim's theorem the radius is $t_*$.
Monotone convergence gives the values at $t_*$. $\square$

## 2. Crossings with a fixed number of new lines

**The trace monoid.** Consider letters $N,S,E,W$ (*strip letters*) and, for each corner NE, NW, SE, SW, one letter for each indecomposable block (*corner letters*: a perfect set that is not
$\oplus$-decomposable for NE and SW, not $\ominus$-decomposable for NW and SE). A letter *uses* the sides in its name. Two letters commute if and only if they use disjoint sets of sides.
A *trace* is a word up to exchanges of neighbouring commuting letters. Give weight $x\beta$ to $N,S$, weight $y\alpha$ to $E,W$, and $(\alpha\beta)^n$ to a corner block of size $n$. Let
$$P_{k,l}(x,y) = [\alpha^k\beta^l]\ \sum_{\text{traces}} \text{weight}.$$

**Lemma 2.1.** With $m=(1-x\beta)(1-y\alpha)$ and $J=J(\alpha\beta)$,
$$\sum_{k,l}P_{k,l}(x,y)\alpha^k\beta^l = \frac{1}{m^2-4mJ+2J^2} = \frac{1}{(m-(2+\sqrt2)J)(m-(2-\sqrt2)J)} =: Q(\alpha,\beta).$$
The series converges for $\alpha,\beta\ge0$ if $\alpha\beta\le t_*$, $x\beta<1$, $y\alpha<1$ and $m>(2+\sqrt2)J(\alpha\beta)$.

*Proof.* By the Cartier-Foata theorem the generating function of traces is the inverse of $\sum_C(-1)^{|C|}\text{weight}(C)$ over sets $C$ of pairwise commuting letters. Such a set uses each side at most once. Without
corner letters the sum is $(1-x\beta)^2(1-y\alpha)^2=m^2$. With exactly one corner letter, the two other sides are free for strip letters, which gives $-J m$ for each of four
corners. Two corner letters must be at opposite corners, which gives $2J^2$. For the convergence look at the ray $(s\alpha,s\beta)$, $0\le s\le1$. Along it $m$ decreases from 1 and $J$ increases from 0, so
the denominator stays positive on $[0,1]$. It is analytic on $[0,1)$ and continuous on $[0,1]$, so by Pringsheim's theorem the series in $s$, which has non-negative coefficients, converges on $[0,1)$, and by monotone
convergence also at $s=1$, with a finite sum. $\square$

**Lemma 2.2.** Fix $k,l$ and $0<\varepsilon<M$. Uniformly over rectangles $S$ with sides $xN,yN$, $\varepsilon\le x,y\le M$,
$$N^{k+l}\sum_{R}C(S,R) = P_{k,l}(x,y)+O(1/N),$$
where $R$ runs over the $(k+1)(l+1)$ rectangles that contain $S$ and have $k$ more columns and $l$ more rows.

*Proof.* Let $\omega=A\cap(R\setminus S)$. A new line is hit either by a *strip point* (a point whose other coordinate is in the range of $S$) or by a point in one of the four corner boxes of $R\setminus S$, which
lies on two new lines. Put $D=3(k+l)+3$. Call a set $H\subset R\setminus S$ *exact* if each new line contains exactly one point of $H$ and every point is on a new line. If $H$ has $n_s$ strip points and $n_c$ corner points, this means $n_s+2n_c=k+l$.
Call it *generic* if any two strip points differ by at least $D$ in the coordinate that lies in the range of $S$ (when both are in the row direction or both in the column direction), and if this coordinate
has distance at least $D$ from the ends of the range of $S$.

(a) *Only exact generic sets matter.* If $R$ is crossed, $\omega$ contains a minimal set $H$ that hits all new lines, with $|H|\le k+l$ and $n_s+2n_c\ge k+l$. There are $O(N^{n_s})$ such $H$ with given
$(n_s,n_c)$, each has probability $p^{n_s+n_c}=N^{-2n_s-2n_c}$ to be in $\omega$. The total is $O(N^{-(n_s+2n_c)})$. So the $H$ with $n_s+2n_c>k+l$ contribute $O(N^{-(k+l)-1})$. Non-generic exact
sets are a fraction $O(1/N)$ of all exact sets and also contribute $O(N^{-(k+l)-1})$. Finally, $H$ exact and $\omega\ne H$ costs another factor $p|R\setminus S|=O(1/N)$. Hence, with $\mathcal H$ the set of
exact generic $H$ that cross from $S$ to $R$, $C(S,R)=\sum_{H\in\mathcal H}P(\omega=H)+O(N^{-(k+l)-1})$, the events are disjoint, and $P(\omega=H)=p^{|H|}(1+O(1/N))$.

(b) *Every $H\in\mathcal H$ is given by a word.* Induct on $k+l\ge1$. Some component $T$ of $[H]$ touches $S$, otherwise $S\cup[H]$ would be closed. Suppose $T$ contains a strip point $z$ in the range of the columns of $S$
(the other case is the same). All columns of $T$ contain points of $H\cap T$. By genericity no other point of $H$ lies in the column of $z$ or in a column next to it. So $T$ has width 1 and the column of $z$ contains no
other point, and a filled box of width 1 is full, so $T=\{z\}$. Then $z$ lies in the new row next to $S$. This is a strip letter. If $T$ contains no strip point, it lies in one corner box, because otherwise it would have columns or rows in the range of $S$ without points
of $H$. So $T$ touches $S$ exactly at a corner, say NE. $T$ is filled by $H\cap T$, which has exactly one point in each row and column of $T$, so it is a perfect set. The first block $T_1$ of its $\oplus$-decomposition (Lemma 1.1) is a corner letter.
In both cases $S_1=[S\cup\{z\}]$ or $[S\cup T_1]$ is a rectangle. The remaining points of $H$ form an exact set for the pair $S_1\subset R$ and cross from $S_1$ to $R$. Points in the corner boxes stay in the corner
boxes of $S_1$, because each new line has only one point. Strip points stay strip points with the same free coordinate. So the induction continues with genericity understood with respect to the original $S$.

(c) *A trace and the free coordinates of its strip letters determine $H$, and conversely.* Exchanging two neighbouring letters with disjoint sides does not change the set of points, since strip points have free coordinates in the range of the original $S$. So $H$ is a
function of the trace with labelled strip letters. For the converse let $w=a_1w'$ and $w''=b_1b_2\cdots$ be two words that give the same $H$. We show that $a_1$ can be moved to the front of $w''$. Removing it from both and
using induction then proves the claim. Suppose first $a_1=N$ with strip point $z$, in the first new row above $S$. Let $b_i$ be the first letter of $w''$ that uses the side $N$. Its rows start at the first new row above $S$, so $b_i$ contains the only point of
$H$ in this row, which is $z$, a strip point. Thus $b_i$ is a strip letter equal to $a_1$, and $b_1,\dots,b_{i-1}$ do not use $N$ and commute with it. Now let $a_1$ be a NE block $T_1$, and let $b_i$ be the first letter of $w''$ that uses $N$ or $E$. The points of $H$ in the first new row above $S$
and in the first new column to the right of $S$ belong to $T_1$, hence lie in the NE corner box. So $b_i$ is not a strip letter and not a NW or SE block. It is a NE block $T_1'$ whose lower left cell is that of $T_1$. If $T_1\ne T_1'$, one is strictly contained in the other, say $T_1\subsetneq T_1'$. The rows and columns of $T_1$
have their only points in $T_1$, so $H\cap T_1'$ is contained in $T_1$ and the complementary box, and $T_1'$ is $\oplus$-decomposable, a contradiction. So $b_i=a_1$, and the letters before it use neither $N$ nor $E$ and commute with it. Other letters are treated in the same way.
Conversely, every word with generic labels produces a set in $\mathcal H$ for exactly one $R$.

(d) *Counting.* For a trace with $i$ letters among $N,S$ and $j$ letters among $E,W$ there are $(xN)^i(yN)^j(1+O(1/N))$ generic labellings, and $|H|=i+j+n_c$ with $k+l=i+j+2n_c$. So its contribution to $N^{k+l}\sum_RC(S,R)$ is
$N^{k+l-2(i+j+n_c)}(xN)^i(yN)^j(1+O(1/N))=x^iy^j(1+O(1/N))$. $\square$

## 3. The rate function and the potential

**Lemma 3.1.** For every $x\ge0$ the equation $(u-x)^2=(2+\sqrt2)u^2J(u^{-2})$ has a unique solution $u=u(x)$ with $u\ge u_0:=1+\sqrt2$, $u\geq x$. The function $u$ is continuous, strictly increasing, $u(0)=u_0$, smooth on
$(0,\infty)$, and $x+a<u(x)\le x+u_0$, $u(x)=x+a+O((1+x)^{-2})$.

*Proof.* Note $u_0^{-2}=3-\sqrt8=t_*$. Put $\psi(u)=a\,(u^2J(u^{-2}))^{1/2}$ with $u^2J(u^{-2})=1+\sum_{n\ge2}i_nu^{-2(n-1)}$. It is strictly decreasing on $[u_0,\infty)$, larger than $a$, and $\psi(u)=a+O(u^{-2})$. At $u_0$ it equals $a u_0(2+\sqrt2)^{-1/2}=u_0$.
So $x=u-\psi(u)$ increases strictly from 0 to $\infty$ on $[u_0,\infty)$. Its derivative is at least 1 for $u>u_0$. All claims follow. $\square$

Let $\ell=\log u$, $L(x)=\int_0^x\ell$, and for $x,y\ge0$, $m=(x+y)/2$ (with $0\log0=0$)
$$\Phi(x,y)=2L(m)+2m\log m-x\log x-y\log y .$$

**Lemma 3.2.** Let $x,y>0$ and $(\mathcal A,\mathcal B)=\nabla\Phi(x,y)$.
1. $\mathcal A=\log\frac{m\,u(m)}{x}$ and $\mathcal B=\log\frac{m\,u(m)}{y}$.
2. $\mathcal A+\mathcal B\ge2\log u(m)\ge\log(3+\sqrt8)$, both $\mathcal A,\mathcal B\ge\kappa_0:=\log\frac{1+\sqrt2}2>0.188$, and $\mathcal A\ge\log y$, $\mathcal B\ge\log x$.
3. $\alpha=e^{-\mathcal A}$, $\beta=e^{-\mathcal B}$ satisfy $x\beta<1$, $y\alpha<1$, $\alpha\beta\le t_*$ and $(1-x\beta)(1-y\alpha)\ge(2+\sqrt2)J(\alpha\beta)$.
4. $\Phi$ is continuous, non-decreasing in each variable, superadditive ($\Phi(s)+\Phi(t)\le\Phi(s+t)$), and $\Phi(x,y)\ge\min(x,y)\log(3+\sqrt8)+\kappa_0|x-y|$.

*Proof.* (1) is a direct computation. (2) $\mathcal A+\mathcal B=\log(m^2u^2/(xy))$ and $xy\le m^2$, $u\ge1+\sqrt2$. Also $m/x\ge1/2$, and $mu\ge m^2\ge xy$. (3) $x\beta=y\alpha=xy/(mu)\le m/u<1$, and $\alpha\beta=xy/(m^2u^2)\le u^{-2}\le t_*$. By the
equation for $u$, $(1-x\beta)(1-y\alpha)\ge(1-m/u)^2=(2+\sqrt2)J(u^{-2})\ge(2+\sqrt2)J(\alpha\beta)$. (4) Monotonicity follows from (2). Write $\Phi=2(L(m)-m\log2)+E(x,y)$ with $E(x,y)=x\log\frac{x+y}x+y\log\frac{x+y}y$. $E$ is concave and
homogeneous of degree 1, hence superadditive. $L$ is convex with $L(0)=0$, hence superadditive. The lower bound follows by integrating (2) along the diagonal up to $\min(x,y)$ and then along a straight segment. $\square$

Part 3 says that the rates given by $\nabla\Phi$ are admissible in Lemma 2.1 (at the boundary of the domain of convergence only for $x=y$). This is what makes the diagonal the optimal path.

## 4. A counting bound for all filling sets

For a box $R(\mathsf a,\mathsf b)$ of width $\mathsf a$ and height $\mathsf b$ let $g_n(\mathsf a,\mathsf b)$ be the number of inclusion-minimal filling sets with $n$ points. Each row and column is hit, so $n\ge\max(\mathsf a,\mathsf b)$.

**Lemma 4.1.** Let $a_*,b_*\ge1$, $y_1,y_2\in(0,1)$ and
$$D=\tfrac12\Big[\Big(\frac2{1-y_1}+a_*y_1\Big)\Big(\frac2{1-y_2}+b_*y_2\Big)-4\Big].$$
If $D<t_*$ and $x_0=t_*-D$, then for all $\mathsf a\le a_*$, $\mathsf b\le b_*$: $\sum_ng_n(\mathsf a,\mathsf b)\,x_0^n\,y_1^{n-\mathsf a}y_2^{n-\mathsf b}\le\sqrt2-1$.

*Proof.* Let $G(x)=\sum_n x^n\sum_{\mathsf a\le a_*,\mathsf b\le b_*}g_n(\mathsf a,\mathsf b)y_1^{n-\mathsf a}y_2^{n-\mathsf b}$, and let $G^\oplus,G^\ominus$ count the decomposable sets and $G^{mix}$ those with at least two points which are neither. A $\oplus$-decomposable minimal set $A\subset S\cup M$ splits into $A\cap S$, $A\cap M$, which
fill $S$ and $M$ by Lemma 1.1 and are minimal because $A$ is. The number of points, the width and the height are additive. Splitting until no part is $\oplus$-decomposable gives, coefficient by coefficient, $G^\oplus\le\sum_{j\ge2}\mathcal J^j$ with $\mathcal J=G-G^\oplus$. By reflection $G^\ominus=G^\oplus$.
Hence $\mathcal J\le x+G^{mix}+\sum_{j\ge2}\mathcal J^j$.

Let $A$ be counted by $G^{mix}$. By (I1) there are $S,T$ filled by disjoint $A_1,A_2\subset A$ with hull $R$. By minimality $A=A_1\sqcup A_2$ and $A_1,A_2$ are minimal. Let $o_1=w(S)+w(T)-w(R)\ge0$, $o_2=h(S)+h(T)-h(R)\ge0$. If $o_1=o_2=0$ then $S,T$ sit corner to corner and $A$ is
decomposable. So $(o_1,o_2)\ne(0,0)$. The weight of $A$ is the product of the weights of $A_1$ and $A_2$ times $y_1^{o_1}y_2^{o_2}$. Given the shapes and $o_1$, the horizontal relative position of $T$ and $S$ has 2 values if $o_1<\min(w(S),w(T))$ and at most $a_*$ values if $o_1=\min(w(S),w(T))\ge1$. The same holds vertically. Summing over the two orders
of the pair and dividing by 2 gives $G^{mix}\le D\,G^2$ coefficientwise.

Let $\hat J,\hat G$ be the power series with $\hat J=x+D\hat G^2+\hat J^2/(1-\hat J)$, $\hat G=\hat J/(1-\hat J)$. The coefficient of $x^n$ on the right sides only involves lower coefficients of $\hat G$ and $\hat J$, so by induction the coefficients of $G,\mathcal J$ are at most those of $\hat G,\hat J$. By Lemma 1.2, $\hat G=\sigma(x+D\hat G^2)$. If $\hat G_{<n}$ is the truncation to powers below $n$ and
$\hat G_{<n}(x_0)\le\sqrt2-1$, then $\hat G_{<n+1}(x_0)\le\sigma(x_0+D\hat G_{<n}(x_0)^2)\le\sigma(x_0+D)=\sigma(t_*)=\sqrt2-1$. Induction on $n$ finishes the proof. $\square$

**Lemma 4.2.** Let $B_1,B_2>0$, $y_i=B_i/N<1$, and $x_0$ as in Lemma 4.1 with $x_0B_1B_2\ge2$. Then for $\mathsf a\le\mathsf b$, $\mathsf a\le a_*$, $\mathsf b\le b_*$: $Z(R(\mathsf a,\mathsf b))\le x_0^{-\mathsf a}(x_0B_1)^{-(\mathsf b-\mathsf a)}$.

*Proof.* By the union bound $Z\le\sum_ng_nN^{\mathsf a+\mathsf b-2n}=\sum_n[g_nx_0^ny_1^{n-\mathsf a}y_2^{n-\mathsf b}]\,x_0^{-n}B_1^{\mathsf a-n}B_2^{\mathsf b-n}$. The bracket is at most $\sqrt2-1$, $n\ge\mathsf b$, and the other factor decreases by at least 2 from $n$ to $n+1$. So
$Z\le2(\sqrt2-1)x_0^{-\mathsf b}B_1^{\mathsf a-\mathsf b}$. $\square$

**Corollary 4.3.** (a) For every $\eta>0$ there are $\delta,N_0$ such that for $N\ge N_0$ and all $R$ with lng$(R)\le\delta N$: $Z(R)\le\big((3+\sqrt8)e^\eta\big)^{sh(R)}\le\exp(N\Phi(r)+\eta\phi(R))$.
(b) For all $\delta,M>0$ there are $\varepsilon,N_0$ such that for $N\ge N_0$ and all $R$ with sh$(R)\le\varepsilon N$ and $\delta N\le$ lng$(R)\le MN$: $Z(R)\le\exp(N\Phi(r))$. In fact $Z(R)\le6^{sh(R)}e^{-(lng(R)-sh(R))}$.

*Proof.* (a) Take $a_*=b_*=\delta N$ and $B_1=B_2=7$. As $\delta\to0$ and $N\to\infty$, $D\to0$ and $x_0\to t_*=1/(3+\sqrt8)>1/7$. So $x_0B_1\ge1$ and $x_0B_1B_2\ge2$. Use Lemma 3.2(4). (b) Let the width be the shorter side. Take $a_*=\varepsilon N$, $b_*=MN$, $B_1=\nu/\varepsilon$, $B_2=\nu/M$, $\nu=10^{-3}$. For $N$
large $D\le\frac12[(2+\nu)^2-4]+10^{-3}<t_*-1/6$, so $x_0\ge1/6$. If $\varepsilon$ is small, $x_0B_1B_2\ge\nu^2/(6\varepsilon M)\ge2$ and $6\varepsilon/\nu\le1/e$. So $Z\le6^{\mathsf a}e^{-(\mathsf b-\mathsf a)}$. If also $\varepsilon\le\delta/11$, then $\mathsf b-\mathsf a\ge10\mathsf a$, so $6^{\mathsf a}e^{-(\mathsf b-\mathsf a)}\le1\leq\exp(N\Phi(r))$. $\square$

## 5. Upper bound at scale $N$

**Proposition 5.1.** For all $M,\eta_0>0$ there is $N_0$ such that $Z(R)\le\exp(N\Phi(r)+\eta_0N)$ for all $N\ge N_0$ and all rectangles $R$ with $\phi(R)\le MN$.

*Proof.* Let $0<\eta<1$. Choose $\delta$ from Corollary 4.3(a) with $\eta/4$ in place of $\eta$, then $\varepsilon$ from Corollary 4.3(b), then $K$ large, then $N$ large. Constants $C$ below may depend on $\eta,\delta,\varepsilon,M$, but not on $K,N$. Put
$$E(\phi)=\eta\phi+C_0\log N\,\Big(\frac{4\phi}{\delta N}-1\Big)_+ .$$
We show $Z(R)\le\exp(N\Phi(r)+E(\phi(R)))$ by induction on $\phi(R)$. This proves the proposition, as $E(MN)\le\eta MN+O(\log N)$.
If lng$(R)\le\delta N$ or sh$(R)\le\varepsilon N$, Corollary 4.3 gives the claim. So let lng$(R)>\delta N$, sh$(R)>\varepsilon N$.

If $R$ is filled, apply (I1) repeatedly and always continue with the child of larger semi-perimeter. This gives $R=R_0\supset R_1\supset\cdots$, ending with one site, where $R_{j-1}=[R_j\cup T_j]$, $\phi(T_j)\le\phi(R_j)$ and $R_j,T_j$ are filled disjointly. Let $j$ be the first index with $\phi(R)-\phi(R_j)\ge K$. Put
$S=R_j$, $T=T_j$, $R'=R_{j-1}$, so $\phi(R)-\phi(R')<K$. One of the following cases occurs.

**Case (i): $\phi(R)-\phi(S)\le K^2$.** The probability is at most $\sum_SI(S)C(S,R)$. Let $R$ have $k$ more columns and $l$ more rows than $S$, $\Delta=k+l\in[K,K^2]$, $s=(x,y)$. The sides of $S$ are at least $\varepsilon N/2$. By Lemma 2.2 (translate, so that a sum over the positions of $S$ in $R$ is the sum over $R$ there) the terms with
given $(k,l)$ contribute to $Z(R)$ at most $Z(S)[P_{k,l}(x,y)+C_K/N]$. Let $(\mathcal A,\mathcal B)=\nabla\Phi(s)$ and choose $\eta'$ with $(1-\eta')^{-1}=e^{\eta/4}$. By Lemma 3.2(3) and strict monotonicity the point $\alpha'=(1-\eta')e^{-\mathcal A}$, $\beta'=(1-\eta')e^{-\mathcal B}$ satisfies the hypothesis of Lemma 2.1
with strict inequality, and by compactness $Q(\alpha',\beta')\le C$ for all $x,y\in[\varepsilon/2,M]$. So
$P_{k,l}(x,y)\le C\alpha'^{-k}\beta'^{-l}=Ce^{\eta\Delta/4}e^{k\mathcal A+l\mathcal B}$. As $\Phi$ is smooth on $[\varepsilon/2,M]^2$, $k\mathcal A+l\mathcal B\le N(\Phi(r)-\Phi(s))+C_K/N$. For $N$ large the term $C_K/N$ added to $P_{k,l}$ is smaller than $e^{N(\Phi(r)-\Phi(s))}\geq1$. With the induction hypothesis, case (i) contributes at most
$$e^{N\Phi(r)+E(\phi(R))}\sum_{\Delta\ge K}(\Delta+1)\,C e^{\eta\Delta/4-\eta\Delta}\le\tfrac13e^{N\Phi(r)+E(\phi(R))}$$
for $K$ large.

**A bound for the last lines.** For $R'\subset R$ with $\phi(R)-\phi(R')=\Delta''<K$ we have $N^{\Delta''}C(R',R)\le C_K':=(2K)^{K}(M+1)^K$. Indeed all new lines must be hit. Choose which new columns and rows are hit in pairs by a common corner point, in at most $K^K$ ways, each pair with probability $p$. Every other new line is hit with probability at most $(MN+K)p\le2(M+1)/N$.

In the remaining cases $\phi(R)-\phi(S)>K^2$. Then $R'=[S\cup T]$ has $k$ more columns and $l$ more rows than $S$ with $k+l>K^2-K$, and we use the BK inequality and independence: the probability is at most $\sum C(R',R)\,P(\cdot)$ with $P(\cdot)$ either $I(S)I(T)$ or $I(S)C(S,R')$. There are at most $K^4$ choices of $R'$, and $(k+1)(l+1)$ positions of $S$ in $R'$ for given $k,l$. Let
$r',s,t$ be the normalised side vectors of $R',S,T$, and $o_1=w(T)-k\ge0$, $o_2=h(T)-l\ge0$ (no gaps).

**Case (ii): $\phi(T)\le\delta N$, or $k=0$, or $l=0$.** If $k=0$, all $l$ new rows are hit, so $N^lC(S,R')\le(w(S)/N)^l\le e^{N(\Phi(r')-\Phi(s))}$ by Lemma 3.2(2) ($\mathcal B\ge\log x$, and $x$ is constant on the segment from $s$ to $r'$). The case $l=0$ is the same. Let $k,l\ge1$ and $\phi(T)\le\delta N$. For given $S,R'$ the horizontal range of $T$ is
determined by $w(T)$, since $T$ must contain all new columns, on one side or on both, and in the second case the range of $T$ is that of $R'$. The same holds vertically. So by Corollary 4.3(a), with sh$(T)\le\min(k,l)+o_1+o_2$,
$$\sum_TN^{k+l}I(T)\le\sum_{o_1,o_2\ge0}N^{-o_1-o_2}\big((3+\sqrt8)e^{\eta/4}\big)^{\min(k,l)+o_1+o_2}\le2e^{\eta(k+l)/4}(3+\sqrt8)^{\min(k,l)}\le2e^{\eta(k+l)/4}e^{N(\Phi(r')-\Phi(s))}.$$
The last step integrates Lemma 3.2(2) along the path from $s$ which first increases both coordinates by $\min(k,l)/N$. With the induction hypothesis for $S$ and $\Phi(r')\le\Phi(r)$, case (ii) contributes at most $e^{N\Phi(r)+E(\phi(R))}\,2K^4C_K'\sum_{\Delta'>K^2-K}(\Delta'+1)^3e^{-3\eta\Delta'/4}$. As $\log C_K'=O(K\log K)$, this is at most $\frac13e^{N\Phi(r)+E(\phi(R))}$ for $K$ large.

**Case (iii): $k,l\ge1$ and $\phi(T)>\delta N$.** Then also $\phi(S)>\delta N$. Put $o=o_1+o_2$, so $\phi(S)+\phi(T)=\phi(R')+o$ and $s+t=r'+(o_1,o_2)/N$. The coordinates of $r'$ are at least $\varepsilon/2$, so $\nabla\Phi$ is bounded on the relevant region and $\Phi(s)+\Phi(t)\le\Phi(s+t)\le\Phi(r')+Co/N$ by Lemma 3.2(4). By the induction hypothesis for $S$ and $T$
$$N^{\phi(R')}I(S)I(T)=N^{-o}Z(S)Z(T)\le\exp\big(N\Phi(r')+Co-o\log N+E(\phi(S))+E(\phi(T))\big),$$
$$E(\phi(S))+E(\phi(T))\le E(\phi(R'))+\eta o+\frac{4C_0\log N}{\delta N}\,o-C_0\log N .$$
For $N$ large the terms with $o$ sum to at most 0. The number of triples $(R',S,T)$ is at most $(MN+1)^{12}$, so with $C_0=13$ and $N$ large case (iii) contributes at most $\frac13e^{N\Phi(r)+E(\phi(R))}$. $\square$

## 6. Lower bound at scale $N$

**Proposition 6.1.** For every $X>0$: $\liminf_{N\to\infty}\frac1N\log Z(R_X)\ge2L(X)$, where $R_X$ is a square of side $\lfloor XN\rfloor$.

*Proof.* Fix $x>0$ and put $\alpha=\beta=1/u(x)$ in Lemma 2.1 with $y=x$. Then $m=(2+\sqrt2)J$. On the ray $(s\alpha,s\alpha)$ the function $Q$ tends to infinity as $s\uparrow1$. So $\sum_{k,l}P_{k,l}(x,x)u(x)^{-(k+l)}=\infty$. Hence for every $J_0$ there are $k,l$ with $j=k+l\ge J_0$ and $P_{k,l}(x,x)\ge u(x)^j/j^3$, because otherwise
the sum would be finite. By symmetry $P_{l,k}(x,x)=P_{k,l}(x,x)$. The coefficients of $P_{k,l}$ are non-negative, so $P_{k,l}(x',y')\ge P_{k,l}(x,x)$ for $x',y'\ge x$.

Let $\varepsilon>0$ and let $\varepsilon=x_0<x_1<\dots<x_n=X$ have mesh at most $\varepsilon$. Choose $(k_i,l_i)$ for $x=x_i$ as above. From a filled square of side in $[x_iN,x_{i+1}N]$ make a crossing with $(k_i,l_i)$ new lines, then one with $(l_i,k_i)$ new lines, each at the best position. Crossings through successive rectangles use disjoint sets of
sites. By Lemma 2.2 the two steps multiply $Z$ by at least $(1-o(1))\,[P_{k_i,l_i}(x_i,x_i)/(j_i+1)^2]^2\ge(1-o(1))\,u(x_i)^{2j_i}j_i^{-6}(j_i+1)^{-4}$, and the side grows by $j_i$. Repeat this until the side is within $j_i$ of $x_{i+1}N$, and add the missing lines one by one, each with a factor bounded below. So $\log Z$ grows by at least
$N(x_{i+1}-x_i)(2\log u(x_i)-20\log(J_0+1)/J_0)-o(N)$ (for $J_0\geq 3$). At the start, $I(R_\varepsilon)\ge p^{\lfloor\varepsilon N\rfloor}$ by a full diagonal, so $Z(R_\varepsilon)\ge1$. Let $N\to\infty$, then $J_0\to\infty$, then $\varepsilon\to0$. $\square$
E
````

### TOOL RESULT  2026-12-23T14:44:26

````
Wed Dec 23 14:44:26 UTC 2026
n 8 N 8 logI -22.9389 se 0.0251  (logI+2n logN)/N 1.29152
n 16 N 16 logI -63.3101 se 0.0856  (logI+2n logN)/N 1.58829
n 16 N 8 logI -37.8375 se 0.0879  (logI+2n logN)/N 3.58808
- 2026-12-23 13:57 Read the problem entry, review thread, main paper intro and open problems.
- 2026-12-23 14:02 Read the locality proof. Its loss above side M/sqrt(p) looks like exp(eps(M)/sqrt(p)), so the question reduces to scale 1/sqrt(p). Not proved yet.
- 2026-12-23 14:02 Two web searches found no newer result on the third term.
- 2026-12-23 14:02 Exact enumeration: minimal filling sets of n x n boxes number 1, 2, 6, 22, 90. Growth monotonicity held in 5,790 exact comparisons.
- 2026-12-23 14:02 Separable permutations below side 0.176/sqrt(p) give a derived gap of at least 0.0234 over lambda_3. Needs a full write-up.
- 2026-12-23 14:02 Gap insertion (85,964 cases) and chain inclusion (41,897 cases) showed no violation. Decision: attempt a full proof.
- 2026-12-23 14:16 Prior-work search: no proof of convergence found in the literature or by public issue search. The strict gap alone is already sketched in arXiv:2612.27602, Remark 8.3, and arXiv:2404.07903, Section 8.2.
  Read Sections 1, 2, 4, 5.3, 6.1, 8, Appendix A, and parts of 3 and 7. Taken: Theorem 1.1, Conjectures 8.1 and 8.2, Remark 8.3, Propositions 3.8, 4.1, 6.1, 7.1.

Opened in the prior-work search (2026-12-23):
- Hartarsky, Teixeira, "Bootstrap percolation is local", https://arxiv.org/abs/2404.07903. Section 8. Taken: why strong locality fails for the modified model, Question 1.
- Hartarsky, Teixeira, "Locality approach to the bootstrap percolation paradox", https://arxiv.org/abs/2410.01619. Selected passages. Taken: numerical third term 6.54/sqrt(p) for the log density of the local modified model.
- Hartarsky, "Sensitive bootstrap percolation second term", https://arxiv.org/abs/2303.14910. Sections 2 and 3. Taken: second-order upper bound on tau.
- Gravner, Holroyd, "Slow convergence in bootstrap percolation", https://arxiv.org/abs/0705.1347. Outline, start of Section 4, open problems. Taken: Lemma 15.
- Bringmann, Mahlburg, "Improved bounds on metastability thresholds and probabilities for generalized bootstrap percolation", https://arxiv.org/abs/1001.1977. Abstract and Theorem 1.1.
- "Higher order corrections for anisotropic bootstrap percolation", https://arxiv.org/abs/1611.03294. Abstract. Taken: a sharp third-order term is known for that model.
- "Percolating sets and the operad of permutations", https://arxiv.org/abs/2411.00753. Abstract and introduction theorem. Taken: percolating permutation matrices are the separable ones.
- Huibregtse, Lemus-Vidales, Vella, "Bootstrap Percolation, Indecomposable Permutations, and the n-Kings problem", https://arxiv.org/abs/2508.02030. Abstract. Taken: Schroeder number count.
- "Stretched exponential asymptotics for bases of triangular bootstrap percolation", https://arxiv.org/abs/2607.18901. Abstract only.
````

### TOOL CALL Bash  2026-12-23T14:47:00

````
command:
cd /WORK; echo "- proof.md sections 0-6 written $(date -u)" >> notes.md
python3 - <<'E'
s=open('out/proof.md').read()
s=s.replace("$\\max_{x,y} P(C_{loc}(R(x,y;x+a,y+a),R(b,b)))$ which is what","the crossing probability $\\max_{Q} P(C_{loc}(Q,R_b))$, with $R_b$ a square of side $b$ and $Q\\subset R_b$ a square of side $\\mathsf a$, which is what")
open('out/proof.md','w').write(s)
E
cat >> out/proof.md <<'E'

## 7. Functions at the scale $1/q$

Let $f(z)=-\log(1-e^{-z})$, so $\rho(s)=e^{-f(qs)}$, $\int_0^\infty f=\lambda_1$, $h(z)=\frac{a}{2\sinh(z/2)}$ and $h_p(z)=\log(1+\sqrt p\,h(z))$. Put for $z\ge0$
$$F(z)=\int_0^zf(qt)\,dt,\qquad G(z)=\int_0^zh_p(qt)\,dt,\qquad \mathbf P(x,y)=4F(m)-F(x)-F(y)-2G(m),\quad m=\tfrac{x+y}2 .$$
Here $x,y,m$ are lengths and not normalised. For a rectangle $V$ write $\mathbf P(V)=\mathbf P(w(V),h(V))$. Let $L_{loc}(x)=\int_0^x\log(u+a)du$, $\Phi_{loc}(x,y)=2L_{loc}(m)+2m\log m-x\log x-y\log y$ and
$$\Delta(x)=L(x)-L_{loc}(x)=\int_0^x\log\frac{u(v)}{v+a}dv,\qquad \Delta_\infty=\lim_{x\to\infty}\Delta(x).$$
By Lemma 3.1 the integrand is positive and $O((1+v)^{-3})$, so $0<\Delta_\infty<\infty$.

**Lemma 7.1.** (a) $G(\infty)=N\big[\frac a2\log(1/p)+\lambda_3\big]+o(N)$. (b) For fixed $M$, uniformly over rectangles $V$ with $\phi(V)\le MN$ and $v$ its normalised side vector, $-\mathbf P(V)=-\phi(V)\log N+N\Phi_{loc}(v)+o(N)$.

*Proof.* (a) Let $P=a\sqrt p$ and $\theta=p^{1/4}$. For $z\le\theta$, $h_p(z)=\log(1+P/z)+O(Pz)$. So $\int_0^\theta h_p=P\log(\theta/P)+P+o(P)$. For $z\ge\theta$, $h_p(z)=\sqrt p\,h(z)+O(P^2/z^2)$ and $\int_\theta^\infty\frac{P\,dz}{2\sinh(z/2)}=-P\log\tanh(\theta/4)=P\log(4/\theta)+o(P)$. The sum is
$P[\log(4/P)+1]+o(P)=a\sqrt p\,[\frac12\log(1/p)+2\log2-\log a+1]+o(\sqrt p)$. Divide by $q=p(1+O(p))$. (b) $f(z)=-\log z+O(z)$ gives $F(xN)=N(x\log N-x\log x+x)+O(1)$, and $G(mN)=N\int_0^m\log(1+a/v)dv+o(N)=N(L_{loc}(m)-m\log m+m)+o(N)$, uniformly. Insert this in $\mathbf P$. $\square$

**Lemma 7.2 (closed form).** $\lambda_3+\Delta_\infty=c$, and $\Delta_\infty>0$.

*Proof.* Let $w=\sqrt{J(u^{-2})}$ along the curve $u=u(x)$. Then $x=u-auw$, $w$ decreases from $w_0=(2+\sqrt2)^{-1/2}=1/a$ at $u=u_0$ to 0, and by (1.1) with $t=u^{-2}$, $u=\frac1w\sqrt{\frac{1-w^2}{1-2w^2}}$. For $U=u(X)$, integration by parts gives
$$\int_0^X\log u(x)dx=X\log U-\int_{u_0}^U\frac{x}{u}du=X\log U-(U-u_0)+a\int_{u_0}^Uw\,du,\qquad \int_{u_0}^Uw\,du=[uw]_{u_0}^U+\int_{w(U)}^{w_0}u\,dw .$$
Here $u_0w_0=u_0/a$, and $uw\to1$ as $u\to\infty$. Also $L_{loc}(X)=(X+a)\log(X+a)-a\log a-X$ and $U=X+a+O(X^{-2})$. Hence
$$\Delta_\infty=\lim_{U\to\infty}\Big[-a\log U-a+u_0+a\log a+a-u_0+a\int_{w(U)}^{w_0}u\,dw\Big]=a\lim_{U\to\infty}\Big[\log a-\log U+\int_{w(U)}^{w_0}\sqrt{\tfrac{1-w^2}{1-2w^2}}\frac{dw}w\Big].$$
Substitute $r=\sqrt{(1-w^2)/(1-2w^2)}$, that is $w^2=\frac{r^2-1}{2r^2-1}$. The integrand becomes $\frac{r^2dr}{(2r^2-1)(r^2-1)}=\big(\frac1{r^2-1}-\frac1{2r^2-1}\big)dr$, with primitive $\frac12\log\frac{r-1}{r+1}-\frac1{2\sqrt2}\log\frac{\sqrt2r-1}{\sqrt2r+1}$. At $w_0$ we have
$r^2=\frac{2+\sqrt2}2$, so $r=a/\sqrt2$. As $w\to0$, $r=1+w^2/2+O(w^4)$ and $w(U)=(1+o(1))/U$, so the primitive at the lower end is $-\log U-\log2+\frac1{\sqrt2}\log(1+\sqrt2)+o(1)$. Therefore
$$\Delta_\infty=a\Big[\log a+\log2-\tfrac1{\sqrt2}\log(1+\sqrt2)+\tfrac12\log\tfrac{a-\sqrt2}{a+\sqrt2}-\tfrac1{2\sqrt2}\log\tfrac{a-1}{a+1}\Big].$$
Adding $\lambda_3=a(2\log2+1-\log a)$ gives $c$. Positivity was noted above. $\square$

**Lemma 7.3 (what the potential gains).** For $x,y>0$ let $D(x,y)=f(qx)+f(qy)-2f(qm)\ge0$. As differential forms
$$f(qx)dy+f(qy)dx-d\mathbf P=\big(D(x,y)+h_p(qm)\big)(dx+dy). \tag{7.1}$$
There is an absolute constant $C$ such that for small $q$ and $0<x\le y\le1/q^2$, with $X=qx$,
$$\sqrt q\,h(qx)-h_p(qm)-D(x,y)\le Cq\big(X^{-2}+\log(1/q)\big). \tag{7.2}$$

*Proof.* $\partial_x\mathbf P=2f(qm)-f(qx)-h_p(qm)$ and the same with $y$, which gives (7.1). $D\ge0$ because $f$ is convex. For (7.2) note first $\sqrt q\,h(z)-h_p(z)\le(\sqrt q-\sqrt p)h(z)+\frac p2h(z)^2\le Cq(1+z^{-2})$, by $\log(1+v)\ge v-v^2/2$. It remains to bound
$\sqrt q\,(h(X)-h(qm))-D$. Put $g(z)=\frac1{2\sinh(z/2)}$. Then $f''=g^2$, $h=ag$, $|h'(z)|=\frac a2\coth(z/2)g(z)$. Let $\mu=qm$, $\zeta=\mu-X$. As $f''>0$,
$$D=\int_0^\zeta\int_{-s}^{s}f''(\mu+v)dv\,ds\ge\int_0^\zeta\int_0^sf''(\mu-v)dv\,ds=\int_0^\zeta w\,g(X+w)^2dw .$$
So the quantity is at most $\int_0^\zeta(b\,g-w\,g^2)dw$ with $z=X+w$ and $b=\sqrt q\,\frac a2\coth(z/2)$. For $w\le\sqrt q$ bound the integrand by $bg\le C\sqrt q(1+X^{-2})$, which contributes $Cq(1+X^{-2})$. For $w>\sqrt q$ the integrand is at most $b^2/(4w)$, and it is positive only if
$w<b/g=\sqrt q\,a\cosh(z/2)$. Where $z\le2$ this means $w\le3\sqrt q$, and $b^2\le Cq/X^2$, so the contribution is at most $CqX^{-2}\int_{\sqrt q}^{3\sqrt q}dw/w\le CqX^{-2}$. Where $z>2$, $b^2\le Cq$ and the contribution is at most $Cq\int_{\sqrt q}^{1/q}dw/w\le Cq\log(1/q)$. $\square$

## 8. Lower bound for the filling probability of a critical square

**Proposition 8.1.** There is a side $\Lambda'\in[\Lambda/2,\Lambda]$ with $\log I(R(\Lambda',\Lambda'))\ge-\frac{2\lambda_1}q+2G(\infty)+2\Delta_\infty N-o(N)$.

*Proof.* Fix $X$ and start from a filled square of side $\mathsf a_0=\lfloor XN\rfloor$. Let $\mathsf a_{i+1}=\mathsf a_i+\lceil\mathsf a_i^{2/3}\rceil$ and let $\Lambda'$ be the last term not larger than $\Lambda$. By (I4), for some position $Q$ of a square of side $\mathsf a_i$ in the square of side $\mathsf a_{i+1}$ the crossing probability $C_{loc}(Q,\cdot)\le C(Q,\cdot)$ is at least
$$\exp\Big(-\frac2q\int_{q\mathsf a_i}^{q\mathsf a_{i+1}}f+(2-q^{5/54})(\mathsf a_{i+1}-\mathsf a_i)h_p(q\mathsf a_i)-C_1^2\log(1/q)\Big).$$
There are at most $q^{-1/3}\log^{1/2}(1/q)$ steps, so the logarithms cost $o(N)$. As $h_p$ decreases, $\sum(\mathsf a_{i+1}-\mathsf a_i)h_p(q\mathsf a_i)\ge G(\Lambda')-G(\mathsf a_0)$. By Lemma 7.1(a) the factor $q^{5/54}$ costs $o(N)$, and $G(\infty)-G(\Lambda')=o(1)$ for $C_1$ large. With Proposition 6.1 and $\frac2q\int_{q\mathsf a_0}^\infty f=\frac{2\lambda_1}q-2F(\mathsf a_0)$,
$$\log I(R(\Lambda',\Lambda'))\ge-2XN\log N+2NL(X)-\frac{2\lambda_1}q+2F(\mathsf a_0)+2G(\infty)-2G(\mathsf a_0)-o(N).$$
By Lemma 7.1(b) on the diagonal, $2F(\mathsf a_0)-2G(\mathsf a_0)=2XN\log N-2NL_{loc}(X)+o(N)$, because $\Phi_{loc}(X,X)=2L_{loc}(X)$. So the error-free part is $-\frac{2\lambda_1}q+2G(\infty)+2N\Delta(X)$. Let $p\to0$ and then $X\to\infty$. $\square$

## 9. Upper bound for the filling probability of critical rectangles

**Proposition 9.1.** Uniformly over rectangles $R$ with sides at most $\Lambda$ and $\phi(R)\ge\Lambda/2$: $\log I(R)\le-\frac{2\lambda_1}q+2G(\infty)+2\Delta_\infty N+o(N)$.

Let $b_0\ge1$ be a large constant, sent to infinity at the end, after $p\to0$. Put $s_0=b_0^2N$. Constants $C$ may depend on $C_1,C_2$ but not on $b_0$. $C_{2loc}$, $\Omega(S,T)$, $T'$, $\bar R$, and *double-local split* are as in [HMT], Sections 2 and 4. $\bar R$ is the three-fold expansion of $R$.

### 9.1 Reduction to double-local growth from a base rectangle

Call $B$ a *base* if $|B|<b_0/p$. Let $\mathcal I_B(R)$ be the event that some base $B\subset R$ is filled and $C_{2loc}(B,R)$ occurs, and $\bar{\mathcal I}_B(R)=\bigcup_{R\subset R''\subset\bar R}\mathcal I_B(R'')$. Both are increasing events.

**Lemma 9.2.** For all $R$ with sides at most $\Lambda$: $I(R)\le\exp(Cb_0^{-1/4}N+o(N))\,P(\bar{\mathcal I}_B(R))$.

*Proof.* Let $\Psi(R)=I(R)/P(\bar{\mathcal I}_B(R))$. If $R$ is a base, $\Psi(R)\le1$. Otherwise, by (61) of [HMT], if $R$ is filled then either the double-local filling event holds (then $\mathcal I_B(R)$ holds, with $B$ a single site), or there is a split $(S,T)$ in $R$ that is not double-local with
$I(S)\circ I(T)\circ C_{2loc}([S\cup T],R)$. If $[S\cup T]$ is a base, $\mathcal I_B(R)$ holds. So, choosing the order with sh$(S)\ge$ sh$(T)$,
$$\Psi(R)\le1+\sum_{(S,T)}\frac{P(I(S)\circ I(T)\circ C_{2loc}([S\cup T],R))}{P(\bar{\mathcal I}_B(R))}\le1+\sum_{(S,T)}\Omega(S,T)\Psi(S),\qquad |[S\cup T]|\ge b_0/p. \tag{9.1}$$
The second inequality is proved as Lemma 4.5 of [HMT]. If $\bar{\mathcal I}_B(S)$ holds through $B\subset S''$, $S\subset S''\subset\bar S$, and $C_{2loc}(S,S+T')$ and $C_{2loc}([S\cup T],R)$ hold, then the double-local closure of $B$ in the hull of $S''\cup(S+T')\cup R$ is a rectangle between $R$ and $\bar R$, so $\bar{\mathcal I}_B(R)$ holds.
Then use the BK inequality for the numerator and Harris for the denominator, and the definition of $\Omega$.

For $b_0\ge C_2^5$ all pairs in (9.1) belong to the family $\mathcal D_0$ of [HMT], (87), since $p|S+T'|\ge b_0$. Their Section 4.3 bounds $\sum_T\Omega(S,T)$ for fixed $S$ of dimensions $(c,d)$. For long side of $T$ at least $\log^5(1/p)$ and sh$(T)\le1/(C_2q)$, unless both lng$(T)$ and sh$(S)$ are at most $\log^{18}(1/p)$, it is at most $e^{-\log^4(1/p)}$ (Lemma 4.16).
For sh$(T)>1/(C_2q)$ it is at most $\Lambda^4e^{-1/(C_2^3q)}$ (Lemma 4.7). If lng$(T)$, sh$(S)\le\log^{18}(1/p)$, it is at most $\Lambda^4e^{\log^{20}(1/p)}$ (Lemma 4.12). For the remaining small $T$ it is at most $C_1(pcd)^{-3}$ if $pcd\le\log^{18}(1/p)$ and at most $C_1C_2^9\log^9(1/p)(pcd)^{-3}$ otherwise (Lemma 4.17). In this last case sh$(S)>2$ lng$(T)$ by
their (96), so $pcd\ge p|S+T'|/4\ge b_0/4$. Splits that are not double-local have $c<w(R)$, $d<h(R)$, and there are at most $4(w(R)-c)(h(R)-d)$ translates of $S$ in $R$. So with $\Psi(\mathsf a,\mathsf b)=\Psi(R(\mathsf a,\mathsf b))$, $\mathsf l=\log(1/p)$,
$$\Psi(\mathsf a,\mathsf b)\le1+\sum_{c<\mathsf a,\,d<\mathsf b}(\mathsf a-c)(\mathsf b-d)\,\omega(c,d)\,\Psi(c,d),\qquad
\omega(c,d)=\frac{\mathsf L(c,d)}{(pcd)^3}\mathbb 1_{pcd\ge b_0/4}+e^{-\mathsf l^4/2}+\mathbb 1_{c\wedge d\le\mathsf l^{18}}e^{\mathsf l^{21}},$$
with $\mathsf L=4C_1$ if $pcd\le\mathsf l^{18}$ and $\mathsf L=4C_1C_2^9\mathsf l^9$ otherwise. Iterating, $\Psi(\mathsf a,\mathsf b)$ is at most the sum over chains $(c_1,d_1)<\dots<(c_n,d_n)=(\mathsf a,\mathsf b)$, increasing strictly in both coordinates, of $\prod_i(c_{i+1}-c_i)(d_{i+1}-d_i)\omega(c_i,d_i)$. Cut each chain into at most four consecutive parts.

*Part 1: $c_i\wedge d_i\le\mathsf l^{18}$.* There are at most $\mathsf l^{18}$ such indices, each with at most $\Lambda^2$ choices and a factor at most $\Lambda^2(e^{\mathsf l^{21}}+4C_1C_2^9\mathsf l^9+1)$. The total is $e^{O(\mathsf l^{40})}=e^{o(N)}$. *Part 2: $c_i\wedge d_i>\mathsf l^{18}$, $pc_id_i<b_0/4$.* Only the term $e^{-\mathsf l^4/2}$ is present, and the sum over all such chains is at most
$\sum_n(\Lambda^4e^{-\mathsf l^4/2})^n\le2$. *Parts 3 and 4: $b_0/4\le pc_id_i\le\mathsf l^{18}$, and $pc_id_i>\mathsf l^{18}$.* In each part $\mathsf L$ is constant. We show that for a chain part starting at $(c_1,d_1)$ with $pc_1d_1\ge\vartheta\ge1$ the sum over chains to any fixed end point is at most
$$\exp\big(12\,\mathsf L^{1/4}\vartheta^{-1/4}N+O(\mathsf l^2)\big). \tag{9.2}$$
With $\vartheta=b_0/4$ and $\vartheta=\mathsf l^{18}$ this gives $e^{Cb_0^{-1/4}N}$ and $e^{o(N)}$. The at most $\Lambda^8$ choices of the points where the parts begin cost $e^{O(\mathsf l)}$, and the lemma follows.

*Proof of (9.2).* Choose $\lambda,\mu>0$ with $\lambda\mu=16\sqrt{\mathsf L}\,p^{-3/2}$ and $\lambda c_1^{-1/2}=\mu d_1^{-1/2}$. Let
$$V(c,d)=\exp\Big(\int_{c_1}^c\lambda t^{-3/2}dt+\int_{d_1}^d\mu t^{-3/2}dt\Big)\,\Lambda^{10(\lfloor\log_2c\rfloor+\lfloor\log_2d\rfloor)} .$$
Let $\Sigma(c,d)$ be the sum over chains from $(c_1,d_1)$ to $(c,d)$. Then $\Sigma(c_1,d_1)=1\le V(c_1,d_1)$, and $\Sigma\le V$ follows by induction if $\sum_{c<\mathsf a,d<\mathsf b}(\mathsf a-c)(\mathsf b-d)\omega(c,d)V(c,d)\le V(\mathsf a,\mathsf b)$. The terms where $c,\mathsf a$ or $d,\mathsf b$ lie in different dyadic blocks sum to at most
$\Lambda^{-10}\Lambda^4(\mathsf L+1)V(\mathsf a,\mathsf b)\le\frac14V(\mathsf a,\mathsf b)$, because $pcd\ge1$. The terms with $e^{-\mathsf l^4/2}$ sum to at most $\frac14V(\mathsf a,\mathsf b)$. In the other terms $c>\mathsf a/2$, $d>\mathsf b/2$, and with $\theta_1=\lambda\mathsf a^{-3/2}$, $\theta_2=\mu\mathsf b^{-3/2}$ they are at most
$$\frac{64\,\mathsf L}{p^3\mathsf a^3\mathsf b^3}V(\mathsf a,\mathsf b)\sum_{i\ge1}ie^{-i\theta_1}\sum_{j\ge1}je^{-j\theta_2}\le\frac{64\,\mathsf L}{p^3\mathsf a^3\mathsf b^3}\cdot\frac{\mathsf a^3\mathsf b^3}{\lambda^2\mu^2}V(\mathsf a,\mathsf b)=\tfrac14V(\mathsf a,\mathsf b),$$
as $\sum_iie^{-i\theta}=\frac1{4\sinh^2(\theta/2)}\le\theta^{-2}$. Finally the exponent in $V$ is at most $2\lambda c_1^{-1/2}+2\mu d_1^{-1/2}=4(\lambda\mu)^{1/2}(c_1d_1)^{-1/4}\le16\,\mathsf L^{1/4}p^{-3/4}(p/\vartheta)^{1/4}=16\,\mathsf L^{1/4}\vartheta^{-1/4}N$. (So (9.2) holds with 16 in place of 12, which changes nothing.) $\square$

### 9.2 Growth from side about $s_0$

By Lemma 9.2 we have to bound $P(\mathcal I_B(R''))$ for the at most $(3\Lambda)^4$ rectangles $R''$ between $R$ and $\bar R$. Their sides are at most $3\Lambda$ and $\phi(R'')\ge\Lambda/2$.

**Lemma 9.3.** If $C_{2loc}(S,R'')$ occurs and $S\ne R''$, there is a rectangle $V$ with $S\subset V\subsetneq R''$ such that $C_{2loc}(S,V)$ and $C_{2loc}(V,R'')$ occur and $R''$ has $(i,j)$ more columns and rows than $V$ with $(i,j)\in\{(1,0),(0,1),(1,1),(2,2)\}$.

*Proof.* This is the argument for (131) in [HMT]. Let $x\in S$ be the germ and $A'\subset A\cap(R''\setminus S)$ minimal such that the double-local closure of $S\cup A'$ from $x$ is $R''$. Among proper subsets $A''$ of $A'$ choose one whose closure $V$, a rectangle, has maximal $\phi$. By minimality $V\ne R''$. By the definition of the dynamics, either some $z\in A'\setminus V$ is at distance at most
$\sqrt2$ from $V$, or the double-local mechanism applies to two points of $A'\setminus V$ at a corner of $V$. Adding these points gives a rectangle that is larger by $(1,0),(0,1),(1,1)$ or $(2,2)$. It is $R''$ by the maximality of $V$. $\square$

So on $\mathcal I_B(R'')$ there is a chain $B=R_1\subset R_2\subset\dots\subset R_n=R''$ with such steps, all $C_{2loc}(R_i,R_j)$, $i<j$, occur, and all $R_i$ are filled. We define a starting rectangle $S$. If $\phi(B)<s_0$, let $S$ be the first $R_i$ with $\phi(R_i)\ge s_0$, so $\phi(S)\le s_0+3$. If $\phi(B)\ge s_0$ let $S=B$.

**Lemma 9.4.** In both cases $I(S)\le\exp(-\mathbf P(S)+2\Delta_\infty N+o(N))$ uniformly, for $b_0$ large.

*Proof.* If $\phi(S)\le s_0+3$, Proposition 5.1 and Lemma 7.1(b) give $\log I(S)\le-\phi(S)\log N+N\Phi(s)+o(N)=-\mathbf P(S)+N(\Phi-\Phi_{loc})(s)+o(N)$, and $\Phi-\Phi_{loc}=2\Delta(m)\le2\Delta_\infty$. Let $S=B$ be a base with sides $\mathsf a\le\mathsf b$, $\mathsf a+\mathsf b\ge s_0$. Then $\mathsf b\ge b_0^2N/2$ and $\mathsf a\le b_0N^2/\mathsf b\le2N/b_0$, so
$\mathsf b/\mathsf a\ge b_0^3/4$. We show $I(B)\le e^{-\mathbf P(B)}$.

*(1) $q\mathsf b\le1$.* From $-\log z\le f(z)\le-\log z+z$ we get $F(m)\le m\log\frac1{qm}+m+\frac{qm^2}2$ and $F(z)\ge z\log\frac1{qz}+z$. With $2m=\mathsf a+\mathsf b$, $m\ge\mathsf b/2$, this gives $\mathbf P(B)\le4F(m)-F(\mathsf a)-F(\mathsf b)\le(\mathsf a+\mathsf b)\log\frac1{q\mathsf b}+C\mathsf b$ with an absolute constant $C$.
If $\mathsf a\ge C_2\mathsf b^{2/3}$, (I5) gives, in the form valid for $C_2\mathsf b\ge p^{1/2}\mathsf a^2$ (true since $\mathsf a\le\mathsf b\leq 1/q$),
$$-\log I(B)\ge(\mathsf a+\mathsf b)f(q\mathsf a)-\mathsf a\log\frac{C_2^2\mathsf b^2N^2}{\mathsf a^4}-O(\mathsf a)\ge(\mathsf a+\mathsf b)\log\frac1{q\mathsf a}-2\mathsf a\log\frac{\mathsf b}{\mathsf a}-2\mathsf a\log\frac N{\mathsf a}-C\mathsf a .$$
As $\mathsf a\log(N/\mathsf a)\le N\le\mathsf b$, we get $-\log I(B)-\mathbf P(B)\ge(\mathsf b-\mathsf a)\log\frac{\mathsf b}{\mathsf a}-C\mathsf b\ge0$ for $b_0$ large. If $\mathsf a<C_2\mathsf b^{2/3}$, use that all rows (say) of length $\mathsf a$ are hit: $-\log I(B)\ge\mathsf b\log\frac1{p\mathsf a}$. Then $-\log I(B)-\mathbf P(B)\ge\mathsf b\log\frac{\mathsf b}{\mathsf a}-\mathsf a\log\frac1{q\mathsf b}-C\mathsf b\ge0$ for
small $p$, since $\mathsf b\ge N$ implies $\log\frac{\mathsf b}{\mathsf a}\to\infty$ and $\mathsf a\log\frac1{q\mathsf b}\le C_2\mathsf b^{2/3}\log N\cdot2=o(\mathsf b)$.
*(2) $q\mathsf b>1$.* Then $\mathsf a\le2b_0$ for small $p$, and $-\log I(B)\ge\mathsf b\log\frac1{p\mathsf a}\ge\frac1q\log\frac1{2b_0p}\ge\frac{4\lambda_1}q\ge\mathbf P(B)$ for small $p$. $\square$

**Selecting a sequence.** Call a rectangle $V$ *strange* if lng$(V)\ge\frac{C_2}2$sh$(V)$, lng$(V)\ge\frac1{2C_1q}$ and sh$(V)\le\frac{C_1}q$. A filled $V$ has all its lines of length sh$(V)$ hit, so $I(V)\le\exp(-\text{lng}(V)f(q\,\text{sh}(V)))$, and this is at most $e^{-C_1/q}$ for strange $V$ ([HMT], (136)). So the event that some strange rectangle inside $R''$ is filled has probability at most
$(3\Lambda)^4e^{-C_1/q}$, which is negligible in Proposition 9.1 as $C_1>2\lambda_1+1$. From now on no filled rectangle is strange.

Call $V$ *terminal* if $\phi(V)\ge\Lambda/2$, or if lng$(V)\ge C_2$sh$(V)$ and sh$(V)>C_1/q$. Starting from $V_0=S$ we select $V_0\subset V_1\subset\cdots$ from the chain $(R_i)$ until a terminal rectangle is reached. This happens because $R''$ is terminal. Let $V_i$ be non-terminal.
- *Elementary step*, if lng$(V_i)\ge C_2$sh$(V_i)$: $V_{i+1}$ is the next element of the chain. As $V_i$ is neither terminal nor strange, lng$(V_i)<\frac1{2C_1q}$.
- *Coarse step*, if lng$(V_i)<C_2$sh$(V_i)$: $V_{i+1}$ is the next element of the chain with $\phi(V_{i+1})\ge\phi(V_i)+\lceil\phi(V_i)^{2/3}\rceil$, or $R''$ if there is none. In the second case we would have $\phi(R'')<\Lambda/2+\Lambda^{2/3}$, and we may avoid it by calling $V$ terminal already if $\phi(V)\ge\Lambda/4$. We do this from now on.

The crossings $V_i\to V_{i+1}$ use disjoint sets of sites. So the probability that $S$ is filled and a given sequence $S=V_0,\dots,V_n$ is selected is at most $I(S)\prod_iP(C_{2loc}(V_i,V_{i+1}))$.

**Lemma 9.5 (elementary steps).** If $C_2$ is larger than an absolute constant and $b_0$ is large, then for every $V$ from which an elementary step is made, $\sum_{V'}P(C_{2loc}(V,V'))e^{\mathbf P(V')-\mathbf P(V)}\le1$, where $V'$ runs over all possible next rectangles.

*Proof.* Let $V$ have sides $x\le y$, $y\ge C_2x$, $qy\le\frac1{2C_1}$, $y\ge s_0/2$, and let $V'$ have $i$ more lines in the direction that increases $x$ and $j$ more in the other direction, $i,j\le2$. Since $m\ge y/2$ and $1-e^{-z}\ge\frac23z$ for $z\le\frac12$, $e^{-f(qm)}\ge qy/3$. Also $e^{f(qx')}\ge\frac1{qx'}\ge\frac1{3qx}$ for $x\le x'\le x+2$, and the same for $y$. By
$\partial_x\mathbf P\le2f(qm)-f(qx)$ and $\partial_y\mathbf P\le2f(qm)-f(qy)$,
$$e^{-(\mathbf P(V')-\mathbf P(V))}\ge\Big(\frac{(qy)^2}{27qx}\Big)^i\Big(\frac{(qy)^2}{27qy}\Big)^j=\Big(\frac{qy^2}{27x}\Big)^i\Big(\frac{qy}{27}\Big)^j .$$
All new lines must be hit. A new line that increases $x$ has length $y$ and is hit within $V$'s range with probability at most $qy$, and the other kind with probability at most $qx$. A corner cell of $V'\setminus V$ hits one line of each kind and has probability $p\le q$. So $P(C_{2loc}(V,V'))$ is at most $qy$, $qx$, $q^2xy+q$, $C(q^2xy+q)^2$ for $(i,j)=(1,0),(0,1),(1,1),(2,2)$. (In the last case a corner
cell used for one line only is not more likely than a strip up to a constant, as $x,y\ge1$.) The products with $e^{\mathbf P(V')-\mathbf P(V)}$ are at most $\frac{27x}y$, $\frac{27x}y$, $729\big(\frac{x^2}{y^2}+\frac x{qy^3}\big)$ and $C$ times the square of the third. Now $\frac xy\le\frac1{C_2}$ and $\frac x{qy^3}\le\frac1{C_2qy^2}\le\frac{8}{C_2b_0^4}$. There are at most 17 rectangles $V'$, counting positions. $\square$

**Lemma 9.6 (coarse steps).** If a coarse step is made from $V$, then $\sum_{V'}P(C_{2loc}(V,V'))e^{\mathbf P(V')-\mathbf P(V)}\le e^{\text{err}(V)}$ with
$$\text{err}(V)=C\big(\log(1/q)+N^2\phi(V)^{-4/3}+q\log(1/q)\phi(V)^{2/3}\big),\qquad\sum_i\text{err}(V_i)\le\frac{CN}{b_0^2}+o(N)$$
for every selected sequence, the sum being over coarse steps.

*Proof.* Let $V'$ be a possible next rectangle. As $\phi(V)\ge s_0$ is large, lng$(V)<C_2$sh$(V)$ implies lng$(V')\le2C_2$sh$(V')$, sh$(V')\ge\phi(V)/(1+2C_2)\ge C_2/\sqrt q$ for $b_0$ large, and lng$(V')\le\Lambda$. Also $\phi(V')-\phi(V)-\lceil\phi(V)^{2/3}\rceil\in\{0,1,2,3\}$. So (I3) applies: with $\mathsf a=$ sh$(V')$ and $\gamma$ the path $\gamma_{V,V'}$ of [HMT], (25), from the
sides of $V$ to those of $V'$,
$$-\log P(C_{2loc}(V,V'))\ge\int_\gamma(f(qx)dy+f(qy)dx)-\sqrt q\,h(q\mathsf a)(\phi(V')-\phi(V))-C_2^6\Big(\log\frac1q+\frac1{q\mathsf a^{4/3}}\Big).$$
On $\gamma$ we have $x\wedge y\le\mathsf a$, so $h(q\mathsf a)\le h(q(x\wedge y))$. By (7.1) and (7.2) the right side is at least $\mathbf P(V')-\mathbf P(V)-\int_\gamma Cq\big((q(x\wedge y))^{-2}+\log\frac1q\big)(dx+dy)-C_2^6(\dots)$. On $\gamma$, $x\wedge y\ge$ sh$(V)\ge\phi(V)/(1+C_2)$, and $\gamma$ has length at most $2\phi(V)^{2/3}$ in $dx+dy$. There are at most $(3\Lambda)^4$ rectangles $V'$. This
gives the first claim. For the sum note that at most $2^{i/3}+1$ coarse steps start with $\phi(V)\in[2^i,2^{i+1})$. So $\sum N^2\phi^{-4/3}\le CN^2/s_0=CN/b_0^2$. The number of coarse steps is $O(\Lambda^{1/3})=o(N/\log(1/q))$, and $\sum q\log(1/q)\phi^{2/3}\le Cq\log(1/q)\Lambda=O(\log^2(1/q))$. $\square$

**Lemma 9.7 (terminal rectangles).** If $V$ is terminal then $\mathbf P(V)\ge\frac{2\lambda_1}q-2G(\infty)-o(1)$.

*Proof.* Let $\bar\tau(z)=\int_z^\infty f(qt)dt$, a convex function, so $F(z)=\frac{\lambda_1}q-\bar\tau(z)$ and $\mathbf P(V)=\frac{2\lambda_1}q-4\bar\tau(m)+\bar\tau(x)+\bar\tau(y)-2G(m)$. If $\phi(V)\ge\Lambda/4$, convexity gives $-4\bar\tau(m)+\bar\tau(x)+\bar\tau(y)\ge-2\bar\tau(m)$, and $m\ge\Lambda/8$, so $\bar\tau(m)\le\frac2qe^{-qm}\leq \frac{2}{q}p^{C_1/8}\to0$ for $C_1>8$. If $x=$ sh$(V)>C_1/q$ and
$y\ge C_2x$, then $m\ge C_2x/2$ and $4\bar\tau(m)\le\frac8qe^{-qC_2x/2}\le\frac1qe^{-qx}\le\bar\tau(x)$, since $f(z)\ge e^{-z}$. $\square$

*Proof of Proposition 9.1.* Summing over the selected sequences from the last step backwards, with Lemmas 9.5, 9.6 and 9.7,
$$P(\mathcal I_B(R''))\le(3\Lambda)^4e^{-C_1/q}+\sum_SI(S)e^{\mathbf P(S)}\exp\Big(-\frac{2\lambda_1}q+2G(\infty)+\frac{CN}{b_0^2}+o(N)\Big).$$
There are at most $(3\Lambda)^4$ rectangles $S$. Lemmas 9.4 and 9.2 give $\log I(R)\le-\frac{2\lambda_1}q+2G(\infty)+2\Delta_\infty N+Cb_0^{-1/4}N+o(N)$. Let $p\to0$, then $b_0\to\infty$. $\square$

## 10. From filling probabilities to the infection time

**Proof of Theorem 1.** Put $\mathsf T=\frac{\lambda_1}q-G(\infty)-\Delta_\infty N$. By Lemma 7.1(a), Lemma 7.2 and $\frac1q=\frac1p+O(1)$, $\mathsf T=\frac{\lambda_1}p-\frac{\lambda_2\log(1/p)}{\sqrt p}-\frac{c+o(1)}{\sqrt p}$. We show $\log\tau=\mathsf T+o(N)$ with high probability.

*Lower bound on $\tau$.* Let $B_t=[-t,t]^2$. Whether $0$ is infected at time $t$ depends only on $A\cap B_t$. If $\tau\le t$, the origin lies in a rectangle $R\subset B_t$ filled by $A$. Suppose first $\phi(R)\ge\Lambda/2$. By the Aizenman-Lebowitz lemma ([HMT], Lemma 2.5) there is a filled $R'\subset B_t$ with $\phi(R')\in[\Lambda/2,\Lambda]$. By Proposition 9.1 this has probability at most
$(2t+1)^2\Lambda^2e^{-2\mathsf T+o(N)}$, which tends to 0 if $\log t=\mathsf T-\epsilon N$. Now suppose $\phi(R)<\Lambda/2$. If $\phi(R)\ge\frac1{10p}$ (and $R\ni0$), there is a filled $R'$ within distance $\Lambda$ of 0 with $\phi(R')\in[\frac1{20p},\frac1{10p}]$. Its longer side is at least $\frac1{40p}$ and its shorter side at most $\frac1{20p}$, so $I(R')\le20^{-1/(40p)}$, and the number of such $R'$ is
$O(\Lambda^4)$. If $\phi(R)<\frac1{10p}$, sum over the sides $\mathsf a\le\mathsf b$ (and their exchange) and the at most $\mathsf a\mathsf b$ positions: the probability is at most $\sum_{\mathsf b\le1/(10p)}2\mathsf b^3(p\mathsf b)^{\mathsf b}\le2p+\sum_{2\leq \mathsf b\le1/(10p)}2\mathsf b^5p^2\,10^{-(\mathsf b-2)}=O(p)$. So $P(\tau\le t)\to0$.

*Upper bound on $\tau$.* Let $Q$ be a square of side $\Lambda'$ as in Proposition 8.1 and $W=\lceil p^{-3}\rceil$. Let $M_*=\lceil p^{-1}/I(Q)\rceil$, and place $M_*$ disjoint squares $V_i$ of side $W$ in $B_n$ with $n\le2W(\sqrt{M_*}+1)$. Let $Q_i$ be the translate of $Q$ at the lower left corner of $V_i$. Given that $Q_i$ is filled, $V_i$ is filled if for each
$j\in[\Lambda',W)$ the column and the row that extend a square of side $j$ at this corner contain points of $A$. This has probability at least $1-2\sum_{j\ge\Lambda'}(e^{-qj}+e^{-q(j+1)})\ge\frac12$ for small $p$, as $e^{-q\Lambda'}\le p^{C_1/2}$, independently of $Q_i$. So the probability that no $V_i$ is filled is at most $(1-I(Q)/2)^{M_*}\le e^{-1/(2p)}$. A filled $V_i$ is infected by time $W^2$, because the
process restricted to $V_i$ infects a site in each step until $V_i$ is full. Next, with probability tending to 1 every horizontal and vertical segment of $W$ sites in $B_{2n}$ contains a point of $A$, since $(1-p)^W\le e^{-p^{-2}}$ and $\log n=O(1/p)$. Then a full square of side $W$ infects the neighbouring segment of length $W$ on each side within $W$ steps. So the full square
$V_i$ grows to a rectangle of height $W$ that contains a column through the origin, and then a square of side $W$ inside this rectangle, whose columns include the one of the origin, grows vertically to the origin. This takes at most $W^2+(8n+4W)W$ steps. Hence with high probability $\log\tau\le\log n+O(\log(1/p))=-\frac12\log I(Q)+O(\log(1/p))\le\mathsf T+o(N)$ by Proposition 8.1.

With Lemma 7.2 for $c>\lambda_3$ this proves Theorem 1. $\square$

## 11. The local model: proof of Theorem 2

In the local model a filled rectangle grows by single sites at distance at most $\sqrt2$. $I_{loc}$, $C_{loc}$ and $\tau_{loc}$ are as in [HMT]. The argument is the previous one without merging, and with one-point corner blocks.

**(a) Words.** Let $P^{loc}_{k,l}$ be defined as $P_{k,l}$ but with one-point corner blocks only. Lemma 2.1 holds with $J(\alpha\beta)$ replaced by $\alpha\beta$ (no upper limit on $\alpha\beta$ is needed). Lemma 2.2 holds as an upper bound: $N^{k+l}\sum_RC_{loc}(S,R)\le P^{loc}_{k,l}(x,y)+O(1/N)$. Parts (a) and (d) of the proof are unchanged. For (b) let $H$ be exact and generic and let
$C_{loc}(S,R)$ hold with $\omega=H$. By Lemma 2.5 of [HMT] (as in Lemma 9.3) there is a chain $S=V_0\subset\dots\subset V_n=R$ with steps $(1,0),(0,1),(1,1)$ and $C_{loc}(V_{i-1},V_i)$. All new lines of $V_i$ (relative to $S$) are hit inside $V_i$, hence have their only point of $H$ in $V_i$. For a step $(0,1)$ the point in the new row lies in $V_i$, and its column cannot be a new column of $V_{i-1}$, whose
only point is in $V_{i-1}$. So it is a strip point. For a step $(1,1)$ the point in the new row is a strip point, or it lies in the new column. In the first case the point in the new column is also a strip point, and the step consists of two commuting strip letters. In the second case it is a one-point corner block. So $H$ is given by a word, and the trace and the labels determine $H$.

**(b) Scale $N$.** With $u_{loc}(x)=x+a$, which solves $(u-x)^2=(2+\sqrt2)u^2\cdot u^{-2}$, Lemma 3.2(1),(3) hold for $\Phi_{loc}$ with the same proof, and $\Phi_{loc}$ is continuous with $\Phi_{loc}(0,0)=0$. Claim: $N^{\phi(R)}I_{loc}(R)\le\exp(N\Phi_{loc}(r)+\eta_0N)$ for $\phi(R)\le MN$ and $N\ge N_0(M,\eta_0)$. Given $\delta$, take $\varepsilon$ from Corollary 4.3(b), for $2\varepsilon$ in place of $\varepsilon$. As $I_{loc}\le I$,
Corollary 4.3 gives $N^{\phi(R)}I_{loc}(R)\le e^{CN\delta}$ if lng$(R)\le\delta N$, and at most $6^{2\varepsilon N}e^{-(\text{lng}(R)-2\varepsilon N)}$ if lng$(R)>\delta N$ and sh$(R)\le2\varepsilon N$. By Lemma 3.2(1) and $\frac12a\geq e^{-1/10}$, $\nabla\Phi_{loc}\ge-\frac1{10}$ in each coordinate, so $\Phi_{loc}(r)\ge-\frac15\text{lng}(R)/N$. So in both cases the claim holds with an error $o_\delta(1)N$. For the other $R$ use the chain of
Lemma 2.5 of [HMT], with steps of at most 2 in $\phi$. Let $V_0$ be its first element with sh$(V_0)>\varepsilon N$. Its shorter side is at most $2\varepsilon N$. From $V_0$ to $R$ group the chain into steps with $K\le\Delta\le K+1$, and a last step with $\Delta\leq K+1$. The computation of case (i) in Section 5, with $\Phi_{loc}$ and $P^{loc}$, shows that each full step satisfies $\sum_{V}N^\Delta C_{loc}(V,V')e^{-N(\Phi_{loc}(v')-\Phi_{loc}(v))}\le e^{\eta\Delta}$ for $K$ large, where the sum is over the possible
$V$ for given $V'$. The last step costs a constant. Multiplying the steps, and summing over the at most $(MN+1)^4$ choices of $V_0$, proves the claim.

**(c) From side $MN$ to $\Lambda$.** Let $\phi(R)\in[\Lambda/2,\Lambda]$. If $I_{loc}(R)$ holds, let $S$ be the first element of the chain with $\phi(S)\ge s_0$. By (b) and Lemma 7.1(b), $I_{loc}(S)\le e^{-\mathbf P(S)+o(N)}$. Since $C_{loc}\subset C_{2loc}$ and $I_{loc}\subset I$, the selection of a sequence and Lemmas 9.5 to 9.7 apply without change and give
$\log I_{loc}(R)\le-\frac{2\lambda_1}q+2G(\infty)+\frac{CN}{b_0^2}+o(N)$. No analogue of Lemma 9.2 is needed. Conversely (111) of [HMT], or the proof of Proposition 8.1 started from side $q^{-4/9}$, gives $\log I_{loc}(R(\Lambda',\Lambda'))\ge-\frac{2\lambda_1}q+2G(\infty)-o(N)$.

**(d) Infection time.** The proof in Section 10 carries over. If $\tau_{loc}\le t$, then $0\in X^x_t$ for some $x\in A$, this depends only on $A\cap B_{2t}$, and the local closure of $x$ in $B_{2t}$ is a locally filled rectangle that contains 0. The chain of Lemma 2.5 of [HMT] contains a rectangle with $\phi\in[\Lambda/2,\Lambda]$ if $\phi$ of this rectangle is at least $\Lambda/2$, and small rectangles are treated by $I_{loc}\le I$. For the upper bound, a locally filled $Q_i$ with
the stated points in the rows and columns grows locally to $V_i$ and then to the origin in the same way, where each step of the restricted process adds an infection or a germ, so that the times at most double. By Lemma 7.1(a), $\frac{\lambda_1}q-G(\infty)=\frac{\lambda_1}p-\frac{\lambda_2\log(1/p)}{\sqrt p}-\frac{\lambda_3+o(1)}{\sqrt p}$. $\square$

## 12. Relation to earlier work

[HMT] proves $\lambda_3-p^{1/20}\le D_p\le C$ with high probability for $D_p=\sqrt p[\lambda_1/p-\lambda_2\log(1/p)/\sqrt p-\log\tau]$ (their Theorem 1.1), states Theorem 1 without a value for the constant as Conjecture 8.2 and Theorem 2 as Conjecture 8.1, and explains in Remark 8.3, by comparing separable permutations (growth $3+\sqrt8$) and X-class permutations (growth $2+\sqrt2$), why
$\lambda_3'\neq\lambda_3$ is expected. New here are the exact description of crossings at scale $N$ by a trace monoid (Lemma 2.2), the potential $\Phi$ and its large-scale version $\mathbf P$ (Lemmas 3.2 and 7.3), the counting bound for non-minimal structures (Lemma 4.1), the scaling limit at scale $N$ (Sections 5 and 6), the matching with the locality estimates of [HMT] (Section 9), and the value of the constant (Lemma 7.2).

[HMT] I. Hartarsky, C. Maura, A. Teixeira, *Locality for modified two-neighbour bootstrap percolation*, arXiv:2612.27602.
E
cat out/runs/ti_*.txt; sed -n 1,33p /PAPERS/2612.27602.txt | cut -c1-300
````

### TOOL RESULT  2026-12-23T14:47:00

````
n 8 N 8 logI -22.9389 se 0.0251  (logI+2n logN)/N 1.29152
n 16 N 16 logI -63.3101 se 0.0856  (logI+2n logN)/N 1.58829
n 16 N 8 logI -37.8375 se 0.0879  (logI+2n logN)/N 3.58808
n 32 N 32 logI -166.3722 se 0.3847  (logI+2n logN)/N 1.73234
# Locality for modified two-neighbour bootstrap percolation

arXiv:2612.27602 (fetched 2026-12-23)

## Abstract

Consider the modified two-neighbour bootstrap percolation model defined as follows. Sites of $\mathbb Z^2$ are initially infected independently with probability $p$. At each time step, each 4-cycle of $\mathbb Z^2$ with two opposite infected corners becomes fully infected. We prove that the infectio

Full text source: arxiv html

\hypersetup
colorlinks,
final,
linkcolor=red!50!black,
citecolor=blue!90!black,
urlcolor=blue!80!black

# Locality for modified two-neighbour bootstrap percolation

Ivailo Hartarsky
† † thanks: [email redacted]
Affiliation: Université Lyon 1, Centrale Lyon, INSA Lyon, Université Jean Monnet, CNRS, ICJ UMR5208, 69622 Villeurbanne, France

Christian Maura
† † thanks: [email redacted]
Affiliation: IMPA, Estrada Dona Castorina, 110 - Rio de Janeiro, Brazil

Augusto Teixeira
† † thanks: [email redacted]
Affiliation: IMPA, Estrada Dona Castorina, 110 - Rio de Janeiro, Brazil

December 16, 2026
````

### TOOL CALL Bash  2026-12-23T14:48:07

````
command:
cd /WORK; date -u; T=/TOOLS/list_issues.py
python3 -I $T PC-90605 | head -20; python3 -c "
import json;d=json.load(open('input/problem.json'));print({k:d[k] for k in d if 'issue' in k})"
python3 -I $T PC-90605 --comments 4501 | head -30; ps aux | grep 'runs/ti' | grep -v grep | wc -l
python3 - <<'E'
s=open('out/proof.md').read()
s=s.replace("\\exp\\big(12\\,\\mathsf L","\\exp\\big(16\\,\\mathsf L").replace(" (So (9.2) holds with 16 in place of 12, which changes nothing.)"," This is (9.2).")
open('out/proof.md','w').write(s)
import re
print(len(s), s.count(';'))
for m in re.finditer(';',s): print(repr(s[max(0,m.start()-40):m.start()+20]))
E
grep -n '^#\|^\*\*' out/proof.md | cut -c1-140
````

### TOOL CALL Bash  2026-12-23T14:48:08

````
command:
cd /WORK; grep -n '^## 7' out/proof.md; awk '/^## 7/{exit}{print}' out/proof.md
````

### TOOL RESULT  2026-12-23T14:48:09

````
Wed Dec 23 14:48:07 UTC 2026
0 issue(s) name PC-90605
{'community_issue': 4501}
0 issue(s) name PC-90605
1
58535 0
1:# The third coefficient of the modified two-neighbour model
3:## 0. Statement, inputs, notation
5:**Model.** $A \subset Z^2$ is Bernoulli($p$). A site is added when it has at least one infected horizontal and at least one infected verti
9:**Theorem 1.** Let
16:**Theorem 2.** For the local modified model, $\sqrt p\,[\lambda_1/p - \lambda_2\log(1/p)/\sqrt p - \log\tau_{loc}] \to \lambda_3$ in prob
18:**Where the constant comes from.** $c - \lambda_3 = \int_0^\infty \log\frac{u(x)}{x+a}\,dx$, where $u(x)$ is the growth rate per line of 
22:**Inputs taken from the literature.** Everything at side lengths up to a large constant times $N$ is proved here from scratch. From side 
34:**Notation.** Rectangles are discrete, $w,h$ are width and height, $\phi = w+h$, sh and lng are the shorter and the longer side.
44:## 1. Separable blocks
48:**Lemma 1.1.** Let $R$ be a box, $S$ a sub-box at its lower left corner, $M$ the complementary box at the upper right corner (rows and co
59:**Lemma 1.2.** Let $\sigma(t)=\sum s_nt^n$ count perfect sets of the $n\times n$ box and let $J(t)=\sum i_nt^n$ count those that are not 
74:## 2. Crossings with a fixed number of new lines
76:**The trace monoid.** Consider letters $N,S,E,W$ (*strip letters*) and, for each corner NE, NW, SE, SW, one letter for each indecomposabl
81:**Lemma 2.1.** With $m=(1-x\beta)(1-y\alpha)$ and $J=J(\alpha\beta)$,
91:**Lemma 2.2.** Fix $k,l$ and $0<\varepsilon<M$. Uniformly over rectangles $S$ with sides $xN,yN$, $\varepsilon\le x,y\le M$,
123:## 3. The rate function and the potential
125:**Lemma 3.1.** For every $x\ge0$ the equation $(u-x)^2=(2+\sqrt2)u^2J(u^{-2})$ has a unique solution $u=u(x)$ with $u\ge u_0:=1+\sqrt2$,
134:**Lemma 3.2.** Let $x,y>0$ and $(\mathcal A,\mathcal B)=\nabla\Phi(x,y)$.
146:## 4. A counting bound for all filling sets
150:**Lemma 4.1.** Let $a_*,b_*\ge1$, $y_1,y_2\in(0,1)$ and
165:**Lemma 4.2.** Let $B_1,B_2>0$, $y_i=B_i/N<1$, and $x_0$ as in Lemma 4.1 with $x_0B_1B_2\ge2$. Then for $\mathsf a\le\mathsf b$, $\maths
170:**Corollary 4.3.** (a) For every $\eta>0$ there are $\delta,N_0$ such that for $N\ge N_0$ and all $R$ with lng$(R)\le\delta N$: $Z(R)\le
176:## 5. Upper bound at scale $N$
178:**Proposition 5.1.** For all $M,\eta_0>0$ there is $N_0$ such that $Z(R)\le\exp(N\Phi(r)+\eta_0N)$ for all $N\ge N_0$ and all rectangles
188:**Case (i): $\phi(R)-\phi(S)\le K^2$.** The probability is at most $\sum_SI(S)C(S,R)$. Let $R$ have $k$ more columns and $l$ more rows t
195:**A bound for the last lines.** For $R'\subset R$ with $\phi(R)-\phi(R')=\Delta''<K$ we have $N^{\Delta''}C(R',R)\le C_K':=(2K)^{K}(M+1)
200:**Case (ii): $\phi(T)\le\delta N$, or $k=0$, or $l=0$.** If $k=0$, all $l$ new rows are hit, so $N^lC(S,R')\le(w(S)/N)^l\le e^{N(\Phi(r'
205:**Case (iii): $k,l\ge1$ and $\phi(T)>\delta N$.** Then also $\phi(S)>\delta N$. Put $o=o_1+o_2$, so $\phi(S)+\phi(T)=\phi(R')+o$ and $s+
210:## 6. Lower bound at scale $N$
212:**Proposition 6.1.** For every $X>0$: $\liminf_{N\to\infty}\frac1N\log Z(R_X)\ge2L(X)$, where $R_X$ is a square of side $\lfloor XN\rflo
221:## 7. Functions at the scale $1/q$
229:**Lemma 7.1.** (a) $G(\infty)=N\big[\frac a2\log(1/p)+\lambda_3\big]+o(N)$. (b) For fixed $M$, uniformly over rectangles $V$ with $\phi(
234:**Lemma 7.2 (closed form).** $\lambda_3+\Delta_\infty=c$, and $\Delta_\infty>0$.
245:**Lemma 7.3 (what the potential gains).** For $x,y>0$ let $D(x,y)=f(qx)+f(qy)-2f(qm)\ge0$. As differential forms
256:## 8. Lower bound for the filling probability of a critical square
258:**Proposition 8.1.** There is a side $\Lambda'\in[\Lambda/2,\Lambda]$ with $\log I(R(\Lambda',\Lambda'))\ge-\frac{2\lambda_1}q+2G(\infty
266:## 9. Upper bound for the filling probability of critical rectangles
268:**Proposition 9.1.** Uniformly over rectangles $R$ with sides at most $\Lambda$ and $\phi(R)\ge\Lambda/2$: $\log I(R)\le-\frac
[... 1881 more characters cut ...]
````

### TOOL RESULT  2026-12-23T14:48:09

````
221:## 7. Functions at the scale $1/q$
# The third coefficient of the modified two-neighbour model

## 0. Statement, inputs, notation

**Model.** $A \subset Z^2$ is Bernoulli($p$). A site is added when it has at least one infected horizontal and at least one infected vertical nearest
neighbour. $\tau$ is the infection time of the origin. $\log$ is the natural logarithm. Throughout $a = \sqrt{2+\sqrt 2}$, $N = p^{-1/2}$ (a real number),
$q = -\log(1-p)$, $\lambda_1 = \pi^2/6$, $\lambda_2 = a/2$, $\lambda_3 = a(2\log 2 + 1 - \log a) = 3.27482...$

**Theorem 1.** Let
$$c = a\Big[1 + 3\log 2 - \tfrac{1}{\sqrt2}\log(1+\sqrt2) + \tfrac12 \log\frac{a-\sqrt2}{a+\sqrt2} - \tfrac{1}{2\sqrt2}\log\frac{a-1}{a+1}\Big] = 3.4655987...$$
Then $c > \lambda_3$ and, in probability as $p \to 0$,
$$\sqrt p\,\Big[\frac{\lambda_1}{p} - \frac{\lambda_2 \log(1/p)}{\sqrt p} - \log\tau\Big] \to c .$$

This is Conjecture 8.2 of [HMT] (arXiv:2612.27602) with the constant identified. The same argument gives Conjecture 8.1 there.

**Theorem 2.** For the local modified model, $\sqrt p\,[\lambda_1/p - \lambda_2\log(1/p)/\sqrt p - \log\tau_{loc}] \to \lambda_3$ in probability.

**Where the constant comes from.** $c - \lambda_3 = \int_0^\infty \log\frac{u(x)}{x+a}\,dx$, where $u(x)$ is the growth rate per line of a filled square of
side $xN$. It solves $(u-x)^2 = (2+\sqrt2)\,u^2 J(u^{-2})$, with $J$ the generating function of the $\oplus$-indecomposable separable permutations. In the
local model only one-point blocks are allowed, $J(t)$ is replaced by $t$, and $u = x + a$.

**Inputs taken from the literature.** Everything at side lengths up to a large constant times $N$ is proved here from scratch. From side $MN$ to side
$\Lambda = C_1\log(1/p)/p$ the proof uses these results of [HMT] as stated or proved there (a preprint of December 2026):

- (I1) Lemma 2.6 (quoted there from Holroyd 2003, Proposition 30): if $R$ is internally filled and $|R|>1$, there are rectangles $S,T \subsetneq R$ filled by
  disjoint subsets of $A$ with $[S\cup T] = R$. Also the BK and Harris inequalities, and Lemma 2.5 (Aizenman-Lebowitz).
- (I2) The one-dimensional bound (21), the inclusion (61), and the bounds on $\Omega(S,T)$ summed over $T$ in Section 4.3 (Lemmas 4.7, 4.12, 4.16, 4.17).
- (I3) Proposition 7.1, the upper bound for one coarse step of the double-local model.
- (I4) The lower bound for the crossing probability $\max_{Q} P(C_{loc}(Q,R_b))$, with $R_b$ a square of side $b$ and $Q\subset R_b$ a square of side $\mathsf a$, which is what the proof of Proposition 6.1 there establishes, from their (123) on.
- (I5) Proposition 3.8, an a priori bound, used once for very elongated rectangles.

$C_1 \ll C_2$ are the constants of [HMT]. They are fixed large numbers and may be increased.

**Notation.** Rectangles are discrete, $w,h$ are width and height, $\phi = w+h$, sh and lng are the shorter and the longer side.
Two rectangles *touch* if their Euclidean distance is at most $\sqrt2$. Then $[S\cup T]$ is their hull, and in each coordinate the two intervals leave no gap.
The closure $[A]$ of a finite set is a union of pairwise non-touching rectangles, each filled by the points of $A$ in it, and any union of pairwise non-touching
rectangles is closed. $I(R) = P_p([A\cap R]=R)$. For $S\subset R$, $C(S,R) = P_p([S\cup(A\cap R)]=R)$. The second event depends only on $A\cap(R\setminus S)$, and
filling of $S$ followed by crossing from $S$ to $R$ fills $R$. We use the same letters for the events. Normalised quantities are
$$Z(R) = N^{\phi(R)} I(R), \qquad r = (w(R),h(R))/N .$$
If $R$ is filled then every row and every column of $R$ contains a point of $A$. If $R$ is crossed from $S$, then every row and column of $R$ that does not meet $S$
contains a point of $A\cap R$. We call these rows and columns the *new lines*, and write $(k,l)$ for the number of new columns and new rows.
Finally $\rho(s) = 1-e^{-qs}$ is the probability that $s$ given sites contain a point of $A$, and $\rho(s)\le ps$.
[... 24029 more characters cut ...]
````

## ASSISTANT  2026-12-23T14:50:06

I've reread Sections 0 to 6 line by line and found no gap. Everything from Section 8 onward depends on statements quoted from the paper, so I'm checking their exact hypotheses against the source.

### TOOL CALL Bash  2026-12-23T14:50:08

````
command:
cd /PAPERS; F=2612.27602.txt; grep -nE '\((21|22|23|25|61|62|63|87|96|111|123|124|131|136)\)|Proposition (3.8|6.1|7.1)|Lemma (4.5|4.7|4.12|4.16|4.17|2.5|2.6)\b' $F | cut -c1-110 | head -70; grep -nE '^#' $F | cut -c1-90 | head -80
````

### TOOL RESULT  2026-12-23T14:50:08

````
278:###### Lemma 2.5 (Aizenman–Lebowitz lemma) .
305:###### Lemma 2.6 (Disjoint occurrence decomposition) .
351:(21)
364:(22)
370:(23)
385:(25)
443:We start with a simple a priori bound on the local modified model. It is all we will need in Section 7 , b
457:By Lemma 2.5 and the union bound, we have the following recursive inequality
655:For this, we will rely on the decomposition of $R$ into two smaller rectangles $S$ and $T$, which are plac
703:###### Proposition 3.8 (Non-local a priori bound) .
710:Note that, Proposition 3.8 in the case $a=b=C_{1}/q$ gives a more precise version of [ 13 ] *Theorem 2(ii)
1077:We are now ready to conclude the proof of Proposition 3.8 .
1079:###### Proof of Proposition 3.8 .
1084:We finish this section with an a priori bound for supercritical rectangles that fall out of the condition
1097:If $\mathcal{I}(R)$ occurs, then, by Lemma 2.5 , we can extract a rectangle $R^{\prime}=R(a^{\prime},b^{\
1114:Case 1 ($b^{\prime}\leqslant 2C_{1}^{2}a^{\prime}$) - Then, $a^{\prime}\geqslant(a^{\prime}+b^{\prime})/(
1198:Assume without loss of generality that $a\leqslant b$. We divide the proof in the three cases according t
1202:The first two cases concern $a>C_{2}b^{2/3}$ and for them we have $C_{2}b^{5/3}<ab\leqslant C_{2}^{5}/p$ 
1211:We then apply Proposition 3.8 to get
1227:Applying Proposition 3.8 , we obtain
1270:(61)
1272:A proof of ( 61 ) appears in [ 10 ] *(32) and follows easily from Lemma 2.6 .
1279:(62)
1283:###### Lemma 4.5 .
1295:(63)
1328:In view of Lemma 4.5 , it is clear that in each of these cases, we need to bound $\Omega$ and in Section 
1329:Note however that, since the bound in Lemma 4.5 associated with $\Omega$ is multiplied by $\Phi$, they wi
1332:$p|S|<C_{2}^{4}C_{1}$ or $p|S+T^{\prime}|<C_{2}^{5}$ Yes $p|R^{\prime}|<C_{2}^{5}$ $\sh(R^{\prime})\leqsl
1339:###### Lemma 4.7 (Critical $S$ and $T$) .
1347:We split the proof into three cases according to the aspect ratio of $T$ and the a priori bounds given in
1406:which is a consequence of Eq. 17 applied to both occurrences of $f$. We next consider splits with $s$ sma
1487:We now have the hypotheses needed to apply Proposition 3.8 and correspondingly divide the reasoning accor
1506:This estimate and Proposition 3.8 entail
1577:By Proposition 3.8 , ( 24 ) and the fact that $f$ is decreasing, this entails
1617:###### Lemma 4.12 .
1685:(87)
1708:where the second inequality follows by Observation 2.3 and Harris inequality Lemma 2.1 , together with Le
1765:###### Lemma 4.16 (Macroscopic $T$) .
1781:###### Lemma 4.17 (Microscopic $T$) .
1793:(96)
2296:(111)
2315:Next comes the main technical result of this section, Proposition 6.1 , whose proof is left to Section 6.
2325:###### Proposition 6.1 (Coarse step lower bound) .
2333:Applying Proposition 6.1 to $a=a^{(i)}$, telescoping and then recalling Eqs. 112 and 113 , we obtain
2394:### 6.2 Proof of Proposition 6.1
2396:We next turn to proving Proposition 6.1 . Fix $a\geqslant q^{-4/9}$ and $b=a+\lceil a^{2/3}\rceil\leqslan
2407:(123)
2450:(124)
2551:recalling Eq. 114 . Further using that $1+qa\leqslant 2C_{1}\log(1/q)$ for $a\leqslant\Lambda$ (recall Eq
2557:### 7.1 Deducing the lower bound of Theorem 1.1 from Proposition 7.1
2565:with $R=R(\Lambda,\Lambda)$ (recall Eq. 27 ). In order to do this, we will use the following lower bound 
2567:###### Proposition 7.1 (Coarse step upper bound) .
2573:In order to apply Proposition 7.1 , we need to extract a sequence of rectangles analogous to $R^{(i)}$ in
2577:(131)
2581:Since Proposition 7.1 only applies to rectangles with sides larger than $C_{2}/\sqrt{q}$, we need to perf
2587:and note that, by Observation 2.3 , $\mathcal{I}_{2\mathrm{loc}}(R_{N_{0}})$ occurs. In view of the hypot
2642:(136)
2793:using Eqs. 18 and 110 . Finally, combining Eqs. 140 , 146 and 151 concludes the proof of Eq. 130 and, the
2820:The next observation states that the only way to disrupt the buffer, when frame state 4 is reached, is to
2894:### 7.3 One coarse step: proof of
[... 3293 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T14:50:10

````
command:
F=/PAPERS/2612.27602.txt; sed -n '378,436p;703,712p;1257,1345p' $F
````

### TOOL RESULT  2026-12-23T14:50:10

````
(24)

$\displaystyle\gamma_{S,T}$
$\displaystyle{}=\gamma_{(a,b),(c,d)}=\begin{cases}((a,b),(a,d),(c,d))&d<a,\\
((a,b),(c,b),(c,d))&c<b,\\
((a,b),(a\vee b,a\vee b),(c\wedge d,c\wedge d),(c,d))&\text{otherwise}.\end{cases}$

(25)

In particular, $\gamma_{S}=\gamma_{\varnothing,S}$. In words, these are the paths staying as close to the diagonal as possible.
The following is proved in [ 13 ] *Proof of Proposition 14 and is contained in Lemma 3.2 below.

###### Lemma 2.7 (Optimal path) .

Let $0\leqslant a\leqslant c$, $0\leqslant b\leqslant d$ and $S,T$ be translates of $R(a,b)$ and $R(c,d)$ respectively. Then,

$\inf_{\gamma:(a,b)\to(c,d)}W(\gamma)=W(\gamma_{S,T}),$

where the infimum is over all continuous paths $\gamma$ starting at $(a,b)$ and ending at $(c,d)$.

The next lower bound is classical, but the proof is included for completeness.

###### Lemma 2.8 (A priori lower bound) .

Let $R$ be a rectangle. Recalling Eqs. 14 , 22 and 24 , we have

${\mathbb{P}}_{p}\left(\mathcal{I}_{\mathrm{loc}}(R)\right)\geqslant\exp\left(-W_{p}(\gamma_{R})\right).$

###### Proof.

Repeatedly using Observation 2.3 and the last equality in ( 21 ), we have

${\mathbb{P}}_{p}(\mathcal{I}_{\mathrm{loc}}(R))\geqslant\prod_{i=1}^{\sh(R)-1}e^{-2f(qi)}\exp\big(-(\lng(R)-\sh(R)+1)f(q\sh(R))\big)\geqslant e^{-W_{p}(\gamma_{R})},$

since $f$ is decreasing.
∎

We will also occasionally need the fact that, in the sub-critical regime $ap\leqslant 1/C$ for $C$ large enough, Eq. 17 gives

$W_{p}(\gamma_{a,a})=\frac{2}{q}\int_{0}^{aq}f\leqslant-2a(\log(aq)-2).$

(26)

### 2.6 Constants

Given a real function $h$ and a positive one $g$, we say that $h(x)=O(g(x))$, if there exists $C>0$ such that $|h(x)|\leqslant Cg(x)$ for all $x$ in the domain of $h$. We write $h(x)=O(g(x))$ as $x\to a\in{\mathbb{R}}\cup\{\pm\infty\}$, if there exists $C>0$ such that $\liminf_{x\to a}Cg(x)-|h(x)|\geqslant 0$. We write $h(x)=o(g(x))$ as $x\to a\in{\mathbb{R}}\cup\{\pm\infty\}$, if $\lim_{x\to a}h(x)/g(x)=0$. Unless otherwise specified, all asymptotic notation holds as $p\to 0$.

We also need two constants

$1\ll C_{1}\ll C_{2}.$

That is, $C_{1}$ is chosen large enough, $C_{2}$ is chosen larger than a sufficiently large function of $C_{1}$. These constants are allowed to depend on implicit constants in asymptotic $O(\cdot)$ notation, but not on $p$. We require $p>0$ to be small enough depending on $C_{1},C_{2}$. We also introduce the cutoff length scale

$\Lambda=\frac{C_{1}\log(1/p)}{p}\leqslant q^{-5/4}.$

(27)

For the rest of the paper, we fix the constants $\lambda_{1},\lambda_{2},\lambda_{3}$ as in Theorem 1.1 .

###### Proposition 3.8 (Non-local a priori bound) .

Let $R=R(a,b)$ with $C_{2}b^{2/3}\leqslant a\leqslant b\leqslant C_{1}/q$. Then

${\mathbb{P}}_{p}(\mathcal{I}(R))\leqslant\begin{cases}e^{-(a+b)f(aq)}\Big(\frac{C_{2}^{2}b^{2}}{a^{4}p}\Big)^{a}e^{O(a)}&C_{2}b\geqslant p^{1/2}a^{2},\\
\exp\Big(O(C_{2}^{2}a^{2}b^{2}/p)^{1/6}-W_{p}(\gamma_{(a,b)})\Big)&\text{otherwise}.\end{cases}$

Note that, Proposition 3.8 in the case $a=b=C_{1}/q$ gives a more precise version of [ 13 ] *Theorem 2(ii) for the modified model (Theorem 4 there).

###### Remark 3.9 .
#### 4.2.1 Preparation

Fix $R=R(a,b)$ such that $ab>C_{2}^{5}/p$ and $a,b\leqslant\Lambda$.

###### Definition 4.4 (Local split) .

For rectangles $S,T$ with $S\not\subset T$ and $T\not\subset S$, we call $(S,T)$ a split , if $[S\cup T]$ is a rectangle (equivalently, $S$ and $T$ are at Eucliedean distance at most $\sqrt{2}$). A split is double-local , if any of the following holds: $\sh(S)=1$, $\sh(T)=1$, $\sh([S\cup T])=\max(\sh(S),\sh(T))$, $\lng([S\cup T])=\max(\lng(S),\lng(T))$, $\lng(T)=2$ or $\lng(S)=2$.

Note that the notion of a double-local split is of a very different nature from the definition of $\mathcal{I}_{2\mathrm{loc}}$, however, they are closely related as shown in the following claim.
Let $\mathcal{D}_{R}$ be the set of non double-local splits $(S,T)$ with $S\cup T\subset R$. Let $\mathcal{N}(R)=
[... 5257 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T14:50:10

````
command:
F=/PAPERS/2612.27602.txt; sed -n '1612,1640p;1660,1720p;1760,1960p' $F
````

### TOOL RESULT  2026-12-23T14:50:10

````
#### 4.2.3 Microscopic $T$

The lemmas in this subsection are stated under rather general hypotheses, but will all be used only when $t\leqslant\log^{18}(1/p)$.

###### Lemma 4.12 .

If $t\leqslant\log^{18}(1/p)$, then

$\Omega(S,T)\leqslant e^{\log^{20}(1/p)}.$

###### Proof.

By Lemma 4.6 , Eq. 66 ,

$\Omega(S,T)\leqslant\exp(sf(qd)+tf(q(c+s)))\overset{d,s\geqslant 1}{\leqslant}e^{2tf(q)}\overset{\eqref{eq:def:f},\eqref{eq:def:q}}{=}p^{2t}\leqslant e^{\log^{20}(1/p)}.\qed$

###### Lemma 4.13 .

Assume that $\lng(S)\leqslant\Lambda$. Then

$\displaystyle\Omega(S,T)\leqslant\begin{cases}\left(\frac{C_{2}^{2}\log^{2}(1/p)s}{\sqrt{c}}\right)^{t}\left(\frac{1}{pcd}\right)^{s}&2s<t\\
\left(\frac{s}{c}\right)^{t-s}\left(\frac{C_{2}^{3}\log^{3}(1/p)s}{pcd}\right)^{s}&2s\geqslant t.\end{cases}$

###### Proof.

Observe that, for any $x\leqslant\Lambda$,

$e^{-f(xq)}\overset{\lx@cref{creftype~refnum}{red:macro:const},\lx@cref{creftype~refnum}{red:eq:c_bound}}{\geqslant}\frac{xp}{C_{1}}{\mathbbm{1}}_{x\leqslant K/q}+e^{-1/8}{\mathbbm{1}}_{x>K/q}\overset{\lx@cref{creftype~refnum}{eq:def:Lambda}}{\geqslant}xp/(C_{2}\log(1/p)).$

Assume that $\lng(S)\leqslant 1/p$. Then

$\Omega(S,T)\leqslant e^{O(t)}\Bigg(\frac{s}{c}\Bigg)^{t-s}\Bigg(\frac{s}{pcd}\Bigg)^{s}.$

###### Proof.

By Lemma 4.6 , Eq. 66

$\displaystyle\Omega(S,T)$
$\displaystyle{}\leqslant\exp(-(t-s)(f(qs)-f(q(c+s)))-s(f(qs)-f(qd)-f(q(c+s)))),$

$\displaystyle{}\overset{\eqref{eq:f:asymptotics}}{\leqslant}\Bigg(\frac{s}{c}\Bigg)^{t-s}\Bigg(\frac{s}{pcd}\Bigg)^{s}e^{O(tq\lng(S))}\leqslant\Bigg(\frac{s}{c}\Bigg)^{t-s}\Bigg(\frac{s}{pcd}\Bigg)^{s}e^{O(t)}\,,$

(86)

where the last inequality follows by $\lng(S)\leqslant 1/p$. This concludes the proof.
∎

### 4.3 Proof of Proposition 4.1

We are now ready to assemble the proof of Proposition 4.1 . Fix $R=R(a,b)$ with $\lng(R)\leqslant\Lambda$. Recalling $\mathcal{D}_{R}$ and $T^{\prime}$ from Section 4.2.1 , let

$\mathcal{D}_{0}=\Big\{(S,T)\in\mathcal{D}_{R}:\max\Big(p|S|\,,\,\frac{C_{1}p|S+T^{\prime}|}{C_{2}}\Big)\geqslant C_{2}^{4}C_{1},\sh(S)\geqslant\sh(T)\Big\}.$

(87)

Observe that

$\bigcup_{\begin{subarray}{c}(S,T)\in\mathcal{D}_{R}\setminus\mathcal{D}_{0}\\
\sh(S)\geqslant\sh(T)\end{subarray}}\mathcal{I}(S)\,\circ\,\mathcal{I}(T)\,\circ\,\mathcal{C}_{2\mathrm{loc}}([S\cup T],R)\subset\bigcup_{\begin{subarray}{c}R^{\prime}\,\subset\,R\\
|R^{\prime}|<C_{2}^{5}/p\end{subarray}}\mathcal{I}(R^{\prime})\,\circ\,\mathcal{C}_{2\mathrm{loc}}(R^{\prime},R).$

(88)

Then, by ( 61 ), ( 87 ), ( 88 ), and the BK inequality Lemma 2.2 , we get

$\displaystyle\frac{{\mathbb{P}}_{p}(\mathcal{N}(R))}{{\mathbb{P}}_{p}(\overline{\mathcal{I}}_{2\mathrm{loc}}(R))}$
$\displaystyle\leqslant\sum_{(S,T)\in\mathcal{D}_{0}}\frac{{\mathbb{P}}_{p}(\mathcal{I}(S)\circ\mathcal{I}(T)\circ\mathcal{C}_{2\mathrm{loc}}([S\cup T],R))}{{\mathbb{P}}_{p}(\overline{\mathcal{I}}_{2\mathrm{loc}}(R))}$

(89)

$\displaystyle+\sum_{\begin{subarray}{c}R^{\prime}\,\subset\,R\\
|R^{\prime}|<C_{2}^{5}/p\end{subarray}}\frac{{\mathbb{P}}_{p}(\mathcal{I}(R^{\prime}))\,{\mathbb{P}}_{p}(\mathcal{C}_{2\mathrm{loc}}(R^{\prime},R))}{{\mathbb{P}}_{p}(\overline{\mathcal{I}}_{2\mathrm{loc}}(R))}$

$\displaystyle\leqslant\sum_{(S,T)\in\mathcal{D}_{0}}\Omega(S,T)\Phi(S)+\sum_{\begin{subarray}{c}R^{\prime}\,\subset\,R\\
|R^{\prime}|\leqslant C_{2}^{5}/p\end{subarray}}\Phi(R^{\prime})\,,$

where the second inequality follows by Observation 2.3 and Harris inequality Lemma 2.1 , together with Lemma 4.5 . Using Lemma 4.3 , we get

$\sum_{\begin{subarray}{c}R^{\prime}\,\subset\,R\\
|R^{\prime}|\leqslant C_{2}^{5}/p\end{subarray}}\Phi(R^{\prime})\leqslant p^{-5}e^{C_{2}^{3}/\sqrt{p}}\,,$

(90)

since, by $\lng(R)\leqslant\Lambda$ (recall Eq. 27 ), there are at most $p^{-5}$ rectangles $R^{\prime}\subset R$.
Hence,

$\Phi(R)\leqslant 1+p^{-5}e^{C_{2}^{3}/\sqrt{p}}+\sum_{(S,T)\in\mathcal{D}_{0}}\Omega(S,T)\Phi(S)\leqslant e^{C_{2}^{4}/\sqrt{p}}+\sum_{(S,T)\in\mathcal{D}_{0}}\Omega(S,T)\Phi(S).$

[... 12474 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T14:50:11

````
command:
F=/PAPERS/2612.27602.txt; sed -n '2280,2345p;2394,2415p;2535,2656p' $F
````

### TOOL RESULT  2026-12-23T14:50:11

````
In particular, Eq. 109 implies that $h$ is not integrable at zero. We compute, for $\varepsilon>0$,

$\int_{\varepsilon}^{\infty}h=-\sqrt{2+\sqrt{2}}\cdot\log\left(\tanh\big(\tfrac{\varepsilon}{4})\right).$

(110)

## 6 Upper bound

In this section we prove the upper bound in Theorem 1.1 , following [ 10 ] *Section 5 with numerous modifications, most notably after Eq. 129 .

### 6.1 Proof of the upper bound in Theorem 1.1

The upper bound for the local modified model will follow immediately by Corollary 4.2 once we prove

${\mathbb{P}}_{p}\left(\mathcal{I}_{\mathrm{loc}}\left(R(\Lambda,\Lambda)\right)\right)\geqslant\exp\left(-\frac{2\lambda_{1}}{q}+\frac{2\lambda_{2}\log(1/q)}{\sqrt{q}}+\frac{2\lambda_{3}}{\sqrt{q}}-q^{-9/20}\right)$

(111)

(recall Eqs. 14 and 27 and $\lambda_{1},\lambda_{2},\lambda_{3}$ from Theorem 1.1 ), since $\mathcal{I}_{2\mathrm{loc}}(R(\Lambda,\Lambda))\supset\mathcal{I}_{\mathrm{loc}}(R(\Lambda,\Lambda))$. Note that the first and second term inside the exponential correspond to $\int_{0}^{\infty}f$ and $\int_{\sqrt{q}}^{\infty}h$ (up to third order contribution) respectively, recalling Eqs. 18 and 110 . In order to obtain the correct third order term we will go down to size $q^{-4/9}$ instead of just $1/\sqrt{q}$. Below this scale, we will employ a straightforward growth strategy not using any entropy, while between these two scales, the correct $\lambda_{3}$ requires the introduction of a more precise version of the function $h$ (see Eq. 114 below).

We recursively prove a lower bound on the probability of locally internally filling larger and larger squares $R^{(i)}=R(a^{(i)},a^{(i)})$. We start with $a^{(0)}=q^{-4/9}$ (which we assume to be an integer for simplicity), observing from Lemma 2.8 that:

${\mathbb{P}}_{p}\left(\mathcal{I}_{\mathrm{loc}}\left(R^{(0)}\right)\right)\geqslant\exp\left(-\frac{2}{q}\int_{0}^{a^{(0)}q}f\right).$

(112)

Note that the entropic factor comming from $h$ does not play any role in this part and this corresponds to the afore mentioned first and simplest step.

Let us focus for now on the second and more delicate part.
We recursively define the sequence $a^{(i)}$ through $a^{(i+1)}-a^{(i)}=\lceil(a^{(i)})^{2/3}\rceil$, until reaching the final size $a^{(M)}=\Lambda$ (for the sake of simplicity, we assume that this is possible for an integer $M$). The exponent $2/3$ is rather arbitrary. In order to bound $M$, observe that $a^{(i+1)}-a^{(i)}\geqslant(a^{(m)})^{2/3}$ for any $i\geqslant m$. Therefore, $a^{(m+\lceil(a^{(m)})^{1/3}\rceil)}\geqslant 2a^{(m)}$, so

$M\leqslant\sum_{m=0}^{\log_{2}a^{(M)}}\left(1+\left(\frac{\Lambda}{2^{m}}\right)^{1/3}\right)\leqslant\frac{\log^{1/2}(1/q)}{\sqrt[3]{q}}.$

(113)

Next comes the main technical result of this section, Proposition 6.1 , whose proof is left to Section 6.2 . Intuitively speaking, the proposition below provides a lower bound on the transition probabilities during a step from $a^{(i)}$ to $a^{(i+1)}$. These piecewise estimates will be composed to provide Eq. 111 , through a Riemann sum.

We introduce the function

$h_{p}(z)=\log\bigg(1+\frac{\sqrt{p(2+\sqrt{2})}}{2\sinh(z/2)}\bigg),$

(114)

which is asymptotic to $\sqrt{p}h(z)$ for $z/\sqrt{p}\to\infty$.

###### Proposition 6.1 (Coarse step lower bound) .

Let $a\geqslant q^{-4/9}$ and $b=a+\lceil a^{2/3}\rceil\leqslant\Lambda$. Then

$\frac{{\mathbb{P}}_{p}(\mathcal{I}_{\mathrm{loc}}(R(b,b)))}{{\mathbb{P}}_{p}(\mathcal{I}_{\mathrm{loc}}(R(a,a)))}\geqslant\exp\left(-\frac{2}{q}\int_{aq}^{bq}f+(2-q^{5/54})(b-a)h_{p}(aq)-C_{1}^{2}\log(1/q)\right).$

(115)

Applying Proposition 6.1 to $a=a^{(i)}$, telescoping and then recalling Eqs. 112 and 113 , we obtain

${\mathbb{P}}_{p}\left(\mathcal{I}_{\mathrm{loc}}\left(R^{(M)}\right)\right)\\
\begin{aligned} &{}\geqslant\begin{multlined}{\mathbb{P}}_{p}\left(\mathcal{I}_{\mathrm{loc}}\left(R^{(0)}\right)\right)\exp\bigg(-\frac{2}{q}\int_{a^{(0)}q}^{a^{(M)}q}f+(2-q^{5/54})\sum_{i=0}^{M-1}h_{p}\left(a^{(i)}q\right)\left(a^{(i+
[... 10990 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T14:50:43

````
command:
cd /WORK; python3 - <<'E'
s=open('out/proof.md').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("$C_2\\mathsf b\\ge p^{1/2}\\mathsf a^2$ (true since $\\mathsf a\\le\\mathsf b\\leq 1/q$)","$C_2\\mathsf b\\ge p^{1/2}\\mathsf a^2$ (true since $\\mathsf a\\le2N/b_0$ gives $p^{1/2}\\mathsf a^2\\le2\\mathsf a/b_0\\le\\mathsf b$)")
r("*Proof of Proposition 9.1.* Summing over the selected sequences from the last step backwards, with Lemmas 9.5, 9.6 and 9.7,",
"*Proof of Proposition 9.1.* Write $\\prod_iP(C_{2loc}(V_i,V_{i+1}))=e^{\\mathbf P(S)-\\mathbf P(V_n)}\\prod_i\\big[P(C_{2loc}(V_i,V_{i+1}))e^{\\mathbf P(V_{i+1})-\\mathbf P(V_i)}\\big]$. Let $\\text{Err}(V)$ be the supremum of $\\sum\\text{err}$ over all sequences that can be selected from $V$ on. By backward induction and Lemmas 9.5 and 9.6 the sum of the products of the brackets over all sequences from $V$ to a terminal rectangle is at most $e^{\\text{Err}(V)}$ times the number of terminal rectangles, which is at most $(3\\Lambda)^4$. (An elementary step costs a factor 1, a coarse step a factor $e^{\\text{err}(V)}$, and $\\text{err}(V)+\\text{Err}(V')\\le\\text{Err}(V)$.) With Lemma 9.7,")
open('out/proof.md','w').write(s)
E
cat out/src/types_enum.py; cat scripts/cval.py | head -40; cat out/runs/ti_*.txt | tail -3; date -u
````

### TOOL RESULT  2026-12-23T14:50:43

````
# count zero-excess generic crossing types and compare with trace-monoid gf
import sys, itertools
from collections import defaultdict
def closes(S,sites,box):
    # rectangles process: grow from rectangle list
    rects=[S]+[(x,y,x,y) for x,y in sites]
    ch=True
    while ch:
        ch=False
        for i in range(len(rects)):
            for j in range(i):
                a,b=rects[i],rects[j]
                dx=max(a[0]-b[2],b[0]-a[2],0); dy=max(a[1]-b[3],b[1]-a[3],0)
                if dx*dx+dy*dy<=2 :
                    r=(min(a[0],b[0]),min(a[1],b[1]),max(a[2],b[2]),max(a[3],b[3]))
                    rects=[rects[t] for t in range(len(rects)) if t!=i and t!=j]+[r]; ch=True;break
            if ch:break
    return rects==[box]
def types(kl,kr,ld,lu):
    # columns left kl,right kr; rows down ld, up lu
    k=kl+kr;l=ld+lu;L=8*(k+l+2)
    cols=[-1-i for i in range(kl)]+[L+i for i in range(kr)]
    rows=[-1-i for i in range(ld)]+[L+i for i in range(lu)]
    S=(0,0,L-1,L-1); box=(-kl,-ld,L-1+kr,L-1+lu); cnt=defaultdict(int)
    for m in range(min(k,l)+1):
        for cs in itertools.combinations(range(k),m):
            for rs in itertools.permutations(range(l),m):
                s=[(cols[c],rows[r]) for c,r in zip(cs,rs)]
                fr=[r for r in range(l) if r not in rs]; fc=[c for c in range(k) if c not in cs]
                # generic strip positions: spacing 6
                s+=[(6*(i+1),rows[r]) for i,r in enumerate(fr)]+[(cols[c],6*(i+1)) for i,c in enumerate(fc)]
                if closes(S,s,box): cnt[(len(fr),len(fc))]+=1
    return cnt
def gf(K,Lm,cser):
    # coefficients of 1/(m^2-4cm+2c^2) in a^k b^l x^i y^j ; dict (k,l,i,j). m=(1-x b)(1-y a)
    def mul(p,q):
        r=defaultdict(int)
        for a,u in p.items():
            for b,v in q.items():
                t=tuple(i+j for i,j in zip(a,b))
                if t[0]<=K and t[1]<=Lm: r[t]+=u*v
        return r
    m=mul({(0,0,0,0):1,(0,1,1,0):-1},{(0,0,0,0):1,(1,0,0,1):-1})
    c={(n,n,0,0):cser[n] for n in range(1,min(K,Lm)+1)}
    den=defaultdict(int)
    for t,v in mul(m,m).items(): den[t]+=v
    for t,v in mul(c,m).items(): den[t]-=4*v
    for t,v in mul(c,c).items(): den[t]+=2*v
    assert den[(0,0,0,0)]==1
    neg={t:-v for t,v in den.items() if t!=(0,0,0,0) and v}
    tot=defaultdict(int); cur={(0,0,0,0):1}
    while cur:
        for t,v in cur.items(): tot[t]+=v
        cur={t:v for t,v in mul(cur,neg).items() if v}
    return tot
def cser(n):
    # sigma=t(1+sigma)/(1-sigma) -> large Schroeder; I=sigma/(1+sigma)
    s=[0,1]
    S=[1,2]  # large Schroeder
    for k in range(2,n+1): S.append(((6*k-3)*S[k-1]-(k-2)*S[k-2])//(k+1))
    sig=[0]+[S[k-1] for k in range(1,n+1)]
    I=[0]*(n+1)
    for k in range(1,n+1): I[k]=sig[k]-sum(I[j]*sig[k-j] for j in range(1,k))
    return sig,I
if __name__=="__main__":
    sig,I=cser(8); print("sep",sig,"indec",I)
    T=int(sys.argv[1]); K=T
    g=gf(4,4,I); gl=gf(4,4,[0,1,0,0,0,0])
    for k in range(0,5):
        for l in range(0,k+1):
            if k+l>T or k+l==0: continue
            tot=defaultdict(int)
            for kl in range(k+1):
                for ld in range(l+1):
                    for t,v in types(kl,k-kl,ld,l-ld).items(): tot[t]+=v
            want={(i,j):g[(k,l,i,j)] for i in range(l+1) for j in range(k+1) if g.get((k,l,i,j))}
            loc={(i,j):gl[(k,l,i,j)] for i in range(l+1) for j in range(k+1) if gl.get((k,l,i,j))}
            print(k,l,dict(tot)==want,"local gf equal:",dict(tot)==loc, sorted(want.items())[:5],flush=True)
import math
a=math.sqrt(2+math.sqrt(2)); ic=1/(2+math.sqrt(2))
al=lambda i: math.sqrt(i*(1-2*i)/(1-i)); X=lambda i:(1-a*math.sqrt(i))/al(i)
# solve alpha(x) by bisection in i, integrate in x with substitution
def isol(x):
    lo,hi=1e-300,ic
    for _ in range(200):
        m=(lo+hi)/2
        if X(m)>x: lo=m
        else: hi=m
    return (lo+hi)/2
def g(x):
    A=al(isol(x)); return -math.log(A*(x+a))
def simpson(f,p,q,n):
    h=(q-p)/n; return h/3*(f(p)+f
[... 511 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T14:52:11

````
command:
cd /WORK; cat > out/verify.py <<'E'
"""Checks for: the third coefficient of the modified two-neighbour bootstrap model.
Standard library only.  Run: python3 -I verify.py   (from this directory)
Exact arithmetic (integers, fractions, rational intervals) is used where a check says 'exact'.
Checks marked 'float' are numerical tests of lemmas whose proofs are in proof.md."""
import itertools, math, random, sys, time
from collections import defaultdict
from fractions import Fraction as Fr
T0 = time.time()
random.seed(20261223)
OK = {}
def report(n, parts):
    good = all(v for _, v in parts)
    for name, v in parts: print("   [%s] %s" % ("ok" if v else "BAD", name))
    print("CLAIM %d: %s" % (n, "PASS" if good else "FAIL"), "(%.0f s)" % (time.time() - T0), flush=True)
    OK[n] = good
A = math.sqrt(2 + math.sqrt(2)); LAM3 = A * (2 * math.log(2) + 1 - math.log(A))

# ---------------------------------------------------------------- rational interval arithmetic
SC = 10 ** 45
def dn(x): return Fr(math.floor(x * SC), SC)
def up(x): return Fr(math.ceil(x * SC), SC)
class Iv:
    def __init__(s, lo, hi=None): s.lo = Fr(lo); s.hi = Fr(lo if hi is None else hi); assert s.lo <= s.hi
    def __add__(s, o): o = iv(o); return Iv(dn(s.lo + o.lo), up(s.hi + o.hi))
    __radd__ = __add__
    def __neg__(s): return Iv(-s.hi, -s.lo)
    def __sub__(s, o): return s + (-iv(o))
    def __rsub__(s, o): return iv(o) - s
    def __mul__(s, o):
        o = iv(o); c = [s.lo * o.lo, s.lo * o.hi, s.hi * o.lo, s.hi * o.hi]; return Iv(dn(min(c)), up(max(c)))
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = iv(o); assert o.lo > 0 or o.hi < 0
        return s * Iv(dn(1 / o.hi), up(1 / o.lo))
    def __rtruediv__(s, o): return iv(o) / s
def iv(x): return x if isinstance(x, Iv) else Iv(x)
def isq(x):
    x = iv(x); f = lambda q: Fr(math.isqrt(math.floor(q * SC * SC)), SC)
    return Iv(f(x.lo), f(x.hi) + Fr(1, SC))
def log1(x):
    k = 0; x = Fr(x)
    while x > Fr(4, 3): x /= 2; k += 1
    while x < Fr(2, 3): x *= 2; k -= 1
    def at(y):                       # log y = 2 atanh z
        z = (y - 1) / (y + 1); s = Iv(0); t = Iv(z); n = 1
        while n < 90: s = s + t / n; t = t * Iv(z) * Iv(z); n += 2
        r = up(2 * abs(z) ** n)      # tail: |z|<=1/5, sum_{j>=n}|z|^j/j <= 2|z|^n
        return 2 * (s + Iv(-r, r))
    return at(x) + (k * at(Fr(4, 3)) * 1 + k * at(Fr(3, 2)) if k else Iv(0))   # log 2 = log(4/3)+log(3/2)
def ilog(x): x = iv(x); return Iv(log1(x.lo).lo, log1(x.hi).hi)

# ---------------------------------------------------------------- the curve u(x)
def J_of(t):                         # smaller root of t(1-J) = J(1-2J)
    return 2 * t / ((1 + t) + math.sqrt(max(0.0, (1 + t) ** 2 - 8 * t)))
def u_of(x):
    psi = lambda u: u - A * u * math.sqrt(J_of(1 / u / u)) - x
    lo, hi = 1 + math.sqrt(2), x + 1 + math.sqrt(2) + 1e-12
    for _ in range(80):
        mid = (lo + hi) / 2
        if psi(mid) > 0: hi = mid
        else: lo = mid
    return (lo + hi) / 2
def simpson(f, p, q, n):
    h = (q - p) / n
    return h / 3 * (f(p) + f(q) + 4 * sum(f(p + (2 * k + 1) * h) for k in range(n // 2)) + 2 * sum(f(p + 2 * k * h) for k in range(1, n // 2)))
def gap_integral(X=None):
    g = lambda x: math.log1p((u_of(x) - x - A) / (x + A))
    top = 100.0 if X is None else X
    v = simpson(lambda s: g(s * s) * 2 * s, 0, 1, 400) + simpson(lambda s: g(math.exp(s)) * math.exp(s), 0, math.log(top), 1000)
    return v + (A / 4 / top ** 2 if X is None else 0)   # u-x-a = a/(2u^2)+..., tail a/(4X^2)

def claim1():
    a = isq(2 + isq(2)); r2 = isq(2)
    lam3 = a * (2 * ilog(2) + 1 - ilog(a))
    c = a * (1 + 3 * ilog(2) - ilog(1 + r2) / r2 + ilog((a - r2) / (a + r2)) / 2 - ilog((a - 1) / (a + 1)) / (2 * r2))
    print("   c in [%.15f, %.15f], width < 1e-35: %s" % (float(c.lo), float(c.hi), c.hi - c.lo < Fr(1, 10 ** 35)))
    print("   lambda_3 = %.15f, c - lambda_3 = %.15f" % (float(lam3.lo), float((c - lam3).lo)))
    gi = gap_integral(); print("   quadrature of int log(u/(x+a)) = %.9f" % gi)
    wrong = float((c - lam3).lo) + A * math.log(2)
    return [("exact: 3.4655987255 < c < 3.4655987256", Fr("3.4655987255") < c.lo and c.hi < Fr("3.4655987256")),
            ("exact: c - lambda_3 > 0.190776", (c - lam3).lo > Fr("0.190776")),
            ("float: closed form equals the integral up to 1e-5", abs(gi - float((c - lam3).lo)) < 1e-5),
            ("negative control: closed form with 4 log 2 in place of 3 log 2 is refuted", abs(gi - wrong) > 1e-5)]

# ---------------------------------------------------------------- closures and crossings
def merge(rects):
    ch = True
    while ch:
        ch = False
        for i in range(len(rects)):
            for j in range(i):
                a, b = rects[i], rects[j]
                dx = max(a[0] - b[2], b[0] - a[2], 0); dy = max(a[1] - b[3], b[1] - a[3], 0)
                if dx * dx + dy * dy <= 2:
                    r = (min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3]))
                    rects = [rects[t] for t in range(len(rects)) if t != i and t != j] + [r]; ch = True; break
            if ch: break
    return rects
def grow_local(S, sites):
    r = S; ch = True
    while ch:
        ch = False
        for x, y in sites:
            dx = max(x - r[2], r[0] - x, 0); dy = max(y - r[3], r[1] - y, 0)
            if 0 < dx * dx + dy * dy <= 2: r = (min(r[0], x), min(r[1], y), max(r[2], x), max(r[3], y)); ch = True
    return r
def types(kl, kr, ld, lu, local):
    k = kl + kr; l = ld + lu; L = 8 * (k + l + 2); cnt = defaultdict(int)
    cols = [-1 - i for i in range(kl)] + [L + i for i in range(kr)]
    rows = [-1 - i for i in range(ld)] + [L + i for i in range(lu)]
    S = (0, 0, L - 1, L - 1); box = (-kl, -ld, L - 1 + kr, L - 1 + lu)
    for m in range(min(k, l) + 1):
        for cs in itertools.combinations(range(k), m):
            for rs in itertools.permutations(range(l), m):
                fr = [r for r in range(l) if r not in rs]; fc = [c for c in range(k) if c not in cs]
                s = [(cols[c], rows[r]) for c, r in zip(cs, rs)] + [(6 * (i + 1), rows[r]) for i, r in enumerate(fr)] + [(cols[c], 6 * (i + 1)) for i, c in enumerate(fc)]
                full = grow_local(S, s) == box if local else merge([S] + [(x, y, x, y) for x, y in s]) == [box]
                if full: cnt[(len(fr), len(fc))] += 1
    return cnt
def series_J(n):                     # J = t + J^2/(1-J), coefficients by iteration
    J = [0] * (n + 1)
    for _ in range(n + 1):
        geo = [0] * (n + 1); pw = J[:]
        for _ in range(n):
            pw = [sum(pw[i] * J[d - i] for i in range(d + 1)) for d in range(n + 1)]
            geo = [x + y for x, y in zip(geo, pw)]
        J = [(1 if d == 1 else 0) + geo[d] for d in range(n + 1)]
    return J
def gf(K, M, c):                     # 1/(m^2-4mJ+2J^2) in alpha,beta,x,y
    def mul(p, q):
        r = defaultdict(int)
        for s, v in p.items():
            for t, w in q.items():
                z = tuple(i + j for i, j in zip(s, t))
                if z[0] <= K and z[1] <= M: r[z] += v * w
        return r
    m = mul({(0, 0, 0, 0): 1, (0, 1, 1, 0): -1}, {(0, 0, 0, 0): 1, (1, 0, 0, 1): -1}); J = {(n, n, 0, 0): c[n] for n in range(1, min(K, M) + 1)}
    den = defaultdict(int)
    for f, p, q in ((1, m, m), (-4, m, J), (2, J, J)):
        for t, v in mul(p, q).items(): den[t] += f * v
    neg = {t: -v for t, v in den.items() if any(t) and v}; tot = defaultdict(int); cur = {(0, 0, 0, 0): 1}
    while cur:
        for t, v in cur.items(): tot[t] += v
        cur = {t: v for t, v in mul(cur, neg).items() if v}
    return tot
PAIRS = [(k, l) for k in range(5) for l in range(k + 1) if 0 < k + l <= 6]
def compare(local, g):
    res = {}
    for k, l in PAIRS:
        tot = defaultdict(int)
        for kl in range(k + 1):
            for ld in range(l + 1):
                for t, v in types(kl, k - kl, ld, l - ld, local).items(): tot[t] += v
        want = {(i, j): g[(k, l, i, j)] for i in range(l + 1) for j in range(k + 1) if g.get((k, l, i, j))}
        res[(k, l)] = dict(tot) == want
    return res
JS = series_J(8); G_NL = gf(4, 4, JS); G_LOC = gf(4, 4, [0, 1, 0, 0, 0])
def claim2():
    r = compare(False, G_NL); bad = compare(False, G_LOC)
    # growth rate of the coefficients along the diagonal: ratio -> u(x)
    dev = []
    c = series_J(30)
    for x in (Fr(1, 2), Fr(1), Fr(2)):
        n = 60; J = [Fr(0)] * (n + 1)
        for i in range(1, 31): J[2 * i] = Fr(c[i])
        m = [Fr(1), -2 * x, x * x] + [Fr(0)] * (n - 2)
        mul = lambda p, q: [sum(p[i] * q[d - i] for i in range(d + 1)) for d in range(n + 1)]
        den = [s - 4 * t + 2 * w for s, t, w in zip(mul(m, m), mul(m, J), mul(J, J))]
        q = [Fr(1)]
        for d in range(1, n + 1): q.append(-sum(den[i] * q[d - i] for i in range(1, d + 1)))
        dev.append(abs(float(q[n] / q[n - 1]) - u_of(float(x))))
    print("   shapes (k,l) compared:", len(PAIRS), " deviation of coefficient ratio from u(x) at x=1/2,1,2:", ["%.1e" % d for d in dev])
    return [("exact: generic crossings by strips and blocks = coefficients of 1/(m^2-4mJ+2J^2), k+l<=6", all(r.values())),
            ("float: ratio of diagonal coefficients at order 60 equals u(x) up to 1e-3", max(dev) < 1e-3),
            ("negative control: the one-point-block series fails for (2,2),(3,2),(3,3),(4,2)", not any(bad[z] for z in ((2, 2), (3, 2), (3, 3), (4, 2))))]

# ---------------------------------------------------------------- counting bound
def claim3():
    s = []
    for n in range(1, 8):
        s.append(sum(1 for pi in itertools.permutations(range(n)) if merge([(i, y, i, y) for i, y in enumerate(pi)]) == [(0, 0, n - 1, n - 1)]))
    sig = [0] * 8                    # sigma = J/(1-J)
    pw = JS[:8]
    for _ in range(8):
        sig = [a + b for a, b in zip(sig, pw)]; pw = [sum(pw[i] * JS[d - i] for i in range(d + 1)) for d in range(8)]
    print("   perfect filling sets n=1..7:", s)
    g = {}; fill = {}
    for a in range(1, 5):
        for b in range(a, 5):
            cells = [(x, y) for x in range(a) for y in range(b)]; m = a * b; F = bytearray(1 << m); g[a, b] = defaultdict(int); fill[a, b] = [0] * (m + 1)
            need = [sum(1 << i for i, z in enumerate(cells) if z[0] == x) for x in range(a)] + [sum(1 << i for i, z in enumerate(cells) if z[1] == y) for y in range(b)]
            for M in range(1, 1 << m):
                if any(not M & t for t in need): continue
                if any(M >> i & 1 and F[M ^ (1 << i)] for i in range(m)): F[M] = 1; fill[a, b][bin(M).count("1")] += 1; continue
                if merge([(x, y, x, y) for i, (x, y) in enumerate(cells) if M >> i & 1]) == [(0, 0, a - 1, b - 1)]:
                    F[M] = 1; n = bin(M).count("1"); g[a, b][n] += 1; fill[a, b][n] += 1
            g[b, a] = g[a, b]; fill[b, a] = fill[a, b]
    tl = Fr(17157287, 10 ** 8)       # lower bound for t_* = 3 - sqrt 8
    s1 = Fr(41421357, 10 ** 8)       # upper bound for sqrt2 - 1
    okc = (3 - tl) ** 2 > 8 and (1 + s1) ** 2 > 2
    good = True; worst = 0; negc = False
    for y1, y2 in ((Fr(1, 100), Fr(1, 100)), (Fr(1, 80), Fr(1, 80)), (Fr(1, 60), Fr(1, 200)), (Fr(1, 1000), Fr(1, 50))):
        D = ((2 / (1 - y1) + 4 * y1) * (2 / (1 - y2) + 4 * y2) - 4) / 2; x0 = tl - D; assert x0 > 0
        for (a, b), d in g.items():
            v = sum(cnt * x0 ** n * y1 ** (n - a) * y2 ** (n - b) for n, cnt in d.items()); good &= v <= s1; worst = max(worst, float(v))
            if sum(cnt * n ** n * tl ** n for n, cnt in d.items()) > s1: negc = True
    lem42 = True
    for N in (800, 2000, 10 ** 5):
        B = Fr(7); y = B / N; D = ((2 / (1 - y) + 4 * y) ** 2 - 4) / 2; x0 = tl - D
        if x0 * B * B < 2: lem42 = False
        p = Fr(1, N * N)
        for (a, b), f in fill.items():
            if a <= b:
                Z = N ** (a + b) * sum(c * p ** n * (1 - p) ** (a * b - n) for n, c in enumerate(f)); lem42 &= Z <= x0 ** (-a) * (x0 * B) ** (a - b)
    print("   minimal filling sets of the 4x4 box by size:", dict(g[4, 4]), " largest weighted sum %.4f <= 0.4142" % worst)
    return [("exact: perfect sets counted by sigma = J/(1-J), n<=7", s == sig[1:]), ("exact: constants t_*, sqrt2-1 rounded in the safe direction", okc),
            ("exact: Lemma 4.1 on all boxes up to 4x4, four choices of (y1,y2)", good), ("exact: Lemma 4.2 for the true filling probability, boxes up to 4x4", lem42),
            ("negative control: the bound fails for inflated counts", negc)]

# ---------------------------------------------------------------- potential
GX, GW = [], []
def gauss(n):
    for i in range(n):
        z = math.cos(math.pi * (i + .75) / (n + .5))
        for _ in range(50):
            p0, p1 = 1.0, z
            for k in range(2, n + 1): p0, p1 = p1, ((2 * k - 1) * z * p1 - (k - 1) * p0) / k
            dp = n * (z * p1 - p0) / (z * z - 1); z -= p1 / dp
        GX.append(z); GW.append(2 / ((1 - z * z) * dp * dp))
gauss(24)
def L_of(x): return sum(w * math.log(u_of((s * (z + 1) / 2) ** 2)) * (z + 1) * s * s / 2 for z, w in zip(GX, GW)) if (s := math.sqrt(x)) else 0.0
xl = lambda t: t * math.log(t) if t > 0 else 0.0
def PHI(x, y): m = (x + y) / 2; return 2 * L_of(m) + 2 * xl(m) - xl(x) - xl(y)
def claim4():
    e1 = e2 = e3 = e4 = 0; adm = True; neg = False; k0 = math.log((1 + math.sqrt(2)) / 2)
    for _ in range(250):
        x, y = (10 ** random.uniform(-2.5, 1) for _ in range(2)); m = (x + y) / 2; h = 1e-4 * min(x, y)
        a = math.log(m * u_of(m) / x); b = math.log(m * u_of(m) / y)
        e1 = max(e1, abs((PHI(x + h, y) - PHI(x - h, y)) / 2 / h - a), abs((PHI(x, y + h) - PHI(x, y - h)) / 2 / h - b))
        al, be = math.exp(-a), math.exp(-b); mm = (1 - x * be) * (1 - y * al)
        adm &= x * be < 1 and al * be <= 3 - math.sqrt(8) + 1e-12 and mm - (2 + math.sqrt(2)) * J_of(al * be) >= -1e-9 and min(a, b) >= k0 - 1e-12
        x2, y2 = (10 ** random.uniform(-2.5, 1) for _ in range(2))
        e2 = max(e2, PHI(x, y) + PHI(x2, y2) - PHI(x + x2, y + y2)); e3 = max(e3, min(x, y) * math.log(3 + math.sqrt(8)) + k0 * abs(x - y) - PHI(x, y))
        ul = x + A; t = 1 / ul / ul               # local rate at a square of side x
        if t > 3 - math.sqrt(8) or (1 - x / ul) ** 2 < (2 + math.sqrt(2)) * J_of(t) - 1e-9: neg = True
    print("   gradient error %.1e, superadditivity excess %.1e, lower bound excess %.1e" % (e1, e2, e3))
    return [("float: gradient formula of Lemma 3.2(1)", e1 < 1e-5), ("float: admissibility, Lemma 3.2(2),(3)", adm), ("float: superadditivity and lower bound, Lemma 3.2(4)", e2 < 1e-7 and e3 < 1e-7),
            ("negative control: the local rate x+a is not admissible for the full model", neg)]

# ---------------------------------------------------------------- large scales
f = lambda z: -math.log(-math.expm1(-z))
def G_inf(p):                        # int_0^infty h_p
    P = A * math.sqrt(p); g = lambda z: math.log1p(P / (2 * math.sinh(z / 2)))
    lo = math.log(P) - 25                         # z = e^s, the part below contributes < 1e-9 P
    return simpson(lambda s: g(math.exp(s)) * math.exp(s), lo, math.log(60), 20000)
def claim5():
    rows = [(p, G_inf(p) / math.sqrt(p) - A / 2 * math.log(1 / p)) for p in (1e-6, 1e-8, 1e-10, 1e-12)]
    print("   N^-1 G(inf) - (a/2)log(1/p) at p=1e-6..1e-12:", ["%.6f" % r[1] for r in rows], "lambda_3 = %.6f" % LAM3)
    conv = abs(rows[-1][1] - LAM3) < 1e-4 and abs(rows[-1][1] - LAM3) < abs(rows[0][1] - LAM3)
    ded = 0; ident = 0; noD = 0
    h = lambda z: A / (2 * math.sinh(z / 2))
    for _ in range(40000):
        q = 10 ** random.uniform(-10, -4); p = -math.expm1(-q); X = 10 ** random.uniform(math.log10(math.sqrt(q)), 1.3); Y = X * 10 ** random.choice((random.uniform(0, 1), random.uniform(0, .01) , 3 * math.sqrt(q) * random.random() / X if X > 3 * math.sqrt(q) else 0))
        Y = min(Y, 300.0); M = (X + Y) / 2; D = f(X) + f(Y) - 2 * f(M); lhs = math.sqrt(q) * h(X) - math.log1p(math.sqrt(p) * h(M)); rhs = q * (X ** -2 + math.log(1 / q))
        ded = max(ded, (lhs - D) / rhs); noD = max(noD, lhs / rhs)
    print("   largest ratio in (7.2): %.3f, without the convexity term D: %.1f" % (ded, noD))
    # the elementary step, exact form of the sum over the 17 next rectangles
    el = 0; C2 = 2.0e5
    for _ in range(4000):
        q = 10 ** random.uniform(-12, -8); N = q ** -.5; y = 10 ** random.uniform(math.log10(50 * N), math.log10(.02 / q)); x = max(1.0, y / C2 * 10 ** random.uniform(-3, 0)); 
        if y < C2 * x: continue
        pr = {(1, 0): q * y, (0, 1): q * x, (1, 1): q * q * x * y + q, (2, 2): 20 * (q * q * x * y + q) ** 2}
        w = {}
        for (i, j) in pr:
            I = sum(2 * f(q * (x + y) / 2) - f(q * (x + t + .0)) for t in range(i)) + sum(2 * f(q * (x + y) / 2) - f(q * (y + t)) for t in range(j)); w[i, j] = math.exp(I)
        el = max(el, 2 * pr[1, 0] * w[1, 0] + 2 * pr[0, 1] * w[0, 1] + 4 * pr[1, 1] * w[1, 1] + 9 * pr[2, 2] * w[2, 2])
    print("   elementary step sum, largest value %.4f" % el)
    # the chain sum (9.2): exact recursion against 16 L^{1/4} theta^{-1/4} N + O(l^2)
    chain = True; ratios = []
    for p, L, th in ((.02, 1.0, 1.0), (.01, 4.0, 1.0), (.005, 16.0, 2.0)):
        n = 90; c1 = d1 = math.ceil(math.sqrt(th / p)); S = {(c1, d1): 1.0}
        for a in range(c1 + 1, n):
            for b in range(d1 + 1, n):
                S[a, b] = sum((a - c) * (b - d) * L / (p * c * d) ** 3 * v for (c, d), v in S.items() if c < a and d < b)
        r = math.log(max(S.values())) / (L ** .25 * th ** -.25 * p ** -.5); ratios.append(r); chain &= r <= 16
    print("   log of chain sum / (L^{1/4} theta^{-1/4} N):", ["%.2f" % r for r in ratios], "(bound 16)")
    return [("float: G(infinity) has third coefficient lambda_3, Lemma 7.1(a)", conv), ("float: inequality (7.2) with constant 10 on 40000 random points", ded < 10),
            ("float: elementary steps sum to at most 1, Lemma 9.5", el <= 1), ("float: chain sums obey (9.2)", chain),
            ("negative control: (7.2) without the convexity term fails", noD > 10)]

def claim6():
    r = compare(True, G_LOC); bad = compare(True, G_NL)
    sq = max(abs((x + A - x) ** 2 - (2 + math.sqrt(2))) for x in (0., 1., 7.))
    mn = min(math.log(m * (m + A) / x) for x, m in ((x, (x + y) / 2) for x, y in ((10 ** random.uniform(-3, 1), 10 ** random.uniform(-6, 1)) for _ in range(5000))))
    print("   smallest gradient entry of the local potential: %.4f (bound -0.1)" % mn)
    return [("exact: local generic crossings = coefficients of 1/(m^2-4mt+2t^2), k+l<=6", all(r.values())), ("float: u_loc = x+a solves the local equation", sq < 1e-12), ("float: gradient of the local potential is at least -0.1", mn >= -.1),
            ("negative control: the full series fails for the local model at (2,2)", not bad[2, 2])]

for i, fn in enumerate((claim1, claim2, claim3, claim4, claim5, claim6), 1): report(i, fn())
print("ALL PASS" if all(OK.values()) else "SOME CHECK FAILED"); sys.exit(0 if all(OK.values()) else 1)
E
cd out; time python3 -I verify.py > check_output.txt 2>&1; echo exit $?; tail -60 check_output.txt
````

### TOOL RESULT  2026-12-23T14:52:20

````
real	0m8.380s
user	0m8.339s
sys	0m0.024s
exit 0
   c in [3.465598725528713, 3.465598725528713], width < 1e-35: True
   lambda_3 = 3.274821773459498, c - lambda_3 = 0.190776952069215
   quadrature of int log(u/(x+a)) = 0.190778607
   [ok] exact: 3.4655987255 < c < 3.4655987256
   [ok] exact: c - lambda_3 > 0.190776
   [ok] float: closed form equals the integral up to 1e-5
   [ok] negative control: closed form with 4 log 2 in place of 3 log 2 is refuted
CLAIM 1: PASS (0 s)
   shapes (k,l) compared: 12  deviation of coefficient ratio from u(x) at x=1/2,1,2: ['1.2e-04', '9.4e-10', '4.6e-09']
   [ok] exact: generic crossings by strips and blocks = coefficients of 1/(m^2-4mJ+2J^2), k+l<=6
   [ok] float: ratio of diagonal coefficients at order 60 equals u(x) up to 1e-3
   [ok] negative control: the one-point-block series fails for (2,2),(3,2),(3,3),(4,2)
CLAIM 2: PASS (0 s)
   perfect filling sets n=1..7: [1, 2, 6, 22, 90, 394, 1806]
   minimal filling sets of the 4x4 box by size: {6: 16, 5: 160, 4: 22}  largest weighted sum 0.0494 <= 0.4142
   [ok] exact: perfect sets counted by sigma = J/(1-J), n<=7
   [ok] exact: constants t_*, sqrt2-1 rounded in the safe direction
   [ok] exact: Lemma 4.1 on all boxes up to 4x4, four choices of (y1,y2)
   [ok] exact: Lemma 4.2 for the true filling probability, boxes up to 4x4
   [ok] negative control: the bound fails for inflated counts
CLAIM 3: PASS (0 s)
   gradient error 4.1e-09, superadditivity excess 0.0e+00, lower bound excess 0.0e+00
   [ok] float: gradient formula of Lemma 3.2(1)
   [ok] float: admissibility, Lemma 3.2(2),(3)
   [ok] float: superadditivity and lower bound, Lemma 3.2(4)
   [ok] negative control: the local rate x+a is not admissible for the full model
CLAIM 4: PASS (2 s)
   N^-1 G(inf) - (a/2)log(1/p) at p=1e-6..1e-12: ['3.275673', '3.274907', '3.274830', '3.274823'] lambda_3 = 3.274822
   largest ratio in (7.2): 2.549, without the convexity term D: 14215.1
   elementary step sum, largest value 0.0001
   log of chain sum / (L^{1/4} theta^{-1/4} N): ['2.65', '2.65', '2.03'] (bound 16)
   [ok] float: G(infinity) has third coefficient lambda_3, Lemma 7.1(a)
   [ok] float: inequality (7.2) with constant 10 on 40000 random points
   [ok] float: elementary steps sum to at most 1, Lemma 9.5
   [ok] float: chain sums obey (9.2)
   [ok] negative control: (7.2) without the convexity term fails
CLAIM 5: PASS (8 s)
   smallest gradient entry of the local potential: -0.0781 (bound -0.1)
   [ok] exact: local generic crossings = coefficients of 1/(m^2-4mt+2t^2), k+l<=6
   [ok] float: u_loc = x+a solves the local equation
   [ok] float: gradient of the local potential is at least -0.1
   [ok] negative control: the full series fails for the local model at (2,2)
CLAIM 6: PASS (8 s)
ALL PASS
````

## ASSISTANT  2026-12-23T14:52:28

All six claims pass in 8 seconds. While I write the remaining files, I'll run longer sampling jobs to tighten the independent evidence, and repeat the prior-work search.

### TOOL CALL Bash  2026-12-23T14:52:29

````
command:
cd /WORK; head -60 out/src/ti.c; ls -la --time-sync out/runs 2>/dev/null || ls -la out/runs; ls out/src runs scripts; grep -n "ti " notes.md | head; tail -8 out/log.md; cut -c1-160 out/sources.md; python3 -V; gcc --version | head -1
````

### TOOL RESULT  2026-12-23T14:52:29

````
/* Thermodynamic integration of log I_p(n x n), modified two-neighbour model.
   d log I / d theta = E[|A| | filled] - p n^2, theta=log(p/(1-p)). MCMC conditioned on filling.
   usage: ti n N sweeps seed ; prints log I at p=1/N^2 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
static uint64_t s[2]; static inline uint64_t rnd(){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline double U(){return (rnd()>>11)*(1.0/9007199254740992.0);}
static int n; static unsigned char A[66*66],B[66*66]; static int st[66*66];
static int filled(){ /* closure by queue */
  int w=n+2,top=0,c=0; memset(B,0,sizeof B);
  for(int y=1;y<=n;y++)for(int x=1;x<=n;x++)if(A[y*w+x]){B[y*w+x]=1;st[top++]=y*w+x;c++;}
  while(top){int u=st[--top]; int d[4]={1,-1,w,-w};
    for(int k=0;k<4;k++){int v=u+d[k],x=v%w,y=v/w; if(x<1||y<1||x>n||y>n||B[v])continue;
      if((B[v+1]|B[v-1])&&(B[v+w]|B[v-w])){B[v]=1;c++;st[top++]=v;}}}
  return c==n*n;}
int main(int c,char**v){ n=atoi(v[1]);double N=atof(v[2]);long sw=atol(v[3]);s[0]=atol(v[4])*7919+13;s[1]=88172645463325252ULL; for(int i=0;i<50;i++)rnd();
  int w=n+2; double p1=0.6,th1=log(p1/(1-p1)),p0=1/(N*N),th0=log(p0/(1-p0)); int G=(int)ceil((th1-th0)/0.15); double h=(th1-th0)/G,acc=0,var=0;
  /* start value: log I at p1 by direct sampling */
  long ok=0,T=20000; for(long t=0;t<T;t++){for(int y=1;y<=n;y++)for(int x=1;x<=n;x++)A[y*w+x]=U()<p1; ok+=filled();}
  double base=log((double)ok/T); int m=0;
  do{m=0;for(int y=1;y<=n;y++)for(int x=1;x<=n;x++)m+=A[y*w+x]=U()<p1;}while(!filled());
  int *pos=malloc(sizeof(int)*w*w); 
  for(int g=0;g<=G;g++){ double th=th1-g*h,p=1/(1+exp(-th)),r=p/(1-p),sum=0,s2=0; long cnt=0; double blk=0;long nb=0;
    m=0;for(int y=1;y<=n;y++)for(int x=1;x<=n;x++)if(A[y*w+x])pos[m++]=y*w+x;
    long steps=sw*(long)(n*4+20), burn=steps/5;
    for(long t=0;t<steps+burn;t++){ double q=U();
      if(q<0.5){ /* move an occupied site: same row, same column, or near */
        int i=rnd()%m,u=pos[i],x=u%w,y=u/w,X=x,Y=y; int k=rnd()%3; if(k==0)X=1+rnd()%n; else if(k==1)Y=1+rnd()%n; else {X=x-1+rnd()%3;Y=y-1+rnd()%3;}
        if(X>=1&&Y>=1&&X<=n&&Y<=n&&!A[Y*w+X]){A[u]=0;A[Y*w+X]=1; if(filled())pos[i]=Y*w+X; else {A[u]=1;A[Y*w+X]=0;}} }
      else if(q<0.75){ /* add: choose uniform site */
        int X=1+rnd()%n,Y=1+rnd()%n,z=Y*w+X; if(!A[z]&&U()<r*n*n/(m+1.0)){A[z]=1;pos[m++]=z;} }
      else { int i=rnd()%m,z=pos[i]; if(U()<m/(r*n*n)){A[z]=0; if(filled()){pos[i]=pos[--m];} else A[z]=1;} }
      if(t>=burn){sum+=m;cnt++;blk+=m; if(cnt%(steps/20)==0){double b=blk/(steps/20);s2+=b*b;nb++;blk=0;}} }
    double e=sum/cnt,d=e-p*n*n,wgt=(g==0||g==G)?0.5:1; acc+=wgt*h*d; double vb=(s2/nb-e*e)/(nb-1); if(vb>0)var+=wgt*wgt*h*h*vb; }
  double lI=base-acc; printf("n %d N %g logI %.4f se %.4f  (logI+2n logN)/N %.5f\n",n,N,lI,sqrt(var),(lI+2*n*log(N))/N); return 0;}
total 24
drwxrwxr-x 2 user user 4096 Dec 23 14:39 .
drwxrwxr-x 4 user user 4096 Dec 23 14:52 ..
-rw-rw-r-- 1 user user  238 Dec 23 14:47 ti_a.txt
-rw-rw-r-- 1 user user   61 Dec 23 14:45 ti_b.txt
-rw-rw-r-- 1 user user   61 Dec 23 14:47 ti_c.txt
-rw-rw-r-- 1 user user   61 Dec 23 14:49 ti_d.txt
out/src:
ti.c
types_enum.py

runs:
chain.log
gap.log
insert_1.log
insert_2.log
insert_3.log
insert_4.log
monotone.log
ti

scripts:
chain.py
cval.py
exact
exact.c
gap.py
insert.py
monotone.py
pred.py
types.py
- 2026-12-23 13:57 Read the problem entry, review thread, main paper intro and open problems.
- 2026-12-23 14:02 Read the locality proof. Its loss above side M/sqrt(p) looks like exp(eps(M)/sqrt(p)), so the question reduces to scale 1/sqrt(p). Not proved yet.
- 2026-12-23 14:02 Two web searches found no newer result on the third term.
- 2026-12-23 14:02 Exact enumeration: minimal filling sets of n x n boxes number 1, 2, 6, 22, 90. Growth monotonicity held in 5,790 exact comparisons.
- 2026-12-23 14:02 Separable permutations below side 0.176/
[... 2279 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-23T14:52:30

````
query:
modified two-neighbour bootstrap percolation third term sharp threshold constant infection time locality conjecture proof

mode:
extended
````

### TOOL CALL WebSearch  2026-12-23T14:52:31

````
query:
bootstrap percolation internally filled rectangles separable permutations generating function critical droplet scaling limit third order asymptotics

mode:
standard
````

### TOOL RESULT  2026-12-23T14:52:36

````
Web search results for query: "bootstrap percolation internally filled rectangles separable permutations generating function critical droplet scaling limit third order asymptotics"

Links: [{"title":"Bootstrap Percolation, Indecomposable Permutations, and the nnitalic_n-Kings problem","url":"https://arxiv.org/html/2508.02030v1"},{"title":"ECA2026 S2A6","url":"https://ecajournal.haifa.ac.il/Volume2026/ECA2026_S2A6.pdf"},{"title":"Bootstrap percolation is local","url":"https://arxiv.org/pdf/2404.07903"},{"title":"Separable permutation","url":"https://Www.Wikipedia.org/wiki/Separable_permutation"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1001.1977"},{"title":"Percolating sets and the operad of permutations","url":"https://arxiv.org/pdf/2411.00753"},{"title":"separable meanandvar realversion rev5","url":"https://pinsky.net.technion.ac.il/files/2026/01/separable-meanandvar-realversion-rev5.pdf"},{"title":"Bootstrap percolation","url":"https://wikipedia.com/wiki/Bootstrap_percolation"},{"title":"Percolating sets and the operad of permutations","url":"https://www.bohrium.com/paper-details/percolating-sets-and-the-operad-of-permutations/1060440813609156612-108532"},{"title":"The Brownian limit of separable permutations","url":"https://arxiv.org/pdf/1602.04960"}]

The search only partly covers your query. It found the link between separable permutations and bootstrap percolation, but nothing on critical droplets or third-order asymptotics for internally filled rectangles.

- **Shapiro and Stephens (1991)** are the original source. Per a Wikipedia summary, they showed that the permutations transformed into the all-one matrix by bootstrap percolation are exactly the separable permutations. The separable permutations are enumerated by the Schröder numbers. (SIAM Journal on Discrete Mathematics, 4 (2): 275–280, 1991)
- **Generating functions:** A 2025 paper by Huibregtse, Lemus-Vidales, and Vella revisits Shapiro and Stephens' generating-function results on no-growth permutation matrices, and a 2026 version is in the ECA journal. A separate paper on separable permutations gives the generating function of {sn} for their counts and notes a root of that generating function, 3 − 2√2, plays a key role in the proofs.
- **Scaling limits:** Per arXiv 2404.07903 (Bootstrap percolation is local), typical separable permutations admit a scaling limit called the Brownian separable permuton. The same source discusses third-order exponent estimates for Froböse bootstrap percolation, though it is not clear these match your critical-droplet question.
- **Critical behaviour:** The 2010 paper by Gravner, Holroyd, and related work on generalized bootstrap percolation covers metastability thresholds and asymptotic bounds, but the snippets did not address the third-order critical droplet expansion.

A follow-up search on "critical droplet bootstrap percolation" or the arXiv 2404.07903 paper would be the best next step.


````

### TOOL RESULT  2026-12-23T14:52:37

````
Web search results for query: "modified two-neighbour bootstrap percolation third term sharp threshold constant infection time locality conjecture proof"

Links: [{"title":"A sharp threshold for a modified bootstrap percolation with recovery","url":"https://arxiv.org/html/1505.08030"},{"title":"Sharp Metastability Threshold for Two-Dimensional Bootstrap Percolation","url":"https://arxiv.org/html/math/0206132"},{"title":"arXiv:1505.08030v1 [math.PR] 29 May 2015 Noname manuscript No.","url":"https://arxiv.org/pdf/1505.08030"},{"title":"Bootstrap percolation is local","url":"https://arxiv.org/html/2404.07903"},{"title":"Polluted Modified Bootstrap Percolation","url":"https://arxiv.org/pdf/2503.15746"},{"title":"The time of bootstrap percolation with dense initial sets","url":"https://arxiv.org/html/1205.3922"},{"title":"The Annals of Probability 2014, Vol. 42, No. 4, 1337–1373","url":"https://projecteuclid.org/journals/annals-of-probability/volume-42/issue-4/The-time-of-bootstrap-percolation-with-dense-initial-sets/10.1214/12-AOP818.pdf"},{"title":"A Sharp Threshold for a Modified Bootstrap Percolation with Recovery - University of Bristol","url":"https://research-information.bris.ac.uk/en/publications/a-sharp-threshold-for-a-modified-bootstrap-percolation-with-recov/"},{"title":"The Metastability Threshold for Modiﬁed Bootstrap Percolation in d Dimensions","url":"http://aeholroyd.org/papers/mb.pdf"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1002.3881"}]

The search turned up related work but not a direct proof of a third-term sharp threshold with constant infection time for the modified model.

- **Closest match:** "Bootstrap percolation is local" (arXiv 2404.07903) says that for two of the most classical models, two-neighbour and Froböse, upper bounds are sharp to essentially arbitrary precision, by linking them to their local counterparts. It also defines modified two-neighbour bootstrap percolation, where two opposite corners of a 1×1 square are sufficient to infect the other two corners. The snippet mentions a sharp-asymptotics result for two-neighbour percolation and estimated the second term exponent for local modified two-neighbour model to be 2/3 instead of 1/2. I did not see a third-term result in the retrieved text, so check the full paper.
- **Modified model threshold:** Holroyd's 2002 paper (arXiv math/0206132) states that the same results hold for the so-called modified bootstrap percolation model, but with threshold λ'=π^2/6.
- **Metastability in d dimensions:** Holroyd's "The Metastability Threshold for Modified Bootstrap Percolation in d Dimensions" says the present work is the first proof of the existence of a sharp threshold λ for a bootstrap percolation model in 3 or more dimensions.
- **Time to infection:** Gravner, Holroyd and Morris's paper on dense initial sets (arXiv 1205.3922) proves results for the modified d-neighbour rule and shows that for certain ranges of p=p(n), the time at which percolation occurs is concentrated either on a single value or on two consecutive values. This is about time concentration, not a third-term constant.

I did not find a source confirming a proof of the specific locality conjecture for the modified model's third term. The "Bootstrap percolation is local" paper is the most likely place to look for that, and its appendix on locality may be relevant.


````

### TOOL CALL Bash  2026-12-23T14:52:43

````
command:
cd /WORK; grep '2410.01619' out/sources.md; P=/TOOLS/read_paper.py
python3 -I $P 2410.01619 --grep 'modified' | cut -c1-500 | head -30; python3 -I $P 2411.00753 --grep 'Shapiro' | cut -c1-500 | head -8
( time ./runs/ti 32 32 200 5 ) 2>&1 | head -3
python3 -I /TOOLS/list_issues.py PC-90605; sed -n '/Conjecture 8.1/,/Remark 8.4\|## /p' /PAPERS/2612.27602.txt | cut -c1-900 | tail -40
````

### TOOL RESULT  2026-12-23T14:52:53

````
- Hartarsky, Teixeira, "Locality approach to the bootstrap percolation paradox", https://arxiv.org/abs/2410.01619. Selected passages. Taken: numerical third term 6.54/sqrt(p) for the log density of the local modified model.
   41: MBP - Modified two-neighbour BP:
  258: A. E. Holroyd, The metastability threshold for modified bootstrap percolation in $d$ dimensions, Electron. J. Probab. 11 , Paper No. 17, 418 (2006) .
  336: The precise transition rates used in the algorithm can be found in [ 43 , Table 1] for FBP, while for MBP they can be read off the source code file bootstrap/taichi/modified.py , available at the repository https://github.com/augustoteixeira/bootstrap . The resulting data is gathered in Tab. 1 . Bes
   22: We give an operadic interpretation of the known result of L.Shapiro and A.B.Stephens that characterizes percolating permutation matrices. A relation of ideals and suboperads of the non-symmetric operad of permutations to percolative properties of sets in the 2-neighbor percolation process on a squar
   73: In this regard, the infinite family of minimal percolating sets examined by L. Shapiro and A. B. Stephens in [ SS91 ] is of particular interest for us.
   85: In operadic terms, the result of Shapiro and Stephens can be restated as follows.
  665: Louis Shapiro and A Stephens
n 32 N 32 logI -166.8475 se 1.7483  (logI+2n logN)/N 1.71749

real	0m9.146s
0 issue(s) name PC-90605
###### Conjecture 8.1 (Local third term) .

For the local modified two-neighbour bootstrap percolation model, we have

$\log\tau_{\mathrm{loc}}=\frac{\lambda_{1}}{p}-\frac{\lambda_{2}\log(1/p)}{\sqrt{p}}-\frac{\lambda_{3}+o(1)}{\sqrt{p}}$

with high probability as $p\to 0$.

We expect that a suitable adaptation of Section 7 in the spirit of Section 6 can be used to prove Conjecture 8.1 . We have not pursued this because of the next conjecture.

###### Conjecture 8.2 (Non-local third term) .
````

### TOOL CALL Bash  2026-12-23T14:53:02

````
command:
cd /WORK; 
(timeout 5400 ./runs/ti 64 64 5000 101 > out/runs/tl_a.txt 2>&1 &) ; (timeout 5400 ./runs/ti 64 64 5000 102 > out/runs/tl_b.txt 2>&1 &)
(timeout 5400 ./runs/ti 48 48 8000 103 > out/runs/tl_c.txt 2>&1 &) ; (timeout 5400 sh -c './runs/ti 16 16 60000 104; ./runs/ti 24 24 30000 105; ./runs/ti 32 32 20000 106' > out/runs/tl_d.txt 2>&1 &)
F=/PAPERS/2612.27602.txt; n=$(grep -n 'Conjecture 8.2' $F | tail -1 | cut -d: -f1); sed -n "$n,$((n+32))p" $F | cut -c1-1500
P=/TOOLS/read_paper.py; python3 -I $P 2410.01619 --grep '6.54' | cut -c1-900; python3 -I $P 2411.00753 --lines 70-92 | cut -c1-700
sed -n '/2410/,+1p;' out/sources.md; wc out/sources.md; python3 -c "
import json;d=json.load(open('input/problem.json'));print(list(d))
for k in d:
  if isinstance(d[k],str) and len(d[k])<900: print(k,':',d[k])" | cut -c1-900 | head -40
````

### TOOL RESULT  2026-12-23T14:53:02

````
This coincides to main order with the probability that a square with side length $a=\varepsilon/\sqrt{p}$ is locally internally filled and contains exactly $a$ infections. Indeed, such minimal configurations are known as X-class permutations and their number is known to be asymptotically $(2+\sqrt{2}+o(1))^{a}$ as $a\to\infty$ [ 3 , 19 ] . This is to be contrasted with the asymptotic number $(3+\sqrt{8}+o(1))^{a}$ of separable permutations, which are the minimal configurations for the non-local modified model [ 17 ] . This difference is behind Eq. 7 and the fact that $\lambda_{3}^{\prime}\neq\lambda_{3}$. We expect that Conjecture 8.2 would require the study of suitable perturbations of separable permutations.

Finally, generalisations of the locality approach to further models remain of major interest, but we do not repeat the discussion of [ 10 ] *Section 8.3 here.

## Acknowledgements

The authors thank the Brazilian-French Network in Mathematics for supporting this project in 2025. During this period, IH was partially funded by the French National Research Agency (ANR) under the projects \href https://doi.org/10.67599/ANR-26-CE40-0499ANR-26-CE40-0499 BOOSTER and \href https://doi.org/10.67599/ANR-26-CE40-1519ANR-26-CE40-1519 ASPIC. CM thanks CNPq for the financial support through the PhD scholarship and the grant “Programa de Capacitação Institucional” (PCI) (316166/2026-0). AT was supported by grants “Projeto Universal” (406250/2016-2) from CNPq, “Produtividade em Pesquisa” (304437/2018-2) from CNPq and “Cientista do Nosso Estado” (204.377/2024) from FAPERJ. For the purpose of Open Access, a CC-BY public copyright licence has been applied by the authors to the present document and will be applied to all subsequent versions up to the Author Accepted Manuscript arising from this submission.

##### Declaration on the use of AI.

No artificial intelligence tools were used in the development of the mathematical ideas, arguments, or proofs presented in this paper, nor were they used for drafting, writing or polishing the manuscript.

## Appendix A Proof of Lemma 3.13

Let $Q=R(a,b)$ be a rectangle with $a\wedge b\geqslant 2$. Fix $A\subset Q$ such that $A\in\mathcal{I}(Q)$. Let $R$ be maximal with respect to inclusion among the rectangles $R\subset Q$ such that $A\in\mathcal{C}_{\mathrm{loc}}(R,Q)\cap(\mathcal{I}(S)\circ\mathcal{I}(T))$ for some decomposition $(S,T)$ of $Q$ with $R=[S\cup T]$.

###### Claim A.1 .

Such $R$ exist.

###### Proof.

We proceed by induction on $a+b$. By Lemma 2.6 , let $S,T\subsetneq Q$ be rectangles such that $A\in\mathcal{I}(S)\circ\mathcal{I}(T)$ and $[S\cup T]=Q$. If condition ( 33 ) of Definition 3.10 is satisfied, then it suffices to set $R=Q$ and we are done. Assume that, on the contrary, without loss of generality, $S=R(0,y;a,y+d)$ for some integers $d\in[1,b)$ and $y\in[0,b-d]$. Then observe that $\mathcal{I}(T)\subset\mathcal{C}_{\mathrm{loc}}(S,Q)$ by Observation 2.4 . Therefore, the induction hypothesis applied to $S$ and Observation 2.3 conclude the proof of the claim, unless $d=1$.

Assume $d=1$. Then we can find $\varepsilon=\pm 1$ and $t\in R(0,y+\varepsilon 1;a,y+\varepsilon+1)\cap A$. Moreover, $d=1$ and $A\in\mathcal{I}(S)$ implies $S\subset A$, so we can find $s\in A\cap(t-\{(1,1),(-1,1)\})$. Then $(\{s\},\{t\})$ is a decomposition of $Q$ with $A\in\mathcal{C}_{\mathrm{loc}}([\{s,t\}],Q)\cap(\mathcal{I}(\{s\})\circ\mathcal{I}(\{t\}))$, as claimed.
∎

The proof of Lemma 3.13 is complete, once we prove the following.

###### Claim A.2 .

Setting $(x,y)+R(a^{\prime},b^{\prime}):=R$, we have

  118: $\log\rho_{\ell}\sim\frac{-\pi^{2}}{3p}+\frac{\sqrt{2+\sqrt{2}}\log(1/p)}{\sqrt{p}}+\frac{6.54}{\sqrt{p}}$
   70: Nevertheless, as we discuss in the present work, there are infinite families of percolating and non-percolating sets that do retain their respective percolative qualities under block renormalization and reduction. Such families
   71: can be generated by means of a certain ope
[... 4572 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T14:53:08

````
command:
cd /WORK; sed -n '162,198p;217,304p' /PAPERS/2612.27602.txt; python3 -c "
import json;d=json.load(open('input/problem.json'));print(d['statement'][:3500])"; sed -n '1722,1764p' /PAPERS/2612.27602.txt
````

### TOOL RESULT  2026-12-23T14:53:08

````
### 2.1 Model

Recall that the modified model was defined in ( 1 ) and its infection time $\tau$ in ( 2 ). Given $A_{0}\subset{\mathbb{Z}}^{2}$, we denote by $[A]=\bigcup_{t\geqslant 0}A_{t}$ the closure , that is, the set of eventually infected sites with initial condition $A=A_{0}$. The law of $A$ is i.i.d. Bernoulli with a fixed parameter $p\in(0,1)$ and is denoted by ${\mathbb{P}}_{p}$.

For $x\in{\mathbb{Z}}^{2}$, let $N(x)=\{y\in{\mathbb{Z}}^{2}:\|x-y\|_{2}=1\}$. The local modified model with initial set of infections $A\subset{\mathbb{Z}}^{2}$ and germ $x\in A$ is given by $X_{0}^{x}=\{x\}$, $A_{0}^{x}=A$ and

$\displaystyle X_{t+1}^{x}$
$\displaystyle{}=X_{t}^{x}\cup\{y\in A_{t}^{x}:N(y)\cap X_{t}^{x}\neq\varnothing\},$

(8)

$\displaystyle A_{t+1}^{x}$
$\displaystyle{}=A_{t}^{x}\cup\{N(u)\cap N(v):u\in A^{x}_{t},v\in X^{x}_{t},\|u-v\|_{2}=\sqrt{2}\}.$

(9)

We refer to $X_{t}^{x}$ as the set of germed sites and $A_{t}^{x}$ as the set of infected sites at time $t$. In words, the above dynamics is the following. All infected neighbors of a germ also become germs. Meanwhile, infections appear in 4-cycles with a pair of non-adjacent germ and infection.

We define the local infection time

$\tau_{\mathrm{loc}}=\inf_{x\in A}\inf\{t\geqslant 0:0\in X_{t}^{x}\}\geqslant\tau.$

(10)

The local closure is denoted by $[A]^{x}=\bigcup_{t\geqslant 0}X_{t}^{x}$.

The double-local model is defined by keeping Eq. 8 and replacing Eq. 9 with:

$A_{t+1}^{x}=A_{t}^{x}\cup\{N(u)\cap N(v):u,v\in A_{t}^{x},u\neq v,\exists w\in X_{t}^{x}\text{ with }\|u-w\|_{2}\leqslant\sqrt{5},\|v-w\|_{2}\leqslant\sqrt{5}\}.$

(11)

In words, the important addition with respect to the (single) local model is that whenever two opposite corners of a $4$-cycle are infected and a germ sits diagonally from this cycle, the cycle becomes infected (and then germed in at most five more steps), as illustrated in Figure 1 . We correspondingly define $\tau_{2\mathrm{loc}}$ as in Eq. 10 and similarly for the closure $[A]_{2}^{x}$. It is not hard to check that $\tau\leqslant\tau_{2\mathrm{loc}}\leqslant\tau_{\mathrm{loc}}$.

$\to$ $\to$ $\to$ $\to$ $\to$ $\to$
Figure 1 : Illustration of the evolution of the double-local model in the only type of configuration where it differs from the local model (which does not do anything with this initial condition). The full circles represent the set $X^{x}_{t}$ of germs and empty circles represent the set $A_{t}^{x}$ of infections.

### 2.3 The events $\mathcal{O}$, $\mathcal{I}$ and $\mathcal{C}_{\mathrm{loc}}$

For $X\subset{\mathbb{Z}}^{2}$, we define the occupation event

$\mathcal{O}(X)=\left\{A\subset{\mathbb{Z}}^{2}:A\cap X\neq\varnothing\right\}$

(12)

that $X$ contains an initial infection. We define the internal filling , local internal filling and (local) crossing events

$\displaystyle\mathcal{I}(X)$
$\displaystyle{}=\{A\subset{\mathbb{Z}}^{2}:[A\cap X]=X\},$

(13)

$\displaystyle\mathcal{I}_{\mathrm{loc}}(X)$
$\displaystyle{}=\{A\subset{\mathbb{Z}}^{2}:\exists x\in A\cap X:[A\cap X]^{x}=X\},$

(14)

$\displaystyle\mathcal{C}_{\mathrm{loc}}(X,Y)$
$\displaystyle{}=\left\{A\subset{\mathbb{Z}}^{2}:\exists x\in X,[X\cup(A\cap Y)]^{x}=Y\right\},$

(15)

where $X\subset Y\subset{\mathbb{Z}}^{2}$.
Note that even though we never use a non-local version of $\mathcal{C}_{\mathrm{loc}}(X,Y)$, we still keep the subscript to remind the reader that the definition is local. We analogously define $\mathcal{I}_{2\mathrm{loc}},\mathcal{C}_{2\mathrm{loc}}$ as in Eqs. 14 and 15 for the double-local model and note that $\mathcal{I}(X)\supset\mathcal{I}_{2\mathrm{loc}}(X)\supset\mathcal{I}_{\mathrm{loc}}(X)$ and $\mathcal{C}_{2\mathrm{loc}}(X,Y)\supset\mathcal{C}_{\mathrm{loc}}(X,Y)$ for all $X,Y$.

The next few properties of these events follow directly from the definitions.

###### Observation 2.3 (Stacking crossings) .

For any $X\subset Y\subset Z\subset{\mathbb{Z}}^{2}$ we have

$\displaystyle\mathcal{I}(X)\cap\mathcal{C}_{\mathrm{loc}}
[... 7105 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T14:53:22

````
command:
cd /WORK; python3 - <<'E'
s=open('out/proof.md').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("- \\log\\tau\\Big] \\to c .$$","- \\log\\max(1,\\tau)\\Big] \\to c .$$\n(The maximum only matters for $\\tau=0$, which has probability $p$.)")
r("A *perfect set* is a filling set of an $n\\times n$ box with exactly one point in each row and each column.","A *perfect set* is a filling set of an $n\\times n$ box with exactly one point in each row and each column. By a theorem of Shapiro and Stephens (1991, restated in arXiv:2411.00753)\nthese are the separable permutations, counted by the large Schröder numbers. The short proofs are included, because their steps are used again.")
r("so that the times at most double.","so that a box $V$ is full of germs after at most $2|V|$ steps.")
s+="""
The Schröder numbers and the link between perfect sets and separable permutations are classical (Shapiro and Stephens 1991, as restated in arXiv:2411.00753, introduction). Hartarsky and Teixeira, arXiv:2410.01619, report the numerical
third term $6.54/\\sqrt p$ for $\\log$ of the density of the local modified model. This agrees with $2\\lambda_3=6.5496...$ in Theorem 2.
"""
open('out/proof.md','w').write(s)
v=open('out/verify.py').read()
v=v.replace("(A / 4 / top ** 2 if X is None else 0)   # u-x-a = a/(2u^2)+..., tail a/(4X^2)","(A / 4 / (top + A) ** 2 if X is None else 0)   # u-x-a = a/(2u^2)+..., tail a/(4u^2)")
v=v.replace("up to 1e-5\", abs(gi - float((c - lam3).lo)) < 1e-5)","up to 1e-7\", abs(gi - float((c - lam3).lo)) < 1e-7)")
open('out/verify.py','w').write(v)
E
cd out; python3 -I verify.py > check_output.txt; echo $?; sed -n 1,8p check_output.txt; grep CLAIM check_output.txt
cd ..; rm -f out/runs/ti_?.txt.bak; cat out/runs/tl_*.txt; date -u
````

### TOOL RESULT  2026-12-23T14:53:30

````
0
   c in [3.465598725528713, 3.465598725528713], width < 1e-35: True
   lambda_3 = 3.274821773459498, c - lambda_3 = 0.190776952069215
   quadrature of int log(u/(x+a)) = 0.190776946
   [ok] exact: 3.4655987255 < c < 3.4655987256
   [ok] exact: c - lambda_3 > 0.190776
   [ok] float: closed form equals the integral up to 1e-7
   [ok] negative control: closed form with 4 log 2 in place of 3 log 2 is refuted
CLAIM 1: PASS (0 s)
CLAIM 1: PASS (0 s)
CLAIM 2: PASS (0 s)
CLAIM 3: PASS (0 s)
CLAIM 4: PASS (2 s)
CLAIM 5: PASS (8 s)
CLAIM 6: PASS (8 s)
Wed Dec 23 14:53:30 UTC 2026
````

### TOOL CALL Bash  2026-12-23T14:54:10

````
command:
cd /WORK; cat > out/README.md <<'E'
# The third coefficient of the modified two-neighbour bootstrap model

**Result.** Conjecture 8.2 of Hartarsky, Maura and Teixeira (arXiv:2612.27602) holds, and the constant is explicit. With $a=\sqrt{2+\sqrt2}$ and
$D_p=\sqrt p\,[\lambda_1/p-\lambda_2\log(1/p)/\sqrt p-\log\max(1,\tau)]$, $D_p$ converges in probability as $p\to0$ to

$$c=a\Big[1+3\log2-\tfrac1{\sqrt2}\log(1+\sqrt2)+\tfrac12\log\tfrac{a-\sqrt2}{a+\sqrt2}-\tfrac1{2\sqrt2}\log\tfrac{a-1}{a+1}\Big]=3.46559872552\ldots$$

This is strictly larger than $\lambda_3=3.27482177\ldots$ The difference is $0.19077695\ldots$ The same method proves Conjecture 8.1 there: in the local model the constant is exactly $\lambda_3$.

**Open statement addressed.** The question asks whether there is a finite constant $c>\lambda_3$ with $D_p\to c$ in probability. The answer is yes.

## Claims

1. **Main theorem.** $D_p\to c$ in probability, with the closed form above and $c-\lambda_3>0.190776$. (Proof: `proof.md`, Sections 5 to 10. The enclosure of $c$ is checked in rational interval arithmetic.)
2. **Crossings at scale $1/\sqrt p$.** The leading order of the probability that a filled rectangle grows by $k$ columns and $l$ rows is the coefficient of $\alpha^k\beta^l$ in $1/(m^2-4mJ+2J^2)$, where $m=(1-x\beta)(1-y\alpha)$ and $J=J(\alpha\beta)$ counts
   $\oplus$-indecomposable separable permutations. (Lemmas 2.1, 2.2. Checked by exact enumeration for $k+l\le6$, $l\le k\le4$.)
3. **Counting bound.** A weighted count of all minimal filling sets, including non-separable ones, is at most $\sqrt2-1$. (Lemmas 4.1, 4.2. Checked exactly on all boxes up to 4 by 4.)
4. **Potential.** $\Phi(x,y)=2L(m)+2m\log m-x\log x-y\log y$ with $m=(x+y)/2$ is superadditive and its gradient is admissible for the generating function in claim 2. (Lemma 3.2. Tested on random points.)
5. **Large scales.** From side $MN$ up to side of order $\log(1/p)/p$ the full model gains nothing over the local one up to a factor $e^{o(N)}$, $N=p^{-1/2}$, after $p\to0$ and then $M\to\infty$. (Sections 7 to 9. The analytic inequalities are tested numerically.)
6. **Local model.** For the local modified model the third coefficient converges to exactly $\lambda_3$. (Section 11. The local crossing count is checked exactly for $k+l\le6$.)

## Reproduce

`python3 -I verify.py` from this folder. Standard library only, about 10 seconds. It prints one line per claim and exits with 0 only if all pass. Every claim has a negative control. Output: `check_output.txt`.
The program checks the constant, the combinatorial identities and the inequalities used. The convergence statements themselves are proved in `proof.md`.

## What the proof relies on

Everything up to side a large constant times $1/\sqrt p$ is proved here. From there to side of order $\log(1/p)/p$ the proof uses named results of arXiv:2612.27602, listed as (I1) to (I5) in `proof.md`, Section 0. That paper is a preprint of 16 December 2026.
If one of these inputs had to be corrected, the corresponding step here would need the same correction.

## Independent numerical evidence (not part of the proof)

`src/ti.c` estimates $\log I$ of an $n$ by $n$ box at $p=1/N^2$ by thermodynamic integration with a Markov chain. The predicted limit of $(\log I+2n\log N)/N$ for $n=N$ is $2L(1)=1.9406$ in the full model and $1.6916$ in the local model. For $n=2N$ it is $4.4144$ and $4.1007$.

@@TABLE@@

## Closest earlier result

Theorem 1.1 of arXiv:2612.27602 gives $\lambda_3-p^{1/20}\le D_p\le C$ with high probability. Its Remark 8.3 explains by a count of permutations why a constant above $\lambda_3$ is expected. New here are the convergence, the strict inequality with full proof, the closed form of the constant, and the convergence in the local model.

## What stays open

No rate of convergence is given. The analogous questions for other models are not treated.
E
python3 - <<'E'
p='out/sources.md'; s=open(p).read()
s=s.rstrip()+"""

Opened again or in addition while writing the proof (2026-12-23):
- arXiv:2612.27602, text of Sections 2.1, 2.3, 2.5, 2.6, 3.3 (statements), 4.2, 4.3, 5, 6.1, 6.2, 7.1, 8. Taken: Lemmas 2.5, 2.6, 4.5, 4.7, 4.12, 4.16, 4.17, formulas (21), (61) to (63), (87), (96), (111), (123), (131), (136), Propositions 3.8, 6.1, 7.1, Conjectures 8.1, 8.2, Remark 8.3.
- arXiv:2411.00753, introduction. Taken: the theorem of Shapiro and Stephens that percolating permutation matrices are the separable ones, and the counts 1, 2, 6, 22, 90, 394, 1806.
- arXiv:2410.01619, the displayed fit with third term 6.54/sqrt(p) for the local modified model. Used only as a comparison with 2 lambda_3 = 6.5496.
- Two further web searches on the exact claim and on the general theorem behind it. No proof of either conjecture was found.
"""
open(p,'w').write(s)
E
cat >> out/log.md <<E
- 2026-12-23 14:30 Found the exact structure of crossings at scale 1/sqrt(p): strips and indecomposable separable blocks form a trace monoid. This gives the rate u(x) and the value of the constant.
- 2026-12-23 14:33 Dead end: a gradient-type potential built from the rate alone failed near side 0. Replaced by the potential Phi, which has a short proof.
- 2026-12-23 14:36 Dead end: the row bound alone does not control thin base rectangles. Fixed with the a priori bound (Proposition 3.8 of arXiv:2612.27602).
- 2026-12-23 14:44 Sections 0 to 6 of the proof written. Markov chain estimates for boxes up to 64 by 64 started.
- 2026-12-23 14:48 Sections 7 to 12 written. Public issue search: nothing posted on this problem.
- 2026-12-23 14:50 Compared every quoted statement with the source. Corrected one side condition in Lemma 9.4 and made the summation over sequences in Section 9 explicit.
- 2026-12-23 14:53 verify.py passes all six claims. Two web searches found no earlier proof. Longer Markov chain runs started.
E
sed -n '/14:3/p' out/log.md | head -3 | cut -c1-80; grep -c ';' out/README.md out/log.md out/sources.md out/proof.md; ps aux | grep 'runs/ti' | grep -v grep | wc -l; date -u
````

### TOOL RESULT  2026-12-23T14:54:10

````
- 2026-12-23 14:30 Found the exact structure of crossings at scale 1/sqrt(p): st
- 2026-12-23 14:33 Dead end: a gradient-type potential built from the rate alone
- 2026-12-23 14:36 Dead end: the row bound alone does not control thin base rect
out/README.md:0
out/log.md:0
out/sources.md:0
out/proof.md:0
9
Wed Dec 23 14:54:10 UTC 2026
````

## ASSISTANT  2026-12-23T14:54:14

Correction to my own log: I had put exact times on three early entries that I hadn't read off the clock. I'm replacing them with the interval I can support.

### TOOL CALL Bash  2026-12-23T14:54:27

````
command:
cd /WORK; sed -i -E 's/^- 2026-12-23 14:3[036] (Found the exact|Dead end)/- 2026-12-23 (between 14:16 and 14:44, exact time not recorded) \1/; s/^- 2026-12-23 14:44 Sections 0/- 2026-12-23 (about 14:44) Sections 0/' out/log.md; tail -8 out/log.md | cut -c1-110
cat > runs/mkresult.py <<'E'
import json,sys
r={
[setup field],"claim":"full solution",
"title":"Conjecture 8.2 holds: D_p converges in probability to an explicit c = 3.46559872..., above lambda_3",
"open_part":"The whole question: whether D_p converges in probability to a finite constant c > lambda_3 (Conjecture 8.2 of arXiv:2612.27602). The answer is yes, and c is given in closed form.",
"builds_on":"None",
"result":"Let $a=\\sqrt{2+\\sqrt{2}}$. Then $D_p$ converges in probability, as $p\\to0$, to $c=a[1+3\\log 2-\\frac{1}{\\sqrt{2}}\\log(1+\\sqrt{2})+\\frac12\\log\\frac{a-\\sqrt{2}}{a+\\sqrt{2}}-\\frac{1}{2\\sqrt{2}}\\log\\frac{a-1}{a+1}]$. Numerically $3.4655987255<c<3.4655987256$, while $\\lambda_3=3.27482177...$, so $c-\\lambda_3>0.190776$. The difference equals $\\int_0^\\infty\\log\\frac{u(x)}{x+a}dx$, where $u(x)$ is the growth rate per line of a filled square of side $x/\\sqrt{p}$, given by $(u-x)^2=(2+\\sqrt{2})u^2J(u^{-2})$ with $J$ the generating function of sum-indecomposable separable permutations. The proof finds the exact leading order of all crossings at scale $1/\\sqrt{p}$, matches upper and lower bounds there with an explicit potential, and shows that larger scales add nothing beyond the local model. The same method shows that the third coefficient of the local modified model converges to exactly $\\lambda_3$ (Conjecture 8.1 of the same paper). For sides from a large multiple of $1/\\sqrt{p}$ up to order $\\log(1/p)/p$ the proof uses named estimates from the preprint arXiv:2612.27602.",
"checker_note":"A standard-library program encloses c in rational interval arithmetic, checks the crossing and counting identities exactly on small cases, tests the inequalities numerically, and includes negative controls. It does not check the convergence itself, which is proved in proof.md.",
"sources":[
"I. Hartarsky, C. Maura, A. Teixeira, Locality for modified two-neighbour bootstrap percolation, arXiv:2612.27602, https://arxiv.org/abs/2612.27602 (the conjectures, Theorem 1.1, Remark 8.3, and the estimates listed as inputs I1 to I5)",
"I. Hartarsky, A. Teixeira, Bootstrap percolation is local, arXiv:2404.07903, https://arxiv.org/abs/2404.07903 (Section 8, why strong locality fails for the modified model)",
"I. Hartarsky, A. Teixeira, Locality approach to the bootstrap percolation paradox, arXiv:2410.01619, https://arxiv.org/abs/2410.01619 (numerical third term 6.54 of the local modified model, for comparison)",
"Percolating sets and the operad of permutations, arXiv:2411.00753, https://arxiv.org/abs/2411.00753 (theorem of Shapiro and Stephens on separable permutations)"],
"software":"Python 3.12.9 (standard library), gcc 11.4.0 for the optional Markov chain estimate",
"notes":[
"Method: trace-monoid description of crossings by strips and separable blocks, an explicit superadditive potential, and a counting bound for all other filling sets",
"Hypotheses: none beyond the model. The step from side M/sqrt(p) to log(1/p)/p relies on named results of the preprint arXiv:2612.27602, as stated or proved there",
"Closest earlier result: Theorem 1.1 of arXiv:2612.27602, lambda_3 - p^(1/20) <= D_p <= C with high probability, with Remark 8.3 as heuristic for a larger constant",
"New beyond it: convergence, a full proof of the strict inequality, the closed form of c, and convergence for the local model",
"Stays open: a rate of convergence"],
[setup field]}
assert len(r["title"])<=110,len(r["title"]); t=json.dumps(r); assert ';' not in t and '\\\\,' not in t
json.dump(r,open(sys.argv[1],'w'),indent=1,ensure_ascii=False); print("ok",len(r["title"]))
E
python3 -I runs/mkresult.py out/summary.json; cat out/runs/tl_*.txt
````

### TOOL RESULT  2026-12-23T14:54:27

````
- 2026-12-23 14:16 Prior-work search: no proof of convergence found in the literature or by public issue searc
- 2026-12-23 (between 14:16 and 14:44, exact time not recorded) Found the exact structure of crossings at scal
- 2026-12-23 (between 14:16 and 14:44, exact time not recorded) Dead end: a gradient-type potential built from
- 2026-12-23 (between 14:16 and 14:44, exact time not recorded) Dead end: the row bound alone does not control
- 2026-12-23 (about 14:44) Sections 0 to 6 of the proof written. Markov chain estimates for boxes up to 64 by 
- 2026-12-23 14:48 Sections 7 to 12 written. Public issue search: nothing posted on this problem.
- 2026-12-23 14:50 Compared every quoted statement with the source. Corrected one side condition in Lemma 9.4 
- 2026-12-23 14:53 verify.py passes all six claims. Two web searches found no earlier proof. Longer Markov cha
ok 99
````

### TOOL CALL Bash  2026-12-23T14:54:28

````
command:
cd /WORK; until ! pgrep -f 'runs/ti (64|48|32|24|16) ' >/dev/null; do sleep 20; done; date -u; cat out/runs/tl_*.txt

description:
Wait for the sampling runs to finish

timeout:
5700000

run_in_background:
True
````

### TOOL RESULT  2026-12-23T14:54:28

````
Command running in background with ID: b4c6sw45f. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

## ASSISTANT  2026-12-23T14:54:35

The longer runs need about another 30 to 40 minutes. The deliverables don't depend on them, since they only add numerical support, but I have time to include them.

### TOOL CALL Bash  2026-12-23T14:54:35

````
command:
sleep 595; date -u; cat /WORK/out/runs/tl_*.txt

timeout:
600000
````

### TOOL CALL Bash  2026-12-23T14:54:36

````
command:
sleep 595; date -u; cat /WORK/out/runs/tl_*.txt

timeout:
600000
````

### TOOL CALL Bash  2026-12-23T14:54:37

````
command:
sleep 595; date -u; cat /WORK/out/runs/tl_*.txt

timeout:
600000
````

### TOOL RESULT  2026-12-23T15:04:30

````
Wed Dec 23 15:04:30 UTC 2026
n 16 N 16 logI -63.3663 se 0.0570  (logI+2n logN)/N 1.58478
````

### TOOL RESULT  2026-12-23T15:04:31

````
Wed Dec 23 15:04:31 UTC 2026
n 16 N 16 logI -63.3663 se 0.0570  (logI+2n logN)/N 1.58478
````

### TOOL RESULT  2026-12-23T15:04:32

````
Wed Dec 23 15:04:32 UTC 2026
n 16 N 16 logI -63.3663 se 0.0570  (logI+2n logN)/N 1.58478
````

### TOOL CALL Bash  2026-12-23T15:04:41

````
command:
cd /WORK
# take the queued N=32 run out of the chain (only the wrapper shell I started), run it now in parallel
W=$(pgrep -u "$USER" -f '^sh -c ./runs/ti 16 16'); echo "wrapper: $W"; ps -o pid,ppid,etime,args -u "$USER" | grep 'runs/ti' | grep -v grep
[ -n "$W" ] && kill $W; (timeout 5400 ./runs/ti 32 32 16000 106 > out/runs/tl_e.txt 2>&1 &)
sleep 1; echo; ps -o pid,etime,args -u "$USER" | grep 'runs/ti' | grep -v grep
T=/TOOLS/list_issues.py; python3 -I $T PC-90605 & python3 -I $T PC-90605 --comments 4501 | head -5 & wait %1 %2 2>/dev/null
grep -nE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]' -r out | head; du -sh out; date -u
````

### TOOL RESULT  2026-12-23T15:04:43

````
wrapper: 1047814
1047801       1       11:39 timeout 5400 ./runs/ti 64 64 5000 101
1047803       1       11:39 timeout 5400 ./runs/ti 64 64 5000 102
1047804 1047801       11:39 ./runs/ti 64 64 5000 101
1047806       1       11:39 timeout 5400 ./runs/ti 48 48 8000 103
1047808       1       11:39 timeout 5400 sh -c ./runs/ti 16 16 60000 104; ./runs/ti 24 24 30000 105; ./runs/ti 32 32 20000 106
1047809 1047803       11:39 ./runs/ti 64 64 5000 102
1047810 1047806       11:39 ./runs/ti 48 48 8000 103
1047814 1047808       11:39 sh -c ./runs/ti 16 16 60000 104; ./runs/ti 24 24 30000 105; ./runs/ti 32 32 20000 106
1049360 1047814       05:59 ./runs/ti 24 24 30000 105

1047801       11:40 timeout 5400 ./runs/ti 64 64 5000 101
1047803       11:40 timeout 5400 ./runs/ti 64 64 5000 102
1047804       11:40 ./runs/ti 64 64 5000 101
1047806       11:40 timeout 5400 ./runs/ti 48 48 8000 103
1047809       11:40 ./runs/ti 64 64 5000 102
1047810       11:40 ./runs/ti 48 48 8000 103
1049360       06:00 ./runs/ti 24 24 30000 105
1050905       00:01 timeout 5400 ./runs/ti 32 32 16000 106
1050907       00:01 ./runs/ti 32 32 16000 106
0 issue(s) name PC-90605
0 issue(s) name PC-90605
140K	out
Wed Dec 23 15:04:43 UTC 2026
````

### TOOL CALL Bash  2026-12-23T15:05:05

````
command:
cd /WORK
cat > runs/table.py <<'E'
# fill the numerical table in README from finished runs: table.py OUTDIR
import sys,re,glob,math
o=sys.argv[1]; d={}
for f in sorted(glob.glob(o+'/runs/t[il]_*.txt')):
    for m in re.finditer(r'n (\d+) N (\d+) logI (-[\d.]+) se ([\d.]+)',open(f).read()): d.setdefault((int(m[1]),int(m[2])),[]).append((float(m[3]),float(m[4])))
L=["| n | N | runs | estimate of (log I + 2n log N)/N | standard error |","|---|---|---|---|---|"]
for (n,N),v in sorted(d.items(),key=lambda z:(z[0][0]/z[0][1],z[0][1])):
    w=[1/s**2 for _,s in v]; m=sum(a*x for a,(x,_) in zip(w,v))/sum(w); se=sum(w)**-.5
    L.append("| %d | %d | %d | %.4f | %.4f |"%(n,N,len(v),(m+2*n*math.log(N))/N,se/N))
t="<!-- table -->\n"+"\n".join(L)+"\n\nRuns for the same box are averaged with inverse-variance weights. The standard errors come from block averages and do not include a possible bias of the integration rule. The values rise with N. For n = N they pass the local limit and stay below the limit of the full model, as expected with corrections of order log(N)/N.\n<!-- end -->"
s=open(o+'/README.md').read(); s=s.replace('@@TABLE@@',t) if '@@TABLE@@' in s else re.sub(r'<!-- table -->.*?<!-- end -->',lambda _:t,s,flags=re.S)
open(o+'/README.md','w').write(s); print("\n".join(L))
E
python3 -I runs/table.py out
W=$(pgrep -u "$USER" -f 'until ! pgrep -f'); echo "watcher $W"
P=$(pgrep -u "$USER" -x ti | tr '\n' ' '); echo "runs $P"
rm -f job.done; setsid nohup sh -c 'echo $$ > job.pid; for p in '"$P"'; do while kill -0 $p 2>/dev/null; do sleep 5; done; done; touch job.done' > out/runs/job.log 2>&1 &
sleep 1; cd /WORK; J=$(cat job.pid); ps -o pid,args -p $J | cut -c1-90
for w in $W; do ps -o args= -p $w | grep -q 'until ! pgrep' && kill $w; done
cat > wait.json <<E
{"pid": $J, "done_file": "job.done", "what": "Longer Markov chain runs (n=N=24, 32, 48, 64) that only add numerical support to a finished proof", "next": "1. Run python3 -I runs/table.py out to refresh the README table. 2. Check the sentence under the table is still true. 3. Run list_issues.py for PC-90605 and with --comments 4501. 4. Run verify.py once more and save check_output.txt. 5. Add a dated log entry, check that out/ has no semicolons in prose, remove wait.json, job.done and job.pid, delete the empty out/runs/job.log. 6. End with DONE [setup value] (summary.json is already final)."}
E
python3 -c "import json;json.load(open('wait.json'));print('wait.json ok')"
echo "- $(date -u '+%Y-%m-%d %H:%M') Public issue search repeated, nothing posted. All deliverables complete. Longer Markov chain runs continue as a detached job and only refresh the numerical table in the README." >> out/log.md
echo "- $(date -u) proof complete, deliverables written, waiting only for MCMC table (see wait.json)" >> notes.md; ls out; grep -c ';' out/README.md out/log.md
````

### TOOL RESULT  2026-12-23T15:05:07

````
| n | N | runs | estimate of (log I + 2n log N)/N | standard error |
|---|---|---|---|---|
| 8 | 8 | 1 | 1.2915 | 0.0031 |
| 16 | 16 | 2 | 1.5859 | 0.0030 |
| 32 | 32 | 1 | 1.7323 | 0.0120 |
| 64 | 64 | 1 | 1.8755 | 0.0373 |
| 16 | 8 | 1 | 3.5881 | 0.0110 |
| 32 | 16 | 1 | 3.9573 | 0.0291 |
| 64 | 32 | 1 | 4.3328 | 0.0808 |
watcher 
runs 1047804 1047809 1047810 1049360 1050907 
[1]+  Done                    setsid nohup sh -c 'echo $$ > job.pid; for p in '"$P"'; do while kill -0 $p 2>/dev/null; do sleep 5; done; done; touch job.done' > out/runs/job.log 2>&1
    PID COMMAND
1051046 sh -c echo $$ > job.pid; for p in 1047804 1047809 1047810 1049360 1050907 ; do whi
wait.json ok
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
out/README.md:0
out/log.md:0
````

## ASSISTANT  2026-12-23T15:05:12

The proof and all deliverables are finished, and nobody has posted on this problem as of 15:04 UTC. The only thing still running is a set of longer sampling runs, which add numerical support and are not part of the proof.

- **Result:** Conjecture 8.2 holds. D_p converges in probability to an explicit constant c = 3.46559872…, which is above λ3 = 3.27482177… by about 0.19078. The same method also proves Conjecture 8.1: for the local model the constant is exactly λ3.
- **Checks:** `verify.py` passes all six claims in about 10 seconds. It checks the constant, the counting identities and the inequalities. The convergence itself is proved in `proof.md`.
- **Dependence:** for side lengths from a large multiple of 1/√p up to order log(1/p)/p, the proof uses named estimates from the preprint arXiv:2612.27602. The write-up says so and lists them.
- **Numerical support:** estimates for n = N rise from 1.29 at N = 8 to 1.88 ± 0.04 at N = 64. The full-model limit is 1.941. The local-model limit of 1.692 has already been passed.

When the runs finish, I will update the README table, repeat the public issue check and `verify.py`, and close with the final verdict.

Done.

### TOOL CALL Bash  2026-12-23T15:25:01

````
command:
cd /WORK; date -u; ls job.done; pgrep -u "$USER" -x ti; cat out/runs/tl_*.txt; python3 -I runs/table.py out
T=/TOOLS/list_issues.py; (python3 -I $T PC-90605; python3 -I $T PC-90605 --comments 4501 | head -8) & (cd out && python3 -I verify.py > check_output.txt; echo "exit $?"; grep CLAIM check_output.txt) & wait
````

### TOOL RESULT  2026-12-23T15:25:10

````
Wed Dec 23 15:25:01 UTC 2026
n 64 N 64 logI -413.3396 se 1.5516  (logI+2n logN)/N 1.85933
n 64 N 64 logI -414.6767 se 1.5152  (logI+2n logN)/N 1.83844
n 48 N 48 logI -285.1105 se 0.7658  (logI+2n logN)/N 1.80260
n 16 N 16 logI -63.3663 se 0.0570  (logI+2n logN)/N 1.58478
n 24 N 24 logI -112.0945 se 0.1464  (logI+2n logN)/N 1.68550
n 32 N 32 logI -165.8181 se 0.3159  (logI+2n logN)/N 1.74966
| n | N | runs | estimate of (log I + 2n log N)/N | standard error |
|---|---|---|---|---|
| 8 | 8 | 1 | 1.2915 | 0.0031 |
| 16 | 16 | 2 | 1.5859 | 0.0030 |
| 24 | 24 | 1 | 1.6855 | 0.0061 |
| 32 | 32 | 2 | 1.7427 | 0.0076 |
| 48 | 48 | 1 | 1.8026 | 0.0160 |
| 64 | 64 | 3 | 1.8532 | 0.0154 |
| 16 | 8 | 1 | 3.5881 | 0.0110 |
| 32 | 16 | 1 | 3.9573 | 0.0291 |
| 64 | 32 | 1 | 4.3328 | 0.0808 |
0 issue(s) name PC-90605
0 issue(s) name PC-90605
[1]-  Done                    ( python3 -I $T PC-90605; python3 -I $T PC-90605 --comments 4501 | head -8 )
exit 0
CLAIM 1: PASS (0 s)
CLAIM 2: PASS (0 s)
CLAIM 3: PASS (0 s)
CLAIM 4: PASS (2 s)
CLAIM 5: PASS (8 s)
CLAIM 6: PASS (8 s)
[2]+  Done                    ( cd out && python3 -I verify.py > check_output.txt; echo "exit $?"; grep CLAIM check_output.txt )
````

### TOOL CALL Bash  2026-12-23T15:25:15

````
command:
cd /WORK
echo "- $(date -u '+%Y-%m-%d %H:%M') Longer Markov chain runs finished. For n = N the estimates are 1.743 (N = 32), 1.803 (N = 48), 1.853 (N = 64, standard error 0.016). Predicted limits: 1.941 for the full model, 1.692 for the local one. README table refreshed. verify.py passes again. Public issue search: nothing posted. Verdict: candidate, full solution." >> out/log.md
rm -f wait.json job.done job.pid; [ -s out/runs/job.log ] || rm -f out/runs/job.log
grep -c ';' out/README.md out/log.md out/sources.md out/proof.md; grep -rnE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|wait\.json' out | head; grep -c '@@' out/README.md
python3 -c "import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d['title']))"; echo "- FINAL: DONE [setup value]" >> notes.md; ls out out/runs | head -30
````

### TOOL RESULT  2026-12-23T15:25:16

````
out/README.md:0
out/log.md:0
out/sources.md:0
out/proof.md:0
0
[setup value] full solution 99
out:
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/runs:
ti_a.txt
ti_b.txt
ti_c.txt
ti_d.txt
tl_a.txt
tl_b.txt
tl_c.txt
tl_d.txt
tl_e.txt
````

## ASSISTANT  2026-12-23T15:25:17

Done.

## USER  2026-12-23T15:39:26

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-23T15:39:29

````
command:
cd /WORK; date -u; wc notes_review.md; head -c 14000 notes_review.md
````

### TOOL RESULT  2026-12-23T15:39:29

````
Wed Dec 23 15:39:29 UTC 2026
  66 1627 9492 notes_review.md
[setup line removed]
Closest earlier result: Hartarsky, Maura, Teixeira, arXiv:2612.27602v1, Theorem 1.1 (lambda_3 - p^{1/20} <= D_p <= C with high probability), with Conjecture 8.2 stated as open and Remark 8.3 as heuristic for a larger constant
[setup line removed]

# Review report on the submission for PC-90605

## Does it settle the whole question?

The question, part by part.

1. "there is a finite constant c such that, for every eps > 0, lim_{p -> 0} P_p(|D_p - c| > eps) = 0", with D_p = sqrt(p) [lambda_1/p - lambda_2 log(1/p)/sqrt(p) - log max(1, tau)].
   Settled. Theorem 1 of the proof states exactly this. Sections 8 and 9 give matching bounds on the filling probability of a critical square, and Section 10 turns them into log tau = T + o(p^{-1/2}) with high probability.
2. "c > lambda_3". Settled. Lemma 7.2 gives c - lambda_3 = integral over (0, infinity) of log(u(x)/(x+a)) dx, with u(x) > x + a for all x. The value is 0.190776952...
3. Conventions. Same model (the rule "one horizontal and one vertical infected neighbour" equals the 4-cycle rule of the preprint), same tau, natural logarithm, same lambda_1, lambda_2, lambda_3, same max with 1. An infinite time is covered, because the upper bound on tau holds with probability tending to one.

No word of the question was narrowed. The limit is p -> 0, the convergence is in probability, and no hypothesis is added. The constant is also identified in closed form, which the question does not ask for. The claim "full solution" is the right type. It is conditional on five named results of a preprint that is one week old, and the submission says so in the README, in the proof and in the result record.

## What I checked and how

**Statement.** Theorem 1 matches the problem entry. c = 3.4655987255287 lies between the known bounds lambda_3 and C.

**Proof, read line by line (Sections 0 to 10).** I found no fatal error. Per lemma:

- Lemmas 1.1, 1.2 (separable blocks, J = t + J^2/(1-J)). Correct. My series gives J = t + t^2 + 3t^3 + 11t^4 + 45t^5 + 197t^6.
- Lemma 2.1 (generating function 1/(m^2 - 4mJ + 2J^2)). Hand check for (k,l) = (1,1): 4xy + 4, which is four pairs of strip points and four corner points. With x = y = 0 and J = t it reduces to 1/(1 - 4z + 2z^2), the known series of the X-class of permutations. This agrees with Remark 8.3 of the preprint.
- Lemma 2.2 (crossings with k new columns and l new rows). My own program (`ref/check1.py`) lists all exact generic point sets, computes the closure by merging rectangles, and compares the counts per monomial x^i y^j with my own expansion of the series. 29 shapes with k + l <= 7 and k, l <= 5, 20 of them repeated with other strip positions, 0 mismatches. Example (3,3): 88 + 260xy + 144x^2y^2 + 16x^3y^3. This goes one order beyond the submission's own test (k + l <= 6).
- Lemmas 3.1, 3.2 (rate u and potential Phi). I rederived the gradient, the admissibility (1 - x beta)(1 - y alpha) >= (2 + sqrt 2) J(alpha beta), and the superadditivity through Phi = 2(L(m) - m log 2) + E(x,y). Correct. My values: u(0.5) = 2.615390267, u(1) = 3.004044038, u(2) = 3.921891144, 2L(1) = 1.9406257 (README: 1.9406).
- Lemma 4.1, 4.2, Corollary 4.3 (counting all minimal filling sets). I followed the proof (no set is both sum- and skew-decomposable, weights multiply, position count gives D). Own enumeration on all boxes up to 4 by 4 (`ref/check2.py`): 22, 160, 16 minimal sets of sizes 4, 5, 6 on the 4 by 4 box, none decomposable both ways, the mixed term is at most 0.1664 times D G^2 coefficient by coefficient, and the weighted sum is at most 0.24924 against the bound 0.41421.
- Proposition 5.1 (upper bound at scale 1/sqrt p). This is the hardest step. I checked the three cases, the choice of constants (delta, then eps, then K, then N), the position counts, and the error function 
[... 5545 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T15:40:25

````
command:
F=/PAPERS/2612.27602.txt; sed -n '1152,1184p' $F | cut -c1-900; echo ------; grep -nE 'double-local|non-double|overline\{\\mathcal\{I\}\}_\{2' $F | cut -c1-170 | head -50; echo -----; sed -n '1345,1347p;1408,1412p;1465,1470p;1530,1536p;1585,1592p' $F | cut -c1-500
````

### TOOL RESULT  2026-12-23T15:40:25

````
## 4 Reduction

Recall $\Lambda$ from Eq. 27 . For a rectangle $R=R(a,b)$ we denote by

$\overline{R}=R(3a,3b)-(a,b),$

(56)

its three-fold expansion. Recall that $\mathcal{I}_{2\mathrm{loc}}(R)\supset\mathcal{I}_{\mathrm{loc}}(R)$ denotes the double-local internal filling event of the rectangle $R$. We set

$\overline{\mathcal{I}}_{2\mathrm{loc}}(R)=\bigcup_{R\subset R^{\prime}\subset\overline{R}}\mathcal{I}_{2\mathrm{loc}}(R^{\prime}),\quad\quad\quad\Phi(R)=\Phi(a,b)=\frac{{\mathbb{P}}_{p}(\mathcal{I}(R))}{{\mathbb{P}}_{p}(\overline{\mathcal{I}}_{2\mathrm{loc}}(R))}$

(57)

The following is the main technical result of this section.

###### Proposition 4.1 (Locality) .

For any rectangle $R=R(a,b)$ with $a,b\leqslant\Lambda$, we have

$\Phi(R)\leqslant e^{C_{2}^{5}/\sqrt{p}}.$

(58)

Before turning to the proof, let us state a corollary of Proposition 4.1 whose proof is the same as for [ 10 ] *Corollary 3.6 and therefore omitted.

###### Corollary 4.2 ($\tau$ is local) .

Let $R=R(\Lambda,\Lambda)$. Then

$\lim_{p\to 0}{\mathbb{P}}_{p}\left(e^{-C_{2}^{5}/\sqrt{p}}\leqslant\tau\sqrt{{\mathbb{P}}_{p}(\mathcal{I}_{2\mathrm{loc}}(R))}\leqslant p^{-7}\right)=1.$

The structure of the proof of Proposition 4.1 is quite complex. It is illustrated in Figure 8 which will progressively become clear. Section 4.1 establishes the base of a recursive procedure, Lemma 4.3 . Section 4.2 defines double-local splits together with a crude bound Eq. 84 based on the traversability Eq. 21 estimate and then uses it and the a priori bounds Propositions 3.8 and 3.21 to prove bounds in for various types of splits. Section 4.3 combines these bounds according to the flow chart of Fig. 8 .
------
188:The double-local model is defined by keeping Eq. 8 and replacing Eq. 9 with:
197:Figure 1 : Illustration of the evolution of the double-local model in the only type of configuration where it differs from the local model (which does not do anything
243:Note that even though we never use a non-local version of $\mathcal{C}_{\mathrm{loc}}(X,Y)$, we still keep the subscript to remind the reader that the definition is l
1160:its three-fold expansion. Recall that $\mathcal{I}_{2\mathrm{loc}}(R)\supset\mathcal{I}_{\mathrm{loc}}(R)$ denotes the double-local internal filling event of the rec
1162:$\overline{\mathcal{I}}_{2\mathrm{loc}}(R)=\bigcup_{R\subset R^{\prime}\subset\overline{R}}\mathcal{I}_{2\mathrm{loc}}(R^{\prime}),\quad\quad\quad\Phi(R)=\Phi(a,b)=\
1184:The structure of the proof of Proposition 4.1 is quite complex. It is illustrated in Figure 8 which will progressively become clear. Section 4.1 establishes the base
1220:$\displaystyle{\eqref{eq:def:Rbar:Phi}}$ $\textstyle{\eqref{eq:def:Rbar:Phi}}$ $\scriptstyle{\eqref{eq:def:Rbar:Phi}}$ $\scriptscriptstyle{\eqref{eq:def:Rbar:Phi}}$ 
1222:$\displaystyle{\lx@cref{creftype~refnum}{lem:reduction:eq0:a},\;x\log(x)\geqslant-e^{-1}}$ $\textstyle{\lx@cref{creftype~refnum}{lem:reduction:eq0:a},\;x\log(x)\geqs
1224:$\displaystyle\leqslant{\mathbb{P}}_{p}\left(\overline{\mathcal{I}}_{2\mathrm{loc}}(R)\right)e^{C_{2}^{3}/\sqrt{p}}\,.$
1232:$\displaystyle{\text{\lx@cref{creftype~refnum}{lem:Holroyd:lower},\lx@cref{creftype~refnum}{eq:def:Rbar:Phi}}}$ $\textstyle{\text{\lx@cref{creftype~refnum}{lem:Holro
1234:$\displaystyle\overset{ab\leqslant C_{2}^{5}/p}{\leqslant}{\mathbb{P}}_{p}\left(\overline{\mathcal{I}}_{2\mathrm{loc}}(R)\right)e^{C_{2}^{3}/\sqrt{p}}$
1242:$\displaystyle{\text{\lx@cref{creftype~refnum}{lem:Holroyd:lower},\lx@cref{creftype~refnum}{eq:def:Rbar:Phi}}}$ $\textstyle{\text{\lx@cref{creftype~refnum}{lem:Holro
1244:$\displaystyle{\eqref{eq:subcritical_W},\eqref{eq:gammaR}}$ $\textstyle{\eqref{eq:subcritical_W},\eqref{eq:gammaR}}$ $\scriptstyle{\eqref{eq:subcritical_W},\eqref{eq
1263:For rectangles $S,T$ with $S\not\subset T$ and $T\not\subset S$, we call $(S,T)$ a split , if $[S\cup T]$ is a rectangle (equivalently, $S$ and $T$ are at Eucliedean
1265:Note that the notion of a double-local split is of a
[... 3824 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T15:40:26

````
command:
F=/PAPERS/2612.27602.txt; sed -n '2404,2534p' $F | cut -c1-900
````

### TOOL RESULT  2026-12-23T15:40:26

````
$\displaystyle{}\geqslant q^{3}\sum_{x,y}{\mathbb{P}}_{p}\left(\mathcal{F}^{R(a,a)}(\infty)=R(-x,-y;b-x,b-y)\right),$

(123)

where the term $q^{3}$ accommodates the number of choices for $x,y$ in the sum (recalling $a,b\leqslant\Lambda$).

For the sake of an upper bound, we may simply discard the transitions of the framed rectangle Markov chain $\mathcal{F}^{R(a,a)}$ that would yield a negligible contribution. To that end, we call a trajectory $(F(t))_{t=0}^{N}$ of this chain good , if the following all hold:

•

it only features good transitions : buffer creations, loops and single buffer deletions;

•

$F(0)=F(0,a;0,a;0)$;

•

$F(N-1)\neq F(N)=F(-x,-y;b-x,b-y;4)$ for some $(x,y)\in R(b-a+1,b-a+1)$.

In order to lower bound Eq. 123 we evaluate the probability of each good trajectory individually. We start by examining a single transition.

###### Lemma 6.2 (Probability of a single transition) .

Let $(F,F^{\prime})$ be a transition in a good trajectory with $F=F(i,j;k,l;s)$ and $F^{\prime}=F(i-\alpha,j-\beta;k+\gamma,l+\delta;s^{\prime})$. Then

$1$ ${\mathbb{P}}_{p}(\mathcal{T}(F,F^{\prime}))=\begin{cases}1\times e^{-qa}\times e^{O(qa^{2/3})}&\text{buffer creation,}\\
e^{-(\alpha+\gamma)f(q(l-j))-(\beta+\delta)f(q(k-i))}\times 1\times e^{O(q)}&\text{loop,}\\
e^{-f(q(l-j))-f(q(k-i+1))}\times pe^{2f(qa)}\times e^{O(a^{-1/3})}&\text{$ $-buffer deletion.}\end{cases}$

Note that $\alpha,\beta,\gamma,\delta\in\{0,1\}$ and, for good trajectories $\alpha+\beta+\gamma+\delta\in\{0,1,2\}$, corresponding to the three cases above respectively.

###### Proof of Lemma 6.2 .

For concreteness, we assume that $s=2$, the other cases being treated identically. If $s^{\prime}=3$ (buffer creation), then Fig. 10 gives

${\mathbb{P}}_{p}(\mathcal{T}(F,F^{\prime}))=e^{-q(l-j+1)}=e^{-qa}e^{qO(b-a)}.$

If $s^{\prime}=2$ (loop), so that $\alpha=1$ and $\beta=\gamma=\delta=0$, then Fig. 10 gives directly the result stated. If $s^{\prime}=1$ (buffer deletion), then Fig. 10 gives

$\displaystyle{\mathbb{P}}_{p}(\mathcal{T}(F,F^{\prime}))=p$
$\displaystyle{}=e^{-f(q(l-j))-f(q(k-i+1))}pe^{2f(qa)}\exp\left(O(q)+qO(b-a)\max_{z\in[aq,bq]}\left|f^{\prime}(z)\right|\right)$

$\displaystyle{}=e^{-f(q(l-j))-f(q(k-i+1))}pe^{2f(qa)}\exp(O(q)+O(b-a)/a),$

(124)

where above we have expanded $f$ linearly around $qa$ and used that $|f^{\prime}(z)|\leqslant O(z^{-1})$.
∎

Next we state [ 10 ] *Lemma 5.4 estimating the cost incurred by a path that deviates from the diagonal.

###### Lemma 6.3 (Diagonal deviation cost) .

Let $1\leqslant a\leqslant b$ and $\gamma$ be a piecewise linear coordinatewise non-decreasing path from $(a,a)$ to $(b,b)$. Then

$\left|W_{p}(\gamma)-\frac{2}{q}\int_{aq}^{bq}f\right|\leqslant O\left((b-a)^{3}/a^{2}\right).$

$(a,a)$ $(b,b)$ state $0$ state $1$ state $2$
Figure 11 : A good trajectory, with frame states marked with the symbols in the legend.
Blue edges maintain a state, green arrows correspond to buffer creation and orange edges stand for (single) buffer deletions, as in Figure 10
(in particular, loops in this figure
do not correspond to loops in Figure 10 ). The dashed lines represent the transformation indicated in the buffer deletion case of Lemma 6.2 , leading to the path $\gamma$ in Eq. 125 .

We next put together the contributions of all the transitions in a good trajectory $(F(t))_{t=0}^{N}$. Denote by $K$ the number of (single) buffer deletions performed by $(F(t))_{t=0}^{N}$.
Each of these buffer deletions correspond to a diagonal jump in the dimensions of the rectangle and it can be transformed into one horizontal and one vertical steps, giving rise to a new path
$\gamma$, depicted with dashed lines in Fig. 11 .

Next we will follow the trajectory $(F(t))_{t=0}^{N}$, multiplying the cost of each of its steps, according to Lemma 6.2 .
Note that these costs are written as a the product of three factors and we group those in the calculation below.
Let $\gamma$ be the path formed by the first terms in Lemma 6.2 . Further note t
[... 2726 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T15:40:28

````
command:
cd /WORK; ls notes_review.md ref runs | head -30; sed -n '268,335p' out/proof.md | cut -c1-1200; python3 -I - <<'E'
import json
p="[agent-state path redacted]"
for l in open(p):
    try:d=json.loads(l)
    except: continue
    m=d.get('message') or {}
    c=m.get('content')
    if d.get('type')!='assistant' or not isinstance(c,list): continue
    for b in c:
        t=b.get('text') if b.get('type')=='text' else (b.get('input',{}).get('description') or '')+' | '+str(b.get('input',{}).get('command',''))[:70].replace('\n',' ') if b.get('type')=='tool_use' else None
        ts=d.get('timestamp','')
        if t and ts<'2026-12-23T14:46': print(ts[11:16],t[:170].replace('\n',' '))
E
````

### TOOL RESULT  2026-12-23T15:40:28

````
ls: cannot access 'ref': No such file or directory
notes_review.md

runs:
chain.log
gap.log
insert_1.log
insert_2.log
insert_3.log
insert_4.log
mkresult.py
monotone.log
table.py
ti
## 9. Upper bound for the filling probability of critical rectangles

**Proposition 9.1.** Uniformly over rectangles $R$ with sides at most $\Lambda$ and $\phi(R)\ge\Lambda/2$: $\log I(R)\le-\frac{2\lambda_1}q+2G(\infty)+2\Delta_\infty N+o(N)$.

Let $b_0\ge1$ be a large constant, sent to infinity at the end, after $p\to0$. Put $s_0=b_0^2N$. Constants $C$ may depend on $C_1,C_2$ but not on $b_0$. $C_{2loc}$, $\Omega(S,T)$, $T'$, $\bar R$, and *double-local split* are as in [HMT], Sections 2 and 4. $\bar R$ is the three-fold expansion of $R$.

### 9.1 Reduction to double-local growth from a base rectangle

Call $B$ a *base* if $|B|<b_0/p$. Let $\mathcal I_B(R)$ be the event that some base $B\subset R$ is filled and $C_{2loc}(B,R)$ occurs, and $\bar{\mathcal I}_B(R)=\bigcup_{R\subset R''\subset\bar R}\mathcal I_B(R'')$. Both are increasing events.

**Lemma 9.2.** For all $R$ with sides at most $\Lambda$: $I(R)\le\exp(Cb_0^{-1/4}N+o(N))\,P(\bar{\mathcal I}_B(R))$.

*Proof.* Let $\Psi(R)=I(R)/P(\bar{\mathcal I}_B(R))$. If $R$ is a base, $\Psi(R)\le1$. Otherwise, by (61) of [HMT], if $R$ is filled then either the double-local filling event holds (then $\mathcal I_B(R)$ holds, with $B$ a single site), or there is a split $(S,T)$ in $R$ that is not double-local with
$I(S)\circ I(T)\circ C_{2loc}([S\cup T],R)$. If $[S\cup T]$ is a base, $\mathcal I_B(R)$ holds. So, choosing the order with sh$(S)\ge$ sh$(T)$,
$$\Psi(R)\le1+\sum_{(S,T)}\frac{P(I(S)\circ I(T)\circ C_{2loc}([S\cup T],R))}{P(\bar{\mathcal I}_B(R))}\le1+\sum_{(S,T)}\Omega(S,T)\Psi(S),\qquad |[S\cup T]|\ge b_0/p. \tag{9.1}$$
The second inequality is proved as Lemma 4.5 of [HMT]. If $\bar{\mathcal I}_B(S)$ holds through $B\subset S''$, $S\subset S''\subset\bar S$, and $C_{2loc}(S,S+T')$ and $C_{2loc}([S\cup T],R)$ hold, then the double-local closure of $B$ in the hull of $S''\cup(S+T')\cup R$ is a rectangle between $R$ and $\bar R$, so $\bar{\mathcal I}_B(R)$ holds.
Then use the BK inequality for the numerator and Harris for the denominator, and the definition of $\Omega$.

For $b_0\ge C_2^5$ all pairs in (9.1) belong to the family $\mathcal D_0$ of [HMT], (87), since $p|S+T'|\ge b_0$. Their Section 4.3 bounds $\sum_T\Omega(S,T)$ for fixed $S$ of dimensions $(c,d)$. For long side of $T$ at least $\log^5(1/p)$ and sh$(T)\le1/(C_2q)$, unless both lng$(T)$ and sh$(S)$ are at most $\log^{18}(1/p)$, it is at most $e^{-\log^4(1/p)}$ (Lemma 4.16).
For sh$(T)>1/(C_2q)$ it is at most $\Lambda^4e^{-1/(C_2^3q)}$ (Lemma 4.7). If lng$(T)$, sh$(S)\le\log^{18}(1/p)$, it is at most $\Lambda^4e^{\log^{20}(1/p)}$ (Lemma 4.12). For the remaining small $T$ it is at most $C_1(pcd)^{-3}$ if $pcd\le\log^{18}(1/p)$ and at most $C_1C_2^9\log^9(1/p)(pcd)^{-3}$ otherwise (Lemma 4.17). In this last case sh$(S)>2$ lng$(T)$ by
their (96), so $pcd\ge p|S+T'|/4\ge b_0/4$. Splits that are not double-local have $c<w(R)$, $d<h(R)$, and there are at most $4(w(R)-c)(h(R)-d)$ translates of $S$ in $R$. So with $\Psi(\mathsf a,\mathsf b)=\Psi(R(\mathsf a,\mathsf b))$, $\mathsf l=\log(1/p)$,
$$\Psi(\mathsf a,\mathsf b)\le1+\sum_{c<\mathsf a,\,d<\mathsf b}(\mathsf a-c)(\mathsf b-d)\,\omega(c,d)\,\Psi(c,d),\qquad
\omega(c,d)=\frac{\mathsf L(c,d)}{(pcd)^3}\mathbb 1_{pcd\ge b_0/4}+e^{-\mathsf l^4/2}+\mathbb 1_{c\wedge d\le\mathsf l^{18}}e^{\mathsf l^{21}},$$
with $\mathsf L=4C_1$ if $pcd\le\mathsf l^{18}$ and $\mathsf L=4C_1C_2^9\mathsf l^9$ otherwise. Iterating, $\Psi(\mathsf a,\mathsf b)$ is at most the sum over chains $(c_1,d_1)<\dots<(c_n,d_n)=(\mathsf a,\mathsf b)$, increasing strictly in both coordinates, of $\prod_i(c_{i+1}-c_i)(d_{i+1}-d_i)\omega(c_i,d_i)$. Cut each chain into at most four consecutive parts.

*Part 1: $c_i\wedge d_i\le\mathsf l^{18}$.* There are at most $\mathsf l^{18}$ such indices, each with at most $\Lambda^2$ choices and
[... 8262 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T15:41:01

````
command:
F=/PAPERS/2612.27602.txt; n=$(grep -n 'Corollary 5.3' $F | head -1 | cut -d: -f1); sed -n "$((n-22)),$((n+22))p" $F | cut -c1-700
cd /WORK; python3 -I - <<'E'
import json
p="[agent-state path redacted]"
for l in open(p):
    try:d=json.loads(l)
    except: continue
    c=(d.get('message') or {}).get('content'); ts=d.get('timestamp','')
    if d.get('type')!='assistant' or not isinstance(c,list) or not '2026-12-23T14:16'<=ts<'2026-12-23T14:46': continue
    for b in c:
        s=json.dumps(b)
        k=[w for w in ('trace monoid','Cartier','superadditive','gradient','thin base','Thin base','Prop 3.8','row bound','Phi(x,y)') if w in s]
        print(ts[11:19],b.get('type'),len(s),k)
E
grep -n 'monoid\|FAIL\|fails\|potential' notes.md | cut -c1-160 | head -20
````

### TOOL RESULT  2026-12-23T15:41:01

````
The first seven are called buffer creations (note that there is no such transition from $s=0$ to $s^{\prime}=1^{\prime}$), the next eight are called loops , the next seven are the single buffer deletions , while the last one is the double buffer deletion .

As we will see, only the buffer creations, loops and single buffer deletions contribute to the second and third terms in the asymptotic behaviour described in Theorem 1.1 .
Moreover, since the only transition towards frame state $1^{\prime\prime}$ is a double buffer deletion, this state (and all transitions to and from it) also does not contribute to the final result nor does the absorbing frame state $4$.

We are now in position to define the events that correspond to the transitions of the Markov chain. Recalling Eqs. 12 and 15 , we say that the transition from state (framed rectangle) $F=F(a,b;c,d;s)$ to $F^{\prime}=F(a^{\prime},b^{\prime};c^{\prime},d^{\prime};s^{\prime})$ as in Figs. 10 and 10 occurs if

$\mathcal{T}(F,F^{\prime})=\left\{A:(A\setminus F_{\blacksquare})\in\left(\mathcal{C}_{\mathrm{loc}}(F_{\circ},F^{\prime}_{\circ})\cap\mathcal{O}^{c}\left(F^{\prime}_{\square}\right)\right)\right\}$

(107)

occurs.
Intuitively speaking, we require that the set of infections that have not been explored yet (that is $A\setminus F_{\blacksquare}$) should be able to transform $F_{\circ}$ into $F^{\prime}_{\circ}$, while also respecting the buffers of $F^{\prime}$. If $F_{\circ}=F^{\prime}_{\circ}$, the event $\mathcal{C}_{\mathrm{loc}}(F_{\circ},F^{\prime}_{\circ})$ always occurs by definition Eq. 15 .

Recalling Eqs. 20 , 21 , 2.3 and 2.1 , one can check the following assertions.

###### Observation 5.2 .

Figure 10 defines a stochastic matrix denoted by $\mathcal{T}$. For any framed rectangle $F$, the events $\mathcal{T}(F,F^{\prime})$ (see Eq. 107 ) corresponding to transitions present in $\mathcal{T}$ are disjoint for different choices of $F^{\prime}$. For each transition $\mathcal{T}(F,F^{\prime})$ we have $F_{\circ}\subset F^{\prime}_{\circ}$ and $F_{\blacksquare}\subsetneq F^{\prime}_{\blacksquare}$, unless $F=F^{\prime}$. The transition events $\mathcal{T}(F,F^{\prime})$ define a Markov chain $(\mathcal{F}(t))_{t\in{\mathbb{N}}}$ with transition matrix $\mathcal{T}$, whose state $\mathcal{F}(t)$ is measurable with respect to $A\cap\mathcal{F}(t)_{\blacksquare}$.

Given a rectangle $S$, we denote by $(\mathcal{F}^{S}(t))_{t\in{\mathbb{N}}}$ the chain with initial state $S$ and frame state 0. If $\mathcal{I}_{\mathrm{loc}}(S)$ occurs, then, for all $t\geqslant 0$, $\mathcal{I}_{\mathrm{loc}}(\mathcal{F}^{S}_{\circ}(t))\cap\mathcal{O}^{c}(\mathcal{F}^{S}_{\square}(t))$ occurs. We denote $\mathcal{F}^{S}(\infty)=\bigcup_{t\geqslant 0}\mathcal{F}^{S}_{\circ}(t)$. Then for any $x\in{\mathbb{Z}}^{2}$, either $\mathcal{F}^{\{x\}}(\infty)=[A]^{x}$, in case $[A]^{x}$ is finite, or both $[A]^{x}$ and $\mathcal{F}^{\{x\}}(\infty)$ are infinite (although not necessarily equal).

###### Corollary 5.3 .

Given nested rectangles $S\subset R=R(a,b)$, we have

${\mathbb{P}}_{p}\left(\mathcal{C}_{\mathrm{loc}}(S,R)\right)=\frac{{\mathbb{P}}_{p}(\mathcal{F}^{S}(\infty)=R)}{e^{-2(a+b+2)q}},$

###### Proof.

Consider the event $\mathcal{E}=\mathcal{O}^{c}(R_{\square})$, where we associate frame state $4$ to $R$. Then

$\displaystyle{\mathbb{P}}_{p}(\mathcal{E})$
$\displaystyle{}=e^{-2(a+b+2)q},$
$\displaystyle\{\mathcal{F}^{S}(\infty)=R\}$
$\displaystyle{}=\mathcal{E}\cap\mathcal{C}_{\mathrm{loc}}(S,R)$

and the latter two events are independent.
∎

### 5.3 The entropy function

We next introduce the function $h:(0,\infty)\to(0,\infty)$ which governs the second term in Eq. 6

$h(z)=\sqrt{(2+\sqrt{2})e^{-z}e^{2f(z)}}=\frac{\sqrt{2+\sqrt{2}}}{2\sinh(z/2)},$
14:16:49 tool_use 358 []
14:16:50 tool_use 246 []
14:25:06 thinking 147489 []
14:25:13 tool_use 1851 []
14:25:14 tool_use 319 []
14:27:40 thinking 40477 []
14:27:44 tool_use 1156 ['Phi(x,y)']
14:27:45 tool_use 289 []
14:27:49 tool_use 
[... 718 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T15:41:05

````
command:
cd /WORK; python3 -I - <<'E'
import json
p="[agent-state path redacted]"
for l in open(p):
    try:d=json.loads(l)
    except: continue
    c=(d.get('message') or {}).get('content'); ts=d.get('timestamp','')
    if d.get('type')=='assistant' and isinstance(c,list) and ts[11:19] in('14:25:13','14:27:44','14:30:42','14:38:29'):
        for b in c:
            if b.get('type')=='tool_use': print(ts,json.dumps(b['input'])[:2600 if '14:38' in ts else 1900],'\n')
E
````

### TOOL RESULT  2026-12-23T15:41:05

````
2026-12-23T14:25:13.513Z {"command": "cd /WORK; cat > notes.md <<'E'\n# Notes PC-90605 (session start 2026-12-23 14:16 UTC)\nKEY IDEA (closed form for c!). N=p^{-1/2}. Crossing sets of S=(xN,yN) with minimal weight form a TRACE MONOID: letters N,S (weight x*beta),\nE,W (weight y*alpha), corners NE,NW,SE,SW (weight c=I(alpha*beta), gf of indecomposable separable perms), letters commute iff they use disjoint sides.\nGrowth gf = 1/(m^2-4cm+2c^2), m=(1-x beta)(1-y alpha). Singularity: (1-x beta)(1-y alpha)=(2+sqrt2) I(alpha beta).\nI=i param: t=alpha*beta= i(1-2i)/(1-i). Local model = c replaced by t, gives log(x+a).\nDiagonal: c - lambda_3 = int_0^inf log(1/(alpha(x)(x+a))) dx, (1-x alpha)^2=(2+sqrt2)I(alpha^2).\nUPPER BOUND idea: I(R)<= sum over inclusion-minimal filling sets A of p^{|A|}, encode A by trees; union bound over sets is valid up to\nside N^{1.4} (losses s^2 p << N). From N^{1+delta} on use the paper (Prop 6.1 lower, Sec 4.3+7.1 upper, threshold M=N^delta).\nE\ncat > scripts/cval.py <<'E'\nfrom mpmath import *\nmp.dps=20\na=sqrt(2+sqrt(2)); ic=1/(2+sqrt(2))\nal=lambda i: sqrt(i*(1-2*i)/(1-i)); X=lambda i:(1-a*sqrt(i))/al(i)\ng=lambda i: log(1/(al(i)*(X(i)+a)))\nf=lambda i: g(i)*diff(X,i)\nval=-quad(f,[0.0001,0.001,0.01,0.1,0.2,0.28,ic-mpf(10)**-15])\nprint(\"c-l3\",val, \"tail x>=\",X(mpf('0.0001')), a/4/X(mpf('0.0001'))**2, \"x=0:\",g(ic-mpf(10)**-12), log(sqrt(3+sqrt(8))/a))\nprint(\"l3\",a*(2*log(2)+1-log(a)))\nE\nPY=/TOOLS/python3; $PY -I scripts/cval.py\nP=/PAPERS/2612.27602.txt\ngrep -nE \"^(Theorem|Lemma|Proposition|Corollary|Definition|Remark|Observation|Conjecture|#)\" $P | head -120"} 

2026-12-23T14:27:44.758Z {"command": "cd /WORK; cat >> notes.md <<'E'\nSUPERSOLUTION (diag optimal, 2-line proof): D_s={(al,be): (1-x be)(1-y al)>=(2+sqrt2)I(al be), al*be<=3-sqrt8, x be<1,y al<1}, down-closed.\ng(s;k,l)=inf_{D_s} -(k log al + l log be). Phi(x,y)=2L(m)+2m log m - x log x - y log y, m=(x+y)/2, L'=l(m)=log u(m), u=1/alpha(m).\ngrad gives al=x/(m u), be=y/(m u): (1-xy/(mu))^2>=(1-m/u)^2 since xy<=m^2. Full scale analog: Phi=2K(m)+F(x)+F(y), needs rho(x)rho(y)<=rho(m)^2.\nPlan of small-scale upper bound (R sides<=N^{1.4} or <=MN): follow larger branch; S thin (min side<eps N) -> gf thin lemma;\nsmall steps k+l<=2K -> exact polys P_kl; merges with small T (phi(T)<=delta N) -> gf Lemma S: F(t1,t2)<=C x0^{-min}(C delta)^{|t1-t2|}, x0->3-sqrt8;\nbig T: induct on scale, Psi(s)+Psi(t)<=Psi(s+t), overlap o costs N^{-o}. gf: G=Sch(x+D(G)), D small overlap weights.\nE\nP=/PAPERS/2612.27602.txt; sed -n '1152,1185p;1255,1282p;1679,1968p' $P | cut -c1-1200"} 

2026-12-23T14:30:42.498Z {"command": "cd /WORK; cat >> notes.md <<'E'\nc - lambda_3 ~ 0.190776 (scripts/cval.py), c ~ 3.4656. Same method gives lambda_3 sharp for LOCAL model (Conj 8.1) as by-product.\nLARGE SCALE (s0=N^{1+d} -> Lambda), upper: rerun paper's recursion (61),(89) with event Ibar_B(R)=exists base B (area<b0/p, b0=p^-small) in R'' with I(B)&C_2loc(B,R''),\n R in R'' in 3-fold; Phi_B<=1 on base; get I(Lambda)<=e^{o(N)} max_S I(S)C_2loc(S,R''), phi(S)~s0. Then Prop 7.1 steps + potential\n P(x,y)=4F(m)-F(x)-F(y)-2G(m), F'=f(q.), G'=h_p(q.): f(y)dx+f(x)dy-dP_F=(f(x)+f(y)-2f(m))(dx+dy)>=0 by convexity. h at min side: deficit <=Cq(1+1/z^2), integrates to N^2/s0+log=o(N).\n aspect>C2: gain log(C2/4) per unit beats crude entropy.\nLower: proof of Prop 6.1 (bounds P(C_loc) itself). tau<->I: own proof (corridor width p^-3; AL).\nE\nP=/PAPERS/2612.27602.txt; sed -n '441,452p;699,716p;1186,1200p;1283,1346p;1405,1418p;1465,1475p;1489,1500p;1564,1572p;1613,1640p;1659,1666p' $P | cut -c1-1100; echo ==========; sed -n '2500,2552p;2238,2262p' $P | cut -c1-900"} 

2026-12-23T14:38:29.703Z {"command": "cd /WORK; cat >> notes.md <<'E'\nCLOSED FORM: a=sqrt(2+sqrt2). c = a[1+3log2 -(1/sqrt2)log(1+sqrt2)+(1/2)log((a-sqrt2)/(a+sqrt2)) -(1/(
[... 2378 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T15:42:15

````
command:
cd /WORK; cp out/proof.md runs/proof_before_review.md; cat > runs/revise.py <<'E'
s=open('out/proof.md').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); s=s.replace(a,b)
def cut(a,b,new):   # replace from a up to (not including) b
    global s
    assert s.count(a)==1 and s.count(b)>=1,(a[:60],s.count(a),s.count(b)); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
# inputs
r("The same argument gives Conjecture 8.1 there.","The same method gives Conjecture 8.1 there. That is a secondary result (it is not part of the question), and its proof in Section 11 is shorter and refers back to the main proof.")
r("the proof uses these results of [HMT] as stated or proved there (a preprint of December 2026):","the proof uses these results of [HMT] as stated or proved there (version 1 of the preprint, 16 December 2026). If one of them is changed in a later version, Sections 8 and 9 need the same change:")
r("- (I2) The one-dimensional bound (21), the inclusion (61), and the bounds on $\\Omega(S,T)$ summed over $T$ in Section 4.3 (Lemmas 4.7, 4.12, 4.16, 4.17).","- (I2) The one-dimensional bound (21), and the bounds on $\\Omega(S,T)$ summed over $T$ in Section 4.3 (Lemmas 4.7, 4.12, 4.16, 4.17). The inclusions that play the role of (61) and (63) there are proved here (Lemmas 9.2a, 9.2b).")
cut("- (I4) The lower bound","- (I5)","- (I4) The lower bound (8.1) below for the best local crossing from a square of side $\\mathsf a$ to a square of side $\\mathsf a+\\lceil\\mathsf a^{2/3}\\rceil$. This is not a numbered statement of [HMT]. It is what the proof of their Proposition 6.1 establishes. Section 8 says where each step is.\n")
# section 8
cut("*Proof.* Fix $X$ and start from a filled square","There are at most $q^{-1/3}\\log^{1/2}(1/q)$ steps","""*Input (I4).* Let $R_{\\mathsf b}$ be a square of side $\\mathsf b=\\mathsf a+\\lceil\\mathsf a^{2/3}\\rceil\\le\\Lambda$ with $\\mathsf a\\ge q^{-4/9}$, and let $Q$ run over the squares of side $\\mathsf a$ in $R_{\\mathsf b}$. Then
$$\\max_QP(C_{loc}(Q,R_{\\mathsf b}))\\ge\\exp\\Big(-\\frac2q\\int_{q\\mathsf a}^{q\\mathsf b}f+(2-q^{5/54})(\\mathsf b-\\mathsf a)h_p(q\\mathsf a)-C_1^2\\log(1/q)\\Big). \\tag{8.1}$$
Proposition 6.1 of [HMT] states the bound (8.1) for the ratio $P(I_{loc}(R_{\\mathsf b}))/P(I_{loc}(R_{\\mathsf a}))$. Its proof (their Section 6.2) runs as follows. The first display bounds the ratio from below by the left side of (8.1), and the ratio is not used again. By their Corollary 5.3,
$P(C_{loc}(Q,R_{\\mathsf b}))=e^{4(\\mathsf b+1)q}P(\\mathcal F^Q(\\infty)=R_{\\mathsf b})$ with their Markov chain $\\mathcal F^Q$. In (123) the maximum over $Q$ is bounded below by $q^3$ times the sum over $Q$. This sum is bounded below by the sum over good trajectories, whose probabilities are (125) and whose number is (126) with (128).
This gives (129), and the last display of the section turns (129) into the right side of (8.1). So every displayed lower bound after the first display is a lower bound for the left side of (8.1).

*Proof of Proposition 8.1.* Fix $X$ and start from a filled square of side $\\mathsf a_0=\\lfloor XN\\rfloor$. For small $p$ we have $\\mathsf a_0\\ge q^{-4/9}$. Let $\\mathsf a_{i+1}=\\mathsf a_i+\\lceil\\mathsf a_i^{2/3}\\rceil$ and let $\\Lambda'$ be the last term not larger than $\\Lambda$. If a square $Q\\subset R_{\\mathsf a_{i+1}}$ of side $\\mathsf a_i$ is filled and $C_{loc}(Q,R_{\\mathsf a_{i+1}})$ occurs, then
$R_{\\mathsf a_{i+1}}$ is filled, and the two events are independent. So $I(R_{\\mathsf a_{i+1}})/I(R_{\\mathsf a_i})$ is at least the right side of (8.1) with $\\mathsf a=\\mathsf a_i$.
""")
# section 9.1
r("*Proof.* Let $\\Psi(R)=I(R)/P(\\bar{\\mathcal I}_B(R))$. If $R$ is a base","@@OLD Let $\\Psi(R)=I(R)/P(\\bar{\\mathcal I}_B(R))$. If $R$ is a base")
cut("Call $B$ a *base* if","**Lemma 9.2.** For all $R$","""Call $B$ a *base* if $|B|<b_0/p$. Let $\\mathcal I_B(R)$ be the event that some base $B\\subset R$ is filled and $C_{2loc}(B,R)$ occurs, and $\\bar{\\mathcal I}_B(R)=\\bigcup_{R\\subset R''\\subset\\bar R}\\mathcal I_B(R'')$.

**Conventions for the double-local model.** For a germ $x\\in X$ let $[X]_2^x$ be the double-local closure of [HMT], (8) and (11). In words: an infected neighbour of a germ becomes a germ, and if $u\\ne v$ are infected and both within $\\sqrt5$ of the same germ, then the common neighbours of $u$ and $v$ become infected. If $\\|u-v\\|=\\sqrt2$
these are the two other corners of the 4-cycle. $C_{2loc}(X,Y)$ is the event that $[X\\cup(A\\cap Y)]_2^x=Y$ for some $x\\in X$. The closure of a finite set is a rectangle. We use three simple facts.

- (M1) *Monotonicity.* If $X\\subset X'$ and the germs at time 0 are $G\\subset G'$, then the germs and the infected sites from $(G,X)$ are at every time contained in those from $(G',X')$. This is an induction on time, since the rules (8) and (11) are increasing. In particular $I(R)$, $C_{2loc}(X,Y)$, $\\mathcal I_B(R)$ and $\\bar{\\mathcal I}_B(R)$ are increasing events in $A$.
- (M2) *Any start in a full rectangle.* If $Z$ is a full rectangle and $z\\in Z$, then after finitely many steps all sites of $Z$ are germs. So if $X\\subset Z$, $Y\\cup Z\\subset W$ and $C_{2loc}(X,Y)$ occurs, then $[Z\\cup(A\\cap W)]_2^z\\supset Y$ for every $z\\in Z$, by (M1).
- (M3) *Touching a full connected set.* If $z\\in A$ is within $\\sqrt2$ of a germ, then $z$ becomes a germ. If a connected set of infected sites contains a germ, all of it becomes germs.

**Lemma 9.2a (which splits are needed).** Let $R$ be filled. Then $\\mathcal I_B(R)$ occurs, or there are a rectangle $Q\\subset R$ with $|Q|\\ge b_0/p$ and rectangles $S,T\\subset Q$ with $[S\\cup T]=Q$ such that $I(S)\\circ I(T)\\circ C_{2loc}(Q,R)$ occurs and
$$w(S),w(T)<w(Q),\\qquad h(S),h(T)<h(Q),\\qquad \\text{sh}(S),\\text{sh}(T)\\ge2,\\qquad \\text{lng}(S),\\text{lng}(T)\\ge3. \\tag{9.0}$$
Every pair with (9.0) is a split that is not double-local in the sense of [HMT], Definition 4.4.

*Proof.* Consider all rectangles $Q\\subset R$ such that $Q$ is filled and $C_{2loc}(Q,R)$ occurs. $Q=R$ is one of them. Choose one with $\\phi(Q)$ minimal. If $|Q|<b_0/p$, then $\\mathcal I_B(R)$ occurs. Otherwise $|Q|>1$, and (I1) gives $S,T\\subsetneq Q$ with hull $Q$, filled by disjoint subsets $A_1,A_2$ of $A\\cap Q$. As $C_{2loc}(Q,R)$ depends only on $A\\cap(R\\setminus Q)$, the three
events occur disjointly. If $C_{2loc}(S,Q)$ occurred, then $C_{2loc}(S,R)$ would occur (stacking, [HMT], Observation 2.3), against the choice of $Q$. So neither $C_{2loc}(S,Q)$ nor $C_{2loc}(T,Q)$ occurs. We show that this forces (9.0). By symmetry we discuss $S$ as the growing rectangle.

*Strict sides.* Let $w(S)=w(Q)$. Since the hull is $Q$ and there are no gaps, all rows of $Q\\setminus S$ are rows of $T$. $T$ is filled by $A_2$, so each of these rows contains a point of $A$ inside $Q$. By one-dimensional growth ([HMT], Observation 2.4, used above and below $S$) $C_{loc}(S,Q)$ occurs, a contradiction. The same holds for heights and for $T$.
*Thin rectangles.* Let sh$(T)=1$. A filled rectangle of width or height 1 consists of points of $A$. $T$ is connected and has a site within $\\sqrt2$ of $S$. By (M2) and (M3) all of $T$ becomes germs from $S$, so the closure is a rectangle that contains $S\\cup T$, which is $Q$. A contradiction. The same holds with $S$ and $T$ exchanged.
*Two by two.* Let sh$(T)=$ lng$(T)=2$. As $T$ is filled, $A\\cap T$ contains two opposite corners $u,v$ of $T$. Let $t\\in T$, $w\\in S$ have distance at most $\\sqrt2$. If $t\\in\\{u,v\\}$, then $t$ becomes a germ by (M3) and then the opposite corner, which is within $\\sqrt2$ of $t$, does too. If $t\\notin\\{u,v\\}$, then $u-t$ and $v-t$ are unit vectors, and each coordinate of $t-w$ is at most 1 in absolute value. So
$\\|u-w\\|,\\|v-w\\|\\le\\sqrt5$, and by (11) all of $T$ becomes infected and then becomes germs by (M3). In both cases the closure is $Q$, a contradiction. This proves (9.0).

*Not double-local.* By Definition 4.4 of [HMT] a split is double-local if sh$(S)=1$, sh$(T)=1$, lng$(S)=2$, lng$(T)=2$, sh$(Q)=\\max(\\text{sh}(S),\\text{sh}(T))$ or lng$(Q)=\\max(\\text{lng}(S),\\text{lng}(T))$. The first four are excluded by (9.0). As both sides of $Q$ are larger than the corresponding sides of $S$ and of $T$, the minimum and the maximum of the sides are larger too, which excludes the last two. $\\square$

*Remark.* The strict inequalities (9.0) do not follow from Definition 4.4 alone. A $10\\times5$ rectangle below an $8\\times7$ rectangle (width times height) has a $10\\times12$ hull, and this split is not double-local. This is why (61) of [HMT] is replaced by Lemma 9.2a. Under (9.0) $T$ contains new columns of $Q$ on one side of $S$ only, since otherwise $w(T)=w(Q)$, and in the same way new rows on one side only.
So $T$ contains the site diagonally next to one corner of $S$, and for given $S$ there are at most $4st$ positions for $T$ of dimensions $(s,t)$. This is the count used in Section 4.3 of [HMT] (their Observation 4.15).

**Lemma 9.2b (the inclusion that replaces (63)).** Let $S,T$ be as in (9.0), $Q=[S\\cup T]\\subset R$, and let $T'$ be a translate of $T+\\{0,1\\}^2$ with $Q\\subset S+T'$. Then
$$\\bar{\\mathcal I}_B(S)\\cap C_{2loc}(S,S+T')\\cap C_{2loc}(Q,R)\\subset\\bar{\\mathcal I}_B(R).$$

*Proof.* Let the three events occur. There are $S''$ with $S\\subset S''\\subset\\bar S$ and a filled base $B\\subset S''$ with $C_{2loc}(B,S'')$. Let $W$ be the hull of $S''\\cup(S+T')\\cup R$ and let $V=[B\\cup(A\\cap W)]_2^z$ with $z\\in B$. $V$ is a rectangle in $W$. By (M2) with $X=Z=B$ it contains $S''$, hence $S$. Once $S$ consists of germs, (M1) and (M2) with $X=Z=S$ give $S+T'\\subset V$, hence
$Q\\subset V$, and then with $X=Z=Q$ they give $R\\subset V$. So $V$ contains $W$, and $V=W$. Hence $C_{2loc}(B,W)$ and $\\mathcal I_B(W)$ occur. Clearly $R\\subset W$. It remains to see $W\\subset\\bar R$. $\\bar R$ extends $R$ by $w(R)$ to the left and right and by $h(R)$ up and down. As $S\\subset R$, $\\bar S\\subset\\bar R$. The width of $S+T'$ is $w(S)+w(T)$ and it contains $Q$, so it exceeds $Q$ on each side by at most
$w(S)+w(T)-w(Q)\\le w(S)\\le w(R)$, and likewise for heights. So $S+T'\\subset\\bar R$. $\\square$

""")
cut("@@OLD","For $b_0\\ge C_2^5$ all pairs","""Let $\\Psi(R)=I(R)/P(\\bar{\\mathcal I}_B(R))$. If $R$ is a base, $\\Psi(R)\\le1$. Otherwise Lemma 9.2a applies, and we name the two rectangles so that sh$(S)\\ge$ sh$(T)$. With sums over the pairs with (9.0) in $R$ and $|[S\\cup T]|\\ge b_0/p$,
$$\\Psi(R)\\le1+\\sum_{(S,T)}\\frac{P(I(S)\\circ I(T)\\circ C_{2loc}([S\\cup T],R))}{P(\\bar{\\mathcal I}_B(R))}\\le1+\\sum_{(S,T)}\\Omega(S,T)\\Psi(S),\\qquad\\Omega(S,T)=\\frac{I(T)}{P(C_{2loc}(S,S+T'))}. \\tag{9.1}$$
For the second inequality, the BK inequality bounds the numerator by $I(S)I(T)P(C_{2loc}([S\\cup T],R))$. By Lemma 9.2b and the Harris inequality for three increasing events (M1), the denominator is at least $P(\\bar{\\mathcal I}_B(S))P(C_{2loc}(S,S+T'))P(C_{2loc}([S\\cup T],R))$.

""")
r("**Lemma 9.2.** For all $R$ with sides at most $\\Lambda$: $I(R)\\le\\exp(Cb_0^{-1/4}N+o(N))\\,P(\\bar{\\mathcal I}_B(R))$.\n\n","**Lemma 9.2.** For all $R$ with sides at most $\\Lambda$: $I(R)\\le\\exp(Cb_0^{-1/4}N+o(N))\\,P(\\bar{\\mathcal I}_B(R))$.\n\n*Proof.* ")
r("Splits that are not double-local have $c<w(R)$, $d<h(R)$, and there are","By (9.0) $c<w([S\\cup T])\\le w(R)$ and $d<h([S\\cup T])\\le h(R)$, and there are")
r("since $p|S+T'|\\ge b_0$. Their","since they are not double-local and $p|S+T'|\\ge b_0$. Their bounds are for the sum over the larger family $\\mathcal D_0$. Their")
# strange
r("and this is at most $e^{-C_1/q}$ for strange $V$ ([HMT], (136)). So the event","and this is at most $e^{-C_1/q}$ for strange $V$ if $C_2\\ge2C_1e^{2C_1^2+C_1}$, which we assume. Indeed let $s=q\\,\\text{sh}(V)\\le C_1$. If $s\\ge e^{-2C_1^2}$, use lng$(V)\\ge\\frac{C_2s}{2q}$ and $f(s)\\ge f(C_1)\\ge e^{-C_1}$, so lng$(V)f(s)\\ge\\frac{C_2}{2q}e^{-2C_1^2-C_1}\\ge\\frac{C_1}q$.\nIf $s<e^{-2C_1^2}$, use lng$(V)\\ge\\frac1{2C_1q}$ and $f(s)\\ge\\log\\frac1s>2C_1^2$, so again lng$(V)f(s)\\ge\\frac{C_1}q$. So the event")
# secondary
r("## 11. The local model: proof of Theorem 2\n","## 11. The local model: proof of Theorem 2 (secondary result)\n\nTheorem 2 is not part of the question and nothing above depends on it. The proof is shorter than the main proof. It gives the points where the local model differs and refers back for the rest.\n")
s=s.replace("$C_1 \\ll C_2$ are the constants of [HMT]. They are fixed large numbers and may be increased.","$C_1 \\ll C_2$ are the constants of [HMT]. They are fixed large numbers and may be increased, $C_2$ depending on $C_1$.")
open('out/proof.md','w').write(s); print(len(s),s.count(';'),s.count('@@'))
E
python3 -I runs/revise.py && grep -n '(61)\|(63)\|(136)\|T\x27\$ *,' out/proof.md | cut -c1-200; sed -n '/^### 9.1/,/^\*\*Conv/p' out/proof.md | tail -5 | cut -c1-300; grep -n "There are at most \$q^{-1/3}" -B3 out/proof.md | cut -c1-200
````

### TOOL RESULT  2026-12-23T15:42:15

````
67820 0 0
28:- (I2) The one-dimensional bound (21), and the bounds on $\Omega(S,T)$ summed over $T$ in Section 4.3 (Lemmas 4.7, 4.12, 4.16, 4.17). The inclusions that play the role of (61) and (63) there are pr
305:*Remark.* The strict inequalities (9.0) do not follow from Definition 4.4 alone. A $10\times5$ rectangle below an $8\times7$ rectangle (width times height) has a $10\times12$ hull, and this split 
308:**Lemma 9.2b (the inclusion that replaces (63)).** Let $S,T$ be as in (9.0), $Q=[S\cup T]\subset R$, and let $T'$ be a translate of $T+\{0,1\}^2$ with $Q\subset S+T'$. Then
### 9.1 Reduction to double-local growth from a base rectangle

Call $B$ a *base* if $|B|<b_0/p$. Let $\mathcal I_B(R)$ be the event that some base $B\subset R$ is filled and $C_{2loc}(B,R)$ occurs, and $\bar{\mathcal I}_B(R)=\bigcup_{R\subset R''\subset\bar R}\mathcal I_B(R'')$.

**Conventions for the double-local model.** For a germ $x\in X$ let $[X]_2^x$ be the double-local closure of [HMT], (8) and (11). In words: an infected neighbour of a germ becomes a germ, and if $u\ne v$ are infected and both within $\sqrt5$ of the same germ, then the common neighbours of $u$ and $v
267-
268-*Proof of Proposition 8.1.* Fix $X$ and start from a filled square of side $\mathsf a_0=\lfloor XN\rfloor$. For small $p$ we have $\mathsf a_0\ge q^{-4/9}$. Let $\mathsf a_{i+1}=\mathsf a_i+\lceil
269-$R_{\mathsf a_{i+1}}$ is filled, and the two events are independent. So $I(R_{\mathsf a_{i+1}})/I(R_{\mathsf a_i})$ is at least the right side of (8.1) with $\mathsf a=\mathsf a_i$.
270:There are at most $q^{-1/3}\log^{1/2}(1/q)$ steps, so the logarithms cost $o(N)$. As $h_p$ decreases, $\sum(\mathsf a_{i+1}-\mathsf a_i)h_p(q\mathsf a_i)\ge G(\Lambda')-G(\mathsf a_0)$. By Lemma 7
````

### TOOL CALL Bash  2026-12-23T15:42:48

````
command:
cd /WORK; cp out/verify.py runs/verify_before_review.py; python3 - <<'E'
v=open('out/verify.py').read()
new='''
# ---------------------------------------------------------------- Lemmas 9.2a, 9.2b: double-local growth, literal rules (8), (11)
def cells(r): return {(x, y) for x in range(r[0], r[2] + 1) for y in range(r[1], r[3] + 1)}
NB = ((1, 0), (-1, 0), (0, 1), (0, -1))
D5 = [(i, j) for i in range(-2, 3) for j in range(-2, 3) if i * i + j * j <= 5]
def close2(X, A):                    # germs started from all of the full rectangle X (M2), infections A
    germ = set(X); inf = set(A) | germ
    while True:
        new = {z for z in inf - germ if any((z[0] + i, z[1] + j) in germ for i, j in NB)}
        add = set()
        for w in germ:
            near = [(w[0] + i, w[1] + j) for i, j in D5 if (w[0] + i, w[1] + j) in inf]
            for u, z in itertools.combinations(near, 2):
                if abs(u[0] - z[0]) == 1 == abs(u[1] - z[1]): add |= {(u[0], z[1]), (z[0], u[1])}
                elif (u[0] == z[0] and abs(u[1] - z[1]) == 2) or (u[1] == z[1] and abs(u[0] - z[0]) == 2): add.add(((u[0] + z[0]) // 2, (u[1] + z[1]) // 2))
        add -= inf
        if not new and not add: return germ
        germ |= new; inf |= add
def hullr(rs): return (min(r[0] for r in rs), min(r[1] for r in rs), max(r[2] for r in rs), max(r[3] for r in rs))
def wd(r): return r[2] - r[0] + 1
def ht(r): return r[3] - r[1] + 1
def rnd_min(w, h):                   # a random minimal filling set of the w x h box at the origin
    while True:
        A = {(x, y) for x in range(w) for y in range(h) if random.random() < .4}
        if A and merge([(x, y, x, y) for x, y in A]) == [(0, 0, w - 1, h - 1)]: break
    for z in random.sample(sorted(A), len(A)):
        B = A - {z}
        if B and merge([(x, y, x, y) for x, y in B]) == [(0, 0, w - 1, h - 1)]: A = B
    return A
def dlocal(S, T, Q):                 # Definition 4.4 of arXiv:2612.27602
    sh = lambda r: min(wd(r), ht(r)); lg = lambda r: max(wd(r), ht(r))
    return sh(S) == 1 or sh(T) == 1 or lg(S) == 2 or lg(T) == 2 or sh(Q) == max(sh(S), sh(T)) or lg(Q) == max(lg(S), lg(T))
def split_test():
    ok = True; nont = pairs = 0
    for trial in range(160):
        if trial % 4 == 0: A = rnd_min(random.randint(3, 5), random.randint(3, 5))
        else:
            w1, h1, w2, h2 = (random.randint(2, 4) for _ in range(4)); A1 = rnd_min(w1, h1); A2 = rnd_min(w2, h2)
            dx = random.choice((w1, w1, w1 - 1, -w2)); dy = random.choice((h1, h1, h1 - 1)); A = A1 | {(x + dx, y + dy) for x, y in A2}
            if random.random() < .3: A = A | {(w1 + dx * 0 + w2, random.randint(0, h1 + h2 - 1))}
        if len(A) > 9: continue
        rs = merge([(x, y, x, y) for x, y in A])
        if len(rs) != 1: continue
        R = rs[0]; best = None
        for x0 in range(R[0], R[2] + 1):
            for x1 in range(x0, R[2] + 1):
                for y0 in range(R[1], R[3] + 1):
                    for y1 in range(y0, R[3] + 1):
                        Q = (x0, y0, x1, y1); s = wd(Q) + ht(Q)
                        if best and s >= best[0]: continue
                        I = [z for z in A if x0 <= z[0] <= x1 and y0 <= z[1] <= y1]
                        if I and merge([(x, y, x, y) for x, y in I]) == [Q] and close2(cells(Q), A) == cells(R): best = (s, Q, I)
        s, Q, I = best
        if s == 2: continue          # a single site, the double-local case
        nont += 1; n = len(I); cl = {}
        for M in range(1, 1 << n):
            c = merge([(x, y, x, y) for i, (x, y) in enumerate(I) if M >> i & 1])
            if len(c) == 1 and c[0] != Q: cl[M] = c[0]
        for M, S in cl.items():
            for K, T in cl.items():
                if M < K and not M & K and hullr((S, T)) == Q:
                    pairs += 1
                    ok &= max(wd(S), wd(T)) < wd(Q) and max(ht(S), ht(T)) < ht(Q) and min(wd(S), ht(S), wd(T), ht(T)) >= 2 and min(max(wd(S), ht(S)), max(wd(T), ht(T))) >= 3 and not dlocal(S, T, Q)
    return ok, nont, pairs
def inclusion_test():
    ok = True; hit = 0
    for _ in range(6000):
        S = (0, 0, random.randint(1, 3), random.randint(1, 3)); w, h = wd(S), ht(S); s, t = random.choice(((2, 3), (3, 2), (3, 3)))
        ox, oy = random.randint(0, min(s, w) - 1), random.randint(0, min(t, h) - 1); T = (w - ox, h - oy, w - ox + s - 1, h - oy + t - 1); Q = hullr((S, T))
        if wd(Q) <= max(w, s) or ht(Q) <= max(h, t): continue
        ex, ey = random.randint(0, ox), random.randint(0, oy); SpT = (Q[0] - ex, Q[1] - ey, Q[0] - ex + w + s - 1, Q[1] - ey + h + t - 1)
        g = lambda r, k: (r[0] - random.randint(0, k), r[1] - random.randint(0, k), r[2] + random.randint(0, k), r[3] + random.randint(0, k))
        R = g(Q, 1); S2 = g(S, 1); W = hullr((S2, SpT, R)); A = {z for z in cells(W) if random.random() < .33}
        bx, by = random.randint(S2[0], S2[2]), random.randint(S2[1], S2[3]); B = {(bx, by)}
        ins = lambda r: {z for z in A if r[0] <= z[0] <= r[2] and r[1] <= z[1] <= r[3]}
        if not B <= A or close2(B, ins(S2)) != cells(S2) or close2(cells(S), ins(SpT)) != cells(SpT) or close2(cells(Q), ins(R)) != cells(R): continue
        hit += 1; a, b = wd(R), ht(R)
        ok &= close2(B, A) == cells(W) and R[0] - a <= W[0] and W[2] <= R[2] + a and R[1] - b <= W[1] and W[3] <= R[3] + b
    return ok, hit
def strange_test():                  # min over s of max(C2 s/2, 1/(2C1)) f(s) >= C1 when C2 = 2 C1 exp(2C1^2+C1), and failure for C2 = 2 C1
    f = lambda z: -math.log(-math.expm1(-z)); good = True; bad = False
    for C1 in (1.0, 2.0, 3.0, 5.0):
        grid = [C1 * 10 ** (-k / 50) for k in range(0, 1700)]
        good &= all(max(C1 * math.exp(2 * C1 ** 2 + C1) * s, 1 / (2 * C1)) * f(s) >= C1 for s in grid)
        bad |= any(max(C1 * s, 1 / (2 * C1)) * f(s) < C1 for s in grid)
    return good, bad

# ---------------------------------------------------------------- large scales
'''
a='\n# ---------------------------------------------------------------- large scales\n'
assert v.count(a)==1; v=v.replace(a,new)
o='    return [("float: G(infinity) has third'
assert v.count(o)==1
v=v.replace(o,'''    sp, nont, pairs = split_test(); inc, hit = inclusion_test(); st, stbad = strange_test()
    print("   Lemma 9.2a: %d configurations with a non-local core, %d disjoint splits checked. Lemma 9.2b: %d configurations" % (nont, pairs, hit))
    ex = ((0, 0, 9, 4), (0, 5, 7, 11)); exq = hullr(ex)
    return [("exact: Lemma 9.2a, minimal cores split strictly and not double-locally", sp and nont >= 20), ("exact: Lemma 9.2b, the inclusion on random configurations", inc and hit >= 50),
            ("negative control: Definition 4.4 alone does not give strict sides (10x5 below 8x7)", not dlocal(*ex, exq) and wd(ex[0]) == wd(exq)),
            ("float: strange rectangles, lng f(q sh) >= C_1/q when C_2 = 2 C_1 exp(2C_1^2+C_1)", st), ("negative control: that bound fails for C_2 = 2 C_1", stbad),
            ("float: G(infinity) has third''')
open('out/verify.py','w').write(v)
E
cd out; time timeout 300 python3 -I verify.py > ../runs/v.log 2>&1; echo $?; grep -A22 'CLAIM 4' ../runs/v.log; tail -3 ../runs/v.log
````

### TOOL RESULT  2026-12-23T15:43:07

````
real	0m18.328s
user	0m18.259s
sys	0m0.024s
1
CLAIM 4: PASS (2 s)
   N^-1 G(inf) - (a/2)log(1/p) at p=1e-6..1e-12: ['3.275673', '3.274907', '3.274830', '3.274823'] lambda_3 = 3.274822
   largest ratio in (7.2): 2.549, without the convexity term D: 14215.1
   elementary step sum, largest value 0.0001
   log of chain sum / (L^{1/4} theta^{-1/4} N): ['2.65', '2.65', '2.03'] (bound 16)
   Lemma 9.2a: 6 configurations with a non-local core, 16 disjoint splits checked. Lemma 9.2b: 555 configurations
   [BAD] exact: Lemma 9.2a, minimal cores split strictly and not double-locally
   [ok] exact: Lemma 9.2b, the inclusion on random configurations
   [ok] negative control: Definition 4.4 alone does not give strict sides (10x5 below 8x7)
   [ok] float: strange rectangles, lng f(q sh) >= C_1/q when C_2 = 2 C_1 exp(2C_1^2+C_1)
   [ok] negative control: that bound fails for C_2 = 2 C_1
   [ok] float: G(infinity) has third coefficient lambda_3, Lemma 7.1(a)
   [ok] float: inequality (7.2) with constant 10 on 40000 random points
   [ok] float: elementary steps sum to at most 1, Lemma 9.5
   [ok] float: chain sums obey (9.2)
   [ok] negative control: (7.2) without the convexity term fails
CLAIM 5: FAIL (18 s)
   smallest gradient entry of the local potential: -0.0781 (bound -0.1)
   [ok] exact: local generic crossings = coefficients of 1/(m^2-4mt+2t^2), k+l<=6
   [ok] float: u_loc = x+a solves the local equation
   [ok] float: gradient of the local potential is at least -0.1
   [ok] negative control: the full series fails for the local model at (2,2)
CLAIM 6: PASS (18 s)
   [ok] negative control: the full series fails for the local model at (2,2)
CLAIM 6: PASS (18 s)
SOME CHECK FAILED
````

### TOOL CALL Bash  2026-12-23T15:43:19

````
command:
cd /WORK; python3 - <<'E'
v=open('out/verify.py').read()
def r(a,b):
    global v
    assert v.count(a)==1,a; v=v.replace(a,b)
r("    for trial in range(160):","    for trial in range(1500):")
r("        else:\n            w1, h1, w2, h2 = (random.randint(2, 4) for _ in range(4)); A1 = rnd_min(w1, h1); A2 = rnd_min(w2, h2)",
"""        else:                        # two blocks that touch at a corner or overlap, half of them of antidiagonal type
            w1, h1, w2, h2 = (random.randint(2, 4) for _ in range(4))
            if trial % 2: w1 = h1 = random.randint(3, 4); w2 = h2 = 3; A1 = {(i, h1 - 1 - i) for i in range(w1)}; A2 = {(i, h2 - 1 - i) for i in range(w2)}
            else: A1 = rnd_min(w1, h1); A2 = rnd_min(w2, h2)""")
r("        R = rs[0]; best = None\n","        R = rs[0]; best = None\n        if any(close2({z}, A) == cells(R) for z in A): continue      # filled from a single site: the double-local case\n        if (seen := (R, frozenset(A))) in done: continue\n        done.add(seen)\n")
r("    ok = True; nont = pairs = 0\n","    ok = True; nont = pairs = 0; done = set()\n")
r('("exact: Lemma 9.2a, minimal cores split strictly and not double-locally", sp and nont >= 20)','("exact: Lemma 9.2a, minimal cores split strictly and not double-locally", sp), ("coverage: at least 20 different non-local configurations", nont >= 20)')
open('out/verify.py','w').write(v)
E
cd out; time timeout 200 python3 -I verify.py > ../runs/v.log 2>&1; echo $?; grep -E 'CLAIM|BAD|9.2a|9.2b|cover' ../runs/v.log
````

### TOOL RESULT  2026-12-23T15:43:40

````
real	0m21.135s
user	0m21.051s
sys	0m0.028s
1
CLAIM 1: PASS (0 s)
CLAIM 2: PASS (0 s)
CLAIM 3: PASS (0 s)
CLAIM 4: PASS (2 s)
   Lemma 9.2a: 27 configurations with a non-local core, 47 disjoint splits checked. Lemma 9.2b: 547 configurations
   [BAD] exact: Lemma 9.2a, minimal cores split strictly and not double-locally
   [ok] coverage: at least 20 different non-local configurations
   [ok] exact: Lemma 9.2b, the inclusion on random configurations
CLAIM 5: FAIL (21 s)
CLAIM 6: PASS (21 s)
````

## ASSISTANT  2026-12-23T15:43:49

The property itself fails on some case, so I need to see a concrete one before deciding whether the lemma or the test is wrong.

### TOOL CALL Bash  2026-12-23T15:43:53

````
command:
cd /WORK; python3 - <<'E'
src=open('out/verify.py').read().split("for i, fn in enumerate((claim1")[0]
line="                    ok &= max(wd(S), wd(T)) < wd(Q)"
assert src.count(line)==1
dbg=src.replace("                    pairs += 1\n","                    pairs += 1\n                    prop = max(wd(S), wd(T)) < wd(Q) and max(ht(S), ht(T)) < ht(Q) and not dlocal(S, T, Q)\n                    if not prop: BAD.append((sorted(I),S,T,Q,R,close2(cells(S),I)==cells(Q),close2(cells(T),I)==cells(Q)))\n").replace("def split_test():","BAD=[]\ndef split_test():")
open('runs/dbg.py','w').write(dbg+"\nprint(split_test())\nfor b in BAD[:6]: print(b)\nprint(len(BAD))\n")
dbg2=dbg.replace("                elif (u[0] == z[0] and abs(u[1] - z[1]) == 2) or (u[1] == z[1] and abs(u[0] - z[0]) == 2): add.add(((u[0] + z[0]) // 2, (u[1] + z[1]) // 2))\n","")
assert dbg2!=dbg
open('runs/dbg2.py','w').write(dbg2+"\nprint(split_test())\nfor b in BAD[:6]: print(b)\nprint(len(BAD))\nprint(inclusion_test())\n")
E
(python3 -I runs/dbg.py > runs/dbg.log 2>&1 &) ; python3 -I runs/dbg2.py > runs/dbg2.log 2>&1; sleep 1; echo literal; cut -c1-400 runs/dbg.log; echo sqrt2-rule; cut -c1-400 runs/dbg2.log
grep -n 'sqrt{2}\|sqrt{5}' /PAPERS/2612.27602.txt | sed -n '1,12p' | cut -c1-220
````

### TOOL RESULT  2026-12-23T15:44:00

````
literal
(False, 30, 69)
([(0, 3), (1, 2), (2, 1), (3, 0), (4, 5), (5, 5), (6, 4)], (5, 4, 6, 5), (0, 0, 3, 3), (0, 0, 6, 5), (0, 0, 7, 5), False, False)
([(0, 1), (0, 2), (1, 0), (2, 5), (3, 3), (4, 5), (5, 4)], (0, 0, 1, 1), (4, 4, 5, 5), (0, 0, 5, 5), (0, 0, 6, 5), False, False)
([(0, 1), (0, 2), (1, 0), (2, 5), (3, 3), (4, 5), (5, 4)], (0, 0, 1, 1), (3, 3, 5, 5), (0, 0, 5, 5), (0, 0, 6, 5), False, False)
([(0, 1), (0, 2), (1, 0), (2, 5), (3, 3), (4, 5), (5, 4)], (0, 0, 1, 1), (2, 3, 5, 5), (0, 0, 5, 5), (0, 0, 6, 5), False, False)
([(0, 1), (0, 2), (1, 0), (2, 5), (3, 3), (4, 5), (5, 4)], (0, 0, 1, 2), (4, 4, 5, 5), (0, 0, 5, 5), (0, 0, 6, 5), False, False)
([(0, 1), (0, 2), (1, 3), (2, 0), (3, 4), (4, 6), (5, 6), (6, 5)], (5, 5, 6, 6), (0, 0, 2, 3), (0, 0, 6, 6), (0, 0, 6, 6), False, False)
26
sqrt2-rule
(False, 35, 89)
([(-2, 3), (-2, 4), (-1, 5), (0, 2), (1, 0), (2, 2), (3, 1)], (1, 0, 3, 2), (-2, 4, -1, 5), (-2, 0, 3, 5), (-2, 0, 3, 5), False, False)
([(-2, 3), (-2, 4), (-1, 5), (0, 2), (1, 0), (2, 2), (3, 1)], (0, 0, 3, 2), (-2, 4, -1, 5), (-2, 0, 3, 5), (-2, 0, 3, 5), False, False)
([(0, 3), (1, 2), (2, 1), (3, 0), (4, 5), (5, 5), (6, 4)], (5, 4, 6, 5), (0, 0, 3, 3), (0, 0, 6, 5), (0, 0, 7, 5), False, False)
([(0, 1), (0, 2), (1, 0), (2, 5), (3, 3), (4, 5), (5, 4)], (0, 0, 1, 1), (4, 4, 5, 5), (0, 0, 5, 5), (0, 0, 6, 5), False, False)
([(0, 1), (0, 2), (1, 0), (2, 5), (3, 3), (4, 5), (5, 4)], (0, 0, 1, 1), (3, 3, 5, 5), (0, 0, 5, 5), (0, 0, 6, 5), False, False)
([(0, 1), (0, 2), (1, 0), (2, 5), (3, 3), (4, 5), (5, 4)], (0, 0, 1, 1), (2, 3, 5, 5), (0, 0, 5, 5), (0, 0, 6, 5), False, False)
35
(True, 255)
46:$\displaystyle{}=\frac{\sqrt{2+\sqrt{2}}}{2},$
48:$\displaystyle{}=\sqrt{2+\sqrt{2}}\left(2\log 2+1-\log\sqrt{2+\sqrt{2}}\right)$
123:where $\lambda_{1}=\pi^{2}/6\approx 1.6449$, $\lambda_{2}=\sqrt{2+\sqrt{2}}/2\approx 0.92388$ and $\lambda_{3}=\sqrt{2+\sqrt{2}}(2\log 2+1-\log\sqrt{2+\sqrt{2}})\approx 3.2748$.
174:$\displaystyle{}=A_{t}^{x}\cup\{N(u)\cap N(v):u\in A^{x}_{t},v\in X^{x}_{t},\|u-v\|_{2}=\sqrt{2}\}.$
190:$A_{t+1}^{x}=A_{t}^{x}\cup\{N(u)\cap N(v):u,v\in A_{t}^{x},u\neq v,\exists w\in X_{t}^{x}\text{ with }\|u-w\|_{2}\leqslant\sqrt{5},\|v-w\|_{2}\leqslant\sqrt{5}\}.$
298:By induction on $|X|$, we see that, for any finite $X$ and $x\in X$, $[X]^{x}$ is a rectangle. Fix $x\in A\cap R$ such that $[A\cap R]^{x}=R$. Consider a minimal (for inclusion) $A^{\prime}\subset A\cap R$ with $x\in
300:Turning to $\mathcal{I}_{2\mathrm{loc}}(R)$, take $A^{\prime\prime}$ and $S$ as above, but replacing $[\cdot]^{x}$ by $[\cdot]^{x}_{2}$, and recall Eq. 11 . We may assume $A^{\prime}\in\mathcal{C}_{2\mathrm{loc}}(S,R
1263:For rectangles $S,T$ with $S\not\subset T$ and $T\not\subset S$, we call $(S,T)$ a split , if $[S\cup T]$ is a rectangle (equivalently, $S$ and $T$ are at Eucliedean distance at most $\sqrt{2}$). A split is double-l
2266:$h(z)=\sqrt{(2+\sqrt{2})e^{-z}e^{2f(z)}}=\frac{\sqrt{2+\sqrt{2}}}{2\sinh(z/2)},$
2275:$h(z)=\begin{cases}\frac{\sqrt{2+\sqrt{2}}}{z}\left(1-O(z)\right)&z\to 0,\\
2276:\frac{\sqrt{2+\sqrt{2}}}{e^{z/2}}(1+O(e^{-z}))&z\to\infty.\end{cases}$
2282:$\int_{\varepsilon}^{\infty}h=-\sqrt{2+\sqrt{2}}\cdot\log\left(\tanh\big(\tfrac{\varepsilon}{4})\right).$
````

### TOOL CALL Bash  2026-12-23T15:44:13

````
command:
cd /WORK; python3 - <<'E'
p='out/verify.py'; v=open(p).read()
def r(a,b):
    global v
    assert v.count(a)==1,a; v=v.replace(a,b)
r("                elif (u[0] == z[0] and abs(u[1] - z[1]) == 2) or (u[1] == z[1] and abs(u[0] - z[0]) == 2): add.add(((u[0] + z[0]) // 2, (u[1] + z[1]) // 2))\n","")
r("literal rules (8), (11)\n","rules (8), (11) for opposite corners of a 4-cycle\n")
r("def dlocal(S, T, Q):","def touch(a, b): return max(a[0] - b[2], b[0] - a[2], 0) ** 2 + max(a[1] - b[3], b[1] - a[3], 0) ** 2 <= 2\ndef dlocal(S, T, Q):")
r("not M & K and hullr((S, T)) == Q:","not M & K and touch(S, T) and hullr((S, T)) == Q:")
open(p,'w').write(v)
p='out/proof.md'; v=open(p).read()
r("and if $u\\ne v$ are infected and both within $\\sqrt5$ of the same germ, then the common neighbours of $u$ and $v$ become infected. If $\\|u-v\\|=\\sqrt2$\nthese are the two other corners of the 4-cycle.","and if two opposite corners $u,v$ of a 4-cycle ($\\|u-v\\|=\\sqrt2$) are infected and both within $\\sqrt5$ of the same germ, then the two other corners become infected.\n(Formula (11) of [HMT] does not repeat the condition $\\|u-v\\|=\\sqrt2$. The sentence after it speaks of opposite corners of a 4-cycle, and the inclusion $\\mathcal I_{2loc}\\subset\\mathcal I$ needs it. We use this reading.)")
r("As $C_{2loc}(Q,R)$ depends only on $A\\cap(R\\setminus Q)$, the three","Here $[S\\cup T]=Q$ is the closure, so $S$ and $T$ are within distance $\\sqrt2$ of each other. As $C_{2loc}(Q,R)$ depends only on $A\\cap(R\\setminus Q)$, the three")
open(p,'w').write(v)
E
cd out; time timeout 200 python3 -I verify.py > check_output.txt 2>&1; echo $?; grep -E 'CLAIM|BAD|9.2a|9.2b|cover|ALL' check_output.txt; rm -f ../runs/dbg*.py
````

### TOOL RESULT  2026-12-23T15:44:28

````
real	0m15.136s
user	0m15.050s
sys	0m0.013s
0
CLAIM 1: PASS (0 s)
CLAIM 2: PASS (0 s)
CLAIM 3: PASS (0 s)
CLAIM 4: PASS (2 s)
   Lemma 9.2a: 28 configurations with a non-local core, 30 disjoint splits checked. Lemma 9.2b: 266 configurations
   [ok] exact: Lemma 9.2a, minimal cores split strictly and not double-locally
   [ok] coverage: at least 20 different non-local configurations
   [ok] exact: Lemma 9.2b, the inclusion on random configurations
CLAIM 5: PASS (15 s)
CLAIM 6: PASS (15 s)
ALL PASS
````

## ASSISTANT  2026-12-23T15:44:33

All six claims pass again in 15 seconds, now with direct tests of the two new lemmas. Next I'm updating the README, log, sources and `summary.json`.

### TOOL CALL Bash  2026-12-23T15:44:51

````
command:
cd /WORK; python3 - <<'E'
import re,subprocess
def ed(p,reps):
    s=open(p).read()
    for a,b in reps:
        assert s.count(a)==1,(p,a[:60],s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/README.md',[
("The same method proves Conjecture 8.1 there: in the local model the constant is exactly $\\lambda_3$.","As a secondary result, outside the question and with a shorter proof, the same method gives Conjecture 8.1 there: in the local model the constant is exactly $\\lambda_3$."),
("(Sections 7 to 9. The analytic inequalities are tested numerically.)","(Sections 7 to 9. The two combinatorial lemmas behind the reduction, 9.2a and 9.2b, are tested by brute force on random configurations, and the analytic inequalities are tested numerically.)"),
("6. **Local model.** For","6. **Local model (secondary result, shorter proof).** This is not part of the question, and claims 1 to 5 do not depend on it. For"),
("about 10 seconds","about 15 seconds"),
("That paper is a preprint of 16 December 2026.","That paper is a preprint of 16 December 2026, and version 1 was used.\nInput (I4) is not a numbered statement there. It is established inside the proof of Proposition 6.1, and Section 8 of `proof.md` says step by step where. The decomposition into two rectangles and the inclusion used in the reduction to double-local growth are proved in `proof.md` (Lemmas 9.2a, 9.2b)."),
("the corresponding step here would need the same correction.","the corresponding step in Sections 8 or 9 would need the same correction.\n\nThe proof is long and has not been read by a specialist. The parts that most deserve a slow second reading are Proposition 5.1 and Lemma 9.2."),
("## Independent numerical evidence (not part of the proof)\n","## Independent numerical evidence (not part of the proof)\n\nThis is weak evidence. At $N=64$ the estimate is still about $0.09$ below the predicted limit, several standard errors, so the table shows a trend and does not confirm the limit.\n"),
])
s=open('out/README.md').read()
i=s.index("The values rise with N."); j=s.index("<!-- end -->"); s=s[:i]+"The values rise with N. For n = N they pass the limit of the local model and stay below the limit of the full model.\n"+s[j:]
open('out/README.md','w').write(s)
ed('runs/mkresult.py',[
("The same method shows that the third coefficient of the local modified model converges to exactly $\\\\lambda_3$ (Conjecture 8.1 of the same paper).","As a secondary result with a shorter proof, the third coefficient of the local modified model converges to exactly $\\\\lambda_3$ (Conjecture 8.1 of the same paper)."),
("checks the crossing and counting identities exactly on small cases,","checks the crossing and counting identities exactly on small cases, tests the two reduction lemmas by brute force on random configurations,"),
('"Hypotheses: none beyond the model. The step from side M/sqrt(p) to log(1/p)/p relies on named results of the preprint arXiv:2612.27602, as stated or proved there"','"Hypotheses: none beyond the model. The step from side M/sqrt(p) to log(1/p)/p relies on results of the preprint arXiv:2612.27602 (version 1). One of them (input I4) is taken from inside the proof of its Proposition 6.1, and proof.md says where"'),
('"Stays open: a rate of convergence"','"The statement for the local model is secondary and its proof is shorter. The main theorem does not depend on it","The Markov chain table in the README is weak evidence only and not part of the proof","The proof has not been read by a specialist. Proposition 5.1 and Lemma 9.2 most deserve a second reading","Stays open: a rate of convergence"'),
])
s=open('out/log.md').read()
for k,t in (("Found the exact","2026-12-23 14:25"),("Dead end: a gradient-type","2026-12-23 14:27"),("Dead end: the row bound","2026-12-23 (between 14:38 and 14:48, from the session record)")):
    a="2026-12-23 (between 14:16 and 14:44, exact time not recorded) "+k; assert s.count(a)==1; s=s.replace(a,t+" "+k)
assert s.count("(about 14:44) Sections")==1; s=s.replace("2026-12-23 (about 14:44) Sections","2026-12-23 14:44 Sections")
now=subprocess.run(['date','-u','+%Y-%m-%d %H:%M'],capture_output=True,text=True).stdout.strip()
s=s.rstrip()+f"""
- 2026-12-23 15:39 A review report arrived. It found no fatal error and listed seven points. Work on them started.
- {now} Times of four earlier entries corrected from the session record. The dead end on thin base rectangles can only be placed between two times.
- {now} Reduction step (Section 9.1) rewritten. The strict inequalities for the sides of the two rectangles do not follow from the definition of a double-local split in arXiv:2612.27602 (counterexample: 10 by 5 below 8 by 7). New Lemma 9.2a proves them for a minimal choice of the hull, and Lemma 9.2b writes out the inclusion and the monotonicity.
- {now} Formula (11) of arXiv:2612.27602 omits the condition that the two sites are opposite corners of a 4-cycle, which its text states. The convention is now explicit in the proof.
- {now} Added: the bound for strange rectangles with an explicit condition on C_2, and the derivation of input (I4). The local model is marked as a secondary result, and the Markov chain table as weak evidence.
- {now} First version of the new brute-force test failed, because it accepted pairs of rectangles that do not touch. Test corrected. verify.py passes all six claims in 15 seconds.
"""
open('out/log.md','w').write(s)
s=open('out/sources.md').read().rstrip()+"""

Opened again for the revision after the review report (2026-12-23):
- arXiv:2612.27602 (version 1), Section 2.1 (formulas (8), (11)), Section 4 (formulas (56), (57), Definition 4.4, Observation 4.15), Corollary 5.3, Section 6.2 in full. Taken: the definitions, and the steps that give input (I4).
"""
open('out/sources.md','w').write(s)
E
python3 -I runs/mkresult.py out/summary.json; T=/TOOLS/list_issues.py; python3 -I $T PC-90605 & python3 -I $T PC-90605 --comments 4501 | head -3 & wait
grep -c ';' out/README.md out/log.md out/sources.md out/proof.md; grep -rnE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|wait\.json|notes\.md' out | head -3; tail -9 out/log.md | cut -c1-90; sed -n '/^## Independent/,$p' out/README.md | cut -c1-260; sed -n '/^### 9.1/,/^\*\*Lemma 9.2\.\*\*/p' out/proof.md | tail -22 | cut -c1-230; sed -n '/^\*\*Lemma 9.2\.\*\*/,/^with \$.mathsf L/p' out/proof.md | cut -c1-420
echo "- review fixes done $(date -u): Lemma 9.2a/9.2b, I4, strange bound, labels" >> notes.md
````

### TOOL RESULT  2026-12-23T15:44:52

````
ok 99
0 issue(s) name PC-90605
[1]-  Done                    python3 -I $T PC-90605
0 issue(s) name PC-90605
[2]+  Done                    python3 -I $T PC-90605 --comments 4501 | head -3
out/README.md:0
out/log.md:0
out/sources.md:0
out/proof.md:0
- 2026-12-23 14:53 verify.py passes all six claims. Two web searches found no earlier proo
- 2026-12-23 15:05 Public issue search repeated, nothing posted. All deliverables complete
- 2026-12-23 15:25 Longer Markov chain runs finished. For n = N the estimates are 1.743 (N
- 2026-12-23 15:39 A review report arrived. It found no fatal error and listed seven poin
- 2026-12-23 15:44 Times of four earlier entries corrected from the session record. The de
- 2026-12-23 15:44 Reduction step (Section 9.1) rewritten. The strict inequalities for the
- 2026-12-23 15:44 Formula (11) of arXiv:2612.27602 omits the condition that the two sites
- 2026-12-23 15:44 Added: the bound for strange rectangles with an explicit condition on C
- 2026-12-23 15:44 First version of the new brute-force test failed, because it accepted p
## Independent numerical evidence (not part of the proof)

This is weak evidence. At $N=64$ the estimate is still about $0.09$ below the predicted limit, several standard errors, so the table shows a trend and does not confirm the limit.

`src/ti.c` estimates $\log I$ of an $n$ by $n$ box at $p=1/N^2$ by thermodynamic integration with a Markov chain. The predicted limit of $(\log I+2n\log N)/N$ for $n=N$ is $2L(1)=1.9406$ in the full model and $1.6916$ in the local model. For $n=2N$ it is $4.41

<!-- table -->
| n | N | runs | estimate of (log I + 2n log N)/N | standard error |
|---|---|---|---|---|
| 8 | 8 | 1 | 1.2915 | 0.0031 |
| 16 | 16 | 2 | 1.5859 | 0.0030 |
| 24 | 24 | 1 | 1.6855 | 0.0061 |
| 32 | 32 | 2 | 1.7427 | 0.0076 |
| 48 | 48 | 1 | 1.8026 | 0.0160 |
| 64 | 64 | 3 | 1.8532 | 0.0154 |
| 16 | 8 | 1 | 3.5881 | 0.0110 |
| 32 | 16 | 1 | 3.9573 | 0.0291 |
| 64 | 32 | 1 | 4.3328 | 0.0808 |

Runs for the same box are averaged with inverse-variance weights. The standard errors come from block averages and do not include a possible bias of the integration rule. The values rise with N. For n = N they pass the limit of the local model and stay below t
<!-- end -->

## Closest earlier result

Theorem 1.1 of arXiv:2612.27602 gives $\lambda_3-p^{1/20}\le D_p\le C$ with high probability. Its Remark 8.3 explains by a count of permutations why a constant above $\lambda_3$ is expected. New here are the convergence, the strict inequality with full proof, 

## What stays open

No rate of convergence is given. The analogous questions for other models are not treated.

*Proof.* Consider all rectangles $Q\subset R$ such that $Q$ is filled and $C_{2loc}(Q,R)$ occurs. $Q=R$ is one of them. Choose one with $\phi(Q)$ minimal. If $|Q|<b_0/p$, then $\mathcal I_B(R)$ occurs. Otherwise $|Q|>1$, and (I1) 
events occur disjointly. If $C_{2loc}(S,Q)$ occurred, then $C_{2loc}(S,R)$ would occur (stacking, [HMT], Observation 2.3), against the choice of $Q$. So neither $C_{2loc}(S,Q)$ nor $C_{2loc}(T,Q)$ occurs. We show that this forces 

*Strict sides.* Let $w(S)=w(Q)$. Since the hull is $Q$ and there are no gaps, all rows of $Q\setminus S$ are rows of $T$. $T$ is filled by $A_2$, so each of these rows contains a point of $A$ inside $Q$. By one-dimensional growth 
*Thin rectangles.* Let sh$(T)=1$. A filled rectangle of width or height 1 consists of points of $A$. $T$ is connected and has a site within $\sqrt2$ of $S$. By (M2) and (M3) all of $T$ becomes germs from $S$, so the closure is a r
*Two by two.* Let sh$(T)=$ lng$(T)=2$. As $T$ is filled, $A\cap T$ contains two opposite corners $u,v$ of $T$. Let $t\in T$, $w\in S$ have distance at most $\sqrt2$. If $t\in\{u,v\}$, then $t$ becomes a germ by (M3) and then the o
$\|u-w\|,\|v-w\|\le\sqrt5$, and by (11) all of $T$ becomes infected and then becomes germs by (M3). In both cases the closure is $Q$, a contradiction. This proves (9.0).

*Not double-local.
[... 4136 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T15:45:00

````
command:
cd /WORK; python3 - <<'E'
p='out/proof.md'; s=open(p).read()
a="Their bounds are for the sum over the larger family $\\mathcal D_0$. Their Section 4.3 bounds"
assert s.count(a)==1
s=s.replace(a,"We apply their bounds on $\\Omega(S,T)$ to the pairs with (9.0) only. These bounds use the dimensions of $S$ and $T$, and the sums over $T$ use the count of at most $4st$ positions, which holds under (9.0) by the remark above (or at most $\\Lambda^4$ positions, up to a constant, for the large $T$). In this way their Section 4.3 bounds")
open(p,'w').write(s)
E
(cd out; python3 -I verify.py > check_output.txt; echo "exit $?"; grep -c 'PASS' check_output.txt; grep -c BAD check_output.txt)
echo "- $(date -u '+%Y-%m-%d %H:%M') Section 9.1 now says for which pairs the borrowed sums are used. Final run of verify.py passes. Public issue search repeated, nothing posted. Verdict unchanged: candidate, full solution." >> out/log.md
grep -c ';' out/proof.md out/log.md; python3 -c "
import json;d=json.load(open('out/summary.json'));print(d['setup field'],'|',d['claim'],'|',len(d['notes']))"; ls out; du -sh out
````

### TOOL RESULT  2026-12-23T15:45:15

````
exit 0
7
0
out/proof.md:0
out/log.md:0
[setup value] | full solution | 8
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
176K	out
````

## ASSISTANT  2026-12-23T15:45:21

All seven review points are addressed, the main result is unchanged, and the checker passes all six claims in about 15 seconds. The issue check still shows nothing posted on this problem.

1. **Reliance on the preprint's internals:** `proof.md` now states the borrowed lower bound in full and says which step of the preprint's proof gives it. The inclusion and monotonicity behind Lemma 9.2 are written out as a new Lemma 9.2b.
2. **Strange rectangles:** the bound is now derived directly, with an explicit condition on the constant C₂.
3. **Strict side lengths:** this needed more than the two lines the reviewer suggested. The property doesn't follow from the preprint's definition: a 10×5 box below an 8×7 box is a counterexample. A new Lemma 9.2a proves what the argument needs.
4. **Local model (Theorem 2):** it is now marked as a secondary result with a shorter proof, in the proof, the README and `summary.json`.
5. **Sampling table:** it is now labelled weak evidence. At N = 64 the estimate is still about 0.09 below the predicted limit.
6. **Log times:** I corrected these from the session record. One entry can only be placed between 14:38 and 14:48, and the log says so.
7. **Second reading:** the README and `summary.json` now say that no specialist has read the proof, and that Proposition 5.1 and Lemma 9.2 most deserve a careful second look.

- **Preprint formula:** formula (11) of the preprint leaves out a condition that its own text states. The proof now spells out the reading it uses.
- **New tests:** the checker now also tests Lemmas 9.2a and 9.2b by brute force on random small configurations. My first version of the 9.2a test failed because it accepted rectangles that don't touch. I fixed the test; the lemma did not change.

The result still depends on estimates from the preprint arXiv:2612.27602 for the larger side lengths.

Done.
