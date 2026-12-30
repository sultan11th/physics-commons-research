# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91363. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-30T01:08:54 to 2026-12-30T01:27:26.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-30T01:08:55

[Instruction text removed. It starts the work on PC-91363 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-30T01:08:58

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null; wc notes_plan.md notes_statement.md notes_literature.md input/*; python3 -I /TOOLS/list_issues.py PC-91363 | head -40; ls [agent-state path redacted]

description:
List folder contents and check public issues
````

### TOOL CALL Bash  2026-12-30T01:08:58

````
command:
cd /WORK; cat notes_plan.md | head -150

description:
Read the plan
````

### TOOL RESULT  2026-12-30T01:08:59

````
Wed Dec 30 01:08:58 UTC 2026
.:
total 212
drwxrwxr-x    6 user user  4096 Dec 30 01:08 .
drwxrwxr-x 1469 user user 69632 Dec 30 01:08 ..
-rw-rw-r--    1 user user  6518 Dec 30 01:01 notes_statement.md
-rw-rw-r--    1 user user  8718 Dec 30 01:04 code_search.md
drwxrwxr-x    4 user user  4096 Dec 30 01:06 dl
-rwxrwxr-x    1 user user 17768 Dec 30 01:00 gsum
-rw-rw-r--    1 user user  1271 Dec 30 01:00 gsum.cpp
drwxrwxr-x    2 user user  4096 Dec 30 00:55 input
drwxrwxr-x    2 user user  4096 Dec 30 01:02 out
-rw-rw-r--    1 user user  1128 Dec 30 00:59 pdftxt.py
-rw-rw-r--    1 user user  3772 Dec 30 01:02 notes_plan.md
-rw-rw-r--    1 user user  5448 Dec 30 01:08 notes_literature.md
-rwxrwxr-x    1 user user 21512 Dec 30 00:58 probe
-rw-rw-r--    1 user user  2082 Dec 30 00:58 probe.cpp
drwxrwxr-x    2 user user  4096 Dec 30 01:00 runs

input:
total 36
drwxrwxr-x 2 user user 4096 Dec 30 00:55 .
drwxrwxr-x 6 user user 4096 Dec 30 01:08 ..
-rw-rw-r-- 1 user user    2 Dec 30 00:55 accepted_results.json
-rw-rw-r-- 1 user user 2616 Dec 30 00:55 problem.json
-rw-rw-r-- 1 user user 1195 Dec 30 00:55 proposal_comments.md
-rw-rw-r-- 1 user user 5029 Dec 30 00:55 proposal_issue.md
-rw-rw-r-- 1 user user  102 Dec 30 00:55 related_index.md
-rw-rw-r-- 1 user user    2 Dec 30 00:55 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 30 01:02 .
drwxrwxr-x 6 user user 4096 Dec 30 01:08 ..
-rw-rw-r-- 1 user user  905 Dec 30 01:08 log.md
-rw-rw-r-- 1 user user 1608 Dec 30 01:08 sources.md
   49   679  3772 notes_plan.md
   70  1100  6518 notes_statement.md
   52   847  5448 notes_literature.md
    0     1     2 input/accepted_results.json
   37   327  2616 input/problem.json
   20   198  1195 input/proposal_comments.md
   58   737  5029 input/proposal_issue.md
    3    16   102 input/related_index.md
    0     1     2 input/related_issues.json
  289  3906 24684 total
0 issue(s) name PC-91363
````

### TOOL RESULT  2026-12-30T01:08:59

````
[setup line removed]

## Main target
Theorem. In the stated model on Z (one-site i.i.d. start, trap density q=1-p) there are q0>0 and C such that for q<=q0 the label at zero
is ever annihilated with probability at most Cq. So the answer to the question is yes, and p_c<1 for d=1, lambda_B=0, M=infinity, N=0.

## What counts as settled
A complete proof of positive survival probability at some fixed p<1 on the infinite line, uniform in time. No explicit p is asked for.

## Routes
Route 1 (chosen): scale induction on the one-sided persistence probability h(T)=P(no cluster reaches 0 from the right by T).
1. The site dynamics on {-1,0,1} is monotone, also with sinks: routine (short case check, related to Lemma 5 of 2305.19333).
2. A trap alive at T separates left and right into independent systems: routine.
3. h(KT) <= K^(-gamma) h-bound(T) for gamma in (1/4,1/2), q small. This was the hard step. A chain is worked out in the brief, steps 4 to 7.
   No open step is left that I can see, but it is a sketch and has not been checked line by line.
4. E[S_0 | trap at 0] is bounded uniformly in small q (S_0 = labels killed by the trap), since h^2 is summable in the length scale: routine.
5. Mass transport gives P(label killed) = q E[S_0 | trap at 0] <= Cq: known (Lemmas 6 and 7 of 2305.19333, unimodular mass transport).
Route 2: renormalise at time about q^-2 to a system with trap ratio about q^2 and iterate.
   Finite-range dependence is routine. Control of rare dense trap blocks is open (a block of k traps may last a time exponential in k).
Route 3: pathwise count of arrivals, where each trap costs at most a bounded number of arrivals. Routine up to scale 1/q.
   Open beyond it, because the arrival count grows only like log T while the number of traps grows like q sqrt(T).

## Probe
- Monotonicity: 0 violations in 20,000 random ordered pairs (shared arrows, ring of 12).
- h(T) sqrt(T) stays near 0.8 to 1 for q=0 and 0.02 up to T=4096 and grows slowly for q=0.05 and 0.1. The proof needs decay faster than T^(-1/4).
- Killed label fraction on a ring of 20,000 at T=10^4: 0.049 (q=.02), 0.116 (q=.05), 0.261 (q=.1). This is close to linear in q.
- sum_y g_y(T), the key sum of the hard step, stays between 1.1 and 2.0 for q=.02 and .1 and does not grow from T=100 to 1600.
- No sign of a counterexample. For q=.3 the killed fraction reaches .94 by T=10^4, so only small q should be claimed.
Scripts: probe.cpp, gsum.cpp. Logs: runs/. The simulations support the steps and are not part of the proof.

## The bar
arXiv 2305.19333, Theorem 1 (Section 1.4): transition at an implicit p_c, with no proof that p_c<1. Simulations there suggest p_c in (.6,.8).
No later paper with an answer was found in four web searches. The citing-papers service failed, so the next stage should retry it.

## Open statement
"Even showing that p_c<1 on Z with lambda_B=0 would be interesting." (arXiv 2305.19333, Section 1.5, after Question 4, symbols transcribed)

## Risks
- A constant or boundary case in the induction may need repair (order of choice gamma, s, r(K), K, q0). There is slack in gamma.
- The proof covers d=1 with stationary traps only, which is the whole question here. Question 4 for other d and lambda_B>0 stays open.
- Verification is by an expert reader, so the write-up must be complete. The code can only check finite parts.
- The entry is one day old and the argument is short, so someone else may post first.

## Problem faults
Minor. The second listed source (Fang dissertation) seems not to treat this model: a keyword search of my rough text extraction found no
mention of DLACS or of Ahn et al. Its role tag is only "background", so this is no reason for a challenge. The statement is unambiguous.
````

### TOOL CALL Bash  2026-12-30T01:08:59

````
command:
cd /WORK; cat notes_statement.md | head -200

description:
Read the brief
````

### TOOL RESULT  2026-12-30T01:08:59

````
# Brief for PC-91363

## Exact statement (from input/problem.json)
Independently at each site of Z put one walker A with probability p, otherwise a stationary trap B. Every mobile cluster performs a
continuous-time simple symmetric nearest-neighbor walk of total jump rate one, independent until collision. Two clusters meeting merge
permanently, keep all labels, and continue at total rate one regardless of mass. On entering a trap the whole cluster disappears together
with that trap, leaving an empty site. Departures leave empty sites. Condition on an initial A at zero.
**Does there exist 0<p<1 for which its label has positive probability of never being annihilated?**
Success (proposal): a proof of S_t(p) >= eps > 0 uniformly in t at one fixed p<1 on the infinite line (or S_t(p) -> 0 for every p<1).
Simulation alone does not count. verification = expert, status open, no earlier issue on the problem.

## Target theorem (answer: YES)
There are q0>0 and C with P(label at 0 is ever annihilated, 0 starts as A) <= C q for all q=1-p <= q0. Hence p_c<1.

## Bar
- arXiv 2305.19333, Theorem 1 (Section 1.4): extinction for p<p_c, survival for p>p_c, p_c implicit in (8). It does not show p_c<1.
- Same paper, Section 1.5, Question 4: "Let G=Z^d and fix lambda_A=1, lambda_B in [0,infinity), M=infinity, and N=0. Is p_c<1?" and
  "Even showing that p_c<1 on Z with lambda_B=0 would be interesting." Simulations there suggest p_c in (.6,.8), Brune suggests >.7.

## Proof found in the preparation (complete chain, must be written out and checked line by line)
Graphical construction: each site has a rate-1 clock with uniform left/right arrows. State eta(x): -1 trap, 0 empty, 1 cluster.
An arrow x->y acts only if eta(x)=1: eta(x) becomes 0 and eta(y) becomes min(1, eta(y)+1). A label follows the arrows at its current
site, so its path is a simple random walk (SRW) until absorption. A sink is a site in state -infinity.
1. MONOTONE. Under shared arrows eta<=eta' is preserved (check the arrow cases). A sink is below every state.
   So replacing sites by sinks only lowers the state elsewhere.
2. SEPARATION. A trap at y is alive at T iff y starts as a trap and neither side, run with a sink at y, reaches y by T.
   The two sides use disjoint clocks, so they are independent.
3. DEFINITION. h(d,t) = P(0 is not reached by time t from iid sites 1..d-1, sinks at 0 and d). It is nonincreasing in t and in d. h(1,t)=1.
4. CLAIM. Fix gamma in (1/4,1/2). There are K, r, q0 such that for q<=q0 and all n, h(x_n,T_n) <= K^(-gamma n),
   where T_n=K^n, x_n=ceil(r K^(n/2)). Induct on n (n=0 trivial). The hypothesis up to n gives
   h(d,t) <= C1 min(t,d^2,T_n)^(-gamma), with C1=C1(K,r) not depending on q or n.
5. INDUCTION STEP. U = {0 not reached by T_n from (0,x_n), sink at x_n}, P(U)<=K^(-gamma n). Bad events:
   (b) U and a trap alive at y<x_n: probability q g_y h(x_n-y,T_n), where g_y=P(neither end of (0,y) reached by T_n).
       A sink at y/2 gives g_y <= h(floor(y/2),T_n)^2 (y>=2, g_1=1).
       y<=x_n/2: sum <= C T_n^(-gamma) sum_y y^(-4gamma), converges since gamma>1/4.
       y>x_n/2: sum <= C T_n^(-2gamma) sum_d d^(-2gamma) = O(T_n^(-gamma) T_n^(1/2-2gamma)). Total <= q C2(K,r) T_n^(-gamma).
   (c) x_n itself starts as a trap: q P(U) by independence.
   (d) Region (x_n,x_{n+1}), sinks at both ends, independent of U. Expected number of traps alive at T_n is
       q sum_y h(y-x_n,T_n) h(x_{n+1}-y,T_n) <= q C3(K,r). No cluster in [x_n,2x_n] at T_n: at most 2^(-floor(r/s)) by step 6.
   (e) Otherwise the leftmost cluster is at <=2x_n with no trap in (0,x_{n+1}). Its position is an SRW until it hits 0 or x_{n+1}
       (merging does not move it). It fails to hit 0 before x_{n+1} and before T_{n+1} w.p. <= C(1+r)K^(-1/2).
   Sum: h(x_{n+1},T_{n+1}) <= K^(-gamma n) [ C(1+r)K^(-1/2) + 2^(-floor(r/s)) + q C4(K,r) ].
   Take r = C' log K, K large (gamma<1/2), then q0 small. The bracket is <= K^(-gamma).
6. BOX LEMMA. Box of length X=s sqrt(T_n), sinks at ends, s an absolute
[... 2517 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T01:09:00

````
command:
cd /WORK; cat notes_literature.md | head -150

description:
Read the prior-work notes
````

### TOOL RESULT  2026-12-30T01:09:00

````
[setup line removed]
Closest earlier result: Ahn, Junge, Lyu, Reeves, Richey, Sivakoff, arXiv 2305.19333, Theorem 1 (transition at an implicit p_c) and Question 4 (asks whether p_c<1, left open)

Search run 2026-12-30, 01:04 to 01:08 UTC. "Clear" means nothing was found in the places below. It is not a proof that nothing exists.

- Papers: 12 web searches plus 2 arXiv API queries (coalescing with annihilating, coalescing with traps/obstacles/immobile). No proof of p_c<1.
- Citing papers: the service answered this time. 2305.19333 has 1 citing paper, 2609.02820, which does not answer the question. Lists for 2005.06018 (10), 1710.10529 (16) and 2401.06852 (2) also show nothing on the target. FAILED for 2609.02820. A web search on the question found no follow-up to it either.
- Public issues: none names PC-91363 or 2305.19333. GitHub issue search (coalescing traps, annihilating coalescing, parking model, diffusion-limited) shows only the proposal #13166. Its two comments are intake messages, with no proof or sketch.
- Theses: 3 wordings in the thesis service (nothing relevant) and 2 web searches. Found Brune 2022 (simulations of exactly this model, no proof). Fang dissertation: no result on this model found.
- GitHub: code_search.md matches look unrelated by path and were not opened. Opened sunyrain/AB-Annihilation (stationary traps, but no coalescence). Repository search for "coalescing annihilating walkers traps": 0. One web search with "github": nothing.
- Zenodo and personal pages: 6 Zenodo queries, 2 web searches aimed at github.io/Zenodo/preprints, publication page of H. Lyu. Nothing on the target. The page of M. Junge gave no readable publication list by script, so it is not checked.

## Main target
Abstract statement: on Z, sites are i.i.d. "walker" (prob. 1-q) or "consumable trap" (prob. q). Walkers coalesce, and a trap and the cluster
that enters it vanish together. For small q, P(a given walker's cluster ever enters a trap) <= Cq, hence < 1. The plan names no fallback target.

### Opened and what each gives
- 2305.19333 (cache lines 150-262). Theorem 1: extinction for p<p_c, survival for p>p_c, p_c defined implicitly in (8).
  Line 258: "Even showing that p_c<1 on Z with lambda_B=0 would be interesting." (symbols transcribed). They call it "an essential first step"
  to show that p_c is non-trivial. The 2/3 there is a mean-field heuristic.
- R. Brune, MSc thesis, Ohio State 2022 (OhioLINK osu1658509396297228), Chapter 3 and Chapter 4, text in dl/prior/sim.txt lines 574-740.
  Same rules (a+a->a, a+b->0, only a moves) in discrete time on a cycle. Simulation only. Section 3.3: "plausible lower bound" 0.73.
  Chapter 4: "indeed perhaps the system will always have excess b particles until the proportion of a particles is 1".
  So a public source suggests the OPPOSITE answer (p_c=1). The write-up should cite this and say that the theorem excludes it.
  Section 3.3 also says a proof "would require a more analytic method".
- 2609.02820 (cache lines 468-486). Describes 2305.19333 in its related work. Nothing on p_c<1.
- 1309.4387 (keyword lines only). Stationary B is treated, but A particles do not coalesce. There mass balance puts the threshold at equal
  densities. That argument fails here because one trap can kill many labels.
- cond-mat/9607030 (abstract, lines 186-188). Coagulating or annihilating walkers with a small concentration of B, including the static impurity
  problem. This is the dilute limit: B does not act back on the walkers. Exponents only. Useful context for the q=0 persistence, not a proof at q>0.
- 2504.14972 (abstract and keyword lines). Quenched impurities with ANNIHILATING walkers, simulations. Different rule.
- 2612.26655, 2612.29569, 2404.04149 (abstracts). Exact formulas without traps, or finite graphs. Not close.
- sunyrain/AB-Annihilation, research/Immobile-Traps.tex (first commit 2026-12-20, statement and final section read). Density law for
  A+B->0 with stationary B at balanced density in d=1,2,3. No A+A->A. No .tex 
[... 1447 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T01:09:03

````
command:
cd /WORK; cat input/problem.json out/log.md out/sources.md input/proposal_comments.md; python3 -I /TOOLS/list_issues.py PC-91363 --comments 13166 | head -40; python3 -c "import numpy,scipy,sympy,mpmath;print('ok')"

description:
Read problem file, log, sources and comments
````

### TOOL RESULT  2026-12-30T01:09:04

````
{
 "id": "PC-091363",
 "no": 91363,
 "title": "Can coalescing walkers on the line survive a positive density of consumable traps?",
 "summary": "Independently at each site of $\\mathbb Z$, put one walker $A$ with probability $p$ and otherwise a stationary trap $B$. Every mobile cluster performs a continuous-time simple symmetric nearest-neighbor walk of total jump rate",
 "statement": "Independently at each site of $\\mathbb Z$, put one walker $A$ with probability $p$ and otherwise a stationary trap $B$. Every mobile cluster performs a continuous-time simple symmetric nearest-neighbor walk of total jump rate one, independent until collision. Two mobile clusters meeting merge permanently, retaining all labels and continuing at total rate one regardless of mass. On entering a trap the entire cluster disappears together with that trap, leaving an empty site. Departures also leave empty sites.\n\nCondition on an initial $A$ at zero. **Does there exist $0<p<1$ for which its label has positive probability of never being annihilated?** Merging preserves the label. This is the one-dimensional immobile-trap case explicitly singled out in [1, Question 4], with $\\lambda_A=1$, $\\lambda_B=0$, $M=\\infty$ and $N=0$.",
 "best_known": "For this model Ahn et al. (2025) [1, Theorem 1] state extinction below an implicitly defined critical density and positive survival above it. Their Question 4 asks whether that density is strictly below one, highlighting the line with stationary traps. Their simulations in Figure 1 motivate a nontrivial transition. The estimate $2/3$ following Question 4 comes from a mean-field heuristic. The sharp parking results of [2] concern independent mobile cars, whereas here one trap can consume arbitrarily many original labels at once.",
 "field": "statistical",
 "sub": "other",
 "also": [],
 "tags": [],
 "status": "open",
 "type": "conjecture",
 "tier": "open_problem",
 "evidence": "E1",
 "checked": "2026-12-29",
 "verification": "expert",
 "sources": [
  {
   "url": "https://arxiv.org/abs/2305.19333",
   "title": "Diffusion-limited annihilating-coalescing systems",
   "role": "background"
  },
  {
   "url": "https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu1775231113123128&disposition=inline",
   "title": "Multi-type Interacting Particle Systems with Annihilation, Obstacles, and Growth (Z. Fang, dissertation)",
   "role": "background"
  }
 ],
 "proposers": [
  {
   "name": "Xiaotian Li",
   "affiliation": "Peking University"
  }
 ],
 "community_issue": 13166,
 "url": "https://github.com/OpenRSI-Foundation/physics-commons/issues/13166"
}# Log

- 2026-12-30 00:55 UTC. Read the problem entry, the proposal and its thread. No earlier issue names the problem.
- 2026-12-30 00:58 UTC. Read the source paper up to its monotonicity and mass transport lemmas. Found a proof idea by induction over time scales.
- 2026-12-30 00:59 UTC. Simulated the one-sided persistence probability, the killed label fraction and the monotone coupling. All agree with the idea.
- 2026-12-30 01:01 UTC. Tested the interval sums used in the induction. They stay bounded. The citing-papers service failed. Web searches found no later answer.
- 2026-12-30 01:02 UTC. Wrote the plan. Decision: attempt a full proof for small trap density.
- 2026-12-30 01:08 UTC. Prior-work search finished. The citing-papers service answered this time. No proof or disproof of the target was found. A 2022 thesis simulates the same rules and suggests that the critical density may be 1.
# Sources opened

- https://arxiv.org/abs/2305.19333 (Ahn, Junge, Lyu, Reeves, Richey, Sivakoff). Sections 1.1 to 1.6 and the start of Section 2. Model, Theorem 1, Question 4, Lemmas 5 to 7.
- https://arxiv.org/abs/2609.02820 (Bou-Rabee, Panagiotis). Only the passage on related work that mentions coalescence. It describes the paper above and does not answer the question.
- https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu1775231113123128&disposition=inl
[... 2351 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T01:09:04

````
command:
cd /WORK; T=/TOOLS/read_paper.py; python3 -I $T 2305.19333 | head -50; python3 -I $T 2305.19333 --lines 150-275 | cut -c1-1500

description:
Read model definition and theorem in the source paper
````

### TOOL RESULT  2026-12-30T01:09:04

````
cache file: /PAPERS/2305.19333.txt (684 lines)
# Diffusion-limited annihilating-coalescing systems

arXiv:2305.19333 (fetched 2026-12-30)

## Abstract

We study a family of interacting particle systems with annihilating and coalescing reactions. Two types of particles are interspersed throughout a transitive unimodular graph. Both types diffuse as simple random walks with possibly different jump rates. Upon colliding, like particles coalesce up to some cap and unlike particles annihilate. We describe a phase transition as the initial particle density is varied and provide estimates for the expected occupation time of the root. For the symmetric setting with no cap on coalescence, we prove that the limiting occupation probability of the root is asymptotic to 2/3 the occupation probability for classical coalescing random walk. This addresses an open problem from Stephenson.

Full text source: arxiv html

section headings:
   42: ###### Abstract.
   46: ## 1. Introduction
   60: ### 1.1. Process Description
   85: ### 1.2. Key quantities
  129: ### 1.3. Graph Topology
  153: ### 1.4. Results
  168: ###### Theorem 1 .
  177: ###### Theorem 2 .
  193: ###### Theorem 3 .
  215: ###### Theorem 4 .
  232: ### 1.5. Further questions
  236: ###### Question 1 .
  242: ###### Question 2 .
  248: ###### Question 3 .
  254: ###### Question 4 .
  260: ### 1.6. Overview of proofs
  265: ## 2. Proofs of ?THM? , ?THM? , and ?THM?
  269: ###### Lemma 5 .
  273: ###### Proof.
  311: ###### Lemma 6 .
  318: ###### Lemma 7 .
  327: ###### Proof.
  344: ###### Proof of ?THM? .
  379: ###### Proof of ?THM? .
  390: ###### Proof of ?THM? .
  432: ## 3. Proof of ?THM?
  480: ###### Lemma 8 .
  484: ###### Proof.
  498: ###### Lemma 9 .
  502: ###### Proof.
  524: ###### Proof of ?THM? .
  543: ## References
  150: 
  151: Lastly, we say that $(G,K)$ has the random walk intersection property if two independent random walks with jump rates $\lambda_{B},\lambda_{A}>0$ collide almost surely regardless of their starting vertices.
  152: 
  153: ### 1.4. Results
  154: 
  155: Note that all of the following theorems are for DLACS on a transitive, infinitely accessible, and unimodular graph.
  156: 
  157: We define the critical density as
  158: 
  159: (8)
  160: 
  161: $\displaystyle p_{c}$
  162: $\displaystyle=p_{c}(\lambda_{A},\lambda_{B},M,N):=\sup\left\{p\in[0,1]\colon\frac{p}{1-p}\frac{\mathbb{E}[S(\mathfrak{a}_{\mathbf{0}})\mid\mathfrak{a}_{\mathbf{0}}\longleftrightarrow\mathfrak{b}]}{\mathbb{E}[S(\mathfrak{b}_{\mathbf{0}})\mid\mathfrak{b}_{\mathbf{0}}\longleftrightarrow\mathfrak{a}]}<1\right\}.$
  163: 
  164: Intuitively, the quantity in the supremum for ( 8 ) balances the ratio of $A$- to $B$-particles with the ratio of the average size of $B$-particle and $A$-particle clusters when they are destroyed.
  165: 
  166: Our first result establishes a phase transition for $A$-particle survival at $p=p_{c}$ for many cases.
  167: 
  168: ###### Theorem 1 .
  169: 
  170: Let $p_{c}$ be as defined at ( 8 ). If either $N<\infty$, $\lambda_{B}=0$, or $(G,K)$ has the random walk intersection property, then
  171: 
  172: $\mathbb{P}(\mathfrak{a}_{0}\longleftrightarrow\mathfrak{b}\mid\mathfrak{a}_{0})\begin{cases}=1,&p<p_{c}\\
  173: <1,&p>p_{c}\end{cases}.$
  174: 
  175: We also characterize the weighted occupation time of $\mathbf{0}$ by $A$-particles. This formula holds for any choices of $M,N,\lambda_{A}$ and $\lambda_{B}$, however it only yields a linear lower bound in supercritical regimes for which $\mathbb{P}(\mathfrak{a}_{0}\longleftrightarrow\mathfrak{b}_{0})>0$. In these regimes, the relationship $V_{T}\geq W_{T}/2M$ also gives a linear growth bound on $V_{T}$ whenever $M<\infty$.
  176: 
  177: ###### Theorem 2 .
  178: 
  179: For all $T\geq 0$
  180: 
  181: (9)
  182: 
  183: $\displaystyle\not$ $\textstyle\not$ $\scriptstyle\not$ $\scriptscriptstyle\not$ $\displaystyle\mathbb{E}[W_{T}]=\int_{0}^{T}\mathbb{P}(\tau(\mathfra
[... 10761 more characters cut ...]
````

## ASSISTANT  2026-12-30T01:12:14

The sketch holds up when I go through it line by line, and with a good choice of parameters every constant can be checked in exact arithmetic. I'll save the notes first, then write the checker.

### TOOL CALL Bash  2026-12-30T01:12:58

````
command:
cd /WORK; cat > notes.md <<'E'
# Notes PC-91363 (start 01:09 UTC)
Route 1 checked line by line, works, and becomes explicit with NO ceilings:
gamma=3/10, k=2^25, T_n=k^(2n), x_n=243 k^n, box side s=9 (27 boxes), c=(243k)^(3/5)=96^3=884736, q0=1e-27.
H_n: h(x_n,T_n)<=k^(-3n/5)=2^(-15n). => h(d,t)<=c*min(t,d^2,T_n)^(-3/10).
Step: h(x_{n+1},T_{n+1}) <= 2^(-15n)[ q c(1+255c^2) + q(1+c^2(96^5+5*96^2)) + 2^-27 + (2+2.508*243)/k ] <= 2^(-15(n+1)).
Simplifications against brief: (b) h(X'-y)<=c T^-g for all y<X. (e) follow ANY cluster in (X,2X), no need for the leftmost.
exits from box <= 2 sqrt T (E max <= E|S|). Final: P(kill|A)<=1.6e14 q, lower bound .116 q.
Deliverables: out/verify.py, out/proof.md, README, summary.json
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for: a label survives forever with positive probability among coalescing
walkers on Z with a small density q of consumable traps.
Run: python3 -I verify.py   (numpy and mpmath needed, about one minute)

What rests on the written proof (proof.md) and what is tested here is said in each
CLAIM line.  Claim 1 uses exact rational arithmetic only.  Claim 2 is an exhaustive
finite check.  Claims 3 and 4 are high-accuracy numerical tests of the lemmas.
Claim 5 is an exact constant plus a simulation, which is evidence and not proof."""
import sys, math, random
from fractions import Fraction as F
import numpy as np
import mpmath as mp

ok_all = True
def claim(n, ok, text):
    global ok_all
    ok_all &= bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)

# ---------------------------------------------------------------- claim 1
def closing(q, k=2**25, r=243, s=9, verbose=False):
    """All numerical conditions of the induction, exact.  gamma = 3/10."""
    c = 96**3
    t = []                                   # list of (name, truth value)
    t.append(("c^5 = (k r)^3", c**5 == (k*r)**3))
    t.append(("r = 27 boxes of side s", r == 27*s))
    # sqrt(2 pi) k/sqrt(k^2-1) <= 2.508, from pi < 22/7
    b = F(2508, 1000)
    t.append(("2.508 bound", b*b >= 2*F(22, 7)*F(k*k, k*k-1)))
    # e > 2.718 = partial sum bound, so 96/e < 35.33
    e_low = sum(F(1, math.factorial(j)) for j in range(12))
    w = F(3533, 100)
    t.append(("96/e < 35.33", F(96)/e_low < w))
    # M = sum_l u(l)^(-3/5) <= w^(3/5) 2^(1/10) * 11 <= 101
    t.append(("M <= 101", F(101, 11)**10 >= w**6*2))
    # (16 log B)^(3/10) (B-1)^(-1/5) <= w^(3/10) 2^(1/5) <= 3.4
    t.append(("3.4 bound", F(34, 10)**10 >= w**3*4))
    # R <= 1/4 + y/(y-1)^2 with y = 1.648 < e^(1/2)
    y = F(1648, 1000)
    t.append(("R <= 4.2", y*y < e_low and F(1, 4) + y/(y-1)**2 <= F(42, 10)))
    # box lemma: p - 2/(s-1) - A/(B-1) >= 1/2
    A = 2*q*(F(42, 10) + c*c*(101 + F(34, 10)*F(25, 4)))
    t.append(("box lemma", 1 - q - F(2, s-1) - A >= F(1, 2)))
    # induction step
    I1 = q*c*(1 + c*c*(12 + r))
    I2 = q*(1 + c*c*(r*k + 5*96**2))
    I3 = F(1, 2**27)
    I4 = (2 + b*r)/k
    target = F(1, 2**15)                     # k^(-3/5)
    t.append(("k^3 = (2^15)^5", k**3 == (2**15)**5))
    t.append(("sum of the four terms <= 2^-15", I1+I2+I3+I4 <= target))
    # final constant: 2(R + c^2 M)/p <= 1.6e14
    t.append(("final constant", 2*(F(42, 10) + c*c*101) <= (1-q)*16*10**13))
    if verbose:
        for nme, v in t:
            print("   %-34s %s" % (nme, v))
        print("   terms I1..I4 (rounded up): " +
              ", ".join("%.3e" % (float(v)*1.0006) for v in (I1, I2, I3, I4)) +
              "   target 2^-15 = %.4e" % float(target))
    return all(v for _, v in t)

# ---------------------------------------------------------------- claim 2
SINK = -9
def fire(state, x, y, rule="coalesce"):
    """arrow x -> y"""
    s = list(state)
    if s[x] == 1:
        s[x] = 0
        if s[y] != SINK:
            if rule == "coalesce":
                s[y] = min(1, s[y]+1)
            else:                            # control: A + A -> 0
                s[y] = 0 if s[y] == 1 else s[y]+1
    return s

def monotone(rule):
    vals = [SINK, -1, 0, 1]
    bad = n = 0
    for a in vals:
        for b in vals:
            for a2 in vals:
                for b2 in vals:
                    if a <= a2 and b <= b2:
                        n += 1
                        u, v = fire([a, b], 0, 1, rule), fire([a2, b2], 0, 1, rule)
                        bad += not (u[0] <= v[0] and u[1] <= v[1])
    return n, bad

# ---------------------------------------------------------------- claim 3
class Box:
    """Exact Markov chain on N sites with sinks at both ends (uniformisation).
    Mass that enters a watched end is removed."""
    def __init__(self, N, left, right):
        self.N = N
        M = 3**N
        self.dig = np.array([[(i//3**j) % 3 - 1 for j in range(N)] for i in range(M)]).reshape(M, N)
        self.maps = []
        for x in range(N):
            for dx in (-1, 1):
                y = x+dx
                to = np.arange(M)
                on = self.dig[:, x] == 1
                to = np.where(on, to-3**x, to)
                dead = np.zeros(M, bool)
                if 0 <= y < N:
                    inc = on & (self.dig[:, y] < 1)
                    to = np.where(inc, to+3**y, to)
                else:
                    dead = on & (left if y < 0 else right)
                self.maps.append((to, dead))
    def start(self, q):
        v = np.ones(1)
        for _ in range(self.N):
            v = np.kron(np.array([q, 0.0, 1-q]), v)
        return v
    def run(self, v, t):
        if self.N == 0 or t == 0:
            return v
        lam = self.N*t
        out = np.zeros_like(v)
        J = int(lam+12*math.sqrt(lam)+40)
        for j in range(J):
            out += math.exp(-lam+j*math.log(lam)-math.lgamma(j+1))*v
            nv = np.zeros_like(v)
            for to, dead in self.maps:
                nv += np.bincount(to[~dead], v[~dead], len(v))
            v = nv/(2*self.N)
        return out

def h(d, t, q):
    b = Box(d-1, True, False)
    return b.run(b.start(q), t).sum()
def g(y, t, q):
    b = Box(y-1, True, True)
    return b.run(b.start(q), t).sum()

def walk_miss(z, L, t):
    """P(walk from z in (0,L) does not hit 0 by time t, walk stopped at L)"""
    Q = np.zeros((L+1, L+1))
    for i in range(1, L):
        Q[i, i-1] = Q[i, i+1] = 0.5
    Q[0, 0] = Q[L, L] = 1
    v = np.zeros(L+1); v[z] = 1
    out = np.zeros(L+1)
    for j in range(int(t+12*math.sqrt(t)+40)):
        out += math.exp(-t+j*math.log(t)-math.lgamma(j+1))*v
        v = v@Q
    return 1-out[0]

def small_systems():
    X, X1, tol = 3, 7, 1e-10
    worst = 0.0; ok = True; n = 0
    for q in (0.05, 0.3, 0.6):
        for T, T1 in ((0.5, 2.0), (2.0, 8.0), (6.0, 24.0)):
            H = [None]+[h(d, T, q) for d in range(1, X1+1)]
            G = [None]+[g(y, T, q) for y in range(1, X1)]
            H1 = h(X1, T1, q)
            ok &= all(H[d+1] <= H[d]+tol for d in range(1, X1)) and H1 <= H[X1]+tol
            ok &= all(G[y] <= H[y//2]**2+tol for y in range(2, X1))
            full = Box(X1-1, True, False)
            vT = full.run(full.start(q), T)
            trap = 0.0
            for y in range(1, X1):
                pr = vT[full.dig[:, y-1] == -1].sum()
                worst = max(worst, abs(pr-q*G[y]*H[X1-y]))     # separation identity
                if y >= X:
                    ok &= pr <= q*H[X]*(1 if y == X else H[y-X])*H[X1-y]+tol
                    trap += q*H[X]*(1 if y == X else H[y-X])*H[X1-y]
                else:
                    trap += q*G[y]*H[X1-y]
                n += 1
            box = Box(2, False, False)                          # sites 4,5, sinks 3,6
            vb = box.run(box.start(q), T)
            empty = 1-vb[(box.dig == 1).any(axis=1)].sum()
            miss = max(walk_miss(z, X1, T1-T) for z in range(X, 2*X))
            ok &= H1 <= trap+H[X]*(empty+miss)+tol              # the full step
    return ok and worst < tol, worst, n

# ---------------------------------------------------------------- claim 4
def pmf(t, x):
    return mp.exp(-t)*mp.besseli(abs(x), t)

def walks():
    mp.mp.dps = 30
    ok = True
    # (a) P(no visit to -z by t) = P(-z<=S<=z-1) <= 2 z sqrt(pi/(8t))
    for t in (0.01, 0.3, 1, 7, 50, 400):
        t = mp.mpf(t)
        ok &= pmf(t, 0) <= mp.sqrt(mp.pi/(8*t))
        for z in (1, 2, 5, 20):
            ex = mp.fsum(pmf(t, x) for x in range(-z, z))
            ok &= ex <= 2*z*mp.sqrt(mp.pi/(8*t))
            if t <= 50:
                L = 200                      # far wall, the walk does not feel it
                ok &= abs(ex-walk_miss(z, z+L, float(t))) < 1e-9
        # (b) E max = sum_i P(S>=i)+P(S>=i+1) <= sqrt(t)
        top = int(t+12*mp.sqrt(t)+40)
        up = [pmf(t, x) for x in range(0, top+2)]
        cum = [mp.mpf(0)]*(top+3)
        for x in range(top+1, -1, -1):
            cum[x] = cum[x+1]+up[x]
        ok &= mp.fsum(cum[i]+cum[i+1] for i in range(1, top)) <= mp.sqrt(t)
        # (c) P(max>=x) <= exp(-x^2/(4t)) + exp(-x/2)
        for x in range(1, min(top, 200)):
            ok &= cum[x]+cum[x+1] <= mp.exp(-x*x/(4*t))+mp.exp(-mp.mpf(x)/2)
    # (d) R = sum_l sum_{x>=l} P(max_{u(l)} >= x), exact walk law, l <= 60
    R = mp.mpf(0)
    for l in range(1, 61):
        u = mp.mpf(l*l)/(16*mp.log(l+1))
        top = l+int(8*mp.sqrt(u)+30)
        pp = [pmf(u, x) for x in range(l, top+2)]
        cum = mp.mpf(0); s = mp.mpf(0)
        for i in range(len(pp)-1, -1, -1):
            s += 2*cum+pp[i]                 # P(S>=x)+P(S>=x+1)
            cum += pp[i]
        R += s
    ok &= R <= mp.mpf('4.2')
    # (e) M: partial sum to 20000 plus an integral bound of the tail
    par = mp.mpf(math.fsum((16*math.log(l+1))**0.6*l**-1.2 for l in range(1, 20001)))
    # tail: (16 log(x+1))^0.6 x^-1.2, x = e^v, log(x+1) <= v+1e-4
    tail = mp.quad(lambda v: (16*(v+mp.mpf('1e-4')))**0.6*mp.exp(-v/5),
                   [mp.log(20000), 40, 100, 400])
    M = par+tail
    ok &= M <= 101
    return ok, R, M

# ---------------------------------------------------------------- claim 5
def simulate(n, q, T, seed):
    """ring of n sites, clusters carry their list of labels, returns killed labels"""
    rnd = random.Random(seed)
    site = [None]*n                          # None empty, 'B', or cluster id
    pos, lab = [], []
    for x in range(n):
        if rnd.random() < q:
            site[x] = 'B'
        else:
            site[x] = len(pos); pos.append(x); lab.append([x])
    live = list(range(len(pos))); where = list(range(len(pos)))
    walkers, killed, t = len(pos), set(), 0.0
    def drop(i):
        j = where[i]; last = live.pop()
        if last != i:
            live[j] = last; where[last] = j
    while live:
        t += rnd.expovariate(len(live))
        if t > T:
            break
        i = live[rnd.randrange(len(live))]
        x = pos[i]; y = (x+(1 if rnd.random() < 0.5 else -1)) % n
        site[x] = None
        o = site[y]
        if o == 'B':
            killed.update(lab[i]); site[y] = None; drop(i)
        elif o is None:
            site[y] = i; pos[i] = y
        else:
            a, b = (i, o) if len(lab[i]) >= len(lab[o]) else (o, i)
            lab[a].extend(lab[b]); drop(b)
            site[y] = a; pos[a] = y
    return len(killed)/walkers

def main():
    q0 = F(1, 10**27)
    print("Closing inequalities of the induction at q = 1e-27 (exact rationals)")
    good = closing(q0, verbose=True)
    ctrl = [not closing(F(1, 10**26)), not closing(q0, k=2**20), not closing(q0, s=3)]
    print("   controls that must be rejected (q=1e-26, k=2^20, s=3):", ctrl)
    claim(1, good and all(ctrl),
          "exact constants close the induction for every q <= 1e-27 and give P(label dies) <= 1.6e14 q."
          " The argument itself is in proof.md")
    n, bad = monotone("coalesce")
    _, bad2 = monotone("annihilate")
    claim(2, bad == 0 and bad2 > 0,
          "order preserved in all %d ordered local cases, control rule A+A->0 breaks it in %d" % (n, bad2))
    ok, worst, m = small_systems()
    claim(3, ok, "separation identity on 6 sites (max error %.1e, %d cases), g<=h^2, monotonicity of h and"
          " the full step inequality hold numerically. The bound h<=884736 t^(-3/10) rests on proof.md" % (worst, m))
    ok, R, M = walks()
    claim(4, ok, "walk estimates hold on the tested grid, R computed %.4f <= 4.2, M computed %.2f <= 101."
          " Their proofs are in proof.md" % (float(R), float(M)))
    low = (1-mp.exp(-1))*mp.exp(-1)/2
    ratios = []
    for q in (0.01, 0.02, 0.05):
        f = simulate(60000, q, 3000.0, 7)
        ratios.append(f/q)
        print("   ring of 60000, time 3000, q=%.2f: dead label fraction %.4f, divided by q: %.2f" % (q, f, f/q))
    claim(5, low > mp.mpf('0.116') and all(0.116 < v < 10 for v in ratios),
          "lower constant (1-1/e)/(2e) = %.5f > 0.116, simulated dead fraction is of order q"
          " (simulation, not proof)" % float(low))
    print("ALL PASS" if ok_all else "SOME CLAIM FAILED")
    sys.exit(0 if ok_all else 1)

if __name__ == "__main__":
    main()
E
cd out; time python3 -I verify.py > check_output.txt 2>&1; tail -40 check_output.txt

description:
Write notes and checker, then run it

timeout:
600000
````

### TOOL RESULT  2026-12-30T01:13:06

````
real	0m7.373s
user	0m7.323s
sys	0m0.044s
Closing inequalities of the induction at q = 1e-27 (exact rationals)
   c^5 = (k r)^3                      True
   r = 27 boxes of side s             True
   2.508 bound                        True
   96/e < 35.33                       True
   M <= 101                           True
   3.4 bound                          True
   R <= 4.2                           True
   box lemma                          True
   k^3 = (2^15)^5                     True
   sum of the four terms <= 2^-15     True
   final constant                     True
   terms I1..I4 (rounded up): 1.767e-07, 6.386e-06, 7.455e-09, 1.823e-05   target 2^-15 = 3.0518e-05
   controls that must be rejected (q=1e-26, k=2^20, s=3): [True, True, True]
CLAIM 1: PASS  exact constants close the induction for every q <= 1e-27 and give P(label dies) <= 1.6e14 q. The argument itself is in proof.md
CLAIM 2: PASS  order preserved in all 100 ordered local cases, control rule A+A->0 breaks it in 4
CLAIM 3: PASS  separation identity on 6 sites (max error 3.4e-15, 54 cases), g<=h^2, monotonicity of h and the full step inequality hold numerically. The bound h<=884736 t^(-3/10) rests on proof.md
CLAIM 4: PASS  walk estimates hold on the tested grid, R computed 0.0513 <= 4.2, M computed 66.65 <= 101. Their proofs are in proof.md
   ring of 60000, time 3000, q=0.01: dead label fraction 0.0217, divided by q: 2.17
   ring of 60000, time 3000, q=0.02: dead label fraction 0.0412, divided by q: 2.06
   ring of 60000, time 3000, q=0.05: dead label fraction 0.1142, divided by q: 2.28
CLAIM 5: PASS  lower constant (1-1/e)/(2e) = 0.11627 > 0.116, simulated dead fraction is of order q (simulation, not proof)
ALL PASS
````

## ASSISTANT  2026-12-30T01:13:32

The checks pass. Next I'll tighten the negative controls and the printed digits, then write the full proof.

### TOOL CALL Bash  2026-12-30T01:14:46

````
command:
cd /WORK/out; python3 -I - <<'E'
s=open('verify.py').read()
s=s.replace("    return all(v for _, v in t)\n","    return all(v for _, v in t), [n for n, v in t if not v]\n")
a=s.index("    good = closing(q0, verbose=True)"); b=s.index("    claim(1, good")
s=s[:a]+'''    good, _ = closing(q0, verbose=True)
    # each wrong input must be rejected by the condition it violates
    ctrl = ["sum of the four terms <= 2^-15" in closing(F(1, 10**26))[1],
            "sum of the four terms <= 2^-15" in closing(q0, r=2430)[1],
            "box lemma" in closing(q0, s=3)[1]]
    print("   controls that must be rejected (q=1e-26, r=2430, s=3):", ctrl)
'''+s[b:]
s=s.replace('R computed %.4f <= 4.2, M computed %.2f <= 101."','R (l<=60) below %.4f <= 4.2, M below %.2f <= 101."')
s=s.replace("(float(R), float(M))","(float(R)+1e-4, float(M)+1e-2)")
open('verify.py','w').write(s)
E
python3 -I verify.py > check_output.txt; echo exit $?; grep -n "CLAIM\|controls\|ALL" check_output.txt
cat > proof.md <<'E'
# Survival of coalescing walkers on Z among a small density of consumable traps

## 1. Model and result

Each site of $\mathbb Z$ independently starts with a walker $A$ (probability $p$) or a stationary trap $B$ (probability $q=1-p$). Clusters of walkers jump at total rate one, to the left or right neighbour with probability 1/2 each. Clusters that meet merge and keep all labels. A cluster that enters a trap disappears together with the trap, and the site becomes empty. This is the model of the question, which is the case $\lambda_A=1$, $\lambda_B=0$, $M=\infty$, $N=0$ on $\mathbb Z$ of Ahn, Junge, Lyu, Reeves, Richey and Sivakoff (arXiv 2305.19333).

Fixed constants, used everywhere:

- $k=2^{25}$, $r=243$, $s=9$, $c=96^3=884736$, $q_0=10^{-27}$.
- $T_n=k^{2n}$ and $x_n=rk^n$ for $n\ge 0$.

Note that $rk=3^5\cdot 2^{25}=96^5$, so $c=(rk)^{3/5}$, and $k^{3/5}=2^{15}$.

**Theorem.** Let $0<q\le q_0$ and $p=1-q$.

1. The label that starts at 0 (given an $A$ at 0) is ever annihilated with probability at most $1.6\cdot10^{14}q\le 1.6\cdot10^{-13}$. So its survival probability up to time $t$ is at least $1-1.6\cdot 10^{-13}$ for every $t$, and it is never annihilated with at least this probability.
2. In the system on $\{1,2,\dots\}$, the probability that no cluster has entered site 0 by time $t$ is at most $884736\,t^{-3/10}$ for all $t>0$. A trap of the full system is still present at time $t$ with probability at most $884736^2\,t^{-3/5}$, so every trap is consumed almost surely.

For every $q\in(0,1)$ the annihilation probability in part 1 is at least $0.116\,q$. So for $q\le q_0$ it is of exact order $q$.

**Corollary.** The answer to the question is yes. The critical density $p_c$ of Theorem 1 of arXiv 2305.19333 satisfies $p_c\le 1-10^{-27}<1$ for $\mathbb Z$, $\lambda_B=0$, $M=\infty$, $N=0$. Indeed that theorem gives annihilation with probability one for every $p<p_c$, and part 1 excludes this for every $p\in[1-10^{-27},1)$.

The value $10^{-27}$ is not optimised. Simulations by others put the threshold far lower.

**Idea.** Let $h$ be the probability that a point is not reached from one side. A trap survives only if it is reached from neither side, which costs $h^2$. The induction over time scales shows that $h$ decays faster than $t^{-1/4}$. Then $h^2$ is summable over the length scale, a trap kills a bounded mean number of labels, and mass transport gives a killed fraction of order $q$.

## 2. Construction, order, separation

**Graphical construction.** Every site $x$ carries an independent Poisson clock of rate one. At each ring an arrow points from $x$ to $x-1$ or $x+1$, with probability 1/2 each. The state of a site is $-1$ (trap), $0$ (empty) or $1$ (cluster). We also allow *sinks*, sites in a permanent state $-\infty$. An arrow $x\to y$ acts only if the state of $x$ is 1. Then the state of $x$ becomes 0 and the state $u$ of $y$ becomes $\min(1,u+1)$, where a sink stays a sink. Labels at $x$ move along the arrow. They merge with the labels at $y$ if $y$ held a cluster, and they are annihilated if $y$ was a trap or a sink. We say that a cluster *enters* or *reaches* $y$ at that time.

Different clusters use clocks of different sites, and each cluster waits an exponential time of rate one at each site. So this is the stated model.

*Infinite systems.* Fix $t$. Almost surely there are infinitely many sites on each side of 0 whose clock does not ring in $[0,t]$. Such a site never sends anything out. So the sites strictly between two consecutive such sites evolve up to time $t$ on their own, with finitely many arrows, and the state of the silent sites is then determined by the arrivals. The system up to time $t$ is therefore well defined for all integers $t$ simultaneously, and every statement below that is proved by going through the arrows one by one holds for infinite systems too.

*Paths.* For a site $x$ let $Y^x$ be the path that starts at $x$ and always follows the next arrow at its current site. It ignores all states. By the memoryless property $Y^x$ is a simple random walk in continuous time with rate one. The label that starts at $x$ follows $Y^x$ until it is annihilated.

**Lemma 1 (order).** Let $\eta_0\le\eta_0'$ sitewise, with the convention that $-\infty$ is the smallest state, and use the same arrows. Then $\eta_t\le\eta'_t$ for all $t$. In particular, turning sites into sinks lowers the states of all sites, and an entrance into a site $z$ in the lower system at time $t$ is also an entrance into $z$ at time $t$ in the higher system.

*Proof.* Consider one arrow $x\to y$ and assume $\eta\le\eta'$ before it. If $\eta(x)=1$ then $\eta'(x)=1$. Both sources become 0, and the targets are changed by the nondecreasing map $u\mapsto\min(1,u+1)$ with $-\infty\mapsto-\infty$. If $\eta(x)<1$ and $\eta'(x)=1$, then $\eta$ does not change, $\eta'(x)$ becomes $0\ge\eta(x)$, and $\eta'(y)$ does not decrease. If both are below 1 nothing happens. The last sentence holds because an entrance along $x\to z$ needs exactly that $x$ has state 1. $\square$

**Lemma 2 (separation).** Let $y$ start as a trap. The trap is present at time $t$ if and only if no cluster enters $y$ by time $t$ in either of the two systems obtained by placing a sink at $y$ and keeping only the left side, or only the right side. These two systems use disjoint sets of sites, so they are independent of each other and of the initial state of $y$.

*Proof.* Until the first entrance into $y$, site $y$ sends nothing out, so both sides evolve exactly as with a sink at $y$. The trap is present as long as there was no entrance. $\square$

**Definition.** For an integer $d\ge1$ and $t\ge0$ let $h(d,t)$ be the probability that no cluster enters 0 by time $t$ in the system with initially random sites $1,\dots,d-1$ and sinks at $0$ and $d$. Let $h(\infty,t)$ be the same for sites $1,2,\dots$ and one sink at 0. By reflection the same numbers describe the left side. For $y\ge1$ let $g_y(t)$ be the probability that no cluster enters $0$ or $y$ by time $t$ in the system with random sites $1,\dots,y-1$ and sinks at $0$ and $y$.

**Lemma 3.** (a) $h(1,t)=1$, $h(d,t)$ is nonincreasing in $t$ and in $d$, and $h(\infty,t)\le h(d,t)$. (b) $g_1=1$ and $g_y(t)\le h(\lfloor y/2\rfloor,t)^2$ for $y\ge2$.

*Proof.* (a) With $d=1$ there are no walkers. Monotonicity in $t$ is clear. A sink at $d$ lowers the system, so by Lemma 1 an entrance into 0 with the sink at $d$ gives an entrance without it. (b) Put a sink at $m=\lfloor y/2\rfloor\ge1$. If neither end is entered in the original system, then by Lemma 1 neither end is entered in the lowered one. There the two parts are independent, with probabilities $h(m,t)$ and $h(y-m,t)\le h(m,t)$. $\square$

## 3. Random walk estimates

Let $S$ be the rate-one simple random walk from 0 and $\bar S_t=\max_{v\le t}S_v$.

**Lemma 4.** For $t>0$ and integers $z\ge1$, $i\ge 1$:

(a) $P(S \text{ does not visit } -z \text{ by time } t)\le 2z\sqrt{\pi/(8t)}$.

(b) $\sum_{i\ge1}P(\bar S_t\ge i)\le\sqrt t$.

(c) $P(\bar S_t\ge i)\le e^{-i^2/(4t)}+e^{-i/2}$.

*Proof.* Steps are $\pm1$, so level $i$ is hit exactly, and the reflection principle gives $P(\bar S_t\ge i)=P(S_t\ge i)+P(S_t\ge i+1)$.

(a) By symmetry the probability is $1-P(S_t\ge z)-P(S_t\ge z+1)=P(-z\le S_t\le z-1)$. This is a sum of $2z$ point probabilities. The characteristic function $e^{-t(1-\cos\theta)}$ is positive, so each is at most $P(S_t=0)=\frac1{2\pi}\int_{-\pi}^{\pi}e^{-t(1-\cos\theta)}d\theta$. Since $1-\cos\theta\ge2\theta^2/\pi^2$ on $[-\pi,\pi]$, this is at most $\frac1{2\pi}\sqrt{\pi^3/(2t)}=\sqrt{\pi/(8t)}$.

(b) The sum is at most $2\sum_{i\ge1}P(S_t\ge i)=2E[S_t^+]=E|S_t|\le(E S_t^2)^{1/2}=\sqrt t$.

(c) For $\theta>0$ Doob's inequality for the martingale $e^{\theta S_v-v(\cosh\theta-1)}$ gives $P(\bar S_t\ge i)\le e^{-\theta i+t(\cosh\theta-1)}$. For $\theta\le1$ the power series gives $\cosh\theta-1\le\theta^2(\cosh1-1)\le 0.55\,\theta^2$. If $i\le2t$ take $\theta=i/(2t)$. The exponent is at most $-i^2/(2t)+i^2/(4t)=-i^2/(4t)$. If $i>2t$ take $\theta=1$. The exponent is at most $-i+0.55\,t\le-i/2$. $\square$

For integers $l\ge1$ put $u(l)=\dfrac{l^2}{16\log(l+1)}$. Since $16\log2>1$ we have $u(l)\le l^2$.

**Lemma 5.** (a) $R:=\sum_{l\ge1}\sum_{x\ge l}P(\bar S_{u(l)}\ge x)\le4.2$. (b) $M:=\sum_{l\ge1}u(l)^{-3/5}\le101$. (c) For every integer $B\ge2$, $(16\log B)^{3/10}(B-1)^{-1/5}\le3.4$.

*Proof.* (a) Use Lemma 4(c). For $x\ge l$ we have $x^2/(4u(l))=4x^2\log(l+1)/l^2\ge4x\log(l+1)/l$. The first terms are bounded by a geometric series with sum $(l+1)^{-4}/(1-e^{-a})$, where $a=4\log(l+1)/l$. Since $1/(1-e^{-a})\le1+1/a\le1+l/(4\log2)\le l+1$, the sum is at most $(l+1)^{-3}$. Summing over $l$ gives at most $\sum_{m\ge2}m^{-3}\le\frac18+\int_2^\infty v^{-3}dv=\frac14$. The second terms give $\sum_l e^{-l/2}/(1-e^{-1/2})=e^{-1/2}/(1-e^{-1/2})^2=Y/(Y-1)^2$ with $Y=e^{1/2}>1.648$. This is decreasing in $Y$, so it is at most $1.648/0.648^2<3.93$. The total is below $4.2$.

(b) From $\log v\le v/e$ with $v=w^{1/6}$ we get $\log w\le(6/e)w^{1/6}$ for $w\ge1$. With $96/e<35.33$ this gives $16\log(l+1)\le35.33\,(l+1)^{1/6}$. So $u(l)^{-3/5}\le35.33^{3/5}(l+1)^{1/10}l^{-6/5}\le35.33^{3/5}2^{1/10}l^{-11/10}$. Also $\sum_l l^{-11/10}\le1+10=11$. Finally $11\cdot35.33^{3/5}\cdot2^{1/10}\le101$, because $(101/11)^{10}\ge2\cdot35.33^6$.

(c) In the same way the left side is at most $35.33^{3/10}B^{1/20}(B/2)^{-1/5}\le35.33^{3/10}2^{1/5}\le3.4$, because $3.4^{10}\ge4\cdot35.33^3$. $\square$

## 4. The induction

**Proposition 6.** Let $q\le q_0$. For every $n\ge0$ the following holds.

$(H_n)$: $\quad h(x_n,T_n)\le k^{-3n/5}=2^{-15n}$.

$(H_0)$ is trivial. In the rest of this section assume $(H_0),\dots,(H_n)$ and prove $(H_{n+1})$.

**Lemma 7.** Assume $(H_0),\dots,(H_n)$. For all $d\ge1$ and $t>0$, $h(d,t)\le c\,\min(t,d^2,T_n)^{-3/10}$.

*Proof.* Let $m=\min(t,d^2,T_n)$. If $m<r^2$ then $c\,m^{-3/10}\ge(rk)^{3/5}r^{-3/5}\ge1$. If $m\ge r^2$ let $j\ge0$ be the largest integer with $r^2k^{2j}\le m$. Then $T_j\le m\le T_n$, so $j\le n$. Also $T_j\le t$ and $x_j=rk^j\le\sqrt m\le d$. By Lemma 3(a) and $(H_j)$, $h(d,t)\le h(x_j,T_j)\le k^{-3j/5}$. Since $r^2k^{2j+2}>m$, we have $k^{-j}<rk\,m^{-1/2}$, and so $k^{-3j/5}\le(rk)^{3/5}m^{-3/10}$. $\square$

We use twice that $\min(a,b)^{-\beta}\le a^{-\beta}+b^{-\beta}$ for $a,b,\beta>0$.

**Lemma 8 (a box keeps a cluster).** Assume $(H_0),\dots,(H_n)$ and $q\le q_0$. Let $B=sk^n=9k^n$. In the system with random sites $1,\dots,B-1$ and sinks at $0$ and $B$, some cluster is present at time $T_n$ with probability at least 1/2.

*Proof.* Write $T=T_n=k^{2n}$. Let $L$ be the number of labels present at time $T$. The initial number has mean $p(B-1)$. Every label is present, or has been lost in a sink, or has been annihilated by a trap.

*Loss in the sinks.* A label from distance $i$ to the right end that is lost there has a path $Y$ that moves $i$ steps to the right by time $T$. By Lemma 4(b) the expected number is at most $\sqrt T=k^n$. With the left end the total is at most $2k^n\le\frac{2}{s-1}(B-1)=\frac14(B-1)$.

*Loss in traps.* Let $z$ start as a trap (probability $q$), with distances $d_1=z$ and $d_2=B-z$ to the ends. Let $\Sigma_z$ be the number of labels it annihilates by time $T$, and consider the event that the killing cluster comes from the right with $\Sigma_z\ge l$. Until then $z$ is a trap, so all labels in this cluster started at distinct sites among $z+1,\dots,B-1$. Hence $l\le d_2-1$, and at least one label of the cluster started at $z+x$ with $x\ge l$. Let $\tau\le T$ be the killing time.

- If $\tau\le u(l)$, then the path $Y^{z+x}$ for some $x\ge l$ makes a move of $x$ steps to the left by time $u(l)$. The probability is at most $\sum_{x\ge l}P(\bar S_{u(l)}\ge x)$.
- If $\tau>u(l)$, then $u(l)<T$ and by Lemma 2 $z$ is entered from neither side by time $u(l)$. By Lemma 2 this has conditional probability $h(d_1,u(l))\,h(d_2,u(l))$. Lemma 7 applies with $u(l)<T_n$. Since $u(l)\le l^2<d_2^2$, the second factor is at most $c\,u(l)^{-3/10}$. The first is at most $c\,(u(l)^{-3/10}+d_1^{-3/5})$.

Sum over $l$ from 1 to $d_2-1$, then over $z$ from $1$ to $B-1$. The part from the right is at most

$$(B-1)R+c^2(B-1)M+c^2\sum_{l=1}^{B-1}u(l)^{-3/10}\sum_{d_1=1}^{B-1}d_1^{-3/5}.$$

For $l\le B-1$ we have $u(l)^{-3/10}\le(16\log B)^{3/10}l^{-3/5}$. Also $\sum_{l\le B-1}l^{-3/5}\le\frac52(B-1)^{2/5}$. By Lemma 5(c) the last term is at most $c^2\cdot\frac{25}4(16\log B)^{3/10}(B-1)^{4/5}\le c^2\cdot3.4\cdot\frac{25}4(B-1)$. The left side gives the same bound. So the expected number of labels lost in traps is at most $\alpha(B-1)$ with $\alpha=2q\,[4.2+c^2(101+21.25)]$. For $q\le10^{-27}$ this is below $2\cdot10^{-13}$.

*Conclusion.* $E[L]\ge(1-q-\frac14-\alpha)(B-1)\ge\frac12(B-1)$. Since $L\le B-1$, $P(L\ge1)\ge E[L]/(B-1)\ge\frac12$. $\square$

**Proof of $(H_{n+1})$.** Write $T=T_n$, $T'=T_{n+1}=k^2T$, $X=x_n=rk^n$, $X'=x_{n+1}=kX$. Consider the system $\eta$ on $(0,X')$ with sinks at $0$ and $X'$. Let $F$ be the event that 0 is not entered by time $T'$, so $P(F)=h(X',T')$. Let $U$ be the event that 0 is not entered by time $T$ when an additional sink is placed at $X$. By Lemma 1, $F\subset U$. By $(H_n)$, $P(U)\le k^{-3n/5}$. The event $U$ depends only on the sites $1,\dots,X-1$ and their clocks.

*Step 1. A trap at some $y<X$ is present at time $T$.* On $F$, by Lemma 2, site $y$ starts as a trap, the system on $(0,y)$ enters neither $0$ nor $y$ by time $T$, and the system on $(y,X')$ does not enter $y$ by time $T$. These are independent, so the probability is at most $q\,g_y(T)\,h(X'-y,T)$. Since $X'-y\ge X'-X=rk^n(k-1)\ge\sqrt T$, Lemma 7 gives $h(X'-y,T)\le cT^{-3/10}=c\,k^{-3n/5}$. By Lemma 3(b) and Lemma 7, $g_1\le1$ and $g_y(T)\le c^2(T^{-3/5}+\lfloor y/2\rfloor^{-6/5})$ for $y\ge2$. Each value of $\lfloor y/2\rfloor$ occurs at most twice, $\sum_i i^{-6/5}\le6$, and $XT^{-3/5}=rk^{-n/5}\le r$. So $\sum_{y<X}g_y(T)\le1+c^2(12+r)$. The total contribution of Step 1 is at most $k^{-3n/5}I_1$ with $I_1=qc\,(1+c^2(12+r))$.

*Step 2. A trap at some $y$ with $X\le y<X'$ is present at time $T$.* For $y=X$ the event $F$ and Lemma 2 imply $U$ and that $X$ starts as a trap. The probability is at most $qP(U)$. For $y>X$, by Lemmas 1 and 2, the event implies $U$, that $y$ starts as a trap, that the system on $(X,y)$ with sinks at both ends does not enter $y$ by time $T$, and that the system on $(y,X')$ does not enter $y$ by time $T$. These four events are independent. So the probability is at most $qP(U)h(y-X,T)h(X'-y,T)$. Let $D=X'-X$. Then

$$\sum_{i=1}^{D-1}h(i,T)h(D-i,T)\le2\sum_{1\le i\le D/2}h(i,T)\,h(D-i,T).$$

For $i\le D/2$ we have $D-i\ge D/2=rk^n(k-1)/2\ge\sqrt T$, so $h(D-i,T)\le cT^{-3/10}$. Moreover $\sum_{i\le D/2}h(i,T)\le c\,(\frac D2T^{-3/10}+\frac52(\frac D2)^{2/5})$. With $D/2\le\frac12rk\,k^n$ and $T=k^{2n}$ the double sum is at most

$$2c^2\Big(\tfrac{rk}2k^{-n/5}+\tfrac52(\tfrac{rk}2)^{2/5}k^{-n/5}\Big)\le c^2\,(rk+5\,(rk)^{2/5})=c^2(96^5+5\cdot96^2).$$

The total contribution of Step 2 is at most $k^{-3n/5}I_2$ with $I_2=q\,(1+c^2(96^5+5\cdot96^2))$.

*Step 3. No cluster in $(X,2X)$ at time $T$.* Since $r=27s$, the interval from $X$ to $2X$ splits into 27 intervals of length $B=sk^n$. Put sinks at $X+jB$ for $0\le j\le27$. Note $2X\le X'$. By Lemma 1 a cluster in one of these boxes at time $T$ in the lowered system gives state 1 at the same site for $\eta$. The boxes are independent of each other and of $U$. By Lemma 8 the probability that $U$ holds and $\eta$ has no cluster in $(X,2X)$ at time $T$ is at most $P(U)2^{-27}$. Put $I_3=2^{-27}$.

*Step 4. The remaining case.* Now $U$ holds, and at time $T$ no trap is present in $(0,X')$ and some cluster is at a site $z\in(X,2X)$. This is determined by the states and arrows up to time $T$. From time $T$ on, follow the arrows from $z$. This gives a simple random walk $W$ that is independent of the past. There are no traps in $(0,X')$ after time $T$, because traps are never created. So the site $W$ has state 1 as long as $W$ stays in $(0,X')$, whatever merges with it. If $W$ hits 0 before $X'$ and within time $T'-T$, then a cluster enters 0 by time $T'$ and $F$ fails. So given this case, $F$ has probability at most
$$P(W\text{ hits }X'\text{ before }0)+P(W\text{ does not visit }0\text{ within time }T'-T)\le\frac{2X}{X'}+4X\sqrt{\frac{\pi}{8(T'-T)}}.$$
Here the first term is $z/X'\le2X/X'=2/k$, and the second uses Lemma 4(a) and $z\le2X$. Since $X=rk^n$ and $T'-T=k^{2n}(k^2-1)$, the second term equals $\sqrt{2\pi}\,r/\sqrt{k^2-1}\le2.508\,r/k$. The last bound follows from $\pi<22/7$ and $2.508^2\ge\frac{44}7\cdot\frac{k^2}{k^2-1}$. The contribution of Step 4 is at most $P(U)I_4$ with $I_4=(2+2.508\,r)/k$.

*Sum.* The four cases cover $F$. So $h(X',T')\le k^{-3n/5}(I_1+I_2+I_3+I_4)$. For $q\le10^{-27}$ the terms are at most

| term | $I_1$ | $I_2$ | $I_3$ | $I_4$ |
|---|---|---|---|---|
| upper bound | $1.78\cdot10^{-7}$ | $6.39\cdot10^{-6}$ | $7.46\cdot10^{-9}$ | $1.83\cdot10^{-5}$ |

The sum is below $2.49\cdot10^{-5}<2^{-15}=k^{-3/5}$, because $2^{-15}>3.05\cdot10^{-5}$. This is $(H_{n+1})$. All constants are independent of $n$, so Proposition 6 follows by induction. $\square$

## 5. End of the proof

**Part 2 of the Theorem.** By Proposition 6, Lemma 7 holds for every $n$. Let $n\to\infty$ and $d\to\infty$ and use $h(\infty,t)\le h(d,t)$. This gives $h(\infty,t)\le c\,t^{-3/10}$ for all $t>0$. By Lemma 2 a trap is present at time $t$ with conditional probability $h(\infty,t)^2\le c^2t^{-3/5}$, which tends to 0.

**Labels killed by one trap.** Let 0 start as a trap and let $\Sigma$ be the number of labels it ever annihilates. Repeat the argument of Lemma 8 on $\mathbb Z$, without sinks and without a time limit. If the killing cluster comes from the right, $\Sigma\ge l$ and the killing time is at most $u(l)$, then some path from a site $x\ge l$ moves $x$ steps to the left by time $u(l)$. If the killing time is larger, then 0 is entered from neither side by time $u(l)$, with probability $h(\infty,u(l))^2\le c^2u(l)^{-3/5}$. Summing over $l\ge1$ and both sides,

$$E[\Sigma\mid\text{trap at }0]\le2(R+c^2M)\le2(4.2+101\,c^2)<1.5812\cdot10^{14}.$$

**Mass transport.** Let $f(y-x)$ be the probability that $x$ starts with a walker, $y$ starts with a trap, and this trap annihilates the label from $x$. It depends only on $y-x$ by translation invariance. So
$$P(\text{0 starts with a walker whose label is annihilated})=\sum_yf(y)=\sum_xf(0-x)=q\,E[\Sigma\mid\text{trap at }0].$$
(This is the mass transport used in Lemmas 6 and 7 of arXiv 2305.19333.) Dividing by $p\ge1-10^{-27}$ gives the bound $1.6\cdot10^{14}q$ of part 1. At $q\le10^{-27}$ it is at most $1.6\cdot10^{-13}$. The label is present at time $t$ unless it was annihilated by time $t$, so the bound is uniform in $t$. $\square$

**Lower bound.** Let 0 start with a walker, and let $q\in(0,1)$ be arbitrary. Suppose that site 1 starts as a trap, the clock of 0 rings in $[0,1]$ and its first arrow points to 1, and the clock of 2 does not ring in $[0,1]$. Site 1 can be entered only from 0 or 2. So the trap at 1 is present until the first ring at 0. The label from 0 is still at 0 then, and it is annihilated. The conditional probability is $q\cdot\frac12(1-e^{-1})\cdot e^{-1}>0.116\,q$. $\square$

## 6. What is used and what stays open

- Used: independent starting states at all sites, stationary traps, merging clusters that keep rate one, nearest-neighbour steps on $\mathbb Z$. The proof is self-contained. Only the Corollary on $p_c$ quotes Theorem 1 of arXiv 2305.19333.
- Not addressed: the value of $p_c$, dimensions $d\ge2$, and moving traps ($\lambda_B>0$) in Question 4 of that paper.
E
grep -n ";" proof.md | head

description:
Refine checker controls, rerun, write the proof

timeout:
600000
````

### TOOL CALL Bash  2026-12-30T01:14:48

````
command:
cd /WORK; A=/TOOLS; date -u; python3 -I $A/list_issues.py PC-91363 --comments 13166 | tail -3; python3 -I $A/list_citing.py 2305.19333 --grep trap,coalesc,critical 2>&1 | tail -15; python3 --version; python3 -I -c "import numpy,mpmath;print(numpy.__version__,mpmath.__version__)"

description:
Repeat public issue and citation search
````

### TOOL CALL WebSearch  2026-12-30T01:14:49

````
query:
diffusion-limited annihilating-coalescing system stationary traps Z "p_c<1" survival coalescing random walks positive density of traps proof

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T01:14:49

````
query:
doctoral thesis coalescing random walks annihilated by immobile particles phase transition one dimension critical density A+A→A A+B→0

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T01:14:50

````
query:
github.io OR zenodo coalescing walkers consumable traps line survival proof 2026 coalescing parking model blockades critical density less than one

mode:
extended
````

### TOOL RESULT  2026-12-30T01:14:53

````
exit 0
14:   controls that must be rejected (q=1e-26, r=2430, s=3): [True, True, True]
15:CLAIM 1: PASS  exact constants close the induction for every q <= 1e-27 and give P(label dies) <= 1.6e14 q. The argument itself is in proof.md
16:CLAIM 2: PASS  order preserved in all 100 ordered local cases, control rule A+A->0 breaks it in 4
17:CLAIM 3: PASS  separation identity on 6 sites (max error 3.4e-15, 54 cases), g<=h^2, monotonicity of h and the full step inequality hold numerically. The bound h<=884736 t^(-3/10) rests on proof.md
18:CLAIM 4: PASS  walk estimates hold on the tested grid, R (l<=60) below 0.0514 <= 4.2, M below 66.66 <= 101. Their proofs are in proof.md
22:CLAIM 5: PASS  lower constant (1-1/e)/(2e) = 0.11627 > 0.116, simulated dead fraction is of order q (simulation, not proof)
23:ALL PASS
````

### TOOL RESULT  2026-12-30T01:14:55

````
Wed Dec 30 01:14:53 UTC 2026
0 issue(s) name PC-91363
== public issues that name 2305.19333: 0
== papers that cite 2305.19333: 1, 1 with trap/coalesc/critical
  2026-09-02  Sharpness and critical scaling of parking  2609.02820
Python 3.12.9
2.3.4 1.4.1
````

### TOOL RESULT  2026-12-30T01:15:01

````
Web search results for query: "doctoral thesis coalescing random walks annihilated by immobile particles phase transition one dimension critical density A+A→A A+B→0"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1811.08709"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2010.15855"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/cond-mat/0012254"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/cond-mat/9806163"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10535225"},{"title":"# Exact probabilities and asymptotics for the one-dimensional coalescing ideal gas ${ }^{1}$","url":"https://ir.cwi.nl/pub/117/0117D.pdf"},{"title":"web.ma.utexas.edu","url":"https://web.ma.utexas.edu/mp_arc/e/97-181.tex"},{"title":"ar5iv.arxiv.org","url":"https://ar5iv.arxiv.org/html/2010.15855"},{"title":"A particle system with cooperative branching and coalescence","url":"https://arxiv.org/pdf/1311.0417"},{"title":"Diffusion-limited annihilating-coalescing systems","url":"https://arxiv.org/pdf/2305.19333"}]

I didn't find the doctoral thesis itself. The closest match is a 2023 arXiv paper on diffusion-limited annihilating-coalescing systems (DLACS), which covers the same model family: coalescing random walks combined with annihilation.

- **Annihilation vs. coalescence density:** One source notes that the asymptotic particle density in the annihilating system is half that of the coalescing system [Arr83]. The same paper argues that DLACS density should land at roughly 2/3 of the coalescing random walk density, not the naive 3/4 (10-2, 10-3).
- **Critical point heuristic:** A mean-field heuristic in that paper suggests the critical point for survival of A-particles should sit at p = 2/3, where the initial A-particle density is twice the B-particle density (10-11). The paper also poses a question of showing a phase transition at p_c in the infinite-N case with B-particle branching, which it does not fully resolve in the excerpt.
- **Symmetric case:** The paper reports that in the symmetric case, the DLACS can be viewed as a 2/3-thinning of the coalescing random walk (10-14).
- **A+A⇌A one-dimensional case:** A separate paper studies the one-dimensional coalescence process A + A → A with a trap and a background drift, finding a dynamical phase transition controlled by drift strength (4-6, 4-7).

The search did not return the thesis or any direct treatment of the A+B→0 with immobile-particle setup at a stated critical density. Searching for the author's name or the thesis title in a university repository (e.g., ProQuest or institutional archives) would be the next step.


````

### TOOL RESULT  2026-12-30T01:15:01

````
Web search results for query: "diffusion-limited annihilating-coalescing system stationary traps Z "p_c<1" survival coalescing random walks positive density of traps proof"

Links: [{"title":"Diffusion-limited annihilating-coalescing systems","url":"https://arxiv.org/pdf/2305.19333"},{"title":"Recurrence and Density Decay for","url":"https://ar5iv.arxiv.org/html/1309.4387"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2005.06018v2"},{"title":"Conditioned stochastic particle systems and integrable quantum spin systems","url":"https://arxiv.org/pdf/1410.0184"},{"title":"close this message","url":"https://web3.arxiv.org/abs/0710.5380"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10481152"},{"title":"Stationary coalescing walks on the lattice","url":"https://arxiv.org/pdf/1612.00434"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1703.06617"},{"title":"jll.pub 320","url":"https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications/jll.pub_320.pdf"},{"title":"sites.math.duke.edu","url":"https://sites.math.duke.edu/~rtd/reprints/paper59.pdf"}]

The search didn't turn up a paper that matches your exact setup (stationary traps on Z with a p_c < 1 threshold). The closest hit is a 2023 paper on diffusion-limited annihilating-coalescing systems (arXiv 2305.19333). It argues that there is a positive density of B-particles that survive for all time. That conclusion comes with conditions: the bound it gives depends on the number of particles being finite, and if N = ∞, but λ_B = 0, we also have a positive limiting density of B-particles since no B-particle coalescence occurs. You should check the paper's own statement of the theorem to confirm whether it covers the stationary-trap case with p_c < 1.

Other results were related but not the target:
- The Cabezas–Rolla–Sidoravicius paper on recurrence and density decay for two-type diffusion-limited annihilating systems (arXiv 1309.4387) is about site recurrence, not stationary traps.
- The Johnson–Junge–Lyu–Sivakoff paper on particle density (arXiv 2005.06018) covers density decay rates, not survival in the stationary-trap setting.
- The "Stationary coalescing walks on the lattice" paper (arXiv 1612.00434) uses a positive-density argument for coalescing walks, which may be useful for the proof technique, but it is not about annihilating systems with traps.

A more targeted search on the arXiv paper's title or the words "stationary traps" plus "p_c" would be the next step.


````

### TOOL RESULT  2026-12-30T01:15:02

````
Web search results for query: "github.io OR zenodo coalescing walkers consumable traps line survival proof 2026 coalescing parking model blockades critical density less than one"

Links: [{"title":"[New problem] Can coalescing walkers on the line survive a positive density of consumable traps? · Issue #13166 · OpenRSI-Foundation/physics-commons · GitHub","url":"https://github.com/OpenRSI-Foundation/physics-commons/issues/13166"},{"title":"1Introduction","url":"https://arxiv.org/html/cond-mat/0205236"},{"title":"Exploration and Trapping of Mortal Random Walkers","url":"https://arxiv.org/html/1304.7534"},{"title":"Exploration and Trapping of Mortal Random Walkers","url":"https://hypatia.ucsd.edu/~kl/pubs/338.pdf"},{"title":"On the survival probability of a random walk in a finite lattice with a single trap","url":"https://www.semanticscholar.org/paper/On-the-survival-probability-of-a-random-walk-in-a-a-Weiss-Havlin/9bc5784f02ed0029a81fc76ffaee461056155291"},{"title":"Survival probabilities in the Sisyphus random walk model with absorbing traps (Journal Article)","url":"https://www.osti.gov/biblio/22852400"},{"title":"Sisyphus random walks in the presence of moving traps","url":"https://arxiv.org/html/2503.08171"},{"title":"Photonic random walks with traps","url":"https://arxiv.org/html/2405.07192v1"},{"title":"Roach or rodent trap","url":"https://patents.justia.com/patent/5235779"}]

The search found no proof. The only directly relevant hit is an open-problem entry on GitHub, which says the question is unresolved.

- **Open problem:** A GitHub issue from the OpenRSI physics-commons repository asks whether coalescing walkers on the line can survive a positive density of consumable traps. Independently at each site of Z, one walker A is placed with probability p and otherwise a stationary trap B. The entry is dated 0 days ago, so it is very recent.
- **Known result:** The issue cites a 2025 paper, which states extinction below an implicitly defined critical density and positive survival above it. Its open question is whether that density is strictly below one.
- **Status:** The issue says a positive answer needs a proof of survival at one fixed p<1 on the infinite line. It also notes that the estimate of 2/3 comes from a mean-field heuristic, so it is not a proof.
- **Source:** The paper it cites is Sivakoff's "Diffusion-limited annihilating-coalescing systems" (arXiv 2305.19333, Electronic Journal of Probability 30, 2025).

The other results were unrelated, mostly older physics papers on trapping and survival of random walkers. The search did not return anything from Zenodo or a github.io page, and I dropped the OR operators from the query.


````

## ASSISTANT  2026-12-30T01:15:11

The searches show no competing result. Before the write-up I'll attack the proof with an independent simulation of the box lemma and the persistence bound, and recompute the constants at 50 digits.

### TOOL CALL Bash  2026-12-30T01:15:21

````
command:
cd /WORK; mkdir -p out/src out/runs; cat > out/src/independent_test.py <<'E'
"""Independent stress test, not part of the proof. Discrete arrow list, no code shared with verify.py.
1. Lemma 8: box of side 9 sqrt(T), sinks at both ends, frequency of a surviving cluster (needs >= 1/2 at tiny q).
2. Part 2: h(infinity,t) sqrt(t) for small q. 3. Constants of the proof at 50 digits."""
import random, math
import mpmath as mp
rnd = random.Random(5)
def run(N, T, q, watch):
    st = [0]+[(-1 if rnd.random() < q else 1) for _ in range(N)]+[0]
    t = 0.0
    while True:
        t += rnd.expovariate(N)
        if t > T: return st, False
        x = rnd.randint(1, N)
        if st[x] != 1: continue
        y = x+rnd.choice((-1, 1)); st[x] = 0
        if y == 0:
            if watch: return st, True
        elif y <= N: st[y] = min(1, st[y]+1)
for T in (1, 16, 64):
    B = 9*int(math.sqrt(T))
    for q in (0.0, 0.05):
        n = 400
        hit = sum(1 in run(B-1, T, q, False)[0][1:B] for _ in range(n))
        print("box T=%d q=%.2f: survival frequency %.3f" % (T, q, hit/n))
for T in (4, 25, 100):
    for q in (0.0, 0.02):
        n = 1500
        m = sum(not run(6*int(math.sqrt(T))+4, T, q, True)[1] for _ in range(n))
        print("persistence T=%d q=%.2f: h=%.4f, h sqrt(T)=%.3f" % (T, q, m/n, m/n*math.sqrt(T)))
mp.mp.dps = 50
q = mp.mpf(10)**-27; k = mp.mpf(2)**25; r = 243; c = (r*k)**mp.mpf('0.6')
I = [q*c*(1+c**2*(2*mp.zeta(mp.mpf('1.2'))+r)), q*(1+c**2*(r*k+5*(r*k)**mp.mpf('0.4'))), mp.mpf(2)**-27,
     (2+mp.sqrt(2*mp.pi)*r*k/mp.sqrt(k*k-1))/k]
print("c", mp.nstr(c, 20), "terms", [mp.nstr(v, 6) for v in I], "sum", mp.nstr(sum(I), 8), "target", mp.nstr(k**mp.mpf('-0.6'), 8))
print("96/e", mp.nstr(96/mp.e, 10), "cosh1-1", mp.nstr(mp.cosh(1)-1, 8), "M bound", mp.nstr(11*(96/mp.e)**mp.mpf('.6')*2**mp.mpf('.1'), 10),
      "3.4 bound", mp.nstr((96/mp.e)**mp.mpf('.3')*2**mp.mpf('.2'), 10), "Y term", mp.nstr(mp.exp(.5)/(mp.exp(.5)-1)**2, 8))
print("max of (16 log B)^.3 (B-1)^-.2:", mp.nstr(max((16*mp.log(B))**mp.mpf('.3')*mp.mpf(B-1)**mp.mpf('-.2') for B in range(2, 3000)), 8))
print("2(4.2+101c^2)", mp.nstr(2*(mp.mpf('4.2')+101*c**2), 10), "alpha", mp.nstr(2*q*(mp.mpf('4.2')+c**2*mp.mpf('122.25')), 8))
E
time python3 -I out/src/independent_test.py | tee out/runs/independent_test.log

description:
Run independent stress test and recompute constants

timeout:
600000
````

### TOOL RESULT  2026-12-30T01:15:25

````
box T=1 q=0.00: survival frequency 1.000
box T=1 q=0.05: survival frequency 1.000
box T=16 q=0.00: survival frequency 1.000
box T=16 q=0.05: survival frequency 1.000
box T=64 q=0.00: survival frequency 1.000
box T=64 q=0.05: survival frequency 1.000
persistence T=4 q=0.00: h=0.4000, h sqrt(T)=0.800
persistence T=4 q=0.02: h=0.4000, h sqrt(T)=0.800
persistence T=25 q=0.00: h=0.1340, h sqrt(T)=0.670
persistence T=25 q=0.02: h=0.1380, h sqrt(T)=0.690
persistence T=100 q=0.00: h=0.0947, h sqrt(T)=0.947
persistence T=100 q=0.02: h=0.0867, h sqrt(T)=0.867
c 884736.0 terms ['1.7603e-7', '6.38243e-6', '7.45058e-9', '1.82125e-5'] sum 2.4778428e-5 target 3.0517578e-5
96/e 35.31642635 cosh1-1 0.54308063 M bound 100.064893 3.4 bound 3.346563149 Y term 3.9176981
max of (16 log B)^.3 (B-1)^-.2: 2.0581813
2(4.2+101c^2) 1.581170735e+14 alpha 1.9138428e-13

real	0m3.942s
user	0m3.921s
sys	0m0.020s
````

## ASSISTANT  2026-12-30T01:15:27

Everything agrees. Now the deliverables.

### TOOL CALL Bash  2026-12-30T01:15:57

````
command:
cd /WORK; N=$(date -u '+%Y-%m-%d %H:%M UTC'); cat > out/README.md <<'E'
# Coalescing walkers on Z survive a small positive density of consumable traps

**Answer to the question: yes.** Let each site of Z start with a walker (probability p) or a stationary consumable trap (probability q = 1 - p), with merging clusters that keep all labels. For every 0 < q <= 10^-27, the label that starts at 0 is ever annihilated with probability at most 1.6 x 10^14 q, which is at most 1.6 x 10^-13. So it is never annihilated with probability at least 1 - 1.6 x 10^-13. In particular p_c < 1 on Z for lambda_B = 0, M = infinity, N = 0.

This settles the case that the source paper singles out: "Even showing that p_c<1 on Z with lambda_B=0 would be interesting." (arXiv 2305.19333, Section 1.5, after Question 4, symbols transcribed).

## Claims

1. **Survival.** For 0 < q <= 10^-27 the label at 0 (given a walker there) is ever annihilated with probability at most 1.6 x 10^14 q. Hence p_c <= 1 - 10^-27, where p_c is the critical density of Theorem 1 of arXiv 2305.19333. The argument is in `proof.md`. The program checks every numerical condition of the induction in exact rational arithmetic.
2. **Order.** With shared arrows the system is monotone in its starting state, also when sites are replaced by sinks. The program checks all local cases, and `proof.md` gives the argument.
3. **Persistence and separation.** For q <= 10^-27 a point is not reached from one side by time t with probability h(t) <= 884736 t^(-3/10). A trap is still present at time t with probability h(t)^2, so every trap is consumed almost surely. Proved in `proof.md`. The program tests the separation identity and the full inductive inequality on all states of a system of 6 sites, numerically.
4. **Walk estimates.** The explicit random walk bounds used in the induction (Lemmas 4 and 5). Proved in `proof.md`, tested numerically by the program.
5. **Order of the killed fraction.** For every q in (0,1) the annihilation probability is at least 0.116 q. With claim 1 it is of exact order q for q <= 10^-27. Proved in `proof.md`. The program checks the constant and runs a simulation as illustration only.

## Idea of the proof

A trap survives only if it is reached from neither side, which costs h^2. An induction over time scales T_n = k^(2n) shows that h decays faster than t^(-1/4) with constants that do not depend on the scale. Then h^2 is summable over the length scale. So one trap kills a bounded mean number of labels, although it can kill arbitrarily many. Mass transport turns this into a killed fraction of order q.

## Reproduce

`python3 -I verify.py` (Python 3 with numpy and mpmath, under one minute). It prints one line per claim and exits 0 only if all pass. Wrong inputs (q = 10^-26, r = 2430, s = 3, and the rule A + A -> 0) must be rejected, and they are. The output is in `check_output.txt`. An independent stress test is `src/independent_test.py`, with its output in `runs/independent_test.log`.

A PASS in claims 3 and 4 is a numerical test of proved lemmas. The induction itself is a written proof and needs a reader.

## Closest earlier work and what is new

- Ahn, Junge, Lyu, Reeves, Richey and Sivakoff, arXiv 2305.19333, is the closest earlier result. Theorem 1 gives a transition at an implicitly defined p_c and does not show p_c < 1. Monotonicity (their Lemma 5) and mass transport (their Lemmas 6 and 7) are known tools. Short proofs are included here.
- R. Brune (MSc thesis, Ohio State, 2022) simulated the same collision rules on a cycle and wrote that "perhaps the system will always have excess b particles until the proportion of a particles is 1". Claim 1 excludes this for the model on Z.
- New here: p_c < 1, the linear bound on the killed fraction, and the persistence bound at positive trap density.

## What stays open

The value of p_c. The number 10^-27 comes from the proof and is not optimised, and simulations suggest a threshold far below 1 - 10^-27. The rest of Question 4 of the source paper (dimension d >= 2, moving traps with lambda_B > 0) is not addressed.
E
cat >> out/sources.md <<'E'

Searches repeated at the end: public issues on this problem (none), papers and public issues that cite 2305.19333 (one paper, 2609.02820, no answer), and three web searches (the claim, theses, personal pages and Zenodo). No proof or disproof was found.
E
cat >> out/log.md <<E
- 2026-12-30 01:09 UTC. Started the proof session. Public issue search: nobody has posted on the problem.
- 2026-12-30 01:14 UTC. Checked the induction line by line. It closes. Chose the exponent 3/10 and k = 2^25, r = 3^5, so that all constants are exact and no rounding of lengths is needed. Two steps became simpler: any cluster in the middle region can be followed, and traps in the inner region need no case split. Wrote verify.py and proof.md. Repeated the prior-work searches, nothing found.
- $N. Independent simulation of the box lemma and of the persistence bound, and constants recomputed at 50 digits. All agree with proof.md. No dead ends in this session. Wrote the README and the result file.
E
cat >> notes.md <<'E'
## Self-review list (all done)
- Direction: 35.33>96/e, 2.508>sqrt(2pi), 4.2>=R, 101>=M, 3.4>=3.347, 2.718<e, 1.648<sqrt e: all in needed direction, recomputed at 50 digits (runs/independent_test.log).
- Printed numbers: table in proof.md rounded up, target 3.05e-5 rounded down. 1.5812e14, 1.6e14 up. .116 down.
- PASS wording: claims 3,4 numerical, 5 simulation, 1 constants only. Said so.
- Lemma ends: d=1, y=1, n=0, B>=2, m<r^2, d2=1 (empty sum), y=X, 2X<=X', u(l)>=T (case empty) checked.
- Model: iid on Z, label at 0 given A, never annihilated, infinite volume built by silent sites. Same quantity.
- Claim type: full solution (question asks existence of p). d>=2, lambda_B>0 open and said.
- Closest: 2305.19333, Brune thesis named.
E
python3 -I - <<'E'
import json
r={
[setup field],"claim":"full solution",
"title":"Yes, walkers survive on Z: for trap density q <= 1e-27 a label dies with probability <= 1.6e14 q, so p_c < 1",
"open_part":"The whole question: whether some 0<p<1 lets the label of a walker at zero survive forever with positive probability on Z with stationary consumable traps. This is the case singled out after Question 4 of arXiv 2305.19333.",
"builds_on":"None",
"result":"The answer is yes. Let q=1-p be the trap density. For every $0<q\\le 10^{-27}$ the label at 0 (given a walker there) is ever annihilated with probability at most $1.6\\cdot 10^{14}q\\le 1.6\\cdot 10^{-13}$, uniformly in time on the infinite line. Hence the critical density of Theorem 1 of arXiv 2305.19333 satisfies $p_c\\le 1-10^{-27}<1$ for Z with $\\lambda_B=0$. The key step is an induction over time scales. It shows that a point is not reached from one side by time t with probability at most $884736\\,t^{-3/10}$. A trap survives only if it is reached from neither side, so the square of this bound applies, and one trap kills a bounded mean number of labels. Mass transport then gives a killed fraction of order q. A matching lower bound $0.116q$ holds for every q in (0,1).".replace("\\,"," "),
"checker_note":"verify.py checks all numerical conditions of the induction in exact rational arithmetic and the order lemma exhaustively, with wrong inputs that must fail. It tests the other lemmas numerically on small systems, and the induction itself is a written proof in proof.md.",
"sources":[
"Ahn, Junge, Lyu, Reeves, Richey, Sivakoff, Diffusion-limited annihilating-coalescing systems, https://arxiv.org/abs/2305.19333, model, Theorem 1, Question 4, Lemmas 5 to 7",
"R. Brune, MSc thesis, Ohio State University 2022, https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu1658509396297228&disposition=inline, simulations of the same rules on a cycle and the suggestion that the threshold may be 1",
"Bou-Rabee, Panagiotis, Sharpness and critical scaling of parking, https://arxiv.org/abs/2609.02820, related-work passage, does not answer the question",
"Z. Fang, dissertation, https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu1775231113123128&disposition=inline, keyword search and Section 3.4.2, no result on this model found",
"Cabezas, Rolla, Sidoravicius, https://arxiv.org/abs/1309.4387, abstract and passages on stationary B, no coalescence",
"Monthus, https://arxiv.org/abs/cond-mat/9607030, abstract and passage on static impurities, exponents in the dilute limit"],
"software":"Python 3.12.9, numpy 2.3.4, mpmath 1.4.1",
"notes":[
"Method: scale induction for one-sided persistence with exponent 3/10, then mass transport",
"Hypotheses: independent sites on Z, stationary traps, clusters of rate one that keep all labels, trap density at most 1e-27",
"Closest earlier result: arXiv 2305.19333, Theorem 1, transition at an implicit p_c without a proof that p_c<1. New: p_c<1, the linear bound on the killed fraction, and the persistence bound at positive trap density",
"The 2022 thesis of Brune suggested from simulations that the threshold may be 1. The theorem excludes this on Z",
"Open: the value of p_c (1e-27 is not optimised), dimension 2 and higher, moving traps"],
[setup field]}
assert len(r["title"])<=110,len(r["title"])
json.dump(r,open("out/summary.json","w"),indent=1)
E
cp gsum.cpp probe.cpp out/src/; cd out; python3 -I verify.py > check_output.txt; echo exit $?
grep -n ";" README.md proof.md log.md sources.md summary.json | head; grep -nE "notes_plan\.md|brief|notes_literature\.md|list_issues\.py|[setup file]|user" -r . | head; ls -R | head -30; python3 -I /TOOLS/list_issues.py PC-91363 | tail -2

description:
Write README, result, log, notes and run final checks
````

### TOOL RESULT  2026-12-30T01:16:05

````
exit 0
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
independent_test.log

./src:
gsum.cpp
independent_test.py
probe.cpp
0 issue(s) name PC-91363
````

### TOOL CALL Bash  2026-12-30T01:16:08

````
command:
cd /WORK; tr '\n' ' ' < dl/prior/sim.txt | tr -s ' ' | grep -oiE ".{120}perhaps the.{0,8}system will always.{140}"; tail -3 out/check_output.txt; wc -c out/summary.json; echo "- $(date -u '+%Y-%m-%d %H:%M UTC'). Final check run passed. Quotations compared with the sources. Verdict: candidate." >> out/log.md

description:
Verify the thesis quote and finish the log
````

### TOOL RESULT  2026-12-30T01:16:09

````
grep: (standard input): binary file matches
   ring of 60000, time 3000, q=0.05: dead label fraction 0.1142, divided by q: 2.28
CLAIM 5: PASS  lower constant (1-1/e)/(2e) = 0.11627 > 0.116, simulated dead fraction is of order q (simulation, not proof)
ALL PASS
3323 out/summary.json
````

### TOOL CALL Bash  2026-12-30T01:16:11

````
command:
cd /WORK; tr -c '[:print:]' ' ' < dl/prior/sim.txt | tr -s ' ' | grep -aoiE ".{120}perhaps the.{0,8}system will always.{140}"; tr -c '[:print:]' ' ' < dl/prior/sim.txt | tr -s ' ' | grep -aoiE ".{60}always.{0,40}excess.{100}"

description:
Look up the thesis quotation in the extracted text
````

### TOOL RESULT  2026-12-30T01:16:11

````
ion and coalescence, it appears that critical proportion of a particles may be much higher than earlier thought, indeed perhaps the system will always have excess b particles until the proportion of a particles is 1. As mentioned in chapter 3, it is likely not possible to continue to pursu
higher than earlier thought, indeed perhaps the system will always have excess b particles until the proportion of a particles is 1. As mentioned in chapter 3, it is likely not p
````

## ASSISTANT  2026-12-30T01:16:12

Done.

## USER  2026-12-30T01:26:04

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-30T01:26:07

````
command:
cd /WORK; date -u; ls -la . out | head -50; wc notes_review.md; head -c 14000 notes_review.md

description:
Read the review
````

### TOOL RESULT  2026-12-30T01:26:07

````
Wed Dec 30 01:26:07 UTC 2026
.:
total 232
drwxrwxr-x    6 user user  4096 Dec 30 01:26 .
drwxrwxr-x 1474 user user 69632 Dec 30 01:24 ..
-rw-rw-r--    1 user user  6518 Dec 30 01:01 notes_statement.md
-rw-rw-r--    1 user user  8718 Dec 30 01:04 code_search.md
drwxrwxr-x    4 user user  4096 Dec 30 01:06 dl
-rwxrwxr-x    1 user user 17768 Dec 30 01:00 gsum
-rw-rw-r--    1 user user  1271 Dec 30 01:00 gsum.cpp
drwxrwxr-x    2 user user  4096 Dec 30 00:55 input
-rw-rw-r--    1 user user  1435 Dec 30 01:15 notes.md
drwxrwxr-x    4 user user  4096 Dec 30 01:15 out
-rw-rw-r--    1 user user  1128 Dec 30 00:59 pdftxt.py
-rw-rw-r--    1 user user  3772 Dec 30 01:02 notes_plan.md
-rw-rw-r--    1 user user  5448 Dec 30 01:08 notes_literature.md
-rwxrwxr-x    1 user user 21512 Dec 30 00:58 probe
-rw-rw-r--    1 user user  2082 Dec 30 00:58 probe.cpp
-rw-rw-r--    1 user user  8945 Dec 30 01:26 notes_review.md
drwxrwxr-x    2 user user  4096 Dec 30 01:00 runs

out:
total 72
drwxrwxr-x 4 user user  4096 Dec 30 01:15 .
drwxrwxr-x 6 user user  4096 Dec 30 01:26 ..
-rw-rw-r-- 1 user user  4014 Dec 30 01:15 README.md
-rw-rw-r-- 1 user user  1681 Dec 30 01:16 check_output.txt
-rw-rw-r-- 1 user user  1736 Dec 30 01:16 log.md
-rw-rw-r-- 1 user user 19762 Dec 30 01:14 proof.md
-rw-rw-r-- 1 user user  3323 Dec 30 01:15 summary.json
drwxrwxr-x 2 user user  4096 Dec 30 01:15 runs
-rw-rw-r-- 1 user user  1862 Dec 30 01:15 sources.md
drwxrwxr-x 2 user user  4096 Dec 30 01:15 src
-rw-rw-r-- 1 user user 12526 Dec 30 01:14 verify.py
  61 1549 8945 notes_review.md
[setup line removed]
Closest earlier result: Ahn, Junge, Lyu, Reeves, Richey, Sivakoff, arXiv 2305.19333, Theorem 1 (transition at an implicit p_c) and Question 4 with the remark "Even showing that p_c<1 on Z with lambda_B=0 would be interesting" (left open there)
[setup line removed]

Review report for PC-91363, written 2026-12-30 01:25 UTC. Started 01:16 UTC.

## Does it settle the whole question?

The question in the problem entry has one part.

- "Independently at each site of Z, walker A with probability p, otherwise a stationary trap B. Clusters walk at total rate one, merge on meeting and keep all labels. A cluster entering a trap disappears with the trap. Condition on an initial A at zero. Does there exist 0<p<1 for which its label has positive probability of never being annihilated?"
  Settled. Theorem part 1 of proof.md: for every 0 < q <= 1e-27 (q = 1-p) the label at 0, given a walker there, is ever annihilated with probability at most 1.6e14 q <= 1.6e-13. So the answer is yes for every p in [1-1e-27, 1).
- Narrowing check. Same graph (Z), same start (one-site i.i.d.), same rates (cluster rate one regardless of mass), same trap rule (trap consumed, site left empty), same event (label never annihilated, on the infinite line, all times). The question asks for existence of some p, so the restriction to q <= 1e-27 is not a narrowing. No hypothesis was added.
- "Full solution" is the right claim type.

## What I checked and how

1. Statement. Compared proof.md Section 1 and 2 with the problem entry and with Section 1.1 of arXiv 2305.19333 (cache lines 60 to 81). The graphical construction (site clocks, arrows) giv
[... 7211 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T01:26:07

````
command:
python3 -I /TOOLS/list_issues.py PC-91363 --comments 13166 | tail -8

description:
Check public issues again
````

### TOOL RESULT  2026-12-30T01:26:08

````
0 issue(s) name PC-91363
````

### TOOL CALL Bash  2026-12-30T01:26:19

````
command:
cd /WORK; T=/TOOLS/read_paper.py; python3 -I $T 2305.19333 --lines 60-84 | cut -c1-1800; python3 -I $T 2305.19333 --grep "Figure 1" | cut -c1-500 | head -20; grep -n "Simulations by others\|So this is the stated model\|Only the Corollary\|simulations suggest" out/*.md

description:
Read the paper's construction and locate text to fix
````

### TOOL RESULT  2026-12-30T01:26:19

````
60: ### 1.1. Process Description
   61: 
   62: Fix a simple, locally finite, and connected graph $G=(\mathcal{V},\mathcal{E})$ with root $\mathbf{0}$. Each site $x\in\mathcal{V}$ initially contains $\xi_{0}(x)$ particles. If $\xi_{0}(x)>0$, then the particles are all of type $A_{1}$, and if $\xi_{0}(x)<0$, then the particles are of type $B_{1}$.
   63: 
   64: The site $x$ is associated with a tuple $(S^{x,j},U^{x,j})_{j\in\mathbb{Z}}$. The $S^{x,j}$ are discrete simple random walk paths $S^{x,j}=(S_{n}^{x,j})_{n\geq 0}$ started at $x$ with Markov transition kernel $K$. So, $K$ is a function $K\colon\mathcal{V}\times\mathcal{V}\rightarrow[0,1]$ such that $K(u,v)=0$ if $(u,v)\notin\mathcal{E}$ and $\sum_{v\in N(u)}K(u,v)=1$ with $N(u)$ the set of vertices connected to $u$ by an edge.
   65: The $U^{x,j}$ are independent braveries sampled uniformly from $(0,1)$. The $j$th particle started at $x$ jumps along the vertices of $S^{x,j}$ according to a rate $\lambda_{A}>0$ exponential clock if it is an $A_{i}$-particle, and a rate $\lambda_{B}\geq 0$ clock if it is a $B_{i}$-particle for any $i\geq 1$.
   66: 
   67: To simplify the presentation, we consider initial configurations with either a single $A_{1}$-particle or single $B_{1}$-particle independently at each site. That is $(\xi_{0}(x))_{x\in\mathcal{V}}\in\{-1,1\}^{\mathcal{V}}$ is assigned according to a product measure with $\mathbb{P}(\xi_{0}(x)=1)=p\in[0,1]$. So, our initial configuration has a $p$-density of $A_{1}$-particles and $1-p$ density of $B_{1}$-particles.
   68: 
   69: Fix caps $M,N\in[0,\infty]$. When multiple particles meet, the two particles with the highest bravery react. $A+B$ reactions result in mutual annihilation. When like particles meet they coalesce so long as both particles have not yet coalesced beyond the cap, otherwise, the particles do not interact and continue diffusing. These rules may be summarized as
   70: 
   71: (1)
   72: 
   73: $\begin{split}A_{i}+B_{j}&\to\varnothing\quad\forall i,j\geq 1,\\
   74: A_{i}+A_{j}&\to\begin{cases}A_{i+j},&\max(i,j)\leq M\\
   75: A_{i}\,A_{j},&\text{else}\end{cases}\\
   76: B_{i}+B_{j}&\to\begin{cases}B_{i+j},&\max(i,j)\leq N\\
   77: B_{i}\,B_{j},&\text{else}\end{cases}.\end{split}$
   78: 
   79: If multiple particles are present at the site, then the interactions are repeated pairwise giving priority to the highest bravery particles until no further interactions can occur at that instant. When a coalescing reaction occurs, the coalesced particle inherits the path and bravery of whichever of the two most recently coalesced particles has the highest bravery.
   80: We refer to the index of coalesced particles as the size .
   81: Call the interacting particle system with dynamics as at ( 1 ) a diffusion-limited annihilating-coalescing system (DLACS). We let $\xi_{t}^{i}=(\xi_{t}^{i}(x))_{x\in\mathbb{V}}$ denote the number of $A_{i}$ particles at $x$ at time $t$ for $i\geq 1$. Similarly, we set $\xi_{t}^{-i}=(\xi_{t}^{-i}(x))_{x\in\mathbb{V}}$ with $-\xi_{t}^{-i}(x)$ the number of $B_{i}$-particles at $x$ at time $t$. Set $\xi_{t}(x)=\sum_{i\in\mathbb{Z}}\xi_{t}^{i}(x)$.
   82: 
   83: Figure 1. Simulations of DLACS with $\lambda_{B}=0$ and $M=\infty$ on a cycle with 2000 vertices. $A$-particles perform discrete time random walk for 2000 time steps. The top graphic has $p=.6$, the middle graphic has $p=.7$, and the bottom graphic has $p=.8$. Determining the critical value is an open problem.
   84: 
   83: Figure 1. Simulations of DLACS with $\lambda_{B}=0$ and $M=\infty$ on a cycle with 2000 vertices. $A$-particles perform discrete time random walk for 2000 time steps. The top graphic has $p=.6$, the middle graphic has $p=.7$, and the bottom graphic has $p=.8$. Determining the critical value is an op
  258: Even showing that $p_{c}<1$ on $\mathbb{Z}$ with $\lambda_{B}=0$ would be interesting. This is similar to the setting from [ DGJ+19 , JJLS20 , PRS19 ] , but with coalescence. See Figure 1 for simul
[... 896 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T01:26:57

````
command:
cd /WORK; cat > /tmp/fix_91363.py <<'E'
import json
def sub(path, pairs):
    s=open(path).read()
    for a,b in pairs:
        assert s.count(a)==1,(path,a[:60],s.count(a)); s=s.replace(a,b)
    open(path,'w').write(s)
sub('out/verify.py',[
("# ---------------------------------------------------------------- claim 5\n",'''def key_sums(g=0.3):
    """The two sums that carry the induction, evaluated from the envelope of Lemma 7 (c^2 taken out).
    With g = 3/10 each ratio (value / bound of proof.md) must be at most 1.
    With g = 1/5 (below 1/4) the bounds must break, this is a control."""
    mp.mp.dps = 50
    g = mp.mpf(g).__class__(str(g))
    k, r = 2**25, 243
    H = lambda a, m: mp.zeta(a)-mp.zeta(a, m+1) if m > 0 else mp.mpf(0)      # sum_{i<=m} i^-a
    assert abs(H(2*g, 50)-mp.fsum(mp.mpf(i)**(-2*g) for i in range(1, 51))) < mp.mpf(10)**-20
    s1 = []; s2 = []; s8 = []
    for n in range(0, 5):
        K = k**n; X = r*K; D = r*k*K-X
        # Step 1: sum_{2<=y<X} min(K, floor(y/2))^(-4g)   against 12 + r
        v = 2*H(4*g, K-1)+(X-2-2*(K-1))*mp.mpf(K)**(-4*g)
        s1.append(v/(12+r))
        # Step 2: sum_{0<i<D} min(K,i)^(-2g) min(K,D-i)^(-2g)   against 96^5 + 5*96^2
        v = 2*mp.mpf(K)**(-2*g)*H(2*g, K-1)+(D-1-2*(K-1))*mp.mpf(K)**(-4*g)
        s2.append(v/(96**5+5*96**2))
    # Lemma 8: sum_z sum_{l<d2} u^(-g) min(u, d1^2)^(-g)   against (101 + 21.25)(B-1)
    f = float(g)
    for B in (9, 90, 900, 4500):
        l = np.arange(1, B, dtype=float)
        u = l*l/(16*np.log(l+1))
        tot = 0.0
        for d1 in range(1, B):
            w = u[:B-d1-1]
            tot += float((w**-f*np.minimum(w, float(d1*d1))**-f).sum())
        s8.append(tot/(122.25*(B-1)))
    return [float(max(v)) for v in (s1, s2, s8)]

# ---------------------------------------------------------------- claim 5
'''),
("    ok, R, M = walks()\n",'''    ok, R, M = walks()
    sums = key_sums(0.3); ctl = key_sums(0.2)
    print("   key sums, largest value/bound (Step 1, Step 2, Lemma 8):", ", ".join("%.4f" % (v+5e-5) for v in sums))
    print("   same with the exponent 1/5 in place of 3/10 (control, Steps 1 and 2 must exceed 1):",
          ", ".join("%.3g" % v for v in ctl))
    ok = ok and max(sums) <= 1 and ctl[0] > 1 and ctl[1] > 1
'''),
('"walk estimates hold on the tested grid,','"walk estimates hold on the tested grid, the sums of Steps 1 and 2 and Lemma 8 stay below their bounds,'),
('    g = mp.mpf(g).__class__(str(g))\n','    g = mp.mpf(str(g))\n'),
])
sub('out/proof.md',[
("The value $10^{-27}$ is not optimised. Simulations by others put the threshold far lower.",
"The value $10^{-27}$ is not optimised and has no practical size. It serves only to show that some $p<1$ works. Simulations by others put $p_c$ far below $1-10^{-27}$. Those in Figure 1 of arXiv 2305.19333 suggest $p_c\\in(0.6,0.8)$."),
("So this is the stated model.\n",'''So this is the stated model.

*The construction of the source paper.* In arXiv 2305.19333 (Section 1.1) each particle has its own path, its own exponential clock and a uniform bravery. After a merger the cluster follows the path of the braver particle, and the other path is never used again. In a finite system the paths and clocks are memoryless, so in both constructions the labelled clusters form the same Markov jump process: every cluster jumps at rate one to a uniform neighbour, independently of the past, and the reactions are the same. So the two constructions have the same law. For the infinite system the lifetime of the label at 0 is approximated by finite systems in both cases, by the silent sites below for the present construction, and by the fact quoted in the proof of Lemma 5 of that paper for the other one. So the annihilation probability in Theorem 1 of that paper is the one bounded here.
'''),
("All constants are independent of $n$, so Proposition 6 follows by induction. $\\square$\n",'''All constants are independent of $n$, so Proposition 6 follows by induction. $\\square$

*Where the budget goes.* Almost all of the sum comes from $I_2$ (the double sum of Step 2) and $I_4$ (the walk of Step 4). The box estimate (Lemma 8) has a large margin in $q$. The program evaluates the sums of Step 1, Step 2 and Lemma 8 directly from the bound of Lemma 7, for $n\\le4$ and for boxes of up to 4500 sites, and compares them with the bounds above. This is a numerical test of the summations and not a part of the proof.
'''),
])
sub('out/README.md',[
("with probability h(t) <= 884736 t^(-3/10). A trap is still present at time t with probability h(t)^2,",
 "with probability h(infinity, t) <= 884736 t^(-3/10). A trap is still present at time t with probability h(infinity, t)^2,"),
("4. **Walk estimates.** The explicit random walk bounds used in the induction (Lemmas 4 and 5). Proved in `proof.md`, tested numerically by the program.",
 "4. **Walk estimates and sums.** The explicit random walk bounds (Lemmas 4 and 5) and the sums over trap positions (Lemma 8, Steps 1 and 2) used in the induction. Proved in `proof.md`, tested numerically by the program."),
("s = 3, and the rule A + A -> 0)","s = 3, the rule A + A -> 0, and the decay exponent 1/5)"),
("The induction itself is a written proof and needs a reader.",
 "The induction itself is a written proof that no program checks, so it needs an expert reader. The places to read most closely are the trap losses in Lemma 8 and the double sum in Step 2 of Section 4."),
("The number 10^-27 comes from the proof and is not optimised, and simulations suggest a threshold far below 1 - 10^-27.",
 "The number 10^-27 comes from the proof, is not optimised and has no practical size. It only shows that some p < 1 works. Simulations in Figure 1 of the source paper suggest p_c between 0.6 and 0.8, far below 1 - 10^-27."),
])
r=json.load(open('out/summary.json'))
r["result"]=r["result"].replace("It shows that a point is not reached from one side by time t with probability at most","It shows that a point is reached from one side by time t except with probability at most")
r["checker_note"]="verify.py checks all numerical conditions of the induction in exact rational arithmetic and the order lemma exhaustively, with wrong inputs that must fail. It tests the other lemmas and the key sums numerically, and the induction itself is a written proof in proof.md that no program checks."
r["notes"]=[n for n in r["notes"] if not n.startswith("Open:")]+[
"Where to read most closely: the trap losses in Lemma 8 and the double sum in Step 2 of Section 4 of proof.md",
"Open: the value of p_c (1e-27 is not optimised and of no practical size, simulations in arXiv 2305.19333 suggest p_c between 0.6 and 0.8), dimension 2 and higher, moving traps"]
json.dump(r,open('out/summary.json','w'),indent=1)
E
python3 -I /tmp/fix_91363.py && cd out && time python3 -I verify.py > check_output.txt; echo exit $?; tail -17 check_output.txt

description:
Apply all fixes and rerun the checker

timeout:
600000
````

### TOOL RESULT  2026-12-30T01:27:04

````
real	0m7.378s
user	0m7.314s
sys	0m0.056s
exit 0
   box lemma                          True
   k^3 = (2^15)^5                     True
   sum of the four terms <= 2^-15     True
   final constant                     True
   terms I1..I4 (rounded up): 1.767e-07, 6.386e-06, 7.455e-09, 1.823e-05   target 2^-15 = 3.0518e-05
   controls that must be rejected (q=1e-26, r=2430, s=3): [True, True, True]
CLAIM 1: PASS  exact constants close the induction for every q <= 1e-27 and give P(label dies) <= 1.6e14 q. The argument itself is in proof.md
CLAIM 2: PASS  order preserved in all 100 ordered local cases, control rule A+A->0 breaks it in 4
CLAIM 3: PASS  separation identity on 6 sites (max error 3.4e-15, 54 cases), g<=h^2, monotonicity of h and the full step inequality hold numerically. The bound h<=884736 t^(-3/10) rests on proof.md
   key sums, largest value/bound (Step 1, Step 2, Lemma 8): 0.9451, 1.0000, 0.3283
   same with the exponent 1/5 in place of 3/10 (control, Steps 1 and 2 must exceed 1): 1.03e+06, 1.05e+06, 0.812
CLAIM 4: PASS  walk estimates hold on the tested grid, the sums of Steps 1 and 2 and Lemma 8 stay below their bounds, R (l<=60) below 0.0514 <= 4.2, M below 66.66 <= 101. Their proofs are in proof.md
   ring of 60000, time 3000, q=0.01: dead label fraction 0.0217, divided by q: 2.17
   ring of 60000, time 3000, q=0.02: dead label fraction 0.0412, divided by q: 2.06
   ring of 60000, time 3000, q=0.05: dead label fraction 0.1142, divided by q: 2.28
CLAIM 5: PASS  lower constant (1-1/e)/(2e) = 0.11627 > 0.116, simulated dead fraction is of order q (simulation, not proof)
ALL PASS
````

### TOOL CALL Bash  2026-12-30T01:27:14

````
command:
cd /WORK; N=$(date -u '+%Y-%m-%d %H:%M UTC'); cat >> out/log.md <<E
- $N. An independent report found no fatal problem and five minor points. All are handled. (1) The remark on simulations now names p_c and Figure 1 of the source paper. (2) A paragraph in Section 2 of the proof explains why the site-clock construction has the same law as the construction of the source paper. (3) The README and the result file say that no program checks the induction and where to read most closely. The program now also evaluates the sums of Steps 1 and 2 and of Lemma 8 against their bounds, with the exponent 1/5 as a control that must fail. (4) The text says that 10^-27 has no practical size. (5) The README writes h(infinity, t) as the proof does. The theorem and its constants are unchanged. Checker rerun, all claims pass. Public issue search repeated, nobody has posted on the problem.
E
sed -i 's|Model, Theorem 1, Question 4, Lemmas 5 to 7\.|Model, Theorem 1, Figure 1, Question 4, Lemmas 5 to 7.|' out/sources.md
printf '## Revision (%s)\nm1-m5 of the review fixed, key_sums() added to verify.py. Step 2 bound is nearly tight at n=0 (ratio just under 1), as expected.\n' "$N" >> notes.md
cd out; grep -n "Figure 1" sources.md | cut -c1-80; grep -n ";" *.md summary.json; grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user" . ; python3 -I -c "
import json;r=json.load(open('summary.json'));print(r['setup field'],len(r['title']));print(r['result'])"; tail -1 check_output.txt; rm /tmp/fix_91363.py

description:
Update log and notes, run final text checks
````

### TOOL RESULT  2026-12-30T01:27:14

````
3:- https://arxiv.org/abs/2305.19333 (Ahn, Junge, Lyu, Reeves, Richey, Sivakoff)
[setup value] 108
The answer is yes. Let q=1-p be the trap density. For every $0<q\le 10^{-27}$ the label at 0 (given a walker there) is ever annihilated with probability at most $1.6\cdot 10^{14}q\le 1.6\cdot 10^{-13}$, uniformly in time on the infinite line. Hence the critical density of Theorem 1 of arXiv 2305.19333 satisfies $p_c\le 1-10^{-27}<1$ for Z with $\lambda_B=0$. The key step is an induction over time scales. It shows that a point is reached from one side by time t except with probability at most $884736 t^{-3/10}$. A trap survives only if it is reached from neither side, so the square of this bound applies, and one trap kills a bounded mean number of labels. Mass transport then gives a killed fraction of order q. A matching lower bound $0.116q$ holds for every q in (0,1).
ALL PASS
````

### TOOL CALL Bash  2026-12-30T01:27:17

````
command:
cd /WORK/out; sed -i 's/A matching lower bound \$0.116q\$ holds for every q in (0,1)\./A lower bound $0.116q$ holds for every q in (0,1), so the order q is exact, not the constant./' summary.json; python3 -I -c "import json;print(json.load(open('summary.json'))['result'][-110:])"

description:
Clarify the lower bound sentence in the result file
````

### TOOL RESULT  2026-12-30T01:27:17

````
tion of order q. A lower bound $0.116q$ holds for every q in (0,1), so the order q is exact, not the constant.
````

## ASSISTANT  2026-12-30T01:27:23

All five minor points in the review are fixed, and the checker passes every claim again. The review found no fatal problem, and the theorem and its constants are unchanged.

- **m1 (simulations remark):** `proof.md` now says that simulations put p_c far below 1 - 10^-27, and it cites the range 0.6 to 0.8 suggested by Figure 1 of the source paper.
- **m2 (same model as the paper):** a new paragraph in Section 2 of `proof.md` explains why the site-clock construction has the same law as the paper's. For the infinite system it relies on the finite approximation quoted in the proof of the paper's Lemma 5.
- **m3 (no program checks the induction):** this can't be fully removed. The README and `summary.json` now say it plainly and point readers to Lemma 8 and Step 2. I also added a numerical test to `verify.py` of the sums in Steps 1 and 2 and Lemma 8. All stay within their bounds, though Step 2 is almost tight at the smallest scale. With the decay exponent lowered to 1/5, the bounds in Steps 1 and 2 fail, as they should.
- **m4 (size of 10^-27):** the text now says this value has no practical size and only shows that some p < 1 works.
- **m5 (notation):** the README now writes h(infinity, t), as the proof does.

I also reworded two sentences in `summary.json`. One of them now says that the lower bound 0.116 q matches the upper bound only in order, not in the constant. `log.md`, `sources.md` and `check_output.txt` are updated. The public issue search still shows no posts on this problem.

Done.
