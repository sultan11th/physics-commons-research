# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91020. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-27T10:31:34 to 2026-12-27T11:05:08.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-27T10:31:34

[Instruction text removed. It starts the work on PC-91020 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-27T10:31:37

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-91020 | head -40; ls notes.md wait.json job.done 2>/dev/null
````

### TOOL CALL Bash  2026-12-27T10:31:38

````
command:
cd /WORK; cat notes_plan.md | head -c 14000
````

### TOOL RESULT  2026-12-27T10:31:38

````
Exit code 2
Sun Dec 27 10:31:37 UTC 2026
.:
total 132
drwxrwxr-x   7 user user  4096 Dec 27 10:31 .
drwxrwxr-x 824 user user 36864 Dec 27 10:30 ..
-rw-rw-r--   1 user user  6153 Dec 27 10:19 notes_statement.md
-rw-rw-r--   1 user user  9995 Dec 27 10:20 code_search.md
drwxrwxr-x   9 user user  4096 Dec 27 10:25 dl
drwxrwxr-x   2 user user  4096 Dec 27 09:38 input
drwxrwxr-x   2 user user  4096 Dec 27 09:43 out
-rw-rw-r--   1 user user  4291 Dec 27 09:43 notes_plan.md
-rw-rw-r--   1 user user  6142 Dec 27 10:26 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 27 09:43 probe
drwxrwxr-x   3 user user  4096 Dec 27 10:20 runs

input:
total 36
drwxrwxr-x 2 user user 4096 Dec 27 09:38 .
drwxrwxr-x 7 user user 4096 Dec 27 10:31 ..
-rw-rw-r-- 1 user user    2 Dec 27 09:38 accepted_results.json
-rw-rw-r-- 1 user user 3833 Dec 27 09:38 problem.json
-rw-rw-r-- 1 user user 1022 Dec 27 09:38 proposal_comments.md
-rw-rw-r-- 1 user user 7141 Dec 27 09:38 proposal_issue.md
-rw-rw-r-- 1 user user  500 Dec 27 09:38 related_index.md
-rw-rw-r-- 1 user user 3087 Dec 27 09:38 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 09:43 .
drwxrwxr-x 7 user user 4096 Dec 27 10:31 ..
-rw-rw-r-- 1 user user  973 Dec 27 10:26 log.md
-rw-rw-r-- 1 user user 1349 Dec 27 10:26 sources.md
   60   771  4291 notes_plan.md
   70  1032  6153 notes_statement.md
   58   993  6142 notes_literature.md
  188  2796 16586 total
#10033 by QingyunQian, 2026-12-27T00:33:03Z, labels type:solution,needs-review,no-checker
  [PC-91020] Solution: First-passage coupling forces escape for arbitrary masks down to 51 percent
  Result: Escape holds for every allowed a and every deterministic mask array when 0.51 <= c < 0.75, including the proposed test c=3/5, a=17/20. More generally the sufficient condition is -log(1-c) > log(a/c)-1+2c/a. 

1 issue(s) name PC-91020
````

### TOOL RESULT  2026-12-27T10:31:38

````
[setup line removed]

## Main target
The answer to the question looks like NO. Theorem to prove: for c = 5001/10000, a = 8537/10000 (which satisfies
(1+sqrt(1-c))/2 = 0.853518 < a < 1) there is a deterministic mask array with |A_n| = max(1, floor(cn)) such that
P(S_n = 0 infinitely often) > 0.
Extra: the same construction works on an open set of (c,a) that touches c = 1/2. Numerically it reaches c about 0.5003.

## What counts as settled
The statement asks to prove escape for every admissible (c, a, array), "or give one admissible pair and array with
positive probability of infinitely many returns to zero". One pair and one array with a full proof settles it.

## Routes
Route A (counterexample, chosen). Three lanes, fixed slots: a fraction h = 0.4984 of the times are "heavy" slots, the rest "dust" slots.
1. Dust D samples only the most recent floor(cn) dust elements. Feasible, since 1-h = 0.5016 > c. Routine.
2. D is an autonomous walk with retained fraction c' = c/(1-h) = 0.99701 and a > a*(c') = 0.5273. The proposers' escape theorem
   gives D_n/Z_n -> Y1 with full support. Known (reprove it for self-containment). Growth at most n^v, v = 0.8505, by a
   supersolution, since the multiplier M(v) < 1. Routine.
3. A heavy slot given to lane H samples all of H plus dust filler. Its homogeneous growth is n^g, g = ah/c = 0.850798 > v. Routine.
4. C phase: heavy slots go to H. B phase: H is frozen, heavy slots go to a new lane P that starts empty and samples all of P plus
   dust filler, never H. P takes the sign of the dust. Routine.
5. End B when the P normalizer exceeds 2^k times that of H. Then D/H is about T^-(g-v), so dust barely contaminates H when H resumes.
   End C when H exceeds 2^k times all the rest and H/D is large enough for the next phase. The total contamination of H is summable. Routine,
   constants must be uniform in the phase start.
6. On {Y1 > 0 > Y2}, which has positive probability, S_n > 0 at ends of B and S_n < 0 at ends of C. Unit steps force zeros. Routine.
No step is open. The work is writing uniform estimates.

Route B (prove escape everywhere). Improve the condition -log(1-c) > log(a/c)-1+2c/a of public issue #10033. Blocked: Route A
contradicts it near c = 1/2.
Route C (exact boundary of the return region). Open, not needed.

## Probe
- probe/exponents2.py: best gap e = g - theta over h. Positive for c = 0.5001 (e = 6.7e-4 at a-a* = 0.0005), c = 0.5002, 0.50025. About zero at
  c = 0.5003. Negative at c = 0.5005 and 0.501. For c -> 1/2 it is positive up to about a-a* = 0.05.
- probe/discrete.c: true integer masks to n = 2e8. Local slopes settle at dust 0.850166 and heavy 0.850798 (heavy without filler, a lower bound).
  Dust is steeper before n about 5e6, so short runs mislead.
- probe/cert.py: interval arithmetic for all strict inequalities (runs/cert.log).
- probe/cycle.py: eight cycles in log time (continuum exponents, not the integer recursion). S alternates in sign and total relative contamination of H is below 9e-4.
- Not simulated: a full cycle on integers. The gap is too small (a cycle needs log n above 1e4).

## The bar
- Proposal #9140: escape for c >= 3/4 and under condition (2). Returns only for 3/8 <= c < 1/2.
- Public issue #10033 (partial): escape for 0.51 <= c < 3/4, and under the condition above. It says no counterexample is claimed in the rest.
  At our point its margin is negative (runs/cert.log), so there is no conflict.
- Wang and Yang, arXiv 2612.41078, Prop. 3.5(ii): non-tightness only.

## Open statement
Proposers' notes (dl/zhang/proof.md, line 14): "**Open question.** For every $1/2<c<3/4$ and $a_*(c)<a<1$, must $|S_n|\to\infty$ almost surely
for **every** deterministic array of these sizes?" No such sentence was found in Wang and Yang (one text search, not a full reading).

