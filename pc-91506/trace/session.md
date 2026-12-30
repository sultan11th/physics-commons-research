# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91506. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-30T12:06:44 to 2026-12-30T12:41:00.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-30T12:06:45

[Instruction text removed. It starts the work on PC-91506 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-30T12:06:47

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md input/*; python3 -I /TOOLS/list_issues.py PC-91506 | head -40
````

### TOOL CALL Bash  2026-12-30T12:06:48

````
command:
cd /WORK; head -c 14000 notes_plan.md
````

### TOOL RESULT  2026-12-30T12:06:48

````
Wed Dec 30 12:06:47 UTC 2026
.:
total 188
drwxrwxr-x    6 user user  4096 Dec 30 12:06 .
drwxrwxr-x 1605 user user 69632 Dec 30 12:05 ..
-rw-rw-r--    1 user user  7346 Dec 30 11:57 notes_statement.md
-rw-rw-r--    1 user user  8456 Dec 30 12:01 code_search.md
drwxrwxr-x    4 user user  4096 Dec 30 12:03 dl
drwxrwxr-x    2 user user  4096 Dec 30 11:51 input
drwxrwxr-x    2 user user  4096 Dec 30 11:57 out
-rw-rw-r--    1 user user  6145 Dec 30 11:57 notes_plan.md
-rw-rw-r--    1 user user  4845 Dec 30 12:06 notes_literature.md
-rwxrwxr-x    1 user user 22480 Dec 30 11:55 probe_cone
-rw-rw-r--    1 user user  2339 Dec 30 11:55 probe_cone.cpp
drwxrwxr-x    2 user user  4096 Dec 30 12:04 runs

input:
total 36
drwxrwxr-x 2 user user 4096 Dec 30 11:51 .
drwxrwxr-x 6 user user 4096 Dec 30 12:06 ..
-rw-rw-r-- 1 user user    2 Dec 30 11:51 accepted_results.json
-rw-rw-r-- 1 user user 3364 Dec 30 11:51 problem.json
-rw-rw-r-- 1 user user 1195 Dec 30 11:51 proposal_comments.md
-rw-rw-r-- 1 user user 4718 Dec 30 11:51 proposal_issue.md
-rw-rw-r-- 1 user user  102 Dec 30 11:51 related_index.md
-rw-rw-r-- 1 user user    2 Dec 30 11:51 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 30 11:57 .
drwxrwxr-x 6 user user 4096 Dec 30 12:06 ..
-rw-rw-r-- 1 user user  896 Dec 30 12:06 log.md
-rw-rw-r-- 1 user user 1341 Dec 30 12:06 sources.md
   52  1060  6145 notes_plan.md
   48  1294  7346 notes_statement.md
   40   812  4845 notes_literature.md
    0     1     2 input/accepted_results.json
   47   433  3364 input/problem.json
   20   198  1195 input/proposal_comments.md
   56   700  4718 input/proposal_issue.md
    3    16   102 input/related_index.md
    0     1     2 input/related_issues.json
  266  4515 27719 total
0 issue(s) name PC-91506
````

### TOOL RESULT  2026-12-30T12:06:48

````
[setup line removed]

## Main target
Theorem (answer YES). There is a universal delta > 0 such that for every extended half-plane forest-fire process with recoveries (Graf, Definition 4), almost surely |C_{t-}(v)| < infinity for every forest site v and every 0 < t <= log 2 + delta.
One can take delta = -log(1 - d), where d is the constant of Theorem 5.3 in arXiv:2210.05642. Translation invariance and uniqueness in law are not needed.

## What counts as settled
A complete written proof for all sites and all times at once, for every admissible process, with delta chosen before the process. Each cited theorem must be used exactly as stated. Expert review is the check (the entry says verification: expert).

## Routes
Route A (preferred): burn one rooted semicircuit that exists already at t_c, then compare with a static sprinkled configuration.
1. Domination up to t_c: occupied sites lie in the pure-growth set, and no infinite cluster exists up to t_c. Known (Graf, text after Definition 4).
2. Fires up to t_c lie in the marks of the pure-growth process. P(a mark from a given boundary site reaches distance n) <= c n^(-13/12+eps). Known (2407.13652, Lemma 3.1).
3. At each scale n, with probability >= c > 0, two boundary sites x, y carry critical arms in cones, joined by an occupied semicircuit, inside a domain D that no mark enters up to t_c. Routine: second moment as in Lemmas 3.3 and 3.4 of 2407.13652. Marks that enter D depend on clocks outside D, so they are independent of the configuration in D.
4. In (t_c, t_c+s] a boundary neighbour of x rings with constant probability. The first fire that touches the path Gamma burns its whole cluster, whether that fire comes from the boundary or from the infinite-component rule. Routine.
5. After that time tau, and up to t_c+delta, the configuration is at most (omega~ or sigma). Here omega~ is closed on the D-cluster of Gamma and its boundary in D and open everywhere else, and sigma marks the sites that ring in (t_c, t_c+delta]. Routine, pathwise, simultaneous in t.
6. KEY STEP. Given the arms, P(omega~ or sigma crosses Gamma) stays below 1 uniformly in n. A crossing path with fewest enhanced sites uses an enhanced site u on Gamma. If u is at distance m from x, the six-arm event with passage sites holds in a ball of radius c m around u. Its probability is at most C (1+log m) pi_6(m) (known: 2210.05642, Theorem 5.3, with Lemma 16(i) of 1312.7004). This event is local, so quasi-multiplicativity of the cone arm gives the same bound conditionally on the arm, up to a constant. The sum over u at distance about m is m^(-lambda), which is summable over dyadic m. Distances below m0 are handled by asking sigma = 0 there, at constant cost (FKG in sigma). Not in the literature as far as I found, but every ingredient is known.
7. Independent trials over well separated scales, plus a t_c-vacant semicircuit in A(k,K) that stays vacant until t_c+s, give P(cluster of v is ever infinite up to t_c+delta) <= eps for every eps. Routine (the scheme of the proof of Theorem 1.4 in 2407.13652).

Route B: no cones. Rework the blob sum of 1312.7004 in the half-plane, with fires near the line counted as extra passage regions. Heuristic count n * sum_r r^(-13/12) (r/n)^2, about n^(-1/12). Open: the mixed blob induction with fire regions.

Route C: multi-scale strips. Block a strip of height h and length h^(9/8+) by independent small-scale fires. Open: joining barriers that burn at different times, and fires from much larger scales between t_c and the burning time.

## Probe
- `probe_cone.cpp`, output `runs/probe.log`. It tests step 6 in the worst case: everything outside the burnt cone cluster and its boundary is open. 2000 accepted arms per point.
- Sprinkle 0.05, m0 = 4: no crossing in 2000 arms at each n = 16, 32, 64, 128, 256.
- Sprinkle 0.05, m0 = 0: 0.0025, 0.0030, 0.0030, 0.0030 (each +- 0.0012) at n = 32, 64, 128, 256. This is flat in n, as step 6 predicts.
- Sprinkle
[... 2144 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T12:06:49

````
command:
cd /WORK; head -c 16000 notes_statement.md
````

### TOOL RESULT  2026-12-30T12:06:49

````
# Brief for the attempt on PC-91506

## Exact statement
Upper half of the unit triangular lattice, one row on the real axis. Forest sites lie strictly above it, start vacant, and have independent rate-one Poisson growth clocks. A ring makes the site occupied. Real-axis sites stay empty and carry independent rate-one ignition clocks. When one rings, every occupied component containing an occupied neighbour of it is erased (configuration just before the ring). Erased sites can regrow.
Extended process (Graf, 1406.1992, Definition 4): cadlag site paths, joint law with the clocks invariant under horizontal integer shifts, every infinite component of the left limits at t is erased at t. Occupation only at growth rings. Erasure only by a boundary ignition or the infinite-component rule. C_{t-}(v) is the component of v in the left limits.
Question: is there a deterministic delta > 0 such that for EVERY such process, a.s. |C_{t-}(v)| < infinity for every forest site v and every 0 < t <= log 2 + delta?
Success: a full proof of YES (uniform delta, all v, all t at once), or a disproof for every delta. Full text: `input/problem.json`, field `statement`.

## The bar
- 2407.13652 Theorem 1.4 (cache lines 99-101): no infinite cluster, all times, WITHOUT recoveries.
- 2407.13652 Theorem 1.3 (lines 83-95): WITH recoveries, hexagon H_N only, up to a universal time > t_c.
- Half-plane with recoveries: conjecture only (line 103, lines 113 and 626). Quote line 103 as the open statement.
Read papers with: python3 -I /TOOLS/read_paper.py ID --lines A-B

## Setup for the proof
t_c = log 2. omega = set of sites that rang by t_c (critical, p = 1/2). sigma = sites that ring in (t_c, t_c+delta], density 1-e^(-delta) <= d, independent of omega. d is the constant of 2210.05642 Theorem 5.3.
Paper convention: C^(alpha)(v) is the cone with apex v and opening 2 alpha. One-arm exponent pi/(6 alpha), below 1 iff alpha > pi/6 (2.11).

1. Fix v in B_k and eps. Choose K with a t_c-vacant semicircuit in A+(k,K) with probability >= 1-eps/3, then s in (0, delta] so that no site of A+(k,K) rings in (t_c, t_c+s] with probability >= 1-eps/3. Up to t_c+s the cluster of v is finite on this event.
2. Scale n > K. Pick pi/6 < alpha < alpha' < pi/2. x is a lowest-row site on the left of A+(n,2n), y one on the right. D = cone(x,alpha') and cone(y,alpha') cut at scale n, together with the part of the semi-annulus above height eta n. Gamma = occupied path at t_c from x to y: arms inside the alpha-cones, then a semicircuit in the bulk part, at distance >= c n from the edge of D away from the cones.
3. No mark enters D by t_c. Lemma 3.1 of 2407.13652: a mark from one boundary site reaches distance r with probability <= c r^(-13/12+e). Near x (distance <= d0): ask that the nearby ignition clocks are silent up to t_c, constant cost. Beyond d0: sum k^(-13/12+e) is small. Bulk: n (eta n)^(-13/12+e) tends to 0. Entering marks depend only on clocks outside D and on ignition clocks, so they are independent of omega in D.
   To make scales independent, use only ignition sites and paths inside A+(n/4,8n). Marks from elsewhere reach scale n with probability at most n^(-1/12+e), summable over dyadic n.
4. Existence with probability >= c: second moment over pairs (x,y), Lemma 3.3(ii), Lemma 2.1 and Lemma 3.4 of 2407.13652. The second moment only needs the arm events. The first moment needs: arms, junction, no marks, no crossing (step 7), all at constant conditional cost.
5. Burning. On this event Gamma is fully occupied in the true process at t_c. If a real-axis neighbour of x rings in (t_c, t_c+s] (probability 1-e^(-2s), fixed s), then at some tau <= t_c+s the first fire touching Gamma erases the whole component containing Gamma. This also covers erasure by the infinite-component rule and fires from far away.
6. Domination for t in (tau, t_c+delta]. chi = omega-cluster of Gamma in D. omega~ = 0 on chi and its outer boundary in D, 1 everywhere else. Then the occupied set at t- is contai
[... 3318 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T12:06:49

````
command:
cd /WORK; head -c 12000 notes_literature.md
````

### TOOL RESULT  2026-12-30T12:06:49

````
[setup line removed]
Closest earlier result: arXiv:2407.13652 (van den Berg, Nolin), Theorem 1.4: no infinite cluster at any time in the half-plane, but only WITHOUT recoveries. With recoveries it is stated there as a belief (end of Section 1.2, start of Section 5).

- Papers: read the relevant sections of 2407.13652, 1406.1992, 2210.05642, 1312.7004, 2409.16273, and one paragraph of 2611.20051. No proof of the target.
- Citing papers: 2407.13652 has 0 citers in the tool, OpenAlex and Semantic Scholar (new papers may be missing there). 1406.1992: 4 citers. 2210.05642: 5 in OpenAlex. 1312.7004: the tool FAILED, OpenAlex gave 31. Graf's EJP paper: 8. No title is a follow-up on the target. Not every citer was opened.
- Public issues: 0 name PC-91506, 0 name any of the four papers. The proposal thread (#14685) has only two intake messages, no proof or sketch.
- Theses: tool run with four wordings, plus two web searches. Graf's thesis (LMU 2014, edoc 17780) lists the question as open. The 2026 Lund thesis (Bhattacharya, abstract only) is about a forest fire model with delays, not this one.
- GitHub: the names and paths in code_search.md were looked over and are unrelated by title. No file was opened. One web search with "github" found only the proposal issue.
- Zenodo and personal pages: three Zenodo queries. Two strict ones gave 0 records, one loose one gave 20 unrelated records. Web searches with github.io, Zenodo and 2026 found nothing. Nolin's CityU pages gave no usable list by curl (a search summary of the profile showed no such paper). An arXiv API listing by author came back empty. The arXiv listing of "forest fire" in math.PR (20 newest) has no follow-up.

## Main target
Abstract statement: take critical site percolation in a half-plane, where clusters attached to the boundary line are erased at random times and sites refill independently. There is a universal delta > 0 such that no infinite cluster appears up to t_c + delta, for every process with these rules.

Status: open in every source found.
- 2407.13652, line 103: "we believe that the process with recoveries displays an analogous property [...] We plan to handle them in a future work." Line 626: proving it "seems to require some non-trivial adaptation of the results from [ 11 ] and [ 2 ]", "so we decided not to include it in the present paper".
- 1406.1992, line 238, and Graf's thesis, Section 2.2 (second open problem): not known whether infinite clusters ever occur with positive probability.

What is already public, by plan step:
- Steps 1 to 5 and 7 follow the proof of Theorem 1.4 (2407.13652, lines 630-681). Display (5.4) already gives an unmarked occupied semicircuit in each dyadic semi-annulus with probability >= c. Display (5.5) burns one soon after t_c. Do not claim these as new.
- Recoveries in the bulk: 2210.05642, Theorem 5.3 (lines 702-708, six arms with passage sites) and Theorem 5.7 (lines 923-939). Theorem 5.7 burns the cluster of a full circuit in a full annulus and has no boundary. Theorem 1.3 of 2407.13652 (lines 613-622) applies it to a finite hexagon.
- Closest analogue of a boundary version: 2409.16273 (Gao, Nolin, Qian), Section 4.3, Proposition 4.15 (lines 1556-1600). It treats modified boundary four-arm events by the same induction, for the random walk loop soup. It has no fires, no recoveries and no rooted arm, so it does not give step 6. Cite it.

What would be new:
- Step 6: the crossing bound for a burnt semicircuit that is rooted at the boundary through cone arms, conditionally on those arms, uniformly in n. Not found in any source.
- The theorem itself, for all extended processes at once.

Searches (web): the process with recoveries in the half-plane and its infinite clusters (several wordings, two extended), "with recoveries" with github.io, Zenodo and 2026, thesis wordings, "github" with the statement, six-arm events with passage sites and boundary arms, destroying a boundary cluster and then sprinkling, talks and future work by the authors, Nolin's homepage.
[... 844 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T12:06:52

````
command:
cd /WORK; python3 -I -c "
import json;d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',v)"; cat input/proposal_comments.md out/log.md out/sources.md; P="python3 -I /TOOLS/read_paper.py"; $P 2407.13652 --lines 83-205
````

### TOOL RESULT  2026-12-30T12:06:52

````
id : PC-091506
no : 91506
title : Can boundary fires suppress infinite clusters beyond the pure-growth critical time?
summary : Consider the upper half of the unit triangular lattice with one row on the real axis. Forest sites lie strictly above that row. They start vacant and have independent rate-one Poisson growth clocks. A ring makes the site
statement : Consider the upper half of the unit triangular lattice with one row on the real axis. Forest sites lie strictly above that row. They start vacant and have independent rate-one Poisson growth clocks. A ring makes the site occupied. Sites on the real axis remain empty and carry independent rate-one Poisson ignition clocks, independent of growth. When one rings, erase every occupied component containing at least one occupied neighbor of that ignition site, using the configuration just before the ring. Erased sites can grow again.

Consider any extended triangular-lattice forest-fire process in the sense of [2, Definition 4]. Its site paths are càdlàg, the joint law with the clocks is invariant under horizontal integer translations, and every infinite component in the sitewise left limits at time $t$ is erased at $t$. A site can become occupied only at its growth rings and can be erased only by a boundary ignition or the infinite-component rule. Write $C_{t-}(v)$ for the occupied component of $v$ in those left limits, empty when vacant.

Does there exist a deterministic $\delta>0$ such that for every such process, almost surely
$$
|C_{t-}(v)|<\infty\quad\text{for every forest site }v
\text{ and every }0<t\le\log 2+\delta?
$$
The event refers to the configuration immediately before erasure, so it asks whether the additional rule is ever needed in this interval.
best_known : Graf [2, discussion after Definition 4] describes the existence of extended processes with regrowth. Without regrowth, van den Berg and Nolin [1, 2024 preprint, 2026 journal article] prove almost sure exclusion of infinite clusters for all times. With regrowth they conjecture exclusion for a time interval extending past the critical time of the independent growth process. They also give finite-domain estimates on how far fires propagate.
field : statistical
sub : other
also : []
tags : []
status : open
type : conjecture
tier : research_frontier
evidence : E2
checked : 2026-12-30
verification : expert
sources : [{'url': 'https://arxiv.org/abs/2407.13652', 'title': 'Two-dimensional forest fires with boundary ignitions', 'role': 'background'}, {'url': 'https://link.springer.com/article/10.1007/s00440-025-01407-3', 'title': 'Two-dimensional forest fires with boundary ignitions (journal version)', 'role': 'background'}, {'url': 'https://arxiv.org/abs/1406.1992', 'title': 'Critical heights of destruction for a forest-fire model on the half-plane', 'role': 'background'}, {'url': 'https://link.springer.com/article/10.1007/s00440-026-01500-1', 'title': 'Correction: Two-dimensional forest fires with boundary ignitions', 'role': 'background'}]
proposers : [{'name': 'Xiaotian Li', 'affiliation': 'Peking University'}]
community_issue : 14685
url : https://github.com/OpenRSI-Foundation/physics-commons/issues/14685
# Comments on proposal #14685 (2)

## Schuture, 2026-12-30T04:33:00Z

Thank you for proposing this problem to Physics Commons.

What happens next:
1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection.
2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you.
3. We post the outcome and any questions in this thread. Please answer questions here.

This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread.

If this work came from an autonomous AI run, a redacted trajectory is recommended. It is required only for g
[... 19836 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T12:06:53

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 2407.13652 --lines 205-470
````

### TOOL RESULT  2026-12-30T12:06:53

````
205: $p_{\lambda}(n)=\frac{1}{2}+\frac{\lambda}{n^{2}\pi_{4}(n)},\quad\lambda\in(-\infty,\infty),$
  206: 
  207: where $\pi_{4}(.)$ denotes the four-arm probability at criticality (see ( iii ) above), and they satisfy: for each fixed $\lambda\neq 0$, $L(p_{\lambda}(n))\asymp n$ as $n\to\infty$. In particular, using that $\pi_{4}(n)=n^{-\frac{5}{4}+o(1)}$, we get that for each $\lambda\neq 0$, $p_{\lambda}(n)=\frac{1}{2}+\lambda n^{-\frac{3}{4}+o(1)}$. We will often use these scales implicitly: for example, if we consider the parameter $p_{c}+n^{-\beta}$, then $L(p_{c}+n^{-\beta})\ll n$ or $\gg n$, depending on whether $\beta>\frac{3}{4}$ or $\beta<\frac{3}{4}$.
  208: 
  209: ### 2.3 Percolation in cones
  210: 
  211: Let $\mathbb{H}:=\mathbb{R}\times[0,\infty)$ be the closed upper half-plane. We write $V_{\mathbb{H}}:=V\cap\mathbb{H}$, and we let $E_{\mathbb{H}}$ be the corresponding set of edges. For $\alpha\in(0,\frac{\pi}{2}]$ and $v\in\partial^{\textrm{in}}V_{\mathbb{H}}$ (i.e. with $y$-coordinate equal to $0$), we denote by $\mathcal{C}^{(\alpha)}(v)$ the intersection of $V_{\mathbb{H}}$ with the closed cone with apex $v$ and opening angle $2\alpha$ (see Figure 3.1 below). Note that $\mathcal{C}^{(\alpha)}(v)$ contains $v$ by definition, and this yields a connected subgraph of $(V_{\mathbb{H}},E_{\mathbb{H}})$ for $\alpha\geq\frac{\pi}{6}$.
  212: 
  213: For $n\geq 0$, we consider the truncated cone $\mathcal{C}_{n}^{(\alpha)}(v):=\mathcal{C}^{(\alpha)}(v)\cap B_{n}(v)$. We denote by $\mathcal{A}_{1}(\mathcal{C}_{n}^{(\alpha)}(v))$ the event that there exists an occupied path connecting $v$ to $\partial^{\textrm{in}}B_{n}(v)$ within the cone. In particular for $\alpha=\frac{\pi}{2}$, we get the usual one-arm event in the upper half-plane (and we need $\alpha\geq\frac{\pi}{6}$ to ensure $\mathcal{A}_{1}(\mathcal{C}_{n}^{(\alpha)}(v))\neq\emptyset$). We write
  214: 
  215: $\pi_{1}^{(\alpha)}(n):=\mathbb{P}_{\frac{1}{2}}\big(\mathcal{A}_{1}(\mathcal{C}_{n}^{(\alpha)}(0))\big)\quad(n\geq 0).$
  216: 
  217: We also consider the sections $\mathcal{C}_{n_{1},n_{2}}^{(\alpha)}(v):=\mathcal{C}^{(\alpha)}(v)\cap A_{n_{1},n_{2}}(v)$, for $0\leq n_{1}<n_{2}$, and the event $\mathcal{A}_{1}(\mathcal{C}_{n_{1},n_{2}}^{(\alpha)}(v))$ that there exists an occupied path “crossing” such a section. Formally, such a path is required to remain in $\mathcal{C}_{n_{1},n_{2}}^{(\alpha)}(v)$, and to connect two vertices $v_{1}$ and $v_{2}$, each having a neighbor outside the section, lying at a distance from $v$ which is, respectively, $\leq n_{1}$ and $\geq n_{2}$. We denote by
  218: 
  219: $\pi_{1}^{(\alpha)}(n_{1},n_{2}):=\mathbb{P}_{\frac{1}{2}}\big(\mathcal{A}_{1}(\mathcal{C}_{n_{1},n_{2}}^{(\alpha)}(0))\big)\quad(0\leq n_{1}<n_{2})$
  220: 
  221: the one-arm probabilities at criticality in the cone $\mathcal{C}^{(\alpha)}(0)$. Finally, as usual, we use the lighter notations $\mathcal{C}^{(\alpha)}=\mathcal{C}^{(\alpha)}(0)$, $\mathcal{C}_{n}^{(\alpha)}=\mathcal{C}_{n}^{(\alpha)}(0)$ and $\mathcal{C}_{n_{1},n_{2}}^{(\alpha)}=\mathcal{C}_{n_{1},n_{2}}^{(\alpha)}(0)$.
  222: 
  223: We will need the following results, which are more specific to cones. As we explain, they can all be easily obtained from standard results and reasonings.
  224: 
  225: (iv)
  226: 
  227: Near-critical stability for one-arm events in a cone. For all $\alpha\in(0,\frac{\pi}{2}]$, $K\geq 1$, there exist $C_{1},C_{2}>0$ (depending only on $\alpha$ and $K$) such that: for all $p\in(0,1)$, $0\leq n_{1}<n_{2}\leq KL(p)$,
  228: 
  229: $c_{1}\pi_{1}^{(\alpha)}(n_{1},n_{2})\leq\mathbb{P}_{p}\big(\mathcal{A}_{1}(\mathcal{C}_{n_{1},n_{2}}^{(\alpha)})\big)\leq c_{2}\pi_{1}^{(\alpha)}(n_{1},n_{2}).$
  230: 
  231: (2.8)
  232: 
  233: This result can be obtained through similar reasonings as Theorem 27 in [ 15 ] (which regards arm events in the full plane).
  234: 
  235: (v)
  236: 
  237: Estimates on $\pi_{1}^{(\alpha)}$. For all $\alpha\in(0,\frac{\pi}{2}]$, t
[... 18502 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T12:06:54

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 2407.13652 --lines 595-690;  $P 1406.1992 --lines 150-240
````

### TOOL RESULT  2026-12-30T12:06:54

````
595: 
  596: $N\geq N_{5}$ $\overline{t}$ $\mathcal{O}^{*}(0)$ $\text{for all $ $,}\quad\mathbb{P}\big(\text{at time $ $, $ $ occurs}\big)\geq 1-\pi_{1}(N^{\frac{8}{9}-3\delta})\geq 1-\frac{\bar{\varepsilon}}{5},$
  597: 
  598: (4.7)
  599: 
  600: where we denote by $\mathcal{O}^{*}(0)$ the existence, in the pure birth process, of a vacant circuit which surrounds $0$, and furthermore separates $0$ from $\partial^{\textrm{out}}H_{N/2}$.
  601: 
  602: We can thus conclude, by combining ( 4.3 ), ( 4.4 ), ( 4.5 ), ( 4.6 ) and ( 4.7 ), that
  603: 
  604: $N\geq N_{0}:=\max_{1\leq i\leq 5}N_{i}$ $0$ $\text{for all $ $,}\quad\mathbb{P}_{N}(\text{$ $ does not get ignited})\geq 1-\bar{\varepsilon},$
  605: 
  606: as desired. This establishes ( 1.1 ).
  607: 
  608: In order to obtain ( 1.2 ), i.e. explicit lower and upper bounds on the probability that $0$ gets ignited, it suffices to be slightly more careful in the successive steps of the above proof. Instead of considering cone sites to distance $\eta N$, for some fixed $\eta>0$, we can consider $(\frac{\pi}{2}/(1+\delta),N^{\frac{12}{13}+\delta})$-cone sites. Then with high probability, there are at least $N^{\frac{9}{13}-\delta}$ of them (along $\partial^{\textrm{out}}_{[B]}H_{N}$). By considering the corresponding time $\overline{t}:=t_{c}+N^{-\frac{9}{13}+2\delta}$, at which $L(\overline{t})\ll N^{\frac{12}{13}+\delta}$ (using ( 2.7 )), this provides the lower bound $(1-\bar{\varepsilon})\pi_{1}(L(\overline{t}))$, which is $\geq N^{-\frac{5}{52}-\delta}$ for all $N$ large enough (from the one-arm exponent $\alpha_{1}$ mentioned below ( 2.6 )).
  609: 
  610: Finally, we discuss briefly the case $\zeta=\infty$ of an infinite rate of ignition, i.e. clusters burning immediately when they touch the boundary. In this case, we need to change a little bit the definition of cone sites (note that they could not even exist otherwise): at time $t_{c}$, we replace the event $\mathcal{A}_{1}(\mathcal{C}_{n}^{(\alpha)}(v))$ by the event $\{v$ is vacant, and there exists an occupied path from one of the two neighbors of $v$ above it to distance $n\}$ (and remaining within $\mathcal{C}^{(\alpha)}(v)$). Then it is easy to see that Lemmas 3.3 and 3.4 hold with this modified notion of cone sites, as well as Lemma 4.1 . This completes the proof.
  611: ∎
  612: 
  613: ### 4.3 Role of recoveries: proof of Theorem 1.3
  614: 
  615: We now explain how tools developed in [ 2 ] can be used to obtain the analog of Theorem 1.1 for the process with recoveries, i.e. Theorem 1.3 . In that recent work, which was strongly inspired by the earlier paper [ 11 ] by Kiss, Manolescu and Sidoravicius, and generalizes substantially the results in that paper, we study the geometric impact of recoveries in forest fires. For our purpose, one specific result derived in [ 2 ] turns out to be sufficient.
  616: 
  617: ###### Proof of Theorem 1.3 .
  618: 
  619: Most of the proof of Theorem 1.1 can be repeated, and we only mention the extra input that is needed (using the same notations as in that proof). We know from ( 4.4 ) that at the time $\underline{t}>t_{c}$, which satisfies $L(\underline{t})\ll N^{\frac{4}{3}\beta^{\prime}}$ as $N\to\infty$, there exists an occupied circuit in $H_{N-N^{1-\delta}}\setminus H_{N-N^{4\beta^{\prime}/3}}$ with high probability (w.h.p.). It is easy to see that, in addition, there is a $\underline{t}$-occupied circuit in $A_{N/4,N/2}$, that we denote by $\mathcal{O}^{\prime}$, as well as a $\underline{t}$-occupied path from the former circuit $\mathcal{O}$ to $\partial^{\textrm{in}}B_{N/4}$. So in particular, these two mentioned circuits $\mathcal{O}$ and $\mathcal{O}^{\prime}$ are connected, so that the ignition which triggers the burning of $\mathcal{O}$ (see the sentence below ( 4.6 )) will also cause $\mathcal{O}^{\prime}$ to burn, “isolating” $0$ in an island contained in $B_{N/2}$.
  620: 
  621: Now, for the process with recoveries, we can apply Theorem 5.7 of [ 2 ] to the bur
[... 13402 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T12:06:54

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 2210.05642 --lines 560-945
````

### TOOL RESULT  2026-12-30T12:06:54

````
<persisted-output>
Output too large (34.2KB). Full output saved to: [agent-state path redacted]

Preview (first 2KB):
  560: Next, we introduce the forest fire process which is the main focus of the present paper. It is defined in a similar way as volume-frozen percolation. But when a cluster reaches volume $N$, its vertices instantaneously become vacant. Such vertices are then allowed to “recover”, i.e. become occupied again, at later times (still, at rate $1$). We use the notation $\mathbb{P}_{N}^{(G)}$ (or simply $\mathbb{P}_{N}$) for the probability measure governing this process.
  561: 
  562: #### Comments
  563: 
  564: Observe that each of the two processes introduced above can be represented as a finite-range interacting particle system. Indeed, every vertex $v$ interacts only with the vertices in $B_{N}(v)$. These processes can thus be constructed thanks to the general theory of interacting particle systems (we refer the reader to [ 28 ] for a classical reference). In the remainder of the paper, all the processes studied are considered to be coupled by using the same family of Poisson processes $(\varsigma_{v}(t))_{t\in[0,\infty)}$, $v\in V_{\mathbb{T}}$, of births (each with intensity $1$). We denote by $(\tau_{v}^{i})_{i\geq 1}$, $v\in V_{\mathbb{T}}$, the corresponding times (in increasing order).
  565: 
  566: ### 4.2 Successive burnings
  567: 
  568: We now introduce a transformation $\psi_{N}$ which will be useful to describe the $N$-parameter forest-fire process (and volume-frozen percolation with the same parameter $N$). For this purpose, we let
  569: 
  570: $c_{\mathbb{T}}:=\frac{2}{\sqrt{3}}$
  571: 
  572: be such that $|B_{n}|\sim c_{\mathbb{T}}\,n^{2}$ as $n\to\infty$. Roughly speaking, this map is used to predict (approximately) when the first burning occurs in a finite domain, in terms of its diameter. It was already considered, up to some minor changes, in our earlier work [ 8 ] (together with Kiss).
  573: 
...
</persisted-output>
````

### TOOL CALL Bash  2026-12-30T12:06:57

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 2210.05642 --lines 640-790
````

### TOOL RESULT  2026-12-30T12:06:57

````
640: In this section, we revisit the reasonings in [ 23 ] . First, we establish in Section 5.1 a stability result, Theorem 5.3 , for some peculiar six-arm events. These events incorporate the potential presence of “passage sites”, which roughly correspond to recovered vertices in the forest fire process, i.e. occupied vertices which have burnt, and become again occupied not so long after. Such events play a central role (directly and indirectly) in the remainder of the paper. We then explain in Section 5.2 that a key crossing estimate from [ 23 ] can be deduced easily from Theorem 5.3 , which has several classical and important consequences. Finally, in Section 5.3 , we present generalizations of the earlier results which will be useful later to study forest fires.
  641: 
  642: ### 5.1 Stability for six-arm events with passage sites
  643: 
  644: We now prove a stability result for a modified $6$-arm event, denoted by $\widehat{\mathcal{A}}_{6}$ below. Our motivation to introduce such a somewhat exotic event is twofold. First, it makes the summation argument in [ 23 ] more transparent in our opinion, which allows us later to consider adaptations which are more suitable to our setting when successive circuits surrounding the origin burn. Moreover, and maybe more importantly, we believe that this strategy of proof can be adapted to the case of forest fires processes with Poisson ignition, i.e. the original Drossel-Schwabl model, which will be the focus of a separate work.
  645: 
  646: For an annulus $A=A_{n_{1},n_{2}}(z)$ with $0\leq n_{1}<n_{2}$ and $z\in\mathbb{C}$, recall that $\mathcal{A}_{6}(A)$ denotes the $6$-arm event in $A$ where the arms have alternating types, i.e. prescribed by $(ovovov)$. From now on, we rather consider the $6$-arm event $\mathcal{A}_{\sigma}(A)$ corresponding to $\sigma=(ovvovv)$, which has, at $p=p_{c}$, a probability (uniformly) of order $\pi_{6}(n_{1},n_{2})$, by color switching. In addition, as in [ 23 ] , we introduce a modification of $\mathcal{A}_{\sigma}(A)$, denoted by $\overline{\mathcal{A}}_{6}(A)$, where one of the two occupied arms has possibly one defect with size at most $2$, i.e. this arm is allowed to contain either one single vacant vertex, or two successive vacant vertices. We will use that
  647: 
  648: $\mathbb{P}_{p_{c}}\big(\overline{\mathcal{A}}_{6}(A)\big)\leq C\bigg(1+\log\bigg(\frac{n_{2}}{n_{1}\vee 1}\bigg)\bigg)\pi_{6}(n_{1},n_{2})$
  649: 
  650: (5.1)
  651: 
  652: for some universal constant $C$ (this is an almost immediate consequence of ( 2.4 ) and ( 2.5 ), see Proposition 18 in [ 31 ] ).
  653: 
  654: Figure 5.1: This figure shows a rough depiction of the $6$-arm event $\widehat{\mathcal{A}}_{6}(A)$ introduced in this section, for the annulus $A=A_{n_{1},n_{2}}(v)$. Heuristically, we think of the vertices of $\mathcal{P}$, marked with grey disks, as “passage sites”, in the spirit of [ 23 ] . The paths in solid and dotted line are respectively occupied and vacant, the black squares indicating defects (with size at most $2$) along the occupied arms. The annulus shaded in grey is $A_{m_{1},m_{2}}(w)\subseteq A$: it satisfies $B_{m_{1}}(w)\cap\mathcal{P}\neq\emptyset$ and $A_{m_{1},m_{2}}(w)\cap\mathcal{P}=\emptyset$. In this annulus, the $6$-arm event with a defect $\overline{\mathcal{A}}_{6}(A_{m_{1},m_{2}}(w))$ should occur.
  655: 
  656: We now introduce a further modification of the $6$-arm event, inspired by Lemma 16(i) in [ 23 ] (which is a deterministic result). We illustrate it on Figure 5.1 .
  657: 
  658: ###### Definition 5.1 .
  659: 
  660: Let $0\leq n_{1}<n_{2}$, $v\in V$, and $A:=A_{n_{1},n_{2}}(v)$. The modified $6$-arm event $\widehat{\mathcal{A}}_{6}(A)$ is the set of all pairs $(\omega,\sigma)\in\{0,1\}^{B_{n_{2}}(v)}\times\{0,1\}^{B_{n_{2}}(v)}$ such that there exists a (possibly empty) set of vertices $\mathcal{P}\subseteq A$ for which the two properties below hold.
  661: 
  662: (i)
  663: 
  664: For all $w\in\mathcal{P}$ , $\sigma_
[... 9608 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T12:06:57

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 2210.05642 --lines 790-945
````

### TOOL RESULT  2026-12-30T12:06:57

````
790: Strictly speaking, the hypothesis that the two configurations $\omega$ and $\sigma$ are independent is not fully needed, and it can be weakened, rather, to the requirement that the pairs $(\omega_{v},\sigma_{v})$, $v\in V$, are independent (thus potentially allowing for a complicated dependence between $\omega_{v}$ and $\sigma_{v}$, for each $v\in V$). Indeed, the equality in ( 5.5 ) comes from the independence of four events, which still holds true under the weaker assumption. Hence, the induction step remains valid in this case, and thus the whole proof of Theorem 5.3 . This observation turns out be important later, when we apply such results to the $N$-parameter forest fire process, as we explain in Section 6.2 .
  791: 
  792: ### 5.2 Applications of Theorem 5.3
  793: 
  794: In Section 5.2.1 , we first derive a crossing estimate (after burning and recovery), Theorem 5.5 , from the stability result for six arms, before discussing classical consequences of this estimate in Section 5.2.2 .
  795: 
  796: #### 5.2.1 Crossing estimate
  797: 
  798: In this section, we show how Theorem 5.3 , together with the above-mentioned part (i) of Lemma 16 in [ 23 ] , quickly gives a version of Theorem 4 in [ 23 ] , which is slightly weaker, but sufficient for the purposes in that paper. Roughly speaking, this result provides a useful upper bound for the existence of a crossing in a rectangle after both a “macroscopic” fire and then partial recovery took place.
  799: 
  800: To this end, let us recall notations from [ 23 ] . First, we let
  801: 
  802: $R_{n}:=[-2n,2n]\times[0,n]\quad\text{and}\quad S_{n}:=[-3n,3n]\times[0,n],$
  803: 
  804: and we denote by $\partial^{\textrm{in}}_{L}S_{n}$ and $\partial^{\textrm{in}}_{R}S_{n}$ the left and right sides of $\partial^{\textrm{in}}S_{n}$, respectively. Also, exactly as in [ 23 ] , we introduce the set of vertices
  805: 
  806: $\chi:=\big\{v\in S_{n}\>:\>v\mathrel{{\mathop{\longleftrightarrow}\limits}}\partial^{\textrm{in}}_{L}S_{n}\text{ and }v\mathrel{{\mathop{\longleftrightarrow}\limits}}\partial^{\textrm{in}}_{R}S_{n}\text{ in }S_{n}\big\}$
  807: 
  808: (5.8)
  809: 
  810: (here, we write $\mathrel{{\mathop{\longleftrightarrow}\limits}}$ to stress that occupied connections are considered in the configuration $\omega$). Finally, we define the configurations $\tilde{\omega}$ and $\tilde{\omega}^{\sigma}$, obtained from $\omega$ as follows. For each $v\in S_{n}$,
  811: 
  812: $\tilde{\omega}_{v}:=\begin{cases}0&\text{ if }v\in\overline{\chi}:=\chi\cup\partial^{\textrm{out}}\chi,\\[2.84526pt]
  813: 1&\text{ otherwise,}\end{cases}$
  814: 
  815: and
  816: 
  817: $\tilde{\omega}^{\sigma}_{v}:=\begin{cases}\tilde{\omega}_{v}\vee\sigma_{v}&\text{ if }v\in R_{n},\\[2.84526pt]
  818: \tilde{\omega}_{v}&\text{ otherwise}\end{cases}$
  819: 
  820: (in other words, only the vertices in the middle rectangle $R_{n}$ are affected by $\sigma$). A vertex $v\in S_{n}$ is said to be enhanced if $\tilde{\omega}_{v}=0$ and $\tilde{\omega}^{\sigma}_{v}=1$ (in particular, $v$ belongs necessarily to $R_{n}$).
  821: 
  822: Figure 5.2: The larger rectangle is $S_{n}$, and its sub-rectangles $R_{n}$ and $S^{\prime}_{n}$ are shaded in grey and black, respectively. We use the left and right sides of $S_{n}$, denoted by $\partial^{\textrm{in}}_{L}S_{n}$ and $\partial^{\textrm{in}}_{R}S_{n}$.
  823: 
  824: Now, differently from [ 23 ] , we also define the sub-rectangle
  825: 
  826: $S^{\prime}_{n}:=[-3n,3n]\times\bigg[\frac{n}{4},\frac{3n}{4}\bigg]$
  827: 
  828: of $S_{n}$ (Figure 5.2 shows the various rectangles involved). We establish the following result, analogous to Theorem 4 in [ 23 ] .
  829: 
  830: ###### Theorem 5.5 .
  831: 
  832: Let $\mathfrak{d}>0$ be as in the statement of Theorem 5.3 . There exist $\beta>0$ and $c>0$ such that: for all $n\geq 1$,
  833: 
  834: $\mathbb{P}_{p_{c},\mathfrak{d}}\big(\{\omega\in\mathcal{C}_{H}(S^{\prime}_{n})\}\cap\{\tilde{\omega}^{\sigma}\in\
[... 11739 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T12:06:58

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 1312.7004 --lines 1000-1130
````

### TOOL RESULT  2026-12-30T12:06:58

````
1000: 
 1001: Theorem 4 follows easily from the two propositions.
 1002: 
 1003: {proof}
 1004: [Proof of Theorem 4 from Propositions 14 and 15 ]
 1005: Let $c,\lambda$ and $K$ be the constants provided by
 1006: Propositions 14 and 15 .
 1007: Choose $\delta>0$ small enough to have $cK\delta\sum_{d\geq 1}d^{-(1+\lambda)}\leq 1/2$.
 1008: It is essential here that $\lambda>0$, so that the sum above converges.
 1009: Then, by Propositions 14 and 15 , for $n\in\mathbb{N}$,
 1010: 
 1011: $\displaystyle\mathbb{P}_{p_{c},\delta}\bigl(\omega\in\mathcal{C}_{h}(S_{n})\mbox{ and }\widetilde{\omega}^{\sigma}\in\mathcal{C}_{v}(S_{n})\bigr)$
 1012: 
 1013: $\displaystyle\qquad=\sum_{k\geq 0}\sum_{d_{k}\geq\cdots\geq d_{1}\geq 1}\mathop{\sum_{X\subseteq R_{n}}}_{\mathcal{D}(X)=[d_{1},\ldots,d_{k}]}\mathbb{P}_{p_{c},\delta}(\mathscr{X}=X)$
 1014: 
 1015: $\displaystyle\qquad\leq\sum_{k\geq 0}(cK\delta)^{k+1}n^{-\lambda}\sum_{d_{k}\geq\cdots\geq d_{1}\geq 1}\mathcal{Q}\bigl([d_{1},\ldots,d_{k}]\bigr)\prod_{i=1}^{k}d_{i}^{-(1+\lambda)}$
 1016: 
 1017: $\displaystyle\qquad=cK\delta n^{-\lambda}\sum_{k\geq 0}\biggl(cK\delta\sum_{d\geq 1}d^{-(1+\lambda)}\biggr)^{k}$
 1018: 
 1019: $\displaystyle\qquad\leq 2cK\delta n^{-\lambda}.$
 1020: 
 1021: \upqed
 1022: 
 1023: ### 5.3 Proof of Proposition 14
 1024: 
 1025: The following lemma formalizes the fact that passage points have six
 1026: arms around them, possibly with a defect.
 1027: 
 1028: ###### Lemma 16
 1029: 
 1030: Fix $n\in\mathbb{N}$:
 1031: 
 1032: [(ii)]
 1033: 
 1034: (i)
 1035: 
 1036: Let $u\in S_{n}$ and $r\leq R$ such that $\Lambda_{R}(u)\subset S_{n}$ .
 1037: If $\omega$ and $\sigma$ are configurations such that, when
 1038: $\widetilde{\omega}^{\sigma}$
 1039: is defined as in ( 3 ):
 1040: 
 1041: [(a)]
 1042: 
 1043: (a)
 1044: 
 1045: $\Lambda_{r}(u)$ contains at least one
 1046: passage point,
 1047: 
 1048: (b)
 1049: 
 1050: $\Lambda_{R}(u)\setminus\Lambda_{r}(u)$
 1051: contains no
 1052: passage points.
 1053: 
 1054: Then $\omega\in\mathcal{A}_{6}^{*}(u;r,R)$ .
 1055: 
 1056: (ii)
 1057: 
 1058: Let $u\in\mathbb{Z}\times\{0,n\}$ and $r\leq R\leq n/2$ . If $\omega,\sigma$ are configurations with the properties (a) and (b) above,
 1059: then $\omega\in\mathcal{A}_{4}^{hp*}(u;r,R)$ .
 1060: 
 1061: ###### Remark 17
 1062: 
 1063: In point (ii) above, when $u\in\mathbb{Z}\times\{n\}$,
 1064: we write $\mathcal{A}_{4}^{hp*}(u;r,R)$ for the event that there exist four
 1065: arms from
 1066: $\partial\Lambda_{r}(u)$ to $\partial\Lambda_{R}(u)$ in the half plane
 1067: below $\mathbb{R}\times\{n\}$.
 1068: This is a slight abuse of notation that we will ask the reader to accept.
 1069: 
 1070: {proof}
 1071: [Proof of Lemma 16 ]
 1072: We start by giving a full proof of point (i);
 1073: we will then sketch the proof of (ii), marking the differences with
 1074: the previous point.
 1075: 
 1076: Let $u,r,R$ be as in (i).
 1077: For simplicity of notation we will write $A=\Lambda_{r}(u)$, $B=\Lambda_{R}(u)$ and $H=B\setminus A$.
 1078: Then $A\subset B\subset S_{n}$ and $A$ contains passage points, but $H$
 1079: does not.
 1080: 
 1081: Since $A$ contains passage points, $\gamma$ intersects $A$.
 1082: Thus we may find two disjoint sub-paths, $\gamma_{1}$ and $\gamma_{2}$,
 1083: of $\gamma$,
 1084: both contained in $H$, each connecting $\partial A$ to $\partial_{i}B$
 1085: and such that $\gamma$ contains at least one passage point between
 1086: $\gamma_{1}$ and $\gamma_{2}$.
 1087: Let $\overline{\gamma}=\gamma_{1}\cup\gamma_{2}$.
 1088: Then $\overline{\gamma}$ splits $H$ into two disjoint regions, $H^{L}$ and
 1089: $H^{R}$; see Figure 4 .
 1090: 
 1091: Figure 4: Two concentric balls $A\subset B$ with two passage points in
 1092: $A$ but no passage points in $B\setminus A$.
 1093: Note the three arms on either side of $\gamma$.
 1094: The gray square marks the defect on one of the open arms.
 1095: 
 1096: Since $A$ contains passage points, there exists an $\omega$-
[... 2088 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T12:07:01

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 1312.7004 --lines 1130-1206; $P 2210.05642 --grep "2.12" | head; $P 2210.05642 --grep "2.4" | head -5
````

### TOOL RESULT  2026-12-30T12:07:01

````
1130: Indeed, if it does not, consider the set $\partial(\Delta\cup A)\cap H^{L}$.
 1131: All sites of this set are $\widetilde{\omega}$-open.
 1132: Moreover, this set contains an $\widetilde{\omega}^{\sigma}$-open path
 1133: $\gamma^{\prime}$ joining
 1134: $\gamma_{1}$ with $\gamma_{2}$.
 1135: Then $\gamma^{\prime}$ contains no passage points, and this contradicts the
 1136: choice of $\gamma$
 1137: as having minimal number of passage points.
 1138: 
 1139: Let $\rho$ be a path in $\Delta$, connecting $\partial A$ to
 1140: $\partial_{i}B$.
 1141: Let $x$ be the last point of $\rho$ (when going from $\partial A$ toward
 1142: $\partial_{i}B$)
 1143: contained in $\chi_{L}\cup\partial\chi_{L}$.
 1144: If $x\in\partial_{i}B$, then there
 1145: exists a path $\tau_{4}$ connecting $\partial A$ to $\partial_{i}B$,
 1146: contained in
 1147: $\chi$ (hence $\omega$-open),
 1148: except possibly for its endpoint $x$.
 1149: Two additional $\omega$-closed arms $\tau_{3}$ and $\tau_{5}$ may be
 1150: found in
 1151: $H^{L}$ as previously done in $H^{R}$.
 1152: 
 1153: Suppose $x\notin\partial_{i}B$. Then $x\in\partial\chi_{L}$, and let
 1154: $y$ be the
 1155: next point visited by $\rho$.
 1156: Since $y\in\Delta$, there exists $z\sim y$ (or $z=y$) which is open
 1157: in $\omega$ but closed in $\widetilde{\omega}$.
 1158: In particular, $z$ is connected to the left side of $S_{n}$ by a $\omega$-open path $\tau$ (part of $\chi$).
 1159: By choice of $x$, $z\notin\chi_{L}$, thus $\tau$ does not intersect $A$.
 1160: It does not intersect $\overline{\gamma}$ either, since the latter
 1161: contains no
 1162: passage points.
 1163: Thus $\tau$ contains a sub-path in $H^{L}$, linking $z$ to $\partial_{i}B$.
 1164: 
 1165: In conclusion there exists a path $\tau_{4}$ linking $\partial A$ to
 1166: $\partial_{i}B$, contained in $H^{L}$
 1167: and open in $\omega$, with the possible exception of the sites $x$ and $y$.
 1168: With a possible modification of the configuration in $\Lambda_{3}(x)$,
 1169: two $\omega$-closed *-arms $\tau_{3}$ and $\tau_{5}$ may be found
 1170: by inspecting the boundary of the $\omega$-open cluster of $\tau_{4}$ in
 1171: $H^{L}$.
 1172: 
 1173: Since the arms $\tau_{0},\tau_{1},\tau_{2}$ are contained in $H^{R}$ and
 1174: $\tau_{3},\tau_{4},\tau_{5}$ are contained in $H^{L}$,
 1175: they are necessarily disjoint. This completes the proof of (i).
 1176: 
 1177: For (ii) consider $u\in[-3n,3n]\times\{0\}$ and $r\leq R\leq n/2$ such that
 1178: $\Lambda_{R}(u)\setminus\Lambda_{r}(u)$ does not contain passage
 1179: points, but
 1180: $\Lambda_{r}(u)$ contains at least one.
 1181: In particular $\Lambda_{R}(u)$ intersects $R_{n}$, and since $R\leq n/2$,
 1182: $\Lambda_{R}(u)\cap\mathbb{H}\subset S_{n}$.
 1183: 
 1184: As before, write $A=\Lambda_{r}(u)$, $B=\Lambda_{R}(u)$ and $H=(B\setminus A)\cap\mathbb{H}$.
 1185: In this case there exists a single sub-path $\overline{\gamma}$ of
 1186: $\gamma$
 1187: connecting $\partial A$ to $\partial_{i}B$.
 1188: Still $\overline{\gamma}$ splits $H$ into disjoint regions $H^{L}$ and $H^{R}$.
 1189: 
 1190: Figure 5: The intersection of $\Lambda_{r}(u)$ with $\mathbb{H}$
 1191: contains passage points,
 1192: but $\Lambda_{R}(u)\setminus\Lambda_{r}(u)$ does not.
 1193: Then there are two open arms on either sides of $\gamma$ between
 1194: $\partial\Lambda_{r}(u)$ and $\partial_{i}\Lambda_{R}(u)$.
 1195: Above each open arm (but not necessarily also below) there is a closed arm.
 1196: 
 1197: We may proceed as before in defining $\tau_{1}$ and $\chi_{R}$.
 1198: The key difference with part (i) is that only one part of the boundary
 1199: of $\chi_{R}$ is guaranteed to contain an $\omega$-closed arm.
 1200: Indeed, the part of the boundary above $\tau_{1}$ contains a path $\tau_{2}$,
 1201: contained in $H^{R}$, closed in $\omega$, and connecting $\partial A$ to
 1202: $\partial_{i}B$.
 1203: The part below $\tau_{1}$, however, can intersect the bottom of $S_{n}$
 
[... 2494 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T12:07:02

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 2210.05642 --grep "quasi-multiplicativity" | head; $P 2210.05642 --grep "pi_{6}" | head -20 | cut -c1-300; cat /WORK/runs/probe.log | head -20
````

### TOOL RESULT  2026-12-30T12:07:02

````
258: Quasi-multiplicativity of arm events. For all $k\geq 1$, and $\sigma\in\mathfrak{S}_{k}$, there exist $C_{1},C_{2}>0$ (depending only on $\sigma$) such that (see Proposition 17 in [ 31 ] ): for all $0\leq n_{1}<n_{2}<n_{3}$,
  646: For an annulus $A=A_{n_{1},n_{2}}(z)$ with $0\leq n_{1}<n_{2}$ and $z\in\mathbb{C}$, recall that $\mathcal{A}_{6}(A)$ denotes the $6$-arm event in $A$ where the arms have alternating types, i.e. prescribed by $(ovovov)$. From now on, we rather consider the $6$-arm event $\mathcal{A}_{\sigma}(
  648: $\mathbb{P}_{p_{c}}\big(\overline{\mathcal{A}}_{6}(A)\big)\leq C\bigg(1+\log\bigg(\frac{n_{2}}{n_{1}\vee 1}\bigg)\bigg)\pi_{6}(n_{1},n_{2})$
  706: $\mathbb{P}_{p_{c},\mathfrak{d}}\big(\widehat{\mathcal{A}}_{6}(A_{n_{1},n_{2}}(v))\big)\leq C\bigg(1+\log\bigg(\frac{n_{2}}{n_{1}\vee 1}\bigg)\bigg)\pi_{6}(n_{1},n_{2}).$
  729: $(\text{Term }1)\leq c_{0}(1+j-i)\pi_{6}(2^{i},2^{j}),$
  761: $\displaystyle\leq c_{1}\mathfrak{d}\sum_{k=i+3}^{j-4}2^{2k}\cdot C\big(1+\log(2^{k-1})\big)\pi_{6}(0,2^{k-1})\cdot C\bigg(1+\log\bigg(\frac{2^{k-2}}{2^{i}}\bigg)\bigg)\pi_{6}(2^{i},2^{k-2})$
  763: $\displaystyle\hskip 142.26378pt\cdot C\bigg(1+\log\bigg(\frac{2^{j}}{2^{k+2}}\bigg)\bigg)\pi_{6}(2^{k+2},2^{j})$
  765: $\displaystyle\leq c_{1}C^{3}\mathfrak{d}\sum_{k=i+3}^{j-4}2^{2k}\cdot\pi_{6}(2^{k-1})\cdot c_{2}\pi_{6}(2^{i},2^{j})\cdot k(k-i)(1+j-i)$
  767: $\displaystyle\leq c_{3}C^{3}\mathfrak{d}(1+j-i)\pi_{6}(2^{i},2^{j})\sum_{k=i+3}^{j-4}2^{2k}(2^{k})^{-(2+\beta)}k(k-i)$
  769: $\displaystyle\leq c_{3}C^{3}\mathfrak{d}(1+j-i)\pi_{6}(2^{i},2^{j})\sum_{k=3}^{\infty}k^{2}(2^{-\beta})^{k}$
  771: $\displaystyle=c_{4}C^{3}\mathfrak{d}(1+j-i)\pi_{6}(2^{i},2^{j}),$
  777: $\mathbb{P}\big(\widehat{\mathcal{A}}_{6}(A_{2^{i},2^{j}})\big)\leq\big(c_{0}+c_{4}C^{3}\mathfrak{d}\big)(1+j-i)\pi_{6}(2^{i},2^{j}).$
  783: $\bigg(\frac{1}{4}C+\frac{1}{4}C\bigg)(1+j-i)\pi_{6}(2^{i},2^{j})=\frac{1}{2}C(1+j-i)\pi_{6}(2^{i},2^{j}).$
  855: $\displaystyle\leq\big|R_{n}\cap S^{\prime}_{n}\big|\cdot C\bigg(1+\log\bigg(\frac{n}{4}\bigg)\bigg)\pi_{6}\bigg(\frac{n}{4}\bigg),$
  977: $\mathbb{P}_{\mathfrak{d}}\big(\widehat{\mathcal{A}}_{6}^{p,p^{\prime}}(A_{n_{1},n_{2}}(v))\big)\leq C\bigg(1+\log\bigg(\frac{n_{2}}{n_{1}\vee 1}\bigg)\bigg)\pi_{6}(n_{1},n_{2}).$
 1046: $\mathbb{P}_{\mathfrak{d}}\big(G^{(p)}(w;M,\mathcal{D})\big)\leq C\cdot\log M\cdot\pi_{6}(M).$
 1064: $\displaystyle\leq C\cdot\log M\cdot\pi_{6}(M).$
 1110: $n^{2}\cdot\log n\cdot\pi_{6}(n^{\upsilon})\mathrel{{\mathop{\longrightarrow}\limits}}0$
 1173: $\displaystyle\leq 3\varepsilon+c_{1}\big(\overline{\overline{\lambda}}L(p)+2\big)^{2}\cdot C\cdot\log\big(L(p)^{\upsilon}\big)\cdot\pi_{6}\big(L(p)^{\upsilon}\big),$
n=16 s=0.020 m0=4 P(arm)=0.1496 P(crossed|arm)=0.0000 +- 0.0000
n=16 s=0.050 m0=4 P(arm)=0.1496 P(crossed|arm)=0.0000 +- 0.0000
n=32 s=0.020 m0=4 P(arm)=0.1076 P(crossed|arm)=0.0000 +- 0.0000
n=32 s=0.050 m0=4 P(arm)=0.1076 P(crossed|arm)=0.0000 +- 0.0000
n=64 s=0.020 m0=4 P(arm)=0.0742 P(crossed|arm)=0.0000 +- 0.0000
n=64 s=0.050 m0=4 P(arm)=0.0742 P(crossed|arm)=0.0000 +- 0.0000
n=16 s=0.100 m0=4 P(arm)=0.1496 P(crossed|arm)=0.0015 +- 0.0009
n=32 s=0.100 m0=4 P(arm)=0.1076 P(crossed|arm)=0.0000 +- 0.0000
n=64 s=0.100 m0=4 P(arm)=0.0742 P(crossed|arm)=0.0000 +- 0.0000
n=128 s=0.020 m0=4 P(arm)=0.0506 P(crossed|arm)=0.0000 +- 0.0000
n=128 s=0.050 m0=4 P(arm)=0.0506 P(crossed|arm)=0.0000 +- 0.0000
n=16 s=0.200 m0=4 P(arm)=0.1496 P(crossed|arm)=0.0100 +- 0.0022
n=32 s=0.200 m0=4 P(arm)=0.1076 P(crossed|arm)=0.0070 +- 0.0019
n=64 s=0.200 m0=4 P(arm)=0.0742 P(crossed|arm)=0.0025 +- 0.0011
n=128 s=0.100 m0=4 P(arm)=0.0506 P(crossed|arm)=0.0000 +- 0.0000
n=128 s=0.200 m0=4 P(arm)=0.0506 P(crossed|arm)=0.0025 +- 0.0011
n=32 s=0.050 m0=0 P(arm)=0.1046 P(crossed|arm)=0.0025 +- 0.0011
n=64 s=0.050 m0=0 P(arm)=0.0756 P(crossed|arm)=0.0030 +- 0.0012
n=256 s=0.020 m0=4 P(arm)=0.0376 P(crossed|arm)=0.0000 +- 0.0000
n=128 s=0.050 m0=0 P(arm)=0.0539 P(crossed|arm)=0.0030 +- 0.0012
````

### TOOL CALL Bash  2026-12-30T12:11:43

````
command:
cd /WORK; date -u; P="python3 -I /TOOLS/read_paper.py"; $P 2210.05642 --lines 222-330; $P 0711.4948 | head -60 | cut -c1-200
````

### TOOL RESULT  2026-12-30T12:11:45

````
Wed Dec 30 12:11:43 UTC 2026
  222: Our results rely heavily on a precise description of two-dimensional Bernoulli percolation around the critical point $p=p_{c}$, which allows us, by comparison, to analyze the near-critical behavior of forest fire processes. We now collect the classical properties that we use throughout the proofs. As usual, a key tool is the characteristic length $L$, defined as follows:
  223: 
  224: $p<p_{c}=\frac{1}{2}$ $\text{for $ $,}\quad L(p):=\min\big\{n\geq 1\>:\>\mathbb{P}_{p}\big(\mathcal{C}_{V}([0,2n]\times[0,n])\big)\leq 0.001\big\},$
  225: 
  226: (2.1)
  227: 
  228: and $L(p):=L(1-p)$ for $p>p_{c}$. It follows from classical results (the Russo-Seymour-Welsh bounds at $p=p_{c}$) that $L(p)\to\infty$ as $p\to p_{c}$, and we set $L(p_{c}):=\infty$.
  229: 
  230: The function $L$ is clearly piecewise constant, and as in earlier works, we rather use a regularized version $\tilde{L}$, obtained in a natural way: we let $\tilde{L}(0)=\tilde{L}(1):=0$, we set $\tilde{L}(p):=L(p)$ at each point of discontinuity $p\in(0,p_{c})\cup(p_{c},1)$ of $L$, and we then extend linearly $\tilde{L}$ to $[0,1]\setminus\{p_{c}\}$. This new function $\tilde{L}$ has the nice property of being continuous and strictly increasing (resp. strictly decreasing) on $[0,p_{c})$ (resp. $(p_{c},1]$), so that it is a bijection from $[0,p_{c})$ (resp. $(p_{c},1]$) to $[0,\infty)$. In the following, we only use this regularized version $\tilde{L}$, and for simplicity we write $L$ instead of $\tilde{L}$.
  231: 
  232: (i)
  233: 
  234: Russo-Seymour-Welsh-type bounds. For all $K\geq 1$, there exists $\delta_{4}=\delta_{4}(K)>0$ such that the following holds. For all $p\in(0,1)$, and $1\leq n\leq KL(p)$,
  235: 
  236: $\mathbb{P}_{p}\big(\mathcal{C}_{H}([0,4n]\times[0,n])\big)\geq\delta_{4}\quad\text{and}\quad\mathbb{P}_{p}\big(\mathcal{C}_{H}^{*}([0,4n]\times[0,n])\big)\geq\delta_{4}.$
  237: 
  238: (2.2)
  239: 
  240: (ii)
  241: 
  242: Exponential decay property. There exist $\kappa_{1}$, $\kappa_{2}>0$ such that (see e.g. Lemma 39 in [ 31 ] ): for all $p>p_{c}$, and $n\geq 1$,
  243: 
  244: $\mathbb{P}_{p}\big(\mathcal{C}_{H}([0,4n]\times[0,n])\big)\geq 1-\kappa_{1}e^{-\kappa_{2}\frac{n}{L(p)}}.$
  245: 
  246: (2.3)
  247: 
  248: (iii)
  249: 
  250: Extendability of arm events. For all $k\geq 1$, and $\sigma\in\mathfrak{S}_{k}$, there exists $C=C(\sigma)>0$ such that (see Proposition 16 in [ 31 ] ): for all $0\leq n_{1}<n_{2}$,
  251: 
  252: $\pi_{\sigma}\bigg(\frac{n_{1}}{2},n_{2}\bigg),\>\pi_{\sigma}(n_{1},2n_{2})\geq C\pi_{\sigma}(n_{1},n_{2}).$
  253: 
  254: (2.4)
  255: 
  256: (iv)
  257: 
  258: Quasi-multiplicativity of arm events. For all $k\geq 1$, and $\sigma\in\mathfrak{S}_{k}$, there exist $C_{1},C_{2}>0$ (depending only on $\sigma$) such that (see Proposition 17 in [ 31 ] ): for all $0\leq n_{1}<n_{2}<n_{3}$,
  259: 
  260: $C_{1}\pi_{\sigma}(n_{1},n_{3})\leq\pi_{\sigma}(n_{1},n_{2})\pi_{\sigma}(n_{2},n_{3})\leq C_{2}\pi_{\sigma}(n_{1},n_{3}).$
  261: 
  262: (2.5)
  263: 
  264: (v)
  265: 
  266: Arm exponents at criticality. For all $k\geq 1$, and $\sigma\in\mathfrak{S}_{k}$, there exists $\alpha_{\sigma}>0$ such that
  267: 
  268: $n\to\infty$ $\pi_{\sigma}(k,n)=n^{-\alpha_{\sigma}+o(1)}\quad\text{as $ $.}$
  269: 
  270: (2.6)
  271: 
  272: Moreover, the value of $\alpha_{\sigma}$ is known, except in the so-called monochromatic case, where $k\geq 2$ and $\sigma\in\mathfrak{S}_{k}$ is constant. For $k=1$, $\alpha_{\sigma}=\frac{5}{48}$, and for each $k\geq 2$, and all non-constant $\sigma\in\mathfrak{S}_{k}$ (i.e. containing both types), $\alpha_{\sigma}=\frac{k^{2}-1}{12}$. These critical arm exponents were established in [ 27 , 38 ] , using the conformal invariance property of critical percolation [ 37 ] and properties of the Schramm-Loewner Evolution (SLE) processes [ 25 , 26 ] (with parameter $\kappa=6$ here).
  273: 
  274: (vi)
  275: 
  276: Stability for arm events near criticality. For a
[... 4753 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T12:11:45

````
command:
P="python3 -I /TOOLS/read_paper.py"; for w in "Proposition 17" "Proposition 18" "defect" "color switching" "Quasi-multiplicativity" "Theorem 22" "Theorem 21"; do echo "== $w"; $P 0711.4948 --grep "$w" | head -6 | cut -c1-500; done; echo; $P math/0109120 | head -30 | cut -c1-300; $P math/0109120 --grep "Theorem 4" | head -5 | cut -c1-600
````

### TOOL CALL WebSearch  2026-12-30T12:11:46

````
query:
forest fire process upper half-plane boundary ignitions with recoveries no infinite cluster beyond critical time triangular lattice Graf van den Berg Nolin 2026

mode:
extended
````

### TOOL RESULT  2026-12-30T12:11:46

````
== Proposition 17
  825: ###### Proposition 17 .
 1373: For the $6$ arms with defects, Proposition 17 applies and the probability remains roughly the same, with just an extra logarithmic correction:
== Proposition 18
  898: ###### Proposition 18 .
== defect
   37: It is also worth emphasizing that the proofs contain techniques (such as separation lemmas for arms) that are interesting in themselves and that can be applied to other situations. The second main purpose of the present paper is to state results in a more general setting than in [ 30 ] , for possibl
  819: #### Arms with defects
  821: In some situations, the notion of arms that are completely monochromatic is too restrictive, and the following question arises quite naturally: do the probabilities change if we allow the arms to present some (fixed) number of “defects”, ie sites of the opposite color?
  827: Let $j\geq 1$ and $\sigma\in\tilde{\mathfrak{S}}_{j}$. Fix also some number $d$ of defects. Then we have
  835: Actually, we will only need the upper bound on $\hat{\mathbb{P}}\big(A^{(d)}_{j,\sigma}(n,N)\big)$. For instance, we will see in the next section that the arm events decay like power laws at the critical point. This proposition thus implies, in particular, that the “arm with defects” events are desc
  839: We introduce a logarithmic division of the annulus $S_{n,N}$: we take $k$ and $K$ such that $2^{k-1}<n\leq 2^{k}$ and $2^{K}\leq N<2^{K+1}$. Roughly speaking, we “take away” the annuli where the defects take place, and “glue” the pieces of arms in the remaining annuli by using the quasi-multiplicati
== color switching
  894: #### Color switching
 1068: By color switching, it is sufficient to prove the claim for $\sigma=BWBBW$. In light of our previous results, it is clear that
== Quasi-multiplicativity
  530: “Quasi-multiplicativity” : We have
  788: #### Quasi-multiplicativity
  808: On the other hand, we may assume that $n_{2}\geq 8n_{1}$. Then for some $\eta_{0}$, $I_{\eta_{0}}$, the previous results (separation and extendability) allow to use the quasi-multiplicativity for $\tilde{\tilde{A}}$ events (item 2 . of Proposition 11 ):
  823: We define $A^{(d)}_{j,\sigma}(n,N)$ the event that there exist $j$ arms $a_{1},\ldots,a_{j}$ from $\partial S_{n}$ to $\partial S_{N}$ with the property: for any $i\in\{1,\ldots,j\}$, $a_{i}$ contains at most $d$ sites of color $\tilde{\sigma}_{i}$. The quasi-multiplicativity property entails the fo
  839: We introduce a logarithmic division of the annulus $S_{n,N}$: we take $k$ and $K$ such that $2^{k-1}<n\leq 2^{k}$ and $2^{K}\leq N<2^{K+1}$. Roughly speaking, we “take away” the annuli where the defects take place, and “glue” the pieces of arms in the remaining annuli by using the quasi-multiplicati
  847: We have $\hat{\mathbb{P}}(A^{(d-1)}_{j,\sigma}(2^{i+1},2^{K}))\leq C_{d-1}(1+\log(N/n))^{d-1}\hat{\mathbb{P}}(A_{j,\sigma}(2^{i+1},2^{K}))$ thanks to the induction hypothesis, and by quasi-multiplicativity,
== Theorem 22
== Theorem 21
  994: ###### Theorem 21 .

cache file: /PAPERS/math_0109120.txt (1301 lines)
# Critical exponents for two-dimensional percolation

arXiv:math/0109120 (fetched 2026-12-30)

## Abstract

We show how to combine Kesten's scaling relations, the determination of critical exponents associated to the stochastic Loewner evolution process by Lawler, Schramm, and Werner, and Smirnov's proof of Cardy's formula, in order to determine the existence and value of critical exponents associated to 

Full text source: arxiv html

section headings:
   11: #
   24: ###### Abstract
   35: ## 1 Introduction
  152: ## 2 Kesten’s scaling relations
  197: ###### Theorem 1 (Behaviour near the critical point)
  267: ## 3 Half-plane exponents
  301: ###### Remark 2 (Changing the colors)
  322: ###### Theorem 3 (Half-plane exponents)
  384: ### 3.1 Chordal processes
  386: #### Chordal exploration process.
  421: #### Chordal $SLE_{6}$.
  476: #### Exploration process and $SLE_{6}$.
  523: ###
[... 306 more characters cut ...]
````

### TOOL RESULT  2026-12-30T12:11:52

````
Web search results for query: "forest fire process upper half-plane boundary ignitions with recoveries no infinite cluster beyond critical time triangular lattice Graf van den Berg Nolin 2026"

Links: [{"title":"A forest-fire model on the upper half-plane","url":"https://www.researchgate.net/publication/267436577_A_forest-fire_model_on_the_upper_half-plane"},{"title":"Centrum Wiskunde & Informatica: Two-dimensional forest fires with boundary ignitions","url":"https://ir.cwi.nl/pub/35753"},{"title":"Two-dimensional forest fires with boundary ignitions Jacob van den Berg∗,","url":"https://arxiv.org/pdf/2407.13652"},{"title":"(PDF) Two-dimensional forest fires with boundary ignitions","url":"https://www.researchgate.net/publication/397172845_Two-dimensional_forest_fires_with_boundary_ignitions"},{"title":"Two-dimensional forest fires with boundary ignitions","url":"https://arxiv.org/html/2407.13652"},{"title":"Forest-Fire Models and Their Critical Limits","url":"https://edoc.ub.uni-muenchen.de/17780/1/Graf_Robert.pdf"},{"title":"Critical heights of destruction for a forest-fire model on the half-plane","url":"https://arxiv.org/html/1406.1992"},{"title":"Critical heights of destruction for a forest-fire model on the half-plane","url":"https://arxiv.org/pdf/1406.1992"},{"title":"Critical heights of destruction for a forest-fire model on the half-plane","url":"https://projecteuclid.org/journals/electronic-communications-in-probability/volume-21/issue-none/Critical-heights-of-destruction-for-a-forest-fire-model-on/10.1214/16-ECP4786.full"}]

The search turned up the core paper on this model, but nothing dated 2026 and no result naming Nolin as an author, so I can't confirm that version.

The main source is "Two-dimensional forest fires with boundary ignitions" (arXiv 2407.13652), by van den Berg and coauthors. It studies fires that start at the boundary rather than by lightning. For the upper half-plane, it shows, for the version without recoveries, that no infinite occupied cluster emerges. The paper also says that Graf's original motivation came from studying possible subsequential limits of the forest fire process on an N-by-N box in the triangular lattice, with boundary ignitions.

Graf's model is the upper half-plane version. Its extra destruction rule is that as soon as an infinite occupied cluster emerges, it is burnt instantaneously. A separate paper on critical heights of destruction describes the time t_c = log 2, the critical time after which an infinite cluster first appears in the pure growth process without destruction. It then shows that at time t_c almost surely only finitely many sites inside any non-horizontal infinite cone have been affected by destruction.

The search did not return the 2026 Graf, van den Berg, and Nolin paper itself, so I can't confirm its specific results or authorship. The arXiv and CWI pages are the best places to check for it.


````

### TOOL CALL Bash  2026-12-30T12:13:44

````
command:
cd /WORK; mkdir -p out/src out/runs; cat > notes.md <<'E'
# Notes (session start 12:06 UTC)
- Route A closes. Own definition of the defect event: A6*(w;m1,m2) = exists integer s: A6(m1,s) and A6(s+2,m2) (ring with defects dropped),
  so no local modification of arms is needed. Stability (Thm 5.3 of 2210.05642) reproved for it. F uses n1>=1, B_1(v)={v}
  (with n1=0 and open balls the published definition would ask six arms in annuli free of passage sites around any w).
- Geometry: alpha=60 deg half angle, alpha'=75 deg, x near -2n, y near 2n, frame max(|Re|,Im) in [1.5n,2.5n], D_x=K75(x) cap B_{n/4}(x), D_bulk Im>=n/32.
- S0 (sigma=0 near x,y) handled by Harris: F increasing in sigma, S0 decreasing. No FKG for 'no crossing' needed.
- Order of constants: v,eps -> K -> s -> n_1 -> J.
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the written proof in proof.md.  Run: python3 -I verify.py   (standard library only)

Sites of the triangular lattice are integer pairs (a,b), position a + b*exp(i*pi/3).
|z|^2 = a^2+ab+b^2 is an integer, so every comparison with an integer radius is exact.
All random instances use fixed seeds.  The program tests finite consequences of the lemmas.
The theorem itself rests on the written proof, and the output says so.
"""
import sys, random, time, heapq
from collections import deque
from fractions import Fraction as Fr

NB = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
def nsq(a, b): return a*a + a*b + b*b
def nbrs(z): return [(z[0]+d[0], z[1]+d[1]) for d in NB]
def ball(w, r):
    """sites z with |z-w| < r"""
    return [(w[0]+a, w[1]+b) for a in range(-2*r, 2*r+1) for b in range(-2*r, 2*r+1) if nsq(a, b) < r*r]
def dist2(z, w): return nsq(z[0]-w[0], z[1]-w[1])

def components(S):
    S = set(S); out = []
    while S:
        q = [S.pop()]; c = set(q)
        while q:
            for y in nbrs(q.pop()):
                if y in S: S.remove(y); c.add(y); q.append(y)
        out.append(c)
    return out

# ---------------------------------------------------------------- six arms, tested without the proof
def disjoint_two(S, inn, out):
    """True iff S contains two vertex disjoint paths from inn to out (unit vertex capacities, max flow)."""
    used_next, used_prev = {}, {}
    on = set()
    for _ in range(2):
        # states: (v,'i') entry side, (v,'o') exit side
        par = {}; q = deque()
        for v in S:
            if v in inn and not (v in on and used_prev.get(v) == 'S'):
                par[(v, 'i')] = None; q.append((v, 'i'))
        end = None
        while q:
            st = q.popleft(); v, side = st
            if side == 'i':
                if v not in on:
                    nx = [(v, 'o')]
                else:                      # occupied vertex: may only go back along the flow
                    p = used_prev[v]; nx = [] if p == 'S' else [(p, 'o')]
            else:
                if v in out and used_next.get(v) != 'T': end = st; break
                nx = [(y, 'i') for y in nbrs(v) if y in S and used_next.get(v) != y]
                if v in on: nx.append((v, 'i'))
            for t in nx:
                if t not in par: par[t] = st; q.append(t)
        if end is None: return False
        # recover walk and update the flow as a set of arcs
        walk = [end]
        while par[walk[-1]] is not None: walk.append(par[walk[-1]])
        walk.reverse()
        arcs = {(used_prev[v], v) for v in on} | {(v, 'T') for v in on if used_next[v] == 'T'}
        def toggle(x, y):
            if (y, x) in arcs: arcs.remove((y, x))
            else: arcs.add((x, y))
        toggle('S', walk[0][0])
        for (v, s), (u, t) in zip(walk, walk[1:]):
            if v != u: toggle(v, u)
        toggle(walk[-1][0], 'T')
        used_next = {x: y for x, y in arcs if x != 'S'}
        used_prev = {y: x for x, y in arcs if y != 'T'}
        on = set(used_prev)
    return True

def six_arms(occ, w, r, R):
    """Six disjoint arms with cyclic colours v o v v o v in {r<=|z-w|<R}.  True by convention if R<r+2.
    Two occupied arms with a vacant crossing on both sides lie in different occupied crossing clusters C1, C2.
    Then the annulus without C1 and C2 has exactly two components that touch both ends, one per gap,
    and each has to carry two disjoint vacant crossings.  Conversely this gives the six arms."""
    if R < r+2: return True
    A = {z for z in ball(w, R) if dist2(z, w) >= r*r}
    inn = {z for z in A if any(dist2(y, w) < r*r for y in nbrs(z))}
    out = {z for z in A if any(dist2(y, w) >= R*R for y in nbrs(z))}
    cr = [c for c in components(z for z in A if z in occ) if c & inn and c & out]
    for i in range(len(cr)):
        for j in range(i):
            gaps = [g for g in components(A - cr[i] - cr[j]) if g & inn and g & out]
            if len(gaps) == 2 and all(disjoint_two({z for z in g if z not in occ}, inn, out) for g in gaps):
                return True
    return False

def six_arms_star(occ, w, m1, m2):
    """exists integer s in [m1,m2] with six arms in (m1,s) and in (s+2,m2)"""
    s = m1
    while s < m2 and six_arms(occ, w, m1, s+1): s += 1      # monotone in s
    return six_arms(occ, w, s+2, m2)

# ---------------------------------------------------------------- geometry of the proof, exact
def in_cone60(a, b):      # half opening 60 degrees: Im >= |z| cos 60
    return b >= 0 and 3*b*b >= nsq(a, b)
def in_cone75(a, b):      # half opening 75 degrees: Im^2 >= |z|^2 (2-sqrt3)/4
    N = nsq(a, b); u = 2*N - 3*b*b
    return b >= 0 and (u <= 0 or 3*N*N >= u*u)
def im_ge(b, q):          # b*sqrt(3)/2 >= q  for a rational q >= 0
    return b >= 0 and 3*b*b*Fr(1, 4) >= q*q
def sup_ge(z, q): return abs(2*z[0]+z[1]) >= 2*q or im_ge(z[1], q)
def sup_gt(z, q): return abs(2*z[0]+z[1]) > 2*q or (z[1] > 0 and Fr(3*z[1]*z[1], 4) > q*q)
def in_D(z, x, y, n):
    if z[1] < 1: return False
    for p in (x, y):
        a, b = z[0]-p[0], z[1]-p[1]
        if in_cone75(a, b) and nsq(a, b) < Fr(n*n, 16): return True
    return im_ge(z[1], Fr(n, 32)) and sup_ge(z, Fr(3*n, 2)) and not sup_gt(z, Fr(5*n, 2))
def in_bulk(z, n):
    return im_ge(z[1], Fr(n, 16)) and sup_ge(z, Fr(7*n, 4)) and not sup_gt(z, Fr(9*n, 4))

def check_geometry(n, ang=in_cone60, frac=8):
    """for the extreme positions of x: ball inclusions used in Lemma 3 and Proposition 4"""
    bad = 0; tested = 0
    for off in (-n//32, 0, n//32):
        x = (-2*n+off, 1); y = (2*n, 1)
        rmax = n//4
        for a, b in ball((0, 0), rmax):
            if not ang(a, b): continue
            u = (x[0]+a, 1+b); N = nsq(a, b)
            if 64*N >= n*n:                          # |u-x| >= n/8 : must lie in Bulk
                tested += 1; bad += not in_bulk(u, n)
            elif N >= 64:                            # B_{floor(m/8)}(u) in D
                k = 0
                while 64*(k+1)**2 <= N*(8//frac)**2: k += 1
                tested += 1
                bad += not all(in_D(z, x, y, n) for z in ring(u, k))
        # lowest row of D is {x,y}
        low = [a for a in range(-4*n, 4*n+1) if in_D((a, 1), x, y, n)]
        tested += 1; bad += low != [x[0], y[0]]
    return bad, tested
_ring = {}
def ring(u, k):
    if k not in _ring:
        B = set(ball((0, 0), k)); _ring[k] = [z for z in B if any(t not in B for t in nbrs(z))]
    return [(u[0]+z[0], u[1]+z[1]) for z in _ring[k]]
def check_bulk_balls(n, rng, cnt=3000):
    x, y = (-2*n, 1), (2*n, 1); bad = t = 0
    while t < cnt:
        b = rng.randint(1, 3*n); u = (rng.randint(-3*n, 3*n)-b//2, b)
        if not in_bulk(u, n): continue
        t += 1
        bad += not all(in_D(z, x, y, n) for z in ring(u, n//32))
    return bad, t

# ---------------------------------------------------------------- deterministic lemma
def min_enh_path(amb, op, enh, I, O):
    """path in the open set op from I to O with the fewest enhanced sites, then the shortest"""
    dist = {}; par = {}; h = []
    for z in I:
        if z in op: dist[z] = (int(z in enh), 0); par[z] = None; h.append((dist[z], z))
    heapq.heapify(h)
    while h:
        d, z = heapq.heappop(h)
        if d > dist[z]: continue
        if z in O:
            p = [z]
            while par[p[-1]] is not None: p.append(par[p[-1]])
            return p
        for y in nbrs(z):
            if y in op:
                e = (d[0]+(y in enh), d[1]+1)
                if y not in dist or e < dist[y]: dist[y] = e; par[y] = z; heapq.heappush(h, (e, y))
    return None

def rooted_domain(M):
    """small version of the domain D of the proof: two 150 degree cones at x,y joined by a frame"""
    x, y = (-M, 1), (M, 1); H = set(); D = set(); I = set(); O = set()
    for b in range(1, 2*M+3):
        for a in range(-3*M, 3*M+1):
            re2 = 2*a+b
            if abs(re2) > 4*M: continue
            z = (a, b); H.add(z)
            low, high = not sup_ge(z, Fr(M, 2)), sup_gt(z, Fr(3*M, 2))
            if low: I.add(z)
            elif high: O.add(z)
            elif b >= 3 or any(in_cone75(a-p[0], b-p[1]) for p in (x, y)): D.add(z)
    return x, y, H, D, I, O

def lemma_instances(rng, count, M, p, q):
    """yields (omega in D, passage sites, path, D, Gamma-cluster chi) for rooted clusters that are crossed"""
    x, y, H, D, I, O = rooted_domain(M); made = 0
    while made < count:
        om = {z for z in D if rng.random() < p}; om |= {x, y}
        chi = {x}; st = [x]
        while st:
            for t in nbrs(st.pop()):
                if t in om and t not in chi: chi.add(t); st.append(t)
        if y not in chi: continue
        cb = chi | {t for z in chi for t in nbrs(z) if t in D}
        sg = {z for z in cb if rng.random() < q}
        g = min_enh_path(H, (H - cb) | sg, sg, I, O)
        if g is None: continue
        made += 1
        yield om, [z for z in g if z in sg], g, D, chi

def dist_to_complement(w, D):
    """largest integer R with B_R(w) inside D"""
    R = 1
    while all(z in D for z in ball(w, R+1)): R += 1
    return R

def test_lemma(rng, count, M, p, q, per):
    ann = bad = thick = 0; hitGamma = True
    for om, P, g, D, chi in lemma_instances(rng, count, M, p, q):
        hitGamma &= len(P) > 0
        cand = [z for z in P if z in D]
        cand += rng.sample(sorted(D), 4*per)
        done = 0
        for w in cand:
            R = dist_to_complement(w, D)
            if R < 3: continue
            ds = sorted({dist2(z, w) for z in P})
            for i, d in enumerate(ds):
                m1 = 1
                while m1*m1 <= d: m1 += 1
                m2 = R
                if i+1 < len(ds):
                    while m2*m2 > ds[i+1]: m2 -= 1
                if m1 > R: break
                if m2 < m1+2: continue
                ann += 1; done += 1; thick = max(thick, m2-m1)
                bad += not six_arms_star(om, w, m1, m2)
            if done > per: break
    return ann, bad, thick, hitGamma

def control_lemma(rng, count, M, p, q):
    """wrong input: centres on chi that are not passage sites.  The six arm conclusion must fail for some."""
    n = f = 0
    for om, P, g, D, chi in lemma_instances(rng, count, M, p, q):
        for w in rng.sample(sorted(chi), 6):
            R = dist_to_complement(w, D)
            if w in P or R < 4: continue
            n += 1; f += not six_arms_star(om, w, 1, R)
    return n, f

# ---------------------------------------------------------------- stability induction (Theorem 2)
def check_dyadic():
    """inclusions and disjointness of the three annuli in the induction, exact, for all i<j<=40"""
    ok = True
    for j in range(1, 41):
        for i in range(0, j-8):
            for k in range(i+3, j-3):
                lo, hi = 2**k - 2**(k-1), 2**(k+1) + 2**(k-1)      # range of |z| in the small ball
                ok &= 2**(k-2) <= lo and hi <= 2**(k+2)            # disjoint from the two others
                ok &= 2**i <= lo and hi <= 2**j and i <= k-2 and k+2 <= j and k-1 < j
    # ring dropped by A6*: 2^k <= s < 2^(k+1) gives s+2 <= 2^(k+2)
    ok &= all(s+2 <= 4*2**(s.bit_length()-1) for s in range(1, 5000))
    return ok
def recursion(expo, d, J=60, c0=1.0, c1=1.0):
    """worst case of the inductive inequality, P(F(2^i,2^j)) replaced by q, returned as sup q/((1+j-i)pi6)"""
    pi = lambda i, j: 2.0**(-expo*(j-i))
    q = {}; sup = 0.0
    for j in range(0, J+1):
        for i in range(j, -1, -1):
            if j-i <= 8: v = 1.0*(1+j-i)*pi(i, j)
            else:
                v = c0*(1+j-i)*pi(i, j) + c1*d*sum(4.0**k*q[0, k-1]*q[i, k-2]*q[k+2, j] for k in range(i+3, j-3))
            q[i, j] = v; r = v/((1+j-i)*pi(i, j)); sup = max(sup, r)
            if r > 1e12: return float('inf')
    return sup

# ---------------------------------------------------------------- pathwise comparison (Lemma 5)
def simulate(rng, W, Hh, delta, zeta, use_sigma=True):
    """forest fire with regrowth in a box.  After log 2 extra erasures of whole clusters that touch the far sides
    imitate fires from outside and the rule for infinite components.  Returns None or (comparisons, violations, atomic)."""
    from math import log
    tc = log(2); T = tc+delta
    F = [(a, b) for b in range(1, Hh+1) for a in range(-W-b//2, W-b//2+1)]; Fs = set(F)
    x = (0, 1)
    D = {z for z in F if in_cone75(z[0]-x[0], z[1]-x[1]) and nsq(z[0]-x[0], z[1]-x[1]) < Hh*Hh*Fr(3, 4)}
    ev = []
    for z in F:
        t = rng.expovariate(1)
        while t < T: ev.append((t, 0, z)); t += rng.expovariate(1)
    for a in range(-W, W+1):
        t = rng.expovariate(zeta)
        while t < T:
            if t > tc or abs(a) > 4: ev.append((t, 1, (a, 0)))
            t += rng.expovariate(zeta)
    for _ in range(3): ev.append((tc+delta*rng.random(), 2, None))
    ev.append((tc, 3, None)); ev.sort(key=lambda e: e[0])
    eta = set(); grown = set(); marks = set(); om = chi = None; tau = None; sig = set()
    comp = viol = 0; atomic = True; markok = True; enter = False
    def cluster(S, seeds):
        c = {z for z in seeds if z in S}; q = list(c)
        while q:
            for y in nbrs(q.pop()):
                if y in S and y not in c: c.add(y); q.append(y)
        return c
    for t, kind, z in ev:
        if om is not None and tau is not None:                 # left limit at t
            comp += 1
            up = lambda u: (u not in cb) or (use_sigma and u in sig)
            viol += any(not up(u) for u in eta)
        if kind == 0:
            eta.add(z); grown.add(z)
            if om is not None: sig.add(z)
        elif kind == 3:
            om = set(grown); markok &= (om - eta) <= marks and eta <= om
            if x not in om or enter: return None
            chi = cluster(om & D, [x]); markok &= chi <= eta
            cb = chi | {u for v in chi for u in nbrs(v) if u in D}
        else:
            if kind == 1: burn = cluster(eta, nbrs(z))
            else:
                far = [u for u in F if u in eta and (u[1] == Hh or abs(2*u[0]+u[1]) >= 2*W-2)]
                if not far: continue
                burn = cluster(eta, [rng.choice(far)])
            if om is None and kind == 1:                       # marks of the pure growth process
                S = cluster(grown, nbrs(z)); marks |= S
                enter |= bool(S & D)
            if om is not None and tau is None and burn & chi:
                atomic &= chi <= burn; tau = t
            eta -= burn
    if tau is None: return None
    return comp, viol, atomic and markok

def main():
    t0 = time.time(); res = {}
    rng = random.Random(91506)
    # sanity of the arm test on painted sectors
    def painted(col, R=9):
        s = set()
        for z in ball((0, 0), R):
            if z == (0, 0): continue
            a, b = z; k = 0
            for k in range(6):     # sector between directions k and k+1
                (p, q), (r, u) = NB[k], NB[(k+1) % 6]; det = p*u-q*r
                l, m = Fr(a*u-b*r, det), Fr(p*b-q*a, det)
                if l > 0 and m >= 0: break
            if col[k] == 'o': s.add(z)
        return s
    san = [six_arms(painted('vovvov'), (0, 0), 1, 9), six_arms(painted('vovovv'), (0, 0), 1, 9),
           six_arms(painted('vovvvv'), (0, 0), 1, 9), six_arms(painted('oovvov'), (0, 0), 1, 9)]
    print('arm test on painted sectors vovvov, vovovv, vovvvv, oovvov:', san)
    sane = san == [True, False, False, False]

    # CLAIM 1: pathwise comparison
    runs = comp = viol = 0; atom = True; r2 = random.Random(1)
    while runs < 150:
        o = simulate(r2, 14, 12, 0.35, 0.3)
        if o is None: continue
        runs += 1; comp += o[0]; viol += o[1]; atom &= o[2]
    cv = 0; cr = 0
    while cr < 20:
        o = simulate(r2, 14, 12, 0.35, 0.3, use_sigma=False)
        if o is None: continue
        cr += 1; cv += o[1] > 0
    expo_ok = Fr(3, 4)+Fr(1, 3) == Fr(13, 12) and Fr(13, 12)-Fr(1, 24) > 1 and Fr(6*6-1, 12) > 2 and Fr(180, 2*60)/3 == Fr(1, 2)
    ok1 = viol == 0 and atom and cv > 0 and expo_ok
    print(f'  pathwise comparison: {runs} forest-fire runs, {comp} left limits compared, {viol} violations, whole cluster erased at once: {atom}')
    print(f'  negative control (regrowth ignored): violated in {cv} of {cr} runs')
    print(f"CLAIM 1: {'PASS' if ok1 else 'FAIL'} (finite tests of the comparison Lemma 5 and the exponent arithmetic. The theorem rests on proof.md)")

    # CLAIM 2: deterministic lemma
    a1 = test_lemma(rng, 60, 14, 0.52, 0.45, 25); a2 = test_lemma(rng, 25, 22, 0.52, 0.45, 25)
    a3 = test_lemma(rng, 40, 14, 0.60, 0.50, 25)
    c = control_lemma(rng, 25, 14, 0.52, 0.45)
    tot = a1[0]+a2[0]+a3[0]; bad = a1[1]+a2[1]+a3[1]
    ok2 = sane and bad == 0 and tot > 500 and c[1] > 0
    print(f'  six-arm lemma: 125 crossed rooted clusters, {tot} annuli, {bad} violations, thickest annulus {max(a1[2],a2[2],a3[2])}')
    print(f'  negative control (centres that are not passage sites): conclusion fails for {c[1]} of {c[0]}')
    print(f"CLAIM 2: {'PASS' if ok2 else 'FAIL'} (random instances. The lemma rests on proof.md)")

    # CLAIM 3: stability induction
    dy = check_dyadic(); s1 = recursion(35/12, 1e-3); s2 = recursion(35/12, 1e-3, J=90); s3 = recursion(1.9, 1e-3, J=90)
    ok3 = dy and s1 < 2 and s2 < 2 and s3 == float('inf')
    print(f'  dyadic inclusions for all i<j<=40: {dy}. Model recursion with exponent 35/12: sup ratio below 2 up to 2^60 and 2^90: {s1<2 and s2<2}')
    print(f'  negative control (exponent 1.9, below 2): recursion blows up: {s3 == float("inf")}')
    print(f"CLAIM 3: {'PASS' if ok3 else 'FAIL'} (inclusions exact, recursion in a model with all constants 1. The theorem rests on proof.md)")

    # CLAIM 4: geometry of the rooted crossing bound, and every crossing uses a passage site
    g1 = check_geometry(256); g2 = check_geometry(512); b = check_bulk_balls(256, rng); b2 = check_bulk_balls(512, rng, 1000)
    ng = check_geometry(256, frac=2)          # radius m/2 instead of m/8: must leave D
    hit = a1[3] and a2[3] and a3[3]
    ok4 = g1[0] == g2[0] == b[0] == b2[0] == 0 and ng[0] > 0 and hit
    print(f'  exact inclusions at n=256, 512: {g1[1]+g2[1]+b[1]+b2[1]} tests, {g1[0]+g2[0]+b[0]+b2[0]} failures. Every crossing has a passage site: {hit}')
    print(f'  negative control (balls of radius m/2): {ng[0]} failures')
    print(f"CLAIM 4: {'PASS' if ok4 else 'FAIL'} (geometry of the bound. The probability estimate rests on proof.md)")

    # CLAIM 5: disjointness of scales and the order of the sums
    sep = all(4*8**j < 8**(j+1) for j in range(60))
    tail = [sum((8.0**j*N)**(-1/24) for j in range(1, 2000)) for N in (1e30, 1e60)]
    far = Fr(5, 2)/4 == Fr(5, 8)              # |z|>4n is at distance at least 3|z|/8 from the frame
    ok5 = sep and far and tail[1] < tail[0]/10 and tail[1] < 0.1
    print(f'  scale windows [n,4n] with n=8^j N are disjoint: {sep}. Sum of N^(-1/24) terms at N=1e60 is below 0.1: {tail[1] < 0.1}')
    print(f"CLAIM 5: {'PASS' if ok5 else 'FAIL'} (bookkeeping of scales. The corollary rests on proof.md)")
    print(f'time below 600 s: {time.time()-t0 < 600}')
    sys.exit(0 if ok1 and ok2 and ok3 and ok4 and ok5 else 1)
if __name__ == '__main__': main()
E
cd out; time python3 -I verify.py > runs/v1.log 2>&1; tail -30 runs/v1.log; python3 --version
````

### TOOL RESULT  2026-12-30T12:13:52

````
real	0m7.584s
user	0m7.565s
sys	0m0.016s
arm test on painted sectors vovvov, vovovv, vovvvv, oovvov: [True, False, False, False]
  pathwise comparison: 150 forest-fire runs, 12111 left limits compared, 0 violations, whole cluster erased at once: True
  negative control (regrowth ignored): violated in 14 of 20 runs
CLAIM 1: PASS (finite tests of the comparison Lemma 5 and the exponent arithmetic. The theorem rests on proof.md)
  six-arm lemma: 125 crossed rooted clusters, 8 annuli, 0 violations, thickest annulus 4
  negative control (centres that are not passage sites): conclusion fails for 1 of 63
CLAIM 2: FAIL (random instances. The lemma rests on proof.md)
  dyadic inclusions for all i<j<=40: True. Model recursion with exponent 35/12: sup ratio below 2 up to 2^60 and 2^90: False
  negative control (exponent 1.9, below 2): recursion blows up: True
CLAIM 3: FAIL (inclusions exact, recursion in a model with all constants 1. The theorem rests on proof.md)
  exact inclusions at n=256, 512: 78079 tests, 0 failures. Every crossing has a passage site: True
  negative control (balls of radius m/2): 768 failures
CLAIM 4: PASS (geometry of the bound. The probability estimate rests on proof.md)
Traceback (most recent call last):
  File "/WORK/out/verify.py", line 395, in <module>
    if __name__ == '__main__': main()
                               ^^^^^^
  File "/WORK/out/verify.py", line 388, in main
    tail = [sum((8.0**j*N)**(-1/24) for j in range(1, 2000)) for N in (1e30, 1e60)]
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/verify.py", line 388, in <genexpr>
    tail = [sum((8.0**j*N)**(-1/24) for j in range(1, 2000)) for N in (1e30, 1e60)]
                 ~~~^^~
OverflowError: (34, 'Numerical result out of range')
Python 3.12.9
````

### TOOL CALL Bash  2026-12-30T12:14:24

````
command:
cd /WORK/out; cat > ../patch.py <<'E'
s=open('verify.py').read()
def rep(a,b,c=1):
    global s
    assert s.count(a)>=1,a[:60]
    s=s.replace(a,b)
# sigma chosen sparse: sites of a cheapest crossing for random costs, plus random extra sites
rep("""        sg = {z for z in cb if rng.random() < q}
        g = min_enh_path(H, (H - cb) | sg, sg, I, O)
        if g is None: continue
""","""        # sparse sigma that is crossed: the burnt sites of one random crossing, plus extra sites of density q
        wall = {z for z in cb if rng.random() < 0.3}
        g0 = min_enh_path(H, H - wall, cb, I, O) or min_enh_path(H, H, cb, I, O)
        sg = {z for z in g0 if z in cb} | {z for z in cb if rng.random() < q}
        g = min_enh_path(H, (H - cb) | sg, sg, I, O)
""")
rep("if m2 < m1+2: continue\n                ann","if m2 < m1+5: continue\n                ann")
rep("if w in P or R < 4: continue","if w in P or R < 6: continue")
rep("a1 = test_lemma(rng, 60, 14, 0.52, 0.45, 25); a2 = test_lemma(rng, 25, 22, 0.52, 0.45, 25)\n    a3 = test_lemma(rng, 40, 14, 0.60, 0.50, 25)\n    c = control_lemma(rng, 25, 14, 0.52, 0.45)",
"a1 = test_lemma(rng, 120, 28, 0.52, 0.02, 30); a2 = test_lemma(rng, 60, 44, 0.51, 0.01, 30)\n    a3 = test_lemma(rng, 60, 28, 0.58, 0.03, 30)\n    c = control_lemma(rng, 40, 28, 0.52, 0.02)")
rep("tot > 500","tot > 1000"); rep("125 crossed","240 crossed")
rep("annuli, {bad} violations","annuli of width at least 5, {bad} violations")
rep("s1 = recursion(35/12, 1e-3); s2 = recursion(35/12, 1e-3, J=90); s3 = recursion(1.9, 1e-3, J=90)",
    "s1 = recursion(35/12, 1e-7); s2 = recursion(35/12, 1e-7, J=90); s3 = recursion(1.9, 1e-7, J=150)")
# integrated test
i=s.index("def main():")
s=s[:i]+'''def crossed(op, I, O):
    seen = {z for z in I if z in op}; q = list(seen)
    while q:
        z = q.pop()
        if z in O: return True
        for y in nbrs(z):
            if y in op and y not in seen: seen.add(y); q.append(y)
    return False

def burnt_frame(rng, M, delta):
    """end to end run: a rooted semicircuit is planted at log 2 (the event Arm, J of the proof, forced), no mark enters D,
    then some fire burns it.  Returns (static event NC holds, some left limit after tau is crossed)."""
    from math import log
    tc = log(2); T = tc+delta
    x, y, H, D, I, O = rooted_domain(M)
    core = {z for z in D if any(in_cone60(z[0]-p[0], z[1]-p[1]) for p in (x, y)) or z[1] >= 5}
    cost = {z for z in core if rng.random() < 0.5}
    G = min_enh_path(core, core, cost, [x], {y})
    ev = []; om = set(G); g0 = {}
    for z in H:
        t = rng.expovariate(1)
        if z in om: g0[z] = tc*rng.random(); t = tc+rng.expovariate(1); ev.append((g0[z], 0, z))
        while t < T: ev.append((t, 0, z)); t += rng.expovariate(1)
    om |= {z for t, k, z in ev if t <= tc and z in D}
    sig = {z for t, k, z in ev if t > tc}
    chi = {x}; st = [x]
    while st:
        for t in nbrs(st.pop()):
            if t in om and t not in chi: chi.add(t); st.append(t)
    cb = chi | {t for z in chi for t in nbrs(z) if t in D}
    NC = not crossed((H - cb) | (sig & H), I, O)
    s = min(delta, 0.05)
    ev += [(tc+s*rng.random(), 1, (x[0], 0))]                       # trigger below x
    ev += [(tc+delta*rng.random(), 1, (a, 0)) for a in range(-2*M, 2*M) if rng.random() < delta]
    ev.sort(key=lambda e: e[0])
    eta = set(); tau = None; cross = False
    for t, k, z in ev:
        if tau is not None and not cross: cross = crossed(eta, I, O)
        if k == 0: eta.add(z); continue
        burn = {u for u in nbrs(z) if u in eta}; q = list(burn)
        while q:
            for u in nbrs(q.pop()):
                if u in eta and u not in burn: burn.add(u); q.append(u)
        if tau is None and burn & chi: tau = t
        eta -= burn
    assert tau is not None and tau <= tc+s
    return NC, cross or crossed(eta, I, O)

'''+s[i:]
j=s.index("    # CLAIM 5"); k=s.index("    print(f'time below")
s=s[:j]+'''    # CLAIM 5: after the burning no cluster joins the inside to the outside, end to end
    r5 = random.Random(5); R = [burnt_frame(r5, 16, 0.10) for _ in range(150)]
    Rb = [burnt_frame(r5, 16, 1.2) for _ in range(40)]
    nc = sum(a for a, _ in R); v = sum(a and b for a, b in R+Rb); big = sum(b for _, b in Rb)
    sep = all(4*8**j < 8**(j+1) for j in range(60))
    ok5 = nc > 20 and v == 0 and big > 0 and sep
    print(f'  burnt frame: static event NC in {nc} of {len(R)} runs with delta=0.10. Runs with NC and a later crossing: {v}')
    print(f'  negative control (delta=1.2, far too large): a crossing appears in {big} of {len(Rb)} runs. Scale windows disjoint: {sep}')
    print(f"CLAIM 5: {'PASS' if ok5 else 'FAIL'} (finite end-to-end runs. The corollary rests on proof.md)")

'''+s[k:]
open('verify.py','w').write(s)
E
python3 -I ../patch.py; time python3 -I verify.py > runs/v1.log 2>&1; tail -30 runs/v1.log
````

### TOOL RESULT  2026-12-30T12:15:09

````
real	0m45.138s
user	0m45.109s
sys	0m0.008s
arm test on painted sectors vovvov, vovovv, vovvvv, oovvov: [True, False, False, False]
  pathwise comparison: 150 forest-fire runs, 12111 left limits compared, 0 violations, whole cluster erased at once: True
  negative control (regrowth ignored): violated in 14 of 20 runs
CLAIM 1: PASS (finite tests of the comparison Lemma 5 and the exponent arithmetic. The theorem rests on proof.md)
  six-arm lemma: 240 crossed rooted clusters, 0 annuli of width at least 5, 0 violations, thickest annulus 0
  negative control (centres that are not passage sites): conclusion fails for 59 of 151
CLAIM 2: FAIL (random instances. The lemma rests on proof.md)
  dyadic inclusions for all i<j<=40: True. Model recursion with exponent 35/12: sup ratio below 2 up to 2^60 and 2^90: True
  negative control (exponent 1.9, below 2): recursion blows up: True
CLAIM 3: PASS (inclusions exact, recursion in a model with all constants 1. The theorem rests on proof.md)
  exact inclusions at n=256, 512: 78079 tests, 0 failures. Every crossing has a passage site: True
  negative control (balls of radius m/2): 768 failures
CLAIM 4: PASS (geometry of the bound. The probability estimate rests on proof.md)
  burnt frame: static event NC in 119 of 150 runs with delta=0.10. Runs with NC and a later crossing: 0
  negative control (delta=1.2, far too large): a crossing appears in 38 of 40 runs. Scale windows disjoint: True
CLAIM 5: PASS (finite end-to-end runs. The corollary rests on proof.md)
time below 600 s: True
````

### TOOL CALL Bash  2026-12-30T12:15:21

````
command:
cd /WORK/out; cat > ../patch2.py <<'E'
s=open('verify.py').read()
a="""        wall = {z for z in cb if rng.random() < 0.3}
        g0 = min_enh_path(H, H - wall, cb, I, O) or min_enh_path(H, H, cb, I, O)
"""
assert a in s
s=s.replace(a,"""        # (kept away from the tips x, y, where balls inside D are small)
        tip = {z for z in cb if z[1] < M//2}
        wall = tip | {z for z in cb if rng.random() < 0.15}
        g0 = min_enh_path(H, H - wall, cb, I, O) or min_enh_path(H, H - tip, cb, I, O)
        if g0 is None: continue
""")
open('verify.py','w').write(s)
E
python3 -I ../patch2.py
cat > ../dev.py <<'E'
import sys,random,time,importlib.util
sp=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v)
t=time.time();a=sys.argv
print(a[2:],v.test_lemma(random.Random(int(a[2])),int(a[3]),int(a[4]),float(a[5]),float(a[6]),30),round(time.time()-t,1))
E
(timeout 100 python3 -I ../dev.py verify.py 1 20 28 0.52 0.02 & timeout 100 python3 -I ../dev.py verify.py 2 10 44 0.51 0.01 & timeout 100 python3 -I ../dev.py verify.py 3 20 28 0.58 0.0 & timeout 100 python3 -I ../dev.py verify.py 4 20 28 0.50 0.0 & wait)
````

### TOOL RESULT  2026-12-30T12:15:27

````
['3', '20', '28', '0.58', '0.0'] (0, 0, 0, True) 1.9
['1', '20', '28', '0.52', '0.02'] (44, 0, 9, True) 2.3
['4', '20', '28', '0.50', '0.0'] (44, 0, 12, True) 2.4
['2', '10', '44', '0.51', '0.01'] (89, 0, 17, True) 5.8
````

## ASSISTANT  2026-12-30T12:15:32

The lemma tests are now meaningful, with annuli up to width 17 and no violations. I'm running the full checker while I write the proof.

### TOOL CALL Bash  2026-12-30T12:15:35

````
command:
cd /WORK/out; python3 -I - <<'E'
s=open('verify.py').read()
a=s.index("a1 = test_lemma("); b=s.index("    c = control_lemma(")
s=s[:a]+"a1 = test_lemma(rng, 160, 28, 0.51, 0.01, 30); a2 = test_lemma(rng, 90, 44, 0.51, 0.01, 30)\n    a3 = test_lemma(rng, 80, 28, 0.50, 0.0, 30)\n"+s[b:]
s=s.replace("240 crossed","330 crossed")
open('verify.py','w').write(s)
E
(time python3 -I verify.py) > runs/v2.log 2>&1 &
cd ..; cp probe_cone.cpp out/src/rooted_cone_probe.cpp; cp runs/probe.log out/runs/rooted_cone_probe.log; head -30 probe_cone.cpp; wait; tail -26 out/runs/v2.log; python3 -I /TOOLS/list_issues.py PC-91506
````

### TOOL RESULT  2026-12-30T12:16:59

````
// Static cone lemma probe. Critical site percolation on triangular lattice, half plane rows 1..n.
// Arm: apex x=(0,row1) joined to row n inside cone of half-opening a=60deg. D = cone half-opening 75deg.
// chi = cluster of x in D. Burn chi and its boundary in D. EVERYTHING else open (worst case). Sprinkle s,
// no sprinkle within distance m0 of x. Ask: open left-right path in the box (must cross the arm)?
#include <bits/stdc++.h>
using namespace std;
int main(int c,char**v){int n=atoi(v[1]);double s=atof(v[2]);int m0=atoi(v[3]);int want=atoi(v[4]);mt19937_64 g(atoi(v[5]));
 int W=5*n+20,o=3*n+10;auto id=[&](int i,int j){return (j-1)*W+(i+o);};
 int di[6]={1,-1,0,0,1,-1},dj[6]={0,0,1,-1,-1,1};double T60=tan(M_PI/3),T75=tan(5*M_PI/12);
 vector<char> w(W*n),D(W*n),C(W*n),st(W*n);vector<double>X(W*n),Y(W*n);
 for(int j=1;j<=n;j++)for(int i=-o;i<W-o;i++){int k=id(i,j);X[k]=i+(j-1)/2.0;Y[k]=(j-1)*sqrt(3)/2;D[k]=fabs(X[k])<=T75*Y[k]+0.6;C[k]=fabs(X[k])<=T60*Y[k]+0.6;}
 double L=2.0*n; // box |X|<=L
 long tries=0;int got=0,cross=0;vector<int>q;uniform_real_distribution<double>U;
 auto bfs=[&](auto ok){size_t h=0;while(h<q.size()){int k=q[h++];int j=k/W+1,i=k%W-o;for(int d=0;d<6;d++){int a=i+di[d],b=j+dj[d];if(b<1||b>n||a<-o||a>=W-o)continue;int z=id(a,b);if(fabs(X[z])>L||st[z]||!ok(z))continue;st[z]=1;q.push_back(z);}}};
 while(got<want){tries++; // lazy exploration for the arm
  fill(w.begin(),w.end(),2);auto oc=[&](int z){if(w[z]==2)w[z]=g()&1;return w[z]==1;};
  int x=id(0,1);if(!oc(x))continue;
  fill(st.begin(),st.end(),0);q={x};st[x]=1;bfs([&](int z){return C[z]&&oc(z);});
  bool top=false;for(int k:q)if(k/W+1==n)top=true;if(!top)continue;got++;
  fill(st.begin(),st.end(),0);q={x};st[x]=1;bfs([&](int z){return D[z]&&oc(z);});
  vector<char> ch=st,cl=st;for(int k:q){int j=k/W+1,i=k%W-o;for(int d=0;d<6;d++){int a=i+di[d],b=j+dj[d];if(b<1||b>n)continue;int z=id(a,b);if(D[z])cl[z]=1;}}
  for(int k=0;k<W*n;k++)if(cl[k]&&hypot(X[k],Y[k])>m0&&U(g)<s)cl[k]=0;
  fill(st.begin(),st.end(),0);q.clear();for(int k=0;k<W*n;k++)if(X[k]<-L+1&&X[k]>=-L&&!cl[k]){st[k]=1;q.push_back(k);}
  bfs([&](int z){return !cl[z];});for(int k:q)if(X[k]>L-1){cross++;break;}
 }
 printf("n=%d s=%.3f m0=%d P(arm)=%.4f P(crossed|arm)=%.4f +- %.4f\n",n,s,m0,got/(double)tries,cross/(double)got,sqrt(cross*(double)(got-cross)/got)/got);}
[1]+  Done                    ( time python3 -I verify.py ) > runs/v2.log 2>&1  (wd: /WORK/out)
(wd now: /WORK)
arm test on painted sectors vovvov, vovovv, vovvvv, oovvov: [True, False, False, False]
  pathwise comparison: 150 forest-fire runs, 12111 left limits compared, 0 violations, whole cluster erased at once: True
  negative control (regrowth ignored): violated in 14 of 20 runs
CLAIM 1: PASS (finite tests of the comparison Lemma 5 and the exponent arithmetic. The theorem rests on proof.md)
  six-arm lemma: 330 crossed rooted clusters, 1044 annuli of width at least 5, 0 violations, thickest annulus 18
  negative control (centres that are not passage sites): conclusion fails for 68 of 143
CLAIM 2: PASS (random instances. The lemma rests on proof.md)
  dyadic inclusions for all i<j<=40: True. Model recursion with exponent 35/12: sup ratio below 2 up to 2^60 and 2^90: True
  negative control (exponent 1.9, below 2): recursion blows up: True
CLAIM 3: PASS (inclusions exact, recursion in a model with all constants 1. The theorem rests on proof.md)
  exact inclusions at n=256, 512: 78079 tests, 0 failures. Every crossing has a passage site: True
  negative control (balls of radius m/2): 768 failures
CLAIM 4: PASS (geometry of the bound. The probability estimate rests on proof.md)
  burnt frame: static event NC in 119 of 150 runs with delta=0.10. Runs with NC and a later crossing: 0
  negative control (delta=1.2, far too large): a crossing appears in 38 of 40 runs. Scale windows disjoint: True
CLAIM 5: PASS (finite end-to-end runs. The corollary rests on proof.md)
time below 600 s: True

real	1m2
[... 59 more characters cut ...]
````

### TOOL CALL Write  2026-12-30T12:17:33

````
file_path:
/WORK/out/proof.md

content:
# No infinite cluster up to a universal time after log 2, with regrowth and boundary fires

## 0. Setting, statement, cited facts

**Lattice.** Sites are $a+be^{i\pi/3}$ with integers $a,b$. The forest is $H=\{b\ge 1\}$. The row $b=0$ carries the ignition clocks. A site $x$ in the row $b=1$ is called a lowest site. It has exactly two neighbours in the row $b=0$. Write $t_c=\log 2$. For an integer $r\ge 1$ let $B_r(w)=\{z:|z-w|<r\}$, so $B_1(w)=\{w\}$. For integers $1\le r\le R$ let $A(w;r,R)=B_R(w)\setminus B_r(w)$. Balls are taken in the full lattice. "Path" means a finite self-avoiding nearest-neighbour path.

**Process.** $\eta$ is any process as in the question (Graf, arXiv:1406.1992, Definition 4). $\eta_{t-}$ denotes the sitewise left limits. We use only these rules.

- (P1) $\eta_0=0$, and a site becomes occupied only at a ring of its growth clock. At a ring it is occupied.
- (P2) If an ignition site rings at $t$, then every component of $\eta_{t-}$ that contains a neighbour of it is vacant at $t$. Every infinite component of $\eta_{t-}$ is vacant at $t$.
- (P3) If a site is erased at $t$, then its component in $\eta_{t-}$ is infinite or is adjacent to an ignition site that rings at $t$. By (P2) the whole component is then erased at $t$.

Translation invariance is not used. Outside a null set no two clocks ring together, and each clock has finitely many rings in bounded time. A càdlàg path with values in $\{0,1\}$ has finitely many jumps in bounded time.

**Theorem 1.** There is a deterministic $\delta>0$ such that for every such process, almost surely, $|C_{t-}(v)|<\infty$ for all $v\in H$ and all $0<t\le\log 2+\delta$.

**Corollary 5.** With the same $\delta$, almost surely for every $v\in H$ there is $L<\infty$ with $C_{t-}(v)\subset B_L(v)$ for all $0<t\le \log 2+\delta$. The infinite-component rule is a.s. never used up to time $\log 2+\delta$. The same $\delta$ works when the ignition clocks have any rate $\zeta\in(0,\infty)$.

**Static configurations.** $\omega$ is the set of sites of $H$ whose growth clock rings in $[0,t_c]$. It is critical site percolation, density $1/2$. For $\delta>0$, $\sigma$ is the set of sites whose growth clock rings in $(t_c,t_c+\delta]$. It has density $1-e^{-\delta}$ and is independent of $\omega$. We identify sets and $0/1$ configurations. Where needed $\omega$ and $\sigma$ are extended to the full lattice by independent sites of the same densities.

**Arms.** For integers $1\le r$ and $R\ge r+2$, $\mathcal A_6(w;r,R)$ is the event that $A(w;r,R)$ contains six disjoint paths, each from a site adjacent to $B_r(w)$ to a site adjacent to $B_R(w)^c$, with cyclic colours vacant, occupied, vacant, vacant, occupied, vacant. For $R<r+2$ it is the sure event. Put $\pi_6(r,R)=P(\mathcal A_6(0;r,R))$ and $\pi_6(R)=\pi_6(1,R)$. If $r\le r'\le R'\le R$ then $\mathcal A_6(w;r,R)\subset\mathcal A_6(w;r',R')$.

For a lowest site $x$ and $0<\varphi<\pi/2$ let $K_\varphi(x)$ be the closed cone with apex $x$, vertical axis and half opening $\varphi$, that is $\mathrm{Im}(z-x)\ge|z-x|\cos\varphi$. We use $\varphi=60^\circ$ and $\varphi=75^\circ$. $\pi(r,R)$ is the probability that $\omega$ has an occupied crossing of $K_{60}(x)\cap A(x;r,R)$, and $\pi(R)$ is the probability that $x$ is connected in $\omega\cap K_{60}(x)\cap B_R(x)$ to a site adjacent to $B_R(x)^c$.

**Cited facts.** $C,c,\beta>0$ denote constants that do not depend on scales or positions. They may change from line to line.

- (F1) Russo-Seymour-Welsh bounds at density $1/2$, Harris' inequality, and duality on the triangular lattice (the Hex lemma): if a simply connected region of the lattice is bounded by four consecutive arcs, then either a vacant path joins the first and the third arc, or an occupied path joins the second and the fourth. The same holds for every partition of the sites into two classes.
- (F2) $\pi_6(r_1,r_2)\pi_6(r_2,r_3)\le C\pi_6(r_1,r_3)$ for $r_1<r_2<r_3$, $\pi_6(r,2R)\ge c\,\pi_6(r,R)$ and $\pi_6(r/2,R)\ge c\,\pi_6(r,R)$ (Nolin, arXiv:0711.4948, Propositions 16 and 17, quoted as (2.4) and (2.5) in arXiv:2210.05642).
- (F3) $\pi_6(r,R)\le C(r/R)^{2+\beta}$ for some $\beta>0$ (arXiv:2210.05642, (2.12), after colour switching). The exponent is $35/12$ (Smirnov and Werner, arXiv:math/0109120, Theorem 4).
- (F4) In cones: $\pi(r_1,r_2)\pi(r_2,r_3)\le C\pi(r_1,r_3)$, and $\pi(\cdot,\cdot)$ changes by at most a constant factor when a radius is changed by a bounded factor. $\pi(k)\le C\pi(n)/\pi(k,n)$ and $\sum_{k=1}^n\pi(k,n)^{-1}\le Cn$ (arXiv:2407.13652, (2.9), (2.10) and Lemma 2.1, where $60^\circ>30^\circ$ is used, the exponent being $1/2$). In particular $n\pi(n)\ge c$ and $\sum_{k\le n}\pi(k)\le Cn\pi(n)$.
- (F5) Let $v$ be a lowest site and $r\ge1$. The probability that an ignition neighbour of $v$ rings at some $t\le t_c$ at which the pure growth configuration (all sites that have rung before $t$) has an occupied path in $H$ from $v$ to distance $r$ is at most $Cr^{-25/24}$ (arXiv:2407.13652, Lemma 3.1, exponent $13/12-\varepsilon$ with $\varepsilon=1/24$. That paper places forest and ignition rows one row lower, which is only a shift).

## 1. A deterministic six-arm lemma

This section adapts Lemma 16(i) of Kiss, Manolescu and Sidoravicius (arXiv:1312.7004). It is reproved because we need it for a cluster rooted at the boundary in a general domain, and because we treat the defect differently.

**Setting (D).** $D\subset H$ is finite. $\chi$ is a connected component of $\omega\cap D$ that contains a site with a neighbour outside $D$. $\overline\chi$ is $\chi$ together with all sites of $D$ adjacent to $\chi$. The configuration $\tilde\omega$ on $H$ is $0$ on $\overline\chi$ and $1$ on $H\setminus\overline\chi$. $\sigma\subset H$ is arbitrary. $I,O\subset H$ are disjoint from $D$. $\gamma$ is a path from $I$ to $O$ in $\tilde\omega\vee\sigma$ with the least possible number of sites in $\overline\chi$. These sites are called passage sites. They satisfy $\sigma=1$.

**Defect event.** For integers $1\le m_1\le m_2$ let $\mathcal A_6^*(w;m_1,m_2)$ be the event that there is an integer $s\in[m_1,m_2]$ such that $\mathcal A_6(w;m_1,s)$ and $\mathcal A_6(w;s+2,m_2)$ both occur (each is the sure event when its annulus has width below 2). It depends only on $\omega$ in $A(w;m_1,m_2)$.

**Lemma 2.** In setting (D) let $B_{m_2}(w)\subset D$. If $B_{m_1}(w)$ contains a passage site and $A(w;m_1,m_2)$ contains none, then $\omega\in\mathcal A_6^*(w;m_1,m_2)$.

*Proof.* If $m_2<m_1+2$, take $s=m_2$. Let $m_2\ge m_1+2$ and write $A=B_{m_1}(w)$, $B=B_{m_2}(w)$, $S=B\setminus A$. No site of $A$ is adjacent to $B^c$. Call a path in $S$ a crossing if it starts at a site adjacent to $A$ and ends at a site adjacent to $B^c$.

*(a) Two crossings of $\gamma$.* Let $p\in A$ be a passage site. The path $\gamma$ starts and ends outside $D$, so outside $B$. Follow $\gamma$ from $p$ in both directions until it first leaves $B$, and in each direction keep the part after the last visit to $A$. This gives disjoint crossings $\gamma_1,\gamma_2$, and $p$ lies between them on $\gamma$. Add to each $\gamma_i$ the edge of $\gamma$ to $A$ and the edge of $\gamma$ to $B^c$. The two arcs, together with the filled sets $A$ and $B^c$, divide the plane into exactly two further regions. So $S\setminus(\gamma_1\cup\gamma_2)=S'\sqcup S''$, and no edge joins $S'$ to $S''$, since edges do not cross.

*(b) Sites of $\gamma$ in $S$ are not in $\overline\chi$.* Otherwise they would be passage sites in $S$.

*(c) A crossing in $\chi$.* The passage site $p$ is in $\overline\chi$, so it is in $\chi$ or has a neighbour in $\chi$. By hypothesis $\chi$ contains a site $x$ with a neighbour outside $D\supset B$, so $x$ is outside $B$ or adjacent to $B^c$. As $\chi$ is connected, it contains a path from $p$ or from a neighbour of $p$ to $x$. Its part after the last visit to $A$ and up to the first site adjacent to $B^c$ gives a crossing $\tau_1\subset\chi$. By (b) it avoids $\gamma_1\cup\gamma_2$, so it lies in one region, say $\tau_1\subset S''$.

*(d) A crossing of $S'$ in $\overline\chi$.* Suppose there is no crossing contained in $S'\cap\overline\chi$. By duality in the region $S'$ (classes $\overline\chi$ and its complement) there is a possibly empty path in $S'\setminus\overline\chi$ that joins a site adjacent to $\gamma_1$ to a site adjacent to $\gamma_2$ (if it is empty, a site of $\gamma_1$ is adjacent to a site of $\gamma_2$). Its sites have $\tilde\omega=1$. Replace the part of $\gamma$ between the two attachment points by this path. The new walk from $I$ to $O$ lies in $\tilde\omega\vee\sigma$, its passage sites are among those of $\gamma$, and $p$ is no longer used. A path extracted from it has fewer passage sites than $\gamma$. This contradicts the choice of $\gamma$. So there is a crossing $\rho=(\rho_0,\dots,\rho_l)$ in $S'\cap\overline\chi$.

*(e) An occupied crossing of $S'$ with at most two consecutive defects.* Let $W$ be a connected component of $\chi\cap S'$. As $\chi$ is connected and contains $\tau_1\not\subset S'$, some $z\in\chi\setminus S'$ is adjacent to $W$. By (b) $z\notin\gamma_1\cup\gamma_2$, and $z\notin S''$ by (a). So $z\in A\cup B^c$. Hence each such $W$ has a site adjacent to $A$ or a site adjacent to $B^c$. Give $\rho_i$ the label $a$ if $\rho_i$ is adjacent to $A$, or if it is in or adjacent to a component $W$ that has a site adjacent to $A$. Give it the label $b$ under the same condition with $B^c$. Every $\rho_i$ has a label. If $\rho_i\in\chi$, this is the statement about $W$. If $\rho_i\notin\chi$, it has a neighbour $z\in\chi$, and as above $z\in S'\cup A\cup B^c$, which gives a label in each case. $\rho_0$ has label $a$ and $\rho_l$ has label $b$. Let $i$ be the last index with label $a$. If $i=l$, then $\rho_i$ has both labels. If $i<l$, then $\rho_{i+1}$ has label $b$. So there is a walk from a site adjacent to $A$ to a site adjacent to $B^c$ inside $S'$ which uses sites of $\chi$ and at most the further sites $\rho_i,\rho_{i+1}$ in between. Removing loops in order gives a crossing $\tau_4\subset S'$ whose sites are all in $\chi$, except at most two sites $d,d'$, which are then consecutive.

*(f) Dropping one ring.* If $\tau_4$ has no defect put $s=m_2$. Otherwise let $s$ be the integer part of the smallest distance from $w$ to a defect. Then $m_1\le s<m_2$, and all defects have distance in $[s,s+2)$ from $w$, because $|d-d'|=1$. Hence $A(w;m_1,s)$ and $A(w;s+2,m_2)$ contain no defect. Let $(r,R)$ be $(m_1,s)$ or $(s+2,m_2)$, with $R\ge r+2$. The four disjoint crossings $\gamma_1,\tau_1,\gamma_2,\tau_4$ of $S$ have this cyclic order. Cut each at its first exit from $B_R(w)$ and then keep the part after its last visit to $B_r(w)$. This gives disjoint crossings $\gamma_1',\tau_1',\gamma_2',\tau_4'$ of $A(w;r,R)$. The cyclic order is the same, because disjoint crossings of an annulus have the same cyclic order at both ends, and the first cut keeps the starting points and the second keeps the end points. Moreover $\tau_1'\cup\tau_4'\subset\chi$.

Consider two cyclically consecutive crossings, one $\gamma'\in\{\gamma_1',\gamma_2'\}$ and one $\tau'\in\{\tau_1',\tau_4'\}$, and the region of $A(w;r,R)$ between them. If this region has no $\omega$-vacant crossing, then by duality an $\omega$-occupied path in the region, possibly empty, joins a site adjacent to $\tau'$ to a site adjacent to $\gamma'$. All its sites lie in $D$ and are connected to $\tau'\subset\chi$, so they are in $\chi$. Then a site of $\gamma'$ is adjacent to $\chi$, or in $\chi$, so it is in $\overline\chi$. This contradicts (b). So each of the four regions has an $\omega$-vacant crossing. Together with $\tau_1'$ and $\tau_4'$ these are six disjoint arms with cyclic colours vacant, occupied, vacant, vacant, occupied, vacant. $\square$

## 2. Stability of six arms with passage sites

This section follows the proof of Theorem 5.3 of van den Berg and Nolin (arXiv:2210.05642), for the event defined with $\mathcal A_6^*$.

**Definition.** For integers $1\le n_1\le n_2$, $\mathcal F(v;n_1,n_2)$ is the set of pairs $(\omega,\sigma)$ for which there is a set $Q\subset A(v;n_1,n_2)$ with $\sigma=1$ on $Q$ and the following property. For all sites $w$ and integers $1\le m_1\le m_2$ with $A(w;m_1,m_2)\subset A(v;n_1,n_2)\setminus Q$ and [$B_{m_1}(w)\supset B_{n_1}(v)$ or $B_{m_1}(w)\cap Q\ne\emptyset$], we have $\omega\in\mathcal A_6^*(w;m_1,m_2)$.

The event depends only on $\omega,\sigma$ in $A(v;n_1,n_2)$ and is increasing in $\sigma$. Two facts follow from the definition.

- (R1) If $n_1\le m_1\le m_2\le n_2$ then $\mathcal F(v;n_1,n_2)\subset\mathcal F(v;m_1,m_2)$. Use $Q'=Q\cap A(v;m_1,m_2)$. An annulus allowed for $Q'$ avoids $Q$, since it lies in $A(v;m_1,m_2)$. If its inner ball contains $B_{m_1}(v)$, it contains $B_{n_1}(v)$.
- (R2) If $\mathcal F(v;n_1,n_2)$ holds with $Q$, $w\in Q$ and $A(w;m_1,m_2)\subset A(v;n_1,n_2)$, then $\mathcal F(w;m_1,m_2)$ holds. Use $Q'=Q\cap A(w;m_1,m_2)$. If the inner ball of an annulus contains $B_{m_1}(w)$, it contains $w\in Q$.

**Theorem 3.** There are universal $d\in(0,1)$ and $C<\infty$ such that, if $\sigma$ has density at most $d$, then $P(\mathcal F(v;n_1,n_2))\le C\,(1+\log(n_2/n_1))\,\pi_6(n_1,n_2)$ for all $1\le n_1\le n_2$.

*Proof.* First, $P(\mathcal A_6^*(0;m_1,m_2))\le C(1+\log(m_2/m_1))\pi_6(m_1,m_2)$. Let $s$ be as in the definition and $2^k\le s<2^{k+1}$. Then $s+2\le2^{k+2}$, so $\mathcal A_6(0;m_1,2^k)$ (if $2^k>m_1$) and $\mathcal A_6(0;2^{k+2},m_2)$ (if $2^{k+2}<m_2$) occur. They are independent. By (F2) the product of their probabilities is at most $C\pi_6(m_1,m_2)$. There are at most $C(1+\log(m_2/m_1))$ values of $k$.

By (R1) and (F2) it is enough to treat $v=0$, $n_1=2^i$, $n_2=2^j$, $0\le i\le j$. Write $q(i,j)$ for the probability and $\pi_{i,j}=\pi_6(2^i,2^j)$. We show $q(i,j)\le C(1+j-i)\pi_{i,j}$ by induction on $j$, and for fixed $j$ on $j-i$. For $j-i\le8$ it holds with some $C=C_8$, because $\pi_{i,j}$ is then bounded below by (F1). Let $j-i\ge9$.

If $\mathcal F(0;2^i,2^j)$ holds with $Q$ and $Q\cap A(0;2^{i+3},2^{j-3})=\emptyset$, then $\mathcal A_6^*(0;2^{i+3},2^{j-3})$ holds. This has probability at most $c_0(1+j-i)\pi_{i,j}$.

Otherwise there are $k$ with $i+3\le k\le j-4$ and $w\in Q$ with $2^k\le|w|<2^{k+1}$. Then $\sigma_w=1$. The annulus $A(w;1,2^{k-1})$ lies in $\{2^{k-1}\le|z|<\tfrac52 2^k\}\subset A(0;2^i,2^j)$, so $\mathcal F(w;1,2^{k-1})$ holds by (R2). By (R1), $\mathcal F(0;2^i,2^{k-2})$ and $\mathcal F(0;2^{k+2},2^j)$ hold. The three events and $\{\sigma_w=1\}$ depend on disjoint sets of sites, so they are independent. All three pairs $(0,k-1)$, $(i,k-2)$, $(k+2,j)$ come earlier in the induction. There are at most $c_14^k$ sites $w$. So this case has probability at most
$$c_1d\sum_{k=i+3}^{j-4}4^kC^3\,k\,(k-1-i)(j-k-1)\,\pi_{0,k-1}\,\pi_{i,k-2}\,\pi_{k+2,j}
\le c_2C^3d\,(1+j-i)\,\pi_{i,j}\sum_{k\ge3}k^24^k2^{-(2+\beta)k}.$$
Here (F2) gives $\pi_{i,k-2}\pi_{k+2,j}\le C'\pi_{i,j}$ and (F3) gives $\pi_{0,k-1}\le C'2^{-(2+\beta)k}$. The last sum is finite. Hence $q(i,j)\le(c_0+c_3C^3d)(1+j-i)\pi_{i,j}$. Fix $C=\max(C_8,2c_0,1)$ and then $d\in(0,1)$ with $c_3C^2d\le1/2$. The induction closes. $\square$

From now on $d$ is this constant, and
$$\boxed{\ \delta:=-\log(1-d)>0.\ }$$
Then $\sigma$ has density exactly $d$. No other choice of $\delta$ is made below.

## 3. The rooted crossing bound

**Geometry.** Let $n$ be an integer and $\|z\|=\max(|\mathrm{Re}z|,\mathrm{Im}z)$. All $n$ below are at least a universal $n_0$, which is increased when needed. Let $X_n$ be the lowest sites $x$ with $|\mathrm{Re}x+2n|\le n/32$, and $Y_n$ the lowest sites $y$ with $|\mathrm{Re}y-2n|\le n/32$. For $x\in X_n,y\in Y_n$ define

- $D_x=K_{75}(x)\cap B_{n/4}(x)$, $D_y$ in the same way (radii $n/4$ and similar ones mean real radii in the obvious sense),
- $D_{\rm b}=\{z:\tfrac32n\le\|z\|\le\tfrac52n,\ \mathrm{Im}z\ge n/32\}$ and $D=D_x\cup D_y\cup D_{\rm b}$,
- $\mathrm{Bulk}=\{z:\tfrac74n\le\|z\|\le\tfrac94n,\ \mathrm{Im}z\ge n/16\}$,
- $I=\{z\in H:\|z\|<\tfrac32n\}$ and $O=\{z\in H:\|z\|>\tfrac52n\}$.

Then $D\subset\{\tfrac32n\le\|z\|\le\tfrac52n\}$, so $D$ is disjoint from $I$ and $O$. We use these inclusions.

- (G1) The only lowest sites in $D$ are $x$ and $y$. The cone $K_{75}(x)$ meets the row of $x$ only in $x$.
- (G2) If $u\in K_{60}(x)$ and $m=|u-x|<n/8$, then $B_{m/8}(u)\subset D_x$. The distance from $u$ to the complement of $K_{75}(x)$ is at least $m\sin15^\circ>m/4$, and $m+m/8<n/4$.
- (G3) If $u\in\mathrm{Bulk}$, then $B_{n/32}(u)\subset D_{\rm b}$.
- (G4) If $u\in K_{60}(x)$ and $n/8\le|u-x|<n/4$, then $u\in\mathrm{Bulk}$. The height is above $n/16$, it is below $n/4+1$, and $|\mathrm{Re}u+2n|\le n/32+(n/4)\sin60^\circ<n/4$.

**Events.** Let $\mathrm{Arm}(x)$ be the event that $x$ is connected in $\omega\cap K_{60}(x)\cap B_{n/4}(x)$ to a site adjacent to $B_{n/4}(x)^c$. By (F4) its probability is between $c\pi(n)$ and $C\pi(n)$. Let $J=J_{x,y}$ be the event that $\omega$ contains these three kinds of paths.

- In $K_{60}(x)\cap A(x;n/8,n/4)$, an occupied path that meets every path in $K_{60}(x)\cap B_{n/4}(x)$ from $B_{n/8}(x)$ to a site adjacent to $B_{n/4}(x)^c$. The same at $y$.
- A vertical occupied crossing of $\{|\mathrm{Re}(z-x)|\le n/32,\ n/9\le\mathrm{Im}z\le\tfrac{17}8n\}$, and the same at $y$.
- A horizontal occupied crossing of $\{|\mathrm{Re}z|\le\tfrac{17}8n,\ 1.9n\le\mathrm{Im}z\le2.1n\}$.

All these paths lie in Bulk (for the first kind by (G4)). The vertical crossing at $x$ starts within distance $n/8$ of $x$, since $1/81+1/1024<1/64$, and while it is within distance $n/4$ of $x$ it stays in $K_{60}(x)$. So it meets the first path at $x$. It also meets the horizontal crossing. Finitely many crossings of regions of bounded shape are involved, so $P(J)\ge c$ by (F1). All events are increasing in $\omega$, and $\mathrm{Arm}(x)$ and $\mathrm{Arm}(y)$ use disjoint sets of sites. By Harris' inequality
$$P(\mathrm{Arm}(x)\cap\mathrm{Arm}(y)\cap J)\ge c_J\,\pi(n)^2.\tag{3.1}$$
On this event there is an occupied path $\Gamma$ from $x$ to $y$ with
$$\Gamma\subset(K_{60}(x)\cap B_{n/8}(x))\cup(K_{60}(y)\cap B_{n/8}(y))\cup\mathrm{Bulk}\subset D.\tag{3.2}$$
Choose $\Gamma$ by a fixed rule. Let $\chi$ be the component of $x$ in $\omega\cap D$. Then $\Gamma\subset\chi$, and $x$ has a neighbour in the row $b=0$, outside $D$. So we are in setting (D) with $\tilde\omega=0$ on $\overline\chi$ and $\tilde\omega=1$ on the rest of $H$. Note that $\tilde\omega=1$ on all of $H\setminus D$.

Every path in $H$ from $I$ to $O$ contains a site of $\Gamma$. Close $\Gamma$ by a curve from $y$ to $x$ below the forest. This Jordan curve separates $I$ from $O$, because $\Gamma$ stays in the half frame $\{\tfrac32n\le\|z\|\le\tfrac52n\}$ and joins its left foot to its right foot. A lattice path that crosses it in $H$ shares a site with $\Gamma$, since edges do not cross.

Let $\mathrm{NC}$ be the event that $\tilde\omega\vee\sigma$ contains no path from $I$ to $O$. Whether it occurs depends only on $\omega$ and $\sigma$ in $D$.

**Proposition 4.** There are universal constants $m_0$, $n_0$ and $c_*>0$ such that for $n\ge n_0$, $x\in X_n$, $y\in Y_n$, with $S_0=\{\sigma=0$ on $D\cap(B_{m_0}(x)\cup B_{m_0}(y))\}$,
$$P(\mathrm{Arm}(x)\cap\mathrm{Arm}(y)\cap J\cap S_0\cap\mathrm{NC})\ge c_*\,\pi(n)^2 .$$
More precisely, let $\mathrm{Cr}$ be the event that $\mathrm{Arm}(x)$, $\mathrm{Arm}(y)$ and $J$ occur and $\mathrm{NC}$ fails. Then for some $\lambda>0$, for all $8\le m_0\le n/8$,
$$P(\mathrm{Cr}\mid S_0)\le C\,(m_0^{-\lambda}+n^{-\lambda})\,\pi(n)^2 .\tag{3.3}$$

*Proof.* Suppose $\mathrm{Cr}\cap S_0$ occurs. Let $\gamma$ be a path from $I$ to $O$ in $\tilde\omega\vee\sigma$ with the fewest passage sites. It contains a site $u\in\Gamma$. As $\Gamma\subset\chi$, $u$ is a passage site, so $\sigma_u=1$. By $S_0$, $|u-x|\ge m_0$ and $|u-y|\ge m_0$.

*Claim.* If $B_R(u)\subset D$ with an integer $R\ge1$, then $(\omega,\sigma)\in\mathcal F(u;1,R)$. Take for $Q$ the passage sites in $A(u;1,R)$. Let $A(w;m_1,m_2)$ be an annulus as in the definition of $\mathcal F$. If $m_2<m_1+2$ there is nothing to show. Otherwise $B_{m_2}(w)\subset B_R(u)$. For $z\in B_{m_1}(w)$, move from $z$ in a lattice direction and in the opposite one. The first sites at distance at least $m_1$ from $w$ have distance less than $m_1+1$, so they are in $A(w;m_1,m_2)\subset B_R(u)$, and $z$ lies on the segment between them. A Euclidean ball is convex. So $B_{m_2}(w)\subset D$. The inner ball $B_{m_1}(w)$ contains a passage site, namely $u$ if it contains $B_1(u)=\{u\}$, and otherwise a site of $Q$. The annulus contains no passage site. Lemma 2 gives $\omega\in\mathcal A_6^*(w;m_1,m_2)$, which is the claim.

By (3.2) one of three cases holds.

*Case 1.* $u\in K_{60}(x)$ and $m:=|u-x|\in[m_0,n/8)$. Put $R=\lfloor m/8\rfloor\ge1$. By (G2) and the claim $\mathcal F(u;1,R)$ occurs. It depends on sites whose distance from $x$ is in $[\tfrac78m,\tfrac98m]$. The event $\mathrm{Arm}(x)$ implies an occupied arm from $x$ in $K_{60}(x)\cap B_{m/2}(x)$ and an occupied crossing of $K_{60}(x)\cap A(x;2m,n/4)$. These two events, $\mathcal F(u;1,R)$ and $\mathrm{Arm}(y)$ use disjoint sites. By (F4), Theorem 3 and (F3),
$$P(\mathrm{Arm}(x)\cap\mathrm{Arm}(y)\cap\mathcal F(u;1,R))\le C\pi(m/2)\,\pi(2m,n/4)\,\pi(n)\,P(\mathcal F(u;1,R))\le C\pi(n)^2(1+\log m)\,m^{-2-\beta}.$$

*Case 2.* The same with $y$ in place of $x$.

*Case 3.* $u\in\mathrm{Bulk}$. Put $R=\lfloor n/32\rfloor$. By (G3) and the claim $\mathcal F(u;1,R)$ occurs. As $\mathrm{Im}u\ge n/16$, the ball $B_R(u)$ does not meet $B_{n/64}(x)$ or $B_{n/64}(y)$ for $n\ge n_0$. The arms of $x$ and $y$ to distance $n/64$ and $\mathcal F(u;1,R)$ are independent. The probability is at most $C\pi(n)^2(1+\log n)n^{-2-\beta}$.

The arm events do not depend on $\sigma$, $\mathcal F$ is increasing in $\sigma$ and $S_0$ is decreasing in $\sigma$. By Harris' inequality for $\sigma$ with $\omega$ fixed, conditioning on $S_0$ does not increase the three probabilities. Sum over $u$. There are at most $C4^k$ sites with $2^k\le|u-x|<2^{k+1}$ and at most $Cn^2$ sites in Bulk. This gives
$$P(\mathrm{Cr}\mid S_0)\le C\pi(n)^2\Big(\sum_{2^{k+1}\ge m_0}(1+k)2^{-\beta k}+(1+\log n)n^{-\beta}\Big),$$
which is (3.3) with any $\lambda<\beta$. Now choose $m_0$ and then $n_0$ so that the right side is at most $\tfrac12c_J\pi(n)^2$. Since $S_0$ is independent of $\omega$, (3.1) gives
$$P(\mathrm{Arm}(x)\cap\mathrm{Arm}(y)\cap J\cap S_0\cap\mathrm{NC})\ge P(S_0)\,(c_J-\tfrac12c_J)\,\pi(n)^2,$$
and $P(S_0)\ge(1-d)^{Cm_0^2}>0$. $\square$

*Remark.* The bound does not become small when $n$ grows, because the tips cost a constant factor. This is why the sites close to $x$ and $y$ are treated by $S_0$. The estimate is uniform in $n$, which is what the scale argument needs.

## 4. One scale

Let $\mathrm{Loc}_n=\{z:n\le\|z\|\le4n\}$ (rows $b\ge0$) and $0<s\le\delta$. For $x\in X_n,y\in Y_n$ and a constant $d_0\ge1$ let $N_{x,y}$ be the event that

- (i) no ignition site within distance $d_0$ of $x$ or $y$ rings in $[0,t_c]$, and
- (ii) there is no other ignition site $z\in\mathrm{Loc}_n$ that rings at a time $t\le t_c$ at which a pure growth path in $(H\cap\mathrm{Loc}_n)\setminus D$ joins a neighbour of $z$ to a site adjacent to $D$.

Let $T_x$ be the event that an ignition neighbour of $x$ rings in $(t_c,t_c+s]$, so $P(T_x)=1-e^{-2s}$. Put
$$E_{x,y}=\mathrm{Arm}(x)\cap\mathrm{Arm}(y)\cap J\cap S_0\cap\mathrm{NC}\cap N_{x,y}\cap T_x,\qquad E_n=\bigcup_{x\in X_n,\,y\in Y_n}E_{x,y}.$$

Let $G_n$ be the event that some ignition site $z$ rings at a time $t\le t_c$ at which a pure growth path joins a neighbour of $z$ to the half frame $\{z'\in H:\tfrac32n\le\|z'\|\le\tfrac52n\}$, where $|z|<n$, or $|z|>4n$, or the path leaves $\mathrm{Loc}_n$.

**Lemma 6.** (a) $P(G_n)\le Cn^{-1/24}$ for $n\ge n_0$. (b) For each $s\in(0,\delta]$ there is $c(s)>0$ with $P(E_n)\ge c(s)$ for all $n\ge n_0$, where $n_0$ does not depend on $s$. (c) $E_n$ depends only on the clocks of sites in $\mathrm{Loc}_n$. (d) On $E_{x,y}\setminus G_n$, and outside a null set, no site of $D$ is erased in $\eta$ during $[0,t_c]$.

*Proof.* (a) If $|z|\le4n$, a path as in the definition of $G_n$ reaches distance at least $n/4$ from its first site. For $|z|<n$ the half frame is at distance at least $n/2$ from $z$. For $n\le|z|\le4n$ the path contains a site of the half frame and a site with $\|\cdot\|<n$ or $\|\cdot\|>4n$, and these are at distance at least $n/2$. If $|z|>4n$ the path reaches distance at least $|z|-\tfrac52n-1\ge\tfrac14|z|$. By (F5) and a union bound $P(G_n)\le Cn\cdot n^{-25/24}+C\sum_{k>4n}k^{-25/24}\le Cn^{-1/24}$.

(b) *First moment.* $N_{x,y}$ depends on growth clocks outside $D$ and on ignition clocks up to $t_c$. $T_x$ depends on ignition clocks after $t_c$. The other events depend on growth clocks in $D$. So the three groups are independent. Parts (i) and (ii) use different ignition clocks, so they are independent of each other. $P(\text{(i)})\ge e^{-Cd_0t_c}$. For (ii), let $z$ be an ignition site with distances $k_x,k_y>d_0$ from $x$ and $y$. Its distance to $D_x$ is at least $k_x\cos75^\circ-2\ge k_x/5$ when $d_0$ is large, similarly for $D_y$, and its distance to $D_{\rm b}$ is at least $n/32$. So a path as in (ii) has reach at least $c\min(k_x,k_y,n)$ from its first site. By (F5) the probability that (ii) fails is at most $C\sum_{k\ge d_0}k^{-25/24}+Cn\cdot n^{-25/24}\le Cd_0^{-1/24}+Cn^{-1/24}$. This is at most $1/2$ for a fixed large $d_0$ and $n\ge n_0$. So $P(N_{x,y})\ge c$. With Proposition 4, $P(E_{x,y})\ge c\,(1-e^{-2s})\,\pi(n)^2$.

*Second moment.* Let $Z$ be the number of pairs $(x,y)$ for which $E_{x,y}$ occurs. Then $E Z\ge c(1-e^{-2s})\,n^2\pi(n)^2$. Moreover $E_{x,y}\cap E_{x',y'}\subset(\mathrm{Arm}(x)\cap\mathrm{Arm}(x'))\cap(\mathrm{Arm}(y)\cap\mathrm{Arm}(y'))$, and the two brackets are independent. For $k=|x-x'|\ge1$, which is at most $n/16$, the arms of $x$ and $x'$ imply arms from $x$ and from $x'$ to distance $k/2$ and a crossing of $K_{60}(x)\cap A(x;2k,n/4)$. These use disjoint sites. For $k=1$ and $k=2$ the first two arms only say that $x$ and $x'$ are occupied. So
$$P(\mathrm{Arm}(x)\cap\mathrm{Arm}(x'))\le C\pi(k)^2\pi(2k,n/4)\le C\pi(k)\pi(n).$$
Summing over $x,x'\in X_n$ and using (F4), $\sum_{x,x'}P(\mathrm{Arm}(x)\cap\mathrm{Arm}(x'))\le Cn\pi(n)\big(1+\sum_{k\le n}\pi(k)\big)\le C(n\pi(n))^2$. Hence $E Z^2\le C(n\pi(n))^4$, and $P(E_n)=P(Z>0)\ge(EZ)^2/E Z^2\ge c(1-e^{-2s})^2=:c(s)$.

(c) $D\subset\mathrm{Loc}_n$, and the ignition sites within $d_0$ of $x$ or $y$ are in $\mathrm{Loc}_n$ for $n\ge n_0$. The rest is in the definitions.

(d) By (P1) the occupied sites of $\eta_{t-}$ are contained in the pure growth configuration at $t-$. For $t\le t_c$ the latter is contained in $\omega$, which a.s. has no infinite component. So up to $t_c$ a site is erased only by an ignition. Suppose a site $w\in D$ is erased at $t\le t_c$. Then some ignition site $z$ rings at $t$, and a pure growth path joins a neighbour $v$ of $z$ to $w$. Stop this path at its first site in $D$. If $v\in D$, then $v\in\{x,y\}$ by (G1), so $z$ is within distance $1\le d_0$ of $x$ or $y$, against (i). Otherwise the part before $D$ is a path in $H\setminus D$ from $v$ to a site adjacent to $D$. If $z\in\mathrm{Loc}_n$ and this part stays in $\mathrm{Loc}_n$, then (i) or (ii) fails. If not, the path up to its first site in $D$ shows that $G_n$ occurs, since $D$ is in the half frame. $\square$

## 5. The burnt semicircuit blocks until $t_c+\delta$

**Lemma 7.** Outside a null set the following holds on $E_{x,y}\setminus G_n$. There is a time $\tau\in(t_c,t_c+s]$ such that $\eta_{t-}\le\tilde\omega\vee\sigma$ on $H$ for all $t\in(\tau,t_c+\delta]$. In particular $\eta_{t-}$ contains no path from $I$ to $O$ for these $t$.

*Proof.* Every site of $\chi$ is in $\omega\cap D$, so it rang by $t_c$. By Lemma 6(d) it was not erased by $t_c$. So $\chi$ is fully occupied at $t_c$. Let $\tau$ be the first time after $t_c$ at which a site of $\chi$ is erased. It exists and $\tau\le t_c+s$. Indeed, by $T_x$ an ignition neighbour of $x$ rings at some $t'\in(t_c,t_c+s]$. If no site of $\chi$ is erased in $(t_c,t')$, then $x$ is occupied at $t'-$ and (P2) erases it at $t'$. As $\chi$ is finite, the minimum is attained.

At $\tau-$ all sites of $\chi$ are occupied. As $\chi$ is connected, it lies in one component of $\eta_{\tau-}$. One of its sites is erased at $\tau$, so by (P3) the whole component is erased, and all of $\chi$ is vacant at $\tau$. This holds for a fire from any ignition site, near or far, and also for the infinite-component rule.

Let $t\in(\tau,t_c+\delta]$ and let $u$ be occupied in $\eta_{t-}$. If $u\in\chi$, then $u$ was vacant at $\tau$, so by (P1) its clock rang in $(\tau,t)$ and $\sigma_u=1$. If $u\in\overline\chi\setminus\chi$, then $u\in D$ is adjacent to $\chi$ and not in $\chi$, so $\omega_u=0$. Its clock did not ring by $t_c$. So it rang in $(t_c,t)$ and $\sigma_u=1$. If $u\notin\overline\chi$, then $\tilde\omega_u=1$. This proves the comparison. The last statement follows from $\mathrm{NC}$. $\square$

## 6. Proof of Theorem 1 and Corollary 5

Fix $v\in H$ and $\varepsilon>0$. Constants are chosen in the order $k,K,s,n_1,M$.

1. Let $v\in B_k(0)$. By (F1) there is $K$ such that, with probability at least $1-\varepsilon/4$, $\omega$ has a vacant path in $H\cap A(0;k,K)$ that separates $v$ from all sites of $H$ outside $B_K(0)$.
2. Choose $s\in(0,\delta]$ such that with probability at least $1-\varepsilon/4$ no site of $H\cap B_K(0)$ rings in $(t_c,t_c+s]$.
3. Let $n_j=8^jn_1$ for $j\ge1$ with $n_1\ge\max(n_0,K)$ so large that $\sum_{j\ge1}P(G_{n_j})\le\varepsilon/4$. This is possible by Lemma 6(a).
4. The sets $\mathrm{Loc}_{n_j}$ are disjoint, so by Lemma 6(b) and (c) the events $E_{n_j}$ are independent with probability at least $c(s)$. Choose $M$ with $(1-c(s))^M\le\varepsilon/4$.

With probability at least $1-\varepsilon$ the events of steps 1 and 2 occur, no $G_{n_j}$ with $j\le M$ occurs, and $E_{x,y}$ occurs for some pair $(x,y)$ at some scale $n=n_j$, $j\le M$. Assume this, outside the null sets used before. Let $\tau$ be as in Lemma 7.

- $0<t\le t_c+s$. Sites of the vacant path of step 1 did not ring by $t_c$, and by step 2 they do not ring in $(t_c,t_c+s]$. By (P1) they are vacant at $t-$. So $C_{t-}(v)\subset B_K(0)$.
- $\tau<t\le t_c+\delta$. As $|v|<k\le K\le n$, we have $v\in I$. By Lemma 7 no path in $\eta_{t-}$ joins $I$ to $O$. So $C_{t-}(v)\subset H\setminus O$, a finite set.

As $\tau\le t_c+s$, these cases cover all $t\in(0,t_c+\delta]$. In both cases $C_{t-}(v)$ is contained in one finite set that does not depend on $t$. So with probability at least $1-\varepsilon$ the sets $C_{t-}(v)$, $0<t\le t_c+\delta$, are all contained in one ball $B_L(v)$ with $L<\infty$. Let $\varepsilon\to0$ and take the intersection over the countably many $v$. This proves Theorem 1 and the first statement of Corollary 5. The number $\delta$ was fixed after Theorem 3 and depends neither on the process nor on $v$ or $\varepsilon$.

The infinite-component rule acts at $t$ only if some $C_{t-}(v)$ is infinite. So a.s. it never acts up to $t_c+\delta$. For ignition rate $\zeta\in(0,\infty)$, (F5) holds with $C$ depending on $\zeta$, and $P(T_x)=1-e^{-2\zeta s}$. The constants $d_0,n_0,c(s)$ and $P(N_{x,y})$ may then depend on $\zeta$. Theorem 3 and Proposition 4 involve no ignition clock, except that $n_0$ is increased, so $d$ and $\delta$ do not change. $\square$

**Consequence.** Graf (arXiv:1406.1992, after Definition 4) states that extended processes exist. Restricted to $[0,t_c+\delta]$ such a process a.s. obeys the boundary-ignition rules alone. So a forest-fire process with regrowth and without the infinite-component rule exists on this longer interval. Uniqueness in law is not claimed.

## 7. What is new and what is not

- Known: the scheme of Section 6, the marks, the second moment over cone sites, and the theorem without regrowth (arXiv:2407.13652, Theorem 1.4 and its proof). Known: six arms with passage sites in the bulk (arXiv:1312.7004, Lemma 16 and Theorem 4, and arXiv:2210.05642, Theorems 5.3 and 5.7).
- New: Proposition 4, the bound for crossings through a burnt cluster that is rooted at the real line by two critical arms, uniformly in the scale and relative to the probability of the arms. New: Theorem 1 and Corollary 5 for the process with regrowth, which arXiv:2407.13652 states as a belief.
- Not given: a numerical value of $\delta$, and any statement for times beyond $\log2+\delta$.

````

### TOOL RESULT  2026-12-30T12:17:33

````
File created successfully at: /WORK/out/proof.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-30T12:18:13

````
command:
cd /WORK; python3 -I - <<'E'
p='out/proof.md';s=open(p).read()
a="Its part after the last visit to $A$ and up to the first site adjacent to $B^c$ gives a crossing $\\tau_1\\subset\\chi$."
assert a in s
s=s.replace(a,"Cut this path at its first site adjacent to $B^c$ (up to there it stays in $B$), and then keep the part after its last visit to $A$. If it never visits $A$, it starts at a neighbour of $p$, which is adjacent to $A$. This gives a crossing $\\tau_1\\subset\\chi$.")
open(p,'w').write(s)
p='out/verify.py';s=open(p).read()
s=s.replace("comparison Lemma 5","comparison Lemma 7").replace("pathwise comparison (Lemma 5)","pathwise comparison (Lemma 7)").replace("ball inclusions used in Lemma 3 and Proposition 4","ball inclusions (G1), (G2), (G4) used in Proposition 4").replace("# ---------------------------------------------------------------- deterministic lemma","# ---------------------------------------------------------------- deterministic lemma (Lemma 2)").replace("stability induction (Theorem 2)","stability induction (Theorem 3)").replace("The theorem rests on proof.md)\")\n\n    # CLAIM 4","Theorem 3 rests on proof.md)\")\n\n    # CLAIM 4")
open(p,'w').write(s)
E
cd out; T=/TOOLS
(python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > runs/exit.txt) &
(timeout 100 python3 -I $T/list_citing.py 2407.13652 --grep recover,forest,fire > ../runs/cite1.log 2>&1) &
(timeout 100 python3 -I $T/list_citing.py 2210.05642 --grep recover,forest,fire > ../runs/cite2.log 2>&1) &
(timeout 100 python3 -I $T/list_issues.py PC-91506 --comments 14685 > ../runs/iss.log 2>&1) &
wait; cat runs/exit.txt; grep -c PASS check_output.txt; for f in cite1 cite2 iss; do echo "== $f"; tail -12 ../runs/$f.log | cut -c1-300; done
/TOOLS/python3 --version; date -u
````

### TOOL CALL WebSearch  2026-12-30T12:18:14

````
query:
van den Berg Nolin forest fires recoveries upper half-plane "infinite cluster" universal time six-arm passage sites cone sites near the real line proof

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T12:18:15

````
query:
doctoral thesis two-dimensional forest fire process boundary ignitions regrowth self-destructive percolation half-plane recoveries 2025 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T12:18:16

````
query:
github.io OR zenodo Graf forest-fire model half-plane infinite clusters destruction after critical time proof regrowth boundary ignition percolation

mode:
standard
````

### TOOL RESULT  2026-12-30T12:19:36

````
[1]   Done                    ( python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > runs/exit.txt )
[2]   Done                    ( timeout 100 python3 -I $T/list_citing.py 2407.13652 --grep recover,forest,fire > ../runs/cite1.log 2>&1 )
[3]-  Done                    ( timeout 100 python3 -I $T/list_citing.py 2210.05642 --grep recover,forest,fire > ../runs/cite2.log 2>&1 )
[4]+  Done                    ( timeout 100 python3 -I $T/list_issues.py PC-91506 --comments 14685 > ../runs/iss.log 2>&1 )
exit 0
5
== cite1
== public issues that name 2407.13652: 0
== papers that cite 2407.13652: FAILED, use a web search for the title instead
== cite2
== public issues that name 2210.05642: 0
== papers that cite 2210.05642: FAILED, use a web search for the title instead
== iss
0 issue(s) name PC-91506
Python 3.12.9
Wed Dec 30 12:19:36 UTC 2026
````

### TOOL RESULT  2026-12-30T12:19:41

````
Web search results for query: "doctoral thesis two-dimensional forest fire process boundary ignitions regrowth self-destructive percolation half-plane recoveries 2025 2026"

Links: [{"title":"ir.cwi.nl","url":"https://ir.cwi.nl/pub/34765/34765.pdf"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2407.13652"},{"title":"1 Introduction","url":"https://link.springer.com/article/10.1007/s00440-025-01407-3"},{"title":"Mathematics > Probability","url":"https://pdf.arxiv.org/abs/2407.13652"},{"title":"Two-dimensional forest fires with boundary ignitions","url":"https://arxiv.org/html/2407.13652v1"},{"title":"Two-dimensional forest fires with boundary ignitions","url":"https://arxiv.org/pdf/2407.13652"},{"title":"ir.cwi.nl","url":"https://ir.cwi.nl/pub/35753"},{"title":"ir.cwi.nl","url":"https://ir.cwi.nl/pub/34765/"},{"title":"Graf Robert","url":"https://edoc.ub.uni-muenchen.de/17780/1/Graf_Robert.pdf"},{"title":"www.maths.tcd.ie","url":"https://www.maths.tcd.ie/EMIS/journals/EJP-ECP/article/download/2625/2396.pdf"}]

The search turned up a likely match for the thesis, plus a 2025 paper on the same topic. I found no 2026 items.

- **Doctoral thesis:** The LMU Munich document by Robert Graf appears to be the thesis you're after. Its table of contents covers self-destructive percolation and a forest-fire model on the upper half-plane. Its chapters examine how destruction spreads from the boundary before and after the critical time. The search returned only the table of contents and introduction, so I could not confirm the thesis date or its full results.
- **Related 2025 paper:** Van den Berg and Nolin's "Two-dimensional forest fires with boundary ignitions" was published in *Probability Theory and Related Fields* in 2025 (doi 10.1007/s00440-025-01407-3). It studies fires that ignite along the forest boundary rather than in the bulk. It proves that, without recoveries, the chance the centre of a box burns goes to zero as the box grows. It also shows that, on the upper half-plane, no infinite occupied cluster forms.
- **Background:** Graf's 2014 *Electronic Journal of Probability* article sets out the half-plane model, which the 2025 paper builds on.


````

### TOOL RESULT  2026-12-30T12:19:42

````
Web search results for query: "van den Berg Nolin forest fires recoveries upper half-plane "infinite cluster" universal time six-arm passage sites cone sites near the real line proof"

Links: [{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1810.08181"},{"title":"ir.cwi.nl","url":"https://ir.cwi.nl/pub/36233"},{"title":"A 2D forest fire process beyond the critical time","url":"https://arxiv.org/pdf/2210.05642"},{"title":"ir.cwi.nl","url":"https://ir.cwi.nl/pub/34765/34765.pdf"},{"title":"A 2D forest fire process beyond the critical time","url":"https://ar5iv.labs.arxiv.org/html/2210.05642"},{"title":"imsarchives.nus.edu.sg","url":"https://imsarchives.nus.edu.sg/oldwww2/events/2019/prob/files/nolin.pdf"},{"title":"Near-critical percolation with heavy-tailed impurities,","url":"https://ar5iv.arxiv.org/html/1810.08181"},{"title":"Percolation of discrete GFF in dimension two II. Connectivity properties of two-sided level sets","url":"https://arxiv.org/pdf/2409.16273"},{"title":"arxiv.org","url":"https://arxiv.org/abs/math/0412488"},{"title":"Seven-dimensional forest fires","url":"https://arxiv.org/pdf/1302.6872"}]

The search turned up the relevant van den Berg–Nolin papers but not a full proof of the specific claims in your query.

- **Boundary-ignition paper (2019–2020s):** Their "Two-dimensional forest fires with boundary ignitions" studies a variant where fires start at the forest boundary, and it also discusses the recovery case and what it implies for a process Graf studied. In the classical Drossel-Schwabl forest fire process, vertices of a lattice become occupied at rate 1, and they are hit by lightning at some tiny rate ζ > 0; this paper changes that setup.
- **"A 2D forest fire process beyond the critical time" (arXiv 2210.05642):** This is the paper most relevant to "universal time" and the infinite-cluster question. Its authors are van den Berg and Nolin, and it deals with the time t_c, the time at which an infinite cluster "starts to form" in the birth process. Its stated mechanism is that fire lanes, whose total density is negligible (as N→∞), but which nevertheless are sufficiently robust with respect to recoveries. Its table of contents includes a section on six-arm events with passage sites and a section titled "Robustness through recoveries."
- **Near-critical percolation with heavy-tailed impurities (arXiv 1810.08181):** This paper is about the forest fire models and frozen percolation. One source describes an "exotic" six-arm event whose convoluted definition was introduced by van den Berg and Nolin to support an induction argument. That source is a survey-style reference, so check the original for the exact definition.
- **Passage-site chains:** A review of related work (arXiv 2409.16273) says that for an occupied vertical crossing to appear after recoveries, a chain of passage sites must be occupied, and that the probability of this vanishes as N grows.

I did not find a source that states the "cone sites near the real line" result or gives its proof. For those details, the 2210.05642 paper (sections on six-arm events with passage sites and on recoveries) is the place to look.


````

### TOOL RESULT  2026-12-30T12:19:42

````
Web search results for query: "github.io OR zenodo Graf forest-fire model half-plane infinite clusters destruction after critical time proof regrowth boundary ignition percolation"

Links: [{"title":"www.maths.tcd.ie","url":"https://www.maths.tcd.ie/EMIS/journals/EJP-ECP/article/download/2625/2396.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1406.1992"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1406.1992"},{"title":"Graf Robert","url":"https://edoc.ub.uni-muenchen.de/17780/1/Graf_Robert.pdf"},{"title":"projecteuclid.org","url":"https://projecteuclid.org/euclid.ejp/1465065650"},{"title":"Critical heights of destruction for a forest-fire model on the half-plane","url":"https://ar5iv.labs.arxiv.org/html/1406.1992"},{"title":"epub.ub.uni-muenchen.de","url":"https://epub.ub.uni-muenchen.de/47417/"},{"title":"A forest-fire model on the upper half-plane","url":"https://www.maths.tcd.ie/EMIS/journals/EJP-ECP/article/view/2625.html"},{"title":"1 Introduction","url":"https://link.springer.com/article/10.1007/s00440-025-01407-3"},{"title":"ir.cwi.nl","url":"https://ir.cwi.nl/pub/34765/34765.pdf"}]

I ran one search. It found the Graf papers on the half-plane forest-fire model, but no GitHub Pages or Zenodo hits, and nothing on regrowth after destruction specifically.

- **Graf, "A forest-fire model on the upper half-plane" (EJP, 2014):** Graf builds the model as a limit of finite boxes and identifies a critical time where the destruction effect moves from near the boundary to the whole half-plane. Before t_c only sites close to the boundary have been affected by destruction, whereas after t_c sites across the entire half-plane have been affected. The critical time corresponds to the site-percolation threshold via 1 - e^{-t_c} = p_c.
- **Graf, "Critical heights of destruction" (arXiv:1406.1992):** This paper works at the critical time itself. Its abstract says that a.s. only finitely many sites in the cone have been affected by destruction. The proof relies on site-percolation critical exponents that are currently only known for the triangular lattice.
- **Boundary ignition (Springer, Probability Theory and Related Fields, 2025):** This paper treats ignitions along the real line in the upper half-plane. It also allows the burning rate to be infinite, so that occupied clusters burn as soon as they touch the boundary.

The results are for the triangular lattice and the critical time, so they may not cover your exact setting. Searching for the Springer paper's authors or the 2025 arXiv version would be the next step if you need the ignition and recovery results.


````

## ASSISTANT  2026-12-30T12:19:47

The citing tool failed for both papers, so I'll query the citation indexes directly. I'll also check whether the journal version of the closest paper says more about recoveries than the arXiv text.

### TOOL CALL Bash  2026-12-30T12:19:53

````
command:
cd /WORK; mkdir -p dl/final; UA="Mozilla/5.0 (compatible; generic-research-client)"
for id in 2407.13652 2210.05642 1406.1992; do (curl -s -m 40 -A "$UA" "https://api.semanticscholar.org/graph/v1/paper/arXiv:$id/citations?fields=title,year,externalIds&limit=100" -o dl/final/s2_$id.json; curl -s -m 40 -A "$UA" "https://api.openalex.org/works/doi:10.48550/arXiv.$id?select=id,title,cited_by_count" -o dl/final/oa_$id.json) & done
curl -s -m 40 -A "$UA" "https://api.openalex.org/works/doi:10.1007/s00440-025-01407-3?select=id,title,cited_by_count" -o dl/final/oa_j.json &
curl -sL -m 60 -A "$UA" https://link.springer.com/article/10.1007/s00440-025-01407-3 -o dl/final/springer.html &
curl -sL -m 60 -A "$UA" https://ir.cwi.nl/pub/35753 -o dl/final/cwi.html &
curl -sL -m 60 -A "$UA" "http://export.arxiv.org/api/query?search_query=abs:%22forest+fire%22+AND+cat:math.PR&sortBy=submittedDate&sortOrder=descending&max_results=25" -o dl/final/ax.xml & wait
python3 -I - dl/final <<'E'
import json,sys,re,glob
d=sys.argv[1]
for f in sorted(glob.glob(d+'/s2_*.json')):
    try:
        j=json.load(open(f)); L=j.get('data',[]); print(f[-20:],len(L),str(j)[:80] if not L else '')
        for c in L: print('   ',c['citingPaper'].get('year'),c['citingPaper']['title'][:110])
    except Exception as e: print(f,e)
for f in sorted(glob.glob(d+'/oa_*.json')): print(f[-18:],open(f).read()[:200])
x=open(d+'/ax.xml').read(); print([re.sub(r'\s+',' ',t)[:90] for t in re.findall(r'<title>(.*?)</title>',x,re.S)][:26])
t=re.sub(r'<[^>]+>',' ',open(d+'/springer.html',errors='ignore').read()); print(len(t)); 
for m in list(re.finditer(r'with recoveries',t))[:14]: print('--',re.sub(r'\s+',' ',t[max(0,m.start()-160):m.end()+200]))
c=open(d+'/cwi.html',errors='ignore').read(); print(re.findall(r'href="([^"]+pdf)"',c)[:5])
E
````

### TOOL RESULT  2026-12-30T12:19:55

````
[1]   Done                    ( curl -s -m 40 -A "$UA" "https://api.semanticscholar.org/graph/v1/paper/arXiv:$id/citations?fields=title,year,externalIds&limit=100" -o dl/final/s2_$id.json; curl -s -m 40 -A "$UA" "https://api.openalex.org/works/doi:10.48550/arXiv.$id?select=id,title,cited_by_count" -o dl/final/oa_$id.json )
[2]   Done                    ( curl -s -m 40 -A "$UA" "https://api.semanticscholar.org/graph/v1/paper/arXiv:$id/citations?fields=title,year,externalIds&limit=100" -o dl/final/s2_$id.json; curl -s -m 40 -A "$UA" "https://api.openalex.org/works/doi:10.48550/arXiv.$id?select=id,title,cited_by_count" -o dl/final/oa_$id.json )
[3]   Done                    ( curl -s -m 40 -A "$UA" "https://api.semanticscholar.org/graph/v1/paper/arXiv:$id/citations?fields=title,year,externalIds&limit=100" -o dl/final/s2_$id.json; curl -s -m 40 -A "$UA" "https://api.openalex.org/works/doi:10.48550/arXiv.$id?select=id,title,cited_by_count" -o dl/final/oa_$id.json )
[4]   Done                    curl -s -m 40 -A "$UA" "https://api.openalex.org/works/doi:10.1007/s00440-025-01407-3?select=id,title,cited_by_count" -o dl/final/oa_j.json
[5]   Done                    curl -sL -m 60 -A "$UA" https://link.springer.com/article/10.1007/s00440-025-01407-3 -o dl/final/springer.html
[6]-  Done                    curl -sL -m 60 -A "$UA" https://ir.cwi.nl/pub/35753 -o dl/final/cwi.html
[7]+  Done                    curl -sL -m 60 -A "$UA" "http://export.arxiv.org/api/query?search_query=abs:%22forest+fire%22+AND+cat:math.PR&sortBy=submittedDate&sortOrder=descending&max_results=25" -o dl/final/ax.xml
al/s2_1406.1992.json 0 {'message': 'Too Many Requests. Please wait and try again or apply for a key for
l/s2_2210.05642.json 2 
    2024 Percolation of discrete GFF in dimension two I. Arm events in the random walk loop soup
    2024 Two-dimensional forest fires with boundary ignitions
l/s2_2407.13652.json 0 {'message': 'Too Many Requests. Please wait and try again or apply for a key for
/oa_1406.1992.json {"id":"https://openalex.org/W224140064","title":"Critical heights of destruction for a forest-fire model on the half-plane","cited_by_count":4}

oa_2210.05642.json {"id":"https://openalex.org/W4305039043","title":"A 2D forest fire process beyond the critical time","cited_by_count":5}

oa_2407.13652.json {"id":"https://openalex.org/W4415766065","title":"Two-dimensional forest fires with boundary ignitions","cited_by_count":0}

dl/final/oa_j.json {"id":"https://openalex.org/W4415766065","title":"Two-dimensional forest fires with boundary ignitions","cited_by_count":0}

['arXiv Query: search_query=abs:"forest fire" AND cat:math.PR&amp;id_list=&amp;start=0&amp;m', 'Controlling avalanche sizes in the Abelian sandpile model', 'Optimal local interventions in the two-dimensional Abelian sandpile model', 'A Probabilistic Model for Forest Fires', 'Forest Fire Model on $\\mathbb{Z}_{+}$ with Delays', 'Two-dimensional forest fires with boundary ignitions', 'Forest fire spreading: a nonlinear stochastic model continuous in space and time', 'A 2D forest fire process beyond the critical time', 'Near-critical avalanches in 2D frozen percolation and forest fires', 'Well-posedness of the mean field forest fire age evolution equation', 'Generalizations of forest fires with ignition at origin', 'Coexistence for a population model with forest fire epidemics', 'Age evolution in the mean field forest fire model via multitype branching processes', 'Near-critical percolation with heavy-tailed impurities, forest fires and frozen percolatio', 'Steady state clusters and the Rath-Toth mean field forest fire model', 'Rigid representations of the multiplicative coalescent with linear deletion', 'Two-dimensional volume-frozen percolation: deconcentration and prevalence of mesoscopic cl', 'Asymptotics of one dimensional forest fire process with non instantaneous propagation', 'Critical heights of destruction for a forest-fire model on the half-plane', 'Cluster growth in the dynamica
[... 508 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T12:20:01

````
command:
cd /WORK/dl/final; UA="Mozilla/5.0 (compatible; generic-research-client)"
curl -sL -m 80 -A "$UA" https://ir.cwi.nl/pub/35753/35753.pdf -o j.pdf & for w in W224140064 W4305039043; do curl -s -m 40 -A "$UA" "https://api.openalex.org/works?filter=cites:$w&select=title,publication_year&per-page=50" -o c_$w.json & done
(sleep 8; curl -s -m 40 -A "$UA" "https://api.semanticscholar.org/graph/v1/paper/arXiv:2407.13652/citations?fields=title,year&limit=100" -o s2b.json) & wait
head -c 300 s2b.json; echo; python3 -I -c "
import json,sys
for f in sys.argv[1:]:
  for r in json.load(open(f))['results']: print(f,r['publication_year'],r['title'][:110])" c_*.json
file j.pdf | cut -c1-80; pdftotext j.pdf j.txt 2>/dev/null; wc -l j.txt; grep -n -i "recoveries" j.txt | head -40 | cut -c1-200; grep -n -i -A12 "Received\|future work" j.txt | head -40
````

### TOOL RESULT  2026-12-30T12:20:09

````
[1]   Done                    curl -sL -m 80 -A "$UA" https://ir.cwi.nl/pub/35753/35753.pdf -o j.pdf
[2]   Done                    curl -s -m 40 -A "$UA" "https://api.openalex.org/works?filter=cites:$w&select=title,publication_year&per-page=50" -o c_$w.json
[3]-  Done                    curl -s -m 40 -A "$UA" "https://api.openalex.org/works?filter=cites:$w&select=title,publication_year&per-page=50" -o c_$w.json
[4]+  Done                    ( sleep 8; curl -s -m 40 -A "$UA" "https://api.semanticscholar.org/graph/v1/paper/arXiv:2407.13652/citations?fields=title,year&limit=100" -o s2b.json )
{"offset": 0, "data": []}

c_W224140064.json 2021 Frozen percolation on the binary tree is nonendogenous
c_W224140064.json 2014 Forest-fire models and their critical limits
c_W224140064.json 2025 Two-dimensional forest fires with boundary ignitions
c_W4305039043.json 2024 Percolation of discrete GFF in dimension two I. Arm events in the random walk loop soup
c_W4305039043.json 2024 Percolation of discrete GFF in dimension two II. Connectivity properties of two-sided level sets
c_W4305039043.json 2025 Mini-Workshop: Geometry of Random Fields and Random Walk Clusters: New Horizons
c_W4305039043.json 2025 Two-dimensional forest fires with boundary ignitions
c_W4305039043.json 2026 Tightness of bulk crossing heights for the planar discrete Gaussian free field
j.pdf: PDF document, version 1.4, 20 pages
wc: j.txt: No such file or directory
grep: j.txt: No such file or directory
grep: j.txt: No such file or directory
````

### TOOL CALL Read  2026-12-30T12:20:12

````
file_path:
/WORK/dl/final/j.pdf

pages:
1-4
````

### TOOL RESULT  2026-12-30T12:20:12

````
pdftoppm is not installed. Install poppler-utils (e.g. `brew install poppler` or `apt-get install poppler-utils`) to enable PDF page rendering.
````

### TOOL CALL Read  2026-12-30T12:20:13

````
file_path:
/WORK/dl/final/j.pdf

pages:
17-19
````

### TOOL RESULT  2026-12-30T12:20:13

````
pdftoppm is not installed. Install poppler-utils (e.g. `brew install poppler` or `apt-get install poppler-utils`) to enable PDF page rendering.
````

### TOOL CALL Bash  2026-12-30T12:20:20

````
command:
cd /WORK; P=/TOOLS/python3; $P -I -c "
import importlib.util as u
print([m for m in ('pypdf','PyPDF2','fitz','pdfminer','pdfplumber') if u.find_spec(m)])"; which mutool gs qpdf pdf2txt.py; cat > ../PC-91506/pdftxt.py <<'E'
import re,zlib,sys
d=open(sys.argv[1],'rb').read(); out=[]
for m in re.finditer(rb'stream\r?\n',d):
    try: s=zlib.decompressobj().decompress(d[m.end():])
    except Exception: continue
    if b' Tf' not in s and b'TJ' not in s: continue
    t=''
    for a in re.finditer(rb'\[((?:\\.|[^\]])*)\]\s*TJ|\(((?:\\.|[^)\\])*)\)\s*Tj|T[dDm*]',s):
        if a.group(1) is not None:
            for x in re.finditer(rb'\(((?:\\.|[^)\\])*)\)|(-?\d+\.?\d*)',a.group(1)):
                if x.group(1) is not None: t+=x.group(1).decode('latin1')
                elif float(x.group(2))<-200: t+=' '
        elif a.group(2) is not None: t+=a.group(2).decode('latin1')
        else: t+=' '
    out.append(t)
open(sys.argv[2],'w').write('\n=PAGE=\n'.join(out)); print(len(out),sum(map(len,out)))
E
python3 -I pdftxt.py dl/final/j.pdf dl/final/j.txt; tr -s ' ' < dl/final/j.txt | grep -o -i ".\{160\}recover.\{200\}" | head -20; head -c 600 dl/final/j.txt
````

### TOOL RESULT  2026-12-30T12:20:21

````
[]
/usr/bin/gs
37 110177
 Probability Theory and Related Fields https://doi.org/10.1007/s00440-025-01407-3 Abstract  , Q  W K H  F O D V V L F D O  ' U R V V H O  6 F K Z D E O  I R U H V W  ¿ U H  S U R F H V V   Y H U W L F H V  R I  D  O D W W L F H  E H F R P H  R F -  F X S L H G  D W  U D W H     D Q G  W K H \\  D U H  K L W  E \\  O L J K W Q L Q J  D W  V R P H  W L Q \\  U D W H       Z K L F K  F D X V H V   H Q W L U H  F R Q Q H F W H G  F R P S R Q H Q W V  W R  E X U Q   , Q  W K L V  S D S H U   Z H  V W X G \\  D  Y D U L D Q W  Z K H U H  ¿ U H V
````

### TOOL CALL Bash  2026-12-30T12:20:26

````
command:
cd /WORK/dl/final; gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=j2.txt j.pdf; wc j2.txt; tr -s ' \n' ' ' < j2.txt > j3.txt; grep -o -i ".\{200\}recover.\{250\}" j3.txt | head -14; echo ====; grep -o "Theorem 1\.[0-9].\{260\}" j3.txt | head -12; grep -o "Lemma 3.1 .\{200\}" j3.txt | head -2; grep -o "Role of recoveries.\{200\}" j3.txt | head -3; grep -o "Finally, we give a proof for.\{900\}" j3.txt
````

### TOOL RESULT  2026-12-30T12:20:30

````
1399  12091 129439 j2.txt
paper, we study a variant where fires 
 are coming from the boundary of the forest instead. In particular we prove for every 
 ζ ζ = ∞
 positive (including ) that, for the forest fire process without recoveries on 
 an N ×N box in the triangular lattice, where each point on the boundary of the box 
 has ignition rate ζ, the probability that the center of the box gets burnt tends to 0 as 
 N→∞ (but substantially slower than the one-arm probability of cri
pper-half plane, we show 
 (still for the version without recoveries) that no infinite occupied cluster emerges. 
 We also discuss analogs of some of these results for the corresponding models with 
 recoveries, and explain how our results and proofs give valuable insight on a pro-
 cess considered earlier by Graf (Electron J Probab 19:8, 2014), (Electron Commun 
 Probab 21:39, 2016).
 Keywords Near-critical percolation · Forest fires · Self-organized c
ndary.
 We can then adopt two natural rules for the future evolution of these burnt vertices, 
 −1
 leading to two distinct processes: either they remain burnt (state ) forever (forest 
 fire without recovery), or they are simply considered the same as vacant, so that they 
 can become occupied again, still at rate 1 (forest fire with recovery) – and then burn 
 again, and so on. Observe that when there are no recoveries, every vertex v remains 
 eventu
ed by Dürre [4], in any 
 d ≥ 2
 dimension , and further properties were derived in recent works [1, 12]. Note that 
 strictly speaking, these two latter papers are concerned with the variant without recovery, 
 but there is strong reason to believe that the near-critical behavior, close to time tc (and 
 in fact, slightly later than that), is essentially the same when recoveries are allowed, as 
 we emphasized in [2] (in a different, but related settin
tance N from the origin 0 (see Fig. 5 below for an illustration). In order to empha-
 P
 size the dependence on N, we use the notation N.
 H N≥1
 Theorem 1.1  Consider the forest fire process without recoveries in  N, , with 
 ζ ∈ (0,∞]
 boundary ignitions at a given rate . We have
 N→∞ (1.1)
 P (0 is eventually burnt) −→ 0.
 N
 ε>0
 However, for any : for all N sufficiently large,
 −5−ε
 52 (1.2)
 PN(0 is eventually burnt) ≥ N .
 Remark 1.2 (a) Note th
 the origin, but rather, it surrounds it and remains at a mesoscopic distance from 
 
 t =2t
 Fig. 1 This figure illustrates a typical configuration, at time c, for the forest fire process (without 
 recoveries) with boundary ignitions. More specifically, it depicts this process in the (finite) hexagonal 
 domain H , with N = 50 and ignition rate ζ = 1. The vertices ignited so far, along ∂outH , are 
 N 2 N
 shown in green. The white vertices are vacant
s
 it. In particular, the existence of this mesoscopic island containing the origin, unaf-
 fected by ignitions, means that the probability for the origin to burn tends to 0.
 As for the process with recoveries, tools originating from a paper by Kiss, Mano-
 lescu and Sidoravicius [11] can then be harnessed, as in our paper [2], to derive an 
 analogous result in that situation. More precisely, we can control the process up to 
 t
 some time strictly la
iciently large,
 ˆ −5−δ
 52 (1.4)
 P (0 gets burnt before time t) ≥ N .
 N
 We now turn to Graf’s forest fire process in the upper half-plane. We consider, rather, 
 a version of this process without recoveries, for which we prove the following result.
 Theorem 1.4  Consider the forest fire process without recoveries in V ∩ H, with 
 boundary ignitions at rate ζ ∈ (0,∞]. Then almost surely, no infinite occupied clus-
 v ∈ V ∩H
 ter emerges. More precise
 infinite cluster emerges before 
 ˆ
 some universal time t>t. However, additional technical difficulties arise in that 
 c
 setting, which are related, informally speaking, to the combined effect of recoveries 
 near the real line. We plan to handle them in a future work.
 1.3 Discussion
 1.3.1 Connections w
[... 7276 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T12:20:41

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 0711.4948 | grep -n "Proposition\|Theorem 2[0-9]\|Extend\|Quasi" | head -30; $P 0711.4948 --lines 755-833 | cut -c1-420; $P math/0109120 --lines 605-625 | cut -c1-400; $P 0711.4948 --lines 1368-1385 | cut -c1-400
````

### TOOL RESULT  2026-12-30T12:20:41

````
36:  314: ###### Proposition 4 .
52:  516: ###### Proposition 11 .
56:  587: ###### Proposition 13 .
64:  771: #### Extendability
65:  773: ###### Proposition 15 .
67:  788: #### Quasi-multiplicativity
68:  790: ###### Proposition 16 .
71:  825: ###### Proposition 17 .
78:  898: ###### Proposition 18 .
80:  921: ###### Proposition 19 .
83:  942: ###### Theorem 20 .
84:  994: ###### Theorem 21 .
88: 1038: ###### Theorem 23 .
94: 1132: ###### Theorem 26 .
107: 1542: ###### Proposition 30 .
118: 1705: ###### Proposition 32 ( [ 30 , 46 ] ) .
145: 2260: ###### Proposition 43 .
146: 2286: ###### Proposition 44 .
  755: $\displaystyle\hat{\mathbb{P}}(\tilde{\tilde{A}}_{j,\sigma}^{./\eta^{\prime}_{0},I_{\eta^{\prime}_{0}}}(2^{k},2^{K}))$
  756: $\displaystyle\leq\hat{\mathbb{P}}(\tilde{\tilde{A}}_{j,\sigma}^{./\eta^{\prime}_{0},I_{\eta^{\prime}_{0}}}(2^{k+1},2^{K}))$
  757: 
  758: $\displaystyle\hskip-71.13188pt\leq\hat{\mathbb{P}}(\tilde{\tilde{A}}_{j,\sigma}^{\eta,./\eta^{\prime}_{0},I_{\eta^{\prime}_{0}}}(2^{k+1},2^{K}))+(4\delta)\hat{\mathbb{P}}(\tilde{\tilde{A}}_{j,\sigma}^{\eta,./\eta^{\prime}_{0},I_{\eta^{\prime}_{0}}}(2^{k+2},2^{K}))+\ldots$
  759: 
  760: $\displaystyle\hskip-42.67912pt+(4\delta)^{K-k-2}\hat{\mathbb{P}}(\tilde{\tilde{A}}_{j,\sigma}^{\eta,./\eta^{\prime}_{0},I_{\eta^{\prime}_{0}}}(2^{K-1},2^{K}))+(4\delta)^{K-k-1}$
  761: 
  762: $\displaystyle\hskip-71.13188pt\leq C_{1}(\eta)C_{2}(\eta)\bigg[1+(4\delta C_{0})+\ldots+(4\delta C_{0})^{K-k-1}\bigg]\hat{\mathbb{P}}(\tilde{\tilde{A}}_{j,\sigma}^{\eta_{0},I_{\eta_{0}}/\eta^{\prime}_{0},I_{\eta^{\prime}_{0}}}(2^{k},2^{K}))$
  763: 
  764: and the conclusion follows.
  765: ∎
  766: 
  767: ### 4.5 Some consequences
  768: 
  769: We now state some important consequences of the previous theorem.
  770: 
  771: #### Extendability
  772: 
  773: ###### Proposition 15 .
  774: 
  775: Take $j\geq 1$ and a color sequence $\sigma\in\tilde{\mathfrak{S}}_{j}$. Then
  776: 
  777: $\hat{\mathbb{P}}(A_{j,\sigma}(n,2N)),\>\hat{\mathbb{P}}(A_{j,\sigma}(n/2,N))\asymp\hat{\mathbb{P}}(A_{j,\sigma}(n,N))$
  778: 
  779: (4.16)
  780: 
  781: uniformly in $p$, $\hat{\mathbb{P}}$ between $\mathbb{P}_{p}$ and $\mathbb{P}_{1-p}$ and $n_{0}(j)\leq n\leq N\leq L(p)$.
  782: 
  783: ###### Proof.
  784: 
  785: This proposition comes directly from combining the arm separation theorem with the extendability property of the $\tilde{\tilde{A}}$ events (item 1 . of Proposition 11 ).
  786: ∎
  787: 
  788: #### Quasi-multiplicativity
  789: 
  790: ###### Proposition 16 .
  791: 
  792: Take $j\geq 1$ and a color sequence $\sigma\in\tilde{\mathfrak{S}}_{j}$. Then
  793: 
  794: $\hat{\mathbb{P}}(A_{j,\sigma}(n_{1},n_{2}))\hat{\mathbb{P}}(A_{j,\sigma}(n_{2},n_{3}))\asymp\hat{\mathbb{P}}(A_{j,\sigma}(n_{1},n_{3}))$
  795: 
  796: (4.17)
  797: 
  798: uniformly in $p$, $\hat{\mathbb{P}}$ between $\mathbb{P}_{p}$ and $\mathbb{P}_{1-p}$ and $n_{0}(j)\leq n_{1}<n_{2}<n_{3}\leq L(p)$.
  799: 
  800: ###### Proof.
  801: 
  802: On one hand, we have
  803: 
  804: $\hat{\mathbb{P}}(A_{j,\sigma}(n_{1},n_{3}))\leq\hat{\mathbb{P}}(A_{j,\sigma}(n_{1},n_{2})\cap A_{j,\sigma}(n_{2},n_{3}))=\hat{\mathbb{P}}(A_{j,\sigma}(n_{1},n_{2}))\hat{\mathbb{P}}(A_{j,\sigma}(n_{2},n_{3}))$
  805: 
  806: by independence of the events $A_{j,\sigma}(n_{1},n_{2})$ and $A_{j,\sigma}(n_{2},n_{3})$.
  807: 
  808: On the other hand, we may assume that $n_{2}\geq 8n_{1}$. Then for some $\eta_{0}$, $I_{\eta_{0}}$, the previous results (separation and extendability) allow to use the quasi-multiplicativity for $\tilde{\tilde{A}}$ events (item 2 . of Proposition 11 ):
  809: 
  810: $\displaystyle\hat{\mathbb{P}}(A_{j,\sigma}(n_{1},n_{2}))\hat{\mathbb{P}}(A_{j,\sigma}(n_{2},n_{3}))$
  811: $\displaystyle\asymp\hat{\mathbb{P}}(A_{j,\sigma}(n_{1},n_{2}/4))\hat{\mathbb{P}}(A_{j,\sigma}(n_{2},n_{3}))$
  812: 
  813: $\displaystyle\asymp\hat{\mathbb{P}}(\tilde{\tilde{A}}_{j,\sigma}^{./\eta_{0},I_{\eta_{0}}}(n_{1},n_{2}/4))\hat{\mathb
[... 3946 more characters cut ...]
````

## ASSISTANT  2026-12-30T12:20:49

Nolin's arXiv version numbers these results Propositions 15 and 16, while the later papers cite them as 16 and 17. I'm fixing that citation and then writing the remaining deliverables.

### TOOL CALL Bash  2026-12-30T12:21:24

````
command:
cd /WORK/out; cat > ../mk.py <<'E'
import json,re
p='proof.md';s=open(p).read()
a="(Nolin, arXiv:0711.4948, Propositions 16 and 17, quoted as (2.4) and (2.5) in arXiv:2210.05642)."
assert a in s
s=s.replace(a,"(arXiv:2210.05642, (2.4) and (2.5), stated there for all inner radii. The source is Nolin, Near-critical percolation in two dimensions, Propositions 15 and 16 in the version arXiv:0711.4948, cited as 16 and 17 in later papers. It is stated for inner radii above a constant. Smaller inner radii change only the constants, since the arms can be continued to the six neighbours of the centre at a bounded cost).")
s=s.replace("the theorem without regrowth (arXiv:2407.13652, Theorem 1.4 and its proof)","the theorem without regrowth (arXiv:2407.13652, Theorem 1.4 and its proof), and the finite hexagon with regrowth (Theorem 1.3 there)")
open(p,'w').write(s)
title="No infinite cluster up to log 2 + delta in every half-plane forest-fire process with regrowth"
assert len(title)<=110
open('README.md','w').write(f"""# {title}

**Answer: yes.** There is a deterministic $\\delta>0$ such that for every extended half-plane forest-fire process in the sense of Graf (arXiv:1406.1992, Definition 4), almost surely $|C_{{t-}}(v)|<\\infty$ for all forest sites $v$ and all $0<t\\le\\log2+\\delta$. One can take $\\delta=-\\log(1-d)$, where $d$ is the universal density of Theorem 3 in `proof.md`. No numerical value of $\\delta$ is given.

The question was stated as open in arXiv:2407.13652, end of Section 1.2: "we believe that the process with recoveries displays an analogous property, namely that no infinite cluster emerges before some universal time". The journal version (doi 10.1007/s00440-025-01407-3) has the same sentence.

## Idea

At every scale $n$, with probability bounded below, a critical occupied semicircuit joins two boundary sites through critical arms in cones that no early fire enters. Soon after $\\log2$ some fire burns it as a whole. Later it can be crossed only at regrown sites. The new estimate says that, given the two arms, such a crossing up to time $\\log2+\\delta$ has conditional probability bounded away from 1, uniformly in $n$, also close to the real line. Independent scales then finish the proof.

## Claims

1. **Theorem 1.** The statement above, for every process with these rules. Translation invariance is not used.
2. **Lemma 2.** Deterministic. Around a passage site of a crossing with the fewest regrown sites there are six arms, up to one dropped ring of width 2, for a burnt cluster rooted at the boundary of a general domain.
3. **Theorem 3.** For a small universal density $d$ of regrown sites, the six-arm event with passage sites has probability at most $C(1+\\log(n_2/n_1))\\pi_6(n_1,n_2)$.
4. **Proposition 4 (the new step).** The burnt semicircuit rooted by two cone arms is not crossed, jointly with the arms, with probability at least $c\\,\\pi(n)^2$, where $\\pi(n)^2$ is the order of the probability of the arms.
5. **Corollary 5.** Almost surely each $v$ has one finite $L$ with $C_{{t-}}(v)\\subset B_L(v)$ for all $t\\le\\log2+\\delta$. The infinite-component rule is never used in this interval. The same $\\delta$ works for every ignition rate $\\zeta\\in(0,\\infty)$.

All five are proved in `proof.md`. The program tests finite consequences of them and does not replace the proof.

## Reproduce

`python3 -I verify.py` (standard library, about 90 seconds, exit code 0 if all checks pass). Output in `check_output.txt`. Each claim has a negative control. For claim 1 it tests the pathwise comparison in simulated forest fires. For claim 2 it tests the six-arm conclusion on random crossed clusters with a separate arm-finding routine. For claim 3 it tests the dyadic inclusions exactly and a model of the recursion. For claim 4 it tests the ball inclusions exactly. For claim 5 it runs the burnt frame end to end.

`src/rooted_cone_probe.cpp` with `runs/rooted_cone_probe.log` is an earlier simulation of one burnt cone arm. The crossing frequency given the arm did not grow for $n$ from 16 to 256. It is numerical support only.

## What it rests on

Published facts used as stated: Russo-Seymour-Welsh and Harris, quasi-multiplicativity of arm events, six-arm exponent above 2, one-arm bounds in cones (arXiv:2407.13652, Section 2.3), and the bound for early fires (Lemma 3.1 there). They are listed as (F1) to (F5) in `proof.md`.

## Closest earlier results and what is new

- van den Berg and Nolin, arXiv:2407.13652. Theorem 1.4 excludes infinite clusters at all times **without** regrowth. Theorem 1.3 treats regrowth in a finite hexagon. With regrowth the half-plane is stated there as a belief. The scale scheme and the cone sites come from this paper.
- van den Berg and Nolin, arXiv:2210.05642, Theorems 5.3 and 5.7, and Kiss, Manolescu and Sidoravicius, arXiv:1312.7004, Lemma 16 and Theorem 4. These treat regrowth away from a boundary.
- New: Proposition 4 at the real line, and with it Theorem 1 and Corollary 5.

## What stays open

A numerical value of $\\delta$, times beyond $\\log2+\\delta$, and uniqueness in law of the process.
""")
src=["J. van den Berg, P. Nolin, Two-dimensional forest fires with boundary ignitions, arXiv:2407.13652, https://arxiv.org/abs/2407.13652. Theorems 1.3 and 1.4, open statement at the end of Section 1.2, cone estimates (2.9), (2.10), Lemma 2.1, Lemma 3.1, second moment over cone sites, proof scheme of Section 5",
"Journal version of the same paper, Probab. Theory Relat. Fields, doi 10.1007/s00440-025-01407-3, read in the repository copy https://ir.cwi.nl/pub/35753/35753.pdf. The process with recoveries in the half-plane is still stated as a belief",
"R. Graf, Critical heights of destruction for a forest-fire model on the half-plane, arXiv:1406.1992, https://arxiv.org/abs/1406.1992. Definition 4, existence and the discussion after it",
"J. van den Berg, P. Nolin, A 2D forest fire process beyond the critical time, arXiv:2210.05642, https://arxiv.org/abs/2210.05642. Arm bounds (2.4), (2.5), (2.12), Definition 5.1, Theorems 5.3, 5.5, 5.7",
"D. Kiss, I. Manolescu, V. Sidoravicius, Planar lattices do not recover from forest fires, arXiv:1312.7004, https://arxiv.org/abs/1312.7004. Lemma 16 and Theorem 4",
"P. Nolin, Near-critical percolation in two dimensions, arXiv:0711.4948, https://arxiv.org/abs/0711.4948. Propositions 15 to 17 (extendability, quasi-multiplicativity, arms with defects)",
"S. Smirnov, W. Werner, Critical exponents for two-dimensional percolation, arXiv:math/0109120, https://arxiv.org/abs/math/0109120. Theorem 4 (plane arm exponents)",
"Y. Gao, P. Nolin, W. Qian, Percolation of discrete GFF in dimension two II, arXiv:2409.16273, https://arxiv.org/abs/2409.16273. Section 4.3, a related boundary arm bound for the random walk loop soup, for comparison only",
"R. Graf, Forest-fire models and their critical limits, doctoral thesis, LMU Munich 2014, https://edoc.ub.uni-muenchen.de/17780/1/Graf_Robert.pdf. Section 2.2 lists the occurrence of infinite clusters as open"]
json.dump({[setup field],"claim":"full solution","title":title,
"open_part":"The whole question: whether one deterministic delta > 0 excludes infinite clusters up to time log 2 + delta in every extended half-plane forest-fire process with regrowth. The answer is yes.",
"builds_on":"None",
"result":"Yes. There is a deterministic $\\delta>0$ such that for every extended half-plane forest-fire process (Graf, Definition 4), almost surely $|C_{t-}(v)|<\\infty$ for every forest site $v$ and every $0<t\\le\\log 2+\\delta$. The value is $\\delta=-\\log(1-d)$ with a universal density $d$ from a stability bound for six-arm events with regrown sites. No numerical value is given. The proof burns, at each scale, a critical occupied semicircuit that is rooted at the real line by two critical cone arms which no fire enters before $\\log 2$. The new step is a bound for crossings through this burnt cluster at regrown sites, relative to the probability of the arms and uniform in the scale, also near the real line. It follows that a.s. each cluster $C_{t-}(v)$ stays in one finite ball for all $t\\le\\log 2+\\delta$, so the rule for infinite components is never used in this interval. The same $\\delta$ works for every ignition rate in $(0,\\infty)$, and translation invariance is not needed.",
"checker_note":"The theorem rests on the written proof in proof.md. verify.py tests finite consequences: the pathwise comparison in simulated forest fires, the deterministic six-arm lemma on random crossed clusters, exact ball inclusions, the induction bookkeeping, and end-to-end burnt frames, each with a negative control.",
"sources":src,"software":"Python 3.12.9 (standard library) for verify.py, g++ for the earlier simulation",
"notes":["Method: rooted semicircuits from cone sites, deterministic six-arm lemma, stability induction, Harris inequality near the two roots, independent scales",
"Hypotheses: the rules of Graf's Definition 4 without translation invariance. Published percolation facts (F1) to (F5) are used as stated in the sources",
"Closest earlier result: arXiv:2407.13652, Theorem 1.4 (no infinite cluster at any time, without regrowth) and Theorem 1.3 (regrowth in a finite hexagon). With regrowth in the half-plane that paper states only a belief",
"New beyond it: the crossing bound for a burnt cluster rooted at the real line (Proposition 4) and the theorem for all processes with regrowth",
"Stays open: a numerical value of delta, later times, uniqueness in law"],
[setup field]},open('summary.json','w'),indent=1)
o=open('sources.md').read()
i=o.index('# Not opened')
o=o[:i]+"""- https://arxiv.org/abs/0711.4948 (Nolin). Propositions 15 to 17: extendability, quasi-multiplicativity, arms with defects.
- https://arxiv.org/abs/math/0109120 (Smirnov, Werner). Theorem 4: plane arm exponents.
- https://ir.cwi.nl/pub/35753/35753.pdf (repository copy of the journal version, doi 10.1007/s00440-025-01407-3). Same theorems, and the process with recoveries in the half-plane is still stated as a belief.

# Final search
- Citation lists: OpenAlex and Semantic Scholar show no paper citing arXiv:2407.13652. OpenAlex shows 5 citing arXiv:2210.05642 and 4 citing arXiv:1406.1992. No title among those listed is a proof of the statement.
- The 25 newest arXiv papers with "forest fire" in the abstract in math.PR contain no follow-up by title.
- Public issues: none names this problem at the end of the session.
- Web searches for a thesis, personal pages and Zenodo records found no proof.
"""
open('sources.md','w').write(o)
E
python3 -I ../mk.py; cat >> log.md <<'E'
- 2026-12-30 12:06 to 12:12 UTC. Reread the sources and worked the argument through. Chose an own defect event that drops a ring of width 2, so that arms need no local change. Reproved the stability theorem for it.
- 2026-12-30 12:15 UTC. First version of the checker. Dead end: the first tests of the six-arm lemma used annuli that were too thin to test anything. Replaced by sparse crossings away from the two roots. The model constant in the induction test was also too large and was reduced.
- 2026-12-30 12:18 UTC. Proof written in full. All five checks pass. Rechecked the proof line by line. Made the cut in Lemma 2(c) precise.
- 2026-12-30 12:20 UTC. Final search for prior work. The journal version was opened through a repository copy. The question is still stated there as a belief. Corrected the proposition numbers cited from arXiv:0711.4948.
E
rm -f runs/v1.log runs/v2.log runs/exit.txt
date -u; grep -n ";" README.md proof.md log.md sources.md | head; python3 -I - <<'E'
import json;d=json.load(open('summary.json'));t=json.dumps(d);print(';' in t,'\\,' in d['result'],len(d['title']))
E
grep -n "notes_plan.md\|notes_statement.md\|notes_literature.md\|list_issues.py\|[setup file]\|the plan" *.md summary.json verify.py; cat check_output.txt | grep CLAIM; ls -R . | head -30
````

### TOOL RESULT  2026-12-30T12:21:25

````
Wed Dec 30 12:21:25 UTC 2026
proof.md:5:**Lattice.** Sites are $a+be^{i\pi/3}$ with integers $a,b$. The forest is $H=\{b\ge 1\}$. The row $b=0$ carries the ignition clocks. A site $x$ in the row $b=1$ is called a lowest site. It has exactly two neighbours in the row $b=0$. Write $t_c=\log 2$. For an integer $r\ge 1$ let $B_r(w)=\{z:|z-w|<r\}$, so $B_1(w)=\{w\}$. For integers $1\le r\le R$ let $A(w;r,R)=B_R(w)\setminus B_r(w)$. Balls are taken in the full lattice. "Path" means a finite self-avoiding nearest-neighbour path.
proof.md:21:**Arms.** For integers $1\le r$ and $R\ge r+2$, $\mathcal A_6(w;r,R)$ is the event that $A(w;r,R)$ contains six disjoint paths, each from a site adjacent to $B_r(w)$ to a site adjacent to $B_R(w)^c$, with cyclic colours vacant, occupied, vacant, vacant, occupied, vacant. For $R<r+2$ it is the sure event. Put $\pi_6(r,R)=P(\mathcal A_6(0;r,R))$ and $\pi_6(R)=\pi_6(1,R)$. If $r\le r'\le R'\le R$ then $\mathcal A_6(w;r,R)\subset\mathcal A_6(w;r',R')$.
proof.md:23:For a lowest site $x$ and $0<\varphi<\pi/2$ let $K_\varphi(x)$ be the closed cone with apex $x$, vertical axis and half opening $\varphi$, that is $\mathrm{Im}(z-x)\ge|z-x|\cos\varphi$. We use $\varphi=60^\circ$ and $\varphi=75^\circ$. $\pi(r,R)$ is the probability that $\omega$ has an occupied crossing of $K_{60}(x)\cap A(x;r,R)$, and $\pi(R)$ is the probability that $x$ is connected in $\omega\cap K_{60}(x)\cap B_R(x)$ to a site adjacent to $B_R(x)^c$.
proof.md:39:**Defect event.** For integers $1\le m_1\le m_2$ let $\mathcal A_6^*(w;m_1,m_2)$ be the event that there is an integer $s\in[m_1,m_2]$ such that $\mathcal A_6(w;m_1,s)$ and $\mathcal A_6(w;s+2,m_2)$ both occur (each is the sure event when its annulus has width below 2). It depends only on $\omega$ in $A(w;m_1,m_2)$.
proof.md:41:**Lemma 2.** In setting (D) let $B_{m_2}(w)\subset D$. If $B_{m_1}(w)$ contains a passage site and $A(w;m_1,m_2)$ contains none, then $\omega\in\mathcal A_6^*(w;m_1,m_2)$.
proof.md:55:*(f) Dropping one ring.* If $\tau_4$ has no defect put $s=m_2$. Otherwise let $s$ be the integer part of the smallest distance from $w$ to a defect. Then $m_1\le s<m_2$, and all defects have distance in $[s,s+2)$ from $w$, because $|d-d'|=1$. Hence $A(w;m_1,s)$ and $A(w;s+2,m_2)$ contain no defect. Let $(r,R)$ be $(m_1,s)$ or $(s+2,m_2)$, with $R\ge r+2$. The four disjoint crossings $\gamma_1,\tau_1,\gamma_2,\tau_4$ of $S$ have this cyclic order. Cut each at its first exit from $B_R(w)$ and then keep the part after its last visit to $B_r(w)$. This gives disjoint crossings $\gamma_1',\tau_1',\gamma_2',\tau_4'$ of $A(w;r,R)$. The cyclic order is the same, because disjoint crossings of an annulus have the same cyclic order at both ends, and the first cut keeps the starting points and the second keeps the end points. Moreover $\tau_1'\cup\tau_4'\subset\chi$.
proof.md:57:Consider two cyclically consecutive crossings, one $\gamma'\in\{\gamma_1',\gamma_2'\}$ and one $\tau'\in\{\tau_1',\tau_4'\}$, and the region of $A(w;r,R)$ between them. If this region has no $\omega$-vacant crossing, then by duality an $\omega$-occupied path in the region, possibly empty, joins a site adjacent to $\tau'$ to a site adjacent to $\gamma'$. All its sites lie in $D$ and are connected to $\tau'\subset\chi$, so they are in $\chi$. Then a site of $\gamma'$ is adjacent to $\chi$, or in $\chi$, so it is in $\overline\chi$. This contradicts (b). So each of the four regions has an $\omega$-vacant crossing. Together with $\tau_1'$ and $\tau_4'$ these are six disjoint arms with cyclic colours vacant, occupied, vacant, vacant, occupied, vacant. $\square$
proof.md:63:**Definition.** For integers $1\le n_1\le n_2$, $\mathcal F(v;n_1,n_2)$ is the set of pairs $(\omega,\sigma)$ for which there is a set $Q\subset A(v;n_1,n_2)$ with $\sigma=1$ on $Q$ and the following property. For all sites $w$ and integers $1\le m_1\le m_2$ with $A(w;m_1,m_2)\subset A(v;n_1,n_2)\setminus Q$ and [$B_{m_1}(w)\supset B_{n_1}(v)$ or $B_
[... 1953 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T12:21:29

````
command:
cd /WORK; python3 -I /TOOLS/list_issues.py PC-91506 | tail -2; python3 -I /TOOLS/list_issues.py --comments 14685 | tail -8 | cut -c1-250
cat >> notes.md <<'E'
## Self-attack checklist
- Direction of bounds: verify.py stores no decimal constant used in a proof. (F2),(F3),(F5) used as upper bounds, (F4) lower on arms in first moment. OK.
- Printed numbers: only counts, no enclosures. OK.
- PASS lines say what is tested and that the theorem rests on the proof. OK.
- Range ends: k=1,2 in second moment, m2<m1+2, m1=1, s=m2, small j-i, |u-x|<m0 (S0), t=tau, t<=t_c. All treated in proof.md.
- Model: left limits, all t, all processes, delta fixed after Theorem 3 only. OK.
- Claim type: full solution. Journal version still states a belief.
- Closest earlier result named in README and summary.json. OK.
E
cd out; for r in verify; do cp verify.py ../dl/final/vcheck.py; done; grep -n "Lemma 5\|Theorem 2\b" verify.py proof.md | head; sed -n '/^## 0/,/^\*\*Static/p' proof.md | head -5 | cut -c1-200
````

### TOOL RESULT  2026-12-30T12:21:30

````
0 issue(s) name PC-91506
Schuture, 2026-12-30T04:33:00Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, i

Schuture, 2026-12-30T08:20:10Z
  Thank you for proposing this problem. It has been accepted as PC-91506 and will be listed in Physics Commons with proposer credit. 

2 comment(s) on #14685
## 0. Setting, statement, cited facts

**Lattice.** Sites are $a+be^{i\pi/3}$ with integers $a,b$. The forest is $H=\{b\ge 1\}$. The row $b=0$ carries the ignition clocks. A site $x$ in the row $b=1$ is called a lowest site. It has exactly

**Process.** $\eta$ is any process as in the question (Graf, arXiv:1406.1992, Definition 4). $\eta_{t-}$ denotes the sitewise left limits. We use only these rules.
````

### TOOL CALL Bash  2026-12-30T12:21:39

````
command:
cd /WORK/out; sed -i 's/;/,/g' proof.md; rm -rf __pycache__ ../dl/final/vcheck.py; grep -c ";" proof.md README.md log.md sources.md; grep -n "mathcal F(u,1,R)\|A(w,m_1,m_2)" proof.md | wc -l; python3 -I -c "
import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'])"; ls -la --time-sort=yes 2>/dev/null | head; ls -l verify.py check_output.txt; ls ../wait.json ../job.done 2>&1 | head -2; echo "- 2026-12-30 $(date -u +%H:%M) UTC. Deliverables final. Verdict: candidate, full solution. The public issue search still shows no other result." >> log.md
````

### TOOL RESULT  2026-12-30T12:21:39

````
proof.md:0
README.md:0
log.md:0
sources.md:0
8
[setup value] full solution
-rw-rw-r-- 1 user user  1498 Dec 30 12:19 check_output.txt
-rw-rw-r-- 1 user user 22014 Dec 30 12:18 verify.py
ls: cannot access '../wait.json': No such file or directory
ls: cannot access '../job.done': No such file or directory
[This command modified 1 file you've previously read: proof.md. Call Read before editing.]
````

## ASSISTANT  2026-12-30T12:21:40

Done.

## USER  2026-12-30T12:35:33

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-30T12:35:38

````
command:
cd /WORK; date -u; ls -la . out | head -50; wc notes_review.md; head -c 20000 notes_review.md
````

### TOOL RESULT  2026-12-30T12:35:38

````
Wed Dec 30 12:35:38 UTC 2026
.:
total 240
drwxrwxr-x    6 user user  4096 Dec 30 12:35 .
drwxrwxr-x 1606 user user 69632 Dec 30 12:35 ..
-rw-rw-r--    1 user user  7346 Dec 30 11:57 notes_statement.md
-rw-rw-r--    1 user user  8456 Dec 30 12:01 code_search.md
-rw-rw-r--    1 user user   307 Dec 30 12:15 dev.py
drwxrwxr-x    5 user user  4096 Dec 30 12:19 dl
drwxrwxr-x    2 user user  4096 Dec 30 11:51 input
-rw-rw-r--    1 user user 10553 Dec 30 12:21 mk.py
-rw-rw-r--    1 user user  1378 Dec 30 12:21 notes.md
drwxrwxr-x    4 user user  4096 Dec 30 12:21 out
-rw-rw-r--    1 user user  4750 Dec 30 12:14 patch.py
-rw-rw-r--    1 user user   534 Dec 30 12:15 patch2.py
-rw-rw-r--    1 user user   783 Dec 30 12:20 pdftxt.py
-rw-rw-r--    1 user user  6145 Dec 30 11:57 notes_plan.md
-rw-rw-r--    1 user user  4845 Dec 30 12:06 notes_literature.md
-rwxrwxr-x    1 user user 22480 Dec 30 11:55 probe_cone
-rw-rw-r--    1 user user  2339 Dec 30 11:55 probe_cone.cpp
-rw-rw-r--    1 user user 10540 Dec 30 12:35 notes_review.md
drwxrwxr-x    2 user user  4096 Dec 30 12:18 runs

out:
total 104
drwxrwxr-x 4 user user  4096 Dec 30 12:21 .
drwxrwxr-x 6 user user  4096 Dec 30 12:35 ..
-rw-rw-r-- 1 user user  4149 Dec 30 12:21 README.md
-rw-rw-r-- 1 user user  1498 Dec 30 12:19 check_output.txt
-rw-rw-r-- 1 user user  1884 Dec 30 12:21 log.md
-rw-rw-r-- 1 user user 33227 Dec 30 12:21 proof.md
-rw-rw-r-- 1 user user  4558 Dec 30 12:21 summary.json
drwxrwxr-x 2 user user  4096 Dec 30 12:21 runs
-rw-rw-r-- 1 user user  2079 Dec 30 12:21 sources.md
drwxrwxr-x 2 user user  4096 Dec 30 12:15 src
-rw-rw-r-- 1 user user 22014 Dec 30 12:18 verify.py
   81  1813 10540 notes_review.md
[setup line removed]
Closest earlier result: van den Berg and Nolin, arXiv:2407.13652, Theorem 1.4 (half-plane, no infinite cluster at any time, WITHOUT recoveries) and Theorem 1.3 (with recoveries, finite hexagon only). The half-plane with recoveries is stated there as a belief (end of Section 1.2, start of Section 5).
[setup line removed]

Review run 2026-12-30, 12:21 to 12:35 UTC. Five web searches used.

## Does it settle the whole question?

The question has one part, with four quantifiers.

- "Does there exist a deterministic delta > 0": settled. delta = -log(1-d), d the universal density of Theorem 3 (proof.md, line 85). It is fixed before the process, v and eps. No numerical value, and the question asks for none.
- "for every such process (Graf, Definition 4)": settled. The proof uses only the pathwise rules (P1) to (P3), which I compared with Graf's GROWTH and DESTRUCTION conditions (1406.1992, cache lines 195-236). All probabilities are probabilities of clock events. The process need not be a function of the clocks. Translation invariance is not used, so the class is wider than the question's, not narrower.
- "almost surely, for every forest site v and every 0 < t <= log 2 + delta": settled, simultaneously in t and v (Section 6: one finite set contains C_{t-}(v) for all t in the interval, on a clock event of probability >= 1 - eps, then countable intersection).
- "|C_{t-}(v)| < infinity, left limits before erasure": settled. Lemma 7 and Section 6 are stated for eta_{t-}.

No word was narrowed. Same lattice, same rows, same rates (
[... 8936 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T12:36:38

````
command:
cd /WORK/out; grep -n "(F1)\|(F2)\|(F3)\|Theorem 3\|r_0\|n_0" proof.md | cut -c1-230; sed -n '/^\*\*Theorem 3/,/^\*\*Geometry/p' proof.md; sed -n '/^\*Claim/p;/^\*Case/p;/^The infinite-component rule acts/,/^\*\*Conseq/p' proof.md; sed -n '43,46p;50p;55p' proof.md
````

### TOOL RESULT  2026-12-30T12:36:38

````
27:- (F1) Russo-Seymour-Welsh bounds at density $1/2$, Harris' inequality, and duality on the triangular lattice (the Hex lemma): if a simply connected region of the lattice is bounded by four consecutive arcs, then either a vacan
28:- (F2) $\pi_6(r_1,r_2)\pi_6(r_2,r_3)\le C\pi_6(r_1,r_3)$ for $r_1<r_2<r_3$, $\pi_6(r,2R)\ge c\,\pi_6(r,R)$ and $\pi_6(r/2,R)\ge c\,\pi_6(r,R)$ (arXiv:2210.05642, (2.4) and (2.5), stated there for all inner radii. The source is 
29:- (F3) $\pi_6(r,R)\le C(r/R)^{2+\beta}$ for some $\beta>0$ (arXiv:2210.05642, (2.12), after colour switching). The exponent is $35/12$ (Smirnov and Werner, arXiv:math/0109120, Theorem 4).
70:**Theorem 3.** There are universal $d\in(0,1)$ and $C<\infty$ such that, if $\sigma$ has density at most $d$, then $P(\mathcal F(v,n_1,n_2))\le C\,(1+\log(n_2/n_1))\,\pi_6(n_1,n_2)$ for all $1\le n_1\le n_2$.
72:*Proof.* First, $P(\mathcal A_6^*(0,m_1,m_2))\le C(1+\log(m_2/m_1))\pi_6(m_1,m_2)$. Let $s$ be as in the definition and $2^k\le s<2^{k+1}$. Then $s+2\le2^{k+2}$, so $\mathcal A_6(0,m_1,2^k)$ (if $2^k>m_1$) and $\mathcal A_6(0,2
74:By (R1) and (F2) it is enough to treat $v=0$, $n_1=2^i$, $n_2=2^j$, $0\le i\le j$. Write $q(i,j)$ for the probability and $\pi_{i,j}=\pi_6(2^i,2^j)$. We show $q(i,j)\le C(1+j-i)\pi_{i,j}$ by induction on $j$, and for fixed $j$ 
81:Here (F2) gives $\pi_{i,k-2}\pi_{k+2,j}\le C'\pi_{i,j}$ and (F3) gives $\pi_{0,k-1}\le C'2^{-(2+\beta)k}$. The last sum is finite. Hence $q(i,j)\le(c_0+c_3C^3d)(1+j-i)\pi_{i,j}$. Fix $C=\max(C_8,2c_0,1)$ and then $d\in(0,1)$ wi
89:**Geometry.** Let $n$ be an integer and $\|z\|=\max(|\mathrm{Re}z|,\mathrm{Im}z)$. All $n$ below are at least a universal $n_0$, which is increased when needed. Let $X_n$ be the lowest sites $x$ with $|\mathrm{Re}x+2n|\le n/32$
109:All these paths lie in Bulk (for the first kind by (G4)). The vertical crossing at $x$ starts within distance $n/8$ of $x$, since $1/81+1/1024<1/64$, and while it is within distance $n/4$ of $x$ it stays in $K_{60}(x)$. So it 
119:**Proposition 4.** There are universal constants $m_0$, $n_0$ and $c_*>0$ such that for $n\ge n_0$, $x\in X_n$, $y\in Y_n$, with $S_0=\{\sigma=0$ on $D\cap(B_{m_0}(x)\cup B_{m_0}(y))\}$,
130:*Case 1.* $u\in K_{60}(x)$ and $m:=|u-x|\in[m_0,n/8)$. Put $R=\lfloor m/8\rfloor\ge1$. By (G2) and the claim $\mathcal F(u,1,R)$ occurs. It depends on sites whose distance from $x$ is in $[\tfrac78m,\tfrac98m]$. The event $\ma
135:*Case 3.* $u\in\mathrm{Bulk}$. Put $R=\lfloor n/32\rfloor$. By (G3) and the claim $\mathcal F(u,1,R)$ occurs. As $\mathrm{Im}u\ge n/16$, the ball $B_R(u)$ does not meet $B_{n/64}(x)$ or $B_{n/64}(y)$ for $n\ge n_0$. The arms o
139:which is (3.3) with any $\lambda<\beta$. Now choose $m_0$ and then $n_0$ so that the right side is at most $\tfrac12c_J\pi(n)^2$. Since $S_0$ is independent of $\omega$, (3.1) gives
157:**Lemma 6.** (a) $P(G_n)\le Cn^{-1/24}$ for $n\ge n_0$. (b) For each $s\in(0,\delta]$ there is $c(s)>0$ with $P(E_n)\ge c(s)$ for all $n\ge n_0$, where $n_0$ does not depend on $s$. (c) $E_n$ depends only on the clocks of site
161:(b) *First moment.* $N_{x,y}$ depends on growth clocks outside $D$ and on ignition clocks up to $t_c$. $T_x$ depends on ignition clocks after $t_c$. The other events depend on growth clocks in $D$. So the three groups are inde
167:(c) $D\subset\mathrm{Loc}_n$, and the ignition sites within $d_0$ of $x$ or $y$ are in $\mathrm{Loc}_n$ for $n\ge n_0$. The rest is in the definitions.
185:1. Let $v\in B_k(0)$. By (F1) there is $K$ such that, with probability at least $1-\varepsilon/4$, $\omega$ has a vacant path in $H\cap A(0,k,K)$ that separates $v$ from all sites of $H$ outside $B_K(0)$.
187:3. Let $n_j=8^jn_1$ for $j\ge1$ with $n_1\ge\max(n_0,K)$ so large that $\sum_{j\ge1}P(G_{n_j})\le\varepsilon/4$. This is possible by Lemma 6(a).
195:As $\tau\le t_c+s$, these cases cover all $t\in(0,t_c+\delta]$. In both cases $C_{t-}(v)$ is contained in one finite set that does not depend on $t$. So with pro
[... 7258 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T12:36:39

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 0711.4948 --lines 367-398 | cut -c1-900; $P 0711.4948 --lines 45-68 | cut -c1-600; $P 0711.4948 --lines 894-905 | cut -c1-500; python3 -I /TOOLS/list_issues.py PC-91506 | tail -3
````

### TOOL RESULT  2026-12-30T12:36:40

````
367: ### 4.1 Arm events
  368: 
  369: Let us consider an integer $j\geq 1$. A color sequence $\sigma$ is a sequence $(\sigma_{1},\ldots,\sigma_{j})$ of “black” and “white” of length $j$. We use the letters “$W$” and “$B$” to encode the colors: the sequence $(\text{black},\text{white},\text{black})$ is thus denoted by “$BWB$”. Only the cyclic order of the arms is relevant, and we identify two sequences if they are the same up to a cyclic permutation: for instance, the two sequences “$BWBW$” and “$WBWB$” are the same, but they are different from “$BBWW$”. The resulting set is denoted by $\tilde{\mathfrak{S}}_{j}$. For any color sequence $\sigma$, we also introduce $\tilde{\sigma}=(\tilde{\sigma}_{1},\ldots,\tilde{\sigma}_{j})$ the inverted sequence, where each color is replaced by its opposite.
  370: 
  371: For any two positive integers $n\leq N$, we define the event
  372: 
  373: $A_{j,\sigma}(n,N):=\{\partial S_{n}\leadsto^{j,\sigma}\partial S_{N}\}$
  374: 
  375: (4.1)
  376: 
  377: that there exist $j$ disjoint monochromatic arms in the annulus $S_{n,N}$, whose colors are those prescribed by $\sigma$ (when taken in counterclockwise order). We denote such an ordered set of crossings by $\mathcal{C}=\{c_{i}\}_{1\leq i\leq j}$, and we say it to be “$\sigma$-colored”. Recall that by convention, we have relaxed the color prescription for the extremities of the $c_{i}$’s. Hence for $j=1$ and $\sigma=B$, $A_{j,\sigma}(0,N)$ just denotes the existence of a black path $0\leadsto\partial S_{N}$.
  378: 
  379: Figure 5: The event $A_{6,\sigma}(n,N)$, with $\sigma=BBBWBW$.
  380: 
  381: Note that a combinatorial objection due to discreteness can arise: if $j$ is too large compared to $n$, the event $A_{j,\sigma}(n,N)$ can be void, just because the arms do not have enough space on $\partial S_{n}$ to arrive all together. For instance $A_{j,\sigma}(0,N)=\varnothing$ if $j\geq 7$. In fact, we just have to check that $n$ is large enough so that the number of sites touching the exterior of $|\partial S_{n}|$ ( ie $|\partial S_{n+1}|$ with the acute corners removed) is at least $j$: if this is true, we can then draw straight lines heading toward the exterior. For each positive integer $j$, we thus introduce $n_{0}(j)$ the least such nonnegative integer, and we have
  382: 
  383: $\forall N\geq n_{0}(j),\quad A_{j,\sigma}(n_{0}(j),N)\neq\varnothing.$
  384: 
  385: Note that $n_{0}(j)=0$ for $j=1,\ldots,6$, and that $n_{0}(j)\leq j$. For asymptotics, the exact choice of $n$ is not relevant since anyway, for any fixed $n_{1},n_{2}\geq n_{0}(j)$,
  386: 
  387: $\hat{\mathbb{P}}(A_{j,\sigma}(n_{1},N))\asymp\hat{\mathbb{P}}(A_{j,\sigma}(n_{2},N)).$
  388: 
  389: ###### Remark 5 .
  390: 
  391: Note that Reimer’s inequality implies that for any two integers $j$, $j^{\prime}$, and two color sequences $\sigma$, $\sigma^{\prime}$ of these lengths, we have:
  392: 
  393: $\hat{\mathbb{P}}(A_{j+j^{\prime},\sigma\sigma^{\prime}}(n,N))\leq\hat{\mathbb{P}}(A_{j,\sigma}(n,N))\hat{\mathbb{P}}(A_{j^{\prime},\sigma^{\prime}}(n,N))$
  394: 
  395: (4.2)
  396: 
  397: for any $\hat{\mathbb{P}}$, $n\leq N$ (denoting by $\sigma\sigma^{\prime}$ the concatenation of $\sigma$ and $\sigma^{\prime}$).
  398: 
   45: #### Setting
   46: 
   47: Unless otherwise stated, we will focus on site percolation in two dimensions, on the triangular lattice. This lattice will be denoted by $\mathbb{T}=(\mathbb{V}^{T},\mathbb{E}^{T})$, where $\mathbb{V}^{T}$ is the set of vertices (or “sites”), and $\mathbb{E}^{T}$ is the set of edges (or “bonds”), connecting adjacent sites. We restrict ourselves to this lattice because it is at present the only one for which the critical regime has been proved to be conformal invariant in the scaling limit.
   48: 
   49: The usual (homogeneous) site percolation process of parameter $p$ can be defined by taking the different sites to be black (or occupied) with probability $p$, and white (vacant) with probability $1-p$, independently
[... 3083 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-30T12:36:40

````
query:
Nolin van den Berg 2026 forest fire half-plane with recoveries "no infinite cluster" Graf process arXiv new paper boundary ignitions recoveries near the real line

mode:
extended
````

### TOOL RESULT  2026-12-30T12:36:46

````
Web search results for query: "Nolin van den Berg 2026 forest fire half-plane with recoveries "no infinite cluster" Graf process arXiv new paper boundary ignitions recoveries near the real line"

Links: [{"title":"Two-dimensional forest fires with boundary ignitions Jacob van den Berg∗,","url":"https://arxiv.org/pdf/2407.13652"},{"title":"[New problem] Can boundary fires suppress infinite clusters beyond the pure-growth critical time? · Issue #14685 · OpenRSI-Foundation/physics-commons · GitHub","url":"https://github.com/OpenRSI-Foundation/physics-commons/issues/14685"},{"title":"Centrum Wiskunde & Informatica: Two-dimensional forest fires with boundary ignitions","url":"https://ir.cwi.nl/pub/35753"},{"title":"Two-dimensional forest fires with boundary ignitions","url":"https://link.springer.com/article/10.1007/s00440-025-01407-3"},{"title":"[2210.05642] A 2D forest fire process beyond the critical time","url":"https://arxiv.org/abs/2210.05642"},{"title":"A 2D forest fire process beyond the critical time - Science Explorer Abstract","url":"https://scixplorer.org/abs/2022arXiv221005642V/abstract"},{"title":"A 2D forest fire process beyond the critical time","url":"https://www.researchgate.net/publication/364557006_A_2D_forest_fire_process_beyond_the_critical_time"},{"title":"[1810.08181] Near-critical percolation with heavy-tailed impurities, forest fires and frozen percolation","url":"https://arxiv.org/abs/1810.08181"},{"title":"Forest Fire Model on $\\mathbb{Z}_{+}$ with Delays","url":"https://arxiv.org/pdf/2411.13419"},{"title":"(PDF) Two-dimensional forest fires with boundary ignitions","url":"https://www.researchgate.net/publication/397172845_Two-dimensional_forest_fires_with_boundary_ignitions"}]

I found no new 2026 arXiv paper that proves the half-plane result with recoveries. The closest match is the van den Berg–Nolin paper "Two-dimensional forest fires with boundary ignitions" (arXiv:2407.13652, 2024), which was published in journal form in 2025–2026.

- **What the paper proves:** For the upper half-plane with ignitions along the real line, no infinite occupied clusters (and hence, "no infinite fires") emerge. However, this holds for a version of this process without recoveries.
- **Recoveries:** The abstract says the authors discuss analogs of some of these results for the corresponding models with recoveries, and that their work gives insight into a process considered earlier by Graf. Graf's half-plane work is "Critical heights of destruction for a forest-fire model on the half-plane" (arXiv:1406.1992).
- **Open extension:** A GitHub problem issue states that, without regrowth, almost sure exclusion of infinite clusters is proven, and it cites the paper as explicitly proposing the extension with recovery. This suggests the recovery case in the half-plane is still open as of the sources I found, though that is my inference from a single informal source.
- **Publication:** The journal version appears as Probability Theory and Related Fields, 2025, with DOI 10.1007/s00440-025-01407-3.

Given the search was limited to one query, a follow-up search for "Graf half-plane forest fire recoveries" or a check of arXiv listings from 2026 would be needed to rule out a newer paper that addresses recoveries directly.


````

### TOOL CALL Bash  2026-12-30T12:38:24

````
command:
cd /WORK; cp -r out dl/out_before_revision; cat > rev.py <<'E'
import re
p='out/proof.md';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
def line(start,new):
    global s
    L=s.split('\n');k=[i for i,l in enumerate(L) if l.startswith(start)];assert len(k)==1,(len(k),start)
    L[k[0]]=new;s='\n'.join(L)
rep(" and $\\pi_6(R)=\\pi_6(1,R)$","")
rep("(the Hex lemma)","(for crossings of rectangles and of cone sectors. The version for annuli that Lemma 2 needs is proved in Section 1)")
line("- (F2)","""- (F2) There is a universal power of two $r_0=2^{i_0}\\ge4$ such that, for all radii that are at least $r_0$, $\\pi_6(r_1,r_2)\\pi_6(r_2,r_3)\\le C\\pi_6(r_1,r_3)$ for $r_1<r_2<r_3$, $\\pi_6(r,2R)\\ge c\\,\\pi_6(r,R)$, and $\\pi_6(r/2,R)\\ge c\\,\\pi_6(r,R)$ if $r/2\\ge r_0$ (Nolin, Near-critical percolation in two dimensions, arXiv:0711.4948, Propositions 15 and 16 there, cited as 16 and 17 in later papers, and arXiv:2210.05642, (2.4) and (2.5)). No arm event with an inner radius below $r_0$ is estimated in this proof.
  *Conventions.* Nolin uses rhombi $S_m=\\{|z|_\\infty\\le m\\}$ in the oblique coordinates $a,b$, and he does not prescribe the colours of the end sites of the arms. Since $\\tfrac{\\sqrt3}2|z|_\\infty\\le|z|\\le\\sqrt3|z|_\\infty$, the rhombic annulus $2r\\le|z|_\\infty\\le R/2$ lies in $A(0,r,R)$, and $A(0,r,R)$ lies in $r/2<|z|_\\infty<2R$. So $\\mathcal A_6(0,r,R)$ implies his event with radii $2r$, $R/2$, and it is implied by his event with radii $r/2$, $2R$, whose free end sites are outside $A(0,r,R)$. By his Proposition 15 these two events have probabilities of the same order. So his Propositions 15 and 16 give (F2) for $\\pi_6$. The same remark applies to (F3).""")
rep("- (F3) $\\pi_6(r,R)\\le C(r/R)^{2+\\beta}$ for some $\\beta>0$","- (F3) $\\pi_6(r,R)\\le C(r/R)^{2+\\beta}$ for some $\\beta>0$ and $r_0\\le r<R$")
topo=r"""**Three facts on annuli.** Let $R\ge r+2$, $A=B_r(w)$, $B=B_R(w)$ and $S=B\setminus A$. No site of $A$ is adjacent to $B^c$. A crossing of $S$ is a path in $S$ from a site adjacent to $A$ to a site adjacent to $B^c$. It is completed by one edge to $A$ and one edge to $B^c$. For a set $X$ of sites let $\hat X$ be the union of the sites of $X$ and of the edges and closed triangles with all vertices in $X$.

*(T1) Regions.* $Y=\mathbb R^2\setminus(\hat A\cup\widehat{B^c})$ is an open annulus around $w$. Two disjoint completed crossings cut $Y$ into exactly two regions, which are simply connected. No lattice edge joins a site of $S$ in one region to a site of $S$ in the other.

*Proof.* From $z\ne w$ there is a lattice direction within $30^\circ$ of $w-z$. A step in this direction changes $|z-w|^2$ by at most $1-\sqrt3|z-w|<0$. So $A$ and $B$ are connected. From $z\ne w$ there is also a lattice direction at an angle at most $30^\circ$ to $z-w$, and steps in this direction increase the distance to $w$. So every site of $A^c$ or $B^c$ is joined to sites far away inside the same set. Hence $A^c$ and $B^c$ are connected. A point outside $\hat X$ lies in the interior of a triangle or an edge that has a vertex outside $X$, or is such a vertex, so it is joined to that vertex outside $\hat X$. So $\hat A$ and $\widehat{B^c}\cup\{\infty\}$ are disjoint connected compact subsets of the sphere with connected complements. The complement of their union is an open annulus. A completed crossing is a simple arc in $Y$ that joins its two boundary components. Two disjoint arcs of this kind cut an annulus into two simply connected regions. Lattice edges meet only at sites, so an edge between two sites of $S$ that are not on the crossings meets neither the crossings nor $\hat A\cup\widehat{B^c}$. It stays in one region. $\square$

*(T2) Duality in a region.* Let $c_1,c_2$ be disjoint crossings of $S$, let $\Omega$ be one of the two regions, $S_\Omega$ the set of sites of $S$ in $\Omega$, and $U\subset S_\Omega$. If $U$ contains no crossing of $S$, then there is a path in $S_\Omega\setminus U$ from a site adjacent to $c_1$ to a site adjacent to $c_2$, or a site of $c_1$ is adjacent to a site of $c_2$ (the case of the empty path).

*Proof.* Let $U_a$ be the set of sites of $U$ that are joined inside $U$ to a site adjacent to $A$. By assumption no site of $U_a$ is adjacent to $B^c$. So $V=A\cup U_a$ is finite, connected, and has no site in or adjacent to $B^c$. Let $W$ be the connected component of $V^c$ that contains $B^c$. Call an edge $vz$ with $v\in V$, $z\in W$ a boundary edge. If a triangle has a boundary edge, its third vertex is in $V$, or it is adjacent to $z\in W$ and not in $V$, so it is in $W$. So the triangle has exactly two boundary edges. Joining the midpoints of the two boundary edges in each such triangle gives disjoint simple closed curves. Each boundary edge is crossed by exactly one of them, and no other edge is crossed. Let $\kappa$ be one of them. It meets no edge inside $V$ and no edge inside $W$, so $V$ is on one side of $\kappa$ and $W$ on the other. A boundary edge joins the two sides, so it crosses $\kappa$. Hence $\kappa$ is the only curve. It separates $w\in V$ from $B^c$, so it winds once around $w$.

Follow the endpoints $z\in W$ of the boundary edges along $\kappa$. Two successive ones are equal or adjacent, so they form a closed walk $\rho$ on lattice edges. Moving each midpoint to $z$ along half an edge deforms $\kappa$ into $\rho$ inside the closed triangles that $\kappa$ meets, without touching $w$, because $w\in V$. So $\rho$ winds once around $w$. A site $z$ of $\rho$ is adjacent to $V$, so it is not in $B^c$, and it is not in $A$. So $\rho$ runs in $Y$. If $z\in U$, then $z$ is adjacent to $A$ or to $U_a$, so $z\in U_a\subset V$, which is impossible. So all sites of $\rho$ in $\Omega$ are in $S_\Omega\setminus U$.

If $\rho$ did not visit $c_1\cup c_2$, it would stay in one region by (T1) and would not wind around $w$. So it visits $c_1\cup c_2$, and between two successive visits it stays in one region. Suppose that no piece of $\rho$ between successive visits runs through $\Omega$ from one of $c_1,c_2$ to the other (a single edge is allowed as a piece). Then each piece in $\Omega$ starts and ends on the same completed crossing, and it can be deformed into this crossing, because $\Omega$ together with one of the two arcs is simply connected. This deforms $\rho$ inside $Y$ into a closed curve in $Y\setminus\Omega$, which is simply connected. Then $\rho$ does not wind around $w$, a contradiction. So such a piece exists. Its interior sites, after removal of loops, are the path claimed. If there are none, the piece is an edge between $c_1$ and $c_2$. $\square$

*(T3) Cutting.* Let $c_1,\tau,c_2,\tau'$ be disjoint crossings of $S$ with $\tau$ and $\tau'$ in different regions of $c_1,c_2$. Let $r\le r_1$, $r_1+2\le R_1\le R$. Cut each crossing at its first exit from $B_{R_1}(w)$, that is, keep the part before it, and then keep the part after the last visit to $B_{r_1}(w)$. This gives four disjoint crossings of $A(w,r_1,R_1)$, and the parts of $\tau$ and $\tau'$ are in different regions of the parts of $c_1$ and $c_2$.

*Proof.* The parts are crossings by construction, and they are disjoint. For the regions, take a simple closed curve in $Y$ around $\hat A$, so close to $\hat A$ that it meets each of the four completed crossings only once, on its first edge. This is possible because the rest of a crossing has positive distance from $\hat A$. The first edges of $c_1$ and $c_2$ divide this curve into two arcs, and each region of $c_1,c_2$ contains one of them. So $\tau,\tau'$ are in different regions if and only if their first edges leave $\hat A$ through different arcs. The first cut does not change the first edges, so the parts after the first cut have the same property in $B_{R_1}(w)\setminus A$. The same argument around $\widehat{B_{R_1}(w)^c}$ with the last edges applies to the second cut, which does not change the last edges. $\square$

"""
rep("**Setting (D).**",topo+"**Setting (D).**")
rep(" No site of $A$ is adjacent to $B^c$. Call a path in $S$ a crossing if it starts at a site adjacent to $A$ and ends at a site adjacent to $B^c$."," Crossings are crossings of $S$.",1)
rep("Add to each $\\gamma_i$ the edge of $\\gamma$ to $A$ and the edge of $\\gamma$ to $B^c$. The two arcs, together with the filled sets $A$ and $B^c$, divide the plane into exactly two further regions. So $S\\setminus(\\gamma_1\\cup\\gamma_2)=S'\\sqcup S''$, and no edge joins $S'$ to $S''$, since edges do not cross.",
"Complete each $\\gamma_i$ by the edges of $\\gamma$ to $A$ and to $B^c$. By (T1) the sites of $S\\setminus(\\gamma_1\\cup\\gamma_2)$ split into the sets $S'$ and $S''$ of the two regions, and no edge joins $S'$ to $S''$.")
rep("By duality in the region $S'$ (classes $\\overline\\chi$ and its complement) there is","By (T2) with $U=S'\\cap\\overline\\chi$ there is")
rep("The four disjoint crossings $\\gamma_1,\\tau_1,\\gamma_2,\\tau_4$ of $S$ have this cyclic order. Cut each at its first exit from $B_R(w)$ and then keep the part after its last visit to $B_r(w)$. This gives disjoint crossings $\\gamma_1',\\tau_1',\\gamma_2',\\tau_4'$ of $A(w,r,R)$. The cyclic order is the same, because disjoint crossings of an annulus have the same cyclic order at both ends, and the first cut keeps the starting points and the second keeps the end points. Moreover",
"The disjoint crossings $\\tau_1\\subset S''$ and $\\tau_4\\subset S'$ of $S$ lie in different regions of $\\gamma_1,\\gamma_2$. Cut the four crossings as in (T3) to disjoint crossings $\\gamma_1',\\tau_1',\\gamma_2',\\tau_4'$ of $A(w,r,R)$. Then $\\tau_1'$ and $\\tau_4'$ lie in different regions of $\\gamma_1',\\gamma_2'$. Each of them cuts its region into two parts, so there are four parts, each bounded by one $\\gamma_i'$ and one of $\\tau_1',\\tau_4'$, and each part is one of the two regions of this pair. The cyclic order is $\\gamma_1',\\tau_1',\\gamma_2',\\tau_4'$. Moreover")
rep("and the region of $A(w,r,R)$ between them. If this region has no $\\omega$-vacant crossing, then by duality an","and the part between them. If this part contains no $\\omega$-vacant crossing, then by (T2), with the vacant sites of this part as $U$, an")
rep("occupied path in the region, possibly empty,","occupied path in this part, possibly empty,")
rep("So each of the four regions has an","So each of the four parts contains an")
# Theorem 3
rep("for all $1\\le n_1\\le n_2$.\n\n*Proof.* First, $P(\\mathcal A_6^*(0,m_1,m_2))\\le C(1+\\log(m_2/m_1))\\pi_6(m_1,m_2)$.",
"for all $r_0\\le n_1\\le n_2$, with $r_0=2^{i_0}$ from (F2).\n\n*Proof.* First, $P(\\mathcal A_6^*(0,m_1,m_2))\\le C(1+\\log(m_2/m_1))\\pi_6(m_1,m_2)$ for $r_0\\le m_1\\le m_2$.")
rep("$0\\le i\\le j$. Write $q(i,j)$","$i_0\\le i\\le j$. Write $q(i,j)$")
rep("The annulus $A(w,1,2^{k-1})$ lies in","As $k-1>i\\ge i_0$, the radius $2^{k-1}$ is above $r_0$. The annulus $A(w,r_0,2^{k-1})$ lies in")
rep("so $\\mathcal F(w,1,2^{k-1})$ holds by (R2)","so $\\mathcal F(w,r_0,2^{k-1})$ holds by (R2)")
rep("All three pairs $(0,k-1)$","All three pairs $(i_0,k-1)$")
rep("\\pi_{0,k-1}\\,\\pi_{i,k-2}","\\pi_{i_0,k-1}\\,\\pi_{i,k-2}")
rep("(F3) gives $\\pi_{0,k-1}\\le C'2^{-(2+\\beta)k}$","(F3) gives $\\pi_{i_0,k-1}\\le C'2^{-(2+\\beta)k}$, where $C'$ may depend on the universal number $r_0$. The factor $k$ bounds $1+(k-1-i_0)$")
# Prop 4
rep("for all $8\\le m_0\\le n/8$","for all $8r_0\\le m_0\\le n/8$")
rep("Put $R=\\lfloor m/8\\rfloor\\ge1$. By (G2) and the claim $\\mathcal F(u,1,R)$ occurs.","Put $R=\\lfloor m/8\\rfloor\\ge r_0$. By (G2), the claim and (R1), $\\mathcal F(u,r_0,R)$ occurs.")
rep("These two events, $\\mathcal F(u,1,R)$","These two events, $\\mathcal F(u,r_0,R)$")
rep("\\cap\\mathcal F(u,1,R))","\\cap\\mathcal F(u,r_0,R))"); rep("P(\\mathcal F(u,1,R))","P(\\mathcal F(u,r_0,R))")
rep("By (G3) and the claim $\\mathcal F(u,1,R)$ occurs.","For $n\\ge n_0$ we have $R\\ge r_0$. By (G3), the claim and (R1), $\\mathcal F(u,r_0,R)$ occurs.")
rep("to distance $n/64$ and $\\mathcal F(u,1,R)$ are","to distance $n/64$ and $\\mathcal F(u,r_0,R)$ are")
# zeta
i=s.index("For ignition rate $\\zeta\\in(0,\\infty)$, (F5) holds");j=s.index("**Consequence.**")
s=s[:i]+r"""This proves the second statement of Corollary 5.

*Ignition rate $\zeta\in(0,\infty)$.* Let the ignition clocks have rate $\zeta$ and the growth clocks rate one. We go through the proof.

- Sections 1 and 2 and Proposition 4 concern only $\omega$ and $\sigma$, which are functions of the growth clocks. So $r_0$, $d$, $\delta$, $m_0$, $c_*$ and the $n_0$ of Proposition 4 do not depend on $\zeta$.
- (F5) holds with the bound $C\zeta r^{-25/24}$. This is the form of Lemma 3.1 in arXiv:2407.13652, which is stated for each $\zeta\in(0,\infty)$.
- Lemma 6(a) becomes $P(G_n)\le C\zeta n^{-1/24}$, by the same union bound.
- In Lemma 6(b), $P(\text{(i)})\ge e^{-C\zeta d_0t_c}$, and (ii) fails with probability at most $C\zeta(d_0^{-1/24}+n^{-1/24})$. Choose $d_0=d_0(\zeta)$ and then $n_0(\zeta)$ so that this is at most $1/2$. Then $P(N_{x,y})\ge c(\zeta)>0$. Also $P(T_x)=1-e^{-2\zeta s}>0$. The three groups of clocks are still independent, and the second moment uses only the arms. So $P(E_n)\ge c(s,\zeta)>0$ for $n\ge n_0(\zeta)$.
- Lemma 6(c), Lemma 6(d) and Lemma 7 are statements about single realisations, and the rate does not enter.
- In Section 6 the choices of $K$ and $s$ use growth clocks only. The choices of $n_1$ and $M$ use $P(G_n)\le C\zeta n^{-1/24}$ and $c(s,\zeta)$. Both are possible for fixed $\zeta$.

So the conclusion holds up to the same time $t_c+\delta$. The case $\zeta=\infty$ is not covered. $\square$

"""+s[j:]
open(p,'w').write(s)

p='out/verify.py';s=open(p).read()
rep('''    """for the extreme positions of x: ball inclusions (G1), (G2), (G4) used in Proposition 4"""
    bad = 0; tested = 0
''','''    """for the extreme positions of x: (G1), (G4), and the inclusion of every site of the ball in (G2)"""
    bad = 0; tested = 0
''')
rep("        x = (-2*n+off, 1); y = (2*n, 1)\n","        x = (-2*n+off, 1); y = (2*n, 1); inD = membership(x, y, n)\n")
rep("bad += not all(in_D(z, x, y, n) for z in ring(u, k))","bad += not all(inD(z) for z in full_ball(u, k))")
i=s.index("_ring = {}");j=s.index("def check_bulk_balls")
s=s[:i]+'''_ball = {}
def full_ball(u, k):
    """all sites of B_k(u), the centre and the interior included"""
    if k not in _ball: _ball[k] = ball((0, 0), k)
    return ((u[0]+a, u[1]+b) for a, b in _ball[k])
def membership(x, y, n):
    memo = {}
    def f(z):
        if z not in memo: memo[z] = in_D(z, x, y, n)
        return memo[z]
    return f
'''+s[j:]
rep("x, y = (-2*n, 1), (2*n, 1); bad = t = 0","x, y = (-2*n, 1), (2*n, 1); bad = t = 0; inD = membership(x, y, n)")
rep("bad += not all(in_D(z, x, y, n) for z in ring(u, n//32))","bad += not all(inD(z) for z in full_ball(u, n//32))")
rep("exact inclusions at n=256, 512:","exact inclusions, every site of every ball, at n=256, 512:")
rep('''def recursion(expo, d, J=60, c0=1.0, c1=1.0):
    """''','''def recursion(expo, d, J=60, c0=1.0, c1=1.0):
    """model with all constants 1, where the index 0 stands for the smallest radius r_0 of Theorem 3.
    ''')
# duality test
rep("def control_lemma(",'''def duality_test(rng, count):
    """(T2) for two straight crossings along lattice directions: exactly one of the two alternatives holds"""
    bad = first = second = 0
    for _ in range(count):
        r = rng.randint(1, 4); R = r+rng.randint(2, 9); k = rng.randint(1, 3); p = rng.uniform(0.3, 0.7)
        S = [z for z in ball((0, 0), R) if nsq(*z) >= r*r]
        c1 = {z for z in S if z[1] == 0 and z[0] > 0}
        d = NB[k]; c2 = {z for z in S if z[0]*d[1] == z[1]*d[0] and z[0]*d[0]+z[1]*d[1] > 0}
        sect = {z for z in S if z[1] > 0 and z[0]*d[1]-z[1]*d[0] > 0}       # strictly between the two rays
        U = {z for z in sect if rng.random() < p}
        a = any(any(nsq(*y) < r*r for z in c for y in nbrs(z)) and any(nsq(*y) >= R*R for z in c for y in nbrs(z))
                for c in components(U))
        t1 = {y for z in c1 for y in nbrs(z)}; t2 = {y for z in c2 for y in nbrs(z)}
        b = bool(t1 & c2 and k < 3) or any(c & t1 and c & t2 for c in components(sect - U))
        bad += a == b; first += a; second += b
    return bad, first, second

def control_lemma(''')
rep("    ok2 = sane and bad == 0","    du = duality_test(random.Random(22), 3000)\n    print(f'  duality (T2) on 3000 random sectors: {du[1]} crossed, {du[2]} blocked, {du[0]} violations')\n    ok2 = sane and du[0] == 0 and min(du[1:]) > 300 and bad == 0")
open(p,'w').write(s)
E
python3 -I rev.py && cat > dev2.py <<'E'
import sys,random,time,importlib.util
sys.dont_write_bytecode=True
sp=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v)
t=time.time();w=sys.argv[2]
if w=='d': print(v.duality_test(random.Random(22),3000))
if w=='g': print(v.check_geometry(256),v.check_geometry(256,frac=2))
if w=='h': print(v.check_geometry(512))
if w=='b': print(v.check_bulk_balls(256,random.Random(1)),v.check_bulk_balls(512,random.Random(1),1000))
print(w,round(time.time()-t,1))
E
for w in d g h b; do timeout 110 python3 -I dev2.py out/verify.py $w & done; wait; grep -c ";" out/proof.md; grep -n "F(u,1,R)\|pi_{0,\|pi_6(1\|pi_6(R)\|region" out/proof.md | cut -c1-140 | tail -22
````

### TOOL RESULT  2026-12-30T12:38:34

````
(0, 14703) (768, 14703)
g 0.5
(0, 59376)
h 0.7
(0, 1697, 1303)
d 0.8
[1]   Done                    timeout 110 python3 -I dev2.py out/verify.py $w
[2]   Done                    timeout 110 python3 -I dev2.py out/verify.py $w
[3]-  Done                    timeout 110 python3 -I dev2.py out/verify.py $w
(0, 3000) (0, 1000)
b 9.8
[4]+  Done                    timeout 110 python3 -I dev2.py out/verify.py $w
0
27:- (F1) Russo-Seymour-Welsh bounds at density $1/2$, Harris' inequality, and duality on the triangular lattice (for crossings of rectangle
40:*(T1) Regions.* $Y=\mathbb R^2\setminus(\hat A\cup\widehat{B^c})$ is an open annulus around $w$. Two disjoint completed crossings cut $Y$
42:*Proof.* From $z\ne w$ there is a lattice direction within $30^\circ$ of $w-z$. A step in this direction changes $|z-w|^2$ by at most $1-
44:*(T2) Duality in a region.* Let $c_1,c_2$ be disjoint crossings of $S$, let $\Omega$ be one of the two regions, $S_\Omega$ the set of sit
50:If $\rho$ did not visit $c_1\cup c_2$, it would stay in one region by (T1) and would not wind around $w$. So it visits $c_1\cup c_2$, and
52:*(T3) Cutting.* Let $c_1,\tau,c_2,\tau'$ be disjoint crossings of $S$ with $\tau$ and $\tau'$ in different regions of $c_1,c_2$. Let $r\l
54:*Proof.* The parts are crossings by construction, and they are disjoint. For the regions, take a simple closed curve in $Y$ around $\hat 
64:*(a) Two crossings of $\gamma$.* Let $p\in A$ be a passage site. The path $\gamma$ starts and ends outside $D$, so outside $B$. Follow $\
68:*(c) A crossing in $\chi$.* The passage site $p$ is in $\overline\chi$, so it is in $\chi$ or has a neighbour in $\chi$. By hypothesis $\
74:*(f) Dropping one ring.* If $\tau_4$ has no defect put $s=m_2$. Otherwise let $s$ be the integer part of the smallest distance from $w$ t
128:All these paths lie in Bulk (for the first kind by (G4)). The vertical crossing at $x$ starts within distance $n/8$ of $x$, since $1/81+
145:*Claim.* If $B_R(u)\subset D$ with an integer $R\ge1$, then $(\omega,\sigma)\in\mathcal F(u,1,R)$. Take for $Q$ the passage sites in $A(
````

## ASSISTANT  2026-12-30T12:38:52

The proof edits are in and the new duality and whole-ball tests pass. Now I'm running the full checker alongside the remaining repeat searches.

### TOOL CALL Bash  2026-12-30T12:38:56

````
command:
cd /WORK/out; UA="Mozilla/5.0 (compatible; generic-research-client)"; T=/TOOLS; F=../dl/final2; mkdir -p $F
(python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../runs/exit2.txt) &
(curl -s -m 60 -A "$UA" "https://api.openalex.org/works?filter=cites:W4415766065|W4305039043|W224140064&select=title,publication_year&per-page=50" -o $F/oa.json) &
(curl -s -m 60 -A "$UA" "https://api.semanticscholar.org/graph/v1/paper/arXiv:2407.13652/citations?fields=title,year&limit=100" -o $F/s2.json) &
(curl -sL -m 60 -A "$UA" "http://export.arxiv.org/api/query?search_query=au:Nolin_P+AND+cat:math.PR&sortBy=submittedDate&sortOrder=descending&max_results=12" -o $F/ax.xml) &
(python3 -I $T/list_issues.py PC-91506 > $F/iss.txt) & wait
cat ../runs/exit2.txt check_output.txt; tail -2 $F/iss.txt; head -c 200 $F/s2.json; echo
python3 -I - $F <<'E'
import json,sys,re
d=sys.argv[1]
for r in json.load(open(d+'/oa.json'))['results']: print(r['publication_year'],r['title'][:100])
x=open(d+'/ax.xml').read(); print([re.sub(r'\s+',' ',t)[:80] for t in re.findall(r'<title>(.*?)</title>',x,re.S)])
E
date -u
````

### TOOL CALL WebSearch  2026-12-30T12:38:57

````
query:
critical percolation half-plane boundary cluster destroyed then sprinkling small density no crossing six-arm boundary self-destructive percolation half-plane theorem

mode:
standard
````

### TOOL RESULT  2026-12-30T12:40:26

````
[1]   Done                    ( python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../runs/exit2.txt )
[2]   Done                    ( curl -s -m 60 -A "$UA" "https://api.openalex.org/works?filter=cites:W4415766065|W4305039043|W224140064&select=title,publication_year&per-page=50" -o $F/oa.json )
[3]   Done                    ( curl -s -m 60 -A "$UA" "https://api.semanticscholar.org/graph/v1/paper/arXiv:2407.13652/citations?fields=title,year&limit=100" -o $F/s2.json )
[4]-  Done                    ( curl -sL -m 60 -A "$UA" "http://export.arxiv.org/api/query?search_query=au:Nolin_P+AND+cat:math.PR&sortBy=submittedDate&sortOrder=descending&max_results=12" -o $F/ax.xml )
[5]+  Done                    ( python3 -I $T/list_issues.py PC-91506 > $F/iss.txt )
exit 0
arm test on painted sectors vovvov, vovovv, vovvvv, oovvov: [True, False, False, False]
  pathwise comparison: 150 forest-fire runs, 12111 left limits compared, 0 violations, whole cluster erased at once: True
  negative control (regrowth ignored): violated in 14 of 20 runs
CLAIM 1: PASS (finite tests of the comparison Lemma 7 and the exponent arithmetic. The theorem rests on proof.md)
  duality (T2) on 3000 random sectors: 1697 crossed, 1303 blocked, 0 violations
  six-arm lemma: 330 crossed rooted clusters, 1044 annuli of width at least 5, 0 violations, thickest annulus 18
  negative control (centres that are not passage sites): conclusion fails for 68 of 143
CLAIM 2: PASS (random instances. The lemma rests on proof.md)
  dyadic inclusions for all i<j<=40: True. Model recursion with exponent 35/12: sup ratio below 2 up to 2^60 and 2^90: True
  negative control (exponent 1.9, below 2): recursion blows up: True
CLAIM 3: PASS (inclusions exact, recursion in a model with all constants 1. Theorem 3 rests on proof.md)
  exact inclusions, every site of every ball, at n=256, 512: 78079 tests, 0 failures. Every crossing has a passage site: True
  negative control (balls of radius m/2): 768 failures
CLAIM 4: PASS (geometry of the bound. The probability estimate rests on proof.md)
  burnt frame: static event NC in 119 of 150 runs with delta=0.10. Runs with NC and a later crossing: 0
  negative control (delta=1.2, far too large): a crossing appears in 38 of 40 runs. Scale windows disjoint: True
CLAIM 5: PASS (finite end-to-end runs. The corollary rests on proof.md)
time below 600 s: True
0 issue(s) name PC-91506
{"offset": 0, "data": []}

2024 Percolation of discrete GFF in dimension two I. Arm events in the random walk loop soup
2024 Percolation of discrete GFF in dimension two II. Connectivity properties of two-sided level sets
2021 Frozen percolation on the binary tree is nonendogenous
2014 Forest-fire models and their critical limits
2025 Mini-Workshop: Geometry of Random Fields and Random Walk Clusters: New Horizons
2025 Two-dimensional forest fires with boundary ignitions
2026 Tightness of bulk crossing heights for the planar discrete Gaussian free field
['arXiv Query: search_query=au:"Nolin P" AND cat:math.PR&amp;id_list=&amp;start=0&']
Wed Dec 30 12:40:26 UTC 2026
````

### TOOL RESULT  2026-12-30T12:40:32

````
Web search results for query: "critical percolation half-plane boundary cluster destroyed then sprinkling small density no crossing six-arm boundary self-destructive percolation half-plane theorem"

Links: [{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10276377"},{"title":"cuny.edu","url":"https://shirshendu.ccny.cuny.edu/PDF Files/HalfSpaceCritPerc.pdf"},{"title":"Pivotal, cluster and interface measures for critical planar percolation","url":"https://arxiv.org/pdf/1008.1378"},{"title":"br.arxiv.org","url":"https://br.arxiv.org/pdf/0706.4105"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1704.01561v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0604487v1"},{"title":"Diffusivity and metric exponents for slightly supercritical percolation in high dimensions","url":"https://arxiv.org/pdf/2611.30115"},{"title":"Entropy and singularity of spectral and pivotal sets in planar percolation","url":"https://arxiv.org/pdf/2609.15388"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/math/0604487"},{"title":"Planar random-cluster model: fractal properties of the critical phase","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8595197/"}]

The search did not turn up the specific result you asked about: a theorem on a critical half-plane boundary cluster being destroyed by sprinkling, or a "self-destructive" percolation half-plane theorem. The results cover related background only.

- **Half-plane arm exponents:** A Chatterjee–Hanson paper studies critical clusters in half-spaces. It finds that the probability of an open connection from the origin to a distant boundary scales as a power law, and it discusses the one-arm exponent in the half-plane. In this paper, we study the properties of critical clusters in high-dimensional half-spaces and boxes. In half-spaces, we show that the probability of an open connection ("arm") from 0 to the boundary of a sidelength n box scales as n^-3. That paper is about high dimensions, so it is not the planar setting you described.
- **Planar boundary arms:** A paper on planar critical percolation uses half-plane three-arm events to control boundary closeness, and it notes that near-self-touching of an open arm would imply a six-arm event. As usual, boundary closeness can easily be excluded using the 3-arm half-plane event.
- **Six-arm and sprinkling:** A 2026 preprint on planar percolation states that the critical six-arm gap holds in both models. A separate 2026 preprint on supercritical high-dimensional percolation discusses sprinkling, where when the parameter increases from p_c to p, a spanning cluster of p_c-percolation is studied under monotone coupling. Neither addresses the half-plane boundary-cluster statement.

A search using terms such as "self-destructive percolation" or "boundary cluster sprinkling half-plane" might find the source, most likely a recent arXiv paper.


````

### TOOL CALL Bash  2026-12-30T12:40:52

````
command:
cd /WORK; cat > rev2.py <<'E'
import json
def ed(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/proof.md',[(" Crossings are crossings of $S$."," In this proof a crossing means a crossing of $S$."),
("## 7. What is new and what is not\n\n- Known: the scheme of Section 6,","## 7. What is new and what is not\n\n- Known: the scheme of Sections 4 to 6, which follow the proof of Theorem 1.4 in arXiv:2407.13652 closely,")])
ed('out/README.md',[
("## Idea\n","**Status of the evidence.** All five claims below are proved in `proof.md`, and the result rests on that written proof. The program `verify.py` tests finite consequences only. It cannot test the probability bounds of Theorem 3 and Proposition 4.\n\n## Idea\n"),
("\n\nAll five are proved in `proof.md`. The program tests finite consequences of them and does not replace the proof.",""),
("has probability at most $C(1+\\log(n_2/n_1))\\pi_6(n_1,n_2)$.","has probability at most $C(1+\\log(n_2/n_1))\\pi_6(n_1,n_2)$ for all radii $n_2\\ge n_1\\ge r_0$, with a universal $r_0$."),
("For claim 2 it tests the six-arm conclusion on random crossed clusters with a separate arm-finding routine.","For claim 2 it tests the six-arm conclusion on random crossed clusters with a separate arm-finding routine, and the duality fact (T2) on random sectors."),
("For claim 4 it tests the ball inclusions exactly.","For claim 4 it tests exactly that every site of each ball used lies in the domain, at $n=256$ and $512$."),
("The scale scheme and the cone sites come from this paper.","Sections 4 to 6 of `proof.md` (early fires, second moment over cone sites, one burnt semicircuit per scale, independent scales) follow the proof of its Theorem 1.4 closely and are not claimed as new."),
("The same $\\delta$ works for every ignition rate $\\zeta\\in(0,\\infty)$.","The same $\\delta$ works for every ignition rate $\\zeta\\in(0,\\infty)$, which goes beyond the question (details at the end of Section 6)."),
])
d=json.load(open('out/summary.json'))
d["checker_note"]="The theorem rests on the written proof in proof.md. verify.py tests finite consequences only (pathwise comparison in simulated fires, the six-arm lemma and duality on random instances, exact ball inclusions, induction bookkeeping, end-to-end burnt frames), each claim with a negative control, and cannot test the probability bounds of Theorem 3 and Proposition 4."
n=d["notes"]
n[1]="Hypotheses: the rules of Graf's Definition 4 without translation invariance. Published percolation facts (F1) to (F5) are used as stated in the sources, arm events only with inner radius at least a universal r_0. The planar topology needed for the six-arm lemma is proved in Section 1"
n[3]+=". Sections 4 to 6 of the proof follow the proof of Theorem 1.4 of arXiv:2407.13652 closely and are not claimed as new"
json.dump(d,open('out/summary.json','w'),indent=1)
s=open('out/sources.md').read().rstrip()+"""

# Search repeated on 2026-12-30, 12:36 to 12:41 UTC
- Public issues: none names this problem.
- Semantic Scholar lists no paper citing arXiv:2407.13652. The OpenAlex list of papers citing arXiv:2407.13652, arXiv:2210.05642 or arXiv:1406.1992 has 7 titles, none on this statement.
- Two web searches (the statement with the authors and the year 2026, and the static percolation statement behind it) found no proof.
- An arXiv listing by author returned nothing usable.
"""
open('out/sources.md','w').write(s)
open('out/log.md','a').write("""- 2026-12-30 12:35 UTC. Revision after the review report, which found no fatal gap and seven minor points.
- Point 1 (six arms at inner radius 1). Theorem 3 and Proposition 4 now use only inner radii at least a universal r_0, so the small-radius fact is not needed. The conventions for arm events are compared in (F2).
- Point 2 (planar topology). Section 1 now proves the three facts used: regions between crossings, duality in a region, and cutting of crossings. The checker tests the duality fact on 3000 random sectors.
- Point 3 (role of the checker). The README states at the top that the result rests on the written proof.
- Point 4 (ball inclusions). The checker now tests every site of every ball, not only the outer ring.
- Point 5 (all ignition rates). The argument is written out step by step at the end of Section 6.
- Point 6 (control for the six-arm test). The report asked for no action and none was taken.
- Point 7 (possible follow-up by other authors). The search was repeated and found nothing new. It should be repeated on the day of release.
- The README now says that Sections 4 to 6 follow the known proof without regrowth closely.
- 2026-12-30 12:39 UTC. Checker rerun: exit code 0, all five claims pass. Output saved.
""")
E
python3 -I rev2.py; cat >> notes.md <<'E'
## Revision 12:35-12:42 UTC: all points of notes_review.md handled (r_0 instead of radius 1, T1-T3 proved, full balls, zeta section, README status, search repeated). Copy of the old out/ in dl/out_before_revision.
E
cd out; rm -rf __pycache__; grep -c ";" *.md; python3 -I -c "
import json;t=open('summary.json').read();d=json.loads(t);print(d['setup field'],d['claim'],';' in t,len(d['title']))"; grep -n "notes_review.md\|notes_plan.md\|notes_statement.md\|notes_literature.md\|list_issues.py" *.md *.json verify.py; ls -l --time-style=+%T verify.py check_output.txt proof.md; grep -c PASS check_output.txt; ls; sed -n '27,32p' proof.md | cut -c1-400; sed -n '95,99p' proof.md
````

### TOOL RESULT  2026-12-30T12:40:52

````
README.md:0
log.md:0
proof.md:0
sources.md:0
[setup value] full solution False 93
-rw-rw-r-- 1 user user  1605 12:40:26 check_output.txt
-rw-rw-r-- 1 user user 41367 12:40:52 proof.md
-rw-rw-r-- 1 user user 23601 12:38:24 verify.py
5
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
- (F1) Russo-Seymour-Welsh bounds at density $1/2$, Harris' inequality, and duality on the triangular lattice (for crossings of rectangles and of cone sectors. The version for annuli that Lemma 2 needs is proved in Section 1): if a simply connected region of the lattice is bounded by four consecutive arcs, then either a vacant path joins the first and the third arc, or an occupied path joins the s
- (F2) There is a universal power of two $r_0=2^{i_0}\ge4$ such that, for all radii that are at least $r_0$, $\pi_6(r_1,r_2)\pi_6(r_2,r_3)\le C\pi_6(r_1,r_3)$ for $r_1<r_2<r_3$, $\pi_6(r,2R)\ge c\,\pi_6(r,R)$, and $\pi_6(r/2,R)\ge c\,\pi_6(r,R)$ if $r/2\ge r_0$ (Nolin, Near-critical percolation in two dimensions, arXiv:0711.4948, Propositions 15 and 16 there, cited as 16 and 17 in later papers, an
  *Conventions.* Nolin uses rhombi $S_m=\{|z|_\infty\le m\}$ in the oblique coordinates $a,b$, and he does not prescribe the colours of the end sites of the arms. Since $\tfrac{\sqrt3}2|z|_\infty\le|z|\le\sqrt3|z|_\infty$, the rhombic annulus $2r\le|z|_\infty\le R/2$ lies in $A(0,r,R)$, and $A(0,r,R)$ lies in $r/2<|z|_\infty<2R$. So $\mathcal A_6(0,r,R)$ implies his event with radii $2r$, $R/2$, a
- (F3) $\pi_6(r,R)\le C(r/R)^{2+\beta}$ for some $\beta>0$ and $r_0\le r<R$ (arXiv:2210.05642, (2.12), after colour switching). The exponent is $35/12$ (Smirnov and Werner, arXiv:math/0109120, Theorem 4).
- (F4) In cones: $\pi(r_1,r_2)\pi(r_2,r_3)\le C\pi(r_1,r_3)$, and $\pi(\cdot,\cdot)$ changes by at most a constant factor when a radius is changed by a bounded factor. $\pi(k)\le C\pi(n)/\pi(k,n)$ and $\sum_{k=1}^n\pi(k,n)^{-1}\le Cn$ (arXiv:2407.13652, (2.9), (2.10) and Lemma 2.1, where $60^\circ>30^\circ$ is used, the exponent being $1/2$). In particular $n\pi(n)\ge c$ and $\sum_{k\le n}\pi(k)\l
- (F5) Let $v$ be a lowest site and $r\ge1$. The probability that an ignition neighbour of $v$ rings at some $t\le t_c$ at which the pure growth configuration (all sites that have rung before $t$) has an occupied path in $H$ from $v$ to distance $r$ is at most $Cr^{-25/24}$ (arXiv:2407.13652, Lemma 3.1, exponent $13/12-\varepsilon$ with $\varepsilon=1/24$. That paper places forest and ignition row
If $\mathcal F(0,2^i,2^j)$ holds with $Q$ and $Q\cap A(0,2^{i+3},2^{j-3})=\emptyset$, then $\mathcal A_6^*(0,2^{i+3},2^{j-3})$ holds. This has probability at most $c_0(1+j-i)\pi_{i,j}$.

Otherwise there are $k$ with $i+3\le k\le j-4$ and $w\in Q$ with $2^k\le|w|<2^{k+1}$. Then $\sigma_w=1$. As $k-1>i\ge i_0$, the radius $2^{k-1}$ is above $r_0$. The annulus $A(w,r_0,2^{k-1})$ lies in $\{2^{k-1}\le|z|<\tfrac52 2^k\}\subset A(0,2^i,2^j)$, so $\mathcal F(w,r_0,2^{k-1})$ holds by (R2). By (R1), $\mathcal F(0,2^i,2^{k-2})$ and $\mathcal F(0,2^{k+2},2^j)$ hold. The three events and $\{\sigma_w=1\}$ depend on disjoint sets of sites, so they are independent. All three pairs $(i_0,k-1)$, $(i,k-2)$, $(k+2,j)$ come earlier in the induction. There are at most $c_14^k$ sites $w$. So this case has probability at most
$$c_1d\sum_{k=i+3}^{j-4}4^kC^3\,k\,(k-1-i)(j-k-1)\,\pi_{i_0,k-1}\,\pi_{i,k-2}\,\pi_{k+2,j}
\le c_2C^3d\,(1+j-i)\,\pi_{i,j}\sum_{k\ge3}k^24^k2^{-(2+\beta)k}.$$
````

### TOOL CALL Bash  2026-12-30T12:40:56

````
command:
cd /WORK/out; sed -i 's/2026-12-30 12:39 UTC. Checker rerun/2026-12-30 12:40 UTC. Checker rerun/' log.md; tail -2 log.md; ls -a
````

### TOOL RESULT  2026-12-30T12:40:56

````
- The README now says that Sections 4 to 6 follow the known proof without regrowth closely.
- 2026-12-30 12:40 UTC. Checker rerun: exit code 0, all five claims pass. Output saved.
.
..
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

## ASSISTANT  2026-12-30T12:40:58

Done.
