# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91405. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-29T17:52:21 to 2026-12-29T18:30:11.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-29T17:52:21

[Instruction text removed. It starts the work on PC-91405 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-29T17:52:23

````
command:
cd /WORK/PC-9013964; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; cat notes_plan.md | head -150; python3 -I /TOOLS/list_issues.py PC-9013964 | head -40
````

### TOOL RESULT  2026-12-29T17:52:23

````
Tue Dec 29 17:52:23 UTC 2026
.:
total 148
drwxrwxr-x    7 user user  4096 Dec 29 17:52 .
drwxrwxr-x 1355 user user 61440 Dec 29 17:52 ..
-rw-rw-r--    1 user user  7854 Dec 29 17:47 notes_statement.md
-rw-rw-r--    1 user user  3902 Dec 29 17:49 code_search.md
drwxrwxr-x    9 user user  4096 Dec 29 17:51 dl
drwxrwxr-x    2 user user  4096 Dec 29 17:37 input
drwxrwxr-x    2 user user  4096 Dec 29 17:47 out
-rw-rw-r--    1 user user  5301 Dec 29 17:47 notes_plan.md
-rw-rw-r--    1 user user  6004 Dec 29 17:52 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 29 17:51 runs
drwxrwxr-x    2 user user  4096 Dec 29 17:46 scripts

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 29 17:37 .
drwxrwxr-x 7 user user 4096 Dec 29 17:52 ..
-rw-rw-r-- 1 user user    2 Dec 29 17:37 accepted_results.json
-rw-rw-r-- 1 user user 6461 Dec 29 17:37 problem.json
-rw-rw-r-- 1 user user  856 Dec 29 17:37 proposal_comments.md
-rw-rw-r-- 1 user user 7765 Dec 29 17:37 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 29 17:37 related_index.md
-rw-rw-r-- 1 user user    2 Dec 29 17:37 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 29 17:47 .
drwxrwxr-x 7 user user 4096 Dec 29 17:52 ..
-rw-rw-r-- 1 user user  987 Dec 29 17:52 log.md
-rw-rw-r-- 1 user user 1779 Dec 29 17:52 sources.md
   56   941  5301 notes_plan.md
   74  1424  7854 notes_statement.md
   48   998  6004 notes_literature.md
  178  3363 19159 total
[setup line removed]

## Main target
Theorem to prove. For every sequence with p -> 0 and pL -> infinity, R_L(p) = -log P_L(p) / (p^2 L^3 log(1/p)) -> 1/18.
Here P_L(p) is the probability that the Oslo pile started from slopes 2 with fresh thresholds (2 with probability p, else 1) relaxes to all slopes one.
The proposer already argues limsup R <= 1/18. The missing half is liminf R >= 1/18. The probe points to TRUE, not to a refutation.

## What counts as settled
A complete proof, uniform along every admissible sequence, that liminf R_L(p) >= 1/18, together with our own write-up of limsup R_L(p) <= 1/18.
Alternatively a rigorous sufficient event with strictly lower leading cost along one admissible sequence. Finite data do not count.

## Routes
Route A (best): barrier field, linear calibration, Janson, entropy count.
1. Ramp criterion for failure (known, proposer's note section 2, short proof, re-derive).
2. Split heights into log(1/p)/(3 log M) disjoint bands with speeds from p^(1-d)L to p^(2/3+d)L. Bands use disjoint marks, so probabilities multiply (routine).
3. In a band of speed K use cells of side h = eps L/K in both directions. beta(j,a) is the least outgoing speed at which a whole cell is attainable. Transport is lossless and a mark pair lowers the speed by one with delay O(h) (derived, tested, routine to write).
4. No ramp implies that every pair with first mark X, k = beta(X), second mark Y = X + t(1,k-1), beta(Y) >= k is absent, up to delay O(h) (derived, routine).
5. For every closed field beta >= 2 the number of such pairs is at least (1/6 - o(1)) L^3 log M (derived as a telescoping calibration, tested, error terms to be written).
6. Regularise beta so that each mark lies in few pairs, then Janson gives exp(-(1-o(1)) p^2 |S|) (derived in sketch, this is the most delicate step).
7. The number of fields per band is exp(O(K^3/eps^2)), and K^3 <= p^(2+3d) L^3 is negligible (sketch, needs O(1) entropy per cell when log L is much larger than l
[... 3299 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T17:52:23

````
command:
cd /WORK/PC-9013964; cat notes_statement.md | head -200
````

### TOOL RESULT  2026-12-29T17:52:24

````
# Brief for PC-9013964 (weak-disorder cost of the least steep Oslo ricepile)

## Exact statement
Slopes z_i = 2 for 1 <= i <= L. Thresholds independent, 2 with probability p, else 1. While some slope strictly exceeds its threshold, topple such a site i:
subtract 2 from z_i (subtract 1 if i = L, also for L = 1), add 1 to each existing neighbour, redraw the threshold at i only.
P_L(p) = probability that the final slopes are all one.
"Prove or disprove that for every sequence with p->0 and pL->infinity, R_L(p) := -log P_L(p) / (p^2 L^3 log(1/p)) -> 1/18." Natural logs. Joint limit.
Accepted answer: "Give uniform estimates proving the limit, or a rigorous violation along an admissible sequence." Finite data or an iterated limit do not certify it.
They ask to check the boundary at the last site, the stopping condition, and the dependence between tests on overlapping stacks.

## The bar
- Proposer's note dl/repo/proof.md: 0 < liminf R <= limsup R <= 1/18 (upper bound sections 3 to 5, lines 56-157. Positive liminf sections 6 and 7, lines 158-236).
- Pradhan and Dhar cond-mat/0608144 section III (cache lines 95-182): decay exp(-kappa(q)L^3) expected at fixed q. L=12, q=1/2 gives 1.23e-55, same as the proposer's table.
- No published source has the constant.

## Ramp criterion (re-derive, short)
Marks xi(i,r) independent Bernoulli(p), r >= 1, xi(i,0) = 0. r counts topplings still needed at i, n_i = i(2L+1-i)/2.
Failure iff there is a nonzero r in Z_{>=0}^L with 2r_i - r_{i-1} - r_{i+1} <= xi(i,r_i), r_0 = 0, r_{L+1} = r_L.
Velocity v_i = r_i - r_{i-1}. It may rise freely, and drops only by one and only at a mark (i,r_i). A ramp starts at height 0 after optional zeros, keeps positive velocity, and stops when velocity hits 0. After a stop it stays flat.
Success = no ramp stops at or before column L.

## Upper bound on the cost (limsup <= 1/18), proposer's argument
Decreasing events and Harris/FKG. (a) No ramp with peak above C p^(2/3) L, probability -> 1. (b) No marks with r <= b_i(u+1), u = ceil(pL), cost O(p^2 L^3).
(c) For u <= v <= V forbid pairs (j,r),(j+h,r+hv) with b_j v < r <= b_j(v+1), 0 < h(b'(j)-1)v < r - b_j v, where b(x) = x(2B-x)/(2(B-x)), B = aL.
Pair count [(a/4-1/12)L^3 + O(L^2)] [log(1/p)/3 + O(1)]. Let a -> 1 last. I read it and found no error. Write it out again and check it.

## Plan for the lower bound on the cost (liminf >= 1/18)
Notation: x = i/L, rho = r/L (so rho has the size of a speed), f(x) = 2x - x^2, lambda(x,rho) = f(x)/(2 rho) (a time in units of L).

1. Bands. Heights rho in [K, MK], K from p^(1-d)L to p^(2/3+d)L. Number of bands (1/3-2d)log(1/p)/log M. Any height in a band is reachable without marks at speed at most r/i + 2, so each band gives its own event on its own marks. P_L <= product of band probabilities. Send M to infinity after p -> 0, then d -> 0.

2. Cells. h = eps L/K. Cell (j,a) = heights ah+1..(a+1)h at column jh. beta(j,a) = least k such that all its points are attainable with outgoing speed <= k.
   Transport: k >= beta(j,a) implies beta(j+1,a+k) <= k. Exact, because kh is a multiple of h.
   Pair rule: outgoing speed k from the cell, first mark, slope k-1, second mark, then speed k-2, then one free rise to k-1. A run of D steps after the second mark at (i2,r2) covers r2+(k-2)D+1 .. r2+(k-1)D with speed k-1. A full cell with beta <= k-1 follows within O(h) steps.
   Tested by scripts/coarse_rule.py, 0 failures.

3. Point field. bhat(Y) = least k such that Y lies on a slope-k line from a cell with beta <= k. For X with k = bhat(X) and speed k' >= bhat(X): bhat(X+t(1,k')) <= k' for t >= 0.
   Use only pairs X = first mark, k = bhat(X), Y = X + t(1,k-1) with bhat(Y) >= k. Only this k can occur for a given X, since for k-1 >= bhat(X) transport gives bhat(Y) <= k-1. The pair determines k by its slope, so pairs are distinct.
   No ramp implies all these pairs are absent, up to a delay O(h) in t.

4. Calibration (heart of the proof). For any closed field and any weight w(X,k,t) = 1(t <= lambda(
[... 3853 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T17:52:24

````
command:
cd /WORK/PC-9013964; cat notes_literature.md | head -150
````

### TOOL RESULT  2026-12-29T17:52:24

````
[setup line removed]
Closest earlier result: DelicateNorman/oslo-weak-thresholds, proof.md at commit 60d10b70, sections 3 to 7 (0 < liminf R <= limsup R <= 1/18, the proposer's own note, sharp lower half left open in section 5)

- Papers: opened cond-mat/0511237 (section 5, eq. 14), cond-mat/0608144, 2508.06315 (conclusion), 0809.2615 (one passage), 2302.13749 (section 5, matching lines). Only a heuristic exp(-kappa(q) L^3) at fixed q. No weak-disorder coefficient, no log(1/p), no proof of the cubic law.
- Mathematics literature: searched pinning in random obstacles (2002.00800 and 1106.5138, abstracts and headings only), abelian networks (2603.25606, abstract only), last passage, bootstrap percolation. No general theorem found that gives the constant.
- Citing papers: ran the citing tool on 0608144 (4 citing), 0309490 (10), 0310181 (10), 0511237 (12), 2508.06315 (0). The titles that matched Oslo, slope, rice, rare or sandpile show no newer work on this probability. Only the matching titles were listed, so the others were not looked at.
- Public issues: none by problem number. GitHub issue search for "ricepile", "rice pile", "Oslo model" gives only the proposal (13964) and issue 7587 (activated random walk, the Oslo model appears only in a reference title). The proposal thread has one automatic comment, with no proof and no removal of a target.
- Theses: opened P. Pradhan, TIFR, chapter 4, sections 4.3.1 to 4.3.3 (archive.org copy, the TIFR link is 404). Same heuristic cubic law (eq. 4.6), small-L polynomials to L = 4 and a p = q = 1/2 table to L = 12. No small-p coefficient. Four thesis queries with the tool and two web searches found no other relevant thesis. The other listed titles were not opened.
- GitHub: the code search has one relevant repository, the proposer's. It has one commit, one branch and no forks as of 2026-12-29 17:50 UTC. The proposer's other recent repositories have unrelated names. Three repository searches found simulations and coursework only, judged by title. The "weak-disorder theorem" hits in the code search are on other topics by path name (Anderson model, catalogues) and were not opened.
- Zenodo and personal pages: "Oslo model / ricepile" gives five records. The one on this model is 24123897 (2026-11-11, relaxation in L(L+1) steps). I listed its theorem lines and searched its text: nothing on the all-one weight. A second Zenodo query returned no records. Web searches aimed at github.io, Zenodo and preprints of 2026 found nothing.

## Main target
Abstract statement. Put independent Bernoulli(p) marks on {1..L} x {1,2,...}. A lattice path r_0 = 0, r_1, ... may increase its velocity freely, and may lower it only by one and only at a mark.
The probability that no path starting with positive velocity comes to a stop by column L is exp(-(1/18 + o(1)) p^2 L^3 log(1/p)) when p -> 0 and pL -> infinity.
Equivalent form: no nonzero nonnegative integer profile satisfies 2r_i - r_{i-1} - r_{i+1} <= xi(i,r_i), with r_0 = 0 and r_{L+1} = r_L.

Searched (web queries, shortened):
- Oslo minimum slope probability, exp(-kappa L^3), weak disorder
- Oslo large deviation theorem 2026, Zenodo or github.io. Oslo rigorous probability 2025 2026, cubic lower tail
- github, Oslo, all slopes one, 1/18. The proposal title with "lower bound proof"
- Bernoulli obstacles, quenched Edwards-Wilkinson lower tail, p^2 log(1/p). Blocking line with pairs of obstacles
- the profile inequality itself with "github.io 2026". Lattice path whose velocity drops only at marks
- bootstrap percolation sharp constants. Abelian networks stabilising to the minimal configuration

Papers and line ranges in the cache:
- cond-mat/0511237, lines 665-760. O(q^m) with m = L(L+1)(L+2)/6 is a conjecture from L <= 20, and exp(-kappa(q)L^3) is argued, not proved. It says kappa(1) = 0 (q = 1 is p = 0) but gives no rate at which kappa vanishes. That rate is close to our question.
- cond-mat/0608144, lines 26-55, 178 and 486-502 (matching lines). The same law, "expected".
- 2508.06315,
[... 2003 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T17:52:27

````
command:
cd /WORK/PC-9013964; cat input/proposal_comments.md | head -20; ls dl dl/repo scripts runs; wc dl/repo/proof.md; sed -n 1,160p dl/repo/proof.md; cat out/log.md out/sources.md
````

### TOOL RESULT  2026-12-29T17:52:27

````
# Comments on proposal #13964 (1)

## Schuture, 2026-12-29T17:14:34Z

Thank you for proposing this problem to Physics Commons.

What happens next:
1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection.
2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you.
3. We post the outcome and any questions in this thread. Please answer questions here.

This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread.

<sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub>
dl:
gh
ghs
iss
repo
t2
thesis
zen

dl/repo:
README.md
counts.json
proof.md

runs:
a1.log
a2.log
a3.log
b0a.log
b1.log
b2.log
b3.log
c.log
cit_cond-mat_0309490.log
cit_cond-mat_0310181.log
cit_cond-mat_0511237.log
d0_240.log
d0_480.log
d0_960.log
d3_480.log
d6_960.log
e1.log
e2.log
e3.log
e4.log
e5.log
f1.log
f2.log
f3.log
f4.log
f5.log
ih.log
p0511.log
p0608.log
p0809.log
p2302.log
p2508a.log
p2508b.log
p9905.log
th3.log
th4.log

scripts:
barrier_cost.py
barrier_cost_R2.py
calib.py
coarse_rule.py
  276  3801 24322 dl/repo/proof.md
# The cost of clearing an Oslo ricepile

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)

Equal contributions. Research note for review, 29 December 2026.

## 1. Question and bounds

How much does a small density of strong thresholds suppress a return to the least steep recurrent configuration? In a one-dimensional Oslo pile of length $L$, take local thresholds 2 with probability $p$ and 1 with probability $1-p$, independently at each refresh. Use the usual slow left drive and open right end. Let $P_L(p)$ be the stationary probability that **every** slope is one.

Equivalently, use the following finite experiment, which also fixes all conventions. Begin with all slopes equal to 2 and freshly drawn thresholds. A site with slope **strictly above** its threshold may topple. It loses two slope units and each existing nearest neighbor gains one, except that the rightmost site loses only one unit. For $L=1$ the single site loses one unit. After toppling refresh only that site's threshold. Relax to stability. The success event is the all-one slope vector. To see the equivalence, by Dhar [1, Eq. (19)] add a unit at the left to the stable maximal state (all slopes and thresholds 2). Topple once at each site from left to right; each such toppling is forced when performed. This leaves slopes 2 everywhere with fresh independent thresholds. The single-site case is immediate.

Pradhan and Dhar [2] argued for a cubic exponent in the size at **fixed** disorder and studied the probability numerically. We ask for a specific weak-disorder limit. Put
$$
 R_L(p)=\frac{-\log P_L(p)}{p^2 L^3\log(1/p)}.
$$
All logs are natural. Our question is whether
$$
 \boxed{\displaystyle \lim_{\substack{p\downarrow0\\pL\to\infty}} R_L(p)=\frac1{18}.} \tag{1}
$$
This concerns every such sequence of probabilities and integer lengths, not an iterated limit. The rare threshold here is the **higher** one.

**Partial result.** We prove for review that in precisely this joint regime,
$$
 0<\liminf R_L(p)\ \le\ \limsup R_L(p)\ \le\ 1/18 .
 \tag{2}
$$
We also obtain $-\log P_L(p)=\Theta_p(L^3)$ at every fixed $0<p<1$. This order estimate by itself does not establish existence of a fixed-$p$ rate. The candidate in (1) is optimal for a continuum cost of our particular sufficient test, not known to be necessary for the pile.

**Ideas.** A residual toppling profile is a path whose integer velocity can decrease only at a strong mark. A large peak in velocity forces a long list of marked pairs. At moderate velocities we forbid only pairs that could cross a moving velocity threshold. Thei
[... 12294 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T17:52:28

````
command:
cd /WORK/PC-9013964; sed -n 160,300p dl/repo/proof.md; python3 -c "
import json;d=json.load(open('input/problem.json'));print(json.dumps(d,indent=1)[:7000])"; grep -n -i "issue\|comment" [setup file] | head -5
````

### TOOL RESULT  2026-12-29T17:52:28

````
We show that avoiding **all** ramps forces many failures of independent two-mark opportunities. A single ramp test at a fixed velocity does not suffice. We keep a family of possible paths, updating only at block boundaries, and allow the paths witnessing different endpoints to differ.

Choose an even integer $w$ and put
$$
 \ell=256w,\quad K=\lfloor L/(128\ell)\rfloor,\quad
 M=\lfloor LK/(8\ell)\rfloor,\quad
 B_0=\lfloor L/(2\ell)\rfloor.
$$
Assume $K\ge1$, so $M\ge16K^2$ and $B_0\ge64K$. Use $B_0$ disjoint blocks of $\ell$ successive columns after column $\lceil L/2\rceil$. At each boundary keep the $M$ height intervals
$$
 I_h=\{h\ell,\ldots,h\ell+w-1\},\qquad M\le h<2M .
$$
A state $(h,v)$ with $1\le v\le K$ means that **every** height in $I_h$ is attainable with outgoing speed $v$ at this boundary. We may keep all higher speeds through $K$ by increasing the outgoing speed freely. We do not require a partial path to stop or fit inside $n$; (3) will ensure the fit automatically whenever a stop is constructed.

Partial paths have no right-end condition. At a last boundary equal to $L$, an outgoing speed on a nonstopped path is merely an auxiliary label for the count in (7); only paths that actually stop will be used in (3).

At every boundary, $(h,K)$ can always be inserted. Indeed the target height is below $2M\ell\le LK/4$; with at least $L/2$ steps available, it is the sum of that many nonnegative nondecreasing integers at most $K$ (use the floor and ceiling of the average). Set the outgoing speed to $K$. No marks are needed. By keeping speeds through the cap after every update we can encode the family by thresholds $f(h)$: the kept speeds are $f(h),\ldots,K$. Initialize $f(h)=K$ throughout.

**Update.** A constant-speed continuation sends $(h,v)$ to $(h+v,v)$, if in range. This map is injective. We test selected $h$ with $h+K<2M$ and $v=f(h)$. A successful test supplies either a stop when $v\le2$, or an extra state $(h+v-1,v-1)$ when $v\ge3$. To define the test, use column numbers relative to the start of the block. For some integer $5w/2\le b<3w$, require marks along
$$
 r(t)=h\ell+b+(v-1)t
$$
at both an early $2w\le j<5w/2$ and a late $4w\le k<9w/2$.

Start at $h\ell+b-j\in I_h$, travel at $v$ until $j$, drop to $v-1$ there, and if positive travel at that speed until $k$, where we drop again. This reaches precisely the specified marks. If either drop reaches zero, hold the path flat. Otherwise, to end with offset $z\in\{0,\ldots,w-1\}$ in $I_{h+v-1}$ stay at $v-2$ for $b-z$ steps after $k$, then increase to $v-1$ for the rest of the block. This is feasible since $0<b-z\le3w$ and $k+3w<\ell$. The endpoint is
$$
 h\ell+b+(v-1)\ell-(b-z)=(h+v-1)\ell+z .
$$

Add these extra states, insert the cap states and take the upward closure. If a stop is found we can continue the bookkeeping by ignoring that particular success. This gives a fixed number of tests even off the event we wish to bound.

**Many successes are incompatible with no stop.** Different extra states are distinct, and no extra state is a constant-speed image: its preimage would have been $(h,f(h)-1)$. In one block, clipping the right edge loses at most $\sum_{v=1}^K v=K(K+1)/2$ constant-speed images. Taking upward closure can only increase the family. Thus on the event of no ramp the number of successful tests over all blocks is at most
$$
 MK+B_0 K(K+1)/2
 \le (1/64+1/16)B_0M.
 \tag{7}
$$
This uses the bound $MK$ on the total number of states, not disjointness of the paths that realize them.

## 7. Independence and the logarithmic gain

We select $\lfloor M/2\rfloor$ tests in each block, using only the history before it. First observe the invariant
$$
 f(h+1)\le f(h)+1.
$$
It holds initially. If a minimum comes from a constant-speed image, the same starting interval at speed one higher yields the required state at the next interval, unless we already have the cap. If from an extra state, the ordinary image of the same source does it. Insertion and upward closure
[... 15626 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T17:59:26

````
command:
cd /WORK/PC-9013964; date -u; cat > notes.md <<'E'
# Notes (session 1, start 17:52 UTC)
Route A works on paper, complete chain found. Details that differ from the brief:
- Two coarse scales: cell h, pair time and delay >= W=m h, W ~ omega L/K. Field beta_j(a) GENERATED by cap ceil((a+1)/j), transport, pair rule.
- Pair rule adds rows inside [r1+(k-1)T'-delta, r1+(k-1)T'] at k-1 and rows inside [.., r1+k T'] at k. delta in [W+h, W+2h).
- Properties: C (closed), U (beta(a+b)<=beta(a)+1 for b<=m), I (every sublevel component has >= m rows). I makes ups >= W apart, so TV is small and the offset -h costs only O(1/m).
- Point field g by exact free recursion inside strips (two-speed paths needed, straight lines alone are not closed).
- Target vector tau(k,t)=(T,(k-1)T-h), T=t+W+2h.
- Regularise g_J(r)=min_s g(r+s)+ceil(J s/W). Bad rows fraction 2/J. Second mark sees at most 2+ceil(J t/W) values k.
- Smooth weight Psi (not a sharp cutoff) because rounding errors would be too big if K^2>L.
- cap y/x needed at the lower height edge (constant cap would lose M^2).
- Entropy exp(C K^3), K<=p^(2/3+d)L. Janson proved directly (Boppana-Spencer).
- Upper half: note's argument re-derived line by line, correct.
E
/TOOLS/python3 -c "import numpy,sympy,sys;print(sys.version,numpy.__version__,sympy.__version__)"; python3 -c "import numpy,sympy,sys;print(sys.version,numpy.__version__,sympy.__version__)"; python3 -I /TOOLS/list_issues.py PC-9013964 --comments 13964 | tail -5
echo "- $(date -u '+%Y-%m-%d %H:%M UTC'). Found a complete argument on paper for the lower half, with generated barrier fields on two coarse scales. Tests of every lemma come next." >> out/log.md
````

### TOOL RESULT  2026-12-29T17:59:27

````
Tue Dec 29 17:59:26 UTC 2026
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'sympy'
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.14.0
0 issue(s) name PC-9013964
````

### TOOL CALL Bash  2026-12-29T18:01:17

````
command:
cd /WORK/PC-9013964/out; cat > verify.py <<'E'
#!/usr/bin/env python3
"""Checks for: the weak-disorder cost of the least steep Oslo ricepile is 1/18.

Run:  python3 -I verify.py
Every test uses integers or exact fractions, except the last comparison of claim 6 (exponentials,
tested with a rational bound).  The limit theorem itself rests on proof.md.  This program tests the
finite statements (lemmas) that the proof uses, on complete enumerations and on random instances.
"""
import itertools
import sys
from fractions import Fraction as Fr

import numpy as np
import sympy as sp

INF = 10**6
RESULTS = {}


def report(n, ok, text):
    RESULTS[n] = bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)


def cdiv(a, b):
    return -((-a) // b)


# ---------------------------------------------------------------- basic path recursion
def free_step(prev, kmax):
    """new[r] = min{k in 0..kmax : prev[r-k] <= k}.  prev = least outgoing speeds."""
    n = len(prev)
    new = np.full(n, INF, dtype=np.int64)
    for k in range(min(kmax, n - 1), -1, -1):
        hit = prev[: n - k] <= k
        new[k:][hit] = k
    return new


def exact_speeds(mk, L, H, keep_after_stop=True):
    """Exact least incoming and outgoing speeds at every point.  mk[i][r] marks, r = 0..H.
    Returns (inc, out, stop).  Drops to speed 0 are recorded as stops and not used further."""
    out = np.full(H + 1, INF, dtype=np.int64)
    out[0] = 0
    INC, OUT = [None], [out]
    stop = False
    for i in range(1, L + 1):
        inc = free_step(out, cdiv(H, i) + 1)
        m = mk[i] & (inc < INF)
        m[0] = False
        if np.any(m & (inc == 1)):
            stop = True
        out = inc.copy()
        out[m & (inc >= 2)] -= 1
        INC.append(inc)
        OUT.append(out)
    return INC, OUT, stop


# ---------------------------------------------------------------- claim 2: the criterion
def relax(L, xi, rng):
    """Direct relaxation.  xi[i][r] bit used as threshold 1+xi at site i when r topplings remain."""
    n = [0] + [i * (2 * L + 1 - i) // 2 for i in range(1, L + 1)]
    z = [0] + [2] * L + [0]
    u = [0] * (L + 1)
    while True:
        act = [i for i in range(1, L + 1)
               if u[i] <= n[i] and z[i] > 1 + (xi[i][n[i] - u[i]] if u[i] < n[i] else 0)]
        if not act:
            return z[1:L + 1], u
        i = act[int(rng.integers(len(act)))]
        z[i] -= 1 if i == L else 2
        if i > 1:
            z[i - 1] += 1
        if i < L:
            z[i + 1] += 1
        u[i] += 1


def profile_exists(L, xi, n):
    """Brute force: a nonzero r with 0 <= r <= n and 2r_i-r_{i-1}-r_{i+1} <= xi(i,r_i)."""
    for r in itertools.product(*[range(n[i] + 1) for i in range(1, L + 1)]):
        if not any(r):
            continue
        q = (0,) + r + (r[-1],)
        if all(2 * q[i] - q[i - 1] - q[i + 1] <= (xi[i][q[i]] if q[i] else 0)
               for i in range(1, L + 1)):
            return True
    return False


def to_marks(L, xi, H):
    mk = np.zeros((L + 1, H + 1), dtype=bool)
    for i in range(1, L + 1):
        for r, b in enumerate(xi[i]):
            if b:
                mk[i][r] = True
    return mk


def claim2(rng):
    ok = True
    info = []
    known = {1: Fr(1, 2), 2: Fr(3, 32), 3: Fr(84, 2**14)}
    for L in (1, 2, 3):
        n = [0] + [i * (2 * L + 1 - i) // 2 for i in range(1, L + 1)]
        N = sum(n)
        good = 0
        for bits in range(2**N):
            xi, s = [None], bits
            for i in range(1, L + 1):
                row = [0]
                for _ in range(n[i]):
                    row.append(s & 1)
                    s >>= 1
                xi.append(row)
            z, u = relax(L, xi, rng)
            success = all(v == 1 for v in z)
            _, _, stop = exact_speeds(to_marks(L, xi, n[L]), L, n[L])
            ok &= (success != stop) and (success == (u[1:] == n[1:]))
            if L <= 2 or bits % 37 == 0:
                ok &= profile_exists(L, xi, n) == stop
            good += success
        ok &= Fr(good, 2**N) == known[L]
        info.append("P_%d(1/2)=%d/2^%d" % (L, good, N))
    trials = fails = 0
    for L in range(4, 11):
        n = [0] + [i * (2 * L + 1 - i) // 2 for i in range(1, L + 1)]
        for t in range(120):
            p = [0.01, 0.02, 0.04, 0.3][t % 4]
            xi = [None] + [[0] + [int(x) for x in rng.random(n[i]) < p] for i in range(1, L + 1)]
            z1, u1 = relax(L, xi, rng)
            z2, u2 = relax(L, xi, rng)
            _, _, stop = exact_speeds(to_marks(L, xi, n[L]), L, n[L])
            ok &= z1 == z2 and u1 == u2 and (all(v == 1 for v in z1) != stop)
            trials += 1
            fails += stop
    # negative control: reading the stacks from the wrong end must break the equivalence
    L, bad = 3, 0
    n = [0, 3, 5, 6]
    for _ in range(300):
        xi = [None] + [[0] + [int(x) for x in rng.random(n[i]) < 0.15] for i in range(1, L + 1)]
        rev = [None] + [[0] + xi[i][1:][::-1] for i in range(1, L + 1)]
        z, _ = relax(L, xi, rng)
        _, _, stop = exact_speeds(to_marks(L, rev, n[L]), L, n[L])
        bad += (all(v == 1 for v in z) == stop)
    ok &= bad > 0 and 0 < fails < trials
    report(2, ok, "ramp criterion = relaxation on all stacks L<=3 (%s) and %d random stacks 4<=L<=10 "
           "(%d with a ramp). Control with reversed stacks: %d mismatches."
           % (", ".join(info), trials, fails, bad))


# ---------------------------------------------------------------- claim 3: upper half
def bfun(j, B):
    return Fr(j) * (2 * B - j) / (2 * (B - j))


def forbidden_pairs(L, a, u, V):
    """All (j,r,h,v) of condition (F) in proof.md."""
    B = a * L
    b = [Fr(0)] + [bfun(j, B) for j in range(1, L + 1)]
    for j in range(1, L):
        d = b[j] / (B - j)                      # b'(j)-1
        for v in range(u, V + 1):
            lo = (b[j] * v).__floor__() + 1
            hi = (b[j] * (v + 1)).__floor__()
            for r in range(lo, hi + 1):
                s = r - b[j] * v
                h = 1
                while j + h <= L and h * d * v < s:
                    yield j, r, h, v
                    h += 1


def claim3(rng):
    ok = True
    tested = hadramp = 0
    for L, a, u in ((8, Fr(6, 5), 1), (10, Fr(11, 10), 1), (12, Fr(3, 2), 1), (12, Fr(21, 20), 2)):
        n = [0] + [i * (2 * L + 1 - i) // 2 for i in range(1, L + 1)]
        H = n[L]
        B = a * L
        pairs = [q for q in forbidden_pairs(L, a, u, n[1]) if q[1] + q[2] * q[3] <= H]
        for t in range(60):
            mk = rng.random((L + 1, H + 1)) < [0.15, 0.3, 0.6][t % 3]
            mk[0] = False
            mk[:, 0] = False
            for i in range(1, L + 1):
                mk[i, n[i] + 1:] = False
                mk[i, : int((bfun(i, B) * (u + 1)).__floor__()) + 1] = False
            before = exact_speeds(mk, L, H)[2]
            order = rng.permutation(len(pairs))
            for q in order:
                j, r, h, v = pairs[q]
                if mk[j, r] and mk[j + h, r + h * v]:
                    if rng.random() < 0.5:
                        mk[j, r] = False
                    else:
                        mk[j + h, r + h * v] = False
            after = exact_speeds(mk, L, H)[2]
            ok &= not after
            tested += 1
            hadramp += before
    worst = Fr(0)
    for L, a, u, V in ((10, Fr(6, 5), 2, 9), (20, Fr(11, 10), 3, 12), (30, Fr(101, 100), 4, 9)):
        cnt = sum(1 for _ in forbidden_pairs(L, a, u, V))
        bound = ((a / 4 - Fr(1, 12)) * L**3 + 2 * a * L**2) * sum(Fr(1, v) for v in range(u, V + 1))
        ok &= cnt <= bound
        worst = max(worst, cnt / bound)
    ok &= hadramp > 0
    report(3, ok, "no ramp on %d stacks after clearing low marks and forbidden pairs (control: %d of them had "
           "a ramp before the pairs were cleared). Pair count below its bound, largest ratio %.3f."
           % (tested, hadramp, float(worst)))


# ---------------------------------------------------------------- claim 4: generated fields
class Field:
    """Generated barrier field of proof.md, section 5.  Heights 0..H, rows of h heights."""

    def __init__(self, mk, L, h, m, j0, H0, H1, tmax, Hdom):
        self.L, self.h, self.m, self.W, self.j0 = L, h, m, m * h, j0
        self.H0, self.H1, self.tmax = H0, H1, tmax
        A = Hdom // h
        self.H = H = A * h - 1
        self.A = A
        j1 = L // h
        self.last = j1 * h
        rows = np.arange(A)
        cap = lambda j: -((-(rows + 1)) // j)
        extra = {}
        self.G = {}
        self.pairs = []                          # marked pairs used by the rule
        self.altered_top = 0
        beta = cap(j0)
        self.beta = {j0: beta}
        kmax = int(cap(j0).max()) + 1
        W = self.W
        for j in range(j0, j1):
            g = np.repeat(beta, h)
            self.G[j * h] = g
            for s in range(1, h):
                g = free_step(g, kmax)
                i1 = j * h + s
                self.G[i1] = g
                for r1 in np.nonzero(mk[i1][H0:H1])[0] + H0:
                    k = int(g[r1])
                    for t in range(W, tmax + 1):
                        i2, r2 = i1 + t, r1 + (k - 1) * t
                        if i2 > L or r2 >= H1:
                            break
                        if not mk[i2][r2]:
                            continue
                        jj = (i2 + W + h) // h
                        if jj * h > L:
                            continue
                        self.pairs.append((i1, int(r1), k, t))
                        if k == 2:
                            continue                 # a stop, nothing to add
                        T, dl = jj * h - i1, jj * h - i2
                        assert W + h <= dl + 0 and dl < W + 2 * h
                        lo, mid, hi = r1 + (k - 1) * T - dl, r1 + (k - 1) * T, r1 + k * T
                        e = extra.setdefault(jj, np.full(A, INF, dtype=np.int64))
                        a = cdiv(int(lo), h)
                        while (a + 1) * h - 1 <= hi and a < A:
                            val = k - 1 if (a + 1) * h - 1 <= mid else k
                            e[a] = min(e[a], val)
                            a += 1
            tr = free_step(beta, kmax)
            new = np.minimum(cap(j + 1), tr)
            if j + 1 in extra:
                new = np.minimum(new, extra[j + 1])
            diff = np.nonzero(new < cap(j + 1))[0]
            if len(diff):
                self.altered_top = max(self.altered_top, int(diff[-1]))
            beta = new
            self.beta[j + 1] = beta
        self.G[j1 * h] = np.repeat(beta, h)
        self.kmax = kmax


def check_C(G, cols, top, kmax):
    ok = True
    for i in cols:
        if i + 1 in G:
            ok &= bool(np.all(G[i + 1][:top] <= free_step(G[i], kmax)[:top]))
    return ok


def check_U(g, W, top):
    return all(bool(np.all(g[s:top] <= g[: top - s] + 1)) for s in range(1, W + 1))


def check_I(g, W, top):
    """every component of {g <= k} inside [0,top) that ends before top has at least W points,
    and consecutive ups are at least W apart."""
    ok = True
    d = np.diff(g[:top])
    ups = np.nonzero(d > 0)[0]
    ok &= bool(np.all(d <= 1)) and (len(ups) < 2 or int(np.diff(ups).min()) >= W)
    for k in range(int(g[:top].min()), int(g[:top].max())):
        inside = np.concatenate(([0], (g[:top] <= k).astype(int), [0]))
        e = np.diff(inside)
        st, en = np.nonzero(e == 1)[0], np.nonzero(e == -1)[0]
        ok &= bool(np.all((en - st >= W) | (en == top)))
    return ok


CASES = [  # L, h, m, j0, H0, H1, tmax, p
    (60, 2, 3, 8, 60, 330, 26, 0.10), (60, 2, 3, 8, 60, 330, 26, 0.20),
    (72, 3, 2, 7, 72, 360, 30, 0.10), (72, 3, 2, 7, 72, 360, 30, 0.05),
    (64, 2, 2, 8, 64, 400, 24, 0.12), (75, 3, 3, 9, 80, 380, 30, 0.12),
    (60, 4, 2, 5, 70, 330, 28, 0.15), (60, 2, 5, 9, 64, 330, 28, 0.25),
]


def make_fields(rng, reps):
    out = []
    for c in CASES:
        L, h, m, j0, H0, H1, tmax, p = c
        for _ in range(reps):
            Hdom = 6 * H1
            mk = rng.random((L + 1, Hdom + 1)) < p
            mk[0] = False
            mk[:, 0] = False
            out.append((c, mk, Field(mk, L, h, m, j0, H0, H1, tmax, Hdom)))
    return out


def claim4(fields):
    ok = True
    pts = npairs = lowered = 0
    for (L, h, m, j0, H0, H1, tmax, p), mk, F in fields:
        band = np.zeros_like(mk)
        band[:, H0:H1] = mk[:, H0:H1]
        INC, OUT, _ = exact_speeds(band, L, F.H)
        top = F.H + 1
        ok &= F.altered_top < F.A - 1
        for i, g in F.G.items():
            ref = OUT[i] if i % h == 0 else INC[i]
            ok &= bool(np.all(ref[:top] <= g))              # no speed is claimed that is not attainable
            ok &= bool(np.all(g[i:] >= 2))
            ok &= bool(np.all(g * i <= np.arange(top) + h + i))   # g <= (r+h)/i + 1
            ok &= check_U(g, F.W, top) and check_I(g, F.W, top)
            pts += top
            lowered += int(np.sum(g < -((-np.arange(top)) // i)))
        ok &= check_C(F.G, sorted(F.G), top, F.kmax)
        for i1, r1, k, t in F.pairs:                        # Lemma: a marked pair forces g <= k-1
            T = t + F.W + 2 * h
            q = r1 + (k - 1) * T - h
            if k >= 3 and i1 + T in F.G and q < top:
                ok &= F.G[i1 + T][q] <= k - 1
                npairs += 1
    # negative control: lowering one row by one below the exact speed must be caught
    (L, h, m, j0, H0, H1, tmax, p), mk, F = fields[0]
    band = np.zeros_like(mk)
    band[:, H0:H1] = mk[:, H0:H1]
    _, OUT, _ = exact_speeds(band, L, F.H)
    g = F.G[F.last].copy()
    tight = np.nonzero(OUT[F.last][: F.H + 1] == g)[0]
    g[tight[len(tight) // 2]] -= 1
    ctrl = not np.all(OUT[F.last][: F.H + 1] <= g)
    ok &= ctrl and npairs > 1000 and lowered > 1000
    report(4, ok, "%d generated fields, %d points: all speeds attainable, properties (C),(U),(I), caps, and %d "
           "marked pairs obeyed. Control (one speed too low) rejected: %s." % (len(fields), pts, npairs, ctrl))


# ---------------------------------------------------------------- claim 5: regularisation, calibration
def regularise(g, J, W):
    n = len(g)
    best = g.copy()
    for s in range(1, int(g.max()) * W // J + 2):
        cand = np.full(n, INF, dtype=np.int64)
        cand[: n - s] = g[s:] + cdiv(J * s, W)
        best = np.minimum(best, cand)
    return best


def calibration(G, h, W, tmax, box, rng, shift=True):
    """Integer weights w(i,r,t).  Returns (S, A, E, Ebound_ok) for the inequality S >= A - E."""
    i0, i1, r0, r1 = box
    H = len(next(iter(G.values())))
    c = rng.integers(1, 6, size=3)
    rr = np.arange(H)

    def w(i, r, t):
        ti = max(0, min(i - i0, i1 - i)) if i0 <= i <= i1 else 0
        tr = np.maximum(0, np.minimum(r - r0, r1 - r))
        return ti * np.minimum(tr, 40) * max(0, int(c[0]) * (tmax - t) + int(c[1]))

    S = A = E = 0
    eok = True
    for t in range(W, tmax + 1, 3):
        T = t + W + 2 * h
        for i in range(i0, i1 + 1):
            g, tg = G[i], G[i + T]
            sel = np.arange(r0, r1 + 1)
            k0 = g[sel]
            ww = w(i, sel, t)
            q = sel + (k0 - 1) * T - h
            S += int(np.sum(ww * (tg[q] >= k0)))
            q2 = sel + k0 * T - h
            e1 = tg[q2] >= k0 + 1
            E += int(np.sum(ww * e1))
            for extra in (2, 3, 5):                       # larger k never contribute
                q3 = sel + (k0 + extra - 1) * T - h
                eok &= bool(np.all(tg[q3] <= k0 + extra - 1))
            lo, hi = int((sel + k0 * T).min()), int((sel + k0 * T).max())
            eok &= int(np.sum(e1)) <= h * (int(tg[: hi + 1].max()) + 2 + Fr(hi - lo + 1 + h, W))
        for i in range(i0, i1 + T + 1):
            if i not in G:
                continue
            g = G[i]
            gm = int(g[: r1 + 1 + (int(G[i0][: r1 + 1].max()) + 2) * T].max())
            wy = w(i, rr, t)
            A += int(np.sum(w(i - T, rr - T + h, t)))      # k = 2
            for k in range(3, gm + 1):
                A += int(np.sum((g >= k) * (w(i - T, rr - (k - 1) * T + h, t) - wy)))
    return S, A, E, eok


def claim5(fields, rng):
    ok = True
    nbad = npts = ncal = maxdeg = 0
    mink = 10**9
    for idx, ((L, h, m, j0, H0, H1, tmax, p), mk, F) in enumerate(fields):
        W = F.W
        J = [2, 3, 5, 8][idx % 4]
        GJ = {i: regularise(g, J, W) for i, g in F.G.items()}
        top = F.H + 1 - (F.kmax * W // J + 2)
        for i, g in F.G.items():
            q = GJ[i]
            ok &= bool(np.all(q <= g)) and bool(np.all(q[i:top] >= 2))
            ok &= check_U(q, W, top) and check_I(q, W, top)
            for s in range(1, 3 * W, 2):
                ok &= bool(np.all(q[: top - s] <= q[s:top] + cdiv(J * s, W)))      # (D)
            for a, b in ((H0, H1), (0, top), (H0 + 17, H0 + 90)):
                bad = int(np.sum(q[a:b] < g[a:b]))
                ok &= bad * J <= W * (2 * int(g[a:b].max()) + Fr(2 * (b - a), W))
                nbad += bad
                npts += b - a
        ok &= check_C(GJ, sorted(GJ), top, F.kmax)
        # degree of second marks
        for t0 in range(3):
            i = int(rng.integers(j0 * h + tmax, F.last - W - 2 * h))
            for z in rng.integers(H0, H1, size=40):
                ks = set()
                for t in range(W, tmax + 1):
                    for k in range(2, F.kmax):
                        r = z - (k - 1) * t
                        if r < H0:
                            break
                        T = t + W + 2 * h
                        if i - t >= j0 * h and GJ[i - t][r] == k and GJ[i - t + T][r + (k - 1) * T - h] >= k:
                            ks.add(k)
                if ks:
                    ok &= max(ks) - min(ks) <= 1 + cdiv(J * tmax, W)
                    maxdeg = max(maxdeg, max(ks) - min(ks))
        if idx % 2 == 0:
            box = (j0 * h, F.last - (tmax + W + 2 * h), H0, H0 + 150)
            if box[1] - box[0] >= 2:
                for G in (F.G, GJ):
                    S, A, E, eok = calibration(G, h, W, tmax, box, rng)
                    ok &= eok and S >= A - E
                    ncal += 1
                    mink = min(mink, S - A + E)
    # negative control: a field without property (C) violates the inequality
    (L, h, m, j0, H0, H1, tmax, p), mk, F = fields[0]
    fake = {i: np.where(np.arange(F.H + 1) >= 0, 2 + 3 * ((i // 7) % 2), 0) for i in F.G}
    box = (j0 * h, F.last - (tmax + F.W + 2 * h), H0, H0 + 150)
    S, A, E, eok = calibration(fake, h, F.W, tmax, box, rng)
    ctrl = not (eok and S >= A - E)
    ok &= ctrl and ncal >= 4
    report(5, ok, "regularised fields keep (C),(U),(I),(D), bad points within the bound (%d of %d), spread of k at a "
           "second mark at most %d. Calibration inequality exact on %d weighted fields. Control (not closed) fails: %s."
           % (nbad, npts, maxdeg, ncal, ctrl))


# ---------------------------------------------------------------- claim 6: decoupling inequality
def exp_upper(x):
    """rational upper bound of exp(x), x a Fraction, |x| <= 20: exp(-y) <= 1/sum_{n<=60} y^n/n!."""
    y, s, term = abs(x), Fr(1), Fr(1)
    for n in range(1, 61):
        term = term * y / n
        s += term
    if x <= 0:
        return 1 / s
    return s + term * 2       # tail: ratio y/61 < 1/2


def exp_lower(x):
    return 1 / exp_upper(-x)


def claim6(rng):
    ok = True
    cnt = 0
    for t in range(40):
        n = 9
        pr = Fr(int(rng.integers(1, 6)), 10)
        allp = list(itertools.combinations(range(n), 2))
        sz = int(rng.integers(3, 14))
        S = [allp[i] for i in rng.choice(len(allp), size=sz, replace=False)]
        prob = Fr(0)
        for bits in range(2**n):
            if any((bits >> a) & 1 and (bits >> b) & 1 for a, b in S):
                continue
            c = bin(bits).count("1")
            prob += pr**c * (1 - pr) ** (n - c)
        mu = pr**2 * len(S)
        delta = sum(pr ** len(set(A) | set(B)) for A in S for B in S if A != B and set(A) & set(B))
        ok &= prob <= exp_upper(-mu + delta / 2)
        cnt += 1
    # negative control: without the overlap term the bound is false (star of 60 pairs, p = 1/5)
    pr, s = Fr(1, 5), 60
    star = 1 - pr + pr * (1 - pr) ** s
    ctrl = star > exp_upper(-pr**2 * s)
    ok &= ctrl
    report(6, ok, "P(no marked pair) <= exp(-mu+Delta/2) on %d random pair systems, exact enumeration. "
           "Control: exp(-mu) alone is violated by a star: %s." % (cnt, ctrl))


# ---------------------------------------------------------------- claim 1: constants
def claim1():
    x, y, b, a = sp.symbols("x y b a", positive=True)
    f = 2 * x - x**2
    l = f / (2 * y)
    F = l - b * sp.diff(l**2 / 2, x) - b**2 / 2 * sp.diff(l**2 / 2, y)      # continuum cost density
    bstar = sp.solve(sp.diff(F, b), b)
    ok = len(bstar) == 1 and sp.simplify(bstar[0] - y * sp.diff(f, x) / f) == 0
    ok &= sp.simplify(sp.diff(F, b, 2) - 2 * (f**2 / (8 * y**3))) == 0
    Fmin = sp.simplify(F.subs(b, bstar[0]))
    ok &= sp.simplify(Fmin * y - (f / 2 - sp.diff(f, x) ** 2 / 8)) == 0
    c = sp.integrate(sp.expand(sp.simplify(Fmin * y)), (x, 0, 1))
    ok &= c == sp.Rational(1, 6)
    lower = sp.Rational(1, 3) * c
    upper = sp.limit((a / 4 - sp.Rational(1, 12)) / 3, a, 1)
    ok &= lower == upper == sp.Rational(1, 18)
    # the curve of the upper half is the optimal curve of the lower half: b/y = f'/f
    bx = x * (2 - x) / (2 * (1 - x))
    ok &= sp.simplify(1 / bx - sp.diff(f, x) / f) == 0
    ctrl = sp.integrate(sp.expand(f / 2 - sp.diff(f, x) ** 2 / 4), (x, 0, 1)) != c      # wrong second-order term
    ok &= bool(ctrl)
    report(1, ok, "constants only: density minimum integrates to %s, lower half %s, upper half %s. "
           "The limit theorem itself is proved in proof.md, not by this program." % (c, lower, upper))


def main():
    rng = np.random.default_rng(20261229)
    claim1()
    claim2(rng)
    claim3(rng)
    fields = make_fields(rng, 3)
    claim4(fields)
    claim5(fields, rng)
    claim6(rng)
    good = len(RESULTS) == 6 and all(RESULTS.values())
    print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
E
time timeout 900 python3 -I verify.py 2>&1 | tail -30
````

### TOOL RESULT  2026-12-29T18:01:20

````
CLAIM 1: PASS  constants only: density minimum integrates to 1/6, lower half 1/18, upper half 1/18. The limit theorem itself is proved in proof.md, not by this program.
CLAIM 2: PASS  ramp criterion = relaxation on all stacks L<=3 (P_1(1/2)=1/2^1, P_2(1/2)=3/2^5, P_3(1/2)=84/2^14) and 840 random stacks 4<=L<=10 (493 with a ramp). Control with reversed stacks: 121 mismatches.
CLAIM 3: PASS  no ramp on 240 stacks after clearing low marks and forbidden pairs (control: 37 of them had a ramp before the pairs were cleared). Pair count below its bound, largest ratio 0.299.
Traceback (most recent call last):
  File "/WORK/PC-9013964/out/verify.py", line 561, in <module>
    sys.exit(main())
             ^^^^^^
  File "/WORK/PC-9013964/out/verify.py", line 551, in main
    fields = make_fields(rng, 3)
             ^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9013964/out/verify.py", line 324, in make_fields
    out.append((c, mk, Field(mk, L, h, m, j0, H0, H1, tmax, Hdom)))
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9013964/out/verify.py", line 259, in __init__
    assert W + h <= dl + 0 and dl < W + 2 * h
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError

real	0m2.543s
user	0m2.497s
sys	0m0.046s
````

### TOOL CALL Bash  2026-12-29T18:01:26

````
command:
cd /WORK/PC-9013964/out; python3 -I - <<'E'
s=open('verify.py').read()
s=s.replace("jj = (i2 + W + h) // h","jj = cdiv(i2 + W + h, h)").replace("assert W + h <= dl + 0 and dl < W + 2 * h","assert W + h <= dl < W + 2 * h")
s=s.replace("((8, Fr(6, 5), 1), (10, Fr(11, 10), 1), (12, Fr(3, 2), 1), (12, Fr(21, 20), 2))","((10, Fr(3, 2), 1), (14, Fr(3, 2), 1), (14, Fr(2), 1), (14, Fr(6, 5), 1), (16, Fr(2), 2))")
s=s.replace("[0.15, 0.3, 0.6][t % 3]","[0.3, 0.5, 0.9][t % 3]")
open('verify.py','w').write(s)
E
time timeout 1800 python3 -I verify.py 2>&1 | tail -30
````

### TOOL RESULT  2026-12-29T18:01:29

````
CLAIM 1: PASS  constants only: density minimum integrates to 1/6, lower half 1/18, upper half 1/18. The limit theorem itself is proved in proof.md, not by this program.
CLAIM 2: PASS  ramp criterion = relaxation on all stacks L<=3 (P_1(1/2)=1/2^1, P_2(1/2)=3/2^5, P_3(1/2)=84/2^14) and 840 random stacks 4<=L<=10 (493 with a ramp). Control with reversed stacks: 121 mismatches.
CLAIM 3: PASS  no ramp on 300 stacks after clearing low marks and forbidden pairs (control: 264 of them had a ramp before the pairs were cleared). Pair count below its bound, largest ratio 0.299.
Traceback (most recent call last):
  File "/WORK/PC-9013964/out/verify.py", line 561, in <module>
    sys.exit(main())
             ^^^^^^
  File "/WORK/PC-9013964/out/verify.py", line 552, in main
    claim4(fields)
  File "/WORK/PC-9013964/out/verify.py", line 334, in claim4
    INC, OUT, _ = exact_speeds(band, L, F.H)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9013964/out/verify.py", line 49, in exact_speeds
    m = mk[i] & (inc < INF)
        ~~~~~~^~~~~~~~~~~~~
ValueError: operands could not be broadcast together with shapes (1981,) (1980,) 

real	0m3.544s
user	0m3.496s
sys	0m0.049s
````

### TOOL CALL Bash  2026-12-29T18:01:35

````
command:
cd /WORK/PC-9013964/out; sed -i 's/m = mk\[i\] & (inc < INF)/m = mk[i][: H + 1] \& (inc < INF)/' verify.py
cat > /tmp/t_pc.py <<'E'
import sys,time,importlib.util
sp=importlib.util.spec_from_file_location("v",sys.argv[1]);v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v)
import numpy as np
rng=np.random.default_rng(1)
t=time.time();f=v.make_fields(rng,1);print("make",time.time()-t,[ (len(F.pairs),F.altered_top,F.A) for _,_,F in f])
t=time.time();v.claim4(f);print(time.time()-t)
t=time.time();v.claim5(f,rng);print(time.time()-t)
t=time.time();v.claim6(rng);print(time.time()-t)
E
timeout 1500 python3 -I /tmp/t_pc.py $PWD/verify.py 2>&1 | tail -30
````

### TOOL RESULT  2026-12-29T18:03:35

````
Command did not complete within its 120s timeout and was moved to the background (ID: bt4onau9y). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-9013964/out; directory changes made by the backgrounded command do not apply to subsequent commands.
````

## ASSISTANT  2026-12-29T18:03:39

Rerunning in parallel parts, with a timing for each lemma, to find the slow piece.

### TOOL CALL Bash  2026-12-29T18:03:44

````
command:
cd /WORK/PC-9013964; P=$(pgrep -u $USER -f "python3 -I /tmp/t_pc.py $PWD/out/verify.py"); for q in $P; do tr '\0' ' ' </proc/$q/cmdline; echo " pid $q"; kill $q; done
cat > scripts/part.py <<'E'
import sys,time,cProfile,pstats,importlib.util
sp=importlib.util.spec_from_file_location("v",sys.argv[1]);v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v)
import numpy as np
part,case=sys.argv[2],int(sys.argv[3])
rng=np.random.default_rng(1+case)
v.CASES=v.CASES[case:case+1]
t=time.time()
pr=cProfile.Profile();pr.enable()
if part=="6": v.claim6(rng)
else:
    f=v.make_fields(rng,1);F=f[0][2];print("case",case,"make %.1f"%(time.time()-t),"pairs",len(F.pairs),"top",F.altered_top,F.A,"kmax",F.kmax,flush=True)
    t=time.time()
    if part=="4": v.claim4(f)
    if part=="5": v.claim5(f,rng)
print(part,case,"%.1f s"%(time.time()-t),flush=True)
pr.disable()
import io;s=io.StringIO();pstats.Stats(pr,stream=s).sort_stats("tottime").print_stats(5);print("\n".join(s.getvalue().splitlines()[7:14]))
E
export OMP_NUM_THREADS=1
pids=""
for a in "4 0" "4 2" "4 4" "4 7" "5 0" "5 2" "5 4" "5 7" "6 0"; do set -- $a; timeout 100 python3 -I scripts/part.py out/verify.py $1 $2 > runs/part_$1_$2.log 2>&1 & pids="$pids $!"; done
wait $pids; tail -n 9 runs/part_*.log | cut -c1-170
````

### TOOL RESULT  2026-12-29T18:05:24

````
timeout 1500 python3 -I /tmp/t_pc.py /WORK/PC-9013964/out/verify.py  pid 3894659
 pid 3894661
[1]   Exit 124                timeout 100 python3 -I scripts/part.py out/verify.py $1 $2 > runs/part_$1_$2.log 2>&1
[3]   Exit 124                timeout 100 python3 -I scripts/part.py out/verify.py $1 $2 > runs/part_$1_$2.log 2>&1
[5]   Exit 1                  timeout 100 python3 -I scripts/part.py out/verify.py $1 $2 > runs/part_$1_$2.log 2>&1
[6]   Exit 1                  timeout 100 python3 -I scripts/part.py out/verify.py $1 $2 > runs/part_$1_$2.log 2>&1
[7]   Exit 1                  timeout 100 python3 -I scripts/part.py out/verify.py $1 $2 > runs/part_$1_$2.log 2>&1
[8]-  Exit 1                  timeout 100 python3 -I scripts/part.py out/verify.py $1 $2 > runs/part_$1_$2.log 2>&1
[9]+  Done                    timeout 100 python3 -I scripts/part.py out/verify.py $1 $2 > runs/part_$1_$2.log 2>&1
[2]-  Exit 124                timeout 100 python3 -I scripts/part.py out/verify.py $1 $2 > runs/part_$1_$2.log 2>&1
[4]+  Exit 124                timeout 100 python3 -I scripts/part.py out/verify.py $1 $2 > runs/part_$1_$2.log 2>&1
==> runs/part_4_0.log <==
case 0 make 0.0 pairs 347 top 391 990 kmax 125

==> runs/part_4_2.log <==
case 2 make 0.0 pairs 685 top 268 720 kmax 104

==> runs/part_4_4.log <==
case 4 make 0.0 pairs 952 top 579 1200 kmax 151

==> runs/part_4_7.log <==
case 7 make 0.0 pairs 941 top 306 990 kmax 111

==> runs/part_5_0.log <==
    if part=="5": v.claim5(f,rng)
                  ^^^^^^^^^^^^^^^
  File "/WORK/PC-9013964/out/verify.py", line 427, in claim5
    GJ = {i: regularise(g, J, W) for i, g in F.G.items()}
             ^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9013964/out/verify.py", line 372, in regularise
    cand[: n - s] = g[s:] + cdiv(J * s, W)
    ~~~~^^^^^^^^^
ValueError: could not broadcast input array from shape (0,) into shape (1979,)

==> runs/part_5_2.log <==
    if part=="5": v.claim5(f,rng)
                  ^^^^^^^^^^^^^^^
  File "/WORK/PC-9013964/out/verify.py", line 427, in claim5
    GJ = {i: regularise(g, J, W) for i, g in F.G.items()}
             ^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9013964/out/verify.py", line 372, in regularise
    cand[: n - s] = g[s:] + cdiv(J * s, W)
    ~~~~^^^^^^^^^
ValueError: could not broadcast input array from shape (0,) into shape (2159,)

==> runs/part_5_4.log <==
    if part=="5": v.claim5(f,rng)
                  ^^^^^^^^^^^^^^^
  File "/WORK/PC-9013964/out/verify.py", line 427, in claim5
    GJ = {i: regularise(g, J, W) for i, g in F.G.items()}
             ^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9013964/out/verify.py", line 372, in regularise
    cand[: n - s] = g[s:] + cdiv(J * s, W)
    ~~~~^^^^^^^^^
ValueError: could not broadcast input array from shape (0,) into shape (2399,)

==> runs/part_5_7.log <==
    if part=="5": v.claim5(f,rng)
                  ^^^^^^^^^^^^^^^
  File "/WORK/PC-9013964/out/verify.py", line 427, in claim5
    GJ = {i: regularise(g, J, W) for i, g in F.G.items()}
             ^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9013964/out/verify.py", line 372, in regularise
    cand[: n - s] = g[s:] + cdiv(J * s, W)
    ~~~~^^^^^^^^^
ValueError: could not broadcast input array from shape (0,) into shape (1979,)

==> runs/part_6_0.log <==
CLAIM 6: PASS  P(no marked pair) <= exp(-mu+Delta/2) on 40 random pair systems, exact enumeration. Control: exp(-mu) alone is violated by a star: True.
6 0 0.1 s
    37144    0.013    0.000    0.017    0.000 /PYTHON/lib/python3.12/fractions.py:317(_from_coprime_ints)
    95318    0.010    0.000    0.010    0.000 /WORK/PC-9013964/out/verify.py:504(<genexpr>)
    44395    0.009    0.000    0.009    0.000 {built-in method math.gcd}
    20480    0.008    0.000    0.017    0.000 {built-in method builtins.any}
````

### TOOL CALL Bash  2026-12-29T18:05:53

````
command:
cd /WORK/PC-9013964; python3 -I - <<'E'
s=open('out/verify.py').read()
s=s.replace('''def exact_speeds(mk''','''def field_step(prev, kmax):
    """free_step for fields: negative heights carry the label 1, so r = (r-k)+k is allowed for all k > r."""
    return np.minimum(free_step(prev, kmax), np.arange(1, len(prev) + 1))


def exact_speeds(mk''',1)
s=s.replace("g = free_step(g, kmax)\n                i1","g = field_step(g, kmax)\n                i1").replace("tr = free_step(beta, kmax)","tr = field_step(beta, kmax)").replace("<= free_step(G[i], kmax)[:top]","<= field_step(G[i], kmax)[:top]")
s=s.replace("    for s in range(1, int(g.max()) * W // J + 2):","    for s in range(1, min(n, int(g.max()) * W // J + 2)):")
open('out/verify.py','w').write(s)
E
cat >> notes.md <<'E'
- Edge case found by the test: use heights in all of Z, label 1 below height 0 (cap max(1,ceil((a+1)/j))). Then no infinite labels. Truth of labels needs j0>=3.
E
export OMP_NUM_THREADS=1; pids=""
for c in 0 1 2 3 4 5 6 7; do for q in 4 5; do timeout 100 python3 -I scripts/part.py out/verify.py $q $c > runs/part_${q}_$c.log 2>&1 & pids="$pids $!"; [ $(jobs -rp | wc -l) -ge 12 ] && wait -n; done; done
wait $pids 2>/dev/null; for f in runs/part_[45]_?.log; do echo "== $f"; grep -v "^ *[0-9]* .*{" $f | head -5| cut -c1-330; done
````

### TOOL RESULT  2026-12-29T18:05:55

````
[1]   Done                    timeout 100 python3 -I scripts/part.py out/verify.py $q $c > runs/part_${q}_$c.log 2>&1
[3]   Done                    timeout 100 python3 -I scripts/part.py out/verify.py $q $c > runs/part_${q}_$c.log 2>&1
[5]   Done                    timeout 100 python3 -I scripts/part.py out/verify.py $q $c > runs/part_${q}_$c.log 2>&1
[7]   Done                    timeout 100 python3 -I scripts/part.py out/verify.py $q $c > runs/part_${q}_$c.log 2>&1
[11]   Done                    timeout 100 python3 -I scripts/part.py out/verify.py $q $c > runs/part_${q}_$c.log 2>&1
== runs/part_4_0.log
case 0 make 0.0 pairs 347 top 391 990 kmax 125
CLAIM 4: FAIL  1 generated fields, 89100 points: all speeds attainable, properties (C),(U),(I), caps, and 311 marked pairs obeyed. Control (one speed too low) rejected: True.
4 0 0.1 s
       45    0.030    0.001    0.056    0.001 /WORK/PC-9013964/out/verify.py:297(check_I)
     2762    0.008    0.000    0.010    0.000 /PYTHON/lib/python3.12/site-packages/numpy/lib/_function_base_impl.py:1391(diff)
== runs/part_4_1.log
case 1 make 0.0 pairs 1351 top 364 990 kmax 125
CLAIM 4: PASS  1 generated fields, 89100 points: all speeds attainable, properties (C),(U),(I), caps, and 1141 marked pairs obeyed. Control (one speed too low) rejected: True.
4 1 0.1 s
       45    0.030    0.001    0.057    0.001 /WORK/PC-9013964/out/verify.py:297(check_I)
        1    0.013    0.013    0.037    0.037 /WORK/PC-9013964/out/verify.py:224(__init__)
== runs/part_4_2.log
case 2 make 0.0 pairs 685 top 268 720 kmax 104
CLAIM 4: FAIL  1 generated fields, 112320 points: all speeds attainable, properties (C),(U),(I), caps, and 597 marked pairs obeyed. Control (one speed too low) rejected: True.
4 2 0.2 s
       52    0.031    0.001    0.058    0.001 /WORK/PC-9013964/out/verify.py:297(check_I)
     2801    0.008    0.000    0.010    0.000 /PYTHON/lib/python3.12/site-packages/numpy/lib/_function_base_impl.py:1391(diff)
== runs/part_4_3.log
case 3 make 0.0 pairs 159 top 244 720 kmax 104
CLAIM 4: FAIL  1 generated fields, 112320 points: all speeds attainable, properties (C),(U),(I), caps, and 138 marked pairs obeyed. Control (one speed too low) rejected: True.
4 3 0.2 s
       52    0.031    0.001    0.058    0.001 /WORK/PC-9013964/out/verify.py:297(check_I)
     2801    0.009    0.000    0.010    0.000 /PYTHON/lib/python3.12/site-packages/numpy/lib/_function_base_impl.py:1391(diff)
== runs/part_4_4.log
case 4 make 0.0 pairs 952 top 579 1200 kmax 151
CLAIM 4: FAIL  1 generated fields, 117600 points: all speeds attainable, properties (C),(U),(I), caps, and 846 marked pairs obeyed. Control (one speed too low) rejected: True.
4 4 0.2 s
       49    0.039    0.001    0.073    0.001 /WORK/PC-9013964/out/verify.py:297(check_I)
     3492    0.011    0.000    0.012    0.000 /PYTHON/lib/python3.12/site-packages/numpy/lib/_function_base_impl.py:1391(diff)
== runs/part_4_5.log
case 5 make 0.0 pairs 644 top 231 760 kmax 86
CLAIM 4: FAIL  1 generated fields, 111720 points: all speeds attainable, properties (C),(U),(I), caps, and 525 marked pairs obeyed. Control (one speed too low) rejected: True.
4 5 0.2 s
       49    0.027    0.001    0.051    0.001 /WORK/PC-9013964/out/verify.py:297(check_I)
        1    0.008    0.008    0.026    0.026 /WORK/PC-9013964/out/verify.py:224(__init__)
== runs/part_4_6.log
case 6 make 0.0 pairs 564 top 165 495 kmax 100
CLAIM 4: FAIL  1 generated fields, 81180 points: all speeds attainable, properties (C),(U),(I), caps, and 371 marked pairs obeyed. Control (one speed too low) rejected: True.
4 6 0.1 s
       41    0.025    0.001    0.047    0.001 /WORK/PC-9013964/out/verify.py:297(check_I)
     2302    0.007    0.000    0.008    0.000 /PYTHON/lib/python3.12/site-packages/numpy/lib/_function_base_impl.py:1391(diff)
== runs/part_4_7
[... 3986 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T18:06:13

````
command:
cd /WORK/PC-9013964; tail -3 runs/part_5_6.log | cut -c1-200; grep -B3 Error runs/part_5_7.log | cut -c1-200
python3 -I - <<'E'
s=open('out/verify.py').read()
# synthetic inserts
s=s.replace("def __init__(self, mk, L, h, m, j0, H0, H1, tmax, Hdom):","def __init__(self, mk, L, h, m, j0, H0, H1, tmax, Hdom, rng=None):")
s=s.replace('''            diff = np.nonzero(new < cap(j + 1))[0]
''','''            if rng is not None and j % 3 == 0:       # synthetic field: a run of low speeds with a staircase above it
                for _ in range(3):
                    a = int(rng.integers(H0 // h, H1 // h))
                    v = int(rng.integers(2, max(3, int(new[a]) + 1)))
                    a1 = a + m + int(rng.integers(0, 6))
                    while v < kmax and a < A:
                        new[a:a1] = np.minimum(new[a:a1], v)
                        a, a1, v = a1, a1 + m + int(rng.integers(0, 2)), v + 1
            diff = np.nonzero(new < cap(j + 1))[0]
''')
s=s.replace('''            out.append((c, mk, Field(mk, L, h, m, j0, H0, H1, tmax, Hdom)))
''','''            if synthetic:
                mk[:] = False
            out.append((c, mk, Field(mk, L, h, m, j0, H0, H1, tmax, Hdom, rng if synthetic else None)))
''').replace("def make_fields(rng, reps):","def make_fields(rng, reps, synthetic=False):")
open('out/verify.py','w').write(s)
E
cat > scripts/diag.py <<'E'
import sys,importlib.util
sp=importlib.util.spec_from_file_location("v",sys.argv[1]);v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v)
import numpy as np
case=int(sys.argv[2]);syn=sys.argv[3]=="s"
rng=np.random.default_rng(5+case);v.CASES=v.CASES[case:case+1]
from collections import Counter
c=Counter()
for (L,h,m,j0,H0,H1,tmax,p),mk,F in v.make_fields(rng,2,syn):
    W=F.W;top=F.H+1
    c['alt>=top']+=F.altered_top>=F.A-1
    if not syn:
        b=np.zeros_like(mk);b[:,H0:H1]=mk[:,H0:H1];INC,OUT,_=v.exact_speeds(b,L,F.H)
        for i,g in F.G.items(): c['truth']+=not np.all((OUT if i%h==0 else INC)[i][:top]<=g)
        for i1,r1,k,t in F.pairs:
            T=t+W+2*h;q=r1+(k-1)*T-h
            if k>=3 and i1+T in F.G and q<top: c['npair']+=1;c['pair']+=not F.G[i1+T][q]<=k-1
    c['C']+=not v.check_C(F.G,sorted(F.G),top,F.kmax)
    for i,g in F.G.items():
        c['ge2']+=not np.all(g[i:]>=2);c['cap']+=not np.all(g*i<=np.arange(top)+h+i)
        c['U']+=not v.check_U(g,W,top);c['I']+=not v.check_I(g,W,top)
    for J in (2,5):
        Q={i:v.regularise(g,J,W) for i,g in F.G.items()};tp=top-(F.kmax*W//J+2)
        c['JC']+=not v.check_C(Q,sorted(Q),tp,F.kmax)
        for i,g in F.G.items():
            q=Q[i];c['JU']+=not v.check_U(q,W,tp);c['JI']+=not v.check_I(q,W,tp);c['Jge2']+=not np.all(q[i:tp]>=2)
            c['JD']+=sum(not np.all(q[:tp-s]<=q[s:tp]+v.cdiv(J*s,W)) for s in range(1,3*W,2))
            bad=int(np.sum(q[H0:H1]<g[H0:H1]));c['nbad']+=bad;c['badbound']+=bad*J>W*(2*int(g[H0:H1].max())+2*(H1-H0)/W)
        box=(j0*h,F.last-(tmax+W+2*h),H0,H0+150)
        c['boxw']=box[1]-box[0]
        if box[1]-box[0]>=2:
            for G in (F.G,Q):
                S,A,E,eok=v.calibration(G,h,W,tmax,box,rng);c['ncal']+=1;c['cal']+=not S>=A-E;c['eok']+=not eok;c['eq']+=S==A-E;c['E>0']+=E>0
print(case,'syn' if syn else 'gen',dict(c))
E
export OMP_NUM_THREADS=1; (for c in 0 1 2 3 4 5 6 7; do for q in g s; do echo $c $q; done; done) | xargs -P 12 -L1 timeout 100 python3 -I scripts/diag.py out/verify.py 2>&1 | cut -c1-420
````

### TOOL RESULT  2026-12-29T18:06:15

````
File "numpy/random/_generator.pyx", line 677, in numpy.random._generator.Generator.integers
  File "numpy/random/_bounded_integers.pyx", line 1334, in numpy.random._bounded_integers._rand_int64
ValueError: low >= high
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "numpy/random/_generator.pyx", line 677, in numpy.random._generator.Generator.integers
  File "numpy/random/_bounded_integers.pyx", line 1334, in numpy.random._bounded_integers._rand_int64
ValueError: low >= high
5 syn {'alt>=top': 0, 'C': 0, 'ge2': 0, 'cap': 0, 'U': 0, 'I': 0, 'JC': 0, 'JU': 0, 'JI': 0, 'Jge2': 0, 'JD': 0, 'nbad': 1222, 'badbound': 0, 'boxw': 3, 'ncal': 8, 'cal': 0, 'eok': 0, 'eq': 0, 'E>0': 0}
1 syn {'alt>=top': 0, 'C': 0, 'ge2': 0, 'cap': 0, 'U': 0, 'I': 0, 'JC': 0, 'JU': 0, 'JI': 0, 'Jge2': 0, 'JD': 0, 'nbad': 1442, 'badbound': 0, 'boxw': 8, 'ncal': 8, 'cal': 0, 'eok': 0, 'eq': 0, 'E>0': 4}
0 syn {'alt>=top': 0, 'C': 0, 'ge2': 0, 'cap': 0, 'U': 0, 'I': 0, 'JC': 0, 'JU': 0, 'JI': 0, 'Jge2': 0, 'JD': 0, 'nbad': 1274, 'badbound': 0, 'boxw': 8, 'ncal': 8, 'cal': 0, 'eok': 0, 'eq': 0, 'E>0': 0}
0 gen {'alt>=top': 0, 'truth': 0, 'npair': 613, 'pair': 0, 'C': 0, 'ge2': 0, 'cap': 0, 'U': 0, 'I': 0, 'JC': 0, 'JU': 0, 'JI': 0, 'Jge2': 0, 'JD': 0, 'nbad': 0, 'badbound': 0, 'boxw': 8, 'ncal': 8, 'cal': 0, 'eok': 0, 'eq': 0, 'E>0': 0}
5 gen {'alt>=top': 0, 'truth': 0, 'npair': 1066, 'pair': 0, 'C': 0, 'ge2': 0, 'cap': 0, 'U': 0, 'I': 0, 'JC': 0, 'JU': 0, 'JI': 0, 'Jge2': 0, 'JD': 0, 'nbad': 0, 'badbound': 0, 'boxw': 3, 'ncal': 8, 'cal': 0, 'eok': 0, 'eq': 0, 'E>0': 0}
1 gen {'alt>=top': 0, 'truth': 0, 'npair': 2366, 'pair': 0, 'C': 0, 'ge2': 0, 'cap': 0, 'U': 0, 'I': 0, 'JC': 0, 'JU': 0, 'JI': 0, 'Jge2': 0, 'JD': 0, 'nbad': 0, 'badbound': 0, 'boxw': 8, 'ncal': 8, 'cal': 0, 'eok': 0, 'eq': 0, 'E>0': 0}
4 syn {'alt>=top': 0, 'C': 0, 'ge2': 0, 'cap': 0, 'U': 0, 'I': 0, 'JC': 0, 'JU': 0, 'JI': 0, 'Jge2': 0, 'JD': 0, 'nbad': 1369, 'badbound': 0, 'boxw': 16, 'ncal': 8, 'cal': 0, 'eok': 0, 'eq': 0, 'E>0': 4}
3 syn {'alt>=top': 0, 'C': 0, 'ge2': 0, 'cap': 0, 'U': 0, 'I': 0, 'JC': 0, 'JU': 0, 'JI': 0, 'Jge2': 0, 'JD': 0, 'nbad': 671, 'badbound': 0, 'boxw': 9, 'ncal': 8, 'cal': 0, 'eok': 0, 'eq': 0, 'E>0': 0}
2 syn {'alt>=top': 0, 'C': 0, 'ge2': 0, 'cap': 0, 'U': 0, 'I': 0, 'JC': 0, 'JU': 0, 'JI': 0, 'Jge2': 0, 'JD': 0, 'nbad': 474, 'badbound': 0, 'boxw': 9, 'ncal': 8, 'cal': 0, 'eok': 0, 'eq': 0, 'E>0': 0}
3 gen {'alt>=top': 0, 'truth': 0, 'npair': 327, 'pair': 0, 'C': 0, 'ge2': 0, 'cap': 0, 'U': 0, 'I': 0, 'JC': 0, 'JU': 0, 'JI': 0, 'Jge2': 0, 'JD': 0, 'nbad': 0, 'badbound': 0, 'boxw': 9, 'ncal': 8, 'cal': 0, 'eok': 0, 'eq': 0, 'E>0': 0}
4 gen {'alt>=top': 0, 'truth': 0, 'npair': 1684, 'pair': 0, 'C': 0, 'ge2': 0, 'cap': 0, 'U': 0, 'I': 0, 'JC': 0, 'JU': 0, 'JI': 0, 'Jge2': 0, 'JD': 0, 'nbad': 0, 'badbound': 0, 'boxw': 16, 'ncal': 8, 'cal': 0, 'eok': 0, 'eq': 0, 'E>0': 0}
2 gen {'alt>=top': 0, 'truth': 0, 'npair': 1311, 'pair': 0, 'C': 0, 'ge2': 0, 'cap': 0, 'U': 0, 'I': 0, 'JC': 0, 'JU': 0, 'JI': 0, 'Jge2': 0, 'JD': 0, 'nbad': 0, 'badbound': 0, 'boxw': 9, 'ncal': 8, 'cal': 0, 'eok': 0, 'eq': 0, 'E>0': 0}
6 gen {'alt>=top': 0, 'truth': 0, 'npair': 800, 'pair': 0, 'C': 0, 'ge2': 0, 'cap': 0, 'U': 0, 'I': 0, 'JC': 0, 'JU': 0, 'JI': 0, 'Jge2': 0, 'JD': 0, 'nbad': 0, 'badbound': 0, 'boxw': -4}
6 syn {'alt>=top': 0, 'C': 0, 'ge2': 0, 'cap': 0, 'U': 0, 'I': 0, 'JC': 0, 'JU': 0, 'JI': 0, 'Jge2': 0, 'JD': 0, 'nbad': 507, 'badbound': 0, 'boxw': -4}
7 syn {'alt>=top': 0, 'C': 0, 'ge2': 0, 'cap': 0, 'U': 0, 'I': 0, 'JC': 0, 'JU': 0, 'JI': 0, 'Jge2': 0, 'JD': 0, 'nbad': 1045, 'badbound': 0, 'boxw': 0}
7 gen {'alt>=top': 0, 'truth': 0, 'npair': 1474, 'pair': 0, 'C': 0, 'ge2': 0, 'cap': 0, 'U': 0, 'I': 0, 'JC': 0, 'JU': 0, 'JI': 0, 'Jge2': 0, 'JD': 0, 'nbad': 0, 'badbound': 0, 'boxw': 0}
````

### TOOL CALL Bash  2026-12-29T18:06:32

````
command:
cd /WORK/PC-9013964; python3 -I - <<'E'
s=open('out/verify.py').read()
s=s.replace("(60, 4, 2, 5, 70, 330, 28, 0.15), (60, 2, 5, 9, 64, 330, 28, 0.25)","(60, 4, 2, 5, 70, 330, 18, 0.20), (60, 2, 5, 9, 64, 330, 20, 0.25)")
s=s.replace('Returns (S, A, E, Ebound_ok) for the inequality S >= A - E.','''Returns (S, A, E, D, Ebound_ok).  Identity: S = A - E + D
    with E, D >= 0 (E: k > G(X), D: k < G(X)), hence S >= A - E.''')
s=s.replace("    S = A = E = 0\n","    S = A = E = D = 0\n")
s=s.replace("            for extra in (2, 3, 5):","""            for k in range(2, int(k0.max())):
                D += int(np.sum(ww * ((k0 > k) & (tg[sel + (k - 1) * T - h] <= k - 1))))
            for extra in (2, 3, 5):""")
s=s.replace("return S, A, E, eok","return S, A, E, D, eok").replace("S, A, E, eok = calibration","S, A, E, D, eok = calibration")
s=s.replace("ok &= eok and S >= A - E\n                    ncal += 1\n                    mink = min(mink, S - A + E)","ok &= eok and S == A - E + D and D >= 0\n                    ncal += 1\n                    npos += E > 0")
s=s.replace("    mink = 10**9\n","    npos = 0\n")
s=s.replace("        if idx % 2 == 0:\n            box = (j0 * h, F.last - (tmax + W + 2 * h), H0, H0 + 150)\n            if box[1] - box[0] >= 2:\n","        if idx % 2 == 0:\n            box = (j0 * h, F.last - (tmax + W + 2 * h), H0, H0 + 150)\n            if box[1] - box[0] >= 2:                         # room for columns\n")
s=s.replace("ok &= ctrl and ncal >= 4","ok &= ctrl and ncal >= 20 and nbad > 1000 and npos > 0")
s=s.replace('"second mark at most %d. Calibration inequality exact on %d weighted fields. Control (not closed) fails: %s."\n           % (nbad, npts, maxdeg, ncal, ctrl)','"second mark at most %d. Calibration identity exact on %d weighted fields (%d with offset loss). Control (not closed) fails: %s."\n           % (nbad, npts, maxdeg, ncal, npos, ctrl)')
s=s.replace("    claim5(fields, rng)\n    claim6","    claim5(fields[::3] + make_fields(rng, 2, synthetic=True), rng)\n    claim6")
s=s.replace("%d generated fields, %d points: all","%d generated fields, %d points. All")
open('out/verify.py','w').write(s)
E
sed -i 's/S,A,E,eok=v.cal/S,A,E,D,eok=v.cal/; s/not S>=A-E;/(S!=A-E+D);/; s/c\[.eq.\]+=S==A-E;/c["D>0"]+=D>0;/' scripts/diag.py
(for c in 0 2 4 6 7; do echo $c s; echo $c g; done) | xargs -P 12 -L1 timeout 100 python3 -I scripts/diag.py out/verify.py 2>&1 | grep -o "^[0-9] [a-z]*\|'boxw.*" | paste - - 
cd out; (time python3 -I verify.py) 2>&1 | tail -12
````

### TOOL CALL Bash  2026-12-29T18:06:41

````
command:
cd /WORK/PC-9013964; mkdir -p out/src out/runs; cat > out/src/pair_count.py <<'E'
#!/usr/bin/env python3
"""Independent illustration (not part of the proof): direct count of the excluded pairs of a barrier.
A barrier is a curve b with b'>=1, b(0)=0.  Speed field G(i,r) = least k with r <= k*L*b(i/L).
Counts (X,t): k=G(X), G(X+t(1,k-1)) >= k, heights K*L..M*K*L, and prints count/(L^3 log M).
The proof predicts a value >= 1/6 - o(1) for every curve, near 1/6 for b = x(2a-x)/(2(a-x)), a->1.
Usage: python3 -I pair_count.py L K M curve parameter"""
import math
import sys
import numpy as np

L, K, M, curve, par = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), sys.argv[4], float(sys.argv[5])
x = np.arange(1, L + 1) / L
if curve == "opt":
    b = x * (2 * par - x) / (2 * (par - x))
elif curve == "power":
    b = x + par * x**2
elif curve == "linear":
    b = (1 + par) * x
elif curve == "wave":
    b = x * (4 - x) / (2 * (2 - x)) + par * np.sin(9 * x) ** 2 * x / 20
if np.min(np.diff(b)) * L < 1:
    sys.exit("curve is not closed")
B = np.concatenate(([0.0], L * b))
rng = np.random.default_rng(7)
nc, nr = 400, 4000                       # stratified sample of columns and heights (log-uniform)
tot = 0.0
for c in range(nc):
    i = min(L, 1 + int((c + rng.random()) * L / nc))
    y = np.exp((np.arange(nr) + rng.random(nr)) * math.log(M) / nr)
    r = np.floor(K * L * y)
    k = np.ceil(r / B[i])
    t = np.arange(1, L - i + 1)
    if len(t) == 0:
        continue
    # G(Y) >= k  iff  r + (k-1) t > (k-1) B[i+t].  convex curves: the set of t is an interval from 1
    cnt = np.zeros(nr)
    for q in range(0, nr, 500):
        s = slice(q, q + 500)
        cnt[s] = np.sum(r[s, None] + (k[s, None] - 1) * t[None, :] > (k[s, None] - 1) * B[i + t][None, :], axis=1)
    tot += float(np.mean(cnt * K * L * y))          # dr = K L y d(log y)
print("L=%d K=%d M=%g %s %g  count/(L^3 log M) = %.4f" % (L, K, M, curve, par, tot / nc / L**2))
E
(for K in 8 16 32 64; do echo 3000 $K 8 opt 1.001; done; echo 3000 32 8 opt 1.2; echo 3000 32 8 opt 2; echo 3000 32 8 power 0.5; echo 3000 32 8 power 1; echo 3000 32 8 linear 1; echo 3000 32 8 linear 0.3; echo 3000 32 8 wave 1) | OMP_NUM_THREADS=1 xargs -P 11 -L1 timeout 110 python3 -I out/src/pair_count.py > out/runs/pair_count.txt 2>&1; sort out/runs/pair_count.txt
````

### TOOL RESULT  2026-12-29T18:06:44

````
6 syn	'boxw': 6, 'ncal': 8, 'cal': 0, 'eok': 0, 'D>0': 8, 'E>0': 0}
6 gen	'boxw': 6, 'ncal': 8, 'cal': 0, 'eok': 0, 'D>0': 8, 'E>0': 0}
7 syn	'boxw': 8, 'ncal': 8, 'cal': 0, 'eok': 0, 'D>0': 8, 'E>0': 0}
7 gen	'boxw': 8, 'ncal': 8, 'cal': 0, 'eok': 0, 'D>0': 8, 'E>0': 0}
0 syn	'boxw': 8, 'ncal': 8, 'cal': 0, 'eok': 0, 'D>0': 8, 'E>0': 0}
0 gen	'boxw': 8, 'ncal': 8, 'cal': 0, 'eok': 0, 'D>0': 8, 'E>0': 0}
4 syn	'boxw': 16, 'ncal': 8, 'cal': 0, 'eok': 0, 'D>0': 8, 'E>0': 4}
2 syn	'boxw': 9, 'ncal': 8, 'cal': 0, 'eok': 0, 'D>0': 8, 'E>0': 0}
4 gen	'boxw': 16, 'ncal': 8, 'cal': 0, 'eok': 0, 'D>0': 8, 'E>0': 0}
2 gen	'boxw': 9, 'ncal': 8, 'cal': 0, 'eok': 0, 'D>0': 8, 'E>0': 0}
CLAIM 1: PASS  constants only: density minimum integrates to 1/6, lower half 1/18, upper half 1/18. The limit theorem itself is proved in proof.md, not by this program.
CLAIM 2: PASS  ramp criterion = relaxation on all stacks L<=3 (P_1(1/2)=1/2^1, P_2(1/2)=3/2^5, P_3(1/2)=84/2^14) and 840 random stacks 4<=L<=10 (493 with a ramp). Control with reversed stacks: 121 mismatches.
CLAIM 3: PASS  no ramp on 300 stacks after clearing low marks and forbidden pairs (control: 264 of them had a ramp before the pairs were cleared). Pair count below its bound, largest ratio 0.299.
CLAIM 4: PASS  24 generated fields, 2395440 points. All speeds attainable, properties (C),(U),(I), caps, and 15406 marked pairs obeyed. Control (one speed too low) rejected: True.
CLAIM 5: PASS  regularised fields keep (C),(U),(I),(D), bad points within the bound (10480 of 2563220), spread of k at a second mark at most 2. Calibration identity exact on 24 weighted fields (2 with offset loss). Control (not closed) fails: True.
CLAIM 6: PASS  P(no marked pair) <= exp(-mu+Delta/2) on 40 random pair systems, exact enumeration. Control: exp(-mu) alone is violated by a star: True.
ALL CLAIMS PASS

real	0m10.532s
user	0m10.432s
sys	0m0.092s
````

### TOOL RESULT  2026-12-29T18:06:53

````
L=3000 K=16 M=8 opt 1.001  count/(L^3 log M) = 0.1571
L=3000 K=32 M=8 linear 0.3  count/(L^3 log M) = 0.8683
L=3000 K=32 M=8 linear 1  count/(L^3 log M) = 0.6264
L=3000 K=32 M=8 opt 1.001  count/(L^3 log M) = 0.1494
L=3000 K=32 M=8 opt 1.2  count/(L^3 log M) = 0.1981
L=3000 K=32 M=8 opt 2  count/(L^3 log M) = 0.3924
L=3000 K=32 M=8 power 0.5  count/(L^3 log M) = 0.4206
L=3000 K=32 M=8 power 1  count/(L^3 log M) = 0.3309
L=3000 K=32 M=8 wave 1  count/(L^3 log M) = 0.4482
L=3000 K=64 M=8 opt 1.001  count/(L^3 log M) = 0.1341
L=3000 K=8 M=8 opt 1.001  count/(L^3 log M) = 0.1603
````

### TOOL CALL Bash  2026-12-29T18:07:05

````
command:
cd /WORK/PC-9013964; python3 -I - <<'E'
s=open('out/src/pair_count.py').read()
s=s.replace("t = np.arange(1, L - i + 1)\n","t = np.arange(1, min(L - i, 6 * L // K + 1) + 1)      # longer pairs are left out, so the count is a lower estimate\n")
s=s.replace("nc, nr = 400, 4000","nc, nr = 300, 2000")
s=s.replace('''print("L=''','''loss = K * (M - 1) / (2 * L * math.log(M))      # mean rounding loss of 1/2 in the number of t
print("L=''').replace('''= %.4f" % (L''','''= %.4f, plus rounding loss %.4f: %.4f" % (L''').replace("tot / nc / L**2))","tot / nc / L**2, loss, tot / nc / L**2 + loss))")
open('out/src/pair_count.py','w').write(s)
E
(for a in "3000 16" "12000 16" "48000 16" "12000 64" "48000 64" "48000 128"; do echo $a 8 opt 1.001; done; echo 12000 32 8 opt 1.2;  echo 12000 32 8 power 0.5; echo 12000 32 8 power 1; echo 12000 32 8 linear 1; echo 12000 32 8 wave 1) | OMP_NUM_THREADS=1 xargs -P 11 -L1 timeout 110 python3 -I out/src/pair_count.py > out/runs/pair_count.txt 2>&1; sort -V out/runs/pair_count.txt; date -u
````

### TOOL RESULT  2026-12-29T18:07:44

````
L=3000 K=16 M=8 opt 1.001  count/(L^3 log M) = 0.1571, plus rounding loss 0.0090: 0.1661
L=12000 K=16 M=8 opt 1.001  count/(L^3 log M) = 0.1635, plus rounding loss 0.0022: 0.1658
L=12000 K=32 M=8 linear 1  count/(L^3 log M) = 0.6385, plus rounding loss 0.0045: 0.6430
L=12000 K=32 M=8 opt 1.2  count/(L^3 log M) = 0.2108, plus rounding loss 0.0045: 0.2153
L=12000 K=32 M=8 power 0.5  count/(L^3 log M) = 0.4335, plus rounding loss 0.0045: 0.4380
L=12000 K=32 M=8 power 1  count/(L^3 log M) = 0.3432, plus rounding loss 0.0045: 0.3477
L=12000 K=32 M=8 wave 1  count/(L^3 log M) = 0.4612, plus rounding loss 0.0045: 0.4657
L=12000 K=64 M=8 opt 1.001  count/(L^3 log M) = 0.1581, plus rounding loss 0.0090: 0.1671
L=48000 K=16 M=8 opt 1.001  count/(L^3 log M) = 0.1651, plus rounding loss 0.0006: 0.1657
L=48000 K=64 M=8 opt 1.001  count/(L^3 log M) = 0.1645, plus rounding loss 0.0022: 0.1667
L=48000 K=128 M=8 opt 1.001  count/(L^3 log M) = 0.1624, plus rounding loss 0.0045: 0.1669
Tue Dec 29 18:07:44 UTC 2026
````

### TOOL CALL Bash  2026-12-29T18:11:32

````
command:
cd /WORK/PC-9013964/out; cat > proof.md <<'E'
# The weak-disorder cost of the least steep Oslo ricepile is 1/18

## 0. Statement and conventions

**Theorem.** Let $P_L(p)$ be the probability that the pile started from slopes $z_i=2$ with fresh thresholds (2 with probability $p$, otherwise 1) relaxes to all slopes one. For every sequence with $p\to0$ and $pL\to\infty$,
$$R_L(p)=\frac{-\log P_L(p)}{p^2L^3\log(1/p)}\longrightarrow\frac1{18}.$$

Section 1 gives the ramp criterion. Section 2 proves $\limsup R_L\le1/18$. Sections 3 to 9 prove $\liminf R_L\ge1/18$.

What is new. The criterion and the bound $\limsup\le1/18$ are due to X. Zhang and Z. Cui (the note that posed the question). Sections 1 and 2 are a rewritten and rechecked version of their argument. Their note also has $\liminf R_L>0$ with a small constant, the split into about $\frac13\log(1/p)$ disjoint height bands, and the "up by at most one" property of a reachable family. The sharp bound $\liminf R_L\ge1/18$ is new.

Logs are natural. $x^+=\max(x,0)$. An *up* of an integer function $G$ on $\mathbb Z$ is a point $q$ with $G(q+1)>G(q)$. A *run* is a set of consecutive integers.

## 1. The criterion

Let $n_i=i(2L+1-i)/2$. Let $\Delta$ be the $L\times L$ matrix with $-1$ next to the diagonal, 2 on the diagonal, except $\Delta_{LL}=1$ (so $\Delta=1$ for $L=1$). Its inverse is $\min(i,j)$, which is nonnegative, and $\Delta n=\mathbf 1$. After $u_i$ topplings at each $i$ the slopes are $2\cdot\mathbf 1-\Delta u$. So the slopes are all one exactly when $u=n$.

Let $\xi(i,r)$, $1\le i\le L$, $r\ge1$, be independent Bernoulli($p$) bits, called *marks*. Put $\xi(i,0)=0$. When $u_i<n_i$ topplings have happened at $i$, use the threshold $1+\xi(i,n_i-u_i)$. When $u_i\ge n_i$, use fresh thresholds. Each bit is used for one threshold only, so this has the law of the experiment.

**Lemma 1.** The final slopes are not all one if and only if there is a nonzero $r\in\mathbb Z_{\ge0}^L$ with
$$2r_i-r_{i-1}-r_{i+1}\le\xi(i,r_i)\quad(1\le i\le L),\qquad r_0=0,\ r_{L+1}=r_L.\tag{1}$$

*Proof.* Condition (1) says $\Delta r\le\xi(\cdot,r)$. Then $\Delta r\le\mathbf 1$, and $r\le\Delta^{-1}\mathbf 1=n$ because the inverse is nonnegative. Let $w=n-r\ge0$. We claim that legal topplings never give $u_i>w_i$. Suppose site $i$ is the first to exceed, at a moment with $u_i=w_i$ and $u\le w$ elsewhere. Its slope is at most $(2\cdot\mathbf 1-\Delta w)_i=1+(\Delta r)_i$. If $r_i\ge1$ this is at most $1+\xi(i,r_i)$, the current threshold. If $r_i=0$ it is $1-r_{i-1}-r_{i+1}\le1$, at most any threshold. So $i$ cannot topple. The choice $r=0$ gives $u\le n$ always, so the relaxation stops. At a stable end $u\le n$ the vector $r=n-u$ satisfies (1), because the slopes $1+(\Delta r)_i$ do not exceed the thresholds, and for $r_i=0$ the left side of (1) is at most 0. If a nonzero solution $r$ of (1) exists, then $u\le n-r\ne n$. If the end is not all one, $r=n-u$ is a nonzero solution. The claim applied to two relaxations of the same stacks gives $u\le u'$ and $u'\le u$, so the order of topplings does not matter. $\square$

**Paths.** For $r$ as in (1) put $v_i=r_i-r_{i-1}$ and $v_{L+1}=0$. Then (1) reads $v_{i+1}\ge v_i-\xi(i,r_i)$. The speed can rise freely. It can fall only by one, and only at a mark $(i,r_i)$. We call $v_i$ the incoming and $v_{i+1}$ the outgoing speed at column $i$.

**Lemma 2.** A nonzero solution of (1) exists if and only if there are a column $i\le L$ and heights $0=r_0,r_1,\dots,r_i$ with speeds $v_1,\dots,v_i\ge0$, $v_{l+1}\ge v_l-\xi(l,r_l)$ for $l<i$, $v_i=1$, and a mark at $(i,r_i)$. We call this a *ramp* that stops at $i$. One may take $v_l=0$ up to some column and $v_l\ge1$ after it, up to $i$.

*Proof.* Given a ramp, set $r_l=r_i$ for $l>i$. This satisfies (1), and $r_i\ge v_i=1$. Conversely let $i_0$ be the first column with $r_{i_0}>0$. Then $v_{i_0}\ge1$. Since $v_{L+1}=0$ there is a first $i\ge i_0$ with $v_{i+1}\le0$. Then $v_i\ge1$ and $v_i-v_{i+1}\le1$, so $v_i=1$, $v_{i+1}=0$ and $(i,r_i)$ is marked. $\square$

So $P_L(p)$ is the probability that there is no ramp. All heights of a ramp satisfy $r_l\le n_l\le L^2$. Marks above $n_i$ never matter, and we may use them freely.

## 2. Upper bound: $\limsup R_L\le1/18$

**2.1 High speeds.** *There is an absolute $C$ such that, with $V=\lceil Cp^{2/3}L\rceil$, the probability of a ramp with a speed above $V$ tends to 0.*

Let $k\ge V+1$ be the largest speed. Look at the changes of speed from the last time at speed $k$ to the stop. There are drops (by one, at marks) and rises. The rises cut the drops into groups of drops that follow each other with no rise between. Inside each group pair the first drop with the second, the third with the fourth, and so on. At most one drop per group stays unpaired. Let $m$ be the number of pairs and $s$ the number of rises. There are at most $s+1$ groups and at least $k+s$ drops, so $k+s\le2m+s+1$ and $2m\ge k-1\ge V$.

A pair has columns $i<j$ and a speed $v\ge1$ between them. The incoming speed at $i$ is $v+1$, the outgoing speed at $j$ is $v-1$, and $r_j=r_i+(j-i)v$. Let $(i',j')$ be the next pair, with speed $w$. Between $j$ and $i'$ any two drops have a rise between them, so the speed falls by at most one over any part of this stretch. The incoming speed at $i'$ is $w+1$. Hence $w+1\ge v-2$, and every speed $u$ in the stretch satisfies $v-2\le u\le w+2$. So $w\ge v-3$ and
$$(v-2)(i'-j)\le r_{i'}-r_j\le(w+2)(i'-j).$$
After the last pair the speed falls from $v-1$ to 0 with net fall at most one, so the last pair has $v\in\{1,2\}$.

Now count the possible lists of $m$ pairs. There are at most $\binom L{2m}\le(eL/2m)^{2m}$ choices of columns. Let $v_1,\dots,v_m$ be the speeds. The numbers $v_{l+1}-v_l+3\ge0$ sum to $v_m-v_1+3(m-1)\le3m$, so there are at most $2\cdot2^{4m}$ choices of speeds. The first marked height has at most $L^2$ values. Across the gap $l$ there are at most $(v_{l+1}-v_l+4)(i'-j)+1\le(v_{l+1}-v_l+5)(i'-j)$ values of the next height. The first factors sum to at most $5m$ and the gaps to at most $L$, so by the mean inequality the product over the $m-1$ gaps is at most $(5m/(m-1))^{m-1}(L/(m-1))^{m-1}\le(C'L/m)^m$ for $m\ge2$, and it is 1 for $m=1$ (note $2m\le L$). The $2m$ marks lie in different columns, so they are all present with probability $p^{2m}$. The probability in question is at most
$$2L^2\sum_{m\ge V/2}\Big(\frac{C''L^3p^2}{m^3}\Big)^m.$$
For $C$ large the base is at most $1/2$, and the sum is at most $4L^22^{-V/2}$. This tends to 0 since $p^{2/3}L=L^{1/3}(pL)^{2/3}\ge L^{1/3}$ eventually.

**2.2 A sufficient test.** Fix $a>1$, $B=aL$, $b(x)=\frac{x(2B-x)}{2(B-x)}$ on $[0,L]$ and $b_i=b(i)$. Since $b=\frac{B^2}{2(B-x)}-\frac{B-x}2$, we have $b'(x)-1=\frac{x(2B-x)}{2(B-x)^2}\ge0$, $b$ is convex, $b(0)=0$, and $b_i\ge i$. Put $u=\lceil pL\rceil$.

*Claim.* There is no ramp if the following three conditions hold. (i) No ramp has a speed above $V$. (ii) There is no mark with $1\le r\le b_i(u+1)$ in any column $i$. (iii) No two marks are at $(j,r)$ and $(j+h,r+hv)$ with $1\le j<j+h\le L$, $u\le v\le V$ and
$$b_jv<r\le b_j(v+1),\qquad 0<h(b'(j)-1)v<r-b_jv.\tag{2}$$

*Proof.* Suppose a ramp stops at $i_*$. For its columns put $I_i=v_i-r_i/b_i$ and $O_i=v_{i+1}-r_i/b_i$, with $v_{i_*+1}=0$. First, $I_1=v_1(1-1/b_1)\ge0$. For $i\ge2$,
$$I_i-\frac{b_{i-1}}{b_i}O_{i-1}=\frac{v_i(b_i-1-b_{i-1})}{b_i}\ge0,\tag{3}$$
because $b'\ge1$. At the stop $(i_*,r_{i_*})$ is marked, so (ii) gives $O_{i_*}=-r_{i_*}/b_{i_*}<-(u+1)<-1$. Let $i$ be the first column with $O_i<-1$. By (3), $I_i\ge0$ or $I_i\ge-b_{i-1}/b_i>-1$. So $O_i<I_i$, there is a drop at $i$, and with $v=v_i\ge1$ we get $v-1-r_i/b_i<-1$, that is $r_i>b_iv$ and $I_i<0$.

Look at the last change of speed before column $i$. If there is none, then $r_i=iv\le b_iv$, a contradiction. Let it be at column $j<i$, so $v_{j+1}=\dots=v_i=v$. If $O_j\ge0$, then (3) and $O_l=I_l$ for $j<l<i$ give $I_i\ge0$, a contradiction. So $O_j<0$, that is $r_j>b_jv$. If the change at $j$ were a rise, then $v_j\le v-1$. By (3) and $O_{j-1}\ge-1$ we have $I_j>-1$, so $r_j/b_j<v_j+1\le v$, a contradiction. So the change is a drop and $(j,r_j)$ is marked. Since $O_j\ge-1$ we have $r_j\le b_j(v+1)$. By (ii), $r_j>b_j(u+1)$, so $v>u$. By (i), $v\le V$. With $h=i-j$ we have $r_i=r_j+hv>b_iv$, hence $r_j-b_jv>(b_i-b_j-h)v\ge h(b'(j)-1)v>0$ by convexity. So the marks at $j$ and $i$ violate (iii). $\square$

**2.3 The cost.** Fix $j,v$. The values $r-b_jv$ in (2) lie in $(0,b_j]$ with spacing one, so their sum is at most $(b_j+1)^2/2\le b_j(b_j+3)/2$. Since $b_j/(b'(j)-1)=B-j$ and $b_j(B-j)=j(2B-j)/2$, the number of pairs in (2) for $j,v$ is at most
$$\frac1v\Big[\frac{j(2B-j)}4+\frac{3B}2\Big].$$
Summing over $1\le j\le L$, the number of pairs is at most
$$\Big[\Big(\frac a4-\frac1{12}\Big)L^3+2aL^2\Big]\sum_{v=u}^V\frac1v,\qquad\sum_{v=u}^V\frac1v\le1+\log\frac Vu\le\tfrac13\log\tfrac1p+O(1).\tag{4}$$
Here $V/u\le Cp^{-1/3}+1/(pL)$. The number of sites in (ii) is at most $Lb(L)(u+1)=O_a(L^2(pL+2))$.

Condition (i), the absence of each site in (ii) and the absence of each pair in (iii) are decreasing events in independent bits. By Harris' inequality the probability that all hold is at least the product of their probabilities. Hence
$$-\log P_L\le o(1)+O_a\big(pL^2(pL+2)\big)-\log(1-p^2)\Big[\Big(\frac a4-\frac1{12}\Big)L^3+2aL^2\Big]\Big[\tfrac13\log\tfrac1p+O(1)\Big].$$
Since $pL\to\infty$, the second term is $O_a(p^2L^3)$. Also $p^2L^3\log(1/p)\to\infty$. So $\limsup R_L\le\frac13(\frac a4-\frac1{12})$ for every $a>1$. Let $a\downarrow1$. The limit is $\frac13\cdot\frac16=\frac1{18}$. $\square$

## 3. Lower bound: parameters and bands

Fix constants $x_0\in(0,\frac1{32}]$, $M\ge16$, then $\omega\in(0,1)$ and integers $m\ge2$, $J\ge1$. They are chosen in Section 8 and do not depend on $p,L$. Let $K>0$ be real. The *band* of $K$ is the set of heights $KL\le r<MKL$. In Sections 3 to 8 only the marks in this band are kept. Put
$$h=\Big\lceil\frac{\omega L}{mK}\Big\rceil,\quad W=mh,\quad j_0=\Big\lceil\frac{x_0L}{2h}\Big\rceil,\quad j_1=\lfloor L/h\rfloor .$$
All statements are for $K\ge K_*$ and $L/K\ge K_*$, where $K_*$ depends only on the constants. $O(\cdot)$ and $o(1)$ are uniform: $O$ depends on the constants only, and $o(1)\to0$ as $\min(K,L/K)\to\infty$. For $K_*$ large we have
$$\omega L/K\le W\le2\omega L/K,\quad j_0\ge\max(3,m),\quad j_0h\le x_0L,\quad h\ge2.$$

Let $E_K$ be the event that no ramp exists when only the marks in the band are present. No ramp with all marks implies $E_K$.

*Row* $a\in\mathbb Z$ is the set of heights $ah\le r<(a+1)h$. We write $[r]=\lfloor r/h\rfloor$ for the row of $r$. Heights are taken in all of $\mathbb Z$ to avoid edge terms. A row is *inside* an interval if all its heights are.

## 4. The generated field

The *cap* is $c_j(a)=\max(1,\lceil(a+1)/j\rceil)$. We define $\beta_j:\mathbb Z\to\{1,2,\dots\}$ for $j_0\le j\le j_1$ and $g(i,r)$ for $j_0h\le i\le j_1h$. Start with $\beta_{j_0}=c_{j_0}$. Given $\beta_j$, put
$$g(jh,r)=\beta_j([r]),\qquad g(i+1,r)=\min\{k\ge1:g(i,r-k)\le k\}\quad(jh\le i<(j+1)h-1).\tag{5}$$
Next, put
$$\beta_{j+1}(a)=\min\{c_{j+1}(a),\ q_{j+1}(a),\ e_{j+1}(a)\},\qquad q_{j+1}(a)=\min\{k\ge1:\beta_j(a-k)\le k\}.\tag{6}$$
The minima exist, since all labels at negative heights are 1. The term $e$ comes from the *pair rule*:

**Pair rule.** Take a marked point $X=(i_1,r_1)$ in the band with $j_0h<i_1$, $h\nmid i_1$ and $k=g(X)\ge3$. Take an integer $t$ with $W\le t\le L/K$ such that $Y=(i_1+t,\ r_1+(k-1)t)$ is a marked point in the band. Put $j'=\lceil(i_1+t+W+h)/h\rceil$, $T'=j'h-i_1$ and $\delta'=T'-t$, so $W+h\le\delta'<W+2h$. If $j'\le j_1$, then the rows inside $[r_1+(k-1)T'-\delta',\ r_1+(k-1)T']$ get the label $k-1$ in $e_{j'}$, and the other rows inside $[r_1+(k-1)T'-\delta',\ r_1+kT']$ get the label $k$ in $e_{j'}$. $e_{j'}(a)$ is the smallest label that row $a$ gets, or $\infty$.

Since $j'h>i_1$, the field $\beta_{j'}$ uses only earlier strips. The fields depend only on marks in the band.

**Unwinding.** If $i=jh+s$ with $0\le s<h$ and $k=g(i,r)$, then (5) gives $r=r_0+k_1+\dots+k_s$ with
$$\beta_j([r_0])\le k_1\le\dots\le k_s=k\tag{7}$$
(for $s=0$: $r=r_0$ and $\beta_j([r_0])=k$). Conversely (7) with $\le k$ at the end implies $g(i,r)\le k$.

**Lemma 3 (closed).** (C) If $k\ge g(i,r)$ and $i<j_1h$, then $g(i+1,r+k)\le k$. Hence, if $g(i,r)\le k_1\le\dots\le k_s$, then $g(i+s,r+k_1+\dots+k_s)\le k_s$. If the new column is $(j+1)h$, then even $q_{j+1}([r+k])\le k$.

*Proof.* Inside a strip this is (5). Let $i+1=(j+1)h$. Unwind $r=r_0+k_1+\dots+k_{h-1}$ and put $k_h=k$. Then $r_0+k_1h\le r+k\le r_0+kh$. So $[r+k]=[r_0]+c$ with an integer $k_1\le c\le k$. As $\beta_j([r_0])\le k_1\le c$, (6) gives $q_{j+1}([r_0]+c)\le c\le k$. The second statement follows by induction, since the value after a step at speed $k_l$ is at most $k_l\le k_{l+1}$. $\square$

**Lemma 4 (bounds).** (a) $g(i,r)\le\max(1,\lceil(r+h)/i\rceil)$. (b) $g(i,r)\ge2$ if $r\ge i$.

*Proof.* (a) Let $k$ be the right side, $i=jh+s$, $r'=r-ks$, $a'=[r']$. Then $(a'+1)h\le r'+h\le ki-ks=kjh$. So $c_j(a')\le k$, and (7) with all speeds $k$ gives $g(i,r)\le k$. (b) We show $\beta_j(a)\ge2$ for $a\ge j$. This holds for $c_j$. If it holds for $j$ and $a\ge j+1$, then $q_{j+1}(a)=1$ would need $\beta_j(a-1)=1$ with $a-1\ge j$, which is false. Labels of the pair rule are at least 2. Inside a strip, $g(i,r)=1$ needs $\beta_j([r-s])=1$, so $[r-s]<j$ and $r<jh+s=i$. $\square$

**Lemma 5 (labels are attainable).** Let $a\ge0$, $r$ in row $a$ and $k\ge\beta_j(a)$. Then there is a path $0=r_0,\dots,r_{jh}=r$ with speeds $\ge0$ and $\le k$ at its end, whose drops are at marks of the band in columns before $jh$. If $X=(i,r)$ is a point with $h\nmid i$ and $r\ge i$, then there is such a path to $X$ with incoming speed exactly $g(X)$.

*Proof.* Induction on $j$. Since speeds can rise freely, $k=\beta_j(a)$ is enough for the first part.

*Cap.* If $k=c_j(a)$, then $0\le r<(a+1)h\le kjh$. So $r$ is the sum of $jh$ integers equal to $\lfloor r/jh\rfloor$ or $\lceil r/jh\rceil\le k$, in nondecreasing order.

*Transport.* If $k=q_j(a)$ and $a-k\ge0$, go to height $r-kh$ in row $a-k$ at column $(j-1)h$ and take $h$ steps of speed $k$. If $a-k<0$, then $c_j(a)\le a+1\le k$, and the cap case applies.

*Second part for the strip after $j$.* Let $k=g(X)$, $i=jh+s$. By Lemma 4, $k\ge2$, and $(k-1)i<r+h$. Unwind as in (7). Then $r\le r_0+k(h-1)$, so $r_0>(k-1)j_0h-h-k(h-1)\ge(2k-4)h+k>0$, because $j_0\ge3$. So $[r_0]\ge0$. Take the path to $r_0$ with outgoing speed $k_1$ and continue with $k_1,\dots,k_s$.

*Pair rule.* Reach $X$ with incoming speed $k\ge3$ (note $r_1\ge KL\ge i_1$). The mark at $X$ allows the outgoing speed $k-1$. Go to $Y$ with speed $k-1$. The mark at $Y$ allows the speed $k-2\ge1$. For $0\le s\le\delta'$ take $s$ steps of speed $k-2$ and $\delta'-s$ steps of speed $k-1$. This gives every height $r_1+(k-1)T'-s$ at column $j'h$, with outgoing speed $k-1$. Without a drop at $Y$, take $s$ steps of speed $k-1$ after $X$ and $T'-s$ steps of speed $k$, for $0\le s\le T'$. This gives every height $r_1+kT'-s$ with outgoing speed $k$. The two families cover the interval of the rule with outgoing speed at most $k$. All drops are in columns before $j'h$. $\square$

**Lemma 6 (up by at most one).** (U) $g(i,r+\sigma)\le g(i,r)+1$ for $0\le\sigma\le W$.

*Proof.* First we show $\beta_j(a+b)\le\beta_j(a)+1$ for $0\le b\le m$, by induction on $j$. It suffices that each of the labels in (6) has a partner. For caps: $(a+b+1)/j\le(a+1)/j+1$ since $m\le j_0\le j$, and if $a+1\le0$ then $(a+b+1)/j\le1$. For $q_{j+1}$: let $k=q_{j+1}(a)$ and $b\ge1$. By induction $\beta_j(a-k+b-1)\le k+1$, so $q_{j+1}(a+b)\le k+1$. So $u_{j+1}=\min(c_{j+1},q_{j+1})$ has the property. For a pair $X,Y$ let $a^*=[r_1+kT']$. Lemma 3 from $X$ with constant speed $k$ gives $q_{j'}(a^*)\le k$, hence $u_{j'}(a^*+b)\le k+1$ for $0\le b\le m$. If row $a$ has the label $k$ from the pair, then $a\le a^*$. For $0\le b\le m$ row $a+b$ is either inside the interval of the pair, with a label at most $k$, or $a^*\le a+b\le a^*+m$, with a label at most $k+1$. If row $a$ has the label $k-1$, then the heights of row $a+b$ are at most $r_1+(k-1)T'+mh\le r_1+kT'$, since $T'\ge W$. So row $a+b$ is inside the interval of the pair and has a label at most $k$.

Now let $i=jh+s$, $0\le s<h$, and unwind $r=r_0+k_1+\dots+k_s$. If $\sigma<s$, add one to the last $\sigma$ speeds. If $\sigma\ge s$, start from $r_0+\sigma-s$ and add one to all $s$ speeds. The rows of $r_0+\sigma-s$ and $r_0$ differ by at most $\lceil\sigma/h\rceil\le m$, so the start label grows by at most one. In both cases (7) gives $g(i,r+\sigma)\le k+1$. $\square$

**Lemma 7 (long runs).** (I) For all $i,k$, the set $\{r:g(i,r)\le k\}$ is a union of runs of at least $W$ integers (some may be infinite).

*Proof.* First, $\{a:\beta_j(a)\le k\}$ is a union of runs of at least $m$ rows. For caps the set is a half-line. For transport it is $\bigcup_{k'\le k}(\{\beta_j\le k'\}+k')$. For the pair rule, the interval with label $k-1$ has $\delta'+1>(m+1)h$ heights, so it has at least $m$ rows inside, and these are consecutive. The larger interval also has consecutive rows inside, at least $m$. By (5) the points inside a strip satisfy $\{g(i+1,\cdot)\le k\}=\bigcup_{k'\le k}(\{g(i,\cdot)\le k'\}+k')$. $\square$

**Lemma 8 (variation).** Let $G:\mathbb Z\to\{1,2,\dots\}$ satisfy (U) and (I). Then two different ups differ by at least $W$. An interval $[A,A+N]$ contains at most $1+N/W$ ups $q<A+N$, each of size one, and
$$\sum_{q=A}^{A+N-1}(G(q)-G(q+1))^+\le G(A)+1+N/W.$$

*Proof.* By (U) an up has size one. Let $q<q'$ be ups with $q'-q\le W-1$. By (U) from $q$, $G(q')+1=G(q'+1)\le G(q)+1$, so $G(q')\le G(q)$. In $\{G\le G(q')\}$ the maximal run that contains $q'$ ends at $q'$, and it does not contain $q+1$, because $G(q+1)=G(q)+1$. So it has at most $W-2$ points. This contradicts (I). The last claim holds since falls minus ups equals $G(A)-G(A+N)\le G(A)$. $\square$

## 5. Regularisation

Put $G(i,r)=\min_{s\ge0}\{g(i,r+s)+\lceil Js/W\rceil\}$. The minimum exists since the second term grows.

**Lemma 9.** $G\le g$. $G$ satisfies (C), (U), (I), the bounds of Lemma 4, and (D) $G(i,r)\le G(i,r+s)+\lceil Js/W\rceil$ for $s\ge0$. In any run of $N$ heights starting at $A$, the number of $r$ with $G(i,r)<g(i,r)$ is at most $\frac2J(W g(i,A)+N)$.

*Proof.* $G\le g$ is the choice $s=0$. Lemma 4 (a) follows, and (b) since $r+s\ge i$. (D) follows from $\lceil x+y\rceil\le\lceil x\rceil+\lceil y\rceil$. (U) follows by shifting the minimiser. (I) holds since $\{G\le k\}=\bigcup_s(\{g\le k-\lceil Js/W\rceil\}-s)$.

(C): let $k\ge G(i,r)=k_0+\lceil Js/W\rceil$ with $k_0=g(i,r+s)$. If $k-s\ge k_0$, then (C) for $g$ gives $g(i+1,r+s+(k-s))\le k-s$, so $G(i+1,r+k)\le k$. Otherwise $s''=s+k_0-k$ satisfies $0<s''\le s$, and $g(i+1,r+k+s'')\le k_0$. So $G(i+1,r+k)\le k_0+\lceil Js''/W\rceil\le k$.

Count: write $g(r)$ for $g(i,r)$. Let $r_1$ be the smallest bad point of the run, with a witness $s_1>0$, that is $g(r_1+s_1)+\lceil Js_1/W\rceil<g(r_1)$. Put $e_1=r_1+s_1$. Let $r_2$ be the smallest bad point of the run with $r_2\ge e_1$, and so on, up to $r_Q$. The bad points are covered by the runs $[r_l,e_l)$. The falls $d_l=g(r_l)-g(e_l)$ satisfy $d_l\ge2$ and $d_l>Js_l/W$. By (U) used repeatedly, $g(r_{l+1})\le g(e_l)+1+(r_{l+1}-e_l)/W$ and $g(r_1)\le g(A)+1+(r_1-A)/W$. The gaps are disjoint and lie in the run, so $\sum d_l\le g(A)+Q+N/W$. Since $Q\le\frac12\sum d_l$, we get $\sum d_l\le2g(A)+2N/W$. The number of bad points is at most $\sum s_l\le\frac WJ\sum d_l$. $\square$

## 6. The excluded pairs

**The weight.** Let $f(x)=2x-x^2$ and $\ell(x,y)=f(x)/(2y)$. Let $\psi:[0,\infty)\to[0,1]$ be $C^2$ and nonincreasing, with $\psi=1$ on $[0,1-x_0]$ and $\psi=0$ on $[1,\infty)$. Let $\chi_1:\mathbb R\to[0,1]$ be $C^2$, zero outside $[x_0,1-x_0]$, one on $[2x_0,1-2x_0]$, nondecreasing before and nonincreasing after. Let $\chi_2:\mathbb R\to[0,1]$ be $C^2$, zero outside $[1,M/2]$, one on $[2,M/4]$, nondecreasing before and nonincreasing after. Put
$$\Psi(x,y,\theta)=\chi_1(x)\chi_2(y)\psi(\theta/\ell(x,y)),\qquad w(X,t)=\Psi\Big(\frac iL,\frac r{KL},\frac{tK}L\Big)\ \text{ for }X=(i,r).$$
$\Psi$ is $C^2$ with bounds that depend only on $x_0,M$. On its support $\ell\le1/2$, so $w(X,t)>0$ implies $t<L/(2K)$, $x_0L<i<(1-x_0)L$ and $KL<r<MKL/2$.

For integers $t\ge W$, $k\ge2$ put
$$T=t+W+2h,\qquad\tau(k,t)=(T,\ (k-1)T-h).$$
Let $N_0=\lceil MK/x_0\rceil$. By Lemma 4 (a), for $K_*$ large, $G\le g\le N_0$ at all points $X$ with $w(X,t)>0$ and at all points $X+\tau(k,t)$ with $k\le N_0$ (their height is at most $MKL/2+N_0T=MKL/2+O(L)$). These points have columns in $[j_0h,j_1h]$, and height at least column, so $G\ge2$ there.

**Definition.** $\mathcal S=\mathcal S(g)$ is the set of $(X,t)$ with integer $t\ge W$, $w(X,t)>0$, $h\nmid i$, $g(X)=G(X)=:k$ and $G(X+\tau(k,t))\ge k$. To $(X,t)$ belong the two points $X$ and $Y=X+t(1,k-1)$.

$Y$ lies in the band, since its height is at most $MKL/2+N_0L/K<MKL$. The two points determine $(X,t)$, since $X$ has the smaller column.

**Lemma 10.** On $E_K$, for the generated field $g$, no $(X,t)\in\mathcal S(g)$ has both of its points marked.

*Proof.* Suppose both are marked. Here $k=g(X)\ge2$ by Lemma 4. If $k=2$, Lemma 5 gives a path to $X$ with incoming speed 2. Drop to speed 1 at $X$, go to $Y$, and stop there. This is a ramp, so $E_K$ fails. If $k\ge3$, the pair rule applies, as $t\le L/K$ and $j'h<i+t+W+2h\le L-h<j_1h$. Let $z=r+(k-1)T'-h$. The row of $z$ lies in $[z-h+1,z+h-1]$. This is inside the interval with label $k-1$, because $\delta'\ge W+h\ge2h$. So $g(j'h,z)\le k-1$. Since $T-T'=W+2h-\delta'>0$, (C) with speed $k-1$ gives $g(i+T,r+(k-1)T-h)\le k-1$. Then $G(X+\tau(k,t))\le k-1$, a contradiction. $\square$

**Lemma 11 (few speeds at a second mark).** For a fixed point $Z$, the speeds $k=G(X)$ of the $(X,t)\in\mathcal S$ with second point $Z$ take at most $3+J/\omega$ values. So every point belongs to at most $D=(4+J/\omega)L/K$ elements of $\mathcal S$.

*Proof.* Let $k_1$ be the smallest and $k_2$ the largest value, with elements $(X_1,t_1)$ and $(X_2,t_2)$. Let $Z=(i,r)$. From $X_1$ go $t_1$ steps with speed $k_1$. By (C), $G(i,r+t_1)\le k_1$. By (D), $G(Z)\le k_1+\lceil Jt_1/W\rceil$. If $G(Z)\le k_2-2$, then (C) with $h$ steps of speed $k_2-2$ and $W+h$ steps of speed $k_2-1$ from $Z$ gives $G\le k_2-1$ at $Z+(W+2h,(k_2-1)(W+2h)-h)=X_2+\tau(k_2,t_2)$. This contradicts $(X_2,t_2)\in\mathcal S$. So $k_2-1\le k_1+\lceil Jt_1/W\rceil$. Since $t_1\le L/(2K)$ and $W\ge\omega L/K$, there are at most $k_2-k_1+1\le3+J/\omega$ values. Given $Z$, the numbers $k$ and $t$ determine $X$, and $t$ has at most $L/K$ values. A point is the first point of at most $L/K$ elements. $\square$

## 7. Counting: every field excludes at least $(\frac16-o(1))L^3\log M$ pairs

**Lemma 12 (calibration identity).** Let $\bar S=\sum w(X,t)$ over all $X$ and $t\ge W$ with $G(X+\tau(G(X),t))\ge G(X)$. Then $\bar S\ge A-E$ with
$$A=\sum_{t\ge W}\sum_Y\Big[w(Y-\tau(2,t),t)+\sum_{k=3}^{G(Y)}\big(w(Y-\tau(k,t),t)-w(Y,t)\big)\Big],\qquad 0\le E\le\Big(\frac{2M}m+o(1)\Big)L^3,$$
where the sum over $Y$ runs over points with $G(Y)\le N_0$ for which some term is not zero.

*Proof.* Fix $X,t$ with $w(X,t)>0$ and let $k_0=G(X)$. Write $G_k=G(X+\tau(k,t))$. By cases,
$$1(G_{k_0}\ge k_0)=\sum_{k=2}^{N_0}\big[1(G(X)\le k)-1(G_k\le k-1)\big]-\sum_{k_0<k\le N_0}1(G_k\ge k)+\sum_{2\le k<k_0}1(G_k\le k-1).$$
Drop the last sum. In the middle sum only $k=k_0+1$ can contribute. For $k\ge k_0+2$ take $h$ steps of speed $k-2$ and $T-h$ steps of speed $k-1$ from $X$. They end at $X+\tau(k,t)$, so $G_k\le k-1$ by (C).

*The sum $A$.* The bracket equals $1(G_k\ge k)-1(G(X)\ge k+1)$. Multiply by $w(X,t)$ and sum over $X$ and $2\le k\le N_0$. In the first part put $Y=X+\tau(k,t)$, in the second replace $k+1$ by $k$ and $X$ by $Y$. All relevant values of $G$ are between 2 and $N_0$. This gives $A$.

*The sum $E$.* Fix $t$ and the column $i$. We sum $w\le1$ over the $r$ with $G(i+T,r+k_0T-h)\ge k_0+1$. Put $q=r+k_0T$. By (C), $G(i+T,q)\le k_0<G(i+T,q-h)$. For given $q$ there are at most $(G(i+T,q-h)-G(i+T,q))^+$ such $k_0$, and $(q,k_0)$ determines $r$. The $q$ lie in $[KL,MKL)$. So the number of $r$ is at most
$$\sum_q\sum_{u=q-h}^{q-1}(G(i+T,u)-G(i+T,u+1))^+\le h\big(O(K)+1+(MKL+h)/W\big)$$
by Lemma 8, with $A=\lceil KL\rceil-h$ and $G(i+T,A)=O(K)$ by Lemma 4. There are at most $L$ columns and at most $L/K$ values of $t$. Since $W=mh$, we get $E\le\frac{L^2}K\big(\frac{MKL}m+O(hK)\big)$, and $hL^2=o(L^3)$. $\square$

**Lemma 13 (size of $A$).** There is $C_1=C_1(x_0,M)$ with
$$A\ge L^3\Big[\Big(\frac16-\frac72x_0\Big)\log M-\frac35-C_1\omega-o(1)\Big].$$

*Proof.* Use $x=i/L$, $y=r/(KL)$, $\theta=tK/L$ for $Y=(i,r)$ and put $b=G(Y)/K$. By Lemma 4, $0\le b\le y/x+O(1/K)$ for $x\ge x_0$. The vector $\tau(k,t)$ changes $x$ by $(\theta+\omega')/K$ and $y$ by $\kappa(\theta+\omega')/K-h/(KL)$, where $\kappa=(k-1)/K=O(1)$ and $\omega'=(W+2h)K/L\le4\omega$. Here $h/(KL)=O(K^{-2})$. By Taylor's formula
$$w(Y-\tau(k,t),t)-w(Y,t)=-\frac{\theta+\omega'}K(\Psi_x+\kappa\Psi_y)+O(K^{-2}).$$
Sum over $3\le k\le G(Y)$, which are $O(K)$ terms, with $\sum1=Kb+O(1)$ and $\sum\kappa=Kb^2/2+O(1)$. The bracket in $A$ is
$$\Psi-\theta\Big(b\Psi_x+\frac{b^2}2\Psi_y\Big)+O(\omega)+O(1/K).\tag{8}$$
There are $O(KL^2)$ relevant $Y$ and $O(L/K)$ relevant $t$. So the errors give $O(\omega+1/K)L^3$ in total. Adding the terms with $0\le t<W$ changes the sum by $O(\omega)L^3$. The $O(\omega)$ constants depend only on $x_0,M$. For fixed $Y$ the function in (8) is Lipschitz in $\theta$ with bounded support, so the sum over $t\ge0$ is $\frac LK\int_0^\infty d\theta+O(1)$, and the $O(1)$ gives $O(KL^2)=o(L^3)$. Hence $A\ge\frac LK\sum_YF(x,y,b)-(C_1\omega+o(1))L^3$ with
$$F=c_1\chi\ell-b\,\partial_x(c_2\chi\ell^2)-\frac{b^2}2\partial_y(c_2\chi\ell^2),\quad\chi=\chi_1\chi_2,\quad c_1=\int\psi\in[1-x_0,1],\quad c_2=\int\theta\psi\,d\theta\le\frac12 .$$
Since $\partial_x\ell^2=2\ell^2f'/f$ and $\partial_y\ell^2=-2\ell^2/y$,
$$F=\chi\Big[c_1\ell+c_2\ell^2\Big(\frac{b^2}y-\frac{2bf'}f\Big)\Big]-bc_2\chi_1'\chi_2\ell^2-\frac{b^2}2c_2\chi_1\chi_2'\ell^2 .$$
The bracket is smallest at $b=yf'/f$, where it equals $\frac1y(\frac{c_1f}2-\frac{c_2f'^2}4)\ge\frac1y(\frac f2-\frac{f'^2}8-\frac{x_0}2)$, as $f\le1$. For the last two terms use $\ell\le x/y$ (from $f\le2x$) and $b\le y/x+O(1/K)$. They are at least $-\frac x{2y}\chi_1'^+\chi_2-\frac14\chi_2'^+-O(1/K)$. This lower bound for $F$ does not depend on $b$ and is continuous in $(x,y)$. The points $Y$ have spacing $1/L$ in $x$ and $1/(KL)$ in $y$. So the sum over $Y$ is $KL^2(\int\!\!\int dx\,dy+o(1))$.

The integrals are as follows. $\int_0^1(\frac f2-\frac{f'^2}8)dx=\frac13-\frac16=\frac16$. The integrand is at most $\frac12$ in absolute value, and $1-\chi_1$ is supported on a set of measure $4x_0$ in $[0,1]$. So $\int\chi_1(\frac f2-\frac{f'^2}8-\frac{x_0}2)dx\ge\frac16-\frac52x_0>0$. Further $\log(M/8)\le\int\chi_2\frac{dy}y\le\log M$, $\int\frac x2\chi_1'^+dx\le x_0$ and $\int\frac14\chi_2'^+dy=\frac14$. The total is at least $(\frac16-\frac52x_0)(\log M-\log8)-x_0\log M-\frac14$, and $\frac16\log8+\frac14<\frac35$. $\square$

**Proposition 14.** For every $x_0\in(0,\frac1{32}]$ and $M\ge16$ one can choose $\omega,m,J$ (depending on $x_0,M$ only) so that for $K\ge K_*$ and $L/K\ge K_*$ every generated field satisfies
$$|\mathcal S(g)|\ge L^3\Big[\Big(\frac16-4x_0\Big)\log M-4\Big].$$

*Proof.* Since $w\le1$, $|\mathcal S|$ is at least $\bar S$ minus the number of $(X,t)$ with $w>0$ and $h\mid i$ or $G(X)<g(X)$. The columns with $h\mid i$ give at most $(L/h+1)\cdot MKL\cdot L/K=o(L^3)$, since $h\to\infty$ as $L/K\to\infty$. By Lemma 9 the points with $G<g$ give at most $L\cdot\frac LK\cdot\frac2J(W\cdot O(K)+MKL)\le(\frac{2M}J+o(1))L^3$. Take $\omega\le1/C_1$, then $m\ge2M$ and $J\ge2M$. The total loss is at most $\frac35+1+1+1+o(1)\le4$. $\square$

## 8. Probability for one band

**Lemma 15 (decoupling).** Let $\mathcal P$ be a finite set of different two-point sets of sites with independent Bernoulli($p$) marks, $0<p<1$. Let $\mu=p^2|\mathcal P|$ and let $\Delta$ be the sum of $P(\text{all points of }A\cup B\text{ are marked})$ over ordered pairs $A\ne B$ in $\mathcal P$ with $A\cap B\neq\emptyset$. The probability that no element of $\mathcal P$ is fully marked is at most $e^{-\mu+\Delta/2}$.

*Proof.* (Argument of Boppana and Spencer for Janson's inequality.) Number the elements and let $B_l$ be the event that element $l$ is fully marked. Fix $l$. Let $D$ be the event that no $B_j$ with $j<l$ happens for the elements $j$ that meet $l$. Let $I$ be the same for the $j<l$ that do not meet $l$. Then $P(B_l|D\cap I)\ge P(B_l\cap D|I)\ge P(B_l|I)-\sum_jP(B_l\cap B_j|I)$ over $j<l$ that meet $l$. Here $P(B_l|I)=P(B_l)$ by independence. By Harris' inequality $P(B_l\cap B_j|I)\le P(B_l\cap B_j)$, since $I$ is decreasing. So the conditional probability of "not $B_l$" given that no earlier event happens is at most $1-P(B_l)+\sum_jP(B_l\cap B_j)$. Multiply over $l$ and use $1+x\le e^x$. $\square$

**Lemma 16 (number of fields).** There is $C_2$, depending on the constants only, such that the generated field takes at most $e^{C_2K^3}$ values.

*Proof.* Put $\rho^*=4MK/x_0$. We claim that $\beta_j(a)<c_j(a)$ implies $a\ge0$ and $(a+1)/j\le\rho^*$. If the value comes from the pair rule, the heights of the row are at least $r_1+(k-1)T'-\delta'\ge r_1>0$ and at most $r_1+kT'\le MKL+O(L)$ (as $k=O(K)$ by Lemma 4 and $T'=O(L/K)$). Since $jh\ge x_0L/2$, the claim holds for $K_*$ large. If it comes from transport, $\beta_{j+1}(a')=k$ with $a'=a+k$ and $\beta_j(a)\le k<c_{j+1}(a')$. If $a+1\le kj$, then $a'+1\le k(j+1)$ and $c_{j+1}(a')\le k$, which is false. So $k<(a+1)/j$. Then $a\ge0$, $\beta_j(a)<c_j(a)$, and $(a'+1)/(j+1)<(a+1)/j\le\rho^*$.

So $\beta_j$ is determined by its values on $0\le a<n$ with $n=\lceil\rho^*L/h\rceil=O(K^2)$. Here $\beta_j(0)=1$, since $c_j(0)=1$. By Lemma 6 the numbers $1-(\beta_j(a+1)-\beta_j(a))$, $0\le a\le n-2$, are nonnegative integers. Their sum is $n-1-\beta_j(n-1)+1<n$. So there are at most $\binom{2n}n\le4^n$ such sequences. There are at most $L/h+1=O(K)$ values of $j$, and $g$ is determined by the $\beta_j$. $\square$

**Proposition 17.** With the constants of Proposition 14 and $D=(4+J/\omega)L/K$, for $K\ge K_*$ and $L/K\ge K_*$ with $pD\le1$,
$$P(E_K)\le\exp\Big(C_2K^3-(1-pD)\,p^2L^3\Big[\Big(\frac16-4x_0\Big)\log M-4\Big]^+\Big).$$

*Proof.* By Lemma 10, $E_K$ is contained in the union, over the possible values $g$ of the generated field, of the events that no element of the fixed set $\mathcal S(g)$ is fully marked. By Lemma 11 each element of $\mathcal S(g)$ meets at most $2D$ others. Each union of two different meeting elements has three points, so $\Delta\le2D|\mathcal S|p^3$. Lemma 15 bounds each event by $\exp(-(1-pD)p^2|\mathcal S(g)|)$. Use Proposition 14 and Lemma 16. $\square$

## 9. Product over the bands

Let $p\to0$, $pL\to\infty$. Fix $x_0\in(0,\frac1{32}]$, $M\ge16$ and $d\in(0,\frac16)$. Put
$$K_b=p^{1-d}LM^b,\quad0\le b<B,\qquad B=\Big\lfloor\frac{(\frac13-2d)\log(1/p)}{\log M}\Big\rfloor .$$
Then $K_b\ge p^{-d}(pL)\to\infty$. Also $MK_b\le p^{2/3+d}L$, so $L/K_b\ge p^{-2/3-d}\to\infty$ and $K_b^3\le p^{3d}p^2L^3$. Finally $pD=O(pL/K_b)=O(p^d)$. All these bounds are uniform in $b$. So Proposition 17 applies to all bands once $p$ is small and $pL$ is large, and
$$-\log P(E_{K_b})\ge p^2L^3\Big[\Big(\frac16-4x_0\Big)\log M-4-o(1)\Big]\quad\text{if }\Big(\frac16-4x_0\Big)\log M>4.$$
The bands $K_bL\le r<K_{b+1}L$ are disjoint, so the events $E_{K_b}$ are independent. By Section 3, $P_L(p)\le\prod_bP(E_{K_b})$. Therefore
$$\liminf R_L(p)\ge\Big(\frac13-2d\Big)\Big(\frac16-4x_0-\frac4{\log M}\Big).$$
The left side does not depend on $d,x_0,M$. Let $M\to\infty$, $x_0\to0$ and $d\to0$. This gives $\liminf R_L\ge\frac1{18}$. With Section 2, $R_L(p)\to\frac1{18}$. $\blacksquare$

## 10. Remarks

- *Boundary at the last site.* The rule $r_{L+1}=r_L$ enters only in Lemmas 1 and 2. A stop at column $L$ is allowed. The lower half uses columns up to $(1-x_0)L+O(L/K)$ only.
- *Dependent tests.* Pairs that share a point are handled by Harris' inequality in Section 2 and by Lemmas 11 and 15 in Section 8. Different bands use different marks.
- *Joint limit.* All errors depend on $K$, $L/K$ and $p^d$ only. No bound on $\log L/\log(1/p)$ is needed, because Lemma 16 has no factor $\log K$.
- *Why both halves meet.* The minimiser in Lemma 13 is $b/y=f'/f=\frac{2(1-x)}{x(2-x)}$. This is the curve $1/b(x)$ of Section 2 at $a=1$, scaled by $L$.
- *What is not covered.* Nothing is claimed for fixed $p$, for bounded $pL$, or for a rate of convergence.
E
grep -n ';' proof.md | head; echo "- $(date -u '+%Y-%m-%d %H:%M UTC'). All lemmas tested without failure. A test run showed that labels below height zero need a convention, and the proof was changed. A direct pair count reached 0.1667 for the optimal barrier. Full proof written." >> log.md; date -u
````

### TOOL RESULT  2026-12-29T18:11:32

````
Tue Dec 29 18:11:32 UTC 2026
````

### TOOL CALL Bash  2026-12-29T18:12:26

````
command:
cd /WORK/PC-9013964/out; python3 -I - <<'E'
s=open('proof.md').read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
R(r"\quad0\le b<B,\qquad B=\Big\lfloor",r"\quad0\le b<n_b,\qquad n_b=\Big\lfloor")
R("Let $D$ be the event that no $B_j$ with","Let $F$ be the event that no $B_j$ with")
R("P(B_l|D\\cap I)\\ge P(B_l\\cap D|I)","P(B_l|F\\cap I)\\ge P(B_l\\cap F|I)")
R("by Lemma 8, with $A=\\lceil KL\\rceil-h$ and $G(i+T,A)=O(K)$ by Lemma 4.","by Lemma 8 for the interval that starts at $q_0=\\lceil KL\\rceil-h$, where $G(i+T,q_0)=O(K)$ by Lemma 4.")
R("(some may be infinite)","(infinite runs are allowed)")
open('proof.md','w').write(s)
v=open('verify.py').read()
v=v.replace("    ok &= hadramp > 0\n    report(3","    ok &= hadramp > 0 and worst <= Fr(3, 10)\n    report(3").replace('Pair count below its bound, largest ratio %.3f."\n           % (tested, hadramp, float(worst)))','Pair count at most 0.30 times its bound in 3 cases."\n           % (tested, hadramp))')
open('verify.py','w').write(v)
E
grep -n "Pair count" verify.py; (time python3 -I verify.py > check_output.txt) 2>&1 | grep real; tail -4 check_output.txt | cut -c1-120
T=/TOOLS; python3 -I $T/list_issues.py PC-9013964; python3 -I $T/list_issues.py PC-9013964 --comments 13964 | tail -4 | cut -c1-300
for a in cond-mat/0608144 2508.06315; do python3 -I $T/list_citing.py $a --grep Oslo,slope,rice,sandpile,rare 2>&1 | tail -8 | cut -c1-200; done
curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/DelicateNorman/oslo-weak-thresholds/commits?per_page=5" | grep -E '"sha"|"date"' | head -6
curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" "https://zenodo.org/api/records?q=%22Oslo%22+ricepile+threshold&size=8&sort=mostrecent" | python3 -I -c "import json,sys;d=json.load(sys.stdin);[print(x['id'],x['metadata']['publication_date'],x['metadata']['title'][:110]) for x in d['hits']['hits']]"
````

### TOOL CALL WebSearch  2026-12-29T18:12:26

````
query:
Oslo ricepile model probability all slopes one weak disorder limit 1/18 p^2 L^3 log(1/p) proof

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T18:12:27

````
query:
doctoral thesis Oslo rice pile model minimally stable configuration probability exp(-kappa L^3) rigorous asymptotics rare strong thresholds

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T18:12:28

````
query:
github.io OR zenodo 2026 Oslo model stationary weight lowest slope configuration sharp constant lower bound ramp criterion marked lattice paths velocity drops only at marks

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T18:12:29

````
query:
theorem sharp asymptotics probability no path stops Bernoulli obstacles discrete quenched Edwards-Wilkinson interface pinning low density obstacles p^2 log(1/p) Janson inequality

mode:
standard
````

### TOOL RESULT  2026-12-29T18:13:49

````
216:           "a ramp before the pairs were cleared). Pair count at most 0.30 times its bound in 3 cases."
real	0m10.485s
CLAIM 4: PASS  24 generated fields, 2395440 points. All speeds attainable, properties (C),(U),(I), caps, and 15406 marke
CLAIM 5: PASS  regularised fields keep (C),(U),(I),(D), bad points within the bound (10480 of 2563220), spread of k at a
CLAIM 6: PASS  P(no marked pair) <= exp(-mu+Delta/2) on 40 random pair systems, exact enumeration. Control: exp(-mu) alo
ALL CLAIMS PASS
0 issue(s) name PC-9013964
0 issue(s) name PC-9013964
== public issues that name cond-mat/0608144: 0
== papers that cite cond-mat/0608144: 4, 2 with oslo/slope/rice/sandpile/rare
  2025-08-08  Structure and statistical organization of the stationary state of the Oslo model  2508.06315
  2021-05-04  Time-Dependent Properties of Sandpiles  10.3389/fphy.2021.641233
== public issues that name 2508.06315: 0
== papers that cite 2508.06315: FAILED, use a web search for the title instead
[{"sha":"60d10b70a6ea948a5704c138d8711d6809a8cc7f","node_id":"C_kwDOWmqxy9oAKDYwZDEwYjcwYTZlYTk0OGE1NzA0YzEzOGQ4NzExZDY4MDlhOGNjN2Y","commit":{"author":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-29T17:06:30Z"},"committer":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-29T17:06:30Z"},"message":"Bound the weak-disorder cost of the Oslo all-one state and cross-check finite weights","tree":{"sha":"b809c3ef440adac7e20ca5a1dbe2b9350a09a1a8","url":"https://api.github.com/repos/DelicateNorman/oslo-weak-thresholds/git/trees/b809c3ef440adac7e20ca5a1dbe2b9350a09a1a8"},"url":"https://api.github.com/repos/DelicateNorman/oslo-weak-thresholds/git/commits/60d10b70a6ea948a5704c138d8711d6809a8cc7f","comment_count":0,"verification":{"verified":false,"reason":"unsigned","signature":null,"payload":null,"verified_at":null}},"url":"https://api.github.com/repos/DelicateNorman/oslo-weak-thresholds/commits/60d10b70a6ea948a5704c138d8711d6809a8cc7f","html_url":"https://github.com/DelicateNorman/oslo-weak-thresholds/commit/60d10b70a6ea948a5704c138d8711d6809a8cc7f","comments_url":"https://api.github.com/repos/DelicateNorman/oslo-weak-thresholds/commits/60d10b70a6ea948a5704c138d8711d6809a8cc7f/comments","author":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/other_user}","gists_url":"https://api.github.com/users/DelicateNorman/gists{/gist_id}","starred_url":"https://api.github.com/users/DelicateNorman/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/DelicateNorman/subscriptions","organizations_url":"https://api.github.com/users/DelicateNorman/orgs","repos_url":"https://api.github.com/users/DelicateNorman/repos","events_url":"https://api.github.com/users/DelicateNorman/events{/privacy}","received_events_url":"https://api.github.com/users/DelicateNorman/received_events","type":"User","user_view_type":"public","site_admin":false},"committer":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/other_user}","gists_url":"https://api.github.com/users/DelicateNorman/gists{/gist_id}","starred_url":"https://api.github.com/users/DelicateNorman/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/DelicateNorman/subscriptions","organizations_url":"https://api.github.com/users/DelicateNorman/orgs","repos_url":"https://api.github.com/us
[... 1013 more characters cut ...]
````

### TOOL RESULT  2026-12-29T18:13:54

````
Web search results for query: "github.io OR zenodo 2026 Oslo model stationary weight lowest slope configuration sharp constant lower bound ramp criterion marked lattice paths velocity drops only at marks"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2508.06315"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2603.00806"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2603.00806v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2501.01152v2"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2603.00806v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2601.17634"},{"title":"arxiv.org","url":"https://arxiv.org/abs/cond-mat/0402564"},{"title":"drops.dagstuhl.de","url":"https://drops.dagstuhl.de/storage/00lipics/lipics-vol381-aofa2026/LIPIcs.AofA.2026.10/LIPIcs.AofA.2026.10.pdf"},{"title":"Gibbs partitions and lattice paths","url":"https://arxiv.org/html/2411.03930v3"},{"title":"arxiv.org","url":"https://arxiv.org/abs/cond-mat/0311153"}]

The search didn't turn up anything that matches the full query. No github.io or Zenodo pages appeared, and nothing mentioned a sharp constant lower bound, a ramp criterion, or velocity dropping only at marks.

The closest result is a 2025 arXiv paper, Lallemant and Rossetto's "An explicit formula of the Oslo stationary state." It gives an explicit expression for the Oslo model's stationary state, using different representations of the system configurations and of the dynamical process, with back-and-forth moves between them that tag invariant quantities to each configuration. Stationary probabilities are obtained by summing over all paths leading to a given configuration under the constraint specified by those invariants. That may be the relevant background, but the paper's abstract doesn't mention the specific criteria in your query, so I haven't confirmed a match.

Other results were unrelated: a 2026 arXiv paper on condensation in stochastic lattice gases with size-dependent stationary weights, a 2026 paper on balanced weighted Motzkin paths, and a Gibbs partitions and lattice paths paper.

If you need the specific result, try searching the arXiv listing for the Lallemant–Rossetto paper's later versions, or search for the exact title of the target paper together with "Oslo model."


````

### TOOL RESULT  2026-12-29T18:13:55

````
Web search results for query: "theorem sharp asymptotics probability no path stops Bernoulli obstacles discrete quenched Edwards-Wilkinson interface pinning low density obstacles p^2 log(1/p) Janson inequality"

Links: [{"title":"uni-freiburg.de","url":"https://aam.uni-freiburg.de/mitarb/jesenko/Schiermonnikoog.pdf"},{"title":"ems.press","url":"https://ems.press/content/serial-article-files/36656"},{"title":"ems.press","url":"https://ems.press/content/serial-article-files/36656?nt=1"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/math/0010291"},{"title":"Pinning of interfaces in random media","url":"https://ar5iv.arxiv.org/html/0911.4254"},{"title":"Pinning of interfaces in a random medium with zero mean","url":"https://arxiv.org/pdf/2002.00800"},{"title":"Solid-On-Solid interfaces with disordered pinning","url":"https://arxiv.org/pdf/2003.00560"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2512.11152v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2512.11152"},{"title":"aam.uni-freiburg.de","url":"https://aam.uni-freiburg.de/mitarb/jesenko/Dunaj18.pdf"}]

The search didn't turn up the specific theorem you described (a sharp asymptotic for the probability that no path gets through Bernoulli obstacles, with a p² log(1/p) rate, using a Janson inequality). The results point to the surrounding literature on pinning in quenched Edwards-Wilkinson models.

- **Dondl, Jesenko, Scheutzow (arXiv 2002.00800 and an EMS paper):** These papers study interfaces in random media with obstacles of both signs. They build a stationary supersolution, and this is done by employing a custom percolation argument. One EMS abstract notes that this phenomenon has already been known when only inhibitory obstacles are present. Their setting uses obstacles that are localized small obstacles of random strengths and positions, which is closer to your Bernoulli setup.
- **Dondl, Scheutzow, Throm (2015):** The title is "Pinning of interfaces in a random elastic medium and logarithmic lattice embeddings in percolation" (Proc. Roy. Soc. Edinburgh A), which is the closest match to your percolation and path-blocking angle. I didn't see its results in these snippets.
- **Dirr, Dondl, Scheutzow (2011):** "Pinning of interfaces in random media" (Interfaces Free Bound.) proves existence of a stationary pinned solution for the quenched Edwards-Wilkinson model. The results here are qualitative, not sharp asymptotics.
- **Jesenko's talk slides:** These discuss the existence of a blocking line in the quenched Edwards-Wilkinson model, with supersolution estimates for random obstacles. They don't mention a p² log(1/p) rate.
- **Unrelated hits:** The Feldman–Kim paper (arXiv 2512.11152) on dilute defects in the Bernoulli free boundary problem and the δ-pinned free field paper (math/0010291) are different models and don't address your question.

To find the sharp asymptotic result, I'd search for the Dondl–Scheutzow–Throm paper directly, or for "Janson inequality obstacles blocking probability" in the percolation literature.


````

### TOOL RESULT  2026-12-29T18:13:55

````
Web search results for query: "doctoral thesis Oslo rice pile model minimally stable configuration probability exp(-kappa L^3) rigorous asymptotics rare strong thresholds"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/cond-mat/0310181"},{"title":"arxiv.org","url":"https://arxiv.org/abs/cond-mat/0310181v1"},{"title":"Sampling rare fluctuations of height in the Oslo ricepile model","url":"https://ar5iv.labs.arxiv.org/html/cond-mat/0608144"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/cond-mat/0608144"},{"title":"Steady State and Relaxation Spectrum of the Oslo Rice-pile","url":"https://arxiv.org/pdf/cond-mat/0309490"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2508.06315"},{"title":"Anchored advected interfaces, Oslo model, and roughness at depinning","url":"https://arxiv.org/pdf/2302.13749"},{"title":"Theory and Experiments for Disordered Elastic Manifolds, Depinning, Avalanches, and Sandpiles","url":"https://arxiv.org/pdf/2102.01215"},{"title":"The Oslo rice pile model is a quenched Edwards-Wilkinson equation","url":"https://arxiv.org/pdf/cond-mat/0209531"},{"title":"Calculation of the transition matrix and of the occupation probabilities for the states of the Oslo sandpile model","url":"https://arxiv.org/pdf/cond-mat/0310181"}]

I ran one search and did not find the doctoral thesis or a rigorous proof of the exp(−κL³) asymptotics. The results do contain related material:

- **Large deviations in the steady state:** A 2006 paper on rare height fluctuations says that the probability of large negative height fluctuations ∆h = −αL about the mean varies as exp(−κα⁴L³) as L → ∞ with α held fixed, and κ > 0. The same paper frames this as a result it builds on from an earlier 2006 publication, and it estimates these probabilities numerically rather than proving them.
- **Exact small-system values:** The minimum-slope configuration has exact steady-state probabilities for small L. The listed expressions for L = 2, 3, 4 are (1 + p)q⁴, (1 + 4p + 6p² + 5p³ + 2p⁴)q¹⁰, and (1 + 10p + 45p² + 125p³ + 241p⁴ + 81p⁹ + 18p¹⁰)q²⁰, where q = 1 − p. Their exact-numerics figure is a separate source from the L³ claim.
- **Explicit stationary formula:** A 2025 preprint derives such an expression for the Oslo model. It works by summing over paths that respect the model's invariants, and it is a possible route to the rigorous asymptotics you asked about, though I did not verify that it addresses the rare-event regime.
- **Background:** The model is a cellular automaton designed to model experiments on granular piles displaying self-organized criticality, per the arXiv abstract for cond-mat/0310181.

To locate the thesis itself, searching a university repository (for example, the University of Oslo's DUO archive) with the author's name or the phrase "Oslo model" would be the next step.


````

### TOOL RESULT  2026-12-29T18:13:55

````
Web search results for query: "Oslo ricepile model probability all slopes one weak disorder limit 1/18 p^2 L^3 log(1/p) proof"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/cond-mat/0608144"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1710.00179v1"},{"title":"Sampling rare fluctuations of height in the Oslo ricepile model","url":"https://ar5iv.labs.arxiv.org/html/cond-mat/0608144"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2508.06315"},{"title":"arxiv.org","url":"https://arxiv.org/abs/cond-mat/0310181v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/cond-mat/0310181"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/cond-mat/0209531v1"},{"title":"The Oslo rice pile model is a quenched Edwards-Wilkinson equation","url":"https://arxiv.org/pdf/cond-mat/0209531"},{"title":"Steady State and Relaxation Spectrum of the Oslo Rice-pile","url":"https://arxiv.org/pdf/cond-mat/0309490"},{"title":"Theory and Experiments for Disordered Elastic Manifolds, Depinning, Avalanches, and Sandpiles","url":"https://arxiv.org/pdf/2102.01215"}]

I ran one search. It did not find a source containing the result you're looking for (a proof that the all-slopes-one probability behaves like 1/18 · p² L³ log(1/p) in the weak-disorder limit), so I can't confirm that formula from these results.

What the results do cover:

- **Exact small-L values:** A Pradhan–Dhar paper on large height fluctuations in the Oslo model lists the probability of the minimum-slope configuration (all slopes 1) for small systems. The table gives (1 + p)q⁴ for L = 2, (1 + 4p + 6p² + 5p³ + 2p⁴)q¹⁰ for L = 3, with q = 1 − p. These are exact finite-size expressions, not the asymptotic law you asked about. The same paper says the minimum-slope probability was calculated exactly numerically against system size.
- **Stationary-state expression:** A 2025 arXiv preprint (2508.06315) says it derives such an expression for the Oslo model, obtained by summing over all paths leading to a given configuration under the constraint specified by the invariants. This is the most likely place to look for a general-L formula, though I haven't verified its contents.
- **Background:** Corral's 2003 paper (cond-mat/0310181) addresses calculating the transition matrix and occupation probabilities for Oslo states. Pruessner's paper (cond-mat/0209531) maps the model to a quenched Edwards–Wilkinson equation, which is relevant to the weak-disorder framing.

Suggested next steps: check arXiv 2508.06315 for an explicit all-slopes-one formula, and search for a mathematical-physics paper on the Oslo model's minimal-slope or recurrent-state probability with an asymptotic in p and L.


````

## ASSISTANT  2026-12-29T18:14:04

Nothing public settles the question, and the proposers' repository still has its single original commit. I'm writing the remaining deliverables now, then running a last consistency check.

### TOOL CALL Bash  2026-12-29T18:14:32

````
command:
cd /WORK/PC-9013964/out; cat > README.md <<'E'
# The weak-disorder cost of the least steep Oslo ricepile is 1/18

**Result.** Let $P_L(p)$ be the probability that the Oslo pile, started from slopes 2 with fresh thresholds (2 with probability $p$, otherwise 1), relaxes to all slopes one. For every sequence with $p\to0$ and $pL\to\infty$,

$$\frac{-\log P_L(p)}{p^2L^3\log(1/p)}\longrightarrow\frac1{18}.$$

This answers the question as stated, in the affirmative. The joint limit is proved with uniform estimates.

## Claims

1. **Theorem.** The limit above holds. It is proved in `proof.md`. The program checks only the constants (1/6 per band, 1/18 from both halves).
2. **Criterion** (Lemmas 1 and 2). The pile fails to reach all ones exactly when a "ramp" exists. A ramp is a path of heights whose speed drops only by one and only at a marked site, down to speed zero.
3. **Upper half** (Section 2). There is no ramp if there are no very high speeds, no low marks and none of a listed set of mark pairs. The list has at most $[(a/4-1/12)L^3+2aL^2]\sum1/v$ pairs.
4. **Generated barrier fields** (Lemmas 3 to 7 and 10). A coarse field of least speeds, generated by caps, transport and a two-mark rule, claims only attainable speeds. It is closed under transport, rises by at most one over a distance $W$, and its level sets are made of long runs.
5. **Regularisation and calibration** (Lemmas 8, 9, 11, 12). Steep falls of the field can be removed at a small cost. An exact summation identity then bounds the number of excluded pairs from below for every field. The continuum value is 1/6 times $L^3\log M$ for a height band of ratio $M$.
6. **Decoupling** (Lemma 15). The probability that no pair of a family is fully marked is at most $e^{-\mu+\Delta/2}$.

## Idea of the new half

Without a ramp, the field of least speeds must block every opportunity to lower the speed by two marks. The calibration shows that every possible field blocks at least $(1/6-o(1))L^3\log M$ pairs in a height band of ratio $M$. Each pair costs $p^2$. The number of fields is only $e^{O(K^3)}$ in the band of speed $K$, which is negligible for $K\le p^{2/3+d}L$. There are about $\frac13\log(1/p)/\log M$ disjoint bands. The product gives $\frac13\cdot\frac16=\frac1{18}$.

## Earlier work and what is new

The closest earlier result is the note that posed the question: X. Zhang and Z. Cui, "The cost of clearing an Oslo ricepile" (29 December 2026, https://github.com/DelicateNorman/oslo-weak-thresholds). It is not refereed. It proves $0<\liminf\le\limsup\le1/18$. The ramp criterion, the upper bound 1/18, the split into height bands and the idea of a reachable family with the "up by at most one" property are theirs. New here is the sharp bound $\liminf\ge1/18$, and with it the limit. It uses the two-scale field, its regularisation, the calibration over arbitrary fields and the entropy count. Pradhan and Dhar (cond-mat/0608144) argued for a decay $e^{-\kappa L^3}$ at fixed disorder, without a weak-disorder constant.

## How to reproduce

`python3 -I verify.py` from this folder. It takes about 11 seconds on one core, needs numpy and sympy, prints one line per claim, and exits 0 only if all pass. Each claim has a negative control. The program tests the finite lemmas on complete enumerations and random instances. It does not prove the limit. The proof is in `proof.md`.

`src/pair_count.py` is a separate illustration that shares no code with the checker. It counts the excluded pairs of given barriers directly. For the optimal curve at $L=48000$, $K=64$, $M=8$ a sampled count gives about 0.1645, and about 0.1667 with the mean rounding loss added (output in `runs/pair_count.txt`). The predicted value is 1/6. The other five curves gave larger values. These are sampled numbers and not part of the proof.

## What stays open

Nothing of the stated question. Not covered: the rate of convergence, fixed $p$, and bounded $pL$. The proof has not been refereed or formalised.
E
cat >> sources.md <<'E'
- Final search on 2026-12-29, 18:15 UTC. Checked the commit list of the proposers' repository (one commit), the public issue list for this problem, the papers that cite cond-mat/0608144, recent Zenodo records, and four web searches (exact claim, doctoral theses, personal pages and Zenodo, general theorem). Only titles and search summaries were read. No proof of the sharp constant was found. The list of papers citing 2508.06315 could not be fetched in this last run.
E
cat >> log.md <<E
- $(date -u '+%Y-%m-%d %H:%M UTC'). Read the proof again line by line, renamed clashing symbols, repeated the prior-work search (nothing new), ran the checker (all claims pass) and wrote the deliverables.
E
cat >> ../notes.md <<'E'
## Review list (step 3), answers
- Direction of bounds: verify.py has no stored decimal constants. exp_upper/exp_lower are rational with tail term. Pair count ratio tested as <= 3/10 exactly.
- Printed numbers: only 0.30 in claim 3 (tested) and sampled illustration numbers, called "about".
- PASS meaning: claim 1 line says constants only, theorem rests on proof.md.
- Ends of ranges: h=1 unwinding, s=0, sigma<s, k=2 stop, Q bad intervals leaving the run, negative rows, m=1 in 2.1, a+1<=0 caps, G(Z)<=k2-2 all checked by hand.
- Model: same P_L, same joint limit. Boundary site L in Lemma 1.
- Claim type: full solution. Closest earlier: Zhang and Cui note, named in README and summary.json.
E
python3 -I - <<'E'
import json,sys,numpy,sympy
d={
[setup field],"claim":"full solution",
"title":"The limit is 1/18: the matching lower bound on the cost holds along every sequence p->0, pL->infinity",
"open_part":"The whole question: whether R_L(p) tends to 1/18 along every sequence with p to 0 and pL to infinity. The missing half was the sharp bound liminf R_L >= 1/18.",
"builds_on":"The proposal itself (issue #13964) and its linked note by X. Zhang and Z. Cui. No earlier submission exists.",
"result":"For every sequence with $p\\to0$ and $pL\\to\\infty$, $R_L(p)=-\\log P_L(p)/(p^2L^3\\log(1/p))$ tends to $1/18$. The answer to the question is yes, and the proof is uniform in the joint limit. The upper bound limsup $\\le 1/18$ is the proposers' argument, rewritten and rechecked. New is the sharp bound liminf $\\ge 1/18$. If the pile clears, a coarse field of least attainable speeds must block every opportunity to lower the speed by two aligned strong thresholds. An exact summation identity shows that every possible field blocks at least $(1/6-o(1))L^3\\log M$ pairs in a height band of ratio $M$, up to an additive constant times $L^3$. A regularisation of the field makes the pairs nearly independent, so each costs $p^2$, and the number of fields is negligible. About $\\log(1/p)/(3\\log M)$ disjoint bands then give $1/3\\cdot1/6=1/18$.",
"checker_note":"verify.py tests the ramp criterion on all stacks up to L=3 and on random stacks, and the finite lemmas of both halves on random instances with integer arithmetic, with a negative control for each claim. The limit itself rests on the written proof in proof.md, which has not been refereed.",
"sources":[
"X. Zhang and Z. Cui, The cost of clearing an Oslo ricepile, https://github.com/DelicateNorman/oslo-weak-thresholds (commit 60d10b70), ramp criterion, limsup <= 1/18, positive liminf, height bands",
"P. Pradhan and D. Dhar, arXiv cond-mat/0608144, https://arxiv.org/abs/cond-mat/0608144, expected cubic decay at fixed disorder and small-size values",
"D. Dhar, arXiv cond-mat/0309490, https://arxiv.org/abs/cond-mat/0309490, abstract and equation (19), exact steady state",
"P. Pradhan and D. Dhar, arXiv cond-mat/0511237, https://arxiv.org/abs/cond-mat/0511237, section 5, heuristic law for the minimum slope probability",
"V. Lallemant and V. Rossetto, arXiv 2508.06315, https://arxiv.org/abs/2508.06315, abstract and closing discussion, asymptotics named as work in progress",
"P. Pradhan, doctoral thesis, TIFR, https://web.archive.org/web/2020/https://theory.tifr.res.in/Research/Thesis/PunyabrataPradhan.pdf, sections 4.3.1 to 4.3.3, same heuristic law"],
"software":"Python %s, numpy %s, sympy %s"%(sys.version.split()[0],numpy.__version__,sympy.__version__),
"notes":[
"Method: generated two-scale barrier field, regularisation, calibration identity, Boppana-Spencer decoupling, union bound over fields, product over disjoint height bands.",
"Hypotheses: p tends to 0 and pL tends to infinity, nothing else. No condition links log L and log(1/p).",
"Stays open: rate of convergence, fixed p, bounded pL. Nothing of the stated question.",
"Closest earlier result: the proposers' note proves 0 < liminf <= limsup <= 1/18. New beyond it is liminf >= 1/18, hence the limit.",
"The boundary at the last site, the stopping condition and the dependence of overlapping pairs are treated in Lemmas 1, 2, 11 and 15 of proof.md."]}
assert len(d["title"])<=110
json.dump(d,open("summary.json","w"),indent=1)
E
rm -rf __pycache__; grep -n ';' README.md proof.md log.md sources.md summary.json | head; grep -n -i 'notes_plan\.md\|brief\|notes_literature\.md\|list_issues\.py\|[setup file]' *.md summary.json verify.py src/* | head; (time python3 -I verify.py > check_output.txt; echo exit $?) 2>&1 | grep -E 'real|exit'; tail -1 check_output.txt; ls -R . | head -20; date -u
````

### TOOL RESULT  2026-12-29T18:14:43

````
real	0m10.497s
exit 0
ALL CLAIMS PASS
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
pair_count.txt

./src:
pair_count.py
Tue Dec 29 18:14:43 UTC 2026
````

### TOOL CALL Bash  2026-12-29T18:14:55

````
command:
cd /WORK/PC-9013964/out; sed -i 's/18:15 UTC. Checked/18:12 UTC. Checked/' sources.md; python3 -I -c "
import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],len(d['title']),d['setup field'] if 'setup field' in d else 'missing')
d['setup field']='';json.dump(d,open('summary.json','w'),indent=1)"; python3 -I /TOOLS/list_issues.py PC-9013964; tail -3 log.md | cut -c1-120
````

### TOOL RESULT  2026-12-29T18:14:56

````
[setup value] full solution 101 missing
0 issue(s) name PC-9013964
- 2026-12-29 17:59 UTC. Found a complete argument on paper for the lower half, with generated barrier fields on two coar
- 2026-12-29 18:11 UTC. All lemmas tested without failure. A test run showed that labels below height zero need a conven
- 2026-12-29 18:14 UTC. Read the proof again line by line, renamed clashing symbols, repeated the prior-work search (not
````

## ASSISTANT  2026-12-29T18:14:57

Done.

## USER  2026-12-29T18:26:41

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-29T18:26:44

````
command:
cd /WORK/PC-9013964; date -u; wc notes_review.md; head -c 14000 notes_review.md; ls -la . out; python3 -I /TOOLS/list_issues.py PC-9013964 | head
````

### TOOL RESULT  2026-12-29T18:26:45

````
Tue Dec 29 18:26:44 UTC 2026
  66 1593 8953 notes_review.md
[setup line removed]
Closest earlier result: X. Zhang and Z. Cui, "The cost of clearing an Oslo ricepile", github.com/DelicateNorman/oslo-weak-thresholds, commit 60d10b7 (2026-12-29, unrefereed): 0 < liminf R_L <= limsup R_L <= 1/18 in the same joint regime, sharp lower half left open
[setup line removed]

Review run 2026-12-29, 18:15 to 18:27 UTC. Own code in `ref/` (mytest.py, pairs4.py, logs mytest.log, mytest2.log), checker copy in `ref/run/`.

## Does it settle the whole question?

The question has one part: "Prove or disprove that for every sequence with p -> 0 and pL -> infinity, R_L(p) = -log P_L(p) / (p^2 L^3 log(1/p)) -> 1/18", natural logs, joint limit.

- Settled, in the affirmative, by the Theorem of proof.md (section 0), proved as limsup <= 1/18 (section 2) plus liminf >= 1/18 (sections 3 to 9).
- Model: same experiment (slopes 2, threshold 2 with probability p, last site loses one, fresh draw at the toppled site only). Lemma 1 maps it to the marks xi(i,r) correctly. I checked this against an exact Markov chain of the relaxation (below).
- No narrowing. Hypotheses are exactly p -> 0 and pL -> infinity. No link between log L and log(1/p) is assumed (Lemma 16 has no log factor). The band parameters satisfy K_b >= p^(-d) pL -> infinity and L/K_b >= p^(-2/3-d) -> infinity, uniform in b. "For all sequences" is kept.
- Fixed p, bounded pL and a rate are not claimed, and the question does not ask for them.

## What I checked

1. Statement. Same quantity and conventions as input/problem.json. Claim type "full solution" is right if the proof holds.

2. Proof, line by line (all 233 lines).
   - Lemma 1, 2: Delta^{-1} = min(i,j), Delta n = 1, n_i = i(2L+1-i)/2, the "first site to exceed" argument, the r_i = 0 case at i = L. Correct.
   - Section 2.1: drops >= k + s, at most s+1 groups, so 2m >= k-1. Speed and height counts, AM-GM step, p^(2m). Correct.
   - Section 2.2: identity (3) rederived by hand, all four case splits followed. Correct. Section 2.3: sum over j gives (a/4 - 1/12)L^3 + 1.75 a L^2 + lower terms, inside the stated 2aL^2.
   - Lemma 3 (C), 4, 5, 6 (U), 7 (I), 8: followed each case (cap, transport, pair rule, strip interior, strip boundary). The pair-rule heights r_1+(k-1)T'-s and r_1+kT'-s are right. T' >= W is what (U) needs for the label k-1, and it holds since T' >= 2W.
   - Lemma 9: (C) for G in both cases, count of bad points via sum of falls. Correct.
   - Lemma 10: z's row lies inside the label k-1 interval since delta' >= 2h, then T-T' > 0 steps at speed k-1. Correct. The k = 2 case gives a ramp.
   - Lemma 11: endpoint identity X_2 + tau(k_2,t_2) = Z + (W+2h, (k_2-1)(W+2h)-h) checked. Gives k_2 - k_1 <= 1 + ceil(J t_1/W).
   - Lemma 12: I rederived the indicator identity (it is exact) and the change of variables to A. E bound follows from Lemma 8.
   - Lemma 13: Taylor signs, the theta integrals c_1 l and c_2 l^2, the quadratic in b with positive b^2 coefficient (Psi_y <= 0), minimum (1/y)(c_1 f/2 - c_2 f'^2/4), integral 1/3 - 1/6 = 1/6, cutoff losses 5x_0/2, x_0 log M, 1/4, (log 8)/6 + 1/4 = 0.597 < 3/5. Correct. The lower bound does not depend on the sign of the linear term in b, so it is robust.
   - Lemma 15 (Boppana and Spencer form of Janson), Lemma 16 (induction for "beta < cap implies (a+1)/j <= rho*", count 4^n per j), Prop. 17 (union over fields is legitimate because S(g) is a fixed set for each value g), section 9 (band arithmetic, n_b log M -> (1/3 - 2d) log(1/p)). Correct.
   I found no gap that changes a claim.

3. Checker. `python3 -I verify.py` in ref/run: exit 0, 10.4 s, output identical to check_output.txt, ALL CLAIMS PASS. Claim 1 is constants only and says so. Claims 2 to 6 test the finite lemmas with negative controls. They are not circular. The only rounding code is exp_upper / exp_lower (lines 496 to 508), exact rationals, used only in 
[... 7018 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T18:27:03

````
command:
cd /WORK/PC-9013964; cat > scripts/burst.py <<'E'
import sys,importlib.util
sp=importlib.util.spec_from_file_location("v",sys.argv[1]);v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v)
import numpy as np
c=int(sys.argv[2]);L,h,m,j0,H0,H1,tmax,p=v.CASES[c]
for dens in (0.3,0.6):
  for span in (tmax//2+4,tmax+6):
    rng=np.random.default_rng(c);Hd=6*H1
    mk=rng.random((L+1,Hd+1))<dens; mk[:, :1]=False; mk[j0*h+span:]=False; mk[:j0*h]=False
    F=v.Field(mk,L,h,m,j0,H0,H1,tmax,Hd);W=F.W
    r=[]
    for J in (2,3,5):
        GJ={i:v.regularise(g,J,W) for i,g in F.G.items()}
        nb=sum(int(np.sum(GJ[i][H0:H1]<F.G[i][H0:H1])) for i in GJ)
        box=(j0*h,F.last-(tmax+W+2*h),H0,H0+150)
        S,A,E,D,ok=v.calibration(GJ,h,W,tmax,box,rng);S0,A0,E0,D0,ok0=v.calibration(F.G,h,W,tmax,box,rng)
        r.append((J,nb,E>0,E0>0,ok and S==A-E+D))
    print(c,dens,span,"pairs",len(F.pairs),"top",F.altered_top,F.A,r)
E
export OMP_NUM_THREADS=1; seq 0 7 | xargs -P 8 -I{} timeout 100 python3 -I scripts/burst.py out/verify.py {} 2>&1 | cut -c1-230 | sort
grep -n "frac13\\\\log\|2M}m\|2M}J\|J/\\\\omega\|m\\\\ge2M\|speeds .\\\\ge0" out/proof.md | cut -c1-200; grep -n "log(1/p)" out/README.md | cut -c1-160; grep -n "section 5\|def claim5\|def claim4\|fields\[::3\]\|make_fields(rng" out/verify.py; grep -n 2508 out/sources.md | cut -c1-120
````

### TOOL RESULT  2026-12-29T18:27:07

````
0 0.3 17 pairs 489 top 422 990 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
0 0.3 32 pairs 2267 top 422 990 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
0 0.6 17 pairs 1822 top 422 990 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
0 0.6 32 pairs 9323 top 422 990 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
1 0.3 17 pairs 434 top 391 990 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
1 0.3 32 pairs 2335 top 391 990 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
1 0.6 17 pairs 1888 top 397 990 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
1 0.6 32 pairs 9968 top 397 990 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
2 0.3 19 pairs 908 top 294 720 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
2 0.3 36 pairs 4653 top 294 720 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
2 0.6 19 pairs 3715 top 294 720 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
2 0.6 36 pairs 18639 top 294 720 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
3 0.3 19 pairs 1018 top 289 720 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
3 0.3 36 pairs 4694 top 289 720 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
3 0.6 19 pairs 3788 top 294 720 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
3 0.6 36 pairs 18405 top 294 720 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
4 0.3 16 pairs 760 top 578 1200 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
4 0.3 30 pairs 3019 top 578 1200 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
4 0.6 16 pairs 3070 top 581 1200 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
4 0.6 30 pairs 12600 top 581 1200 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
5 0.3 19 pairs 595 top 252 760 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
5 0.3 36 pairs 3997 top 252 760 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
5 0.6 19 pairs 2373 top 252 760 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
5 0.6 36 pairs 16000 top 252 760 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
6 0.3 13 pairs 136 top 165 495 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
6 0.3 24 pairs 1219 top 165 495 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
6 0.6 13 pairs 567 top 165 495 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
6 0.6 24 pairs 5091 top 165 495 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
7 0.3 14 pairs 66 top 333 990 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
7 0.3 26 pairs 798 top 333 990 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
7 0.6 14 pairs 254 top 334 990 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
7 0.6 26 pairs 3107 top 334 990 [(2, 0, False, False, True), (3, 0, False, False, True), (5, 0, False, False, True)]
10:What is new. The criterion and the bound $\limsup\le1/18$ are due to X. Zhang and Z. Cui (the note that posed the question). Sections 1 and 2 are a rewritten and rechecked version of their argument
61:$$\Big[\Big(\frac a4-\frac1{12}\Big)L^3+2aL^2\Big]\sum_
[... 2229 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T18:27:31

````
command:
cd /WORK/PC-9013964; python3 -I - <<'E'
s=open('out/verify.py').read()
s=s.replace("proof.md, section 5.  Heights","proof.md, section 4.  Heights")
s=s.replace('''def claim4(fields):
''','''PLANT = (120, 2, 2, 8, 120, 960, 24)       # L, h, m, j0, H0, H1, tmax


def planted_fields(rng, n):
    """Real mark stacks with steep falls.  Chains of marked pairs are planted: each pair starts at the lower
    edge of the run made by the previous one.  The field is then generated by the ordinary rules."""
    L, h, m, j0, H0, H1, tmax = PLANT
    W, out = m * h, []
    for _ in range(n):
        Hdom = 6 * H1
        mk = np.zeros((L + 1, Hdom + 1), dtype=bool)
        for k0 in range(4, 8):
            i = 2 * int(rng.integers(17, 25)) + 1
            r = k0 * i - int(rng.integers(0, 4))
            for _depth in range(3):
                F = Field(mk, L, h, m, j0, H0, H1, tmax, Hdom)
                k = int(F.G[i][r])
                t = W + int(rng.integers(0, 2))
                jj = cdiv(i + t + W + h, h)
                if k < 3 or jj * h + 1 > L - 20:
                    break
                mk[i][r] = mk[i + t][r + (k - 1) * t] = True
                T, dl = jj * h - i, jj * h - i - t
                low = cdiv(r + (k - 1) * T - dl, h) * h        # lowest height of the new run
                i, r = jj * h + 1, low + k - 1 + int(rng.integers(0, 2))
        out.append((PLANT + (0,), mk, Field(mk, L, h, m, j0, H0, H1, tmax, Hdom)))
    return out


def claim4(fields):
''')
open('out/verify.py','w').write(s)
E
cat > scripts/pl.py <<'E'
import sys,importlib.util
sp=importlib.util.spec_from_file_location("v",sys.argv[1]);v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v)
import numpy as np
rng=np.random.default_rng(3)
for (L,h,m,j0,H0,H1,tmax,p),mk,F in v.planted_fields(rng,3):
    W=F.W
    for J in (2,3,5):
        GJ={i:v.regularise(g,J,W) for i,g in F.G.items()}
        nb=sum(int(np.sum(GJ[i][H0:H1]<F.G[i][H0:H1])) for i in GJ)
        o=[]
        for H in (H0,H0+100,H0+200):
          for G in (F.G,GJ):
            S,A,E,D,ok=v.calibration(G,h,W,tmax,(j0*h,F.last-(tmax+W+2*h),H,H+150),rng); o.append((E>0,ok and S==A-E+D))
        print("marks",int(mk.sum()),"pairs",len(F.pairs),"J",J,"bad",nb,"maxfall",max(int(-np.diff(g).min()) for g in F.G.values()),o,flush=True)
E
timeout 100 python3 -I scripts/pl.py out/verify.py
````

### TOOL RESULT  2026-12-29T18:28:03

````
marks 24 pairs 12 J 2 bad 240 maxfall 2 [(False, True), (False, True), (True, True), (True, True), (True, True), (True, True)]
marks 24 pairs 12 J 3 bad 122 maxfall 2 [(False, True), (False, True), (True, True), (True, True), (True, True), (True, True)]
marks 24 pairs 12 J 5 bad 0 maxfall 2 [(False, True), (False, True), (True, True), (True, True), (True, True), (True, True)]
marks 22 pairs 11 J 2 bad 228 maxfall 2 [(True, True), (True, True), (True, True), (True, True), (True, True), (True, True)]
marks 22 pairs 11 J 3 bad 116 maxfall 2 [(True, True), (True, True), (True, True), (True, True), (True, True), (True, True)]
marks 22 pairs 11 J 5 bad 0 maxfall 2 [(True, True), (True, True), (True, True), (True, True), (True, True), (True, True)]
marks 22 pairs 11 J 2 bad 199 maxfall 2 [(True, True), (True, True), (True, True), (True, True), (True, True), (True, True)]
marks 22 pairs 11 J 3 bad 102 maxfall 2 [(True, True), (True, True), (True, True), (True, True), (True, True), (True, True)]
marks 22 pairs 11 J 5 bad 0 maxfall 2 [(True, True), (True, True), (True, True), (True, True), (True, True), (True, True)]
````

### TOOL CALL Bash  2026-12-29T18:28:21

````
command:
cd /WORK/PC-9013964/out; python3 -I - <<'E'
v=open('verify.py').read()
def V(a,b):
    global v
    assert v.count(a)==1,(v.count(a),a); v=v.replace(a,b)
V("def claim5(fields, rng):\n","def claim5(real, planted, synthetic, rng):\n    fields = real + planted + synthetic\n    tags = [\"random\"] * len(real) + [\"planted\"] * len(planted) + [\"synthetic\"] * len(synthetic)\n    acts, loss = dict.fromkeys(tags, 0), dict.fromkeys(tags, 0)     # points with G < g, fields with E > 0\n")
V("        J = [2, 3, 5, 8][idx % 4]\n","        J = [2, 3][idx % 2] if tags[idx] == \"planted\" else [2, 3, 5, 8][idx % 4]\n")
V("                nbad += bad\n","                nbad += bad\n                acts[tags[idx]] += bad\n")
V("        if idx % 2 == 0:\n            box = (j0 * h, F.last - (tmax + W + 2 * h), H0, H0 + 150)\n","        if idx % 2 == 0 or tags[idx] == \"planted\":\n            low = H0 + 200 if tags[idx] == \"planted\" else H0\n            box = (j0 * h, F.last - (tmax + W + 2 * h), low, low + 150)\n")
V("                    npos += E > 0\n","                    npos += E > 0\n                    loss[tags[idx]] += E > 0\n")
V("nbad > 1000 and npos > 0","nbad > 1000 and min(acts[\"planted\"], acts[\"synthetic\"]) > 0\n    ok &= loss[\"planted\"] > 0")
V("Control (not closed) fails: %s.\"\n           % (nbad, npts, maxdeg, ncal, npos, ctrl)","Control (not closed) fails: %s. \"\n           \"Points moved by the regularisation: %s. Fields with offset loss: %s.\"\n           % (nbad, npts, maxdeg, ncal, npos, ctrl, acts, loss)")
V("    claim4(fields)\n","    planted = planted_fields(rng, 6)\n    claim4(fields + planted)\n")
V("claim5(fields[::3] + make_fields(rng, 2, synthetic=True), rng)","claim5(fields[::3], planted, make_fields(rng, 2, synthetic=True), rng)")
open('verify.py','w').write(v)

s=open('proof.md').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
R(r"the split into about $\frac13\log(1/p)$ disjoint height bands",r"the split into disjoint height bands, of order $\log(1/p)$ many (their count is $\frac{\log(1/p)}{3\log4}+O(1)$)")
R(r"with speeds $\ge0$ and $\le k$ at its end, whose drops",r"with speeds $\ge0$ such that the outgoing speed $k$ is allowed at its end, and whose drops")
R(r"take at most $3+J/\omega$ values. So every point belongs to at most $D=(4+J/\omega)L/K$",r"take at most $3+J/(2\omega)$ values. So every point belongs to at most $D=(4+J/(2\omega))L/K$")
R(r"there are at most $k_2-k_1+1\le3+J/\omega$ values",r"we have $Jt_1/W\le J/(2\omega)$, and there are at most $k_2-k_1+1\le2+\lceil J/(2\omega)\rceil\le3+J/(2\omega)$ values")
R(r"and $D=(4+J/\omega)L/K$",r"and $D=(4+J/(2\omega))L/K$")
R(r"0\le E\le\Big(\frac{2M}m+o(1)\Big)L^3",r"0\le E\le\Big(\frac Mm+o(1)\Big)L^3")
R(r"then $m\ge2M$ and $J\ge2M$",r"then $m\ge M$ and $J\ge2M$")
R("- *What is not covered.*","- *Slow convergence.* The errors include terms of relative order $1/K$, $K/L$ and $1/\\log M$. So sizes that can be reached on a computer are far from the limit.\n- *What is not covered.*")
open('proof.md','w').write(s)

q=open('sources.md').read().split('\n')
i=[n for n,l in enumerate(q) if l.startswith('- https://arxiv.org/abs/2508.06315')]
assert len(i)==2
q[i[0]]="- https://arxiv.org/abs/2508.06315 (Lallemant and Rossetto). Read the abstract and the closing discussion, and searched the text for asymptotic statements. No weak-disorder limit was found. Asymptotics of the coefficients are named there as work in progress."
del q[i[1]]
open('sources.md','w').write('\n'.join(q))
E
sed -n 1,3p sources.md | cut -c1-80; grep -n "J/\\\\omega" proof.md; (time python3 -I verify.py > check_output.txt; echo exit $?) 2>&1 | grep -E "real|exit|Err"; cat check_output.txt
````

### TOOL RESULT  2026-12-29T18:29:04

````
# Sources opened

- https://github.com/DelicateNorman/oslo-weak-thresholds at commit 60d10b70a6ea9
real	0m42.565s
exit 0
CLAIM 1: PASS  constants only: density minimum integrates to 1/6, lower half 1/18, upper half 1/18. The limit theorem itself is proved in proof.md, not by this program.
CLAIM 2: PASS  ramp criterion = relaxation on all stacks L<=3 (P_1(1/2)=1/2^1, P_2(1/2)=3/2^5, P_3(1/2)=84/2^14) and 840 random stacks 4<=L<=10 (493 with a ramp). Control with reversed stacks: 121 mismatches.
CLAIM 3: PASS  no ramp on 300 stacks after clearing low marks and forbidden pairs (control: 264 of them had a ramp before the pairs were cleared). Pair count at most 0.30 times its bound in 3 cases.
CLAIM 4: PASS  30 generated fields, 6024240 points. All speeds attainable, properties (C),(U),(I), caps, and 15475 marked pairs obeyed. Control (one speed too low) rejected: True.
CLAIM 5: PASS  regularised fields keep (C),(U),(I),(D), bad points within the bound (11178 of 6375093), spread of k at a second mark at most 3. Calibration identity exact on 36 weighted fields (18 with offset loss). Control (not closed) fails: True. Points moved by the regularisation: {'random': 0, 'planted': 2200, 'synthetic': 8978}. Fields with offset loss: {'random': 0, 'planted': 12, 'synthetic': 6}.
CLAIM 6: PASS  P(no marked pair) <= exp(-mu+Delta/2) on 40 random pair systems, exact enumeration. Control: exp(-mu) alone is violated by a star: True.
ALL CLAIMS PASS
````

## ASSISTANT  2026-12-29T18:29:10

All claims pass, now in 43 s, with the regularisation and the offset term exercised on fields built from real marks. Updating README, summary.json, log and notes next.

### TOOL CALL Bash  2026-12-29T18:29:20

````
command:
cd /WORK/PC-9013964/out; python3 -I - <<'E'
import json
s=open('README.md').read()
def R(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
R("It takes about 11 seconds on one core","It takes about 45 seconds on one core")
R("The ramp criterion, the upper bound 1/18, the split into height bands and","The ramp criterion, the upper bound 1/18, the split into disjoint height bands (of order $\\log(1/p)$ many) and")
R("It does not prove the limit. The proof is in `proof.md`.","It does not prove the limit. The proof is in `proof.md`. In particular `CLAIM 1: PASS` refers to the constants only, not to the theorem.\n\nOn fields from purely random marks at these sizes the regularisation of claim 5 changes nothing and the offset loss is zero. So claim 5 also uses six stacks with planted chains of marks, where the ordinary rules produce steep falls, and synthetic fields with steep falls. The output line lists the three kinds separately.")
R("These are sampled numbers and not part of the proof.","These are sampled numbers and not part of the proof. Convergence is slow. At $L=3000$, $K=16$ the plain count is still about 0.157.")
R("The proof has not been refereed or formalised.","The proof has not been published in a refereed journal or checked formally.")
open('README.md','w').write(s)
d=json.load(open('summary.json'))
d["checker_note"]="verify.py tests the ramp criterion on all stacks up to L=3 and on random stacks, and the finite lemmas of both halves on random, planted and synthetic instances, with a negative control for each claim. For claim 1 it checks only the constants. The limit itself rests on the written proof in proof.md, which has not been checked formally."
d["notes"]=[n for n in d["notes"] if not n.startswith("Checker scope")]+["Checker scope: on purely random marks the regularisation never acts at the tested sizes, so its lemmas are tested on planted mark stacks and on synthetic fields. Convergence to the limit is slow, and no rate is claimed."]
json.dump(d,open('summary.json','w'),indent=1)
E
cat >> log.md <<E
- $(date -u '+%Y-%m-%d %H:%M UTC'). Revision after the report, which found no gap that changes a claim. Sharpened the stated constants in Lemma 11 (3 + J/(2 omega)) and Lemma 12 (M/m), and adjusted Propositions 14 and 17. Corrected the wording of Lemma 5, the description of the proposers' band count, a section number in the checker and a double entry in the source list.
- $(date -u '+%Y-%m-%d %H:%M UTC'). The report noted that the regularisation never acts on random fields. Dense bursts of marks did not change this (dead end). Planted chains of marked pairs do produce steep falls, so six such stacks were added to claims 4 and 5. All claims pass.
E
echo "- Revision 18:26 UTC: all points of notes_review.md fixed. scripts/burst.py = failed attempt, planted chains in verify.py work." >> ../notes.md
rm -rf __pycache__; grep -n ';' README.md proof.md log.md sources.md summary.json check_output.txt | head; grep -n -i 'notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|notes_review\.md\|list_issues\.py\|[setup file]' README.md proof.md log.md sources.md summary.json verify.py src/*; sed -n '/Lemma 11/,/square/p' proof.md | head -5; sed -n '/Take \$.omega/p' proof.md | cut -c1-900
python3 -I /TOOLS/list_issues.py PC-9013964; python3 -I /TOOLS/list_issues.py PC-9013964 --comments 13964 | tail -3|cut -c1-300
python3 -I verify.py > /tmp/co_pc.txt; echo exit $?; cmp /tmp/co_pc.txt check_output.txt && echo same; ls
````

### TOOL RESULT  2026-12-29T18:30:03

````
**Lemma 11 (few speeds at a second mark).** For a fixed point $Z$, the speeds $k=G(X)$ of the $(X,t)\in\mathcal S$ with second point $Z$ take at most $3+J/(2\omega)$ values. So every point belongs to at most $D=(4+J/(2\omega))L/K$ elements of $\mathcal S$.

*Proof.* Let $k_1$ be the smallest and $k_2$ the largest value, with elements $(X_1,t_1)$ and $(X_2,t_2)$. Let $Z=(i,r)$. From $X_1$ go $t_1$ steps with speed $k_1$. By (C), $G(i,r+t_1)\le k_1$. By (D), $G(Z)\le k_1+\lceil Jt_1/W\rceil$. If $G(Z)\le k_2-2$, then (C) with $h$ steps of speed $k_2-2$ and $W+h$ steps of speed $k_2-1$ from $Z$ gives $G\le k_2-1$ at $Z+(W+2h,(k_2-1)(W+2h)-h)=X_2+\tau(k_2,t_2)$. This contradicts $(X_2,t_2)\in\mathcal S$. So $k_2-1\le k_1+\lceil Jt_1/W\rceil$. Since $t_1\le L/(2K)$ and $W\ge\omega L/K$, we have $Jt_1/W\le J/(2\omega)$, and there are at most $k_2-k_1+1\le2+\lceil J/(2\omega)\rceil\le3+J/(2\omega)$ values. Given $Z$, the numbers $k$ and $t$ determine $X$, and $t$ has at most $L/K$ values. A point is the first point of at most $L/K$ elements. $\square$
*Proof.* By Lemma 10, $E_K$ is contained in the union, over the possible values $g$ of the generated field, of the events that no element of the fixed set $\mathcal S(g)$ is fully marked. By Lemma 11 each element of $\mathcal S(g)$ meets at most $2D$ others. Each union of two different meeting elements has three points, so $\Delta\le2D|\mathcal S|p^3$. Lemma 15 bounds each event by $\exp(-(1-pD)p^2|\mathcal S(g)|)$. Use Proposition 14 and Lemma 16. $\square$

*Proof.* Since $w\le1$, $|\mathcal S|$ is at least $\bar S$ minus the number of $(X,t)$ with $w>0$ and $h\mid i$ or $G(X)<g(X)$. The columns with $h\mid i$ give at most $(L/h+1)\cdot MKL\cdot L/K=o(L^3)$, since $h\to\infty$ as $L/K\to\infty$. By Lemma 9 the points with $G<g$ give at most $L\cdot\frac LK\cdot\frac2J(W\cdot O(K)+MKL)\le(\frac{2M}J+o(1))L^3$. Take $\omega\le1/C_1$, then $m\ge M$ and $J\ge2M$. The total loss is at most $\frac35+1+1+1+o(1)\le4$. $\square$
0 issue(s) name PC-9013964
0 issue(s) name PC-9013964
exit 0
same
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

## ASSISTANT  2026-12-29T18:30:08

All the problems listed in `notes_review.md` are fixed, and the checker passes all six claims (exit 0, about 45 seconds, output reproducible). The reviewer found no gap that changes a claim, so the result is still a full solution: the limit is 1/18.

- **Claim 1 wording:** the README, the checker output and `summary.json` now all say that `CLAIM 1: PASS` covers only the constants. The theorem itself rests on `proof.md`.
- **Loose constants:** Lemma 11 now states 3 + J/(2ω) and Lemma 12 states M/m, as their proofs give. Propositions 14 and 17 are adjusted to match.
- **Wording and references:** I corrected the proposers' band count, the sentence in Lemma 5, the section number in `verify.py` and the duplicate source entry.
- **Regularisation never acting on random fields:** this is still true at the sizes tested, and the README now says so. I added six stacks with planted chains of marks, where the ordinary rules do produce steep falls. Lemmas 9, 11 and 12 are therefore now tested on fields built from real marks as well as on synthetic ones.
- **Reader notes:** the slow convergence and the lack of a formal check of the proof are both stated.

No solution to this problem has appeared in the public issues.

Done.