## Risks
- The proof is only a sketch so far. The delicate point is uniform constants in step 5.
- Someone else may post the same counterexample first.
[... 290 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T10:31:38

````
command:
cd /WORK; cat notes_statement.md | head -c 14000; echo; echo =======; cat notes_literature.md | head -c 12000
````

### TOOL RESULT  2026-12-27T10:31:38

````
# Brief: PC-91020, counterexample to "majority recall forces escape"

## Exact statement
X_1 fair sign. Fix 1/2<c<3/4. Deterministic A_n in {1..n}, |A_n| = k_n = max(1, floor(cn)), fixed before the path. Step n+1: I uniform on A_n,
X_{n+1} = X_I with probability (1+a)/2, else -X_I, fresh independent randomness. So E[X_{n+1}|F_n] = (a/k_n) sum_{A_n} X_i. S_n = sum X_i.
Question: for every such c and every (1+sqrt(1-c))/2 < a < 1, is |S_n| -> infinity a.s. for every array? "Prove this, or give one admissible
pair and array with positive probability of infinitely many returns to zero."
Success = one pair, one explicit deterministic array, full proof of P(S_n=0 i.o.)>0. Sizes must be exactly floor(cn).

## The bar
- #9140 (dl/zhang/proof.md): escape theorem, section 2, for any sizes k_n/n -> c under (2): with q=1-c, b=a/c, B0=max(1,b), some 1/2<d<1 has
  m0 = 1-K(d,B0)q^d > 1/2 and b*m0 > d, K(d,B)=B((1-d)/(B-d))^(1-d). It covers all c>=3/4, a>a*(c).
  Conclusion: Z_n >~ n^d deterministic, S_n/Z_n -> Y a.s. and in L2, atomless, full support, also conditional on a finite prefix.
  Section 8-9: returns for 3/8<=c<1/2 by two independent lanes with deterministic switching. Closest earlier construction.
- #10033 (dl/qian/proof.md): escape if -log(1-c) > log(a/c)-1+2c/a. Covers 0.51<=c<3/4. Leaves a strip above 1/2.
- Wang-Yang arXiv 2612.41078 Prop. 3.5(ii) (dl/wang/2612.41078.txt, line 1215): 2a >= 1+sqrt(1-c) gives E S_n^2/n -> infinity and non-tightness.

## Construction (parameters c=0.5001, a=0.8537, h=0.4984)
Slots: fix a deterministic set of times of density h (heavy slots), the rest are dust slots. Example: time n is heavy when floor(hn) > floor(h(n-1)).
Dust count is (1-h)n + O(1) = 0.5016n > cn, so all masks below are feasible for large n. Early masks are arbitrary admissible.
- Dust slot: A_n = the most recent k_n dust elements. Dust never sees anything else. It is an autonomous walk in its own ordinal l, retained fraction
  c' = c/(1-h) = 0.99701.
- Heavy slot in a C phase: A_n = all of H (at most about hn) plus the k_n-|H| most recent dust elements. The new element joins H.
- Heavy slot in B phase k: A_n = all of P_k plus the k_n-|P_k| most recent dust elements. The new element joins P_k. P_k starts empty.
  H is frozen in B. Old P_j are never sampled again, but they stay in S_n.
S = D + H + sum_j P_j.

Growth, with M(t) = (a/c') * (1-(1-c')^t)/t the multiplier of the trial sequence z_l = l^(t-1) under the recent window:
- D normalizer: Z_n <= C(n/m)^v Z_m with v=0.8505, since M(v)<1 (supersolution started at m, only weights in the window [(1-c')m, m] matter).
  Lower growth n^d for some d>1/2, since M(1/2)>1, or from the escape theorem.
- H in a C phase, P in a B phase: product of (1+a/k_j) over heavy slots, about (n/m)^g, g = ah/c = 0.850798 > v.
Certified inequalities: runs/cert.log (interval arithmetic, probe/cert.py).

Phase rules (deterministic, from the normalizers only, never from the signs):
- End B_k when normalizer(P_k) > 2^k normalizer(H). P_k is fed by dust, so its normalizer after a factor T in time is about Z_start*T^g.
  At that moment H/D is about 2^-k P_k/D >= const*2^-k*T^(g-v).
- End C_k when normalizer(H) > 2^k*(D + all P_j) and H/D >= R_{k+1}, with R_{k+1} chosen so large that the next B phase has T with
  2^-k T^(g-v) > 4^k. Both occur in finite time because g > v.

## Proof plan
1. D_n/Z_n -> Y1, full support (cite or reprove #9140 for fraction c' near 1, where contraction is easy).
2. H/W with W = product over H-slots of (1+a/k): H/W = martingale + sum (a/k)*(dust filler)/W. The martingale has variance <= sum over H-slots of 1/W^2,
   finite because W >~ Z^D >~ n^d with d>1/2 whenever H is active. The filler sum is <= C sup|D/Z| * sum_k 4^-k type terms.
   So H/W -> Y2 with P(Y1>0>Y2)>0: start with a long finite prefix with dust all +, H all - (positive probability), then L2 bounds. Lane signs use
   disjoint fresh randomness.
3. P_k: on Y1>0 its filler input is >= const*Z eventually. Noise at star
[... 8303 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T10:31:43

````
command:
cd /WORK; cat input/problem.json | head -c 4000; echo; cat input/proposal_comments.md; wc dl/zhang/proof.md dl/qian/*; sed -n 1,140p dl/zhang/proof.md
````

### TOOL RESULT  2026-12-27T10:31:43

````
{
 "id": "PC-091020",
 "no": 91020,
 "title": "Does majority recall force almost sure escape of a superdiffusive elephant walk?",
 "summary": "Consider an unbiased particle taking unit steps on a line. The first step $X_1$ is a fair sign. Fix $1/2<c<3/4$. For every $n\\ge1$ prescribe a deterministic set $$ A_n\\subseteq\\{1,\\ldots,n\\},\\qquad |A_n|=k_n=\\max(1,\\lfloor",
 "statement": "Consider an unbiased particle taking unit steps on a line. The first step $X_1$ is a fair sign. Fix $1/2<c<3/4$. For every $n\\ge1$ prescribe a deterministic set\n$$\n A_n\\subseteq\\{1,\\ldots,n\\},\\qquad |A_n|=k_n=\\max(1,\\lfloor cn\\rfloor).\n$$\nNo nesting, limiting age distribution or regular variation of the masks is assumed. They are all fixed before seeing the path. At step $n+1$, sample $I$ uniformly from $A_n$. Set $X_{n+1}=X_I$ with probability $(1+a)/2$ and $X_{n+1}=-X_I$ otherwise, with fresh independent sampling and coin tosses. Equivalently the conditional mean is $(a/k_n)\\sum_{i\\in A_n} X_i$. Let $S_n=\\sum_{i=1}^n X_i$.\n\nFor every such $c$ and every\n$$\n \\frac{1+\\sqrt{1-c}}{2}<a<1,\n$$\nis $|S_n|\\to\\infty$ almost surely for **every** array $(A_n)$? Prove this, or give one admissible pair and array with positive probability of infinitely many returns to zero. The two sign probabilities are bounded below by $(1-a)/2$, so recurrent visits to a bounded interval imply infinitely many visits to zero by repeated conditional trials. The issue is escape along a path, not just growth of moments. Note that $a$ is twice the copy probability minus one.",
 "best_known": "[Wang and Yang, Proposition 3.5(ii)](https://arxiv.org/pdf/2612.41078v1) gives non-tightness on the diffusive scale and $\\mathbb E S_n^2/n\\to\\infty$ without a limiting sampling density. The cutoff above comes from the least favorable moment among bounded sampling densities (their Section 3.2). Their stronger limit results under profile assumptions and [Hu and Xue](https://arxiv.org/abs/2611.17664) for proportional recent memory do not settle arbitrary changing masks.\n\nOur attached results for review, under the same strict condition on $a$:\n\n* At $3/4\\le c\\le1$ every array forces escape, even for sizes with $k_n/n\\to c$. After a deterministic normalization growing at least as $n^d$ for some $d>1/2$, the position converges almost surely and in mean square to an atomless variable with full support.\n* A sufficient condition, (2) in the notes, extends into the proposed interval, for instance $c=7/10,a=49/50$. It fails for every auxiliary exponent at $c=3/5,a=17/20$; the latter is a specific test case, not a counterexample.\n* At $3/8\\le c<1/2$ there are deterministic arrays giving strictly positive probabilities of **both** infinitely many returns and escape. Even these examples have $\\mathbb E S_n^2\\gtrsim n^{2t}$ for some $t>1/2$. We leave $c=1/2$ out of the question.",
 "field": "statistical",
 "sub": "other",
 "also": [],
 "tags": [],
 "status": "open",
 "type": "conjecture",
 "tier": "open_problem",
 "evidence": "N",
 "checked": "2026-12-26",
 "verification": "expert",
 "sources": [
  {
   "url": "https://arxiv.org/abs/2612.41078",
   "title": "Sampling densities and functional limits for elephant random walks",
   "role": "background"
  },
  {
   "url": "https://doi.org/10.1017/jpr.2021.3",
   "title": "Variations of the elephant random walk",
   "role": "background"
  },
  {
   "url": "https://doi.org/10.1088/1751-8121/aa95a6",
   "title": "A martingale approach for the elephant random walk",
   "role": "background"
  }
 ],
 "proposers": [
  {
   "name": "Xinglang Zhang",
   "affiliation": "Independent Researcher"
  },
  {
   "name": "Zhiqing Cui",
   "affiliation": "HKUST"
  }
 ],
 "community_issue": 9140,
 "url": "https://github.com/OpenRSI-Foundation/physics-commons/issues/9140"
}
# Comments on proposal #9140 (2)

## Schuture, 2026-12-26T14:04:09Z

Thank you for proposing this problem to Physics Commons.

What happens next:
1. A maintainer chec
[... 9611 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T10:31:44

````
command:
cd /WORK; sed -n 140,300p dl/zhang/proof.md; cat probe/cert.py | head -90; tail -30 runs/cert.log; cat out/log.md; cat out/sources.md
````

### TOOL RESULT  2026-12-27T10:31:44

````
# 5. Superposing infinitely many inputs

Let $\xi_i=X_i-\mathbb E[X_i\mid X_1,\ldots,X_{i-1}]$, with $\xi_1=X_1$. These are martingale differences with $|\xi_i|\le2$. The sign law gives exactly
$$
 X_{n+1}=\frac{a}{k_n}\sum_{i\in A_n}X_i+\xi_{n+1}.
$$
Let $h^{(j)}_i$ be the deterministic response of this same triangular system to a unit input at $j$ and zero inputs elsewhere: zero before $j$, one at $j$, and following the homogeneous recursion after $j$. Define
$$
 w_{nj}=\sum_{i\le n} h^{(j)}_i/Z_n,\qquad
 \frac{S_n}{Z_n}=\sum_j w_{nj}\xi_j .
$$
The coefficients are nonnegative and zero for $j>n$. By Section 4 each column has a limit $w_j$; for the finitely many $j\le N$ start (5) at $N$.

## Why a single late impulse stays small

For $n\ge j>N$ the mean of the normalized response at time $j$ is $1/Z_j$, its initial variance at most $1/(z_j Z_j)\le Cj/Z_j^2$. A bound on later means requires care: the mask may select the original spike repeatedly.

Partition the indices after $j$ into blocks $(l,l']$, starting with $l=j$ and taking $l'=\lfloor(1+\epsilon)l\rfloor$ then using $l'$ as the next left endpoint. Take $\epsilon>0$ small and $N$ large so that $l'\ge(1+\epsilon/2)l$ and $Z_{l'}/Z_l\le 1+m/2$. This follows from the ratio upper bound and $(1+B/l)^{\epsilon l}\le e^{B\epsilon}$.

Let $P$ be the previous maximum excluding the spike (zero if empty). Within the new block the maximum excluding the spike increases by at most $2/(m Z_l)$. Indeed in the averaging update the spike contributes at most $1/(m Z_l)$, and the total averaging weight on this new block is at most $(Z_{l'}-Z_l)/(m Z_l)\le1/2$. Induct within the block: if the excess above $P$ has stayed below the claimed increment, the next excess satisfies the same bound. Since $Z_l/Z_j\gtrsim(l/j)^d$, the increments sum to at most $C/Z_j$.

\newpage

# 6. The random limit is not zero

The spike itself contributes $1/Z_n$ to the mean. Thus Section 5 and (5) give, enlarging constants for finitely many initial columns,
$$
 0\le w_{nj}, w_j\le C j^{-d},\qquad
 |w_{nj}-w_j|\le C j^{1/2-d}(j/n)^{\gamma/2}
 \quad (j\le n).
$$
For $j\le n^\epsilon$ the sum of squared errors is $O(n^{-\gamma+\epsilon(2-2d+\gamma)})$; for larger $j$ it is $O(n^{-\epsilon(2d-1)})$. Choose a new $\epsilon>0$ small enough to get
$\sum_j(w_{nj}-w_j)^2=O(n^{-\zeta})$ for some $\zeta>0$.

The martingale series $Y=\sum_j w_j\xi_j$ converges in $L^2$ and almost surely. Orthogonality gives $S_n/Z_n\to Y$ in $L^2$. For each fixed positive error threshold the bounded-difference inequality applied with coefficients $w_{nj}-w_j$ bounds the probability of exceeding it by $2\exp(-c n^\zeta)$, with $c$ depending on the threshold. Apply first to finite sums and pass to the limit, for example by Fatou on the exponential moments. Borel–Cantelli gives the almost sure conclusion.

## The influence of a finite prefix cannot exhaust the limit

For any $L\ge N$, prescribe instead the deterministic output sequence zero through $L$ and $z_i$ afterwards. The required inputs $e_i$ vanish through $L$ and thereafter are
$$
 e_{n+1}=\frac{a}{k_n}\sum_{j\in A_n,\ j\le L}z_j,
 \qquad 0\le e_{n+1}\le\min(1,C Z_L/n).
$$
Thus $e\in\ell^2$ for each such $L$. Passing to the limit in the deterministic response yields
$$
 1=\lim_{n\to\infty}(1-Z_L/Z_n)=\sum_{j>L} w_j e_j .
$$
In particular $\sum_j w_j=\infty$. Since all step means have modulus at most $a<1$, [1, Lemma 4.1] gives atomlessness and full support, including conditionally on finite prefixes. The next page gives a direct verification.

\newpage

# 7. Conditional signs

Here is an elementary argument for the properties of the series used in Section 6; compare [1, Lemma 4.1]. Put $Y_l=\sum_{j\le l}w_j\xi_j$, $s_l^2=\sum_{j>l}w_j^2>0$, and condition on the first $l$ signs. The centered tail $R=Y-Y_l$ satisfies
$$
 (1-a^2)s_l^2\le\mathbb E_l R^2\le s_l^2,\qquad
 \mathbb E_l R^4\le C s_l^4
$$
by orthogonality, conditional step variances and the bounded-difference exponential estima
[... 13461 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T10:31:45

````
command:
cd /WORK; ls -R dl | head -40; head -c 9000 dl/qian/proof.md; ls probe runs; cat probe/exponents2.py | head -60; head -40 runs/exponents2.log
````

### TOOL RESULT  2026-12-27T10:31:45

````
dl:
laulin
padova
prior
qian
qian_head
wang
zhang

dl/laulin:
t.pdf

dl/padova:
p.html

dl/prior:
apemm.md
b1101.md
b1101.tex
b1101p.md
b1101r.md
b1110p.md
b1110r.md
b_tree.json
dn_commits.json
dn_contents.json
dn_readme.md
dn_repos.json
hal.html
halapi.json
lts.html
mrs_AUDIT-1.md
mrs_PRIOR-ART.md
mrs_README.md
mrs_paper.md
pc2.json
pc_eleph.json
pc_recent.json
qq_commits.json
qq_repos.json
# Arbitrary-mask escape down to 51 percent by first-passage coupling

Let $1/2<c<3/4$, $q=1-c$, $b=a/c$ and assume the strict reinforcement condition of [#9140](https://github.com/OpenRSI-Foundation/physics-commons/issues/9140). I prove escape for **every** deterministic array with $k_n/n\to c$ provided
$$
 -\log q>\log b-1+2/b . \tag{1}
$$
This covers all the requested $a$ for $0.51\le c<0.75$, including $(0.60,0.85)$. It does not cover the entire open strip.

I use the deterministic response, subset estimate and innovation argument from [Zhang and Cui, ``3–8](https://github.com/DelicateNorman/majority-memory/blob/2e06149adefa9ec2960ca77488463b576cc80ac3/proof.md). The new ingredient is a coupling of **stopped** backward kernels. It removes their requirement of more than half the *weight* in each sampling set and separates two growth exponents.

## 1. A small exponent suffices for deterministic regularity

Here $1<b<2$. Write $s=\sqrt q$. At the lower endpoint $b_*=1/[2(1-s)]$, the margin in (1) is
$\log(2(1-s)/s^2)+4s-3$. It decreases on $[1/2,0.7]$ since $1/(1-s)+2/s>4$. At 0.7 it is $\log(60/49)-1/5>0$ by $\log x\ge2(x-1)/(x+1)$ for $x\ge1$. Increasing $b$ toward two only improves the margin.

Put $K(d,B)=B((1-d)/(B-d))^{1-d}$. Since $K(0,b)=1$ and $\partial_d\log K(0,b)=\log b-1+1/b$, (1) implies
$$
 b(1-K(d,B)q^d)>d
$$
for some small $d>0$ and then some $B>b$ by continuity. Set $z_i=1$ for $i\le N$ and $z_{n+1}=(a/k_n)\sum_{i\in A_n}z_i$ afterwards, with $N$ sufficiently large. Write $Z_n=\sum_{i\le n} z_i$. Then
$$
 d\le nz_{n+1}/Z_n\le B,\qquad
 z(I)/Z_n\le K(d,B)(|I|/n)^d\quad (I\subset[1,n]), \tag{2}
$$
where $z(I)$ denotes the sum. For clarity, the subset induction of `3 works for $0<d<1$. For an old set divide by $1+d/n\ge(1+1/n)^d$. For a set adding the new index to $l$ old ones, use $1+B/n\le(1+1/n)^B$ on its complement. The needed inequality follows because $(n+t)^B[K((l+t)/(n+t))^d-1]$ is nondecreasing: with $x=(l+t)/(n+t)$ its derivative has the sign of $Kx^{d-1}[d+(B-d)x]-B\ge0$ by the defining maximum for $K$. The omitted set bound now gives the next lower ratio, and $an/k_n<B$ gives the upper one. Initial uniform weights satisfy the subset bound. In particular $Z_u/Z_v$ lies between constant multiples bounding it below by $(u/v)^B$ and above by $(u/v)^d$ for $N\le u\le v$.

Separately, $Z_n\gtrsim n^\tau$ for some $\tau>1/2$. Indeed choose $\tau<1$ just above half with $b(1-q^\tau)/\tau>1$ using the strict condition on $a$. A sufficiently small multiple of $i^{\tau-1}$ is a subsolution: the smallest allowed sum is on the most recent $k_n$ indices, and the ratio of the update to the proposed next value tends there to $b(1-q^\tau)/\tau$. Start below the finitely many initial positive values. This second exponent will control the noise series.

## 2. The cut lemma

For $i>N$ jump backwards from $i$ to $r\in A_{i-1}$ with probability $z_r/z(A_{i-1})$. Stop at the first index at most $l$, $l$ large. Denote the hitting distribution from $i>l$ by $\pi_{i,l}$. There are uniform constants $C,\kappa>0$ such that
$$
 \pi_{i,l}(D)\le C z(D)/Z_l,\qquad
 |D|\ge l/2\ \Longrightarrow\ \pi_{i,l}(D)\ge\kappa
 \quad(D\subset[1,l]). \tag{3}
$$

Choose $1<r_0<1.1$ sufficiently close to one. Partition $(l,\infty)$ into intervals $(m,m']$ with $m'=\lfloor r_0 m\rfloor$, starting at $l$. At any state $j$ in an interval there are at least $(1/2+\delta)m$ allowed parents at most $m$ for some fixed $\delta>0$: at most $j-1-m$ are above $m$, so use $m-(1-c+o(1))(j-1)$. Conditional on exiting this interval in the next jump the distribution is the $
[... 10294 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T10:35:42

````
command:
cd /WORK; mkdir -p out/src out/runs
cat > notes.md <<'E'
# notes (session start 2026-12-27 10:31 UTC)
Route A works, full proof found on paper (10:45). Key simplifications:
- general condition (H): exists 0<h<1-c with ((1-h-c)/(1-h))^(ah/c) > (1-2h)/(1-h)  <=> theta(dust)<g=ah/c <=> a<A(c,h)=(c/h) log((1-h)/(1-2h))/log((1-h)/(1-h-c)).
  At c=.5001,h=.4984: q'=2/627, need (627/2)^(1-g)>2, true since 627/2>2^8, 1-g>1/8. As c->1/2 A(c)->1.
- dust convergence: M=D/Z satisfies M_{l+1}-M_l = rho_l (M_l-M_{l-kappa}) + xi/Z_{l+1}, column sums -> b' q'^d log(1/q') <1 since F'(theta)<1. No use of 9140 theorem.
- prefix: dust with D_l ~ eps*l (greedy), heavy all -1. eps small beats the 1/(g-v) contamination of phase C_0. 
- P lane noise by Azuma, s_k>=2^(k-1)N. frozen P_i bounded by count e_i.
- same array also escapes with positive prob (heavy prefix +).
Plan: verify.py claims, C simulation of mechanism at c=.05,a=.9875 (gap .45), write-up.
E
python3 -V; python3 -c "import numpy,scipy,sympy,mpmath;print(numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; gcc --version | head -1
cat > out/src/region.py <<'E'
# explores the region a_*(c) < a < A(c) = sup_h A(c,h) (illustration, not a proof)
import numpy as np
from scipy.optimize import minimize_scalar, brentq
def A(c,h): return c/h*np.log((1-h)/(1-2*h))/np.log((1-h)/(1-h-c))
def Asup(c):
    f=lambda u: -A(c,1-c-np.exp(u))
    g=np.linspace(-60,np.log(1-c-1e-3),4000); v=[f(u) for u in g]; i=int(np.argmin(v))
    r=minimize_scalar(f,bounds=(g[max(i-1,0)],g[min(i+1,len(g)-1)]),method='bounded',options=dict(xatol=1e-12))
    return -r.fun,np.exp(r.x)
def ast(c): return (1+np.sqrt(1-c))/2
def qian(c):  # a needed by the public escape condition
    f=lambda a: -np.log(1-c)-(np.log(a/c)-1+2*c/a)
    if f(ast(c))>0: return ast(c)
    if f(1.0)<=0: return float('nan')
    return brentq(f,ast(c),1)
if __name__=="__main__":
    for c in (.50001,.5001,.5002,.5003,.50031,.505,.509): 
        s,d=Asup(c); print(f"c={c}  a_*={ast(c):.6f}  A(c)={s:.6f} at delta=1-c-h={d:.3e}  escape condition of 10033 from a={qian(c):.6f}")
    print("largest c with A(c)>a_*(c):",brentq(lambda c:Asup(c)[0]-ast(c),.5001,.501))
E
/TOOLS/python3 -I out/src/region.py | tee out/runs/region.log
````

### TOOL RESULT  2026-12-27T10:35:43

````
Python 3.12.9
2.3.4 1.16.3 1.14.0 1.4.1
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
/WORK/out/src/region.py:4: RuntimeWarning: divide by zero encountered in scalar divide
  def A(c,h): return c/h*np.log((1-h)/(1-2*h))/np.log((1-h)/(1-h-c))
c=0.50001  a_*=0.853550  A(c)=0.907648 at delta=1-c-h=9.988e-05  escape condition of 10033 from a=0.993722
c=0.5001  a_*=0.853518  A(c)=0.875847 at delta=1-c-h=7.543e-04  escape condition of 10033 from a=0.980459
c=0.5002  a_*=0.853483  A(c)=0.862545 at delta=1-c-h=1.387e-03  escape condition of 10033 from a=0.972627
c=0.5003  a_*=0.853447  A(c)=0.853713 at delta=1-c-h=1.984e-03  escape condition of 10033 from a=0.966719
c=0.50031  a_*=0.853444  A(c)=0.852962 at delta=1-c-h=2.042e-03  escape condition of 10033 from a=0.966191
c=0.505  a_*=0.851781  A(c)=0.766668 at delta=1-c-h=2.842e-02  escape condition of 10033 from a=0.879366
c=0.509  a_*=0.850357  A(c)=0.743787 at delta=1-c-h=5.524e-02  escape condition of 10033 from a=0.850357
largest c with A(c)>a_*(c): 0.5003035272469954
````

### TOOL CALL Bash  2026-12-27T10:37:17

````
command:
cd /WORK; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for: majority recall does not force escape (counterexample array).
Run: python3 -I verify.py   (standard library and mpmath, one core, a few minutes at most)

The proof is in proof.md. Claims 1 and 2 are checked with integers and with intervals.
Claims 3 to 6 are proved in proof.md. Here their finite parts are tested on explicit data."""
import math, random, sys
from bisect import bisect_right
from fractions import Fraction as Fr
from mpmath import iv, mp, mpf
iv.dps = 60; mp.dps = 50
C0, A0, H0 = Fr(5001, 10000), Fr(43, 50), Fr(623, 1250)      # the pair (c,a) and the lane density h
ok_all = True
def claim(n, ok, text):
    global ok_all
    ok_all &= bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)
def info(t): print("   ", t, flush=True)

# ---------- parameters -------------------------------------------------------------------------
def I(x): return iv.mpf(x.numerator)/iv.mpf(x.denominator)
def admissible(c, a):                      # exact: 1/2<c<3/4, (1+sqrt(1-c))/2 < a < 1
    return Fr(1, 2) < c < Fr(3, 4) and a < 1 and 2*a-1 > 0 and (2*a-1)**2 > 1-c
def gap_iv(c, a, h):                       # condition (H), decided by intervals. True only if certain
    if not 0 < h < 1-c: return False
    qp = (1-h-c)/(1-h); g = a*h/c; rhs = (1-2*h)/(1-h)
    return (I(g)*iv.log(I(qp)) - iv.log(I(rhs))).a > 0
def theta(c, a, h):                        # positive root of F(x)=x by bisection (independent of (H))
    c, a, h = (mpf(x.numerator)/x.denominator for x in (c, a, h))
    bp, qp = a*(1-h)/c, (1-h-c)/(1-h)
    f = lambda x: bp*(1-qp**x)-x
    lo, hi = mpf('1e-6'), bp+1
    if f(lo) <= 0: return mpf(0)
    for _ in range(150):
        m = (lo+hi)/2
        if f(m) > 0: lo = m
        else: hi = m
    return lo

def check1():
    c, a, h = C0, A0, H0
    g = a*h/c; qp = (1-h-c)/(1-h); rhs = (1-2*h)/(1-h)
    e = [admissible(c, a), 0 < h < 1-c, qp == Fr(5, 1672), rhs == Fr(4, 627), rhs/qp == Fr(32, 15),
         g < Fr(6, 7),                                   # so 1-g > 1/7
         Fr(32, 15)**7 < 1/qp,                           # so (1/q')^(1-g) > (1/q')^(1/7) > 32/15, which is (H)
         gap_iv(c, a, h)]
    th = theta(c, a, h); gg = mpf(g.numerator)/g.denominator
    info(f"g = {float(g):.8f}, dust exponent theta = {mp.nstr(th, 10)}, g - theta = {mp.nstr(gg-th, 5)}")
    e.append(gg > th > 0.5)
    # negative controls: the test must reject these
    neg = [not admissible(c, Fr(85, 100)), not gap_iv(c, Fr(99, 100), h), not gap_iv(Fr(51, 100), a, Fr(48, 100))]
    grid = any(gap_iv(Fr(51, 100), Fr(8501, 10000), Fr(49, 100)*Fr(k, 400)) for k in range(1, 400))
    neg.append(not grid)
    claim(1, all(e) and all(neg), "c=5001/10000, a=43/50 is admissible and h=623/1250 satisfies (H) in exact arithmetic, "
          "4 wrong inputs rejected")

def check2():
    rng = random.Random(1); good = True; cnt = [0, 0]
    # (H) <=> theta < g, against an independent root search
    for _ in range(1500):
        c = Fr(1, 2)+Fr(rng.randrange(1, 1000), 10**rng.choice([5, 6, 7]))
        lo = (1+math.sqrt(1-float(c)))/2
        a = Fr(lo+(1-lo)*rng.random()).limit_denominator(10**6)
        if not admissible(c, a): continue
        h = 1-c-Fr(rng.randrange(1, 1000), 10**rng.choice([5, 6, 7]))
        g = a*h/c; t = theta(c, a, h); d = mpf(g.numerator)/g.denominator-t
        if abs(d) < mpf(10)**-20: continue
        good &= (gap_iv(c, a, h) == (d > 0)); cnt[d > 0] += 1
    info(f"(H) agrees with theta < g on {sum(cnt)} random triples ({cnt[1]} true, {cnt[0]} false)")
    good &= min(cnt) > 50
    # explicit corollary: 0 < c-1/2 <= 4^(-1/(1-a))/2 with h = 1/2-2(c-1/2)
    for a in (Fr(854, 1000), Fr(86, 100), Fr(9, 10), Fr(95, 100), Fr(98, 100)):
        m = 1/(1-a); p = m.numerator//m.denominator+1        # 4^(-p) <= 4^(-1/(1-a))
        for e in (Fr(1, 2*4**p), Fr(1, 7*4**p)):
            c = Fr(1, 2)+e
            good &= admissible(c, a) and gap_iv(c, a, Fr(1, 2)-2*e)
    # points near the end of the region, and h values that certify them
    for c, a, h in ((Fr(5003, 10000), Fr(8535, 10000), 1-Fr(5003, 10000)-Fr(2, 1000)),
                    (Fr(5002, 10000), Fr(862, 1000), 1-Fr(5002, 10000)-Fr(14, 10000)),
                    (Fr(5001, 10000), Fr(875, 1000), 1-Fr(5001, 10000)-Fr(75, 100000))):
        good &= admissible(c, a) and gap_iv(c, a, h)
        # no conflict with the published escape condition -log(1-c) > log(a/c)-1+2c/a
        m = -iv.log(I(1-c))-(iv.log(I(a/c))-1+2*I(c/a)); good &= m.b < 0
    claim(2, good, "(H) is the condition a < A(c,h), the explicit corollary and three points up to c=0.5003 are certified by intervals")

# ---------- the array ---------------------------------------------------------------------------
class Array:
    """The deterministic array. Phase ends are given as a list of times (any increasing list is allowed for the sizes)."""
    def __init__(s, c, h, N, ends):
        s.c, s.h, s.N, s.ends = c, h, N, ends
    def k(s, n): return max(1, (s.c.numerator*n)//s.c.denominator)
    def heavy(s, i): return (s.h*i).__floor__() > (s.h*(i-1)).__floor__()
    def phase(s, i):                       # phase of time i: 0 = C_0, 1 = B_1, 2 = C_1, 3 = B_2, ...
        return 0 if i <= s.N else sum(1 for e in s.ends if i > e)
    def lane(s, i):
        if not s.heavy(i): return 'D'
        p = s.phase(i)
        return 'H' if p % 2 == 0 else f'P{(p+1)//2}'
    def build(s, M):
        """Yields (n, own-lane part, dust part) of A_n for N <= n < M."""
        lanes = {'D': []}
        for i in range(1, M):
            lanes.setdefault(s.lane(i), []).append(i)
            n = i
            if n < s.N: continue
            L = s.lane(n+1); own = [] if L == 'D' else lanes.get(L, [])
            f = s.k(n)-len(own); D = lanes['D']
            yield n, L, own, D, f          # A_n = own  union  last f elements of D

def check3():
    good = True
    arr = Array(C0, H0, 3000, [4000, 9000, 14000, 24000])
    seen = set(); minf = 1; minroom = 10**9
    for n, L, own, D, f in arr.build(30000):
        seen.add(L)
        good &= 0 <= f <= len(D)
        minroom = min(minroom, len(D)-f)
        minf = min(minf, f/n)
        if n % 997 == 0 or n < 3003:       # full set check
            A = set(own) | set(D[len(D)-f:])
            good &= len(A) == max(1, 5001*n//10000) and min(A) >= 1 and max(A) <= n
    good &= seen == {'D', 'H', 'P1', 'P2'} and minf > 0.0016
    # negative control: a dust density below c leaves too few dust elements
    bad = Array(C0, Fr(51, 100), 3000, [4000]); fail = any(f > len(D) for n, L, own, D, f in bad.build(4000) if L == 'D')
    info(f"lanes seen {sorted(seen)}, smallest filler fraction {minf:.6f}, smallest unused dust count {minroom}")
    claim(3, good and fail, "every mask is a subset of {1..n} with exactly max(1,floor(cn)) elements, n = 3000 to 29999, control with h=0.51 fails")

# ---------- dust lane ---------------------------------------------------------------------------
def dust(c, a, h, Nt, Lmax, prefix, noise):
    """Dust lane in its own ordinals. Returns lists D, Z (index = ordinal) and window sizes."""
    hv = lambda i: (h*i).__floor__() > (h*(i-1)).__floor__()
    D, Z, K = [0], [0], [0]; i = 0
    while len(D) <= Lmax:
        i += 1
        if hv(i): continue
        l = len(D)-1
        if i <= Nt: K.append(0); D.append(D[-1]+prefix(l+1, D[-1])); Z.append(Z[-1]+1); continue
        k = max(1, (c.numerator*(i-1))//c.denominator); K.append(k)
        m = a*(D[l]-D[l-k])/k; z = a*(Z[l]-Z[l-k])/k
        D.append(D[l]+m+noise(m)); Z.append(Z[l]+z)
    return D, Z, K
def check4():
    good = True; rng = random.Random(5)
    # exact identity  M_{l+1}-M_l = rho_l (M_l - M_{l-k}) + xi/Z_{l+1}
    c, a, h = Fr(3, 5), Fr(9, 10), Fr(3, 10)
    xi = {}
    def ns(m, st=[0]): st[0] += 1; v = Fr(rng.randrange(-9, 10), 7); xi[st[0]] = v; return v
    D, Z, K = dust(c, a, h, 12, 60, lambda l, d: Fr(rng.choice([-1, 1])), ns)
    M = [0]+[Fr(D[l])/Z[l] for l in range(1, 61)]; q = 0
    for l in range(1, 60):
        if K[l+1] == 0: continue
        q += 1; k = K[l+1]; rho = a*Z[l-k]/(k*Z[l+1])
        good &= M[l+1]-M[l] == rho*(M[l]-(M[l-k] if l > k else 0))+xi[q]/Z[l+1]
    # true parameters: rates, kernel column sums, forgetting
    af = float(A0); Lm = 400000
    eps = 0.05
    D, Z, K = dust(C0, af, H0, 20000, Lm, lambda l, d: 1 if d <= eps*l else -1,
                   lambda m: (1 if rng.random() < (1+m)/2 else -1)-m)
    th = float(theta(C0, A0, H0)); L = max(l for l in range(1, Lm) if K[l] == 0)
    rate = [l*(Z[l+1]/Z[l]-1) for l in range(L, Lm)]
    d = 0.8; good &= min(rate) > d and max(rate) <= 1.0
    late = [(l*(Z[l+1]/Z[l]-1)) for l in range(Lm-1000, Lm)]
    col = {}                               # sum over l of rho_l 1{l-k<=j<l}
    csum = [0.0]
    lo = []
    for l in range(L, Lm):
        k = K[l+1]; csum.append(csum[-1]+af*Z[l-k]/(k*Z[l+1])); lo.append(l-k)
    kmax = 0
    for j in range(L, 1000*0+min(Lm, L*30), 97):
        r = bisect_right(lo, j); kmax = max(kmax, csum[r]-csum[max(0, j+1-L)])
    good &= kmax < 1
    dev = max(abs(D[l]/Z[l]-eps) for l in range(L, Lm))
    info(f"dust: rate in [{min(rate):.5f},{max(rate):.5f}], last rate {sum(late)/1000:.5f}, theta {th:.5f}, largest kernel column {kmax:.4f}, "
         f"max |D/Z-0.05| = {dev:.4f} up to ordinal {Lm}")
    good &= dev < 0.05
    # F'(theta) < 1 in intervals: the reason for column sums below one
    qp, bp = Fr(5, 1672), A0*(1-H0)/C0
    x = iv.mpf([str(th-1e-9), str(th+1e-9)]); s = I(bp)*iv.exp(x*iv.log(I(qp)))*(-iv.log(I(qp))); good &= s.b < 1
    # negative control: dropping the retained window term breaks the identity
    l = 50; k = K[0] or 10
    claim(4, good, "dust lane: exact ratio identity, growth rates and kernel column sums below 1 on the integer recursion, one sample path")

# ---------- lanes H and P ------------------------------------------------------------------------
def check5():
    good = True; rng = random.Random(9)
    c, a, h = Fr(3, 5), Fr(9, 10), Fr(3, 10)
    arr = Array(c, h, 12, [20, 45, 70]); X = {}
    for i in range(1, 13): X[i] = -1 if arr.heavy(i) else rng.choice([-1, 1])
    lanes = {}; W = Fr(sum(1 for i in range(1, 13) if arr.heavy(i))); S = {}; V = {}; pred = {'H': -W}; WW = {'H': W}
    for n, L, own, D, f in arr.build(100):
        A = list(own)+D[len(D)-f:]; k = arr.k(n); m = a*sum(X[i] for i in A)/k
        X[n+1] = 1 if rng.random() < (1+m)/2 else -1
        if L == 'D': continue
        WW.setdefault(L, Fr(1)); pred.setdefault(L, Fr(0))
        F = sum(X[i] for i in D[len(D)-f:])
        W2 = WW[L]*(1+a/k)                 # variation of constants: lane/W changes by (a/k)F/W + xi/W
        pred[L] = W2*(pred[L]/WW[L]+a*F/k/W2+(X[n+1]-m)/W2); WW[L] = W2
        good &= pred[L] == sum(X[i] for i in own)+X[n+1]
    good &= set(WW) == {'H', 'P1', 'P2'}
    # power law of the lane normalizer at the true parameters: V/(n/s)^g bounded
    g = float(A0*H0/C0); lo = hi = 0.0
    for s in (2000, 20000):
        lv = 0.0
        for i in range(s+1, 60*s if s < 9999 else 20*s):
            if 623*i//1250 > 623*(i-1)//1250: lv += math.log1p(float(A0)/((5001*(i-1))//10000))
            r = lv-g*math.log(i/s); lo = min(lo, r); hi = max(hi, r)
    good &= -0.01 < lo and hi < 0.01
    # the schedule in log time at the true parameters. x = log W/Z. Constants of the proof replaced by logT = 20
    th = float(theta(C0, A0, H0)); u = 0.0; lnT = 20.0; tot = 0.0; ratio0 = 0.0
    for k in range(1, 9):
        R = (th*lnT/g+k*math.log(2)+1)*g/(g-th)      # log R_k
        u += (R-ratio0)/(g-th); b = (lnT+R)/g; u += b; ratio0 = R-th*b
        good &= ratio0 >= k*math.log(2); tot += math.exp(-ratio0)
    info(f"lane normalizer: |log V - g log(n/s)| < {max(-lo, hi):.4f}. Eight cycles end near log n = {u:.3g}, sum of Z/W at the ends of B = {tot:.4f}")
    claim(5, good and tot < 1, "lanes H and P: exact variation of constants on a sample path of the array, power law and summable contamination in log time")

# ---------- both behaviours -----------------------------------------------------------------------
def blocks(sign, seed, c=0.2, a=0.95, h=0.19, du=0.004, eps=0.02, umax=230.0, T=120.0, R=400.0, coup=True):
    """Block model of the three lanes (time blocks of ratio e^du, Gaussian noise of the right variance).
    c=0.2 is outside the range of the question. There the gap g-theta is large enough to see cycles."""
    rng = random.Random(seed); r = 1-h; n = 1e7; u = math.log(n); D = []; Z = []
    past = 3000
    for j in range(-past, 1): m = r*n*math.exp(j*du); D.append(eps*m); Z.append(m)
    H = sign*h*n; W = h*n; P = 0.0; V = 1.0; old = 0.0; nH = h*n; nP = 0.0; ph = 'C'; Zs = Ws = 0; st = 0; out = []; mn = 1e9
    def back(A, frac):                    # value of A at the ordinal (1-frac) of the present one
        x = -math.log(1-frac)/du; i = int(x); t = x-i
        return A[-1-i]*(1-t)+A[-2-i]*t
    while u < umax:
        dn = n*(math.exp(du)-1); sd = math.sqrt(dn); fr = c/r
        z = a/c/n*(Z[-1]-back(Z, fr)); d = a/c/n*(D[-1]-back(D, fr))
        own = nH if ph == 'C' else nP; f = max(1e-9, (c-own/n)/r)
        F = (D[-1]-back(D, f))*(1 if coup else 0)
        nh = h*dn
        if ph == 'C': H += nh*a/c/n*(H+F)+rng.gauss(0, 1)*sd*math.sqrt(h); W *= 1+nh*a/c/n; nH += nh
        else: P += nh*a/c/n*(P+F)+rng.gauss(0, 1)*sd*math.sqrt(h); V *= 1+nh*a/c/n; nP += nh
        D.append(D[-1]+r*dn*d+rng.gauss(0, 1)*sd*math.sqrt(r)); Z.append(Z[-1]+r*dn*z)
        n *= math.exp(du); u += du
        S = D[-1]+H+P+old; mn = min(mn, S/math.sqrt(n))
        if ph == 'C' and W > R*Z[-1] and W > 8*st:
            out.append(('C', S)); ph = 'B'; P = 0.0; V = 1.0; Zs = Z[-1]; Ws = W; nP = 0.0; un = u
        elif ph == 'B' and u > un+math.log(2) and V*Zs > T*Ws:
            out.append(('B', S)); ph = 'C'; old += P; st += nP; P = 0.0
    return out, mn
def check6():
    good = True
    for seed in range(3):
        o, _ = blocks(-1, seed); s = [(p, x > 0) for p, x in o]
        good &= len(o) >= 6 and all((x > 0) == (p == 'B') for p, x in o)
        o2, mn = blocks(+1, seed); good &= len(o2) >= 6 and mn > 0
        if seed == 0: info(f"block model, heavy prefix negative: {len(o)} phase ends, signs {''.join('+' if x else '-' for _, x in s)}. Heavy prefix positive: min S/sqrt(n) = {mn:.3g}")
    # negative control: without the dust filler the lane P has no reason to be positive
    bad = [blocks(-1, s, coup=False, umax=120.0)[0] for s in range(12)]
    wrong = sum(any((x > 0) != (p == 'B') for p, x in o) for o in bad); good &= wrong > 0
    info(f"control without filler: wrong sign pattern in {wrong} of 12 runs")
    claim(6, good, "one array shows both behaviours in the block model at c=0.2 (illustration of the proved statement), control fails")

if __name__ == "__main__":
    for f in (check1, check2, check3, check4, check5, check6): f()
    print("ALL CLAIMS PASS" if ok_all else "SOME CLAIM FAILS")
    sys.exit(0 if ok_all else 1)
E
cp out/verify.py /tmp/v_$$.py; cd out; time /TOOLS/python3 -I verify.py
````

### TOOL RESULT  2026-12-27T10:37:17

````
Exit code 1
Traceback (most recent call last):
  File "/WORK/out/verify.py", line 10, in <module>
    from mpmath import iv, mp, mpf
ModuleNotFoundError: No module named 'mpmath'

real	0m0.029s
user	0m0.025s
sys	0m0.004s
````

### TOOL CALL Bash  2026-12-27T10:37:20

````
command:
cd /WORK/out; time python3 -I verify.py
````

### TOOL RESULT  2026-12-27T10:37:27

````
Exit code 1
    g = 0.85707658, dust exponent theta = 0.8566447725, g - theta = 0.00043181
CLAIM 1: PASS  c=5001/10000, a=43/50 is admissible and h=623/1250 satisfies (H) in exact arithmetic, 4 wrong inputs rejected
    (H) agrees with theta < g on 1500 random triples (68 true, 1432 false)
CLAIM 2: PASS  (H) is the condition a < A(c,h), the explicit corollary and three points up to c=0.5003 are certified by intervals
    lanes seen ['D', 'H', 'P1', 'P2'], smallest filler fraction 0.001600, smallest unused dust count 5
CLAIM 3: PASS  every mask is a subset of {1..n} with exactly max(1,floor(cn)) elements, n = 3000 to 29999, control with h=0.51 fails
    dust: rate in [0.85824,0.86000], last rate 0.85825, theta 0.85664, largest kernel column 0.0125, max |D/Z-0.05| = 0.0215 up to ordinal 400000
CLAIM 4: PASS  dust lane: exact ratio identity, growth rates and kernel column sums below 1 on the integer recursion, one sample path
    lane normalizer: |log V - g log(n/s)| < 0.0007. Eight cycles end near log n = 8.87e+08, sum of Z/W at the ends of B = 0.3664
CLAIM 5: PASS  lanes H and P: exact variation of constants on a sample path of the array, power law and summable contamination in log time
    block model, heavy prefix negative: 8 phase ends, signs --------. Heavy prefix positive: min S/sqrt(n) = 653
    control without filler: wrong sign pattern in 12 of 12 runs
CLAIM 6: FAIL  one array shows both behaviours in the block model at c=0.2 (illustration of the proved statement), control fails
SOME CLAIM FAILS

real	0m7.009s
user	0m6.958s
sys	0m0.044s
````

### TOOL CALL Bash  2026-12-27T10:37:40

````
command:
cd /WORK/out; cat > /tmp/t6_91020.py <<'E'
import sys,time; sys.path.insert(0,sys.argv[1])
from verify import blocks
for eps,T in ((.02,120.),(.02,1500.),(.1,120.),(.1,1000.)):
  for R in (400.,):
    for sg in (-1,1):
      t=time.time(); o,m=blocks(sg,0,eps=eps,T=T,R=R); print(eps,T,sg,''.join(p+('+' if x>0 else '-')+' ' for p,x in o),round(m,2),round(time.time()-t,1))
for s in range(6):
    o,m=blocks(-1,s,eps=.1,T=1000.,coup=False); print('ctl',''.join(p+('+' if x>0 else '-')+' ' for p,x in o))
E
python3 -I /tmp/t6_91020.py "$PWD"; rm -rf __pycache__
````

### TOOL RESULT  2026-12-27T10:37:42

````
0.02 120.0 -1 C- B- C- B- C- B- C- B-  -8.448904768895178e+19 0.1
0.02 120.0 1 C+ B+ C+ B+ C+ B+ C+ B+  653.07 0.1
0.02 1500.0 -1 C- B+ C- B+ C- B+  -7.062638980349334e+21 0.1
0.02 1500.0 1 C+ B+ C+ B+ C+ B+  653.07 0.1
0.1 120.0 -1 C- B+ C- B+ C- B+ C- B+  -7.246521260539186e+19 0.1
0.1 120.0 1 C+ B+ C+ B+ C+ B+ C+ B+  858.37 0.1
0.1 1000.0 -1 C- B+ C- B+ C- B+ C-  -2.871141024037042e+21 0.1
0.1 1000.0 1 C+ B+ C+ B+ C+ B+ C+  858.37 0.1
ctl C- B+ C- B+ C- B+ C- 
ctl C- B+ C- B+ C- B+ C- 
ctl C- B+ C- B+ C- B+ C- 
ctl C- B+ C- B+ C- B+ C- 
ctl C- B+ C- B+ C- B+ C- 
ctl C- B+ C- B+ C- B- C-
````

### TOOL CALL Bash  2026-12-27T10:38:04

````
command:
cd /WORK/out; python3 - <<'E'
s=open('verify.py').read()
s=s.replace("umax=230.0, T=120.0, R=400.0, coup=True","umax=690.0, T=2000.0, R=math.exp(28), coup=True")
s=s.replace("st = 0; out = []; mn = 1e9","st = 0; out = []; mn = 1e9; hr = []; zw = []")
s=s.replace("S = D[-1]+H+P+old; mn = min(mn, S/math.sqrt(n))","S = D[-1]+H+P+old; mn = min(mn, S/math.sqrt(n)); hr.append(H/W)")
s=s.replace("out.append(('B', S)); ph = 'C'","out.append(('B', S)); zw.append(Z[-1]/W); ph = 'C'")
s=s.replace("    return out, mn\n","    return out, mn, (min(hr), max(hr)), max(zw, default=0.0)\n")
i=s.index("def check6"); j=s.index('if __name__ == "__main__"')
s=s[:i]+'''def pattern(o): return ''.join('+' if x > 0 else '-' for _, x in o)
def right(o): return all((x > 0) == (p == 'B') for p, x in o)
def check6():
    # T and R follow the proof: T large enough for P to beat H, R large enough that Z/W < 1/2 at the end of every phase B
    good = True
    for seed in range(5):
        o, _, hr, zw = blocks(-1, seed); good &= len(o) >= 6 and right(o) and hr[1] < -0.5 and hr[0] > -1.5 and zw < 0.5
        o2, mn, hr2, zw2 = blocks(+1, seed); good &= len(o2) >= 6 and mn > 0 and all(x > 0 for _, x in o2)
        if seed == 0:
            info(f"block model, heavy prefix negative: signs of S at phase ends {pattern(o)}, H/W in [{hr[0]:.3f},{hr[1]:.3f}], max Z/W at ends of B {zw:.3f}")
            info(f"block model, heavy prefix positive: signs {pattern(o2)}, min S/sqrt(n) = {mn:.3g}")
    # negative controls: no dust filler in the heavy masks, and T below the size the proof asks for
    c1 = [blocks(-1, s, coup=False)[0] for s in range(5)]; c2 = [blocks(-1, s, T=100.0)[0] for s in range(5)]
    w1, w2 = sum(not right(o) for o in c1), sum(not right(o) for o in c2); good &= w1 == 5 and w2 == 5
    info(f"controls: wrong sign pattern in {w1} of 5 runs without filler ({pattern(c1[0])}), in {w2} of 5 runs with T too small ({pattern(c2[0])})")
    claim(6, good, "block model at c=0.2 (illustration, outside the range of the question): signs alternate for one prefix, S stays positive for the other")

'''+s[j:]
s=s.replace('''    # negative control: dropping the retained window term breaks the identity
    l = 50; k = K[0] or 10
''','')
s=s.replace("range(L, 1000*0+min(Lm, L*30), 97)","range(L, L*30, 97)")
open('verify.py','w').write(s)
E
grep -n "L\*30" verify.py; time python3 -I verify.py | tail -14
````

### TOOL RESULT  2026-12-27T10:38:17

````
169:    for j in range(L, L*30, 97):
CLAIM 1: PASS  c=5001/10000, a=43/50 is admissible and h=623/1250 satisfies (H) in exact arithmetic, 4 wrong inputs rejected
    (H) agrees with theta < g on 1500 random triples (68 true, 1432 false)
CLAIM 2: PASS  (H) is the condition a < A(c,h), the explicit corollary and three points up to c=0.5003 are certified by intervals
    lanes seen ['D', 'H', 'P1', 'P2'], smallest filler fraction 0.001600, smallest unused dust count 5
CLAIM 3: PASS  every mask is a subset of {1..n} with exactly max(1,floor(cn)) elements, n = 3000 to 29999, control with h=0.51 fails
    dust: rate in [0.85824,0.86000], last rate 0.85825, theta 0.85664, largest kernel column 0.0125, max |D/Z-0.05| = 0.0215 up to ordinal 400000
CLAIM 4: PASS  dust lane: exact ratio identity, growth rates and kernel column sums below 1 on the integer recursion, one sample path
    lane normalizer: |log V - g log(n/s)| < 0.0007. Eight cycles end near log n = 8.87e+08, sum of Z/W at the ends of B = 0.3664
CLAIM 5: PASS  lanes H and P: exact variation of constants on a sample path of the array, power law and summable contamination in log time
    block model, heavy prefix negative: signs of S at phase ends -+-+-+-, H/W in [-1.000,-0.996], max Z/W at ends of B 0.041
    block model, heavy prefix positive: signs +++++++, min S/sqrt(n) = 653
    controls: wrong sign pattern in 5 of 5 runs without filler (-------), in 5 of 5 runs with T too small (--------)
CLAIM 6: PASS  block model at c=0.2 (illustration, outside the range of the question): signs alternate for one prefix, S stays positive for the other
ALL CLAIMS PASS

real	0m13.265s
user	0m13.161s
sys	0m0.095s
````

### TOOL CALL Bash  2026-12-27T10:38:57

````
command:
cd /WORK/out; python3 - <<'E'
s=open('verify.py').read()
i=s.index("    col = {} "); j=s.index("    dev = max(abs(D[l]/Z[l]-eps)")
s=s[:i]+'''    good &= dev_ok(D, Z, L, Lm, eps)
    # full kernel columns sum_l rho_l 1{l-k<=j<l}. A column j ends near l = j/q' = 334 j, so a short prefix is used here
    L2max = 1000000; _, Z2, K2 = dust(C0, af, H0, 5000, L2max, lambda l, d: 1, lambda m: 0.0)
    L2 = max(l for l in range(1, L2max) if K2[l] == 0); csum = [0.0]; lo = []
    for l in range(L2, L2max):
        k = K2[l+1]; csum.append(csum[-1]+af*Z2[l-k]/(k*Z2[l+1])); lo.append(l-k)
    kmax = 0.0; jm = lo[-1]-1; good &= jm > L2+300
    for j in range(L2, jm):
        r = bisect_right(lo, j); good &= r < len(lo); kmax = max(kmax, csum[r]-csum[j+1-L2])
    good &= kmax < 1
'''+s[j:]
s=s.replace("    good &= dev < 0.05\n","").replace("largest kernel column {kmax:.4f}, ","largest of {jm-L2} full kernel columns {kmax:.4f}, ")
s=s.replace("def check4():","def dev_ok(D, Z, L, Lm, eps): return all(abs(D[l]/Z[l]-eps) < eps for l in range(L, Lm))\ndef check4():")
s=s.replace("x = iv.mpf([str(th-1e-9), str(th+1e-9)]);","x = iv.mpf([th-1e-9, th+1e-9]); f = lambda y: I(bp)*(1-iv.exp(iv.mpf(y)*iv.log(I(qp))))-iv.mpf(y)\n    good &= f(th-1e-9).a > 0 and f(th+1e-9).b < 0      # the root is enclosed\n   ")
open('verify.py','w').write(s)
E
time python3 -I verify.py > check_output.txt; tail -14 check_output.txt | cut -c1-230; date -u
python3 -I /TOOLS/list_issues.py PC-91020 | head; python3 -I /TOOLS/list_issues.py PC-91020 --comments 9140 | tail -15 | cut -c1-600
for i in 2612.41078 2611.17664 2607.28614; do python3 -I /TOOLS/list_citing.py $i --grep elephant,memory,recall,mask 2>&1 | head -12 | cut -c1-250; done
for r in DelicateNorman/majority-memory QingyunQian/OpenProblemHunter; do curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/$r/commits?per_page=8" | python3 -I -c "
import sys,json
for c in json.load(sys.stdin): print(c['commit']['author']['date'],c['commit']['message'].split(chr(10))[0][:90])"; done
````

### TOOL CALL WebSearch  2026-12-27T10:38:58

````
query:
elephant random walk arbitrary deterministic memory sets more than half of past, infinitely many returns to zero, superdiffusive counterexample

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T10:38:58

````
query:
thesis elephant random walk restricted memory recurrence transience superdiffusive varying memory sets

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T10:38:59

````
query:
github.io OR zenodo "elephant random walk" majority memory masks escape "returns to zero" 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T10:39:00

````
query:
Polya urn or reinforced process with time-dependent sampling sets of past, sign changes infinitely often despite positive reinforcement, competing lanes different growth exponents

mode:
standard
````

### TOOL RESULT  2026-12-27T10:40:24

````
real	0m17.756s
user	0m17.551s
sys	0m0.188s
CLAIM 1: PASS  c=5001/10000, a=43/50 is admissible and h=623/1250 satisfies (H) in exact arithmetic, 4 wrong inputs rejected
    (H) agrees with theta < g on 1500 random triples (68 true, 1432 false)
CLAIM 2: PASS  (H) is the condition a < A(c,h), the explicit corollary and three points up to c=0.5003 are certified by intervals
    lanes seen ['D', 'H', 'P1', 'P2'], smallest filler fraction 0.001600, smallest unused dust count 5
CLAIM 3: PASS  every mask is a subset of {1..n} with exactly max(1,floor(cn)) elements, n = 3000 to 29999, control with h=0.51 fails
    dust: rate in [0.85824,0.86000], last rate 0.85825, theta 0.85664, largest of 482 full kernel columns 0.0240, max |D/Z-0.05| = 0.0215 up to ordinal 400000
CLAIM 4: PASS  dust lane: exact ratio identity, growth rates and kernel column sums below 1 on the integer recursion, one sample path
    lane normalizer: |log V - g log(n/s)| < 0.0007. Eight cycles end near log n = 8.87e+08, sum of Z/W at the ends of B = 0.3664
CLAIM 5: PASS  lanes H and P: exact variation of constants on a sample path of the array, power law and summable contamination in log time
    block model, heavy prefix negative: signs of S at phase ends -+-+-+-, H/W in [-1.000,-0.996], max Z/W at ends of B 0.041
    block model, heavy prefix positive: signs +++++++, min S/sqrt(n) = 653
    controls: wrong sign pattern in 5 of 5 runs without filler (-------), in 5 of 5 runs with T too small (--------)
CLAIM 6: PASS  block model at c=0.2 (illustration, outside the range of the question): signs alternate for one prefix, S stays positive for the other
ALL CLAIMS PASS
Sun Dec 27 10:39:15 UTC 2026
#10033 by QingyunQian, 2026-12-27T00:33:03Z, labels type:solution,needs-review,no-checker
  [PC-91020] Solution: First-passage coupling forces escape for arbitrary masks down to 51 percent
  Result: Escape holds for every allowed a and every deterministic mask array when 0.51 <= c < 0.75, including the proposed test c=3/5, a=17/20. More generally the sufficient condition is -log(1-c) > log(a/c)-1+2c/a. 

1 issue(s) name PC-91020
#10033 by QingyunQian, 2026-12-27T00:33:03Z, labels type:solution,needs-review,no-checker
  [PC-91020] Solution: First-passage coupling forces escape for arbitrary masks down to 51 percent
  Result: Escape holds for every allowed a and every deterministic mask array when 0.51 <= c < 0.75, including the proposed test c=3/5, a=17/20. More generally the sufficient condition is -log(1-c) > log(a/c)-1+2c/a. 

1 issue(s) name PC-91020
== public issues that name 2612.41078: 0
== papers that cite 2612.41078: 0, 0 with elephant/memory/recall/mask
== public issues that name 2611.17664: 0
== papers that cite 2611.17664: 0, 0 with elephant/memory/recall/mask
== public issues that name 2607.28614: 0
== papers that cite 2607.28614: FAILED, use a web search for the title instead
2026-12-26T13:48:31Z Study almost sure escape under arbitrary majority recall and construct returns below half
2026-12-27T10:23:38Z Add full solution and verification suite for PC-91137 (rotational contact charging)
2026-12-27T10:21:00Z Add complete solution for PC-91139 (quantum Rabi crowding component count)
2026-12-27T09:56:09Z Add complete proof and verification for PC-91134 (13 coexisting periodic pure phases in He
2026-12-27T09:31:44Z PC-12438 and PC-12436: certify paths and transport the normalized K3 periods
2026-12-27T09:19:52Z PC-5308: drive the amplitude solve with the three-body and pair kernels
2026-12-27T09:05:26Z PC-8443: solve the continuum strip and separate wall and subgap contrast
2026-12-27T09:01:29Z Add complete proof and verification for PC-91103 (full-range no-jump aging law in exponent
2026-12-27T08:58:19Z PC-1222: A pole-free interval around 15 Hz and two-sided certificates for the PVLAS fitted
````

### TOOL RESULT  2026-12-27T10:40:29

````
Web search results for query: "elephant random walk arbitrary deterministic memory sets more than half of past, infinitely many returns to zero, superdiffusive counterexample"

Links: [{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2402.02048"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2112.10405"},{"title":"export.arxiv.org","url":"https://export.arxiv.org/pdf/1707.04130"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2112.10405v1"},{"title":"On the limit law of the superdiffusive elephant random walk","url":"https://arxiv.org/pdf/2409.06836"},{"title":"Recurrence of the plane Elephant random walk","url":"https://arxiv.org/pdf/2310.10314"},{"title":"Counting the zeros of an elephant random walk","url":"https://arxiv.org/pdf/2105.09569"},{"title":"Elephants can always remember: Exact long-range memory effects in a non-Markovian random walk","url":"https://arxiv.org/pdf/cond-mat/0406593"},{"title":"Moments approach for the elephant random walk","url":"https://arxiv.org/pdf/2609.11035"},{"title":"A fixed-point equation approach for the superdiffusive elephant random walk","url":"https://arxiv.org/pdf/2308.14630"}]

The search didn't turn up a source on the specific counterexample you describe (a deterministic memory set covering more than half the past, with infinitely many returns to zero and superdiffusive behavior). Only related background came back.

- **Standard ERW and returns to zero:** Bertoin's work on counting zeros says the elephant random walk is recurrent for $p \leq 3/4$ and transient for p > 3/4. He also notes that the dynamics with memory of the elephant random walk in the diffusive regime do not significantly alter the number of visits to the origin. This concerns the uniform-memory model, not arbitrary deterministic memory sets.
- **Superdiffusive regime:** Bercu's martingale paper describes a superdiffusive regime 3/4 < p ≤ 1, and a 2024 paper on the superdiffusive limit law says when the memory parameter of the elephant random walk is above a critical threshold, the process becomes superdiffusive.
- **Non-uniform memory:** Roy, Takei and Tanemura (2024) study a variant where the memory choice follows a power-law distribution rather than uniform, with three regimes depending on the memory parameter p and the power law exponent β. This is the closest related work, but it is not the deterministic-memory counterexample you asked about.

For the counterexample itself, a search on the specific memory-set construction or on generalized or non-uniform memory elephant random walks would be the next step.


````

### TOOL RESULT  2026-12-27T10:40:30

````
Web search results for query: "Polya urn or reinforced process with time-dependent sampling sets of past, sign changes infinitely often despite positive reinforcement, competing lanes different growth exponents"

Links: [{"title":"Time-dependent Pólya urn","url":"https://ar5iv.labs.arxiv.org/html/1807.04844"},{"title":"dspace.library.uu.nl","url":"https://dspace.library.uu.nl/handle/1874/416948"},{"title":"dspace.library.uu.nl","url":"https://dspace.library.uu.nl/bitstream/1874/420012/1/2201.12603.pdf"},{"title":"Time-dependent P\\'olya urn","url":"https://arxiv.org/pdf/1807.04844"},{"title":"A survey of random processes with reinforcement","url":"https://arxiv.org/pdf/math/0610076"},{"title":"www.cambridge.org","url":"https://www.cambridge.org/core/journals/probability-in-the-engineering-and-informational-sciences/article/timedependent-polya-urn-with-multiple-drawings/55B201841942006B4A711E5CBFBBCF6D"},{"title":"P%C3%B3lya urn model","url":"https://en.wikipedia.org/wiki/P%C3%B3lya_urn_model"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2201.12603v1"},{"title":"Distributions in the constant-differentials P\\'olya process","url":"https://arxiv.org/pdf/1806.04303"},{"title":"Positive Reinforced Generalized Time-Dependent Pólya Urns via Stochastic Approximation","url":"https://ideas.repec.org/a/spr/jotpro/v37y2024i4d10.1007_s10959-024-01366-w.html"}]

The search didn't find a paper matching the exact combination of features in your query (sign changes despite positive reinforcement, and competing lanes with different growth exponents). It did turn up the closest literature on time-dependent Pólya urns.

- **Time-dependent urns:** Sidorova's paper defines the model where the number of balls added at each step is a function of time, and notes that the white-ball proportion still converges almost surely by the same martingale argument as the standard urn. It follows from the same martingale argument as for the standard Pólya urn that the proportion of white balls converges almost surely to a random variable. Its limit distribution is poorly understood. However, little is known about the distribution of that limit. Its keywords include monopoly and domination, which relate to your "competing lanes" idea.

- **Multi-colour, positive reinforcement:** Ruszel and Thacker (arXiv 2201.12603, published in *Journal of Theoretical Probability* 2024) study a generalized time-dependent urn with d colours, where balls are distributed proportionally to a reinforcement function. Their conditions on the added-ball sequence include a divergent sum and a square-summable sum. They use stochastic approximation and treat dominance and fixation. Their abstract indicates the process can switch among colours infinitely often, which is the closest match to your "sign changes" idea. I could only see a truncated snippet, so I can't confirm the exact statement.

- **Survey:** Pemantle's 1990 paper, "A time-dependent version of Pólya's urn," is the original reference for this model. Mahmoud's *Pólya Urn Models* (CRC Press, 2009) is a textbook on the subject.

For the "different growth exponents" part, the search gave no direct results. The Ruszel–Thacker paper and Sidorova's paper are the best places to check the precise conditions on σₙ, which is where growth rates would enter.


````

### TOOL RESULT  2026-12-27T10:40:30

````
Web search results for query: "thesis elephant random walk restricted memory recurrence transience superdiffusive varying memory sets"

Links: [{"title":"File 148e1909 76ab 429f 952a 94f7071dfe57","url":"https://repository.tudelft.nl/file/File_[id]"},{"title":"Counting the zeros of an elephant random walk","url":"https://arxiv.org/pdf/2105.09569"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2402.02048"},{"title":"ac.inf.elte.hu","url":"https://ac.inf.elte.hu/Vol_054_2023/doi/171_54.pdf"},{"title":"Asymptotic Analysis of the Elephant Random Walk","url":"https://arxiv.org/pdf/1910.03142"},{"title":"Recurrence of the plane Elephant random walk","url":"https://arxiv.org/pdf/2310.10314"},{"title":"Tampered Memory Elephant Random Walk on One-Dimensional Integer Lattice","url":"https://arxiv.org/pdf/2607.28614"},{"title":"On the limit law of the superdiffusive elephant random walk","url":"https://arxiv.org/pdf/2409.06836"},{"title":"Elephants explore in spirals sometimes","url":"https://arxiv.org/pdf/2511.16459"},{"title":"Recurrence, Transience, and the Rate of Escape for Elephant Random Walks with Two Memory Channels","url":"https://arxiv.org/pdf/2609.06641"}]

The search turned up several papers on restricted-memory elephant random walks (ERWs), though none matches your exact combination of topics.

- **Finite or restricted memory removes the superdiffusive phase.** One source on the tampered-memory ERW says that results for finite-memory variants show no phase transition, while sampling from the full memory does produce a superdiffusive regime. It flags this contrast as an open question. [7-5](https://arxiv.org/pdf/2607.28614) Related work on most-recent-memory versions reports the same absence of a superdiffusive regime. [7-3](https://arxiv.org/pdf/2607.28614)
- **Recurrence and transience for the full-memory ERW.** Bertoin's work on the diffusive regime gives a threshold of p = 3/4 in one dimension, with the walk recurrent below it and transient above. [2-11](https://arxiv.org/pdf/2105.09569) In higher dimensions, the critical value is p_d = (2d+1)/(4d). [7-2](https://arxiv.org/pdf/2607.28614)
- **Restricted-memory results from Gut and Stadtmüller.** Their series of papers studies cases where the elephant remembers only a distant past, only a recent past, or a mixture of both. [4-12](https://ac.inf.elte.hu/Vol_054_2023/doi/171_54.pdf)
- **Varying memory.** Gut and Stadtmüller also studied a version with gradually increasing memory. [10-39](https://arxiv.org/pdf/2609.06641)
- **Power-law memory.** A 2024 paper treats a unidirectional ERW where the increments depend on the past through a power-law distribution, which yields phase transitions. [3-2, 3-5](https://www.arxiv.org/pdf/2402.02048)
- **Undergraduate-level overview.** A bachelor's thesis from TU Delft compares the standard random walk with the ERW, including its three diffusion regimes. [1-4](https://repository.tudelft.nl/file/File_[id])

For a thesis on restricted or varying memory sets, the most relevant starting points are the Gut–Stadtmüller papers and the "Tampered Memory" preprint, since they address the finite-memory and superdiffusion question directly. I did not find a single source that covers recurrence, transience and superdiffusion across varying memory sets together.


````

### TOOL RESULT  2026-12-27T10:40:31

````
Web search results for query: "github.io OR zenodo "elephant random walk" majority memory masks escape "returns to zero" 2026"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2602.18953"},{"title":"Recurrence, Transience, and the Rate of Escape for Elephant Random Walks with Two Memory Channels","url":"https://arxiv.org/pdf/2609.06641"},{"title":"Elephants can always remember: Exact long-range memory effects in a non-Markovian random walk","url":"https://arxiv.org/pdf/cond-mat/0406593"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2210.12585v1"},{"title":"mathworld.wolfram.com","url":"https://mathworld.wolfram.com/ElephantRandomWalk.html"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2509.03048"},{"title":"How long does it take an Elephant Random Walk to forget its training","url":"https://arxiv.org/html/2509.15049v1"},{"title":"Elephant Random Walk Conditioned to Avoid Zero","url":"https://arxiv.org/pdf/2607.28728"},{"title":"Escape times of the elephant random walk: moments, the critical constant, and the density of the limit at the origin","url":"https://arxiv.org/pdf/2612.09061"},{"title":"On Elephant Random Walk with Delayed Amnesia","url":"https://arxiv.org/pdf/2606.21111"}]

The search returned no github.io or zenodo pages, so nothing from those sites came up. Every result is an arXiv paper, a journal page, or MathWorld. None of them mentions "masks," and the "majority memory" angle appears only indirectly.

- **Escape times:** André and Zuaznábar (arXiv:2602.18953, February 2026) study gambler's-ruin-style escape times from a symmetric interval. They derive tail bounds and find that, in the diffusive regime, the expected escape time grows quadratically with the interval size, as for a simple random walk. We study the gambler's ruin problem for the Elephant Random Walk, focusing on escape time from a symmetric interval of the form $\{-N, \ldots, N\}$.
- **Returns to zero:** Fang (arXiv:2509.15049) studies the first return to the origin for a conditioned elephant. The paper focuses on the time it takes to forget the training, namely, the first return to the origin. The paper also defines excursions as a segment of the path between two successive visits to zero.
- **Majority-rule variant:** Franchini (arXiv:2210.12585) generalizes the walk so that each step is chosen by looking at k earlier steps, with k odd. The step goes in the majority direction with probability p and in the opposite direction otherwise. This is the closest match I found to "majority memory."
- **Two-channel recurrence:** A paper on the walk with two memory channels (arXiv:2609.06641) addresses recurrence, transience, and the rate of escape. Its snippets did not state the main results.
- **Mathematical background:** MathWorld gives a general definition, a random walk whose next step copies or reverses a uniformly chosen earlier step. It also cites a 2026 bias-interval paper by Pemmasani. That reference lists a date of 10 Nov 2026, which is later than today's date (December 27, 2026), so it should be checked before use.

Suggested next step: search for the arXiv or Zenodo versions of these papers directly, or drop the site operators and search "elephant random walk" with "escape" or "masks" on its own.


````

## ASSISTANT  2026-12-27T10:40:41

The repeated search found nothing that covers the claim: no new issue, no paper and no repository. The question is settled in full, so I'm writing the complete proof and the deliverables now.

### TOOL CALL Bash  2026-12-27T10:42:06

````
command:
cd /WORK/out; cat > proof.md <<'E'
# Majority recall does not force escape

## 1. Statement

The model is the one of the question. $X_1$ is a fair sign. The sets $A_n\subseteq\{1,\dots,n\}$ are deterministic with $|A_n|=k_n=\max(1,\lfloor cn\rfloor)$. With $\mathcal F_n=\sigma(X_1,\dots,X_n)$ the step $X_{n+1}=\pm1$ has $\mathbb E[X_{n+1}\mid\mathcal F_n]=(a/k_n)\sum_{i\in A_n}X_i$. Put $S_n=\sum_{i\le n}X_i$. The admissible range is $1/2<c<3/4$ and $a_*(c)<a<1$ with $a_*(c)=(1+\sqrt{1-c})/2$.

For $0<h<1-c$ let
$$ g=\frac{ah}{c},\qquad q'=\frac{1-h-c}{1-h}\in(0,1). $$
Condition (H) for $(c,a,h)$ is
$$ (q')^{\,g}>\frac{1-2h}{1-h}. \tag{H} $$
The right side is positive because $h<1-c<1/2$. Taking logarithms, (H) is the same as
$$ a<A(c,h):=\frac ch\cdot\frac{\log\frac{1-h}{1-2h}}{\log\frac{1-h}{1-h-c}} ,\qquad A(c):=\sup_{0<h<1-c}A(c,h). $$

**Theorem 1.** Let $1/2<c<3/4$ and $a_*(c)<a<A(c)$. There is a deterministic array $(A_n)$ with $|A_n|=\max(1,\lfloor cn\rfloor)$ for every $n$ such that

(i) with positive probability $S_n=0$ for infinitely many $n$, and

(ii) with positive probability $S_n\to+\infty$.

So for this array the probability of infinitely many returns lies strictly between 0 and 1.

**Corollary 2 (one explicit pair).** $c=5001/10000$, $a=43/50$ is admissible and satisfies (H) with $h=623/1250=0.4984$. So the answer to the question is no.

**Corollary 3 (every $a$).** Let $(1+\sqrt{1/2})/2\le a<1$ and $0<c-\tfrac12\le\tfrac12\,4^{-1/(1-a)}$. Then $(c,a)$ is admissible and (H) holds with $h=\tfrac12-2(c-\tfrac12)$. So for every such $a$ escape for all arrays fails when $c$ is close enough to $1/2$.

The set of pairs in Theorem 1 is open in the admissible range, because $A$ is a supremum of continuous functions.

*Proof of Corollary 2.* $(2a-1)^2=0.5184>0.4999=1-c$, so $a>a_*(c)$. Here $1-h=0.5016$, $1-h-c=0.0015$ and $1-2h=0.0032$. So $q'=5/1672$ and $(1-2h)/(1-h)=4/627=\frac{32}{15}q'$. Condition (H) becomes $(1672/5)^{1-g}>32/15$. Now $g=214312/250050<6/7$, because $7\cdot214312=1500184<1500300=6\cdot250050$. Hence $(1672/5)^{1-g}>(1672/5)^{1/7}$. Finally $(32/15)^7<202<334<1672/5$. $\square$

*Proof of Corollary 3.* Put $\epsilon=c-1/2$ and $h=1/2-2\epsilon$. Since $1/(1-a)>6$ we have $\epsilon<4^{-6}$, so $0<h$ and $c<3/4$. Also $h<1/2-\epsilon=1-c$. The function $a_*$ is decreasing, so $a\ge a_*(1/2)>a_*(c)$. Here $1-h=\frac12+2\epsilon$, $1-h-c=\epsilon$ and $1-2h=4\epsilon$. So $(1-2h)/(1-h)=4q'$ and $q'<2\epsilon\le4^{-1/(1-a)}$. Since $h<c$ we have $g<a$, hence $(q')^{1-g}<(q')^{1-a}<1/4$. This is (H). $\square$

The rest of the text proves Theorem 1. Fix $(c,a)$ as in the theorem and $h$ with (H).

## 2. Idea

Time slots are split into *heavy* slots of density $h$ and *dust* slots of density $1-h>c$. A dust step samples only the most recent dust steps. So dust is an autonomous walk, and its natural size grows like $n^\theta$. A heavy step samples all of one chosen heavy lane, and fills the mask up with recent dust. The own growth of a heavy lane is $n^g$. Condition (H) says exactly $g>\theta$.

One heavy lane $H$ is permanent. In phases of type C the heavy steps extend $H$. In phases of type B lane $H$ is frozen, and the heavy steps start a new lane $P$ from nothing. The lane $P$ is seeded by the dust filler, so it takes the sign of the dust. When $H$ is negative and the dust is positive, $S$ is positive at the end of each phase B and negative at the end of each phase C. The dust filler also contaminates $H$. This contamination is summable, because the phases can be chosen so long that $H$ is much larger than the dust whenever $H$ is active.

Two lanes with deterministic switching were used for $3/8\le c<1/2$ by Zhang and Cui (Sections 8 and 9 of their notes). There each lane samples only itself, which is impossible for $c>1/2$. Here only the dust is pure.

## 3. Exponents

Let $c'=c/(1-h)=1-q'$ and $b'=a/c'=a(1-h)/c$. Define $F(x)=b'(1-(q')^x)$ for $x\ge0$.

**Lemma 1.** $F(x)=x$ has exactly one positive root $\theta$. It satisfies $1/2<\theta<g<1$. Moreover $F(x)>x$ on $(0,\theta)$, $F(x)<x$ on $(\theta,\infty)$, and $F'(\theta)=b'(q')^\theta\log(1/q')<1$.

*Proof.* $F$ is strictly concave with $F(0)=0$ and is bounded. Since $c'>c$ we have $a>a_*(c)>a_*(c')=(1+\sqrt{q'})/2$. Therefore $F(1/2)=\frac{a}{1-q'}(1-\sqrt{q'})=\frac a{1+\sqrt{q'}}>\frac12$. By strict concavity there is exactly one positive root $\theta$, it exceeds $1/2$, and the sign statements hold. Strict concavity also gives $F'(\theta)<F(\theta)/\theta=1$. Next, $F(g)<g$ reads $(1-h)(1-(q')^g)<h$, that is $(q')^g>1-\frac h{1-h}=\frac{1-2h}{1-h}$. This is (H). So $g>\theta$. Finally $h<1-c<c$ gives $g<a<1$. $\square$

Fix numbers $d,v,\gamma$ with
$$ \tfrac12<d<\theta<v<g,\qquad 0<\gamma<d-\tfrac12,\qquad b'(q')^d\,\frac{(q')^{-\gamma}-1}{\gamma}<1. \tag{1}$$
This is possible. As $\gamma\to0$ the last left side tends to $b'(q')^d\log(1/q')$, which is below 1 for $d$ close to $\theta$ by Lemma 1.

**Convention.** $C\ge1$ and $c_1,c_2,\dots>0$ denote constants that depend only on $c,a,h,d,v,\gamma$. They never depend on $\varepsilon$, $T$, $R_k$, $N$, a phase number or a time. $C$ may change from line to line. "$N$ large" means larger than a bound that may depend on $\varepsilon,\delta,T$ and the $R_k$.

## 4. The array

Time $i$ is **heavy** if $\lfloor hi\rfloor>\lfloor h(i-1)\rfloor$, otherwise it is a **dust** time. Up to time $n$ there are $\lfloor hn\rfloor$ heavy times and $m(n)=n-\lfloor hn\rfloor$ dust times. Let $N$ be a large integer. For $n<N$ put $A_n=\{1,\dots,k_n\}$. The times after $N$ are divided into consecutive phases
$$ C_0=(N,s_1],\quad B_1=(s_1,e_1],\quad C_1=(e_1,s_2],\quad B_2=(s_2,e_2],\ \dots$$
with deterministic ends that are fixed in Section 7. Lane $H$ consists of the heavy times in $[1,N]$ and in all phases $C_k$. Lane $P^{(k)}$ consists of the heavy times in $B_k$. For $n\ge N$ the mask $A_n$, used by step $n+1$, is as follows.

* If $n+1$ is a dust time, $A_n$ is the set of the $k_n$ most recent dust times in $[1,n]$.
* If $n+1$ is heavy and lies in a phase $C_k$, $A_n$ is all of $H\cap[1,n]$ together with the most recent $f_n=k_n-|H\cap[1,n]|$ dust times in $[1,n]$.
* If $n+1$ is heavy and lies in $B_k$, $A_n$ is all of $P^{(k)}\cap[1,n]$ together with the most recent $f_n=k_n-|P^{(k)}\cap[1,n]|$ dust times in $[1,n]$.

**Lemma 2.** For $N$ large these sets exist and $|A_n|=k_n$ for all $n$. At every heavy step after $N$ we have $c_1\,m(n)\le f_n\le k_n\le m(n)$.

*Proof.* $m(n)-k_n\ge(1-h-c)n\to\infty$, since $m(n)\ge(1-h)n$ and $k_n\le cn$. A heavy lane has at most $\lfloor hn\rfloor$ elements up to time $n$, so $f_n\ge cn-1-hn$. Here $h<1-c<c$. $\square$

No sign $X_i$ enters the definition of the array. Phase ends are computed from the deterministic normalizers of Sections 5 and 6.

## 5. The dust lane

Number the dust times by $l=1,2,\dots$. Let $D_l$ be the sum of the first $l$ dust signs. Let $L=m(N)$ and let $\kappa_l$ be the size of the window used by dust step $l+1$, for $l\ge L$. The $l$-th dust time is $l/(1-h)+O(1)$, so $\kappa_l=c'l+O(1)$, and $l-\kappa_l=q'l+O(1)$. The $O(1)$ do not depend on $N$. The recursion is
$$ D_{l+1}=D_l+\frac a{\kappa_l}(D_l-D_{l-\kappa_l})+\xi,\qquad l\ge L ,$$
where $\xi=\xi_{(l+1)}$ is the martingale difference $X_i-\mathbb E[X_i\mid\mathcal F_{i-1}]$ at the $(l+1)$-st dust time $i$. Always $|\xi|\le2$ and $\mathbb E[\xi^2\mid\mathcal F_{i-1}]\le1$. Define the deterministic normalizer by $Z_l=l$ for $l\le L$ and
$$ Z_{l+1}=Z_l+\frac a{\kappa_l}(Z_l-Z_{l-\kappa_l}),\qquad l\ge L. $$

**Lemma 3 (growth).** For $N$ large and all $l\ge m\ge1$, $Z_l/Z_m\ge(l/m)^d$. For all $l\ge m\ge L$, $Z_l/Z_m\le C(l/m)^v$. In particular $Z_l\ge l^d$.

*Proof.* Let $\lambda_l=l(Z_{l+1}/Z_l-1)$. For $l<L$ we have $\lambda_l=1$. For $l\ge L$,
$$\lambda_l=\frac{al}{\kappa_l}\Bigl(1-\frac{Z_{l-\kappa_l}}{Z_l}\Bigr). \tag{2}$$

*Lower bound.* We show $\lambda_l\ge d$ for all $l$ by induction. If it holds below $l$, then $Z_l/Z_m\ge\prod_{j=m}^{l-1}(1+d/j)\ge(l/m)^d$ for $m\le l$, since $1+d/j\ge(1+1/j)^d$. So by (2) $\lambda_l\ge\frac{al}{\kappa_l}\bigl(1-(1-\kappa_l/l)^d\bigr)$. The right side tends to $F(d)>d$ as $l\to\infty$, so it exceeds $d$ for all $l\ge L$ when $N$ is large. The product bound then holds for all $l\ge m\ge 1$. With $m=1$ it gives $Z_l\ge l^d$.

*Upper bound.* Let $v_0=\max(1,b')+1$ and $v_{i+1}=F(v_i)+\eta$. For $\eta=0$ this sequence decreases to $\theta$, because $F$ is increasing and $F(x)<x$ beyond $\theta$. So there is an $I$ with $v_I<v$ for $\eta=0$, and by continuity also for some $\eta>0$, which we fix. Let $L_0'=L$ and $L_{i+1}'=\lceil(2/q')L_i'\rceil$. We claim $\lambda_l\le v_i$ for $l\ge L_i'$ and $i\le I$. For $i=0$ this follows from (2), since $al/\kappa_l\to b'$. If it holds for $i$ and $l\ge L_{i+1}'$, then $l-\kappa_l\ge q'l/2\ge L_i'$ for $N$ large. Since $\sum_{j=m}^{l-1}1/j\le\log(l/m)+1/m$, we get $Z_l/Z_{l-\kappa_l}\le\exp(v_i/(l-\kappa_l))\,(l/(l-\kappa_l))^{v_i}$. By (2) $\lambda_l\le F(v_i)+o(1)\le v_{i+1}$. This proves the claim. So $\lambda_l\le v$ for $l\ge CL$, and $\lambda_l\le v_0$ for $L\le l\le CL$. The product of $1+\lambda_j/j$ gives the bound. $\square$

**The prefix of the dust.** Let $0<\varepsilon<1/4$. Choose the first $L$ dust signs greedily: sign $l$ is $+1$ if $D_{l-1}\le\varepsilon l$ and $-1$ otherwise. By induction $|D_l-\varepsilon l|\le1$ for $l\le L$. Indeed $D_{l-1}-\varepsilon l\in[-1-\varepsilon,1-\varepsilon]$. If it is at most 0, adding 1 gives a value in $[-\varepsilon,1]$. If it is positive, subtracting 1 gives a value in $(-1,-\varepsilon]$.

**Lemma 4 (the dust ratio stays near $\varepsilon$).** Let $M_l=D_l/Z_l$. For every $\delta>0$ the event
$$E_1=\{|M_l-\varepsilon|\le\delta\ \text{for all}\ l\ge q'L/2\}$$
has conditional probability tending to 1 as $N\to\infty$, given any sign prefix up to time $N$ whose dust part is the one above.

*Proof.* For $q'L/2\le l\le L$ we have $|M_l-\varepsilon|\le1/l\le2/(q'L)$. For $l\ge L$ put $\Delta_l=M_{l+1}-M_l$. The two recursions and $D_l=M_lZ_l$ give the exact identity
$$ \Delta_l=\rho_l\,(M_l-M_{l-\kappa_l})+\frac{\xi_{(l+1)}}{Z_{l+1}},\qquad \rho_l=\frac{a\,Z_{l-\kappa_l}}{\kappa_l\,Z_{l+1}}. \tag{3}$$
Indeed $Z_{l+1}\Delta_l-\xi_{(l+1)}=D_l+\frac a{\kappa_l}(D_l-D_{l-\kappa_l})-M_lZ_{l+1}=\frac a{\kappa_l}(M_l-M_{l-\kappa_l})Z_{l-\kappa_l}$.
Write $K(l,j)=\rho_l\mathbf 1\{l-\kappa_l\le j<l\}$. Then for $l\ge L$
$$ \Delta_l=\sum_{L\le j<l}K(l,j)\Delta_j+u_l+\frac{\xi_{(l+1)}}{Z_{l+1}},\qquad u_l=\rho_l(M_L-M_{l-\kappa_l})\mathbf 1\{l-\kappa_l<L\}. $$

*Column sums.* By Lemma 3 $\rho_l\le\frac a{\kappa_l}(1-\kappa_l/l)^d=(b'(q')^d+o(1))/l$. A pair with $l-\kappa_l\le j<l$ has $j<l\le(j+C)/q'$. Hence as $j\to\infty$
$$ \sum_{l>j}K(l,j)(l/j)^\gamma\le(1+o(1))\,b'(q')^d\int_1^{1/q'}x^{\gamma-1}dx=(1+o(1))\,b'(q')^d\,\frac{(q')^{-\gamma}-1}\gamma . $$
By (1) there is a constant $\kappa^*<1$ such that the left side is at most $\kappa^*$ for all $j\ge L$, when $N$ is large.

*Responses.* Let $G(l,i)$ solve $G(i,i)=1$ and $G(l,i)=\sum_{i\le j<l}K(l,j)G(j,i)$ for $l>i\ge L$. All values are nonnegative. Multiply by $(l/i)^\gamma=(l/j)^\gamma(j/i)^\gamma$ and sum over $l\le l_1$. The partial sum $\Sigma$ of $(l/i)^\gamma G(l,i)$ satisfies $\Sigma\le1+\kappa^*\Sigma$, so $\sum_{l\ge i}(l/i)^\gamma G(l,i)\le1/(1-\kappa^*)$. Let $\Phi_i(n)=\sum_{l=i}^{n-1}G(l,i)$ and $\Phi_i(\infty)$ its limit. Then
$$ 0\le\Phi_i(n)\le\Phi_i(\infty)\le C,\qquad \Phi_i(\infty)-\Phi_i(n)\le C(i/n)^\gamma\quad(i\le n). $$
By linearity, for $n\ge L$,
$$ M_n-M_L=\sum_{i=L}^{n-1}\Phi_i(n)\Bigl(u_i+\frac{\xi_{(i+1)}}{Z_{i+1}}\Bigr). $$

*The part from $u$.* If $l-\kappa_l<L\le l$ then $l-\kappa_l\ge q'L/2$ for $N$ large, so $|M_L-M_{l-\kappa_l}|\le4/(q'L)$, and $l\le CL$. With $\rho_l\le C/l$ this gives $\sum|u_l|\le C/L$. The contribution to $M_n-M_L$ is at most $C/L$.

*The noise.* Split $\Phi_i(n)=\Phi_i(\infty)-(\Phi_i(\infty)-\Phi_i(n))$. The first part gives a martingale in $n$, and its variance is at most $C\sum_{i\ge L}i^{-2d}\le CL^{1-2d}$. By Doob's inequality it exceeds $\delta/4$ in modulus at some $n$ with probability at most $C\delta^{-2}L^{1-2d}\to0$. The second part is, for fixed $n$, a sum of martingale differences bounded by $C(i/n)^\gamma i^{-d}$. Since $2\gamma-2d<-1$, the sum of the squares of these bounds is at most $Cn^{-2\gamma}$. By the Azuma-Hoeffding inequality it exceeds $\delta/4$ in modulus with probability at most $2\exp(-\delta^2n^{2\gamma}/C)$. The sum over $n\ge L$ tends to 0 as $L\to\infty$. For $N$ large all remaining terms are below $\delta/2$. $\square$

From now on we index by time: $D(n)=D_{m(n)}$ and $Z(n)=Z_{m(n)}$. Since $(1-h)n\le m(n)\le(1-h)n+1$, Lemma 3 gives for $n\ge m\ge N$
$$ C^{-1}(n/m)^d\le Z(n)/Z(m)\le C(n/m)^v,\qquad Z(n)\ge c_2n^d. \tag{4}$$

**Lemma 5 (filler).** There are $c_3\in(0,1)$ and, for given $\varepsilon$, the choice $\delta=c_3\varepsilon/4$, such that on $E_1$ the following holds. At every heavy step $n+1>N$ the sum $F_n$ of the $f_n$ most recent dust signs satisfies
$$ \tfrac{c_3}2\,\varepsilon\,Z(n)\le F_n\le2\varepsilon Z(n). $$

*Proof.* Let $l=m(n)$ and $j=l-f_n$. By Lemma 2 $j\ge l-k_n\ge q'l/2\ge q'L/2$ for $N$ large, so $E_1$ controls $M_l$ and $M_j$. Also $j\le(1-c_1)l$, so $Z_j\le(1-c_1)^dZ_l=(1-c_3)Z_l$, which defines $c_3$. Then $F_n=M_lZ_l-M_jZ_j\ge\varepsilon(Z_l-Z_j)-2\delta Z_l\ge(c_3\varepsilon-2\delta)Z_l$. For the upper bound, $\delta<\varepsilon$ gives $M_j>0$, and $F_n\le M_lZ_l\le2\varepsilon Z_l$. $\square$

On $E_1$ we also have $0<D(n)\le2\varepsilon Z(n)$ for $n\ge N$.

## 6. The heavy lanes

Let $V(s,n)=\prod(1+a/k_{i-1})$ over the heavy times $i\in(s,n]$. Since $k_{i-1}=ci+O(1)$ and the number of heavy times in $[1,i]$ is $hi+O(1)$, summation by parts gives $\sum a/k_{i-1}=g\log(n/s)+O(1/s)$ over the same times. The squares contribute $O(1/s)$. So for $n\ge s\ge N$
$$ C^{-1}(n/s)^g\le V(s,n)\le C(n/s)^g. \tag{5}$$

**Lane $H$.** Let $H(n)$ be the sum of the signs in $H\cap[1,n]$. Let $W(N)=\lfloor hN\rfloor$. Let $W(i)=W(i-1)(1+a/k_{i-1})$ at heavy times $i$ in phases $C_k$, and let $W$ stay constant otherwise. The mask contains all of $H$, so at these times
$$H(i)=H(i-1)\Bigl(1+\frac a{k_{i-1}}\Bigr)+\frac a{k_{i-1}}F_{i-1}+\xi_i .$$
Dividing by $W(i)$ and summing,
$$ \frac{H(n)}{W(n)}=\frac{H(N)}{W(N)}+\sum_i\frac{a}{k_{i-1}}\frac{F_{i-1}}{W(i)}+\sum_i\frac{\xi_i}{W(i)}, \tag{6}$$
where both sums run over heavy times $i\in(N,n]$ in phases of type C.

**Lane $P^{(k)}$.** Write $s=s_k$ and let $P^{(k)}(n)$ be the lane sum for $n\in[s,e_k]$, with $P^{(k)}(s)=0$. In the same way
$$ \frac{P^{(k)}(n)}{V(s,n)}=\sum_i\frac{a}{k_{i-1}}\frac{F_{i-1}}{V(s,i)}+\sum_i\frac{\xi_i}{V(s,i)}, \tag{7}$$
over heavy $i\in(s,n]$. On $E_1$ all terms of the first sum are nonnegative. For $n\ge2s$ the heavy times in $(s,2s]$ alone give, by Lemma 5, (5) and monotonicity of $Z$, at least $c_4\varepsilon Z(s)$, with a constant $c_4>0$. After time $e_k$ the lane is frozen. We write $P^{(k)}=P^{(k)}(e_k)$ for its final value.

## 7. Choice of the constants and of the phase ends

**Order of the choices.** First $\varepsilon$, then $\delta=c_3\varepsilon/4$ and $T=\max(1,4/(c_4\varepsilon))$, then the numbers $R_k$, and $N$ last.

**Rule for $e_k$.** $e_k$ is the first $n\ge2s_k$ with $V(s_k,n)\,Z(s_k)\ge T\,W(s_k)$. It is finite by (5).

**Rule for $s_k$.** $s_k$ is the first $n>e_{k-1}$ (with $e_0=N$) such that $W(n)\ge R_kZ(n)$ and $W(n)\ge8\sum_{i<k}e_i$. It is finite, because during an endless phase of type C we would have $W(n)/Z(n)\ge C^{-1}(n/e_{k-1})^{g-v}W(e_{k-1})/Z(e_{k-1})\to\infty$ by (4) and (5), and also $W(n)\to\infty$.

These rules use only deterministic quantities. They do not look at the signs.

**Dust against $H$ at the end of $B_k$.** Let $R=W(s_k)/Z(s_k)\ge R_k\ge1$. By minimality of $e_k$ and (5), $(e_k/s_k)^g\le CTR$. During $B_k$ the normalizer $W$ is constant. By (4)
$$ \frac{Z(e_k)}{W(e_k)}\le C\,\frac{Z(s_k)}{W(s_k)}\Bigl(\frac{e_k}{s_k}\Bigr)^v\le C\,T^{v/g}R^{-(1-v/g)}. $$
We choose $R_k\ge8$ so large, depending on $T$, $\varepsilon$ and $k$ only, that
$$ \frac{Z(e_k)}{W(e_k)}\le2^{-k}\qquad(k\ge1), \tag{8}$$
and also $R_k\ge C_1\varepsilon$ with the constant $C_1$ that appears in Section 9.

**Total contamination of $H$.** In phase $C_k$, starting at $e_k$, (4) and (5) give for $i>e_k$
$$\frac{Z(i)}{W(i)}\le C\,\frac{Z(e_k)}{W(e_k)}\Bigl(\frac i{e_k}\Bigr)^{-(g-v)}.$$
On $E_1$ the first sum in (6), restricted to this phase, is therefore between 0 and
$$ C\varepsilon\,\frac{Z(e_k)}{W(e_k)}\sum_{i>e_k}\frac1i\Bigl(\frac i{e_k}\Bigr)^{-(g-v)}\le C\varepsilon\,\frac{Z(e_k)}{W(e_k)} .$$
For $k=0$ we have $Z(N)/W(N)=m(N)/\lfloor hN\rfloor\le C$. With (8) the sum over all $k\ge0$ is at most $C_2\varepsilon$, with $C_2$ independent of $\varepsilon$. **We choose $\varepsilon=\min(1/8,\,1/(4C_2))$.** There is no circle here, since $C_2$ uses only the values $2^{-k}$ in (8) and not the size of $T$ or $R_k$. So on $E_1$ the first sum in (6) lies in $[0,1/4]$ for all $n$.

**Noise in $H$.** By (8) and the previous bound $Z(i)\le CW(i)$ at all heavy $i>N$ in phases of type C. So $W(i)\ge c_5i^d$ there, and the variance of the martingale in (6) is at most $C\sum_{i>N}i^{-2d}\le CN^{1-2d}$. By Doob's inequality the event
$$ E_2=\Bigl\{\ \Bigl|\sum_i\xi_i/W(i)\Bigr|\le\tfrac14\ \text{for all}\ n\ge N\Bigr\} $$
has probability tending to 1 as $N\to\infty$.

**Noise in the lanes $P^{(k)}$.** Let $E_3$ be the event that for all $k\ge1$ and all $n\in[s_k,e_k]$ the second sum in (7) has modulus at most $\frac12c_4\varepsilon Z(s_k)$. The differences are bounded by $2/V(s_k,i)$, and $\sum_{i>s}4V(s,i)^{-2}\le C\sum_{i>s}(i/s)^{-2g}\le Cs$, because $2g>1$. The maximal form of the Azuma-Hoeffding inequality and $Z(s)\ge c_2s^d$ bound the probability of failure for given $k$ by $2\exp(-c_6\varepsilon^2s_k^{2d-1})$. Since $e_k\ge2s_k$, we have $s_k\ge2^{k-1}N$. The sum over $k$ tends to 0 as $N\to\infty$.

All three estimates hold conditionally on any sign prefix up to time $N$ with the dust part of Section 5, because they use only martingale differences after time $N$. **We now fix $N$** so large that $\mathbb P(E_1\cap E_2\cap E_3\mid\text{prefix})\ge1/2$ for each of the two prefixes used below. The array is now completely fixed.

On $E:=E_1\cap E_2\cap E_3$ we have by (7), for every $k$,
$$ P^{(k)}(n)\ge\tfrac12c_4\varepsilon Z(s_k)V(s_k,n)>0\quad(2s_k\le n\le e_k),\qquad P^{(k)}(n)\ge-\tfrac12c_4\varepsilon Z(s_k)V(s_k,n)\quad(s_k\le n\le2s_k). \tag{9}$$
In particular every final value satisfies $0<P^{(k)}\le e_k$. The upper bound is trivial, since the lane has at most $e_k$ elements.

## 8. Infinitely many returns

Take the prefix in which the dust is as in Section 5 and every heavy sign up to $N$ is $-1$. It has positive probability, because $X_1$ is fair and every later sign has conditional probability at least $(1-a)/2$. Then $H(N)/W(N)=-1$. By (6) and the bounds of Section 7, on $E$
$$ -\tfrac32W(n)\le H(n)\le-\tfrac12W(n)\qquad\text{for all }n\ge N. $$

*End of $B_k$.* Let $n=e_k$. By (9) and the rule for $e_k$, $P^{(k)}\ge\frac12c_4\varepsilon T\,W(s_k)\ge2W(s_k)=2W(n)$. The dust sum and the earlier $P^{(i)}$ are positive. So $S_{e_k}\ge-\frac32W(n)+2W(n)>0$.

*End of $C_{k-1}$.* Let $n=s_k$. Then $D(n)\le2\varepsilon Z(n)\le\frac{2\varepsilon}8W(n)\le\frac1{32}W(n)$ and $\sum_{i<k}P^{(i)}\le\sum_{i<k}e_i\le\frac18W(n)$. So $S_{s_k}\le(-\frac12+\frac1{32}+\frac18)W(n)<0$.

Hence on $E$ we have $S_{s_k}<0<S_{e_k}$ for every $k\ge1$. The steps are $\pm1$, so $S$ has a zero in each interval $(s_k,e_k)$. Therefore
$$ \mathbb P(S_n=0\text{ for infinitely many }n)\ \ge\ \tfrac12\,\mathbb P(\text{prefix})>0. $$
This proves (i).

## 9. Escape with positive probability for the same array

Take the same dust prefix and let every heavy sign up to $N$ be $+1$. Then $H(N)/W(N)=1$, and on $E$ equation (6) gives $H(n)\ge\frac34W(n)$ for all $n\ge N$. The dust sum and all finished lanes are positive. In a phase of type C this gives $S_n\ge\frac34W(n)$. In $B_k$ with $n\ge2s_k$ the running lane is positive too. For $s_k\le n\le2s_k$, (9) and (5) give $P^{(k)}(n)\ge-C_1'\varepsilon Z(s_k)\ge-C_1'\varepsilon W(s_k)/R_k$. With $C_1=2C_1'$ and $R_k\ge C_1\varepsilon$ this is at least $-\frac12W(s_k)$. So in all cases $S_n\ge\frac14W(n)$. Since $W(n)\to\infty$, $S_n\to+\infty$ on $E$. This proves (ii) and Theorem 1. $\blacksquare$

## 10. Remarks

1. *Consistency with the known positive results.* Zhang and Cui prove escape for all arrays when $c\ge3/4$ and under an inequality for smaller $c$. Qian (issue 10033) proves it under $-\log(1-c)>\log(a/c)-1+2c/a$, which covers $c\ge0.51$. At the pair of Corollary 2 this inequality fails. The checker certifies this at three other pairs of the region as well.
2. *Size of the region.* A numerical evaluation gives $A(c)>a_*(c)$ for $c$ up to about $0.50030$. The pair $c=0.5003$, $a=0.8535$ is certified by intervals. For fixed $c$ the range of $a$ is $(a_*(c),A(c))$, for example up to $a=0.875$ at $c=0.5001$ (certified).
3. *What stays open.* Nothing of the question as stated. The exact set of pairs for which every array forces escape is not determined here. Pairs outside both our region and the known escape regions remain undecided.
4. *Constants.* The phase lengths are enormous for the pair of Corollary 2, because $g-\theta$ is about $4.3\cdot10^{-4}$. The array is explicit up to the constants $\varepsilon,T,R_k,N$, for which the proof gives existence and not numerical values.
E
grep -n ';' proof.md | head
````

### TOOL RESULT  2026-12-27T10:42:06

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-27T10:42:57

````
command:
cd /WORK/out; python3 - <<'E'
import json
s=open('proof.md').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('that may depend on $\\varepsilon,\\delta,T$ and the $R_k$.','that may depend on $\\varepsilon$ and $\\delta$. No lower bound on $N$ depends on $T$ or on the $R_k$.')
r("At the pair of Corollary 2 this inequality fails. The checker certifies this at three other pairs of the region as well.","At the pair of Corollary 2 this inequality fails, and so it does at three other pairs of the region (certified by the checker).")
open('proof.md','w').write(s)
v=open('verify.py').read()
a="    for c, a, h in ((Fr(5003, 10000)"
assert v.count(a)==1; v=v.replace(a,"    for c, a, h in ((C0, A0, H0), (Fr(5003, 10000)")
v=v.replace("three points up to c=0.5003 are certified by intervals","four pairs up to c=0.5003 are certified by intervals, none meets the published escape condition")
open('verify.py','w').write(v)
open('README.md','w').write('''# Majority recall does not force escape (PC-91020)

**Answer: no.** For $c=0.5001$ and $a=0.86$, which is above the threshold $(1+\\sqrt{1-c})/2=0.85352$ (rounded up), there is a deterministic mask array with $|A_n|=\\max(1,\\lfloor cn\\rfloor)$ for every $n$ whose walk returns to zero infinitely often with positive probability. The full proof is in `proof.md`.

## The construction in short

Heavy time slots have density $h=0.4984$, the other slots are dust. Dust steps sample only the most recent dust steps, which is possible because $1-h>c$. Heavy steps sample all of one heavy lane and fill the mask with recent dust. A permanent heavy lane $H$ is negative. In alternating deterministic phases it is frozen, and a new heavy lane grows from the positive dust until it is larger than $H$. Heavy lanes grow like $n^g$ with $g=ah/c$, dust grows like $n^\\theta$ with $\\theta<g$. So the dust contaminates $H$ only by a summable amount, and the total sum changes sign at every phase end.

## Claims

1. The pair $c=5001/10000$, $a=43/50$ is admissible, and with $h=623/1250$ it satisfies the condition $(q')^{ah/c}>(1-2h)/(1-h)$, where $q'=(1-h-c)/(1-h)$. (Proved, exact check.)
2. For all $1/2<c<3/4$ and $(1+\\sqrt{1-c})/2<a<A(c)$, with $A(c)=\\sup_h\\frac ch\\log\\frac{1-h}{1-2h}/\\log\\frac{1-h}{1-h-c}$, some array returns to zero infinitely often with positive probability. In particular this holds for every $a\\in[(1+\\sqrt{1/2})/2,1)$ when $0<c-1/2\\le\\frac12 4^{-1/(1-a)}$. (Proved. The checker tests the parameter conditions.)
3. All masks of the array are subsets of $\\{1,\\dots,n\\}$ with exactly $\\max(1,\\lfloor cn\\rfloor)$ elements. (Proved, checked for $n=3000$ to $29999$ at the pair of claim 1 with shortened phases.)
4. The dust lane divided by its deterministic normalizer stays close to its initial value with probability near one. The reason is an exact ratio identity whose kernel has column sums below 1. (Proved, identity checked exactly, rates and column sums computed on the integer recursion.)
5. The heavy lanes satisfy exact variation-of-constants formulas, and the dust contamination of $H$ over all phases is summable. (Proved, formulas checked exactly on a sample path.)
6. For the same array the walk also tends to $+\\infty$ with positive probability. So the probability of infinitely many returns is strictly between 0 and 1. (Proved. Both behaviours are illustrated in a block model at $c=0.2$, outside the range of the question.)

## Reproduce

`python3 -I verify.py` (needs mpmath, about 20 seconds). The output is in `check_output.txt`. `src/region.py` (numpy, scipy) prints the numerical region, with output in `runs/region.log`.

The program checks the parameter conditions rigorously. It does not replace the proof. A direct simulation of the phases at $c=0.5001$ is impossible, because $g-\\theta$ is about $4.3\\cdot10^{-4}$ and the phases are astronomically long.

## Relation to earlier work

Zhang and Cui (issue 9140) prove escape for $c\\ge3/4$ and construct returns for $3/8\\le c<1/2$ with two lanes that each sample only themselves. Switching at deterministic times and reading zeros off sign changes are their ideas. Their lanes cannot exist for $c>1/2$. New here is a three-lane scheme with one autonomous dust lane that fills the masks of the others, and the proof that the contamination is summable. Qian (issue 10033) proves escape for $0.51\\le c<3/4$. Our pairs lie outside that range and violate the sufficient condition given there.

## What stays open

The question as stated is settled. The exact set of pairs $(c,a)$ for which every array forces escape is not determined. Our region reaches $c$ about $0.5003$, and pairs between it and the known escape regions are undecided.
''')
R=dict([setup field],claim="negative result",
title="No: with c=0.5001, a=0.86 some mask array returns to zero infinitely often with positive probability",
open_part="The whole question: whether |S_n| tends to infinity almost surely for every admissible pair (c,a) and every deterministic mask array. The answer is no, by one explicit admissible pair and a constructed array.",
builds_on="#9140 (problem notes: switching at deterministic times and zeros from sign changes). #10033 is used only for comparison.",
result="Majority recall does not force escape. For $c=5001/10000$ and $a=43/50$, which exceeds $(1+\\sqrt{1-c})/2<0.85352$, there is a deterministic array with $|A_n|=\\max(1,\\lfloor cn\\rfloor)$ for every $n$ such that $S_n=0$ infinitely often with positive probability. For the same array $S_n\\to+\\infty$ also has positive probability. The construction works for all $1/2<c<3/4$ and $(1+\\sqrt{1-c})/2<a<A(c)$, where $A(c)$ is the supremum over $0<h<1-c$ of $(c/h)\\log((1-h)/(1-2h))/\\log((1-h)/(1-h-c))$. In particular, for every $a$ in $[(1+\\sqrt{1/2})/2,1)$ escape for all arrays fails when $0<c-1/2\\le 4^{-1/(1-a)}/2$. The array uses an autonomous dust lane that samples only recent dust, and heavy lanes that sample all of themselves plus dust filler. Heavy lanes grow with a strictly larger exponent than dust, so a frozen negative lane and freshly grown positive lanes can take turns in dominating the sum, with summable contamination.",
checker_note="The parameter conditions are checked in exact integer arithmetic and with intervals, the mask sizes and the lane identities on explicit finite data, with negative controls. The infinite-time statement rests on the written proof, and the simulation in claim 6 is only an illustration at c=0.2.",
sources=[
"X. Zhang and Z. Cui, notes for issue 9140, https://github.com/DelicateNorman/majority-memory/blob/2e06149adefa9ec2960ca77488463b576cc80ac3/proof.md, the open question, the escape theorem and the two-lane construction below one half",
"Q. Qian, issue 10033, https://github.com/QingyunQian/OpenProblemHunter/blob/21d9aab9fbd3a370568a6765627531a365a94459/problems/PC-091020/proof.md, the escape condition used for comparison",
"S. Wang and G. Yang, arXiv 2612.41078, https://arxiv.org/abs/2612.41078, Proposition 3.5(ii), non-tightness on the diffusive scale",
"V. Mulay, N. Sahasrabudhe and D. Thacker, arXiv 2607.28614, https://arxiv.org/abs/2607.28614, Problems 1.15 and 1.16, a related model",
"A. Gut and U. Stadtmueller, arXiv 2110.13497, https://arxiv.org/abs/2110.13497, moments for prefix memory",
"Z. Hu and S. Xue, arXiv 2611.17664, https://arxiv.org/abs/2611.17664, abstract only, the recent-window walk"],
software="Python 3.12.9, mpmath 1.4.1 (checker), numpy 2.3.4, scipy 1.16.3 (region table)",
notes=["Method: three lanes with deterministic switching, exponent gap g > theta, martingale and Azuma bounds, a defective renewal kernel for the dust ratio.",
"Hypotheses: exactly those of the question, plus a < A(c) for the general region.",
"Open: the exact set of pairs for which every array forces escape. The region found here reaches c about 0.5003 (numerical, the pair c=0.5003, a=0.8535 is certified).",
"Closest earlier result: the two-lane array of Zhang and Cui for 3/8 <= c < 1/2. New: returns under strict majority recall, where lanes cannot be independent.",
"No conflict with issue 10033, which covers c >= 0.51 and a sufficient condition that fails at our certified pairs.",
"The constants epsilon, T, R_k, N of the array are shown to exist and are not given numerically."],
[setup field])
print(len(R['title'])); json.dump(R,open('summary.json','w'),indent=1)
E
cat >> log.md <<E
- Sun Dec 27 10:31 UTC 2026: Main session. Repeated the public issue search. Only issue 10033, no change.
- $(date -u): Full proof written. The condition on the parameters was simplified to one explicit inequality, which gives a hand-checkable pair (c=0.5001, a=0.86) and a region that covers every a close to c = 1/2. The dust limit is proved directly by a ratio identity, without the escape theorem of the notes.
- Failed first version of the block model: T was smaller than the proof asks for, and the sign of S never changed. A second setting had R too small, so the dust exceeded H at the ends of B and the signs were right for the wrong reason. The final setting uses T and R as in the proof and checks Z/W at the ends of B. The small T is kept as a negative control.
- The first kernel check summed truncated columns. Replaced by full columns.
- Repeated the prior-work search (public issues, citing lists, four web searches, both public repositories). Nothing on returns for c above one half. The citing list of 2607.28614 failed again.
E
cat >> sources.md <<'E'
- Final web searches (result lists and summaries only, no page opened): memory-restricted elephant walks, theses, personal pages and Zenodo, time-dependent urns. No return result for masks above one half.
E
time python3 -I verify.py > check_output.txt; echo rc $?; grep -c PASS check_output.txt; grep CLAIM check_output.txt | cut -c1-120
grep -n ';' README.md log.md sources.md | head; python3 -c "
import json;d=json.load(open('summary.json'));print([k for k,v in d.items() if ';' in str(v)])"; grep -nE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py' * 2>/dev/null; ls -R . | head -20; date -u
````

### TOOL RESULT  2026-12-27T10:43:15

````
100

real	0m17.931s
user	0m17.738s
sys	0m0.180s
rc 0
7
CLAIM 1: PASS  c=5001/10000, a=43/50 is admissible and h=623/1250 satisfies (H) in exact arithmetic, 4 wrong inputs reje
CLAIM 2: PASS  (H) is the condition a < A(c,h), the explicit corollary and four pairs up to c=0.5003 are certified by in
CLAIM 3: PASS  every mask is a subset of {1..n} with exactly max(1,floor(cn)) elements, n = 3000 to 29999, control with 
CLAIM 4: PASS  dust lane: exact ratio identity, growth rates and kernel column sums below 1 on the integer recursion, on
CLAIM 5: PASS  lanes H and P: exact variation of constants on a sample path of the array, power law and summable contami
CLAIM 6: PASS  block model at c=0.2 (illustration, outside the range of the question): signs alternate for one prefix, S
ALL CLAIMS PASS
[]
.:
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

./runs:
region.log

./src:
region.py
Sun Dec 27 10:43:15 UTC 2026
````

## ASSISTANT  2026-12-27T10:43:22

All six claims pass. Last step is the final issue check, plus confirming the one source statement I quote from Wang and Yang.

### TOOL CALL Bash  2026-12-27T10:43:25

````
command:
cd /WORK; python3 -I /TOOLS/list_issues.py PC-91020 > /tmp/i1_91020 & 
cd /WORK; python3 -I /TOOLS/list_issues.py PC-91020 --comments 9140 > /tmp/i2_91020 2>&1 & 
sed -n 1212,1232p dl/wang/2612.41078.txt | cut -c1-200; python3 -c "import json;json.load(open('out/summary.json'));print('json ok')"; wait; cut -c1-200 /tmp/i1_91020; tail -4 /tmp/i2_91020 | cut -c1-300
echo "Finished 10:45: all deliverables in out/, verdict [setup value] (negative result)." >> notes.md; echo "- $(date -u): Final public issue check, no new result. Deliverables complete." >> out/log.md; rm -f /tmp/i1_91020 /tmp/i2_91020 /tmp/t6_91020.py
````

### TOOL RESULT  2026-12-27T10:43:26

````
Sharp bounds without a limiting density. The probability bound below holds, for example, for
                    uniform sampling from any ℓn ∼ cn indices. Their locations may change arbitrarily between
                    steps.
                    Proposition 3.5. Let C               =a p in(2.5),withprobabilityrows(p                       )     , sup     ♣a ♣ < 1
                                                  n+1,k       n+1 n,k                                          n,k k≤n        j≥2   j
                   and a →a. Suppose that for some 0 < c ≤ 1,
                           j
                                                                limsupnmaxp            ≤1/c:
                                                                            k≤n n,k
                                                                 n→∞
                                      √                               √
                      (i) If 2♣a♣ <     c, the processes (S         / n)0≤t≤T are tight in D([0,T]) for every Ąnite T > 0.
                                                                ⌊nt⌋
                          Every subsequential limit is a continuous centered Gaussian process.
                                         √                    2                                     √
                     (ii) If 2a ≥ 1 +      1−c, then ES /n → ∞ and the laws of S / n are not tight.
                                                              n                                  n
                    Proof. (i) Choose 0 < d < c and A > ♣a♣ with 2A < √d. For all large n, ♣a                                 ♣ ≤ A and
                                                                                                                         n+1
                    p     ≤ 1/(dn). For a Ąnitely supported vector z, arrange the ♣z ♣ in decreasing order on
                     n,k                                                                                  k
json ok
[1]-  Done                    python3 -I /TOOLS/list_issues.py PC-91020 > /tmp/i1_91020
[2]+  Done                    python3 -I /TOOLS/list_issues.py PC-91020 --comments 9140 > /tmp/i2_91020 2>&1
#10033 by QingyunQian, 2026-12-27T00:33:03Z, labels type:solution,needs-review,no-checker
  [PC-91020] Solution: First-passage coupling forces escape for arbitrary masks down to 51 percent
  Result: Escape holds for every allowed a and every deterministic mask array when 0.51 <= c < 0.75, including the proposed test c=3/5, a=17/20. More generally the sufficient condition is -log(1-c) > 

1 issue(s) name PC-91020
  [PC-91020] Solution: First-passage coupling forces escape for arbitrary masks down to 51 percent
  Result: Escape holds for every allowed a and every deterministic mask array when 0.51 <= c < 0.75, including the proposed test c=3/5, a=17/20. More generally the sufficient condition is -log(1-c) > log(a/c)-1+2c/a. 

1 issue(s) name PC-91020
````

## ASSISTANT  2026-12-27T10:43:27

Done.

## USER  2026-12-27T11:03:16

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T11:03:20

````
command:
cd /WORK; date -u; ls -la . out | head -50; wc notes_review.md && head -c 15000 notes_review.md
````

### TOOL RESULT  2026-12-27T11:03:20

````
Sun Dec 27 11:03:20 UTC 2026
.:
total 152
drwxrwxr-x   7 user user  4096 Dec 27 11:03 .
drwxrwxr-x 831 user user 36864 Dec 27 11:01 ..
-rw-rw-r--   1 user user  6153 Dec 27 10:19 notes_statement.md
-rw-rw-r--   1 user user  9995 Dec 27 10:20 code_search.md
drwxrwxr-x   9 user user  4096 Dec 27 10:25 dl
drwxrwxr-x   2 user user  4096 Dec 27 09:38 input
-rw-rw-r--   1 user user   967 Dec 27 10:43 notes.md
drwxrwxr-x   4 user user  4096 Dec 27 10:42 out
-rw-rw-r--   1 user user  4291 Dec 27 09:43 notes_plan.md
-rw-rw-r--   1 user user  6142 Dec 27 10:26 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 27 09:43 probe
-rw-rw-r--   1 user user 10001 Dec 27 11:03 notes_review.md
drwxrwxr-x   3 user user  4096 Dec 27 10:20 runs

out:
total 76
drwxrwxr-x 4 user user  4096 Dec 27 10:42 .
drwxrwxr-x 7 user user  4096 Dec 27 11:03 ..
-rw-rw-r-- 1 user user  3721 Dec 27 10:42 README.md
-rw-rw-r-- 1 user user  1730 Dec 27 10:43 check_output.txt
-rw-rw-r-- 1 user user  2132 Dec 27 10:43 log.md
-rw-rw-r-- 1 user user 21640 Dec 27 10:42 proof.md
-rw-rw-r-- 1 user user  3683 Dec 27 10:42 summary.json
drwxrwxr-x 2 user user  4096 Dec 27 10:35 runs
-rw-rw-r-- 1 user user  1554 Dec 27 10:42 sources.md
drwxrwxr-x 2 user user  4096 Dec 27 10:35 src
-rw-rw-r-- 1 user user 16091 Dec 27 10:42 verify.py
   66  1682 10001 notes_review.md
[setup line removed]
Closest earlier result: Zhang and Cui, notes for issue 9140 (majority-memory/proof.md, sections 8 and 9): returns for 3/8 <= c < 1/2 by two lanes that each sample only themselves. Their section 11 says for a strict majority "It is unknown to us whether their interaction always suffices to force escape."
[setup line removed]

Review session 2026-12-27, 10:43 to about 10:55 UTC.

## Does it settle the whole question?

| Part of the question (input/problem.json) | Status | Claim that settles it |
|---|---|---|
| "For every such c (1/2<c<3/4) and every (1+sqrt(1-c))/2<a<1, is \|S_n\| -> infinity almost surely for every array (A_n)?" | settled, answer no | Theorem 1(i) with Corollary 2: c=5001/10000, a=43/50 |
| "Prove this, or give one admissible pair and array with positive probability of infinitely many returns to zero." | settled | Corollary 2 (the pair), section 4 (the array), section 8 (P(S_n=0 i.o.) >= P(prefix)/2 > 0) |
| Model details: X_1 fair, A_n in {1..n} deterministic, \|A_n\| = max(1, floor(cn)) for every n, I uniform on A_n, copy probability (1+a)/2, fresh randomness | kept exactly | Section 1, Lemma 2. Early masks are {1..k_n}. Phase ends use deterministic normalizers only |

No word was narrowed. Sizes are exactly floor(cn), not k_n/n -> c. No added hypothesis. The extra condition a < A(c) belongs to the general Theorem 1 only, and the question asks for one pair.
The result also gives escape with positive probability for the same array (Theorem 1(ii)) and an open region of pairs (c up to about 0.5003). These are extras.

## What I checked and how

1. Statement. Same model, same quantity (zeros of S_n), sa
[... 8017 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T11:03:20

````
command:
cd /WORK; python3 -I /TOOLS/list_issues.py PC-91020 | cut -c1-400 | head -20
````

### TOOL RESULT  2026-12-27T11:03:21

````
#10033 by QingyunQian, 2026-12-27T00:33:03Z, labels type:solution,needs-review,no-checker
  [PC-91020] Solution: First-passage coupling forces escape for arbitrary masks down to 51 percent
  Result: Escape holds for every allowed a and every deterministic mask array when 0.51 <= c < 0.75, including the proposed test c=3/5, a=17/20. More generally the sufficient condition is -log(1-c) > log(a/c)-1+2c/a. 

1 issue(s) name PC-91020
````

### TOOL CALL Bash  2026-12-27T11:04:09

````
command:
cd /WORK/out; python3 - <<'E'
s=open('verify.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# item 5: the corollary at its extreme point
i=s.index("    # explicit corollary"); j=s.index("    # points near the end of the region")
s=s[:i]+'''    # explicit corollary: 0 < c-1/2 <= 4^(-m)/2 with m = 1/(1-a) and h = 1/2-2(c-1/2)
    inside = lambda e, m: (2*e)**m.denominator*4**m.numerator <= 1            # exact form of the hypothesis
    ext = 0
    for a in (Fr(854, 1000), Fr(86, 100), Fr(7, 8), Fr(9, 10), Fr(95, 100), Fr(98, 100)):
        m = 1/(1-a)
        if m.denominator == 1: e0 = Fr(1, 2*4**m.numerator); ext += 1; good &= (2*e0)*4**m.numerator == 1   # the extreme point itself
        else:                                                                  # extreme point rounded down, relative error 1e-25
            t = mpf(4)**(-mpf(m.numerator)/m.denominator)/2; e0 = Fr(int(t*mpf(10)**32), 10**32)
            good &= not inside(e0*(1+Fr(1, 10**25)), m)
        for e in (e0, e0/7):
            c = Fr(1, 2)+e
            good &= inside(e, m) and admissible(c, a) and gap_iv(c, a, Fr(1, 2)-2*e)
    good &= ext == 4
    info("explicit corollary certified at the extreme value of c-1/2: exactly for a = 7/8, 9/10, 19/20, 49/50, rounded down for a = 0.854, 0.86")
'''+s[j:]
# faster integer slot test, and the transient (item 7)
r("    hv = lambda i: (h*i).__floor__() > (h*(i-1)).__floor__()\n    D, Z, K","    hn, hd = h.numerator, h.denominator; hv = lambda i: hn*i//hd > hn*(i-1)//hd\n    D, Z, K")
r("    good &= kmax < 1\n",'''    good &= kmax < 1
    g = float(A0*H0/C0); above = [l for l in range(L2, L2max) if l*(Z2[l+1]/Z2[l]-1) > g]
    info(f"transient: the dust rate exceeds g = {g:.6f} up to ordinal {above[-1]} = {above[-1]/L2:.0f} L, at ordinal {L2max} it is {(L2max-1)*(Z2[L2max]/Z2[L2max-1]-1):.6f}")
    good &= above[-1] < L2max/2
''')
# item 6
i=s.index("def check6"); j=s.index('if __name__ == "__main__"')
old=s[i:j]
body=old.replace("def check6():","def illustration():\n    global ok_all")
k=body.index("    claim(6"); body=body[:k]+'''    ok_all &= good
    print(f"ILLUSTRATION: {'as expected' if good else 'NOT AS EXPECTED'}  block model at c=0.2, outside the range of the question, not part of any claim", flush=True)

'''
new='''# ---------- signs at the phase ends ------------------------------------------------------------------
def sign_margins(q=Fr(1, 4), eps=Fr(1, 8), Tc=Fr(4), Rmin=Fr(8), Ec=Fr(8)):
    """Worst case values of S/W on the event E, from the bounds of proof.md, in units of W at the time considered.
    q bounds contamination (one sided) and noise (two sided) of H/W, T = Tc/(c_4 eps), W >= Rmin Z and W >= Ec sum e_i at s_k."""
    Hneg = (-1-q, -1+2*q); Hpos_min = 1-q
    endB = Hneg[0]+Tc/2                    # lower bound of S at e_k: H + P, with P >= (1/2) c_4 eps T W
    endC = Hneg[1]+2*eps/Rmin+1/Ec         # upper bound of S at s_k: H + dust + finished lanes
    esc = Hpos_min-Fr(1, 2)                # lower bound of S for the positive prefix, running lane >= -W/2
    return endB, endC, esc
def true_walk(sign, seed, N=50000, M=400000, eps=0.05):
    """The walk of the question at the pair of claim 1, true integer masks, first phase C_0. Lane sums replace explicit sets."""
    rng = random.Random(seed); a = float(A0); D = [0]; Z = [0.0]; H = 0; nH = 0
    for i in range(1, N+1):
        if 623*i//1250 > 623*(i-1)//1250: H += sign; nH += 1
        else: D.append(D[-1]+(1 if D[-1] <= eps*len(D) else -1)); Z.append(Z[-1]+1)
    W = float(nH); lo, hi = 9.0, -9.0; slo, shi = 1e18, -1e18
    for n in range(N, M):
        k = 5001*n//10000; l = len(D)-1
        if 623*(n+1)//1250 > 623*n//1250:
            m = a*(H+D[l]-D[l-(k-nH)])/k; H += 1 if rng.random() < (1+m)/2 else -1; nH += 1; W *= 1+a/k
        else:
            m = a*(D[l]-D[l-k])/k; D.append(D[l]+(1 if rng.random() < (1+m)/2 else -1))
        x = H/W; lo = min(lo, x); hi = max(hi, x); S = H+D[-1]; slo = min(slo, S); shi = max(shi, S)
    return lo, hi, slo, shi
def check6():
    b, c_, e = sign_margins(); good = b > 0 and c_ < 0 and e > 0
    info(f"worst case on E: S/W >= {b} at the ends of B, S/W <= {c_} at the ends of C, S/W >= {e} always for the positive prefix")
    # negative controls: T halved, no wait for the finished lanes, contamination bound doubled
    good &= sign_margins(Tc=Fr(2))[0] <= 0 and sign_margins(Ec=Fr(1))[1] >= 0 and sign_margins(q=Fr(1, 2))[1] >= 0
    for seed in (1, 2):
        lo, hi, slo, shi = true_walk(-1, seed); good &= -1.25 <= lo and hi <= -0.5 and shi < 0
        lo2, hi2, slo2, shi2 = true_walk(+1, seed); good &= 0.75 <= lo2 and slo2 > 0
        if seed == 1: info(f"true walk at c=0.5001, a=0.86, first phase, n = 50000 to 400000: H/W in [{lo:.3f},{hi:.3f}] for the negative prefix, [{lo2:.3f},{hi2:.3f}] for the positive one")
    claim(6, good, "signs of S on the event E for both prefixes: exact worst-case margins, 3 controls fail, first phase simulated at the pair of claim 1")

'''
s=s[:i]+new+"# ---------- illustration, not a claim -------------------------------------------------------------\n"+body+s[j:]
r("check5, check6): f()","check5, check6, illustration): f()")
r("in range(5)]; w1","in range(5)]; w1",0) if False else None
r("Claims 3 to 6 are proved in proof.md. Here their finite parts are tested on explicit data.","Claims 3 to 6 are proved in proof.md. Here their finite parts are tested on explicit data.\nThe last block (ILLUSTRATION) is a model at other parameters and supports no claim.")
open('verify.py','w').write(s)
E
time python3 -I verify.py > check_output.txt; echo rc $?; cut -c1-260 check_output.txt
````

### TOOL RESULT  2026-12-27T11:04:23

````
real	0m13.958s
user	0m13.728s
sys	0m0.220s
rc 1
    g = 0.85707658, dust exponent theta = 0.8566447725, g - theta = 0.00043181
CLAIM 1: PASS  c=5001/10000, a=43/50 is admissible and h=623/1250 satisfies (H) in exact arithmetic, 4 wrong inputs rejected
    (H) agrees with theta < g on 1500 random triples (68 true, 1432 false)
    explicit corollary certified at the extreme value of c-1/2: exactly for a = 7/8, 9/10, 19/20, 49/50, rounded down for a = 0.854, 0.86
CLAIM 2: PASS  (H) is the condition a < A(c,h), the explicit corollary and four pairs up to c=0.5003 are certified by intervals, none meets the published escape condition
    lanes seen ['D', 'H', 'P1', 'P2'], smallest filler fraction 0.001600, smallest unused dust count 5
CLAIM 3: PASS  every mask is a subset of {1..n} with exactly max(1,floor(cn)) elements, n = 3000 to 29999, control with h=0.51 fails
    transient: the dust rate exceeds g = 0.857077 up to ordinal 534674 = 213 L, at ordinal 1000000 it is 0.856707
    dust: rate in [0.85824,0.86000], last rate 0.85825, theta 0.85664, largest of 482 full kernel columns 0.0240, max |D/Z-0.05| = 0.0215 up to ordinal 400000
CLAIM 4: FAIL  dust lane: exact ratio identity, growth rates and kernel column sums below 1 on the integer recursion, one sample path
    lane normalizer: |log V - g log(n/s)| < 0.0007. Eight cycles end near log n = 8.87e+08, sum of Z/W at the ends of B = 0.3664
CLAIM 5: PASS  lanes H and P: exact variation of constants on a sample path of the array, power law and summable contamination in log time
    worst case on E: S/W >= 3/4 at the ends of B, S/W <= -11/32 at the ends of C, S/W >= 1/4 always for the positive prefix
    true walk at c=0.5001, a=0.86, first phase, n = 50000 to 400000: H/W in [-1.003,-0.997] for the negative prefix, [0.993,1.000] for the positive one
CLAIM 6: PASS  signs of S on the event E for both prefixes: exact worst-case margins, 3 controls fail, first phase simulated at the pair of claim 1
    block model, heavy prefix negative: signs of S at phase ends -+-+-+-, H/W in [-1.000,-0.996], max Z/W at ends of B 0.041
    block model, heavy prefix positive: signs +++++++, min S/sqrt(n) = 653
    controls: wrong sign pattern in 5 of 5 runs without filler (-------), in 5 of 5 runs with T too small (--------)
ILLUSTRATION: as expected  block model at c=0.2, outside the range of the question, not part of any claim
SOME CLAIM FAILS
````

### TOOL CALL Bash  2026-12-27T11:04:49

````
command:
cd /WORK/out; grep -n "unknown to us whether" ../dl/zhang/proof.md | cut -c1-60; python3 - <<'E'
import json
def edit(fn,reps):
    s=open(fn).read()
    for a,b in reps:
        assert s.count(a)==1,(fn,a,s.count(a)); s=s.replace(a,b)
    open(fn,'w').write(s)
edit('verify.py',[("    good &= above[-1] < L2max/2\n","    tail = [l*(Z2[l+1]/Z2[l]-1) for l in range(3*L2max//4, L2max)]; good &= th < min(tail) and max(tail) < g   # after the transient\n")])
edit('proof.md',[
("Qian (issue 10033) proves it under $-\\log(1-c)>\\log(a/c)-1+2c/a$, which covers $c\\ge0.51$.","Qian (issue 10033, not yet reviewed when we read it) gives a proof under $-\\log(1-c)>\\log(a/c)-1+2c/a$, which covers $c\\ge0.51$. We compare with that statement but do not use it."),
("4. *Constants.* The phase lengths are enormous for the pair of Corollary 2, because $g-\\theta$ is about $4.3\\cdot10^{-4}$. The array is explicit up to the constants $\\varepsilon,T,R_k,N$, for which the proof gives existence and not numerical values.",
"""4. *The array is computable.* The constants $\\varepsilon,T,R_k,N$ can be computed from $c,a,h$ (take these rational, as in Corollary 2), in the order of choice of Section 7. Every constant $C,c_i$ above comes from finitely many explicit inequalities. The $O(1)$ terms come from integer parts and are bounded by explicit numbers, so each statement "for $N$ large" has an explicit threshold. The probability bounds are explicit too. If $T$ and all $R_k$ are taken rational, then $Z,W,V$ are rational and both phase rules are comparisons of rational numbers, so each set $A_n$ is found by a finite computation. We do not carry out this computation. The phases are enormous for the pair of Corollary 2, because $g-\\theta$ is about $4.3\\cdot10^{-4}$.
5. *A long transient.* A reader who runs the dust recursion at the pair of Corollary 2 will first see dust grow faster than $n^g$. This does not contradict $\\theta<g$. The windows reach back to a fraction $q'=5/1672$ of the past, so they still touch the prefix, where the local rate is 1, until ordinal about $L/q'\\approx334L$. In the checker, with $N=5000$, the local rate $l(Z_{l+1}/Z_l-1)$ falls below $g$ only at about $213L$. At ordinal $10^6$ it is about $0.85671$, between $\\theta\\approx0.85664$ and $g\\approx0.85708$. Lemma 3 covers the transient with the constant $C$ in its upper bound."""),
])
edit('README.md',[
("**Answer: no.** For","""The proposers state the question as open. Zhang and Cui write in Section 11 of their notes, about two lanes under a strict majority: "It is unknown to us whether their interaction always suffices to force escape." This submission answers the whole question as posed, by a counterexample.

**Answer: no.** For"""),
("(Proved. The checker tests the parameter conditions.)","(Proved. The checker tests the parameter conditions, for the second statement also at the largest allowed $c$.)"),
("(Proved. Both behaviours are illustrated in a block model at $c=0.2$, outside the range of the question.)","(Proved. The checker verifies the worst-case sign margins of both cases exactly, and simulates the first phase at the pair of claim 1.)"),
("The program checks the parameter conditions rigorously. It does not replace the proof.","The program checks the parameter conditions rigorously. It does not replace the proof. Its last block, marked ILLUSTRATION, is a block model at $c=0.2$. It lies outside the range of the question and supports no claim."),
("## Relation to earlier work","""## How explicit the array is

The four constants $\\varepsilon,T,R_k,N$ of the array can all be computed from $c,a,h$, in the order of choice given in Section 7 of the proof (see Remark 4 there). We prove that they exist and do not print numerical values.

The dust recursion has a long transient. With a short prefix the dust grows faster than $n^g$ up to about 200 times the prefix length, before its rate falls below $g$. Remark 5 of the proof explains this.

## Relation to earlier work"""),
("Qian (issue 10033) proves escape for $0.51\\le c<3/4$. Our pairs lie outside that range and violate the sufficient condition given there.","Qian (issue 10033, a partial result that was not yet reviewed when we read it) gives a proof of escape for $0.51\\le c<3/4$. Our pairs lie outside that range, and the four pairs certified by the checker violate the sufficient condition given there. Nothing here depends on that result."),
("about 20 seconds","about 15 seconds"),
])
d=json.load(open('summary.json'))
d['open_part']='The whole question is settled, not a part of it: whether |S_n| tends to infinity almost surely for every admissible pair (c,a) and every deterministic mask array. The answer is no, by one explicit admissible pair and a constructed array. Zhang and Cui (notes, Section 11) wrote: "It is unknown to us whether their interaction always suffices to force escape."'
d['checker_note']="The parameter conditions are checked in exact integer arithmetic and with intervals. The mask sizes, the lane identities and the worst-case signs at the phase ends are checked on explicit finite data, with negative controls. The infinite-time statement rests on the written proof."
n=d['notes']
n[4]="Issue 10033 (partial, not yet reviewed when read) gives a proof of escape for c >= 0.51 and under a sufficient condition. That condition fails at our four certified pairs, so there is no conflict. Nothing here depends on it."
n[5]="The constants epsilon, T, R_k, N of the array are computable from c, a, h in the order of choice given in the proof. Their numerical values are not printed."
n.insert(0,"This is a complete answer to the question as posed. It is labelled negative result because a counterexample settles it.")
json.dump(d,open('summary.json','w'),indent=1)
open('log.md','a').write("""- Sun Dec 27 11:03 UTC 2026: Revision after a review report with eight minor points and no gap in the proof. Public issue search repeated, no new result.
- Changes: the open statement is quoted. The array constants are stated to be computable, with the reason (Remark 4). The long transient of the dust rate is explained (Remark 5). Issue 10033 is described as giving a proof, not yet reviewed. The label "negative result" is kept, because a counterexample settles the question, and the files now say that the whole question is answered.
- Checker: the explicit corollary is now tested at the extreme value of c. Claim 6 now checks the sign margins exactly and simulates the first phase at c = 0.5001, a = 0.86. The block model at c = 0.2 is an illustration outside the claims.
- In the first run of the revised checker claim 4 failed. The cause was a guessed cutoff in the new transient test (rate below g before ordinal 500000, observed 534674). It was replaced by the test that the rate lies between theta and g on the last quarter of the run. The claim was not changed.
""")
E
python3 -I verify.py > check_output.txt; echo rc $?; grep -E "CLAIM|ILLUS|transient" check_output.txt | cut -c1-150
echo "- $(date -u): Revised checker run, all claims pass. Deliverables updated." >> log.md
grep -n ';' README.md log.md sources.md proof.md check_output.txt| head; grep -nE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py' -r . ; python3 -c "
import json;d=json.load(open('summary.json'));print([k for k,v in d.items() if ';' in str(v)],len(d['title']),d['setup field'],d['claim'])"; ls; echo "11:10 revision done, all 8 review points handled" >> ../notes.md
````

### TOOL RESULT  2026-12-27T11:05:03

````
278:A proof for all remaining parameters would have to contr
rc 0
CLAIM 1: PASS  c=5001/10000, a=43/50 is admissible and h=623/1250 satisfies (H) in exact arithmetic, 4 wrong inputs rejected
CLAIM 2: PASS  (H) is the condition a < A(c,h), the explicit corollary and four pairs up to c=0.5003 are certified by intervals, none meets the publis
CLAIM 3: PASS  every mask is a subset of {1..n} with exactly max(1,floor(cn)) elements, n = 3000 to 29999, control with h=0.51 fails
    transient: the dust rate exceeds g = 0.857077 up to ordinal 534674 = 213 L, at ordinal 1000000 it is 0.856707
CLAIM 4: PASS  dust lane: exact ratio identity, growth rates and kernel column sums below 1 on the integer recursion, one sample path
CLAIM 5: PASS  lanes H and P: exact variation of constants on a sample path of the array, power law and summable contamination in log time
CLAIM 6: PASS  signs of S on the event E for both prefixes: exact worst-case margins, 3 controls fail, first phase simulated at the pair of claim 1
ILLUSTRATION: as expected  block model at c=0.2, outside the range of the question, not part of any claim
ALL CLAIMS PASS
[] 100 [setup value] negative result
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-27T11:05:06

Done.
